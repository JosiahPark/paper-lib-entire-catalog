# Artin Algebra

Area `PaperLib.RepresentationTheory.ArtinAlgebra` of DeepMind's PaperLib: 13 modules, 424 public theorems, 128 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlmostSplitHaradaSai/AlmostSplitSequence` | 102 | Almost-split sequences, irreducible morphisms, Auslander–Reiten duality, and Harada–Sai |
| `AuslanderReiten` | 27 | Auslander–Reiten duality and almost-split sequences over Artin algebras |
| `AuslanderTransposeNakayama/ArtinNakayamaTranspose` | 79 | Artin Algebras, Matlis Duality, Nakayama Functor, Auslander Transpose, and Almost Split Sequences |
| `DeloopingLevel/Adjunction` | 5 | Left Projective Approximations, Algebraic Suspension Adjunction, and Gélinas's Criterion |
| `DeloopingLevel/Defs` | 20 | Delooping Levels of Finitely Generated Modules, Rings, and Algebras |
| `DeloopingLevel/ExtensionByZero` | 37 | Extension by Zero and Loop Commutation for Formal Triangular One-Point Extensions |
| `DeloopingLevel/OnePointExtension` | 11 | One-Point Extensions of Finite-Dimensional Algebras and Infinite Delooping Level |
| `IgusaTodorov/Basic` | 50 | Projective-Cover Syzygies, Igusa–Todorov Witnesses, and the Auslander–Reiten Conjecture |
| `IgusaTodorov/RadicalQuotient` | 43 | Radical Quotients, Additive Generators, and Quotient Scalar Restriction |
| `IgusaTodorov/RepresentationDimension` | 13 | Generator-cogenerators, representation dimension, and Wei's Lemma |
| `IgusaTodorov/TachikawaConjecture` | 8 | Tachikawa's Second Conjecture and Self-Injective Comparison |
| `RadicalSeriesBlockCartan/ArtinBlockCartan` | 19 | Artin Algebra Block Decomposition, Symmetric Cartan Matrices, and Global Dimension |
| `RadicalSeriesBlockCartan/CellularCartanFactorization` | 10 | Quasi-Hereditary Cellular Algebras and BGG Cartan Factorization |

### Almost-split sequences, irreducible morphisms, Auslander–Reiten duality, and Harada–Sai

