# Char P

Area `PaperLib.Algebra.CharP` of DeepMind's PaperLib: 11 modules, 434 public theorems, 94 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArtinSchreier` | 41 | Iterated Artin–Schreier Maps, Frobenius Fixed Subrings, and Telescoping Traces |
| `BorderRing` | 17 | Valuation-Like Border Rings, Characteristic Preservation, and Specialization Semicontinuity |
| `Derivation` | 38 | Restricted `p`-th Power Derivations, Logarithmic Shifts, and Frobenius Annihilation |
| `FrobeniusSplittingKempf/FrobeniusCartierTrace` | 38 | Frobenius Splitting, Cartier Trace Criterion, and Kempf Vanishing Descent |
| `G2PrimeChevalleyInterop/ChevalleyPointsBridge` | 106 | Short-root G2 prime-field points bridge and modular Chevalley reduction |
| `GeometricPower` | 31 | Alternating Geometric Power Expansions in Exponential Characteristic |
| `LocalRing` | 23 | Residue Characteristic, Equal Versus Mixed Characteristic Local Rings, and Frobenius Locality |
| `MultilinearAlg` | 44 | The Multilinear Quotient Algebra `R[V] / (x_i^2)` |
| `TruncatedExp` | 38 | Truncated Exponential, Characteristic-`p` Divided-Power Logarithm, and Euler Derivations |
| `Two` | 36 | Characteristic Two Versus Invertible Two: Involution Splitting and Quadratics |
| `Unipotent` | 22 | Unipotence, `p`-Power Multiplicative Order, and Commuting Jordan Uniqueness |

### Iterated Artin–Schreier Maps, Frobenius Fixed Subrings, and Telescoping Traces

`PaperLib.Algebra.CharP.ArtinSchreier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CharP/ArtinSchreier.lean) · 41 public theorems · 5 definitions · 574 lines

This module bridges `TauCeti.Algebra.CharP.ArtinSchreier` and `TauCeti.Algebra.CharP.Frobenius.Fixed` to develop the additive and linear theory of iterated Artin–Schreier difference operators `x ↦ x ^ p ^ n - x` and `n`-step absolute Frobenius traces `x ↦ ∑ i ∈ Finset.range n, x ^ p ^ i` over commutative rings of exponential characteristic `p`, together with prime-subring rigidity in characteristic-`p` integral domains and Additive Hilbert's Theorem 90 over finite fields:

1. **Iterated Artin–Schreier homomorphisms and Frobenius traces (`ExpChar.artinSchreierHom`, `ExpChar.iterateArtinSchreierHom`, `ExpChar.frobeniusTrace`)**: additive endomorphisms `x ↦ x ^ p - x`, `x ↦ x ^ p ^ n - x`, and `x ↦ ∑ i ∈ Finset.range n, x ^ p ^ i`, naturality along ring homomorphisms, base-ring translation compatibility extending `TauCeti.sub_algebraMap_pow_sub_self_eq`, cocycle laws for `m + n` and `m * k`, and mutual telescoping identities between `artinSchreierHom` and `frobeniusTrace`.
2. **`R^{F^n}`-linearity and kernel identification (`ExpChar.iterateArtinSchreierLinearMap`, `ExpChar.ker_iterateArtinSchreierHom`)**: `TauCeti.frobeniusFixedSubring R p n`-linear upgrades, exact identification of `(iterateArtinSchreierHom R p n).ker` with `(TauCeti.frobeniusFixedSubring R p n).toAddSubgroup`, fiber difference criteria, and characterization of injectivity by `Subsingleton R`.
3. **Prime-subring rigidity in domains and Additive Hilbert's Theorem 90 (`ExpChar.frobeniusFixedSubring_one_eq_range_castHom`, `ExpChar.frobeniusFixedSubringOneEquivZMod`, `ExpChar.mem_range_artinSchreierHom_iff_frobeniusTrace_eq_zero`)**: in any integral domain `R` of prime characteristic `p`, `TauCeti.frobeniusFixedSubring R p 1` equals the prime subring `(ZMod.castHom dvd_rfl R).range` and is canonically ring-isomorphic to `ZMod p`, while for every `n ≥ 1` the fixed subring `TauCeti.frobeniusFixedSubring R p n` is finite of cardinality at most `p ^ n`. Over a finite field `K` of cardinality `p ^ n`, `frobeniusTrace K p n` lands in `TauCeti.frobeniusFixedSubfield K p 1`, `(artinSchreierHom K p).range` has cardinality `p ^ (n - 1)`, and `x ∈ (artinSchreierHom K p).range ↔ frobeniusTrace K p n x = 0`.
4. **Sharpness and non-vacuity witnesses**: infinite zeroth fixed subring over `(ZMod p)[X]`, full-product fixed subring of size `p ^ 2` on `ZMod p × ZMod p`, and concrete image/non-image witnesses over `ZMod 2`.

**Main declarations**

- `ExpChar.artinSchreierHom`, `ExpChar.iterateArtinSchreierHom`: Artin–Schreier and `n`-th iterated Artin–Schreier additive endomorphisms `R →+ R`.
- `ExpChar.frobeniusTrace`: `n`-step absolute Frobenius trace `R →+ R`.
- `ExpChar.iterateArtinSchreierHom_add_apply`, `ExpChar.iterateArtinSchreierHom_mul_apply`, `ExpChar.frobeniusTrace_artinSchreierHom`, `ExpChar.artinSchreierHom_frobeniusTrace`: cocycle and telescoping identities.
- `ExpChar.iterateArtinSchreierLinearMap`, `ExpChar.ker_iterateArtinSchreierHom`, `ExpChar.injective_iterateArtinSchreierHom_iff`: `R^{F^n}`-linearity, kernel, and injectivity.
- `ExpChar.frobeniusFixedSubring_one_eq_range_castHom`, `ExpChar.frobeniusFixedSubringOneEquivZMod`, `ExpChar.natCard_frobeniusFixedSubring_one`, `ExpChar.finite_frobeniusFixedSubring_of_pos`, `ExpChar.natCard_frobeniusFixedSubring_le`: prime-subring rigidity and polynomial root bounds in characteristic-`p` integral domains.
- `ExpChar.frobeniusTrace_mem_frobeniusFixedSubfield`, `ExpChar.natCard_range_artinSchreierHom`, `ExpChar.mem_range_artinSchreierHom_iff_frobeniusTrace_eq_zero`: Additive Hilbert's Theorem 90 for finite fields.
- `ExpChar.infinite_frobeniusFixedSubring_polynomial_zero`, `ExpChar.frobeniusFixedSubring_prod_zmod_one`, `ExpChar.natCard_frobeniusFixedSubring_prod_zmod_one`: sharpness witnesses for `n ≥ 1` and `IsDomain`.

**Literature-linked results**

- *theorem, close match* — Proves telescoping of trace composed with the Artin-Schreier operator, kernel identification with the Frobenius fixed subring, prime-subring rigidity, and finite-field image cardinality yielding Additive Hilbert 90. (9 declarations; Lang 2002; Serre 1979; Cohn 2003)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Jacobson 1989](https://openalex.org/W2327816196), *Basic algebra. II*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*


### Valuation-Like Border Rings, Characteristic Preservation, and Specialization Semicontinuity

`PaperLib.Algebra.CharP.BorderRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CharP/BorderRing.lean) · 17 public theorems · 10 definitions · 887 lines

