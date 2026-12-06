# Dagger

Area `PaperLib.CategoryTheory.Dagger` of DeepMind's PaperLib: 14 modules, 644 public theorems, 248 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 90 | Dagger Categories |
| `Cofree` | 65 | Cofree Dagger Categories and the Forgetful–Cofree Adjunction |
| `DaggerCat` | 33 | The Category of Dagger Categories |
| `Free` | 47 | Free Dagger Category on a Category |
| `InnerAdjoint` | 21 | Inner Adjoints and Strictification of Unitary Categories to Dagger Categories |
| `InnerProduct` | 25 | Inner Product Categories and Bijection with Unitary Structures |
| `InnerSpecialMaps` | 15 | Isometries and Special Maps in Inner Product Categories |
| `Involutive` | 60 | Achiral Involutive Categories and Bridge to Dagger Categories |
| `InvolutiveFunctor` | 59 | Involutive Functors, Achiral Transformations, and the Tethering Cube |
| `InvolutiveTwoCat` | 8 | Strict 2-Categories of Achiral Involutive and Dagger Categories |
| `Monoidal` | 44 | Dagger Monoidal, Braided, Symmetric, and Compact Closed Categories |
| `StrictIso` | 49 | Strict Dagger Isomorphisms, Opposite Twists, and Image Subcategories |
| `Unitary` | 39 | Unitary Categories, Unitary Functors, and Pre-Unitary Coreflection Adjunction |
| `ZigzagPath` | 89 | Zigzag Paths and Normal Forms in Dagger Categories |

### Dagger Categories

`PaperLib.CategoryTheory.Dagger.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Dagger/Basic.lean) · 90 public theorems · 23 definitions · 953 lines

This module develops foundational infrastructure for dagger categories (`CategoryTheory.DaggerCategory`), defined as categories equipped with an identity-on-objects contravariant involutive functor `dagger : (X ⟶ Y) → (Y ⟶ X)` (with scoped postfix notation `f†`).

**Main declarations**

- `CategoryTheory.DaggerCategory`, `CategoryTheory.DaggerCategory.daggerEquiv`, `CategoryTheory.DaggerCategory.daggerIso`, `CategoryTheory.DaggerCategory.daggerFunctor`, `CategoryTheory.DaggerCategory.daggerOppositeFunctor`, `CategoryTheory.DaggerCategory.daggerEquivalence`, `CategoryTheory.Opposite.instDaggerCategory`.
- `CategoryTheory.DaggerCategory.IsSelfAdjoint`, `CategoryTheory.DaggerCategory.IsIsometry`, `CategoryTheory.DaggerCategory.IsUnitary`, `CategoryTheory.DaggerCategory.IsUnitary.toIso`.
- `CategoryTheory.Functor.IsDagger`, `CategoryTheory.DaggerFunctor`, `CategoryTheory.DaggerCategory.endStarMul`, `CategoryTheory.DaggerCategory.daggerEndMulEquiv`.
- `CategoryTheory.RelCat.instDaggerCategory`, `CategoryTheory.DaggerCategory.ofGroupoid`, `CategoryTheory.Prod.instDaggerCategory`, `CategoryTheory.Discrete.instDaggerCategory`.
- `CategoryTheory.RelCat.asymRel`, `CategoryTheory.RelCat.projRel`, `CategoryTheory.RelCat.embedFinTwoToFinThree`, `CategoryTheory.RelCat.cycleFinThree`.

**Literature-linked results**

- *theorem, exact match* — Involutivity and isomorphism/monomorphism/epimorphism duality under the dagger involution. (4 declarations; Heunen & Vicary 2019)

**Sources**: [Heunen & Vicary 2019](https://openalex.org/W3000788336), *Categories for Quantum Theory: An Introduction*; [Selinger 2007](https://doi.org/10.1016/j.entcs.2006.12.018), *Dagger compact closed categories and completely positive maps (extended abstract)*


### Cofree Dagger Categories and the Forgetful–Cofree Adjunction

`PaperLib.CategoryTheory.Dagger.Cofree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Dagger/Cofree.lean) · 65 public theorems · 11 definitions · 636 lines

This module constructs the cofree dagger category `CategoryTheory.CofreeDagger B` over an arbitrary category `B`, equips its hom-sets with the canonical rectangular-band operation `CofreeDagger.homMul`, establishes the universal property of `CofreeDagger.lift` with respect to the forgetful projection `CofreeDagger.proj`, lifts the construction to a functor `Cat.cofreeDagger : Cat.{v, u} ⥤ DaggerCat.{v, u}`, proves the adjunction `DaggerCat.forgetToCatAdjCofree : DaggerCat.forgetToCat.{v, u} ⊣ Cat.cofreeDagger.{v, u}` and its induced monad `DaggerCat.cofreeMonad`, and records concrete separating witnesses over `Fin 2` and `SingleObj (Multiplicative ℤ)`.

