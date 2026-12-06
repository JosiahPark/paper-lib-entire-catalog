# Omega Category

Area `PaperLib.CategoryTheory.OmegaCategory` of DeepMind's PaperLib: 16 modules, 906 public theorems, 205 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArrowSigma` | 31 | Total Arrow Sigma Carriers and Single-Sorted One-Categories of Categories |
| `Basic` | 143 | Street Single-Sorted $\omega^+$-Categories, $\omega$-Categories, and Strict $n$-Categories |
| `Corepresentable` | 30 | Corepresentability of the Underlying-Set Functor by $2_\omega$ |
| `Defs` | 75 | Street Single-Sorted One-Categories and Two-Categories |
| `EnrichedConstruction` | 89 | Street's Enrichment Constructions for Single-Sorted Higher Categories |
| `EnrichedEquiv` | 35 | Street's Primary Enrichment Equivalence for $\omega^+$-Categories |
| `InternalHom` | 32 | Internal Hom $\omega^+$-Category Structure over $2_\omega$ |
| `OmegaPlusCat` | 84 | Bundled Categories of $\omega^+$-Categories, $\omega$-Categories, and Strict $n$-Categories |
| `Pasting` | 21 | Functorial Pasting of $\omega^+$-Functors over $2_\omega$ |
| `Products` | 76 | Finite Products and Cartesian Monoidal Structure on Single-Sorted Higher Categories |
| `StrictBicat` | 45 | Small Strict Bicategories and Total Two-Cell Carriers |
| `StrictBicatLevels` | 15 | Single-Sorted Level Structures on Total Two-Cells of a Strict Bicategory |
| `StrictTwoCat` | 32 | Multi-Sorted Strict Bicategories Extracted from Single-Sorted Strict Two-Categories |
| `Subobject` | 61 | Closed Subobjects, Truncations, and Functors of Single-Sorted $\omega^+$-Categories |
| `TwoCatEquiv` | 49 | Equivalence Between Single-Sorted Strict Two-Categories and Small Strict Bicategories |
| `TwoOmega` | 88 | The Monogenic $\omega^+$-Category $2_\omega$ and Coface Operations |

### Total Arrow Sigma Carriers and Single-Sorted One-Categories of Categories

`PaperLib.CategoryTheory.OmegaCategory.ArrowSigma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/OmegaCategory/ArrowSigma.lean) · 31 public theorems · 5 definitions · 365 lines

Total arrow carrier `CategoryTheory.ArrowSigma C` packaging all morphisms of an ordinary category `C` together with their domain and codomain objects into a single type, its canonical single-sorted $1$-category structure `CategoryTheory.StreetOneCat.ofCategory C`, and the induced functorial action of ordinary functors `F : C ⥤ D` via `CategoryTheory.ArrowSigma.mapFunctor` and `CategoryTheory.StreetOneFunctor.ofCategoryFunctor`. Together with `CategoryTheory.StreetOneCat` (`PaperLib.CategoryTheory.OmegaCategory.Defs`), these constructions provide the total-arrow realization $A(\mathcal{C})$ and functorial bridge underlying the equivalence between small categories and single-sorted strict $1$-categories.

**Main declarations**

- `CategoryTheory.ArrowSigma`, `CategoryTheory.ArrowSigma.ext_hom`, `CategoryTheory.ArrowSigma.idArrow`, `CategoryTheory.ArrowSigma.idArrow_inj`, `CategoryTheory.ArrowSigma.eq_id_of_idArrow_eq`, `CategoryTheory.ArrowSigma.instNontrivial`: total arrow carrier, `eqToHom` extensionality, identity-arrow embedding, injectivity, and nontriviality.
- `CategoryTheory.ArrowSigma.mapFunctor`, `CategoryTheory.ArrowSigma.mapFunctor_id`, `CategoryTheory.ArrowSigma.mapFunctor_comp`, `CategoryTheory.ArrowSigma.mapFunctor_idArrow`: functorial action of `C ⥤ D` on `ArrowSigma` and preservation of identity arrows.
- `CategoryTheory.StreetOneCat.ofCategory`, `CategoryTheory.StreetOneCat.isZeroCell_ofCategory_iff`, `CategoryTheory.StreetOneCat.isZeroCell_ofCategory_iff_eqToHom`, `CategoryTheory.StreetOneCat.isZeroCell_ofCategory_idArrow`: single-sorted $1$-category structure on `ArrowSigma C` and characterizations of its $0$-cells.
- `CategoryTheory.isStreetOneFunctor_mapFunctor`, `CategoryTheory.StreetOneFunctor.ofCategoryFunctor`, `CategoryTheory.StreetOneFunctor.ofCategoryFunctor_id`, `CategoryTheory.StreetOneFunctor.ofCategoryFunctor_comp`: single-sorted $1$-functoriality of `ArrowSigma.mapFunctor F` and bundled functor construction.
- `CategoryTheory.exists_nontrivial_streetOneCat_ofCategory`: non-vacuity witness on `ArrowSigma ℕ`.

**Sources**: [Street 1987](https://doi.org/10.1016/0022-4049(87)90137-x), *The algebra of oriented simplexes*; [Verity 2008](https://doi.org/10.1090/memo/0905), *Complicial sets characterising the simplicial nerves of strict ω-categories*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*


### Street Single-Sorted $\omega^+$-Categories, $\omega$-Categories, and Strict $n$-Categories

`PaperLib.CategoryTheory.OmegaCategory.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/OmegaCategory/Basic.lean) · 143 public theorems · 15 definitions · 1,016 lines

This module develops the infinite-dimensional layer of Street's single-sorted hierarchy of strict higher categories on top of `CategoryTheory.StreetOneCat` and `CategoryTheory.IsStreetTwoCat`, together with canonical promotions from finite dimensions, the total-arrow bridge from Mathlib categories, and the non-cellular lattice $\mathbb{N} \cup \{\infty\}$:

1. **Single-Sorted $\omega^+$-Categories**: Axiomatized single-sorted $\omega^+$-category structures `CategoryTheory.StreetOmegaPlusCat` (`level : ℕ → StreetOneCat C` with pairwise `IsStreetTwoCat` compatibility for $m < n$), levelwise operations (`src`, `tgt`, `comp`), unit and associativity laws, and cross-level globularity, boundary functoriality, and middle-four interchange laws.
2. **Cellular Stabilization, $\omega$-Categories, and Strict $n$-Categories**: $n$-cells (`StreetOmegaPlusCat.IsNCell`), finite-dimensional cells (`StreetOmegaPlusCat.IsCell`), upward monotonicity (`isNCell_mono`), closure under arbitrary $k$-sources, $k$-targets, and $k$-compositions, the strict $\omega$-category mixin `CategoryTheory.IsOmegaCat`, the strict $n$-category mixin `CategoryTheory.IsStrictNCat`, and discrete-level characterizations (`isStrictNCat_iff_level_self_eq_discrete`, `isStrictNCat_iff_level_eq_discrete`, `isStrictNCat_zero_iff_eq_discrete`).
3. **Finite-Level Promotions and the Mathlib Arrow Bridge**: Discrete $\omega^+$-categories (`StreetOmegaPlusCat.discrete`), canonical promotions `StreetOmegaPlusCat.ofOneCat` and `StreetOmegaPlusCat.ofTwoCat`, structural reconstruction (`eq_ofOneCat_of_isStrictNCat_one`, `eq_ofTwoCat_of_isStrictNCat_two`), and the total-arrow strict $1$-category `StreetOmegaPlusCat.ofArrow C` on `CategoryTheory.Arrow C`.
4. **Extended Natural-Number Lattice and Non-Vacuity Witnesses**: The canonical non-cellular $\omega^+$-category `StreetOmegaPlusCat.withTopNat` on `WithTop ℕ`, exact cellular characterizations, and nontrivial positive and negative witnesses for `IsOmegaCat` and `IsStrictNCat`.

