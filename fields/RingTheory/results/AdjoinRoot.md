# Adjoin Root

Area `PaperLib.RingTheory.AdjoinRoot` of DeepMind's PaperLib: 7 modules, 300 public theorems, 45 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CoprimeSplitting` | 36 | Bézout Idempotents and Monic Idempotent Classification for `AdjoinRoot` |
| `DualBasis` | 32 | Frobenius Pairing, Euler Vanishing Formulas, and Étale Trace Equivalence for `AdjoinRoot` |
| `EulerTrace` | 65 | Horner Frobenius Duality, Bivariate Casimir Tensors, and Euler's Trace Formula |
| `Kaehler` | 55 | Derivations, Relative Kähler Differentials, Conormal Sequence, and Fitting Ideals of `AdjoinRoot` |
| `Localization` | 67 | Quotients, Localizations, and Chinese Remainder Decompositions of `AdjoinRoot` |
| `Uchida` | 26 | Polynomial Fiber Ideals, Squared Fiber Criteria, and Uchida's Maximal Ideals in `ℤ[X]` |
| `WeakSeparability` | 19 | Casimir Invariants, Discriminants, and Weak Separability for `AdjoinRoot` |

### Bézout Idempotents and Monic Idempotent Classification for `AdjoinRoot`

`PaperLib.RingTheory.AdjoinRoot.CoprimeSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/AdjoinRoot/CoprimeSplitting.lean) · 36 public theorems · 5 definitions · 773 lines

Building on the Chinese Remainder splittings in `PaperLib.RingTheory.AdjoinRoot.Localization`, this module constructs the canonical binary Bézout idempotent and factor-quotient equivalences of `AdjoinRoot (f * g)` over arbitrary commutative rings, and classifies idempotents of `AdjoinRoot p` for monic polynomials `p : R[X]` via module freeness, constant stalk rank, and connected-base bijections:

1. **Bézout idempotents & factor-quotient equivalences**: `coprimeIdempotent` via `mulCoprimeAlgEquiv`, Bézout representative formulas, ideal preimages, and canonical factor quotient equivalences `quotientSpanOneSubCoprimeIdempotentAlgEquiv` and `quotientSpanCoprimeIdempotentAlgEquiv`.
2. **Idempotents of monic quotients**: `idempotentOfMonicFactorization`, uniqueness of monic coprime factorizations, and the 3-way equivalence `tfae_exists_monic_coprime_factorization` between monic coprime factorizations, free factor quotients, and constant stalk rank.
3. **Connected-base bijection & separation witnesses**: global stalk-rank constancy over connected `PrimeSpectrum R` (`Module.exists_rankAtStalk_eq_of_connectedSpace`), `monicCoprimeFactorizationEquivIdempotent`, and witnesses over `ℚ × ℚ`, `Localization.Away (2 : ℤ)`, and `ℤ`.

**Main declarations**

- `AdjoinRoot.coprimeIdempotent`, `AdjoinRoot.quotientSpanOneSubCoprimeIdempotentAlgEquiv`, `AdjoinRoot.quotientSpanCoprimeIdempotentAlgEquiv`: binary Bézout idempotent and factor quotient equivalences built on `AdjoinRoot.mulCoprimeAlgEquiv`.
- `AdjoinRoot.idempotentOfMonicFactorization`, `AdjoinRoot.idempotentOfMonicFactorization_eq_iff`, `AdjoinRoot.adjoin_quotient_root_eq_top`, `AdjoinRoot.tfae_exists_monic_coprime_factorization`, `AdjoinRoot.exists_monic_coprime_factorization_iff_free`, `AdjoinRoot.free_quotient_iff_rankAtStalk_const`, `AdjoinRoot.exists_monic_coprime_factorization_iff_rankAtStalk_const`: uniqueness and 3-way classification of idempotents of monic quotients.
- `Module.exists_rankAtStalk_eq_of_connectedSpace`, `AdjoinRoot.monicCoprimeFactorizationEquivIdempotent`, `AdjoinRoot.val_monicCoprimeFactorizationEquivIdempotent_swap`: connected-spectrum stalk-rank constancy and canonical bijection between ordered monic coprime factorizations and idempotents.
- `AdjoinRoot.rankAtStalk_quotient_ratProd_X_sq_fst`, `AdjoinRoot.rankAtStalk_quotient_ratProd_X_sq_snd`, `AdjoinRoot.not_free_quotient_ratProd_X_sq`, `AdjoinRoot.not_exists_monic_coprime_factorization_ratProd_X_sq`, `AdjoinRoot.exists_nontrivial_idempotent_away_two_X_sq_sub_one`, `AdjoinRoot.eq_zero_or_eq_one_of_isIdempotentElem_int_X_sq_sub_one`: disconnected-base and arithmetic separation witnesses.

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*


### Frobenius Pairing, Euler Vanishing Formulas, and Étale Trace Equivalence for `AdjoinRoot`

`PaperLib.RingTheory.AdjoinRoot.DualBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/AdjoinRoot/DualBasis.lean) · 32 public theorems · 1 definitions · 390 lines

