# Matlis Duality

Area `PaperLib.RingTheory.MatlisDuality` of DeepMind's PaperLib: 7 modules, 297 public theorems, 54 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CompleteEquivalence` | 80 | Complete Local Matlis Biduality, Lattice Anti-Isomorphism, and Categorical Equivalence |
| `CompletionDual` | 29 | Matlis Duals of Artinian Modules and Finite-Module Completion Biduality |
| `InjectiveStructure` | 34 | Prime Quotient Envelopes, Associated Primes, and Matlis's Structure Theorem |
| `LatticeDuality` | 68 | Torsion Restriction Duals, Faithful Exactness Reflection, and Matlis Lattice Duality |
| `TorsionCompletion` | 39 | Adic Power-Torsion, Completion Submodule Lattices, and Injective-Hull Descent |
| `TorsionDual` | 18 | Schenzel–Simon Torsion-Dual Tensor Formula |
| `Uniform` | 29 | Uniform Modules and the Bass–Papp Theorem |

### Complete Local Matlis Biduality, Lattice Anti-Isomorphism, and Categorical Equivalence

`PaperLib.RingTheory.MatlisDuality.CompleteEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatlisDuality/CompleteEquivalence.lean) · 80 public theorems · 25 definitions · 998 lines

Let `R` be a commutative Noetherian local ring with maximal ideal `𝔪`, residue field `κ`, `𝔪`-adic completion `R̂`, and residue-field injective hull `ι : κ →ₗ[R] E`. Building on `CompletionDual` and `LatticeDuality`, this module establishes:

1. **Artinian biduality over `R̂` and complete local biduality**: `adicCompletionEvalLinearMap` is bijective (`bijective_adicCompletionEvalLinearMap`), giving `adicCompletionEvalEquivOfArtinian` and `adicCompletionEvalLinearEquivOfArtinian`; when `R` is complete, `LinearMap.applyₗ` is bijective for finite or Artinian `M` (`evalEquivOfArtinian`, `evalEquivOfFiniteOrArtinian`).
2. **Complete local orthogonal lattice anti-isomorphism**: over complete `R` for finite or Artinian `M`, `Submodule.matlisOrthogonal` and `Submodule.matlisPreorthogonal` form `matlisSubmoduleOrderIso`, `matlisSubmoduleOrderIsoOfFinite`, and `matlisSubmoduleOrderIsoOfArtinian`, exchanging `⊓` with `⊔` (`matlisOrthogonal_inf`) and preserving `TauCeti.IsIndecomposableModule` (`isIndecomposableModule_linearMap_iff`).
3. **Categorical Matlis anti-equivalence**: on `ModuleCat.isArtinian` and `ArtinianModuleCat R`, `fgToArtinianMatlisDual` and `artinianToFGMatlisDual` form `fgArtinianMatlisEquivalence` (`fgArtinianMatlisAdjunction`), preserving indecomposability and length and exchanging `R` and `E` (`completeAlgEquivEnd`, `completeEndLinearEquivSelf`, `fgToArtinianMatlisDualSelfIso`, `artinianToFGMatlisDualHullIso`).
4. **Separation on 1-dimensional complete local domains**: when `maximalIdeal R ≠ ⊥` (or `ringKrullDim R = 1`), `R` is finite and not Artinian whereas `E` is Artinian and not finite, realized concretely on `PowerSeries ℚ`.

**Main declarations**

- `TauCeti.IsInjectiveEnvelope.adicCompletionEvalLinearMap`, `TauCeti.IsInjectiveEnvelope.adicCompletionEvalEquivOfArtinian`, `TauCeti.IsInjectiveEnvelope.adicCompletionEvalLinearEquivOfArtinian`, `TauCeti.IsInjectiveEnvelope.evalEquivOfArtinian`, `TauCeti.IsInjectiveEnvelope.evalEquivOfFiniteOrArtinian`: Artinian and complete biduality.
- `TauCeti.IsInjectiveEnvelope.matlisSubmoduleOrderIso`, `TauCeti.IsInjectiveEnvelope.matlisSubmoduleOrderIsoOfFinite`, `TauCeti.IsInjectiveEnvelope.matlisSubmoduleOrderIsoOfArtinian`, `TauCeti.IsInjectiveEnvelope.isIndecomposableModule_linearMap_iff`: lattice anti-isomorphism.
- `ModuleCat.isArtinian`, `ArtinianModuleCat`, `TauCeti.IsInjectiveEnvelope.fgArtinianMatlisEquivalence`, `TauCeti.IsInjectiveEnvelope.fgArtinianMatlisAdjunction`, `TauCeti.IsInjectiveEnvelope.completeAlgEquivEnd`: categorical Matlis anti-equivalence.
- `IsLocalRing.finite_and_not_isArtinian_self_of_maximalIdeal_ne_bot`, `TauCeti.IsInjectiveEnvelope.isArtinian_and_not_finite_of_maximalIdeal_ne_bot`, `TauCeti.exists_isInjectiveEnvelope_powerSeries_rat_isArtinian_and_not_finite`: witnesses.

**Sources**: [Matlis 1958](https://doi.org/10.2140/pjm.1958.8.511), *Injective modules over Noetherian rings*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Matlis Duals of Artinian Modules and Finite-Module Completion Biduality

`PaperLib.RingTheory.MatlisDuality.CompletionDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatlisDuality/CompletionDual.lean) · 29 public theorems · 3 definitions · 719 lines

