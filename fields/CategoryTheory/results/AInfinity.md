# A Infinity

Area `PaperLib.CategoryTheory.AInfinity` of DeepMind's PaperLib: 12 modules, 368 public theorems, 105 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Biadjunction` | 58 | `A∞` Quasi-Equivalences and Pseudofunctor Biadjunctions |
| `DGUnitallyPositive` | 16 | Unitally Positive Minimal Models of Unital DG Algebras |
| `Formality` | 14 | Categorical Formality, Minimal-Model Characterization, and Non-Formal Witnesses |
| `Homotopy` | 28 | Keller--Lyubashenko Homotopies of Parallel A-infinity Functors |
| `Iso` | 27 | Isomorphisms of A-Infinity Functors and Inverse Construction |
| `Minimal` | 28 | Minimal A-Infinity Categories, Whitehead Rigidity, and Strict Cohomology Categories |
| `QuasiEquivalence` | 19 | Cohomological Functor Unitality, Homotopy-Category Functoriality, and Two-Out-Of-Three |
| `SingleObj` | 40 | Full Single-Object Equivalence for General `A∞` Morphisms and `A∞` Functors |
| `Transfer` | 8 | Categorical Homological Perturbation Retraction and Transfer Homotopy |
| `Transformation` | 34 | Path-Compatible Twisted Coderivations and Reduced Natural Transformations |
| `Unital` | 45 | Strict and Cohomological Unitality and Permanence for `A∞` Categories and Functors |
| `UnitallyPositive` | 51 | Unital Homological Transfer and Unitally Positive Subalgebras |

### `A∞` Quasi-Equivalences and Pseudofunctor Biadjunctions

`PaperLib.CategoryTheory.AInfinity.Biadjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/AInfinity/Biadjunction.lean) · 58 public theorems · 16 definitions · 1,342 lines

This module develops Hom-cohomology functoriality, transport, and two-out-of-three closure for `A∞` functors and strict `A∞` functors, together with pseudofunctor coherence modifications, local-equivalence and biequivalence criteria for biadjunctions, and locally discrete homotopy-category biadjunctions induced by `A∞` quasi-equivalences.

**Main declarations**

- `homCohomologyMap_id`, `homCohomologyMap_comp`, `strictFunctor_homCohomologyMap_mk`, `strictFunctor_comp_homCohomologyMap`, `strictFunctor_totalHom_isQuasiIso_iff`, `homCohomEquiv`, `strictFunctorHomCohomEquiv`, `strictFunctor_quasiEquiv_homCohomIso`.
- `postcompHomCohomology`, `precompHomCohomology`, `homCohomologyEquivOfIso`, `quasiFullyFaithful_twoOfThree_left`, `quasiFullyFaithful_twoOfThree_right_of_surjective`, `quasiFullyFaithful_twoOfThree_right_of_quasiEquiv`, `quasiEquivalence_twoOfThree_left`, `quasiEquivalence_twoOfThree_right`, `strictFunctor_quasiEquivalence_comp`, `strictFunctor_quasiEquivalence_twoOfThree_left`, `strictFunctor_quasiEquivalence_twoOfThree_right`.
- `compIdInvCompHomIso`, `compIdHomCompInvIso`, `compAssocInvCompHomIso`, `compAssocHomCompInvIso`, `pseudofunctor_compIdAssocInv_coherence`, `biadjunctionMapFunctorCompHomEquivIso`, `biadjunction_isLocalEquivalence_left_iff`, `biadjunction_isLocalEquivalence_right_iff`, `biadjunction_unitApp_iso_biequivCriterion`, `biadjunction_isBiequivalence_left_iff_right`.
- `functor_toPseudofunctor_isBiequivalence_iff`, `homotopyBiadjunctionOfQuasiEquiv`, `aInfinityQuasiEquiv_homotopyBiadjunction`, `isQuasiEquivalence_iff_homotopyBiadjunction_criterion`, `isQuasiEquivalence_iff_exists_homotopyBiadjunction`.

**Sources**: [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Keller 1999](https://doi.org/10.48550/arxiv.math/9910179), *Introduction to A-infinity algebras and modules*; [Keller 2006](https://doi.org/10.1090/conm/406/07654), *A-infinity algebras, modules and functor categories*; [Lefèvre-Hasegawa 2003](https://doi.org/10.48550/arxiv.math/0310337), *Sur les A-infini catégories*


### Unitally Positive Minimal Models of Unital DG Algebras

`PaperLib.CategoryTheory.AInfinity.DGUnitallyPositive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/AInfinity/DGUnitallyPositive.lean) · 16 public theorems · 7 definitions · 445 lines

Comparison between differential graded cohomology and underlying `A∞` cohomology for unital DG algebras, construction of unitally positive minimal models `K · 1 ⊕ H^{>0}(A)` over a field, quasi-isomorphism invariance of unitally positive minimal models, and nontrivial plus hypothesis-sharpness witnesses.

**Main declarations**

- `TauCeti.IsDGAlgebra.coe_mem_aInfinity_cycles`, `cohomologyEquivAInfinity`, `isHomogeneous_cohomologyEquivAInfinity`, `nontrivial_cohomology_iff_aInfinity`.
- `TauCeti.DGAlgHom.cohomologyEquivAInfinity_cohomologyMap`, `isQuasiIso_toAInfinityHom_iff_bijective_cohomologyMap`.
- `TauCeti.IsDGAlgebra.unitalMinimalModel`, `unitallyPositiveMinimalModel`, `isMinimal_unitallyPositiveMinimalModel`, `strictUnit_unitallyPositiveMinimalModel`, `nontrivial_cohomology_of_quasiIso`.
- `TauCeti.IsDGAlgebra.unitallyPositiveEquivOfQuasiIso`, `isStrictlyUnital_unitallyPositiveEquivOfQuasiIso`, `isIso_unitallyPositiveEquivOfQuasiIso`, `coe_linearPart_unitallyPositiveEquivOfQuasiIso`.
- `TauCeti.IsDGAlgebra.exists_nontrivial_unitallyPositiveMinimalModel`, `exists_nontrivial_acyclic_unital_dgAlgebra`.

