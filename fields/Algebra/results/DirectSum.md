# Direct Sum

Area `PaperLib.Algebra.DirectSum` of DeepMind's PaperLib: 7 modules, 337 public theorems, 66 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DiagWeightFiltrationInterop/ComoduleFiltrationBridge` | 87 | Descending Comodule Filtrations and Diagonalizable Weight Gradings |
| `Exact` | 22 | Exactness, Submodule Quotients, and Fiber Regrouping of Direct Sums |
| `GradedExtension` | 54 | Homogeneous Multilinear Extensions, Graded Twisting, and Extensionality |
| `GradedMultilinear` | 98 | Graded Multilinear Algebra and Product Gradings |
| `Homogeneous` | 26 | Homogeneous Submodules and Component Projections |
| `HomogeneousExtend` | 32 | Universal Extension, Tensor Components, and Laurent Coactions for Direct Sums |
| `Quotient` | 18 | Induced Decompositions on Homogeneous Submodules and Quotients |

### Descending Comodule Filtrations and Diagonalizable Weight Gradings

`PaperLib.Algebra.DirectSum.DiagWeightFiltrationInterop.ComoduleFiltrationBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DirectSum/DiagWeightFiltrationInterop/ComoduleFiltrationBridge.lean) · 87 public theorems · 23 definitions · 1,487 lines

This module bridges `ℤ`-indexed descending comodule filtrations on right `R[G]`-comodules with their internal direct-sum decompositions into weight spaces: comodule filtrations coincide with weight-homogeneous filtrations, completeness descends to weight pieces, and quotient towers, completions, and associated graded modules split weight-by-weight.

**Public declarations** (extracted from source; the module docstring lists none)

`isInternal_weightSpace`, `weightSpaceDecomposition`, `decompose_weightSpace_eq_weightProj`, `mem_weightSpace_iff_weightProj`, `mem_weightSpace_iff_forall_ne_weightProj`, `isHomogeneous_weightSpace_iff_mapsTo_weightProj`, `subcomodule_criterion_iff_mapsTo_weightProj`, `subcomodule_criterion_iff_isHomogeneous`, `isComoduleFiltration_diagGroup_iff_mapsTo_weightProj`, `isComoduleFiltration_diagGroup_iff_isHomogeneous`, `isComoduleFiltration_diagGroup_iff_isFilteredHom`, `isFilteredHom_weightProj`, `step_mem_iff_forall_weightProj_mem`, `step_eq_iSup_inf_weightSpace`, `weightPieceFiltration`, `weightPieceFiltration_def`, `weightPieceFiltration_step`, `mem_weightPieceFiltration_step`, `isNonnegative_weightPieceFiltration`, `isExhaustive_weightPieceFiltration`, `isSeparated_weightPieceFiltration`, `isComplete_weightPieceFiltration`, `quotientTowerWeightHom`, `quotientTowerWeightHom_app`, `quotientTowerWeightHom_app_mk`, `quotientTowerWeightHom_app_injective`, `quotient_weightProj_mk`, `quotient_weightSpace_eq_map_mkQ`, `quotientWeightSpaceEquiv`, `quotientWeightSpaceEquiv_mk`, `quotientWeightSpaceEquiv_symm_mk`, `quotientTowerWeightProj`, `quotientTowerWeightProj_app`, `quotientTowerWeightProj_app_mk`, `quotientTowerWeightProj_idem`, `quotientTowerWeightProj_comp_ne`, `range_quotientTowerWeightHom_app`, `quotientTowerWeightHom_comp_weightProj_self`, `quotientTowerWeightHom_comp_weightProj_ne`, `diagComodule_descendingFiltration_tower` …

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*


### Exactness, Submodule Quotients, and Fiber Regrouping of Direct Sums

`PaperLib.Algebra.DirectSum.Exact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DirectSum/Exact.lean) · 22 public theorems · 3 definitions · 388 lines

This file establishes three foundational constructions for external direct sums:

1. Componentwise exactness of induced additive homomorphisms `DirectSum.map f` and `DirectSum.map g` on families of additive commutative monoids (`DirectSum.exact_map_iff`), requiring neither additive inverses nor module scalar actions.
2. Short exactness of the componentwise submodule inclusion `TauCeti.DirectSum.piInclusion N` and componentwise quotient projection `DirectSum.lmap fun i ↦ (N i).mkQ`, together with the explicit `R`-linear isomorphism `DirectSum.quotientPiSubmoduleEquiv` identifying the quotient of a direct sum by a direct sum of submodules with the direct sum of the component quotients.
3. The computable, universe-polymorphic `R`-linear fiber regrouping equivalence `DirectSum.sigmaFiberLinearEquiv` grouping `⨁ i, M i` along the fibers of an arbitrary map of index types `f : ι → κ`.

**Main declarations**

- `DirectSum.exact_map_iff`: `(DirectSum.map f, DirectSum.map g)` is exact if and only if `(f i, g i)` is exact for every `i`.
- `DirectSum.range_piInclusion`: the range of `TauCeti.DirectSum.piInclusion N` equals `TauCeti.DirectSum.piSubmodule N`.
- `DirectSum.piSubmodule_eq_ker_lmap_mkQ`: `TauCeti.DirectSum.piSubmodule N` equals the kernel of the componentwise quotient map `DirectSum.lmap fun i ↦ (N i).mkQ`.
- `DirectSum.lmap_mkQ_surjective`: the componentwise quotient map `DirectSum.lmap fun i ↦ (N i).mkQ` is surjective.
- `DirectSum.exact_piInclusion_lmap_mkQ`: `TauCeti.DirectSum.piInclusion N` and `DirectSum.lmap fun i ↦ (N i).mkQ` form an exact pair.
- `DirectSum.quotientPiSubmoduleEquiv`: explicit `R`-linear equivalence `((⨁ i, M i) ⧸ TauCeti.DirectSum.piSubmodule N) ≃ₗ[R] ⨁ i, (M i ⧸ N i)`.
- `DirectSum.sigmaFiberLinearEquiv`: computable `R`-linear equivalence `(⨁ i, M i) ≃ₗ[R] ⨁ (j : κ) (i : {i : ι // f i = j}), M i` regrouping a direct sum along the fibers of `f : ι → κ`.
- `DirectSum.exact_map_iff_witness_pos`, `DirectSum.exact_map_iff_witness_neg`, `DirectSum.quotientPiSubmoduleEquiv_witness`, `DirectSum.sigmaFiberLinearEquiv_witness`: active positive and negative non-vacuity witnesses on nontrivial `ℤ`-modules.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Homogeneous Multilinear Extensions, Graded Twisting, and Extensionality

