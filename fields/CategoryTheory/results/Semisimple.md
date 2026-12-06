# Semisimple

Area `PaperLib.CategoryTheory.Semisimple` of DeepMind's PaperLib: 8 modules, 228 public theorems, 39 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Functor` | 37 | Additive Functors, Simple-Object Detection, and the Semisimple Whitehead Criterion |
| `Homological` | 36 | Homological Splitting, Krull–Schmidt Radical Vanishing, and Abelian $K_0$ of Semisimple Categories |
| `Isotypic` | 76 | Central Subset Idempotents, Functorial Isotypic Decomposition, and Categorical Centers |
| `MultiplicityFree` | 24 | Bilinear Hom-Dimension Formula and Multiplicity-Free Objects in Semisimple Categories |
| `Permanence/Graded` | 11 | Graded Object Semisimplicity and Infinite-Support Separation |
| `Permanence/Opposite` | 8 | Opposite Category Permanence of Finite Semisimplicity |
| `Permanence/Prod` | 23 | Product Abelian Structure and Product Permanence of Finite Semisimplicity |
| `Permanence/Serre` | 13 | Serre Subcategory Permanence and Classification in Finite Semisimple Categories |

### Additive Functors, Simple-Object Detection, and the Semisimple Whitehead Criterion

`PaperLib.CategoryTheory.Semisimple.Functor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Semisimple/Functor.lean) · 37 public theorems · 4 definitions · 846 lines

Because every short exact sequence in a finite semisimple abelian category splits and every object decomposes into Hom-orthogonal simple summands, additive functors out of a finite semisimple category enjoy strong automatic exactness and simple-object detection properties.

**Main declarations**

- `CategoryTheory.Functor.hom_ext_to_simple`, `CategoryTheory.Functor.hom_eq_iff_forall_simple_to`, `CategoryTheory.Functor.hom_eq_iff_forall_simple_from`: dual simple-object extensionality for morphisms into and out of `F.obj X`.
- `TauCeti.natTrans_ext_to_simple`, `TauCeti.natTrans_eq_iff_forall_simple_to`, `TauCeti.natTrans_eq_iff_forall_simple_from`: simple-object extensionality for natural transformations into and out of an additive functor.
- `CategoryTheory.ShortComplex.ShortExact.map_of_isFiniteSemisimpleCategory`, `TauCeti.isConflationExact_abelian_of_isFiniteSemisimpleCategory`, `TauCeti.preservesFiniteLimits_of_isFiniteSemisimpleCategory`, `TauCeti.preservesFiniteColimits_of_isFiniteSemisimpleCategory`, `TauCeti.preservesMonomorphisms_of_isFiniteSemisimpleCategory`, `TauCeti.preservesEpimorphisms_of_isFiniteSemisimpleCategory`: automatic exactness of additive functors out of a finite semisimple abelian category.
- `TauCeti.faithful_iff_forall_simple_not_isZero`, `TauCeti.faithful_iff_forall_simpleClasses_not_isZero`, `TauCeti.faithful_tfae`, `TauCeti.reflectsIsomorphisms_of_faithful`, `TauCeti.isIso_natTrans_iff_forall_simple`, `TauCeti.isIso_natTrans_iff_forall_simpleClasses`, `TauCeti.isIso_natTrans_tfae`: simple-object detection of faithfulness, conservativity, and natural isomorphisms.
- `TauCeti.full_and_faithful_iff_simpleClasses`, `TauCeti.full_and_faithful_iff_simpleClasses_subsingleton`, `TauCeti.nonempty_fullyFaithful_iff_simpleClasses`, `TauCeti.isEquivalence_iff_simple`, `TauCeti.isEquivalence_iff_simple_of_isAlgClosed`: full faithfulness criteria and the semisimple Whitehead equivalence theorem.
- `FGModuleCat.baseChange`, `FGModuleCat.baseChangeSelfIso`, `FGModuleCat.instSimpleSelf`, `FGModuleCat.nonempty_iso_self_of_simple`, `TauCeti.instUniqueSimpleClassesFGModuleCat`, `TauCeti.scalarExtendRealToComplex`, `TauCeti.scalarExtendRealToComplexSimpleClassesEquiv`, `TauCeti.scalarExtendRealToComplex_simple`, `TauCeti.scalarExtendRealToComplex_essSurj_simple`, `TauCeti.scalarExtendRealToComplex_nonempty_iso_of_simple`, `TauCeti.scalarExtendRealToComplex_simple_conditions`, `TauCeti.not_surjective_scalarExtendRealToComplex_end`, `TauCeti.not_full_scalarExtendRealToComplex`, `TauCeti.not_isEquivalence_scalarExtendRealToComplex`, `TauCeti.isEquivalence_baseChange_complex_self`: base change on `FGModuleCat` and the nonsplit sharpness witness `ℂ ⊗[ℝ] - : FGModuleCat.{0} ℝ ⥤ FGModuleCat.{0} ℂ`.

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Krause 2015](https://doi.org/10.1016/j.exmath.2015.10.001), *Krull–Schmidt categories and projective covers*


### Homological Splitting, Krull–Schmidt Radical Vanishing, and Abelian $K_0$ of Semisimple Categories

`PaperLib.CategoryTheory.Semisimple.Homological` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Semisimple/Homological.lean) · 36 public theorems · 4 definitions · 664 lines

This module establishes the homological, ring-ideal, Krull–Schmidt, and Grothendieck-group profile of finite semisimple abelian categories (`TauCeti.IsFiniteSemisimpleCategory`):

1. **Split epimorphisms, projectivity, and split Quillen exact structure**: in a finite semisimple abelian category `C`, every epimorphism splits, every object is projective (alongside the injectivity instance from `TauCeti.CategoryTheory.Semisimple.Basic`), `C` has enough injectives and enough projectives, every short exact sequence splits, the canonical abelian Quillen exact structure `TauCeti.ExactStructure.abelian C` coincides with `TauCeti.ExactStructure.split C`, and both extension-trivial morphism ideals `projectivelyTrivialIdeal` and `injectivelyTrivialIdeal` equal `⊤`.
2. **Krull–Schmidt structure and categorical Jacobson radical criterion**: every finite semisimple abelian category is Krull–Schmidt (`TauCeti.IsKrullSchmidt`), simplicity, indecomposability, and having a local endomorphism ring are equivalent on all objects, and the categorical Jacobson radical (`TauCeti.jacobsonRadical`, `TauCeti.jacobsonRadicalIdeal`) vanishes identically; conversely, an arbitrary abelian category is finite semisimple if and only if it is Krull–Schmidt and its categorical Jacobson radical vanishes. Concrete `[Nontrivial]` positive and negative abelian category witnesses (`FGModuleCat.{0} ℚ`, `FGModuleCat.{0} (ZMod 4)`, and `ModuleCat.{0} ℤ`) separate all hypotheses.
3. **Comparison of split and abelian Grothendieck groups**: for an essentially small finite semisimple abelian category `C`, the comparison `TauCeti.AbelianK0.fromSplit C` upgrades to an additive equivalence `TauCeti.AbelianK0.fromSplitEquiv C` and a `ℤ`-linear equivalence `TauCeti.AbelianK0.fromSplitLinearEquiv C`, pushing forward `TauCeti.SplitK0.simpleBasis C` to a canonical `ℤ`-basis `TauCeti.AbelianK0.simpleBasis C` indexed by `TauCeti.SimpleClasses C` whose coordinates record `TauCeti.simpleMultiplicities` and whose classes classify objects up to isomorphism.

**Main declarations**

- `TauCeti.IsFiniteSemisimpleCategory.isSplitEpi_of_epi`, `TauCeti.IsFiniteSemisimpleCategory.splitEpiCategory`, `TauCeti.IsFiniteSemisimpleCategory.projective`, `TauCeti.IsFiniteSemisimpleCategory.enoughInjectives`, `TauCeti.IsFiniteSemisimpleCategory.enoughProjectives`: split epimorphisms, projectivity, and enough injectives/projectives in finite semisimple abelian categories.
- `TauCeti.IsFiniteSemisimpleCategory.nonempty_splitting_of_shortExact`, `TauCeti.ExactStructure.abelian_eq_split`, `TauCeti.ExactStructure.abelian_projectivelyTrivialIdeal`, `TauCeti.ExactStructure.abelian_injectivelyTrivialIdeal`: splitting of short exact sequences, coincidence of abelian and split Quillen exact structures, and triviality of `Ext¹`-trivial ideals.
- `TauCeti.IsFiniteSemisimpleCategory.isKrullSchmidt`, `TauCeti.simple_indecomposable_isLocalRing_end_tfae`, `TauCeti.simple_iff_indecomposable`, `TauCeti.simple_iff_isLocalRing_end`: Krull–Schmidt instance and equivalence of simple, indecomposable, and local-endomorphism objects.
- `TauCeti.mem_jacobsonRadical_iff_eq_zero`, `TauCeti.jacobsonRadical_eq_bot`, `TauCeti.jacobsonRadicalIdeal_eq_bot`, `TauCeti.isFiniteSemisimpleCategory_iff_isKrullSchmidt_and_jacobsonRadical_eq_bot`, `TauCeti.isFiniteSemisimpleCategory_iff_isKrullSchmidt_and_jacobsonRadicalIdeal_eq_bot`: vanishing of the categorical Jacobson radical and characterization of finite semisimplicity.
- `TauCeti.AbelianK0.fromSplitEquiv`, `TauCeti.AbelianK0.fromSplitLinearEquiv`, `TauCeti.AbelianK0.bijective_fromSplit`, `TauCeti.AbelianK0.simpleBasis`, `TauCeti.AbelianK0.finrank_eq_card`, `TauCeti.AbelianK0.lift_rank_eq_card`, `TauCeti.AbelianK0.rank_eq_card`, `TauCeti.AbelianK0.of_eq_of_iff_nonempty_iso`, `TauCeti.AbelianK0.of_eq_zero_iff`: comparison isomorphisms, simple basis, rank formulas, and isomorphism classification in `AbelianK0 C`.

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Krause 2015](https://doi.org/10.1016/j.exmath.2015.10.001), *Krull–Schmidt categories and projective covers*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Central Subset Idempotents, Functorial Isotypic Decomposition, and Categorical Centers

`PaperLib.CategoryTheory.Semisimple.Isotypic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Semisimple/Isotypic.lean) · 76 public theorems · 14 definitions · 963 lines

