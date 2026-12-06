# Affinoid

Area `PaperLib.RingTheory.Affinoid` of DeepMind's PaperLib: 9 modules, 247 public theorems, 64 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BanachModule/Basic` | 21 | Canonical Module Topology and Banach Quotient Norms on Finite Modules |
| `BanachModule/CompletedTensor` | 37 | Symmetry and No-Completion Comparison for Completed Module Tensor Products |
| `BanachModule/Counterexample` | 13 | Sharpness Counterexample and `ℚ_[p]` Non-Vacuity Witnesses for Completed Module Tensor Products |
| `Kaehler/Basic` | 22 | Universally Finite Differentials and Automatic Continuity of Derivations on Affinoid Algebras |
| `Kaehler/Continuous` | 16 | Comparison with Huber's Continuous Kähler Differentials on Affinoid Algebras |
| `Kaehler/Localization` | 10 | Functoriality and Subdomain Localization of Universally Finite Differentials |
| `Product` | 31 | Finite Products and Connected-Component Decompositions of Affinoid Algebras |
| `SupremumNorm` | 41 | Reduced Quotients, Canonical Reduction Invariance, and Tate's Supremum-Norm Theorem |
| `WeierstrassDomain` | 56 | Weierstrass Domains, Dense Restriction, the Laurent–Rational Hierarchy, and Subdomain Transitivity |

### Canonical Module Topology and Banach Quotient Norms on Finite Modules

`PaperLib.RingTheory.Affinoid.BanachModule.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Affinoid/BanachModule/Basic.lean) · 21 public theorems · 6 definitions · 384 lines

Over a complete Hausdorff Noetherian Tate ring `A` — and in particular over any completely normed affinoid `K`-algebra — every finite `A`-module `M` carries a canonical complete Hausdorff first-countable nonarchimedean module topology (`moduleTopology A M`) without choosing a norm: every `A`-submodule `S ≤ M` is closed and inherits `IsModuleTopology A S` as the subspace topology, and every `A`-linear map into a finite `A`-module with its canonical topology is strict, inducing `(M ⧸ ker u) ≃L[A] range u`. Over a completely normed affinoid `K`-algebra, every surjection `p : (ι → A) →ₗ[A] M` out of a finite product realizes `moduleTopology A M` via the complete ultrametric `K`-Banach quotient norm on `(ι → A) ⧸ ker p` (and transported directly onto `M`). All results are proved under standard Lean axioms.

**Main declarations**

- `Huber.IsTateRing.isNaturallyComplete_of_finite`, `Huber.IsTateRing.t2Space_of_isModuleTopology`, `Huber.IsTateRing.isClosed_submodule`, `Huber.IsTateRing.isModuleTopology_submodule`, `Huber.IsTateRing.isStrictMap_of_isModuleTopology`, `Huber.IsTateRing.quotKerContinuousLinearEquivRange`, `Huber.IsTateRing.quotKerContinuousLinearEquivRange_apply_mk`, `Huber.IsTateRing.quotKerContinuousLinearEquivRange_symm_apply`, `Huber.IsTateRing.toLinearEquiv_quotKerContinuousLinearEquivRange`.
- `IsAffinoidAlgebra.t2Space_moduleTopology`, `IsAffinoidAlgebra.isNaturallyComplete_of_finite`, `IsAffinoidAlgebra.isClosed_submodule`, `IsAffinoidAlgebra.isModuleTopology_submodule`, `IsAffinoidAlgebra.isStrictMap_of_isModuleTopology`, `IsAffinoidAlgebra.quotKerContinuousLinearEquivRange`, `IsAffinoidAlgebra.quotKerContinuousLinearEquivRange_apply_mk`, `IsAffinoidAlgebra.quotKerContinuousLinearEquivRange_symm_apply`, `IsAffinoidAlgebra.toLinearEquiv_quotKerContinuousLinearEquivRange`, `IsAffinoidAlgebra.isClosed_ker_pi`, `IsAffinoidAlgebra.quotKerNormedAddCommGroup`, `IsAffinoidAlgebra.quotKerNormedSpace`, `IsAffinoidAlgebra.completeSpace_and_isModuleTopology_quotKer`, `IsAffinoidAlgebra.quotKerContinuousLinearEquivOfSurjective`, `IsAffinoidAlgebra.quotKerContinuousLinearEquivOfSurjective_apply_mk`, `IsAffinoidAlgebra.quotKerContinuousLinearEquivOfSurjective_symm_apply`, `IsAffinoidAlgebra.finiteQuotientNormedSpace`, `IsAffinoidAlgebra.completeSpace_and_isModuleTopology_finiteQuotientNorm`.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Fresnel & van der Put 2004](https://doi.org/10.1007/978-1-4612-0041-3), *Rigid Analytic Geometry and Its Applications*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*


### Symmetry and No-Completion Comparison for Completed Module Tensor Products

`PaperLib.RingTheory.Affinoid.BanachModule.CompletedTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Affinoid/BanachModule/CompletedTensor.lean) · 37 public theorems · 16 definitions · 725 lines