Let `R` be a commutative Noetherian local ring with maximal ideal `𝔪`, residue field `κ`, `𝔪`-adic completion `R̂`, and residue-field injective hull `ι : κ →ₗ[R] E`. Building on `PaperLib.RingTheory.MatlisDuality.TorsionCompletion` and `TauCeti.RingTheory.MatlisDuality.Finite`, this module establishes:

1. **Four-way characterization of Artinian modules and complete symmetric criteria**: `TauCeti.IsInjectiveEnvelope.isArtinian_tfae` proves the equivalence between `IsArtinian R M`, finite cogeneration into `Fin n → E`, `Module.Finite R̂ (M →ₗ[R] E)`, and `IsNoetherian R̂ (M →ₗ[R] E)`, yielding symmetric equivalences over complete Noetherian local rings (`finite_linearMap_iff_isArtinian`, `isNoetherian_linearMap_iff_isArtinian`, `isArtinian_linearMap_iff_finite`, `isArtinian_linearMap_iff_isNoetherian`).
2. **Completion biduality for finitely generated modules**: For any finitely generated `R`-module `N` (without assuming `R` complete), `TauCeti.IsInjectiveEnvelope.adicCompletionEquivDoubleDual` constructs the canonical `R̂`-linear isomorphism `AdicCompletion (maximalIdeal R) N ≃ₗ[R̂] ((N →ₗ[R] E) →ₗ[R] E)` compatible with `AdicCompletion.of` and `LinearMap.applyₗ` (`comp_of_adicCompletionEquivDoubleDual`), proving that `LinearMap.applyₗ` is bijective (or surjective) if and only if `N` is `𝔪`-adically complete (`bijective_applyₗ_iff_isAdicComplete`, `surjective_applyₗ_iff_isAdicComplete`).
3. **Concrete nontrivial incomplete and complete witnesses**: Over `ℚ[X]_(X)` (`Localization.AtPrime (Ideal.span {(Polynomial.X : Polynomial ℚ)})`) and `ℤ_(2)` (`Localization.AtPrime (Ideal.span {(2 : ℤ)})`), `not_isAdicComplete_localizationAtPrime_X_rat`, `not_isAdicComplete_localizationAtPrime_two`, `injective_and_not_surjective_applyₗ_localizationAtPrime_X_rat`, and `injective_and_not_surjective_applyₗ_localizationAtPrime_two` exhibit 1-dimensional Noetherian local domains whose double-dual evaluation is injective but not surjective, contrasted with complete-case witnesses on `ℚ` (`bijective_applyₗ_rat_residueField`) and on the `2`-adic completion (`exists_isInjectiveEnvelope_adicCompletion_bijective_applyₗ`).

**Main declarations**

