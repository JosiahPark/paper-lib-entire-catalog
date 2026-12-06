# Novikov Series

Area `PaperLib.RingTheory.NovikovSeries` of DeepMind's PaperLib: 7 modules, 289 public theorems, 46 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Closure` | 24 | Algebraic Closure Dichotomy and Krasner Incompleteness for Novikov Series Fields |
| `DiscreteValuation` | 28 | Prime Spectrum, Discrete Valuation Rings, and Dense-Period Idempotence for Novikov Rings |
| `HahnEmbedding` | 39 | Hahn Embedding, Perfectness, and Arbitrary-Characteristic Closure for Hahn and Novikov Fields |
| `Henselian` | 32 | Newton Iteration, Unconditional Henselianity, Idempotent Lifting, and Root Extraction |
| `PowerSeriesEval` | 45 | Positive-Period Formal Power Series Evaluation, Inverse Function Theorem, and Binomial Powers |
| `Residue` | 83 | Period-Zero Residue Quotients, Principal Units, and Local Novikov Subrings |
| `ValuationRing` | 38 | Valuation Subrings, Fraction Fields, and Bézout Criteria for Novikov Rings |

### Algebraic Closure Dichotomy and Krasner Incompleteness for Novikov Series Fields

`PaperLib.RingTheory.NovikovSeries.Closure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NovikovSeries/Closure.lean) · 24 public theorems · 3 definitions · 964 lines

Building on `PaperLib.RingTheory.NovikovSeries.HahnEmbedding`, this module establishes the sharp contrast between characteristic zero and prime characteristic `p` for Novikov series fields `NovikovSeries K H N` and the minimal real-exponent Novikov field `minNovikovField K` (`Λ^min_K`):

1. **Characteristic-`0` algebraic closure equivalence**:
- `isAlgClosed_novikovSeries_iff` and `isAlgClosed_minNovikovField_iff`: over a field `K` of characteristic zero and an abelian group `H` with injective period homomorphism `N : H →+ ℝ`, `NovikovSeries K H N` is algebraically closed if and only if `K` is algebraically closed and `H` is `ℕ`-divisible (by Tschirnhausen depression, Newton-slope scaling into `nonnegSubring`, and Henselian coprime factorization modulo `posIdeal`). In particular, `minNovikovField K` is algebraically closed if and only if `K` is algebraically closed.
2. **Characteristic-`p` Artin--Schreier obstruction and infinite algebraic-closure degree**:
- `not_exists_isRoot_artinSchreier_single_neg_minNovikovField` vs. `exists_root_artinSchreier_maxNovikovField_neg`: for every negative exponent `γ < 0`, the Artin--Schreier polynomial `X ^ p - X - T ^ γ` has no root in `minNovikovField K`, whereas its image in `maxNovikovField K = K⟦ℝ⟧` admits the explicit PWO root `∑_{n ≥ 1} T ^ (γ / p ^ n)`.
- `not_isAlgClosed_minNovikovField_of_charP`, `linearIndependent_artinSchreierCokerMk_single_of_mem_Ioo`, and `not_finiteDimensional_algebraicClosure_minNovikovField_of_charP`: in characteristic `p`, `minNovikovField K` is never algebraically closed and `[AlgebraicClosure (minNovikovField K) : minNovikovField K] = ∞`.
3. **Ultrametric norm on `minNovikovField K` and Krasner topological incompleteness of `AlgebraicClosure (minNovikovField K)`**:
- `minNovikovNorm`, `minNovikovAbsoluteValue`, `instNormedFieldMinNovikovField`, `instNontriviallyNormedFieldMinNovikovField`, and `instIsUltrametricDistMinNovikovField`: the complete ultrametric absolute value `|a| = exp (-a.order)` inducing the period-filtration uniformity of `minNovikovField K`.
- `not_completeSpace_algebraicClosure_minNovikovField_of_charP`: in prime characteristic `p`, `AlgebraicClosure (minNovikovField K)` equipped with the unique extending spectral norm is not topologically complete.

**Main declarations**

- `TauCeti.NovikovSeries.isAlgClosed_novikovSeries_iff`, `TauCeti.NovikovSeries.isAlgClosed_minNovikovField_iff`
- `TauCeti.NovikovSeries.not_exists_isRoot_artinSchreier_single_neg_minNovikovField`, `TauCeti.NovikovSeries.exists_root_artinSchreier_maxNovikovField_neg`, `TauCeti.NovikovSeries.not_isAlgClosed_minNovikovField_of_charP`
- `TauCeti.NovikovSeries.linearIndependent_artinSchreierCokerMk_single_of_mem_Ioo`, `TauCeti.NovikovSeries.not_finiteDimensional_algebraicClosure_minNovikovField_of_charP`
- `TauCeti.NovikovSeries.minNovikovNorm`, `TauCeti.NovikovSeries.minNovikovAbsoluteValue`, `TauCeti.NovikovSeries.instNormedFieldMinNovikovField`, `TauCeti.NovikovSeries.instNontriviallyNormedFieldMinNovikovField`, `TauCeti.NovikovSeries.instIsUltrametricDistMinNovikovField`, `TauCeti.NovikovSeries.not_completeSpace_algebraicClosure_minNovikovField_of_charP`

**Literature-linked results**

- *theorem, close match* — Characteristic-`0` algebraic closure equivalence (`NovikovSeries K H N` is algebraically closed iff `K` is algebraically closed and `H` is `ℕ`-divisible), characteristic-`p` Artin–Schreier root obstruction `X^p - X - T^γ` (`γ < 0`) and infinite degree `[K̅_Nov : minNovikovField K] = ∞`, and topological incompleteness of `AlgebraicClosure (minNovikovField K)` in characteristic `p`. (24 declarations; Mac Lane 1939; Kaplansky 1942; Hofer & Salamon 1995; Ribenboim 1999)

**Sources**: [Ribenboim 1999](https://doi.org/10.1007/978-1-4612-0551-7), *The Theory of Classical Valuations*; [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*; [Fukaya, Oh, Ohta & Ono 2010](https://doi.org/10.1090/amsip/046.1), *Lagrangian Intersection Floer Theory*; [Hofer & Salamon 1995](https://doi.org/10.1007/978-3-0348-9217-9_20), *Floer homology and Novikov rings*; [Usher 2008](https://doi.org/10.1112/s0010437x08003564), *Spectral numbers in Floer theories*; [Mac Lane 1939](https://doi.org/10.1090/s0002-9904-1939-07110-3), *The universality of formal power series fields*; [Kaplansky 1942](https://doi.org/10.1215/s0012-7094-42-00922-0), *Maximal fields with valuations*


### Prime Spectrum, Discrete Valuation Rings, and Dense-Period Idempotence for Novikov Rings

`PaperLib.RingTheory.NovikovSeries.DiscreteValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NovikovSeries/DiscreteValuation.lean) · 28 public theorems · 3 definitions · 675 lines