This module develops abstract valuation-like border rings over an arbitrary base field `K`, together with their canonical instances and specialization-dimension theorems:

1. **Abstract border rings (`PaperLib.BorderRing`)**: a field extension `F / K` equipped with a `K`-subalgebra `O ⊆ F` of regular elements and a `K`-algebra specialization homomorphism `ev₀ : O →ₐ[K] K` satisfying the valuation dichotomy (`∀ x : F, x ∈ O ∨ x⁻¹ ∈ O`) and the unit-lifting property (`ev₀ x ≠ 0 → (x : F)⁻¹ ∈ O`).
2. **Characteristic preservation and subspace specialization**: `CharP K p ↔ CharP B.F p`, `ringChar B.F = ringChar K`, coordinatewise specialization `specializeVec`, rescaling of nonzero finite tuples into `B.O` with nonzero specialization, lifting of linear independence from `K` to `B.F`, and lower semicontinuity / exact preservation of linear-subspace `finrank` under specialization (`finrank_span_spec_le`, `finrank_specializeSubmodule_eq`).
3. **Canonical border-ring instances**: the exact border (`exactBorderRing K`, `F = K`), the rational-function border (`ratFuncBorderRing K`, `F = RatFunc K`, `O = {f | f.denom(0) ≠ 0}`), and the formal Laurent-series border (`laurentSeriesBorderRing K`, `F = LaurentSeries K`, `O = K[[ε]]`).

**Main definitions**

- `PaperLib.BorderRing`: abstract valuation-like border ring over a base field `K`.
- `PaperLib.BorderRing.specializeVec`: coordinatewise specialization map `(ι → B.O) →ₗ[K] (ι → K)`.
- `PaperLib.BorderRing.specializeSubmodule`: specialization of an `F`-subspace `W ⊆ B.F^ι` to a `K`-subspace of `K^ι`.
- `PaperLib.BorderRing.exactBorderRing`: trivial exact border ring on `K`.
- `PaperLib.BorderRing.ratFuncRegularSubalgebra`, `PaperLib.BorderRing.ratFuncEvZero`, `PaperLib.BorderRing.ratFuncBorderRing`: rational-function border ring over `K`.
- `PaperLib.BorderRing.laurentRegularSubalgebra`, `PaperLib.BorderRing.laurentEvZero`, `PaperLib.BorderRing.laurentSeriesBorderRing`: formal Laurent-series border ring over `K`.

**Main results**

- `PaperLib.BorderRing.charP_iff`, `PaperLib.BorderRing.ringChar_eq`: characteristic preservation between `K` and `B.F`.
- `PaperLib.BorderRing.exists_rescale_regular_ne_zero`: valuation-like rescaling of nonzero finite tuples into `B.O` with nonzero specialization.
- `PaperLib.BorderRing.linearIndependent_lift_of_spec`: lifting `K`-linear independence of specialized regular vectors to `B.F`-linear independence.
- `PaperLib.BorderRing.finrank_span_spec_le`, `PaperLib.BorderRing.finrank_specializeSubmodule_le`, `PaperLib.BorderRing.finrank_specializeSubmodule_eq`: lower semicontinuity of span dimension and exact dimension preservation for subspace specialization.

**Literature-linked results**

- *theorem, close match* — Proves characteristic preservation, valuation-like rescaling, lifting of linear independence, lower semicontinuity and exact dimension preservation under specialization, and valuation properties for rational functions and Laurent series. (11 declarations; Eisenbud 1995; Lang 2002)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Restricted `p`-th Power Derivations, Logarithmic Shifts, and Frobenius Annihilation

`PaperLib.Algebra.CharP.Derivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CharP/Derivation.lean) · 38 public theorems · 3 definitions · 612 lines

In exponential characteristic `p`, every intermediate binomial coefficient `(p ^ n).choose k` (`0 < k < p ^ n`) vanishes. Following Jacobson and Cartier, this module establishes three foundational principles of positive-characteristic differential algebra across non-associative algebras (`TauCeti.derivationLieAlgebra`) and commutative algebras (`Derivation`):

1. **Closure of derivations under `p ^ n`-th powers and restricted Lie adjoint law**:
- In any (not necessarily associative, commutative, or unital) algebra `A` over a commutative ring `R`, powers of `D ∈ TauCeti.derivationLieAlgebra R A` satisfy the non-associative iterated Leibniz rule (`TauCeti.derivationLieAlgebra.pow_apply_mul`), so `D ^ p ^ n` remains a derivation when `[ExpChar R p]` (`TauCeti.pow_expChar_pow_mem_derivationLieAlgebra`).
- For any commutative `R`-algebra `A` of exponential characteristic `p` over a commutative semiring `R`, the `p ^ n`-th iterate of `D : Derivation R A A` is a bundled `R`-derivation `D.powExpCharPow p n` (`D.powExpChar p` at `n = 1`), satisfying the restricted Lie adjoint law `LieAlgebra.ad R (Derivation R A A) (D.powExpCharPow p n) = (LieAlgebra.ad R (Derivation R A A) D) ^ p ^ n` (`Derivation.ad_powExpCharPow`) and intertwining with `TauCeti.derivationEquivDerivationLieAlgebra`.
2. **Shifted derivation power identity and Cartier's logarithmic shift formula**:
- In `Module.End R A`, shifting `D : Derivation R A A` by left multiplication `LinearMap.mulLeft R b` satisfies `((D : Module.End R A) + LinearMap.mulLeft R b) ^ p ^ n = (D.powExpCharPow p n : Module.End R A) + LinearMap.mulLeft R ((((D : Module.End R A) + LinearMap.mulLeft R b) ^ p ^ n) 1)` (`Derivation.toLinearMap_add_mulLeft_pow_expChar_pow`).
- Conjugating `D ^ m` by a unit `u : Aˣ` yields `(D + LinearMap.mulLeft R (↑u⁻¹ * D u)) ^ m` (`Derivation.mulLeft_inv_comp_pow_comp_mulLeft`), evaluating at `1` to `↑u⁻¹ * D.powExpCharPow p n u` (`Derivation.add_mulLeft_logDeriv_pow_expChar_pow_one`).
3. **Frobenius annihilation, perfect vanishing, and polynomial witnesses**:
- Every `D : Derivation R A M` vanishes on `a ^ p ^ n` when `1 < p ^ n` (`Derivation.map_pow_expChar_pow_eq_zero`), is `A ^ (p ^ n)`-linear on products (`Derivation.map_pow_expChar_pow_mul`), and vanishes identically when `A` is perfect with `1 < p` (`Derivation.eq_zero_of_perfectRing`, `Derivation.subsingleton_of_perfectRing`).
- On `Polynomial (ZMod p)` (`p` prime), `Polynomial.derivative'` has `p`-th power `0` whereas the Euler derivation `Polynomial.eulerDerivation (ZMod p)` satisfies `E.powExpChar p = E ≠ 0`; on `Polynomial ℚ`, `(Polynomial.derivative' : Module.End ℚ (Polynomial ℚ)) ^ 2` is not a derivation (`Polynomial.derivative'_sq_notMem_derivationLieAlgebra_rat`).