**Literature-linked results**

- *theorem, exact match* — Cohomology identification between DG and A-infinity structures, unital minimal model, unitally positive minimal model, and induced isomorphism from a DG quasi-isomorphism. (4 declarations; Kadeishvili 1980; Keller 1999; Lefèvre-Hasegawa 2003)
- *theorem, exact match* — Minimality, strict unitality, and quasi-isomorphism invariance of unitally positive minimal models of unital DG algebras. (4 declarations; Kadeishvili 1980; Keller 1999; Lefèvre-Hasegawa 2003)

**Sources**: [Seidel 2008](https://doi.org/10.4171/063), *Fukaya Categories and Picard–Lefschetz Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Kadeishvili 1980](https://doi.org/10.1070/rm1980v035n03abeh001842), *On the homology theory of fibre spaces*; [Keller 1999](https://doi.org/10.48550/arxiv.math/9910179), *Introduction to A-infinity algebras and modules*; [Lefèvre-Hasegawa 2003](https://doi.org/10.48550/arxiv.math/0310337), *Sur les A-infini catégories*


### Categorical Formality, Minimal-Model Characterization, and Non-Formal Witnesses

`PaperLib.CategoryTheory.AInfinity.Formality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/AInfinity/Formality.lean) · 14 public theorems · 5 definitions · 517 lines

This module develops categorical formality `PaperLib.AInfinityCategory.IsCategoricallyFormal` for uncurved nonunital `A∞` categories over commutative rings, proves minimal formality criteria, reflection along quasi-fully faithful bijective-on-objects `A∞` functors, Kadeishvili's minimal-model characterization over fields, compatibility with single-object `A∞` categories, and an explicit minimal strictly unital non-formal witness:

1. **Categorical formality, minimal criterion, reflection, and Kadeishvili characterization**: `IsCategoricallyFormal 𝒞` asks for a quasi-fully faithful `A∞` functor `ℱ : 𝒞 ⟶ 𝒞.cohomologyCategory` with bijective object map. Every minimal `A∞` category with `m n = 0` for `n ≥ 3` (including `𝒟.cohomologyCategory` and any DG category with zero differential) is categorically formal via a strict `A∞` isomorphism; a general minimal `A∞` category is categorically formal iff `A∞`-isomorphic to `𝒞.cohomologyCategory`; categorical formality is reflected along quasi-fully faithful bijective-on-objects `A∞` functors; and over a field `K`, `IsCategoricallyFormal 𝒞 ↔ IsCategoricallyFormal 𝒞.minimalModel ↔ ∃ ℱ : AInfinityFunctor 𝒞.minimalModel 𝒞.cohomologyCategory, ℱ.IsIso`.
2. **Single-object compatibility and non-formal witness**: `IsCategoricallyFormal (AInfinitySingleObj.aInfinityCategory 𝒜) ↔ 𝒜.IsFormal`, and over any nontrivial commutative ring `R` with `[Invertible (2 : R)]`, the single-object category of the single-walk quartic loop deformation on the affine `D₄` zigzag algebra provides a minimal, strictly unital `A∞` category which is not categorically formal while its `cohomologyCategory` is minimal, strictly unital, and categorically formal.

**Main definitions**

- `PaperLib.AInfinityCategory.IsCategoricallyFormal`: categorical formality predicate for uncurved nonunital `A∞` categories.
- `PaperLib.AInfinityCategory.IsMinimal.toCohomologyStrictFunctor`: canonical strict `A∞` isomorphism `𝒞 ⟶ 𝒞.cohomologyCategory` for minimal `𝒞` with `m n = 0` (`n ≥ 3`).

**Main results**

- `PaperLib.AInfinityCategory.isCategoricallyFormal_def`, `PaperLib.AInfinityCategory.IsMinimal.toCohomologyStrictFunctor_obj`, `PaperLib.AInfinityCategory.IsMinimal.homInclusion_toCohomologyStrictFunctor_map_apply`, `PaperLib.AInfinityCategory.IsMinimal.isIso_toCohomologyStrictFunctor`, `PaperLib.AInfinityCategory.IsMinimal.isCategoricallyFormal_of_m_eq_zero`, `PaperLib.AInfinityCategory.IsMinimal.isCategoricallyFormal_iff_exists_isIso`: unfolding characterization and minimal formality criteria.
- `PaperLib.AInfinityCategory.isCategoricallyFormal_cohomologyCategory`, `PaperLib.DGCategory.isCategoricallyFormal_toAInfinityCategory_of_dgDifferential_eq_zero`, `PaperLib.AInfinityCategory.IsCategoricallyFormal.of_isQuasiFullyFaithful_of_bijective`, `PaperLib.AInfinityCategory.isCategoricallyFormal_iff_of_isIso`: formality of cohomology categories and zero-differential DG categories, reflection, and isomorphism invariance.
- `PaperLib.AInfinityCategory.isCategoricallyFormal_iff_minimalModel`, `PaperLib.AInfinityCategory.isCategoricallyFormal_iff_exists_minimalModel_isIso`: Kadeishvili characterization of categorical formality over a field.
- `PaperLib.AInfinitySingleObj.isCategoricallyFormal_aInfinityCategory_iff`, `PaperLib.AInfinityCategory.exists_minimal_strictlyUnital_not_isCategoricallyFormal`: single-object formality equivalence and non-formal minimal strictly unital witness.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; Riehl 2017, *Category theory in context*


### Keller--Lyubashenko Homotopies of Parallel A-infinity Functors

`PaperLib.CategoryTheory.AInfinity.Homotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/AInfinity/Homotopy.lean) · 28 public theorems · 15 definitions · 887 lines