Even when a finite semisimple abelian category `C` carries no ground field and `SimpleClasses C` is infinite, the canonical `ℤ`-linear enrichment of `C` allows indicator functions on `SimpleClasses C` to act centrally via `TauCeti.simpleScalarsToCatCenter`. Taking categorical images of these central idempotents produces functorial isotypic components, canonical biproduct decompositions over the finite multiplicity support of each object, and an exact ring-theoretic description of `CatCenter C`.

**Main declarations**

- `TauCeti.centralSubsetIdempotent`, `TauCeti.isotypicProjector`, `TauCeti.sum_support_isotypicProjector_app`, `TauCeti.sum_univ_isotypicProjector`.
- `TauCeti.isotypicObj`, `TauCeti.isotypicι`, `TauCeti.isotypicπ`, `TauCeti.isotypicFunctor`, `TauCeti.isotypicιNatTrans`, `TauCeti.isotypicπNatTrans`, `TauCeti.simpleMultiplicities_isotypicObj`, `TauCeti.isotypicObjIsoBiproduct`, `TauCeti.isotypicIndexedBiproductIso`, `TauCeti.isotypicSupportBiproductIso`, `TauCeti.isotypicBiproductIso`.
- `TauCeti.isField_center_end_simpleRepr`, `TauCeti.bijective_pi_evalCenterRingHom`, `TauCeti.catCenterEquivProdSimpleEndCenter`, `TauCeti.simpleScalarsToCatCenter_injective`, `TauCeti.simpleScalarsCatCenterAlgEquiv`.

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Krause 2015](https://doi.org/10.1016/j.exmath.2015.10.001), *Krull–Schmidt categories and projective covers*


### Bilinear Hom-Dimension Formula and Multiplicity-Free Objects in Semisimple Categories

`PaperLib.CategoryTheory.Semisimple.MultiplicityFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Semisimple/MultiplicityFree.lean) · 24 public theorems · 2 definitions · 527 lines

This module develops multiplicity-free objects (`TauCeti.IsMultiplicityFree`) and bilinear Hom-space dimension formulas in finite semisimple abelian categories:

1. **General multiplicity-free permanence and endomorphism commutativity**: an object `X` in a finite semisimple abelian category `C` is multiplicity-free (`simpleMultiplicities X S ≤ 1` for all `S : SimpleClasses C`) if and only if the sum of its simple multiplicities over its support equals the cardinality of its support; zero objects, simple objects, subobjects, and quotients of multiplicity-free objects are multiplicity-free, and commutativity of `End X` forces `X` to be multiplicity-free without any ground-field hypothesis.
2. **Bilinear Hom-dimension formula and split characterizations**: over an algebraically closed field `k` with finite-dimensional morphism spaces, `Module.finrank k (X ⟶ Y)` equals the symmetric inner product `∑ S ∈ (simpleMultiplicities X).support, m_S(X) * m_S(Y)` (yielding `finrank_hom_symm` and `finrank_end_eq_sum_sq_simpleMultiplicities`), `finrank k (X ⟶ X) = 0` characterizes zero objects, `finrank k (X ⟶ X) = 1` characterizes simple objects, and `IsMultiplicityFree X`, commutativity of `End X`, and `finrank k (X ⟶ X) = ∑ S ∈ (simpleMultiplicities X).support, m_S(X)` are equivalent.
3. **Concrete separating witnesses in `FGModuleCat.{0} ℚ × FGModuleCat.{0} ℚ`**: `(ℚ, ℚ)` is nonzero, non-simple, and multiplicity-free with commutative `2`-dimensional endomorphism `ℚ`-algebra isomorphic to `ℚ × ℚ`, whereas `(ℚ², 0)` is not multiplicity-free and has noncommutative `4`-dimensional endomorphism `ℚ`-algebra isomorphic to `Matrix (Fin 2) (Fin 2) ℚ`.

**Main declarations**

- `TauCeti.IsMultiplicityFree`, `TauCeti.isMultiplicityFree_def`, `TauCeti.isMultiplicityFree_iff`, `TauCeti.IsMultiplicityFree.of_iso`, `TauCeti.isMultiplicityFree_iff_of_iso`, `TauCeti.isMultiplicityFree_iff_sum_support_eq_card`, `TauCeti.isMultiplicityFree_of_isZero`, `TauCeti.isMultiplicityFree_zero`, `TauCeti.isMultiplicityFree_of_simple`, `TauCeti.isMultiplicityFree_of_mono`, `TauCeti.isMultiplicityFree_of_epi`, `TauCeti.isMultiplicityFree_of_comm_end`.
- `TauCeti.finrank_hom_eq_sum_simpleMultiplicities`, `TauCeti.finrank_hom_symm`, `TauCeti.finrank_end_eq_sum_sq_simpleMultiplicities`, `TauCeti.finrank_end_eq_zero_iff`, `TauCeti.finrank_end_eq_one_iff`, `TauCeti.comm_end_of_isMultiplicityFree`, `TauCeti.isMultiplicityFree_iff_comm_end`, `TauCeti.isMultiplicityFree_iff_finrank_end_eq_sum`, `TauCeti.isMultiplicityFree_tfae`.
- `TauCeti.isMultiplicityFree_fgModuleCat_rat`, `TauCeti.not_isMultiplicityFree_fgModuleCat_rat_prod`, `TauCeti.fgModuleCat_rat_prod_diag_multiplicityFree_witness`, `TauCeti.fgModuleCat_rat_prod_rankTwo_not_multiplicityFree_witness`.

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Krause 2015](https://doi.org/10.1016/j.exmath.2015.10.001), *Krull–Schmidt categories and projective covers*


### Graded Object Semisimplicity and Infinite-Support Separation

`PaperLib.CategoryTheory.Semisimple.Permanence.Graded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Semisimple/Permanence/Graded.lean) · 11 public theorems · 1 definitions · 352 lines