**Main declarations**

- `CategoryTheory.CofreeDagger`, `CategoryTheory.CofreeDagger.equiv`, `CategoryTheory.CofreeDagger.Hom`, `CategoryTheory.CofreeDagger.category`, `CategoryTheory.CofreeDagger.daggerCategory`, `CategoryTheory.CofreeDagger.homEquiv`, `CategoryTheory.CofreeDagger.homMul`.
- `CategoryTheory.CofreeDagger.proj`, `CategoryTheory.CofreeDagger.lift`, `CategoryTheory.CofreeDagger.lift_spec`, `CategoryTheory.CofreeDagger.lift_unique`, `CategoryTheory.CofreeDagger.map`, `CategoryTheory.CofreeDagger.map_comp_proj`, `CategoryTheory.CofreeDagger.map_eq_lift`, `CategoryTheory.CofreeDagger.lift_comp_map`.
- `CategoryTheory.Cat.cofreeDagger`, `CategoryTheory.DaggerCat.forgetToCatAdjCofree`, `CategoryTheory.DaggerCat.cofreeMonad`.
- `CategoryTheory.CofreeDagger.finTwo_hom_isEmpty`, `CategoryTheory.CofreeDagger.not_full_proj_finTwo`, `CategoryTheory.CofreeDagger.homMul_not_comm_singleObjInt`, `CategoryTheory.CofreeDagger.homMul_no_leftZero_singleObjInt`, `CategoryTheory.CofreeDagger.homMul_no_rightZero_singleObjInt`.

**Literature-linked results**

- *theorem, exact match* — Universal property of the cofree dagger category and rectangular-band laws on its hom-sets. (5 declarations; Heunen & Karvonen 2016; Karvonen 2019)

**Sources**: [Heunen & Vicary 2019](https://openalex.org/W3000788336), *Categories for Quantum Theory: An Introduction*; [Heunen & Karvonen 2016](https://doi.org/10.70930/tac/kvbpoc6x), *Monads on dagger categories*; [Karvonen 2019](https://doi.org/10.48550/arxiv.1904.10805), *The Way of the Dagger*


### The Category of Dagger Categories

`PaperLib.CategoryTheory.Dagger.DaggerCat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Dagger/DaggerCat.lean) · 33 public theorems · 13 definitions · 382 lines

This module constructs the bundled category `CategoryTheory.DaggerCat` of dagger categories and dagger functors, together with its strict dagger isomorphism bridges, forgetful functor to `Cat`, opposite dagger-category endofunctor, canonical self-duality isomorphism, and a concrete witness showing that the forgetful functor to `Cat` is faithful but not full.

**Main declarations**

- `CategoryTheory.DaggerCat`, `CategoryTheory.DaggerCat.of`, `CategoryTheory.DaggerCat.Hom`, `CategoryTheory.DaggerCat.homOfFunctor`, `CategoryTheory.DaggerCat.homOfDaggerFunctor`, `CategoryTheory.DaggerCat.category`, `CategoryTheory.DaggerCat.equivFunctor`.
- `CategoryTheory.DaggerCat.toStrictDaggerIso`, `CategoryTheory.DaggerCat.ofStrictDaggerIso`.
- `CategoryTheory.DaggerCat.forgetToCat`, `CategoryTheory.DaggerCat.forgetToCat_faithful`, `CategoryTheory.DaggerCat.opFunctor`, `CategoryTheory.DaggerCat.selfDualityIso`.
- `CategoryTheory.DaggerCat.not_full_forgetToCat`.

**Literature-linked results**

- *theorem, exact match* — Non-fullness witness for the forgetful functor DagCat → Cat. (1 declaration; Heunen & Vicary 2019)

**Sources**: [Heunen & Vicary 2019](https://openalex.org/W3000788336), *Categories for Quantum Theory: An Introduction*; [Heunen & Karvonen 2016](https://doi.org/10.70930/tac/kvbpoc6x), *Monads on dagger categories*


### Free Dagger Category on a Category

`PaperLib.CategoryTheory.Dagger.Free` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Dagger/Free.lean) · 47 public theorems · 11 definitions · 680 lines

This module constructs the free dagger category `CategoryTheory.ZigzagDagger B` on an arbitrary category `B` via the quotient of `PreZigzag` paths modulo identity-edge cancellation, establishes its universal property and functoriality, promotes the construction to the adjunction `DaggerCat.freeAdjForget : Cat.freeDagger ⊣ DaggerCat.forgetToCat` and induced comonad `DaggerCat.freeComonad`, and supplies concrete separating witnesses over `Fin 2` and `SingleObj (Multiplicative ℤ)`, all under standard Lean axioms.

**Main declarations**

- `CategoryTheory.ZigzagDagger`, `CategoryTheory.ZigzagDagger.equiv`, `CategoryTheory.ZigzagDagger.homMk`, `CategoryTheory.ZigzagDagger.instCategory`, `CategoryTheory.ZigzagDagger.instDaggerCategory`, `CategoryTheory.ZigzagDagger.normalForm`.
- `CategoryTheory.ZigzagDagger.incl`, `CategoryTheory.ZigzagDagger.incl_faithful`, `CategoryTheory.ZigzagDagger.lift`, `CategoryTheory.ZigzagDagger.lift_isDagger`, `CategoryTheory.ZigzagDagger.lift_spec`, `CategoryTheory.ZigzagDagger.lift_unique`, `CategoryTheory.ZigzagDagger.map`, `CategoryTheory.ZigzagDagger.map_isDagger`.
- `CategoryTheory.Cat.freeDagger`, `CategoryTheory.DaggerCat.freeAdjForget`, `CategoryTheory.DaggerCat.freeComonad`.
- `CategoryTheory.ZigzagDagger.finTwo_hom_one_zero_isEmpty`, `CategoryTheory.ZigzagDagger.finTwoZigzagOneZero`, `CategoryTheory.ZigzagDagger.finTwoZigzagOneZero_nonempty`, `CategoryTheory.ZigzagDagger.not_full_incl_finTwo`, `CategoryTheory.ZigzagDagger.homMk_normalLenTwoExample_ne_single`, `CategoryTheory.ZigzagDagger.incl_nontrivialGenerator_ne_id`.

**Literature-linked results**

- *theorem, exact match* — Canonical normal-form characterization of morphisms and universal property of the free dagger category. (4 declarations; Heunen & Karvonen 2016; Karvonen 2019)

**Sources**: [Heunen & Vicary 2019](https://openalex.org/W3000788336), *Categories for Quantum Theory: An Introduction*; [Heunen & Karvonen 2016](https://doi.org/10.70930/tac/kvbpoc6x), *Monads on dagger categories*; [Karvonen 2019](https://doi.org/10.48550/arxiv.1904.10805), *The Way of the Dagger*


### Inner Adjoints and Strictification of Unitary Categories to Dagger Categories

`PaperLib.CategoryTheory.Dagger.InnerAdjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Dagger/InnerAdjoint.lean) · 21 public theorems · 16 definitions · 926 lines