**Main declarations**

- `CategoryTheory.StreetOmegaPlusCat`, `CategoryTheory.StreetOmegaPlusCat.src`, `CategoryTheory.StreetOmegaPlusCat.tgt`, `CategoryTheory.StreetOmegaPlusCat.comp`
- `CategoryTheory.StreetOmegaPlusCat.IsNCell`, `CategoryTheory.StreetOmegaPlusCat.IsCell`, `CategoryTheory.StreetOmegaPlusCat.isNCell_mono`, `CategoryTheory.StreetOmegaPlusCat.isNCell_comp`, `CategoryTheory.StreetOmegaPlusCat.isCell_comp`
- `CategoryTheory.IsOmegaCat`, `CategoryTheory.IsStrictNCat`, `CategoryTheory.IsStrictNCat.isOmegaCat`, `CategoryTheory.IsStrictNCat.mono`, `CategoryTheory.isStrictNCat_iff_level_self_eq_discrete`, `CategoryTheory.isStrictNCat_iff_level_eq_discrete`, `CategoryTheory.isStrictNCat_zero_iff_eq_discrete`
- `CategoryTheory.StreetOmegaPlusCat.discrete`, `CategoryTheory.StreetOmegaPlusCat.ofOneCat`, `CategoryTheory.StreetOmegaPlusCat.ofTwoCat`, `CategoryTheory.StreetOmegaPlusCat.ofArrow`, `CategoryTheory.StreetOmegaPlusCat.withTopNat`

**Sources**: [Street 1987](https://doi.org/10.1016/0022-4049(87)90137-x), *The algebra of oriented simplexes*; [Verity 2008](https://doi.org/10.1090/memo/0905), *Complicial sets characterising the simplicial nerves of strict ω-categories*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*


### Corepresentability of the Underlying-Set Functor by $2_\omega$

`PaperLib.CategoryTheory.OmegaCategory.Corepresentable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/OmegaCategory/Corepresentable.lean) · 30 public theorems · 6 definitions · 349 lines

This module establishes the $\omega^+$-functorial universal property of Ross Street's monogenic single-sorted $\omega^+$-category $2_\omega$, bundles $2_\omega$ in `CategoryTheory.OmegaPlusCat`, proves that it corepresents the underlying-set functor `CategoryTheory.OmegaPlusCat.forgetToType`, and packages the source and target coface maps as endomorphisms in `OmegaPlusCat`:

1. **$\omega^+$-Functoriality and Uniqueness out of `twoOmega`**: Full $\omega^+$-functoriality of the universal evaluation map (`isOmegaPlusFunctor_twoOmegaEval`) and of the coface maps (`isOmegaPlusFunctor_twoOmegaCofaceSrcMap`, `isOmegaPlusFunctor_twoOmegaCofaceTgtMap`), extensionality of $\omega^+$-functors out of `twoOmega` upon evaluation at `TwoOmega.top` (`twoOmega_functor_ext`, `eq_twoOmegaEval_of_isOmegaPlusFunctor`), and universe-lift functor bridges (`isOmegaPlusFunctor_twoOmegaULift_down`, `isOmegaPlusFunctor_twoOmegaULift_up`).
2. **Bundled Object `twoOmegaObj` and Corepresentability of `OmegaPlusCat.forgetToType`**: The universe-polymorphic bundled object `CategoryTheory.twoOmegaObj`, morphism extensionality `twoOmegaObj_hom_ext`, the faithful underlying-set functor `OmegaPlusCat.forgetToType`, the natural hom-set equivalence `twoOmegaHomEquiv`, and the Coyoneda natural isomorphism `twoOmegaCoyonedaIso`.
3. **Bundled Coface Morphisms and Coglobular Identities**: The bundled source and target coface endomorphisms `twoOmegaCofaceSrc` and `twoOmegaCofaceTgt` of `twoOmegaObj`, compatibility with `twoOmegaHomEquiv`, level-$n$ idempotence and mutual absorption (`twoOmegaCofaceSrc_idem`, `twoOmegaCofaceTgt_comp_src`, `twoOmegaCofaceTgt_idem`, `twoOmegaCofaceSrc_comp_tgt`), and cross-level coglobular commutation (`twoOmegaCoface_comp_of_lt`).

**Main declarations**

- `CategoryTheory.isOmegaPlusFunctor_twoOmegaEval`, `CategoryTheory.isOmegaPlusFunctor_twoOmegaCofaceSrcMap`, `CategoryTheory.isOmegaPlusFunctor_twoOmegaCofaceTgtMap`, `CategoryTheory.twoOmega_functor_ext`, `CategoryTheory.eq_twoOmegaEval_of_isOmegaPlusFunctor`
- `CategoryTheory.twoOmegaObj`, `CategoryTheory.twoOmegaObj_hom_ext`, `CategoryTheory.OmegaPlusCat.forgetToType`, `CategoryTheory.OmegaPlusCat.instFaithfulForgetToType`, `CategoryTheory.twoOmegaHomEquiv`, `CategoryTheory.twoOmegaCoyonedaIso`
- `CategoryTheory.twoOmegaCofaceSrc`, `CategoryTheory.twoOmegaCofaceTgt`, `CategoryTheory.twoOmegaCofaceSrc_idem`, `CategoryTheory.twoOmegaCofaceTgt_comp_src`, `CategoryTheory.twoOmegaCofaceTgt_idem`, `CategoryTheory.twoOmegaCofaceSrc_comp_tgt`, `CategoryTheory.twoOmegaCoface_comp_of_lt`

**Sources**: [Street 1987](https://doi.org/10.1016/0022-4049(87)90137-x), *The algebra of oriented simplexes*; [Verity 2008](https://doi.org/10.1090/memo/0905), *Complicial sets characterising the simplicial nerves of strict ω-categories*


### Street Single-Sorted One-Categories and Two-Categories

`PaperLib.CategoryTheory.OmegaCategory.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/OmegaCategory/Defs.lean) · 75 public theorems · 16 definitions · 963 lines

This module develops the foundational finite-dimensional layers of Street's single-sorted algebraic hierarchy of strict higher categories, together with its canonical functorial bridge from Mathlib categories via total arrow types:

1. **Single-Sorted $1$-Categories**: Axiomatized single-sorted $1$-category structures `CategoryTheory.StreetOneCat`, fixed-point $0$-cells `CategoryTheory.StreetOneCat.IsZeroCell`, discrete structures `CategoryTheory.StreetOneCat.discrete`, the canonical arrow-category construction `CategoryTheory.StreetOneCat.ofArrow` on `CategoryTheory.Arrow C`, and structure-preserving functors `CategoryTheory.IsStreetOneFunctor` and `CategoryTheory.StreetOneFunctor`.
2. **Single-Sorted $2$-Categories**: The mutual compatibility predicate `CategoryTheory.IsStreetTwoCat` (globularity, boundary functoriality of horizontal composition, and middle-four interchange) between two single-sorted $1$-category structures on a common carrier, together with derived vertical boundary preservation, horizontal $1$-cell closure, and discrete-level characterizations.

**Main declarations**

