# Kummer Dedekind

Area `PaperLib.NumberTheory.KummerDedekind` of DeepMind's PaperLib: 4 modules, 99 public theorems, 24 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `InessentialDivisorOre/DedekindOrePolygon` | 6 | Dedekind's Common Index Divisor Criterion, Cubic Example, and Ore's Newton Polygon Theorem |
| `InessentialDivisorOre/OreLocalLifting` | 13 | Local-Field Lifting and Matching for Ore's `Φ`-Newton Polygon Theorem |
| `InessentialDivisorOre/PhiNewtonPolygon` | 31 | `Φ`-Adic Expansions, `Φ`-Newton Polygons, Residual Polynomials, and Ore Regularity |
| `RamifiedSuppArtinInterop/RamifiedArtinBridge` | 49 | Bridge Between Ramified Prime Support and the Unramified Artin Map |

### Dedekind's Common Index Divisor Criterion, Cubic Example, and Ore's Newton Polygon Theorem

`PaperLib.NumberTheory.KummerDedekind.InessentialDivisorOre.DedekindOrePolygon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KummerDedekind/InessentialDivisorOre/DedekindOrePolygon.lean) · 6 public theorems · 2 definitions · 1,119 lines

This module proves three foundational results in algebraic number theory, building on the `Φ`-Newton polygon API in `PhiNewtonPolygon` and the local-field lifting machinery in `OreLocalLifting`:

1. **Dedekind's prime-splitting criterion and degree bound**: a rational prime `p` is a common index divisor of `K` iff some `d > 0` has more primes of `𝓞 K` above `p` of inertia degree `d` than monic irreducibles of degree `d` over `ZMod p`; in particular `p < [K : ℚ]`.
2. **Dedekind's non-monogenic cubic field**: for `K = ℚ(θ)` with minimal polynomial `X³ - X² - 2X - 8`, `2` is a common index divisor and `𝓞 K` has no power integral basis.
3. **Ore's `Φ`-Newton polygon prime ideal factorization theorem**: for `p`-regular `minpoly ℤ θ`, primes of `𝓞 K` over `p` biject with Ore triples `(φ, S, ψ)` satisfying `e = S.e` and `f = deg(φ) * deg(ψ)`.

**Main results**

- `PaperLib.NumberTheory.KummerDedekind.dedekind_commonIndexDivisor_splittingCriterion`: Dedekind–Hensel prime-splitting characterization of common index divisors.
- `PaperLib.NumberTheory.KummerDedekind.lt_finrank_of_isCommonIndexDivisor`: degree bound `p < [K : ℚ]` for any common index divisor `p`.
- `PaperLib.NumberTheory.KummerDedekind.dedekindCubic_twoIsCommonIndexDivisor`: in Dedekind's cubic field defined by `X³ - X² - 2X - 8`, `2` is a common index divisor and no power integral basis exists.
- `PaperLib.NumberTheory.KummerDedekind.exists_dedekindCubic_nonmonogenic`: existence of a cubic number field with common index divisor `2` and non-monogenic ring of integers.
- `PaperLib.NumberTheory.KummerDedekind.ore_pRegularNewtonPolygon_primeFactorization`: Ore's `Φ`-Newton polygon prime ideal factorization bijection and degree identity for `p`-regular minimal polynomials.
- `PaperLib.NumberTheory.KummerDedekind.example_ore_twoRegular_quadratic`: concrete `2`-regular Eisenstein quadratic illustration `X² + 2`.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Local-Field Lifting and Matching for Ore's `Φ`-Newton Polygon Theorem

`PaperLib.NumberTheory.KummerDedekind.InessentialDivisorOre.OreLocalLifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KummerDedekind/InessentialDivisorOre/OreLocalLifting.lean) · 13 public theorems · 5 definitions · 1,007 lines

Flags: 1 formalization caveat

This module provides the Dedekind-domain ideal valuation API and the nonarchimedean local-field lifting machinery underlying the surjectivity and uniqueness steps of Ore's prime ideal factorization theorem, proved entirely under standard Lean axioms.

**Main definitions**

- `PaperLib.NumberTheory.RamanujanOreDumas.liftMonicInt`: canonical monic integer lift of a polynomial in `(ZMod p)[X]`.
- `PaperLib.NumberTheory.RamanujanOreDumas.idealVal`: prime-ideal valuation multiplicity of an element in a Dedekind domain.

**Main results**