We construct the canonical symmetry isomorphism `Huber.BanachModule.CompletedTensor.comm : CompletedTensor A V W ≃L[A] CompletedTensor A W V` over any commutative topological ring `A`, and prove the no-completion comparison theorem along any continuous homomorphism `A → B` into a complete Hausdorff Noetherian Tate ring `B`: for a finite `A`-module `M` and a finite `B`-module `N` carrying their canonical module topologies, `N ⊗[A] M` is finite over `B` and `toCompletion A N M` induces a topological `A`-linear isomorphism `N ⊗[A] M ≃L[A] CompletedTensor A N M` (together with symmetric `M ⊗[A] N` counterparts, same-ring `B = A` and base-change `N = B` specializations, and affinoid `K`-algebra specializations). All results are proved under standard Lean axioms.

**Main declarations**

- `Huber.BanachModule.CompletedTensor.comm`, `Huber.BanachModule.CompletedTensor.comm_tmul`, `Huber.BanachModule.CompletedTensor.comm_toCompletion`, `Huber.BanachModule.CompletedTensor.comm_comm`, `Huber.BanachModule.CompletedTensor.comm_symm`, `Huber.BanachModule.CompletedTensor.comm_map`, `Huber.BanachModule.CompletedTensor.finite_tensorProduct_of_isScalarTower`, `Huber.BanachModule.CompletedTensor.symmModuleTopology`, `Huber.BanachModule.CompletedTensor.continuous_tmul_of_isModuleTopology`, `Huber.BanachModule.CompletedTensor.continuous_toCompletion_of_isModuleTopology`, `Huber.BanachModule.CompletedTensor.finiteModuleContinuousLinearEquiv`, `Huber.BanachModule.CompletedTensor.finiteModuleContinuousLinearEquiv_apply`, `Huber.BanachModule.CompletedTensor.finiteModuleContinuousLinearEquiv_symm_tmul`, `Huber.BanachModule.CompletedTensor.finiteModuleContinuousLinearEquiv_symm_toCompletion`, `Huber.BanachModule.CompletedTensor.toCompletion_bijective_of_finite_right`, `Huber.BanachModule.CompletedTensor.toCompletion_bijective_of_finite_left`, `Huber.BanachModule.CompletedTensor.finiteModuleLinearEquivSymm`, `Huber.BanachModule.CompletedTensor.finiteModuleLinearEquivSymm_apply`, `Huber.BanachModule.CompletedTensor.finiteModuleLinearEquivSymm_symm_tmul`, `Huber.BanachModule.CompletedTensor.finiteModuleContinuousLinearEquivSymm`, `Huber.BanachModule.CompletedTensor.finiteModuleContinuousLinearEquivSymm_apply`, `Huber.BanachModule.CompletedTensor.finiteModuleContinuousLinearEquivSymm_symm_tmul`, `Huber.BanachModule.CompletedTensor.toCompletion_bijective_of_finite`, `Huber.BanachModule.CompletedTensor.finiteContinuousLinearEquiv`, `Huber.BanachModule.CompletedTensor.finiteContinuousLinearEquiv_apply`, `Huber.BanachModule.CompletedTensor.finiteContinuousLinearEquiv_symm_tmul`, `Huber.BanachModule.CompletedTensor.baseChangeContinuousLinearEquiv`, `Huber.BanachModule.CompletedTensor.baseChangeRightLinearEquiv`, `Huber.BanachModule.CompletedTensor.baseChangeRightContinuousLinearEquiv`, `Huber.BanachModule.CompletedTensor.baseChangeContinuousLinearEquiv_apply`, `Huber.BanachModule.CompletedTensor.baseChangeContinuousLinearEquiv_symm_tmul`, `Huber.BanachModule.CompletedTensor.baseChangeRightLinearEquiv_apply`, `Huber.BanachModule.CompletedTensor.baseChangeRightLinearEquiv_symm_tmul`, `Huber.BanachModule.CompletedTensor.baseChangeRightContinuousLinearEquiv_apply`, `Huber.BanachModule.CompletedTensor.baseChangeRightContinuousLinearEquiv_symm_tmul`.
- `IsAffinoidAlgebra.continuous_algebraMap`, `IsAffinoidAlgebra.finiteModuleCompletedTensorEquiv`, `IsAffinoidAlgebra.finiteModuleCompletedTensorEquiv_apply`, `IsAffinoidAlgebra.finiteModuleCompletedTensorEquiv_symm_tmul`, `IsAffinoidAlgebra.baseChangeCompletedTensorEquiv`, `IsAffinoidAlgebra.baseChangeCompletedTensorEquiv_apply`, `IsAffinoidAlgebra.baseChangeCompletedTensorEquiv_symm_tmul`, `IsAffinoidAlgebra.baseChangeRightCompletedTensorLinearEquiv`, `IsAffinoidAlgebra.baseChangeRightCompletedTensorLinearEquiv_apply`, `IsAffinoidAlgebra.baseChangeRightCompletedTensorLinearEquiv_symm_tmul`, `IsAffinoidAlgebra.baseChangeRightCompletedTensorEquiv`, `IsAffinoidAlgebra.baseChangeRightCompletedTensorEquiv_apply`, `IsAffinoidAlgebra.baseChangeRightCompletedTensorEquiv_symm_tmul`, `IsAffinoidAlgebra.finiteCompletedTensorEquiv`, `IsAffinoidAlgebra.finiteCompletedTensorEquiv_apply`, `IsAffinoidAlgebra.finiteCompletedTensorEquiv_symm_tmul`.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Fresnel & van der Put 2004](https://doi.org/10.1007/978-1-4612-0041-3), *Rigid Analytic Geometry and Its Applications*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*


### Sharpness Counterexample and `ℚ_[p]` Non-Vacuity Witnesses for Completed Module Tensor Products

`PaperLib.RingTheory.Affinoid.BanachModule.Counterexample` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Affinoid/BanachModule/Counterexample.lean) · 13 public theorems · 5 definitions · 371 lines