- `CategoryTheory.StreetOneCat`, `CategoryTheory.StreetOneCat.IsZeroCell`, `CategoryTheory.StreetOneCat.discrete`, `CategoryTheory.StreetOneCat.ofArrow`
- `CategoryTheory.IsStreetOneFunctor`, `CategoryTheory.StreetOneFunctor`, `CategoryTheory.IsStreetOneFunctor.mapArrow`, `CategoryTheory.StreetOneFunctor.ofFunctor`
- `CategoryTheory.IsStreetTwoCat`, `CategoryTheory.isStreetTwoCat_iff_minimal`, `CategoryTheory.IsStreetTwoCat.src_low_comp_high`, `CategoryTheory.IsStreetTwoCat.tgt_low_comp_high`, `CategoryTheory.IsStreetTwoCat.interchange`, `CategoryTheory.IsStreetTwoCat.interchange_of_three`, `CategoryTheory.IsStreetTwoCat.isZeroCell_high_comp_low`, `CategoryTheory.isStreetTwoCat_discrete_right`, `CategoryTheory.isStreetTwoCat_discrete_left_iff`

**Sources**: [Street 1987](https://doi.org/10.1016/0022-4049(87)90137-x), *The algebra of oriented simplexes*; [Verity 2008](https://doi.org/10.1090/memo/0905), *Complicial sets characterising the simplicial nerves of strict ω-categories*; [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*


### Street's Enrichment Constructions for Single-Sorted Higher Categories

`PaperLib.CategoryTheory.OmegaCategory.EnrichedConstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/OmegaCategory/EnrichedConstruction.lean) · 89 public theorems · 25 definitions · 1,059 lines

This module constructs the mutually inverse underlying functors between the category of small categories enriched over `CategoryTheory.OmegaPlusCat` (equipped with its cartesian monoidal structure from `PaperLib.CategoryTheory.OmegaCategory.Products`) and the category of small single-sorted $\omega^+$-categories:

1. **Disjoint-Union $\omega^+$-Category of an $(\omega^+\text{-}\mathbf{Cat})$-Category**: For `C : Type u` with `[EnrichedCategory OmegaPlusCat.{u} C]`, the total hom-element carrier `CategoryTheory.EnrichedOmegaSigma C` ($\coprod_{u, v \in C} \mathcal{C}(u, v)$) carries level-$0$ operations from enriched identities and functional-order enriched composition and level-$(n + 1)$ operations fiberwise from level $n$ of $\mathcal{C}(u, v)$, forming a bundled object `CategoryTheory.OmegaPlusCat.ofEnriched C` functorial in `EnrichedFunctor`s via `CategoryTheory.enrichedOmegaPlusToOmegaPlus`.
2. **$0$-Cell-Indexed $(\omega^+\text{-}\mathbf{Cat})$-Category of an $\omega^+$-Category**: For `X : OmegaPlusCat.{u}`, its $0$-cells `CategoryTheory.OmegaPlusCat.ZeroCellObj X` carry hom-$\omega^+$-categories `CategoryTheory.OmegaPlusCat.homSubObj X u v` on $\{x \in X \mid s_0(x) = u \text{ and } t_0(x) = v\}$ with shifted levels $(s_{n+1}, t_{n+1}, *_{n+1})$, forming an `EnrichedCategory OmegaPlusCat.{u}` instance functorial in $\omega^+$-functors via `CategoryTheory.omegaPlusToEnrichedOmegaPlus`.

**Main declarations**

- `CategoryTheory.EnrichedOmegaSigma`, `CategoryTheory.StreetOneCat.ofEnrichedZero`, `CategoryTheory.StreetOneCat.ofEnrichedSucc`, `CategoryTheory.StreetOmegaPlusCat.ofEnriched`, `CategoryTheory.OmegaPlusCat.ofEnriched`, `CategoryTheory.EnrichedOmegaSigma.mapEnrichedFunctor`, `CategoryTheory.enrichedOmegaPlusToOmegaPlus`
- `CategoryTheory.OmegaPlusCat.ZeroCellObj`, `CategoryTheory.OmegaPlusCat.HomSubCarrier`, `CategoryTheory.OmegaPlusCat.homSubLevel`, `CategoryTheory.OmegaPlusCat.homSub`, `CategoryTheory.OmegaPlusCat.homSubObj`, `CategoryTheory.OmegaPlusCat.instEnrichedCategoryZeroCellObj`, `CategoryTheory.OmegaPlusCat.toEnrichedFunctor`, `CategoryTheory.omegaPlusToEnrichedOmegaPlus`

**Sources**: [Street 1987](https://doi.org/10.1016/0022-4049(87)90137-x), *The algebra of oriented simplexes*; [Verity 2008](https://doi.org/10.1090/memo/0905), *Complicial sets characterising the simplicial nerves of strict ω-categories*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*


### Street's Primary Enrichment Equivalence for $\omega^+$-Categories

`PaperLib.CategoryTheory.OmegaCategory.EnrichedEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/OmegaCategory/EnrichedEquiv.lean) · 35 public theorems · 9 definitions · 621 lines

This module assembles the unit and counit natural isomorphisms for the constructions of `PaperLib.CategoryTheory.OmegaCategory.EnrichedConstruction`, establishes Street's primary categorical equivalence between small categories enriched over `CategoryTheory.OmegaPlusCat` and small single-sorted $\omega^+$-categories, and provides general descent combinators for full and faithful subcategory restrictions:

1. **Counit and Unit Natural Isomorphisms and Primary Equivalence**: `CategoryTheory.enrichedOmegaPlusCounitIso`, `CategoryTheory.enrichedOmegaPlusUnitIso`, and `CategoryTheory.enrichedOmegaPlusEquivOmegaPlus` establishing `EnrichedCat.{u, u + 1, u} OmegaPlusCat.{u} ≌ OmegaPlusCat.{u}`.
2. **Full-and-Faithful Restriction Descent Combinators**: `CategoryTheory.descendRestrictedCounitIso` and `CategoryTheory.descendRestrictedUnitIso` descending the counit and unit natural isomorphisms along full and faithful subcategory inclusions equipped with explicit hom-retractions, together with component evaluation lemmas for downstream cellular and finite-dimensional restrictions.
3. **Non-Vacuity Witness**: `CategoryTheory.exists_nontrivial_enrichedOmegaPlusEquivOmegaPlus` witnessing the primary enrichment equivalence on a nontrivial non-cellular $\omega^+$-category whose associated enriched category has distinct objects, nontrivial hom-objects, and a non-identity enriched endofunctor.

**Main declarations**

- `CategoryTheory.enrichedOmegaPlusCounitInvFn`, `CategoryTheory.enrichedOmegaPlusCounitIso`
- `CategoryTheory.enrichedOmegaPlusUnitHom`, `CategoryTheory.enrichedOmegaPlusUnitInvMap`, `CategoryTheory.enrichedOmegaPlusUnitInv`, `CategoryTheory.enrichedOmegaPlusUnitIso`
- `CategoryTheory.enrichedOmegaPlusEquivOmegaPlus`
- `CategoryTheory.descendRestrictedCounitIso`, `CategoryTheory.descendRestrictedUnitIso`
- `CategoryTheory.exists_nontrivial_enrichedOmegaPlusEquivOmegaPlus`

