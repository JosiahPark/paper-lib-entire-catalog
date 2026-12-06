# Finitely Presented Functor

Area `PaperLib.CategoryTheory.FinitelyPresentedFunctor` of DeepMind's PaperLib: 10 modules, 228 public theorems, 94 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AuslanderFormula/Defect` | 37 | Auslander's Contravariant Defect, Torsionless Functors, and the Abelian Frobenius Criterion |
| `AuslanderFormula/Localization` | 20 | Effaceable Functors and Auslander's Formula via Bousfield–Serre Localization |
| `Basic` | 5 | Shared Presentation and Cokernel Infrastructure for Finitely Presented Functors |
| `Examples` | 32 | Concrete Models, Non-Vacuity, and Separation Witnesses for `mod C` |
| `InjectiveObjects/Frobenius` | 19 | Injective Objects, Subobjects of Representables, and Frobenius Structure on `mod C` |
| `InjectiveObjects/WeakCokernel` | 32 | Weak Colimits, Weak Cokernels, and Weak-Kernel Injective Objects |
| `RightFreyd` | 39 | Equivalence Between the Right Freyd Category and Finitely Presented Functors |
| `UniversalProperty/Equivalence` | 17 | Universal Equivalence for Cokernel-Preserving Additive Functors on `mod C` |
| `UniversalProperty/Exactness` | 10 | Weak-Kernel Exactness Criterion and Witnesses for `modExtend` |
| `UniversalProperty/Extension` | 17 | Cokernel Extension of Additive Functors Along `modYoneda` |

### Auslander's Contravariant Defect, Torsionless Functors, and the Abelian Frobenius Criterion

`PaperLib.CategoryTheory.FinitelyPresentedFunctor.AuslanderFormula.Defect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FinitelyPresentedFunctor/AuslanderFormula/Defect.lean) · 37 public theorems · 6 definitions · 562 lines

For a preadditive or abelian category `C`, this module develops Auslander's contravariant defect functor `TauCeti.contravariantDefectFunctor : ShortComplex C ⥤ mod C` sending a short complex `X₁ ⟶ X₂ ⟶ X₃` to `cokernel (preadditiveYoneda.map S.g)`, its four-term exact sequence in `mod C` and objectwise in `AddCommGrpCat`, splitting and projectivity criteria, the torsionless characterization of subobjects of representables via the reflection unit of `TauCeti.modCokernelReflectionAdjunction`, the four-way abelian Frobenius equivalence on `mod C`, and explicit `[Nontrivial]` non-vacuity and separation witnesses on `AddCommGrpCat.{0}`.

**Main declarations**

- `TauCeti.contravariantDefectFunctor`, `TauCeti.contravariantDefect`, `TauCeti.contravariantDefectπ`, `TauCeti.isColimitContravariantDefectCofork`, `TauCeti.exact_modYoneda_map_of_shortExact`, `TauCeti.isEffaceableMod_contravariantDefect`, `TauCeti.isZero_contravariantDefect_iff_nonempty_splitting`, `TauCeti.contravariantDefectEvalIso`, `TauCeti.projective_iff_forall_shortExact_isZero_contravariantDefect`: Auslander's contravariant defect, its four-term exact sequence in `mod C` and objectwise in `AddCommGrpCat`, splitting criteria, and the defect projectivity criterion.
- `TauCeti.isEffaceableMod_kernel_unit_app`, `TauCeti.isEffaceableMod_cokernel_unit_app`, `TauCeti.tfae_subobject_of_modYoneda`, `TauCeti.tfae_finitelyPresentedFunctor_isFrobenius_of_abelian`: torsionless subobjects of representables and the four-way Frobenius `List.TFAE`.
- `TauCeti.mulTwoAddCommGrpShortComplex`, `TauCeti.shortExact_mulTwoAddCommGrpShortComplex`, `TauCeti.exists_nontrivial_isEffaceableMod`, `TauCeti.exists_nontrivial_not_isEffaceableMod`: explicit `[Nontrivial]` non-vacuity and separation witnesses on `AddCommGrpCat.{0}`.

**Sources**: [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; Freyd 1964, *Abelian categories*; [Auslander 1966](https://doi.org/10.1007/978-3-642-99902-4_8), *Coherent Functors*; [Beligiannis 2000](https://doi.org/10.4310/hha.2000.v2.n1.a11), *On the Freyd categories of an additive category*


### Effaceable Functors and Auslander's Formula via Bousfield–Serre Localization

`PaperLib.CategoryTheory.FinitelyPresentedFunctor.AuslanderFormula.Localization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FinitelyPresentedFunctor/AuslanderFormula/Localization.lean) · 20 public theorems · 17 definitions · 622 lines

