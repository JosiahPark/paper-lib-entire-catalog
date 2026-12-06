# Henselization

Area `PaperLib.RingTheory.Henselization` of DeepMind's PaperLib: 8 modules, 165 public theorems, 29 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Dimension` | 37 | Stalk Unramifiedness, Krull Dimension, Depth, Cohen–Macaulayness, and Serre's Conditions |
| `Normal/Basic` | 14 | Prime-Stalk Normality, Local Normality, and Discrete Valuation Rings for Henselizations |
| `Normal/Unibranch` | 10 | Raynaud's Unibranch Criterion for Local Henselizations |
| `Normal/Witness` | 12 | Discrete Valuation Ring Witness and Nodal Cubic Counterexample for Local Henselizations |
| `Reduced` | 25 | Reducedness and Nilradical of Étale, Ind-Étale, and Henselized Algebras |
| `Transitivity/Basic` | 31 | Transitivity, Étale-Neighbourhood Absorption, and Closed-Fibre Localization of Henselizations |
| `Transitivity/Stalk` | 23 | Stalk Henselizations along Étale Morphisms and Pair Henselizations |
| `Valuation` | 13 | Henselization of Valued Fields via the Decomposition Field |

### Stalk Unramifiedness, Krull Dimension, Depth, Cohen–Macaulayness, and Serre's Conditions