We prove sharpness of the module-finiteness hypothesis in the no-completion comparison theorem on the non-finitely-generated Banach module `C₀(ℕ, K)` under the diagonal `K⟨X₁⟩`-action `X₁ ↦ (ϖ^{n+1})_{n ∈ ℕ}` (`0 < ‖ϖ‖ < 1`): the algebraic tensor product `(K⟨X₁⟩ ⧸ (X₁)) ⊗[K⟨X₁⟩] C₀(ℕ, K)` is nontrivial (witnessed by `(1 mod X₁) ⊗ₜ w*` with `w*(n) = ϖ^{⌊n/2⌋}`), while `TauCeti.Huber.BanachModule.CompletedTensor K⟨X₁⟩ (K⟨X₁⟩ ⧸ (X₁)) C₀(ℕ, K)` is a subsingleton, so `toCompletion` is not injective. We also provide domain-authentic `[Nontrivial]` positive and negative witnesses over `ℚ_[p]`. All results are proved under standard Lean axioms.

**Main declarations**

- `Huber.BanachModule.CompletedTensor.restrictedX0`, `Huber.BanachModule.CompletedTensor.coe_restrictedX0`, `Huber.BanachModule.CompletedTensor.norm_pow_succ_le_one`, `Huber.BanachModule.CompletedTensor.halfPowZeroAtInfty`, `Huber.BanachModule.CompletedTensor.halfPowZeroAtInfty_apply`, `Huber.BanachModule.CompletedTensor.tateZeroAtInftyModule`, `Huber.BanachModule.CompletedTensor.tateZeroAtInftyModule_smul_apply`, `Huber.BanachModule.CompletedTensor.tateZeroAtInftyModule_X_smul_apply`, `Huber.BanachModule.CompletedTensor.continuousSMul_tateZeroAtInftyModule`, `Huber.BanachModule.CompletedTensor.halfPowZeroAtInfty_not_mem_X_smul`, `Huber.BanachModule.CompletedTensor.mk_one_tmul_halfPowZeroAtInfty_ne_zero`, `Huber.BanachModule.CompletedTensor.nontrivial_quotientX_tensor_zeroAtInfty`, `Huber.BanachModule.CompletedTensor.subsingleton_completedTensor_quotientX_zeroAtInfty`, `Huber.BanachModule.CompletedTensor.not_injective_toCompletion_quotientX_zeroAtInfty`, `Huber.BanachModule.CompletedTensor.exists_padic_nontrivial_bijective_toCompletion`, `Huber.BanachModule.CompletedTensor.exists_padic_nontrivial_not_injective_toCompletion`.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Fresnel & van der Put 2004](https://doi.org/10.1007/978-1-4612-0041-3), *Rigid Analytic Geometry and Its Applications*


### Universally Finite Differentials and Automatic Continuity of Derivations on Affinoid Algebras

`PaperLib.RingTheory.Affinoid.Kaehler.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Affinoid/Kaehler/Basic.lean) · 22 public theorems · 6 definitions · 480 lines

For an affinoid `K`-algebra `A` over a complete nontrivially normed ultrametric field `K`, this module proves coordinate determination of `K`-derivations on Tate algebras into finite modules, automatic continuity of all algebraic `K`-derivations from completely normed affinoid `K`-algebras into finite `A`-modules carrying `IsModuleTopology A M`, coordinate expansion and `finrank` of `TauCeti.Dagger.Omega K K⟨X_σ⟩`, Jacobian quotient presentations of `Omega K (T ⧸ I)`, and Kiehl's finiteness theorem `Module.Finite A (Omega K A)` together with the universal representation `(Omega K A →ₗ[A] M) ≃ₗ[A] Derivation K A M` on finite modules.

**Main declarations**

- `Huber.IsAdicHom.of_normedAlgebra`: the structure map `K →+* A` of an ultrametric seminormed `K`-algebra over a nontrivially normed ultrametric field `K` is adic (scoped instance).
- `MvPowerSeries.IsRestricted.derivation_ext`, `MvPowerSeries.IsRestricted.derivation_apply_eq_sum`: `K`-derivations of `K⟨X_σ⟩` into a finite module are determined by the variables and expand via `restrictedPDeriv`.
- `IsAffinoidAlgebra.continuous_derivation`, `IsAffinoidAlgebra.continuousDerivation_eq_top`, `IsAffinoidAlgebra.continuousDerivationLinearEquiv`: automatic continuity of algebraic `K`-derivations `A → M` into finite `A`-modules with `IsModuleTopology A M`.
- `Dagger.Omega.derivationLinearEquiv`, `Dagger.Omega.tate_d_eq_sum`, `Dagger.Omega.finrank_tate`, `Dagger.Omega.tateQuotientSpanEquiv`, `Dagger.Omega.tateJacobianEquiv`: universal derivation equivalence on Noetherian modules, coordinate expansion and rank on Tate algebras, and Jacobian presentations.
- `IsAffinoidAlgebra.finite_omega`, `IsAffinoidAlgebra.derivationLinearEquivOmega`: Kiehl's finiteness of `Omega K A` and representation of `Der_K(A, M)` on finite `A`-modules.
- `Dagger.Omega.subsingleton_self`, `Dagger.Omega.d_X_ne_zero`: boundary and `[Nontrivial]` witnesses.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Fresnel & van der Put 2004](https://doi.org/10.1007/978-1-4612-0041-3), *Rigid Analytic Geometry and Its Applications*; [Kunz 1986](https://doi.org/10.1007/978-3-663-14074-0), *Kähler Differentials*


### Comparison with Huber's Continuous Kähler Differentials on Affinoid Algebras

`PaperLib.RingTheory.Affinoid.Kaehler.Continuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Affinoid/Kaehler/Continuous.lean) · 16 public theorems · 3 definitions · 393 lines

