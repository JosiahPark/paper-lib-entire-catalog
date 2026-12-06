# Category Theory

Area `PaperLib.Topology.CategoryTheory` of DeepMind's PaperLib: 7 modules, 286 public theorems, 55 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 30 | Topological Categories, Proper and Étale Categories, and Preorder Categories |
| `CechGroupoid` | 44 | Kernel-Pair Groupoids and Čech Open-Cover Groupoids |
| `EssentialEquiv` | 47 | Local-Section Surjections and Topological Essential Equivalences |
| `InducedCategory` | 40 | Induced Pullback Topological Categories and Structure Base Change |
| `Morita` | 16 | Comma Weak Pullbacks and Morita Equivalence of Topological Groupoids |
| `Nerve` | 74 | Continuous Natural Transformations, Walking-Arrow Cylinders, and Nerve Products |
| `Opposite` | 35 | Opposite Duality for Topological Categories and Topological Groupoids |

### Topological Categories, Proper and Étale Categories, and Preorder Categories

`PaperLib.Topology.CategoryTheory.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CategoryTheory/Basic.lean) · 30 public theorems · 5 definitions · 672 lines

This module develops categories internal to topological spaces in the total-arrow model (`Quiver.Total C`), together with proper and étale quiver/category mixins, bridges to `TauCeti.IsTopologicalGroupoid`, closure under standard categorical constructions, nerve fiber-product specializations, and preorder topological categories:

- **Topological, proper, and étale categories**: `CategoryTheory.IsTopologicalCategory` records continuity of source, target, unit section, and composable-pair composition without requiring arrow invertibility; `CategoryTheory.IsProperCategory` records properness of the combined source-target anchor; and `CategoryTheory.IsEtaleCategory` records local homeomorphicity of source and target.
- **Groupoid bridges and unit embeddings**: every `TauCeti.IsTopologicalGroupoid` is a topological category, a groupoid is a topological groupoid iff it is a topological category with continuous inversion, and a topological groupoid is étale iff its source (or target) map is a local homeomorphism. In any topological category, the unit section is an embedding (closed under `T2Space (Quiver.Total C)`, open under `IsLocalHomeomorph Quiver.Total.left`), and continuity of functors between topological categories is detected on total arrows alone.
- **Closure and nerve decompositions**: `IsTopologicalCategory`, `IsProperCategory`, and `IsEtaleCategory` are closed under products, full subcategories, comma categories, categories of elements, continuous monoid actions (`ActionCategory M X`), and topological monoids (`SingleObj M`), and specialize Segal's nerve homeomorphisms in degree zero and `n + 1`.
- **Preorder topological categories and witnesses**: equipping `Quiver.Total P` for a topological preorder `P` with the subspace topology from `P × P` makes `P` a topological category (proper under `OrderClosedTopology P` or `DiscreteTopology P`, étale under `DiscreteTopology P`), supplying non-groupoid positive and negative witnesses on `ℝ`, `Fin 2`, `SingleObj ℕ × Fin 2`, and `Codiscrete ℝ` with discrete arrows.

**Main declarations**

- `CategoryTheory.IsTopologicalCategory`, `CategoryTheory.IsProperCategory`, `CategoryTheory.IsEtaleCategory`: `Prop`-valued mixins for topological, proper, and étale categories/quivers on `C` and `Quiver.Total C`.
- `CategoryTheory.isTopologicalGroupoid_iff_isTopologicalCategory_and_continuous_inverse`, `CategoryTheory.isEtaleCategory_iff_isLocalHomeomorph_source`, `CategoryTheory.IsTopologicalCategory.isEmbedding_unit`, `CategoryTheory.IsTopologicalCategory.isClosedEmbedding_unit`, `CategoryTheory.IsTopologicalCategory.isOpenEmbedding_unit`: groupoid bridges and unit-section embeddings.
- `CategoryTheory.isEtaleCategory_fullSubcategory_of_isOpen`, `CategoryTheory.isTopologicalCategory_elements`, `CategoryTheory.ComposableArrows.zeroHomeomorphOfIsTopologicalCategory`, `CategoryTheory.ComposableArrows.precompHomeomorphOfIsTopologicalCategory`: closure theorems and nerve fiber-product homeomorphisms.
- `CategoryTheory.instTopologicalSpaceTotalPreorder`, `CategoryTheory.instIsTopologicalCategoryPreorder`, `CategoryTheory.isClosedEmbedding_total_preorder`: subspace arrow topology and topological category structure on preorders, with concrete witnesses on `ℝ`, `Fin 2`, and `Codiscrete ℝ`.

**Sources**: [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Brown 2006](https://openalex.org/W649591061), *Topology and Groupoids*; [Butz & Moerdijk 1998](https://doi.org/10.1016/s0022-4049(97)00107-2), *Representing topoi by topological groupoids*


### Kernel-Pair Groupoids and Čech Open-Cover Groupoids

`PaperLib.Topology.CategoryTheory.CechGroupoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CategoryTheory/CechGroupoid.lean) · 44 public theorems · 13 definitions · 626 lines