`PaperLib.RingTheory.Henselization.Dimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselization/Dimension.lean) · 37 public theorems · 0 definitions · 757 lines

Let `R` be a commutative ring, `S` an ind-étale `R`-algebra (`TauCeti.Algebra.IndEtale R S`), and `TauCeti.Henselization.algebra I` the henselization of `(R, I)` along an ideal `I ≤ ⊤`. This module develops the stalkwise unramified structure of ind-étale algebras and deduces the behavior of prime-ideal heights, Krull dimension, module and ring depth, Serre's conditions `(R_n)` and `(S_n)`, Cohen–Macaulayness, and global regularity under pair and local henselization:

1. **Ind-étale algebras over a field and unconditional stalk unramifiedness**: When `K` is a field, every ind-étale `K`-algebra `S` is integral over `K`, von Neumann regular (`∀ x : S, ∃ y : S, x ^ 2 * y = x`), and reduced; every prime ideal `q` of `S` is maximal and its prime localization `Localization.AtPrime q` is a field. Over an arbitrary commutative ring `R` (without Noetherian hypotheses), for every prime `q` of an ind-étale `R`-algebra `S` lying over `p`, the fibre stalk `S_q ⧸ p S_q` is canonically a prime localization of the ind-étale `κ(p)`-algebra `κ(p) ⊗[R] S` and is therefore a field, forcing `(p R_p) S_q = p S_q = q S_q`. When `S` is Noetherian, flat local dimension, depth, and cotangent formulas yield `dim(S_q) = dim(R_{q ∩ R})`, `ht(q) = ht(q ∩ R)`, `depth(S_q) = depth(R_{q ∩ R})`, and `IsRegularLocalRing S_q ↔ IsRegularLocalRing R_{q ∩ R}`.
2. **Krull dimension and depth under henselization (Stacks Tags 06LK, 06LL)**: For any Noetherian commutative ring `R` and ideal `I`, `dim(R^{h,I}) ≤ dim(R)`, with equality whenever `I ≤ (⊥ : Ideal R).jacobson` (and in particular `dim(R^h) = dim(R)` for a Noetherian local ring `R`). For a Noetherian local ring `(R, 𝔪)` and finitely generated `R`-module `M`, `depth_{R^h}(R^h ⊗[R] M) = depth_R(M)` and `depth_{R^h}(R^h) = depth_R(R)`.
3. **Cohen–Macaulayness, Serre's conditions `(R_n)` and `(S_n)`, and global regularity (Stacks Tags 06LM, 06LN)**: For any Noetherian commutative ring `R` and ideal `I`, `(R_n)`, `(S_n)`, Cohen–Macaulayness, and global regularity ascend from `R` to `R^{h,I}`, and satisfy full `↔` equivalences whenever `I ≤ (⊥ : Ideal R).jacobson` (in particular for a local ring at its maximal ideal).
4. **Non-vacuity and strict dimension drop outside the Jacobson radical**: On `ℤ` at `(5)`, `ℤ^{h,(5)}` is a nontrivial 1-dimensional Cohen–Macaulay regular ring; on `ZMod 4` at `(2)`, `(ZMod 4)^{h,(2)}` is nontrivial and Cohen–Macaulay yet non-regular; and on `ZMod 2 × ℤ` at `I = Ideal.span {((0 : ZMod 2), (1 : ℤ))}`, `(ZMod 2 × ℤ)^{h,I}` is nontrivial of Krull dimension `0 < 1 = dim(ZMod 2 × ℤ)`, witnessing sharpness of the Jacobson-radical hypothesis.

**Main declarations**

- `TauCeti.Algebra.IndEtale.isIntegral_of_field`, `TauCeti.Algebra.IndEtale.exists_sq_mul_eq_of_field`, `TauCeti.Algebra.IndEtale.isReduced_of_field`, `TauCeti.Algebra.IndEtale.isMaximal_of_isPrime_of_field`, `TauCeti.Algebra.IndEtale.isField_localization_atPrime_of_field`: integrality, von Neumann regularity, reducedness, prime maximality, and field prime localizations of ind-étale algebras over a field.
- `TauCeti.Algebra.IndEtale.isField_quotient_map_localization_atPrime`, `TauCeti.Algebra.IndEtale.map_localization_atPrime_eq_maximalIdeal`, `TauCeti.Algebra.IndEtale.map_maximalIdeal_localization_atPrime`: unconditional stalk unramifiedness `(p R_p) S_q = p S_q = q S_q` over any commutative ring.
- `TauCeti.Algebra.IndEtale.ringKrullDim_localization_atPrime_eq`, `TauCeti.Algebra.IndEtale.height_eq_height_under`, `TauCeti.Algebra.IndEtale.depth_localization_atPrime_eq`, `TauCeti.Algebra.IndEtale.isRegularLocalRing_localization_atPrime_iff`: stalk Krull dimension, prime height, stalk depth, and stalk regularity invariance for Noetherian ind-étale algebras.
- `TauCeti.Henselization.isField_quotient_map_localization_atPrime`, `TauCeti.Henselization.map_maximalIdeal_localization_atPrime`, `TauCeti.Henselization.ringKrullDim_localization_atPrime_eq`, `TauCeti.Henselization.height_eq_height_under`, `TauCeti.Henselization.depth_localization_atPrime_eq`, `TauCeti.Henselization.isRegularLocalRing_localization_atPrime_iff`: stalkwise specializations to pair henselizations `algebra I`.
- `TauCeti.Henselization.ringKrullDim_algebra_le`, `TauCeti.Henselization.ringKrullDim_algebra_eq_of_le_jacobson`, `TauCeti.Henselization.ringKrullDim_algebra_maximalIdeal`: Krull dimension upper bound and Jacobson/local equality under henselization (Stacks Tag 06LK).
- `TauCeti.Henselization.depth_tensorProduct_algebra`, `TauCeti.Henselization.depth_algebra_maximalIdeal`: module and ring depth preservation over local henselizations (Stacks Tag 06LL).
- `TauCeti.Henselization.satisfiesSerreR_algebra`, `TauCeti.Henselization.satisfiesSerreS_algebra`, `TauCeti.Henselization.isCohenMacaulay_algebra`, `TauCeti.Henselization.isRegularRing_algebra`, `TauCeti.Henselization.satisfiesSerreR_algebra_iff_of_le_jacobson`, `TauCeti.Henselization.satisfiesSerreR_algebra_maximalIdeal_iff`, `TauCeti.Henselization.satisfiesSerreS_algebra_iff_of_le_jacobson`, `TauCeti.Henselization.satisfiesSerreS_algebra_maximalIdeal_iff`, `TauCeti.Henselization.isCohenMacaulay_algebra_iff_of_le_jacobson`, `TauCeti.Henselization.isCohenMacaulay_algebra_maximalIdeal_iff`, `TauCeti.Henselization.isCohenMacaulay_self_algebra_maximalIdeal_iff`, `TauCeti.Henselization.isRegularRing_algebra_iff_of_le_jacobson`, `TauCeti.Henselization.isRegularRing_algebra_maximalIdeal_iff`: ascent and Jacobson/local equivalences for `(R_n)`, `(S_n)`, Cohen–Macaulayness, and global regularity (Stacks Tags 06LM, 06LN).
- `TauCeti.Henselization.ringKrullDim_algebra_span_five_int`, `TauCeti.Henselization.not_isRegularRing_algebra_span_two_zmod_four`, `TauCeti.Henselization.ringKrullDim_algebra_span_zmod_two_prod_int`, `TauCeti.Henselization.exists_nontrivial_ringKrullDim_algebra_lt`: positive, negative, and strict dimension-drop sharpness witnesses.

**Sources**: [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Milne 1980](https://doi.org/10.1515/9781400883981), *Etale Cohomology (PMS-33)*; [Grothendieck & Dieudonné 1966](https://doi.org/10.1007/bf02684343), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Troisième partie*; [Greco 1969](https://doi.org/10.1090/s0002-9947-1969-0251030-1), *Henselization of a Ring with Respect to an Ideal*


### Prime-Stalk Normality, Local Normality, and Discrete Valuation Rings for Henselizations

`PaperLib.RingTheory.Henselization.Normal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselization/Normal/Basic.lean) · 14 public theorems · 0 definitions · 562 lines