**Sources**: [Street 1987](https://doi.org/10.1016/0022-4049(87)90137-x), *The algebra of oriented simplexes*; [Verity 2008](https://doi.org/10.1090/memo/0905), *Complicial sets characterising the simplicial nerves of strict ω-categories*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*


### Internal Hom $\omega^+$-Category Structure over $2_\omega$

`PaperLib.CategoryTheory.OmegaCategory.InternalHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/OmegaCategory/InternalHom.lean) · 32 public theorems · 10 definitions · 852 lines

This module constructs the single-sorted $\omega^+$-category structure on the internal hom carrier `CategoryTheory.OmegaPlusCat.InternalHomCarrier A B` (`prodObj A twoOmegaObj ⟶ B`) of $\omega^+$- functors $A \times 2_\omega \to B$, bundles it as `CategoryTheory.OmegaPlusCat.internalHomObj A B`, and defines the postcomposition exponential functor `CategoryTheory.OmegaPlusCat.expFunctor A`:

1. **Carrier, Unbundled Evaluation Interface, and Coface/Pasting Operations**: The hom-set carrier `InternalHomCarrier A B`, evaluation and construction bridges (`InternalHomCarrier.eval`, `InternalHomCarrier.isFunctor_eval`, `InternalHomCarrier.ofEval`, `InternalHomCarrier.ext_eval`), level-$n$ coface source and target maps (`internalHomSrc`, `internalHomTgt`), composability bridge `isPastingComposable_of_src_eq_tgt`, and level-$n$ functorial pasting composition `internalHomComp`.
2. **Single-Sorted $\omega^+$-Category Structure, Bundled `internalHomObj`, and `expFunctor`**: Levelwise single-sorted $1$-categories `internalHomLevel`, pairwise strict $2$-category compatibility `isStreetTwoCat_internalHomLevel`, the single-sorted $\omega^+$-category `internalHom`, the bundled internal hom object `internalHomObj`, postcomposition $\omega^+$-functoriality `isOmegaPlusFunctor_postcomp`, the covariant internal hom functor `expFunctor`, and nontriviality of `InternalHomCarrier A B` whenever `A` is nonempty and `B` is nontrivial.

**Main declarations**

- `CategoryTheory.OmegaPlusCat.InternalHomCarrier`, `CategoryTheory.OmegaPlusCat.InternalHomCarrier.eval`, `CategoryTheory.OmegaPlusCat.InternalHomCarrier.isFunctor_eval`, `CategoryTheory.OmegaPlusCat.InternalHomCarrier.ofEval`, `CategoryTheory.OmegaPlusCat.InternalHomCarrier.ext_eval`
- `CategoryTheory.OmegaPlusCat.internalHomSrc`, `CategoryTheory.OmegaPlusCat.internalHomTgt`, `CategoryTheory.OmegaPlusCat.isPastingComposable_of_src_eq_tgt`, `CategoryTheory.OmegaPlusCat.internalHomComp`
- `CategoryTheory.OmegaPlusCat.internalHomLevel`, `CategoryTheory.OmegaPlusCat.isStreetTwoCat_internalHomLevel`, `CategoryTheory.OmegaPlusCat.internalHom`, `CategoryTheory.OmegaPlusCat.internalHomObj`
- `CategoryTheory.OmegaPlusCat.isOmegaPlusFunctor_postcomp`, `CategoryTheory.OmegaPlusCat.expFunctor`, `CategoryTheory.OmegaPlusCat.instNontrivialInternalHomCarrier`, `CategoryTheory.OmegaPlusCat.exists_nontrivial_internalHom`

**Sources**: [Verity 2008](https://doi.org/10.1090/memo/0905), *Complicial sets characterising the simplicial nerves of strict ω-categories*; [Street 1987](https://doi.org/10.1016/0022-4049(87)90137-x), *The algebra of oriented simplexes*


### Bundled Categories of $\omega^+$-Categories, $\omega$-Categories, and Strict $n$-Categories

`PaperLib.CategoryTheory.OmegaCategory.OmegaPlusCat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/OmegaCategory/OmegaPlusCat.lean) · 84 public theorems · 30 definitions · 899 lines

This module bundles Street's single-sorted strict higher categories (`CategoryTheory.StreetOmegaPlusCat`) into `Mathlib` categories `CategoryTheory.OmegaPlusCat`, `CategoryTheory.OmegaCat`, and `CategoryTheory.StrictNCat n`, establishes their coreflective adjunctions, and provides functorial total-arrow bridges from `Cat`:

1. **Bundled $\omega^+$-Categories**: The bundled category `CategoryTheory.OmegaPlusCat`, morphisms `OmegaPlusCat.Hom`, bijective inverse isomorphisms `OmegaPlusCat.isoOfBijective`, and the total-arrow functor `OmegaPlusCat.arrowFunctor : Cat.{u, u} ⥤ OmegaPlusCat.{u}`.
2. **Bundled $\omega$-Categories and Cellular Coreflection**: The bundled category `CategoryTheory.OmegaCat`, full and faithful subcategory inclusion `OmegaCat.forgetToOmegaPlusCat`, cellular coreflector `OmegaCat.cellFunctor`, coreflective adjunction `OmegaCat.forgetCellAdjunction` (`Coreflective`) with invertible unit, and the total-arrow functor `OmegaCat.arrowFunctor`.
3. **Bundled Strict $n$-Categories and Truncation Coreflections**: The bundled category `CategoryTheory.StrictNCat n`, full and faithful inclusions `StrictNCat.forgetToOmegaCat n` and `StrictNCat.forgetToOmegaPlusCat n`, $n$-truncation functor `StrictNCat.truncFunctor n`, coreflective adjunctions `StrictNCat.forgetTruncAdjunction n` and `StrictNCat.forgetCellTruncAdjunction n` (`Coreflective`) with invertible units, and the total-arrow functor `StrictNCat.arrowFunctor`.

**Main declarations**

- `CategoryTheory.OmegaPlusCat`, `CategoryTheory.OmegaCat`, `CategoryTheory.StrictNCat`
- `CategoryTheory.OmegaPlusCat.ofArrow`, `CategoryTheory.OmegaPlusCat.arrowFunctor`
- `CategoryTheory.OmegaCat.forgetToOmegaPlusCat`, `CategoryTheory.OmegaCat.cellFunctor`, `CategoryTheory.OmegaCat.forgetCellAdjunction`, `CategoryTheory.OmegaCat.instIsIsoForgetCellAdjunctionUnit`, `CategoryTheory.OmegaCat.instCoreflectiveForgetToOmegaPlusCat`, `CategoryTheory.OmegaCat.ofArrow`, `CategoryTheory.OmegaCat.arrowFunctor`
- `CategoryTheory.StrictNCat.forgetToOmegaCat`, `CategoryTheory.StrictNCat.truncFunctor`, `CategoryTheory.StrictNCat.forgetTruncAdjunction`, `CategoryTheory.StrictNCat.instIsIsoForgetTruncAdjunctionUnit`, `CategoryTheory.StrictNCat.instCoreflectiveForgetToOmegaCat`, `CategoryTheory.StrictNCat.ofArrow`, `CategoryTheory.StrictNCat.arrowFunctor`
- `CategoryTheory.StrictNCat.forgetToOmegaPlusCat`, `CategoryTheory.StrictNCat.forgetCellTruncAdjunction`, `CategoryTheory.StrictNCat.instIsIsoForgetCellTruncAdjunctionUnit`, `CategoryTheory.StrictNCat.instCoreflectiveForgetToOmegaPlusCat`