Let `ℬ` and `𝒞` be nonunital `A∞` categories over a commutative ring `R`, and let `ℱ 𝒢 : ℬ ⟶ 𝒞` be parallel `A∞` functors sharing an equality of object maps `hobj : ℱ.obj = 𝒢.obj`. Building on `PaperLib.CategoryTheory.AInfinity.Transformation`, a **functor homotopy** `H : ℱ ⇒ 𝒢` along `hobj` (`TauCeti.AInfinityFunctor.Homotopy`) is a Keller--Lyubashenko homotopy between the total `A∞` morphisms `ℱ.toAInfinityHom` and `ℱ.toTargetHom hobj` whose suspended Taylor map is word-path-compatible along `InducedQuiver.mk`.

**Main declarations**

- `TauCeti.AInfinityFunctor.Homotopy`: Keller--Lyubashenko homotopies between parallel `A∞` functors along `hobj : ℱ.obj = 𝒢.obj`.
- `TauCeti.AInfinityFunctor.Homotopy.equivCochains`: equivalence between `ℱ.Homotopy hobj` and degree-`(-1)` path-compatible reduced natural transformations bounding `barMapSubBarMapCochain`.
- `TauCeti.AInfinityFunctor.Homotopy.homComponent`, `TauCeti.AInfinityFunctor.Homotopy.homComponent_mem`, `TauCeti.AInfinityFunctor.Homotopy.map_sub_transportHom_map`: unary Hom component of degree `-1` and chain-homotopy identity `ℱ₁(f) - 𝒢₁(f) = d(H₁ f) + H₁(d f)`.
- `TauCeti.AInfinityFunctor.Homotopy.refl`, `TauCeti.AInfinityFunctor.Homotopy.ofEq`, `TauCeti.AInfinityFunctor.Homotopy.compLeft`, `TauCeti.AInfinityFunctor.Homotopy.compRight`: reflexive homotopies and pre- and post-whiskering with `A∞` functors.
- `TauCeti.AInfinityFunctor.Homotopy.homCohomologyMap_heq`, `TauCeti.AInfinityFunctor.Homotopy.homClassMap_heq`, `TauCeti.AInfinityFunctor.Homotopy.isQuasiFullyFaithful_iff`, `TauCeti.AInfinityFunctor.Homotopy.isUnital_iff`, `TauCeti.AInfinityFunctor.Homotopy.isQuasiEquivalence_iff`, `TauCeti.AInfinityFunctor.Homotopy.mapHomotopyCategory_eq`, `TauCeti.AInfinityFunctor.Homotopy.mapHomotopyCategoryIso`: cohomological and `H⁰` invariance.

**Literature-linked results**

- *theorem, exact match* — Homotopies between parallel A-infinity functors sharing an object map, Taylor components, cochain equivalence, and whiskering operations. (7 declarations; Lyubashenko 2002; Lefèvre-Hasegawa 2003; Keller 1999)
- *theorem, exact match* — Word-path compatibility, homogeneity, and chain-homotopy relation on first-order Hom components for parallel A-infinity functor homotopies. (4 declarations; Lyubashenko 2002; Lefèvre-Hasegawa 2003)

**Sources**: [Seidel 2008](https://doi.org/10.4171/063), *Fukaya Categories and Picard–Lefschetz Theory*; [Lyubashenko 2002](https://doi.org/10.48550/arxiv.math/0210047), *Category of A_infinity-categories*; [Lefèvre-Hasegawa 2003](https://doi.org/10.48550/arxiv.math/0310337), *Sur les A-infini catégories*; [Keller 1999](https://doi.org/10.48550/arxiv.math/9910179), *Introduction to A-infinity algebras and modules*


### Isomorphisms of A-Infinity Functors and Inverse Construction

`PaperLib.CategoryTheory.AInfinity.Iso` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/AInfinity/Iso.lean) · 27 public theorems · 6 definitions · 885 lines

This module characterizes invertible `A∞` functors between uncurved nonunital `A∞` categories over commutative rings and constructs their unique two-sided inverses:

1. **Isomorphisms of `A∞` functors**: `AInfinityFunctor.IsIso` defines two-sided invertibility in the category of `A∞` categories and `A∞` functors. Isomorphisms contain identities, are closed under composition, satisfy two-out-of-three cancellation, have bijective object and unary Hom maps, are quasi-fully faithful, and are quasi-equivalences whenever the target is cohomologically unital.
2. **Word-path compatibility of inverse bar maps and `AInfinityFunctor.inverse`**: given an `A∞` functor `ℱ : ℬ ⟶ 𝒞` whose object map `ℱ.obj` and unary Hom maps `ℱ.map X Y` are bijective, `AInfinityHom.isWordPathCompatible_taylor_inverse` proves that the inverse bar-coalgebra morphism of the induced total `A∞` morphism preserves composable and non-composable word spans along `(Equiv.ofBijective ℱ.obj hobj).symm`. Factoring through the induced category constructs the unique two-sided inverse `AInfinityFunctor.inverse`, yielding `AInfinityFunctor.isIso_iff : ℱ.IsIso ↔ Function.Bijective ℱ.obj ∧ ∀ X Y, Function.Bijective (ℱ.map X Y)` alongside `AInfinityStrictFunctor.inverse`, composition compatibility `AInfinityStrictFunctor.toAInfinityFunctor_comp`, and a sharpness witness over any `[Nontrivial R]` separating Hom-wise bijectivity and quasi-full faithfulness from `IsIso`.

**Main declarations**