For any commutative ring `R`, this module establishes the permanence and descent of prime-stalk normality along ind-étale algebras and pair henselizations, together with local normality, discrete valuation ring ascent and descent, and uniformizer invariance along local henselizations:

1. **Ind-étale and pair-henselization stalk normality**: Without Noetherian hypotheses, if `S` is an ind-étale `R`-algebra and `q` is a prime ideal of `S` whose contraction `q.under R` has an integrally closed domain localization `Localization.AtPrime (q.under R)`, then `Localization.AtPrime q` is an integrally closed domain (`TauCeti.Algebra.IndEtale.isDomain_localization_atPrime_of_localization_under`, `TauCeti.Algebra.IndEtale.isIntegrallyClosed_localization_atPrime_of_localization_under`). Consequently, global stalkwise normality ascends to `TauCeti.Henselization.algebra I` for every ideal `I`, and descends when `I` lies in the Jacobson radical of `R` (`TauCeti.Henselization.forall_isDomain_and_isIntegrallyClosed_localization_iff_of_le_jacobson`).
2. **Local normality and discrete valuation rings**: For any local ring `R`, the henselization `algebra (IsLocalRing.maximalIdeal R)` is an integrally closed domain if and only if `R` is an integrally closed domain (`TauCeti.Henselization.isDomain_and_isIntegrallyClosed_maximalIdeal_iff`), and is an integral domain and discrete valuation ring if and only if `R` is (`TauCeti.Henselization.isDomain_and_isDiscreteValuationRing_maximalIdeal_iff`), preserving and reflecting uniformizers (`TauCeti.Henselization.irreducible_algebraMap_maximalIdeal_iff`).

**Main declarations**