For an abelian category `C`, extending `𝟭 C` along `TauCeti.modYoneda : C ⥤ (TauCeti.isFinitelyPresentedFunctor C).FullSubcategory` produces an exact cokernel reflection functor `TauCeti.modCokernelReflection C` left adjoint to `modYoneda`. Its categorical kernel coincides with the Serre subcategory `TauCeti.isEffaceableMod C` of finitely presented locally effaceable functors (`CategoryTheory.IsLocallyEffaceable`), yielding Auslander's formula `(isEffaceableMod C).isoModSerre.Localization ≌ C` (`TauCeti.auslanderFormulaEquivalence`).

**Main declarations**

- `CategoryTheory.IsLocallyEffaceable`, `CategoryTheory.isLocallyEffaceable_iff`, `CategoryTheory.IsLocallyEffaceable.of_iso`, `CategoryTheory.isLocallyEffaceable_iff_of_iso`: locally effaceable additive presheaves `Cᵒᵖ ⥤ AddCommGrpCat`.
- `TauCeti.modCokernelReflection`, `TauCeti.modYonedaCompReflectionIso`, `TauCeti.modCokernelReflectionPresentationIso`, `TauCeti.isColimitModCokernelReflectionOfPresentation`, `TauCeti.modCokernelReflectionAdjunction`: the exact cokernel reflection `mod C ⥤ C`, its presentation colimit coforks, and the adjunction `modCokernelReflection C ⊣ modYoneda`.
- `TauCeti.isEffaceableMod`, `TauCeti.tfae_isEffaceableMod`, `TauCeti.isEffaceableMod_eq_kernel_modCokernelReflection`, `TauCeti.instIsSerreClassIsEffaceableMod`: the subcategory `eff C`, its five-way `List.TFAE`, and its `IsSerreClass` instance.
- `TauCeti.instIsLocalizationModCokernelReflection`, `TauCeti.isIso_modCokernelReflection_map_iff`, `TauCeti.instAbelianEffaceableLocalization`, `TauCeti.auslanderFormulaEquivalence`, `TauCeti.qCompAuslanderFormulaIso`: Bousfield–Serre localization of `mod C` by `eff C` and Auslander's formula `(mod C / eff C) ≌ C`.

**Sources**: [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Auslander 1966](https://doi.org/10.1007/978-3-642-99902-4_8), *Coherent Functors*; [Gabriel 1962](https://doi.org/10.24033/bsmf.1583), *Des catégories abéliennes*; [Krause 1998](https://doi.org/10.4064/cm-75-1-105-132), *Functors on locally finitely presented additive categories*


### Shared Presentation and Cokernel Infrastructure for Finitely Presented Functors

`PaperLib.CategoryTheory.FinitelyPresentedFunctor.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FinitelyPresentedFunctor/Basic.lean) · 5 public theorems · 4 definitions · 147 lines

For a preadditive category `C`, this module provides shared cokernel-presentation primitives for `mod C = (TauCeti.isFinitelyPresentedFunctor C).FullSubcategory` used across the right Freyd equivalence, universal cokernel completion, Auslander's formula, and injective-object modules:

- every cokernel `cokernel (preadditiveYoneda.map f)` of a representable morphism is finitely presented (`TauCeti.isFinitelyPresentedFunctor_cokernel_preadditiveYoneda`), yielding a canonical cokernel object `TauCeti.modCokernelObj f` in `mod C` with colimit cofork `TauCeti.modCokernelIsColimit f`;
- colimit cokernel coforks presenting `F : mod C` by `f : X ⟶ Y` transfer bidirectionally between `Cᵒᵖ ⥤ AddCommGrpCat` and `mod C` without biproduct hypotheses on `C` (`TauCeti.isColimitModYonedaCokernelCofork`, `TauCeti.isColimitPreadditiveYonedaOfModYoneda`, `TauCeti.exists_isColimit_cokernelCofork_modYoneda`);
- vanishing of a precomposition `preadditiveYoneda.map f ≫ p = 0` is characterized pointwise by `p.app (op Y) f = 0` (`TauCeti.preadditiveYoneda_map_comp_eq_zero_iff`).

**Main declarations**

- `TauCeti.isFinitelyPresentedFunctor_cokernel_preadditiveYoneda`: `cokernel (preadditiveYoneda.map f)` is finitely presented for every morphism `f : X ⟶ Y` in `C`.
- `TauCeti.isColimitModYonedaCokernelCofork`: lifts a colimit cokernel cofork of `preadditiveYoneda.map f` in `Cᵒᵖ ⥤ AddCommGrpCat` to a colimit cokernel cofork of `modYoneda.map f` in `mod C`.
- `TauCeti.modCokernelObj`, `TauCeti.modCokernelObj_def`, `TauCeti.modCokernelObj_obj`, `TauCeti.modCokernelIsColimit`: canonical cokernel object of `modYoneda.map f` in `mod C` and its colimit cokernel cofork.
- `TauCeti.isColimitPreadditiveYonedaOfModYoneda`: projects a colimit cokernel cofork of `modYoneda.map f` in `mod C` back to a colimit cokernel cofork of `preadditiveYoneda.map f` in `Cᵒᵖ ⥤ AddCommGrpCat` without assuming binary biproducts in `C`.
- `TauCeti.exists_isColimit_cokernelCofork_modYoneda`: every `F : mod C` admits a colimit cokernel presentation `modYoneda.obj X ⟶ modYoneda.obj Y ⟶ F` inside `mod C`.
- `TauCeti.preadditiveYoneda_map_comp_eq_zero_iff`: Yoneda vanishing criterion `preadditiveYoneda.map f ≫ p = 0 ↔ p.app (op Y) f = 0`.

**Sources**: [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; Freyd 1964, *Abelian categories*; [Auslander 1966](https://doi.org/10.1007/978-3-642-99902-4_8), *Coherent Functors*; [Freyd 1966](https://doi.org/10.1007/978-3-642-99902-4_4), *Representations in Abelian Categories*


### Concrete Models, Non-Vacuity, and Separation Witnesses for `mod C`

`PaperLib.CategoryTheory.FinitelyPresentedFunctor.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FinitelyPresentedFunctor/Examples.lean) · 32 public theorems · 2 definitions · 528 lines