- `TauCeti.AInfinityFunctor.IsIso`, `TauCeti.AInfinityFunctor.isIso_def`, `TauCeti.AInfinityFunctor.isIso_id`, `TauCeti.AInfinityFunctor.IsIso.comp`, `TauCeti.AInfinityFunctor.IsIso.of_postcomp`, `TauCeti.AInfinityFunctor.IsIso.of_precomp`, `TauCeti.AInfinityFunctor.IsIso.obj_bijective`, `TauCeti.AInfinityFunctor.IsIso.map_bijective`, `TauCeti.AInfinityFunctor.IsIso.isQuasiFullyFaithful`, `TauCeti.AInfinityFunctor.IsIso.isQuasiEquivalence`
- `TauCeti.AInfinityHom.barMap_inverse_mem_composableWords`, `TauCeti.AInfinityHom.barMap_inverse_mem_nonComposableWords`, `TauCeti.AInfinityHom.isWordPathCompatible_taylor_inverse`
- `TauCeti.AInfinityFunctor.inverse`, `TauCeti.AInfinityFunctor.inverse_obj`, `TauCeti.AInfinityFunctor.homInclusion_inverse_map_apply`, `TauCeti.AInfinityFunctor.inverse_map`, `TauCeti.AInfinityFunctor.inverse_comp_cancel`, `TauCeti.AInfinityFunctor.comp_inverse_cancel`, `TauCeti.AInfinityFunctor.eq_inverse_of_comp_eq_id_left`, `TauCeti.AInfinityFunctor.eq_inverse_of_comp_eq_id_right`, `TauCeti.AInfinityFunctor.isIso_iff`
- `TauCeti.AInfinityStrictFunctor.toAInfinityFunctor_comp`, `TauCeti.AInfinityStrictFunctor.inverse`, `TauCeti.AInfinityStrictFunctor.inverse_obj`, `TauCeti.AInfinityStrictFunctor.inverse_comp_cancel`, `TauCeti.AInfinityStrictFunctor.comp_inverse_cancel`, `TauCeti.AInfinityStrictFunctor.isIso_toAInfinityFunctor_iff`, `TauCeti.AInfinityStrictFunctor.toAInfinityFunctor_inverse`, `TauCeti.AInfinityFunctor.exists_map_bijective_and_isQuasiFullyFaithful_and_not_isIso`

**Literature-linked results**

- *theorem, exact match* — Isomorphism predicate and unique two-sided inverse construction for general and strict A-infinity functors. (3 declarations; Lefèvre-Hasegawa 2003; Lyubashenko 2002; Keller 1999)
- *theorem, exact match* — Characterization of A-infinity functor isomorphisms via object bijectivity and bijectivity of linear Hom components, with two-sided inverse cancellation. (6 declarations; Lefèvre-Hasegawa 2003; Lyubashenko 2002)

**Sources**: [Seidel 2008](https://doi.org/10.4171/063), *Fukaya Categories and Picard–Lefschetz Theory*; [Lefèvre-Hasegawa 2003](https://doi.org/10.48550/arxiv.math/0310337), *Sur les A-infini catégories*; [Lyubashenko 2002](https://doi.org/10.48550/arxiv.math/0210047), *Category of A_infinity-categories*; [Keller 1999](https://doi.org/10.48550/arxiv.math/9910179), *Introduction to A-infinity algebras and modules*


### Minimal A-Infinity Categories, Whitehead Rigidity, and Strict Cohomology Categories

`PaperLib.CategoryTheory.AInfinity.Minimal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/AInfinity/Minimal.lean) · 28 public theorems · 7 definitions · 863 lines

This module develops minimal `A∞` categories (`m₁ = 0`), proves the categorical Whitehead rigidity theorem between minimal `A∞` categories, and constructs the covariant functor of strict cohomology `A∞` categories `𝒞.cohomologyCategory`:

1. **Minimal `A∞` categories and categorical Whitehead rigidity**: characterizes `𝒞.IsMinimal` via vanishing of every `𝒞.homDifferential X Y` and minimality of every `𝒞.homAlgebra X Y`, proves strict chain-level associativity of `𝒞.comp` (even when `m₃ ≠ 0`) and strict multiplicativity of `ℱ.map` between minimal `A∞` categories, identifies quasi-full faithfulness between minimal `A∞` categories with Hom-wise bijectivity of `ℱ.map`, and deduces `AInfinityFunctor.isIso_iff_isQuasiFullyFaithful_and_obj_bijective`.
2. **Strict cohomology `A∞` category `𝒞.cohomologyCategory` and functoriality**: equips `TotalHom R 𝒞.CohomologyQuiver` with Keller-ordered binary cohomology composition `[g] ∘ [f] := [g ∘ f]` and zero differential as a graded nonunital differential graded algebra, packaging `𝒞.cohomologyCategory : AInfinityCategory R 𝒞.CohomologyQuiver` with `m 1 = 0`, `[g] ∘ [f] = [g ∘ f]`, and `m n = 0` for `n ≥ 3`. Cohomological units of `𝒞` descend to a `StrictUnit` on `𝒞.cohomologyCategory`, and every `A∞` functor `ℱ : ℬ ⟶ 𝒞` induces a covariant strict functor `ℱ.mapCohomologyCategory : ℬ.cohomologyCategory ⟶ 𝒞.cohomologyCategory` which is an `A∞` isomorphism whenever `ℱ` is quasi-fully faithful and bijective on objects.

**Main declarations**

- `TauCeti.AInfinityCategory.isMinimal_iff_homDifferential_eq_zero`, `TauCeti.AInfinityCategory.isMinimal_iff_forall_homAlgebra_isMinimal`, `TauCeti.AInfinityCategory.IsMinimal.homDifferential_eq_zero`, `TauCeti.AInfinityCategory.IsMinimal.homDifferential_apply_eq_zero`, `TauCeti.AInfinityCategory.IsMinimal.isMinimal_homAlgebra`, `TauCeti.AInfinityCategory.IsMinimal.comp_assoc`, `TauCeti.AInfinityCategory.IsMinimal.induced`, `TauCeti.AInfinitySingleObj.isMinimal_aInfinityCategory_iff`, `TauCeti.DGCategory.isMinimal_toAInfinityCategory_iff`, `TauCeti.AInfinityCategory.exists_isMinimal_and_not_isMinimal_nontrivial`
- `TauCeti.AInfinityFunctor.map_comp_of_isMinimal`, `TauCeti.AInfinityFunctor.isQuasiFullyFaithful_iff_map_bijective_of_isMinimal`, `TauCeti.AInfinityFunctor.isIso_iff_isQuasiFullyFaithful_and_obj_bijective`, `TauCeti.AInfinityFunctor.IsQuasiFullyFaithful.isIso_of_isMinimal`
- `TauCeti.AInfinityCategory.cohomologyCategory`, `TauCeti.AInfinityCategory.homDifferential_cohomologyCategory`, `TauCeti.AInfinityCategory.isMinimal_cohomologyCategory`, `TauCeti.AInfinityCategory.cohomologyCategory_comp_cohomologyClass`, `TauCeti.AInfinityCategory.cohomologyCategory_m_of_three_le`, `TauCeti.AInfinityCategory.cohomologyCategory_m_add_three`, `TauCeti.AInfinityCategory.cohomologyCategory_m_eq_zero_of_ne_two`, `TauCeti.AInfinityCategory.CohomologicalUnits.strictUnit_cohomologyCategory`, `TauCeti.AInfinityCategory.CohomologicallyUnital.strictlyUnital_cohomologyCategory`
- `TauCeti.AInfinityFunctor.mapCohomologyCategory`, `TauCeti.AInfinityFunctor.mapCohomologyCategory_obj`, `TauCeti.AInfinityFunctor.homInclusion_mapCohomologyCategory_map_cohomologyClass`, `TauCeti.AInfinityFunctor.mapCohomologyCategory_id`, `TauCeti.AInfinityFunctor.mapCohomologyCategory_comp`, `TauCeti.AInfinityFunctor.IsQuasiFullyFaithful.mapCohomologyCategory_map_bijective`, `TauCeti.AInfinityFunctor.IsQuasiFullyFaithful.isIso_mapCohomologyCategory`

**Literature-linked results**

- *theorem, exact match* — Strict cohomology category H*(C) of an A-infinity category and its induced functor on cohomology. (2 declarations; Kadeishvili 1980; Lefèvre-Hasegawa 2003; Seidel 2008)
- *theorem, exact match* — Whitehead rigidity for minimal A-infinity categories: a quasi-fully faithful A-infinity functor with bijective object map between minimal A-infinity categories is an isomorphism. (6 declarations; Lefèvre-Hasegawa 2003; Keller 1999; Seidel 2008)

**Sources**: [Seidel 2008](https://doi.org/10.4171/063), *Fukaya Categories and Picard–Lefschetz Theory*; [Kadeishvili 1980](https://doi.org/10.1070/rm1980v035n03abeh001842), *On the homology theory of fibre spaces*; [Lefèvre-Hasegawa 2003](https://doi.org/10.48550/arxiv.math/0310337), *Sur les A-infini catégories*; [Keller 1999](https://doi.org/10.48550/arxiv.math/9910179), *Introduction to A-infinity algebras and modules*


### Cohomological Functor Unitality, Homotopy-Category Functoriality, and Two-Out-Of-Three

`PaperLib.CategoryTheory.AInfinity.QuasiEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/AInfinity/QuasiEquivalence.lean) · 19 public theorems · 2 definitions · 564 lines