Simple objects and finite semisimplicity in `CategoryTheory.GradedObject β C`: finite-support graded objects form a finite semisimple Serre subcategory for any grading type `β`, finite grading types yield finite semisimple `GradedObject β C`, whereas infinite grading types over any finite semisimple category with a simple object (witnessed concretely by `GradedObject ℕ (FGModuleCat.{0} ℚ)`) satisfy `SplitMonoCategory` and `SplitEpiCategory` while failing `TauCeti.IsFiniteSemisimpleCategory`.

**Main declarations**

- `CategoryTheory.GradedObject.simple_single_iff`, `CategoryTheory.GradedObject.instSimpleSingle`, `CategoryTheory.GradedObject.simple_iff`, `CategoryTheory.GradedObject.simple_iff_exists_single_iso`, `CategoryTheory.GradedObject.Simple.hasFiniteSupport`, `CategoryTheory.GradedObject.hasFiniteSupport_of_iso_biproduct_simples`: simple graded objects are supported in a single degree.
- `CategoryTheory.GradedObject.support_X₂_of_shortExact`, `CategoryTheory.GradedObject.instIsSerreClassHasFiniteSupport`, `Semisimple.Permanence.instIsFiniteSemisimpleCategoryHasFiniteSupport`, `Semisimple.Permanence.instIsFiniteSemisimpleCategoryGradedObject`: Serre structure and finite semisimplicity for finitely supported and finitely graded objects.
- `CategoryTheory.GradedObject.instSplitMonoCategory`, `CategoryTheory.GradedObject.instSplitEpiCategory`, `Semisimple.Permanence.instSplitEpiCategoryGradedObject`, `Semisimple.Permanence.not_isFiniteSemisimpleCategory_gradedObject`, `Semisimple.Permanence.gradedObject_split_and_not_isFiniteSemisimpleCategory`, `Semisimple.Permanence.exists_simple_gradedObject_nat_fgModuleCat_rat`, `Semisimple.Permanence.not_isFiniteSemisimpleCategory_gradedObject_nat_fgModuleCat_rat`, `Semisimple.Permanence.gradedObject_nat_fgModuleCat_rat_separation`: infinite-support separation between split-exactness and finite semisimplicity.

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Opposite Category Permanence of Finite Semisimplicity