`PaperLib.RepresentationTheory.ArtinAlgebra.AlmostSplitHaradaSai.AlmostSplitSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArtinAlgebra/AlmostSplitHaradaSai/AlmostSplitSequence.lean) · 102 public theorems · 17 definitions · 1,454 lines

This module develops minimal almost-split morphisms (`IsLeftMinimal`, `IsRightMinimal`, `IsMinimalLeftAlmostSplit`, `IsMinimalRightAlmostSplit`), irreducible morphism factorizations along middle-term biproducts (`IsAlmostSplitSequence`, `IsAlmostSplitSequence.exists_iso_biproduct_iff_exists_isIrreducibleMorphism`), uniqueness of almost-split sequences from either end (`almostSplit_unique_upToIso_ends`), Auslander–Reiten duality in both injective-stable (`auslanderReitenFormula_tauDTr_duality`) and projective-stable (`auslanderReitenFormula_tauInv_duality`) forms together with `auslanderReitenTranslate_isZero_iff`, `auslanderReitenTranslate_indecomposable_iff`, `exists_isAlmostSplitSequence_endingIn`, and `exists_isAlmostSplitSequence_startingIn`, the radical-power Harada–Sai theorem (`haradaSai_radicalPower_nonIsoChain`, `haradaSai_radicalChain_comp_eq_zero`, `haradaSai_jacobsonRadical_pow_eq_zero_of_biproduct`, `haradaSai_finChain_comp_eq_zero`), and explicit `ZMod 4` witnesses (`zmod4_residue_isAlmostSplitSequence`, `haradaSai_zmod4_sharpness`), under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`IsLeftMinimal`, `IsRightMinimal`, `isLeftMinimal_def`, `isRightMinimal_def`, `isLeftMinimal_iff`, `isRightMinimal_iff`, `IsLeftMinimal.isIso_of_comp_eq`, `IsRightMinimal.isIso_of_comp_eq`, `isLeftMinimal_op_iff`, `isRightMinimal_op_iff`, `isLeftMinimal_unop_iff`, `isRightMinimal_unop_iff`, `isLeftMinimal_id`, `isRightMinimal_id`, `IsLeftMinimal.of_epi`, `IsRightMinimal.of_mono`, `IsLeftMinimal.comp_iso`, `IsLeftMinimal.iso_comp`, `IsRightMinimal.comp_iso`, `IsRightMinimal.iso_comp`, `isLeftMinimal_comp_iso_iff`, `isLeftMinimal_iso_comp_iff`, `isRightMinimal_comp_iso_iff`, `isRightMinimal_iso_comp_iff`, `IsMinimalLeftAlmostSplit`, `IsMinimalRightAlmostSplit`, `isMinimalLeftAlmostSplit_def`, `isMinimalRightAlmostSplit_def`, `isMinimalLeftAlmostSplit_iff`, `isMinimalRightAlmostSplit_iff`, `IsMinimalLeftAlmostSplit.isLeftMinimal`, `IsMinimalLeftAlmostSplit.isLeftAlmostSplit`, `IsMinimalRightAlmostSplit.isRightMinimal`, `IsMinimalRightAlmostSplit.isRightAlmostSplit`, `IsMinimalLeftAlmostSplit.not_isSplitMono`, `IsMinimalRightAlmostSplit.not_isSplitEpi`, `IsMinimalLeftAlmostSplit.factors`, `IsMinimalRightAlmostSplit.factors`, `IsMinimalLeftAlmostSplit.comp_iso`, `IsMinimalLeftAlmostSplit.iso_comp` …

**Literature-linked results**

- *theorem, exact match* — Irreducible-morphism characterization of middle-term summands, uniqueness and existence of almost-split sequences from either end, and the Auslander–Reiten duality formulas. (6 declarations; Auslander & Reiten 1975)
- *theorem, exact match* — Harada–Sai lemma: any composition of 2^b - 1 non-isomorphisms among indecomposable modules of length ≤ b vanishes. (3 declarations; Harada & Sai 1970)

**Sources**: [Auslander & Reiten 1975](https://doi.org/10.1080/00927877508822046), *Representation theory of Artin algebras. III. Almost split sequences*; [Harada & Sai 1970](https://doi.org/10.18910/12717), *On categories of indecomposable modules. I*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*


### Auslander–Reiten duality and almost-split sequences over Artin algebras

`PaperLib.RepresentationTheory.ArtinAlgebra.AuslanderReiten` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArtinAlgebra/AuslanderReiten.lean) · 27 public theorems · 10 definitions · 948 lines

Let `R` be a commutative Artinian ring, `ι : R ⧸ Ring.jacobson R →ₗ[R] E` an injective hull, and `A` an Artin `R`-algebra (`[Ring A] [Algebra R A] [Module.Finite R A]`). This file generalizes `TauCeti`'s Auslander–Reiten duality and existence of almost-split sequences from finite-dimensional algebras over a field to arbitrary Artin `R`-algebras via `TauCeti.MatlisDual`.

**Main declarations**

- `matlisNakayamaHomEquiv`: natural `R`-linear equivalence `(N →ₗ[A] MatlisDual R E (Module.Dual A P)) ≃ₗ[R] MatlisDual R E (P →ₗ[A] N)` with dual-basis formula `matlisNakayamaHomEquiv_apply_of_dualBasis` and naturality in `P` and `N`.
- `MatlisARTranslate`, `matlisARTranslateToNakayama`, `matlisARCocyclePairing`: the Matlis translate `D_R Tr f` and its natural cocycle pairing, with surjectivity and injective-stable kernel characterization.
- `matlisARExtEquiv`: Auslander–Reiten duality `Hom(F N, F (D_R Tr f)) ≃ₗ[R] D_R Ext¹_A(coker f, N)` with naturality.
- `exists_matlisARExt_of_functional`, `exists_matlisARFunctional`: explicit functional realization of the almost-split extension class in `Ext¹_A(coker f, D_R Tr f)`.
- `isIndecomposable_matlisARTranslate`, `not_injective_matlisARTranslate`: indecomposability and non-injectivity of `D_R Tr f` for a finite minimal projective presentation of an indecomposable non-projective module.
- `exists_isAlmostSplit_of_not_projective`, `exists_isRightAlmostSplit_fgModuleCat`: existence of almost-split sequences in `ModuleCat A` and right almost split morphisms in `FGModuleCat A`.

**Literature-linked results**

- *theorem, exact match* — Auslander–Reiten duality Hom̄(N, D Tr M) ≃ D Ext¹_A(M, N), indecomposability and non-injectivity of D Tr M, and existence of almost-split sequences over general Artin R-algebras. (5 declarations; Auslander & Reiten 1975)

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Auslander & Reiten 1975](https://doi.org/10.1080/00927877508822046), *Representation theory of Artin algebras. III. Almost split sequences*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*


### Artin Algebras, Matlis Duality, Nakayama Functor, Auslander Transpose, and Almost Split Sequences

`PaperLib.RepresentationTheory.ArtinAlgebra.AuslanderTransposeNakayama.ArtinNakayamaTranspose` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArtinAlgebra/AuslanderTransposeNakayama/ArtinNakayamaTranspose.lean) · 79 public theorems · 18 definitions · 1,352 lines

This module develops the foundational representation theory of Artin algebras under standard Lean axioms, unifying five core pillars of Auslander–Reiten theory on canonical `Mathlib`, `TauCeti`, and `PaperLib` carriers:

1. **Artin `R`-algebras and Matlis/standard contravariant duality (`ArtinAlgebraDuality`)**: An Artin `R`-algebra `A` (a ring finitely generated as a module over a commutative Artinian ring `R`) equipped with an injective envelope `ι : R ⧸ J(R) →ₗ[R] E` admits a contravariant Matlis duality `D = Hom_R(-, E)` exchanging finitely generated left and right `A`-modules. We provide canonical constructors for every finite-dimensional algebra over a field `k` (`ArtinAlgebraDuality.ofField`) and for the non-field local Artinian ring `ZMod 4` (`artinAlgebraDualityZModFour`), and prove double-dual reflexivity, Hom-space duality, endomorphism-ring anti-isomorphism, projective/injective duality, and preservation of indecomposability.
2. **Nakayama functor (`nakayamaFunctor_projToInj_equiv`)**: For an Artin `R`-algebra `A` with Matlis duality `D`, we construct the covariant Nakayama functor `ν(P) = D(Hom_A(P, A))` and its quasi-inverse `ν⁻¹(I) = Hom_{Aᵐᵒᵖ}(D(I), A)`, prove functoriality, full faithfulness on finitely generated projectives, unit/counit isomorphisms `ν⁻¹(ν(P)) ≃ₗ[A] P` and `ν(ν⁻¹(I)) ≃ₗ[A] I`, preservation of indecomposability, and the Nakayama Hom adjunction `D Hom_A(P, N) ≃ₗ Hom_A(N, ν(P))` over fields.
3. **Auslander transpose and Auslander–Reiten translate (`auslanderTranspose_nonproj_duality`)**: From a minimal projective presentation `P₁ → P₀ → M → 0`, we establish the vanishing, uniqueness up to isomorphism, indecomposability, non-injectivity, double-transpose recovery `Tr(Tr M) ≃ M`, and bijective correspondence on isomorphism classes between indecomposable non-projective and indecomposable non-injective finitely generated modules induced by `τ = D ∘ Tr`.
4. **Almost split short exact sequences (`AlmostSplitShortExact`, `almostSplit_uniqueness_upToIso`)**: We define `AlmostSplitShortExact` for short complexes in a preadditive category, establish non-splitness, indecomposability and local endomorphism rings of both end terms, irreducibility of both structural morphisms, local-endomorphism-ring one-sided criteria, duality and equivalence transport, two-sided sharp uniqueness up to short-exact isomorphism determined by either end term (`almostSplit_uniqueness_upToIso`), and existence over finite-dimensional `k`-algebras.
5. **Concrete non-vacuity witnesses**: We exhibit concrete witnesses of `ArtinAlgebraDuality` on `DualNumber k` and `ZMod 4`, of `AlmostSplitShortExact` on `0 → ℤ/2ℤ → ℤ/4ℤ → ℤ/2ℤ → 0` and `0 → k → k[ε]/(ε²) → k → 0`, and of `τ` on the simple non-projective module `k` over `DualNumber k`.

**Public declarations** (extracted from source; the module docstring lists none)

`ArtinAlgebraDuality`, `exists_duality`, `ofField`, `ofField_envelopeMap_mk`, `ext`, `moduleInjective_cogenerator`, `isFiniteLength_cogenerator`, `isArtinianRing_algebra`, `isArtinianRing_algebra_op`, `finite_dual`, `finite_dual_op`, `evalEquiv`, `evalEquiv_apply`, `evalEquivOp`, `evalEquivOp_apply`, `evalEquiv_naturality`, `evalEquivOp_naturality`, `dualHomEquiv`, `dualHomEquiv_apply`, `dualHomEquivOp`, `dualHomEquivOp_apply`, `endRingEquiv`, `endRingEquivOp`, `injective_dual_iff_projective`, `injective_dual_op_iff_projective`, `projective_dual_iff_injective`, `projective_dual_op_iff_injective`, `isIndecomposableModule_dual_iff`, `isIndecomposableModule_dual_op_iff`, `subsingleton_dual_iff`, `subsingleton_dual_op_iff`, `nakayamaMap`, `nakayamaMap_apply`, `nakayamaMap_id`, `nakayamaMap_comp`, `nakayamaMap_zero`, `nakayamaMap_add`, `nakayamaInvMap`, `nakayamaInvMap_apply`, `nakayamaInvMap_id` …

**Literature-linked results**

- *theorem, exact match* — Projective–injective equivalence of the Nakayama functor and non-projective stable duality of the Auslander transpose Tr. (4 declarations; Auslander, Reiten & Smalø 1995)

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*


### Left Projective Approximations, Algebraic Suspension Adjunction, and Gélinas's Criterion

`PaperLib.RepresentationTheory.ArtinAlgebra.DeloopingLevel.Adjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArtinAlgebra/DeloopingLevel/Adjunction.lean) · 5 public theorems · 16 definitions · 749 lines