- `TauCeti.IsInjectiveEnvelope.adicCompletionLinearEquivEnd`, `TauCeti.IsInjectiveEnvelope.finite_adicCompletion_linearMap_of_isArtinian`, `TauCeti.IsInjectiveEnvelope.isArtinian_tfae`, `TauCeti.IsInjectiveEnvelope.finite_adicCompletion_linearMap_iff_isArtinian`, `TauCeti.IsInjectiveEnvelope.isNoetherian_adicCompletion_linearMap_iff_isArtinian`, `TauCeti.IsInjectiveEnvelope.exists_injective_pi_iff_isArtinian`
- `TauCeti.IsInjectiveEnvelope.finite_linearMap_iff_isArtinian`, `TauCeti.IsInjectiveEnvelope.isNoetherian_linearMap_iff_isArtinian`, `TauCeti.IsInjectiveEnvelope.isArtinian_linearMap_iff_finite`, `TauCeti.IsInjectiveEnvelope.isArtinian_linearMap_iff_isNoetherian`
- `TauCeti.IsInjectiveEnvelope.adicCompletionLinearMapEquivDoubleDual`, `TauCeti.IsInjectiveEnvelope.adicCompletionEquivDoubleDual`, `TauCeti.IsInjectiveEnvelope.comp_of_adicCompletionEquivDoubleDual`, `TauCeti.IsInjectiveEnvelope.bijective_applyₗ_iff_bijective_of`, `TauCeti.IsInjectiveEnvelope.bijective_applyₗ_iff_isAdicComplete`, `TauCeti.IsInjectiveEnvelope.surjective_applyₗ_iff_isAdicComplete`
- `IsLocalRing.not_isAdicComplete_localizationAtPrime_X_rat`, `IsLocalRing.not_isAdicComplete_localizationAtPrime_two`, `TauCeti.IsInjectiveEnvelope.injective_and_not_surjective_applyₗ_localizationAtPrime_X_rat`, `TauCeti.IsInjectiveEnvelope.injective_and_not_surjective_applyₗ_localizationAtPrime_two`, `TauCeti.exists_isInjectiveEnvelope_not_surjective_applyₗ_polynomial_rat`, `TauCeti.exists_isInjectiveEnvelope_not_surjective_applyₗ`, `TauCeti.bijective_applyₗ_rat_residueField`, `TauCeti.exists_isInjectiveEnvelope_adicCompletion_bijective_applyₗ`

**Sources**: [Matlis 1958](https://doi.org/10.2140/pjm.1958.8.511), *Injective modules over Noetherian rings*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Prime Quotient Envelopes, Associated Primes, and Matlis's Structure Theorem

`PaperLib.RingTheory.MatlisDuality.InjectiveStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatlisDuality/InjectiveStructure.lean) · 34 public theorems · 8 definitions · 957 lines

Building on `PaperLib.RingTheory.MatlisDuality.Uniform`, this module develops prime quotient injective envelopes, essential-extension invariance and non-Noetherian sharpness of associated primes, Matlis's classification and coproduct decomposition of injective modules over commutative Noetherian rings, and rational/Prüfer witnesses over `ℤ`:

1. **Prime quotient uniformity and envelopes**: over any commutative ring `R` and prime `p`, `R ⧸ p` is uniform, any injective envelope `E` of `R ⧸ p` is uniform and indecomposable with local endomorphism ring and bijective `s`-multiplication iff `s ∉ p`, and `E(R ⧸ p) ≃ₗ[R] E(R ⧸ q)` iff `p = q`.
2. **Associated primes and sharpness**: strict point-annihilator primes agree across essential monomorphisms over any commutative semiring, while radical associated primes (`associatedPrimes`) agree over commutative Noetherian semirings and fail invariance over `MvPolynomial (Option ℕ) ℚ`.
3. **Matlis structure theorem and `ℤ`-witnesses**: over a commutative Noetherian ring `R`, an injective module is indecomposable iff uniform iff its endomorphism ring is local iff it is an injective envelope of `R ⧸ p`, every injective `R`-module decomposes into a direct sum of such envelopes, and `ℚ` and the Prüfer `2`-group give non-Artinian and Artinian witnesses over `ℤ`.

**Main declarations**

- Prime envelopes & associated primes: `Module.IsUniform.quotient_of_isPrime`, `TauCeti.IsEssential.injective_toLinearMap_smul_iff`, `TauCeti.IsInjectiveEnvelope.bijective_toLinearMap_smul_iff`, `TauCeti.IsInjectiveEnvelope.nonempty_linearEquiv_quotient_prime_iff`, `TauCeti.IsEssential.setOf_isPrime_and_exists_eq_colon_singleton_eq`, `TauCeti.IsEssential.exists_eq_radical_colon_singleton_iff_of_isPrime`, `TauCeti.IsEssential.associatedPrimes_eq`, `TauCeti.IsInjectiveEnvelope.associatedPrimes_eq`, `TauCeti.IsInjectiveEnvelope.associatedPrimes_quotient_prime`, `TauCeti.IsEssential.sharpness_associatedPrimes_mvPolynomial_option`, `TauCeti.IsEssential.exists_associatedPrimes_ssubset`.
- Matlis structure & witnesses: `Module.Injective.indecomposable_tfae`, `Module.Injective.isIndecomposableModule_iff_exists_isInjectiveEnvelope`, `Module.Injective.exists_isInternal_isIndecomposableModule`, `Module.Injective.exists_directSum_linearEquiv`, `Module.Injective.exists_family_isInjectiveEnvelope_directSum_linearEquiv`, `Module.isInjectiveEnvelope_algebraLinearMap_int_rat`, `Module.not_isArtinian_int_rat`, `Module.exists_isInjectiveEnvelope_pruferTwo`, `Module.isArtinian_pruferTwo`.

**Sources**: [Matlis 1958](https://doi.org/10.2140/pjm.1958.8.511), *Injective modules over Noetherian rings*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Torsion Restriction Duals, Faithful Exactness Reflection, and Matlis Lattice Duality

`PaperLib.RingTheory.MatlisDuality.LatticeDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatlisDuality/LatticeDuality.lean) · 68 public theorems · 6 definitions · 903 lines

