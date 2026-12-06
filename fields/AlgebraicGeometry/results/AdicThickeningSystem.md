# Adic Thickening System

Area `PaperLib.AlgebraicGeometry.AdicThickeningSystem` of DeepMind's PaperLib: 7 modules, 314 public theorems, 99 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdicProjectiveLimit` | 37 | Adic Projective Limits and Successive-Approximation Finiteness |
| `AffineEquivalence` | 25 | Grothendieck's Affine Equivalence and Abelianity for Coherent Formal Modules |
| `Basic` | 68 | Level Evaluations, Constant Adjunction, Adic Cancellation, and Noetherian Separation |
| `CoherentModule` | 66 | Coherent Formal Modules: Multi-Step Reductions, Finite Colimits, and Pullback |
| `CoherentMonoidal` | 43 | Symmetric Monoidal Structure and Monoidal Pullback on Coherent Formal Modules |
| `LevelwiseKernel` | 22 | Scalar Multiplication and Failure of Levelwise Kernels on `Spf A` |
| `Pullback` | 53 | Formal Completion Base Change, Adic Formal-Spectrum Criteria, and Affine Fiber Products |

### Adic Projective Limits and Successive-Approximation Finiteness

`PaperLib.AlgebraicGeometry.AdicThickeningSystem.AdicProjectiveLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AdicThickeningSystem/AdicProjectiveLimit.lean) · 37 public theorems · 8 definitions · 735 lines

For a semiring `R` and an inverse system `(M n, θ n)_{n ≥ 0}` of `R`-modules, we construct composite transition maps `IsAdicComplete.θLE`, the projective limit submodule `IsAdicComplete.adicProjectiveLimit θ : Submodule R (∀ n : ℕ, M n)`, canonical projections `IsAdicComplete.adicProjectiveLimitProj`, and functorial maps `IsAdicComplete.adicProjectiveLimitMap`. Over an `I`-adically complete commutative ring `R`, when `I ^ (n + 1) • ⊤ = ⊥` on `M n` and `θ n` is surjective with kernel `I ^ (n + 1) • ⊤`, successive approximation lifts level-`0` generating families to `adicProjectiveLimit θ`, computes `LinearMap.ker (adicProjectiveLimitProj θ n) = I ^ (n + 1) • ⊤` when `I` is finitely generated and `M 0` is finite, and compares `adicProjectiveLimit θ` with `I`-adically complete modules.

**Main declarations**

- `IsAdicComplete`: `θLE`, `θLE_succ_of_le`, `adicProjectiveLimit`, `adicProjectiveLimitProj`, `adicProjectiveLimitMap`, `θLE_surjective`, `ker_θLE`, `adicProjectiveLimitProj_surjective`, `adicProjectiveLimit_surjective_of_proj_zero_surjective`, `exists_fin_surjective_adicProjectiveLimit`, `finite_adicProjectiveLimit`, `ker_adicProjectiveLimitProj`, `adicProjectiveLimitQuotEquiv`, `equivAdicProjectiveLimitOfComplete`, `completeEquivAdicProjectiveLimitFactorPow`, `nontrivial_adicProjectiveLimit_factorPow`.

**Sources**: [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Fujiwara & Kato 2018](https://doi.org/10.4171/135), *Foundations of Rigid Geometry I*


### Grothendieck's Affine Equivalence and Abelianity for Coherent Formal Modules

`PaperLib.AlgebraicGeometry.AdicThickeningSystem.AffineEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AdicThickeningSystem/AffineEquivalence.lean) · 25 public theorems · 25 definitions · 1,155 lines

For an adic ring `A` with finitely generated ideal of definition `I = A.ideal`, we construct the levelwise global-sections inverse system `(levelSections M n, levelTransition M n)` and the additive formal global-sections functor `formalSectionsFunctor A : CoherentFormalModule (Spf A) ⥤ FGModuleCat A.carrier` (valid without Noetherianity). When `A.carrier` is Noetherian, we construct the additive formalization functor `formalizationFunctor A : FGModuleCat A.carrier ⥤ CoherentFormalModule (Spf A)` and prove Grothendieck's affine equivalence `affineEquivalence A`, deducing abelianity for `CoherentFormalModule (Spf A)` and `CoherentFormalModule ((Spec R).formalCompletion I)`.

**Main declarations**

