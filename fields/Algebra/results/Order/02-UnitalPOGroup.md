# Order — UnitalPOGroup

Area `PaperLib.Algebra.Order` of DeepMind's PaperLib: 81 modules, 4,758 public theorems, 1,141 definitions. This file is part 2 of 2 (5 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `UnitalPOGroup/Colimits` | 23 | Coequalizers, Coproducts, and Cocompleteness of Unital Partially Ordered Abelian Groups |
| `UnitalPOGroup/Defs` | 94 | Pointed and Unital Partially Ordered Abelian Groups and Internal Homs |
| `UnitalPOGroup/Mundici` | 66 | Mundici Interval Functor, Universal Group of an Effect Algebra, and Internal Adjunction |
| `UnitalPOGroup/RieszEquivalence` | 10 | Ravindran's Riesz Equivalence Between Effect Algebras and Unital PO-Groups |
| `UnitalPOGroup/TensorProduct` | 68 | Unital Positive Bihomomorphisms and Tensor Products of Unital PO-Groups |

### Coequalizers, Coproducts, and Cocompleteness of Unital Partially Ordered Abelian Groups

`PaperLib.Algebra.Order.UnitalPOGroup.Colimits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Order/UnitalPOGroup/Colimits.lean) · 23 public theorems · 33 definitions · 746 lines

This module constructs explicit coequalizers (`Order.POGUnitCat.coequalizerObj`, `Order.POGUnitCat.coequalizerCofork`, `Order.POGUnitCat.isColimitCoequalizerCofork`, `Order.POGUnitCat.instHasCoequalizers`), small coproducts (`Order.POGUnitCat.coprodObj`, `Order.POGUnitCat.inl`, `Order.POGUnitCat.desc`, `Order.POGUnitCat.coprodCofan`, `Order.POGUnitCat.isColimitCoprodCofan`, `Order.POGUnitCat.instHasCoproducts`), and arbitrary small cocompleteness (`Order.POGUnitCat.instHasColimits`) in the category `Order.POGUnitCat` of unital partially ordered abelian groups.

**Main declarations**

- `Order.POGUnitCat.coequalizerObj`, `Order.POGUnitCat.coequalizerπ`, `Order.POGUnitCat.coequalizerπ_surjective`, `Order.POGUnitCat.coequalizerπ_comp`, `Order.POGUnitCat.coequalizerObj_nonneg_iff`, `Order.POGUnitCat.coequalizerLiftOrderHom`, `Order.POGUnitCat.coequalizerLift`, `Order.POGUnitCat.coequalizerLift_comp`, `Order.POGUnitCat.coequalizerLift_unique`: explicit quotient-cone construction and universal property of coequalizers of unital homomorphisms.
- `Order.POGUnitCat.coequalizerCofork`, `Order.POGUnitCat.isColimitCoequalizerCofork`, `Order.POGUnitCat.instHasCoequalizers`: categorical coequalizers in `Order.POGUnitCat.{u}`.
- `Order.POGUnitCat.coprodObj`, `Order.POGUnitCat.inl`, `Order.POGUnitCat.coprodObj_closure_eq_top`, `Order.POGUnitCat.eq_of_eq_on_unit_and_inl`, `Order.POGUnitCat.coprodObj_nonneg_iff`, `Order.POGUnitCat.descOrderHom`, `Order.POGUnitCat.desc`, `Order.POGUnitCat.desc_inl`, `Order.POGUnitCat.desc_unique`: explicit amalgamated-unit direct-sum construction and universal property of small coproducts.
- `Order.POGUnitCat.coprodCofan`, `Order.POGUnitCat.isColimitCoprodCofan`, `Order.POGUnitCat.instHasCoproducts`, `Order.POGUnitCat.instHasColimits`: categorical small coproducts and cocompleteness in `Order.POGUnitCat.{u}`, together with empty-index and equal-pair identifications and binary coproduct separation.

**Literature-linked results**

- *theorem, exact match* — Explicit quotient-cone coequalizers and small coproducts in the category POGUnitCat of unital partially ordered abelian groups. (10 declarations; Goodearl 2010; Dvurečenskij & Pulmannová 2000)
- *theorem, exact match* — Surjectivity and positive-cone characterizations of coequalizers and small coproducts establishing small cocompleteness of POGUnitCat. (9 declarations; Goodearl 2010; Dvurečenskij & Pulmannová 2000)

**Sources**: [Goodearl 2010](https://doi.org/10.1090/surv/020), *Partially Ordered Abelian Groups with Interpolation*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; Fuchs 1963, *Partially Ordered Algebraic Systems*


### Pointed and Unital Partially Ordered Abelian Groups and Internal Homs

`PaperLib.Algebra.Order.UnitalPOGroup.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Order/UnitalPOGroup/Defs.lean) · 94 public theorems · 46 definitions · 930 lines

