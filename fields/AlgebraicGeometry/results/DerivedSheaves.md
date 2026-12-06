# Derived Sheaves

Area `PaperLib.AlgebraicGeometry.DerivedSheaves` of DeepMind's PaperLib: 11 modules, 216 public theorems, 127 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DerivedTensor/Basic` | 9 | Derived Tensor Bifunctor and Ringed-Site Amplitude |
| `DerivedTensor/KFlat` | 8 | K-Flat Symmetry, Resolutions, and Model Independence |
| `DerivedTensor/SheafTor` | 16 | Scheme Derived Tensor Products, Sheaf Tor, and Quasi-Coherence |
| `Hypercohomology/Acyclic` | 5 | Complex-Level Acyclic Collapse, `D⁺_Q` Preservation, and Site Cohomology Recovery |
| `Hypercohomology/Basic` | 33 | Total Right Derived Functors on `D⁺`, Site Hypercohomology, and Truncation Stabilization |
| `Hypercohomology/Comparison` | 4 | Single-Complex Comparisons and Acyclic Object Collapse on `D⁺` |
| `Pushforward` | 14 | Scheme-Module Derived Pushforward, Affine Collapse, and QCQS Quasi-Coherence |
| `Quasicoherent/Basic` | 33 | Weak Serre Structure and Derived Categories of Quasi-Coherent Sheaves |
| `Quasicoherent/Counterexample` | 8 | Failure of Subobject Closure: `QCoh(X)` is Not a Serre Class |
| `Quasicoherent/Functoriality` | 21 | Global Abelianity, Flat Derived Pullback, and Affine Derived Equivalence for `QCoh` |
| `WeakSerre` | 65 | Weak Serre Subcategories and Cohomological Subcategories of Derived Categories |

### Derived Tensor Bifunctor and Ringed-Site Amplitude

`PaperLib.AlgebraicGeometry.DerivedSheaves.DerivedTensor.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedSheaves/DerivedTensor/Basic.lean) · 9 public theorems · 20 definitions · 664 lines

Using Koszul symmetry and model independence from `PaperLib.AlgebraicGeometry.DerivedSheaves.DerivedTensor.KFlat`, we construct the canonical model-independent derived tensor bifunctor `DerivedCategory.derivedTensor`, prove model computation, left unitality, Koszul symmetry, left/right shift compatibility, and flat single-complex collapse, and establish sharp `a + b` bounded-above amplitude (`D^-`) and global degree-`0` homology identification on arbitrary ringed sites.

**Main declarations**

- `DerivedCategory.derivedTensor`, `DerivedCategory.derivedTensorKFlatIso`, `DerivedCategory.derivedTensor_map_Q_map`, `DerivedCategory.derivedTensorModelIso`, `DerivedCategory.derivedTensorModelIso_hom_naturality`, `DerivedCategory.derivedTensorUnitLeftIso`, `DerivedCategory.derivedTensorSymmIso`, `DerivedCategory.derivedTensorSymmNatIso`, `DerivedCategory.commShiftDerivedTensorObj`, `DerivedCategory.derivedTensorShiftLeftIso`, `DerivedCategory.homologyDerivedTensorSingleIsoOfKFlatRes`, `DerivedCategory.derivedTensorSingleIso`, `DerivedCategory.isZero_homology_derivedTensor_single_of_ne`, `DerivedCategory.derivedTensorSingleIsoOfMonoidalClosed`, `DerivedCategory.isZero_homology_derivedTensor_single_of_ne_of_monoidalClosed`.
- `DerivedCategory.isLE_derivedTensor_sheafOfModules`, `DerivedCategory.mem_minus_derivedTensor_sheafOfModules`, `DerivedCategory.Minus.derivedTensorSheafOfModules`, `DerivedCategory.homologyZeroDerivedTensorSingleSheafOfModulesIso`.

**Sources**: [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Spaltenstein 1988](https://openalex.org/W1583674858), *Resolutions of unbounded complexes*; [Thomason & Trobaugh 2007](https://doi.org/10.1007/978-0-8176-4576-2_10), *Higher Algebraic K-Theory of Schemes and of Derived Categories*


### K-Flat Symmetry, Resolutions, and Model Independence

`PaperLib.AlgebraicGeometry.DerivedSheaves.DerivedTensor.KFlat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedSheaves/DerivedTensor/KFlat.lean) · 8 public theorems · 10 definitions · 420 lines

