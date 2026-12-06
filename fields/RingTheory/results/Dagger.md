# Dagger

Area `PaperLib.RingTheory.Dagger` of DeepMind's PaperLib: 16 modules, 509 public theorems, 147 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CompletionAdjunction` | 60 | Universal Completion Adjunction, Supremum Seminorms, and Universal Catenarity for Dagger Algebras |
| `DeRhamComplex/Cohomology` | 38 | Overconvergent de Rham Cohomology, Functoriality, and Degree Vanishing |
| `DeRhamComplex/ExteriorDiff` | 33 | Overconvergent Exterior Calculus and Coordinate Exterior Differential |
| `HenselianLift/Basic` | 37 | Universal Extension and Monsky–Washnitzer Quotient Criteria for Weak Completions |
| `HenselianLift/Henselian` | 5 | Henselian Pair Structure of Integral Monsky–Washnitzer Algebras and Weak Completions |
| `HenselianLift/SmoothLift` | 23 | Smooth and Étale Morphism Lifting, Flatness, Uniqueness, and Generic Fibre |
| `LaurentBridge/Basic` | 29 | Two-Sided Restricted Embeddings, Unit-Circle Evaluation, and Univariate Dagger Bridges |
| `LaurentBridge/Hyperbola` | 20 | Hyperbola Presentation and Dagger Structure of `OverconvergentLaurent` |
| `LaurentBridge/Pushout` | 23 | Overconvergent Pushouts of Presented Dagger Algebras and `2`-Adic Witness |
| `LaurentDeRham` | 86 | Overconvergent Bilateral Laurent de Rham Cohomology |
| `MonskyWashnitzerCohomology` | 35 | Monsky–Washnitzer Cohomology and Smooth Lift Invariance |
| `OmegaSequence/Completion` | 16 | Faithfully Flat Completion Comparison and Conormal Sharpness Witnesses |
| `OmegaSequence/ExactSequence` | 24 | First Fundamental and Conormal Exact Sequences for Finite Differentials |
| `OmegaSequence/Functoriality` | 39 | Semilinear Functoriality, Derivation Lifting, and Chain Rule for Finite Differentials |
| `PoincareLemma/Acyclicity` | 17 | The Overconvergent Poincaré Lemma and Characteristic-`p` Sharpness |
| `PoincareLemma/FibreHomotopy` | 24 | Zero-Evaluation Retraction and Fibre-Integration Homotopy on Washnitzer Algebras |

### Universal Completion Adjunction, Supremum Seminorms, and Universal Catenarity for Dagger Algebras

`PaperLib.RingTheory.Dagger.CompletionAdjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Dagger/CompletionAdjunction.lean) · 60 public theorems · 10 definitions · 933 lines

Let `K` be a complete nontrivially normed ultrametric field and let `A` be a `K`-dagger algebra (`TauCeti.Dagger.IsDaggerAlgebra K A`) with affinoid completion `τ_A : A →ₐ[K] completion K A` (`TauCeti.Dagger.toCompletion K A`). Although `completion K A` is defined via a chosen minimal Monsky–Washnitzer presentation `presentation K A : W_n(K) ↠ A`, this module establishes that `completion K A` is the universal affinoid `K`-algebra receiving a `K`-algebra homomorphism from `A`, making `A ↦ completion K A` a left adjoint functor independent of presentation, and uses this adjunction together with Monsky–Washnitzer regularity to develop the spectral seminorm and catenary dimension theory of dagger algebras:

1. **Universal completion adjunction (`completionLift`, `completionAlgHomEquiv`)**: Every `K`-algebra homomorphism `ψ : A →ₐ[K] B` into an affinoid `K`-algebra `B` factors uniquely through `toCompletion K A`, inducing a canonical bijection `(completion K A →ₐ[K] B) ≃ (A →ₐ[K] B)` given by precomposition with `toCompletion K A`.
2. **Functoriality and presentation independence (`completionMap`, `completionCongr`, `completionPresentationEquiv`)**: Every `K`-algebra homomorphism `φ : A →ₐ[K] A'` between `K`-dagger algebras induces a unique completion homomorphism `completionMap φ : completion K A →ₐ[K] completion K A'` compatible with `toCompletion`, respecting identities, composition, and `K`-algebra isomorphisms (`completionCongr`); moreover, any surjective presentation `π : W_m(K) ↠ A` yields a canonical `K`-algebra isomorphism `(T_m(K) ⧸ (ker π) T_m(K)) ≃ₐ[K] completion K A` (`completionPresentationEquiv π hπ`) compatible with `π` and `toCompletion K A`, and for `W_n(K)` itself identifies `completion K W_n(K)` with the unit-radius Tate algebra `T_n(K)` (`completionWashnitzerEquiv`).
3. **Supremum seminorm invariance, maximum modulus principle, and nilradical criterion**: Pullback along `toCompletion K A` preserves point norms and identifies the supremum seminorms of `A` and `completion K A` (`supSeminorm_toCompletion`). Consequently, `supSeminorm K` on any `K`-dagger algebra `A` is a power-multiplicative nonarchimedean `K`-algebra seminorm (`IsDaggerAlgebra.supRingSeminorm`), attains its maximum at a classical point when `A` is nontrivial (`IsDaggerAlgebra.exists_pointNorm_eq_supSeminorm`), has kernel equal to the nilradical (`IsDaggerAlgebra.supSeminorm_eq_zero_iff`), contracts along `K`-algebra maps of dagger algebras (`IsDaggerAlgebra.supSeminorm_map_le`), and is preserved by injective integral `K`-algebra maps into `A` (`IsDaggerAlgebra.supSeminorm_map_of_isIntegral`).
4. **Universal catenarity (`washnitzerAlgebra.isUniversallyCatenary`, `IsDaggerAlgebra.isUniversallyCatenary`)**: Over any complete ultrametric normed field `F` (including trivially normed fields), every finite-variable Monsky–Washnitzer algebra and every `F`-dagger algebra is universally catenary, so every algebra of finite type over an `F`-dagger algebra is catenary.
5. **Domain-authentic witnesses over `DualNumber K` and `washnitzerAlgebra (Fin 1) K`**: Concrete `2`-adic and general nonarchimedean witnesses contrasting the nonreduced dagger algebra `K[ε]` (where `ε ≠ 0` and `toCompletion K K[ε] ε ≠ 0` while `supSeminorm K ε = 0`) against the reduced overconvergent disc `W_1(K)` (where `supSeminorm K (X 0) = 1` and `toCompletion` is injective with dense range yet strictly non-surjective).

**Main declarations**

- `TauCeti.Dagger.completion_algHom_ext`, `TauCeti.Dagger.existsUnique_completion_lift`, `TauCeti.Dagger.completionLift`, `TauCeti.Dagger.completionAlgHomEquiv`: universal mapping property and hom-set adjunction bijection for `TauCeti.Dagger.toCompletion`.
- `TauCeti.Dagger.completionMap`, `TauCeti.Dagger.completionCongr`: functoriality of affinoid completion on `K`-algebra homomorphisms and isomorphisms between `K`-dagger algebras.
- `TauCeti.Dagger.presentationToCompletion`, `TauCeti.Dagger.completionPresentationEquiv`, `TauCeti.Dagger.completionWashnitzerEquiv`: canonical presentation-independence isomorphism `(T_m(K) ⧸ (ker π) T_m(K)) ≃ₐ[K] completion K A` for any surjection `π : W_m(K) ↠ A`, and specialization `T_n(K) ≃ₐ[K] completion K W_n(K)`.
- `TauCeti.Dagger.pointNorm_maximalSpectrumComap_toCompletion`, `TauCeti.Dagger.supSeminorm_toCompletion`: invariance of point norms and supremum seminorms along `toCompletion K A`.
- `TauCeti.Dagger.IsDaggerAlgebra.supRingSeminorm`, `TauCeti.Dagger.IsDaggerAlgebra.exists_pointNorm_eq_supSeminorm`, `TauCeti.Dagger.IsDaggerAlgebra.supSeminorm_eq_zero_iff`, `TauCeti.Dagger.IsDaggerAlgebra.isReduced_iff_supSeminorm_eq_zero`, `TauCeti.Dagger.IsDaggerAlgebra.supSeminorm_map_le`, `TauCeti.Dagger.IsDaggerAlgebra.supSeminorm_map_of_isIntegral`: bundled supremum ring seminorm, maximum modulus principle, nilradical kernel characterization, contraction, and integral-injective isometry on `K`-dagger algebras.
- `TauCeti.Dagger.washnitzerAlgebra.isUniversallyCatenary`, `TauCeti.Dagger.IsDaggerAlgebra.isUniversallyCatenary`: universal catenarity of Monsky–Washnitzer algebras and `F`-dagger algebras over any complete ultrametric normed field.
- `TauCeti.Dagger.dualNumber_isDaggerAlgebra`, `TauCeti.Dagger.dualNumber_eps_supSeminorm_and_toCompletion_ne_zero`, `TauCeti.Dagger.not_surjective_toCompletion_washnitzerAlgebra`, `TauCeti.Dagger.washnitzerAlgebra_fin_one_witness`, `TauCeti.Dagger.padic_dualNumber_and_washnitzer_witness`: domain-authentic witnesses contrasting nonreduced dual numbers and reduced overconvergent power series.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://openalex.org/W651342831), *Non-Archimedean Analysis: A Systematic Approach to Rigid Analytic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Fulton 1969](https://doi.org/10.1090/s0002-9904-1969-12250-0), *A note on weakly complete algebras*; [Grosse-Klönne 2000](https://doi.org/10.1515/crll.2000.018), *Rigid analytic spaces with overconvergent structure sheaf*; [Monsky & Washnitzer 1968](https://doi.org/10.2307/1970571), *Formal Cohomology: I*


### Overconvergent de Rham Cohomology, Functoriality, and Degree Vanishing

`PaperLib.RingTheory.Dagger.DeRhamComplex.Cohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Dagger/DeRhamComplex/Cohomology.lean) · 38 public theorems · 13 definitions · 617 lines