For an arbitrary commutative ring `R` and an arbitrary monic polynomial `f : R[X]` of degree `d`, this module complements `PaperLib.RingTheory.AdjoinRoot.EulerTrace` and `TauCeti.Algebra.Algebra.Frobenius.AdjoinRoot` with monic monomial-quotient shift identities, the bundled symmetric Frobenius pairing `AdjoinRoot.frobeniusPairing`, Euler's vanishing and top-power trace formulas for inverse-derivative multipliers, the bundled factorization of `Algebra.traceForm R (AdjoinRoot f)` through `AdjoinRoot.frobeniusDualEquiv`, the non-zero-divisor criterion for left-separability of the trace form, the five-way étale / unimodular trace equivalence `AdjoinRoot.monic_traceForm_bijective_tfae`, and domain-authentic `[Nontrivial]` quadratic witnesses over `ℤ` separating all three trace regimes.

**Main declarations**

- `Polynomial.coeff_divByMonic_X_pow`, `Polynomial.divByMonic_X_pow_eq_X_mul_add_C`: coefficient shift and backward Horner step recurrence for monic division by `X ^ k`.
- `AdjoinRoot.hornerClass_eq_mk_divByMonic_X_pow`, `AdjoinRoot.lastCoeff_of_natDegree_eq_zero`, `AdjoinRoot.lastCoeff_root_pow_natDegree`, `AdjoinRoot.eq_sum_lastCoeff_smul_root_pow`: monic monomial-quotient bridge for `AdjoinRoot.hornerClass`, degree-zero and degree-`d` evaluations of `AdjoinRoot.lastCoeff`, and power-basis dual reconstruction.
- `AdjoinRoot.frobeniusPairing`, `AdjoinRoot.frobeniusPairing_symm`, `AdjoinRoot.frobeniusPairing_isSymm`, `AdjoinRoot.frobeniusPairing_mul_left`, `AdjoinRoot.frobeniusDualEquiv_toLinearMap`, `AdjoinRoot.frobeniusDualEquiv_mul_apply`, `AdjoinRoot.forall_lastCoeff_mul_eq_zero_iff`: bundled symmetric Frobenius bilinear pairing, module equivariance of `AdjoinRoot.frobeniusDualEquiv`, and separating criterion for `AdjoinRoot.lastCoeff`.
- `AdjoinRoot.trace_root_pow_mul_of_mul_derivative_eq_one_of_lt`, `AdjoinRoot.trace_root_pow_pred_mul_of_mul_derivative_eq_one`, `AdjoinRoot.trace_root_pow_div_derivative_of_separable_of_lt`, `AdjoinRoot.trace_root_pow_pred_div_derivative_of_separable`: Euler's vanishing and top-power trace formulas for inverse-derivative multipliers and separable monic polynomials.
- `AdjoinRoot.toLin_traceForm_eq_comp`, `AdjoinRoot.traceForm_separatingLeft_iff_mem_nonZeroDivisors`, `AdjoinRoot.monic_traceForm_bijective_tfae`, `AdjoinRoot.bijective_toLin_traceForm_iff_separable`, `AdjoinRoot.bijective_toLin_traceForm_iff_etale`: trace-form factorization through `AdjoinRoot.frobeniusDualEquiv`, non-zero-divisor faithfulness criterion, and five-way étale equivalence.
- `AdjoinRoot.int_quadratic_three_regime_witness`: domain-authentic `[Nontrivial]` witnesses over `ℤ` for `X ^ 2 - X`, `X ^ 2 + 1`, and `X ^ 2` separating unimodular, faithful non-unimodular, and degenerate trace pairings while `AdjoinRoot.frobeniusDualEquiv` stays bijective across all three.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*; [Kunz 1986](https://doi.org/10.1007/978-3-663-14074-0), *Kähler Differentials*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Horner Frobenius Duality, Bivariate Casimir Tensors, and Euler's Trace Formula

`PaperLib.RingTheory.AdjoinRoot.EulerTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/AdjoinRoot/EulerTrace.lean) · 65 public theorems · 8 definitions · 992 lines

For a polynomial `f` over a commutative ring `R` and its monogenic quotient algebra `AdjoinRoot f = R[X] / (f)`, we develop iterated Horner shifts, their identification with monic monomial quotients `f /ₘ X ^ (j + 1)`, the Horner root quotient in `(AdjoinRoot f)[X]`, the bivariate difference quotient in `R[X][X]`, the symmetric monogenic Casimir tensor in `AdjoinRoot f ⊗[R] AdjoinRoot f`, non-monic separability idempotents, Horner Frobenius biorthogonality against `AdjoinRoot.lastCoeff`, the characteristic-free Euler trace formula, Newton's power-sum trace identities, and concrete separation witnesses over `ℤ` and `ZMod 2`.

**Main declarations**

- `Polynomial.hornerShift`, `Polynomial.divByMonic_X_pow_eq_iterate_divX`, `Polynomial.divByMonic_X_pow_succ_eq_hornerShift`, `AdjoinRoot.hornerClass`, `AdjoinRoot.hornerQuotient`, `Polynomial.bivarDiffQuot`: iterated Horner shifts and their bridge to `f /ₘ X ^ k`, residue classes in `AdjoinRoot f`, `f.map (of f) /ₘ (X - C (root f))`, and `(f.map C - C f) /ₘ (X - C X)`.
- `AdjoinRoot.bivarToTensorAlgHom`, `AdjoinRoot.casimirElem`: evaluation homomorphism `R[X][X] →ₐ[R] AdjoinRoot f ⊗[R] AdjoinRoot f` and the symmetric Casimir invariant, together with `AdjoinRoot.isSeparableAlgebra_iff_separable` and explicit separability idempotents.
- `AdjoinRoot.lastCoeff_root_pow_mul_hornerClass`, `AdjoinRoot.hornerBasis`, `AdjoinRoot.frobeniusDualEquiv`: Horner biorthogonality, the dual `R`-basis, and Frobenius self-duality of `AdjoinRoot g` for monic `g`.
- `AdjoinRoot.trace_eq_lastCoeff_derivative_mul`, `AdjoinRoot.trace_hornerClass`, `AdjoinRoot.newton_trace_root_pow`, `AdjoinRoot.trace_root_pow_recurrence`: characteristic-free Euler trace formula, Horner traces, and Newton's power-sum recurrences.
- `AdjoinRoot.monic_int_X_sq_add_one`, `AdjoinRoot.mem_nonZeroDivisors_mk_derivative_int_X_sq_add_one`, `AdjoinRoot.int_X_sq_add_one_separation`, `AdjoinRoot.zmod2_X_sq_sub_one_separation`: concrete `[Nontrivial]` witnesses contrasting Frobenius duality, trace nondegeneracy, and étaleness.

**Sources**: [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*; [Kunz 1986](https://doi.org/10.1007/978-3-663-14074-0), *Kähler Differentials*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Derivations, Relative Kähler Differentials, Conormal Sequence, and Fitting Ideals of `AdjoinRoot`

`PaperLib.RingTheory.AdjoinRoot.Kaehler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/AdjoinRoot/Kaehler.lean) · 55 public theorems · 15 definitions · 879 lines