Totalized tensor products of `ℤ`-indexed cochain complexes on module sheaves and scheme modules, Koszul-signed total-tensor symmetry `CochainComplex.koszulSymmIso`, the unbounded `K`-flat resolution interface `CochainComplex.HasKFlatResolutions`, model independence for right and left `K`-flat tensoring, and flat/bounded-above total-complex properties.

**Main declarations**

- `SheafOfModules.instHasTensor`, `AlgebraicGeometry.Scheme.Modules.instMonoidalPreadditive`, `AlgebraicGeometry.Scheme.Modules.instHasTensor`.
- `CochainComplex.koszulSymmIso`, `CochainComplex.ιTensorObj_koszulSymmIso_hom_f`, `CochainComplex.koszulSymmIso_hom_naturality`.
- `CochainComplex.HasKFlatResolutions`, `CochainComplex.instHasKFlatResolutionsModuleCat`, `CochainComplex.instHasKFlatResolutionsSheafOfModules`, `AlgebraicGeometry.Scheme.Modules.instHasKFlatResolutions`.
- `CochainComplex.quasiIso_tensorHom_id_of_braided`, `CochainComplex.kFlatTensorRight`, `CochainComplex.kFlatTensorRightModelIso`, `CochainComplex.kFlatTensorRightMap`, `CochainComplex.quasiIso_tensorHom_id_of_isKFlat`, `CochainComplex.quasiIso_id_tensorHom_of_isKFlat`, `CochainComplex.isIso_kFlatTensorMap_of_hasKFlatResolutions`, `CochainComplex.isIso_kFlatTensorRightMap_of_hasKFlatResolutions`.
- `CochainComplex.isKFlat_single_unit`, `CochainComplex.kFlatTensorUnitIso`, `CochainComplex.isKFlat_single_of_flat_of_monoidalClosed`, `CochainComplex.isStrictlyLE_tensorObj`, `CochainComplex.tensorSingleRightZeroIso`.

**Sources**: [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Spaltenstein 1988](https://openalex.org/W1583674858), *Resolutions of unbounded complexes*; [Thomason & Trobaugh 2007](https://doi.org/10.1007/978-0-8176-4576-2_10), *Higher Algebraic K-Theory of Schemes and of Derived Categories*


### Scheme Derived Tensor Products, Sheaf Tor, and Quasi-Coherence

`PaperLib.AlgebraicGeometry.DerivedSheaves.DerivedTensor.SheafTor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedSheaves/DerivedTensor/SheafTor.lean) · 16 public theorems · 12 definitions · 627 lines

Specialization of the derived tensor bifunctor to the category `X.Modules` of `𝒪_X`-modules on an arbitrary scheme `X`, definition and amplitude/collapse properties of sheaf Tor `AlgebraicGeometry.Scheme.Modules.sheafTor`, quasi-coherence of sheaf Tor for quasi-coherent sheaves on arbitrary schemes (with `D⁻_QCoh(X)` membership), and an explicit nontrivial witness for `(ℤ/2ℤ)~` on `Spec ℤ` exhibiting nonvanishing `Tor_0` and `Tor_1` alongside flat vanishing.

**Main declarations**

- `AlgebraicGeometry.Scheme.Modules.derivedTensor`, `AlgebraicGeometry.Scheme.Modules.sheafTor`, `AlgebraicGeometry.Scheme.Modules.isLE_derivedTensor`, `AlgebraicGeometry.Scheme.Modules.mem_minus_derivedTensor`, `AlgebraicGeometry.Scheme.Modules.derivedTensorMinus`, `AlgebraicGeometry.Scheme.Modules.isZero_sheafTor_single_of_neg`, `AlgebraicGeometry.Scheme.Modules.sheafTorSingleZeroIso`, `AlgebraicGeometry.Scheme.Modules.isZero_sheafTor_single_of_flat_of_ne`.
- `AlgebraicGeometry.Scheme.Modules.isQuasicoherent_homology_derivedTensor_single`, `AlgebraicGeometry.Scheme.Modules.derivedQuasicoherentMinus_derivedTensor_single`, `AlgebraicGeometry.Scheme.Modules.isQuasicoherent_sheafTor_single`.
- `AlgebraicGeometry.Scheme.Modules.specZModTwoSheaf`, `AlgebraicGeometry.Scheme.Modules.sheafTorSpecZModTwoZeroIso`, `AlgebraicGeometry.Scheme.Modules.sheafTorSpecZModTwoOneIso`, `AlgebraicGeometry.Scheme.Modules.not_isZero_sheafTor_specZModTwoSheaf_zero`, `AlgebraicGeometry.Scheme.Modules.not_isZero_sheafTor_specZModTwoSheaf_one`, `AlgebraicGeometry.Scheme.Modules.isZero_sheafTor_unit_specZModTwoSheaf_one`, `AlgebraicGeometry.Scheme.Modules.derivedQuasicoherentBounded_specZModTwoSheaf_derivedTensor`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Spaltenstein 1988](https://openalex.org/W1583674858), *Resolutions of unbounded complexes*; [Thomason & Trobaugh 2007](https://doi.org/10.1007/978-0-8176-4576-2_10), *Higher Algebraic K-Theory of Schemes and of Derived Categories*


### Complex-Level Acyclic Collapse, `D⁺_Q` Preservation, and Site Cohomology Recovery

`PaperLib.AlgebraicGeometry.DerivedSheaves.Hypercohomology.Acyclic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedSheaves/Hypercohomology/Acyclic.lean) · 5 public theorems · 13 definitions · 504 lines