This module formalizes inner adjoints in inner product categories, the induced strict adjoint-involution dagger category `CategoryTheory.AdjointDagger`, the canonical isomorphism of inner product / unitary categories `C ≅ AdjointDagger C`, and the strictification 1-equivalence and 2-biequivalence between `CategoryTheory.UnitaryCat` and `CategoryTheory.DaggerTwoCat`.

**Main declarations**

- `CategoryTheory.IsInnerAdjoint`, `CategoryTheory.innerAdjoint`, `CategoryTheory.existsUnique_isInnerAdjoint`: existence, uniqueness, and involution laws for inner adjoints `f* := φ_B ≫ f† ≫ φ_A⁻¹`.
- `CategoryTheory.AdjointDagger`, `CategoryTheory.InnerProductCategory.toAdjointDagger`, `CategoryTheory.InnerProductCategory.fromAdjointDagger`: strictification of an inner product category to a `DaggerCategory` via `(Id, φ⁻¹)`.
- `CategoryTheory.UnitaryCat.strictifyToDagger`, `CategoryTheory.UnitaryCat.catEquivDaggerTwoCat`, `CategoryTheory.UnitaryCat.biequivalenceDaggerTwoCat`: strict 2-functor `UnitaryCat ⥤ DaggerTwoCat` and equivalence / `TauCeti.Biequivalence UnitaryCat DaggerTwoCat`.

**Literature-linked results**

- *theorem, close match* — Existence, uniqueness, involutivity, contravariant functoriality, and unitary-functor preservation of inner adjoints. (5 declarations; Jacobs 2012; Yau 2020)