Over a two-sided Noetherian ring `A` (`[IsNoetherianRing A] [IsNoetherianRing Aᵐᵒᵖ]`), the loop (syzygy) endofunctor `Ω = stableModuleLoop A` on `stableModuleCategory A` is rarely an equivalence when `A` is not self-injective, yet it always admits an additive **left adjoint** `Σ = PaperLib.FGModuleCat.stableModuleSuspension A` (Gélinas, *The depth, the delooping level and the finitistic dimension*, Adv. Math. **394** (2022), 108052, Section 1). Specifically, for any finitely generated right `A`-module `X`, its dual `Hom_A(X, A_A)` is a finitely generated left `A`-module because `A` is left Noetherian; choosing finite left `A`-generators `φ₁, …, φᵣ` yields a **left projective approximation** `ι_X : X ⟶ A^r` (i.e. `(CategoryTheory.isProjective _).IsLeftApproximation ι_X`), whose cokernel `C_X = coker(ι_X)` represents `Σ [X]` in `stableModuleCategory A` with a canonical Hom-bijection `Hom([C_X], Z) ≃ Hom([X], Ω Z)` natural in `Z`.

**Main definitions**

- `PaperLib.CategoryTheory.Adjunction.retractRightLeft`: for any adjunction `L ⊣ R`, a retract of `R.obj W` factors through the unit `adj.unit.app Z : Z ⟶ R.obj (L.obj Z)`.
- `PaperLib.FGModuleCat.stableModuleSuspension`, `PaperLib.FGModuleCat.stableModuleSuspensionAdjunction`, `PaperLib.FGModuleCat.instAdditiveStableModuleSuspension`: the additive algebraic suspension functor `Σ : stableModuleCategory A ⥤ stableModuleCategory A` and the adjunction `Σ ⊣ Ω`.
- `PaperLib.FGModuleCat.stableModuleSuspensionObjIso`, `PaperLib.FGModuleCat.loopSuspensionObjIso`, `PaperLib.FGModuleCat.loopSuspensionObjIsoRange`: for any left projective approximation sequence `X --ι--> Q --π--> C --> 0`, canonical stable isomorphisms `Σ [X] ≅ [C]` and `Ω Σ [X] ≅ [im ι]`.

**Main results**

- `PaperLib.CategoryTheory.Adjunction.nonempty_retract_obj_right_iff`: for any adjunction `L ⊣ R`, `Z` is a retract of `R.obj W` for some `W` if and only if `Z` is a retract of `R.obj (L.obj Z)`.
- `PaperLib.FGModuleCat.isLeftApproximation_isProjective_of_regular`: reduction of the left projective approximation property `(CategoryTheory.isProjective _).IsLeftApproximation ι` in `FGModuleCat Aᵐᵒᵖ` to morphisms into the rank-one regular module `FGModuleCat.of Aᵐᵒᵖ Aᵐᵒᵖ`.
- `PaperLib.FGModuleCat.exists_leftProjectiveApproximation`: over a left Noetherian ring `A`, every finitely generated right `A`-module admits a left projective approximation into a finite free module.
- `PaperLib.FGModuleCat.deloopingLevel_le_natCast_iff_retract_loop_suspension`, `PaperLib.FGModuleCat.deloopingLevel_eq_zero_iff_retract_loop_suspension`: Gélinas's Theorem 1.10 characterizing `dell M ≤ n` (and `dell M = 0`) by a single canonical unit retract.

**Literature-linked results**