This module develops the category-theoretic foundations of pointed partially ordered abelian groups (`Order.PointedPOGroup`, `Order.POGPointedCat`), unital partially ordered abelian groups (`Order.UnitalPOGroup`, `Order.POGUnitCat`), their adjunction via the maximal order-unit subgroup (`Order.PointedPOGroup.boundedSubgroup`, `Order.POGUnitCat.inclusionAdjunction`), and internal hom constructions (`Order.POGHom`, `Order.UnitalPOGHomInterval`), proved under standard Lean axioms.

**Main declarations**

- `Order.PointedPOGroup`, `Order.UnitalPOGroup`, `Order.uliftIntUnitalPOGroup`, `Order.intUnitalPOGroup`, `Order.ratUnitalPOGroup`, `Order.intZeroPointedPOGroup`: pointed and unital partially ordered abelian groups, universe-polymorphic unit `(ULift.{u} ℤ, up 1)`, canonical instances `(ℤ, 1)` and `(ℚ, 1)`, and the separation witness `(ℤ, 0)`.
- `Order.PointedPOGroupHom`, `Order.UnitalPOGroupHom`, `Order.POGPointedCat`, `Order.POGUnitCat`, `Order.POGUnitCat.uliftIntInitial`, `Order.POGUnitCat.intInitial`, `Order.POGUnitCat.intIsoULiftInt`: morphisms, concrete categories, initiality of `Order.uliftIntUnitalPOGroup.{u}` in arbitrary universe `u` and `Order.intUnitalPOGroup` in universe `0`, and their canonical isomorphism.
- `Order.PointedPOGroup.boundedSubgroup`, `Order.PointedPOGroup.isGreatest_boundedSubgroup`, `Order.PointedPOGroup.maxUnitSubgroup`, `Order.POGUnitCat.inclusion`, `Order.POGUnitCat.maxUnitSubgroup`, `Order.POGUnitCat.inclusionAdjunction`: maximal subgroup in which the distinguished point is an order unit, its greatest-subgroup characterization, and the adjunction between inclusion and the maximal order-unit subgroup functor.
- `Order.POGHom`, `Order.UnitalPOGroupHom.toPOGHom`, `Order.UnitalPOGHomInterval`, `Order.UnitalPOGHomInterval.isGreatest_boundedSubgroup`: the ordered group `[A, B]` of additive homomorphisms and the unital interval group `[A, B]_h` relative to `h : A → B`.

**Literature-linked results**

- *theorem, exact match* — Pointed and unital partially ordered abelian groups, their concrete categories, initiality of (ℤ, 1), and the maximal order-unit subgroup functor. (12 declarations; Goodearl 2010; Dvurečenskij & Pulmannová 2000)
- *theorem, exact match* — Directedness of unital PO-groups, uniqueness of morphisms from the initial object (ℤ, 1), and maximal order-unit subgroup and internal-hom interval characterizations. (9 declarations; Goodearl 2010; Dvurečenskij & Pulmannová 2000)

