# Bicategory

Area `PaperLib.CategoryTheory.Bicategory` of DeepMind's PaperLib: 19 modules, 979 public theorems, 522 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Biadjunction` | 6 | Biadjunctions Between Pseudofunctors |
| `Biequivalence` | 22 | Postcomposition, Biequivalence Evaluation, Whitehead Witnesses, and Strictification |
| `BizeroObject/EquivalenceDuality` | 115 | Bicategorical Bizero Objects, Two-Monomorphisms, Two-Kernels, and Equivalence Duality |
| `CentralCocycleYoneda` | 91 | Central Cocycle Yoneda Pseudofunctor Bridge |
| `ColaxAdjunction` | 17 | Colax Adjunctions Between Pseudofunctors |
| `CommaObject` | 34 | Comma Cones and Universal Comma Objects in Bicategories |
| `Fractions/Basic` | 29 | Bicategories of Fractions and Cofinal Subclasses |
| `Homotopy` | 83 | Internal Equivalences, Two-Out-of-Six, and the Classifying Category of a Bicategory |
| `KacMoodyCategory` | 74 | The Presented Type-A Kac--Moody 2-Category |
| `KacMoodyExpr` | 54 | Generating 1-Morphisms, Formal 2-Cell Expressions, and Relations for Kac--Moody 2-Categories |
| `LaxSlice` | 56 | Lax Slice and Pseudo-Slice Strict 2-Categories |
| `Monad` | 57 | Formal Theory of Monads, Adjunction Monads, and Eilenberg–Moore Objects in Bicategories |
| `MoritaDuality` | 62 | Bicategorical Morita Duality, Eckmann–Hilton Units, Action Matching, and Categorical Traces |
| `Pseudomonad` | 28 | Pseudomonads, 2-Monads, and Colax Algebras |
| `StrictTwoAdjunction` | 102 | Strict 2-Natural Transformations, Strict 2-Adjunctions, and Street's Criterion |
| `StrictTwoFunctor` | 40 | Strict 2-Natural Transformations, Functor 2-Categories, and Icons |
| `TwoCellDual` | 52 | Two-Cell Dual Bicategories, Reflections, Coreflections, and Strict Lali/Rari Adjunctions |
| `WalkingMonad` | 31 | Strict Monoidal Categories and the Walking Monad and Comonad |
| `Yoneda` | 26 | Strict Functor Bicategories and the Bicategorical Yoneda Lemma |

### Biadjunctions Between Pseudofunctors

`PaperLib.CategoryTheory.Bicategory.Biadjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Bicategory/Biadjunction.lean) · 6 public theorems · 16 definitions · 561 lines

This module formalizes biadjunctions `L ⊣ᵖ R` between pseudofunctors `L : B ⥤ᵖ C` and `R : C ⥤ᵖ B` of bicategories via unit and counit strong transformations satisfying the triangle identities up to invertible modifications, together with the induced equivalence of hom-categories `(L.obj b ⟶ c) ≌ (b ⟶ R.obj c)`, lifting of ordinary categorical adjunctions on locally discrete bicategories, and concrete `[Nontrivial]` witnesses:

1. **Biadjunctions (`CategoryTheory.Pseudofunctor.Biadjunction`)**: unit `unit : Pseudofunctor.id B ⟶ L.comp R`, counit `counit : R.comp L ⟶ Pseudofunctor.id C`, and invertible triangle modifications `leftTriangle` and `rightTriangle` in `B ⥤ᵖ C` and `C ⥤ᵖ B`, together with componentwise 2-isomorphisms `leftTriangleApp` and `rightTriangleApp`.
2. **Hom-category equivalence (`Biadjunction.homEquivFunctor`, `Biadjunction.homEquivInverse`, `Biadjunction.homEquivalence`)**: the canonical adjoint equivalence `(L.obj b ⟶ c) ≌ (b ⟶ R.obj c)` induced by `unit` and `counit`, together with naturality and transpose identities.
3. **Locally discrete adjunction lift and witnesses (`Adjunction.toBiadjunction`, `LocallyDiscrete.idBiadjunction`)**: lifting any categorical adjunction `L ⊣ R` to `Biadjunction L.toPseudofunctor R.toPseudofunctor`, and a concrete witness on `LocallyDiscrete (Fin 2)`.

**Main declarations**

- `CategoryTheory.Pseudofunctor.compIdInv`, `CategoryTheory.Pseudofunctor.compAssocInv`: canonical inverse strong transformations to the right unitor and associator of pseudofunctor composition.
- `CategoryTheory.Pseudofunctor.Biadjunction`: biadjunction data and triangle isomorphisms between pseudofunctors `L : B ⥤ᵖ C` and `R : C ⥤ᵖ B`.
- `CategoryTheory.Pseudofunctor.Biadjunction.leftTriangleApp`, `CategoryTheory.Pseudofunctor.Biadjunction.rightTriangleApp`: componentwise triangle 2-isomorphisms `L.map (η.app b) ≫ ε.app (L.obj b) ≅ 𝟙 (L.obj b)` and `η.app (R.obj c) ≫ R.map (ε.app c) ≅ 𝟙 (R.obj c)`.
- `CategoryTheory.Pseudofunctor.Biadjunction.homEquivFunctor`, `CategoryTheory.Pseudofunctor.Biadjunction.homEquivInverse`, `CategoryTheory.Pseudofunctor.Biadjunction.homEquivalence`: induced equivalence of hom-categories `(L.obj b ⟶ c) ≌ (b ⟶ R.obj c)`.
- `CategoryTheory.Adjunction.toBiadjunction`, `CategoryTheory.LocallyDiscrete.idBiadjunction`: lifting ordinary adjunctions to biadjunctions on locally discrete bicategories and a concrete `[Nontrivial]` witness.

**Sources**: [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Lack 2010](https://doi.org/10.1007/978-1-4419-1524-5_4), *A 2-categories companion*


### Postcomposition, Biequivalence Evaluation, Whitehead Witnesses, and Strictification

`PaperLib.CategoryTheory.Bicategory.Biequivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Bicategory/Biequivalence.lean) · 22 public theorems · 11 definitions · 456 lines

Two-categorical calculus of functor bicategories and biequivalences on arbitrary bicategories, unifying onto the canonical declarations in `PaperLib.CategoryTheory.HigherDimensional` (`InternalEquivalence`, `Biequivalence`, `Strictification`), verified under standard Lean axioms:

1. **Postcomposition pseudofunctor and biequivalence calculus**: right whiskering of modifications (`whiskerRight₂`), coherence modifications (`whiskerRightId`, `whiskerRightComp`), the postcomposition pseudofunctor `postcomp : (B ⥤ᵖ B') ⥤ᵖ (B ⥤ᵖ C)` extending `Pseudofunctor.whiskerRight`, and objectwise unit/counit adjoint equivalences (`Biequivalence.{unitObjEquiv, counitObjEquiv}`).
2. **Local equivalence detection**: `Pseudofunctor.nonempty_iso_map_iff` for `[F.IsLocalEquivalence]`, complementing `Pseudofunctor.{isEquivalence_map_iff, nonempty_equivalence_obj_iff}` and `StrongTrans.{equivOfApp, isEquivalence_app, isEquivalence_iff}`.
3. **Independence witnesses for Whitehead's theorem**: concrete `[Nontrivial]` bicategory witnesses (`punitToBoolPseudofunctor` and `singleObjZModTwoToPUnitPseudofunctor`) separating `Pseudofunctor.IsLocalEquivalence` and `Pseudofunctor.IsBiessSurj` against `Pseudofunctor.isBiequivalence_iff`.
4. **Classifying-category equivalence under Yoneda strictification**: `Bicategory.yonedaStrictificationHoCatEquivalence : HoCat B ≌ HoCat (YonedaStrictification B)` and `instIsEquivalenceMapHoCatToYonedaStrictification`, building on `Bicategory.{YonedaStrictification, toYonedaStrictification, yonedaStrictificationBiequivalence}`.

**Main definitions**

- `CategoryTheory.Pseudofunctor.whiskerRightId`, `CategoryTheory.Pseudofunctor.whiskerRightComp`, `CategoryTheory.Pseudofunctor.whiskerRight₂`, `CategoryTheory.Pseudofunctor.postcomp`: right whiskering of modifications, coherence modifications, and postcomposition pseudofunctor `(B ⥤ᵖ B') ⥤ᵖ (B ⥤ᵖ C)`.
- `Biequivalence.unitObjEquiv`, `Biequivalence.counitObjEquiv`: objectwise unit and counit adjoint equivalences extracted from a biequivalence.
- `CategoryTheory.Bicategory.punitToBoolFunctor`, `CategoryTheory.Bicategory.punitToBoolPseudofunctor`, `CategoryTheory.Bicategory.singleObjZModTwoToPUnitFunctor`, `CategoryTheory.Bicategory.singleObjZModTwoToPUnitPseudofunctor`: explicit witness functors and pseudofunctors separating local equivalence from biessential surjectivity.
- `CategoryTheory.Bicategory.yonedaStrictificationHoCatEquivalence`: classifying-category equivalence `HoCat B ≌ HoCat (YonedaStrictification B)` induced by Yoneda strictification.

**Main results**