For a completely normed affinoid `K`-algebra `A`, this module proves that `A ⊗̂_K A` is affinoid (hence Noetherian), that Huber's continuous Kähler differential module `ContinuousKaehlerDifferential K A` is finitely generated and spanned algebraically by `D K A`, and constructs the canonical `A`-linear homeomorphism `Omega K A ≃L[A] ContinuousKaehlerDifferential K A` together with the free coordinate basis `(D Xᵢ)_{i ∈ σ}` on Tate algebras.

**Main declarations**

- `IsAffinoidAlgebra.completedTensor_self`, `IsAffinoidAlgebra.isNoetherianRing_completedTensor_self`: affinoid and Noetherian structure on `CompletedTensor K A A`.
- `IsAffinoidAlgebra.finite_continuousKaehlerDifferential`, `IsAffinoidAlgebra.span_range_continuousKaehlerDifferential_D`: finite generation and algebraic spanning of `ContinuousKaehlerDifferential K A`.
- `IsAffinoidAlgebra.omegaLinearEquiv`, `IsAffinoidAlgebra.existsUnique_omega_to_continuousKaehlerDifferential`, `IsAffinoidAlgebra.omegaContinuousLinearEquiv`: canonical `A`-linear isomorphism and homeomorphism `Omega K A ≃L[A] ContinuousKaehlerDifferential K A`.
- `Huber.ContinuousKaehlerDifferential.tateBasis`, `Huber.ContinuousKaehlerDifferential.tate_D_eq_sum`, `Huber.ContinuousKaehlerDifferential.finrank_tate`: free coordinate basis, coordinate expansion, and rank of `ContinuousKaehlerDifferential K K⟨X_σ⟩`.
- `Dagger.Omega.nontrivial_padic_two_tate_one`: concrete `2`-adic `[Nontrivial]` witness.