**Main declarations**

- `TauCeti.derivationLieAlgebra.pow_apply_mul`: non-associative iterated Leibniz formula on `TauCeti.derivationLieAlgebra R A`.
- `TauCeti.pow_expChar_pow_mem_derivationLieAlgebra`, `TauCeti.pow_expChar_mem_derivationLieAlgebra`: closure of `TauCeti.derivationLieAlgebra R A` under `D ^ p ^ n` and `D ^ p` when `[ExpChar R p]`.
- `Derivation.powExpCharPow`, `Derivation.powExpChar`: bundled `p ^ n`-th and `p`-th power derivations on a commutative `R`-algebra `A` with `[ExpChar A p]`.
- `Derivation.ad_powExpCharPow`, `Derivation.ad_powExpChar`, `Derivation.coe_derivationEquivDerivationLieAlgebra_powExpCharPow`: restricted Lie adjoint law and compatibility with `TauCeti.derivationEquivDerivationLieAlgebra`.
- `Derivation.toLinearMap_add_mulLeft_pow_expChar_pow`, `Derivation.toLinearMap_add_mulLeft_pow_expChar_pow_apply`: Jacobson--Cartier power formula for `D + LinearMap.mulLeft R b`.
- `Derivation.mulLeft_inv_comp_pow_comp_mulLeft`, `Derivation.add_mulLeft_logDeriv_pow_expChar_pow_one`, `Derivation.add_mulLeft_logDeriv_pow_expChar_pow_eq_zero_iff`, `Derivation.add_mulLeft_logDeriv_pow_expChar_pow_eq_zero_of_powExpCharPow_eq_zero`: unit logarithmic conjugation and Cartier's logarithmic shift vanishing.
- `Derivation.map_pow_expChar_pow_eq_zero`, `Derivation.map_iterateFrobenius_eq_zero`, `Derivation.map_pow_expChar_eq_zero`, `Derivation.map_pow_expChar_pow_mul`: Frobenius annihilation and `p ^ n`-th power linearity of derivations.
- `Derivation.eq_zero_of_perfectRing`, `Derivation.subsingleton_of_perfectRing`: vanishing of all derivations on a perfect commutative algebra of exponential characteristic `p > 1`.
- `Polynomial.eulerDerivation`, `Polynomial.derivative'_zmod_ne_zero`, `Polynomial.derivative'_X_pow_prime`, `Polynomial.powExpChar_derivative'_zmod`, `Polynomial.eulerDerivation_zmod_ne_zero`, `Polynomial.powExpChar_eulerDerivation_zmod`, `Polynomial.derivative'_sq_notMem_derivationLieAlgebra_rat`: positive-characteristic and characteristic-zero polynomial derivation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves closure of derivations under p^n-th powers via Leibniz binomial vanishing, ad(D^{p^n}) = ad(D)^{p^n}, Cartier's logarithmic-derivative shift identity, vanishing of derivations on perfect rings, and (X d/dX)^p = X d/dX. (8 declarations; Jacobson 1937; Cartier 1958; Matsumura 1987)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Jacobson 1989](https://openalex.org/W2327816196), *Basic algebra. II*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Jacobson 1937](https://doi.org/10.1090/s0002-9947-1937-1501922-7), *Abstract derivation and Lie algebras*; [Cartier 1958](https://doi.org/10.24033/bsmf.1503), *Questions de rationalité des diviseurs en géométrie algébrique*


### Frobenius Splitting, Cartier Trace Criterion, and Kempf Vanishing Descent