Building on the presentation-independent overconvergent exterior calculus in `PaperLib.RingTheory.Dagger.DeRhamComplex.ExteriorDiff`, this module constructs the overconvergent de Rham cochain complex and cohomology of a `K`-dagger algebra `A` over a complete ultrametric normed field `K`, establishes functoriality and degree vanishing above presentation dimension, and provides nontriviality and vanishing witnesses on Monsky–Washnitzer algebras:

1. **Overconvergent de Rham complex and cohomology**: `Omega.deRhamDiff K A p` assembles into `Omega.deRhamComplex K A : CochainComplex (ModuleCat K) ℕ` with `Omega.deRhamComplexXIso`, `Omega.closedForms K A p`, `Omega.exactForms K A p`, `Omega.deRhamCohomology K A p`, `Omega.deRhamCohomology.mk K A p`, and `Omega.deRhamCohomology.closedQuotExactEquiv K A p`.
2. **Functoriality**: `f : A →ₐ[K] B` intertwines `extDeriv` and `exteriorDiff`, inducing `Omega.closedFormsMap f p`, universe-polymorphic cohomology pullbacks `Omega.deRhamCohomologyMap f p` (`Omega.deRhamCohomologyCongr`), and same-universe categorical cochain maps `Omega.deRhamComplexMap f` agreeing with `deRhamCohomologyMap` on homology.
3. **Degree vanishing and witnesses**: for `presentationDim K A < p`, both `⋀[A]^p (Omega K A)` and `deRhamCohomology K A p` vanish; concrete witnesses on `K⟨∅⟩†` and `K⟨X₀, X₁⟩†` verify `H^0_dR(K⟨∅⟩†/K) ≃ₗ[K] K`, nonvanishing of `d X₀ ∧ d X₁`, and top-degree vanishing.

**Main declarations**

- `TauCeti.Dagger.Omega.deRhamDiff`, `TauCeti.Dagger.Omega.deRhamComplex`, `TauCeti.Dagger.Omega.deRhamComplex_def`, `TauCeti.Dagger.Omega.deRhamComplexXIso`, `TauCeti.Dagger.Omega.closedForms`, `TauCeti.Dagger.Omega.exactForms`, `TauCeti.Dagger.Omega.deRhamCohomology`, `TauCeti.Dagger.Omega.deRhamCohomology.mk`, `TauCeti.Dagger.Omega.deRhamCohomology.closedQuotExactEquiv`
- `TauCeti.Dagger.Omega.exteriorMap_extDeriv`, `TauCeti.Dagger.Omega.exteriorMap_exteriorDiff`, `TauCeti.Dagger.Omega.exteriorMap_comp_exteriorDiff`, `TauCeti.Dagger.Omega.exteriorPowerMap_comp_deRhamDiff`, `TauCeti.Dagger.Omega.closedFormsMap`, `TauCeti.Dagger.Omega.deRhamCohomologyMap`, `TauCeti.Dagger.Omega.deRhamCohomologyCongr`
- `TauCeti.Dagger.Omega.deRhamComplexMap`, `TauCeti.Dagger.Omega.homologyMap_deRhamComplexMap_eq`
- `TauCeti.Dagger.Omega.span_range_d_presentation_X`, `TauCeti.Dagger.Omega.subsingleton_exteriorPower_of_presentationDim_lt`, `TauCeti.Dagger.Omega.subsingleton_deRhamCohomology_of_presentationDim_lt`
- `TauCeti.Dagger.Omega.deRhamCohomologyZeroWashnitzerEmptyEquiv`, `TauCeti.Dagger.Omega.wedge_d_X_zero_one_ne_zero`, `TauCeti.Dagger.Omega.deRhamDiff_one_washnitzerFinTwo_ne_zero`