This module develops universal derivations, relative Kähler differentials, double-quotient Jacobian presentations, Fitting ideals, and the conormal sequence for `AdjoinRoot f = R[X] / (f)` over an arbitrary commutative ring `R`, without monicity or domain assumptions on `f : R[X]`:

1. **Universal derivation torsion equivalence**: every `D : Derivation R (AdjoinRoot f) M` obeys `D (mk f p) = mk f p.derivative • D (root f)` (`AdjoinRoot.derivation_mk`) and annihilates `mk f f.derivative` at `root f` (`AdjoinRoot.mk_derivative_smul_derivation_root`), yielding the `AdjoinRoot f`-linear equivalence `AdjoinRoot.derivationEquivTorsion` with inverse `AdjoinRoot.derivationOfTorsion`.
2. **Relative Kähler differentials, annihilator, and Fitting ideals**: `AdjoinRoot.kaehlerDifferentialEquiv` identifies `Ω[AdjoinRoot f⁄R]` `AdjoinRoot f`-linearly with `AdjoinRoot f ⧸ Ideal.span {mk f f.derivative}`. Composing with `AdjoinRoot.quotientSpanMkDerivativeAlgEquiv` gives `AdjoinRoot.kaehlerDifferentialQuotientSpanPairEquiv` intertwining `mk f q • ·` with `q • ·`, while `Polynomial.kaehlerDifferentialQuotientEquivQuotientSpanPair` packages the canonical `R[X]`-linear isomorphism `Ω[(R[X] ⧸ Ideal.span {f})⁄R] ≃ₗ[R[X]] R[X] ⧸ Ideal.span {f, f'}`. This yields finite presentation, annihilator, `0`-th and higher Fitting ideals, Jacobian preimage, and the unramifiedness equivalence `AdjoinRoot.formallyUnramified_kaehler_tfae`.
3. **Conormal freeness and left-exactness criterion for regular relators**: `Polynomial.quotientTensorKaehlerEquiv` and `AdjoinRoot.quotientTensorKaehlerEquiv` identify `(R[X] ⧸ Ideal.span {f}) ⊗[R[X]] Ω[R[X]⁄R]` `(R[X] ⧸ Ideal.span {f})`-linearly with `R[X] ⧸ Ideal.span {f}` and `R`-linearly (intertwining `AdjoinRoot f`-multiplication) with `AdjoinRoot f`. For `f ∈ nonZeroDivisors R[X]`, `(Ideal.span {f}).Cotangent` is free of rank `1` on `f` (`Polynomial.cotangentSpanSingletonEquivQuotient`, `Polynomial.cotangentSpanSingletonBasis`, `AdjoinRoot.cotangentSpanSingletonEquiv`), transporting `kerCotangentToTensor` `(R[X] ⧸ Ideal.span {f})`-linearly to right multiplication by the class of `f.derivative` (`Polynomial.quotientTensorKaehlerEquiv_comp_kerCotangentToTensor_comp_symm`) and characterizing injectivity via `mk f f.derivative ∈ nonZeroDivisors (AdjoinRoot f)`. Witnesses over `ZMod 2` (`X ^ 2`, dimension `2`) and `ℤ` (`X ^ 2 + 1`) separate both regimes.