For a commutative ring `R`, an `R`-module `M`, and an injective `R`-module `E`, this module builds four pillars of Matlis duality on `TauCeti.Algebra.Module.Injective` and `TauCeti.RingTheory.MatlisDuality`:

1. **Torsion restriction duals**: restriction `(M →ₗ[R] E) →ₗ[R] (M[I] →ₗ[R] E)` is surjective and, for finitely generated `I`, has kernel `I • ⊤`, inducing `((M →ₗ[R] E) ⧸ (I • ⊤)) ≃ₗ[R] (Submodule.torsionBySet R M I →ₗ[R] E)`.
2. **Semilocal cogenerator length duality and faithful exactness reflection**: when `R ⧸ Ring.jacobson R` is a semisimple `R`-module, an injective envelope `f : R ⧸ J(R) →ₗ[R] E` has `length_R(Hom_R(R ⧸ 𝔪, E)) = 1` for every maximal ideal `𝔪`, preserving length and biduality on finite-length modules; for injective cogenerators (and local rings with embedded residue field), `Hom_R(-, E)` reflects zero modules, exactness, injectivity, and surjectivity.
3. **Matlis orthogonal lattice duality**: `Submodule.matlisOrthogonal` and `Submodule.matlisPreorthogonal` form an antitone Galois connection, compute quotient/submodule duals, satisfy `^⊥(N^⊥) = N`, and under biduality define an order anti-isomorphism `Submodule R M ≃o (Submodule R (M →ₗ[R] E))ᵒᵈ` preserving `TauCeti.IsIndecomposableModule`.
4. **Infinite-dimensional and rational witnesses**: over any field `k`, `ℕ →₀ k` is neither finite nor Artinian and double-dual evaluation is injective but not surjective; concrete witnesses over `ℚ` and `ℚ × ℚ` demonstrate non-vacuity of `matlisOrthogonal` and `matlisPreorthogonal`.

**Main declarations**

- `Submodule.surjective_lcomp_torsionBySet_subtype`, `Submodule.ker_lcomp_torsionBySet_subtype_of_fg`, `Submodule.quotientSmulTopEquivTorsionBySetDual`: torsion restriction surjectivity, kernel, and linear equivalence.
- `Ring.isSemisimpleModule_quotient_jacobson_iff`, `TauCeti.IsInjectiveEnvelope.length_quotient_maximal_eq_one`, `TauCeti.IsInjectiveEnvelope.length_linearMap_of_isSemisimpleModule_quotient_jacobson`, `TauCeti.IsInjectiveEnvelope.bijective_applyₗ_of_isSemisimpleModule_quotient_jacobson`: semilocal Jacobson-quotient cogenerator criterion and finite-length Matlis duality.
- `TauCeti.exact_lcomp_iff_of_forall_isMaximal`, `TauCeti.exact_lcomp_iff_of_injective`, `TauCeti.surjective_lcomp_iff_injective_of_injective`, `TauCeti.injective_lcomp_iff_surjective_of_injective`: faithful exactness reflection.
- `Submodule.matlisOrthogonal`, `Submodule.matlisPreorthogonal`, `Submodule.quotientDualEquivMatlisOrthogonal`, `Submodule.quotientMatlisOrthogonalEquivDual`: Matlis orthogonal calculus and quotient/submodule duals.
- `TauCeti.matlisSubmoduleOrderIsoOfBijective`, `TauCeti.matlisOrthogonal_inf_of_bijective_applyₗ`, `TauCeti.isIndecomposableModule_linearMap_iff_of_bijective_applyₗ`: bidual lattice anti-isomorphism, intersection dual, and indecomposability preservation.
- `Module.not_finite_finsupp_nat`, `Module.not_isArtinian_finsupp_nat`, `Module.injective_and_not_surjective_applyₗ_finsupp_nat`: infinite-dimensional vector space witnesses.