**Sources**: [Yau 2020](https://doi.org/10.1007/978-3-030-61203-0), *Involutive Category Theory*; [Heunen & Vicary 2019](https://openalex.org/W3000788336), *Categories for Quantum Theory: An Introduction*; [Jacobs 2012](https://doi.org/10.1007/s10701-011-9595-7), *Involutive Categories and Monoids, with a GNS-Correspondence*


### Inner Product Categories and Bijection with Unitary Structures

`PaperLib.CategoryTheory.Dagger.InnerProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Dagger/InnerProduct.lean) · 25 public theorems · 20 definitions · 891 lines

This module formalizes inner product categories over achiral involutive categories, the bijection between unitary structures and inner product structures, redundancy of `[IP.2](b)`, preservation of inner products by involutive functors, and the strict 2-category `CategoryTheory.InnerProductCat`.

**Main declarations**

- `CategoryTheory.dualInnerProdFor`, `CategoryTheory.ip2_equiv_double_dagger`, `CategoryTheory.InnerProductCategory`, `CategoryTheory.innerProd`, `CategoryTheory.dualInnerProd`: inner product combinators, dual inner products, double-dagger reformulation, and inner product categories.
- `CategoryTheory.UnitaryCategory.toInnerProductCategory`, `CategoryTheory.InnerProductCategory.toUnitaryCategory`, `CategoryTheory.InnerProductCategory.ofIP2a`, `CategoryTheory.unitaryEquivInnerProduct`: bijection between unitary and inner product structures and redundancy of `[IP.2](b)`.
- `CategoryTheory.InvolutiveFunctor.PreservesInnerProduct`, `CategoryTheory.InnerProductFunctor`, `CategoryTheory.InnerProductCat`, `CategoryTheory.InnerProductCat.toUnitaryCat`, `CategoryTheory.UnitaryCat.toInnerProductCat`: functorial preservation and the strict 2-category `InnerProductCat`.

**Literature-linked results**

- *theorem, close match* — Axiom equivalence, factorization through unitary structure isomorphisms, and equivalence of inner-product preservation with unitarity. (4 declarations; Jacobs 2012; Yau 2020)

**Sources**: [Yau 2020](https://doi.org/10.1007/978-3-030-61203-0), *Involutive Category Theory*; [Heunen & Vicary 2019](https://openalex.org/W3000788336), *Categories for Quantum Theory: An Introduction*; [Jacobs 2012](https://doi.org/10.1007/s10701-011-9595-7), *Involutive Categories and Monoids, with a GNS-Correspondence*


### Isometries and Special Maps in Inner Product Categories

`PaperLib.CategoryTheory.Dagger.InnerSpecialMaps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Dagger/InnerSpecialMaps.lean) · 15 public theorems · 5 definitions · 386 lines

This module formalizes special classes of morphisms in inner product categories — isometries, unitary isomorphisms, Hermitian endomorphisms, positive morphisms, and normal endomorphisms — along with their characterizations in terms of the unitary structure maps `φ_X` and inner adjoints `f*` and the containment relations `Hermitian ⊆ Normal` and `Unitary ⊆ Normal`.

**Main declarations**

- `CategoryTheory.IsInnerIsometry`, `CategoryTheory.IsInnerUnitary`, `CategoryTheory.IsInnerHermitian`, `CategoryTheory.IsInnerPositive`, `CategoryTheory.IsInnerNormal`: special classes of morphisms in an `InnerProductCategory`.
- `CategoryTheory.isInnerIsometry_iff_conj_unitaryIso`, `CategoryTheory.isInnerIsometry_iff_comp_innerAdjoint`, `CategoryTheory.isInnerIsometry_iso_tfae`: characterizations of isometries and unitary isomorphisms.
- `CategoryTheory.isInnerUnitary_daggerMap_iff`, `CategoryTheory.isInnerUnitary_ipUnitaryIso`, `CategoryTheory.isInnerUnitary_involutorIso`: unitarity of `f†`, `φ_A`, and `ι_A`.
- `CategoryTheory.isInnerHermitian_iff_comm_unitaryIso`, `CategoryTheory.isInnerHermitian_iff_eq_innerAdjoint`, `CategoryTheory.isInnerPositive_dagger_iff`, `CategoryTheory.isInnerNormal_iff_comm_innerAdjoint`, `CategoryTheory.IsInnerHermitian.isInnerNormal`, `CategoryTheory.IsInnerUnitary.isInnerNormal`: characterizations and containments.

**Literature-linked results**

- *theorem, close match* — Inner-adjoint characterizations of special morphism classes and inclusions Hermitian ⊆ Normal, Unitary ⊆ Normal. (7 declarations; Heunen & Vicary 2019)