This module instantiates the predicates, functors, equivalences, and homological invariants of `PaperLib.CategoryTheory.FinitelyPresentedFunctor` on `AddCommGrpCat.{0}`, `ModuleCat.{0} (ZMod 4)`, and `ModuleCat.{u} K` over any field `K`:

1. **Effaceable defect vs. representable functors in `AddCommGrpCat.{0}`**: Auslander's defect `w_{S_2}` of `0 ⟶ ℤ ⟶[·2] ℤ ⟶ ℤ/2ℤ ⟶ 0` satisfies `w_{S_2}(ℤ/2ℤ) ≇ 0`, `w_{S_2}(ℤ) ≅ 0`, vanishing of all morphisms into representables, failure of representable embedding, non-projectivity, and exact projective dimension `projectiveDimension w_{S_2} = 2`. By contrast, `h_ℤ` is nonzero, projective, `eff`-torsionfree, and reflects to `ℤ ≇ 0`, while `h_ℚ` is both projective and injective.
2. **Right-exact non-exact cokernel extension on `AddCommGrpCat.{0}`**: extending `X ↦ cokernel (2 • 𝟙 X)` maps the monomorphism `h_{·2} : h_ℤ ⟶ h_ℤ` to `0` on a nonzero object, failing to preserve monomorphisms and kernels.
3. **Self-injective `ZMod 4` vs. fields**: over `ZMod 4`, the regular module and `h_{ZMod 4}` are projective and injective, yet `0 ⟶ (2) ⟶ ℤ/4ℤ ⟶ (ℤ/4ℤ)/(2) ⟶ 0` does not split, so `eff (ModuleCat (ZMod 4))` is nonzero and `mod (ModuleCat (ZMod 4))` is not Frobenius; over any field `K`, every short exact sequence splits, `eff (ModuleCat K)` vanishes, and `modYoneda` is an equivalence.

**Main declarations**