**Sources**: [Monsky & Washnitzer 1968](https://doi.org/10.2307/1970571), *Formal Cohomology: I*; [Put 1986](https://doi.org/10.24033/msmf.324), *The cohomology of Monsky and Washnitzer*; [Grosse-Klönne 2002](https://doi.org/10.1215/s0012-7094-02-11312-x), *Finiteness of de Rham cohomology in rigid analysis*


### Overconvergent Exterior Calculus and Coordinate Exterior Differential

`PaperLib.RingTheory.Dagger.DeRhamComplex.ExteriorDiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Dagger/DeRhamComplex/ExteriorDiff.lean) · 33 public theorems · 9 definitions · 848 lines

For a `K`-dagger algebra `A` over a complete ultrametric normed field `K`, this module develops the presentation-independent overconvergent exterior calculus on `ExteriorAlgebra A (Omega K A)`:

1. **Semilinear exterior functoriality**: every `K`-algebra homomorphism `f : A →ₐ[K] B` into a `K`-dagger algebra `B` induces a `K`-algebra homomorphism `Omega.exteriorMap f` on exterior algebras and degree-`p` `K`-linear maps `Omega.exteriorPowerMap f p` on `⋀[A]^p (Omega K A)`.
2. **Exterior differentials (`extDeriv`, `exteriorDiff`)**: using coordinate exterior differentiation on Monsky–Washnitzer algebras solely to verify vanishing on `LinearMap.ker (Omega.ofKaehler K A)`, `Omega.extDeriv K A` descends `KaehlerDifferential.extDeriv K A` along `Omega.ofKaehler K A`; `Omega.exteriorDiff K A` is the unique `K`-linear graded derivation of degree `+1` on `ExteriorAlgebra A (Omega K A)` extending `Omega.d K A` and `Omega.extDeriv K A` with `exteriorDiff ∘ exteriorDiff = 0` in all characteristics.
3. **Coordinate formula**: on `W = washnitzerAlgebra σ K`, `Omega.exteriorDiff_washnitzer_basis` and `Omega.exteriorDiff_washnitzer_smul_basis` compute `exteriorDiff` on exterior-basis monomials.

**Main declarations**

- `TauCeti.Dagger.Omega.exteriorMap`, `TauCeti.Dagger.Omega.exteriorMap_id`, `TauCeti.Dagger.Omega.exteriorMap_comp`, `TauCeti.Dagger.Omega.exteriorMap_involute`, `TauCeti.Dagger.Omega.exteriorMap_mem_exteriorPower`, `TauCeti.Dagger.Omega.exteriorPowerMap`
- `TauCeti.Dagger.Omega.extDeriv`, `TauCeti.Dagger.Omega.extDeriv_smul`, `TauCeti.Dagger.Omega.extDeriv_mem_exteriorPower_two`, `TauCeti.Dagger.Omega.existsUnique_extDeriv`
- `TauCeti.Dagger.Omega.exteriorDiff`, `TauCeti.Dagger.Omega.exteriorDiff_mul`, `TauCeti.Dagger.Omega.exteriorDiff_mul_of_mem_exteriorPower`, `TauCeti.Dagger.Omega.exteriorDiff_smul`, `TauCeti.Dagger.Omega.exteriorDiff_mem_exteriorPower`, `TauCeti.Dagger.Omega.involute_exteriorDiff`, `TauCeti.Dagger.Omega.exteriorDiff_exteriorDiff`, `TauCeti.Dagger.Omega.exteriorDiff_comp_exteriorDiff`, `TauCeti.Dagger.Omega.existsUnique_exteriorDiff`
- `TauCeti.Dagger.Omega.exteriorDiff_washnitzer_basis`, `TauCeti.Dagger.Omega.exteriorDiff_washnitzer_smul_basis`

**Sources**: [Monsky & Washnitzer 1968](https://doi.org/10.2307/1970571), *Formal Cohomology: I*; [Put 1986](https://doi.org/10.24033/msmf.324), *The cohomology of Monsky and Washnitzer*; [Grosse-Klönne 2002](https://doi.org/10.1215/s0012-7094-02-11312-x), *Finiteness of de Rham cohomology in rigid analysis*


### Universal Extension and Monsky–Washnitzer Quotient Criteria for Weak Completions

`PaperLib.RingTheory.Dagger.HenselianLift.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Dagger/HenselianLift/Basic.lean) · 37 public theorems · 7 definitions · 736 lines

This module establishes the universal extension property, Kleisli (monad) composition law, modulo-`π` reduction `evalOne`, induced quotient map `quotientMap`, and the Monsky–Washnitzer surjectivity, injectivity, and isomorphism criteria for `TauCeti.Dagger.weakCompletion`.

**Main declarations**

- `TauCeti.Dagger.weakCompletion.lift`, `TauCeti.Dagger.weakCompletion.existsUnique_lift`, `TauCeti.Dagger.weakCompletion.liftEquiv`, `TauCeti.Dagger.weakCompletion.lift_of_comp`, `TauCeti.Dagger.weakCompletion.lift_comp_lift`, `TauCeti.Dagger.weakCompletion.lift_comp_map`.
- `TauCeti.Dagger.weakCompletion.evalOne`, `TauCeti.Dagger.weakCompletion.quotientEquiv`, `TauCeti.Dagger.weakCompletion.quotientMap`, `TauCeti.Dagger.weakCompletion.surjective_of_quotientMap_surjective`, `TauCeti.Dagger.weakCompletion.surjective_of_quotient_surjective`, `TauCeti.Dagger.weakCompletion.injective_of_quotientMap_injective`, `TauCeti.Dagger.weakCompletion.bijective_of_quotientMap_bijective`, `TauCeti.Dagger.weakCompletion.bijective_of_quotient_bijective`, `TauCeti.Dagger.weakCompletion.algEquivOfQuotientMapBijective`.

**Sources**: [Monsky & Washnitzer 1968](https://doi.org/10.2307/1970571), *Formal Cohomology: I*; [Fulton 1969](https://doi.org/10.1090/s0002-9904-1969-12250-0), *A note on weakly complete algebras*; [Put 1986](https://doi.org/10.24033/msmf.324), *The cohomology of Monsky and Washnitzer*


### Henselian Pair Structure of Integral Monsky–Washnitzer Algebras and Weak Completions

`PaperLib.RingTheory.Dagger.HenselianLift.Henselian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Dagger/HenselianLift/Henselian.lean) · 5 public theorems · 0 definitions · 371 lines

This module establishes ultrametric contraction for Hensel steps, proves that `intWashnitzerAlgebra σ K` is Henselian along its Jacobson radical and along `(π)` for `‖(π : K)‖ < 1`, and deduces that `(weakCompletion π S, (π))` is a Henselian pair with idempotent lifting bijections along `Ideal.Quotient.mk` and `weakCompletion.evalOne`.

**Main declarations**

- `TauCeti.Dagger.intWashnitzerAlgebra.henselianRing_jacobson`, `TauCeti.Dagger.intWashnitzerAlgebra.henselianRing_span`.
- `TauCeti.Dagger.weakCompletion.henselianRing`, `TauCeti.Dagger.weakCompletion.span_le_jacobson`, `TauCeti.Dagger.weakCompletion.bijOn_quotient_mk_isIdempotentElem`, `TauCeti.Dagger.weakCompletion.bijOn_evalOne_isIdempotentElem`.

**Sources**: [Monsky & Washnitzer 1968](https://doi.org/10.2307/1970571), *Formal Cohomology: I*; [Fulton 1969](https://doi.org/10.1090/s0002-9904-1969-12250-0), *A note on weakly complete algebras*; [Put 1986](https://doi.org/10.24033/msmf.324), *The cohomology of Monsky and Washnitzer*


### Smooth and Étale Morphism Lifting, Flatness, Uniqueness, and Generic Fibre

`PaperLib.RingTheory.Dagger.HenselianLift.SmoothLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Dagger/HenselianLift/SmoothLift.lean) · 23 public theorems · 4 definitions · 469 lines