This module establishes the Krull-dimensional structure and the discrete-versus-dense period dichotomy for the nonnegative Novikov valuation subring `nonnegSubring F N` (`Λ₀(F, H, N)`) and its positive-period ideal `posIdeal F N` (`Λ₊(F, H, N)`) inside `NovikovSeries F H N`:

1. **Prime spectrum and Krull dimension one**:
- Over a field `F` with injective `N : H →+ ℝ`, the unique maximal ideal of `nonnegSubring F N` equals `posIdeal F N`. When `H` is nontrivial, `posIdeal F N ≠ ⊥`, every nonzero prime ideal of `nonnegSubring F N` equals `posIdeal F N` (`Spec(Λ₀) = {⊥, posIdeal F N}`), and `ringKrullDim (nonnegSubring F N) = 1` regardless of whether `N.range` is discrete or dense.
2. **Discrete period groups, power-series presentation, and the four-way DVR equivalence**:
- When `H = ℤ • γ₀` with `0 < N γ₀`, pushing univariate formal power series forward along `X ↦ single γ₀ 1` yields `ofPowerSeriesNonnegAlgEquiv : R⟦X⟧ ≃ₐ[R] nonnegSubring R N` carrying `Ideal.span {X}` onto `posIdeal R N = Ideal.span {⟨single γ₀ 1, ...⟩}` (`posIdeal_eq_span_single`), and reindexing Laurent series yields `toLaurentSeriesAlgEquiv : NovikovSeries R H N ≃ₐ[S] R⸨X⸩`.
- Over a field `F` and abelian group `H` with injective `N : H →+ ℝ`, the following four conditions are equivalent (`isDiscreteValuationRing_nonnegSubring_tfae`): `IsDiscreteValuationRing (nonnegSubring F N)`, `IsPrincipalIdealRing (nonnegSubring F N) ∧ ¬ IsField (nonnegSubring F N)`, `IsNoetherianRing (nonnegSubring F N) ∧ Nontrivial H`, and `Nontrivial H ∧ DiscreteTopology N.range` (or `Nontrivial H ∧ IsAddCyclic N.range`).
3. **Dense-period idempotence, non-Noetherianity, and non-adic separation**:
- By the Archimedean subgroup trichotomy (`range_period_trichotomy`), `N.range ≤ ℝ` is trivial, nontrivial discrete cyclic, or dense in `ℝ`.
- Whenever `F` is a field, `N : H →+ ℝ` is injective, and `N.range` is dense in `ℝ`, the maximal ideal `posIdeal F N` is nonzero, idempotent (`posIdeal F N * posIdeal F N = posIdeal F N`), and not finitely generated, so `nonnegSubring F N` is a one-dimensional non-Noetherian valuation domain that is not `posIdeal F N`-adically Hausdorff (`¬ IsHausdorff (posIdeal F N) (nonnegSubring F N)`).
- Concrete examples illustrate both sides of the dichotomy on `(ℚ, ℤ, Int.castAddHom ℝ)` and `(ℚ, ℚ, (Rat.castHom ℝ).toAddMonoidHom)`.