`PaperLib.Algebra.CharP.FrobeniusSplittingKempf.FrobeniusCartierTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CharP/FrobeniusSplittingKempf/FrobeniusCartierTrace.lean) · 38 public theorems · 34 definitions · 1,376 lines

This module develops ring-theoretic and scheme-theoretic Frobenius splittings, compatibly split ideals and minimal primes, the Cartier trace criterion on polynomial rings, Kempf cohomology vanishing descent for finite locally free and invertible sheaves (including `(F_X^e)^* L ≅ L^{\otimes p^e}`), and concrete Schubert-divisor and nontrivial scheme Frobenius splitting witnesses.

**Main declarations**

- `RepresentationTheory.SplitReductiveFrobSplit.FrobeniusSplitting`, `CompatiblySplitIdeal`, `IteratedFrobeniusSplitting`, `SchemeFrobeniusSplitting`, and `SchemeIteratedFrobeniusSplitting`: ring-theoretic and scheme-theoretic Frobenius splittings and their iterates.
- `RepresentationTheory.SplitReductiveFrobSplit.compatiblySplitIdeal_inter_sum_radical`: closure of compatibly split ideals under intersections, sums, radicals, compatible quotients, and passage to minimal primes (Brion–Kumar Proposition 1.2.1).
- `RepresentationTheory.SplitReductiveFrobSplit.mehtaRamanathan_canonicalPower_splitCriterion`: uniqueness of Cartier trace representation, degree-bounded Mehta–Ramanathan trace criterion, principal/factor divisor compatibility, and coordinate subspace compatibility.
- `RepresentationTheory.SplitReductiveFrobSplit.invertibleSheafFrobeniusPullbackIsoNpow`, `invertibleSheafIterateFrobeniusPullbackIsoNpow`, and `frobeniusSplit_ampleCohomology_kempfInject`: Frobenius pushforward cohomology isomorphism, `(F_X^e)^* L ≅ L^{\otimes p^e}`, projection-formula split injection of cohomology, Kempf–Kodaira vanishing descent, and graded-ring Frobenius splitting injection.
- `RepresentationTheory.SplitReductiveFrobSplit.sl3FlagSchubert_frobSplit_witness`: concrete non-degenerate Schubert-divisor Frobenius splitting witness on `MvPolynomial (Fin 3) (ZMod p)` for every prime `p`, together with `SchemeFrobeniusSplitting` witnesses on `Spec (ZMod p)` and the nontrivial scheme `Spec (ZMod p × ZMod p)`.

**Literature-linked results**

- *theorem, close match* — Proves compatible splitting of minimal primes, radical/sum/intersection closure, the Cartier trace criterion on polynomial rings, and Mehta-Ramanathan cohomology vanishing descent for Frobenius-split schemes. (8 declarations; Mehta & Ramanathan 1985; Brion & Kumar 2005; Kempf 1976; Cartier 1958)

**Sources**: [Brion & Kumar 2005](https://doi.org/10.1007/b137486), *Frobenius Splitting Methods in Geometry and Representation Theory*; [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Mehta & Ramanathan 1985](https://doi.org/10.2307/1971368), *Frobenius Splitting and Cohomology Vanishing for Schubert Varieties*; [Kempf 1976](https://doi.org/10.2307/1970952), *Linear Systems on Homogeneous Spaces*; [Cartier 1958](https://doi.org/10.24033/bsmf.1503), *Questions de rationalité des diviseurs en géométrie algébrique*


### Short-root G2 prime-field points bridge and modular Chevalley reduction

`PaperLib.Algebra.CharP.G2PrimeChevalleyInterop.ChevalleyPointsBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CharP/G2PrimeChevalleyInterop/ChevalleyPointsBridge.lean) · 106 public theorems · 7 definitions · 1,438 lines

This module bridges the integral seven-dimensional short-root representation of type `G₂` (`TauCeti.Algebra.Lie.G2.ShortRoot.AdmissibleLattice`), the prime-field `𝔽₃` carrier (`TauCeti.Algebra.Lie.G2.ShortRoot.PrimeField.Carrier`), and its functor of points (`TauCeti.Algebra.Lie.G2.ShortRoot.PrimeField.PointsFunctor`).

**Main declarations**

- `Algebra.G2PrimeChevalleyInterop.raisingMatrixMod`, `loweringMatrixMod`, `cartanMatrixMod`, `rootMatrixMod`, and `rootDividedSquareMatrixMod`: integral-to-modular reductions of the seven-dimensional Chevalley generators over any commutative ring `R`, together with ring-homomorphism functoriality, agreement over `ℚ` with `AdmissibleLattice`, tracelessness, divided-power square laws, cube-zero nilpotency, and characteristic-3 simplification.
- `Algebra.G2PrimeChevalleyInterop.admissibleLattice_modP_carrierHom`: the modular reduction Lie homomorphism `Matrix.ToLieAlgebra ℤ CartanMatrix.G₂ →ₗ⁅ℤ⁆ Matrix (Fin 7) (Fin 7) R`, functorial in `R` and specializing to `ZMod p`, `ZMod 3`, and `ℚ`.
- `Algebra.G2PrimeChevalleyInterop.coe_rootSubgroupPoints_eq_exp`, `rootSubgroupPoints_pow_three`, `commute_rootSubgroupPoints_inl_zero_inr_one`, `commute_rootSubgroupPoints_inl_one_inr_zero`, `det_rootSubgroupPoints`, `trace_rootSubgroupPoints_charThree`, and `pointsMap_rankOneWord`: explicit matrix exponential formulas, characteristic-3 order-3 torsion, exact commutation laws between orthogonal root subgroups, determinant and trace evaluations, explicit torus-conjugation laws on all four simple root subgroups, and rank-one Weyl word functoriality and matrix entries.
- `Algebra.G2PrimeChevalleyInterop.baseChangePointMap` and `Algebra.G2PrimeChevalleyInterop.baseChangePointsEquiv_naturality`: naturality of `PrimeField.baseChangePointsEquiv` across arbitrary `𝔽₃`-algebra homomorphisms `f : k →ₐ[ZMod 3] L`, together with evaluation on `carrierGenericMatrix`, identity and composition laws, and injectivity on field extensions.
- `Algebra.G2PrimeChevalleyInterop.groupSchemePointMulEquiv_comp_simp`: simplification of `PrimeField.groupSchemePointMulEquiv` composed with coordinate endomorphisms, `carrierι`, `rootSubgroup`, and `weightTorus`, plus `definingIdeal` vanishing lemmas.
- Concrete non-vacuity witnesses over `ZMod 3`: an explicit order-3 unipotent element, an explicit order-2 weight-torus element, non-commutativity of `points (ZMod 3)`, and non-vanishing of `admissibleLattice_modP_carrierHom (ZMod 3)`.

**Literature-linked results**

- *theorem, close match* — Proves divided-power nilpotence relations, Serre-generator compatibility under mod-p reduction, root-subgroup point inversion and word maps, naturality/injectivity of point base change, and vanishing of defining equations. (8 declarations; Chevalley 1955; Jantzen 2007; Humphreys 1975)