- `CategoryTheory.Pseudofunctor.whiskerRightId_hom_as_app`, `CategoryTheory.Pseudofunctor.whiskerRightId_inv_as_app`, `CategoryTheory.Pseudofunctor.whiskerRightComp_hom_as_app`, `CategoryTheory.Pseudofunctor.whiskerRightComp_inv_as_app`, `CategoryTheory.Pseudofunctor.whiskerRight₂_as_app`, `CategoryTheory.Pseudofunctor.postcomp_obj`, `CategoryTheory.Pseudofunctor.postcomp_map`, `CategoryTheory.Pseudofunctor.postcomp_map₂_as_app`, `CategoryTheory.Pseudofunctor.postcomp_mapId`, `CategoryTheory.Pseudofunctor.postcomp_mapComp`: component and projection API for `postcomp` and right whiskering.
- `Biequivalence.unitObjEquiv_hom`, `Biequivalence.unitObjEquiv_inv`, `Biequivalence.counitObjEquiv_hom`, `Biequivalence.counitObjEquiv_inv`: forward and inverse `1`-morphism components of objectwise biequivalence evaluation.
- `CategoryTheory.Pseudofunctor.nonempty_iso_map_iff`: `2`-isomorphism detection for local equivalences.
- `CategoryTheory.Bicategory.instNontrivialLocallyDiscreteBool`, `CategoryTheory.Bicategory.isLocalEquivalence_punitToBoolPseudofunctor`, `CategoryTheory.Bicategory.not_isBiessSurj_punitToBoolPseudofunctor`, `CategoryTheory.Bicategory.not_isBiequivalence_punitToBoolPseudofunctor`, `CategoryTheory.Bicategory.instNontrivialSingleObjZModTwoHom`, `CategoryTheory.Bicategory.isBiessSurj_singleObjZModTwoToPUnitPseudofunctor`, `CategoryTheory.Bicategory.not_isLocalEquivalence_singleObjZModTwoToPUnitPseudofunctor`, `CategoryTheory.Bicategory.not_isBiequivalence_singleObjZModTwoToPUnitPseudofunctor`: independence witnesses separating local equivalence from biessential surjectivity.
- `CategoryTheory.Bicategory.instNontrivialYonedaStrictification`, `CategoryTheory.Bicategory.yonedaStrictificationHoCatEquivalence_functor`, `CategoryTheory.Bicategory.instIsEquivalenceMapHoCatToYonedaStrictification`: nontriviality inheritance and equivalence of classifying categories under `toYonedaStrictification`.