- `FinitelyPresentedFunctor.not_isZero_contravariantDefect_mulTwoAddCommGrp_eval_X₃`, `FinitelyPresentedFunctor.not_isZero_contravariantDefect_mulTwoAddCommGrp_eval_zmodTwo`, `FinitelyPresentedFunctor.isZero_contravariantDefect_mulTwoAddCommGrp_eval_int`, `FinitelyPresentedFunctor.hom_contravariantDefect_mulTwoAddCommGrp_modYoneda_eq_zero`, `FinitelyPresentedFunctor.not_exists_mono_contravariantDefect_mulTwoAddCommGrp_modYoneda`, `FinitelyPresentedFunctor.not_projective_contravariantDefect_mulTwoAddCommGrp`, `FinitelyPresentedFunctor.not_hasProjectiveDimensionLE_one_contravariantDefect_mulTwoAddCommGrp`, `FinitelyPresentedFunctor.projectiveDimension_contravariantDefect_mulTwoAddCommGrp`: pointwise evaluation, torsion vanishing, non-embedding, non-projectivity, and exact projective dimension `2` for `w_{S_2}`.
- `FinitelyPresentedFunctor.not_isZero_modYoneda_obj_addCommGrpCat_int`, `FinitelyPresentedFunctor.projective_modYoneda_obj_addCommGrpCat_int`, `FinitelyPresentedFunctor.effaceable_hom_modYoneda_obj_addCommGrpCat_int_eq_zero`, `FinitelyPresentedFunctor.exists_mono_modYoneda_obj_addCommGrpCat_int`, `FinitelyPresentedFunctor.modCokernelReflectionObjModYonedaIntIso`, `FinitelyPresentedFunctor.not_isZero_modCokernelReflection_obj_modYoneda_int`, `FinitelyPresentedFunctor.projective_and_injective_modYoneda_obj_addCommGrpCat_rat`: properties of `h_ℤ` and `h_ℚ` in `mod AddCommGrpCat.{0}`.
- `FinitelyPresentedFunctor.mono_modYoneda_map_two_nsmul_id_int`, `FinitelyPresentedFunctor.modExtend_modTwoAddCommGrpFunctor_map_two_nsmul_id_int`, `FinitelyPresentedFunctor.not_isZero_modExtend_modTwoAddCommGrpFunctor_obj_int`, `FinitelyPresentedFunctor.not_mono_modExtend_modTwoAddCommGrpFunctor_map_two_nsmul_id_int`, `FinitelyPresentedFunctor.not_preservesLimit_parallelPair_modExtend_modTwoAddCommGrpFunctor`: explicit monomorphism and kernel-preservation failure of `modExtend modTwoAddCommGrpFunctor`.
- `FinitelyPresentedFunctor.projective_and_injective_moduleCat_zmod_four`, `FinitelyPresentedFunctor.projective_and_injective_modYoneda_obj_moduleCat_zmod_four`, `FinitelyPresentedFunctor.zmodFourModuleShortComplex`, `FinitelyPresentedFunctor.shortExact_zmodFourModuleShortComplex`, `FinitelyPresentedFunctor.not_nonempty_splitting_zmodFourModuleShortComplex`, `FinitelyPresentedFunctor.instNontrivialFinitelyPresentedFunctorModuleCatZModFour`, `FinitelyPresentedFunctor.exists_not_isZero_isEffaceableMod_moduleCat_zmod_four`, `FinitelyPresentedFunctor.not_isFrobenius_abelian_isFinitelyPresentedFunctor_moduleCat_zmod_four`, `FinitelyPresentedFunctor.nonempty_splitting_of_shortExact_moduleCat_field`, `FinitelyPresentedFunctor.isZero_of_isEffaceableMod_moduleCat_field`, `FinitelyPresentedFunctor.isEquivalence_modYoneda_moduleCat_field`: separation between `ZMod 4` and fields `K`.