This module establishes Monsky–Washnitzer lifting for standard smooth and étale algebras over `K°`, regularity of `π` on flat weak completions (`isLeftRegular_algebraMap_of_flat`, building on `flat_of_flat_unitClosedBall` from `TauCeti.RingTheory.Dagger.WeakCompletion.FaithfullyFlat`), canonical uniqueness of standard smooth weak-completion lifts, generic-fibre `K`-dagger structure, and domain-authentic nontrivial separation and torsion-sharpness witnesses.

**Main declarations**

- `TauCeti.Dagger.weakCompletion.quotientMap_surjective_of_isStandardSmooth`, `TauCeti.Dagger.weakCompletion.quotientMap_bijective_of_etale`, `TauCeti.Dagger.weakCompletion.etaleLift`, `TauCeti.Dagger.weakCompletion.etaleLiftEquiv`.
- `TauCeti.Dagger.weakCompletion.isLeftRegular_algebraMap_of_flat`, `TauCeti.Dagger.weakCompletion.smoothLiftAlgEquiv`, `TauCeti.Dagger.weakCompletion.nonempty_algEquiv_iff_nonempty_quotient_algEquiv`, `TauCeti.Dagger.weakCompletion.isDaggerAlgebra_tensorProduct`.
- `TauCeti.Dagger.weakCompletion.quadPerturbPolyAlgHom`, `TauCeti.Dagger.weakCompletion.map_quadPerturbPolyAlgHom_bijective`, `TauCeti.Dagger.weakCompletion.not_surjective_quadPerturbPolyAlgHom`, `TauCeti.Dagger.weakCompletion.not_surjective_and_bijective_map_quadPerturb_int`, `TauCeti.Dagger.weakCompletion.bijective_quotientMap_and_not_injective_map_torsion_int`.