Pulling back the unit groupoid `Discrete B` along a map `p : Y → B` produces the kernel-pair groupoid `CategoryTheory.KernelPairGroupoid p`, and specializing `p` to the disjoint-union projection `(Σ i, U i) → B` of an open family `U : ι → Opens B` yields the Čech cover groupoid `CategoryTheory.CechCoverGroupoid U`. Building directly on `PaperLib.Topology.CategoryTheory.InducedCategory`, this module establishes:

1. **Kernel-pair groupoids**: algebraic thinness and trivial isotropy (`instUniqueAut`, `homOfEq`, `isoOfEq`), arrow fiber-product homeomorphism `KernelPairGroupoid.arrowHomeomorph : Quiver.Total (KernelPairGroupoid p) ≃ₜ p.Pullback p`, topological groupoid, topological category, Hausdorff proper category, and local-homeomorphism étale category inheritance, plus the coarse-space homeomorphism `KernelPairGroupoid.isomorphismClassesHomeomorph` for quotient maps.
2. **Čech cover groupoids**: automatic `TauCeti.IsTopologicalGroupoid`, `IsEtaleCategory`, and (for Hausdorff `B`) `IsProperCategory` instances, pairwise-intersection arrow homeomorphism `CechCoverGroupoid.arrowHomeomorph : Quiver.Total (CechCoverGroupoid U) ≃ₜ Σ p : ι × ι, ↥(U p.1 ⊓ U p.2)`, open-quotient cover projection, coarse-space homeomorphism `CechCoverGroupoid.isomorphismClassesHomeomorph`, and a concrete two-ray open cover of `ℝ`.

**Main declarations**

- `CategoryTheory.KernelPairGroupoid`, `CategoryTheory.kernelPairGroupoid_def`, `CategoryTheory.KernelPairGroupoid.arrowHomeomorph`, `CategoryTheory.KernelPairGroupoid.isTopologicalGroupoid`, `CategoryTheory.KernelPairGroupoid.isTopologicalCategory`, `CategoryTheory.KernelPairGroupoid.isProperCategory`, `CategoryTheory.KernelPairGroupoid.isEtaleCategory`, `CategoryTheory.KernelPairGroupoid.isomorphismClassesHomeomorph`.
- `CategoryTheory.CechCoverGroupoid`, `CategoryTheory.cechCoverGroupoid_def`, `CategoryTheory.CechCoverGroupoid.instIsTopologicalGroupoid`, `CategoryTheory.CechCoverGroupoid.instIsEtaleCategory`, `CategoryTheory.CechCoverGroupoid.instIsProperCategory`, `CategoryTheory.CechCoverGroupoid.arrowHomeomorph`, `CategoryTheory.CechCoverGroupoid.isomorphismClassesHomeomorph`.

