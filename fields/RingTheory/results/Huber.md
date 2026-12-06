# Huber

Area `PaperLib.RingTheory.Huber` of DeepMind's PaperLib: 12 modules, 502 public theorems, 106 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoundedLaurent` | 75 | Bounded Laurent Series and Artin–Schreier Principal Parts |
| `CanonicalReduction/Basic` | 45 | Functoriality, Automatic Preservation, and Adic/Discrete Canonical Reductions |
| `CanonicalReduction/Henselian` | 27 | Completion Invariance, Henselian Pairs, and Idempotent Lifting for Canonical Reductions |
| `Kaehler` | 38 | Continuous Kähler Differentials: Universal Lifts, Functoriality, and Base-Ring Invariance |
| `KaehlerSequence` | 29 | Continuous Kähler Differentials: Fundamental Sequences, Conormal Sequence, and Dual Derivations |
| `Prod` | 50 | Direct Products of Adic Topologies, Huber Rings, Adic Homomorphisms, and Huber Pairs |
| `ProdTateGauge` | 35 | Finite-Product Huber Ring Adic Pairs, Max Gauge Norms, and Uniformization Commutation |
| `TopologicalUnitGroup` | 61 | Topological Unit Groups, Principal Units, Jacobson Radicals, and Invertible Matrices |
| `TwoSidedEvaluation` | 47 | Two-Sided Restricted Laurent Series: Quotient Presentation and Universal Evaluation Property |
| `TwoSidedSeries/Basic` | 34 | Two-Sided Restricted Laurent Series: Laurent Variables and Degree-Reversal Involution |
| `TwoSidedSeries/ExactRow` | 29 | Two-Sided Restricted Laurent Series: One-Sided Embeddings and Exact Degree-Splitting Row |
| `TwoSidedSeries/Topology` | 32 | Two-Sided Restricted Laurent Series: Uniform-Convergence Topology |

### Bounded Laurent Series and Artin–Schreier Principal Parts

`PaperLib.RingTheory.Huber.BoundedLaurent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Huber/BoundedLaurent.lean) · 75 public theorems · 11 definitions · 1,009 lines

Formalizes the formal boundary ring `R⟦T⟧{T⁻¹}` (`TauCeti.Huber.BoundedLaurentSeries R`) over a complete Hausdorff linearly topologized commutative ring `R` (without compactness), its Cauchy convolution ring and `R`-algebra structures, canonical embeddings from `R⟦X⟧`, `R⟨X, X⁻¹⟩`, and `R[T;T⁻¹]`, reduction modulo open ideals to `LaurentSeries (R ⧸ J)`, and the Artin–Schreier principal-part decomposition and infinite-rank cokernel on `LaurentSeries k` in characteristic `p`.

**Main declarations**

- `TauCeti.Huber.BoundedLaurentSeries`: `ℤ`-indexed series whose negative-degree coefficients tend to `0` as the degree goes to `-∞`.
- `TauCeti.Huber.BoundedLaurentSeries.instCommRing`, `instAlgebra`, `monomial`, `X`, `XInv`, `isUnit_X`: Cauchy convolution ring, `R`-algebra, monomials, and invertibility of `T`.
- `TauCeti.Huber.BoundedLaurentSeries.ofPowerSeries`, `ofTwoSided`, `ofLaurentPolynomial`: injective embeddings from `R⟦X⟧`, `R⟨X, X⁻¹⟩`, and `R[T;T⁻¹]`.
- `TauCeti.Huber.BoundedLaurentSeries.reductionHom`, `reductionHom_surjective`, `mem_ker_reductionHom_iff`, `equivLaurentSeriesOfDiscrete`, `XInv_notMem_range_ofPowerSeries`: reduction modulo open ideals to `(R ⧸ J)⸨X⸩`, discrete comparison, and `ZMod 2` witness.
- `TauCeti.LaurentSeries.exists_powerSeries_pow_sub_self_eq`, `exists_artinSchreier_principalPart`, `exists_artinSchreier_polynomial_inv`: Artin–Schreier principal-part decomposition on `k⸨X⸩`.
- `TauCeti.LaurentSeries.artinSchreierMap`, `linearIndependent_artinSchreierCokernel`, `aleph0_le_rank_artinSchreierCokernel`, `not_moduleFinite_artinSchreierCokernel`, `single_neg_notMem_range_pow_sub_self`: infinite `𝔽_p`-rank of `k⸨X⸩ / ℘(k⸨X⸩)` and `ZMod p` witness.

**Literature-linked results**

- *theorem, close match* — Proves Artin–Schreier principal-part reduction and infinite-dimensional cokernel results over Laurent series rings. (9 declarations; Lang 2002; Serre 1968)
- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Huber.BoundedLaurent` covering bounded Laurent series rings `A⟨T, T⁻¹⟩` over topological rings, reduction modulo open ideals, and Artin–Schreier cokernel growth over Laurent series. (66 declarations; Huber 1996; Huber 1994; Bosch 2014; Bosch, Güntzer & Remmert 1984)