**Sources**: [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*


### Functoriality and Subdomain Localization of Universally Finite Differentials

`PaperLib.RingTheory.Affinoid.Kaehler.Localization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Affinoid/Kaehler/Localization.lean) · 10 public theorems · 5 definitions · 558 lines

For affinoid `K`-algebras over a complete nontrivially normed ultrametric field `K`, this module constructs semilinear functoriality `mapOmega : Omega K A →ₛₗ[φ.toRingHom] Omega K B` for any `K`-algebra homomorphism `φ : A →ₐ[K] B` into an affinoid target `B`, proves unique extension of derivations into finite modules along arbitrary affinoid subdomain embeddings `φ : A →ₐ[K] B`, and establishes the subdomain localization isomorphism `B ⊗[A] Omega K A ≃ₗ[B] Omega K B`.

**Main declarations**

- `IsAffinoidAlgebra.mapOmega`, `IsAffinoidAlgebra.mapOmega_d`, `IsAffinoidAlgebra.mapOmega_id`, `IsAffinoidAlgebra.mapOmega_comp_apply`: functoriality of `TauCeti.Dagger.Omega` into affinoid targets.
- `IsAffinoidSubdomainMap.existsUnique_derivation_comp`, `IsAffinoidSubdomainMap.derivationLinearEquiv`, `IsAffinoidSubdomainMap.derivationLinearEquiv_apply`, `IsAffinoidSubdomainMap.derivationLinearEquiv_symm_compAlgebraMap`: unique extension of `K`-derivations into finite `B`-modules along an affinoid subdomain `A → B`.
- `IsAffinoidSubdomainMap.omegaBaseChangeLinearEquiv`, `IsAffinoidSubdomainMap.omegaBaseChangeLinearEquiv_tmul_d`, `IsAffinoidSubdomainMap.omegaBaseChangeLinearEquiv_symm_d_algebraMap`, `IsAffinoidSubdomainMap.omegaBaseChangeAlgHomLinearEquiv`, `IsAffinoidSubdomainMap.omegaBaseChangeAlgHomLinearEquiv_tmul_d`, `IsAffinoidSubdomainMap.omegaBaseChangeAlgHomLinearEquiv_symm_d_apply`: subdomain localization `B ⊗[A] Omega K A ≃ₗ[B] Omega K B`.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Fresnel & van der Put 2004](https://doi.org/10.1007/978-1-4612-0041-3), *Rigid Analytic Geometry and Its Applications*


### Finite Products and Connected-Component Decompositions of Affinoid Algebras

`PaperLib.RingTheory.Affinoid.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Affinoid/Product.lean) · 31 public theorems · 4 definitions · 780 lines