**Sources**: [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Butz & Moerdijk 1998](https://doi.org/10.1016/s0022-4049(97)00107-2), *Representing topoi by topological groupoids*


### Local-Section Surjections and Topological Essential Equivalences

`PaperLib.Topology.CategoryTheory.EssentialEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CategoryTheory/EssentialEquiv.lean) · 47 public theorems · 10 definitions · 929 lines

Develops the calculus of continuous local-section surjections and topological essential equivalences between topological categories and topological groupoids:

1. **Continuous local-section surjections**: `Topology.HasContinuousLocalSections` characterizes continuous maps admitting continuous local sections around every codomain point (and its `ContinuousOn` ambient-map formulation), shows every such map is a surjective quotient map, and proves closure under identities, homeomorphisms, composition, topological fiber-product base change, and open-cover disjoint-union projections.
2. **Topological full faithfulness and essential surjectivity**: `CategoryTheory.Functor.arrowPullbackMap`, `CategoryTheory.Functor.IsTopologicallyFullyFaithful`, `CategoryTheory.Functor.IsTopologicallyEssentiallySurjective`, and `CategoryTheory.Functor.IsTopologicalEssentialEquiv`, closed under identities and composition.
3. **Sufficient criteria, coarse-space homeomorphism, and sharpness**: continuous quasi-inverse equivalences and pullback refinements `inducedFunctor f` along local-section maps (in particular Čech open covers `CechCoverGroupoid U ⥤ Discrete B`) are topological essential equivalences; every topological essential equivalence between groupoids is an abstract equivalence inducing automorphism isomorphisms and a canonical homeomorphism of coarse spaces `Quotient (isIsomorphicSetoid C) ≃ₜ Quotient (isIsomorphicSetoid D)`; and the discrete-to-Euclidean unit-groupoid map `Discrete (WithTopology ℝ ⊥) ⥤ Discrete ℝ` witnesses sharpness.

**Main declarations**

- `Topology.HasContinuousLocalSections`, `Topology.hasContinuousLocalSections_iff`, `Topology.hasContinuousLocalSections_iff_continuousOn`, `Topology.HasContinuousLocalSections.isQuotientMap`, `Topology.HasContinuousLocalSections.comp`, `Function.Pullback.hasContinuousLocalSections_snd`, `Function.Pullback.hasContinuousLocalSections_fst`, `CategoryTheory.CechCoverGroupoid.hasContinuousLocalSections_coverProj`.
- `CategoryTheory.Functor.arrowPullbackMap`, `CategoryTheory.Functor.IsTopologicallyFullyFaithful`, `CategoryTheory.Functor.IsTopologicallyEssentiallySurjective`, `CategoryTheory.Functor.IsTopologicalEssentialEquiv`, `CategoryTheory.Functor.isTopologicalEssentialEquiv_id`, `CategoryTheory.Functor.IsTopologicalEssentialEquiv.comp`.
- `CategoryTheory.Functor.isTopologicalEssentialEquiv_of_quasiInverse`, `CategoryTheory.InducedCategory.isTopologicalEssentialEquiv_inducedFunctor`, `CategoryTheory.CechCoverGroupoid.isTopologicalEssentialEquiv_inducedFunctor`, `CategoryTheory.Functor.IsTopologicalEssentialEquiv.isEquivalence`, `CategoryTheory.Functor.IsTopologicallyFullyFaithful.autMulEquiv`, `CategoryTheory.Functor.IsTopologicalEssentialEquiv.isomorphismClassesHomeomorph`, `CategoryTheory.Functor.isTopologicalEssentialEquiv_id_discrete_real`, `CategoryTheory.Functor.discreteRealBotFunctor_sharpness`.

**Sources**: [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Kumjian, Muhly, Renault & Williams 1998](https://doi.org/10.1353/ajm.1998.0040), *The Brauer group of a locally compact groupoid*; [Butz & Moerdijk 1998](https://doi.org/10.1016/s0022-4049(97)00107-2), *Representing topoi by topological groupoids*


### Induced Pullback Topological Categories and Structure Base Change

`PaperLib.Topology.CategoryTheory.InducedCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CategoryTheory/InducedCategory.lean) · 40 public theorems · 5 definitions · 679 lines

Given a category `D` whose total arrow type `Quiver.Total D` carries a topology and a map `f : X → D` from a topological space `X`, pulling back hom types along `f` produces Mathlib's induced category `InducedCategory D f`. This module equips `InducedCategory D f` with its canonical object and fiber-product total-arrow topologies and develops the base-change theory for structure maps, topological/proper/étale category inheritance, and unit-groupoid specializations (with kernel-pair and Čech cover groupoids developed in `PaperLib.Topology.CategoryTheory.CechGroupoid`):