**Sources**: [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Auslander 1966](https://doi.org/10.1007/978-3-642-99902-4_8), *Coherent Functors*; [Beligiannis 2000](https://doi.org/10.4310/hha.2000.v2.n1.a11), *On the Freyd categories of an additive category*


### Injective Objects, Subobjects of Representables, and Frobenius Structure on `mod C`

`PaperLib.CategoryTheory.FinitelyPresentedFunctor.InjectiveObjects.Frobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FinitelyPresentedFunctor/InjectiveObjects/Frobenius.lean) · 19 public theorems · 0 definitions · 598 lines

For a preadditive category `C`, every representable functor `modYoneda.obj Y` is projective in `mod C = (isFinitelyPresentedFunctor C).FullSubcategory`, whereas injectivity of representable functors and embeddings into representables encode dual weak-limit exactness properties in `C`:

1. **Representable injectivity**: `modYoneda.obj I` is injective in `mod C` if and only if `I` is weak-kernel injective in `C` (`TauCeti.injective_modYoneda_obj_iff`).
2. **Subobjects of representables**: a functor `F : mod C` presented as the cokernel of `modYoneda.map f` admits a monomorphism into `modYoneda.obj Q` if and only if `f` is a weak kernel of some `q : Y ⟶ Q` (`TauCeti.exists_mono_modYoneda_obj_iff_isWeakLimit`, `TauCeti.forall_exists_mono_modYoneda_obj_iff`).
3. **Enough injectives, Frobenius criterion, and Freyd's theorem**: if every morphism in `C` is a weak kernel and every object is weak-kernel injective, then `C` has weak cokernels and `mod C` has enough injectives; when `C` is idempotent complete, `mod C` is Frobenius if and only if both conditions hold (`TauCeti.abelian_isFinitelyPresentedFunctor_isFrobenius_iff`). Over any pretriangulated category `T`, `mod T` has enough injectives with all representables projective-injective, and when `T` is idempotent complete, `mod T` is Frobenius (`TauCeti.abelian_isFinitelyPresentedFunctor_isFrobenius_of_pretriangulated`).
4. **Abelian categories and witnesses**: when `C` is abelian, projective-injective objects of `mod C` are representables of injectives of `C`, and `mod C` is Frobenius if and only if every short exact sequence in `C` splits (equivalently, all objects of `C` are injective or all are projective), witnessed over fields and `AddCommGrpCat`.

**Main declarations**

- `TauCeti.hasWeakCokernels_of_forall_isWeakLimit_of_isWeakKernelInjective`, `TauCeti.injective_modYoneda_obj_iff`, `TauCeti.exists_mono_modYoneda_obj_iff_isWeakLimit`, `TauCeti.forall_exists_mono_modYoneda_obj_iff`, `TauCeti.enoughInjectives_finitelyPresentedFunctor_of_forall_isWeakLimit`, `TauCeti.abelian_isFinitelyPresentedFunctor_isFrobenius_iff`: representable injectives, subobjects of representables, enough injectives, and the Frobenius criterion for `mod C`.
- `TauCeti.enoughInjectives_finitelyPresentedFunctor_of_pretriangulated`, `TauCeti.injective_modYoneda_obj_of_pretriangulated`, `TauCeti.abelian_isFinitelyPresentedFunctor_isFrobenius_of_pretriangulated`: Freyd's Frobenius theorem for pretriangulated categories.
- `TauCeti.injective_modYoneda_obj_iff_injective`, `TauCeti.projective_and_injective_iff_exists_injective`, `TauCeti.abelian_isFinitelyPresentedFunctor_isFrobenius_iff_forall_injective`, `TauCeti.abelian_isFinitelyPresentedFunctor_isFrobenius_iff_forall_splitting`, `TauCeti.abelian_isFinitelyPresentedFunctor_isFrobenius_iff_forall_projective`: abelian classifications and `[Nontrivial]` positive and negative witnesses.

**Sources**: [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Freyd 1966](https://doi.org/10.1007/978-3-642-99902-4_4), *Representations in Abelian Categories*; [Beligiannis 2000](https://doi.org/10.4310/hha.2000.v2.n1.a11), *On the Freyd categories of an additive category*


### Weak Colimits, Weak Cokernels, and Weak-Kernel Injective Objects

`PaperLib.CategoryTheory.FinitelyPresentedFunctor.InjectiveObjects.WeakCokernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FinitelyPresentedFunctor/InjectiveObjects/WeakCokernel.lean) · 32 public theorems · 25 definitions · 573 lines

This module develops weak colimits and weak cokernels (`CategoryTheory.Limits.IsWeakColimit`, `CategoryTheory.Limits.HasWeakColimit`, `CategoryTheory.Limits.HasWeakCokernel`, `CategoryTheory.Limits.HasWeakCokernels`), opposite duality between weak kernels and weak cokernels, weak-kernel injective objects (`CategoryTheory.IsWeakKernelInjective`), their equivalence with categorical injectivity in abelian categories, and pretriangulated realizations via distinguished triangles.

**Main declarations**

- `CategoryTheory.Limits.IsWeakColimit`, `CategoryTheory.Limits.HasWeakColimit`, `CategoryTheory.Limits.HasWeakCokernel`, `CategoryTheory.Limits.HasWeakCokernels`, `CategoryTheory.Limits.weakCokernel`: weak colimit and weak cokernel primitives and descent API.
- `CategoryTheory.Limits.hasWeakCokernels_iff_hasWeakKernels_op`, `CategoryTheory.Limits.hasWeakKernels_iff_hasWeakCokernels_op`: opposite duality exchanging weak cokernels and weak kernels.
- `CategoryTheory.IsWeakKernelInjective`, `CategoryTheory.isWeakKernelInjective_iff`, `CategoryTheory.isWeakKernelInjective_iff_weakKernel`, `CategoryTheory.isWeakKernelInjective_iff_injective`: weak-kernel injective objects, their closure under isomorphisms, retracts, and binary biproducts, and their coincidence with categorical injectivity in abelian categories.
- `CategoryTheory.Pretriangulated.isWeakColimitCokernelCoforkOfDistTriangle`, `CategoryTheory.Pretriangulated.instHasWeakCokernels`, `CategoryTheory.Pretriangulated.exists_isWeakLimit_kernelFork`, `CategoryTheory.Pretriangulated.instIsWeakKernelInjective`: weak cokernels and universal weak-kernel injectivity in pretriangulated categories.