**Sources**: [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Serre 1968, *Corps locaux*


### Functoriality, Automatic Preservation, and Adic/Discrete Canonical Reductions

`PaperLib.RingTheory.Huber.CanonicalReduction.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Huber/CanonicalReduction/Basic.lean) · 45 public theorems · 10 definitions · 622 lines

For a nonarchimedean commutative ring `A` with continuous multiplication, the canonical reduction `TauCeti.Huber.CanonicalReduction A` is the reduced quotient `A° ⧸ A°°` of the power-bounded subring `A°` modulo its radical ideal `A°°` of topologically nilpotent elements. This module establishes the quotient API, functoriality, automatic power-bounded preservation criteria (along with discrete-to-`p`-adic sharpness witnesses), and explicit identifications for linearly topologized, adic, and discrete rings.

**Main declarations**

- `RingHom.restrictPowerBounded`, `RingHom.restrictPowerBounded_def`, `RingHom.coe_restrictPowerBounded`, `RingHom.restrictPowerBounded_id`, `RingHom.restrictPowerBounded_comp`, `RingHom.restrictPowerBounded_of_comp`: restriction of power-bounded-preserving ring homomorphisms to `A° →+* B°`.
- `TauCeti.Huber.isPowerBounded_of_isLinearTopology`: every element of a linearly topologized commutative ring is power-bounded.
- `TauCeti.Huber.mem_topologicallyNilpotentIdeal_restrictPowerBounded`, `TauCeti.Huber.map_topologicallyNilpotentIdeal_restrictPowerBounded_le`, `TauCeti.Huber.CanonicalReduction.mk`, `TauCeti.Huber.CanonicalReduction.mk_def`, `TauCeti.Huber.CanonicalReduction.mk_surjective`, `TauCeti.Huber.CanonicalReduction.mk_eq_mk_iff`, `TauCeti.Huber.CanonicalReduction.mk_eq_zero_iff`, `TauCeti.Huber.CanonicalReduction.map`, `TauCeti.Huber.CanonicalReduction.congr`: quotient API and functoriality of `CanonicalReduction`.
- `TauCeti.Huber.CanonicalReduction.ofIsOpenMap`, `TauCeti.Huber.CanonicalReduction.ofIsLinearTopology`, `TauCeti.Huber.IsAdicHom.canonicalReductionMap`, `TauCeti.Huber.CanonicalReduction.quotientMap`: automatic functoriality for open maps, linearly topologized targets, adic homomorphisms, and ideal quotients.
- `TauCeti.Huber.isTopologicalRing_bot`, `TauCeti.Huber.discreteRatCastHom_padic_sharpness`, `TauCeti.Huber.discreteRatCastHom_padic_two_sharpness`, `TauCeti.Huber.exists_topologicalSpace_rat_huber_not_isPowerBounded`: discrete-to-`p`-adic sharpness witnesses on `ℚ →+* ℚ_[p]` and `ℚ →+* ℚ_[2]`.
- `TauCeti.Huber.map_subtype_topologicallyNilpotentIdeal_of_isAdic`, `TauCeti.Huber.canonicalReductionEquivQuotientRadicalOfIsAdic`, `TauCeti.Huber.map_subtype_topologicallyNilpotentIdeal_of_discrete`, `TauCeti.Huber.canonicalReductionEquivQuotientNilradicalOfDiscrete`: canonical reductions of adic and discrete rings.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Huber.CanonicalReduction.Basic` covering canonical reduction `A° / A°°` of Huber and nonarchimedean topological rings via power-bounded and topologically nilpotent subrings. (45 declarations; Huber 1993; Huber 1994; Huber 1996; Bosch 2014)

**Sources**: [Huber 1993](https://doi.org/10.1007/bf02571668), *Continuous valuations*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*; [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Wedhorn 2019](https://arxiv.org/abs/1910.05934), *Adic Spaces*


### Completion Invariance, Henselian Pairs, and Idempotent Lifting for Canonical Reductions

`PaperLib.RingTheory.Huber.CanonicalReduction.Henselian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Huber/CanonicalReduction/Henselian.lean) · 27 public theorems · 5 definitions · 642 lines

Building on `PaperLib.RingTheory.Huber.CanonicalReduction.Basic`, this module develops the completion invariance, Henselian structure, unit reflection, and idempotent lifting theory of `TauCeti.Huber.CanonicalReduction A`:

1. **Completion invariance**: Topological nilpotence is invariant under coercion to `Completion A` (`TauCeti.Huber.isTopologicallyNilpotent_completion_coe_iff`), giving an injective homomorphism `TauCeti.Huber.CanonicalReduction.toCompletionHom` for any nonarchimedean uniform topological commutative ring `A` and an isomorphism `TauCeti.Huber.CanonicalReduction.completionEquiv` for any Huber ring `A` (without Hausdorff or Noetherian hypotheses).
2. **Henselian structure of `(A°, A°°)`, unit reflection, and idempotent lifting**: Idempotents are power-bounded (`IsIdempotentElem.isPowerBounded`) and separated by `CanonicalReduction.mk` when `A` is Hausdorff (`TauCeti.Huber.CanonicalReduction.eq_of_isIdempotentElem_of_mk_eq`). Over any complete Hausdorff Huber ring `A`, `(A°, A°°)` is Henselian (`TauCeti.Huber.instHenselianRingPowerBoundedSubring`), `CanonicalReduction.mk A` reflects units (`TauCeti.Huber.isLocalHom_canonicalReductionMk`, `TauCeti.Huber.isUnit_canonicalReductionMk_iff`), and idempotents correspond bijectively across `A`, `A°`, and `CanonicalReduction A` in all characteristics (`TauCeti.Huber.CanonicalReduction.idempotentPowerBoundedEquiv`, `TauCeti.Huber.CanonicalReduction.idempotentEquiv`).

**Main declarations**

- `TauCeti.Huber.isTopologicallyNilpotent_completion_coe_iff`, `TauCeti.Huber.CanonicalReduction.toCompletionHom`, `TauCeti.Huber.CanonicalReduction.toCompletionHom_injective`, `TauCeti.Huber.CanonicalReduction.toCompletionHom_surjective`, `TauCeti.Huber.CanonicalReduction.completionEquiv`: completion invariance of `CanonicalReduction`.
- `IsIdempotentElem.isPowerBounded`, `IsIdempotentElem.mem_powerBoundedSubring`, `TauCeti.Huber.idempotentEquivPowerBounded`, `TauCeti.Huber.CanonicalReduction.eq_of_isIdempotentElem_of_mk_eq`: power-boundedness and Hausdorff uniqueness of idempotents.
- `TauCeti.Huber.topologicallyNilpotentIdeal_le_jacobson`, `TauCeti.Huber.instHenselianRingPowerBoundedSubring`, `TauCeti.Huber.isLocalHom_canonicalReductionMk`, `TauCeti.Huber.isUnit_canonicalReductionMk_iff`, `TauCeti.Huber.exists_isRoot_and_canonicalReductionMk_eq`, `TauCeti.Huber.existsUnique_isIdempotentElem_canonicalReductionMk_eq`, `TauCeti.Huber.CanonicalReduction.idempotentPowerBoundedEquiv`, `TauCeti.Huber.CanonicalReduction.idempotentEquiv`: Henselianity of `(A°, A°°)`, unit reflection, and characteristic-free idempotent equivalences.
- `TauCeti.Huber.not_isReduced_and_nontrivial_canonicalReduction_zmod_twelve`, `TauCeti.Huber.nontrivial_idempotent_lift_padic_prod`: concrete non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Huber.CanonicalReduction.Henselian` covering completion invariance, Henselianity of `A°`, and idempotent lifting between `A°` and its canonical reduction. (27 declarations; Huber 1996; Huber 1994; Bosch 2014; Wedhorn 2019)

**Sources**: [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Wedhorn 2019](https://arxiv.org/abs/1910.05934), *Adic Spaces*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Continuous Kähler Differentials: Universal Lifts, Functoriality, and Base-Ring Invariance

`PaperLib.RingTheory.Huber.Kaehler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Huber/Kaehler.lean) · 38 public theorems · 15 definitions · 987 lines

For an adic ring homomorphism `A → B` from a commutative topological ring `A` into a complete Hausdorff nonarchimedean commutative ring `B`, `TauCeti.Huber.ContinuousKaehlerDifferential A B` (`Ωᶜ[B⁄A] := I_{B/A} ⧸ I_{B/A}²`, where `I_{B/A} = ker(m_{B/A} : B ⊗̂_A B →+* B)`) is Huber's module of continuous Kähler differentials. Without assuming `A` or `B` to be Noetherian, the square `I_{B/A}²` need not be closed in `B ⊗̂_A B`; nevertheless, equipping the trivial square-zero extension `TrivSqZeroExt B M` with its symmetric `B`-bimodule structure and product uniformity yields an unconditional universal lifting property for continuous `A`-derivations into complete Hausdorff nonarchimedean `B`-modules, alongside unconditional functoriality along commutative squares and base-ring invariance under dense-image and localization extensions.

**Main declarations**

- `TrivSqZeroExt.instNonarchimedeanAddGroup`, `TrivSqZeroExt.instNonarchimedeanRing`, `TrivSqZeroExt.symmOpModule`, `TrivSqZeroExt.isCentralScalar_symmOpModule`, `TrivSqZeroExt.continuousSMul_symmOpModule`: nonarchimedean additive group and ring structures on `TrivSqZeroExt R M`, together with the canonical symmetric `Rᵐᵒᵖ`-module structure associated to a commutative semiring `R`.
- `TauCeti.Huber.ContinuousKaehlerDifferential.isClosed_ideal`, `TauCeti.Huber.ContinuousKaehlerDifferential.quotientIdealEquiv`, `TauCeti.Huber.ContinuousKaehlerDifferential.denseRange_idealFromKaehler`, `TauCeti.Huber.ContinuousKaehlerDifferential.closure_image_kaehlerIdeal`: closedness of the completed diagonal ideal `I_{B/A}`, the diagonal splitting `B ≃+* (B ⊗̂_A B) ⧸ I_{B/A}`, and density of the algebraic diagonal ideal inside `I_{B/A}`.
- `TauCeti.Huber.ContinuousKaehlerDifferential.liftFromIdeal`, `TauCeti.Huber.ContinuousKaehlerDifferential.lift`, `TauCeti.Huber.ContinuousKaehlerDifferential.continuous_lift_comp_fromIdeal`, `TauCeti.Huber.ContinuousKaehlerDifferential.lift_D`, `TauCeti.Huber.ContinuousKaehlerDifferential.existsUnique_lift`: universal lifting of continuous `A`-derivations `B → M` to `B`-linear maps `Ωᶜ[B⁄A] →ₗ[B] M` continuous on `I_{B/A}`.
- `TauCeti.Huber.ContinuousKaehlerDifferential.mapSemilinear_fromKaehler`, `TauCeti.Huber.ContinuousKaehlerDifferential.mapSemilinear_id_eq`, `TauCeti.Huber.ContinuousKaehlerDifferential.mapCongr`: compatibility of `TauCeti.Huber.ContinuousKaehlerDifferential.mapSemilinear` with `fromKaehler`, identity squares, and topological ring isomorphisms.
- `TauCeti.Huber.CompletedTensor.baseChangeRingEquivOfEq`, `TauCeti.Huber.CompletedTensor.baseChangeRingEquivOfDenseRange`, `TauCeti.Huber.CompletedTensor.baseChangeRingEquivOfIsLocalization`, `TauCeti.Huber.ContinuousKaehlerDifferential.baseChangeEquivOfDenseRange`, `TauCeti.Huber.ContinuousKaehlerDifferential.baseChangeEquivOfIsLocalization`: base-ring invariance `B ⊗̂_A B ≃+* B ⊗̂_{A'} B` and `Ωᶜ[B⁄A] ≃ₗ[B] Ωᶜ[B⁄A']` when `A → A'` has dense range or is a localization.
- `TauCeti.Huber.ContinuousKaehlerDifferential.nontrivial_trivSqZeroExt`: `[Nontrivial]` non-vacuity and separation witness on `TrivSqZeroExt A A`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Huber.Kaehler` covering continuous Kähler differentials on Huber rings constructed via closed ideals of completed symmetric square-zero extensions, plus completed base change. (38 declarations; Huber 1996; Huber 1994; Wedhorn 2019; Grothendieck & Dieudonné 1971)

**Sources**: [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*; [Wedhorn 2019](https://arxiv.org/abs/1910.05934), *Adic Spaces*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Continuous Kähler Differentials: Fundamental Sequences, Conormal Sequence, and Dual Derivations

`PaperLib.RingTheory.Huber.KaehlerSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Huber/KaehlerSequence.lean) · 29 public theorems · 12 definitions · 908 lines

Building on `PaperLib.RingTheory.Huber.Kaehler`, this module establishes the first fundamental sequence `C ⊗[B] Ωᶜ[B⁄A] → Ωᶜ[C⁄A] → Ωᶜ[C⁄B] → 0` for towers of adic homomorphisms `A → B → C`, the open-quotient conormal sequence `J / J² → C ⊗[B] Ωᶜ[B⁄A] → Ωᶜ[C⁄A] → 0` for open quotients `B ↠ C` with kernel `J`, and the dual exact sequences of continuous derivations `Derᶜ`.

**Main declarations**

- `TauCeti.Huber.ContinuousDerivation`: the submodule `Derᶜ_A(B, M)` of continuous `A`-derivations `B → M`.
- `TauCeti.Huber.ContinuousKaehlerDifferential.mapBaseChange`, `TauCeti.Huber.ContinuousKaehlerDifferential.mapTower`, `TauCeti.Huber.ContinuousKaehlerDifferential.isOpenQuotientMap_tensorBaseChange`, `TauCeti.Huber.ContinuousKaehlerDifferential.isOpenQuotientMap_completedTensorTower`, `TauCeti.Huber.ContinuousKaehlerDifferential.mapTower_comp_mapBaseChange`, `TauCeti.Huber.ContinuousKaehlerDifferential.mapTower_surjective`: first fundamental sequence `C ⊗[B] Ωᶜ[B⁄A] → Ωᶜ[C⁄A] → Ωᶜ[C⁄B] → 0`.
- `TauCeti.Huber.ContinuousKaehlerDifferential.kerCotangentModule`, `TauCeti.Huber.ContinuousKaehlerDifferential.kerCotangentToTensor`, `TauCeti.Huber.ContinuousKaehlerDifferential.kerCotangentToTensorC`, `TauCeti.Huber.ContinuousKaehlerDifferential.mapBaseChange_comp_kerCotangentToTensor`, `TauCeti.Huber.ContinuousKaehlerDifferential.mapBaseChange_comp_kerCotangentToTensorC`, `TauCeti.Huber.ContinuousKaehlerDifferential.map_id_surjective_of_isOpenQuotientMap`, `TauCeti.Huber.ContinuousKaehlerDifferential.mapBaseChange_surjective_of_isOpenQuotientMap`: open-quotient conormal sequence `J / J² → C ⊗[B] Ωᶜ[B⁄A] → Ωᶜ[C⁄A] → 0`.
- `TauCeti.Huber.ContinuousDerivation.restrictTower`, `TauCeti.Huber.ContinuousDerivation.restrictTower_injective`, `TauCeti.Huber.ContinuousDerivation.compAlgebraMap`, `TauCeti.Huber.ContinuousDerivation.exact_restrictTower_compAlgebraMap`, `TauCeti.Huber.ContinuousDerivation.pullbackQuotient`, `TauCeti.Huber.ContinuousDerivation.pullbackQuotient_injective`, `TauCeti.Huber.ContinuousDerivation.restrictKerCotangent`, `TauCeti.Huber.ContinuousDerivation.exact_pullbackQuotient_restrictKerCotangent`, `TauCeti.Huber.ContinuousDerivation.restrictKerCotangentC`, `TauCeti.Huber.ContinuousDerivation.exact_pullbackQuotient_restrictKerCotangentC`: dual exact sequences for `Derᶜ`.
- `TauCeti.Huber.isAdicHom_padicInt_to_padic`, `TauCeti.Huber.ContinuousKaehlerDifferential.nontrivial_baseChange_padic_two`: non-discrete `2`-adic Tate algebra witness `ℚ_[2]⟨X⟩` over `ℤ_[2]` and `ℚ_[2]`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Huber.KaehlerSequence` covering continuous derivations and the first fundamental exact sequence for continuous Kähler differentials over Huber rings. (29 declarations; Huber 1996; Wedhorn 2019; Grothendieck & Dieudonné 1971; Matsumura 1987)

**Sources**: [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Wedhorn 2019](https://arxiv.org/abs/1910.05934), *Adic Spaces*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Direct Products of Adic Topologies, Huber Rings, Adic Homomorphisms, and Huber Pairs

`PaperLib.RingTheory.Huber.Prod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Huber/Prod.lean) · 50 public theorems · 8 definitions · 947 lines

This module extends `TauCeti.RingTheory.Huber.Prod` from products of Tate rings and power-bounded subrings to the full direct-product theory of adic topologies, pairs of definition, general Huber rings, adic ring homomorphisms, rings of integral elements, Huber pairs, and canonical reductions.

**Main declarations**

- `Ideal.prod_mul_prod`, `Ideal.prod_pow`, `Ideal.radical_prod`, `Ideal.FG.prod`, `Ideal.fg_prod_iff`, `Ideal.map_ringHomProd`, `Ideal.map_prodMap`, `Ideal.quotientProdEquiv`: multiplicativity, powers, radicals, finite generation, homomorphic extension, and quotient ring isomorphisms `((R × S) ⧸ I.prod J) ≃+* (R ⧸ I) × (S ⧸ J)` for product ideals.
- `IsAdic.prod`, `isAdic_prod_iff`, `Ideal.adicTopology_prod`: componentwise characterization of `(I.prod J)`-adic topologies on `R × S` equipped with the product topology.
- `TauCeti.Huber.PairOfDefinition.prod`, `TauCeti.Huber.PairOfDefinition.prod_def`, `TauCeti.Huber.PairOfDefinition.prod_ringOfDefinition`, `TauCeti.Huber.PairOfDefinition.prod_idealOfDefinition`, `TauCeti.Huber.PairOfDefinition.prod_idealImage`, `TauCeti.Huber.PairOfDefinition.coe_prod_idealImage`, `TauCeti.Huber.PairOfDefinition.prod_extendedIdealOfDefinition`: product pairs of definition `P.prod Q` on `A × B` and their basic open subgroup filtrations and extended ideals.
- `TauCeti.Huber.IsHuberRing.instProd`, `TauCeti.Huber.isHuberRing_prod_iff`, `TauCeti.Huber.isTateRing_prod_iff`: two-way componentwise characterizations of Huber rings and Tate rings on `A × B`.
- `TauCeti.Huber.IsAdicHom.fst`, `TauCeti.Huber.IsAdicHom.snd`, `TauCeti.Huber.IsAdicHom.prod`, `TauCeti.Huber.isAdicHom_prod_iff`, `TauCeti.Huber.IsAdicHom.prodMap`, `TauCeti.Huber.isAdicHom_prodMap_iff`: adicness of coordinate projections, paired ring homomorphisms `f.prod g`, and product ring homomorphisms `f.prodMap g`.
- `Subring.isIntegrallyClosedIn_prod_iff`, `Subring.isIntegrallyClosedIn_prod`, `TauCeti.Huber.IsRingOfIntegralElements.prod`, `TauCeti.Huber.isRingOfIntegralElements_prod_iff`: componentwise integral closedness and rings of integral elements in product rings.
- `TauCeti.Huber.Pair.prod`, `TauCeti.Huber.Pair.Hom.fst`, `TauCeti.Huber.Pair.Hom.snd`, `TauCeti.Huber.Pair.Hom.prod`, `TauCeti.Huber.Pair.Hom.prod_unique`, `TauCeti.Huber.Pair.Hom.prodEquiv`: categorical binary products of Huber pairs and their universal hom-set equivalence.
- `TauCeti.Huber.map_powerBoundedSubringProdEquiv_topologicallyNilpotentIdeal`, `TauCeti.Huber.canonicalReductionProdEquiv`: transport of topologically nilpotent ideals along `(A × B)° ≃+* A° × B°` and the induced ring isomorphism of canonical reductions `CanonicalReduction (A × B) ≃+* CanonicalReduction A × CanonicalReduction B`.
- `TauCeti.Huber.not_isTateRing_padicInt_prod_padicInt`, `TauCeti.Huber.not_isTateRing_padic_prod_padicInt`, `TauCeti.Huber.isHuberRing_padicInt_two_prod_three`, `TauCeti.Huber.isHuberRing_padic_two_prod_padicInt_three`, `TauCeti.Huber.isTateRing_padic_two_prod_three`: nontrivial `p`-adic product witnesses separating `IsHuberRing (A × B)` from `IsTateRing (A × B)`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Huber.Prod` covering finite products of pairs of definition, Huber rings, Tate rings, adic homomorphisms, Huber pairs, and canonical reductions. (50 declarations; Huber 1993; Huber 1994; Huber 1996; Wedhorn 2019)

**Sources**: [Huber 1993](https://doi.org/10.1007/bf02571668), *Continuous valuations*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*; [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Wedhorn 2019](https://arxiv.org/abs/1910.05934), *Adic Spaces*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*


### Finite-Product Huber Ring Adic Pairs, Max Gauge Norms, and Uniformization Commutation

`PaperLib.RingTheory.Huber.ProdTateGauge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Huber/ProdTateGauge.lean) · 35 public theorems · 13 definitions · 836 lines