**Sources**: [Monsky & Washnitzer 1968](https://doi.org/10.2307/1970571), *Formal Cohomology: I*; [Fulton 1969](https://doi.org/10.1090/s0002-9904-1969-12250-0), *A note on weakly complete algebras*; [Put 1986](https://doi.org/10.24033/msmf.324), *The cohomology of Monsky and Washnitzer*


### Two-Sided Restricted Embeddings, Unit-Circle Evaluation, and Univariate Dagger Bridges

`PaperLib.RingTheory.Dagger.LaurentBridge.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Dagger/LaurentBridge/Basic.lean) · 29 public theorems · 11 definitions · 600 lines

Foundational analytic and univariate algebraic bridges for `OverconvergentLaurent R` (`R⟨T^{±1}⟩†`): `toTwoSidedRestricted` embeds `R⟨T^{±1}⟩†` injectively (and strictly over complete nontrivially normed fields) into `twoSidedRestrictedSubmodule R R`, `unitCircleEval` evaluates contractively at unit-circle units compatibly with `involutionAlgEquiv`, `washnitzerToNonnegAlgEquiv` identifies `W_1(R) ≃ₐ[R] nonnegSubalgebra R` isometrically (restricting injectively on integral subrings), and `openDiscRescale` rescales `T_1(R) →ₐ[R] R⟨T^{±1}⟩†` for `‖c‖ < 1`.

**Main declarations**

- `OverconvergentLaurent.toTwoSidedRestricted`, `OverconvergentLaurent.toTwoSidedRestricted_injective`, `OverconvergentLaurent.not_surjective_toTwoSidedRestricted`, `OverconvergentLaurent.unitCircleEval`
- `TauCeti.Dagger.washnitzerToOverconvergentLaurent`, `TauCeti.Dagger.washnitzerToNonnegAlgEquiv`, `TauCeti.Dagger.intWashnitzerToIntegralOverconvergentLaurent`, `TauCeti.Dagger.openDiscRescale`

**Sources**: [Bosch, Güntzer & Remmert 1984](https://openalex.org/W651342831), *Non-Archimedean Analysis: A Systematic Approach to Rigid Analytic Geometry*; [Grosse-Klönne 2000](https://doi.org/10.1515/crll.2000.018), *Rigid analytic spaces with overconvergent structure sheaf*; [Put 1986](https://doi.org/10.24033/msmf.324), *The cohomology of Monsky and Washnitzer*


### Hyperbola Presentation and Dagger Structure of `OverconvergentLaurent`

`PaperLib.RingTheory.Dagger.LaurentBridge.Hyperbola` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Dagger/LaurentBridge/Hyperbola.lean) · 20 public theorems · 9 definitions · 647 lines

Algebraic hyperbola presentation and dagger-algebra structure of `OverconvergentLaurent R` (`R⟨T^{±1}⟩†`): `laurentHyperbolaProj : W_2(R) →ₐ[R] R⟨T^{±1}⟩†` is contractive and surjective with exact kernel `(X_0 X_1 - 1)`, yielding `washnitzerQuotientHyperbolaAlgEquiv` (isometric over complete nontrivially normed fields). Over any complete ultrametric field `K`, `K⟨T^{±1}⟩†` is a Noetherian Jacobson `K`-dagger domain of Krull dimension `1` whose affinoid completion is identified with `T_2(K) ⧸ (X_0 X_1 - 1)` by `completionOverconvergentLaurentEquiv`.

**Main declarations**

- `TauCeti.Dagger.laurentHyperbolaProj`, `TauCeti.Dagger.ker_laurentHyperbolaProj`, `TauCeti.Dagger.washnitzerQuotientHyperbolaAlgEquiv`
- `TauCeti.Dagger.overconvergentLaurent_isDaggerAlgebra`, `TauCeti.Dagger.overconvergentLaurent_isDomain`, `TauCeti.Dagger.ringKrullDim_overconvergentLaurent`, `TauCeti.Dagger.norm_washnitzerQuotientHyperbolaAlgEquiv`, `TauCeti.Dagger.completionOverconvergentLaurentEquiv`

**Sources**: [Bosch, Güntzer & Remmert 1984](https://openalex.org/W651342831), *Non-Archimedean Analysis: A Systematic Approach to Rigid Analytic Geometry*; [Grosse-Klönne 2000](https://doi.org/10.1515/crll.2000.018), *Rigid analytic spaces with overconvergent structure sheaf*; [Put 1986](https://doi.org/10.24033/msmf.324), *The cohomology of Monsky and Washnitzer*


### Overconvergent Pushouts of Presented Dagger Algebras and `2`-Adic Witness

`PaperLib.RingTheory.Dagger.LaurentBridge.Pushout` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Dagger/LaurentBridge/Pushout.lean) · 23 public theorems · 7 definitions · 401 lines

This module constructs overconvergent pushouts of presented Monsky–Washnitzer quotients, establishes their density and affinoid completion compatibility, and packages a concrete `2`-adic witness:

1. **Variable-embedding maps and overconvergent pushouts**: `washnitzerRename` embeds `W_σ(R) →ₐ[R] W_τ(R)` contractively along any `f : σ ↪ τ`, compatibly with `TauCeti.MvPowerSeries.restrictedRename`. `DaggerPushout I J := W_{m+n}(R) ⧸ (I, J)` receives coprojections `DaggerPushout.inl` and `DaggerPushout.inr` whose algebraic tensor map `DaggerPushout.tensorToDaggerPushout` has dense range.
2. **Affinoid completion of pushouts**: over a complete nontrivially normed ultrametric field `K`, `completionDaggerPushoutEquiv` identifies `TauCeti.AffinoidPushout (I.map toTate) (J.map toTate)` with `completion K (DaggerPushout I J)` intertwining `inl` and `inr`.
3. **Concrete `2`-adic witness**: `padic_overconvergentLaurent_witness` simultaneously exhibits Krull dimension `1` of `OverconvergentLaurent ℚ_[2]`, injectivity and strict non-surjectivity of `toTwoSidedRestricted`, injectivity of `openDiscRescale` at `c = 2`, and dense algebraic tensor image in `DaggerPushout`.

**Main declarations**

- `Dagger.washnitzerRename`, `Dagger.norm_washnitzerRename_le`, `Dagger.continuous_washnitzerRename`, `Dagger.toTate_washnitzerRename`
- `Dagger.daggerPushoutIdeal`, `Dagger.DaggerPushout`, `Dagger.DaggerPushout.inl`, `Dagger.DaggerPushout.inr`, `Dagger.DaggerPushout.tensorToDaggerPushout`, `Dagger.DaggerPushout.denseRange_tensorToDaggerPushout`, `Dagger.DaggerPushout.isDaggerAlgebra`, `Dagger.map_toTate_daggerPushoutIdeal`, `Dagger.completionDaggerPushoutEquiv`
- `Dagger.padic_overconvergentLaurent_witness`

**Sources**: [Bosch, Güntzer & Remmert 1984](https://openalex.org/W651342831), *Non-Archimedean Analysis: A Systematic Approach to Rigid Analytic Geometry*; [Grosse-Klönne 2000](https://doi.org/10.1515/crll.2000.018), *Rigid analytic spaces with overconvergent structure sheaf*; [Monsky 1968](https://doi.org/10.2307/1970572), *Formal Cohomology: II. The Cohomology Sequence of a Pair*


### Overconvergent Bilateral Laurent de Rham Cohomology

`PaperLib.RingTheory.Dagger.LaurentDeRham` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Dagger/LaurentDeRham.lean) · 86 public theorems · 26 definitions · 1,009 lines

Formal differentiation, logarithmic differentiation, formal residue, residue-adjusted termwise integration, and the two-term de Rham cochain complex on the overconvergent bilateral Laurent algebra $R\langle T^{\pm 1}\rangle^\dagger$ (`AlgebraicGeometry.OverconvergentLaurent R`), together with hyperbola-presentation descent, universally finite differential comparison on $K\langle T^{\pm 1}\rangle^\dagger$, $2$-adic `[Nontrivial]` witnesses, and characteristic-$p$ sharpness counterexamples.

**Main declarations**

- `AlgebraicGeometry.IsOverconvergentLaurentRadius.logDeriv`, `AlgebraicGeometry.IsOverconvergentLaurentRadius.deriv`, `AlgebraicGeometry.IsOverconvergentLaurent.logDeriv`, `AlgebraicGeometry.IsOverconvergentLaurent.deriv`, `AlgebraicGeometry.IsOverconvergentLaurent.primitive`
- `AlgebraicGeometry.OverconvergentLaurent.deriv`, `logDeriv`, `derivation`, `logDerivation`, `residue`, `logDeriv_laurentHyperbolaProj`, `deriv_laurentHyperbolaProj`
- `AlgebraicGeometry.OverconvergentLaurent.primitive`, `deriv_primitive`, `primitive_deriv`, `ker_deriv_eq_range_C`, `kerDerivEquiv`, `range_deriv_eq_ker_residue`, `cokerDerivEquiv`
- `AlgebraicGeometry.OverconvergentLaurent.laurentDeRhamComplex`, `laurentDeRhamCohomologyZeroEquiv`, `laurentDeRhamCohomologyZeroIso`, `laurentDeRhamCohomologyOneEquiv`, `laurentDeRhamCohomologyOneIso`, `isZero_laurentDeRhamCohomology_of_two_le`, `omegaEquiv`
- `AlgebraicGeometry.OverconvergentLaurent.padicTwo_varTInv_coker_ne_zero`, `monomial_charP_not_mem_range_deriv`, `exists_charP_complete_ultrametric_field_witness`

**Sources**: [Grosse-Klönne 2002](https://doi.org/10.1215/s0012-7094-02-11312-x), *Finiteness of de Rham cohomology in rigid analysis*; [Put 1986](https://doi.org/10.24033/msmf.324), *The cohomology of Monsky and Washnitzer*; [Monsky 1971](https://doi.org/10.2307/1970777), *Formal Cohomology: III. Fixed Point Theorems*


### Monsky–Washnitzer Cohomology and Smooth Lift Invariance

`PaperLib.RingTheory.Dagger.MonskyWashnitzerCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Dagger/MonskyWashnitzerCohomology.lean) · 35 public theorems · 12 definitions · 588 lines

For a complete ultrametric normed field `K`, a topologically nilpotent nonzero parameter `π ∈ K°` (`π ≠ 0`, `‖π‖ < 1`), and a finitely generated `K°`-algebra `S` with weak completion `weakCompletion π S`, the generic fibre `A_K(S) := K ⊗[K°] weakCompletion π S` is a `K`-dagger algebra (`weakCompletion.isDaggerAlgebra_tensorProduct`). This module defines the Monsky–Washnitzer cochain complex and cohomology spaces of `(S, π)` over `K`, develops their functoriality in `S` and in `weakCompletion π S`, and proves smooth lift invariance over Noetherian `K°`:

1. **Generic-fibre functoriality**: `weakCompletion.genericFibreMap`, `weakCompletion.genericFibreEquiv`, and `weakCompletion.smoothGenericFibreAlgEquiv` lift weak-completion morphisms and special-fibre isomorphisms of standard smooth `K°`-algebras to `K`-dagger algebra homomorphisms and isomorphisms on `K ⊗[K°] weakCompletion π S`.
2. **Monsky–Washnitzer complex and cohomology**: `monskyWashnitzerComplex` and `monskyWashnitzerCohomology` evaluate the overconvergent de Rham complex and cohomology on `K ⊗[K°] weakCompletion π S`, with functorial pullbacks `monskyWashnitzerCohomologyMap` and `monskyWashnitzerCohomologyMapOfWeakCompletion`.
3. **Smooth lift invariance**: over Noetherian `K°`, any special-fibre isomorphism `e : (S₁ ⧸ π S₁) ≃ₐ[K°] (S₂ ⧸ π S₂)` between standard smooth `K°`-algebras induces canonical `K`-linear isomorphisms `monskyWashnitzerCohomologySmoothLiftEquiv` in all degrees `p : ℕ`.

**Main declarations**

- `TauCeti.Dagger.weakCompletion.genericFibreMap`, `TauCeti.Dagger.weakCompletion.genericFibreEquiv`, `TauCeti.Dagger.weakCompletion.smoothGenericFibreAlgEquiv`
- `TauCeti.Dagger.monskyWashnitzerComplex`, `TauCeti.Dagger.monskyWashnitzerComplex_def`, `TauCeti.Dagger.monskyWashnitzerCohomology`, `TauCeti.Dagger.monskyWashnitzerCohomologyMapOfWeakCompletion`, `TauCeti.Dagger.monskyWashnitzerCohomologyMap`, `TauCeti.Dagger.monskyWashnitzerCohomologyCongrOfWeakCompletion`
- `TauCeti.Dagger.monskyWashnitzerCohomologySmoothLiftEquiv`, `TauCeti.Dagger.exists_genericFibreAlgEquiv_and_monskyWashnitzerCohomologyEquiv`
- `TauCeti.Dagger.weakCompletion.genericFibrePolyEquiv`, `TauCeti.Dagger.monskyWashnitzerCohomologyPolyZeroEquiv`, `TauCeti.Dagger.instNontrivialMonskyWashnitzerCohomologyPadicTwoZero`

**Sources**: [Monsky & Washnitzer 1968](https://doi.org/10.2307/1970571), *Formal Cohomology: I*; [Monsky 1968](https://doi.org/10.2307/1970572), *Formal Cohomology: II. The Cohomology Sequence of a Pair*; [Put 1986](https://doi.org/10.24033/msmf.324), *The cohomology of Monsky and Washnitzer*; [Fulton 1969](https://doi.org/10.1090/s0002-9904-1969-12250-0), *A note on weakly complete algebras*


### Faithfully Flat Completion Comparison and Conormal Sharpness Witnesses

`PaperLib.RingTheory.Dagger.OmegaSequence.Completion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Dagger/OmegaSequence/Completion.lean) · 16 public theorems · 9 definitions · 620 lines

Over a complete nontrivially normed ultrametric field `K`, this module establishes the comparison between the universally finite differentials of a `K`-dagger algebra `A` and its affinoid completion `completion K A`, together with characteristic-free sharpness witnesses for the conormal sequence on `K⟨X⟩†`:

1. **Tate coordinate basis**: `Omega.tateBasis` constructs the free coordinate basis `(d Xᵢ)` of `Omega K (K⟨X_σ⟩)` over the unit-radius Tate algebra, yielding `Module.Finite B (Omega K B)` for every affinoid `K`-algebra `B` (`Omega.finite_of_isAffinoidAlgebra`).
2. **Faithfully flat completion comparison**: `Omega.completionTensorEquiv K A` identifies `completion K A ⊗[A] Omega K A` with `Omega K (completion K A)`, from which flatness, projectivity, and triviality of `Omega K A` descend along `toCompletion K A` (`Omega.flat_iff_flat_completion`, `Omega.projective_iff_projective_completion`, `Omega.subsingleton_iff_subsingleton_completion`).
3. **Sharpness witnesses**: on `W₁ = K⟨X⟩†`, `Omega.kerCotangentToTensor` is non-injective at `Ideal.span {X₀ ^ 2}` in all characteristics (`Omega.not_injective_kerCotangentToTensor_span_X_sq`) and bijective on the nontrivial cotangent module at `Ideal.span {X₀}` (`Omega.bijective_kerCotangentToTensor_span_X`).

**Main declarations**

- `TauCeti.Dagger.Omega.tateBasis`, `TauCeti.Dagger.Omega.instFreeTate`, `TauCeti.Dagger.Omega.instFiniteTate`, `TauCeti.Dagger.Omega.d_tate_eq_sum`
- `TauCeti.Dagger.Omega.finite_of_isAffinoidAlgebra`, `TauCeti.Dagger.Omega.instFiniteCompletion`, `TauCeti.Dagger.Omega.completionTensorEquiv`, `TauCeti.Dagger.Omega.flat_iff_flat_completion`, `TauCeti.Dagger.Omega.projective_iff_projective_completion`, `TauCeti.Dagger.Omega.subsingleton_iff_subsingleton_completion`
- `TauCeti.Dagger.Omega.toCotangent_pow_three_X_ne_zero`, `TauCeti.Dagger.Omega.instNontrivialCotangentSpanXSq`, `TauCeti.Dagger.Omega.not_injective_kerCotangentToTensor_span_X_sq`, `TauCeti.Dagger.Omega.instNontrivialCotangentSpanX`, `TauCeti.Dagger.Omega.washnitzerFinOneQuotSpanXAlgEquiv`, `TauCeti.Dagger.Omega.bijective_kerCotangentToTensor_span_X`, `TauCeti.Dagger.Omega.injective_kerCotangentToTensor_span_X`

**Sources**: [Bosch, Güntzer & Remmert 1984](https://openalex.org/W651342831), *Non-Archimedean Analysis: A Systematic Approach to Rigid Analytic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Grosse-Klönne 2000](https://doi.org/10.1515/crll.2000.018), *Rigid analytic spaces with overconvergent structure sheaf*; [Grosse-Klönne 2002](https://doi.org/10.1215/s0012-7094-02-11312-x), *Finiteness of de Rham cohomology in rigid analysis*


### First Fundamental and Conormal Exact Sequences for Finite Differentials

`PaperLib.RingTheory.Dagger.OmegaSequence.ExactSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Dagger/OmegaSequence/ExactSequence.lean) · 24 public theorems · 5 definitions · 430 lines

This module establishes the two fundamental exact sequences for Grosse-Klönne's universally finite differential module `TauCeti.Dagger.Omega`:

1. **First fundamental exact sequence**: for any commutative algebra tower `R → A → B`, the canonical `B`-linear map `Omega.toRelative R A B : Omega R B →ₗ[B] Omega A B` is surjective; when `B` is a `K`-dagger algebra over a complete ultrametric normed field `K`, the sequence `B ⊗[A] Omega K A → Omega K B → Omega A B → 0` is exact (`Omega.exact_mapBaseChange_toRelative`).
2. **Conormal exact sequence and smooth splitting**: for any Noetherian `R`-algebra `A` with `Omega R A` finite and any ideal `I : Ideal A`, the sequence `I.Cotangent → (A ⧸ I) ⊗[A] Omega R A → Omega R (A ⧸ I) → 0` is exact (`Omega.exact_kerCotangentToTensor_quotientMap`), and `Omega.kerCotangentToTensor` admits an `(A ⧸ I)`-linear retraction given an `R`-algebra section modulo `I ^ 2` (`Omega.cotangentRetractionOfSection`) or formal smoothness of `A ⧸ I` (`Omega.kerCotangentToTensor_injective_of_formallySmooth`), becoming bijective when `A ⧸ I` is formally étale (`Omega.kerCotangentToTensor_bijective_of_formallyEtale`).