- `TauCeti.Algebra.IndEtale.isDomain_localization_atPrime_of_localization_under`, `TauCeti.Algebra.IndEtale.isIntegrallyClosed_localization_atPrime_of_localization_under`, `TauCeti.Algebra.IndEtale.isDomain_localization_atPrime_of_isIntegrallyClosed`, `TauCeti.Algebra.IndEtale.isIntegrallyClosed_localization_atPrime_of_isIntegrallyClosed`, `TauCeti.Algebra.IndEtale.isIntegrallyClosed`: stalkwise and domain normality for ind-étale algebras.
- `TauCeti.Henselization.isDomain_localization_atPrime_of_localization_under`, `TauCeti.Henselization.isIntegrallyClosed_localization_atPrime_of_localization_under`, `TauCeti.Henselization.isDomain_and_isIntegrallyClosed_localization_atPrime`, `TauCeti.Henselization.isDomain_localization_atPrime`, `TauCeti.Henselization.isIntegrallyClosed_localization_atPrime`, `TauCeti.Henselization.forall_isDomain_and_isIntegrallyClosed_localization_iff_of_le_jacobson`: prime-stalk normality ascent and Jacobson descent for pair henselizations.
- `TauCeti.Henselization.isDomain_and_isIntegrallyClosed_maximalIdeal_iff`, `TauCeti.Henselization.isDomain_maximalIdeal`, `TauCeti.Henselization.isIntegrallyClosed_maximalIdeal`, `TauCeti.Henselization.isDiscreteValuationRing_maximalIdeal`, `TauCeti.Henselization.isDomain_and_isDiscreteValuationRing_maximalIdeal_iff`, `TauCeti.Henselization.irreducible_algebraMap_maximalIdeal_iff`: local normality, discrete valuation ring ascent and descent, and uniformizer invariance for local henselizations.

**Sources**: [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Grothendieck & Dieudonné 1966](https://doi.org/10.1007/bf02684343), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Troisième partie*; [Greco 1969](https://doi.org/10.1090/s0002-9947-1969-0251030-1), *Henselization of a Ring with Respect to an Ideal*


### Raynaud's Unibranch Criterion for Local Henselizations

`PaperLib.RingTheory.Henselization.Normal.Unibranch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselization/Normal/Unibranch.lean) · 10 public theorems · 1 definitions · 449 lines

For any commutative local ring `R` without Noetherian hypotheses, this module establishes the invariance of `IsLocalRing.IsUnibranch` under ring isomorphism and reduction modulo the nilradical, proves Raynaud's characterization of unibranch local rings via the reduction of the local henselization, and deduces unibranchness for Henselian local rings with integral reduction:

1. **Reduction functoriality and invariance**: Any ring equivalence `e : A ≃+* B` induces a canonical ring equivalence `RingEquiv.quotientNilradical e : A ⧸ nilradical A ≃+* B ⧸ nilradical B`. Consequently, `IsLocalRing.IsUnibranch` is invariant under ring isomorphism (`IsLocalRing.isUnibranch_congr`) and under passing to the reduced quotient (`IsLocalRing.isUnibranch_quotient_nilradical_iff`).
2. **Raynaud's unibranch criterion**: A local ring `R` is unibranch (`IsLocalRing.IsUnibranch R`) if and only if the reduction `algebra (IsLocalRing.maximalIdeal R) ⧸ nilradical (algebra (IsLocalRing.maximalIdeal R))` of its local henselization is an integral domain (`TauCeti.Henselization.isUnibranch_iff_isDomain_quotient_nilradical`), and for reduced local rings `R` if and only if `algebra (IsLocalRing.maximalIdeal R)` is an integral domain (`TauCeti.Henselization.isUnibranch_iff_isDomain_of_isReduced`). In particular, local henselization preserves and reflects unibranchness (`TauCeti.Henselization.isUnibranch_maximalIdeal_iff`), and every Henselian local ring whose reduction is a domain is unibranch (`IsLocalRing.IsUnibranch.of_henselianLocalRing_of_isDomain_quotient_nilradical`, `IsLocalRing.IsUnibranch.of_henselianLocalRing`).

**Main declarations**

- `RingEquiv.quotientNilradical`, `RingEquiv.quotientNilradical_def`, `RingEquiv.quotientNilradical_apply_mk`, `RingEquiv.quotientNilradical_symm_apply_mk`: ring equivalence induced on reduced quotients `A ⧸ nilradical A ≃+* B ⧸ nilradical B` by a ring equivalence `A ≃+* B`.
- `IsLocalRing.isUnibranch_congr`, `IsLocalRing.isUnibranch_quotient_nilradical_iff`: isomorphism and nilradical-reduction invariance of `IsLocalRing.IsUnibranch`.
- `TauCeti.Henselization.isUnibranch_iff_isDomain_quotient_nilradical`, `TauCeti.Henselization.isUnibranch_iff_isDomain_of_isReduced`, `TauCeti.Henselization.isUnibranch_maximalIdeal_iff`, `IsLocalRing.IsUnibranch.of_henselianLocalRing_of_isDomain_quotient_nilradical`, `IsLocalRing.IsUnibranch.of_henselianLocalRing`: Raynaud's unibranch characterization and invariance under local henselization.

**Sources**: [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Grothendieck & Dieudonné 1966](https://doi.org/10.1007/bf02684343), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Troisième partie*


### Discrete Valuation Ring Witness and Nodal Cubic Counterexample for Local Henselizations

`PaperLib.RingTheory.Henselization.Normal.Witness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselization/Normal/Witness.lean) · 12 public theorems · 5 definitions · 442 lines