**Sources**: [Goodearl 2010](https://doi.org/10.1090/surv/020), *Partially Ordered Abelian Groups with Interpolation*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; Fuchs 1963, *Partially Ordered Algebraic Systems*


### Mundici Interval Functor, Universal Group of an Effect Algebra, and Internal Adjunction

`PaperLib.Algebra.Order.UnitalPOGroup.Mundici` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Order/UnitalPOGroup/Mundici.lean) · 66 public theorems · 46 definitions · 1,440 lines

This module constructs Mundici's interval effect algebra `Order.POInterval` and functor `Order.mundiciFunctor : Order.POGUnitCat ⥤ Order.EffectCat`, the universal partially ordered abelian group `Order.universalGroup` (`Gr(E)`) of an effect algebra `E`, left-adjoint functor `Order.universalGroupFunctor`, adjunction `Order.universalGroupAdjunction : Order.universalGroupFunctor ⊣ Order.mundiciFunctor`, finite orthosum generation `Order.universalGroup.unit_listOrthoSum`, identification of `Gr(2)` with `(ULift ℤ, up 1)` (`Order.universalGroupTwoIso`), internal generalized effect algebra hom equivalence `Order.geaHomEquivUniversalHom`, and principal interval cutting isomorphism `Order.intervalUniversalHomIso`, proved under standard Lean axioms.

**Main declarations**

- `Order.POInterval`, `Order.POInterval.instEffectAlgebra`, `Order.POInterval.listOrthoSum_iff_sum_eq`, `Order.POInterval.mapHom`, `Order.POInterval.maxUnitSubgroupIso`, `Order.mundiciPointedFunctor`, `Order.mundiciFunctor`, `Order.mundiciMaxUnitSubgroupIso`: interval effect algebras `[0, x]`, orthosums, and functors.
- `Order.universalGroup`, `Order.universalGroup.ofGr`, `Order.universalGroup.addSubgroup_closure_range_ofGr_eq_top`, `Order.universalGroup.nonneg_iff_exists_list_ofGr`, `Order.universalGroup.unitHom`, `Order.universalGroup.liftOrderHom`, `Order.universalGroup.liftPointed`, `Order.universalGroup.lift`, `Order.universalGroup.homEquivPointed`, `Order.universalGroup.homEquiv`, `Order.universalGroup.mapHom`, `Order.universalGroup.unit_listOrthoSum`, `Order.universalGroupFunctor`, `Order.universalGroupAdjunction`, `Order.universalGroupTwoIso`, `Order.universalGroupTwoInitial`: universal group `Gr(E)`, adjunction `Gr ⊣ Γ`, and `Gr(2)`.
- `Order.UnitalPOGHomGEA`, `Order.UnitalPOGHomGEA.instGeneralizedEffectAlgebra`, `Order.geaHomEquivUniversalHom`, `Order.mundiciAdjunctionBarHom`, `Order.mundiciAdjunctionBar`, `Order.intervalUniversalHomIso`: internal GEA hom `[A, B]_GEA`, `GEAHom E (Γ(B)) ≃ [Gr(E), B]_GEA`, and `[0, h̄] ≃ Γ([Gr(E), B]_h)`.

**Literature-linked results**

- *theorem, exact match* — Mundici interval effect algebra [0, u] and functor Γ, universal unital PO-group Gr(E), left-adjoint functor and adjunction Gr ⊣ Γ, and internal GEA-hom equivalence. (12 declarations; Mundici 1986; Foulis & Bennett 1994; Dvurečenskij & Pulmannová 2000)
- *theorem, exact match* — Interval effect-algebra laws, positive-cone generation by orthosums, universal property of Gr(E), unit/counit of Mundici's adjunction, and principal interval cutting isomorphism. (11 declarations; Mundici 1986; Foulis & Bennett 1994; Dvurečenskij & Pulmannová 2000)