**Sources**: [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Freyd 1966](https://doi.org/10.1007/978-3-642-99902-4_4), *Representations in Abelian Categories*; [Beligiannis 2000](https://doi.org/10.4310/hha.2000.v2.n1.a11), *On the Freyd categories of an additive category*


### Equivalence Between the Right Freyd Category and Finitely Presented Functors

`PaperLib.CategoryTheory.FinitelyPresentedFunctor.RightFreyd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FinitelyPresentedFunctor/RightFreyd.lean) · 39 public theorems · 14 definitions · 677 lines

For an arbitrary preadditive category `C`, Freyd realized the free cokernel completion of `C` synthetically as the quotient `RightFreyd C` of `Arrow C` by right homotopies, whereas Auslander realized the category `mod C = (isFinitelyPresentedFunctor C).FullSubcategory` inside the abelian presheaf category `Cᵒᵖ ⥤ AddCommGrpCat`. This module constructs the cokernel presentation functor `arrowToMod C : Arrow C ⥤ (isFinitelyPresentedFunctor C).FullSubcategory`, proves that its morphism congruence is exact right homotopy, descends it along `RightFreyd.quotient C` to a canonical additive equivalence `RightFreyd.equivalenceMod C`, identifies the composite with `RightFreyd.functor C` as `TauCeti.modYoneda` when `C` has a zero object, and establishes the four-way Freyd–Auslander abelianity characterization on `RightFreyd C` when `C` is nonempty with binary biproducts.

**Main declarations**

- `CategoryTheory.Preadditive.RightFreyd.arrowToMod`, `CategoryTheory.Preadditive.RightFreyd.arrowToModπ`, `CategoryTheory.Preadditive.RightFreyd.isColimitArrowToModCofork`: the additive cokernel presentation functor `Arrow C ⥤ (isFinitelyPresentedFunctor C).FullSubcategory` and its universal cokernel cofork.
- `CategoryTheory.Preadditive.RightFreyd.arrowToMod_map_eq_zero_iff`, `CategoryTheory.Preadditive.RightFreyd.arrowToMod_map_eq_iff`: exact right-homotopy invariance and kernel characterization of `arrowToMod C`.
- `CategoryTheory.Preadditive.RightFreyd.toMod`, `CategoryTheory.Preadditive.RightFreyd.quotientCompToModIso`, `CategoryTheory.Preadditive.RightFreyd.equivalenceMod`: descent to the canonical additive equivalence `RightFreyd C ≌ (isFinitelyPresentedFunctor C).FullSubcategory`.
- `CategoryTheory.Preadditive.RightFreyd.rightFunctorCompArrowToModIso`, `CategoryTheory.Preadditive.RightFreyd.functorCompToModIso`, `CategoryTheory.Preadditive.RightFreyd.functorCompEquivalenceModFunctorIso`: natural isomorphism identifying `RightFreyd.functor C ⋙ toMod C` with `TauCeti.modYoneda` when `[HasZeroObject C]`.
- `TauCeti.hasWeakKernels_of_hasKernels_mod`, `TauCeti.hasWeakKernels_of_abelian_mod`, `CategoryTheory.Preadditive.RightFreyd.abelian`, `CategoryTheory.Preadditive.RightFreyd.tfae_abelian`: converse weak-kernel construction from kernels in `mod C`, transferred zero-object/biproduct/abelian structures on `RightFreyd C`, and the four-way `List.TFAE` abelianity theorem.
- `CategoryTheory.Preadditive.RightFreyd.singleObjIntZeroArrow`, `CategoryTheory.Preadditive.RightFreyd.addCommGrpIntObj`: domain-authentic `[Nontrivial]` object and endomorphism witnesses on `RightFreyd (SingleObj ℤ)` and `RightFreyd AddCommGrpCat.{0}`.

**Sources**: [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; Freyd 1964, *Abelian categories*; [Freyd 1966](https://doi.org/10.1007/978-3-642-99902-4_4), *Representations in Abelian Categories*; [Auslander 1966](https://doi.org/10.1007/978-3-642-99902-4_8), *Coherent Functors*; [Beligiannis 2000](https://doi.org/10.4310/hha.2000.v2.n1.a11), *On the Freyd categories of an additive category*


### Universal Equivalence for Cokernel-Preserving Additive Functors on `mod C`

`PaperLib.CategoryTheory.FinitelyPresentedFunctor.UniversalProperty.Equivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FinitelyPresentedFunctor/UniversalProperty/Equivalence.lean) · 17 public theorems · 6 definitions · 385 lines