Complex-level acyclic collapse and weak-Serre `D⁺_Q` preservation for total right derived functors `RF : D⁺(C) ⥤ D⁺(D)`, together with site-level recovery of classical sheaf cohomology and higher direct images on degree-zero single sheaves:

- **Complex-level acyclic collapse and weak-Serre preservation**: truncation-homology helpers, complex-level collapse `rightDerivedPlusCohomologyIsoOfAcyclic` (`ℝⁿF(K) ≅ F(Hⁿ(K))`), and weak-Serre `D⁺_Q` preservation `cohomologicalPlus_rightDerivedFunctorPlus`.
- **Site hypercohomology and hyper-direct-image recovery**: natural recovery of classical sheaf cohomology `Sheaf.H` / `Sheaf.functorH` (`rightDerivedGlobalSectionsAddEquivH`, `rightDerivedGlobalSectionsIsoFunctorH`, `hypercohomologySingleZeroAddEquivH`, `singleZeroCompHypercohomologyIsoFunctorH`) and site higher direct images `sheafHigherDirectImage` (`singleZeroCompSheafHyperDirectImageIso`, `isZero_sheafHyperDirectImage_singleZero_of_neg`), plus a concrete separation witness on `AddCommGrpCat.{0}`.

**Main declarations**

- `CategoryTheory.Functor.rightDerivedPlusCohomologyIsoOfAcyclic`, `CategoryTheory.Functor.cohomologicalPlus_rightDerivedFunctorPlus`.
- `CategoryTheory.Sheaf.rightDerivedGlobalSectionsAddEquivH`, `CategoryTheory.Sheaf.rightDerivedGlobalSectionsIsoFunctorH`, `CategoryTheory.Sheaf.hypercohomologySingleZeroAddEquivH`, `CategoryTheory.Sheaf.singleZeroCompHypercohomologyIsoFunctorH`, `CategoryTheory.Functor.singleZeroCompSheafHyperDirectImageIso`, `CategoryTheory.Functor.isZero_sheafHyperDirectImage_singleZero_of_neg`, `AddCommGrpCat.nontrivial_rightDerivedPlusCohomology_zero_int`.

