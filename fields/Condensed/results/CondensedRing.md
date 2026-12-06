# Condensed Ring

Area `PaperLib.Condensed.CondensedRing` of DeepMind's PaperLib: 2 modules, 59 public theorems, 89 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `HuberLocCompletionInterop/DvrCompletionBridge` | 30 | Huber Rational Localization and DVR Completion Bridge |
| `InternalModule/CondensedRingModule` | 29 | Condensed Rings, Commutative Condensed Rings, and Internal Condensed Modules |

### Huber Rational Localization and DVR Completion Bridge

`PaperLib.Condensed.CondensedRing.HuberLocCompletionInterop.DvrCompletionBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/CondensedRing/HuberLocCompletionInterop/DvrCompletionBridge.lean) · 30 public theorems · 28 definitions · 1,392 lines

This module bridges TauCeti's completed rational localization theory for Huber rings, the refinement category and functor `presentationFunctor`, truncated power-series evaluations on adic completions, and Mathlib's formal Laurent series `κ⸨X⸩`.

**Main results**

- `Condensed.HuberLocCompletionInterop.toCompletionLoc_universalContinuousLift`: bundled universal continuous lift from `A →+* B` out of a completed rational localization `A⟨T/s⟩`.
- `Condensed.HuberLocCompletionInterop.restrictionHom_refinementFunctor_comp_simp`: functorial simplification of composite restriction morphisms in `presentationFunctor`.
- `Condensed.HuberLocCompletionInterop.powerSeriesTruncEval_projectiveLimit_iso`: projective limit isomorphism `κ⟦X⟧ ≃ₐ[k] AdicCompletion (IsLocalRing.maximalIdeal R) R` whose `n`-th coordinate is `IsLocalRing.powerSeriesTruncEvalAlgHom`.
- `Condensed.HuberLocCompletionInterop.dvrPairOfDefinition_completion_eq_laurent`: topological ring isomorphism identifying the completed rational localization of an equicharacteristic DVR away from a uniformizer with formal Laurent series `κ⸨X⸩`.

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Condensed Rings, Commutative Condensed Rings, and Internal Condensed Modules

`PaperLib.Condensed.CondensedRing.InternalModule.CondensedRingModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/CondensedRing/InternalModule/CondensedRingModule.lean) · 29 public theorems · 61 definitions · 1,446 lines

This module develops the foundational algebra of condensed rings, commutative condensed rings, and internal modules over a condensed ring (`SheafOfModules` over the coherent site `CompHaus`):

1. **Condensed Rings & Sectionwise Algebra**: `CondensedRingObj` (`Condensed.{u} RingCat.{u + 1}`) and `CondensedCommRingObj` (`Condensed.{u} CommRingCat.{u + 1}`), forgetful functor to condensed rings (`condensedCommRingToRing`), sectionwise ring/commutative-ring operations, and finite disjoint union sheaf characterization on `Stonean`.
2. **Condensed Modules Over a Condensed Ring (`CondensedModObj`)**: `SheafOfModules.{u + 1} A` for `A : CondensedRingObj.{u}`, sectionwise `Module` structure, unit and free condensed modules, section evaluation on `Stonean`, and exactness/faithfulness of the forgetful functor to `CondensedAb`.
3. **Discrete and Topological Condensed Rings**: `discreteToCondensedRingFunctor`, full faithfulness and adjunction with underlying global sections, continuous-map condensed rings associated to topological rings (including `ℤ_[p]`), and comparison with `CondensedMod R`.
4. **Limits, Filtered Colimits, Base Change, and Internal Hom**: completeness, cocompleteness, abelian structure, finite biproducts, restriction and extension of scalars adjunction, and closed monoidal tensor and internal Hom functors via the small model of `CompHaus`.

**Main declarations**

- `Condensed.ProfiniteAnalytic.CondensedRingObj`, `CondensedCommRingObj`, `condensedCommRingToRing`: condensed rings and commutative condensed rings.
- `Condensed.ProfiniteAnalytic.CondensedModObj`, `CondensedCommModObj`, `unitCondensedMod`, `freeCondensedMod`, `condensedModToSheafAddCommGrp`, `condensedModToCondensedAb`, `shortExact_map_condensedModToCondensedAb`: internal condensed modules, free generators, and exact forgetful functors.
- `Condensed.ProfiniteAnalytic.discreteToCondensedRingFunctor`, `discreteModEquivCondensedModObj`, `topRingToCondensedRing`, `pAdicIntCondensedCommRing`: discrete and topological condensed rings.
- `Condensed.ProfiniteAnalytic.condensedRestrictScalars`, `condensedExtendScalars`, `condensedExtendRestrictAdjunction`, `condensedCommModTensor`, `condensedCommModInternalHom`, `condensedCommModTensorHomAdjunction`: limits, colimits, abelian structure, scalar adjunctions, and closed monoidal tensor–Hom structure.

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; [Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*


