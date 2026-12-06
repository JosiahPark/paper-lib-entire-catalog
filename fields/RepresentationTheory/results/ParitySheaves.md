# Parity Sheaves

Area `PaperLib.RepresentationTheory.ParitySheaves` of DeepMind's PaperLib: 2 modules, 74 public theorems, 25 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Filtration` | 28 | Cellular Filtrations and Noetherian Hom-Module Finiteness |
| `IntersectionForm` | 46 | Minuscule Coweights, Idempotent Splitting Rank, and Local Intersection Pairings |

### Cellular Filtrations and Noetherian Hom-Module Finiteness

`PaperLib.RepresentationTheory.ParitySheaves.Filtration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ParitySheaves/Filtration.lean) · 28 public theorems · 5 definitions · 400 lines

This module develops finite standard and costandard cellular filtrations in arbitrary categories by open-closed excision dévissage over finite sets of strata and single-stratum canonical truncation towers, upgrades additive linear adjunctions to `Λ`-linear equivalences on morphism modules, and establishes finite generation of morphism and endomorphism modules over Noetherian commutative rings along double filtrations.

**Main declarations**

- `CategoryTheory.IsFilteredBy`, `CategoryTheory.isFilteredBy_of_truncationTower`, `CategoryTheory.isFilteredBy_of_finite_support_excision`, `CategoryTheory.isFilteredBy_standard_of_finite_support`, `CategoryTheory.isFilteredBy_costandard_of_finite_support`
- `CategoryTheory.right_adjoint_linear`, `CategoryTheory.adjHomLinearEquiv`, `CategoryTheory.homShriekPushStarPushDiagLinearEquiv`, `CategoryTheory.hom_shriekPush_starPush_finite_of_adjunction`
- `CategoryTheory.hom_finite_of_isFilteredBy_right`, `CategoryTheory.hom_finite_of_isFilteredBy`, `CategoryTheory.end_finite_of_isFilteredBy`, `CategoryTheory.hom_finite_of_adjunction_and_isFilteredBy`, `CategoryTheory.end_module_finite_of_filtration`

**Sources**: [Achar 2021](https://doi.org/10.1090/surv/258), *Perverse Sheaves and Applications to Representation Theory*; Beilinson, Bernstein, Deligne & Gabber 2018, *Analyse et topologie sur les espaces singuliers. I : Faisceaux pervers*; [Juteau, Mautner & Williamson 2014](https://doi.org/10.1090/s0894-0347-2014-00804-3), *Parity sheaves*


### Minuscule Coweights, Idempotent Splitting Rank, and Local Intersection Pairings

`PaperLib.RepresentationTheory.ParitySheaves.IntersectionForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ParitySheaves/IntersectionForm.lean) · 46 public theorems · 20 definitions · 1,356 lines

This module develops three foundational components used in parity sheaf theory:

1. **Minuscule coweights (`IsMinusculeCoweight`) and dominant coweights (`DominantCoweight`)**: minimal elements of preordered weight/coweight sets, together with the dominance partial order on `DominantCoweight P b` for a `RootPairing P` with base `b` induced by `TauCeti.posRootCone`, and the standard proof that for a reduced integral root pairing `P : RootPairing ι ℤ M N` (`Finite ι`), any dominant coweight pairing at most `1` with every positive root is minuscule.
2. **Idempotent factorizations and rank conjugation**: canonical linear equivalence `idempotentFactorRangeEquiv` between `LinearMap.range p` and `LinearMap.range f` when `j ∘ p = f`, `p ∘ p = p`, and `ker j ≤ ker p`, implying `LinearMap.rank p = LinearMap.rank f`, plus rank invariance under domain and codomain linear equivalences (`rank_eq_of_linearEquiv_conj`).
3. **Algebraic local intersection pairings (`LocalIntersectionPairing`)**: graded linear-algebraic pairing data (`bmToLocalCoh`, `localToCohZ`, `cohCup`, `cohOne`, `cupWithCohZ`, `degreeMap`) together with the graded $H^*(Z)$-module cup-product compatibility axioms (`cupWithCohZ_one`, `cupWithCohZ_assoc`, `localToCohZ_cupWithCohZ`), the induced Borel–Moore pairing `bmPairing`, the local intersection form `intersectionForm` and its rank `intersectionFormRank`, nondegeneracy `IsNondegenerate`, idempotent rank splitting, and rank/nondegeneracy invariance under compatible degreewise linear equivalences (`IsCompatibleEquiv`, `comapEquiv`).

**Main definitions**

- `ParitySheaves.IsMinusculeCoweight`, `ParitySheaves.DominantCoweight`, `ParitySheaves.idempotentFactorRangeEquiv`, `ParitySheaves.degreeCastLinearEquiv`, `ParitySheaves.LocalIntersectionPairing`, `ParitySheaves.LocalIntersectionPairing.localCupProduct`, `ParitySheaves.LocalIntersectionPairing.bmPairing`, `ParitySheaves.LocalIntersectionPairing.intersectionForm`, `ParitySheaves.LocalIntersectionPairing.intersectionFormRank`, `ParitySheaves.LocalIntersectionPairing.IsNondegenerate`, `ParitySheaves.LocalIntersectionPairing.IsCompatibleEquiv`, `ParitySheaves.LocalIntersectionPairing.comapEquiv`

**Main results**

- `ParitySheaves.le_iff_eq_of_isMinusculeCoweight`, `ParitySheaves.iic_eq_singleton_of_isMinusculeCoweight`, `ParitySheaves.iio_eq_empty_of_isMinusculeCoweight`, `ParitySheaves.DominantCoweight.isMinusculeCoweight_of_root'_le_one`, `ParitySheaves.DominantCoweight.isMinusculeCoweight_zero`
- `ParitySheaves.rank_eq_of_idempotentFactorization`, `ParitySheaves.rank_eq_of_linearEquiv_conj`
- `ParitySheaves.LocalIntersectionPairing.rank_eq_intersectionFormRank_of_idempotentFactorization`, `ParitySheaves.LocalIntersectionPairing.IsCompatibleEquiv.intersectionFormRank_eq`, `ParitySheaves.LocalIntersectionPairing.IsCompatibleEquiv.isNondegenerate_iff`

**Sources**: [Achar 2021](https://doi.org/10.1090/surv/258), *Perverse Sheaves and Applications to Representation Theory*; [Kashiwara & Schapira 1990](https://doi.org/10.1007/978-3-662-02661-8), *Sheaves on Manifolds*; [Juteau, Mautner & Williamson 2014](https://doi.org/10.1090/s0894-0347-2014-00804-3), *Parity sheaves*; [Fiebig & Williamson 2014](https://doi.org/10.5802/aif.2856), *Parity sheaves, moment graphs and the p-smooth locus of Schubert varieties*