**Sources**: [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Chevalley 1955](https://doi.org/10.2748/tmj/1178245104), *Sur certains groupes simples*


### Alternating Geometric Power Expansions in Exponential Characteristic

`PaperLib.Algebra.CharP.GeometricPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CharP/GeometricPower.lean) · 31 public theorems · 2 definitions · 477 lines

In a ring `R` of exponential characteristic `p`, the Frobenius binomial laws `(a + b) ^ p ^ k = a ^ p ^ k + b ^ p ^ k` and `(a - b) ^ p ^ k = a ^ p ^ k - b ^ p ^ k` for commuting elements `a, b : R` admit a dual family of geometric power expansions at exponent `p ^ k - 1`:

1. **Polynomial identity and binomial congruences** (`ExpChar.polynomial_add_one_pow_expChar_pow_sub_one`, `ExpChar.natCast_choose_expChar_pow_sub_one`): over `(ZMod p)[X]` for a prime `p`, `(X + 1) ^ (p ^ k - 1) = ∑ i ∈ Finset.range (p ^ k), C ((-1 : ZMod p) ^ i) * X ^ i`. Reading coefficient `i < p ^ k` and mapping via `ZMod.castHom` (or checking `p = 1` directly) yields `(((p ^ k - 1).choose i : ℕ) : R) = (-1 : R) ^ i` in any associative unital ring `R` with `[ExpChar R p]`, without commutativity or domain hypotheses.
2. **Geometric power expansions for commuting elements** (`ExpChar.commute_sub_pow_expChar_pow_sub_one`, `ExpChar.commute_add_pow_expChar_pow_sub_one`, `ExpChar.sub_pow_expChar_pow_sub_one`, `ExpChar.sub_one_pow_expChar_pow_sub_one`, `ExpChar.geom_sum_expChar_pow_ne_zero`): whenever `Commute a b` holds in a ring `R` of exponential characteristic `p`, parity cancellation of `(-1 : R) ^ (p ^ k - 1) = 1` yields `(a - b) ^ (p ^ k - 1) = ∑ i ∈ Finset.range (p ^ k), a ^ i * b ^ (p ^ k - 1 - i)` and `(a + b) ^ (p ^ k - 1) = ∑ i ∈ Finset.range (p ^ k), (-1 : R) ^ i * a ^ i * b ^ (p ^ k - 1 - i)` for all `p, k : ℕ` (including `p = 1` and `k = 0`). Specializing to `b = 1` removes commutativity of `R`, and over rings without zero divisors forces `∑ i ∈ Finset.range (p ^ k), a ^ i ≠ 0` whenever `a ≠ 1`.
3. **Finite-field geometric power expansions and sum evaluation** (`FiniteField.commute_sub_pow_card_pow_sub_one`, `FiniteField.sub_pow_card_sub_one`, `FiniteField.sub_pow_sq_card_sub_one`, `FiniteField.sub_one_pow_card_sub_one`, `FiniteField.sub_one_pow_sq_card_sub_one`, `FiniteField.geom_sum_card_of_ne_one`, `FiniteField.geom_sum_card_eq_zero_iff`): over a finite field `F` of cardinality `q` (and any `F`-algebra), `(a - b) ^ (q ^ m - 1)` expands into the geometric sum of length `q ^ m` (in particular at `q - 1` and `q ^ 2 - 1`), evaluating `∑ i ∈ Finset.range q, a ^ i` to `1` for `a ≠ 1` and `0` iff `a = 1`.
4. **Characteristic-`3` witnesses and rational/noncommutative counterexamples**: positive binomial, polynomial, and finite-field witnesses on `ZMod 3`, contrasted with failure over `Polynomial ℚ`, sharpness of `i < p ^ k`, and failure of the expansion for noncommuting matrices in `Matrix (Fin 2) (Fin 2) (ZMod 3)`.

**Main declarations**

- `ExpChar.polynomial_add_one_pow_expChar_pow_sub_one`: alternating geometric expansion of `(X + 1) ^ (p ^ k - 1)` in `(ZMod p)[X]`.
- `ExpChar.natCast_choose_expChar_pow_sub_one`: `(((p ^ k - 1).choose i : ℕ) : R) = (-1 : R) ^ i` for `i < p ^ k` in any ring `R` with `[ExpChar R p]`.
- `ExpChar.commute_sub_pow_expChar_pow_sub_one`, `ExpChar.commute_add_pow_expChar_pow_sub_one`: non-alternating and alternating geometric expansions at exponent `p ^ k - 1` for commuting elements in `[Ring R]`.
- `ExpChar.sub_pow_expChar_pow_sub_one`, `ExpChar.add_pow_expChar_pow_sub_one`: commutative-ring geometric power expansions at `p ^ k - 1`.
- `ExpChar.sub_one_pow_expChar_pow_sub_one`, `ExpChar.one_sub_pow_expChar_pow_sub_one`, `ExpChar.add_one_pow_expChar_pow_sub_one`: one-variable geometric power expansions in `[Ring R]`.
- `ExpChar.commute_sub_pow_expChar_sub_one`, `ExpChar.sub_pow_expChar_sub_one`, `ExpChar.sub_one_pow_expChar_sub_one`: `k = 1` geometric power expansions at exponent `p - 1`.
- `ExpChar.geom_sum_expChar_pow_ne_zero`: nonvanishing of `∑ i ∈ Finset.range (p ^ k), a ^ i` for `a ≠ 1` in a ring without zero divisors.
- `FiniteField.commute_sub_pow_card_pow_sub_one`, `FiniteField.sub_pow_card_pow_sub_one`, `FiniteField.sub_one_pow_card_pow_sub_one`: finite-field `(q ^ m - 1)`-st geometric expansions over `F`-algebras and `F`.
- `FiniteField.sub_pow_card_sub_one`, `FiniteField.sub_pow_sq_card_sub_one`, `FiniteField.sub_one_pow_card_sub_one`, `FiniteField.sub_one_pow_sq_card_sub_one`: finite-field `(q - 1)`-st and `(q ^ 2 - 1)`-st geometric power expansions.
- `FiniteField.sum_range_card_pow_mul_pow_eq_one`, `FiniteField.sum_range_card_pow_mul_pow_eq_zero_iff`, `FiniteField.geom_sum_card_of_ne_one`, `FiniteField.geom_sum_card_eq_zero_iff`: exact finite-field evaluation of geometric sums of length `Fintype.card F`.
- `ExpChar.natCast_choose_zmod_three_witness`, `ExpChar.polynomial_add_one_sq_zmod_three_witness`, `ExpChar.polynomial_sub_one_sq_zmod_three_witness`, `FiniteField.geom_sum_card_zmod_three_witness`, `ExpChar.polynomial_sub_one_sq_rat_ne_witness`, `ExpChar.natCast_choose_zmod_three_sharpness_witness`, `ExpChar.exists_not_sub_pow_expChar_pow_sub_one_matrix_zmod_three`: nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Proves (X + 1)^{p^k - 1} = sum (-1)^j X^j in F_p[X], the Lucas-type binomial congruence, commuting geometric power expansions at exponent p^k - 1, finite-field orthogonality sums, and a noncommuting matrix sharpness witness. (9 declarations; Lang 2002; Cohn 2003; Jacobson 1974)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*


### Residue Characteristic, Equal Versus Mixed Characteristic Local Rings, and Frobenius Locality

`PaperLib.Algebra.CharP.LocalRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CharP/LocalRing.lean) · 23 public theorems · 0 definitions · 401 lines

This module bridges `TauCeti.Algebra.CharP.LocalRing`, `Mathlib.Algebra.CharP.Frobenius`, `Mathlib.Algebra.CharP.LocalRing`, and `Mathlib.Algebra.CharP.MixedCharZero` to formalize the arithmetic of ring and residue characteristics on commutative local rings `(R, 𝔪, κ)`:

1. **Maximal-ideal casts, prime-power ring characteristic, and nilpotence**: The residue characteristic `p = ringChar κ` is `0` or prime, `(n : R) ∈ 𝔪 ↔ p ∣ n`, and `ringChar R` is either `0` or `p ^ e` for `e ≥ 1` with `p` prime. Moreover, `(p : R) ∈ 𝔪`, and when `p ≠ 0` the element `(p : R)` is nilpotent in `R` if and only if `ringChar R ≠ 0` (equivalently `ringChar R = p ^ e` for some `e ≥ 1`).
2. **Equal-characteristic-zero equivalence and mixed-characteristic uniqueness**: On a commutative local ring `R`, `ringChar κ = 0`, invertibility of all nonzero natural-number casts, existence of an `Algebra ℚ R` structure, and characteristic zero of every proper quotient `R ⧸ I` are equivalent (`IsLocalRing.ringChar_residueField_eq_zero_tfae`). For any prime `p`, `MixedCharZero R p ↔ CharZero R ∧ ringChar κ = p`, forcing uniqueness `p = q` of the mixed-characteristic prime on local rings (`IsLocalRing.mixedCharZero_unique`), whereas `ℤ` simultaneously satisfies `MixedCharZero ℤ p` for every prime `p` (`MixedCharZero.int_of_prime`).
3. **Locality and residue compatibility of iterated Frobenius**: On any commutative semiring `R` of exponential characteristic `p`, `iterateFrobenius R p n` is a local ring homomorphism (`ExpChar.isLocalHom_iterateFrobenius`); on a commutative local ring `R`, `(iterateFrobenius R p n)⁻¹(𝔪) = 𝔪`, and when `CharP R p` with `p` prime, `ResidueField R` inherits `CharP` at `p` and `IsLocalRing.residue R` intertwines `iterateFrobenius`.

**Main declarations**

- `IsLocalRing.ringChar_residueField_zero_or_prime`: `ringChar (ResidueField R) = 0` or prime.
- `IsLocalRing.natCast_mem_maximalIdeal_iff_dvd`: `(n : R) ∈ maximalIdeal R ↔ ringChar (ResidueField R) ∣ n`.
- `IsLocalRing.ringChar_eq_zero_or_exists_pow_residueField`: `ringChar R = 0` or `∃ e ≥ 1, (ringChar (ResidueField R)).Prime ∧ ringChar R = ringChar (ResidueField R) ^ e`.
- `IsLocalRing.natCast_ringChar_residueField_mem_maximalIdeal`, `IsLocalRing.isNilpotent_natCast_ringChar_residueField_iff`, `IsLocalRing.isNilpotent_natCast_ringChar_residueField_iff_exists_pow`: maximal-ideal membership and nilpotence characterizations for `(ringChar (ResidueField R) : R)`.
- `IsLocalRing.ringChar_residueField_eq_zero_tfae`: four-way `List.TFAE` characterization of equal-characteristic-zero local rings, with pairwise `iff` corollaries.
- `IsLocalRing.mixedCharZero_iff_charZero_and_ringChar_residueField`, `IsLocalRing.eq_ringChar_residueField_of_mixedCharZero`, `IsLocalRing.mixedCharZero_unique`: characterization and uniqueness of `MixedCharZero R p` on local rings.
- `MixedCharZero.int_of_prime`, `MixedCharZero.int_two_and_three`: non-local non-uniqueness of mixed characteristic on `ℤ`, alongside nontrivial local witnesses on `ℚ`, `ZMod 9`, and `Localization.AtPrime (Ideal.span {(3 : ℤ)})`.
- `ExpChar.isLocalHom_iterateFrobenius`, `IsLocalRing.comap_maximalIdeal_iterateFrobenius`, `IsLocalRing.iterateFrobenius_mem_maximalIdeal_iff`, `IsLocalRing.charP_residueField`, `IsLocalRing.residue_iterateFrobenius`: locality, maximal-ideal preimage invariance, and residue intertwining of `iterateFrobenius`.

**Literature-linked results**

- *theorem, close match* — Proves that residue characteristic is 0 or prime, ringChar R is 0 or a power of ringChar k, characterizes equal characteristic 0 via Q-algebra structure and mixed characteristic (0, p), and characterizes Frobenius preimages of the maximal ideal. (8 declarations; Matsumura 1987; Eisenbud 1995; Serre 1979)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*


### The Multilinear Quotient Algebra `R[V] / (x_i^2)`

`PaperLib.Algebra.CharP.MultilinearAlg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CharP/MultilinearAlg.lean) · 44 public theorems · 13 definitions · 673 lines

This module defines the multilinear quotient algebra `PaperLib.MultilinearAlg R V` over a commutative ring `R` on a variable set `V`, represented in the squarefree monomial basis `{x_S : S : Finset V}` with multiplication given by disjoint union of supports.

**Main definitions**

- `PaperLib.MultilinearAlg`: the multilinear algebra `A_R(V) ≅ R[V] / (x_i^2)` represented by squarefree monomial coefficients `Finset V → R`.
- `PaperLib.MultilinearAlg.C`, `PaperLib.MultilinearAlg.monomial`, `PaperLib.MultilinearAlg.var`: the scalar embedding `R →+* A_R(V)`, single-monomial elements `c * x_S`, and generators `x_i`.
- `PaperLib.MultilinearAlg.constantTerm`, `PaperLib.MultilinearAlg.maximalIdeal`: the augmentation homomorphism `A_R(V) →ₐ[R] R` and its kernel ideal of elements with zero constant term.
- `PaperLib.MultilinearAlg.map`: base-change ring homomorphism `A_R(V) →+* A_S(V)` induced by `φ : R →+* S`.
- `PaperLib.MultilinearAlg.sqIdeal`, `PaperLib.MultilinearAlg.ofMvPolynomialQuot`, `PaperLib.MultilinearAlg.toMvPolynomialQuot`, `PaperLib.MultilinearAlg.mvPolynomialQuotEquiv`: the canonical `R`-algebra isomorphism `R[V] / (x_i^2) ≃ₐ[R] A_R(V)` for finite `V`.
- `PaperLib.MultilinearAlg.supp`, `PaperLib.MultilinearAlg.deg`: support and total degree filtration on `A_R(V)` for finite `V`.

**Main results**

- `PaperLib.MultilinearAlg.monomial_mul_monomial`, `PaperLib.MultilinearAlg.var_sq`, `PaperLib.MultilinearAlg.prod_var`, `PaperLib.MultilinearAlg.sum_monomial`: squarefree product laws and basis expansion.
- `PaperLib.MultilinearAlg.mvPolynomialQuotEquiv`: `R`-algebra equivalence `(MvPolynomial V R ⧸ sqIdeal R V) ≃ₐ[R] MultilinearAlg R V`.
- `PaperLib.MultilinearAlg.deg_add_le`, `PaperLib.MultilinearAlg.deg_smul_le`, `PaperLib.MultilinearAlg.deg_mul_le`, `PaperLib.MultilinearAlg.deg_sum_le`: degree filtration inequalities.
- `PaperLib.MultilinearAlg.pow_coeff_eq_zero_of_card_lt`, `PaperLib.MultilinearAlg.pow_eq_zero_of_card_lt`: nilpotency of elements in the maximal ideal.

**Literature-linked results**

- *theorem, close match* — Proves the R-algebra isomorphism R[V]/(x_i^2) ~= A_R(V), degree subadditivity under multiplication, and nilpotency of elements in the maximal ideal. (4 declarations; Eisenbud 1995; Bürgisser, Clausen & Shokrollahi 1997)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; Bürgisser, Clausen & Shokrollahi 1997, *Algebraic Complexity Theory*


### Truncated Exponential, Characteristic-`p` Divided-Power Logarithm, and Euler Derivations

`PaperLib.Algebra.CharP.TruncatedExp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CharP/TruncatedExp.lean) · 38 public theorems · 10 definitions · 1,042 lines