**Main declarations**

- `TauCeti.NovikovSeries.maximalIdeal_nonnegSubring_eq_posIdeal_of_injective`, `TauCeti.NovikovSeries.posIdeal_ne_bot_of_injective`, `TauCeti.NovikovSeries.eq_posIdeal_of_isPrime_of_ne_bot`, `TauCeti.NovikovSeries.ringKrullDim_nonnegSubring_of_injective`
- `TauCeti.NovikovSeries.intAddEquivOfZMultiples`, `TauCeti.NovikovSeries.ofPowerSeriesNonnegAlgEquiv`, `TauCeti.NovikovSeries.map_span_X_ofPowerSeriesNonnegAlgEquiv`, `TauCeti.NovikovSeries.posIdeal_eq_span_single`, `TauCeti.NovikovSeries.toLaurentSeriesAlgEquiv`, `TauCeti.NovikovSeries.exists_unique_pos_generator_of_discrete`
- `TauCeti.NovikovSeries.isDiscreteValuationRing_nonnegSubring_tfae`, `TauCeti.NovikovSeries.isDiscreteValuationRing_nonnegSubring_iff_discrete`, `TauCeti.NovikovSeries.isDiscreteValuationRing_nonnegSubring_iff_isAddCyclic`
- `TauCeti.NovikovSeries.range_period_trichotomy`, `TauCeti.NovikovSeries.isIdempotentElem_posIdeal_of_dense`, `TauCeti.NovikovSeries.posIdeal_pow_eq_self_of_dense`, `TauCeti.NovikovSeries.not_fg_posIdeal_of_dense`, `TauCeti.NovikovSeries.not_isNoetherianRing_nonnegSubring_of_dense`, `TauCeti.NovikovSeries.not_isHausdorff_posIdeal_of_dense`
- `TauCeti.NovikovSeries.isDiscreteValuationRing_nonnegSubring_rat_int`

**Literature-linked results**

- *theorem, close match* — Prime spectrum `Spec(Λ₀) = {⊥, Λ₊}` and `ringKrullDim Λ₀ = 1` over fields, four-way DVR equivalence (`IsDiscreteValuationRing Λ₀ ↔ DiscreteTopology N(H)` for nontrivial `H`), and Archimedean dense-period dichotomy yielding idempotent non-finitely-generated maximal ideals `Λ₊² = Λ₊`. (29 declarations; Hofer & Salamon 1995; Ribenboim 1999; Engler & Prestel 2005; Bourbaki 1989)