For a preadditive category `C` with binary biproducts and a preadditive category `D` with cokernels, this module proves that every cokernel extension `TauCeti.modExtend Φ : mod C ⥤ D` preserves all cokernels, coequalizers, and (when `C` is nonempty and `D` has a zero object) finite colimits, and establishes the universal equivalence `CokernelPreservingAdditiveFunctor (mod C) D ≌ (C ⥤+ D)` witnessing `mod C` as the free cokernel completion of `C`.

**Main declarations**

- `CategoryTheory.cokernelPreservingAdditiveFunctor`, `CategoryTheory.cokernelPreservingAdditiveFunctor_def`, `CategoryTheory.cokernelPreservingAdditiveFunctor_iff`, `CategoryTheory.CokernelPreservingAdditiveFunctor`, `CategoryTheory.cokernelPreservingAdditiveFunctor_eq_inf_preservesColimitsOfShape`, `CategoryTheory.CokernelPreservingAdditiveFunctor.of`: object property and full subcategory of cokernel-preserving additive functors.
- `TauCeti.modYonedaRestrictionFunctor`, `TauCeti.modYonedaRestrictionFunctor_def`, `TauCeti.modYonedaRestrictionFunctor_obj_obj`, `TauCeti.modYonedaRestrictionFunctor_map_hom`: restriction functor `CokernelPreservingAdditiveFunctor (mod C) D ⥤ (C ⥤+ D)` along `modYoneda`.
- `TauCeti.preservesColimit_parallelPair_zero_modExtend`, `TauCeti.preservesColimitsOfShape_walkingParallelPair_modExtend`, `TauCeti.preservesFiniteColimits_modExtend`: cokernel, coequalizer, and finite-colimit preservation of `modExtend Φ` when `[HasBinaryBiproducts C]`.
- `TauCeti.modExtendFunctor`, `TauCeti.modExtendEquivalence`: the cokernel extension functor `(C ⥤+ D) ⥤ CokernelPreservingAdditiveFunctor (mod C) D` and the universal equivalence `CokernelPreservingAdditiveFunctor (mod C) D ≌ (C ⥤+ D)`.