**Sources**: [Heunen & Vicary 2019](https://openalex.org/W3000788336), *Categories for Quantum Theory: An Introduction*; [Yau 2020](https://doi.org/10.1007/978-3-030-61203-0), *Involutive Category Theory*; [Selinger 2007](https://doi.org/10.1016/j.entcs.2006.12.018), *Dagger compact closed categories and completely positive maps (extended abstract)*


### Achiral Involutive Categories and Bridge to Dagger Categories

`PaperLib.CategoryTheory.Dagger.Involutive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Dagger/Involutive.lean) · 60 public theorems · 13 definitions · 737 lines

This module develops achiral involutive categories (`CategoryTheory.InvolutiveCategory`), consisting of a category `C` equipped with a contravariant endofunctor `dagger : Cᵒᵖ ⥤ C`, a natural isomorphism `involutor : 𝟭 C ≅ dagger.rightOp ⋙ dagger`, and the coherence triangle `Functor.IsInvolutiveDual dagger involutor`.

**Main declarations**

- `CategoryTheory.InvolutiveCategory`, `CategoryTheory.daggerObj`, `CategoryTheory.daggerMap`, `CategoryTheory.involutorIso`, `CategoryTheory.InvolutiveCategory.ext`.
- `CategoryTheory.InvolutiveCategory.isInvolutiveDual`, `CategoryTheory.InvolutiveCategory.dualityEquivalence`, `CategoryTheory.InvolutiveCategory.dualityEquivalenceSymm`, `CategoryTheory.InvolutiveCategory.rightOpAdjunction`.
- `CategoryTheory.daggerMapEquiv`, `CategoryTheory.daggerMapIso`, `CategoryTheory.InvolutiveCategory.instOpposite`.
- `CategoryTheory.IsStrictInvolutive`, `CategoryTheory.DaggerCategory.toInvolutiveCategory`, `CategoryTheory.DaggerCategory.instIsStrictInvolutive`, `CategoryTheory.IsStrictInvolutive.toDaggerCategory`, `CategoryTheory.DaggerCategory.equivStrictInvolutive`.

**Literature-linked results**

- *theorem, close match* — Coherence and involutivity identities for the contravariant involution functor. (4 declarations; Egger 2011; Jacobs 2012)

**Sources**: [Yau 2020](https://doi.org/10.1007/978-3-030-61203-0), *Involutive Category Theory*; [Egger 2011](https://doi.org/10.70930/tac/ill9238y), *On involutive monoidal categories*; [Jacobs 2012](https://doi.org/10.1007/s10701-011-9595-7), *Involutive Categories and Monoids, with a GNS-Correspondence*


### Involutive Functors, Achiral Transformations, and the Tethering Cube

`PaperLib.CategoryTheory.Dagger.InvolutiveFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Dagger/InvolutiveFunctor.lean) · 59 public theorems · 22 definitions · 899 lines

This module develops involutive functors (`CategoryTheory.InvolutiveFunctor`) and achiral transformations (`CategoryTheory.AchiralTrans`) between achiral involutive categories, together with their strict dagger functor specialization (`Functor.IsDagger`, `DaggerFunctor`), the three-dimensional tethering cube, split monicity and invertibility criteria for achiral transformations, and achiral naturality of the involutor.

**Main declarations**

- `CategoryTheory.InvolutiveFunctor`, `CategoryTheory.InvolutiveFunctor.preservatorIso`, `CategoryTheory.InvolutiveFunctor.id`, `CategoryTheory.InvolutiveFunctor.comp`: involutive functors `(F, γ)` between involutive categories, identity, and strictly associative horizontal composition.
- `CategoryTheory.InvolutiveFunctor.ofDaggerFunctor`, `CategoryTheory.DaggerFunctor.toInvolutiveFunctor`, `CategoryTheory.Functor.IsDagger.of_involutiveFunctor`: bridge between strict dagger functors (`Functor.IsDagger`, `DaggerFunctor`) and involutive functors with identity preservator.
- `CategoryTheory.InvolutiveCategory.daggerFunctor`, `CategoryTheory.InvolutiveCategory.daggerOpFunctor`, `CategoryTheory.InvolutiveCategory.doubleDaggerFunctor`: canonical involutive functors induced by `InvolutiveCategory.dagger` and `dagger.rightOp ⋙ dagger`.
- `CategoryTheory.AchiralTrans`, `CategoryTheory.AchiralTrans.tether`, `CategoryTheory.AchiralTrans.ofTether`, `CategoryTheory.achiralTrans_tether_iff`, `CategoryTheory.InvolutiveFunctor.instCategory`: achiral transformations via `bottom_sq` and `right_sq` of the tethering cube, equivalence with componentwise tethering, category structure, and whiskering.
- `CategoryTheory.AchiralTrans.retractionApp`, `CategoryTheory.AchiralTrans.isSplitMono_app`, `CategoryTheory.AchiralTrans.IsDualTethered`, `CategoryTheory.AchiralTrans.isIso_iff_forall_isSplitEpi`, `CategoryTheory.AchiralTrans.isIso_iff_dualTether`, `CategoryTheory.achiralTrans_dagger_isometry`: split monicity, invertibility criteria, and dagger-isometry specialization.
- `CategoryTheory.InvolutiveCategory.involutorTrans`, `CategoryTheory.InvolutiveCategory.isIso_involutorTrans`: achiral naturality and invertibility of the involutor `𝟭 C ≅ dagger.rightOp ⋙ dagger`.

**Literature-linked results**

- *theorem, close match* — Coherence laws for involutive functors, invertibility via dual tethering, and dagger-isometry specialization for achiral transformations. (4 declarations; Yau 2020)