- *theorem, exact match* — Algebraic suspension functor Σ on the stable module category and its canonical adjunction Σ ⊣ Ω with the syzygy loop endofunctor. (3 declarations; Gélinas 2021; Auslander, Reiten & Smalø 1995)
- *theorem, exact match* — Existence of left projective approximations over two-sided Noetherian rings and Gélinas's criterion characterizing dell(M) ≤ n via Ω^n M being a stable retract of Ω^{n+1} Σ^{n+1} Ω^n M. (3 declarations; Gélinas 2021)

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Gélinas 2021](https://doi.org/10.1016/j.aim.2021.108052), *The depth, the delooping level and the finitistic dimension*


### Delooping Levels of Finitely Generated Modules, Rings, and Algebras

`PaperLib.RepresentationTheory.ArtinAlgebra.DeloopingLevel.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArtinAlgebra/DeloopingLevel/Defs.lean) · 20 public theorems · 8 definitions · 422 lines

For a right Noetherian ring `A` and a finitely generated right `A`-module `M : FGModuleCat Aᵐᵒᵖ`, Vincent Gélinas (*The depth, the delooping level and the finitistic dimension*, Adv. Math. **394** (2022), 108052) introduced the **delooping level** `dell M ∈ ℕ∞` as the least natural number `n` such that the `n`-th syzygy `Ω^n M` is a direct summand, up to projective summands, of `Ω^(n + 1) N` for some finitely generated right `A`-module `N` (equivalently, `Ω^n [M]` is a categorical retract of `Ω^(n + 1) [N]` in the projective stable module category `stmod-A`), and defined the delooping level `dell A` of `A` as the supremum of `dell S` over all finitely generated simple right `A`-modules `S`.

**Main definitions**

- `PaperLib.CategoryTheory.Functor.iterAddObj`: object-level additivity `(iter F (m + n)).obj X ≅ (iter F n).obj ((iter F m).obj X)` for `Functor.iter`.
- `PaperLib.CategoryTheory.Adjunction.iter`: `n`-fold iterated adjunction `iter L n ⊣ iter R n` induced by `L ⊣ R`.
- `PaperLib.CategoryTheory.Retract.congrIso`: transport of categorical retracts along object isomorphisms.
- `PaperLib.FGModuleCat.deloopingLevel`: the delooping level `dell M : ℕ∞` of `M : FGModuleCat Aᵐᵒᵖ` over a right Noetherian ring `A`.
- `PaperLib.FGModuleCat.retractIterateStableModuleLoopOfLe`: upward persistence of stable syzygy retract witnesses from level `k` to any `m ≥ k`.
- `PaperLib.Ring.deloopingLevel`: the delooping level `dell A : ℕ∞` of a right Noetherian ring.
- `PaperLib.Algebra.moduleDeloopingLevel`, `PaperLib.Algebra.deloopingLevel`: delooping levels over finite-dimensional `k`-algebras without an explicit Noetherian typeclass binder.

**Main results**

- `PaperLib.FiniteDimensional.isNoetherianRing_left`, `PaperLib.FiniteDimensional.isNoetherianRing_op`: left and right Noetherianity of any finite-dimensional algebra over a field.
- `PaperLib.FGModuleCat.nonempty_retract_iterate_stableModuleLoop_of_le`: propositional upward persistence of stable syzygy retract witnesses from level `k` to any `m ≥ k`.
- `PaperLib.FGModuleCat.deloopingLevel_le_natCast_iff`, `PaperLib.FGModuleCat.deloopingLevel_eq_zero_iff`, `PaperLib.FGModuleCat.deloopingLevel_eq_top_iff`: sharp characterizations of `dell M ≤ n`, `dell M = 0`, and `dell M = ⊤`.
- `PaperLib.FGModuleCat.deloopingLevel_eq_of_stableIso`, `PaperLib.FGModuleCat.deloopingLevel_eq_zero_of_projective`, `PaperLib.FGModuleCat.deloopingLevel_eq_zero_of_stableLoop_iso`: stable-isomorphism invariance and vanishing criteria for `PaperLib.FGModuleCat.deloopingLevel`.
- `PaperLib.Ring.le_deloopingLevel_of_isSimpleModule`, `PaperLib.Ring.deloopingLevel_eq_top_of_exists_isSimpleModule`, `PaperLib.Ring.deloopingLevel_eq_zero_of_divisionRing`: simple-module lower bounds and evaluation `dell D = 0` on division rings.
- `PaperLib.Algebra.moduleDeloopingLevel_eq`, `PaperLib.Algebra.deloopingLevel_eq`, `PaperLib.Algebra.le_deloopingLevel_of_isSimpleModule`, `PaperLib.Algebra.deloopingLevel_eq_top_of_exists_isSimpleModule`: algebra-level agreement and simple-module bounds.

**Literature-linked results**

- *theorem, exact match* — Gélinas delooping level dell(M) ∈ ℕ∞ for finitely generated right modules, supremum over simple modules for rings, and algebra delooping level. (4 declarations; Gélinas 2021)
- *theorem, exact match* — Stable-isomorphism invariance of delooping level, vanishing on projective modules and division rings, and lower bound by simple modules. (6 declarations; Gélinas 2021)

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Gélinas 2021](https://doi.org/10.1016/j.aim.2021.108052), *The depth, the delooping level and the finitistic dimension*


### Extension by Zero and Loop Commutation for Formal Triangular One-Point Extensions

`PaperLib.RepresentationTheory.ArtinAlgebra.DeloopingLevel.ExtensionByZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArtinAlgebra/DeloopingLevel/ExtensionByZero.lean) · 37 public theorems · 11 definitions · 954 lines

Given a field `k`, a finite-dimensional `k`-algebra `A`, and a finitely generated right `A`-module `M` (viewed as a `(k, A)`-bimodule via the central `k`-action), this module develops the `k`-algebra structure on `FormalTriangular A B M` and the extension-by-zero functor on the one-point extension $$B = T(k, A, M) = \begin{pmatrix} k & M \\ 0 & A \end{pmatrix}.$$

**Main definitions**

- `PaperLib.FormalTriangular.instModule`, `PaperLib.FormalTriangular.instAlgebra`, `PaperLib.FormalTriangular.linearEquivProd`: `k`-module and `k`-algebra structures on `FormalTriangular A B M` and the `k`-linear isomorphism `FormalTriangular A B M ≃ₗ[k] A × M × B`.
- `PaperLib.FormalTriangular.ExtByZero`, `PaperLib.FormalTriangular.inrOpAddHom`, `PaperLib.FormalTriangular.extByZero`, `PaperLib.FormalTriangular.RowOneMod`, `PaperLib.FormalTriangular.regularDecompLinearEquiv`: extension-by-zero and corner-projective carriers, the extension-by-zero functor, and the regular Peirce splitting.
- `PaperLib.FormalTriangular.stableExtByZero`, `PaperLib.FormalTriangular.stableExtByZeroLoopIso`, `PaperLib.FormalTriangular.iterateStableExtByZeroLoopIso`: stable extension-by-zero functor and commutation isomorphisms with `stableModuleLoop` and its iterates.

**Main results**

- `PaperLib.FormalTriangular.instModuleFinite`, `PaperLib.FormalTriangular.finrank_eq`, `PaperLib.FormalTriangular.finiteDimensional_bimodule`, `PaperLib.FormalTriangular.instFiniteDimensionalOnePoint`, `PaperLib.FormalTriangular.instIsNoetherianRingOnePoint`, `PaperLib.FormalTriangular.instIsNoetherianRingOnePointOp`: finite-dimensionality, rank additivity `finrank k T(A, B, M) = finrank k A + finrank k M + finrank k B`, and two-sided Noetherianity of the one-point extension `FormalTriangular k A M`.
- `PaperLib.FormalTriangular.moduleFinite_rowOneMod`, `PaperLib.FormalTriangular.moduleProjective_rowOneMod`, `PaperLib.FormalTriangular.extByZero_projective`, `PaperLib.FormalTriangular.extByZero_shortExact`: finiteness and projectivity of the corner summand, projective preservation, and exactness of extension by zero.
- `PaperLib.FormalTriangular.instFullStableExtByZero`, `PaperLib.FormalTriangular.instFaithfulStableExtByZero`: full faithfulness of stable extension by zero.

**Literature-linked results**

- *theorem, exact match* — One-point extension algebra T(k, A, M), extension-by-zero functor on modules and stable categories, and commutation isomorphisms with iterated syzygy loops Ω^n. (6 declarations; Assem, Simson & Skowroński 2006; Auslander, Reiten & Smalø 1995; Gélinas 2021)
- *theorem, exact match* — Exactness and projective preservation of extension by zero, ensuring descent to a fully faithful functor on stable module categories. (3 declarations; Assem, Simson & Skowroński 2006; Gélinas 2021)