- `TauCeti.AlgebraicGeometry.AdicThickeningSystem.CoherentFormalModule`:
- `formalizationFunctor`, `formalizationFunctor_def`, `formalizationFunctor_obj_obj`, `formalizationFunctor_map_app`, `instAdditiveFormalizationFunctor`;
- `levelSections`, `levelSections_def`, `levelTransition`, `levelTransition_def`, `levelTransition_apply`, `levelTransition_naturality`, `pow_smul_top_levelSections`, `levelTransition_surjective`, `ker_levelTransition`, `instFiniteLevelSectionsZero`, `formalSections`, `formalSections_def`, `mem_formalSections_iff`, `instFiniteFormalSections`, `formalSectionsMap`, `formalSectionsMap_def`, `formalSectionsMap_apply_val`, `formalSectionsFunctor`, `formalSectionsFunctor_def`, `formalSectionsFunctor_obj`, `formalSectionsFunctor_map`, `instAdditiveFormalSectionsFunctor`;
- `affineEquivalenceUnitIso`, `affineEquivalenceUnitIso_def`, `affineEquivalenceCounitIso`, `affineEquivalenceCounitIso_def`, `affineEquivalence`, `affineEquivalence_def`, `affineEquivalence_functor`, `affineEquivalence_inverse`;
- `instAbelianSpf`, `nontrivial_formalSections_formalizationFunctor_self`, `not_isZero_formalizationFunctor_self`.
- `AlgebraicGeometry.Scheme.formalCompletion`:
- `formalCompletionSpecEquiv`, `formalCompletionSpecEquiv_def`, `instAbelianFormalCompletionSpec`.

**Sources**: [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Fujiwara & Kato 2018](https://doi.org/10.4171/135), *Foundations of Rigid Geometry I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Level Evaluations, Constant Adjunction, Adic Cancellation, and Noetherian Separation

`PaperLib.AlgebraicGeometry.AdicThickeningSystem.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AdicThickeningSystem/Basic.lean) · 68 public theorems · 15 definitions · 920 lines

Foundational categorical, ideal-sheaf, and topological infrastructure on the category `AdicThickeningSystem` of adic thickening systems and its class `IsAdicHom` of adic morphisms:

1. **Level evaluation functors, natural transitions, and the constant-system adjunction** (`evalFunctor`, `ιNatTrans`, `transitionNatTrans`, `levelMapNatTrans`, `ofSchemeEvalZeroAdjunction`, `toOfSchemeEquiv`): projection functors `𝔛 ↦ 𝔛.X n` to `Scheme`, transition natural transformations across levels, strict retraction `ofScheme ⋙ evalFunctor n = 𝟭 Scheme`, the left adjunction `ofScheme ⊣ evalFunctor 0` with hom equivalence `fromOfSchemeEquiv` and counit `counitLevelHom`, and the dual equivalence of morphisms `𝔛 ⟶ ofScheme.obj S` with transition-compatible cocones.
2. **Base-reduction ideal criterion, right cancellation, and `MorphismProperty` packaging of `IsAdicHom`** (`isAdicHom_iff_ker_levelMap_comap`, `isAdicHom_iff_forall_isPullback_transition`, `isAdicHom_tfae`, `IsAdicHom.of_comp`, `IsAdicHom.morphismProperty`): equivalence of adicness with inverse-image preservation of base-reduction ideal sheaves `(levelMap (n + 1)).ker` and cartesianness of all composite transition squares, right cancellation of adic morphisms under composition, and `IsMultiplicative`, `RespectsIso`, `HasOfPostcompProperty`, and `IsStableUnderBaseChange` instances on `IsAdicHom.morphismProperty`.
3. **Constant adic thickening systems** (`IsConstant`, `isConstant_tfae`, `IsConstant.isoOfScheme`, `not_isConstant_spf_span_X`): seven-way characterization of constant systems via invertibility of one-step transitions or base reductions, vanishing of transition or base-reduction ideal sheaves, invertibility of `counitLevelHom`, isomorphism to `ofScheme.obj S`, and existence of an adic morphism into a constant system, together with `[Nontrivial R]` positive and negative witnesses.
4. **Topological invariance across levels and non-sufficiency of zeroth-level local Noetherianity** (`homeomorphTransition`, `compactSpace_X_iff`, `connectedSpace_X_iff`, `irreducibleSpace_X_iff`, `isEmpty_X_iff`, `noetherianSpace_X_iff`, `infVarMaximalIdeal`, `isLocallyNoetherian_spf_infVarMaximalIdeal_zero`, `not_isLocallyNoetherian_spf_infVarMaximalIdeal_one`, `not_isLocallyNoetherian_spf_infVarMaximalIdeal`): homeomorphisms induced by arbitrary composite transitions `𝔛.transition h`, equivalence of purely topological properties between level `n` and level `0`, and the infinite-variable formal-spectrum witness over any nontrivial Noetherian ring `k` whose zeroth level is nonempty and locally Noetherian while its first level (and hence the tower) fails to be locally Noetherian.

**Main declarations**

- `AlgebraicGeometry.AdicThickeningSystem`: `evalFunctor`, `ιNatTrans`, `transitionNatTrans`, `levelMapNatTrans`, `ofScheme_comp_evalFunctor`, `ofSchemeCompEvalFunctorIso`, `fromOfSchemeEquiv`, `counitLevelHom`, `ofSchemeEvalZeroAdjunction`, `toOfSchemeEquiv`, `isAdicHom_iff_ker_levelMap_comap`, `isAdicHom_iff_forall_isPullback_transition`, `isAdicHom_tfae`, `IsAdicHom.of_comp`, `IsAdicHom.morphismProperty`, `IsConstant`, `IsConstant.of_iso`, `IsConstant.isoOfScheme`, `isConstant_tfae`, `not_isConstant_spf_span_X`, `homeomorphTransition`, `compactSpace_X_iff`, `connectedSpace_X_iff`, `irreducibleSpace_X_iff`, `isEmpty_X_iff`, `noetherianSpace_X_iff`, `IsLocallyNoetherian.X_zero`, `IsLocallyNoetherian.noetherianSpace_X`, `infVarMaximalIdeal`, `infVarMaximalIdeal_eq_span_range_X`, `nonempty_spf_infVarMaximalIdeal_zero`, `isLocallyNoetherian_spf_infVarMaximalIdeal_zero`, `not_isLocallyNoetherian_spf_infVarMaximalIdeal_one`, `not_isLocallyNoetherian_spf_infVarMaximalIdeal`.

**Sources**: [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Fujiwara & Kato 2018](https://doi.org/10.4171/135), *Foundations of Rigid Geometry I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Coherent Formal Modules: Multi-Step Reductions, Finite Colimits, and Pullback

`PaperLib.AlgebraicGeometry.AdicThickeningSystem.CoherentModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AdicThickeningSystem/CoherentModule.lean) · 66 public theorems · 22 definitions · 1,069 lines