**Sources**: [Matlis 1958](https://doi.org/10.2140/pjm.1958.8.511), *Injective modules over Noetherian rings*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Adic Power-Torsion, Completion Submodule Lattices, and Injective-Hull Descent

`PaperLib.RingTheory.MatlisDuality.TorsionCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatlisDuality/TorsionCompletion.lean) · 39 public theorems · 6 definitions · 866 lines

Let `R` be a commutative local ring with maximal ideal `𝔪` and residue field `κ`. Building on `TauCeti.RingTheory.AdicCompletion.Torsion` and `TauCeti.RingTheory.MatlisDuality.Endomorphism`, this module establishes the maximal-ideal-power torsion, completion submodule-lattice, and injective-hull descent theorems over local rings:

1. **Artinian modules, socle essentiality, and finite dimensionality over arbitrary local rings**: Every element of an Artinian module over any commutative local ring `R` lies in `(maximalIdeal R).primaryComponent M` (`IsArtinian.mem_primaryComponent_maximalIdeal`), with no Noetherian assumption on `R`. Over any commutative ring, `Submodule.torsionBySet R M I` is essential in every `I`-power-torsion module (`TauCeti.isEssential_torsionBySet_of_mem_primaryComponent`); over a local ring it equals `TauCeti.socle R M` (`IsLocalRing.socle_eq_torsionBySet_maximalIdeal`), is finite-dimensional over `R ⧸ maximalIdeal R` (`IsArtinian.finite_quotient_maximalIdeal_torsionBySet`) and `R`-linearly isomorphic to `Fin n → ResidueField R` (`IsArtinian.exists_linearEquiv_pi_residueField_torsionBySet_maximalIdeal`), and embeds any Artinian module into `Fin n → E` for any injective `E` containing `κ` (`TauCeti.exists_injective_pi_of_isArtinian`).
2. **Completion submodule lattice, endomorphism ring, and invariants on `I`-power-torsion modules**: Restriction of scalars gives an order isomorphism `TauCeti.AdicCompletion.torsionSubmoduleOrderIso` between submodules over `AdicCompletion I R` and submodules over `R`, preserving `IsArtinian`, `IsNoetherian`, `IsFiniteLength`, `Module.length`, `TauCeti.IsEssential`, and `TauCeti.IsIndecomposableModule`, together with the endomorphism ring isomorphism `TauCeti.AdicCompletion.torsionEndRingEquiv` and the `AdicCompletion I R`-linear Hom equivalence `TauCeti.AdicCompletion.torsionRestrictScalarsLinearEquiv`.
3. **Smallness, finiteness, and descent of the residue-field injective hull**: `AdicCompletion.small` propagates `Small.{v}` to `AdicCompletion I M` (alongside `AdicCompletion.finite_of_finite` from `PaperLib.RingTheory.AdicCompletion.Module`). Over a Noetherian local ring `R`, `AdicCompletion.residueFieldEquiv` identifies the residue fields of `R` and its completion, and for any injective hull `hι : TauCeti.IsInjectiveEnvelope ι`, `E` is injective over the completion (`TauCeti.IsInjectiveEnvelope.moduleInjective_adicCompletion`) with completed hull map `hι.adicCompletionResidueFieldMap` (`TauCeti.IsInjectiveEnvelope.isInjectiveEnvelope_adicCompletionResidueFieldMap`) and canonical endomorphism ring isomorphism `TauCeti.IsInjectiveEnvelope.adicCompletionRingEquivEndAdicCompletion`.

**Main declarations**

- `TauCeti.isEssential_torsionBySet_of_mem_primaryComponent`, `IsLocalRing.socle_eq_torsionBySet_maximalIdeal`
- `IsArtinian.mem_primaryComponent_maximalIdeal`, `IsArtinian.primaryComponent_maximalIdeal_eq_top`, `IsArtinian.finite_quotient_maximalIdeal_torsionBySet`, `IsArtinian.exists_linearEquiv_pi_residueField_torsionBySet_maximalIdeal`, `TauCeti.exists_injective_pi_of_isArtinian`
- `TauCeti.AdicCompletion.torsionSubmoduleOrderIso`, `TauCeti.AdicCompletion.torsionEndRingEquiv`, `TauCeti.AdicCompletion.torsionRestrictScalarsLinearEquiv`, `TauCeti.AdicCompletion.isArtinian_adicCompletion_iff`, `TauCeti.AdicCompletion.isNoetherian_adicCompletion_iff`, `TauCeti.AdicCompletion.length_adicCompletion_eq`, `TauCeti.AdicCompletion.isEssential_restrictScalars_iff`, `TauCeti.AdicCompletion.isIndecomposableModule_adicCompletion_iff`
- `AdicCompletion.small`, `AdicCompletion.residueFieldEquiv` (with `AdicCompletion.finite_of_finite` imported from `PaperLib.RingTheory.AdicCompletion.Module`)
- `TauCeti.IsInjectiveEnvelope.adicCompletionResidueFieldMap`, `TauCeti.IsInjectiveEnvelope.moduleInjective_adicCompletion`, `TauCeti.IsInjectiveEnvelope.isInjectiveEnvelope_adicCompletionResidueFieldMap`, `TauCeti.IsInjectiveEnvelope.adicCompletionRingEquivEndAdicCompletion`

**Sources**: [Matlis 1958](https://doi.org/10.2140/pjm.1958.8.511), *Injective modules over Noetherian rings*; [Schenzel & Simon 2018](https://doi.org/10.1007/978-3-319-96517-8), *Completion, Čech and Local Homology and Cohomology*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Schenzel–Simon Torsion-Dual Tensor Formula

`PaperLib.RingTheory.MatlisDuality.TorsionDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatlisDuality/TorsionDual.lean) · 18 public theorems · 6 definitions · 355 lines