**Sources**: [Yau 2020](https://doi.org/10.1007/978-3-030-61203-0), *Involutive Category Theory*; [Egger 2011](https://doi.org/10.70930/tac/ill9238y), *On involutive monoidal categories*


### Strict 2-Categories of Achiral Involutive and Dagger Categories

`PaperLib.CategoryTheory.Dagger.InvolutiveTwoCat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Dagger/InvolutiveTwoCat.lean) · 8 public theorems · 30 definitions · 853 lines

This module organizes achiral involutive categories, involutive functors, and achiral transformations into the strict 2-category `CategoryTheory.InvolutiveCat`, its locally groupoidal strict `(2,1)`-category `CategoryTheory.InvolutiveIsoCat` of invertible achiral transformations, and the strict 2-category `CategoryTheory.DaggerTwoCat` of strict dagger categories, strict dagger functors, and dagger-isometric natural transformations, connected by forgetful and inclusion strict pseudofunctors.

**Main declarations**

- `CategoryTheory.InvertibleAchiralTrans`, `CategoryTheory.InvertibleAchiralTrans.equivIso`, `CategoryTheory.InvertibleAchiralTrans.equivDualTethered`: bundled invertible achiral transformations and equivalences with `F ≅ G` and dual-tethered achiral transformations.
- `CategoryTheory.InvolutiveCat`, `CategoryTheory.InvolutiveCat.instBicategory`, `CategoryTheory.InvolutiveCat.instStrict`, `CategoryTheory.InvolutiveCat.forgetToCat`, `CategoryTheory.InvolutiveCat.not_isLocallyGroupoid`: strict 2-category of achiral involutive categories, forgetful strict 2-functor to `Cat`, and proof that `InvolutiveCat` is not locally groupoidal.
- `CategoryTheory.InvolutiveIsoCat`, `CategoryTheory.InvolutiveIsoCat.instBicategory`, `CategoryTheory.InvolutiveIsoCat.instStrict`, `CategoryTheory.InvolutiveIsoCat.isLocallyGroupoid`, `CategoryTheory.InvolutiveIsoCat.inclusionStrict`: strict `(2,1)`-category in which all 2-cells are invertible achiral transformations.
- `CategoryTheory.DaggerAchiralTrans`, `CategoryTheory.DaggerTwoCat`, `CategoryTheory.DaggerTwoCat.instBicategory`, `CategoryTheory.DaggerTwoCat.instStrict`, `CategoryTheory.DaggerTwoCat.toInvolutiveCat`, `CategoryTheory.DaggerTwoCat.homEquivInvolutive`: strict 2-category of dagger categories and locally isomorphic strict 2-functor into `InvolutiveCat`.

**Literature-linked results**

- *theorem, close match* — Local groupoidality of InvolutiveIsoCat and separation from InvolutiveCat via non-invertible isometric achiral 2-cells. (2 declarations; Yau 2020)

**Sources**: [Yau 2020](https://doi.org/10.1007/978-3-030-61203-0), *Involutive Category Theory*; [Heunen & Karvonen 2019](https://doi.org/10.70930/tac/2o9hyq8b), *Limits in dagger categories*


### Dagger Monoidal, Braided, Symmetric, and Compact Closed Categories

`PaperLib.CategoryTheory.Dagger.Monoidal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Dagger/Monoidal.lean) · 44 public theorems · 11 definitions · 690 lines

This module develops monoidal, braided, symmetric, and compact closed structures on dagger categories (`DaggerCategory`), together with their opposite-category duality, relational realization `RelProd` (the category of sets and relations under Cartesian product), and a non-monoidal separation witness showing that arbitrary monoidal and dagger structures on the same category need not satisfy dagger-monoidal coherence.

**Main declarations**

- `CategoryTheory.DaggerCategory.IsDaggerProj`: self-adjoint idempotent endomorphisms (`isDaggerProj_def`, `isDaggerProj_iff`, `IsDaggerProj.tensorHom`).
- `CategoryTheory.DaggerMonoidalCategory`: compatibility of dagger with tensor products and unitarity of the associator and left/right unitors.
- `CategoryTheory.DaggerBraidedCategory`: unitarity of the braiding in a braided dagger monoidal category, with symmetric specialization and `braiding_hom_dagger_eq_swap`.
- `CategoryTheory.DaggerCompactClosed`: compatibility `(η_ X Xᘁ)† = (β_ X Xᘁ).hom ≫ ε_ X Xᘁ` between dagger, braiding, and duality pairings in a symmetric right-rigid dagger category.
- `CategoryTheory.DaggerMonoidalCategory.instOpposite`, `CategoryTheory.DaggerBraidedCategory.instOpposite`: opposite-category duality instances.
- `CategoryTheory.RelProd`: concrete dagger compact closed category of types and binary relations under Cartesian product (`RelProd.instDaggerCompactClosed`).
- `CategoryTheory.SingleObjIntTwisted.not_daggerMonoidal_singleObjIntTwisted`: concrete separation witness on `SingleObjIntTwisted` where `DaggerCategory` and `MonoidalCategory` coexist without `DaggerMonoidalCategory`.