Without any Noetherian hypothesis on an adic thickening system `𝔛 = (X n, ι n)`, the category `CoherentFormalModule 𝔛` inherits multi-step reduction isomorphisms, additive and finite-colimit structure, and contravariant pullback from `(𝔛.X n).Modules`, together with the constant-system equivalence and formal-completion base change.

**Main declarations**

- `TauCeti.AlgebraicGeometry.FinitelyPresentedSheaf`: `pullback`, `instAdditivePullback`, `instHasFiniteColimits`.
- `TauCeti.AlgebraicGeometry.AdicThickeningSystem.CoherentFormalModule`: `evalFunctor`, `evalModulesFunctor`, `transitionIsoOfLE`, `levelMapIso`, `isFinitePresentation_zero`, `zeroObj`, `biprodTransitionIso`, `biprodObj`, `biprodBicone`, `biprodIsBilimit`, `instHasZeroObject`, `instHasBinaryBiproducts`, `instHasFiniteBiproducts`, `instHasFiniteColimits`, `instPreservesFiniteColimitsEvalModulesFunctor`, `instPreservesBinaryBiproductsEvalModulesFunctor`, `pullbackTransitionIso`, `pullback`, `instAdditivePullback`, `instPreservesFiniteColimitsPullback`, `instPreservesBinaryBiproductsPullback`, `pullbackId`, `pullbackComp`, `pullbackCongr`, `equivOfIso`, `ofSchemeFunctor`, `not_isZero_ofSchemeFunctor_trivial`, `ofSchemeEquiv`, `ofSchemeFunctorPullbackIso`.
- `AlgebraicGeometry.Scheme.formalCompletion`: `pullbackCongr_right_id`, `completionFunctorIsoOfSchemePullback`, `instPreservesFiniteColimitsCompletionFunctor`, `completionFunctorMapIso`.