This module establishes the Schenzel–Simon torsion-dual tensor formula over a commutative ring `R`, identifying the quotient tensor product `(R ⧸ I) ⊗[R] (M →ₗ[R] E)` and the quotient dual `(M →ₗ[R] E) ⧸ (I • ⊤)` with the `E`-dual of the `I`-torsion submodule `Submodule.torsionBySet R M I →ₗ[R] E` and of the cyclic-quotient `Hom` module `((R ⧸ I) →ₗ[R] M) →ₗ[R] E` whenever `I` is a finitely generated ideal and `E` is an injective `R`-module. All results are proved under standard Lean axioms.

**Main declarations**

- `Ideal.smul_top_le_ker_lcomp_torsionBySet_subtype`
- `Ideal.surjective_lcomp_torsionBySet_subtype`
- `Ideal.ker_lcomp_torsionBySet_subtype_of_fg`
- `Ideal.quotSMulDualEquivTorsionBySetDual`
- `Ideal.quotTensorDualEquivTorsionBySetDual`
- `Ideal.quotTensorDualEquivQuotientHomDual`
- `Ideal.surjective_lcomp_torsionBySet_subtype_univ`
- `Ideal.ker_lcomp_torsionBySet_subtype_of_fg_univ`
- `Ideal.quotSMulDualEquivTorsionBySetDualUniv`
- `Ideal.quotTensorDualEquivTorsionBySetDualUniv`
- `Ideal.quotTensorDualEquivQuotientHomDualUniv`