This module establishes composition and cancellation laws for cohomologically unital `A∞` functors, strict covariant functoriality of `H⁰(-)` and Hom cohomology maps on composite `A∞` functors, and two-out-of-three properties for quasi-fully faithful `A∞` functors and quasi-equivalences, together with a sharpness witness separating strict `A∞` functors from cohomologically unital ones. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.AInfinityFunctor.mapHomotopyCategoryCompIso`: canonical natural isomorphism witnessing functoriality of `H⁰(-)` on composite unital `A∞` functors.

**Main results**

- `PaperLib.CategoryTheory.AInfinityFunctor.IsUnital.comp`, `PaperLib.CategoryTheory.AInfinityFunctor.IsUnital.of_comp_of_surjective`, `PaperLib.CategoryTheory.AInfinityFunctor.IsUnital.of_comp_of_isQuasiFullyFaithful`, `PaperLib.CategoryTheory.AInfinityFunctor.exists_strictFunctor_not_isUnital_nontrivial`: composition and cancellation laws for cohomological unitality of `A∞` functors, plus a non-unital strict functor witness between strictly unital `A∞` categories over any nontrivial commutative ring.
- `PaperLib.CategoryTheory.AInfinityFunctor.homClassMap_id`, `PaperLib.CategoryTheory.AInfinityFunctor.homClassMap_id_apply`, `PaperLib.CategoryTheory.AInfinityFunctor.homClassMap_comp`, `PaperLib.CategoryTheory.AInfinityFunctor.homClassMap_comp_apply`, `PaperLib.CategoryTheory.AInfinityFunctor.homCohomologyMap_id`, `PaperLib.CategoryTheory.AInfinityFunctor.homCohomologyMap_id_apply`, `PaperLib.CategoryTheory.AInfinityFunctor.homCohomologyMap_comp`, `PaperLib.CategoryTheory.AInfinityFunctor.homCohomologyMap_comp_apply`, `PaperLib.CategoryTheory.AInfinityFunctor.mapHomotopyCategory_comp`, `PaperLib.CategoryTheory.AInfinityFunctor.mapHomotopyCategoryCompIso_hom_app`, `PaperLib.CategoryTheory.AInfinityFunctor.mapHomotopyCategoryCompIso_inv_app`: strict covariant functoriality of Hom cohomology maps and the homotopy-category functor `H⁰(-)`.
- `PaperLib.CategoryTheory.AInfinityFunctor.IsQuasiFullyFaithful.of_comp_left`, `PaperLib.CategoryTheory.AInfinityFunctor.IsQuasiFullyFaithful.of_comp_right_of_surjective`, `PaperLib.CategoryTheory.AInfinityFunctor.IsQuasiEquivalence.of_comp_left`, `PaperLib.CategoryTheory.AInfinityFunctor.IsQuasiEquivalence.of_comp_right`: two-out-of-three properties for quasi-fully faithful `A∞` functors and quasi-equivalences.

**Sources**: Riehl 2017, *Category theory in context*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of $\infty$-Category Theory*


### Full Single-Object Equivalence for General `A∞` Morphisms and `A∞` Functors

`PaperLib.CategoryTheory.AInfinity.SingleObj` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/AInfinity/SingleObj.lean) · 40 public theorems · 8 definitions · 765 lines

This module establishes the full equivalence between general `A∞` morphisms of uncurved `A∞` algebras and `A∞` functors between their single-object `A∞` categories, together with compatibility for identities, compositions, strict morphisms, cohomological units, quasi-fully faithful functors, quasi-equivalences, strictly unital and cohomologically unital morphisms, and non-strict functor witnesses.

**Main declarations**

- `TauCeti.AInfinitySingleObj.inducedTotalHomEquiv`, `TauCeti.AInfinitySingleObj.toInducedStrictHom`, `TauCeti.AInfinitySingleObj.fromInducedStrictHom`: degree-preserving linear equivalence and mutually inverse strict `A∞` algebra isomorphisms between `ℬ` and the total `A∞` algebra of `(aInfinityCategory ℬ).induced σ` along any object map `σ`.
- `TauCeti.AInfinityHom.toFunctor`, `TauCeti.AInfinityFunctor.toAInfinityHomSingleObj`, `TauCeti.AInfinityHom.functorEquiv`, `TauCeti.AInfinityFunctor.ext_singleObj`: canonical bijection `AInfinityHom 𝒜 ℬ ≃ AInfinityFunctor (aInfinityCategory 𝒜) (aInfinityCategory ℬ)` and componentwise extensionality on single-object categories.
- `TauCeti.AInfinityHom.toFunctor_id`, `TauCeti.AInfinityHom.toFunctor_comp`, `TauCeti.AInfinityStrictHom.toStrictFunctor_toAInfinityFunctor`: compatibility with identities, compositions, and strict functors.
- `TauCeti.AInfinitySingleObj.cohomologicalUnits`, `TauCeti.AInfinitySingleObj.algebraCohomologicalUnit`, `TauCeti.AInfinitySingleObj.cohomologicallyUnital_aInfinityCategory_iff`: identification of cohomological units on `𝒜` and `aInfinityCategory 𝒜`.
- `TauCeti.AInfinityHom.isQuasiFullyFaithful_toFunctor_iff`, `TauCeti.AInfinityHom.isQuasiEquivalence_toFunctor_iff`, `TauCeti.AInfinityHom.isStrictlyUnital_toFunctor_iff`, `TauCeti.AInfinityHom.isUnital_toFunctor_iff`: equivalence of quasi-isomorphisms with quasi-fully faithful functors (and quasi-equivalences when cohomologically unital) and of strict/cohomological unitality.
- `TauCeti.AInfinitySingleObj.exists_functor_not_strict_nontrivial`: non-vacuity witness exhibiting a non-strict `A∞` functor between single-object `A∞` categories over any nontrivial commutative ring.

**Literature-linked results**

- *theorem, exact match* — Bijective equivalence identifying A-infinity algebra morphisms with A-infinity functors between single-object A-infinity categories. (3 declarations; Stasheff 1963; Keller 1999; Lefèvre-Hasegawa 2003)
- *theorem, exact match* — Mutual inverse cancellation between total-hom strict morphisms and single-object A-infinity category morphisms. (2 declarations; Keller 1999; Lefèvre-Hasegawa 2003)

**Sources**: [Seidel 2008](https://doi.org/10.4171/063), *Fukaya Categories and Picard–Lefschetz Theory*; [Stasheff 1963](https://doi.org/10.2307/1993608), *Homotopy Associativity of H-Spaces. I*; [Keller 1999](https://doi.org/10.48550/arxiv.math/9910179), *Introduction to A-infinity algebras and modules*; [Lefèvre-Hasegawa 2003](https://doi.org/10.48550/arxiv.math/0310337), *Sur les A-infini catégories*


### Categorical Homological Perturbation Retraction and Transfer Homotopy

`PaperLib.CategoryTheory.AInfinity.Transfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/AInfinity/Transfer.lean) · 8 public theorems · 7 definitions · 688 lines