**Main declarations**

- `AdjoinRoot.derivation_mk`, `AdjoinRoot.mk_derivative_smul_derivation_root`, `AdjoinRoot.derivationOfTorsion`, `AdjoinRoot.derivationEquivTorsion`
- `AdjoinRoot.kaehlerDifferentialEquiv`, `AdjoinRoot.quotientSpanMkDerivativeAlgEquiv`, `AdjoinRoot.kaehlerDifferentialQuotientSpanPairEquiv`, `AdjoinRoot.kaehlerDifferentialQuotientSpanPairEquiv_mk_smul`, `AdjoinRoot.kaehlerDifferentialQuotientSpanPairEquiv_symm_smul`, `Polynomial.kaehlerDifferentialQuotientEquivQuotientSpanPair`
- `AdjoinRoot.annihilator_kaehlerDifferential`, `AdjoinRoot.finitePresentation_kaehlerDifferential`, `AdjoinRoot.fittingIdeal_zero_kaehlerDifferential`, `AdjoinRoot.comap_mk_fittingIdeal_zero_kaehlerDifferential`, `AdjoinRoot.fittingIdeal_kaehlerDifferential_of_pos`, `AdjoinRoot.formallyUnramified_kaehler_tfae`
- `Polynomial.quotientTensorKaehlerEquiv`, `AdjoinRoot.quotientTensorKaehlerEquiv`, `AdjoinRoot.quotientTensorKaehlerEquiv_mk_smul`, `AdjoinRoot.quotientTensorKaehlerEquiv_symm_mul`, `Polynomial.cotangentSpanSingletonEquivQuotient`, `Polynomial.cotangentSpanSingletonBasis`, `AdjoinRoot.cotangentSpanSingletonEquiv`, `AdjoinRoot.cotangentSpanSingletonEquiv_mk_smul`, `AdjoinRoot.cotangentSpanSingletonEquiv_symm_mul`, `Polynomial.quotientTensorKaehlerEquiv_comp_kerCotangentToTensor_comp_symm`, `AdjoinRoot.quotientTensorKaehlerEquiv_kerCotangentToTensor_symm`, `AdjoinRoot.kerCotangentToTensor_injective_iff`, `AdjoinRoot.kerCotangentToTensor_injective_iff_of_monic`
- `AdjoinRoot.nontrivial_cotangent_span_X_sq_zmod_two`, `AdjoinRoot.finrank_cotangent_span_X_sq_zmod_two`, `AdjoinRoot.kerCotangentToTensor_X_sq_zmod_two_eq_zero`, `AdjoinRoot.not_injective_kerCotangentToTensor_X_sq_zmod_two`, `AdjoinRoot.nontrivial_kaehlerDifferential_X_sq_add_one_int`, `AdjoinRoot.injective_kerCotangentToTensor_X_sq_add_one_int`