**Sources**: [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Spaltenstein 1988](https://openalex.org/W1583674858), *Resolutions of unbounded complexes*


### Total Right Derived Functors on `D⁺`, Site Hypercohomology, and Truncation Stabilization

`PaperLib.AlgebraicGeometry.DerivedSheaves.Hypercohomology.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedSheaves/Hypercohomology/Basic.lean) · 33 public theorems · 7 definitions · 483 lines

Core definitions and homological properties of hyper-derived cohomology `ℝⁿF : D⁺(C) ⥤ D`, site derived global sections `RΓ(C, -)` and hypercohomology `ℍⁿ(C, -)`, and site derived pushforwards `Rf_*` and hyper-direct images `ℝⁿf_*`:

- **Hyper-derived cohomology and site specializations**: `Functor.rightDerivedPlusCohomology`, `NatTrans.rightDerivedPlusCohomology`, `Sheaf.derivedGlobalSectionsPlus`, `Sheaf.hypercohomologyFunctor`, `Functor.sheafDerivedPushforwardPlus`, and `Functor.sheafHyperDirectImage`, with complete `_def`, `@[simp]` evaluation, and functoriality APIs.
- **Long exact sequence, left `t`-exactness, and truncation stabilization**: preservation of distinguished triangles (`map_distinguished_rightDerivedFunctorPlus`), connecting morphisms `rightDerivedPlusCohomologyδ`, exactness in all three positions, `IsGE` preservation (`isGE_rightDerivedFunctorPlus_obj`), lower vanishing, and stabilization along canonical truncations `τ_{≤ n} K ⟶ K` for `m ≤ n`.

**Main declarations**

- `CategoryTheory.Functor.rightDerivedPlusCohomology`, `CategoryTheory.NatTrans.rightDerivedPlusCohomology`, `CategoryTheory.Sheaf.derivedGlobalSectionsPlus`, `CategoryTheory.Sheaf.hypercohomologyFunctor`, `CategoryTheory.Functor.sheafDerivedPushforwardPlus`, `CategoryTheory.Functor.sheafHyperDirectImage`.
- `CategoryTheory.Functor.map_distinguished_rightDerivedFunctorPlus`, `CategoryTheory.Functor.rightDerivedPlusCohomologyδ`, `CategoryTheory.Functor.comp_rightDerivedPlusCohomologyδ`, `CategoryTheory.Functor.rightDerivedPlusCohomologyδ_comp`, `CategoryTheory.Functor.rightDerivedPlusCohomology_exact₁`, `CategoryTheory.Functor.rightDerivedPlusCohomology_exact₂`, `CategoryTheory.Functor.rightDerivedPlusCohomology_exact₃`, `CategoryTheory.Functor.isGE_rightDerivedFunctorPlus_obj`, `CategoryTheory.Functor.isZero_rightDerivedPlusCohomology_of_isGE`, `CategoryTheory.Functor.isIso_rightDerivedPlusCohomology_truncLEι`.

**Sources**: [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Spaltenstein 1988](https://openalex.org/W1583674858), *Resolutions of unbounded complexes*; [Thomason & Trobaugh 2007](https://doi.org/10.1007/978-0-8176-4576-2_10), *Higher Algebraic K-Theory of Schemes and of Derived Categories*


### Single-Complex Comparisons and Acyclic Object Collapse on `D⁺`

`PaperLib.AlgebraicGeometry.DerivedSheaves.Hypercohomology.Comparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedSheaves/Hypercohomology/Comparison.lean) · 4 public theorems · 19 definitions · 556 lines

Natural comparison isomorphisms between hyper-derived cohomology `ℝⁿF : D⁺(C) ⥤ D` evaluated on single complexes and classical right derived functors `RⁱF : C ⥤ D`, together with the canonical derived-unit comparison `(F E)[0]⁺ ⟶ RF(E[0]⁺)` and its isomorphism criterion on `F`-acyclic objects:

- **Single-complex comparison**: natural isomorphism `singleZeroCompRightDerivedPlusCohomologyIso` (`ℝⁱF ∘ (-)[0]⁺ ≅ RⁱF`), lower vanishing `isZero_rightDerivedPlusCohomology_single_of_lt` (`n < p`), and shifted comparison `singleCompRightDerivedPlusCohomologyIso` (`ℝ^{p + i}F ∘ (-)[p]⁺ ≅ RⁱF`).
- **Single-object acyclic collapse**: canonical comparison natural transformation `singleZeroRightDerivedFunctorPlusComparison` (`(F E)[0]⁺ ⟶ RF(E[0]⁺)`), component formula `singleZeroRightDerivedFunctorPlusComparison_app`, isomorphism criterion `isIso_singleZeroRightDerivedFunctorPlusComparison_app`, and bundled isomorphism `singleZeroRightDerivedFunctorPlusIso`.