**Sources**: [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Goodearl 2010](https://doi.org/10.1090/surv/020), *Partially Ordered Abelian Groups with Interpolation*; [Mundici 1986](https://doi.org/10.1016/0022-1236(86)90015-7), *Interpretation of AF C*-algebras in Łukasiewicz sentential calculus*; [Foulis & Bennett 1994](https://doi.org/10.1007/bf02283036), *Effect algebras and unsharp quantum logics*


### Ravindran's Riesz Equivalence Between Effect Algebras and Unital PO-Groups

`PaperLib.Algebra.Order.UnitalPOGroup.RieszEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Order/UnitalPOGroup/RieszEquivalence.lean) · 10 public theorems · 20 definitions · 1,464 lines

This module proves Ravindran's categorical equivalence between effect algebras satisfying the Riesz decomposition property (`Order.HasRieszDecomposition`) and unital partially ordered abelian groups satisfying the Riesz interpolation property (`Order.HasRieszInterpolation`), under standard Lean axioms:

- **Interval Riesz decomposition and counit isomorphism**: For any unital partially ordered abelian group `(A, u)` with `Order.HasRieszInterpolation A`, its Mundici interval effect algebra `Order.POInterval A.toPointedPOGroup` satisfies `Order.HasRieszDecomposition` (`Order.POInterval.hasRieszDecomposition_of_hasRieszInterpolation`), and the counit `ε_A : Gr(Γ(A)) ⟶ A` of Mundici's adjunction is an isomorphism in `Order.POGUnitCat` (`Order.universalGroupAdjunction_isIso_counit`).
- **Universal group interpolation and unit isomorphism**: For any effect algebra `E` with `Order.HasRieszDecomposition E`, the refinement-equivalence monoid of finite lists over `E` is cancellative and satisfies Riesz refinement; its Grothendieck unital PO-group satisfies Riesz interpolation and is isomorphic to `(Gr(E), u_E)`. Consequently, `Order.universalGroup E` satisfies `Order.HasRieszInterpolation` (`Order.HasRieszInterpolation.of_universalGroup`) and the unit `η_E : E ⟶ Γ(Gr(E))` is an isomorphism in `Order.EffectCat` (`Order.universalGroupAdjunction_isIso_unit`).
- **Categorical equivalence (`Order.rieszEquivalence`)**: Restricting Mundici's adjunction `Order.universalGroupAdjunction` to the full subcategories `Order.EffectRieszCat` and `Order.POGUnitRieszCat` yields an adjoint equivalence `Order.EffectRieszCat.{u} ≌ Order.POGUnitRieszCat.{u}`.

**Main declarations**

- `Order.POInterval.hasRieszDecomposition_of_hasRieszInterpolation`, `Order.universalGroupAdjunction_isIso_counit`
- `Order.HasRieszInterpolation.of_universalGroup`, `Order.universalGroupAdjunction_isIso_unit`
- `Order.EffectRieszCat`, `Order.POGUnitRieszCat`, `Order.universalGroupRieszFunctor`, `Order.mundiciRieszFunctor`, `Order.universalGroupUnitIsoOfRiesz`, `Order.universalGroupCounitIsoOfInterpolation`, `Order.rieszEquivalence`

**Literature-linked results**

- *theorem, exact match* — Full subcategories of Riesz-decomposition effect algebras and Riesz-interpolation unital PO-groups, restricted functors, and Ravindran's categorical equivalence. (7 declarations; Mundici 1986; Pulmannová 1999; Jenča & Pulmannová 2002; Dvurečenskij & Pulmannová 2000)
- *theorem, exact match* — Riesz decomposition of Mundici intervals, Riesz interpolation of Gr(E) via the refinement monoid, and unit/counit isomorphisms proving Ravindran's Riesz equivalence. (6 declarations; Mundici 1986; Pulmannová 1999; Jenča & Pulmannová 2002; Dvurečenskij & Pulmannová 2000)

**Sources**: [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Goodearl 2010](https://doi.org/10.1090/surv/020), *Partially Ordered Abelian Groups with Interpolation*; [Mundici 1986](https://doi.org/10.1016/0022-1236(86)90015-7), *Interpretation of AF C*-algebras in Łukasiewicz sentential calculus*; [Pulmannová 1999](https://doi.org/10.1023/a:1018809209768), *Effect Algebras with the Riesz Decomposition Property and AF C*-Algebras*; [Jenča & Pulmannová 2002](https://doi.org/10.1007/s00012-002-8199-7), *Quotients of partial abelian monoids and the Riesz decomposition property*


### Unital Positive Bihomomorphisms and Tensor Products of Unital PO-Groups

`PaperLib.Algebra.Order.UnitalPOGroup.TensorProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Order/UnitalPOGroup/TensorProduct.lean) · 68 public theorems · 30 definitions · 1,394 lines