This module supplies concrete positive and negative witnesses for the normality and unibranch theory of local henselizations:

1. **Positive discrete valuation ring witness**: Localizing `ℤ` at `(5)` gives an explicit discrete valuation ring `ℤ_(5)` and uniformizer `5` whose local henselization remains an integrally closed domain and discrete valuation ring in which `5` stays irreducible (`TauCeti.Henselization.exists_isDiscreteValuationRing_and_irreducible_henselization`).
2. **Nodal cubic local domain counterexample**: Localizing the nodal subring `nodalSubring = {f ∈ ℚ[X] | f(1) = f(-1)}` at the maximal ideal `nodalMaximalIdeal` (kernel of evaluation at `1`) produces a `1`-dimensional local integral domain that is not a field and not unibranch (`TauCeti.Henselization.not_isUnibranch_localization_nodalMaximalIdeal`), whose local henselization is not an integral domain (`TauCeti.Henselization.not_isDomain_henselization_localization_nodalMaximalIdeal`, `TauCeti.Henselization.exists_isLocalRing_isDomain_and_not_isDomain_henselization`).

**Main declarations**

- `TauCeti.Henselization.exists_isDiscreteValuationRing_and_irreducible_henselization`: positive `ℤ_(5)` discrete valuation ring and uniformizer preservation witness.
- `TauCeti.Henselization.nodalSubring`, `TauCeti.Henselization.nodalSubring_def`, `TauCeti.Henselization.mem_nodalSubring_iff`: the rational nodal cubic coordinate ring `{f ∈ ℚ[X] | f(1) = f(-1)}`.
- `TauCeti.Henselization.nodalEvalHom`, `TauCeti.Henselization.nodalEvalHom_def`, `TauCeti.Henselization.nodalEvalHom_apply`, `TauCeti.Henselization.nodalEvalHom_surjective`: surjective evaluation at `1` on `nodalSubring`.
- `TauCeti.Henselization.nodalMaximalIdeal`, `TauCeti.Henselization.nodalMaximalIdeal_def`, `TauCeti.Henselization.mem_nodalMaximalIdeal_iff`, `TauCeti.Henselization.nodalMaximalIdeal_isMaximal`: the maximal ideal of the node.
- `TauCeti.Henselization.not_isField_localization_nodalMaximalIdeal`, `TauCeti.Henselization.not_isUnibranch_localization_nodalMaximalIdeal`, `TauCeti.Henselization.not_isDomain_henselization_localization_nodalMaximalIdeal`, `TauCeti.Henselization.exists_isLocalRing_isDomain_and_not_isDomain_henselization`: non-field, non-unibranch, and non-domain local henselization counterexample.

**Sources**: [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Grothendieck & Dieudonné 1966](https://doi.org/10.1007/bf02684343), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Troisième partie*


### Reducedness and Nilradical of Étale, Ind-Étale, and Henselized Algebras

`PaperLib.RingTheory.Henselization.Reduced` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselization/Reduced.lean) · 25 public theorems · 1 definitions · 539 lines

For any commutative ring `R`, this module establishes the permanence of reducedness and the extension of the nilradical along étale algebras, ind-étale algebras, and henselizations of pairs `(R, I)` without Noetherian hypotheses:

1. **Étale and ind-étale permanence**: Every étale algebra `S` over a reduced commutative ring `R` is reduced (`TauCeti.Algebra.Etale.isReduced`), proved first for Noetherian `R` by embedding `R` into the finite product of residue fraction fields at its minimal primes and applying flat base change together with reducedness of unramified algebras over fields, and then in general by Noetherian descent of étale algebras (`Algebra.Etale.exists_subalgebra_fg`). Passing to filtered colimits in `CommAlgCat R` yields reducedness of ind-étale algebras (`TauCeti.Algebra.IndEtale.isReduced`) and of henselizations (`TauCeti.Henselization.isReduced`). More generally, for an arbitrary base ring `R`, the nilradical of any étale or ind-étale `R`-algebra is extended from `nilradical R` (`TauCeti.Algebra.Etale.nilradical_eq_map`, `TauCeti.Algebra.IndEtale.nilradical_eq_map`).
2. **Ascent and Jacobson descent of reducedness**: When `I` is contained in the Jacobson radical of `R` (in particular when `R` is local and `I = IsLocalRing.maximalIdeal R`), faithful flatness of `R → algebra I` descends reducedness, so `IsReduced (algebra I) ↔ IsReduced R` (`TauCeti.Henselization.isReduced_iff_of_le_jacobson`, `TauCeti.Henselization.isReduced_maximalIdeal_iff`).
3. **Unconditional nilradical extension and reduction base change**: For every pair `(R, I)`, `nilradical (algebra I) = (nilradical R).map (algebraMap R (algebra I))` (`TauCeti.Henselization.nilradical_eq_map`), and quotienting by nilradicals commutes canonically with henselization via `TauCeti.Henselization.reductionEquiv`, preserving extended ideals and commuting naturally with morphisms of pairs.
4. **Non-vacuity and sharpness**: Concrete witnesses verify nontrivial reducedness on `(ℤ, (5))`, proper nonzero nilradical on `(ZMod 9, (3))`, and failure of descent outside the Jacobson radical on `(ZMod 4 × ZMod 5, ((1, 0)))`, where the base ring is nonreduced while the henselization is both nontrivial and reduced.

**Main declarations**

- `TauCeti.Algebra.Etale.isReduced`, `TauCeti.Algebra.Etale.isReduced_iff_of_faithfullyFlat`, `TauCeti.Algebra.Etale.nilradical_eq_map`: reducedness ascent, faithfully flat equivalence, and nilradical extension for étale algebras.
- `TauCeti.Algebra.IndEtale.isReduced`, `TauCeti.Algebra.IndEtale.isReduced_iff_of_faithfullyFlat`, `TauCeti.Algebra.IndEtale.nilradical_eq_map`: reducedness ascent, faithfully flat equivalence, and nilradical extension for ind-étale algebras.
- `TauCeti.Henselization.isReduced`, `TauCeti.Henselization.isReduced_of_le_jacobson`, `TauCeti.Henselization.isReduced_iff_of_le_jacobson`, `TauCeti.Henselization.isReduced_maximalIdeal_iff`: reducedness of henselizations and Jacobson descent.
- `TauCeti.Henselization.nilradical_eq_map`, `TauCeti.Henselization.comap_nilradical_algebra`, `TauCeti.Henselization.comap_nilradical_maximalIdeal`: unconditional extension and Jacobson contraction of the nilradical in `TauCeti.Henselization.algebra I`.
- `TauCeti.Henselization.reductionEquiv`, `TauCeti.Henselization.reductionEquiv_def`, `TauCeti.Henselization.reductionEquiv_mk`, `TauCeti.Henselization.reductionEquiv_algebraMap`, `TauCeti.Henselization.reductionEquiv_symm_map`, `TauCeti.Henselization.reductionEquiv_symm_algebraMap`, `TauCeti.Henselization.map_extended_reductionEquiv`, `TauCeti.Henselization.map_extended_reductionEquiv_symm`, `TauCeti.Henselization.reductionEquiv_quotientMap`: canonical ring equivalence identifying `algebra I ⧸ nilradical (algebra I)` with `algebra (I.map (Ideal.Quotient.mk (nilradical R)))`.
- `TauCeti.Henselization.nontrivial_and_isReduced_span_five_int`, `TauCeti.Henselization.nilradical_span_three_zmod_nine_ne_bot_and_ne_top`, `TauCeti.Henselization.not_isReduced_prod_and_isReduced_algebra`, `TauCeti.Henselization.not_span_fst_le_jacobson_prod`, `TauCeti.Henselization.exists_not_isReduced_and_nontrivial_and_isReduced_algebra`: non-vacuity and Jacobson-sharpness witnesses.