**Sources**: [Ribenboim 1999](https://doi.org/10.1007/978-1-4612-0551-7), *The Theory of Classical Valuations*; [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Hofer & Salamon 1995](https://doi.org/10.1007/978-3-0348-9217-9_20), *Floer homology and Novikov rings*


### Hahn Embedding, Perfectness, and Arbitrary-Characteristic Closure for Hahn and Novikov Fields

`PaperLib.RingTheory.NovikovSeries.HahnEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NovikovSeries/HahnEmbedding.lean) · 39 public theorems · 11 definitions · 805 lines

Flags: 2 formalization caveats

This module constructs the canonical `Field` structure on `NovikovSeries K H N` for injective period homomorphisms `N : H →+ ℝ`, introduces the minimal and maximal real-exponent Novikov fields `minNovikovField K` (`Λ^min_K`) and `maxNovikovField K` (`Λ^max_K = K⟦ℝ⟧`), builds the order-preserving ring and algebra embeddings into Hahn series `HahnSeries H R`, proves perfectness of Hahn and Novikov series fields in arbitrary characteristic, and establishes Ostrowski--Kaplansky immediate-extension rigidity and the unconditional two-way algebraic closure criterion for `K⟦Γ⟧` (and hence `maxNovikovField K`) in all characteristics:

1. **Field structure, minimal and maximal Novikov fields, and Hahn embedding**:
- `fieldOfInjective`, `minNovikovField`, `instFieldMinNovikovField`, `maxNovikovField`, `minNovikovNonnegSubring`, and `maxNovikovNonnegSubring`.
- `isPWO_support_of_le_iff`, `toHahnSeriesRingHom`, `toHahnSeriesAlgHom`, and `minToMaxAlgHom`, preserving monomials, constants, `order`, and nonnegative valuation subrings.
2. **Perfectness in arbitrary characteristic**:
- `HahnSeries.pow_char_eq_embDomain_map`, `HahnSeries.coeff_pow_char_nsmul`, and `HahnSeries.instPerfectField` on `K⟦Γ⟧` for any perfect field `K` and `ℕ`-divisible `Γ`.
- `perfectField_of_injective`, `instPerfectFieldMinNovikovField`, and `instPerfectFieldMaxNovikovField`.
3. **Immediate-extension rigidity and arbitrary-characteristic algebraic closure of `K⟦Γ⟧`**:
- `HahnSeries.finrank_eq_one_of_immediate`, `HahnSeries.finrank_eq_one_of_isAlgClosed_of_divisibleBy`, `HahnSeries.isAlgClosed_of_isAlgClosed_of_divisibleBy`, `HahnSeries.isAlgClosed_iff_isAlgClosed_and_divisibleBy`, and `isAlgClosed_maxNovikovField_iff`.

**Main declarations**

- `TauCeti.NovikovSeries.fieldOfInjective`, `TauCeti.NovikovSeries.minNovikovField`, `TauCeti.NovikovSeries.instFieldMinNovikovField`, `TauCeti.NovikovSeries.maxNovikovField`, `TauCeti.NovikovSeries.minNovikovNonnegSubring`, `TauCeti.NovikovSeries.maxNovikovNonnegSubring`
- `TauCeti.NovikovSeries.isPWO_support_of_le_iff`, `TauCeti.NovikovSeries.toHahnSeriesRingHom`, `TauCeti.NovikovSeries.toHahnSeriesAlgHom`, `TauCeti.NovikovSeries.minToMaxAlgHom`, `TauCeti.NovikovSeries.toHahnSeriesRingHom_injective`, `TauCeti.NovikovSeries.order_toHahnSeriesRingHom`, `TauCeti.NovikovSeries.mem_nonnegSubring_toHahnSeriesRingHom_iff`
- `HahnSeries.pow_char_eq_embDomain_map`, `HahnSeries.coeff_pow_char_nsmul`, `HahnSeries.instPerfectField`, `TauCeti.NovikovSeries.perfectField_of_injective`, `TauCeti.NovikovSeries.instPerfectFieldMinNovikovField`, `TauCeti.NovikovSeries.instPerfectFieldMaxNovikovField`
- `HahnSeries.finrank_eq_one_of_immediate`, `HahnSeries.isAlgClosed_of_isAlgClosed_of_divisibleBy`, `HahnSeries.isAlgClosed_iff_isAlgClosed_and_divisibleBy`, `TauCeti.NovikovSeries.isAlgClosed_maxNovikovField_iff`

**Literature-linked results**

- *theorem, exact match* — Characterization of PWO supports below cutoffs, perfectness of Hahn and Novikov fields in arbitrary characteristic, Ostrowski–Kaplansky immediate-extension rigidity, and unconditional equivalence `IsAlgClosed K⟦Γ⟧ ↔ IsAlgClosed K ∧ DivisibleBy Γ ℕ` in all characteristics. (39 declarations; Kaplansky 1942; Mac Lane 1939; Ribenboim 1999; Engler & Prestel 2005)

**Sources**: [Ribenboim 1999](https://doi.org/10.1007/978-1-4612-0551-7), *The Theory of Classical Valuations*; [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*; [Fukaya, Oh, Ohta & Ono 2010](https://doi.org/10.1090/amsip/046.1), *Lagrangian Intersection Floer Theory*; [Hofer & Salamon 1995](https://doi.org/10.1007/978-3-0348-9217-9_20), *Floer homology and Novikov rings*; [Kaplansky 1942](https://doi.org/10.1215/s0012-7094-42-00922-0), *Maximal fields with valuations*; [Mac Lane 1939](https://doi.org/10.1090/s0002-9904-1939-07110-3), *The universality of formal power series fields*


### Newton Iteration, Unconditional Henselianity, Idempotent Lifting, and Root Extraction

`PaperLib.RingTheory.NovikovSeries.Henselian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NovikovSeries/Henselian.lean) · 32 public theorems · 4 definitions · 787 lines

Let `R` be a commutative ring, `H` an additive commutative monoid, and `N : H →+ ℝ` a period homomorphism. When the period image `N(H)` is dense in `ℝ`, the positive-period ideal `posIdeal R N` (`Λ₊(R, H, N)`) of `nonnegSubring R N` (`Λ₀(R, H, N)`) can be idempotent (`Λ₊² = Λ₊ ≠ 0`), so `nonnegSubring R N` is not `posIdeal R N`-adically separated and adic Hensel's lemma (`IsAdicComplete.henselianRing`) does not apply to `posIdeal R N`.

**Main declarations**