`PaperLib.CategoryTheory.Semisimple.Permanence.Opposite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Semisimple/Permanence/Opposite.lean) · 8 public theorems · 3 definitions · 153 lines

Stability of `TauCeti.IsFiniteSemisimpleCategory` under passing to the opposite category `Cᵒᵖ`, together with the canonical simple-class duality equivalence `TauCeti.SimpleClasses.opEquiv` and invariance of `TauCeti.simpleMultiplicities`.

**Main declarations**

- `CategoryTheory.simple_op_iff`, `CategoryTheory.simple_unop_iff`, `CategoryTheory.instSimpleOp`, `CategoryTheory.instSimpleUnop`: simplicity in `Cᵒᵖ` matches simplicity in `C` for any abelian category `C`.
- `TauCeti.SimpleClasses.opEquiv`, `TauCeti.SimpleClasses.opEquiv_apply_classOf`, `TauCeti.SimpleClasses.opEquiv_symm_apply_classOf`, `TauCeti.SimpleClasses.opEquiv_trans_opEquiv`: canonical bijection `SimpleClasses C ≃ SimpleClasses Cᵒᵖ` and its involutivity coherence.
- `TauCeti.instIsFiniteSemisimpleCategoryOp`, `TauCeti.isFiniteSemisimpleCategory_op_iff`, `TauCeti.simpleMultiplicities_op_apply`, `TauCeti.simpleMultiplicities_op`: permanence of finite semisimplicity and simple multiplicities under opposites.

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Product Abelian Structure and Product Permanence of Finite Semisimplicity

`PaperLib.CategoryTheory.Semisimple.Permanence.Prod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Semisimple/Permanence/Prod.lean) · 23 public theorems · 9 definitions · 494 lines