This module constructs unital positive bihomomorphisms (`Order.UnitalPOGBihom`), proves Goodearl–Handelman pointedness of the positive tensor cone `A⁺ ⊗ B⁺` (`Order.POGTensor.cone`, `Order.POGTensor.isPointed_cone`), defines the universal tensor product `(A, u) ⊗ (B, v)` (`Order.POGTensor`, `Order.POGTensor.lift`, `Order.POGTensor.lift_unique`), and equips `Order.POGUnitCat.{u}` with its universe-polymorphic monoidal category structure (`Order.POGUnitCat.instMonoidalCategory`) with unit `Order.uliftIntUnitalPOGroup`, proved under standard Lean axioms.

**Main declarations**

- `Order.UnitalPOGBihom`, `Order.UnitalPOGBihom.toTensorAddHom`, `Order.UnitalPOGBihom.postcomp`: unital positive bihomomorphisms and induced `ℤ`-tensor homomorphisms.
- `Order.POGTensor.cone`, `Order.POGTensor.isPointed_cone`, `Order.POGTensor.isOrderUnit_unit`: Goodearl–Handelman pointedness of `A⁺ ⊗ B⁺` and the order-unit property of `u ⊗ v`.
- `Order.POGTensor`, `Order.POGTensor.tmul`, `Order.POGTensor.lift`, `Order.POGTensor.lift_unique`, `Order.POGTensor.homEquivBihom`: universal tensor product of unital PO-groups.
- `Order.POGUnitCat.instMonoidalCategoryStruct`, `Order.POGUnitCat.instMonoidalCategory`, `Order.uliftIntTensorULiftIntIso`, `Order.intTensorIntIsoInt`: universe-polymorphic monoidal category structure on `Order.POGUnitCat.{u}` and unit tensor isomorphisms.

**Literature-linked results**

- *theorem, exact match* — Unital positive bihomomorphisms, positive tensor cone A⁺ ⊗ B⁺, universal tensor product (A, u) ⊗ (B, v), and monoidal coherence isomorphisms in POGUnitCat. (9 declarations; Goodearl & Handelman 1986; Goodearl 2010; Dvurečenskij & Pulmannová 2000)
- *theorem, exact match* — Goodearl-Handelman pointedness of the positive tensor cone, order-unit property of u ⊗ v, universal lifting of unital positive bihomomorphisms, and monoidal category coherence on POGUnitCat. (8 declarations; Goodearl & Handelman 1986; Goodearl 2010; Dvurečenskij & Pulmannová 2000)

**Sources**: [Goodearl 2010](https://doi.org/10.1090/surv/020), *Partially Ordered Abelian Groups with Interpolation*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Goodearl & Handelman 1986](https://doi.org/10.4153/cjm-1986-032-0), *Tensor Products of Dimension Groups and K0 of Unit-Regular Rings*