- `TauCeti.NovikovSeries.eq_of_isRoot_of_sub_mem_posIdeal`, `TauCeti.NovikovSeries.exists_isRoot_and_sub_mem_periodIdeal`, `TauCeti.NovikovSeries.existsUnique_isRoot_and_sub_mem_periodIdeal`
- `TauCeti.NovikovSeries.instHenselianRingNonnegSubring`, `TauCeti.NovikovSeries.existsUnique_isRoot_and_sub_mem_posIdeal`, `TauCeti.NovikovSeries.existsUnique_isRoot_and_periodZeroSlice_eq`
- `TauCeti.NovikovSeries.henselianLocalRing_nonnegSubring_iff_of_ker_eq_bot`, `TauCeti.NovikovSeries.henselianLocalRing_nonnegSubring_of_ker_eq_bot`, `TauCeti.NovikovSeries.henselianLocalRing_nonnegSubring_iff_of_injective`, `TauCeti.NovikovSeries.henselianLocalRing_nonnegSubring_of_injective`, `TauCeti.NovikovSeries.henselianLocalRing_nonnegSubring_field`, `TauCeti.NovikovSeries.henselianLocalRing_nonnegSubring_field_of_injective`
- `TauCeti.NovikovSeries.eq_ofPeriodKernel_periodZeroSlice_of_isIdempotentElem`, `TauCeti.NovikovSeries.idempotentNonnegSubringEquiv`, `TauCeti.NovikovSeries.eq_constNonnegSubring_of_isIdempotentElem`, `TauCeti.NovikovSeries.idempotentNonnegSubringConstEquiv`, `TauCeti.NovikovSeries.isIdempotentElem_iff_eq_zero_or_eq_one`
- `TauCeti.NovikovSeries.existsUnique_pow_eq_and_sub_one_mem_periodIdeal`, `TauCeti.NovikovSeries.existsUnique_principalUnit_pow_eq`, `TauCeti.NovikovSeries.principalUnitPowHom`, `TauCeti.NovikovSeries.principalUnitPowMulEquiv`, `TauCeti.NovikovSeries.exists_pow_eq_of_isAlgClosed`
- `TauCeti.NovikovSeries.existsUnique_sq_add_eq_single_rat_dense`, `TauCeti.NovikovSeries.exists_nontrivial_idempotent_zmod_six`, `TauCeti.NovikovSeries.exists_sq_eq_single_algClosure_rat_dense`

**Literature-linked results**

- *theorem, close match* — Quadratic period-filtration Newton root lifting in `(nonnegSubring R N, periodIdeal R N C)`, unconditional `HenselianRing` and `HenselianLocalRing` equivalences without adic Hausdorffness, period-zero rigidity of idempotents, and `n`-th root extraction on principal units and Novikov fields. (32 declarations; Ribenboim 1999; Engler & Prestel 2005; Greenberg 1966; Lang 2002)