Componentwise kernels, cokernels, normal monomorphisms/epimorphisms, and abelian structure on Cartesian product categories `C × D`, together with simple-object classification, `TauCeti.SimpleClasses.prodEquiv`, permanence of `TauCeti.IsFiniteSemisimpleCategory`, and coordinate formulas for `TauCeti.simpleMultiplicities`.

**Main declarations**

- `CategoryTheory.mono_prod_iff`, `CategoryTheory.epi_prod_iff`, `CategoryTheory.isZero_prod_iff`: componentwise characterizations of monomorphisms, epimorphisms, and zero objects in `C × D`.
- `CategoryTheory.instHasKernelProd`, `CategoryTheory.instHasKernelsProd`, `CategoryTheory.kernelProdFstIso`, `CategoryTheory.kernelProdSndIso`, `CategoryTheory.instHasCokernelProd`, `CategoryTheory.instHasCokernelsProd`, `CategoryTheory.cokernelProdFstIso`, `CategoryTheory.cokernelProdSndIso`, `CategoryTheory.instIsNormalMonoCategoryProd`, `CategoryTheory.instIsNormalEpiCategoryProd`, `CategoryTheory.instAbelianProd`: componentwise kernels, cokernels, and abelian structure on `C × D`.
- `CategoryTheory.instSimpleProdLeft`, `CategoryTheory.instSimpleProdRight`, `CategoryTheory.instPreservesMonomorphismsSectLZero`, `CategoryTheory.instPreservesMonomorphismsSectRZero`, `CategoryTheory.simple_prod_iff`: classification of simple objects in `C × D`.
- `TauCeti.SimpleClasses.prodEquiv`, `TauCeti.instIsFiniteSemisimpleCategoryProd`, `TauCeti.isFiniteSemisimpleCategory_prod_iff`, `TauCeti.simpleMultiplicities_prod_inl`, `TauCeti.simpleMultiplicities_prod_inr`, `TauCeti.simpleMultiplicities_prod_classOf_left`, `TauCeti.simpleMultiplicities_prod_classOf_right`: product permanence of finite semisimplicity and simple multiplicities.

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*