Let `𝒞` be an `A∞` category on a graded linear quiver `C` over a commutative ring `R`, let `e : D ≃ C` be a bijection of objects, and let `c = (i, p, h)` be a homogeneous special contraction of `(TotalHom R C, m₁)` onto `(TotalHom R D, d_D)` which is compatible with the Hom modules along `e`. Homological perturbation transfers the `A∞` category structure to `𝒞.transfer e c …` on `D` together with the extending functor `ℐ = 𝒞.transferInclusion e c …` and projection functor `𝒫 = 𝒞.transferProjection e c …`.

**Main definitions**

- `PaperLib.AInfinityCategory.transferFunctorHomotopy`: categorical transfer homotopy `id_𝒞 ⇒ ℐ ∘ 𝒫` induced by the perturbed tensor-trick homotopy `K - K X K`.
- `PaperLib.AInfinityCategory.minimalModelFunctorHomotopy`: specialization of the categorical transfer homotopy to Kadeishvili's minimal model over a field.

**Main results**

- `PaperLib.AInfinityCategory.isWordPathCompatible_taylor_transferHomotopy`: word-path-compatibility of the perturbed tensor-trick homotopy `K - K X K`.
- `PaperLib.AInfinityCategory.transferProjection_comp_transferInclusion`: strict categorical retraction `𝒫 ∘ ℐ = id`.
- `PaperLib.AInfinityCategory.id_obj_eq_transferInclusion_comp_transferProjection_obj`: equality of object maps between `id_𝒞` and `ℐ ∘ 𝒫`.
- `PaperLib.AInfinityCategory.homInclusion_homComponent_transferFunctorHomotopy`: unary identification of `transferFunctorHomotopy` with `c.homotopy`.
- `PaperLib.AInfinityCategory.minimalModelProjection_comp_minimalModelInclusion`, `PaperLib.AInfinityCategory.id_obj_eq_minimalModelInclusion_comp_minimalModelProjection_obj`, `PaperLib.AInfinityCategory.homComponent_minimalModelFunctorHomotopy`: minimal-model retraction, object equality, and unary homotopy identification over a field.
- `PaperLib.AInfinityFunctor.exists_ne_and_nonempty_homotopy`: witness of distinct parallel `A∞` functors connected by a functor homotopy over any nontrivial commutative ring.