**Sources**: [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Milne 1980](https://doi.org/10.1515/9781400883981), *Etale Cohomology (PMS-33)*; [Greco 1969](https://doi.org/10.1090/s0002-9947-1969-0251030-1), *Henselization of a Ring with Respect to an Ideal*; [Grothendieck & Dieudonné 1966](https://doi.org/10.1007/bf02684343), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Troisième partie*


### Transitivity, Étale-Neighbourhood Absorption, and Closed-Fibre Localization of Henselizations

`PaperLib.RingTheory.Henselization.Transitivity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselization/Transitivity/Basic.lean) · 31 public theorems · 10 definitions · 585 lines

This module establishes transitivity, neighbourhood absorption, and localization invariance for the henselization `TauCeti.Henselization.algebra I` of a commutative ring `R` along an ideal `I`:

1. **Nested-ideal transitivity** (`nestedRingEquiv`, `nestedAlgEquiv`): for ideals `J ≤ I` of `R`, henselizing `R` first along `J` and then along `I.map (algebraMap R (algebra J))` is canonically isomorphic to `algebra I` and carries the iterated extended ideal onto `extended I`.
2. **Étale-neighbourhood absorption** (`bijective_map_of_isNeighbourhood`, `neighbourhoodRingEquiv`): for any étale neighbourhood `B` of `(R, I)`, the functorial map `algebra I →+* algebra (I.map (algebraMap R B))` is bijective with inverse sending `algebraMap B _ b` to `stage I ⟨CommAlgCat.of R B, hB⟩ b`.
3. **Localization at closed-fibre units and maximal-ideal stalks** (`isUnit_algebraMap_of_isUnit_quotient`, `localizationLift`, `localizationRingEquiv`, `maximalIdealStalkEquiv`): inverting a submonoid `M ≤ R` whose elements become units in `R ⧸ I` leaves the henselization unchanged, identifying `algebra m` for a maximal ideal `m` with the local-ring henselization of `Localization.AtPrime m`.
4. **Non-vacuity witness** (`nested_span_six_le_span_two_witness`): a nontrivial nested-pair witness on `ℤ`.

**Main declarations**

- `Henselization.nestedRingEquiv`, `Henselization.nestedAlgEquiv`, `Henselization.map_extended_nestedRingEquiv`
- `Henselization.bijective_map_of_isNeighbourhood`, `Henselization.neighbourhoodRingEquiv`, `Henselization.map_extended_neighbourhoodRingEquiv`
- `Henselization.isUnit_algebraMap_of_isUnit_quotient`, `Henselization.localizationLift`, `Henselization.localizationRingEquiv`, `Henselization.maximalIdealStalkEquiv`
- `Henselization.nested_span_six_le_span_two_witness`

**Sources**: [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Milne 1980](https://doi.org/10.1515/9781400883981), *Etale Cohomology (PMS-33)*; [Greco 1969](https://doi.org/10.1090/s0002-9947-1969-0251030-1), *Henselization of a Ring with Respect to an Ideal*


### Stalk Henselizations along Étale Morphisms and Pair Henselizations

`PaperLib.RingTheory.Henselization.Transitivity.Stalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselization/Transitivity/Stalk.lean) · 23 public theorems · 8 definitions · 873 lines

This module establishes stalk-henselization equivalences along residue-isomorphic étale morphisms and closed-fibre primes of pair henselizations, together with a residue-field sharpness witness:

1. **Étale stalk comparison** (`bijective_map_localRingHom_of_etale`, `etaleStalkRingEquiv`, `etaleStalkAlgEquiv`): an étale `R`-algebra `S` at a prime `q` with bijective residue-field map `κ(q.under R) → κ(q)` induces a canonical isomorphism of stalk henselizations.
2. **Pair-henselization stalk comparison** (`le_under_of_extended_le`, `bijective_residueField_map_of_extended_le`, `bijective_map_localRingHom_of_extended_le`, `pairStalkRingEquiv`, `pairStalkAlgEquiv`, Stacks Tag 0DEK): for any prime `q` of `algebra I` containing `extended I`, the residue-field map `κ(q.under R) → κ(q)` and the induced map on stalk henselizations are bijective.
3. **Sharpness witness** (`fact_irreducible_X_sq_add_one_rat`, `etale_adjoinRoot_X_sq_add_one_rat`, `isEmpty_stalkEquiv_adjoinRoot_X_sq_add_one_rat`): a counterexample on `ℚ → AdjoinRoot (X ^ 2 + 1 : ℚ[X])` showing that residue-field bijectivity cannot be omitted.

**Main declarations**

- `Henselization.bijective_map_localRingHom_of_etale`, `Henselization.etaleStalkRingEquiv`, `Henselization.etaleStalkAlgEquiv`, `Henselization.map_maximalIdeal_etaleStalkRingEquiv`
- `Henselization.le_under_of_extended_le`, `Henselization.bijective_residueField_map_of_extended_le`, `Henselization.bijective_map_localRingHom_of_extended_le`, `Henselization.pairStalkRingEquiv`, `Henselization.pairStalkAlgEquiv`, `Henselization.map_maximalIdeal_pairStalkRingEquiv`
- `Henselization.pairStalkRingEquiv_span_X_rat_witness`, `Henselization.fact_irreducible_X_sq_add_one_rat`, `Henselization.etale_adjoinRoot_X_sq_add_one_rat`, `Henselization.isEmpty_stalkEquiv_adjoinRoot_X_sq_add_one_rat`

**Sources**: [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*; [Milne 1980](https://doi.org/10.1515/9781400883981), *Etale Cohomology (PMS-33)*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Grothendieck & Dieudonné 1966](https://doi.org/10.1007/bf02684343), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Troisième partie*; [Greco 1969](https://doi.org/10.1090/s0002-9947-1969-0251030-1), *Henselization of a Ring with Respect to an Ideal*


### Henselization of Valued Fields via the Decomposition Field

`PaperLib.RingTheory.Henselization.Valuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Henselization/Valuation.lean) · 13 public theorems · 4 definitions · 680 lines

Constructs `(A.henselizationField, A.henselizationSubring)` for `A : ValuationSubring K` inside `SeparableClosure K` as the decomposition fixed field, proving Henselianity, immediacy in arbitrary rank, self-henselization, and witnesses over `ℚ` and `ℚ⸨X⸩`.

**Main declarations**

- **Galois action & Krull topology (`ValuationSubring`)**: `isClosed_decompositionSubgroup`, `exists_lift_decompositionSubgroup_of_finiteGalois`, `exists_valuation_sub_lt_one_of_mem_fixedField_decompositionSubgroup`, `exists_valuation_eq_of_mem_fixedField_decompositionSubgroup`.
- **Valued field henselization (`ValuationSubring`)**: `henselizationField`, `henselizationSubring`, `exists_sepClosure_henselization_spec`, `comap_henselizationSubring`, `algebraMap_mem_henselizationSubring_iff`, `isLocalHom_henselizationSubring`, `henselianLocalRing_henselizationSubring`.
- **Immediacy & self-henselization (`ValuationSubring`)**: `residueField_henselizationSubring_bijective`, `exists_valuation_algebraMap_eq_henselizationSubring`, `henselizationField_eq_bot_iff`, `henselizationField_eq_bot_of_henselian`, `henselizationField_ratFiveValuationSubring_ne_bot`, `henselizationField_laurentSeries_rat_eq_bot`.

**Sources**: [Endler 1972](https://doi.org/10.1007/978-3-642-65505-0), *Valuation Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*; [Nagata 1953](https://doi.org/10.1017/s0027763000015439), *On the Theory of Henselian Rings*