### Serre Subcategory Permanence and Classification in Finite Semisimple Categories

`PaperLib.CategoryTheory.Semisimple.Permanence.Serre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Semisimple/Permanence/Serre.lean) · 13 public theorems · 2 definitions · 264 lines

Permanence of `TauCeti.IsFiniteSemisimpleCategory` under passing to Serre subcategories, order classification of Serre classes via subsets of `TauCeti.SimpleClasses C` (`TauCeti.serreClassOrderIso`), and identification of left and right Hom-orthogonal complements (`TauCeti.leftOrthogonal_serreOfSimpleSet`, `TauCeti.rightOrthogonal_serreOfSimpleSet`).

**Main declarations**

- `CategoryTheory.ObjectProperty.instIsClosedUnderBinaryProductsOfIsClosedUnderExtensions`, `CategoryTheory.ObjectProperty.instIsClosedUnderFiniteProductsOfIsClosedUnderExtensions`, `CategoryTheory.ObjectProperty.simple_fullSubcategory_iff`: closure of extension-closed properties under finite products and simplicity inside Serre full subcategories.
- `TauCeti.instIsFiniteSemisimpleCategoryFullSubcategory`: every Serre class in a finite semisimple abelian category forms a finite semisimple abelian full subcategory.
- `TauCeti.serreOfSimpleSet`, `TauCeti.serreOfSimpleSet_def`, `TauCeti.serreOfSimpleSet_iff`, `TauCeti.serreOfSimpleSet_iff_forall_simpleMultiplicities_eq_zero`, `TauCeti.serreOfSimpleSet_simple_iff`, `TauCeti.serreOfSimpleSet_iff_forall_hom_from_simple_eq_zero`, `TauCeti.serreOfSimpleSet_iff_forall_hom_to_simple_eq_zero`, `TauCeti.serreOfSimpleSet_tfae`, `TauCeti.instIsSerreClassSerreOfSimpleSet`: Serre classes generated by subsets of `SimpleClasses C`.
- `TauCeti.serreClassOrderIso`, `TauCeti.serreClassOrderIso_apply_coe`, `TauCeti.mem_serreClassOrderIso_symm_iff`, `TauCeti.rightOrthogonal_serreOfSimpleSet`, `TauCeti.leftOrthogonal_serreOfSimpleSet`, `TauCeti.exists_nontrivial_serreOfSimpleSet_rat_prod`: order classification, Hom-orthogonals, and non-vacuity witness on `FGModuleCat.{0} ℚ × FGModuleCat.{0} ℚ`.

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Serre 1953](https://doi.org/10.2307/1969789), *Groupes d'homotopie et classes de groupes abéliens*