**Sources**: Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Gélinas 2021](https://doi.org/10.1016/j.aim.2021.108052), *The depth, the delooping level and the finitistic dimension*


### One-Point Extensions of Finite-Dimensional Algebras and Infinite Delooping Level

`PaperLib.RepresentationTheory.ArtinAlgebra.DeloopingLevel.OnePointExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArtinAlgebra/DeloopingLevel/OnePointExtension.lean) · 11 public theorems · 8 definitions · 868 lines

Given a field `k`, a finite-dimensional `k`-algebra `A`, and a finitely generated right `A`-module `M` (viewed as a `(k, A)`-bimodule via the central `k`-action), the **one-point extension** of `A` by `M` is the formal `2 × 2` upper-triangular matrix algebra $$B = T(k, A, M) = \begin{pmatrix} k & M \\ 0 & A \end{pmatrix}.$$ Following Vincent Gélinas (*The depth, the delooping level and the finitistic dimension*, Adv. Math. **394** (2022), 108052, Section 3), one-point extensions convert module-level delooping obstructions over `A` into algebra-level delooping obstructions over `B`:

1. The top-left projection `fstHom : B →+* k` defines a simple right `B`-module `PaperLib.FormalTriangular.cornerSimple` with projective presentation `0 ⟶ extByZero M ⟶ e₁ B ⟶ cornerSimple ⟶ 0`, giving `Ω_B [cornerSimple] ≅ stableExtByZero [M]` and `Ω_B^n [cornerSimple] ≅ stableExtByZero (Ω_A^(n - 1) [M])` for `n ≥ 1`.
2. Every first syzygy `Ω_B [X]` in `stableModuleCategory B` lies in the essential image of `PaperLib.FormalTriangular.stableExtByZero`: presenting `X` by `(e₁ B)^r ⊕ (e₂ B)^d ↠ X` where `(e₁ B)^r` maps onto `X e₁` along a `k`-basis forces `K e₁ = 0` on the kernel `K`.
3. Hence `dell_A M ≤ dell_B cornerSimple`; whenever `dell_A M = ⊤`, both `dell_B cornerSimple = ⊤` and `dell B = ⊤` hold, producing a finite-dimensional `k`-algebra of infinite delooping level.

**Main definitions**

- `PaperLib.FormalTriangular.CornerSimple`, `PaperLib.FormalTriangular.cornerSimple`: the corner simple right `FormalTriangular k A M`-module carrier and its `FGModuleCat` object.
- `PaperLib.FormalTriangular.stableLoopCornerSimpleIso`, `PaperLib.FormalTriangular.iterateStableLoopCornerSimpleIso`: canonical isomorphisms identifying the first and iterated syzygies of `cornerSimple` with `stableExtByZero` applied to syzygies of `M`.

**Main results**

- `PaperLib.FormalTriangular.instIsSimpleModuleCornerSimple`, `PaperLib.FormalTriangular.instIsSimpleModuleCornerSimpleObj`: simplicity of the corner module.
- `PaperLib.FormalTriangular.exists_stableLoop_iso_stableExtByZero`: realization of every first syzygy `Ω_B [X]` in the essential image of `PaperLib.FormalTriangular.stableExtByZero`.
- `PaperLib.FormalTriangular.deloopingLevel_le_cornerSimple`, `PaperLib.FormalTriangular.moduleDeloopingLevel_le_cornerSimple`, `PaperLib.FormalTriangular.cornerSimple_moduleDeloopingLevel_eq_top_of_module`, `PaperLib.FormalTriangular.deloopingLevel_eq_top_of_module`, `PaperLib.FormalTriangular.ringDeloopingLevel_eq_top_of_module`, `PaperLib.Algebra.exists_finiteDimensional_deloopingLevel_eq_top`: passage from infinite module delooping level to infinite algebra delooping level via one-point extension.

**Literature-linked results**

- *theorem, exact match* — Corner simple module S_0 of a one-point extension T(k, A, M) and stable syzygy identification Ω(S_0) ≃ ExtByZero(M). (4 declarations; Gélinas 2021; Assem, Simson & Skowroński 2006)
- *theorem, exact match* — Gélinas's one-point extension theorem: dell(M) ≤ dell(S_0) in T(k, A, M), yielding finite-dimensional algebras of infinite delooping level. (4 declarations; Gélinas 2021)

**Sources**: Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Gélinas 2021](https://doi.org/10.1016/j.aim.2021.108052), *The depth, the delooping level and the finitistic dimension*


### Projective-Cover Syzygies, Igusa–Todorov Witnesses, and the Auslander–Reiten Conjecture

`PaperLib.RepresentationTheory.ArtinAlgebra.IgusaTodorov.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArtinAlgebra/IgusaTodorov/Basic.lean) · 50 public theorems · 21 definitions · 1,334 lines

Foundational definitions and basic invariance properties for Igusa–Todorov algebras and the Auslander–Reiten conjecture over semiprimary and Artinian rings, proved unconditionally under standard Lean axioms:

1. **Projective-cover syzygies** (`PaperLib.ModuleCat.syzygyCover`, `PaperLib.ModuleCat.syzygy`, `PaperLib.ModuleCat.syzygyShortComplex`, `PaperLib.ModuleCat.syzygyPow`): over a semiprimary ring `A`, every module `M : ModuleCat.{u} A` has a chosen projective cover `syzygyCoverHom M` with kernel `syzygy M` (`Ω M`), well-defined up to isomorphism, preserving finite generation over Noetherian rings, and commuting with finite biproducts up to isomorphism; finite direct sums of projective covers are projective covers of the direct sums (`PaperLib.ModuleCat.isProjectiveCover_pi`, `PaperLib.ModuleCat.isProjectiveCover_biproduct`, `PaperLib.ModuleCat.isProjectiveCover_biprod`).
2. **Nonprojective support cardinality** (`PaperLib.ModuleCat.NonprojectiveIndec`, `PaperLib.ModuleCat.nonprojectiveSupportCard`): the number `t(V)` of isomorphism classes of nonprojective indecomposable direct summands in `TauCeti.additiveClosure V`, together with projective-adjunction invariance and Krull–Schmidt basic nonprojective decomposition over left Artinian rings.
3. **Igusa–Todorov witnesses and algebras** (`PaperLib.Algebra.IsIgusaTodorovWitness`, `PaperLib.Algebra.IsNIgusaTodorov`, `PaperLib.Algebra.IsIgusaTodorov`): Wei's syzygy presentation condition on `ModuleCat.{u} A`, with adjunction of `A` and upward monotonicity in `n`.
4. **Left orthogonal and the Auslander–Reiten conjecture** (`PaperLib.ModuleCat.IsLeftOrthogonalToSelf`, `PaperLib.ModuleCat.IsSelfOrthogonal`, `PaperLib.ModuleCat.IsGenerator`, `PaperLib.Algebra.AuslanderReitenConjectureFor`, `PaperLib.Algebra.AuslanderReitenConjecture`): canonical statement of the Auslander–Reiten conjecture for rings and Artin algebras, with its left orthogonal and self-orthogonal generator characterizations.

**Main definitions**