This module develops the truncated exponential `Γ(f)`, divided powers `f^{[k]}`, characteristic-`p` divided-power logarithm `charPLog p Q`, and Euler derivations `E_i`, `E_S` on the multilinear quotient algebra `PaperLib.MultilinearAlg R V`.

**Main definitions**

- `PaperLib.MultilinearAlg.gamma`: the monomial-product truncated exponential `Γ(f) = ∏_{∅ ≠ S ⊆ V} (1 + f_S x_S)`.
- `PaperLib.MultilinearAlg.disjointPartitions`, `PaperLib.MultilinearAlg.dividedPow`: the `k`-th divided power `Q^{[k]}` defined over any commutative ring `R`.
- `PaperLib.MultilinearAlg.truncExpPoly`, `PaperLib.MultilinearAlg.truncLogPoly`: the truncated rational exponential and logarithm polynomials.
- `PaperLib.MultilinearAlg.dividedPowLog`: the universal integral divided-power logarithm `∑_{k=1}^{|V|} (-1)^{k-1} (k-1)! Q^{[k]}`.
- `PaperLib.MultilinearAlg.charPLog`: the characteristic-`p` degree-bounded truncated logarithm `∑_{k=1}^p (-1)^{k-1} (k-1)! Q^{[k]}`.
- `PaperLib.MultilinearAlg.eulerDerivFun`, `PaperLib.MultilinearAlg.eulerDeriv`, `PaperLib.MultilinearAlg.eulerSubset`: coordinate Euler derivations `E_i = x_i ∂/∂x_i` and subset operators `E_S = ∏_{i ∈ S} E_i`.

**Main results**

- `PaperLib.MultilinearAlg.gamma_zero`, `PaperLib.MultilinearAlg.gamma_add`, `PaperLib.MultilinearAlg.gamma_neg_mul`: homomorphism properties of `Γ`.
- `PaperLib.MultilinearAlg.factorial_nsmul_dividedPow`, `PaperLib.MultilinearAlg.gamma_eq_sum_dividedPow`: `k! • Q^{[k]} = Q^k` and `Γ(Q) = ∑_{k=0}^{|V|} Q^{[k]}`.
- `PaperLib.MultilinearAlg.gamma_dividedPowLog`: universal integral logarithm identity `Γ(dividedPowLog Q) = 1 + Q`.
- `PaperLib.MultilinearAlg.exists_charP_truncatedExp_log`: over a field `K` of prime characteristic `p`, every `1 + Q` with `Q ∈ maximalIdeal K V` admits `R ∈ maximalIdeal K V` with `1 + Q = Γ(R)` and `deg R ≤ p * deg Q`.
- `PaperLib.MultilinearAlg.eulerDeriv_gamma`, `PaperLib.MultilinearAlg.exists_eulerSubset_gamma_eq_mul_gamma`: `E_i(Γ(f)) = E_i(f) * Γ(f)` and `E_S(Γ(f)) = H * Γ(f)` with `deg H ≤ deg f * |S|`.

**Literature-linked results**

- *theorem, close match* — Proves k! * Q^{[k]} = Q^k, the divided-power expansion of Gamma, the universal integral and degree-bounded characteristic-p logarithms, and the Euler derivation product identities. (9 declarations; Lang 2002; Bürgisser, Clausen & Shokrollahi 1997)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; Bürgisser, Clausen & Shokrollahi 1997, *Algebraic Complexity Theory*


### Characteristic Two Versus Invertible Two: Involution Splitting and Quadratics

`PaperLib.Algebra.CharP.Two` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CharP/Two.lean) · 36 public theorems · 4 definitions · 515 lines

This module bridges `TauCeti.Algebra.CharP.Two` and `TauCeti.Algebra.CharP.Invertible` to develop the algebraic dichotomy between modules over rings in which `2` is invertible and modules or domains of characteristic `2`:

1. **Complementary eigenspace decomposition when `2` is invertible**: For any linear endomorphism `τ : Module.End R M` over a ring `R` equipped with `[Invertible (2 : R)]`, the even and odd operators `Module.End.evenProj τ` (`⅟2 • (1 + τ)`) and `Module.End.oddProj τ` (`⅟2 • (1 - τ)`) sum to `1`. When `τ ^ 2 = 1`, they form orthogonal idempotents with images `ker (τ - 1)` and `ker (τ + 1)`, splitting `M` into complementary `+1`- and `-1`-eigenspaces via the explicit linear isomorphism `Module.End.involutionEigenspaceEquiv`.
2. **Unipotent collapse and non-semisimplicity in characteristic `2`**: Over a ring `R` with `[CharP R 2]`, `τ - 1 = τ + 1`, the `+1`- and `-1`-eigenspaces coincide, and `τ ^ 2 = 1` implies `(τ + 1) ^ 2 = 0`. For the coordinate-swap involution `Module.End.swapProd R` on `R × R`, the fixed submodule is the diagonal `{(x, x) : x ∈ R}`, and over any ring of characteristic `2` (`1 ≠ 0` automatically) there exists no `swapProd R`-invariant complementary submodule in `R × R` (contrasted with `ZMod 3`, where `2` is invertible and an invariant complement exists).
3. **Separable versus purely inseparable quadratics in characteristic `2`**: In a commutative ring `S` of characteristic `2` without nonzero zero divisors, `x ^ 2 = s` has at most one solution (`CharTwo.eq_of_sq_eq_of_sq_eq`), whereas for `t ≠ 0` any root `a` of `x ^ 2 + t * x = s` generates the two-element solution set `{a, a + t}` (`CharTwo.setOf_sq_add_mul_eq`), and over a field `K` solvability of `x ^ 2 + t * x = s` for `t ≠ 0` reduces to the normalized Artin–Schreier equation `y ^ 2 + y = s / t ^ 2` (`Field.exists_sq_add_mul_eq_iff`).