This module connects Tate-Huber gauge norms, spectral seminorms, spectral topologies, and uniformizations (`TauCeti.RingTheory.Huber.TateGauge.*`) with the finite-product theory of Huber rings, pairs of definition, adic topologies, and quotient rings (`PaperLib.RingTheory.Huber.Prod`).

**Main definitions**

- `PaperLib.RingTheory.Huber.adicLevelQuotientProdEquiv`: canonical ring isomorphism `((R × S) ⧸ (I.prod J) ^ n) ≃+* (R ⧸ I ^ n) × (S ⧸ J ^ n)` at adic level `n`.
- `PaperLib.RingTheory.Huber.pairOfDefinitionProdQuotientEquiv`: adic-level quotient isomorphism for a product pair of definition `P.prod Q`.
- `PaperLib.RingTheory.Huber.prodTateNormDatum`: Tate norm datum on `A × B` with ring of definition `A₀ × B₀`, diagonal pseudo-uniformizer `(ϖ_A, ϖ_B)`, and shared radius `r`.
- `PaperLib.RingTheory.Huber.spectralTopProdEquiv`: topological ring isomorphism `SpectralTop (A × B) ≃+* SpectralTop A × SpectralTop B`.
- `PaperLib.RingTheory.Huber.uniformizationProdEquiv`: topological ring isomorphism `Uniformization (A × B) ≃+* Uniformization A × Uniformization B`.
- `PaperLib.RingTheory.Huber.pairUniformizationProdHom` and `PaperLib.RingTheory.Huber.pairUniformizationProdInvHom`: mutually inverse morphisms of Huber pairs showing `(S.prod T).uniformization ≅ S.uniformization.prod T.uniformization`.
- `PaperLib.RingTheory.Huber.prodPadicTwoThreeDatum`: concrete Tate norm datum on `ℚ_[2] × ℚ_[3]` with diagonal pseudo-uniformizer `(2, 3)` and common radius `1 / 2`.