**Sources**: [Kunz 1986](https://doi.org/10.1007/978-3-663-14074-0), *Kähler Differentials*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Mond & Pellikaan 1989](https://doi.org/10.1007/bfb0090254), *Fitting ideals and multiple points of analytic mappings*


### Quotients, Localizations, and Chinese Remainder Decompositions of `AdjoinRoot`

`PaperLib.RingTheory.AdjoinRoot.Localization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/AdjoinRoot/Localization.lean) · 67 public theorems · 14 definitions · 952 lines

Canonical algebra equivalences for extended-ideal quotients, submonoid and principal localizations, and coprime Chinese Remainder and Lagrange decompositions of `AdjoinRoot f = R[X] / (f)` over an arbitrary commutative ring `R`:

1. **Extended-ideal quotients**: `AdjoinRoot.quotMapAlgEquiv` (over `R`) and `AdjoinRoot.quotMapQuotientAlgEquiv` (over `R ⧸ I`), upgrading `AdjoinRoot.quotEquivQuotMap` to `AdjoinRoot`-typed codomains and residue-ring scalars.
2. **Submonoid and principal localizations**: `AdjoinRoot.localizationAlgEquivR` (without requiring `[Algebra S C]`), `AdjoinRoot.localizationAlgEquiv` (over `S`), `AdjoinRoot.isLocalization_map`, and `IsLocalization.Away` specializations `AdjoinRoot.localizationAwayAlgEquivR` and `AdjoinRoot.localizationAwayAlgEquiv`.
3. **Chinese Remainder, orthogonal idempotents, and Lagrange split decompositions**: `AdjoinRoot.mulCoprimeAlgEquiv`, `AdjoinRoot.finsetProdCoprimeAlgEquiv`, `AdjoinRoot.piCoprimeAlgEquiv`, orthogonal idempotents `AdjoinRoot.coprimeFactorIdempotent`, `AdjoinRoot.quotXSubCAlgEquiv`, and `AdjoinRoot.prodXSubCAlgEquiv`.
4. **Domain-authentic witnesses over `ℤ`**: positive splitting and nontrivial idempotent for `X * (X - 1)`, contrasted with non-coprimality, absence of nontrivial idempotents, and non-isomorphism to `ℤ × ℤ` for `X * (X - 2)`.

**Main declarations**

- `AdjoinRoot.algHomOfDvd_mk`, `AdjoinRoot.algEquivOfEq_mk`: evaluation lemmas on `AdjoinRoot.mk` for `AdjoinRoot.algHomOfDvd` and `AdjoinRoot.algEquivOfEq`.
- `AdjoinRoot.quotMapAlgEquiv`, `AdjoinRoot.quotMapQuotientAlgEquiv`: extended-ideal quotient equivalences over `R` and `R ⧸ I`.
- `AdjoinRoot.localizationAlgEquivR`, `AdjoinRoot.localizationAlgEquiv`, `AdjoinRoot.isLocalization_map`, `AdjoinRoot.localizationAwayAlgEquivR`, `AdjoinRoot.localizationAwayAlgEquiv`: submonoid and principal localizations of `AdjoinRoot`.
- `AdjoinRoot.span_finsetProd_eq_iInf_of_pairwise_isCoprime`, `AdjoinRoot.span_prod_eq_iInf_of_pairwise_isCoprime`: principal product-ideal infimum identities for pairwise coprime polynomial families.
- `AdjoinRoot.mulCoprimeAlgEquiv`, `AdjoinRoot.finsetProdCoprimeAlgEquiv`, `AdjoinRoot.piCoprimeAlgEquiv`, `AdjoinRoot.coprimeFactorIdempotent`, `AdjoinRoot.quotXSubCAlgEquiv`, `AdjoinRoot.prodXSubCAlgEquiv`: coprime CRT, orthogonal idempotents, and Lagrange evaluation decompositions.
- `AdjoinRoot.adjoinRootXXSubOneIntEquiv`, `AdjoinRoot.exists_nontrivial_idempotent_X_mul_X_sub_one_int`, `AdjoinRoot.not_isCoprime_X_X_sub_two_int`, `AdjoinRoot.eq_zero_or_eq_one_of_isIdempotentElem_X_mul_X_sub_two_int`, `AdjoinRoot.isEmpty_ringEquiv_X_mul_X_sub_two_int_prod`: positive and sharpness witnesses over `ℤ`.

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Polynomial Fiber Ideals, Squared Fiber Criteria, and Uchida's Maximal Ideals in `ℤ[X]`

`PaperLib.RingTheory.AdjoinRoot.Uchida` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/AdjoinRoot/Uchida.lean) · 26 public theorems · 2 definitions · 515 lines

This module develops the base-$g$ Euclidean theory of polynomial fiber ideals `Ideal.polyFiberIdeal I g = I R[X] + (g)` over arbitrary commutative rings and applies it to Uchida's classification of maximal ideals of `ℤ[X]` containing a monic polynomial (Uchida's Lemma 2.A) and squared prime--monic ideals in `ℤ[X]`:

1. **Base-$g$ Euclidean criterion for polynomial fiber ideals and their squares**: over any commutative ring `R`, ideal `I : Ideal R`, and monic polynomial `g : R[X]`, membership in `Ideal.polyFiberIdeal I g` and `(Ideal.polyFiberIdeal I g) ^ 2` is governed by the base-$g$ Euclidean remainder `f %ₘ g` and quotient remainder `(f /ₘ g) %ₘ g`, alongside the divisibility criterion in `(R ⧸ I)[X]` and the intersection decomposition `(polyFiberIdeal I g) ^ 2 = polyFiberIdeal (I ^ 2) g ⊓ polyFiberIdeal I (g ^ 2)`.
2. **Maximal ideals of `ℤ[X]` containing a monic polynomial & squared prime--monic ideals**: `Ideal.isMaximal_span_intCast_monic` and `Ideal.isMaximal_int_poly_iff_of_monic_mem` classify maximal ideals `M` of `ℤ[X]` containing a monic polynomial as `Ideal.span {(p : ℤ[X]), g}` with `p` prime, `g` monic, and `g mod p` irreducible in `(ZMod p)[X]`; `Ideal.span_int_prime_monic_sq_eq_inf` and the accompanying membership criteria describe `(Ideal.span {(p : ℤ[X]), g}) ^ 2` concretely, illustrated by witnesses over `ℤ[X]`.

**Main declarations**

- `Ideal.polyFiberIdeal`, `Ideal.polyFiberIdeal_def`, `Ideal.polyFiberIdeal_bot`, `Ideal.polyFiberIdeal_top`, `Ideal.polyFiberIdeal_zero`, `Ideal.polyFiberIdeal_one`, `Ideal.polyFiberIdeal_span_singleton`, `Ideal.polyFiberIdeal_span_int`
- `Ideal.mem_polyFiberIdeal_iff_modByMonic_mem`, `Ideal.mem_polyFiberIdeal_iff_dvd_map`, `Ideal.mem_polyFiberIdeal_sq_iff`, `Ideal.divByMonic_modByMonic_mem_iff_sq_dvd_of_dvd`, `Ideal.mem_polyFiberIdeal_sq_iff_of_dvd`, `Ideal.notMem_polyFiberIdeal_sq_iff_of_dvd`, `Ideal.polyFiberIdeal_sq_eq_inf`
- `Ideal.isMaximal_span_intCast_monic`, `Ideal.isMaximal_int_poly_iff_of_monic_mem`
- `Ideal.span_int_prime_monic_sq_eq_inf`, `Ideal.mem_span_int_prime_monic_iff_dvd`, `Ideal.mem_span_int_prime_monic_pow_iff_dvd`, `Ideal.mem_span_int_prime_sq_monic_iff`, `Ideal.mem_span_int_prime_monic_sq_iff`, `Ideal.mem_span_int_prime_monic_sq_iff_modByMonic`
- `Ideal.isMaximal_span_two_X_sq_add_X_add_one_int`, `Ideal.not_isMaximal_span_two_X_sq_add_one_int`, `Ideal.X_sq_add_three_mem_span_two_X_add_one_sq_int`, `Ideal.X_sq_add_one_notMem_span_two_X_add_one_sq_int`

**Sources**: [Uchida 1977](https://doi.org/10.18910/8668), *When is Z[α] the ring of the integers?*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Casimir Invariants, Discriminants, and Weak Separability for `AdjoinRoot`

`PaperLib.RingTheory.AdjoinRoot.WeakSeparability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/AdjoinRoot/WeakSeparability.lean) · 19 public theorems · 0 definitions · 382 lines