**Sources**: [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; Freyd 1964, *Abelian categories*; [Auslander 1966](https://doi.org/10.1007/978-3-642-99902-4_8), *Coherent Functors*; [Krause 1998](https://doi.org/10.4064/cm-75-1-105-132), *Functors on locally finitely presented additive categories*; [Beligiannis 2000](https://doi.org/10.4310/hha.2000.v2.n1.a11), *On the Freyd categories of an additive category*


### Weak-Kernel Exactness Criterion and Witnesses for `modExtend`

`PaperLib.CategoryTheory.FinitelyPresentedFunctor.UniversalProperty.Exactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FinitelyPresentedFunctor/UniversalProperty/Exactness.lean) · 10 public theorems · 2 definitions · 427 lines

Let `C` be a nonempty preadditive category with binary biproducts and weak kernels, and let `D` be an abelian category. This module characterizes when the right-exact cokernel extension `TauCeti.modExtend Φ : mod C ⥤ D` of an additive functor `Φ : C ⥤ D` is exact (equivalently, preserves finite limits) via exactness of `Φ` on weak kernel forks, on chosen weak kernels, on kernels, and on finite limits, together with nontrivial positive and negative witnesses on `AddCommGrpCat.{0}`.

**Main declarations**

- `TauCeti.forall_isWeakLimit_exact_map_iff`: equivalence between exactness of `Φ : C ⥤ D` on all weak kernel forks and exactness on chosen weak kernels `weakKernel.ι f`.
- `TauCeti.preservesFiniteLimits_modExtend_iff_forall_isWeakLimit`, `TauCeti.preservesFiniteLimits_modExtend_iff_exact_weakKernel`: weak-kernel exactness criteria for `modExtend Φ` when `C` is nonempty with binary biproducts and weak kernels and `D` is abelian.
- `TauCeti.preservesFiniteLimits_modExtend_iff_preservesKernels`, `TauCeti.preservesFiniteLimits_modExtend_iff_preservesFiniteLimits`, `TauCeti.preservesFiniteLimits_modExtend`: kernel and finite-limit preservation criteria for `modExtend Φ` when `C` has kernels (and a zero object).
- `TauCeti.modTwoAddCommGrpFunctor`, `TauCeti.preservesFiniteColimits_modExtend_modTwoAddCommGrpFunctor`, `TauCeti.not_preservesFiniteLimits_modExtend_modTwoAddCommGrpFunctor`, `TauCeti.exists_nontrivial_preservesFiniteLimits_modExtend`, `TauCeti.exists_nontrivial_not_preservesFiniteLimits_modExtend`: nontrivial positive and negative exactness witnesses on `AddCommGrpCat.{0}`.

**Sources**: [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; Freyd 1964, *Abelian categories*; [Freyd 1966](https://doi.org/10.1007/978-3-642-99902-4_4), *Representations in Abelian Categories*; [Krause 1998](https://doi.org/10.4064/cm-75-1-105-132), *Functors on locally finitely presented additive categories*; [Beligiannis 2000](https://doi.org/10.4310/hha.2000.v2.n1.a11), *On the Freyd categories of an additive category*


### Cokernel Extension of Additive Functors Along `modYoneda`

`PaperLib.CategoryTheory.FinitelyPresentedFunctor.UniversalProperty.Extension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FinitelyPresentedFunctor/UniversalProperty/Extension.lean) · 17 public theorems · 18 definitions · 674 lines

Let `C` be a preadditive category and `(TauCeti.isFinitelyPresentedFunctor C).FullSubcategory` (`mod C`) the category of finitely presented contravariant additive functors `Cᵒᵖ ⥤ AddCommGrpCat`, equipped with the Yoneda embedding `TauCeti.modYoneda : C ⥤ mod C`. This module constructs the presentation-based cokernel extension `TauCeti.modExtend Φ : mod C ⥤ D` of an additive functor `Φ : C ⥤ D` into any preadditive category `D` with cokernels, without assuming binary biproducts in `C`.

**Main declarations**

- `TauCeti.descModYonedaNatTrans`, `TauCeti.whiskerLeft_modYoneda_descModYonedaNatTrans`, `TauCeti.modExtend_natTrans_ext`: extension and uniqueness of natural transformations out of `mod C` determined on `modYoneda`.
- `TauCeti.modExtend`, `TauCeti.instAdditiveModExtend`: the cokernel extension `mod C ⥤ D` of an additive functor `Φ : C ⥤ D` into a preadditive category `D` with cokernels, and its `Functor.Additive` instance.
- `TauCeti.modExtendPresentationIso`, `TauCeti.cokernel_π_modExtendPresentationIso_inv_map_hom`, `TauCeti.modYonedaCompModExtendIso`, `TauCeti.modYonedaCompModExtendIso_inv_app_comp_map_hom`, `TauCeti.cokernel_π_modExtendPresentationIso_inv`, `TauCeti.modExtend_map_comp_modExtendPresentationIso_hom`, `TauCeti.isColimitModExtendOfPresentation`, `TauCeti.preservesColimit_modYoneda_map_modExtend`: presentation-independent colimit cokernel coforks, canonical natural isomorphism `modYoneda ⋙ modExtend Φ ≅ Φ`, and preservation of cokernels of representable morphisms.
- `TauCeti.modExtendNatTrans`, `TauCeti.whiskerLeft_modYoneda_modExtendNatTrans`, `TauCeti.cokernel_π_modExtendPresentationIso_inv_natTrans_hom`, `TauCeti.modExtendNatTrans_id`, `TauCeti.modExtendNatTrans_comp`, `TauCeti.modExtendNatTrans_zero`, `TauCeti.modExtendNatTrans_add`: functoriality and additivity of `modExtend` on natural transformations.
- `TauCeti.modExtendCompModYonedaIso`, `TauCeti.whiskerLeft_modYoneda_modExtendCompModYonedaIso_hom`, `TauCeti.whiskerLeft_modYoneda_modExtendCompModYonedaIso_inv`: canonical reconstruction `modExtend (modYoneda ⋙ Ψ) ≅ Ψ` for additive functors `Ψ : mod C ⥤ D` preserving cokernels of representable morphisms.

**Sources**: [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; Freyd 1964, *Abelian categories*; [Auslander 1966](https://doi.org/10.1007/978-3-642-99902-4_8), *Coherent Functors*; [Krause 1998](https://doi.org/10.4064/cm-75-1-105-132), *Functors on locally finitely presented additive categories*