`PaperLib.Algebra.DirectSum.GradedExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DirectSum/GradedExtension.lean) · 54 public theorems · 11 definitions · 1,311 lines

This module constructs universal homogeneous extensions and scalar degree twists for arbitrary finite-arity multilinear maps and curried bilinear/trilinear maps out of internally decomposed modules, together with homogeneous extensionality, vanishing/submonoid criteria, component convolution formulas, and postcomposition laws:

1. **Multilinear homogeneous extension**: `ColorAlgebra.homogeneousExtendMultilinear`, `ColorAlgebra.homogeneousExtendMultilinearEquiv` (over any semiring `R`), `ColorAlgebra.homogeneousExtendMultilinearLinearEquiv` (over any commutative semiring `R`, bridging `MultilinearMap.fromDirectSumEquiv`), `ColorAlgebra.isEvenLinear_homogeneousExtend_iff`, and curried specializations `ColorAlgebra.homogeneousExtend₂`, `ColorAlgebra.homogeneousExtend₃`.
2. **Graded twisting by scalar weights**: `ColorAlgebra.gradedTwistMultilinear` (with `f^1 = f`, `(f^c)^d = f^(d*c)`, `Rˣ`-linear equivalence, and degree-`d`/even preservation), plus curried `ColorAlgebra.gradedTwist₂` and `ColorAlgebra.gradedTwist₃`.
3. **Homogeneous extensionality, criteria, convolution, and postcomposition**: `ColorAlgebra.homogeneous_multilinearMap_ext`, `ColorAlgebra.homogeneous_linearMap_ext`, `ColorAlgebra.homogeneous_bilinearMap_ext`, `ColorAlgebra.homogeneous_trilinearMap_ext`, `ColorAlgebra.homogeneous_multilinearMap_eq_zero_iff`, `ColorAlgebra.homogeneous_multilinearMap_mem_addSubmonoid_iff`, `ColorAlgebra.isEvenMultilinear_iff_decompose_apply`, `ColorAlgebra.IsEvenBilinear.decompose_apply`, `ColorAlgebra.comp_homogeneousExtendMultilinear`, `ColorAlgebra.comp_gradedTwistMultilinear`, and `ColorAlgebra.comp_homogeneousExtend_linear`.
4. **Concrete witnesses on `ℤ × ℤ`**: `ColorAlgebra.exists_homogeneousExtendMultilinear_witness_int` and `ColorAlgebra.exists_gradedTwist₂_witness_int`.

**Public declarations** (extracted from source; the module docstring lists none)

`homogeneousExtendMultilinear`, `homogeneousExtendMultilinear_apply`, `homogeneousExtendMultilinear_of_mem`, `homogeneousExtendMultilinear_coe`, `homogeneousExtendMultilinear_compLinearMap`, `multilinearMap_eq_sum_decompose`, `homogeneousExtendMultilinear_unique`, `homogeneousExtendMultilinearEquiv`, `homogeneousExtendMultilinear_zero`, `homogeneousExtendMultilinear_add`, `homogeneousExtendMultilinear_smul`, `homogeneousExtendMultilinearLinearEquiv`, `homogeneousExtendMultilinearLinearEquiv_apply`, `homogeneousExtendMultilinearLinearEquiv_eq_fromDirectSumEquiv`, `isHomogeneousMultilinear_homogeneousExtendMultilinear_iff`, `isEvenMultilinear_homogeneousExtendMultilinear_iff`, `IsHomogeneousMultilinear.homogeneousExtendMultilinear`, `IsEvenMultilinear.homogeneousExtendMultilinear`, `isEvenLinear_homogeneousExtend_iff`, `isEvenLinear_homogeneousExtendLinearEquiv_iff`, `homogeneousExtend₂`, `homogeneousExtend₂_of_mem`, `homogeneousExtend₂_coe`, `homogeneousExtend₂_isEvenBilinear`, `homogeneousExtend₃`, `homogeneousExtend₃_of_mem`, `homogeneousExtend₃_coe`, `homogeneousExtend₃_isEvenTrilinear`, `gradedTwistMultilinear`, `gradedTwistMultilinear_of_mem`, `gradedTwistMultilinear_coe`, `gradedTwistMultilinear_one`, `gradedTwistMultilinear_mul`, `gradedTwistMultilinear_zero`, `gradedTwistMultilinear_add`, `gradedTwistMultilinear_smul`, `gradedTwistMultilinearLinearEquiv`, `gradedTwistMultilinearLinearEquiv_apply`, `gradedTwistMultilinearLinearEquiv_symm_apply`, `IsHomogeneousMultilinear.gradedTwistMultilinear` …

**Sources**: [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Graded Multilinear Algebra and Product Gradings

`PaperLib.Algebra.DirectSum.GradedMultilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DirectSum/GradedMultilinear.lean) · 98 public theorems · 14 definitions · 1,235 lines

This file develops even linear maps, even linear equivalences, homogeneous and even multilinear maps, componentwise surjectivity/injectivity and inverse criteria, grading transport, and binary and finite direct-sum product gradings on internally decomposed modules over a semiring (or commutative semiring / ring) `R`:

1. **Even linear maps, equivalences, and homogeneous/even multilinear maps**: `ColorAlgebra.IsEvenLinear`, `ColorAlgebra.IsEvenLinearEquiv`, `ColorAlgebra.IsHomogeneousMultilinear` (bridging `TauCeti.MultilinearMap.IsHomogeneous`), `ColorAlgebra.IsEvenMultilinear`, and curried specializations `ColorAlgebra.IsEvenBilinear`, `ColorAlgebra.IsEvenTrilinear`, and `ColorAlgebra.IsEvenBilinearEnd`.
2. **Projection intertwining, composition, surjectivity/injectivity, automatic evenness of inverses, and grading transport**: `ColorAlgebra.isEvenLinear_iff_decompose_apply`, `ColorAlgebra.IsEvenLinear.injective_iff_piece`, `ColorAlgebra.IsEvenLinear.surjective_iff_piece`, `ColorAlgebra.isEvenLinearEquiv_tfae`, and `ColorAlgebra.transportGrading` via `DirectSum.IsInternal.map_linearEquiv`.
3. **Binary and finite product gradings**: `ColorAlgebra.prodGrading` and `ColorAlgebra.piGrading` with `DirectSum.Decomposition` instances and evenness of projections, inclusions, and tuples.
4. **Concrete witness on `ℤ × ℤ`**: `ColorAlgebra.exists_prodGrading_witness_int`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsEvenLinear`, `isEvenLinear_def`, `isEvenLinear_iff`, `IsEvenLinear.map_mem`, `isEvenLinear_id`, `isEvenLinear_zero`, `IsEvenLinear.add`, `IsEvenLinear.comp`, `IsEvenLinear.iterate`, `IsEvenLinearEquiv`, `isEvenLinearEquiv_def`, `isEvenLinearEquiv_iff`, `IsEvenLinearEquiv.toIsEvenLinear`, `IsEvenLinearEquiv.symm_isEvenLinear`, `isEvenLinearEquiv_refl`, `IsEvenLinearEquiv.symm`, `IsEvenLinearEquiv.trans`, `isEvenLinear_iff_isHomogeneous_zero`, `IsEvenLinear.smul`, `IsEvenLinear.neg`, `IsEvenLinear.sub`, `IsHomogeneousMultilinear`, `isHomogeneousMultilinear_def`, `isHomogeneousMultilinear_iff_tauCeti`, `isHomogeneousMultilinear_iff`, `IsHomogeneousMultilinear.map_mem`, `isHomogeneousMultilinear_zero`, `IsHomogeneousMultilinear.add`, `IsEvenMultilinear`, `isEvenMultilinear_def`, `isEvenMultilinear_iff_isHomogeneous_zero`, `isEvenMultilinear_iff`, `IsEvenMultilinear.map_mem`, `isEvenMultilinear_zero`, `IsEvenMultilinear.add`, `IsHomogeneousMultilinear.smul`, `IsEvenMultilinear.smul`, `IsHomogeneousMultilinear.neg`, `IsHomogeneousMultilinear.sub`, `IsEvenMultilinear.neg` …

**Sources**: [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Homogeneous Submodules and Component Projections

`PaperLib.Algebra.DirectSum.Homogeneous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DirectSum/Homogeneous.lean) · 26 public theorems · 0 definitions · 466 lines

Given an internal direct-sum decomposition of a module `M` over a semiring `R` into submodules `ℳ : ι → Submodule R M`, the component projections `TauCeti.homogeneousComponent ℳ i : Module.End R M` form a pairwise commuting family of orthogonal idempotents whose images recover `ℳ i`, whose kernels equal the sum of the complementary pieces `⨆ j ≠ i, ℳ j`, and which sum over finite support (or over a finite index type) to the identity on `M`.

**Main declarations**