For a commutative ring `R` and a polynomial `f : R[X]` with monogenic quotient algebra `AdjoinRoot f = R[X] / (f)`, this module connects the monogenic Casimir tensor `AdjoinRoot.casimirElem f`, the polynomial discriminant `f.discr`, relative derivations `Derivation R (AdjoinRoot f) (AdjoinRoot f)`, and weak separability of `R →+* AdjoinRoot f`:

1. **Norm, discriminant, and Nagahara's regularity and unit criteria**: for monic `f : R[X]`, the algebra norm of `mk f f.derivative` equals `(-1) ^ (m * (m - 1) / 2) * f.discr` (`AdjoinRoot.norm_mk_derivative`), whence `mk f f.derivative ∈ nonZeroDivisors (AdjoinRoot f)` holds if and only if `f.discr ∈ nonZeroDivisors R` (`AdjoinRoot.mk_derivative_mem_nonZeroDivisors_iff_discr_mem_nonZeroDivisors`), alongside the unit equivalence `AdjoinRoot.isUnit_mk_derivative_iff_isUnit_discr` and the three-way separability equivalence `AdjoinRoot.tfae_isSeparableAlgebra_of_monic`.
2. **Casimir invariant submodule characterization**: for monic `f : R[X]`, the `(AdjoinRoot f)`- centralizer in `AdjoinRoot f ⊗[R] AdjoinRoot f` is precisely the cyclic left `AdjoinRoot f`-module generated by `AdjoinRoot.casimirElem f` (`AdjoinRoot.mem_casimir_iff_exists_mul_casimirElem`), with explicit Horner expansion `AdjoinRoot.tmul_one_mul_casimirElem_eq_sum` and diagonal contraction `AdjoinRoot.lmul'_tmul_one_mul_casimirElem`.
3. **Weak separability characterizations**: for arbitrary `f : R[X]`, weak separability of `algebraMap R (AdjoinRoot f)` holds iff every `R`-derivation on `AdjoinRoot f` vanishes, iff `mk f f.derivative ∈ nonZeroDivisors (AdjoinRoot f)`, iff `AdjoinRoot f ⊗[R] AdjoinRoot f` admits a Casimir invariant whose multiplication image is a non-zero-divisor (`AdjoinRoot.isWeaklySeparable_iff_mk_derivative_mem_nonZeroDivisors`, `AdjoinRoot.isWeaklySeparable_iff_exists_casimir_lmul'_mem_nonZeroDivisors`); for monic `f`, these further match `f.discr ∈ nonZeroDivisors R` (`AdjoinRoot.tfae_weaklySeparable_of_monic`, `AdjoinRoot.isWeaklySeparable_iff_discr_mem_nonZeroDivisors`).
4. **Nontrivial separation witnesses over `ℤ`**: `X ^ 2 + 1` separates weak separability from separability (`discr = -4`), while `X ^ 2` witnesses failure of weak separability (`discr = 0`).