**Main declarations**

- `CategoryTheory.Functor.singleZeroCompRightDerivedPlusCohomologyIso`, `CategoryTheory.Functor.isZero_rightDerivedPlusCohomology_single_of_lt`, `CategoryTheory.Functor.singleCompRightDerivedPlusCohomologyIso`, `CategoryTheory.Functor.singleZeroRightDerivedFunctorPlusComparison`, `CategoryTheory.Functor.singleZeroRightDerivedFunctorPlusComparison_app`, `CategoryTheory.Functor.isIso_singleZeroRightDerivedFunctorPlusComparison_app`, `CategoryTheory.Functor.singleZeroRightDerivedFunctorPlusIso`.

**Sources**: [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Spaltenstein 1988](https://openalex.org/W1583674858), *Resolutions of unbounded complexes*


### Scheme-Module Derived Pushforward, Affine Collapse, and QCQS Quasi-Coherence

`PaperLib.AlgebraicGeometry.DerivedSheaves.Pushforward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedSheaves/Pushforward.lean) · 14 public theorems · 6 definitions · 307 lines

Bounded-below total right derived pushforward `Rf_* : D⁺(𝒪_X) ⥤ D⁺(𝒪_Y)` and hyper-direct-image functors `ℝⁿf_* : D⁺(𝒪_X) ⥤ Mod(𝒪_Y)` along morphisms of schemes `f : X ⟶ Y`, together with affine derived collapse and quasi-coherence of higher and derived direct images along quasi-compact quasi-separated morphisms:

- **Scheme hypercohomology and derived pushforwards**: recovery of `Scheme.Modules.Cohomology M i` from site hypercohomology on `M[0]⁺`, triangulated `Scheme.Hom.derivedPushforwardPlus` (`Rf_*`), homological `Scheme.Hom.hyperDirectImage` (`ℝⁿf_*`), recovery of `f.higherDirectImage q` on `M[0]⁺`, and negative-degree vanishing.
- **Affine morphism collapse**: along an affine morphism `f : X ⟶ Y`, `(f_* M)[0]⁺ ≅ Rf_*(M[0]⁺)` for quasi-coherent `M`, and `ℝⁿf_*(K) ≅ f_*(Hⁿ(K))` for every `K : D⁺(𝒪_X)` with quasi-coherent cohomology (`hyperDirectImageIsoPushforwardHomologyOfIsAffineHom`).
- **Quasi-coherence along qcqs morphisms and `D⁺_QCoh` preservation**: re-exporting `TauCeti`'s `Scheme.Hom.isQuasicoherent_higherDirectImage` along a quasi-compact quasi-separated morphism `f : X ⟶ Y`, proves that `Rf_*` carries `D⁺_QCoh(X)` into `D⁺_QCoh(Y)` (`derivedQuasicoherentPlus_derivedPushforwardPlus`).

**Main declarations**

- `AlgebraicGeometry.Scheme.Modules.hypercohomologySingleZeroAddEquivCohomology`.
- `AlgebraicGeometry.Scheme.Hom.derivedPushforwardPlus`, `AlgebraicGeometry.Scheme.Hom.hyperDirectImage`, `AlgebraicGeometry.Scheme.Hom.singleZeroCompHyperDirectImageIso`, `AlgebraicGeometry.Scheme.Hom.isZero_hyperDirectImage_singleZero_of_neg`.
- `AlgebraicGeometry.Scheme.Hom.isIso_singleZeroDerivedPushforwardPlus_of_isAffineHom`, `AlgebraicGeometry.Scheme.Hom.singleZeroDerivedPushforwardPlusIsoOfIsAffineHom`, `AlgebraicGeometry.Scheme.Hom.hyperDirectImageIsoPushforwardHomologyOfIsAffineHom`.
- `AlgebraicGeometry.Scheme.Hom.derivedQuasicoherentPlus_derivedPushforwardPlus`, `AlgebraicGeometry.Scheme.Hom.isQuasicoherent_hyperDirectImage`, `AlgebraicGeometry.Scheme.Hom.nontrivial_hyperDirectImage_zero_specZ_and_isZero_succ`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Conrad 2000](https://doi.org/10.1007/b75857), *Grothendieck Duality and Base Change*; [Thomason & Trobaugh 2007](https://doi.org/10.1007/978-0-8176-4576-2_10), *Higher Algebraic K-Theory of Schemes and of Derived Categories*; [Spaltenstein 1988](https://openalex.org/W1583674858), *Resolutions of unbounded complexes*


### Weak Serre Structure and Derived Categories of Quasi-Coherent Sheaves

`PaperLib.AlgebraicGeometry.DerivedSheaves.Quasicoherent.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedSheaves/Quasicoherent/Basic.lean) · 33 public theorems · 5 definitions · 595 lines