**Literature-linked results**

- *theorem, exact match* — Unitarity of structural isomorphisms, compatibility of evaluation and coevaluation under dagger, and non-dagger-monoidal separation witness. (4 declarations; Selinger 2007; Heunen & Vicary 2019)

**Sources**: [Heunen & Vicary 2019](https://openalex.org/W3000788336), *Categories for Quantum Theory: An Introduction*; [Selinger 2007](https://doi.org/10.1016/j.entcs.2006.12.018), *Dagger compact closed categories and completely positive maps (extended abstract)*; [Abramsky & Coecke 2004](https://doi.org/10.48550/arxiv.quant-ph/0402130), *A categorical semantics of quantum protocols*


### Strict Dagger Isomorphisms, Opposite Twists, and Image Subcategories

`PaperLib.CategoryTheory.Dagger.StrictIso` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Dagger/StrictIso.lean) · 49 public theorems · 25 definitions · 660 lines

This module develops foundational infrastructure extending `CategoryTheory.DaggerCategory` and `CategoryTheory.Functor.IsDagger`:

1. Elementary `DaggerCategory` calculus bridges (`dagger_eqToHom`, strict self-duality functor identities `daggerFunctor_comp_daggerOppositeFunctor` and `daggerOppositeFunctor_comp_daggerFunctor`, and the involutive-monoid instance `DaggerCategory.ofStarMonoid` on `SingleObj M`).
2. `Functor.IsDagger` closure under unopposite and strict categorical inverses, together with the dagger-twisted opposite-base functors `Functor.daggerToOp` and `Functor.daggerFromOp`.
3. Universe-flexible strict category isomorphisms (`CategoryTheory.StrictCatIso`) and strict dagger isomorphisms (`CategoryTheory.StrictDaggerIso`), including construction from full, faithful, object-bijective functors.
4. Wide image subcategories (`CategoryTheory.Functor.ImageCategory`) of object-bijective functors (`CategoryTheory.Functor.BijectiveObj`), with canonical factorization and strict isomorphism when the functor is faithful.

**Main declarations**

- `CategoryTheory.DaggerCategory.dagger_eqToHom`, `CategoryTheory.DaggerCategory.daggerFunctor_comp_daggerOppositeFunctor`, `CategoryTheory.DaggerCategory.daggerOppositeFunctor_comp_daggerFunctor`, `CategoryTheory.DaggerCategory.ofStarMonoid`.
- `CategoryTheory.Functor.IsDagger.unop`, `CategoryTheory.Functor.IsDagger.of_inverse`, `CategoryTheory.Functor.daggerToOp`, `CategoryTheory.Functor.daggerFromOp`, `CategoryTheory.Functor.comp_daggerToOp_leftOp`, `CategoryTheory.Functor.comp_daggerFromOp_rightOp`.
- `CategoryTheory.StrictCatIso`, `CategoryTheory.StrictCatIso.ofBijective`, `CategoryTheory.StrictDaggerIso`, `CategoryTheory.StrictDaggerIso.ofBijective`.
- `CategoryTheory.Functor.BijectiveObj`, `CategoryTheory.Functor.imageMorphism`, `CategoryTheory.Functor.ImageCategory`, `CategoryTheory.Functor.imageFactor`, `CategoryTheory.Functor.imageIncl`, `CategoryTheory.Functor.imageStrictIso`.

**Literature-linked results**

- *theorem, close match* — Strict self-duality identities, closure of dagger functors under strict inverses, and image factorization. (4 declarations; Heunen & Vicary 2019)