**Sources**: [Fujiwara & Kato 2018](https://doi.org/10.4171/135), *Foundations of Rigid Geometry I*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*


### Symmetric Monoidal Structure and Monoidal Pullback on Coherent Formal Modules

`PaperLib.AlgebraicGeometry.AdicThickeningSystem.CoherentMonoidal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AdicThickeningSystem/CoherentMonoidal.lean) · 43 public theorems · 7 definitions · 544 lines

Without any Noetherian hypothesis on adic thickening systems `𝔛` and `𝔜`, the category `CoherentFormalModule 𝔛` carries a canonical symmetric monoidal structure given levelwise by the structure sheaf `𝟙_ (𝔛.X n).Modules` and tensor product of `𝒪_{X n}`-modules, and contravariant pullback `CoherentFormalModule.pullback f` along any morphism `f : 𝔛 ⟶ 𝔜` (not necessarily adic) is strong symmetric monoidal.

**Main declarations**

- `TauCeti.AlgebraicGeometry.AdicThickeningSystem.CoherentFormalModule`: `unitObj`, `tensorTransitionIso`, `tensorObj`, `braidingIso`, `instMonoidalCategory`, `instSymmetricCategory`, `pullbackUnitIso`, `pullbackTensorIso`, `instOplaxMonoidalPullback`, `instMonoidalPullback`, `instBraidedPullback`, `not_isZero_unitObj_ofScheme`, `not_isZero_unitObj_spf`.

**Sources**: [Fujiwara & Kato 2018](https://doi.org/10.4171/135), *Foundations of Rigid Geometry I*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*


### Scalar Multiplication and Failure of Levelwise Kernels on `Spf A`

`PaperLib.AlgebraicGeometry.AdicThickeningSystem.LevelwiseKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AdicThickeningSystem/LevelwiseKernel.lean) · 22 public theorems · 6 definitions · 424 lines

For any adic ring `A` and coherent formal module `M` on `Spf A`, each `a : A.carrier` induces a natural endomorphism `smulHom M a : M ⟶ M` acting at level `n` by `Scheme.Modules.globalSectionsSmul` through `A → A ⧸ A.ideal ^ (n + 1)`. When `A.carrier` is Noetherian, `formalizationSelfIsoUnit A` identifies the formalization of the rank-one free `A`-module `A` with `𝟙_ (CoherentFormalModule (Spf A))`, intertwining `LinearMap.lsmul` with `smulUnitHom A ϖ`.

**Main declarations**

- `AlgebraicGeometry.AdicThickeningSystem.CoherentFormalModule`:
- `smulHom`, `smulHom_app`, `smulHom_app_eq_quotient`, `smulHom_zero`, `smulHom_one`, `smulHom_add`, `smulHom_mul`, `smulHom_naturality`, `smulUnitHom`, `smulUnitHom_def`, `smulUnitHom_app`;
- `formalizationSelfIsoUnit`, `formalizationSelfIsoUnit_hom_app`, `formalizationSelfIsoUnit_inv_app`, `formalizationFunctor_map_lsmul`, `formalizationFunctor_map_lsmul_comp_formalizationSelfIsoUnit`;
- `mono_smulUnitHom`, `isZero_kernel_smulUnitHom`;
- `smulUnitHom_app_zero`, `kernelSmulUnitHomAppZeroIso`, `kernelSmulUnitHomAppZeroIso_hom`, `not_isZero_kernel_smulUnitHom_app_zero`, `not_isZero_kernel_smulUnitHom_app`;
- `mono_smulUnitHom_padicInt`, `isZero_kernel_smulUnitHom_padicInt`, `not_isZero_kernel_smulUnitHom_padicInt_app`.