Extension closure and weak Serre structure of quasi-coherent sheaves `QCoh(X)` on arbitrary schemes `X : Scheme.{u}` (with no Noetherian, quasi-compactness, or separation hypotheses), together with the triangulated, `t`-structural, heart-equivalence, Zariski-local, and exact ambient-pullback theory of `D_QCoh(X)`, `D⁺_QCoh(X)`, `D⁻_QCoh(X)`, and `Dᵇ_QCoh(X)` inside `DerivedCategory X.Modules`.

**Main declarations**

- `AlgebraicGeometry.Scheme.Modules.instIsQuasicoherentZero`, `AlgebraicGeometry.Scheme.Modules.isQuasicoherent_X₁_of_shortExact`, `AlgebraicGeometry.Scheme.Modules.isQuasicoherent_X₂_of_shortExact`, `AlgebraicGeometry.Scheme.Modules.isQuasicoherent_X₃_of_shortExact`, `AlgebraicGeometry.Scheme.Modules.instIsClosedUnderExtensionsIsQuasicoherent`, `AlgebraicGeometry.Scheme.Modules.instIsWeakSerreClassIsQuasicoherent`, `AlgebraicGeometry.Scheme.Modules.instIsWeakSerreClassIsQuasicoherentMod`.
- `AlgebraicGeometry.Scheme.Modules.derivedQuasicoherent`, `AlgebraicGeometry.Scheme.Modules.derivedQuasicoherentPlus`, `AlgebraicGeometry.Scheme.Modules.derivedQuasicoherentMinus`, `AlgebraicGeometry.Scheme.Modules.derivedQuasicoherentBounded`, `AlgebraicGeometry.Scheme.Modules.derivedQuasicoherent_singleFunctor_obj_iff`, `AlgebraicGeometry.Scheme.Modules.derivedQuasicoherentHeartEquiv`, `AlgebraicGeometry.Scheme.Modules.derivedQuasicoherent_restrictFunctor`, `AlgebraicGeometry.Scheme.Modules.derivedQuasicoherent_iff_of_iSup_eq_top`, `AlgebraicGeometry.Scheme.Modules.derivedQuasicoherent_pullback`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Thomason & Trobaugh 2007](https://doi.org/10.1007/978-0-8176-4576-2_10), *Higher Algebraic K-Theory of Schemes and of Derived Categories*; [Enochs & Estrada 2004](https://doi.org/10.1016/j.aim.2004.06.007), *Relative homological algebra in the category of quasi-coherent sheaves*; [Šťovíček 2013](https://doi.org/10.4171/125-1/10), *Exact model categories, approximation theory, and cohomology of quasi-coherent sheaves*


### Failure of Subobject Closure: `QCoh(X)` is Not a Serre Class

`PaperLib.AlgebraicGeometry.DerivedSheaves.Quasicoherent.Counterexample` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedSheaves/Quasicoherent/Counterexample.lean) · 8 public theorems · 17 definitions · 555 lines

Counterexample showing that quasi-coherent sheaves form a weak Serre class that fails to be a Serre class: on `X = Spec R` for any local integral domain `R` with nonzero non-unit `ϖ ∈ R` and `U = D(ϖ)`, the extension-by-zero counit `j_!(j^* 𝒪_X) ⟶ 𝒪_X` is a monomorphism in `X.Modules` into the quasi-coherent unit module `𝒪_X` whose source is not quasi-coherent, specialized unconditionally to the discrete valuation ring `R = ℤ_{(2)}`.