1. **Object and fiber-product arrow topologies**: `InducedCategory D f` inherits the topology of `X` on objects (`CategoryTheory.InducedCategory.objectHomeomorph`) and the subspace topology of `(X × X) ×_{D × D} Quiver.Total D` on total arrows (`CategoryTheory.InducedCategory.totalHomeomorph`), giving unconditional continuity of source, target, and `(inducedFunctor f).toPrefunctor.mapTotal`, `T2Space` and `SecondCountableTopology` inheritance, and universal lifting (`CategoryTheory.InducedCategory.liftFunctor`, `CategoryTheory.InducedCategory.isTopologicallyContinuous_iff`, `CategoryTheory.InducedCategory.isTopologicallyContinuous_liftFunctor`).
2. **Structure inheritance, separation-free proper base change, and étale base change**: without assuming continuity of `f`, composition and groupoid inversion on `InducedCategory D f` are continuous whenever they are on `D` (`CategoryTheory.InducedCategory.continuous_comp`, `CategoryTheory.InducedCategory.continuous_inverse`). For continuous `f`, unit sections are continuous (`CategoryTheory.InducedCategory.continuous_unit`), topological categories and topological groupoids pull back (`CategoryTheory.InducedCategory.isTopologicalCategory_of_continuous`, `CategoryTheory.InducedCategory.isTopologicalGroupoid_of_continuous`), properness of `(left, right)` pulls back without separation axioms (`CategoryTheory.InducedCategory.isProperMap_source_target`, `CategoryTheory.InducedCategory.isProperCategory_of_continuous`), and local homeomorphicity of source or target pulls back along local homeomorphisms via a two-stage fiber-product factorization (`CategoryTheory.InducedCategory.isLocalHomeomorph_source`, `CategoryTheory.InducedCategory.isLocalHomeomorph_target`, `CategoryTheory.InducedCategory.isEtaleCategory_of_isLocalHomeomorph`).
3. **Unit-groupoid structure and sharpness counterexample**: establishes étale, Hausdorff-proper, and coarse-space homeomorphism properties for `TauCeti.UnitGroupoid` (`Discrete B`), together with a `[Nontrivial]` sharpness counterexample showing that discontinuous base maps break unit continuity on `InducedCategory`.

**Main declarations**

- `CategoryTheory.InducedCategory.instTopologicalSpace`, `CategoryTheory.InducedCategory.objectHomeomorph`, `CategoryTheory.InducedCategory.instTopologicalSpaceTotal`, `CategoryTheory.InducedCategory.totalEquiv`, `CategoryTheory.InducedCategory.totalHomeomorph`, `CategoryTheory.InducedCategory.isEmbedding_total`, `CategoryTheory.InducedCategory.continuous_total_iff`, `CategoryTheory.InducedCategory.liftFunctor`, `CategoryTheory.InducedCategory.isTopologicallyContinuous_iff`, `CategoryTheory.InducedCategory.isTopologicallyContinuous_liftFunctor`.
- `CategoryTheory.InducedCategory.continuous_comp`, `CategoryTheory.InducedCategory.continuous_inverse`, `CategoryTheory.InducedCategory.continuous_unit`, `CategoryTheory.InducedCategory.isTopologicalCategory_of_continuous`, `CategoryTheory.InducedCategory.instIsTopologicalCategoryContinuousMap`, `CategoryTheory.InducedCategory.isTopologicalGroupoid_of_continuous`, `CategoryTheory.InducedCategory.instIsTopologicalGroupoidContinuousMap`, `CategoryTheory.InducedCategory.isProperMap_source_target`, `CategoryTheory.InducedCategory.isProperCategory_of_continuous`, `CategoryTheory.InducedCategory.isLocalHomeomorph_source`, `CategoryTheory.InducedCategory.isLocalHomeomorph_target`, `CategoryTheory.InducedCategory.isEtaleCategory_of_isLocalHomeomorph`.
- `TauCeti.UnitGroupoid.instIsEtaleCategory`, `TauCeti.UnitGroupoid.instIsProperCategory`, `TauCeti.UnitGroupoid.isomorphismClassesHomeomorph`, `CategoryTheory.InducedCategory.not_isTopologicalGroupoid_discreteReal`.

**Sources**: [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Brown 2006](https://openalex.org/W649591061), *Topology and Groupoids*; [Brown, Danesh-Naruie & Hardy 1976](https://doi.org/10.1002/mana.3210740110), *Topological groupoids: II. Covering morphisms and G-spaces*


### Comma Weak Pullbacks and Morita Equivalence of Topological Groupoids

`PaperLib.Topology.CategoryTheory.Morita` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CategoryTheory/Morita.lean) · 16 public theorems · 1 definitions · 499 lines

Establishes base change of topological full faithfulness, topological essential surjectivity, and topological essential equivalences along comma weak fiber products `Comma L R`, and develops Morita equivalence `CategoryTheory.IsMoritaEquivalent` for topological groupoids:

1. **Comma weak-pullback base change**: for topologically continuous functors `L : A ⥤ T` and `R : B ⥤ T` between topological groupoids, `Comma.fst L R` and `Comma.snd L R` are topologically continuous and satisfy full two-sided base change for `IsTopologicallyFullyFaithful`, `IsTopologicallyEssentiallySurjective`, and `IsTopologicalEssentialEquiv`.
2. **Morita equivalence relation**: `CategoryTheory.IsMoritaEquivalent` is reflexive, symmetric, and transitive (by pasting roofs via `Comma G₁ F₂` in the same universe).
3. **Coarse-space invariance and witnesses**: Morita equivalent topological groupoids have homeomorphic coarse spaces, showing `Discrete (WithTopology ℝ ⊥)` and `Discrete ℝ` are not Morita equivalent despite isomorphic underlying abstract groupoids, whereas `CechCoverGroupoid U` is Morita equivalent to `Discrete B` for every open cover `U`.

**Main declarations**

- `CategoryTheory.Comma.isTopologicallyContinuous_fst`, `CategoryTheory.Comma.isTopologicallyContinuous_snd`, `CategoryTheory.Comma.isTopologicallyFullyFaithful_fst`, `CategoryTheory.Comma.isTopologicallyFullyFaithful_snd`, `CategoryTheory.Comma.isTopologicallyEssentiallySurjective_fst`, `CategoryTheory.Comma.isTopologicallyEssentiallySurjective_snd`, `CategoryTheory.Comma.isTopologicalEssentialEquiv_fst`, `CategoryTheory.Comma.isTopologicalEssentialEquiv_snd`.
- `CategoryTheory.IsMoritaEquivalent`, `CategoryTheory.isMoritaEquivalent_iff`, `CategoryTheory.IsMoritaEquivalent.refl`, `CategoryTheory.IsMoritaEquivalent.symm`, `CategoryTheory.IsMoritaEquivalent.trans`, `CategoryTheory.IsMoritaEquivalent.of_isTopologicalEssentialEquiv`, `CategoryTheory.IsMoritaEquivalent.nonempty_isomorphismClassesHomeomorph`, `CategoryTheory.not_isMoritaEquivalent_discrete_real_bot`, `CategoryTheory.CechCoverGroupoid.isMoritaEquivalent_discrete`.

**Sources**: [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Kumjian, Muhly, Renault & Williams 1998](https://doi.org/10.1353/ajm.1998.0040), *The Brauer group of a locally compact groupoid*; [Butz & Moerdijk 1998](https://doi.org/10.1016/s0022-4049(97)00107-2), *Representing topoi by topological groupoids*


### Continuous Natural Transformations, Walking-Arrow Cylinders, and Nerve Products

`PaperLib.Topology.CategoryTheory.Nerve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CategoryTheory/Nerve.lean) · 74 public theorems · 16 definitions · 970 lines

Develops continuous natural transformations (`CategoryTheory.NatTrans.IsTopologicallyContinuous`), the walking-arrow cylinder equivalence (`CategoryTheory.NatTrans.cylinderFunctor` on `C × Fin 2`), levelwise product and opposite nerve homeomorphisms (`CategoryTheory.ComposableArrows.prodHomeomorph`, `CategoryTheory.ComposableArrows.opHomeomorph`, `TauCeti.topologicalNerveProdIso`), and pair-groupoid nerve coordinates and contraction homotopy equivalences (`TauCeti.PairGroupoid.nerveHomeomorph`, `TauCeti.PairGroupoid.fatClassifyingSpaceHomotopyEquivOfContraction`).

**Main declarations**

- `CategoryTheory.NatTrans.totalApp`, `CategoryTheory.NatTrans.IsTopologicallyContinuous`, `CategoryTheory.NatTrans.isTopologicallyContinuous_id`, `vcomp`, `whiskerLeft`, `whiskerRight`, `hcomp`, `isTopologicallyContinuous_inv_iff`.
- `CategoryTheory.NatTrans.cylinderFunctor`, `CategoryTheory.NatTrans.isTopologicallyContinuous_cylinderFunctor_iff_all`, `CategoryTheory.NatTrans.isTopologicallyContinuous_cylinderFunctor_iff`, `CategoryTheory.NatTrans.isTopologicallyContinuous_cylinderFunctor_iff_of_isTopologicalCategory`.
- `CategoryTheory.ComposableArrows.prodHomeomorph`, `CategoryTheory.ComposableArrows.opHomeomorph`, `TauCeti.isLimitTopologicalNerveBinaryFan`, `TauCeti.topologicalNerveProdIso`.
- `TauCeti.PairGroupoid.nerveHomeomorph`, `TauCeti.PairGroupoid.fatClassifyingSpaceHomotopy`, `TauCeti.PairGroupoid.fatClassifyingSpaceHomotopyEquivOfContraction`, `TauCeti.PairGroupoid.fatClassifyingSpaceHomotopyEquivModule`, `TauCeti.PairGroupoid.fatClassifyingSpaceHomotopyEquivReal`.

**Sources**: [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Brown 2006](https://openalex.org/W649591061), *Topology and Groupoids*; [Segal 1968](https://doi.org/10.1007/bf02684591), *Classifying spaces and spectral sequences*


### Opposite Duality for Topological Categories and Topological Groupoids

`PaperLib.Topology.CategoryTheory.Opposite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CategoryTheory/Opposite.lean) · 35 public theorems · 5 definitions · 568 lines