- `DirectSum.range_homogeneousComponent`: the range of the `i`-th component projection is `ℳ i`.
- `DirectSum.ker_homogeneousComponent`: the kernel of the `i`-th component projection is `⨆ j ≠ i, ℳ j`.
- `DirectSum.commute_homogeneousComponent`: any two component projections commute in `Module.End R M`.
- `DirectSum.sum_support_homogeneousComponent`: every element is the sum of its nonzero homogeneous component projections.
- `DirectSum.sum_homogeneousComponent_eq_id`: over a `Fintype` index type, the component projections sum to `LinearMap.id`.
- `DirectSum.sum_homogeneousComponent_apply`: pointwise completeness of component projections over a `Fintype` index type.
- `Submodule.isHomogeneous_bot`, `Submodule.isHomogeneous_top`, `Submodule.IsHomogeneous.inf`, `Submodule.IsHomogeneous.sup`, `Submodule.isHomogeneous_iInf`, `Submodule.isHomogeneous_iSup`, `Submodule.isHomogeneous_sInf`, `Submodule.isHomogeneous_sSup`: complete-lattice closure of homogeneous submodules over an arbitrary scalar semiring.
- `Submodule.isHomogeneous_span`: the submodule spanned by a set of homogeneous elements is homogeneous.
- `Submodule.isHomogeneous_map`, `Submodule.isHomogeneous_comap`: pushforward and injective-degree pullback of homogeneous submodules along degree-compatible linear maps.
- `Submodule.isHomogeneous_iff_mapsTo_homogeneousComponent`, `Submodule.isHomogeneous_iff_map_homogeneousComponent_le`, `Submodule.isHomogeneous_iff_iSup_inf_eq`, `Submodule.isHomogeneous_iff_exists_span_isHomogeneousElem`, `Submodule.isHomogeneous_tfae`: equivalent characterizations of homogeneous submodules.
- `DirectSum.instDecompositionCondRangeInlInr`, `DirectSum.coe_decompose_cond_inl_inr_true`, `DirectSum.coe_decompose_cond_inl_inr_false`: canonical `Bool`-indexed internal direct-sum decomposition of `M × N` into `LinearMap.range (LinearMap.inl R M N)` and `LinearMap.range (LinearMap.inr R M N)`.
- `Submodule.exists_nontrivial_isHomogeneous_prod_int`, `Submodule.exists_not_isHomogeneous_prod_int`: non-vacuity and non-tautology witnesses on `ℤ × ℤ`.

**Sources**: [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Universal Extension, Tensor Components, and Laurent Coactions for Direct Sums

`PaperLib.Algebra.DirectSum.HomogeneousExtend` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DirectSum/HomogeneousExtend.lean) · 32 public theorems · 4 definitions · 424 lines

This module packages the universal mapping properties of external direct sums and internal direct-sum decompositions as linear equivalences over a commuting scalar semiring, computes pure-tensor homogeneous projections in right-tensored decompositions, and upgrades the Laurent-polynomial decomposition map of an integer-graded ring or algebra to an injective ring and algebra homomorphism.

**Main declarations**

- `DirectSum.toModuleLinearEquiv`: the `S`-linear universal Hom-equivalence `(∀ i, M i →ₗ[R] N) ≃ₗ[S] ((⨁ i, M i) →ₗ[R] N)` extending `DirectSum.toModule`.
- `DirectSum.homogeneousExtendLinearEquiv`: the `S`-linear universal Hom-equivalence `(∀ i, 𝒰 i →ₗ[R] M) ≃ₗ[S] (U →ₗ[R] M)` extending `DirectSum.homogeneousExtend`.
- `DirectSum.coe_decomposeTensor_tmul`: homogeneous component formula `(decompose (decomposeTensor ℳ N) (m ⊗ₜ[R] n) i : M ⊗[R] N) = (decompose ℳ m i : M) ⊗ₜ[R] n`.
- `DirectSum.coe_decompose_tensorDecomposition_tmul`: specialization of `DirectSum.coe_decomposeTensor_tmul` to `DirectSum.tensorDecomposition`.
- `DirectSum.decomposeLaurent_injective`: injectivity of `TauCeti.decomposeLaurent`.
- `DirectSum.decomposeLaurentRingHom`: bundled ring homomorphism `A →+* A[T;T⁻¹]` for an integer-graded semiring.
- `DirectSum.decomposeLaurentAlgHom`: bundled `R`-algebra homomorphism `A →ₐ[R] A[T;T⁻¹]` for an internally integer-graded `R`-algebra.