**Main results**

- `PaperLib.RingTheory.Huber.productHuber_isAdic_ringOfDefinition`: `P.prod Q` has ring of definition `P.ringOfDefinition.prod Q.ringOfDefinition`, finitely generated ideal of definition, and adic topology matching both `(P.prod Q).idealOfDefinition` and `P.idealOfDefinition.prod Q.idealOfDefinition`.
- `PaperLib.RingTheory.Huber.quotientProdEquiv_adicLevel_simp`: evaluation formula for `adicLevelQuotientProdEquiv` on quotient classes modulo `(I.prod J) ^ n`, together with inverse evaluation and transition-map compatibility.
- `PaperLib.RingTheory.Huber.productTateNorm_eq_max_componentNorm`: the Tate gauge norm of `prodTateNormDatum dA dB hr` equals `max (tateNorm dA p.1) (tateNorm dB p.2)` identically, and likewise for `tateRingNorm`, `tateNormedCommRing`, and `spectralSeminorm`.
- `PaperLib.RingTheory.Huber.isHomeomorph_spectralTopProdEquiv` and `PaperLib.RingTheory.Huber.isHomeomorph_uniformizationProdEquiv`: both the spectral topology and uniformization commute topologically and algebraically with finite products.
- `PaperLib.RingTheory.Huber.pairUniformizationProdHom_comp_inv` and `PaperLib.RingTheory.Huber.pairUniformizationProdInvHom_comp_fwd`: Huber-pair uniformization commutes with finite products up to canonical isomorphism.