**Main declarations**

- `Module.End.evenProj`, `Module.End.oddProj`: even and odd linear operators `⅟2 • (1 ± τ)`.
- `Module.End.isIdempotentElem_evenProj`, `Module.End.isIdempotentElem_oddProj`, `Module.End.evenProj_mul_oddProj`, `Module.End.oddProj_mul_evenProj`: orthogonal idempotent laws when `τ ^ 2 = 1`.
- `Module.End.range_evenProj`, `Module.End.range_oddProj`: identification of the images of `evenProj τ` and `oddProj τ` with `LinearMap.ker (τ - 1)` and `LinearMap.ker (τ + 1)`.
- `Module.End.isCompl_ker_sub_one_ker_add_one`: `IsCompl (ker (τ - 1)) (ker (τ + 1))` when `2` is invertible and `τ ^ 2 = 1`.
- `Module.End.involutionEigenspaceEquiv`: explicit `R`-linear equivalence `M ≃ₗ[R] LinearMap.ker (τ - 1) × LinearMap.ker (τ + 1)`.
- `Module.End.ker_sub_one_eq_top_iff`, `Module.End.swapProd`, `Module.End.swapProd_sq`, `Module.End.mem_ker_swapProd_sub_one_iff`, `Module.End.swapProd_ne_one`: fixed-submodule criteria and coordinate-swap involution `(x, y) ↦ (y, x)` on `R × R`.
- `Module.End.exists_invariant_isCompl_swapProd_zmod_three`: positive invariant-complement witness for `swapProd (ZMod 3)`.
- `CharTwo.endo_sub_one_eq_add_one`, `CharTwo.ker_sub_one_eq_ker_add_one`, `CharTwo.add_one_sq_eq_zero`, `CharTwo.range_add_one_le_ker_sub_one`, `CharTwo.not_exists_invariant_isCompl_swapProd`: unipotent collapse of involutions and failure of invariant eigenspace complementation for `swapProd R` in characteristic `2`.
- `CharTwo.eq_of_sq_eq_of_sq_eq`, `CharTwo.ne_add_of_ne_zero`, `CharTwo.add_sq_add_mul_eq`, `CommSemiring.mul_add_eq_of_sq_add_mul_eq`, `CharTwo.setOf_sq_add_mul_eq`, `Field.exists_sq_add_mul_eq_iff`: purely inseparable and separable quadratic root structure.

**Literature-linked results**

- *theorem, close match* — Proves orthogonality and idempotence of even/odd projectors with +/-1 eigenspace ranges when 2 is invertible, failure of invariant complements for coordinate swap in characteristic 2, and quadratic root pairing in characteristic 2. (8 declarations; Lang 2002; Jacobson 1974; Scharlau 1985)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*


### Unipotence, `p`-Power Multiplicative Order, and Commuting Jordan Uniqueness

`PaperLib.Algebra.CharP.Unipotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CharP/Unipotent.lean) · 22 public theorems · 6 definitions · 470 lines

This module develops the two-way dictionary between additive unipotence (`IsNilpotent (x - 1)`) and multiplicative `p`-power order in exponential characteristic `p > 1` and prime characteristic `p`, together with coprime torsion rigidity, uniqueness of commuting coprime–unipotent multiplicative decompositions, and the characteristic-zero dual-number counterexample over `ℚ`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Units.IsCoprimeUnipotentDecomp`: commuting coprime–unipotent multiplicative decomposition `u = s * v` of a unit `u : Rˣ` at `p : ℕ`.
- `DualNumber.epsUnit`: the canonical unipotent unit `1 + DualNumber.eps` in `(DualNumber R)ˣ`.

**Main results**

- `ExpChar.sub_one_pow_expChar_pow`, `ExpChar.add_one_pow_expChar_pow`, `ExpChar.sub_one_pow_expChar_pow_eq_zero_iff`, `ExpChar.pow_expChar_pow_eq_one_of_sub_one_pow_eq_zero`, `ExpChar.isNilpotent_sub_one_iff_exists_pow_expChar_pow_eq_one`: binomial identities and `p`-power unipotence equivalence in exponential characteristic `p`.
- `Units.isNilpotent_inv_sub_one_iff`, `Commute.isNilpotent_mul_sub_one`: inversion and commuting product stability of unipotence in arbitrary associative unital rings.
- `ExpChar.eq_one_of_isNilpotent_sub_one_of_pow_eq_one`: coprime torsion rigidity of unipotents.
- `CharP.isNilpotent_unit_sub_one_iff_exists_orderOf_eq_prime_pow`: prime-power `orderOf` characterization of unipotent units in prime characteristic `p`.
- `Module.End.isNilpotent_sub_one_iff_exists_pow_expChar_pow_eq_one`, `Module.End.isNilpotent_unit_sub_one_iff_exists_orderOf_eq_prime_pow`: unconditional endomorphism transfers over a field `k`.
- `Units.IsCoprimeUnipotentDecomp.eq_of_commute`: uniqueness of commuting coprime–unipotent decompositions in exponential characteristic `p > 1`, with positive and negative witnesses on `Matrix (Fin 2) (Fin 2) (ZMod 3)`.
- `DualNumber.isNilpotent_epsUnit_sub_one`, `DualNumber.epsUnit_pow`, `DualNumber.epsUnit_pow_ne_one_rat`, `DualNumber.orderOf_epsUnit_rat`: characteristic-zero failure of `p`-power order on `DualNumber ℚ`.

**Literature-linked results**

- *theorem, close match* — Proves (x - 1)^{p^k} = x^{p^k} - 1, equivalence of unipotence and prime-power multiplicative order in characteristic p, uniqueness of commuting Jordan decompositions, and infinite order of 1 + eps over Q. (8 declarations; Humphreys 1975; Lang 2002; Jacobson 1989)

**Sources**: [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Jacobson 1989](https://openalex.org/W2327816196), *Basic algebra. II*