- `PaperLib.ModuleCat.syzygyCover`, `PaperLib.ModuleCat.syzygyCoverHom`, `PaperLib.ModuleCat.syzygy`, `PaperLib.ModuleCat.syzygyIncl`, `PaperLib.ModuleCat.syzygyShortComplex`, `PaperLib.ModuleCat.syzygyPow`: chosen projective covers and iterated syzygies over semiprimary rings.
- `PaperLib.ModuleCat.NonprojectiveIndec`, `PaperLib.ModuleCat.nonprojectiveSupportCard`: finitely generated nonprojective indecomposable modules and the nonprojective support cardinality `t(V)` counting isomorphism classes in `TauCeti.additiveClosure V`.
- `PaperLib.Algebra.IsIgusaTodorovWitness`, `PaperLib.Algebra.IsNIgusaTodorov`, `PaperLib.Algebra.IsIgusaTodorov`: `n`-Igusa–Todorov witnesses and (`n`-)Igusa–Todorov rings.
- `PaperLib.ModuleCat.IsLeftOrthogonalToSelf`, `PaperLib.ModuleCat.IsSelfOrthogonal`, `PaperLib.ModuleCat.IsGenerator`, `PaperLib.Algebra.AuslanderReitenConjectureFor`, `PaperLib.Algebra.AuslanderReitenConjecture`: the left orthogonal `${}^\perp A$`, self-orthogonal modules, generators, and the Auslander–Reiten conjecture.

**Main results**

- `PaperLib.ModuleCat.isProjectiveCover_pi`, `PaperLib.ModuleCat.isProjectiveCover_biproduct`, `PaperLib.ModuleCat.isProjectiveCover_biprod`: finite products and biproducts of projective covers are projective covers.
- `PaperLib.ModuleCat.nonempty_iso_syzygy_of_isProjectiveCover`, `PaperLib.ModuleCat.nonempty_iso_syzygy_of_iso`, `PaperLib.ModuleCat.nonempty_iso_syzygy_biprod`, `PaperLib.ModuleCat.nonempty_iso_syzygy_biproduct`, `PaperLib.ModuleCat.additiveClosure_syzygy_of_additiveClosure`: uniqueness up to isomorphism and additivity of projective-cover syzygies.
- `PaperLib.ModuleCat.nonprojectiveSupportCard_biprod_of_projective`, `PaperLib.ModuleCat.exists_basic_nonprojective_decomposition`: projective-adjunction invariance of `t(V)` and Krull–Schmidt basic nonprojective decomposition of `add V`.
- `PaperLib.Algebra.IsIgusaTodorovWitness.biprod_self`, `PaperLib.Algebra.IsIgusaTodorovWitness.mono_nat`: adjunction of `A` and monotonicity in `n` for Igusa–Todorov witnesses.
- `PaperLib.ModuleCat.isGenerator_iff_forall_projective`, `PaperLib.Algebra.auslanderReitenConjectureFor_iff_leftOrthogonal`, `PaperLib.Algebra.auslanderReitenConjectureFor_iff_selfOrthogonal_generator`: generator characterization and left-orthogonal / self-orthogonal generator reformulations of `ARC`.

**Literature-linked results**

- *theorem, exact match* — Equivalent reformulations of the Auslander-Reiten conjecture in terms of self-orthogonal generators and projective-ext vanishing. (2 declarations; Auslander & Reiten 1975; Auslander, Reiten & Smalø 1995)

**Sources**: [Igusa & Todorov 2005](https://doi.org/10.1090/fic/045/15), *On the finitistic global dimension conjecture for Artin algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Auslander & Reiten 1975](https://doi.org/10.1090/s0002-9939-1975-0389977-6), *On a Generalized Version of the Nakayama Conjecture*; [Huard & Lanzilotta 2012](https://doi.org/10.1007/s10468-011-9330-2), *Self-injective Right Artinian Rings and Igusa Todorov Functions*; [Lanzilotta & Mata 2017](https://doi.org/10.1016/j.jpaa.2017.03.012), *Igusa–Todorov functions for Artin algebras*; [Wei 2009](https://doi.org/10.1016/j.aim.2009.07.008), *Finitistic dimension and Igusa–Todorov algebras*


### Radical Quotients, Additive Generators, and Quotient Scalar Restriction

`PaperLib.RepresentationTheory.ArtinAlgebra.IgusaTodorov.RadicalQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArtinAlgebra/IgusaTodorov/RadicalQuotient.lean) · 43 public theorems · 2 definitions · 656 lines

Foundational infrastructure in standard Lean axioms for radical quotients of Artin algebras, Jacobson radicals of modules over semiprimary rings, additive generators of finitely generated module categories, and scalar restriction along quotient homomorphisms `A →+* A ⧸ I`.

**Main definitions**

- `PaperLib.ModuleCat.IsAdditiveGenerator`: predicate for a finitely generated `C`-module `V` whose additive closure contains every finitely generated `C`-module.
- `PaperLib.ModuleCat.restrictQuotient`: scalar restriction functor `ModuleCat (A ⧸ I) ⥤ ModuleCat A` along `Ideal.Quotient.mk I` for a two-sided ideal `I`.

**Main results**

- **Radical quotients of Artin algebras**:
- `PaperLib.Ring.isTwoSided_jacobson_pow`: powers `Ring.jacobson A ^ m` are two-sided ideals.
- `PaperLib.Ideal.finite_quotient_of_finite`, `PaperLib.Ring.finite_quotient_jacobson_pow`: quotients of a finite `R`-algebra by a two-sided ideal (in particular `Ring.jacobson A ^ m`) are finitely generated over `R`.
- `PaperLib.Ideal.isArtinianRing_quotient`, `PaperLib.Ring.isArtinianRing_quotient_jacobson_pow`: quotients of Artinian rings (and of Artin algebras by `Ring.jacobson A ^ m`) are Artinian.
- **Jacobson radical and annihilation over semiprimary rings**:
- `PaperLib.Module.jacobson_eq_smul_top`: over a semiprimary ring `A`, `Module.jacobson A M = Ring.jacobson A • (⊤ : Submodule A M)` for every `A`-module `M`.
- `PaperLib.IsProjectiveCover.ker_le_jacobson_smul_top`: the kernel of a projective cover over a semiprimary ring lies in `Ring.jacobson A • ⊤`.
- `PaperLib.Ideal.le_annihilator_iff_smul_top_eq_bot`, `PaperLib.Ideal.smul_top_eq_bot_iff_forall_smul_eq_zero`, `PaperLib.Ideal.pow_two_mul_smul_eq_bot`, `PaperLib.Ideal.pow_two_mul_forall_smul_eq_zero`, `PaperLib.Ideal.pow_smul_top_smul_eq_bot`, `PaperLib.Ideal.le_annihilator_quotient_smul_top`, `PaperLib.IsProjectiveCover.pow_two_mul_smul_top_ker_eq_bot`, `PaperLib.IsProjectiveCover.pow_le_annihilator_pow_smul_ker`: submodule action and annihilation identities when `I ^ (2 * m + 1) = ⊥` and `X ≤ I • ⊤`.
- **Additive generators and representation-finiteness**:
- `PaperLib.ModuleCat.isAdditiveGenerator_iff`, `PaperLib.ModuleCat.IsAdditiveGenerator.of_iso`, `PaperLib.ModuleCat.isAdditiveGenerator_congr`: characterization and isomorphism invariance.
- `PaperLib.IsRepresentationFinite.exists_isAdditiveGenerator`: every representation-finite Artinian ring admits an additive generator.
- `PaperLib.Ring.isRepresentationFinite_of_isSemisimpleRing`, `PaperLib.Ring.isSemisimpleRing_quotient_jacobson_pow_one`, `PaperLib.Ring.isRepresentationFinite_quotient_jacobson_pow_one`, `PaperLib.ModuleCat.isAdditiveGenerator_self_of_isSemisimpleRing`: semisimple rings (in particular `A ⧸ Ring.jacobson A ^ 1` over a semiprimary ring) are representation-finite with `C` itself as an additive generator.
- **Scalar restriction along `A →+* A ⧸ I`**:
- `PaperLib.CategoryTheory.Functor.additiveClosure_map`: additive functors between preadditive categories with finite biproducts preserve additive closures.
- `PaperLib.ModuleCat.shortExact_map_restrictQuotient`, `PaperLib.ModuleCat.finite_restrictQuotient_obj_iff`, `PaperLib.ModuleCat.additiveClosure_restrictQuotient_obj`: exact, faithful, full, and additive scalar restriction along `Ideal.Quotient.mk I`, preserving and reflecting finite generation and preserving additive closures.
- `PaperLib.ModuleCat.exists_iso_restrictQuotient_of_le_annihilator`, `PaperLib.ModuleCat.exists_iso_restrictQuotient_of_smul_eq_bot`, `PaperLib.ModuleCat.additiveClosure_restrictQuotient_of_isAdditiveGenerator`: every finitely generated `A`-module annihilated by `I` descends to a finitely generated `(A ⧸ I)`-module and lies in the additive closure of the restriction of any additive generator of `A ⧸ I`.

**Literature-linked results**

- *theorem, exact match* — Semisimplicity and representation finiteness of A/rad(A) for Artinian rings and additive-closure descent for quotient annihilated modules. (3 declarations; Auslander, Reiten & Smalø 1995; Assem, Simson & Skowroński 2006; Jacobson 1956)

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*; [Igusa & Todorov 2005](https://doi.org/10.1090/fic/045/15), *On the finitistic global dimension conjecture for Artin algebras*


### Generator-cogenerators, representation dimension, and Wei's Lemma

`PaperLib.RepresentationTheory.ArtinAlgebra.IgusaTodorov.RepresentationDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArtinAlgebra/IgusaTodorov/RepresentationDimension.lean) · 13 public theorems · 5 definitions · 649 lines

