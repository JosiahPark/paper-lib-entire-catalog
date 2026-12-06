# Equivalence

Area `PaperLib.CategoryTheory.Equivalence` of DeepMind's PaperLib: 2 modules, 129 public theorems, 25 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Center` | 72 | Categorical Centers, Equivalence Invariance, and Autoequivalence Actions |
| `OuterAut` | 57 | Skeleton Permutations, Discrete Autoequivalences, and Outer Automorphisms of Groupoids |

### Categorical Centers, Equivalence Invariance, and Autoequivalence Actions

`PaperLib.CategoryTheory.Equivalence.Center` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Equivalence/Center.lean) · 72 public theorems · 14 definitions · 938 lines

For any category `C`, Mathlib defines the categorical center `CatCenter C = End (𝟭 C)` of natural endomorphisms of the identity functor, equipped with its commutative monoid structure (and its commutative ring structure when `C` is preadditive). This module establishes equivalence transport of `CatCenter`, the induced monoid- and ring-automorphism actions of `TauCeti.AutoequivalenceClass`, canonical center descriptions for opposite, one-object (`SingleObj`), and Cartesian product categories, and concrete nontrivial action and sharpness witnesses.

**Main declarations**

- `CategoryTheory.CatCenter.ext_of_essSurj`, `CategoryTheory.CatCenter.eq_iff_app_functor_of_essSurj`: determination of `CatCenter D` on the object image of an essentially surjective functor `F : C ⥤ D`.
- `CategoryTheory.Equivalence.catCenterMulEquiv`: canonical monoid isomorphism `CatCenter C ≃* CatCenter D` induced by `e : C ≌ D`, with `_def`, component formulas, uniqueness characterization (`catCenterMulEquiv_apply_eq_iff`, `existsUnique_app_functor_eq`), coherence, and central scalar intertwining (`map_catCenter_smul`, `mapIso_catCenter_units_smul`).
- `CategoryTheory.Equivalence.catCenterMulEquiv_eq_of_iso`, `CategoryTheory.CatCenter.autoequivalenceAction`: natural-isomorphism invariance of `catCenterMulEquiv` and the canonical group homomorphism `TauCeti.AutoequivalenceClass C →* MulAut (CatCenter C)` with transport equivariance along `Equivalence.autoequivalenceClassCongr`.
- `CategoryTheory.Equivalence.catCenterRingEquiv`, `CategoryTheory.Equivalence.catCenterRingEquiv_toCatCenter`, `CategoryTheory.Equivalence.functor_additive_of_hasBinaryProducts`, `CategoryTheory.Equivalence.inverse_additive_of_hasBinaryProducts`, `CategoryTheory.CatCenter.autoequivalenceRingAction`: additive and `R`-linear center ring isomorphisms, automatic additivity of equivalences out of preadditive categories with binary products, and the induced action `TauCeti.AutoequivalenceClass C →* RingAut (CatCenter C)`.
- `CategoryTheory.CatCenter.opMulEquiv`, `CategoryTheory.CatCenter.opRingEquiv`, `CategoryTheory.CatCenter.singleObjMulEquiv`, `CategoryTheory.CatCenter.prodMonoidHom`, `CategoryTheory.CatCenter.prodMulEquiv`, `CategoryTheory.CatCenter.prodRingEquiv`, `CategoryTheory.CatCenter.not_surjective_prodMonoidHom_discrete_bool_singleObj_nat`, `CategoryTheory.CatCenter.autoequivalenceRingAction_braiding_ne_one_moduleCat_rat`: centers of opposite, one-object, and product categories, sharpness without zero morphisms, and nontrivial swap action on `CatCenter (ModuleCat ℚ × ModuleCat ℚ)`.

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Bass 1968](https://zbmath.org/0174.30302), *Algebraic K-theory*; [Bruguières & Virelizier 2011](https://doi.org/10.1090/s0002-9947-2011-05342-0), *Quantum double of Hopf monads and categorical centers*


### Skeleton Permutations, Discrete Autoequivalences, and Outer Automorphisms of Groupoids

`PaperLib.CategoryTheory.Equivalence.OuterAut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Equivalence/OuterAut.lean) · 57 public theorems · 11 definitions · 899 lines

This module develops the action of autoequivalence class groups on categorical skeletons, completely classifies natural-isomorphism classes of endofunctors and autoequivalences of discrete categories, and establishes the outer-automorphism classification of autoequivalence groups for one-object categories and connected groupoids.

**Main declarations**

- `CategoryTheory.Equivalence.exists_toAutoequivalenceClass_eq`, `CategoryTheory.Equivalence.toAutoequivalenceClass_surjective`: surjectivity of `Equivalence.toAutoequivalenceClass`.
- `CategoryTheory.autoequivalenceSkeletonPerm`, `CategoryTheory.autoequivalenceSkeletonPerm_toAutoequivalenceClass`, `CategoryTheory.autoequivalenceSkeletonPerm_toAutoequivalenceClass_toSkeleton`, `CategoryTheory.autoequivalenceSkeletonPerm_inv_toAutoequivalenceClass_toSkeleton`, `CategoryTheory.autoequivalenceSkeletonPerm_toAutoequivalenceClass_eq_one_iff`, `CategoryTheory.mem_ker_autoequivalenceSkeletonPerm_iff`, `CategoryTheory.autoequivalenceSkeletonPerm_autoequivalenceClassCongr`: skeleton permutation representation of `TauCeti.AutoequivalenceClass C`, its kernel, and equivariance under equivalence transport.
- `CategoryTheory.Discrete.skeletonEquiv`, `CategoryTheory.Discrete.endofunctorClassOpMulEquiv`, `CategoryTheory.Discrete.autoequivalenceClassMulEquivPerm`, `CategoryTheory.Discrete.skeletonEquiv_conj_autoequivalenceSkeletonPerm`, `CategoryTheory.Discrete.autoequivalenceSkeletonPerm_injective`, `CategoryTheory.Discrete.ker_autoequivalenceSkeletonPerm`: complete monoid and group classifications of endofunctor and autoequivalence classes on `Discrete I`.
- `CategoryTheory.SingleObj.mapHomIsoOfConj`, `CategoryTheory.SingleObj.nonempty_mapHom_iso_iff`: unit-conjugation characterization of natural isomorphisms between functors `SingleObj M ⥤ SingleObj N`.
- `MulAut.innerAut`, `MulAut.instNormalInnerAut`, `MulAut.OutAut`, `MulAut.innerAut_eq_bot_of_commGroup`: inner and outer automorphism groups of a group `G`.
- `CategoryTheory.SingleObj.mulAutToAutoequivalenceClass`, `CategoryTheory.SingleObj.mulAutToAutoequivalenceClass_surjective`, `CategoryTheory.SingleObj.ker_mulAutToAutoequivalenceClass`, `CategoryTheory.SingleObj.outAutMulEquivAutoequivalenceClass`, `CategoryTheory.SingleObj.mulAutEquivAutoequivalenceClassOfComm`: canonical outer-automorphism classification of `TauCeti.AutoequivalenceClass (SingleObj G)`.
- `CategoryTheory.connectedGroupoidOutAutMulEquiv`: canonical group isomorphism `MulAut.OutAut (End x₀) ≃* TauCeti.AutoequivalenceClass C` for a connected groupoid `C`.
- `CategoryTheory.SingleObj.mulAutToAutoequivalenceClass_inv_multiplicative_int_ne_one`, `CategoryTheory.SingleObj.orderOf_mulAutToAutoequivalenceClass_inv_multiplicative_int`, `CategoryTheory.SingleObj.toSingleObjEquiv_conj_toAutoequivalenceClass`, `CategoryTheory.SingleObj.mulAut_conj_swap_perm_fin_three_ne_one`, `CategoryTheory.SingleObj.mulAutToAutoequivalenceClass_conj_swap_perm_fin_three`: concrete abelian (`Multiplicative ℤ`) and nonabelian (`Equiv.Perm (Fin 3)`) witnesses.

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*; [Bass 1968](https://zbmath.org/0174.30302), *Algebraic K-theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