**Sources**: [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*; [Gordon, Power & Street 1995](https://doi.org/10.1090/memo/0558), *Coherence for tricategories*; [Lack 2010](https://doi.org/10.1007/978-1-4419-1524-5_4), *A 2-categories companion*


### Bicategorical Bizero Objects, Two-Monomorphisms, Two-Kernels, and Equivalence Duality

`PaperLib.CategoryTheory.Bicategory.BizeroObject.EquivalenceDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Bicategory/BizeroObject/EquivalenceDuality.lean) · 115 public theorems · 30 definitions · 1,220 lines

This module develops the general theory of bizero and strong bizero objects, essentially null `1`-morphisms, trivial objects, faithful and `2`-monic/`2`-epic `1`-morphisms, `2`-kernels and `2`-cokernels, 1-cell opposite duality via `Bᵒᵖ`, and discretisation bridges for `LocallyDiscrete C`:

1. **Internal equivalences in `Bᵒᵖ`**: `isEquivalence_op_iff` and `isEquivalence_unop_iff`.
2. **Bizero and strong bizero objects (`IsBizero`, `HasBizero`, `FactorsThrough`, `IsStrongBizero`, `HasStrongBizero`)**: equivalence of all bizero objects, uniqueness of `2`-cells into morphisms factoring through a strong bizero object, and propagation of strongness across bizero objects.
3. **Essentially null morphisms and trivial objects (`bizeroObj`, `nullHom`, `IsEssNull`, `IsTrivialObj`, `ReflectsNull`, `CoreflectsNull`)**: choice-independence of `IsEssNull`, contractibility of parallel `2`-cells between essentially null `1`-morphisms, characterization of trivial objects as bizero objects, and `Bᵒᵖ` duality.
4. **Faithful `1`-cells, `2`-monomorphisms, and `2`-epimorphisms (`IsFaithful1Cell`, `IsCofaithful1Cell`, `IsTwoMono`, `IsTwoEpi`)**: representable characterizations via `postcomp` and `precomp`, `2`-isomorphism lifting, closure under composition and `2`-isomorphisms, and reflection/coreflection of null `1`-morphisms.
5. **`2`-kernels and `2`-cokernels (`IsTwoKernel`, `IsTwoCokernel`)**: `Bᵒᵖ` duality, uniqueness up to internal equivalence, invariance under `2`-isomorphisms, and triviality of `2`-kernels of `2`-monomorphisms (and dually `2`-cokernels of `2`-epimorphisms).
6. **Discretisation bridges (`LocallyDiscrete C`)**: exact equivalence between `1`-categorical zero objects, monomorphisms, epimorphisms, kernels, and cokernels in `C` and their bicategorical counterparts in `LocallyDiscrete C`, together with a concrete nontrivial existence theorem.

**Main definitions**

- `PaperLib.CategoryTheory.Bicategory.IsBizero`, `PaperLib.CategoryTheory.Bicategory.HasBizero`, `PaperLib.CategoryTheory.Bicategory.FactorsThrough`, `PaperLib.CategoryTheory.Bicategory.IsStrongBizero`, `PaperLib.CategoryTheory.Bicategory.HasStrongBizero`: bizero objects, factorization, and strong bizero objects in a bicategory.
- `PaperLib.CategoryTheory.Bicategory.bizeroObj`, `PaperLib.CategoryTheory.Bicategory.toBizero`, `PaperLib.CategoryTheory.Bicategory.fromBizero`, `PaperLib.CategoryTheory.Bicategory.nullHom`, `PaperLib.CategoryTheory.Bicategory.IsEssNull`, `PaperLib.CategoryTheory.Bicategory.IsTrivialObj`: chosen bizero object, null `1`-morphisms, essentially null `1`-morphisms, and trivial objects.
- `PaperLib.CategoryTheory.Bicategory.ReflectsNull`, `PaperLib.CategoryTheory.Bicategory.CoreflectsNull`, `PaperLib.CategoryTheory.Bicategory.IsFaithful1Cell`, `PaperLib.CategoryTheory.Bicategory.IsCofaithful1Cell`, `PaperLib.CategoryTheory.Bicategory.IsTwoMono`, `PaperLib.CategoryTheory.Bicategory.IsTwoEpi`: faithful/cofaithful `1`-cells, `2`-monomorphisms, `2`-epimorphisms, and reflection/coreflection of null morphisms.
- `PaperLib.CategoryTheory.Bicategory.IsTwoKernel`, `PaperLib.CategoryTheory.Bicategory.IsTwoCokernel`: `2`-kernels and `2`-cokernels in a bicategory admitting a strong bizero object.

**Main results**

- `PaperLib.CategoryTheory.Bicategory.isEquivalence_op_iff`, `PaperLib.CategoryTheory.Bicategory.isEquivalence_unop_iff`, `PaperLib.CategoryTheory.Bicategory.isEquivalence_tfae_rep`: `1`-cell opposite duality and representable characterization of internal equivalences.
- `PaperLib.CategoryTheory.Bicategory.isBizero_iff_unique`, `PaperLib.CategoryTheory.Bicategory.IsBizero.isEquivalence_of_isBizero`, `PaperLib.CategoryTheory.Bicategory.IsStrongBizero.of_isBizero`, `PaperLib.CategoryTheory.Bicategory.unique_hom_of_isEssNull`, `PaperLib.CategoryTheory.Bicategory.isTrivialObj_iff_isBizero`: uniqueness of bizero objects, transfer of strongness, contractibility of `2`-cells between essentially null morphisms, and equivalence of triviality with being bizero.
- `PaperLib.CategoryTheory.Bicategory.isTwoMono_iff_forall_full_faithful`, `PaperLib.CategoryTheory.Bicategory.isTwoEpi_iff_forall_full_faithful`, `PaperLib.CategoryTheory.Bicategory.IsTwoMono.reflectsNull`, `PaperLib.CategoryTheory.Bicategory.IsTwoEpi.coreflectsNull`: representable characterizations, closure properties, and null-reflection for `2`-monomorphisms and `2`-epimorphisms.
- `PaperLib.CategoryTheory.Bicategory.IsTwoKernel.exists_equivalence`, `PaperLib.CategoryTheory.Bicategory.IsTwoCokernel.exists_equivalence`, `PaperLib.CategoryTheory.Bicategory.IsTwoMono.isTrivialObj_of_isTwoKernel`, `PaperLib.CategoryTheory.Bicategory.IsTwoEpi.isTrivialObj_of_isTwoCokernel`: uniqueness, invariance, `Bᵒᵖ` duality, and triviality of `2`-kernels and `2`-cokernels.
- `PaperLib.CategoryTheory.Bicategory.isZero_iff_isBizero_locallyDiscrete`, `PaperLib.CategoryTheory.Bicategory.hasZeroObject_iff_hasStrongBizero_locallyDiscrete`, `PaperLib.CategoryTheory.Bicategory.isTwoMono_toLoc_iff_mono`, `PaperLib.CategoryTheory.Bicategory.isTwoEpi_toLoc_iff_epi`, `PaperLib.CategoryTheory.Bicategory.isTwoKernel_toLoc_iff_nonempty_isLimit`, `PaperLib.CategoryTheory.Bicategory.isTwoCokernel_toLoc_iff_nonempty_isColimit`, `PaperLib.CategoryTheory.Bicategory.exists_nontrivial_hasStrongBizero`: locally discrete discretisation bridges and nontrivial existence witness.

**Sources**: [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Bénabou 1967](https://doi.org/10.1007/bfb0074299), *Introduction to bicategories*; [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*


### Central Cocycle Yoneda Pseudofunctor Bridge

`PaperLib.CategoryTheory.Bicategory.CentralCocycleYoneda` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Bicategory/CentralCocycleYoneda.lean) · 91 public theorems · 32 definitions · 1,400 lines

Bridges central `2`-cocycle pseudofunctors `LocallyDiscrete (SingleObj G) ⥤ᵖ Cat` (`TauCeti.centralCocyclePseudofunctor`, `TauCeti.centralCocycleStrongTrans`, `TauCeti.centralUnitIso`) with the strict functor-bicategory structure and bicategorical Yoneda lemma (`CategoryTheory.Pseudofunctor.StrongTrans.ext`, `CategoryTheory.Bicategory.yonedaEval`, `CategoryTheory.Bicategory.yonedaLift`, `CategoryTheory.Bicategory.yonedaLemmaEquiv`), proved strictly under standard Lean axioms.

**Main results**

- **Central `2`-cocycles, coboundaries, and coherence in `Cat`**: `IsCentralCocycle₂`, `IsCentralCoboundary₂`, `centralCoboundary₂`, normalization (`apply_one_right`, `apply_one_left`), pointwise group closure, and pentagon/left-unitor/right-unitor coherence identities in `Cat` for `TauCeti.centralCocyclePseudofunctor`.
- **Central scalar gauge transformations and classification**: `centralCocycleStrongTransHom`, `centralCocycleStrongTrans_naturality_simp`, identity/composition/inverse gauges (`centralCocycleStrongTransIso`), classification of modifications (`centralGaugeModEquiv`, `centralCocycleStrongTrans_iso_iff_eq`, `centralCocycleStrongTransEndMulEquiv`, `centralCocycleStrongTransAutMulEquiv`), and self-gauge embeddings (`centralSelfGaugeEquiv`, `centralSelfGaugeEndHom`, `centralSelfGaugeAutHom`).
- **Contravariant central-cocycle presheaves and bicategorical Yoneda representation**: `singleObjOpToLocallyDiscrete`, `locallyDiscreteToSingleObjOp`, `centralCocyclePresheaf`, `centralCocyclePresheaf_eq_comp`, `centralCocyclePresheafStrongTrans`, `centralCocycleYonedaEvalIso`, `centralCocycleYonedaEquiv`, `yonedaLiftObj` naturality, and postcomposition compatibility (`centralCocyclePostcompYonedaEvalIso`, `centralCocycleYonedaLiftPostcompIso`).
- **Concrete non-vacuity and sharpness witnesses**: on `G = ℤˣ` and `C = SingleObj ℤˣ`, `intUnitsCenterUnit ≠ 1`, nontrivial non-coboundary `2`-cocycle `intUnitsNontrivialCocycle₂`, nontrivial coboundary witness, and nontrivial Yoneda evaluation instantiations.

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*


### Colax Adjunctions Between Pseudofunctors

`PaperLib.CategoryTheory.Bicategory.ColaxAdjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Bicategory/ColaxAdjunction.lean) · 17 public theorems · 21 definitions · 1,079 lines

This module develops colax adjunctions `F ⊣_c U` between pseudofunctors `F : C ⥤ᵖ D` and `U : D ⥤ᵖ C` of bicategories (Gray 1974, Section I.7.1; Bunge 1974; Betti–Carboni–Street–Walters 1983), proves that pseudofunctors preserve colax natural transformations under precomposition and postcomposition, establishes the induced family of ordinary hom-category adjunctions `(A ⟶ U.obj B) ⇄ (F.obj A ⟶ B)` via the swallowtail identities, embeds strict 2-adjunctions into colax adjunctions, and exhibits a concrete non-degenerate colax adjunction on `Cat.{0, 0}` whose right triangulator 2-cell is non-invertible. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CategoryTheory.Pseudofunctor.precompOplaxTrans`, `CategoryTheory.Pseudofunctor.postcompOplaxTrans`: precomposition and postcomposition of colax natural transformations (`Oplax.OplaxTrans`) with oplax functors and pseudofunctors.
- `CategoryTheory.Pseudofunctor.ColaxAdjunction`: colax adjunction `(Ψ, Φ) : (ε, η) : F ⊣_c U` between pseudofunctors `F : C ⥤ᵖ D` and `U : D ⥤ᵖ C`, with colax unit `unit`, colax counit `counit`, modification components `psi` and `phi`, and swallowtail identities `swallowtail_unit` and `swallowtail_counit`.
- `CategoryTheory.Pseudofunctor.ColaxAdjunction.homLeftFunctor`, `CategoryTheory.Pseudofunctor.ColaxAdjunction.homRightFunctor`, `CategoryTheory.Pseudofunctor.ColaxAdjunction.homUnit`, `CategoryTheory.Pseudofunctor.ColaxAdjunction.homCounit`, `CategoryTheory.Pseudofunctor.ColaxAdjunction.homAdjunction`: the induced categorical adjunction `homLeftFunctor A B ⊣ homRightFunctor A B` between `(A ⟶ U.obj B)` and `(F.obj A ⟶ B)`.
- `CategoryTheory.StrictPseudofunctor.TwoAdjunction`, `CategoryTheory.StrictPseudofunctor.TwoAdjunction.toColaxAdjunction`: strict 2-adjunctions between strict 2-functors and their canonical embedding into colax adjunctions.
- `locFin1_hom_eq`, `locFin1_hom₂_eq`: uniqueness lemmas for 1- and 2-morphisms in `LocallyDiscrete (Fin 1)`, used in the concrete `Fin 2` colax adjunction example.
- `CategoryTheory.terminalPointColaxAdjunction`: concrete colax adjunction `terminalCatFunctor ⊣_c pointFin2Functor` on `Cat.{0, 0}` picking out the terminal object `1`.

**Main results**

- `CategoryTheory.Pseudofunctor.map₂_associator_inv`, `CategoryTheory.Pseudofunctor.map₂_leftUnitor_inv`, `CategoryTheory.Pseudofunctor.map₂_rightUnitor_inv`: inverse-associator and inverse-unitor pseudofunctor coherence formulas.
- `CategoryTheory.Pseudofunctor.ColaxAdjunction.homAdjunction_left_triangle`, `CategoryTheory.Pseudofunctor.ColaxAdjunction.homAdjunction_right_triangle`: triangle identities for the induced hom-category adjunctions derived from modification naturality and swallowtail identities.
- `CategoryTheory.exists_nontrivial_colaxAdjunction`: concrete witness on `Cat.{0, 0}` whose right triangulator 2-cell is non-invertible.

**Sources**: [Gray 1974](https://doi.org/10.1007/bfb0061280), *Formal Category Theory: Adjointness for 2-Categories*; [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Bunge 1974](https://doi.org/10.1090/s0002-9947-1974-0344305-0), *Coherent extensions and relational algebras*; [Betti, Carboni, Street & Walters 1983](https://doi.org/10.1016/0022-4049(83)90100-7), *Variation through enrichment*


### Comma Cones and Universal Comma Objects in Bicategories

`PaperLib.CategoryTheory.Bicategory.CommaObject` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Bicategory/CommaObject.lean) · 34 public theorems · 22 definitions · 698 lines

We develop the theory of comma cones and universal comma objects in an arbitrary bicategory (following Street 1974 and Lack 2010), together with their canonical construction in the strict bicategory `CategoryTheory.Cat` via `CategoryTheory.Comma`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CategoryTheory.Bicategory.CommaCone`, `CategoryTheory.Bicategory.CommaConeAt`, `CategoryTheory.Bicategory.CommaConeAt.Hom`, `CategoryTheory.Bicategory.instCategoryCommaConeAt`: comma cones and fixed-apex cone categories.
- `CategoryTheory.Bicategory.CommaCone.atPt`, `CategoryTheory.Bicategory.CommaCone.whiskerLeftObj`, `CategoryTheory.Bicategory.CommaCone.whiskerLeftFunctor`: tautological cone and left whiskering comparison functor.
- `CategoryTheory.Bicategory.IsCommaObject`, `CategoryTheory.Bicategory.IsCommaObject.equiv`, `CategoryTheory.Bicategory.IsCommaObject.lift`, `CategoryTheory.Bicategory.IsCommaObject.liftConeIso`, `CategoryTheory.Bicategory.IsCommaObject.liftFstIso`, `CategoryTheory.Bicategory.IsCommaObject.liftSndIso`, `CategoryTheory.Bicategory.IsCommaObject.homEquiv`: universal comma objects and their `1`- and `2`-dimensional universal constructions.
- `CategoryTheory.Cat.commaCone`, `CategoryTheory.Cat.commaConeLiftObj`, `CategoryTheory.Cat.commaConeInverse`, `CategoryTheory.Cat.Hom.ofNatIso`, `CategoryTheory.Cat.commaConeEquiv`: realization of comma objects in `Cat` via `Comma`.
- `CategoryTheory.Cat.constPUnitTypeCommaCone`: degenerate constant `PUnit` comma cone in `Cat.{0, 1}`.

**Main results**

- `CategoryTheory.Bicategory.CommaConeAt.hom_ext`, `CategoryTheory.Bicategory.CommaConeAt.fstIso`, `CategoryTheory.Bicategory.CommaConeAt.sndIso`, `CategoryTheory.Bicategory.CommaConeAt.isoMk`: extensionality and isomorphism characterization in `CommaConeAt W f g`.
- `CategoryTheory.Bicategory.isCommaObject_iff`, `CategoryTheory.Bicategory.IsCommaObject.ofEquivalence`, `CategoryTheory.Bicategory.IsCommaObject.lift_cell`, `CategoryTheory.Bicategory.IsCommaObject.whiskerLeftFunctor_map_homEquiv_symm`, `CategoryTheory.Bicategory.IsCommaObject.homEquiv_symm_whiskerRight_fst`, `CategoryTheory.Bicategory.IsCommaObject.homEquiv_symm_whiskerRight_snd`: equivalence characterization, transfer criterion, and `1`- and `2`-cell coherence for comma objects.
- `CategoryTheory.Cat.instIsCommaObjectCommaCone`: universality of `Cat.commaCone F G` in `Cat`.
- `CategoryTheory.Cat.instNontrivialCommaConeAtPUnitTypeId`, `CategoryTheory.Cat.nontrivial_commaConeAt_punit_typeId`, `CategoryTheory.Cat.isCommaObject_commaCone_typeId`, `CategoryTheory.Cat.not_isCommaObject_constPUnitTypeCommaCone`, `CategoryTheory.Cat.exists_not_isCommaObject_typeId`: nontriviality, positive, and sharpness witnesses on `Cat.of (Type 0)` in `Cat.{0, 1}`.

**Sources**: [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Gray 1974](https://doi.org/10.1007/bfb0061280), *Formal Category Theory: Adjointness for 2-Categories*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Street 1974](https://doi.org/10.1007/bfb0063102), *Fibrations and Yoneda's lemma in a 2-category*; [Lack 2010](https://doi.org/10.1007/978-1-4419-1524-5_4), *A 2-categories companion*


### Bicategories of Fractions and Cofinal Subclasses

`PaperLib.CategoryTheory.Bicategory.Fractions.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Bicategory/Fractions/Basic.lean) · 29 public theorems · 17 definitions · 1,296 lines

This module develops Pronk's bicategorical calculus of fractions (`HasBicategoryOfFractions`), local essential smallness for bicategories (`LocallyEssentiallySmall`), cofinal and locally small cofinal subclasses of `1`-morphisms (`IsCofinalIn`, `IsLocallySmallClass`, `IsLocallySmallCofinalIn`), and the hom-categories `Fraction W x y` of the bicategory of fractions `B[W⁻¹]`.

**Main declarations**

- `CategoryTheory.Bicategory.LocallyEssentiallySmall`: predicate on a bicategory `B` asserting that every hom-category `x ⟶ y` is `w'`-essentially small, with `locallyEssentiallySmall_iff` and `instEssentiallySmallHom`.
- `CategoryTheory.Bicategory.IsCofinalIn`: cofinality `IsCofinalIn A' A` of a subclass `A'` inside `A`, with reflexivity `IsCofinalIn.refl` and transitivity `IsCofinalIn.trans`.
- `CategoryTheory.Bicategory.IsLocallySmallClass`, `CategoryTheory.Bicategory.IsLocallySmallCofinalIn`: local smallness of target-fixed slices and locally small cofinal subclasses, with `IsLocallySmallCofinalIn.trans_isCofinalIn`.
- `CategoryTheory.Bicategory.HasBicategoryOfFractions`: Pronk's axioms BF1–BF4 for a class `W : MorphismProperty B` of `1`-morphisms, with `HasBicategoryOfFractions.id_mem`.
- `CategoryTheory.Bicategory.Fraction`, `CategoryTheory.Bicategory.TwoCellRep`, `CategoryTheory.Bicategory.TwoCellRel`, `CategoryTheory.Bicategory.TwoCell`, `CategoryTheory.Bicategory.instCategoryFraction`, `CategoryTheory.Bicategory.Fraction.isoOfPrecomp`: `1`-morphisms, `2`-cell representatives, Pronk's equivalence relation, the hom-category structure on `Fraction W x y`, and precomposition isomorphism of fractions.

**Sources**: [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Pronk 1996](https://openalex.org/W1494438368), *Etendues and stacks as bicategories of fractions*


### Internal Equivalences, Two-Out-of-Six, and the Classifying Category of a Bicategory

`PaperLib.CategoryTheory.Bicategory.Homotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Bicategory/Homotopy.lean) · 83 public theorems · 26 definitions · 984 lines

This module develops unit adjointification and pseudofunctorial transport of internal adjoint equivalences in arbitrary bicategories, characterizes internal equivalence `1`-morphisms in four equivalent ways (adjoint equivalence, bi-invertibility, postcomposition equivalences, and precomposition equivalences), establishes two-out-of-three and two-out-of-six closure, and constructs the classifying (homotopy) category `HoCat B` together with its pseudofunctoriality, modification invariance, biequivalence invariance, and nontrivial separation witnesses.

**Main declarations**

- `CategoryTheory.Bicategory.adjointifyUnit`, `CategoryTheory.Bicategory.Equivalence.mkOfAdjointifyUnit`, `CategoryTheory.Pseudofunctor.mapEquivalence`: unit adjointification and pseudofunctorial image of internal adjoint equivalences.
- `CategoryTheory.Bicategory.IsEquivalence`, `CategoryTheory.Bicategory.IsEquivalence.asEquivalence`, `CategoryTheory.Bicategory.IsEquivalence.inv`, `CategoryTheory.Bicategory.HasLeftQuasiInverse`, `CategoryTheory.Bicategory.HasRightQuasiInverse`, `CategoryTheory.Bicategory.IsBiInvertible`, `CategoryTheory.Bicategory.isEquivalence_tfae`, `CategoryTheory.Bicategory.isEquivalence_of_two_out_of_six`: internal equivalences, four-way characterization, and two-out-of-six closure.
- `CategoryTheory.Bicategory.HoCat`, `CategoryTheory.Bicategory.isoSetoid`, `CategoryTheory.Bicategory.HoCat.quotMk`, `CategoryTheory.Bicategory.HoCat.isIso_quotMk_iff`, `CategoryTheory.Pseudofunctor.mapHoCat`, `CategoryTheory.Pseudofunctor.StrongTrans.mapHoCat`, `TauCeti.Biequivalence.hoCatEquivalence`: classifying category and biequivalence invariance.
- `CategoryTheory.Bicategory.singleObjNatOne`, `CategoryTheory.Bicategory.singleObjNatTwo`, `CategoryTheory.Bicategory.not_isBiInvertible_singleObjNatTwo`, `CategoryTheory.Bicategory.discreteBoolConstFalse`, `CategoryTheory.Bicategory.discreteBoolConstTrue`, `CategoryTheory.Bicategory.codiscreteBoolConstFalse`, `CategoryTheory.Bicategory.codiscreteBoolConstTrue`: nontrivial separation witnesses.

**Sources**: [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*; [Lack 2010](https://doi.org/10.1007/978-1-4419-1524-5_4), *A 2-categories companion*; [Bénabou 1967](https://doi.org/10.1007/bfb0074299), *Introduction to bicategories*


### The Presented Type-A Kac--Moody 2-Category

`PaperLib.CategoryTheory.Bicategory.KacMoodyCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Bicategory/KacMoodyCategory.lean) · 74 public theorems · 35 definitions · 1,015 lines

Over a commutative ring `R`, a Type-A shift quiver `Q : TypeAQuiver.ShiftQuiver I`, and an abstract weight realization `W : TypeAQuiver.WeightRealization Q`, this module constructs the **Type-A Kac--Moody 2-category** `CategoryTheory.KacMoody.KacMoodyTwoCat R Q W` as the quotient of formal 2-cell expressions `TwoExpr R Q W` by the defining congruence `TwoRel R Q W`:

- **0-cells**: weights `μ : W.Weight`, wrapped as `KacMoodyTwoCat.of μ`;
- **1-morphisms**: paths `OneMor W a b` of oriented colored strands, with strict horizontal composition given by list concatenation (`f ≫ g` in Mathlib's `Bicategory`, corresponding to placing `g` to the left of `f` in string diagrams);
- **2-morphisms**: quotient classes `Quot (@TwoRel R _ I Q W a b f g)` endowed with strict `R`-linear 2-category structure (`Bicategory`, `Bicategory.Strict`, `Preadditive`, `Linear R`, `BicategoryPreadditive`, and `BicategoryLinear R`).

**Main definitions**

- `CategoryTheory.KacMoody.KacMoodyTwoCat`: the 0-cell carrier of the presented Type-A Kac--Moody 2-category, together with its strict `R`-linear bicategory instances (`instBicategory`, `instBicategoryStrict`, `instPreadditive`, `instLinear`, `instBicategoryPreadditive`, `instBicategoryLinear`).
- `CategoryTheory.KacMoody.KacMoodyTwoCat.homMk`, `homLift`, `hom_ind`, `hom_ind₂`: quotient projection, lifting, and induction principles for 2-morphisms.
- `CategoryTheory.KacMoody.KacMoodyTwoCat.E`, `F`, `dot`, `dotPow`, `crossing`, `crossingBack`, `rightCup`, `rightCap`, `rightCrossing`, `rightCrossingDiag`, `leftCrossing`, `leftCrossingDiag`, `invCup`, `invCap`, `downDot`, `braidLeft`, `braidRight`: generating and derived 1-morphisms and 2-morphisms.

**Main results**

- `CategoryTheory.KacMoody.KacMoodyTwoCat.km1_left_eq`, `km1_right_eq`, `km1_left_ne`, `km1_right_ne`, `km2_cases`, `km3_cases`: defining KLR dot-slide, five-case quadratic, and four-case braid relations.
- `CategoryTheory.KacMoody.KacMoodyTwoCat.right_zigzag_E`, `right_zigzag_F`, `rightCrossingIso`, `isIso_rightCrossing_of_ne`, `inv_neg_FE`, `inv_neg_EF`, `inv_neg_cross_cap`, `inv_neg_cup_cross`, `inv_neg_cup_cap`, `inv_pos_EF`, `inv_pos_FE`, `inv_pos_cross_cap`, `inv_pos_cup_cross`, `inv_pos_cup_cap`: right adjunction zigzags, mixed-color crossing invertibility, and weight-dependent `sl₂` inversion relations.
- `CategoryTheory.KacMoody.KacMoodyTwoCat.nonempty_aInfty`, `of_zero_ne_of_fundamentalWeight_aInfty`: non-vacuity witnesses on the Type-`A_∞` quiver.

**Sources**: [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Khovanov & Lauda 2008](https://doi.org/10.48550/arxiv.0807.3250), *A diagrammatic approach to categorification of quantum groups III*; [Rouquier 2008](https://doi.org/10.48550/arxiv.0812.5023), *2-Kac-Moody algebras*; [Brundan 2016](https://doi.org/10.1007/s00208-015-1207-y), *On the definition of Kac–Moody 2-category*; [Khovanov & Lauda 2010](https://doi.org/10.1016/j.aim.2010.06.003), *A categorification of quantum sl(2)*


### Generating 1-Morphisms, Formal 2-Cell Expressions, and Relations for Kac--Moody 2-Categories

`PaperLib.CategoryTheory.Bicategory.KacMoodyExpr` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Bicategory/KacMoodyExpr.lean) · 54 public theorems · 39 definitions · 873 lines

Over a commutative ring `R`, a Type-A shift quiver `Q : TypeAQuiver.ShiftQuiver I`, and an abstract weight realization `W : TypeAQuiver.WeightRealization Q`, this module constructs the syntactic presentation data for the Type-A Kac--Moody 2-category (Khovanov--Lauda, Rouquier, and Brundan):

- **Preadditive and `R`-linear bicategories**: `BicategoryPreadditive` and `BicategoryLinear`, recording additivity and `R`-linearity of left and right whiskering, together with iterated endomorphism powers `dotPowOf` and strict target transport helpers `transportTarget`, `transportTwo`.
- **1-morphism words and paths**: `OneMorStep`, `stepTarget`, `wordTarget`, and `OneMor W a b`, representing oriented colored strands (`up i` for `E_i` and `down i` for `F_i`) with strict composition given by list concatenation.
- **2-cell generators, formal expressions, and defining relations**: `TwoGen W`, `TwoExpr R Q W`, composite diagrammatic expressions (`rightCrossingExpr`, `rightCrossingDiagExpr`, `braidLeftExpr`, `braidRightExpr`), and the defining congruence relation `TwoRel R Q W` encoding strict `R`-linear 2-category axioms, the KLR dot-slide `(KM1)`, five-case quadratic `(KM2)`, and four-case braid `(KM3)` relations, right adjunction zigzags, and weight-dependent inversion relations.

**Main declarations**

- `CategoryTheory.KacMoody.BicategoryPreadditive`, `CategoryTheory.KacMoody.BicategoryLinear`: preadditive and `R`-linear whiskering axioms for bicategories.
- `CategoryTheory.KacMoody.dotPowOf`, `CategoryTheory.KacMoody.transportTarget`, `CategoryTheory.KacMoody.transportTwo`: endomorphism powers and strict target transport helpers.
- `CategoryTheory.KacMoody.OneMorStep`, `CategoryTheory.KacMoody.stepTarget`, `CategoryTheory.KacMoody.wordTarget`, `CategoryTheory.KacMoody.OneMor`: 1-morphism step alphabet, weight shifts, and strict 1-morphism paths.
- `CategoryTheory.KacMoody.TwoGen`, `CategoryTheory.KacMoody.TwoExpr`, `CategoryTheory.KacMoody.TwoRel`: generating 2-morphisms, formal `R`-linear 2-cell expressions, and the defining congruence relation.

**Sources**: [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Khovanov & Lauda 2008](https://doi.org/10.48550/arxiv.0807.3250), *A diagrammatic approach to categorification of quantum groups III*; [Rouquier 2008](https://doi.org/10.48550/arxiv.0812.5023), *2-Kac-Moody algebras*; [Brundan 2016](https://doi.org/10.1007/s00208-015-1207-y), *On the definition of Kac–Moody 2-category*


### Lax Slice and Pseudo-Slice Strict 2-Categories

`PaperLib.CategoryTheory.Bicategory.LaxSlice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Bicategory/LaxSlice.lean) · 56 public theorems · 35 definitions · 868 lines

For a strict 2-category `K` and a fixed object `X : K`, this module constructs the lax slice strict 2-category `LaxSlice K X` and the pseudo-slice (triangles commuting up to invertible 2-cell) strict 2-category `PseudoSlice K X`, establishes local smallness and local essential smallness of their hom-categories, proves strict commutative-square lifting and representably fully faithful (`ff`) 1-morphism lifting, and provides concrete non-`(2,1)` witnesses in `Cat`.

**Main declarations**

- `CategoryTheory.Bicategory.LaxSlice`, `CategoryTheory.Bicategory.LaxSlice.Hom`, `CategoryTheory.Bicategory.LaxSlice.TwoHom`, `CategoryTheory.Bicategory.LaxSlice.instBicategory`, `CategoryTheory.Bicategory.LaxSlice.instStrict`: the lax slice strict 2-category over `X : K` with lax triangles `left ≫ Z₂.hom ⟶ Z₁.hom`.
- `CategoryTheory.Bicategory.PseudoSlice`, `CategoryTheory.Bicategory.PseudoSlice.Hom`, `CategoryTheory.Bicategory.PseudoSlice.TwoHom`, `CategoryTheory.Bicategory.PseudoSlice.instBicategory`, `CategoryTheory.Bicategory.PseudoSlice.instStrict`: the pseudo-slice strict 2-category over `X : K` with 2-isomorphism triangles `left ≫ Z₂.hom ≅ Z₁.hom`.
- `CategoryTheory.Bicategory.small_hom_laxSlice`, `CategoryTheory.Bicategory.locallySmall_hom_laxSlice`, `CategoryTheory.Bicategory.essentiallySmall_hom_laxSlice`, `CategoryTheory.Bicategory.small_hom_pseudoSlice`, `CategoryTheory.Bicategory.locallySmall_hom_pseudoSlice`, `CategoryTheory.Bicategory.essentiallySmall_hom_pseudoSlice`: smallness, local smallness, and essential smallness of hom-categories in `LaxSlice K X` and `PseudoSlice K X`.
- `CategoryTheory.Bicategory.LaxSlice.liftPullbackObj`, `CategoryTheory.Bicategory.LaxSlice.liftPullbackSnd`, `CategoryTheory.Bicategory.LaxSlice.liftPullbackFst`, `CategoryTheory.Bicategory.LaxSlice.liftPullback_condition`, `CategoryTheory.Bicategory.LaxSlice.postcomp_fullyFaithful`: strict commutative-square lifting and postcomposition fully-faithfulness lifting in `LaxSlice K X`.
- `CategoryTheory.Bicategory.PseudoSlice.liftPullbackObj`, `CategoryTheory.Bicategory.PseudoSlice.liftPullbackSnd`, `CategoryTheory.Bicategory.PseudoSlice.liftPullbackFst`, `CategoryTheory.Bicategory.PseudoSlice.liftPullback_condition`, `CategoryTheory.Bicategory.PseudoSlice.postcomp_fullyFaithful`: strict commutative-square lifting and postcomposition fully-faithfulness lifting in `PseudoSlice K X`.
- `CategoryTheory.Bicategory.CatLaxSliceWitness`: concrete non-`(2,1)` witness on `Cat` separating `LaxSlice` from `PseudoSlice` and instantiating local essential smallness, strict commutative-square lifting, and `postcomp_fullyFaithful`.

**Sources**: [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Gray 1974](https://doi.org/10.1007/bfb0061280), *Formal Category Theory: Adjointness for 2-Categories*; [Street 1974](https://doi.org/10.1007/bfb0063102), *Fibrations and Yoneda's lemma in a 2-category*; [Street 1980](https://openalex.org/W823132808), *Fibrations in bicategories*


### Formal Theory of Monads, Adjunction Monads, and Eilenberg–Moore Objects in Bicategories

`PaperLib.CategoryTheory.Bicategory.Monad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Bicategory/Monad.lean) · 57 public theorems · 50 definitions · 1,028 lines

Following Ross Street's 1972 formal theory of monads, we formalize monads in a bicategory `B` as monoid objects in `EndMonoidal a`, prove Bénabou's lax-functor delooping correspondence with `LocallyDiscrete (Discrete PUnit) ⥤ᴸ B`, construct the lax and colax monad bicategories `LaxTrans.MonadBicat B` and `OplaxTrans.MonadBicat B`, establish functorial transport of monads and comonads along lax, oplax, and pseudofunctors, construct monads and comonads from internal adjunctions `f ⊣ g` with componentwise `Cat` comparison, develop generalized `t`-algebras at stage `x : B` with their faithful conservative forgetful functor and left-adjoint free-algebra functor, prove Street's monadic adjunction recovery for universal Eilenberg–Moore objects (`Monad.IsEilenbergMoore`), construct Eilenberg–Moore objects in `Cat`, and exhibit nontrivial positive and negative witnesses in `Cat` and `MonoidalSingleObj (Type u)`.

**Main declarations**

- `CategoryTheory.Bicategory.Monad`, `CategoryTheory.Bicategory.Monad.eta`, `CategoryTheory.Bicategory.Monad.mu`, `CategoryTheory.Bicategory.Monad.isMonadHom_iff`, `CategoryTheory.Bicategory.Monad.ofLaxFromUnit`, `CategoryTheory.Bicategory.Monad.toLax`, `CategoryTheory.Bicategory.LaxTrans.MonadBicat`, `CategoryTheory.Bicategory.OplaxTrans.MonadBicat`.
- `CategoryTheory.LaxFunctor.mapMonad`, `CategoryTheory.Pseudofunctor.mapMonad`, `CategoryTheory.OplaxFunctor.mapComonad`, `CategoryTheory.Pseudofunctor.mapComonad`, `CategoryTheory.Bicategory.Adjunction.toMonad`, `CategoryTheory.Bicategory.Adjunction.toComonad`, `CategoryTheory.Adjunction.toCat_toMonad_obj`, `CategoryTheory.Adjunction.toCat_toMonad_eta_toNatTrans`, `CategoryTheory.Adjunction.toCat_toMonad_mu_toNatTrans`.
- `CategoryTheory.Bicategory.Monad.RightAlgebra`, `CategoryTheory.Bicategory.Monad.selfAlgebra`, `CategoryTheory.Bicategory.Monad.forgetAlgebra`, `CategoryTheory.Bicategory.Monad.algebraPrecomp`, `CategoryTheory.Bicategory.Monad.freeAlgebra`, `CategoryTheory.Bicategory.Monad.freeForgetAdjunction`.
- `CategoryTheory.Bicategory.Monad.emComparison`, `CategoryTheory.Bicategory.Monad.IsEilenbergMoore`, `CategoryTheory.Bicategory.Monad.IsEilenbergMoore.freeHom`, `CategoryTheory.Bicategory.Monad.IsEilenbergMoore.adj`, `CategoryTheory.Bicategory.Monad.IsEilenbergMoore.monadIso`, `CategoryTheory.Bicategory.Monad.IsEilenbergMoore.isMonHom_monadIso`.
- `CategoryTheory.Monad.catEilenbergMooreAlgebra`, `CategoryTheory.Monad.instIsEilenbergMooreCatEilenbergMooreAlgebra`, `CategoryTheory.MonoidalSingleObj.uliftBoolHom`, `CategoryTheory.MonoidalSingleObj.not_nonempty_iso_uliftBoolHom_id`, `CategoryTheory.MonoidalSingleObj.not_isEilenbergMoore_selfAlgebra_uliftBoolHom`.

**Sources**: [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Street 1972](https://doi.org/10.1016/0022-4049(72)90019-9), *The formal theory of monads*; [Lack 2010](https://doi.org/10.1007/978-1-4419-1524-5_4), *A 2-categories companion*


### Bicategorical Morita Duality, Eckmann–Hilton Units, Action Matching, and Categorical Traces

`PaperLib.CategoryTheory.Bicategory.MoritaDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Bicategory/MoritaDuality.lean) · 62 public theorems · 27 definitions · 1,028 lines

Develops domain-agnostic structural tools for bicategorical Morita theory, monad lifting, and categorical traces, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Eckmann–Hilton unit lemma**: invertibility of counit/comultiplication for `[ComonObj (𝟙_ C)]` (and unit/multiplication for `[MonObj (𝟙_ C)]`), with comonad and adjunction corollaries.
2. **Ben-Zvi–Gunningham–Orem Morita criterion**: bi-dual `1`-morphisms with inverse coevaluation satisfy `dualityL.counit ≫ dualityR.unit = 𝟙 (N ≫ M)` and `IsEquivalence M ↔ IsIso counit`; in `Cat`, `ev.IsEquivalence ↔ evR.ReflectsIsomorphisms`.
3. **Action-matching uniqueness**: `act₁ = act₂` for `ModObj A M` iff `act₁.smul` is `A`-linear.
4. **Categorical trace, duality, mate squares, and monad-action transfer**: `dualMapHom`, `dualMap`, `symmTrace`, `Bicategory.endoMate`, and Eilenberg–Moore algebra lifting along right adjoints.
5. **Nontrivial separation witnesses**: `symmTrace` on `ℤ × ℤ`, `Cat` Morita conservativity (`Discrete Bool` vs. `Fin 2 ⥤ Fin 3`), and `ℤ/2ℤ` action-matching.

**Main definitions**

- `PaperLib.CategoryTheory.ComonObj.ofIso`, `PaperLib.CategoryTheory.ComonObj.counitUnitIso`, `PaperLib.CategoryTheory.MonObj.unitUnitIso`: transported comonoid structures and Eckmann–Hilton unit isomorphisms on the monoidal unit.
- `PaperLib.CategoryTheory.Bicategory.equivalenceOfBidual`: internal adjoint equivalence `a ≌ b` induced by a bi-dual pair with invertible counit.
- `PaperLib.CategoryTheory.MonoidalCategory.dualMapHom`, `PaperLib.CategoryTheory.MonoidalCategory.dualMap`, `PaperLib.CategoryTheory.MonoidalCategory.symmTrace`: dualized morphisms and categorical trace with respect to exact pairings.
- `PaperLib.CategoryTheory.Bicategory.endoMate`, `PaperLib.CategoryTheory.Bicategory.endoMateInv`, `PaperLib.CategoryTheory.Adjunction.endoMateNat`, `PaperLib.CategoryTheory.Adjunction.rightAdjointMonadAlgebraFunctor`: endomorphism mates and the Eilenberg–Moore algebra functor lifted along a right adjoint.
- `PaperLib.CategoryTheory.MonoidalCategory.intProdObj`, `PaperLib.CategoryTheory.discreteBoolSwapAdj`, `PaperLib.CategoryTheory.finTwoToFinThreeAdj`, `PaperLib.CategoryTheory.boolTrivModObj`, `PaperLib.CategoryTheory.boolRegModObj`: concrete trace, conservativity, and action-matching separation witnesses.

**Main results**

- `PaperLib.CategoryTheory.isIso_counit_of_comonObj_unit`, `PaperLib.CategoryTheory.isIso_comul_of_comonObj_unit`, `PaperLib.CategoryTheory.isIso_one_of_monObj_unit`, `PaperLib.CategoryTheory.isIso_mul_of_monObj_unit`, `PaperLib.CategoryTheory.isIso_counit_of_iso_id_comonad`, `PaperLib.CategoryTheory.isIso_unit_of_iso_id_adjunction`, `PaperLib.CategoryTheory.Bicategory.Adjunction.isIso_unit_of_iso_id` (and duals): invertibility criteria from unit/identity isomorphisms.
- `PaperLib.CategoryTheory.Bicategory.ev_comp_evR_eq_id`, `PaperLib.CategoryTheory.Bicategory.isEquivalence_of_bidual_of_evR_comp_ev`, `PaperLib.CategoryTheory.Bicategory.isEquivalence_iff_isIso_counit_of_bidual`, `PaperLib.CategoryTheory.Adjunction.isEquivalence_left_iff_reflectsIsomorphisms_right_of_iso` (and dual): bicategorical Morita duality and conservativity criteria.
- `PaperLib.CategoryTheory.modObj_eq_iff_smul_linear`, `PaperLib.CategoryTheory.modObj_eq_iff_smul_linear_leftAction`: action-matching uniqueness.
- `PaperLib.CategoryTheory.MonoidalCategory.symmTrace_id_unit`, `PaperLib.CategoryTheory.MonoidalCategory.symmTrace_comp_comm`, `PaperLib.CategoryTheory.MonoidalCategory.symmTrace_conjugate`, `PaperLib.CategoryTheory.MonoidalCategory.symmTrace_eq_of_exactPairing`, `PaperLib.CategoryTheory.MonoidalCategory.symmTrace_dual`, `PaperLib.CategoryTheory.Bicategory.endoMate_counit_square`, `PaperLib.CategoryTheory.Bicategory.endoMate_unit_square`, `PaperLib.CategoryTheory.Adjunction.endoMateNat_counit_app`, `PaperLib.CategoryTheory.Bicategory.endoMate_monad_unit`, `PaperLib.CategoryTheory.Bicategory.endoMate_monad_mul`: trace invariance and mate coherence.
- `PaperLib.CategoryTheory.MonoidalCategory.symmTrace_id_ne_symmTrace_intProdSwap`, `PaperLib.CategoryTheory.not_isEquivalence_finTwoToFinThreeFunctor`, `PaperLib.CategoryTheory.not_smul_linear_boolTrivModObj_boolRegModObj`: negative separation witnesses.

**Sources**: [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*; [Street 1972](https://doi.org/10.1016/0022-4049(72)90019-9), *The formal theory of monads*; [Shulman 2008](https://doi.org/10.70930/tac/2m83wy59), *Framed bicategories and monoidal fibrations*; [Kelly & Laplaza 1980](https://doi.org/10.1016/0022-4049(80)90101-2), *Coherence for compact closed categories*; [Joyal, Street & Verity 1996](https://doi.org/10.1017/s0305004100074338), *Traced monoidal categories*; [Selinger 2010](https://doi.org/10.1007/978-3-642-12821-9_4), *A survey of graphical languages for monoidal categories*


### Pseudomonads, 2-Monads, and Colax Algebras

`PaperLib.CategoryTheory.Bicategory.Pseudomonad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Bicategory/Pseudomonad.lean) · 28 public theorems · 31 definitions · 1,445 lines

This module develops pseudomonads and strict 2-monads on bicategories and strict 2-categories (Street 1972; Marmolejo 1997; Lack 2000), their colax, normal, pseudo, and strict algebras, their lax, colax, pseudo, and strict algebra morphisms, algebra 2-cells, and the induced algebra bicategory `ColaxAlgLaxCat P` (`Colax-P-Alg_l`) and strict 2-category `StrictAlgStrictCat M` (`M-Alg_s`), together with a concrete non-degenerate colax algebra witness in `Cat.{0, 0}`.

**Main declarations**

- `CategoryTheory.Bicategory.Pseudomonad`: pseudomonads `(T, mul, unit, mu, beta, eta)` on a bicategory `K` with modification naturality and associativity/unit coherence.
- `CategoryTheory.Bicategory.TwoMonad`, `CategoryTheory.Bicategory.TwoMonad.id`, `CategoryTheory.Bicategory.TwoMonad.toPseudomonad`: strict 2-monads on a strict 2-category `K`, the identity 2-monad, and the canonical embedding into pseudomonads.
- `CategoryTheory.Bicategory.Pseudomonad.ColaxAlgebra`, `CategoryTheory.Bicategory.Pseudomonad.ColaxAlgebra.IsNormal`, `CategoryTheory.Bicategory.Pseudomonad.ColaxAlgebra.IsPseudo`: colax algebras `(A, a, γ, ι)` for a pseudomonad and the predicates for normal and pseudo algebras.
- `CategoryTheory.Bicategory.Pseudomonad.LaxAlgebraHom`, `CategoryTheory.Bicategory.Pseudomonad.LaxAlgebraHom.IsPseudo`, `CategoryTheory.Bicategory.Pseudomonad.ColaxAlgebraHom`, `CategoryTheory.Bicategory.Pseudomonad.AlgebraTwoCell`: lax, pseudo, and colax morphisms between colax algebras, and algebra 2-cells.
- `CategoryTheory.Bicategory.Pseudomonad.LaxAlgebraHom.id`, `CategoryTheory.Bicategory.Pseudomonad.LaxAlgebraHom.comp`, `CategoryTheory.Bicategory.Pseudomonad.ColaxAlgLaxCat`, `CategoryTheory.Bicategory.Pseudomonad.ColaxAlgLaxCat.instBicategory`, `CategoryTheory.Bicategory.Pseudomonad.ColaxAlgLaxCat.instStrict`: identity and composition of lax algebra morphisms and the bicategory `Colax-P-Alg_l` (strict whenever `K` is strict).
- `CategoryTheory.Bicategory.TwoMonad.StrictAlgebra`, `CategoryTheory.Bicategory.TwoMonad.StrictAlgebra.toColaxAlgebra`, `CategoryTheory.Bicategory.TwoMonad.StrictAlgebra.free`, `CategoryTheory.Bicategory.TwoMonad.StrictAlgebraHom`, `CategoryTheory.Bicategory.TwoMonad.StrictAlgStrictCat`, `CategoryTheory.Bicategory.TwoMonad.StrictAlgStrictCat.instBicategory`, `CategoryTheory.Bicategory.TwoMonad.StrictAlgStrictCat.instStrict`: strict algebras, free strict algebras, strict morphisms, and the strict 2-category `M-Alg_s`.
- `CategoryTheory.Bicategory.exists_nontrivial_colaxAlgebra`: concrete colax algebra on `Cat.{0, 0}` with non-invertible counitor.

**Sources**: [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*; [Marmolejo 1997](https://doi.org/10.70930/tac/z9m8u710), *Doctrines whose structure forms a fully faithful adjoint string*; [Lack 2000](https://doi.org/10.1006/aima.1999.1881), *A coherent approach to pseudomonads*; [Street 1972](https://doi.org/10.1016/0022-4049(72)90019-9), *The formal theory of monads*; [Kelly 1974](https://doi.org/10.1007/bfb0063105), *Doctrinal adjunction*


### Strict 2-Natural Transformations, Strict 2-Adjunctions, and Street's Criterion

`PaperLib.CategoryTheory.Bicategory.StrictTwoAdjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Bicategory/StrictTwoAdjunction.lean) · 102 public theorems · 43 definitions · 1,441 lines

Strict `2`-natural transformations, strict `2`-adjunctions, and strict `2`-isomorphisms between strict bicategories at full universe generality, together with Street's `Cat`-enrichment criterion for bifunctoriality and concrete separation witnesses.

**Main declarations**

- `CategoryTheory.StrictPseudofunctor.{ext_heq, id_comp, comp_id, comp_assoc, map_eqToHom}`
- `CategoryTheory.Bicategory.StrictNatTrans.{ext, id, vcomp, whiskerLeft, whiskerRight, whisker_exchange, cast, toStrongTrans, toNatTrans, toNatTrans_injective}`
- `CategoryTheory.Bicategory.StrictTwoAdjunction.{left_triangle_trans, right_triangle_trans, homFunctor, homInverse, homFunctor_comp_homInverse, homInverse_comp_homFunctor, homEquivalence, homCatIso, toAdjunction, id, comp, conjugate, hom_comp_conjugate_left, hom_comp_conjugate_right, eq_conjugate_left_of_comm, eq_conjugate_right_of_comm}`
- `CategoryTheory.Bicategory.StrictTwoIso.{refl, symm, trans, toStrictTwoAdjunction, homEquivalence, homCatIso}`
- `CategoryTheory.Bicategory.{prodFunctorOfWhiskering, eq_prodFunctorOfWhiskering_of_whiskering, existsUnique_prodFunctor_of_whiskering, exists_prodFunctor_iff_whiskering, compBifunctor, compBifunctor_eq_prodFunctorOfWhiskering}`
- `CategoryTheory.LocallyDiscrete.{strictPseudofunctor, strictNatTrans}`, `CategoryTheory.Adjunction.toStrictTwoAdjunction`, `CategoryTheory.Bicategory.{finTwoInclStrictTwoAdj, finTwoInclStrictTwoAdj_witnesses, not_exists_strictNatTrans_toNatTrans_eq_zmodTwoIdNatTrans, not_surjective_toNatTrans_zmodTwo}`

**Sources**: [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Gray 1974](https://doi.org/10.1007/bfb0061280), *Formal Category Theory: Adjointness for 2-Categories*; [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*


### Strict 2-Natural Transformations, Functor 2-Categories, and Icons

`PaperLib.CategoryTheory.Bicategory.StrictTwoFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Bicategory/StrictTwoFunctor.lean) · 40 public theorems · 29 definitions · 1,019 lines

This module develops strict 2-natural transformations, modifications, and the hierarchy of functor 2-categories and bicategories between 2-categories (`[B, C]`, `Psd[B, C]`, `Lax[B, C]`, `CoLax[B, C]`, `Hom_l[B, C]`, `Hom_c[B, C]`), together with identity-component oplax natural transformations (`Icon`) between lax functors:

1. **Strict 2-natural transformations and modifications (`StrictPseudofunctor.TwoNatTrans`, `TwoNatTrans.Modification`)**: strict 1-cell naturality `F.map f ≫ app b = app a ≫ G.map f` and strict 2-cell naturality, identity and vertical composition, horizontal whiskering, and canonical embeddings into `Pseudofunctor.StrongTrans`, `Oplax.OplaxTrans`, and `Oplax.LaxTrans`.
2. **Hierarchy of functor 2-categories and bicategories (`StrictTwoFunctorCat`, `PsdTwoFunctorCat`, `LaxTwoFunctorCat`, `ColaxTwoFunctorCat`, `PseudofunctorLaxCat`, `PseudofunctorColaxCat`)**: equips `StrictTwoFunctorCat B C` (`[B, C]`), `LaxTwoFunctorCat B C` (`Lax[B, C]`), and `ColaxTwoFunctorCat B C` (`CoLax[B, C]`) with `Bicategory` and `Bicategory.Strict` instances whenever `C` is strict, and `PsdTwoFunctorCat B C` (`Psd[B, C]`), `PseudofunctorLaxCat B C` (`Hom_l[B, C]`), and `PseudofunctorColaxCat B C` (`Hom_c[B, C]`) with `Bicategory` instances.
3. **Icons (`LaxFunctor.Icon`, `LaxFunctorIconCat`)**: identity-component oplax natural transformations between lax functors agreeing on objects (Lack 2010), equipped with identity, vertical composition, and category structure, plus a non-degenerate `Cat` witness separating colax natural transformations from pseudonatural and strict 2-natural transformations.

**Main declarations**

- `CategoryTheory.StrictPseudofunctor.TwoNatTrans`, `CategoryTheory.StrictPseudofunctor.TwoNatTrans.Modification`: strict 2-natural transformations and modifications.
- `CategoryTheory.StrictTwoFunctorCat`, `CategoryTheory.PsdTwoFunctorCat`, `CategoryTheory.LaxTwoFunctorCat`, `CategoryTheory.ColaxTwoFunctorCat`, `CategoryTheory.PseudofunctorLaxCat`, `CategoryTheory.PseudofunctorColaxCat`: canonical functor 2-categories and bicategories.
- `CategoryTheory.LaxFunctor.Icon`, `CategoryTheory.LaxFunctorIconCat`: icons between lax functors and their category structure.

**Sources**: [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Gray 1974](https://doi.org/10.1007/bfb0061280), *Formal Category Theory: Adjointness for 2-Categories*; [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*; [Lack 2010](https://doi.org/10.1007/978-1-4419-1524-5_4), *A 2-categories companion*; [Lack 2010](https://doi.org/10.1007/s10485-008-9136-5), *Icons*


### Two-Cell Dual Bicategories, Reflections, Coreflections, and Strict Lali/Rari Adjunctions

`PaperLib.CategoryTheory.Bicategory.TwoCellDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Bicategory/TwoCellDual.lean) · 52 public theorems · 33 definitions · 745 lines

This module constructs the 2-cell dual bicategory `CategoryTheory.Bicategory.TwoCellOp B` (`Bᶜᵒ`) obtained by reversing 2-morphisms while preserving objects and 1-morphisms, proves that `TwoCellOp` preserves strictness (`Bicategory.Strict`), and develops the general 2-categorical theory of reflections, coreflections, adjoint equivalences, and strict identity-counit / identity-unit adjunctions (`lali`, `rari`, `rali`, `lari`) together with their fourfold dualities across `B`, `Bᵒᵖ`, `Bᶜᵒ`, and `(Bᶜᵒ)ᵒᵖ`:

1. **Two-cell dual bicategory (`CategoryTheory.Bicategory.TwoCellOp`)**: reverses 2-cells while preserving 1-cell composition order, preserves `Bicategory.Strict`, and satisfies a strict involutive round-trip isomorphism (`doubleTo`, `doubleFrom`).
2. **Reflections, coreflections, and adjoint equivalences (`Bicategory.Adjunction.IsReflection`, `IsCoreflection`, `IsAdjointEquivalence`, `IsReflector`, `IsReflectionInclusion`, `IsCoreflector`, `IsCoreflectionInclusion`, `IsEquivalenceInverse`)**: defined in arbitrary bicategories, bridged to `Bicategory.Equivalence`, and transported across 1-cell opposite `Bᵒᵖ` and 2-cell dual `TwoCellOp B`.
3. **Strict identity-counit and identity-unit adjunctions (`HasIdCounit`, `HasIdUnit`, `IsLali`, `IsRari`, `IsRali`, `IsLari`)**: defined in strict 2-categories (`[Bicategory.Strict B]`), shown to refine reflections and coreflections, shown to satisfy the fourfold `op`/`co`/`coop` duality table, and witnessed on nontrivial finite ordinal categories in `Cat`.

**Main declarations**

- `CategoryTheory.Bicategory.TwoCellOp`, `CategoryTheory.Bicategory.TwoCellOp.instBicategory`, `CategoryTheory.Bicategory.TwoCellOp.instStrict`: 2-cell dual bicategory `Bᶜᵒ` and strictness.
- `CategoryTheory.Bicategory.Adjunction.IsReflection`, `CategoryTheory.Bicategory.Adjunction.IsCoreflection`, `CategoryTheory.Bicategory.Adjunction.IsAdjointEquivalence`, `CategoryTheory.Bicategory.IsReflector`, `CategoryTheory.Bicategory.IsReflectionInclusion`, `CategoryTheory.Bicategory.IsCoreflector`, `CategoryTheory.Bicategory.IsCoreflectionInclusion`, `CategoryTheory.Bicategory.IsEquivalenceInverse`: reflections, coreflections, and equivalences.
- `CategoryTheory.Bicategory.Adjunction.HasIdCounit`, `CategoryTheory.Bicategory.Adjunction.HasIdUnit`, `CategoryTheory.Bicategory.IsLali`, `CategoryTheory.Bicategory.IsRari`, `CategoryTheory.Bicategory.IsRali`, `CategoryTheory.Bicategory.IsLari`: strict `lali`, `rari`, `rali`, and `lari` 1-morphisms and their `op`/`co`/`coop` dualities.

**Sources**: [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*; [Lack 2010](https://doi.org/10.1007/978-1-4419-1524-5_4), *A 2-categories companion*


### Strict Monoidal Categories and the Walking Monad and Comonad

`PaperLib.CategoryTheory.Bicategory.WalkingMonad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Bicategory/WalkingMonad.lean) · 31 public theorems · 13 definitions · 441 lines

This module defines strict monoidal categories (`CategoryTheory.MonoidalCategory.Strict`), establishes closure under categorical and monoidal opposites and delooping to strict bicategories (`MonoidalSingleObj.instStrict`), proves strictness of Mathlib's augmented simplex category (`AugmentedSimplexCategory.instMonoidalStrict`), and builds the reusable API for the walking monad `CategoryTheory.Bicategory.WalkingMonad` and Schanuel–Street's walking comonad `CategoryTheory.Bicategory.WalkingComonad`.

**Main declarations**

- `CategoryTheory.MonoidalCategory.Strict`, `CategoryTheory.MonoidalCategory.Strict.op`, `CategoryTheory.MonoidalCategory.Strict.mop`, `CategoryTheory.MonoidalSingleObj.instStrict`: strict monoidal categories, opposite closure, and strict one-object bicategories.
- `AugmentedSimplexCategory.instMonoidalStrict`: strict monoidal structure on the augmented simplex category.
- `CategoryTheory.Bicategory.WalkingMonad`, `CategoryTheory.Bicategory.WalkingMonad.star`, `CategoryTheory.Bicategory.WalkingMonad.diamond`, `CategoryTheory.Bicategory.WalkingMonad.diamondPow`, `CategoryTheory.Bicategory.WalkingMonad.unit`, `CategoryTheory.Bicategory.WalkingMonad.mul`: walking monad bicategory, generating endomorphism, powers, unit, multiplication, and laws.
- `CategoryTheory.Bicategory.WalkingComonad`, `CategoryTheory.Bicategory.WalkingComonad.star`, `CategoryTheory.Bicategory.WalkingComonad.box`, `CategoryTheory.Bicategory.WalkingComonad.boxPow`, `CategoryTheory.Bicategory.WalkingComonad.counit`, `CategoryTheory.Bicategory.WalkingComonad.comul`: walking comonad bicategory, generating endomorphism, powers, counit, comultiplication, coherence laws, and separation witnesses.

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*; [Street 1972](https://doi.org/10.1016/0022-4049(72)90019-9), *The formal theory of monads*; [Lack 2010](https://doi.org/10.1007/978-1-4419-1524-5_4), *A 2-categories companion*


### Strict Functor Bicategories and the Bicategorical Yoneda Lemma

`PaperLib.CategoryTheory.Bicategory.Yoneda` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Bicategory/Yoneda.lean) · 26 public theorems · 12 definitions · 938 lines

Pseudofunctor bicategories inherit strictness from any strict target bicategory regardless of whether the source bicategory is strict, contravariant `Cat`-valued pseudofunctors satisfy the universe-polymorphic bicategorical Yoneda lemma, and `CategoryTheory.Bicategory.yoneda` is locally an equivalence reflecting `2`-isomorphisms and internal equivalences:

1. **Extensionality for strong transformations and strictness of functor bicategories**: Strong transformations `η, θ : F ⟶ G` in `B ⥤ᵖ C` agree iff their object components agree and their naturality `2`-isomorphisms agree up to `eqToHom` transport (`StrongTrans.ext_of_app_eq`, `StrongTrans.ext`, `StrongTrans.ext_iff`). Whenever `[Bicategory.Strict C]` holds, `B ⥤ᵖ C` satisfies `Bicategory.Strict (B ⥤ᵖ C)` (`StrongTrans.instStrict`); in particular, `Bᵒᵖ ⥤ᵖ Cat.{w, v}` is strict for every bicategory `B` (`Bicategory.strict_presheafCat`).
2. **The bicategorical Yoneda lemma**: For `x : B` and `F : Bᵒᵖ ⥤ᵖ Cat.{w, v}`, evaluating at `op x` and `𝟙 x` defines `Bicategory.yonedaEval`, commuting strictly with postcomposition (`yonedaEval_comp_app`). Sending `u : F.obj (op x)` to `f ↦ (F.map f.op).toFunctor.obj u` with naturality `(F.mapComp f.op k).hom` (inverse `(F.mapComp f.op k).inv`) defines `Bicategory.yonedaLift`, assembling via `yonedaLemmaUnitIso` and `yonedaLemmaCounitIso` into `Bicategory.yonedaLemmaEquiv : (yoneda.obj x ⟶ F) ≌ F.obj (op x)`.
3. **Local equivalence, conservativity, and equivalence detection for `Bicategory.yoneda`**: Left unitors `λ_ f` define `yonedaMapFunctorCompEvalIso : yoneda.mapFunctor x x' ⋙ yonedaEval x (yoneda.obj x') ≅ 𝟭 (x ⟶ x')`, making every hom-functor `(yoneda (B := B)).mapFunctor x x'` an equivalence (`yoneda_mapFunctor_isEquivalence`) and detecting `2`-isomorphisms (`nonempty_iso_iff_yoneda_map_iso`) and internal equivalences (`exists_equivalence_hom_iff_yoneda_map`, `nonempty_equivalence_iff_yoneda_obj`), witnessed on `(LocallyDiscrete (Discrete Bool))ᵒᵖ ⥤ᵖ Cat.{0, 0}`.

**Main declarations**

- `CategoryTheory.Pseudofunctor.StrongTrans.ext_of_app_eq`, `CategoryTheory.Pseudofunctor.StrongTrans.ext`, `CategoryTheory.Pseudofunctor.StrongTrans.ext_of_heq`, `CategoryTheory.Pseudofunctor.StrongTrans.ext_iff`: extensionality for strong transformations.
- `CategoryTheory.Pseudofunctor.StrongTrans.instStrict`, `CategoryTheory.Bicategory.strict_presheafCat`: strictness of `B ⥤ᵖ C` and `Bᵒᵖ ⥤ᵖ Cat.{w, v}`.
- `CategoryTheory.Bicategory.yonedaEval`, `CategoryTheory.Bicategory.yonedaLift`, `CategoryTheory.Bicategory.yonedaLemmaUnitIso`, `CategoryTheory.Bicategory.yonedaLemmaCounitIso`, `CategoryTheory.Bicategory.yonedaLemmaEquiv`, `CategoryTheory.Bicategory.instIsEquivalenceYonedaEval`, `CategoryTheory.Bicategory.instIsEquivalenceYonedaLift`: bicategorical Yoneda equivalence.
- `CategoryTheory.Bicategory.yonedaMapFunctorCompEvalIso`, `CategoryTheory.Bicategory.yoneda_mapFunctor_isEquivalence`, `CategoryTheory.Bicategory.nonempty_iso_iff_yoneda_map_iso`, `CategoryTheory.Bicategory.exists_equivalence_hom_iff_yoneda_map`, `CategoryTheory.Bicategory.nonempty_equivalence_iff_yoneda_obj`: local equivalence and conservativity of `Bicategory.yoneda`.
- `CategoryTheory.Bicategory.instNontrivialLocallyDiscreteBoolPresheaf`, `CategoryTheory.Bicategory.not_nonempty_equivalence_yoneda_locallyDiscrete_bool`, `CategoryTheory.Bicategory.nonempty_equivalence_yoneda_locallyDiscrete_bool_refl`: domain-authentic `[Nontrivial]` presheaf witnesses.

**Sources**: [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*; [Street 1974](https://doi.org/10.1007/bfb0063102), *Fibrations and Yoneda's lemma in a 2-category*; [Street & Walters 1978](https://doi.org/10.1016/0021-8693(78)90160-6), *Yoneda structures on 2-categories*