**Sources**: [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Induced Decompositions on Homogeneous Submodules and Quotients

`PaperLib.Algebra.DirectSum.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DirectSum/Quotient.lean) · 18 public theorems · 11 definitions · 476 lines

Given an internal direct-sum decomposition of an `R`-module `M` by `R`-submodules `ℳ i` and an `S`-submodule `U` of `M` under a compatible scalar tower (`IsScalarTower R S M`), this file constructs the restricted `R`-submodule pieces `Submodule.homogeneousPiece ℳ U i` on `U` and the projected `R`-submodule pieces `Submodule.quotientHomogeneousPiece ℳ U i` on `M ⧸ U`, together with their canonical piece-by-piece and direct-sum `R`-linear equivalences when `U` is homogeneous.

**Main declarations**

- `Submodule.homogeneousPiece`: the degree-`i` `R`-submodule `{u ∈ U | (u : M) ∈ ℳ i}` of `U`.
- `Submodule.homogeneousPieceEquiv`: computable `R`-linear equivalence between `U.homogeneousPiece ℳ i` and `↥(U.restrictScalars R ⊓ ℳ i)`.
- `DirectSum.isInternal_homogeneousPiece`: internal direct-sum property of `Submodule.homogeneousPiece ℳ U` when `U` is homogeneous.
- `DirectSum.Decomposition.submodule`: `DirectSum.Decomposition` instance constructor on `Submodule.homogeneousPiece ℳ U`.
- `DirectSum.coe_decompose_homogeneousPiece`: compatibility of the submodule decomposition with the ambient decomposition.
- `DirectSum.decomposeSubmoduleLinearEquiv`: `R`-linear equivalence `U ≃ₗ[R] ⨁ i, ↥(U.restrictScalars R ⊓ ℳ i)` for homogeneous `U`.
- `Submodule.quotientHomogeneousPiece`: the `i`-th `R`-submodule `(ℳ i).map (U.mkQ.restrictScalars R)` of `M ⧸ U`.
- `Submodule.quotientHomogeneousPieceEquiv`: unconditional `R`-linear equivalence `(ℳ i ⧸ (U.restrictScalars R).comap (ℳ i).subtype) ≃ₗ[R] U.quotientHomogeneousPiece ℳ i`.
- `DirectSum.isInternal_quotientHomogeneousPiece`: internal direct-sum property of `Submodule.quotientHomogeneousPiece ℳ U` over a ring `R` when `U` is homogeneous.
- `DirectSum.Decomposition.quotient`: `DirectSum.Decomposition` instance constructor on `Submodule.quotientHomogeneousPiece ℳ U`.
- `DirectSum.coe_decompose_quotientHomogeneousPiece_mk`: compatibility of the quotient decomposition with the quotient map `M → M ⧸ U`.
- `DirectSum.quotientDecomposeLinearEquiv`: `R`-linear equivalence `(M ⧸ U) ≃ₗ[R] ⨁ i, (ℳ i ⧸ (U.restrictScalars R).comap (ℳ i).subtype)` for homogeneous `U`.
- `DirectSum.nonvacuous_quotientDecomposeLinearEquiv_intProd`: non-vacuity witness on `ℤ × ℤ` modulo `2ℤ × 3ℤ` exercising both `decomposeSubmoduleLinearEquiv` and `quotientDecomposeLinearEquiv`.

**Sources**: [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*


