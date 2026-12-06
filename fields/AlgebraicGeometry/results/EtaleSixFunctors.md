# Etale Six Functors

Area `PaperLib.AlgebraicGeometry.EtaleSixFunctors` of DeepMind's PaperLib: 2 modules, 68 public theorems, 47 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EtalePi1Brauer` | 38 | Grothendieck Étale Fundamental Group, Cohomological Brauer Group, and Unramified Cohomology |
| `WeilPurityCrystalline` | 30 | Deligne Weil II Weight Filtrations, Katz–Messing, Kloosterman Bounds, and Crystalline/Syntomic |

### Grothendieck Étale Fundamental Group, Cohomological Brauer Group, and Unramified Cohomology

`PaperLib.AlgebraicGeometry.EtaleSixFunctors.EtalePi1Brauer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/EtaleSixFunctors/EtalePi1Brauer.lean) · 38 public theorems · 37 definitions · 1,448 lines

This module develops the Grothendieck étale fundamental group $\pi_1^{\text{ét}}(X, \bar{x})$, the tame-versus-wild dichotomy for finite étale covers, Grothendieck's homotopy exact sequence, functorial small étale cohomology for $\mathbb{G}_m$ and $\mu_n$, the cohomological Brauer group $\mathrm{Br}'(X) = H^2_{\text{ét}}(X, \mathbb{G}_m)_{\mathrm{tors}}$ with the Kummer--Picard--Brauer exact sequence, and Bloch--Ogus unramified étale cohomology under standard Lean axioms.

**Main declarations**

- `AlgebraicGeometry.Scheme.EtaleFundamentalGroup`, `AlgebraicGeometry.Scheme.Hom.etalePiOneMap`, `AlgebraicGeometry.Scheme.etalePiOnePathEquiv`, `AlgebraicGeometry.Scheme.etalePiOneSpecFieldEquiv`: profinite $\pi_1^{\text{ét}}$ and Galois comparison.
- `AlgebraicGeometry.FiniteEtale.IsWildFiniteEtaleCover`, `AlgebraicGeometry.FiniteEtale.tame_or_wild_of_isFinite_of_etale`: tame/wild dichotomy and Artin--Schreier wild covers.
- `AlgebraicGeometry.Scheme.IsHomotopyExactPiOne`, `AlgebraicGeometry.Scheme.isHomotopyExactPiOne_iff_galois`, `AlgebraicGeometry.Scheme.homotopyExactBaseQuotientEquiv`: homotopy exactness and quotient.
- `AlgebraicGeometry.Scheme.Hom.etaleGmCohomologyPullback`, `AlgebraicGeometry.Scheme.Hom.smallEtaleMuCohomologyMap`: functorial $\mathbb{G}_m$ and $\mu_n$ cohomology.
- `AlgebraicGeometry.Scheme.CohomologicalBrauerGroup`, `AlgebraicGeometry.Scheme.kummerBrauerDelta`, `AlgebraicGeometry.Scheme.muTwoCohomologyEquivBrauerNTorsion`: $\mathrm{Br}'(X)$ and Kummer--Picard--Brauer exactness.
- `AlgebraicGeometry.IsValuationSubringOver`, `AlgebraicGeometry.unramifiedGmCohomology`, `AlgebraicGeometry.unramifiedBrauerGroup`: Bloch--Ogus unramified cohomology and purity.

**Sources**: [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Colliot-Thélène & Skorobogatov 2021](https://doi.org/10.1007/978-3-030-74248-5), *The Brauer–Grothendieck Group*; [Grothendieck & Raynaud 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Grothendieck 1966](https://openalex.org/W1879311547), *Le groupe de Brauer : I. Algèbres d'Azumaya et interprétations diverses*; [Grothendieck 1966](https://openalex.org/W1528388483), *Le groupe de Brauer*


### Deligne Weil II Weight Filtrations, Katz–Messing, Kloosterman Bounds, and Crystalline/Syntomic

`PaperLib.AlgebraicGeometry.EtaleSixFunctors.WeilPurityCrystalline` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/EtaleSixFunctors/WeilPurityCrystalline.lean) · 30 public theorems · 10 definitions · 1,429 lines

Flags: 2 results depend on megatheorems

Building on `PaperLib.AlgebraicGeometry.PerverseSheaves` (`FrobeniusWeight`, `WeilPurity`, `WeilConjectures`, `GrothendieckLefschetz`), `PaperLib.NumberTheory.Kloosterman.Defs`, `PaperLib.AlgebraicGeometry.LogCrystallineCohomology`, `PaperLib.AlgebraicGeometry.Sites`, `PaperLib.RingTheory.Dagger.MonskyWashnitzerCohomology`, and `PaperLib.RingTheory.WittVector.Truncated`, this module develops:

1. **Deligne Weil II mixed weight filtrations, morphism strictness, and uniqueness (`Module.End.IsIotaWeightFiltration`)**: increasing Frobenius-invariant submodule filtrations `W : ℤ →o Submodule E V` whose `m`-th graded subquotients `weightSubquotient W m` carry `ι`-punctually pure induced endomorphisms of weight `m`, single-step pure filtrations (`pureStepFiltration`), interval eigenvalue bounds on filtration pieces (`HasIotaWeightsLE`) and quotients (`HasIotaWeightsGE`), automatic preservation of weight filtrations under any Frobenius-intertwining linear map, Deligne's uniqueness theorem (`eq_of_isIotaWeightFiltration`), and a concrete mixed weight `{0, 2}` witness on `ℂ × ℂ`.
2. **Pure Frobenius stalk trace/determinant bounds and Kloosterman sheaf bridge**: bounding `‖ι (LinearMap.trace E V F)‖ ≤ finrank E V * q^(d * w / 2)` for `HasIotaWeightsLE` and `‖ι (LinearMap.det F)‖ = q^(finrank E V * d * w / 2)` for `IsIotaPunctuallyPure` over algebraically closed fields, rank-`2` weight-`1` Kloosterman stalk trace bound `2 * √q`, and exact second-moment comparison with `AddChar.kloostermanSum`.
3. **Katz–Messing `ℓ`-independence of characteristic polynomials and Betti numbers**: deducing as `@[megatheorem_corollary]` theorems from Dwork zeta rationality (`dwork_hasseWeilZeta_rational`) and the existing allowlisted pillars (`grothendieck_lefschetz_trace_formula` and `deligne_weil_purity_smooth_proper`) that `(geometricFrobeniusEnd a ℓ i.1).charpoly.reverse` equals `(P i).map (Int.castRingHom _)` for an `ℓ`-independent integral polynomial tuple `P`, identifying `finrank H^i(X_{k̄}, Q̄_ℓ) = (P i).natDegree`, and proving `ℓ`-independence of all `ℓ`-adic Betti numbers across all primes `ℓ₁, ℓ₂` invertible in `k`.
4. **Witt–Nygaard filtrations, Fontaine–Messing/BMS syntomic cohomology, and crystalline/rigid comparisons**: the Nygaard filtration `WittVector.nygaardSubmodule` on `WittVector.frobenius`-semilinear `𝕎 R`-modules, unit-crystal identification `nygaardSubmodule = Ideal.span {p^i}` over perfect rings, the syntomic fixed subgroup `WittVector.syntomicFixedAddSubgroup` and divided-Frobenius operator `WittVector.syntomicDiff`, exact Artin–Schreier–Witt fixed locus (`r = 0`) vs vanishing (`1 ≤ r`) on `𝕎 (ZMod p)`, and the `p`-adic Monsky–Washnitzer to divided-power crystalline degree-`0` comparison equivalence `TauCeti.Dagger.monskyWashnitzerDPDeRhamZeroEquiv`.

**Main declarations**

- `Module.End.weightSubquotient`, `Module.End.weightGradedEnd`, `Module.End.IsIotaWeightFiltration`, `Module.End.pureStepFiltration`, `Module.End.hasIotaWeightsLE_restrict_of_isIotaWeightFiltration`, `Module.End.hasIotaWeightsGE_quotient_of_isIotaWeightFiltration`, `Module.End.map_le_of_isIotaWeightFiltration`, `Module.End.eq_of_isIotaWeightFiltration`
- `Module.End.norm_trace_le_finrank_mul_of_hasIotaWeightsLE`, `Module.End.norm_det_eq_of_isIotaPunctuallyPure`, `Module.End.norm_trace_le_two_mul_sqrt_of_rank_two_weight_one`, `AddChar.sum_unit_norm_kloostermanSum_sq_le_weil_bound`
- `AlgebraicGeometry.katz_messing_charpoly_reverse_eq_weil_poly`, `AlgebraicGeometry.katz_messing_betti_ell_independent`
- `WittVector.nygaardSubmodule`, `WittVector.nygaardSubmodule_unitCrystal_eq_span_pow`, `WittVector.syntomicFixedAddSubgroup`, `WittVector.syntomicDiff`, `WittVector.syntomicFixedAddSubgroup_zmod_zero`, `WittVector.syntomicFixedAddSubgroup_zmod_eq_bot_of_pos`, `TauCeti.Dagger.padicPrimeUniformizer`, `TauCeti.Dagger.monskyWashnitzerDPDeRhamZeroEquiv`

**Sources**: [Freitag & Kiehl 1988](https://doi.org/10.1007/978-3-662-02541-3), *Etale Cohomology and the Weil Conjecture*; [Kiehl & Weissauer 2001](https://doi.org/10.1007/978-3-662-04576-3), *Weil Conjectures, Perverse Sheaves and l'adic Fourier Transform*; [Deligne 1980](https://doi.org/10.1007/bf02684780), *La conjecture de Weil : II*; [Berthelot 1974](https://doi.org/10.1007/bfb0068636), *Cohomologie Cristalline des Schémas de Caractéristique p > 0*; [Katz & Messing 1974](https://doi.org/10.1007/bf01405203), *Some consequences of the Riemann hypothesis for varieties over finite fields*; [Deligne 1977](https://doi.org/10.1007/bfb0091523), *Applications de la formule des traces aux sommes trigonométriques*; [Katz 1988](https://doi.org/10.1515/9781400882120), *Gauss Sums, Kloosterman Sums, and Monodromy Groups*