- `PaperLib.NumberTheory.RamanujanOreDumas.liftMonicInt_monic`, `PaperLib.NumberTheory.RamanujanOreDumas.liftMonicInt_map`, `PaperLib.NumberTheory.RamanujanOreDumas.aeval_add_taylor`: polynomial lifts and Taylor expansion.
- `PaperLib.NumberTheory.RamanujanOreDumas.mem_prime_pow_iff_le_idealVal`, `PaperLib.NumberTheory.RamanujanOreDumas.idealVal_mul`, `PaperLib.NumberTheory.RamanujanOreDumas.idealVal_pow`, `PaperLib.NumberTheory.RamanujanOreDumas.span_sup_prime_pow_succ_of_idealVal_eq`, `PaperLib.NumberTheory.RamanujanOreDumas.exists_mem_notMem_sq`, `PaperLib.NumberTheory.RamanujanOreDumas.primeOver_basic`: Dedekind-domain ideal valuation API.
- `PaperLib.NumberTheory.RamanujanOreDumas.ore_residue_field_data`, `PaperLib.NumberTheory.RamanujanOreDumas.ore_splits_rootsO`, `PaperLib.NumberTheory.RamanujanOreDumas.ore_local_root_exists`, `PaperLib.NumberTheory.RamanujanOreDumas.ore_match_factor_of_local_root`: residue-field data, splitting over finite `p`-adic extensions, local root extraction, and Ore-triple matching.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [Montes & Nart 1992](https://doi.org/10.1016/0021-8693(92)90071-s), *On a theorem of Ore*; [Guàrdia, Montes & Nart 2012](https://doi.org/10.1090/s0002-9947-2011-05442-5), *Newton polygons of higher order in algebraic number theory*


### `Φ`-Adic Expansions, `Φ`-Newton Polygons, Residual Polynomials, and Ore Regularity

`PaperLib.NumberTheory.KummerDedekind.InessentialDivisorOre.PhiNewtonPolygon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KummerDedekind/InessentialDivisorOre/PhiNewtonPolygon.lean) · 31 public theorems · 16 definitions · 843 lines

Flags: 2 formalization caveats

This module develops the combinatorial and valuation-theoretic framework of Ore's `Φ`-Newton polygon method for polynomials `f ∈ ℤ[X]` at a rational prime `p`, proved entirely under standard Lean axioms.

**Main definitions**

- `PaperLib.NumberTheory.RamanujanOreDumas.phiAdicCoeff`: canonical `Φ`-adic expansion coefficients `a_j` in `f = ∑_j a_j Φ^j` with `deg(a_j) < deg(Φ)`.
- `PaperLib.NumberTheory.RamanujanOreDumas.gaussPadicValNat`, `PaperLib.NumberTheory.RamanujanOreDumas.gaussPadicVal`, `PaperLib.NumberTheory.RamanujanOreDumas.divPowPrime`: Gauss `p`-adic valuation and coefficientwise division by `p^m` on `ℤ[X]`.
- `PaperLib.NumberTheory.RamanujanOreDumas.phiNewtonPolygon`, `PaperLib.NumberTheory.RamanujanOreDumas.PhiNewtonSide`, `PaperLib.NumberTheory.RamanujanOreDumas.phiResidualPoly`: the `Φ`-Newton polygon as a lower convex envelope, its negative-slope sides, and their residual polynomials.
- `PaperLib.NumberTheory.RamanujanOreDumas.IsPhiRegular`, `PaperLib.NumberTheory.RamanujanOreDumas.IsPRegular`, `PaperLib.NumberTheory.RamanujanOreDumas.OreFactorTriple`: `Φ`-regularity, `p`-regularity, and Ore factorization triples.

**Main results**

- `PaperLib.NumberTheory.RamanujanOreDumas.sum_phiAdicCoeff_mul_pow`: canonical `Φ`-adic expansion identity.
- `PaperLib.NumberTheory.RamanujanOreDumas.phiResidualPoly_natDegree` and `PaperLib.NumberTheory.RamanujanOreDumas.phiNewtonSide_supporting_line`: degree, endpoint integrality, and supporting-line characterization of negative-slope sides.
- `PaperLib.NumberTheory.RamanujanOreDumas.sum_phiNewtonSide_length_eq_multiplicity`: exact multiplicity sum `∑_S S.deg * S.e = v_φ(f mod p)`.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Montes & Nart 1992](https://doi.org/10.1016/0021-8693(92)90071-s), *On a theorem of Ore*; [Guàrdia, Montes & Nart 2012](https://doi.org/10.1090/s0002-9947-2011-05442-5), *Newton polygons of higher order in algebraic number theory*


### Bridge Between Ramified Prime Support and the Unramified Artin Map

`PaperLib.NumberTheory.KummerDedekind.RamifiedSuppArtinInterop.RamifiedArtinBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KummerDedekind/RamifiedSuppArtinInterop/RamifiedArtinBridge.lean) · 49 public theorems · 1 definitions · 1,054 lines

This module unifies the relative discriminant ramified-prime support `TauCeti.NumberField.ramifiedSupport` (`TauCeti.NumberTheory.NumberField.Discriminant.RamifiedSupport.Basic`) with the ideal-theoretic Artin reciprocity homomorphism away from the ramified locus `TauCeti.NumberFieldArithmetic.artinHomAwayRamifiedSupport` (`TauCeti.NumberTheory.NumberField.Discriminant.ArtinMap`) and the unrestricted unramified Artin homomorphism `TauCeti.NumberFieldArithmetic.unramifiedArtinHom` (`TauCeti.NumberTheory.NumberField.Ideal.UnramifiedArtinMap`), under standard Lean axioms.

**Main definitions**

- `PaperLib.NumberTheory.RamifiedArtinUnitLogInterop.primeAway`: wraps a finite place outside a finite set `S` as an element of `idealsAway K S`.

**Main results**

- `PaperLib.NumberTheory.RamifiedArtinUnitLogInterop.ramifiedSupport_self_empty_simp`: for the identity extension `K / K`, `ramifiedSupport K K = ∅`, `idealsAway K (ramifiedSupport K K) = ⊤`, and `artinHomAwayRamifiedSupport` is identically `1`.
- `PaperLib.NumberTheory.RamifiedArtinUnitLogInterop.notMem_ramifiedSupport_unramifiedFrobenius`: for an abelian Galois extension `L / K` and `v ∉ ramifiedSupport K L`, every prime above `v` is unramified, and there exist a prime `Q` above `v` and a unique Frobenius `σ : L ≃ₐ[K] L` matching `artinHomAwayRamifiedSupport`.
- `PaperLib.NumberTheory.RamifiedArtinUnitLogInterop.artinHomAwayRamifiedSupport_primeProd_simp`: multiplicativity of `artinHomAwayRamifiedSupport` on finite prime-power products coprime to `ramifiedSupport K L`.
- Principal-unit triviality, principal-prime Frobenius evaluation, tower compatibility, everywhere-unramified specialization, and rational-base Kummer–Dedekind unramifiedness criteria.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