**Literature-linked results**

- *theorem, close match* — Adic ring-of-definition and diagonal pseudo-uniformizer structure on finite products of Huber/Tate rings, identity of product Tate gauge norms and spectral seminorms with componentwise maxima, and topological/Huber-pair commutation of uniformization with finite products. (35 declarations; Huber 1993; Huber 1996; Scholze & Weinstein 2020)

**Sources**: [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Huber 1993](https://doi.org/10.1007/bf02571668), *Continuous valuations*


### Topological Unit Groups, Principal Units, Jacobson Radicals, and Invertible Matrices

`PaperLib.RingTheory.Huber.TopologicalUnitGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Huber/TopologicalUnitGroup.lean) · 61 public theorems · 7 definitions · 898 lines

Over an arbitrary topological ring `R`, the unit group `Rˣ` is topologized via the two-sided embedding `u ↦ (u, u⁻¹) ∈ R × Rᵐᵒᵖ`, and the subspace topology inherited from `Rˣ ⊆ R` need not make multiplicative inversion continuous. Over a complete Hausdorff Huber ring `A`, however, the Neumann series expansion around each unit forces `Ring.inverse` to be continuous on the open unit locus `{a : A | IsUnit a}` (bounding higher powers in the Neumann remainder by absorbing them against the boundedness of a ring of definition `A₀ ⊆ A`). Consequently, the coercion `Units.val : Aˣ → A` and the general linear group inclusion `GL n A → Matrix n n A` are open topological embeddings (`IsOpenUnits`), the principal units `U₁(A) := {u : Aˣ | IsTopologicallyNilpotent (u - 1)}` form a clopen subgroup of `Aˣ` homeomorphic to `{a : A | IsTopologicallyNilpotent a}`, the unit group `Aˣ` is a nonarchimedean topological group, every topologically nilpotent ideal lies in the closed Jacobson radical `Ring.jacobson A`, and every proper ideal has proper topological closure.

**Main declarations**

- `Huber.ringInverse_one_sub`, `Huber.ringInverse_one_add`: geometric series formulas for `Ring.inverse (1 - z)` and `Ring.inverse (1 + a)` in complete Hausdorff nonarchimedean topological rings.
- `Huber.continuousAt_ringInverse_of_isUnit`: `Ring.inverse` is continuous at every unit of a complete Hausdorff Huber ring `A`.
- `Huber.exists_nhds_subset_isUnit_ringInverse_mem`, `Huber.continuousOn_ringInverse_isUnit`: explicit unit-neighbourhood inversion continuity and continuity of `Ring.inverse` on the open unit subset `{a : A | IsUnit a}`.
- `Huber.isEmbedding_units_val`, `Huber.isInducing_units_val`, `Huber.isOpenEmbedding_units_val`, `Huber.instIsOpenUnits`, `Huber.instTopologicalSpaceUnits_eq_induced`: the coercion `Units.val : Aˣ → A` is an open topological embedding identifying the group topology on `Aˣ` with the subspace topology.
- `Huber.nhds_units_eq_comap`, `Huber.continuous_into_units_iff`: neighbourhood and continuity characterizations for `Aˣ` via the ambient topology of `A`.
- `Huber.topologicallyNilpotentOpenAddSubgroup`: the clopen additive subgroup `{a : A | IsTopologicallyNilpotent a}` of any Huber ring `A`, with `Huber.isClosed_setOf_isTopologicallyNilpotent`, `Huber.isClopen_setOf_isTopologicallyNilpotent`, and upstream carrier bridges `Huber.coe_topologicallyNilpotentOpenAddSubgroup_eq_coe_topologicallyNilpotentIdeal` and `Huber.topologicallyNilpotentAddEquiv` identifying it with `TauCeti.Huber.topologicallyNilpotentIdeal A`.
- `Huber.isTopologicallyNilpotent_inv_sub_one`: if `(u : A) - 1` is topologically nilpotent in a complete Hausdorff Huber ring, then so is `(↑u⁻¹ : A) - 1`.
- `Huber.principalUnits`, `Huber.PairOfDefinition.principalUnitsSubgroup`: the clopen subgroup `U₁(A) ≤ Aˣ` of principal units and the filtration of open congruence subgroups associated to a pair of definition, with `Huber.isClosed_principalUnits`, `Huber.isClopen_principalUnits`, `Huber.PairOfDefinition.principalUnitsSubgroup_le_principalUnits`, `Huber.coe_mem_powerBoundedSubring_of_mem_principalUnits`, and `Huber.coe_inv_mem_powerBoundedSubring_of_mem_principalUnits`.
- `Huber.instNonarchimedeanGroupUnits`: the unit group `Aˣ` of a complete Hausdorff Huber ring is a `NonarchimedeanGroup` (scoped to `Huber`).
- `Huber.unitOneAddOfIsTopologicallyNilpotent`, `Huber.topologicallyNilpotentHomeomorphPrincipalUnits`: the homeomorphism `{a : A | IsTopologicallyNilpotent a} ≃ₜ principalUnits A` given by `a ↦ 1 + a` and `u ↦ u - 1`.
- `Huber.le_jacobson_of_forall_isTopologicallyNilpotent`, `Huber.radical_le_jacobson_of_isAdic`, `Huber.closure_ne_top_of_ne_top`, `Huber.closure_eq_top_iff`, `Huber.isClosed_jacobson`, `Huber.jacobson_closure_eq`: Jacobson radical and proper ideal closure properties over complete Hausdorff Huber rings.
- `Huber.isOpen_setOf_isUnit_matrix`, `Huber.continuousAt_ringInverse_matrix_of_isUnit`, `Huber.continuousOn_ringInverse_matrix_isUnit`, `Huber.continuousAt_inv_matrix_of_isUnit`, `Huber.continuousOn_inv_matrix_isUnit`, `Huber.isEmbedding_generalLinearGroup_val`, `Huber.isInducing_generalLinearGroup_val`, `Huber.isOpenEmbedding_generalLinearGroup_val`, `Huber.instIsOpenUnitsMatrix`: openness of invertible matrices, continuity of matrix inversion, and open topological embedding of `Matrix.GeneralLinearGroup n A`.
- `Huber.PadicInt.mem_principalUnits_iff`, `Huber.exists_mem_ne_one_and_notMem_principalUnits_padicInt_three`, `Huber.exists_mem_and_exists_notMem_principalUnits_int`, `Huber.exists_isUnit_and_not_isUnit_matrix_fin_two_int`: `p`-adic and discrete witnesses for principal units and invertible matrices.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Huber.TopologicalUnitGroup` covering openness of unit groups `Rˣ` and `GL_n(R)`, continuous inversion, principal units `1 + R°°`, and topological Jacobson-radical bounds in Huber rings. (59 declarations; Huber 1993; Huber 1996; Wedhorn 2019; Bosch, Güntzer & Remmert 1984)

**Sources**: [Huber 1993](https://doi.org/10.1007/bf02571668), *Continuous valuations*; [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Wedhorn 2019](https://arxiv.org/abs/1910.05934), *Adic Spaces*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Two-Sided Restricted Laurent Series: Quotient Presentation and Universal Evaluation Property

`PaperLib.RingTheory.Huber.TwoSidedEvaluation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Huber/TwoSidedEvaluation.lean) · 47 public theorems · 7 definitions · 1,034 lines

Building on `PaperLib.RingTheory.Huber.TwoSidedSeries`, this module establishes the topological `A`-algebra isomorphism `A⟨X₀, X₁⟩ ⧸ (1 - X₀ X₁) ≃ₐ[A] A⟨X, X⁻¹⟩` for a complete Hausdorff nonarchimedean commutative ring `A`, deduces that `A⟨X, X⁻¹⟩` inherits Huber, adic, and Tate structures whenever `A` possesses them, and proves the universal evaluation property for continuous ring homomorphisms `A⟨X, X⁻¹⟩ →+* B` and `A`-algebra homomorphisms `A⟨X, X⁻¹⟩ →ₐ[A] B` at units `u ∈ Bˣ` with both `u` and `u⁻¹` power-bounded.

**Main definitions**

- `PaperLib.RingTheory.Huber.twoSidedFromBivariate`: canonical continuous `A`-algebra homomorphism `A⟨X₀, X₁⟩ →ₐ[A] A⟨X, X⁻¹⟩` sending `X₀ ↦ X` and `X₁ ↦ X⁻¹`.
- `PaperLib.RingTheory.Huber.laurentQuotientToTwoSidedAlgEquiv`, `PaperLib.RingTheory.Huber.laurentQuotientToTwoSidedHomeomorph`: topological `A`-algebra isomorphism and bundled homeomorphism `A⟨X₀, X₁⟩ ⧸ (1 - X₀ X₁) ≃ₐ[A] A⟨X, X⁻¹⟩`.
- `PaperLib.RingTheory.Huber.twoSidedEvalHom`, `PaperLib.RingTheory.Huber.twoSidedEvalAlgHom`: universal evaluation ring and `A`-algebra homomorphisms `A⟨X, X⁻¹⟩ → B` sending `f` to `∑' n : ℤ, φ (f n) * uⁿ`.

**Main results**

- `PaperLib.RingTheory.Huber.isWeightBounded_twoSidedPair`, `PaperLib.RingTheory.Huber.existsUnique_continuous_ringHom_twoSidedFromBivariate`, `PaperLib.RingTheory.Huber.existsUnique_continuous_algHom_twoSidedFromBivariate`, `PaperLib.RingTheory.Huber.continuous_twoSidedIncludeNonneg`, `PaperLib.RingTheory.Huber.continuous_twoSidedIncludeNonpos`, `PaperLib.RingTheory.Huber.twoSidedFromBivariate_weightedRename_castSuccEmb`, `PaperLib.RingTheory.Huber.twoSidedFromBivariate_weightedRename_succEmb`, `PaperLib.RingTheory.Huber.laurentIdeal_le_ker_twoSidedFromBivariate`: construction, uniqueness, and one-sided compatibility of the bivariate evaluation map `Ψ`.
- `PaperLib.RingTheory.Huber.twoSidedFromBivariate_surjective`, `PaperLib.RingTheory.Huber.image_twoSidedFromBivariate_weightedNhd`, `PaperLib.RingTheory.Huber.isOpenMap_twoSidedFromBivariate`, `PaperLib.RingTheory.Huber.isOpenQuotientMap_twoSidedFromBivariate`, `PaperLib.RingTheory.Huber.ker_twoSidedFromBivariate`, `PaperLib.RingTheory.Huber.isHomeomorph_laurentQuotientToTwoSidedAlgEquiv`: open quotient presentation `A⟨X₀, X₁⟩ ⧸ (1 - X₀ X₁) ≃ₐ[A] A⟨X, X⁻¹⟩` and its homeomorphism property.
- `PaperLib.RingTheory.Huber.isHuberRing_twoSidedRestrictedSubmodule`, `PaperLib.RingTheory.Huber.isAdicHom_algebraMap_twoSidedRestrictedSubmodule`, `PaperLib.RingTheory.Huber.isTateRing_twoSidedRestrictedSubmodule`: inheritance of Huber, adic, and Tate structures by `A⟨X, X⁻¹⟩`.
- `PaperLib.RingTheory.Huber.isBounded_range_zpow_of_isPowerBounded`, `PaperLib.RingTheory.Huber.zeroAtFilter_cofinite_twoSidedEvalTerm`, `PaperLib.RingTheory.Huber.summable_twoSidedEvalTerm`, `PaperLib.RingTheory.Huber.hasSum_twoSidedEvalHom`, `PaperLib.RingTheory.Huber.continuous_twoSidedEvalHom`, `PaperLib.RingTheory.Huber.existsUnique_continuous_ringHom_twoSidedRestrictedSubmodule`, `PaperLib.RingTheory.Huber.continuous_twoSidedEvalAlgHom`, `PaperLib.RingTheory.Huber.existsUnique_continuous_algHom_twoSidedRestrictedSubmodule`: universal evaluation property of `A⟨X, X⁻¹⟩` at units `u ∈ Bˣ` with `u` and `u⁻¹` power-bounded.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*


### Two-Sided Restricted Laurent Series: Laurent Variables and Degree-Reversal Involution

`PaperLib.RingTheory.Huber.TwoSidedSeries.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Huber/TwoSidedSeries/Basic.lean) · 34 public theorems · 6 definitions · 366 lines

For a complete Hausdorff nonarchimedean commutative ring `A`, the `A`-algebra `twoSidedRestrictedSubmodule A A` of two-sided restricted Laurent series `A⟨X, X⁻¹⟩` consists of `ℤ`-indexed coefficient families tending to `0` along the cofinite filter on `ℤ`, multiplied by discrete additive convolution `(f * g) n = ∑_{i + j = n} f i * g j`. This module constructs the distinguished Laurent variables `X` and `X⁻¹`, bundles `X` as a unit in `A⟨X, X⁻¹⟩ˣ`, and builds the involutive degree-reversal `A`-algebra automorphism `σ((f_n)) = (f_{-n})`.

**Main declarations**

- `TauCeti.Huber.twoSidedX`, `TauCeti.Huber.twoSidedXInv`, `TauCeti.Huber.twoSidedXUnit`: the distinguished Laurent variables `X = 1 · X¹`, `X⁻¹ = 1 · X⁻¹`, and bundled unit `X ∈ A⟨X, X⁻¹⟩ˣ`.
- `TauCeti.Huber.coe_sum_twoSidedMonomial_apply`, `TauCeti.Huber.coe_mul_twoSidedMonomial_one`, `TauCeti.Huber.twoSidedX_pow`, `TauCeti.Huber.twoSidedXInv_pow`, `TauCeti.Huber.val_twoSidedXUnit_zpow`: coefficient formulas for finite Laurent sums, monomial shifts, and integer powers of `X`.
- `TauCeti.Huber.twoSidedInvolution`, `TauCeti.Huber.twoSidedInvolutionLinearEquiv`, `TauCeti.Huber.twoSidedInvolutionAlgEquiv`: the involutive degree-reversal automorphism `σ((f_n)) = (f_{-n})` of `A⟨X, X⁻¹⟩`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Huber.TwoSidedSeries.Basic` covering bilateral formal Laurent series generators `X`, `X⁻¹` and coefficient-reversal involutions on two-sided series modules. (34 declarations; Huber 1996; Bosch 2014; Wedhorn 2019; Scholze & Weinstein 2020)

**Sources**: [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Wedhorn 2019](https://arxiv.org/abs/1910.05934), *Adic Spaces*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*


### Two-Sided Restricted Laurent Series: One-Sided Embeddings and Exact Degree-Splitting Row

`PaperLib.RingTheory.Huber.TwoSidedSeries.ExactRow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Huber/TwoSidedSeries/ExactRow.lean) · 29 public theorems · 8 definitions · 563 lines

Over any nonarchimedean commutative ring `A`, this module constructs the injective `A`-linear one-sided embeddings `j_+ : A⟨ζ⟩ →ₗ[A] A⟨X, X⁻¹⟩` and `j_- = σ ∘ j_+ : A⟨η⟩ →ₗ[A] A⟨X, X⁻¹⟩`, the nonnegative and shifted-negative degree truncations `twoSidedPosPart` and `twoSidedNegShiftPart`, and proves exactness of the degree-splitting row `0 → A → A⟨ζ⟩ × A⟨η⟩ → A⟨X, X⁻¹⟩ → 0`. When `A` is moreover complete and Hausdorff, `j_+` and `j_-` are upgraded to injective `A`-algebra homomorphisms sending `ζ ↦ X` and `η ↦ X⁻¹`.

**Main declarations**

- `TauCeti.Huber.twoSidedIncludeNonnegLinearMap`, `TauCeti.Huber.twoSidedIncludeNonposLinearMap`, `TauCeti.Huber.twoSidedIncludeNonnegLinearMap_injective`, `TauCeti.Huber.twoSidedIncludeNonposLinearMap_injective`: injective `A`-linear one-sided embeddings over arbitrary nonarchimedean commutative rings.
- `TauCeti.Huber.twoSidedPosPart`, `TauCeti.Huber.twoSidedNegShiftPart`: nonnegative and shifted-negative degree truncations `A⟨X, X⁻¹⟩ → A⟨ζ⟩`.
- `TauCeti.Huber.twoSidedDiffLinearMap`, `TauCeti.Huber.twoSidedDiffLinearMap_surjective`, `TauCeti.Huber.exact_algebraMap_twoSidedDiffLinearMap`: the difference map `μ(g, h) = j_+(g) - j_-(h)` and exactness of `0 → A → A⟨ζ⟩ × A⟨η⟩ → A⟨X, X⁻¹⟩ → 0`.
- `TauCeti.Huber.twoSidedIncludeNonneg`, `TauCeti.Huber.twoSidedIncludeNonpos`, `TauCeti.Huber.twoSidedIncludeNonneg_injective`, `TauCeti.Huber.twoSidedIncludeNonpos_injective`: injective `A`-algebra embeddings over complete Hausdorff nonarchimedean commutative rings.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Huber.TwoSidedSeries.ExactRow` covering nonnegative/nonpositive series embeddings and the exact splitting row on bilateral formal series over commutative rings. (29 declarations; Huber 1996; Bosch 2014; Wedhorn 2019; Scholze & Weinstein 2020)

**Sources**: [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Wedhorn 2019](https://arxiv.org/abs/1910.05934), *Adic Spaces*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*


### Two-Sided Restricted Laurent Series: Uniform-Convergence Topology

`PaperLib.RingTheory.Huber.TwoSidedSeries.Topology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Huber/TwoSidedSeries/Topology.lean) · 32 public theorems · 4 definitions · 479 lines

For a complete Hausdorff nonarchimedean commutative ring `A`, this module equips the `A`-algebra `twoSidedRestrictedSubmodule A A` of two-sided restricted Laurent series `A⟨X, X⁻¹⟩` with its uniform-convergence nonarchimedean ring topology, generated at `0` by the additive subgroups `W⟨X, X⁻¹⟩ = {f ∈ A⟨X, X⁻¹⟩ | ∀ n : ℤ, f n ∈ W}` as `W` ranges over open additive subgroups of `A`. It proves that `A⟨X, X⁻¹⟩` is complete and Hausdorff, that the structure map `A →+* A⟨X, X⁻¹⟩` and degree-reversal involution `σ` are continuous, that `X` and `X⁻¹` are power-bounded, and that finite Laurent polynomials are dense in `A⟨X, X⁻¹⟩`.

**Main declarations**

- `TauCeti.Huber.twoSidedNhd`, `TauCeti.Huber.twoSidedNhd_subgroups_basis`, `TauCeti.Huber.twoSidedTopology`, `TauCeti.Huber.twoSidedUniformSpace`, `TauCeti.Huber.hasBasis_nhds_zero_twoSidedTopology`: basic neighbourhoods `W⟨X, X⁻¹⟩` and the uniform-convergence ring topology and uniformity on `A⟨X, X⁻¹⟩`.
- `TauCeti.Huber.t0Space_twoSidedRestrictedSubmodule`, `TauCeti.Huber.completeSpace_twoSidedRestrictedSubmodule`: Hausdorffness and completeness of `A⟨X, X⁻¹⟩`.
- `TauCeti.Huber.continuous_algebraMap_twoSidedRestrictedSubmodule`, `TauCeti.Huber.continuous_twoSidedInvolutionAlgEquiv`, `TauCeti.Huber.twoSidedInvolutionHomeomorph`: continuity of the structure map and involution.
- `TauCeti.Huber.isBounded_range_twoSidedXUnit_zpow`, `TauCeti.Huber.isPowerBounded_twoSidedX`, `TauCeti.Huber.isPowerBounded_twoSidedXInv`: power-boundedness of `X` and `X⁻¹`.
- `TauCeti.Huber.dense_laurentPolynomials_twoSidedRestrictedSubmodule`, `TauCeti.Huber.twoSidedRestrictedSubmodule_ringHom_ext_of_continuous`, `TauCeti.Huber.instNontrivial_twoSidedRestrictedSubmodule`: density of finite Laurent polynomials, continuous ring-homomorphism extensionality, and nontriviality.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Huber.TwoSidedSeries.Topology` covering nonarchimedean ideal-adic neighborhoods, completeness, continuity of the reversal involution, and density of Laurent polynomials in restricted bilateral series. (32 declarations; Huber 1996; Huber 1994; Bosch 2014; Wedhorn 2019)

**Sources**: [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Wedhorn 2019](https://arxiv.org/abs/1910.05934), *Adic Spaces*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*