**Main declarations**

- `AlgebraicGeometry.Scheme.Modules.mono_restrictFunctor_leftAdjoint_counit`, `AlgebraicGeometry.Scheme.Modules.not_isQuasicoherent_extensionByZero_unit`, `AlgebraicGeometry.Scheme.Modules.not_isClosedUnderSubobjects_isQuasicoherent`, `AlgebraicGeometry.Scheme.Modules.not_isSerreClass_isQuasicoherent`, `AlgebraicGeometry.Scheme.Modules.ZLocTwo`, `AlgebraicGeometry.Scheme.Modules.not_isSerreClass_isQuasicoherent_zLocTwo`, `AlgebraicGeometry.Scheme.Modules.quasicoherent_weakSerre_not_serre_witness`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Thomason & Trobaugh 2007](https://doi.org/10.1007/978-0-8176-4576-2_10), *Higher Algebraic K-Theory of Schemes and of Derived Categories*; [Enochs & Estrada 2004](https://doi.org/10.1016/j.aim.2004.06.007), *Relative homological algebra in the category of quasi-coherent sheaves*


### Global Abelianity, Flat Derived Pullback, and Affine Derived Equivalence for `QCoh`

`PaperLib.AlgebraicGeometry.DerivedSheaves.Quasicoherent.Functoriality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedSheaves/Quasicoherent/Functoriality.lean) · 21 public theorems · 6 definitions · 398 lines

Global abelian structure on `QuasicoherentSheaf X` for arbitrary schemes `X : Scheme.{u}` (with no Noetherian, quasi-compactness, or separation hypotheses), exactness of the canonical inclusion into `X.Modules`, exactness and derived functors of flat pullback `derivedPullback` and `boundedDerivedPullback`, derived inclusion into `D_QCoh(X)`, and triangulated affine derived equivalences `affineDerivedEquiv` and `affineBoundedDerivedEquiv`.

**Main declarations**

- `TauCeti.AlgebraicGeometry.QuasicoherentSheaf.abelianOfScheme`, `TauCeti.AlgebraicGeometry.QuasicoherentSheaf.preservesFiniteLimits_ι`, `TauCeti.AlgebraicGeometry.QuasicoherentSheaf.preservesFiniteColimits_ι`, `TauCeti.AlgebraicGeometry.QuasicoherentSheaf.inclusionMod`.
- `TauCeti.AlgebraicGeometry.QuasicoherentSheaf.instAdditivePullback`, `TauCeti.AlgebraicGeometry.QuasicoherentSheaf.instPreservesFiniteColimitsPullback`, `TauCeti.AlgebraicGeometry.QuasicoherentSheaf.instPreservesFiniteLimitsPullbackOfFlat`, `TauCeti.AlgebraicGeometry.QuasicoherentSheaf.derivedPullback`, `TauCeti.AlgebraicGeometry.QuasicoherentSheaf.boundedDerivedPullback`.
- `TauCeti.AlgebraicGeometry.QuasicoherentSheaf.derivedQuasicoherent_inclusionMod`, `TauCeti.AlgebraicGeometry.QuasicoherentSheaf.affineDerivedEquiv`, `TauCeti.AlgebraicGeometry.QuasicoherentSheaf.affineBoundedDerivedEquiv`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Enochs & Estrada 2004](https://doi.org/10.1016/j.aim.2004.06.007), *Relative homological algebra in the category of quasi-coherent sheaves*; [Šťovíček 2013](https://doi.org/10.4171/125-1/10), *Exact model categories, approximation theory, and cohomology of quasi-coherent sheaves*; [Thomason & Trobaugh 2007](https://doi.org/10.1007/978-0-8176-4576-2_10), *Higher Algebraic K-Theory of Schemes and of Derived Categories*


### Weak Serre Subcategories and Cohomological Subcategories of Derived Categories

`PaperLib.AlgebraicGeometry.DerivedSheaves.WeakSerre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedSheaves/WeakSerre.lean) · 65 public theorems · 12 definitions · 1,003 lines