**Main declarations**

- `AdjoinRoot.norm_mk_derivative`, `AdjoinRoot.mk_derivative_mem_nonZeroDivisors_iff_discr_mem_nonZeroDivisors`, `AdjoinRoot.isUnit_mk_derivative_iff_isUnit_discr`, `AdjoinRoot.tfae_isSeparableAlgebra_of_monic`
- `AdjoinRoot.lmul'_tmul_one_mul_casimirElem`, `AdjoinRoot.tmul_one_mul_casimirElem_eq_sum`, `AdjoinRoot.mem_casimir_iff_exists_mul_casimirElem`
- `AdjoinRoot.forall_derivation_eq_zero_iff_mk_derivative_mem_nonZeroDivisors`, `AdjoinRoot.isWeaklySeparable_iff_mk_derivative_mem_nonZeroDivisors`, `AdjoinRoot.isWeaklySeparable_iff_exists_casimir_lmul'_mem_nonZeroDivisors`, `AdjoinRoot.isWeaklySeparable_iff_discr_mem_nonZeroDivisors`, `AdjoinRoot.tfae_weaklySeparable_of_monic`
- `AdjoinRoot.discr_int_X_sq_add_one`, `AdjoinRoot.isWeaklySeparable_int_X_sq_add_one`, `AdjoinRoot.not_isSeparableAlgebra_int_X_sq_add_one`, `AdjoinRoot.nontrivial_and_isWeaklySeparable_and_not_isSeparableAlgebra_int_X_sq_add_one`, `AdjoinRoot.discr_int_X_sq`, `AdjoinRoot.not_isWeaklySeparable_int_X_sq`, `AdjoinRoot.nontrivial_and_not_isWeaklySeparable_int_X_sq`

**Sources**: [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*; [Kunz 1986](https://doi.org/10.1007/978-3-663-14074-0), *Kähler Differentials*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