**Literature-linked results**

- *theorem, exact match* — A-infinity functor homotopy witnessing the homological perturbation transfer and Kadeishvili minimal-model deformation retraction. (2 declarations; Kadeishvili 1980; Markl 2004; Lefèvre-Hasegawa 2003)
- *theorem, exact match* — Strict retraction p o i = id for transferred and minimal-model A-infinity categories together with path-compatible homotopy witnessing i o p ~ id. (8 declarations; Kadeishvili 1980; Markl 2004; Lefèvre-Hasegawa 2003)

**Sources**: [Seidel 2008](https://doi.org/10.4171/063), *Fukaya Categories and Picard–Lefschetz Theory*; [Kadeishvili 1980](https://doi.org/10.1070/rm1980v035n03abeh001842), *On the homology theory of fibre spaces*; [Markl 2004](https://doi.org/10.48550/arxiv.math/0401007), *Transferring A_∞ (strongly homotopy associative) structures*; [Lefèvre-Hasegawa 2003](https://doi.org/10.48550/arxiv.math/0310337), *Sur les A-infini catégories*


### Path-Compatible Twisted Coderivations and Reduced Natural Transformations

`PaperLib.CategoryTheory.AInfinity.Transformation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/AInfinity/Transformation.lean) · 34 public theorems · 10 definitions · 968 lines

Let `ℬ` and `𝒞` be nonunital `A∞` categories over a commutative ring `R`, and let `ℱ 𝒢 : ℬ ⟶ 𝒞` be parallel `A∞` functors sharing an equality of object maps `hobj : ℱ.obj = 𝒢.obj`. After transporting `𝒢.toAInfinityHom` along `hobj` via `TauCeti.AInfinityFunctor.toTargetHom`, both functors are represented by path-compatible `A∞` morphisms from `ℬ.toAInfinityAlgebra` into the common induced total algebra `(𝒞.induced ℱ.obj).toAInfinityAlgebra`, without any injectivity hypothesis on `ℱ.obj`.

**Main declarations**

- `TauCeti.ReducedTensorWords.gradedCoderivAlong`: recursive `q`-twisted coderivation along two coalgebra morphisms with prescribed suspended Taylor map.
- `TauCeti.ReducedTensorWords.isGradedCoderivationAlong_gradedCoderivAlong`, `TauCeti.ReducedTensorWords.IsGradedCoderivationAlong.eq_gradedCoderivAlong`: twisted coderivation law and uniqueness from letter components.
- `TauCeti.GradedLinearQuiver.coderivationAlong_mem_composableWords`, `TauCeti.GradedLinearQuiver.coderivationAlong_mem_nonComposableWords`, `TauCeti.GradedLinearQuiver.IsWordPathCompatible.comp_coderivationAlong`, `TauCeti.GradedLinearQuiver.isHomogeneous_gradedCoderivAlong`, `TauCeti.GradedLinearQuiver.map_gradedCoderivAlong_of_mem_composableWords`: word-level path compatibility, homogeneity, and functoriality on composable words.
- `TauCeti.AInfinityFunctor.transportHom`, `TauCeti.AInfinityFunctor.toTargetHom`: transport of Hom morphisms and underlying total `A∞` morphisms along `ℱ.obj = 𝒢.obj`.
- `TauCeti.AInfinityFunctor.reducedTransformationCochains`, `TauCeti.AInfinityFunctor.reducedTransformationDifferential`, `TauCeti.AInfinityFunctor.reducedTransformationComplex`, `TauCeti.AInfinityFunctor.reducedTransformationComplexInclusion`, `TauCeti.AInfinityFunctor.barMapSubBarMapCochain`: path-compatible reduced natural transformation subcomplex, monomorphic inclusion, and bar-map difference cocycle.

**Literature-linked results**

- *theorem, exact match* — Twisted graded coderivations along a coalgebra map and the reduced natural transformation cochain complex between parallel A-infinity functors. (5 declarations; Lyubashenko 2002; Lefèvre-Hasegawa 2003; Seidel 2008)
- *theorem, exact match* — Universal determination of twisted coderivations by their Taylor components and preservation of path compatibility. (3 declarations; Lyubashenko 2002; Lefèvre-Hasegawa 2003)

**Sources**: [Seidel 2008](https://doi.org/10.4171/063), *Fukaya Categories and Picard–Lefschetz Theory*; [Lyubashenko 2002](https://doi.org/10.48550/arxiv.math/0210047), *Category of A_infinity-categories*; [Lefèvre-Hasegawa 2003](https://doi.org/10.48550/arxiv.math/0310337), *Sur les A-infini catégories*


### Strict and Cohomological Unitality and Permanence for `A∞` Categories and Functors

`PaperLib.CategoryTheory.AInfinity.Unital` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/AInfinity/Unital.lean) · 45 public theorems · 6 definitions · 900 lines

This module develops strict and cohomological units for `A∞` categories and strictly unital `A∞` functors, proving their permanence across endomorphism `A∞` algebras, induced pullbacks along arbitrary object maps, full subcategories, opposites, differential graded categories, and functor compositions, together with sharpness witnesses over nontrivial commutative rings.

**Main declarations**

- `TauCeti.AInfinityCategory.strictlyUnital_iff`, `TauCeti.AInfinityCategory.StrictUnit.cohomologicalUnits`, `TauCeti.AInfinityCategory.StrictlyUnital.cohomologicallyUnital`, `TauCeti.DGCategory.cohomologicallyUnital_toAInfinityCategory`: every strict unit family is a family of cohomological units, so strictly unital and differential graded categories are cohomologically unital.
- `TauCeti.AInfinityCategory.StrictUnit.homAlgebra`, `TauCeti.AInfinityCategory.CohomologicalUnits.homAlgebra`: restriction of categorical units to endomorphism `A∞` algebras.
- `TauCeti.AInfinityCategory.CohomologicalUnits.induced`, `TauCeti.AInfinityCategory.StrictUnit.induced`, `TauCeti.AInfinityCategory.CohomologicalUnits.op`, `TauCeti.AInfinityCategory.StrictUnit.op`: permanence of cohomological and strict units along induced pullbacks (for arbitrary object maps) and opposite categories.
- `TauCeti.AInfinityFunctor.IsStrictlyUnital`, `TauCeti.AInfinityFunctor.IsStrictlyUnital.isUnital`, `TauCeti.AInfinityFunctor.isStrictlyUnital_iff_component`, `TauCeti.AInfinityStrictFunctor.isStrictlyUnital_toAInfinityFunctor_iff`, `TauCeti.AInfinityFunctor.IsStrictlyUnital.comp`: strictly unital `A∞` functors and closure under identity and composition.
- `TauCeti.AInfinityAlgebra.acyclicTwoTermGrading`, `TauCeti.AInfinityAlgebra.acyclicTwoTermDiff`, `TauCeti.AInfinityAlgebra.acyclicTwoTerm`: reusable two-term acyclic `A∞` algebra on `R × R` concentrated in degrees `-1` and `0` with `m₁(a, b) = (0, a)` and `mₙ = 0` for `n ≠ 1`.
- `TauCeti.AInfinityCategory.exists_cohomologicallyUnital_not_strictlyUnital_nontrivial`: sharpness witness exhibiting a cohomologically unital `A∞` category admitting no strict unit over any nontrivial commutative ring.
- `TauCeti.AInfinityFunctor.exists_isStrictlyUnital_and_not_isStrictlyUnital_nontrivial`: nontriviality witness exhibiting both a strictly unital and a non-strictly-unital endofunctor of a strictly unital `A∞` category over any nontrivial commutative ring.

**Literature-linked results**

- *theorem, exact match* — Strict unitality predicate for A-infinity functors and acyclic two-term counterexample algebra. (2 declarations; Lefèvre-Hasegawa 2003; Lyubashenko 2002; Seidel 2008)
- *theorem, exact match* — Strict unitality implies cohomological unitality, composition closure of strictly unital functors, and nontrivial witness separating cohomological from strict unitality. (5 declarations; Lefèvre-Hasegawa 2003; Seidel 2008)

**Sources**: [Seidel 2008](https://doi.org/10.4171/063), *Fukaya Categories and Picard–Lefschetz Theory*; [Lefèvre-Hasegawa 2003](https://doi.org/10.48550/arxiv.math/0310337), *Sur les A-infini catégories*; [Lyubashenko 2002](https://doi.org/10.48550/arxiv.math/0210047), *Category of A_infinity-categories*


### Unital Homological Transfer and Unitally Positive Subalgebras

`PaperLib.CategoryTheory.AInfinity.UnitallyPositive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/AInfinity/UnitallyPositive.lean) · 51 public theorems · 16 definitions · 1,288 lines