Let `A` be a ring (in particular an Artin algebra over a commutative Artinian ring `R`). A finitely generated left `A`-module `G` is a **generator-cogenerator** (`PaperLib.ModuleCat.IsGeneratorCogenerator G`) when every finitely generated indecomposable projective module and every finitely generated indecomposable injective module lies in `TauCeti.additiveClosure G`. Auslander's **representation dimension** `PaperLib.Algebra.representationDimension A` is the infimum of the global dimensions of `(Module.End A G)ᵐᵒᵖ` over all generator-cogenerators `G`.

**Main definitions**

- `PaperLib.ModuleCat.IsGeneratorCogenerator`: predicate characterizing finitely generated generator-cogenerator `A`-modules, with `PaperLib.ModuleCat.isGeneratorCogenerator_iff` and `PaperLib.ModuleCat.IsGeneratorCogenerator.finite`.
- `PaperLib.Algebra.representationDimension`: representation dimension of a ring `A`, with `PaperLib.Algebra.representationDimension_def`.

**Main results**

- `PaperLib.ModuleCat.IsGeneratorCogenerator.congr`, `PaperLib.ModuleCat.isGeneratorCogenerator_congr_iff`: invariance of generator-cogenerators under module isomorphism.
- `PaperLib.ModuleCat.IsGeneratorCogenerator.additiveClosure_of_projective`, `PaperLib.ModuleCat.IsGeneratorCogenerator.additiveClosure_of_injective`, `PaperLib.ModuleCat.IsGeneratorCogenerator.additiveClosure_self`: over a left Artinian ring, all finitely generated projective and injective modules (in particular `ModuleCat.of A A`) lie in `TauCeti.additiveClosure G`.
- `PaperLib.ModuleCat.IsGeneratorCogenerator.exists_mono`: over an Artin algebra, every finitely generated module embeds into an object of `TauCeti.additiveClosure G`.
- `PaperLib.ModuleCat.exists_isGeneratorCogenerator`: existence of a generator-cogenerator over any Artin algebra.
- `PaperLib.Algebra.representationDimension_le_of_isGeneratorCogenerator`, `PaperLib.Algebra.exists_isGeneratorCogenerator_globalDimension_le`: upper bound and attainment of representation dimension over Artin algebras.
- `PaperLib.ModuleCat.IsGeneratorCogenerator.exists_shortExact_additiveClosure`: Wei's Lemma 2.1 for generator-cogenerators with `gl.dim (End_A G)ᵐᵒᵖ ≤ 3`.

**Literature-linked results**

- *theorem, exact match* — Existence of generator-cogenerators, upper bound on repdim(A) via End_A(M), and Wei's homological lemma bounding repdim. (4 declarations; Wei 2009; Igusa & Todorov 2005; Auslander, Reiten & Smalø 1995)