Given a quiver (or small category) `C` equipped with topologies on its objects `C` and its total arrows `Quiver.Total C`, this module endows the opposite category `Cᵒᵖ` with its canonical object topology (transported along `Opposite.op : C ≃ Cᵒᵖ`) and arrow-reversal total-arrow topology (induced along the arrow-reversal bijection `τ_C : Quiver.Total Cᵒᵖ ≃ Quiver.Total C`, `(op x, op y, g.op) ↦ (y, x, g)`), and establishes full opposite duality:

1. **Object, arrow, and composable-pair homeomorphisms**: `Opposite.objectHomeomorph : Cᵒᵖ ≃ₜ C`, `Opposite.totalHomeomorph : Quiver.Total Cᵒᵖ ≃ₜ Quiver.Total C` interchanging source and target while preserving units, and `Opposite.composablePairsHomeomorph` reversing composable pairs `(a, b) ↦ (τ_C b, τ_C a)` compatibly with composition.
2. **Structure-class duality**: exact `iff` equivalences showing `Cᵒᵖ` is a topological category, proper category, étale category, or topological groupoid if and only if `C` is, together with canonical instances and the fact that Mathlib's `Groupoid.invEquivalence C : C ≌ Cᵒᵖ` is topologically continuous in both directions and induces homeomorphisms on objects and total arrows.
3. **Functor and coarse-space duality**: `F.op.IsTopologicallyContinuous ↔ F.IsTopologicallyContinuous` and a canonical homeomorphism `Opposite.isomorphismClassesHomeomorph` identifying `Quotient (isIsomorphicSetoid Cᵒᵖ) ≃ₜ Quotient (isIsomorphicSetoid C)`, accompanied by `[Nontrivial]` witnesses on `ℝᵒᵖ` and discrete-arrow `Codiscrete ℝ`.

**Main declarations**

- `Opposite.instTopologicalSpace`, `Opposite.objectHomeomorph`, `Opposite.totalEquiv`, `Opposite.instTopologicalSpaceTotal`, `Opposite.totalHomeomorph`, `Opposite.composablePairsHomeomorph`: opposite object, total-arrow, and composable-pair topologies and homeomorphisms.
- `CategoryTheory.instIsGroupoidOp`, `CategoryTheory.isTopologicalCategory_op_iff`, `CategoryTheory.isProperCategory_op_iff`, `CategoryTheory.isEtaleCategory_op_iff`, `CategoryTheory.isTopologicalGroupoid_op_iff`: exact opposite-duality equivalences and instances.
- `CategoryTheory.Groupoid.isTopologicallyContinuous_invEquivalence_functor`, `CategoryTheory.Groupoid.isTopologicallyContinuous_invEquivalence_inverse`, `CategoryTheory.Groupoid.isHomeomorph_mapTotal_invEquivalence_functor`: topological continuity and arrow-homeomorphism properties of the groupoid inversion equivalence `C ≌ Cᵒᵖ`.
- `CategoryTheory.Functor.isTopologicallyContinuous_op_iff`, `Opposite.isomorphismClassesHomeomorph`: opposite functor continuity and coarse-space homeomorphism.
- `CategoryTheory.isTopologicalCategory_real_op`, `CategoryTheory.not_isGroupoid_real_op`, `CategoryTheory.not_isEtaleCategory_real_op`, `CategoryTheory.not_isTopologicalCategory_codiscrete_real_bot_op`: `[Nontrivial]` witnesses.

**Sources**: [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Brown 2006](https://openalex.org/W649591061), *Topology and Groupoids*