This module develops binary and finite indexed products of affinoid algebras, the maximal-spectrum coproduct decomposition and clopen subdomain representability of coordinate projections, and the canonical finite connected-component decomposition of affinoid algebras (together with Henselian idempotent connectedness comparison with `Huber.CanonicalReduction A`) over a complete nontrivially normed ultrametric field `K`.

**Main declarations**

- `MaximalSpectrum.prodEquiv`, `TauCeti.pointNorm_prod_inl`, `TauCeti.pointNorm_prod_inr`, `TauCeti.isCompl_setOf_pointNorm_fst_snd`, `TauCeti.isClopen_setOf_pointNorm_fst`, `TauCeti.isClopen_setOf_pointNorm_snd`, `TauCeti.supSeminorm_prod`, `TauCeti.supSeminorm_pi`, `TauCeti.supSeminorm_pi_of_nonempty`: maximal-spectrum coproduct equivalence on `R × S`, complementary clopen Zariski loci of the orthogonal idempotents `(1, 0)` and `(0, 1)`, and supremum-seminorm formulas on binary and finite indexed products.
- `TauCeti.IsAffinoidAlgebra.prod`, `TauCeti.IsAffinoidAlgebra.pi`, `TauCeti.IsAffinoidAlgebra.maximalSpectrumComap_fst_eq_prodEquiv_inl`, `TauCeti.IsAffinoidAlgebra.maximalSpectrumComap_snd_eq_prodEquiv_inr`, `TauCeti.IsAffinoidAlgebra.supSeminorm_algEquiv`, `TauCeti.IsAffinoidAlgebra.isAffinoidSubdomainMap_fst`, `TauCeti.IsAffinoidAlgebra.isAffinoidSubdomainMap_snd`, `TauCeti.IsAffinoidAlgebra.range_maximalSpectrumComap_fst`, `TauCeti.IsAffinoidAlgebra.range_maximalSpectrumComap_snd`: closure of affinoid algebras under binary and finite indexed products and clopen affinoid subdomain representability of projections.
- `TauCeti.IsAffinoidAlgebra.finite_connectedComponents_primeSpectrum`, `TauCeti.IsAffinoidAlgebra.discreteTopology_connectedComponents_primeSpectrum`, `TauCeti.IsAffinoidAlgebra.connectedComponentsIdeal_eq_span`, `TauCeti.IsAffinoidAlgebra.isAffinoidAlgebra_connectedComponentsQuotient`, `TauCeti.IsAffinoidAlgebra.connectedSpace_primeSpectrum_connectedComponentsQuotient`, `TauCeti.IsAffinoidAlgebra.completeOrthogonalIdempotents_connectedComponentsIdempotent`, `TauCeti.IsAffinoidAlgebra.connectedComponentsAlgEquiv`, `TauCeti.IsAffinoidAlgebra.connectedComponentsContinuousAlgEquiv`, `TauCeti.IsAffinoidAlgebra.not_connectedSpace_primeSpectrum_prod_self`, `TauCeti.IsAffinoidAlgebra.connectedSpace_primeSpectrum_iff_canonicalReduction`: connected-component decomposition of affinoid algebras, nontrivial disconnected witness `K × K`, and Henselian idempotent connectedness comparison with `Huber.CanonicalReduction A`.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Fresnel & van der Put 2004](https://doi.org/10.1007/978-1-4612-0041-3), *Rigid Analytic Geometry and Its Applications*; [Tate 1971](https://doi.org/10.1007/bf01403307), *Rigid analytic spaces*


### Reduced Quotients, Canonical Reduction Invariance, and Tate's Supremum-Norm Theorem

`PaperLib.RingTheory.Affinoid.SupremumNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Affinoid/SupremumNorm.lean) · 41 public theorems · 10 definitions · 849 lines

This module develops the reduced quotient `A ⧸ nilradical A` and functorial reduction of `K`-algebra homomorphisms and equivalences, proves canonical reduction invariance `Huber.CanonicalReduction A ≃+* Huber.CanonicalReduction (A ⧸ nilradical A)` without reducedness hypotheses, characterizes uniformity of completely normed affinoid `K`-algebras via equivalence of the Banach norm and `supSeminorm K` (exhibiting the non-reduced counterexample `K⟨X₀⟩ ⧸ (X₀²)`), and establishes Tate's characteristic-zero supremum-norm theorem via Noether normalization and separable trace duality.

**Main declarations**

- `TauCeti.ReducedQuotient`, `TauCeti.reducedQuotientMk`, `TauCeti.reducedQuotientMk_def`, `TauCeti.reducedQuotientMk_surjective`, `TauCeti.ker_reducedQuotientMk`, `AlgHom.reducedMap`, `AlgHom.reducedMap_def`, `AlgHom.eq_reducedMap_of_comp_eq`, `AlgHom.reducedMap_surjective`, `AlgEquiv.reducedCongr`, `AlgEquiv.reducedCongr_def`: reduced quotient `K`-algebras `A ⧸ nilradical A` and functorial reduction of `K`-algebra homomorphisms and equivalences.
- `TauCeti.IsAffinoidAlgebra.reducedQuotient`, `TauCeti.IsAffinoidAlgebra.maximalSpectrumReducedEquiv`, `TauCeti.IsAffinoidAlgebra.pointNorm_mk_nilradical`, `TauCeti.IsAffinoidAlgebra.pointNorm_reducedQuotientMk`, `TauCeti.IsAffinoidAlgebra.powerBoundedMap_reducedQuotientMk_surjective`, `TauCeti.IsAffinoidAlgebra.comap_topologicallyNilpotentIdeal_reducedQuotientMk`, `TauCeti.IsAffinoidAlgebra.canonicalReductionEquivReduced`: reduced affinoid quotients, maximal-spectrum and point-norm invariance, and canonical reduction invariance `Huber.CanonicalReduction A ≃+* Huber.CanonicalReduction (A ⧸ nilradical A)`.
- `TauCeti.IsAffinoidAlgebra.supSeminormedCommRing`, `TauCeti.IsAffinoidAlgebra.supNormedCommRing`, `TauCeti.IsAffinoidAlgebra.supNormedAlgebra`, `TauCeti.IsAffinoidAlgebra.isUltrametricDist_supSeminormedCommRing`, `TauCeti.IsAffinoidAlgebra.isUniform_tfae`, `TauCeti.IsAffinoidAlgebra.isUniform_iff_exists_norm_le_mul_supSeminorm`, `TauCeti.IsAffinoidAlgebra.isUniform_iff_isReduced_and_topologicalSpace_eq`, `TauCeti.IsAffinoidAlgebra.isUniform_iff_isReduced_and_isBounded_supSeminorm_le_one`, `TauCeti.IsAffinoidAlgebra.exists_norm_le_mul_supSeminorm_iff_isReduced_and_topologicalSpace_eq`, `TauCeti.IsAffinoidAlgebra.completeSpace_supNormedCommRing`, `TauCeti.IsAffinoidAlgebra.not_isUniform_tate_quotient_X_sq`: supremum-seminorm and supremum-norm ultrametric Banach structures, the four-way uniformity TFAE, and the non-reduced counterexample on `K⟨X₀⟩ ⧸ (X₀²)`.
- `TauCeti.IsAffinoidAlgebra.isUniform_of_isReduced`, `TauCeti.IsAffinoidAlgebra.exists_norm_le_mul_supSeminorm_of_isReduced`, `TauCeti.IsAffinoidAlgebra.completeSpace_supNormedCommRing_of_isReduced`, `TauCeti.IsAffinoidAlgebra.isUniform_prod_self`: Tate's characteristic-zero supremum-norm theorem, Banach completeness of `(A, supSeminorm K)` for reduced affinoid `K`-algebras, and the nontrivial uniform product witness `K × K`.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Tate 1971](https://doi.org/10.1007/bf01403307), *Rigid analytic spaces*; [Fresnel & van der Put 2004](https://doi.org/10.1007/978-1-4612-0041-3), *Rigid Analytic Geometry and Its Applications*


### Weierstrass Domains, Dense Restriction, the Laurent–Rational Hierarchy, and Subdomain Transitivity

`PaperLib.RingTheory.Affinoid.WeierstrassDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Affinoid/WeierstrassDomain.lean) · 56 public theorems · 9 definitions · 1,177 lines