**Main declarations**

- `TauCeti.Dagger.Omega.toRelative`, `TauCeti.Dagger.Omega.toRelative_surjective`, `TauCeti.Dagger.Omega.toRelative_self`, `TauCeti.Dagger.Omega.toRelative_comp`, `TauCeti.Dagger.Omega.toRelative_comp_apply`
- `TauCeti.Dagger.Omega.finite_relative`, `TauCeti.Dagger.Omega.toRelative_comp_mapBaseChange`, `TauCeti.Dagger.Omega.ker_toRelative`, `TauCeti.Dagger.Omega.exact_mapBaseChange_toRelative`
- `TauCeti.Dagger.Omega.kerCotangentToTensor`, `TauCeti.Dagger.Omega.range_kerCotangentToTensor`, `TauCeti.Dagger.Omega.quotientMap_comp_kerCotangentToTensor`, `TauCeti.Dagger.Omega.exact_kerCotangentToTensor_quotientMap`
- `TauCeti.Dagger.Omega.cotangentRetractionOfSection`, `TauCeti.Dagger.Omega.exists_retraction_kerCotangentToTensor_of_section`, `TauCeti.Dagger.Omega.kerCotangentToTensor_injective_of_section`, `TauCeti.Dagger.Omega.exists_retraction_kerCotangentToTensor_of_formallySmooth`, `TauCeti.Dagger.Omega.kerCotangentToTensor_injective_of_formallySmooth`, `TauCeti.Dagger.Omega.kerCotangentToTensor_bijective_of_formallyEtale`

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Grosse-Klönne 2000](https://doi.org/10.1515/crll.2000.018), *Rigid analytic spaces with overconvergent structure sheaf*


### Semilinear Functoriality, Derivation Lifting, and Chain Rule for Finite Differentials

`PaperLib.RingTheory.Dagger.OmegaSequence.Functoriality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Dagger/OmegaSequence/Functoriality.lean) · 39 public theorems · 10 definitions · 511 lines

For a `K`-algebra `A` and a `K`-dagger algebra `B` over a complete ultrametric normed field `K`, this module develops the functoriality of Grosse-Klönne's universally finite differential module `TauCeti.Dagger.Omega K A`. Using Krull's intersection theorem on maximal-ideal powers and finite-dimensionality of Artinian quotients, every `K`-derivation `δ : A →ₗ[K] M` along `f : A →ₐ[K] B` into a finitely generated `B`-module factors uniquely through `Omega.d K A` (`Omega.liftOfFiniteMaximalPow`, `Omega.liftSemilinear`, `Omega.liftTower`, `Omega.liftAlong`). This induces covariant semilinear functoriality `Omega.mapSemilinear`, equivalences `Omega.congr`, scalar-tower base-change maps `Omega.mapTower` and `Omega.mapBaseChange`, the Jacobian coordinate formula `Omega.washnitzerBasis_repr_mapSemilinear`, and the overconvergent chain rule `TauCeti.Dagger.washnitzerAlgebra.pderiv_algHom_apply`.

**Main declarations**

- `AlgEquiv.instRingHomInvPairToRingHom` (scoped under `TauCeti.Dagger.Omega`), `TauCeti.Dagger.Omega.instModuleOfAlgebra`, `TauCeti.Dagger.Omega.instIsScalarTowerOfAlgebra`, `TauCeti.Dagger.Omega.instIsScalarTowerBaseOfAlgebra` (scoped under `TauCeti.Dagger.Omega.RestrictScalars`)
- `TauCeti.Dagger.Omega.hom_ext_semilinear`, `TauCeti.Dagger.Omega.hom_ext_baseChange`
- `TauCeti.Dagger.Omega.liftOfFiniteMaximalPow`, `TauCeti.Dagger.Omega.liftOfFiniteMaximalPow_d`
- `TauCeti.Dagger.Omega.liftSemilinear`, `TauCeti.Dagger.Omega.existsUnique_liftSemilinear`, `TauCeti.Dagger.Omega.washnitzer_fderiv_eq_sum`, `TauCeti.Dagger.Omega.washnitzer_derivation_eq_sum`
- `TauCeti.Dagger.Omega.liftTower`, `TauCeti.Dagger.Omega.liftAlong`, `TauCeti.Dagger.Omega.existsUnique_liftAlong`
- `TauCeti.Dagger.Omega.mapSemilinear`, `TauCeti.Dagger.Omega.mapSemilinear_id`, `TauCeti.Dagger.Omega.mapSemilinear_comp`, `TauCeti.Dagger.Omega.congr`, `TauCeti.Dagger.Omega.mapTower`, `TauCeti.Dagger.Omega.mapBaseChange`
- `TauCeti.Dagger.Omega.washnitzerBasis_repr_mapSemilinear`, `TauCeti.Dagger.washnitzerAlgebra.pderiv_algHom_apply`

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Grosse-Klönne 2000](https://doi.org/10.1515/crll.2000.018), *Rigid analytic spaces with overconvergent structure sheaf*; [Grosse-Klönne 2002](https://doi.org/10.1215/s0012-7094-02-11312-x), *Finiteness of de Rham cohomology in rigid analysis*


### The Overconvergent Poincaré Lemma and Characteristic-`p` Sharpness

`PaperLib.RingTheory.Dagger.PoincareLemma.Acyclicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Dagger/PoincareLemma/Acyclicity.lean) · 17 public theorems · 7 definitions · 634 lines

Building on the fibre-integration homotopy equivalence in `PaperLib.RingTheory.Dagger.PoincareLemma.FibreHomotopy`, this module proves the overconvergent Poincaré lemma in all degrees over a characteristic-zero complete ultrametric normed field `K` and establishes sharpness of the characteristic-zero hypothesis in prime characteristic `p`:

1. **Inductive homotopy equivalence and acyclicity (`washnitzerSingleZeroHomotopyEquiv`, `ker_deRhamDiff_zero_washnitzer`, `deRhamCohomologyZeroWashnitzerEquiv`, `exists_deRhamDiff_eq_of_deRhamDiff_eq_zero`, `exactForms_eq_closedForms_washnitzer`, `subsingleton_deRhamCohomology_washnitzer_of_pos`)**: Inducting over `[Finite σ]` identifies `(CochainComplex.single₀ _).obj K` up to categorical cochain homotopy equivalence with `Omega.deRhamComplex K (washnitzerAlgebra σ K)`, computes `ker(d^0) = range(K → W_σ(K))` and `H^0_dR(W_σ(K)/K) ≃ₗ[K] K`, and proves that every closed overconvergent `p`-form (`p ≥ 1`) is exact (`H^p_dR(W_σ(K)/K) = 0`).
2. **Characteristic-`p` non-exactness (`charPForm`, `nontrivial_deRhamCohomology_one_washnitzerFinOne_of_charP`)**: Over any complete ultrametric normed field `K` of prime characteristic `p`, the `1`-form `ω_p = X_0^(p - 1) • d X_0` on `W_1(K)` is closed and nonzero yet not exact, witnessing `Nontrivial (deRhamCohomology K (washnitzerAlgebra (Fin 1) K) 1)`.
3. **Concrete witnesses (`instNontrivialDeRhamCohomologyZeroPadicTwo`, `zmodPrime_deRhamCohomology_one_nontrivial`)**: Instantiates characteristic zero on `ℚ_[2]` and prime characteristic on `ZMod p` equipped with its discrete complete ultrametric norm.

**Main declarations**

- `Dagger.Omega.deRhamComplexIsoOfAlgEquiv`, `Dagger.Omega.deRhamComplexIsoOfAlgEquiv_hom`, `Dagger.Omega.deRhamComplexIsoOfAlgEquiv_inv`, `Dagger.Omega.singleZeroIsoWashnitzerFinZero`, `Dagger.Omega.singleZeroIsoWashnitzerFinZero_hom_f_zero`, `Dagger.Omega.washnitzerSingleZeroHomotopyEquiv`, `Dagger.Omega.washnitzerSingleZeroHomotopyEquiv_hom_f_zero`, `Dagger.Omega.ker_deRhamDiff_zero_washnitzer`, `Dagger.Omega.deRhamCohomologyZeroWashnitzerEquiv`, `Dagger.Omega.deRhamCohomologyZeroWashnitzerEquiv_symm_apply`, `Dagger.Omega.exists_deRhamDiff_eq_of_deRhamDiff_eq_zero`, `Dagger.Omega.exists_deRhamDiff_sub_one_eq`, `Dagger.Omega.exactForms_eq_closedForms_washnitzer`, `Dagger.Omega.subsingleton_deRhamCohomology_washnitzer_of_pos`, `Dagger.Omega.instSubsingletonDeRhamCohomologyWashnitzerSucc`
- `Dagger.Omega.charPForm`, `Dagger.Omega.coe_charPForm`, `Dagger.Omega.deRhamDiff_charPForm`, `Dagger.Omega.charPForm_ne_zero`, `Dagger.Omega.charPForm_not_mem_range_deRhamDiff_zero`, `Dagger.Omega.mk_charPForm_ne_zero`, `Dagger.Omega.nontrivial_deRhamCohomology_one_washnitzerFinOne_of_charP`
- `Dagger.Omega.instNontrivialDeRhamCohomologyZeroPadicTwo`, `Dagger.Omega.zmodPrime_deRhamCohomology_one_nontrivial`

**Sources**: [Monsky & Washnitzer 1968](https://doi.org/10.2307/1970571), *Formal Cohomology: I*; [Put 1986](https://doi.org/10.24033/msmf.324), *The cohomology of Monsky and Washnitzer*; [Monsky 1971](https://doi.org/10.2307/1970777), *Formal Cohomology: III. Fixed Point Theorems*; [Grosse-Klönne 2002](https://doi.org/10.1215/s0012-7094-02-11312-x), *Finiteness of de Rham cohomology in rigid analysis*


### Zero-Evaluation Retraction and Fibre-Integration Homotopy on Washnitzer Algebras

`PaperLib.RingTheory.Dagger.PoincareLemma.FibreHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Dagger/PoincareLemma/FibreHomotopy.lean) · 24 public theorems · 8 definitions · 749 lines

Over a complete ultrametric normed field `K` of characteristic zero, termwise integration in a single overconvergent coordinate preserves overconvergence (`washnitzerAlgebra.primitive`). Combining termwise integration with exterior contraction in the ordered coordinate basis of `washnitzerAlgebra (Option σ) K` produces an explicit cochain homotopy retracting the overconvergent de Rham complex of `W_{σ ⊔ {*}}(K)` onto that of `W_σ(K)`:

1. **Zero-evaluation retraction and termwise `Y`-integration (`optionEvalZero`, `primitive_pderiv_none`)**: `washnitzerAlgebra.optionEvalZero` evaluates the separated coordinate `Y = X none` at `0` with `optionEvalZero ∘ optionC = id` and `primitive_pderiv_none : I_Y(∂_Y f) = f - ι_Y(ev_0 f)`.
2. **Fibre integration and Cartan homotopy identity (`fibreIntegration`, `fibreIntegrationHomotopy`, `fibreHomotopy`, `washnitzerOptionHomotopyEquiv`)**: In the ordered exterior basis of `W' = W_{σ ⊔ {*}}(K)`, `Omega.fibreIntegration` contracts by `(washnitzerBasis (Option σ) K).coord none` and integrates each exterior-basis coefficient via `washnitzerAlgebra.primitive (Option σ) K none`, inducing degreewise maps `Omega.fibreIntegrationHomotopy σ K p : ⋀[W']^(p + 1) (Omega K W') →ₗ[K] ⋀[W']^p (Omega K W')`. On `ExteriorAlgebra W' (Omega K W')` and on each `⋀[W']^p (Omega K W')`, `id - ι_Y^* ∘ ev_0^* = h_Y^0 ∘ d^0` in degree `0` and `id - ι_Y^* ∘ ev_0^* = d^{p-1} ∘ h_Y^{p-1} + h_Y^p ∘ d^p` in every degree `p ≥ 1`, packaging into `Omega.fibreHomotopy` and `Omega.washnitzerOptionHomotopyEquiv`.

**Main declarations**

- `Dagger.washnitzerAlgebra.optionEvalZero`, `Dagger.washnitzerAlgebra.primitive_pderiv_none`
- `Dagger.Omega.fibreIntegration`, `Dagger.Omega.fibreIntegrationHomotopy`, `Dagger.Omega.exteriorDiff_fibreIntegration_add_fibreIntegration_exteriorDiff`, `Dagger.Omega.exteriorPowerMap_optionEvalZero_comp_optionC`, `Dagger.Omega.fibreIntegrationHomotopy_comp_deRhamDiff_zero`, `Dagger.Omega.deRhamDiff_comp_fibreIntegrationHomotopy_add_succ`, `Dagger.Omega.id_sub_optionC_comp_optionEvalZero_eq_if`, `Dagger.Omega.deRhamComplexMap_optionC_comp_optionEvalZero`, `Dagger.Omega.fibreHomotopy`, `Dagger.Omega.washnitzerOptionHomotopyEquiv`

**Sources**: [Monsky & Washnitzer 1968](https://doi.org/10.2307/1970571), *Formal Cohomology: I*; [Put 1986](https://doi.org/10.24033/msmf.324), *The cohomology of Monsky and Washnitzer*; [Grosse-Klönne 2002](https://doi.org/10.1215/s0012-7094-02-11312-x), *Finiteness of de Rham cohomology in rigid analysis*