**Sources**: [Heunen & Vicary 2019](https://openalex.org/W3000788336), *Categories for Quantum Theory: An Introduction*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*


### Unitary Categories, Unitary Functors, and Pre-Unitary Coreflection Adjunction

`PaperLib.CategoryTheory.Dagger.Unitary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Dagger/Unitary.lean) · 39 public theorems · 30 definitions · 1,406 lines

This module formalizes unitary structures on achiral involutive categories, unitary involutive functors, the strict 2-category `CategoryTheory.UnitaryCat`, the category of pre-unitary objects `CategoryTheory.PreUnitaryObj`, the strict 2-adjunction between the forgetful strict 2-functor `UnitaryCat ⥤ InvolutiveCat` and the pre-unitary right 2-adjoint `InvolutiveCat ⥤ UnitaryCat`, and the exact necessary-and-sufficient criterion characterizing when the unit of this 2-adjunction is an internal equivalence in `UnitaryCat`.

**Main declarations**

- `CategoryTheory.UnitaryCategory`, `CategoryTheory.unitaryIso`, `CategoryTheory.DaggerCategory.instUnitaryCategory`, `CategoryTheory.UnitaryCategory.instOpposite`: unitary categories, structural identities, and canonical dagger/opposite instances.
- `CategoryTheory.InvolutiveFunctor.IsUnitary`, `CategoryTheory.UnitaryFunctor`, `CategoryTheory.AchiralTrans.unitary_conj`, `CategoryTheory.UnitaryCat`, `CategoryTheory.UnitaryCat.forgetToInvolutiveCat`, `CategoryTheory.DaggerTwoCat.toUnitaryCat`, `CategoryTheory.DaggerTwoCat.homCatEquivUnitary`: unitary functors and the strict 2-category `UnitaryCat`.
- `CategoryTheory.PreUnitaryObj`, `CategoryTheory.UnitaryCat.coreflector`, `CategoryTheory.UnitaryCat.adjunctionHomCatEquiv`, `CategoryTheory.UnitaryCat.adjunction1Cat`, `CategoryTheory.UnitaryCat.forgetUnitEquivalence`, `CategoryTheory.UnitaryCat.nonempty_unitEquivalence_iff`, `CategoryTheory.UnitaryCat.unitEquivalenceOfThin`: pre-unitary objects, the strict 2-adjunction `forgetToInvolutiveCat ⊣ coreflector`, and sharp unit equivalence criteria.

**Literature-linked results**

- *theorem, close match* — Triangle identities for the pre-unitary coreflection adjunction and criterion for the unit to be an internal equivalence. (5 declarations; Yau 2020)

**Sources**: [Yau 2020](https://doi.org/10.1007/978-3-030-61203-0), *Involutive Category Theory*; [Heunen & Vicary 2019](https://openalex.org/W3000788336), *Categories for Quantum Theory: An Introduction*; [Jacobs 2012](https://doi.org/10.1007/s10701-011-9595-7), *Involutive Categories and Monoids, with a GNS-Correspondence*


### Zigzag Paths and Normal Forms in Dagger Categories

`PaperLib.CategoryTheory.Dagger.ZigzagPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Dagger/ZigzagPath.lean) · 89 public theorems · 18 definitions · 1,094 lines

This module develops free zigzag paths over an arbitrary category `B` and establishes the canonical normal-form theorem for zigzag paths modulo identity-edge cancellation.

**Main declarations**

- `CategoryTheory.ZigzagDagger.IsIdHom`, `CategoryTheory.ZigzagDagger.isIdHom_def`, `CategoryTheory.ZigzagDagger.isIdHom_iff`, `CategoryTheory.ZigzagDagger.isIdHom_iff_eq_id`.
- `CategoryTheory.ZigzagDagger.PreZigzag`, `CategoryTheory.ZigzagDagger.PreZigzag.length`, `CategoryTheory.ZigzagDagger.PreZigzag.append`, `CategoryTheory.ZigzagDagger.PreZigzag.rev`, `CategoryTheory.ZigzagDagger.PreZigzag.prependLeft`, `CategoryTheory.ZigzagDagger.PreZigzag.headIsId`, `CategoryTheory.ZigzagDagger.PreZigzag.IsNormal`, `CategoryTheory.ZigzagDagger.PreZigzag.map`, `CategoryTheory.ZigzagDagger.PreZigzag.eval`.
- `CategoryTheory.ZigzagDagger.PreZigzag.ZigzagStep`, `CategoryTheory.ZigzagDagger.PreZigzag.ZigzagRel`, `CategoryTheory.ZigzagDagger.PreZigzag.setoid`, `CategoryTheory.ZigzagDagger.PreZigzag.eval_eq_of_zigzagRel`.
- `CategoryTheory.ZigzagDagger.PreZigzag.normCons`, `CategoryTheory.ZigzagDagger.PreZigzag.norm`, `CategoryTheory.ZigzagDagger.PreZigzag.norm_isNormal`, `CategoryTheory.ZigzagDagger.PreZigzag.zigzagRel_norm`, `CategoryTheory.ZigzagDagger.PreZigzag.norm_eq_iff_zigzagRel`, `CategoryTheory.ZigzagDagger.PreZigzag.eq_of_zigzagRel_of_isNormal`, `CategoryTheory.ZigzagDagger.PreZigzag.length_le_of_zigzagRel_of_isNormal`.
- `CategoryTheory.ZigzagDagger.cancellableExample`, `CategoryTheory.ZigzagDagger.normalLenTwoExample`.

**Literature-linked results**

- *theorem, close match* — Associativity, involution of path reversal, and normal-form length separation witnesses for zigzag paths. (4 declarations; Karvonen 2019)

**Sources**: [Heunen & Vicary 2019](https://openalex.org/W3000788336), *Categories for Quantum Theory: An Introduction*; [Heunen & Karvonen 2016](https://doi.org/10.70930/tac/kvbpoc6x), *Monads on dagger categories*; [Karvonen 2019](https://doi.org/10.48550/arxiv.1904.10805), *The Way of the Dagger*