**Sources**: [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Fujiwara & Kato 2018](https://doi.org/10.4171/135), *Foundations of Rigid Geometry I*


### Formal Completion Base Change, Adic Formal-Spectrum Criteria, and Affine Fiber Products

`PaperLib.AlgebraicGeometry.AdicThickeningSystem.Pullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AdicThickeningSystem/Pullback.lean) · 53 public theorems · 16 definitions · 963 lines

Canonical ambient morphisms from formal completions and affine formal spectra to constant scheme systems, the idempotence criterion for adicness, base change of formal completions, degree-one and Nakayama adicness criteria, and affine adic fiber products via completed tensor products:

1. **Canonical ambient morphism `toOfScheme` and idempotence criterion** (`AlgebraicGeometry.Scheme.formalCompletion`): canonical morphism `toOfScheme X I : X.formalCompletion I ⟶ AdicThickeningSystem.ofScheme.obj X`, naturality along `formalCompletion.map`, compatibility with `botIso`, `specIso`, and `specKerIso`, the equivalence `IsAdicHom (toOfScheme X I) ↔ (∀ n, IsIso ((X.formalCompletion I).ι n)) ↔ I ^ 2 = I`, a nontrivial disconnected idempotent witness on `Spec (ℚ × ℚ)`, and a non-idempotent witness on `Spec ℤ`.
2. **Base change of formal completions along arbitrary scheme morphisms** (`AlgebraicGeometry.Scheme.formalCompletion`): canonical isomorphism `baseChangeIso g I : Y.formalCompletion (I.comap g) ≅ pullback (toOfScheme X I) (ofScheme.map g)` intertwining `map g le_rfl` and `toOfScheme Y (I.comap g)` with `pullback.fst` and `pullback.snd`, together with the cartesian square `isPullback_map_toOfScheme`.
3. **Degree-one, Nakayama, and fiber-product theorems for `spf` and `Spf`** (`TauCeti.AlgebraicGeometry.AdicThickeningSystem`, `TauCeti.AlgebraicGeometry.Spf`): degree-one reduction `IsAdicHom (spfMap φ hφ) ↔ I.map φ ⊔ J ^ 2 = J` for arbitrary commutative rings; Nakayama collapse `IsAdicHom (Spf.map φ hφ) ↔ A.ideal.map φ = B.ideal` for bundled complete adic rings paired with the sharpness counterexample on `ℚ → ℚ × ℚ`; affine scheme base change `spfBaseChangeIso` and `isPullback_spfMap_spfToSpec`; and completed tensor product `completedTensorAdicRing A B C`, ideal collapse `tensorIdeal_eq_map_includeLeft`, and fiber product `completedTensorPullbackIso` / `isPullback_completedTensor`.

**Main declarations**

- `AlgebraicGeometry.Scheme.formalCompletion`: `toOfScheme`, `toOfScheme_def`, `toOfScheme_app`, `map_comp_toOfScheme`, `botIso_hom_eq_toOfScheme`, `congr`, `specIso_inv_toOfScheme`, `specIso_hom_spfToSpec`, `specKerIso`, `specKerIso_inv_toOfScheme`, `specKerIso_hom_spfToSpec`, `forall_isIso_ι_iff`, `isAdicHom_toOfScheme_iff_forall_isIso_ι`, `isAdicHom_toOfScheme_iff`, `isAdicHom_toOfScheme_tfae`, `prodIdempotentIdeal`, `prodIdempotentIdeal_def`, `prodIdempotentIdeal_sq`, `prodIdempotentIdeal_ne_bot`, `prodIdempotentIdealSheaf`, `prodIdempotentIdealSheaf_def`, `prodIdempotentIdealSheaf_ne_bot`, `isAdicHom_toOfScheme_prodIdempotentIdealSheaf`, `intTwoIdealSheaf`, `intTwoIdealSheaf_def`, `not_isAdicHom_toOfScheme_intTwoIdealSheaf`, `baseChangeIso`, `baseChangeIso_hom_fst`, `baseChangeIso_hom_snd`, `baseChangeIso_inv_map`, `baseChangeIso_inv_toOfScheme`, `isPullback_map_toOfScheme`.
- `TauCeti.AlgebraicGeometry.AdicThickeningSystem`: `forall_map_pow_succ_sup_pow_succ_eq_iff`, `isAdicHom_spfMap_iff_sup_sq_eq`, `isAdicHom_spfMap_of_map_eq`, `isAdicHom_spfMap_tfae`, `spfBaseChangeIso`, `spfBaseChangeIso_hom_fst`, `spfBaseChangeIso_hom_snd`, `spfBaseChangeIso_inv_spfMap`, `spfBaseChangeIso_inv_spfToSpec`, `isPullback_spfMap_spfToSpec`.
- `TauCeti.AlgebraicGeometry.Spf`: `isAdicHom_map_iff_sup_sq_eq`, `isAdicHom_map_iff_map_eq`, `isAdicHom_map_tfae`, `isAdicHom_spfMap_rat_prod_and_map_ne`, `tensorIdeal`, `tensorIdeal_def`, `tensorIdeal_fg`, `completedTensorAdicRing`, `le_comap_completedTensor_inl`, `le_comap_completedTensor_inr`, `completedTensorInlMap`, `completedTensorInrMap`, `completedTensorInlMap_def`, `completedTensorInrMap_def`, `completedTensorInlMap_app`, `completedTensorInrMap_app`, `completedTensorInlMap_comp_map`, `tensorIdeal_eq_map_includeLeft`, `completedTensorPullbackIso`, `completedTensorPullbackIso_hom_fst`, `completedTensorPullbackIso_hom_snd`, `completedTensorPullbackIso_inv_inlMap`, `completedTensorPullbackIso_inv_inrMap`, `isPullback_completedTensor`.

**Sources**: [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Fujiwara & Kato 2018](https://doi.org/10.4171/135), *Foundations of Rigid Geometry I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