**Sources**: [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*; [Ribenboim 1999](https://doi.org/10.1007/978-1-4612-0551-7), *The Theory of Classical Valuations*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Hofer & Salamon 1995](https://doi.org/10.1007/978-3-0348-9217-9_20), *Floer homology and Novikov rings*; [Greenberg 1966](https://doi.org/10.1007/bf02684802), *Rational points in henselian discrete valuation rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Positive-Period Formal Power Series Evaluation, Inverse Function Theorem, and Binomial Powers

`PaperLib.RingTheory.NovikovSeries.PowerSeriesEval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NovikovSeries/PowerSeriesEval.lean) · 45 public theorems · 6 definitions · 854 lines

Let `R` be a commutative ring, `H` an additive commutative monoid, and `N : H →+ ℝ` a period homomorphism. Because the nonnegative Novikov subring `TauCeti.NovikovSeries.nonnegSubring R N` is complete, Hausdorff, and linearly topologized by the period ideals `TauCeti.NovikovSeries.periodIdeal R N C`, and every element `a` of the positive-period ideal `TauCeti.NovikovSeries.posIdeal R N` is topologically nilpotent in `nonnegSubring R N`, formal power series `f ∈ R⟦X⟧` evaluate canonically at every `a ∈ posIdeal R N`.

**Main declarations**

- `TauCeti.NovikovSeries.evalPosIdeal`: continuous `R`-algebra evaluation `R⟦X⟧ →ₐ[R] nonnegSubring R N` at an element `a ∈ posIdeal R N`.
- `TauCeti.NovikovSeries.hasSum_evalPosIdeal`, `TauCeti.NovikovSeries.hasSum_coe_evalPosIdeal`, `TauCeti.NovikovSeries.evalPosIdeal_eq_tsum`, `TauCeti.NovikovSeries.coe_evalPosIdeal_eq_tsum`: series expansions `∑' n : ℕ, coeff n f • a ^ n` in `nonnegSubring R N` and `NovikovSeries R H N`.
- `TauCeti.NovikovSeries.evalPosIdeal_mem_periodIdeal_of_X_pow_dvd`, `TauCeti.NovikovSeries.evalPosIdeal_mem_posIdeal_of_constantCoeff_eq_zero`, `TauCeti.NovikovSeries.evalPosIdeal_sub_algebraMap_constantCoeff_mem_posIdeal`, `TauCeti.NovikovSeries.periodZeroSlice_evalPosIdeal`, `TauCeti.NovikovSeries.coeff_zero_evalPosIdeal`, `TauCeti.NovikovSeries.coeff_evalPosIdeal_of_period_eq_zero`: period-ideal filtration bounds, positive-ideal preservation, and period-zero slice and coefficient formulas.
- `TauCeti.NovikovSeries.coe_evalPosIdeal_single`, `TauCeti.NovikovSeries.mapNonnegSubring_evalPosIdeal`: specialization at a positive-period monomial `single γ 1` (`0 < N γ`) recovering `ofPowerSeries γ hγ`, and naturality under `mapNonnegSubring`.
- `TauCeti.NovikovSeries.evalPosIdeal_subst`: associativity of `evalPosIdeal` with formal power series composition `f.subst g` when `constantCoeff g = 0`.
- `TauCeti.NovikovSeries.posIdealSubstEquiv`, `TauCeti.NovikovSeries.bijOn_evalPosIdeal_posIdeal`, `TauCeti.NovikovSeries.periodIdealSubstEquiv`, `TauCeti.NovikovSeries.bijOn_evalPosIdeal_periodIdeal`: formal inverse function theorem on `posIdeal R N` and on `periodIdeal R N C` (`0 < C`) for `f ∈ R⟦X⟧` with `constantCoeff f = 0` and `IsUnit (coeff 1 f)`.
- `TauCeti.NovikovSeries.principalUnitBinomialPow`, `TauCeti.NovikovSeries.principalUnitBinomialHom`: binomial principal-unit powers `u ^ t` in `(posIdeal R N).principalUnitGroup` over a commutative binomial ring `A` with `[Algebra A R]`, bundled as a one-parameter group homomorphism `Multiplicative A →* (posIdeal R N).principalUnitGroup`.
- `TauCeti.NovikovSeries.coe_principalUnitBinomialPow_rat`, `TauCeti.NovikovSeries.principalUnitBinomialPow_mul_rat`, `TauCeti.NovikovSeries.principalUnitBinomialPow_principalUnitBinomialPow_rat`, `TauCeti.NovikovSeries.instModuleRatAdditivePrincipalUnitGroup`: over a `ℚ`-algebra `R`, identification `u ^ q = exp (q • log u)` and the canonical `ℚ`-module structure on `Additive (posIdeal R N).principalUnitGroup` satisfying `(u * v) ^ q = u ^ q * v ^ q` and `(u ^ p) ^ q = u ^ (p * q)`.
- `TauCeti.NovikovSeries.exists_posIdealSubstEquiv_single_witness`, `TauCeti.NovikovSeries.exists_principalUnitBinomialPow_half_witness`: concrete non-vacuity witnesses on `NovikovSeries ℚ ℤ (Int.castAddHom ℝ)`.

**Literature-linked results**

- *theorem, close match* — Unconditional convergence and associativity of `evalPosIdeal` with `PowerSeries.subst`, formal inverse function theorem on `posIdeal R N` and `periodIdeal R N C`, and binomial/exponential-logarithm `ℚ`-module laws on `1 + Λ₊`. (45 declarations; Bourbaki 1989; Lang 2002; Hofer & Salamon 1995)

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Ribenboim 1999](https://doi.org/10.1007/978-1-4612-0551-7), *The Theory of Classical Valuations*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Hofer & Salamon 1995](https://doi.org/10.1007/978-3-0348-9217-9_20), *Floer homology and Novikov rings*


### Period-Zero Residue Quotients, Principal Units, and Local Novikov Subrings

`PaperLib.RingTheory.NovikovSeries.Residue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NovikovSeries/Residue.lean) · 83 public theorems · 15 definitions · 1,004 lines

This module develops the residue quotient, unit reflection, principal-unit group splitting, and local-ring theory of the nonnegative Novikov subring `nonnegSubring R N` (`Λ₀(R, H, N)`) modulo its two-sided positive-period ideal `posIdeal R N` (`Λ₊(R, H, N)`):

1. **Period-zero slice, kernel section, and residue quotient isomorphisms**:
- `periodZeroSlice` (`π₀ : nonnegSubring R N →+* AddMonoidAlgebra R (AddMonoidHom.mker N)`) and its injective section `ofPeriodKernel` (`σ₀`), satisfying `π₀ ∘ σ₀ = id` and `ker π₀ = posIdeal R N`, inducing `quotientPosIdealRingEquiv` and `quotientPosIdealAlgEquiv`.
- Under `∀ h : H, N h = 0 → h = 0` (and for `Function.Injective N` over `[AddGroup H]`), the constant-term projection `constantTermHom` (`ct₀ : nonnegSubring R N →+* R`) with section `constNonnegSubring` (`ι₀`), inducing `quotientPosIdealConstRingEquiv` and `quotientPosIdealConstAlgEquiv`.
2. **Jacobson containment, unit reflection, principal-unit splitting, and local Novikov subrings**:
- Two-sided Jacobson containment `posIdeal R N ≤ Ring.jacobson (nonnegSubring R N)` and unit reflection `IsLocalHom periodZeroSlice`, `isUnit_periodZeroSlice_iff`, and `isUnit_nonnegSubring_iff_coeff_zero`.
- Direct-product unit splittings `nonnegUnitsMulEquiv` and `nonnegUnitsConstMulEquiv`.
- Exact two-way local-ring criteria `isLocalRing_nonnegSubring_iff`, `isLocalRing_nonnegSubring_iff_of_ker_eq_bot`, `isLocalRing_nonnegSubring_iff_of_injective`, maximal-ideal characterization `maximalIdeal_nonnegSubring_eq_comap`, residue-field isomorphism `residueFieldNonnegSubringEquiv`, field criterion `maximalIdeal_nonnegSubring_eq_posIdeal_iff_isField`, and concrete nontrivial separation witnesses on `ℚ[ℤ/2ℤ]` and `ℤ_(2)⟦e^ℤ⟧`.

**Main declarations**

- `TauCeti.NovikovSeries.periodZeroSlice`, `TauCeti.NovikovSeries.ofPeriodKernel`, `TauCeti.NovikovSeries.quotientPosIdealRingEquiv`, `TauCeti.NovikovSeries.quotientPosIdealAlgEquiv`
- `TauCeti.NovikovSeries.constNonnegSubring`, `TauCeti.NovikovSeries.constantTermHom`, `TauCeti.NovikovSeries.quotientPosIdealConstRingEquiv`, `TauCeti.NovikovSeries.quotientPosIdealConstAlgEquiv`
- `TauCeti.NovikovSeries.posIdeal_le_jacobson`, `TauCeti.NovikovSeries.isLocalHom_periodZeroSlice`, `TauCeti.NovikovSeries.isUnit_periodZeroSlice_iff`, `TauCeti.NovikovSeries.isUnit_nonnegSubring_iff_coeff_zero`
- `TauCeti.NovikovSeries.nonnegUnitsMulEquiv`, `TauCeti.NovikovSeries.nonnegUnitsConstMulEquiv`
- `TauCeti.NovikovSeries.isLocalRing_nonnegSubring_iff`, `TauCeti.NovikovSeries.isLocalRing_nonnegSubring_iff_of_ker_eq_bot`, `TauCeti.NovikovSeries.maximalIdeal_nonnegSubring_eq_comap`, `TauCeti.NovikovSeries.residueFieldNonnegSubringEquiv`, `TauCeti.NovikovSeries.maximalIdeal_nonnegSubring_eq_posIdeal_iff_isField`
- `TauCeti.NovikovSeries.nontrivial_and_not_isLocalRing_rat_zmod_two`, `TauCeti.NovikovSeries.isLocalRing_and_posIdeal_lt_maximalIdeal_localization_two`

**Literature-linked results**

- *theorem, close match* — Residue isomorphism `Λ₀ / Λ₊ ≃ R[ker N]`, Jacobson containment `Λ₊ ≤ J(Λ₀)` and unit reflection, direct-product splitting `Λ₀ˣ ≃ (R[ker N])ˣ × (1 + Λ₊)`, and two-way criteria for `IsLocalRing Λ₀`. (83 declarations; Hofer & Salamon 1995; Ribenboim 1999; Jacobson 1956; Bourbaki 1989)

**Sources**: [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Ribenboim 1999](https://doi.org/10.1007/978-1-4612-0551-7), *The Theory of Classical Valuations*; [Hofer & Salamon 1995](https://doi.org/10.1007/978-3-0348-9217-9_20), *Floer homology and Novikov rings*


### Valuation Subrings, Fraction Fields, and Bézout Criteria for Novikov Rings

`PaperLib.RingTheory.NovikovSeries.ValuationRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NovikovSeries/ValuationRing.lean) · 38 public theorems · 4 definitions · 798 lines

This module develops the valuation-subring identification, fraction-field presentation, divisibility, two-way valuation-ring criteria, and zero-period Bézout separation of the nonnegative Novikov subring `nonnegSubring R N` (`Λ₀(R, H, N)`) and its positive-period ideal `posIdeal R N` (`Λ₊(R, H, N)`) inside `NovikovSeries R H N`:

1. **Valuation-subring identification and fraction-field presentation**:
- Whenever `R` is nontrivial and `AddMonoidAlgebra R H` has no zero divisors, `(periodValuation N).integer = nonnegSubring R N` and `posIdeal R N` is the open unit ball `{a | periodValuation N a < 1}`.
- Over any ring `R` and additive group `H`, every series `a` is cleared into `nonnegSubring R N` on the left by a monomial `single g 1` of nonnegative period `0 ≤ N g`.
- Over a field `F` and abelian group `H` with injective `N : H →+ ℝ`, `NovikovSeries F H N` is a localization of `nonnegSubring F N` at its nonzerodivisors (`IsFractionRing`), giving `fractionRingNonnegSubringAlgEquiv` and `fractionRingNonnegSubringEquiv : FractionRing (nonnegSubring F N) ≃+* NovikovSeries F H N`.
2. **Valuation-domain criteria and separation from Bézout domains**:
- Over a field `F` with injective `N : H →+ ℝ`, `nonnegSubring F N` is a valuation domain (hence local, Bézout, and integrally closed), with `a ∣ b ↔ a.order ≤ b.order` and `Associated a b ↔ a.order = b.order` for nonzero `a, b`.
- Exact two-way criteria: for any field `F`, abelian group `H`, and `N : H →+ ℝ`, `IsDomain (nonnegSubring F N) ∧ PreValuationRing (nonnegSubring F N) ↔ Function.Injective N` (and `ValuationRing (nonnegSubring F N) ↔ Function.Injective N` when `F[H]` has no zero divisors); for any integral domain `R` with injective `N ≠ 0`, `ValuationRing (nonnegSubring R N) ↔ IsField R`.
- At `N = 0` on `H = ℤ` over a field `F`, `nonnegSubring F (0 : ℤ →+ ℝ) ≃+* F[T;T⁻¹]` is an integral domain and principal ideal ring (hence Bézout), yet neither local nor a valuation ring, witnessed over `ℚ` by coprime incomparable nonunits `1 - e^1` and `1 + e^1`.

**Main declarations**

- `TauCeti.NovikovSeries.periodValuation_integer_eq_nonnegSubring`, `TauCeti.NovikovSeries.mem_nonnegSubring_iff_periodValuation_le_one`, `TauCeti.NovikovSeries.mem_posIdeal_iff_periodValuation_lt_one`
- `TauCeti.NovikovSeries.exists_nonneg_period_single_mul_mem_nonnegSubring`, `TauCeti.NovikovSeries.isFractionRing_nonnegSubring_of_injective`, `TauCeti.NovikovSeries.fractionRingNonnegSubringAlgEquiv`, `TauCeti.NovikovSeries.fractionRingNonnegSubringEquiv`
- `TauCeti.NovikovSeries.dvd_iff_order_le_of_injective`, `TauCeti.NovikovSeries.associated_iff_order_eq_of_injective`, `TauCeti.NovikovSeries.preValuationRing_nonnegSubring_of_injective`, `TauCeti.NovikovSeries.valuationRing_nonnegSubring_of_injective`, `TauCeti.NovikovSeries.isBezout_nonnegSubring_of_injective`, `TauCeti.NovikovSeries.isIntegrallyClosed_nonnegSubring_of_injective`, `TauCeti.NovikovSeries.isDomain_and_preValuationRing_nonnegSubring_iff`, `TauCeti.NovikovSeries.isDomain_and_valuationRing_nonnegSubring_iff`, `TauCeti.NovikovSeries.valuationRing_nonnegSubring_iff`, `TauCeti.NovikovSeries.valuationRing_nonnegSubring_iff_isField`
- `TauCeti.NovikovSeries.nonnegSubringZeroIntEquivLaurentPolynomial`, `TauCeti.NovikovSeries.isPrincipalIdealRing_nonnegSubring_zero_int`, `TauCeti.NovikovSeries.not_isLocalRing_nonnegSubring_zero_int`, `TauCeti.NovikovSeries.exists_coprime_nonunits_not_dvd_nonnegSubring_rat_zero_int`

**Literature-linked results**

- *theorem, close match* — Identification `(periodValuation N).integer = nonnegSubring R N`, presentation `FractionRing Λ₀ ≃ NovikovSeries F H N` for injective `N` over fields, two-way `ValuationRing Λ₀` criteria, and separation of Bézout/PIR rings from valuation rings at `N = 0` (`F[T, T⁻¹]`). (38 declarations; Hofer & Salamon 1995; Ribenboim 1999; Engler & Prestel 2005; Bourbaki 1989)

**Sources**: [Ribenboim 1999](https://doi.org/10.1007/978-1-4612-0551-7), *The Theory of Classical Valuations*; [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Hofer & Salamon 1995](https://doi.org/10.1007/978-3-0348-9217-9_20), *Floer homology and Novikov rings*