**Sources**: [Wei 2009](https://doi.org/10.1016/j.aim.2009.07.008), *Finitistic dimension and Igusa–Todorov algebras*; [Igusa & Todorov 2005](https://doi.org/10.1090/fic/045/15), *On the finitistic global dimension conjecture for Artin algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*


### Tachikawa's Second Conjecture and Self-Injective Comparison

`PaperLib.RepresentationTheory.ArtinAlgebra.IgusaTodorov.TachikawaConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArtinAlgebra/IgusaTodorov/TachikawaConjecture.lean) · 8 public theorems · 2 definitions · 239 lines

This module formulates **Tachikawa's second conjecture** for rings and self-injective Artin algebras, together with its comparison to `PaperLib.Algebra.AuslanderReitenConjectureFor`, a semisimple base case, and quasi-Frobenius dual number properties.

**Main definitions**

- `PaperLib.Algebra.TachikawaSecondConjectureFor`: predicate asserting that every finitely generated self-orthogonal left `A`-module `M` ($\mathrm{Ext}_A^i(M, M) = 0$ for all $i > 0$) is projective, with `PaperLib.Algebra.tachikawaSecondConjectureFor_iff`.
- `PaperLib.Algebra.TachikawaSecondConjecture`: global conjecture asserting `PaperLib.Algebra.TachikawaSecondConjectureFor A` for every two-sided self-injective Artin `R`-algebra `A` over a commutative Artinian ring `R`, with `PaperLib.Algebra.tachikawaSecondConjecture_iff`.

**Main results**

- `PaperLib.Algebra.auslanderReitenConjectureFor_of_tachikawaSecondConjectureFor`: over any ring `A`, Tachikawa's second conjecture implies the Auslander–Reiten conjecture.
- `PaperLib.Algebra.auslanderReitenConjectureFor_iff_tachikawaSecondConjectureFor_of_injective`, `PaperLib.Algebra.auslanderReitenConjectureFor_iff_tachikawaSecondConjectureFor`, `PaperLib.Algebra.auslanderReitenConjecture_iff_tachikawaSecondConjecture`: equivalence between the Auslander–Reiten conjecture and Tachikawa's second conjecture over left or two-sided self-injective rings and self-injective Artin algebras.
- `PaperLib.Algebra.tachikawaSecondConjectureFor_of_isSemisimpleRing`: semisimple rings satisfy Tachikawa's second conjecture.
- `PaperLib.Ring.isQuasiFrobenius_dualNumber`: for every field `k`, `DualNumber k` is quasi-Frobenius (and hence two-sided self-injective), illustrated on `DualNumber ℚ`.

**Literature-linked results**

- *theorem, exact match* — Equivalence of Tachikawa's second conjecture over self-injective algebras with the Auslander-Reiten conjecture, plus quasi-Frobenius property of dual numbers k[x]/(x^2). (4 declarations; Tachikawa 1973; Celikbas & Takahashi 2013; Auslander & Reiten 1975)

**Sources**: [Tachikawa 1973](https://doi.org/10.1007/bfb0059997), *Quasi-Frobenius Rings and Generalizations QF-3 and QF-1 Rings: Notes by Claus Michael Ringel*; [Auslander & Reiten 1975](https://doi.org/10.1090/s0002-9939-1975-0389977-6), *On a Generalized Version of the Nakayama Conjecture*; [Celikbas & Takahashi 2013](https://doi.org/10.1016/j.jalgebra.2013.02.007), *Auslander–Reiten conjecture and Auslander–Reiten duality*; [Araya 2008](https://doi.org/10.1090/s0002-9939-08-09757-8), *The Auslander-Reiten conjecture for Gorenstein rings*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*


### Artin Algebra Block Decomposition, Symmetric Cartan Matrices, and Global Dimension

`PaperLib.RepresentationTheory.ArtinAlgebra.RadicalSeriesBlockCartan.ArtinBlockCartan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArtinAlgebra/RadicalSeriesBlockCartan/ArtinBlockCartan.lean) · 19 public theorems · 3 definitions · 989 lines

This module (paired 1-to-1 with `ArtinBlockCartan.tex`) formalizes central primitive idempotent block decomposition and `Ext¹`-linkage (`artinAlgebra_centralPrimitiveIdemp_blocks`), Hom-dimension identities and symmetric Frobenius Cartan symmetry (`cartanMatrix_basicSymmetricAlg_symmetric`), Cartan unimodularity under finite global dimension (`globalDimFinite_cartanMatrix_unimodularDet`), and a concrete symmetric Frobenius witness over `DualNumber k` (`blockCartan_dualNumber_symmFrob_witness`). See `CellularCartanFactorization.lean` for quasi-hereditary cellular BGG factorization `C = Dᵀ * D`. All proofs use standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`blockCartan_exists_centralPrimitiveBlocks`, `blockCartan_exists_blockAlgEquiv`, `blockCartan_existsUnique_blockIdx_of_isIndecomposable`, `blockCartan_same_block_of_surjective`, `blockCartan_subsingleton_hom_of_ne_block`, `blockCartan_isIndecomposable_of_isProjectiveCover`, `blockCartan_pairwise_noniso_projective_of_isProjectiveCover`, `blockCartan_isExhaustiveProjective_of_isProjectiveCover`, `blockCartan_nontrivial_hom_iff_cartanMatrix_ne_zero`, `artinAlgebra_centralPrimitiveIdemp_blocks`, `blockCartan_cartanMatrix_mul_finrank_end`, `blockCartan_cartanMatrix_eq_finrank_hom`, `symmFrobCornerPairing`, `symmFrobCornerPairing_def`, `symmFrobCornerPairing_apply`, `symmFrobCornerPairing_isPerfPair`, `blockCartan_finrank_cornerSubmodule_symm`, `cartanMatrix_basicSymmetricAlg_symmetric`, `globalDimFinite_cartanMatrix_unimodularDet`, `blockCartan_dualNumber_symmFrob_witness`

**Literature-linked results**

- *theorem, exact match* — Central primitive idempotent block decomposition, Hom-dimension formula for Cartan entries, symmetry of the Cartan matrix of a basic symmetric algebra, and unimodularity det(C) = ±1 under finite global dimension. (4 declarations; Auslander, Reiten & Smalø 1995)

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*


### Quasi-Hereditary Cellular Algebras and BGG Cartan Factorization

`PaperLib.RepresentationTheory.ArtinAlgebra.RadicalSeriesBlockCartan.CellularCartanFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ArtinAlgebra/RadicalSeriesBlockCartan/CellularCartanFactorization.lean) · 10 public theorems · 7 definitions · 946 lines

This module establishes the decomposition matrix, Bernstein–Gelfand–Gelfand (BGG) Cartan matrix factorization, and projective-cover realization for quasi-hereditary cellular algebras over a field, all proved under standard Lean axioms.

**Main definitions**

- `PaperLib.RepresentationTheory.ArtinAlgebra.cellularDecompositionMatrix`: the cellular decomposition matrix `D λ μ = [Δ(λ) : L(μ)] : ℤ` recording Jordan–Hölder multiplicities of simple radical quotients `L(μ) = Δ(μ) / rad(Δ(μ))` in cell modules `Δ(λ)`.

**Main results**

- Inside `PaperLib.RepresentationTheory.ArtinAlgebra`:
- `cellularDecompositionMatrix_apply`, `cellularDecompositionMatrix_nonneg`, `cellularDecompositionMatrix_eq_zero_of_not_le`, `cellularDecompositionMatrix_self`, `cellularDecompositionMatrix_det_eq_one`, `cellularDecompositionMatrix_isPosetUpperUnitriangular`: entrywise evaluation, nonnegativity, poset upper unitriangularity (`D λ μ = 0` unless `λ ≤ μ`, `D λ λ = 1`), and unimodularity `D.det = 1` for quasi-hereditary cellular algebras.
- `blockCartan_cellular_pairwise_noniso_simple`, `blockCartan_cellular_isExhaustiveSimpleFamily`: pairwise non-isomorphism and exhaustiveness of any simple family realizing `L(μ) ≃ₗ[A] S μ`.
- `blockCartan_cellular_cartanMatrix_eq_decompTransposeMul`: the BGG Cartan factorization `C = Dᵀ * D`, Cartan symmetry `Cᵀ = C`, dual-order BGG symmetry, and Cartan unimodularity `C.det = 1`.
- `blockCartan_cellular_exists_projectiveCover_cartanFactorization`: existence of a canonical simple family and projective covers realizing the BGG Cartan factorization.

**Sources**: [Graham & Lehrer 1996](https://doi.org/10.1007/bf01232365), *Cellular algebras*; Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*