Grothendieck's theory of weak Serre classes (Stacks Project Tag 02MO) in abelian categories and the triangulated and `t`-structural geometry of cohomological subcategories `D_P(C)`, `D⁺_P(C)`, `D⁻_P(C)`, and `Dᵇ_P(C)` inside `DerivedCategory C`:

- **Weak Serre classes and cohomological derived object properties**: `IsWeakSerreClass P` packages isomorphism, zero, kernel, cokernel, and extension closure in `C`; `cohomological P` cuts out complexes with cohomology in `P` in all degrees, with bounded variants `cohomologicalPlus P`, `cohomologicalMinus P`, and `cohomologicalBounded P`.
- **Permanence, images, and five-term closure**: Serre-to-weak-Serre hierarchy, intersections, exact preimages, two-out-of-three short-exact closure, image/coimage closure, and five-term exactness closure (`prop_X₃_of_exact_five`).
- **Abelianity and exact inclusion**: `P.FullSubcategory` is abelian with finite biproducts, created kernels/cokernels, exact additive inclusion `P.ι`, and reflected/preserved `Mono`, `Epi`, `Exact`, and `ShortExact`.
- **Triangulated structure, `t`-structures, heart equivalence, and exact functoriality**: single-complex criterion, `Q.obj` and shift invariance, triangulated two-out-of-three closure, truncation stability (`τ_{≤ n}`, `τ_{≥ n}`), induced `t`-structures on `D_P`, `D⁺_P`, `D⁻_P`, `Dᵇ_P`, heart equivalence `P.FullSubcategory ≌ D_P(C)^♡`, and transfer along exact functors.
- **Algebraic separation witnesses on `AddCommGrpCat.{0}`**: torsion derived separation between `(ℤ/2ℤ)[0]` and `ℤ[0]`, and failure of extension closure for `isKilledBy d` (`d ≥ 2`).

**Main declarations**

- `CategoryTheory.ObjectProperty.IsWeakSerreClass`, `CategoryTheory.ObjectProperty.isWeakSerreClass_iff`, `CategoryTheory.ObjectProperty.prop_X₁_of_shortExact_of_isWeakSerreClass`, `CategoryTheory.ObjectProperty.prop_X₃_of_shortExact_of_isWeakSerreClass`, `CategoryTheory.ObjectProperty.prop_image`, `CategoryTheory.ObjectProperty.prop_coimage`, `CategoryTheory.ObjectProperty.prop_X₃_of_exact_five`, `CategoryTheory.ObjectProperty.instAbelianFullSubcategoryOfIsWeakSerreClass`, `CategoryTheory.ObjectProperty.mono_iff`, `CategoryTheory.ObjectProperty.epi_iff`, `CategoryTheory.ObjectProperty.exact_iff`, `CategoryTheory.ObjectProperty.shortExact_iff`.
- `DerivedCategory.cohomological`, `DerivedCategory.cohomologicalPlus`, `DerivedCategory.cohomologicalMinus`, `DerivedCategory.cohomologicalBounded`, `DerivedCategory.cohomological_singleFunctor_obj_iff`, `DerivedCategory.cohomological_Q_obj_iff`, `DerivedCategory.cohomological_shift_iff`, `DerivedCategory.instIsTriangulatedCohomological`, `DerivedCategory.cohomological_truncLE`, `DerivedCategory.cohomological_truncGE`, `DerivedCategory.instHasInducedTStructureCohomological`, `DerivedCategory.mem_cohomological_heart_iff`, `DerivedCategory.cohomologicalHeartEquiv`, `DerivedCategory.cohomological_mapDerivedCategory`, `DerivedCategory.cohomologicalBounded_mapDerivedCategory`.
- `AddCommGrpCat.torsion_derived_separation_witness`, `AddCommGrpCat.isKilledBy`, `AddCommGrpCat.not_isClosedUnderExtensions_isKilledBy`, `AddCommGrpCat.not_isWeakSerreClass_isKilledBy`, `AddCommGrpCat.isKilledBy_separation_witness`.

**Sources**: [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Krause 2005](https://doi.org/10.1112/s0010437x05001375), *The stable derived category of a Noetherian scheme*; [Thomason & Trobaugh 2007](https://doi.org/10.1007/978-0-8176-4576-2_10), *Higher Algebraic K-Theory of Schemes and of Derived Categories*