Strictly unital homological transfer for uncurved `A∞` algebras, unital cohomology contractions and unital minimal models over fields, and unitally positive subalgebras `R · e ⊕ ⨁_{p > 0} A^p` together with their functoriality and isomorphism preservation.

**Main declarations**

- `TauCeti.AInfinityAlgebra.strictUnit_transfer`, `isStrictlyUnital_transferInclusion`, `isStrictlyUnital_transferProjection`, `TauCeti.AInfinityHom.IsStrictlyUnital.inverse`.
- `TauCeti.AInfinityAlgebra.cohomologyClass_strictUnit_ne_zero_iff_nontrivial`, `unitalCohomologyContraction`, `unitalMinimalModel`, `unitalMinimalModelInclusion`, `unitalMinimalModelProjection`.
- `TauCeti.AInfinityAlgebra.unitallyPositiveSubmodule`, `unitallyPositiveGrading`, `unitallyPositiveAlgebra`, `unitallyPositiveInclusion`, `TauCeti.AInfinityHom.IsStrictlyUnital.restrictUnitallyPositive`, `TauCeti.AInfinityHom.IsStrictlyUnital.isIso_restrictUnitallyPositive`.

**Literature-linked results**

- *theorem, exact match* — Unital cohomology contraction, strictly unital minimal model, unitally positive A-infinity subalgebra, and functorial restriction of strictly unital morphisms. (6 declarations; Kadeishvili 1980; Keller 1999; Lefèvre-Hasegawa 2003)
- *theorem, exact match* — Preservation of strict units under homological perturbation transfer, inversion of strictly unital isomorphisms, and quasi-isomorphism-to-isomorphism restriction on unitally positive minimal models. (6 declarations; Kadeishvili 1980; Lefèvre-Hasegawa 2003)

**Sources**: [Seidel 2008](https://doi.org/10.4171/063), *Fukaya Categories and Picard–Lefschetz Theory*; [Kadeishvili 1980](https://doi.org/10.1070/rm1980v035n03abeh001842), *On the homology theory of fibre spaces*; [Keller 1999](https://doi.org/10.48550/arxiv.math/9910179), *Introduction to A-infinity algebras and modules*; [Lefèvre-Hasegawa 2003](https://doi.org/10.48550/arxiv.math/0310337), *Sur les A-infini catégories*