**Sources**: [Street 1987](https://doi.org/10.1016/0022-4049(87)90137-x), *The algebra of oriented simplexes*; [Verity 2008](https://doi.org/10.1090/memo/0905), *Complicial sets characterising the simplicial nerves of strict ω-categories*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*


### Functorial Pasting of $\omega^+$-Functors over $2_\omega$

`PaperLib.CategoryTheory.OmegaCategory.Pasting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/OmegaCategory/Pasting.lean) · 21 public theorems · 2 definitions · 948 lines

This module develops level-$n$ coface composability, Eckmann--Hilton whiskering symmetry, and pointwise functorial pasting for $\omega^+$-functors $F, G : C \times 2_\omega \to B$ over Ross Street's monogenic $\omega^+$-category `CategoryTheory.twoOmega`:

1. **Coface Composability and Eckmann--Hilton Whiskering Symmetry**: The level-$n$ composability predicate `CategoryTheory.IsPastingComposable` corresponding to $s_n F = t_n G$, boundary matching at dimension $n$ (`IsPastingComposable.at_n`) and strictly below dimension $n$ (`IsPastingComposable.below`), the exact cellwise characterization `isPastingComposable_iff_at_n_and_below`, right- and left-whiskered composability witnesses (`pasting_comp_cond`, `pasting_comp_cond'`), and the symmetric Eckmann--Hilton whiskering identity $F(c, z) *_n G(s_n(c), z) = F(t_n(c), z) *_n G(c, z)$ (`pasting_whisker_eq`).
2. **Pointwise Pasting Map and $\omega^+$-Functoriality**: The pointwise level-$n$ pasting composite `CategoryTheory.pastingMap` ($F *_n G$), its complete boundary and dimension-stratified evaluation API (`pastingMap_of_above_true`, `pastingMap_of_above_true'`, `pastingMap_top`, `pastingMap_cell_gt`, `pastingMap_cell_false_n`, `pastingMap_cell_true_n`, `pastingMap_cell_lt_eq_G`, `pastingMap_cell_lt_eq_F`), coface boundary identities (`pastingMap_twoOmegaCofaceSrcMap`, `pastingMap_twoOmegaCofaceTgtMap`), and full $\omega^+$-functoriality (`CategoryTheory.isOmegaPlusFunctor_pastingMap`).
3. **Non-Vacuity and Non-Tautology Witnesses**: Domain-authentic positive and negative witnesses (`exists_nontrivial_isPastingComposable` and `exists_nontrivial_not_isPastingComposable`) instantiated on `CategoryTheory.twoOmega`.

**Main declarations**

- `CategoryTheory.IsPastingComposable`, `CategoryTheory.isPastingComposable_iff`, `CategoryTheory.IsPastingComposable.at_n`, `CategoryTheory.IsPastingComposable.below`, `CategoryTheory.isPastingComposable_iff_at_n_and_below`
- `CategoryTheory.pasting_whisker_eq`, `CategoryTheory.pasting_comp_cond`, `CategoryTheory.pasting_comp_cond'`
- `CategoryTheory.pastingMap`, `CategoryTheory.pastingMap_def`, `CategoryTheory.pastingMap_of_above_true`, `CategoryTheory.pastingMap_of_above_true'`, `CategoryTheory.pastingMap_top`, `CategoryTheory.pastingMap_cell_gt`, `CategoryTheory.pastingMap_cell_false_n`, `CategoryTheory.pastingMap_cell_true_n`, `CategoryTheory.pastingMap_cell_lt_eq_G`, `CategoryTheory.pastingMap_cell_lt_eq_F`, `CategoryTheory.pastingMap_twoOmegaCofaceSrcMap`, `CategoryTheory.pastingMap_twoOmegaCofaceTgtMap`
- `CategoryTheory.isOmegaPlusFunctor_pastingMap`, `CategoryTheory.exists_nontrivial_isPastingComposable`, `CategoryTheory.exists_nontrivial_not_isPastingComposable`

**Literature-linked results**

- *theorem, close match* — Eckmann-Hilton whiskering compatibility and ω⁺-functoriality of cylindrical pasting over 2_ω. (2 declarations; Verity 2008)

**Sources**: [Verity 2008](https://doi.org/10.1090/memo/0905), *Complicial sets characterising the simplicial nerves of strict ω-categories*; [Street 1987](https://doi.org/10.1016/0022-4049(87)90137-x), *The algebra of oriented simplexes*


### Finite Products and Cartesian Monoidal Structure on Single-Sorted Higher Categories

`PaperLib.CategoryTheory.OmegaCategory.Products` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/OmegaCategory/Products.lean) · 76 public theorems · 20 definitions · 718 lines

This module develops componentwise binary products on unbundled single-sorted higher categories and chosen finite products on their bundled categories, equipping all three bundled hierarchies with cartesian monoidal and symmetric braided structures:

1. **Unbundled Componentwise Products**: Componentwise binary products `CategoryTheory.StreetOneCat.prod` and `CategoryTheory.StreetOmegaPlusCat.prod`, preservation of pairwise strict $2$-category compatibility (`CategoryTheory.IsStreetTwoCat.prod`), characterizations of product $0$-cells, $n$-cells, and finite-dimensional cells (`isZeroCell_prod_iff`, `isNCell_prod_iff`, `isCell_prod_iff`), closure of `CategoryTheory.IsOmegaCat` and `CategoryTheory.IsStrictNCat` under binary products, and $\omega^+$-functoriality of coordinate projections and pairing (`isOmegaPlusFunctor_fst`, `isOmegaPlusFunctor_snd`, `isOmegaPlusFunctor_prodMk`).
2. **Chosen Finite Products and Cartesian Monoidal Structures**: Explicit discrete terminal objects (`chosenTerminal`, `chosenTerminalIsTerminal`) and componentwise binary product cones (`prodObj`, `prodCone`, `isLimitProdCone`) on `CategoryTheory.OmegaPlusCat`, `CategoryTheory.OmegaCat`, and `CategoryTheory.StrictNCat n`, compatibility with the forgetful inclusions, and induced `CartesianMonoidalCategory` and `BraidedCategory` instances.

**Main declarations**

- `CategoryTheory.StreetOneCat.prod`, `CategoryTheory.StreetOneCat.isZeroCell_prod_iff`, `CategoryTheory.IsStreetTwoCat.prod`
- `CategoryTheory.StreetOmegaPlusCat.prod`, `CategoryTheory.StreetOmegaPlusCat.isNCell_prod_iff`, `CategoryTheory.StreetOmegaPlusCat.isCell_prod_iff`, `CategoryTheory.IsOmegaCat.prod`, `CategoryTheory.instIsOmegaCatProd`, `CategoryTheory.IsStrictNCat.prod`, `CategoryTheory.instIsStrictNCatProd`, `CategoryTheory.isOmegaPlusFunctor_fst`, `CategoryTheory.isOmegaPlusFunctor_snd`, `CategoryTheory.isOmegaPlusFunctor_prodMk`
- `CategoryTheory.OmegaPlusCat.chosenTerminal`, `CategoryTheory.OmegaPlusCat.chosenTerminalIsTerminal`, `CategoryTheory.OmegaPlusCat.prodObj`, `CategoryTheory.OmegaPlusCat.prodFst`, `CategoryTheory.OmegaPlusCat.prodSnd`, `CategoryTheory.OmegaPlusCat.prodLift`, `CategoryTheory.OmegaPlusCat.prodCone`, `CategoryTheory.OmegaPlusCat.isLimitProdCone`, `CategoryTheory.OmegaPlusCat.instCartesianMonoidalCategory`, `CategoryTheory.OmegaPlusCat.instBraidedCategory`
- `CategoryTheory.OmegaCat.chosenTerminal`, `CategoryTheory.OmegaCat.chosenTerminalIsTerminal`, `CategoryTheory.OmegaCat.prodObj`, `CategoryTheory.OmegaCat.prodCone`, `CategoryTheory.OmegaCat.isLimitProdCone`, `CategoryTheory.OmegaCat.instCartesianMonoidalCategory`, `CategoryTheory.OmegaCat.instBraidedCategory`
- `CategoryTheory.StrictNCat.chosenTerminal`, `CategoryTheory.StrictNCat.chosenTerminalIsTerminal`, `CategoryTheory.StrictNCat.prodObj`, `CategoryTheory.StrictNCat.prodCone`, `CategoryTheory.StrictNCat.isLimitProdCone`, `CategoryTheory.StrictNCat.instCartesianMonoidalCategory`, `CategoryTheory.StrictNCat.instBraidedCategory`

**Sources**: [Street 1987](https://doi.org/10.1016/0022-4049(87)90137-x), *The algebra of oriented simplexes*; [Verity 2008](https://doi.org/10.1090/memo/0905), *Complicial sets characterising the simplicial nerves of strict ω-categories*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*


### Small Strict Bicategories and Total Two-Cell Carriers

`PaperLib.CategoryTheory.OmegaCategory.StrictBicat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/OmegaCategory/StrictBicat.lean) · 45 public theorems · 7 definitions · 417 lines

Bundled category `CategoryTheory.StrictBicat` of small strict bicategories with strict pseudofunctors as morphisms, together with the total $2$-cell carrier `CategoryTheory.TwoCellSigma` and its horizontal Godement product and strict pseudofunctorial transport. These structures provide the multi-sorted bicategorical target and total-cell bridge underlying the equivalence between single-sorted strict $2$-categories and small strict bicategories.

**Main declarations**

- `CategoryTheory.StrictBicat`, `CategoryTheory.StrictBicat.of`, `CategoryTheory.StrictBicat.instCategory`, `CategoryTheory.StrictBicat.instNontrivial`: bundled small strict bicategories, category structure with `StrictPseudofunctor` morphisms, and universe-polymorphic nontriviality witness.
- `CategoryTheory.StrictBicat.strictPseudofunctor_ext`: extensionality of strict pseudofunctors from object equality and heterogeneous equality on $1$-morphisms and $2$-morphisms.
- `CategoryTheory.TwoCellSigma`, `CategoryTheory.TwoCellSigma.ext_heq`, `CategoryTheory.TwoCellSigma.idZero`, `CategoryTheory.TwoCellSigma.idOne`, `CategoryTheory.TwoCellSigma.idZero_inj`, `CategoryTheory.TwoCellSigma.idOne_inj`, `CategoryTheory.TwoCellSigma.instNontrivial`: total $2$-cell carrier of a bicategory, heterogeneous extensionality, degenerate $0$-cell and $1$-cell embeddings, injectivity, and nontriviality.
- `CategoryTheory.TwoCellSigma.hComp₂`, `CategoryTheory.TwoCellSigma.hComp₂_def`, `CategoryTheory.TwoCellSigma.hComp₂_id`, `CategoryTheory.TwoCellSigma.hComp₂_comp`: horizontal Godement product of $2$-cells, unit laws, and middle-four interchange.
- `CategoryTheory.TwoCellSigma.mapPseudofunctor`, `CategoryTheory.TwoCellSigma.mapPseudofunctor_id`, `CategoryTheory.TwoCellSigma.mapPseudofunctor_comp`, `CategoryTheory.TwoCellSigma.mapPseudofunctor_idZero`, `CategoryTheory.TwoCellSigma.mapPseudofunctor_idOne`: functorial action of strict pseudofunctors on total $2$-cells and preservation of degenerate cells.

**Sources**: [Bénabou 1967](https://doi.org/10.1007/bfb0074299), *Introduction to bicategories*; [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*


### Single-Sorted Level Structures on Total Two-Cells of a Strict Bicategory

`PaperLib.CategoryTheory.OmegaCategory.StrictBicatLevels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/OmegaCategory/StrictBicatLevels.lean) · 15 public theorems · 12 definitions · 656 lines

This module equips the total $2$-cell carrier `CategoryTheory.TwoCellSigma B` of a small bicategory `B` with its horizontal and vertical single-sorted $1$-category structures in Street's sense and proves their strict $2$-categorical compatibility and strict pseudofunctoriality:

1. **Horizontal Level-$0$ Structure (`CategoryTheory.StreetOneCat.ofStrictBicatLow`)**: For a small strict bicategory `B`, boundaries `TwoCellSigma.idZero α.dom₀` and `TwoCellSigma.idZero α.cod₀` together with functional-order horizontal Godement composition via `TwoCellSigma.hComp₂` form a `StreetOneCat` structure whose $0$-cells are the degenerate tuples `TwoCellSigma.idZero X`.
2. **Vertical Level-$1$ Structure (`CategoryTheory.StreetOneCat.ofStrictBicatHigh`)**: For any small bicategory `B`, boundaries `TwoCellSigma.idOne α.dom₁` and `TwoCellSigma.idOne α.cod₁` together with vertical composition in hom-categories form a `StreetOneCat` structure whose $0$-cells are the degenerate $1$-cell tuples `TwoCellSigma.idOne f`.
3. **Strict $2$-Category Compatibility and Functoriality**: For a small strict bicategory `B`, `(ofStrictBicatLow B, ofStrictBicatHigh B)` satisfies `CategoryTheory.IsStreetTwoCat`, and every `StrictPseudofunctor` between objects of `CategoryTheory.StrictBicat` induces a single-sorted $1$-functor at both levels via `TwoCellSigma.mapPseudofunctor`.

**Main declarations**

- `CategoryTheory.StreetOneCat.ofStrictBicatLow`, `CategoryTheory.StreetOneCat.ofStrictBicatLow_def`, `CategoryTheory.StreetOneCat.ofStrictBicatLow_src`, `CategoryTheory.StreetOneCat.ofStrictBicatLow_tgt`, `CategoryTheory.StreetOneCat.ofStrictBicatLow_comp_same`, `CategoryTheory.StreetOneCat.ofStrictBicatLow_comp_idOne`, `CategoryTheory.StreetOneCat.isZeroCell_ofStrictBicatLow_iff`
- `CategoryTheory.StreetOneCat.ofStrictBicatHigh`, `CategoryTheory.StreetOneCat.ofStrictBicatHigh_def`, `CategoryTheory.StreetOneCat.ofStrictBicatHigh_src`, `CategoryTheory.StreetOneCat.ofStrictBicatHigh_tgt`, `CategoryTheory.StreetOneCat.ofStrictBicatHigh_comp_same`, `CategoryTheory.StreetOneCat.isZeroCell_ofStrictBicatHigh_iff`
- `CategoryTheory.isStreetTwoCat_ofStrictBicat`, `CategoryTheory.isStreetOneFunctor_ofStrictBicatLow`, `CategoryTheory.isStreetOneFunctor_ofStrictBicatHigh`, `CategoryTheory.exists_nontrivial_strictBicatLevels`

**Literature-linked results**

- *theorem, close match* — Verification of Street's strict 2-category axioms (boundary functoriality and middle-four interchange) for the 2-cells of any strict bicategory. (3 declarations; Street 1987; Kelly & Street 1974)

**Sources**: [Street 1987](https://doi.org/10.1016/0022-4049(87)90137-x), *The algebra of oriented simplexes*; [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*; [Bénabou 1967](https://doi.org/10.1007/bfb0074299), *Introduction to bicategories*


### Multi-Sorted Strict Bicategories Extracted from Single-Sorted Strict Two-Categories

`PaperLib.CategoryTheory.OmegaCategory.StrictTwoCat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/OmegaCategory/StrictTwoCat.lean) · 32 public theorems · 9 definitions · 584 lines

This module extracts the canonical multi-sorted strict bicategory associated to any bundled single-sorted strict $2$-category `X : CategoryTheory.StrictNCat 2`, establishes functoriality of this extraction on morphisms of `StrictNCat 2` via `StrictPseudofunctor`s, and constructs the converse object-level bridge from `CategoryTheory.StrictBicat` to `StrictNCat 2`:

1. **Multi-Sorted Strict Bicategory of a Single-Sorted Strict $2$-Category**: From `X : StrictNCat 2`, extracting $0$-cells (`CategoryTheory.StreetTwoCatObj`), $1$-cells (`CategoryTheory.StreetTwoCatHom₁`), and $2$-cells (`CategoryTheory.StreetTwoCatHom₂`) yields vertical hom-categories (`StreetTwoCatObj.instCategoryHom₁`), diagrammatic horizontal $1$-cell and $2$-cell compositions (`StreetTwoCatObj.instCategoryStruct`, `StreetTwoCatObj.hComp`), and canonical `Bicategory` and `Bicategory.Strict` instances (`CategoryTheory.instBicategoryStreetTwoCatObj`, `CategoryTheory.instStrictBicategoryStreetTwoCatObj`).
2. **Functoriality on `StrictNCat 2` and Object Bridge from `StrictBicat`**: Every morphism `F : X ⟶ Y` in `StrictNCat 2` induces cellwise maps (`StrictNCat.mapTwoCatObj`, `StrictNCat.mapTwoCatHom₁`, `StrictNCat.mapTwoCatHom₂`) assembling into `CategoryTheory.StrictNCat.toStrictPseudofunctor F`, while every `B : StrictBicat` defines a bundled single-sorted strict $2$-category `CategoryTheory.strictBicatToStrictTwoCatObj B` on `TwoCellSigma B`.

**Main declarations**

- `CategoryTheory.StreetTwoCatObj`, `CategoryTheory.StreetTwoCatHom₁`, `CategoryTheory.StreetTwoCatHom₂`: $0$-cell, $1$-morphism, and $2$-morphism carriers extracted from `X : StrictNCat 2`.
- `CategoryTheory.StreetTwoCatObj.instCategoryHom₁`, `CategoryTheory.StreetTwoCatObj.instCategoryStruct`, `CategoryTheory.StreetTwoCatObj.hComp`, `CategoryTheory.StreetTwoCatObj.hComp_comp`: vertical hom-categories, horizontal $1$-cell and $2$-cell compositions, and middle-four interchange.
- `CategoryTheory.instBicategoryStreetTwoCatObj`, `CategoryTheory.instStrictBicategoryStreetTwoCatObj`: small strict bicategory instances on `StreetTwoCatObj X`.
- `CategoryTheory.StrictNCat.mapTwoCatObj`, `CategoryTheory.StrictNCat.mapTwoCatHom₁`, `CategoryTheory.StrictNCat.mapTwoCatHom₂`, `CategoryTheory.StrictNCat.toStrictPseudofunctor`, `CategoryTheory.StrictNCat.toStrictPseudofunctor_injective`: strict pseudofunctor induced by a morphism in `StrictNCat 2` and its injectivity.
- `CategoryTheory.strictBicatToStrictTwoCatObj`, `CategoryTheory.exists_nontrivial_streetTwoCatObj`: bundled `StrictNCat 2` object associated to `B : StrictBicat` and universe-polymorphic non-vacuity witness.

**Sources**: [Street 1987](https://doi.org/10.1016/0022-4049(87)90137-x), *The algebra of oriented simplexes*; [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*; [Bénabou 1967](https://doi.org/10.1007/bfb0074299), *Introduction to bicategories*


### Closed Subobjects, Truncations, and Functors of Single-Sorted $\omega^+$-Categories

`PaperLib.CategoryTheory.OmegaCategory.Subobject` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/OmegaCategory/Subobject.lean) · 61 public theorems · 15 definitions · 720 lines

This module develops closed subsets, cellular and $n$-truncated subobjects, and structure-preserving functors of Street's single-sorted $\omega^+$-categories (`CategoryTheory.StreetOmegaPlusCat`), together with the functorial total-arrow bridge from Mathlib categories:

1. **Closed Subobjects, Cellular Coreflection, and $n$-Truncation**: Closed subsets `StreetOmegaPlusCat.IsSubClosed`, levelwise and full restricted $\omega^+$-categories (`StreetOmegaPlusCat.restrictLevel`, `StreetOmegaPlusCat.restrict`), the cellular locus `StreetOmegaPlusCat.CellSub` with its induced strict $\omega$-category `StreetOmegaPlusCat.cellSubCat`, and the $n$-truncation `StreetOmegaPlusCat.TruncSub n` with its induced strict $n$-category `StreetOmegaPlusCat.truncSubCat n`.
2. **$\omega^+$-Functors and the Mathlib Arrow Functor Bridge**: The levelwise functoriality predicate `CategoryTheory.IsOmegaPlusFunctor`, preservation of $n$-cells and finite-dimensional cells, promotions from discrete, $1$-categorical, and $2$-categorical functors, subtype inclusion, codomain restriction to closed subsets, automatic functoriality of set-theoretic inverses (`IsOmegaPlusFunctor.of_bijective_inv`), the bundled functor type `CategoryTheory.StreetOmegaPlusFunctor`, and the total-arrow functorial bridge (`IsOmegaPlusFunctor.mapArrow`, `StreetOmegaPlusFunctor.ofFunctor`).
3. **Non-Vacuity and Non-Tautology Witnesses**: Domain-authentic positive and negative witnesses for `StreetOmegaPlusCat.IsSubClosed` and `CategoryTheory.IsOmegaPlusFunctor` instantiated on `StreetOmegaPlusCat.withTopNat` and `StreetOmegaPlusCat.ofArrow ℕ`.

**Main declarations**

- `CategoryTheory.StreetOmegaPlusCat.IsSubClosed`, `CategoryTheory.StreetOmegaPlusCat.restrictLevel`, `CategoryTheory.StreetOmegaPlusCat.restrict`
- `CategoryTheory.StreetOmegaPlusCat.CellSub`, `CategoryTheory.StreetOmegaPlusCat.cellSubCat`, `CategoryTheory.StreetOmegaPlusCat.instIsOmegaCatCellSub`
- `CategoryTheory.StreetOmegaPlusCat.TruncSub`, `CategoryTheory.StreetOmegaPlusCat.truncSubCat`, `CategoryTheory.StreetOmegaPlusCat.instIsStrictNCatTruncSub`, `CategoryTheory.StreetOmegaPlusCat.instIsOmegaCatTruncSub`
- `CategoryTheory.IsOmegaPlusFunctor`, `CategoryTheory.IsOmegaPlusFunctor.subtypeVal`, `CategoryTheory.IsOmegaPlusFunctor.codRestrict`, `CategoryTheory.IsOmegaPlusFunctor.of_bijective_inv`, `CategoryTheory.IsOmegaPlusFunctor.mapArrow`
- `CategoryTheory.StreetOmegaPlusFunctor`, `CategoryTheory.StreetOmegaPlusFunctor.levelFunctor`, `CategoryTheory.StreetOmegaPlusFunctor.ofFunctor`

**Sources**: [Street 1987](https://doi.org/10.1016/0022-4049(87)90137-x), *The algebra of oriented simplexes*; [Verity 2008](https://doi.org/10.1090/memo/0905), *Complicial sets characterising the simplicial nerves of strict ω-categories*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*


### Equivalence Between Single-Sorted Strict Two-Categories and Small Strict Bicategories

`PaperLib.CategoryTheory.OmegaCategory.TwoCatEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/OmegaCategory/TwoCatEquiv.lean) · 49 public theorems · 12 definitions · 947 lines

This module assembles the mutually inverse functors `CategoryTheory.strictTwoCatToStrictBicat` and `CategoryTheory.strictBicatToStrictTwoCat`, their unit and counit natural isomorphisms, and the categorical equivalence `CategoryTheory.strictTwoCatEquivStrictBicat` between `CategoryTheory.StrictNCat.{u} 2` and `CategoryTheory.StrictBicat.{u}`:

1. **Mutually Inverse Functors**:
- `CategoryTheory.strictTwoCatToStrictBicat : StrictNCat.{u} 2 ⥤ StrictBicat.{u}` sends each bundled single-sorted strict $2$-category `X` to `StrictBicat.of (StreetTwoCatObj X)` and each morphism `F : X ⟶ Y` to `StrictNCat.toStrictPseudofunctor F`.
- `CategoryTheory.strictBicatToStrictTwoCat : StrictBicat.{u} ⥤ StrictNCat.{u} 2` sends each small strict bicategory `B` to `strictBicatToStrictTwoCatObj B` on `TwoCellSigma B` and each strict pseudofunctor `F` to `TwoCellSigma.mapPseudofunctor F`.
2. **Unit and Counit Natural Isomorphisms and Equivalence**:
- `CategoryTheory.strictTwoCatUnitIso` identifies every single-sorted strict $2$-category `X` naturally with `TwoCellSigma (StreetTwoCatObj X)` by packaging each cell `x : X` with its $0$-dimensional and $1$-dimensional boundaries (`CategoryTheory.strictTwoCatUnitHom`, `CategoryTheory.strictTwoCatUnitInv`).
- `CategoryTheory.strictTwoCatCounitIso` identifies `StreetTwoCatObj` of `strictBicatToStrictTwoCatObj B` naturally with `B` via `eqToHom` boundary transport (`CategoryTheory.transportTwoCell`, `CategoryTheory.strictTwoCatCounitHom`, `CategoryTheory.strictTwoCatCounitInv`), yielding the categorical equivalence `CategoryTheory.strictTwoCatEquivStrictBicat : StrictNCat.{u} 2 ≌ StrictBicat.{u}`.

**Main declarations**

- `CategoryTheory.strictTwoCatToStrictBicat`, `CategoryTheory.strictBicatToStrictTwoCat`: canonical functors between `StrictNCat.{u} 2` and `StrictBicat.{u}`.
- `CategoryTheory.strictTwoCatUnitHom`, `CategoryTheory.strictTwoCatUnitInv`, `CategoryTheory.isOmegaPlusFunctor_strictTwoCatUnitInv`, `CategoryTheory.strictTwoCatUnitIsoComp`, `CategoryTheory.strictTwoCatUnitIso`: cellwise forward and inverse maps, $\omega^+$-functoriality, and naturality of the unit isomorphism.
- `CategoryTheory.transportTwoCell`, `CategoryTheory.strictTwoCatCounitHom`, `CategoryTheory.strictTwoCatCounitInv`, `CategoryTheory.strictTwoCatCounitIsoComp`, `CategoryTheory.strictTwoCatCounitIso`: endpoint-transport of $2$-cells and counit natural isomorphism.
- `CategoryTheory.strictTwoCatEquivStrictBicat`, `CategoryTheory.exists_nontrivial_strictTwoCatEquivStrictBicat`: equivalence of categories `StrictNCat.{u} 2 ≌ StrictBicat.{u}` and universe-polymorphic non-vacuity witness.

**Sources**: [Street 1987](https://doi.org/10.1016/0022-4049(87)90137-x), *The algebra of oriented simplexes*; [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*; [Bénabou 1967](https://doi.org/10.1007/bfb0074299), *Introduction to bicategories*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*


### The Monogenic $\omega^+$-Category $2_\omega$ and Coface Operations

`PaperLib.CategoryTheory.OmegaCategory.TwoOmega` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/OmegaCategory/TwoOmega.lean) · 88 public theorems · 12 definitions · 1,022 lines

This module develops the complete unbundled algebraic and coglobular theory of Ross Street's monogenic single-sorted $\omega^+$-category $2_\omega = (\{0, 1\} \times \mathbb{N}) \sqcup \{\top\}$ directly on `CategoryTheory.StreetOneCat` and `CategoryTheory.StreetOmegaPlusCat`:

1. **Carrier and Levelwise Operations**: The countable inductive carrier `CategoryTheory.TwoOmega`, its level-$n$ source, target, and unit-determined composition operations (`twoOmegaSrc`, `twoOmegaTgt`, `twoOmegaComp`), unary boundary absorption laws, and the composable-pair trichotomy (`twoOmega_composable_cases` and `twoOmegaSrc_eq_twoOmegaTgt_iff`).
2. **Single-Sorted $\omega^+$-Category Structures on `TwoOmega` and `ULift.{u} TwoOmega`**: Levelwise single-sorted $1$-categories `twoOmegaLevel`, pairwise strict $2$-category compatibility `isStreetTwoCat_twoOmegaLevel`, the single-sorted $\omega^+$-category `twoOmega`, exact characterizations of its $n$-cells and cellular locus (`isNCell_twoOmega_iff`, `isCell_twoOmega_iff`, `not_isOmegaCat_twoOmega`, `not_isStrictNCat_twoOmega`), and the universe-polymorphic lift `twoOmegaULift` on `ULift.{u} TwoOmega`.
3. **Evaluation Map, Dimension Comparison (`TwoOmega.above`), and Coface Operations**: The universal evaluation map `twoOmegaEval` into any `StreetOmegaPlusCat` and its levelwise $1$-functoriality (`isStreetOneFunctor_twoOmegaEval`), the strict dimension-comparison predicate `TwoOmega.above` with complete boundary and order rewrite APIs, the source and target coface maps `twoOmegaCofaceSrcMap` and `twoOmegaCofaceTgtMap`, evaluation-coface naturality (`twoOmegaEval_twoOmegaCofaceSrcMap`, `twoOmegaEval_twoOmegaCofaceTgtMap`), level-$n$ coface idempotence and absorption (`twoOmegaCofaceSrcMap_idem`, `twoOmegaCofaceTgtMap_src`, `twoOmegaCofaceTgtMap_idem`, `twoOmegaCofaceSrcMap_tgt`), and cross-level coglobular commutation (`twoOmegaCoface_comm_of_lt`).

**Main declarations**

- `CategoryTheory.TwoOmega`, `CategoryTheory.instNontrivialTwoOmega`, `CategoryTheory.twoOmegaSrc`, `CategoryTheory.twoOmegaTgt`, `CategoryTheory.twoOmegaComp`, `CategoryTheory.twoOmega_composable_cases`, `CategoryTheory.twoOmegaSrc_eq_twoOmegaTgt_iff`
- `CategoryTheory.twoOmegaLevel`, `CategoryTheory.isStreetTwoCat_twoOmegaLevel`, `CategoryTheory.twoOmega`, `CategoryTheory.isNCell_twoOmega_iff`, `CategoryTheory.isCell_twoOmega_iff`, `CategoryTheory.not_isOmegaCat_twoOmega`, `CategoryTheory.twoOmegaULiftLevel`, `CategoryTheory.twoOmegaULift`, `CategoryTheory.not_isOmegaCat_twoOmegaULift`
- `CategoryTheory.twoOmegaEval`, `CategoryTheory.isStreetOneFunctor_twoOmegaEval`, `CategoryTheory.TwoOmega.above`, `CategoryTheory.TwoOmega.le_of_above_eq_false`, `CategoryTheory.TwoOmega.lt_of_above_eq_true`, `CategoryTheory.TwoOmega.cases_of_above_eq_false`
- `CategoryTheory.twoOmegaCofaceSrcMap`, `CategoryTheory.twoOmegaCofaceTgtMap`, `CategoryTheory.twoOmegaEval_twoOmegaCofaceSrcMap`, `CategoryTheory.twoOmegaEval_twoOmegaCofaceTgtMap`, `CategoryTheory.twoOmegaCofaceSrcMap_idem`, `CategoryTheory.twoOmegaCofaceTgtMap_src`, `CategoryTheory.twoOmegaCofaceTgtMap_idem`, `CategoryTheory.twoOmegaCofaceSrcMap_tgt`, `CategoryTheory.twoOmegaCoface_comm_of_lt`

**Sources**: [Street 1987](https://doi.org/10.1016/0022-4049(87)90137-x), *The algebra of oriented simplexes*; [Verity 2008](https://doi.org/10.1090/memo/0905), *Complicial sets characterising the simplicial nerves of strict ω-categories*