Let $K$ be a nontrivially normed ultrametric field and $A$ a commutative $K$-algebra. This module develops Weierstrass domains $W(f) = \{x \in \mathrm{Sp}(A) \mid \forall i,\; |f_i(x)| \le 1\}$, Weierstrass fraction algebras $A\langle f \rangle = A\langle X_1, \dots, X_r \rangle / (X_i - f_i)$, canonical comparisons with rational and Laurent fraction algebras, topological density of $A \to A\langle f \rangle$, the inclusion hierarchy $\mathrm{Weierstrass} \subseteq \mathrm{Laurent} \subseteq \mathrm{Rational}$ with strict separation on the unit circle of $K\langle X_0 \rangle$, and the Bosch–Güntzer–Remmert perturbation and transitivity theorems for Weierstrass and rational domains.

**Main declarations**

- `TauCeti.weierstrassDomain`, `TauCeti.IsWeierstrassDomain`: Weierstrass subsets of $\mathrm{Sp}(A)$ and the predicate of being a Weierstrass domain, closed under finite intersections and pullbacks.
- `TauCeti.weierstrassIdeal`, `TauCeti.WeierstrassFraction`, `TauCeti.WeierstrassFraction.lift`: the Weierstrass ideal, the Weierstrass fraction algebra $A\langle f \rangle$, and its universal extension property.
- `TauCeti.WeierstrassFraction.rationalOneContinuousAlgEquiv`, `TauCeti.WeierstrassFraction.laurentEmptyContinuousAlgEquiv`: canonical topological $A$-algebra isomorphisms $A\langle f \rangle \simeq A\langle f / 1 \rangle$ and $A\langle f \rangle \simeq A\langle f, \emptyset^{-1} \rangle$.
- `TauCeti.WeierstrassFraction.isAffinoidSubdomainMap`, `TauCeti.IsWeierstrassDomain.exists_isAffinoidSubdomainMap`: Weierstrass fraction algebras represent Weierstrass domains as affinoid subdomains.
- `TauCeti.WeierstrassFraction.denseRange_algebraMap`, `TauCeti.WeierstrassFraction.isClosed_ideal_map_algebraMap`, `TauCeti.WeierstrassFraction.coe_ideal_map_algebraMap_eq_closure`: dense range of $A \to A\langle f \rangle$, closedness of extended ideals, and identification with closures.
- `TauCeti.IsWeierstrassDomain.isRationalDomain`, `TauCeti.IsRationalDomain.of_laurentDomain`, `TauCeti.not_denseRange_algebraMap_laurentFraction_unitCircle`, `TauCeti.not_isWeierstrassDomain_laurentDomain_unitCircle`: the inclusion hierarchy and unit-circle separation on $K\langle X_0 \rangle$.
- `TauCeti.weierstrassDomain_subset_of_forall_pointNorm_sub_le_one`, `TauCeti.weierstrassDomain_eq_of_supSeminorm_sub_le_one`, `TauCeti.span_eq_top_and_rationalDomain_eq_of_forall_pointNorm_sub_lt`, `TauCeti.IsWeierstrassDomain.image`, `TauCeti.IsRationalDomain.image`: perturbation stability and transitivity of Weierstrass and rational domains.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Tate 1971](https://doi.org/10.1007/bf01403307), *Rigid analytic spaces*; [Fresnel & van der Put 2004](https://doi.org/10.1007/978-1-4612-0041-3), *Rigid Analytic Geometry and Its Applications*