**Sources**: [Schenzel & Simon 2018](https://doi.org/10.1007/978-3-319-96517-8), *Completion, Čech and Local Homology and Cohomology*


### Uniform Modules and the Bass–Papp Theorem

`PaperLib.RingTheory.MatlisDuality.Uniform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatlisDuality/Uniform.lean) · 29 public theorems · 0 definitions · 469 lines

This module develops the lattice theory of uniform modules over semirings and rings (extending `Module.IsUniform` from `PaperLib.RingTheory.OreLocalization.UniformDimension`), characterizes units and the unique maximal ideal of the endomorphism ring of a uniform injective module, proves the full Bass–Papp equivalence characterizing left Noetherian rings via direct sums of Baer and injective modules (combining the forward implications from `PaperLib.RingTheory.QuasiFrobenius.BassPapp` with the countable-direct-sum converse), and provides domain-authentic positive and negative witnesses:

1. **Uniform modules** (`Module.IsUniform`): a module `M` over a semiring `R` is uniform when it is nontrivial and every nonzero submodule is essential (`TauCeti.IsEssential`), equivalently when any two nonzero submodules intersect nontrivially. Uniformity transfers across semilinear equivalences and essential monomorphisms (`TauCeti.IsEssential.isUniform_iff`), implies indecomposability (`Module.IsUniform.isIndecomposableModule`), holds for simple modules, and on injective modules over any ring is equivalent both to indecomposability and to having a local endomorphism ring (`Module.IsUniform.isLocalRing_end`, `Module.Injective.isIndecomposableModule_iff_isUniform`), whose units are the endomorphisms with trivial kernel (`Module.IsUniform.isUnit_end_iff_ker_eq_bot`) and whose unique maximal ideal `Ring.jacobson (Module.End R Q)` consists of endomorphisms with nonzero kernel (`Module.IsUniform.mem_jacobson_end_iff`, `Module.IsUniform.existsUnique_isMaximal_ideal_end`).
2. **The Bass–Papp theorem** (`Module.isNoetherianRing_tfae`): over a left Noetherian ring `R`, every indexed direct sum (`Π₀ i, E i`, `⨁ i, E i`, `ι →₀ M`) of Baer or injective `R`-modules is Baer or injective (`PaperLib.RingTheory.QuasiFrobenius.BassPapp`); conversely, if countable direct sums of injective (or Baer) left `R`-modules in `R`'s universe are injective (or Baer), then `R` is left Noetherian.
3. **Domain-authentic witnesses** over `ℤ` and `MvPolynomial ℕ ℚ`: commutative integral domains as uniform self-modules (`Module.IsUniform.of_isDomain`), `ℤ` as a uniform non-injective `ℤ`-module, `ℤ × ℤ` as a nontrivial non-uniform `ℤ`-module, and failure of countable injective direct sums over the non-Noetherian polynomial ring `MvPolynomial ℕ ℚ`.

**Main declarations**

- `Module.IsUniform.submodule`, `Module.isUniform_coe_iff`, `Module.IsUniform.of_linearEquiv`, `LinearEquiv.isUniform_iff`, `Module.IsUniform.isIndecomposableModule`, `Module.IsUniform.of_isSimpleModule`, `TauCeti.isEssential_range_comp_iff`, `TauCeti.IsEssential.isUniform_iff`, `TauCeti.IsInjectiveEnvelope.isUniform_iff`, `Module.Injective.isUniform_of_isIndecomposableModule`, `Module.Injective.isIndecomposableModule_iff_isUniform`, `Module.IsUniform.isUnit_end_iff_ker_eq_bot`, `Module.IsUniform.mem_nonunits_end_iff`, `Module.IsUniform.isLocalRing_end`, `Module.IsUniform.isMaximal_jacobson_end`, `Module.IsUniform.isMaximal_ideal_end_iff`, `Module.IsUniform.existsUnique_isMaximal_ideal_end`, `Module.IsUniform.mem_jacobson_end_iff`, `Module.IsUniform.coe_jacobson_end`, `Module.Injective.isUniform_iff_isLocalRing_end`, `Module.Injective.isIndecomposableModule_iff_isLocalRing_end`.
- `Module.isNoetherianRing_tfae`, `Module.isNoetherianRing_iff_forall_injective_directSum`, `Module.isNoetherianRing_iff_forall_baer_directSum`.
- `Module.IsUniform.of_isDomain`, `Module.not_injective_int`, `Module.not_isNoetherianRing_mvPolynomial_nat_rat`, `Module.exists_injective_not_injective_directSum_mvPolynomial`.

**Sources**: [Matlis 1958](https://doi.org/10.2140/pjm.1958.8.511), *Injective modules over Noetherian rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Bass 1962](https://doi.org/10.1090/s0002-9947-1962-0138644-8), *Injective Dimension in Noetherian Rings*


