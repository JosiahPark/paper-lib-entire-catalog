# Class Field Theory

Area `PaperLib.NumberTheory.ClassFieldTheory` of DeepMind's PaperLib: 30 modules, 1,164 public theorems, 262 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AmbiguousClassFormula` | 11 | Chevalley's Ambiguous Class Number Formula and the 2-Rank Formula |
| `ArtinReciprocityMap` | 11 | The Classical Ray-Class Artin Reciprocity Law |
| `ColumnSum` | 26 | Cocycle Column Sums and the Degree Minus-Two Tate Cup-Product Formula |
| `CubicArtinClosure` | 8 | S₃ Galois Closure and Discriminant Structure for Cubic Fields of Negative Discriminant |
| `CubicDiscriminantConductor` | 2 | Discriminant, Conductor, and Hecke-Zeta Relations in Cubic `S₃` Closures |
| `CubicDivisorBridge` | 2 | Euler-Factor and Divisor-Sum Bridge in Cubic `S₃` Closures |
| `CubicEulerFactors` | 2 | Local Euler Factor and Ramification Match for S₃ Extensions |
| `FundamentalExtension` | 65 | Fundamental Weil Extensions and Reciprocity in Class Formations |
| `GlobalBrauerAdmissibility/SchurIndex` | 24 | Schur Index and Albert--Brauer Subfield Embedding over Arbitrary Fields |
| `GlobalHecke/GaloisCohomology/GmaCongruenceLattice` | 19 | Conjugate-Self-Dual O-GMAs and Hecke Congruence Lattices |
| `GlobalHecke/Global/CmGoodReduction` | 24 | Serre-Tate Good Reduction Criterion for Elliptic Curves with Complex Multiplication |
| `GlobalHecke/Global/WeberRayClass` | 27 | Weber Ray Class Fields, Artin Character Reciprocity, and Conductor-Discriminant Compatibility |
| `LocalKroneckerWeber` | 22 | The Local Kronecker–Weber Theorem over `ℚ_[p]` |
| `PrincipalIdealTheorem` | 43 | Second Hilbert Class Fields and the Principal Ideal Theorem |
| `QuadraticAmbiguousIdeals` | 23 | Ambiguous Fractional Ideals and Hilbert 90 for Quadratic Extensions |
| `RelativeWeilGroup` | 65 | Relative Local Weil Groups and Norm–Transfer Duality |
| `ShafarevichTower` | 28 | Abelianized Galois Towers and Shafarevich's Theorem in Class Formations |
| `TateGaloisSymbol/CupSteinberg` | 71 | Twisted Roots of Unity and Tate's Cup-Product Steinberg Theorem |
| `TateGaloisSymbol/GaloisSymbolInjectivity` | 57 | Local Surjectivity, Global Kernel Reduction, and Rational Bijectivity of Tate's Galois Symbol |
| `TateGaloisSymbol/GaloisSymbolMap` | 71 | Twisted Roots-of-Unity Tensor Squares and Tate's Galois Symbol |
| `TateGaloisSymbol/KummerCoboundary` | 79 | Continuous Kummer Connecting Coboundary and Hilbert's Theorem 90 |
| `TateGaloisSymbol/LocalGlobalBrauer` | 70 | Global $n$-Torsion Brauer Exactness, Omitted-Place Realization, and Kummer Reciprocity |
| `TateGaloisSymbol/LocalSymbolImage` | 73 | Tate's Local Galois Symbol on $K_2^{\mathrm{M}}/n$: Surjectivity and Real Bijectivity |
| `TateGaloisSymbol/MilnorFiltration` | 46 | Rational Archimedean Sign, Tame Residue Homomorphisms, and Milnor's Euclidean Filtration |
| `TateGaloisSymbol/MilnorSymbolMod` | 76 | Functoriality, Mod-$m$ Quotients, and Finite-Field Vanishing for $K_2^{\mathrm{M}}$ |
| `TateGaloisSymbol/RationalSymbolBijection` | 25 | Dyadic-Omitted Rational $H^2$ Coordinates and Upper-Triangular Generator Diagonalization |
| `TateGaloisSymbol/RationalSymbolIso` | 28 | Tate--Gauss--Milnor Determination of $K_2^{\mathrm{M}}(\mathbb{Q})$ and Mod-$2$ Structure |
| `TateGaloisSymbol/SymbolSynthesis` | 78 | Tate's Continuous Galois Symbol on Milnor $K_2$ and Local Tame Compatibility |
| `TateGaloisSymbol/TameCompatibility` | 58 | Local Tame Compatibility of the Galois Symbol Away from `p` |
| `UnramifiedClosure` | 30 | Archimedean Unramifiedness of Normal Closures and Narrow Class Extension |

### Chevalley's Ambiguous Class Number Formula and the 2-Rank Formula

`PaperLib.NumberTheory.ClassFieldTheory.AmbiguousClassFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/AmbiguousClassFormula.lean) · 11 public theorems · 9 definitions · 1,457 lines

For a quadratic extension `K / k` of number fields whose base field `k` has odd class number, this module proves Chevalley's ambiguous class number formula and deduces the quadratic 2-rank formula under standard Lean axioms.

**Main definitions**

- `NumberField.ramifiedPlaceCount`: the number `t` of finite and infinite places of `k` that ramify in `K`.
- `NumberField.normUnitsSubgroup`: the subgroup `E_k ∩ N_{K/k}(Kˣ)` of units of `𝓞 k` that are field norms from `Kˣ`.
- `NumberField.ambiguousClassSubgroup`: the subgroup `Cl(K)^G` of ideal classes fixed by every `k`-automorphism of `K`.

**Main results**

- `NumberField.one_le_ramifiedPlaceCount_of_quadratic_of_odd_classNumber`: at least one place ramifies in `K / k`.
- `NumberField.ambiguousClassGroup_card_mul_index_normUnits_eq`: Chevalley's ambiguous class number formula `|Cl(K)^G| * [E_k : E_k ∩ N_{K/k}(Kˣ)] = h(k) * 2 ^ (t - 1)`.
- `NumberField.ambiguousClassSubgroupMulEquiv`: structural decomposition `Cl(k) × Cl(K)[2] ≃* Cl(K)^G`.
- `NumberField.ambiguousClassGroup_card_eq_classNumber_mul_two_pow_twoRank`: `|Cl(K)^G| = h(k) * 2 ^ twoRank (𝓞 K)`.
- `NumberField.two_pow_twoRank_mul_index_normUnits_eq_two_pow_of_quadratic`: `2 ^ twoRank (𝓞 K) * [E_k : E_k ∩ N_{K/k}(Kˣ)] = 2 ^ (t - 1)`.
- `NumberField.twoRank_eq_sub_one_sub_of_quadratic`: `twoRank (𝓞 K) = t - 1 - e` when the unit norm index is `2 ^ e`.

**Literature-linked results**

- *theorem, exact match* — Count of ramified places, norm-unit subgroup, and Galois-invariant ambiguous ideal class subgroup. (4 declarations; Gras 2003; Narkiewicz 2004; Cox 2013)
- *theorem, exact match* — Chevalley ambiguous class number formula and exact 2-rank formula for quadratic number fields. (6 declarations; Gras 2003; Narkiewicz 2004; Cox 2013)

**Sources**: [Gras 2003](https://doi.org/10.1007/978-3-662-11323-3), *Class Field Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*


### The Classical Ray-Class Artin Reciprocity Law

`PaperLib.NumberTheory.ClassFieldTheory.ArtinReciprocityMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/ArtinReciprocityMap.lean) · 11 public theorems · 2 definitions · 229 lines

This module formulates the classical ideal-theoretic Artin reciprocity law for an extension `K / k` of number fields at a modulus `𝔪` (`NumberField.HasArtinReciprocityForModulus`) and the weak Artin reciprocity property asserting the existence of an admissible modulus satisfying reciprocity (`NumberField.HasWeakArtinReciprocity`), together with their basic functorial properties and the bridge to the ray-class Artin map `TauCeti.ClassFieldTheory.rayClassArtinMap`.

**Main definitions**

- `NumberField.HasArtinReciprocityForModulus`: existence of a subgroup `H` of the ray class group `Cl_𝔪` and a group isomorphism `Cl_𝔪 ⧸ H ≃* Gal(K / k)` sending the class of each prime ideal `𝔭` coprime to `𝔪` to an arithmetic Frobenius element at every prime `Q` above `𝔭`.
- `NumberField.HasWeakArtinReciprocity`: existence of an admissible modulus `𝔪` for `K / k` satisfying `HasArtinReciprocityForModulus k K 𝔪`.

**Main results**

- `NumberField.hasArtinReciprocityForModulus_iff_exists_surjective`: equivalence with the existence of a surjective homomorphism `Cl_𝔪 →* Gal(K / k)` sending prime ideals to arithmetic Frobenii.
- `NumberField.HasArtinReciprocityForModulus.of_dvd`: inflation from a modulus `𝔪` to any multiple `𝔫` with `𝔪 ∣ 𝔫`.
- `NumberField.HasArtinReciprocityForModulus.isMulCommutative` and `NumberField.HasArtinReciprocityForModulus.isAbelianGalois`: Artin reciprocity at any modulus forces the Galois group to be abelian.
- `NumberField.HasArtinReciprocityForModulus.tower_bot`: restriction to Galois subextensions.
- `NumberField.HasArtinReciprocityForModulus.self`: the trivial extension `k / k` satisfies Artin reciprocity at every modulus.
- `NumberField.hasArtinReciprocityForModulus_of_isAdmissibleModulus`: every admissible modulus of an abelian extension satisfies `HasArtinReciprocityForModulus`.
- `NumberField.hasWeakArtinReciprocity_of_isAbelianGalois`: every finite abelian extension of number fields satisfies `HasWeakArtinReciprocity`.
- `NumberField.exists_admissibleModulus_dvd_and_hasArtinReciprocity`: every modulus divides an admissible modulus satisfying Artin reciprocity.

**Literature-linked results**

- *theorem, exact match* — Predicates asserting ideal-theoretic Artin reciprocity for a modulus and weak Artin reciprocity. (2 declarations; Neukirch 1999; Janusz 1995; Cox 2013)
- *theorem, exact match* — Equivalence of abelian Galois extensions with Artin reciprocity for admissible defining moduli. (7 declarations; Neukirch 1999; Janusz 1995; Lang 1994)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Janusz 1995](https://doi.org/10.1090/gsm/007), *Algebraic Number Fields*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*


### Cocycle Column Sums and the Degree Minus-Two Tate Cup-Product Formula

`PaperLib.NumberTheory.ClassFieldTheory.ColumnSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/ColumnSum.lean) · 26 public theorems · 7 definitions · 609 lines

This module develops the column-sum calculus of inhomogeneous `2`-cocycles of finite groups, descends column sums modulo norms to an additive homomorphism on `H²(G, A)`, proves the degree `-2` Tate cup-product column-sum formula via dimension shifting along the augmentation and splitting-module short exact sequences, and deduces the column-sum evaluation formula for Nakayama's degree `-2` isomorphism in any class formation together with `[Nontrivial]` positive and negative witnesses at the real archimedean place of `ℚ`.

**Main declarations**

- `groupCohomology.cocycleColumnSum`: column sum `∑ γ : G, f (γ, g)` of a two-cochain `f` at `g`.
- `groupCohomology.cocycleColumnSumInvariant`: the column sum of a `2`-cocycle `c : cocycles₂ A`, bundled in the invariant submodule `A.ρ.invariants`.
- `groupCohomology.cocycleColumnSumAbelianizationHom`: the additive homomorphism from `Additive (Abelianization G)` to the norm quotient induced by `cocycleColumnSumInvariant`.
- `groupCohomology.columnSumHom`: the descended additive homomorphism from `H2 A` to homomorphisms from `Additive (Abelianization G)` into `A.ρ.invariants ⧸ (range A.ρ.norm)`.
- `groupCohomology.cup_neg_two_eq_H0π_cocycleColumnSum` and `groupCohomology.H0IsoNormQuotient_cup_neg_two`: the degree `-2` Tate cup product of the Artin–Tate sign-normalized class of `Abelianization.of g` with `H2π A c` equals the class of `cocycleColumnSumInvariant A c g`.
- `TauCeti.ClassFieldTheory.ClassFormation.nakayamaNegTwo_of_eq_cocycleColumnSum`: Nakayama's degree `-2` isomorphism evaluates on `Abelianization.of g` to the norm-quotient class of the column sum of any `2`-cocycle representing `cf.fundamentalClass L`.
- `TauCeti.ClassFieldTheory.ClassFormation.nakayamaNegTwo_eq_columnSumHom` and `TauCeti.ClassFieldTheory.ClassFormation.columnSumHom_fundamentalClass_ne_zero`: compatibility of `cf.nakayamaNegTwo L` with `groupCohomology.columnSumHom` on `cf.fundamentalClass L` and nonvanishing whenever `Abelianization L.Gal` is nontrivial.
- `TauCeti.ClassFieldTheory.columnSumHom_realLayer_fundamentalClass_ne_zero` and `TauCeti.ClassFieldTheory.columnSumHom_realLayer_zero`: domain-authentic `[Nontrivial]` positive and negative witnesses for `groupCohomology.columnSumHom` on the quadratic real layer over `ℚ_∞ = ℝ`.

**Literature-linked results**

- *theorem, exact match* — Explicit 2-cocycle column-sum maps realizing cup product with the fundamental class in Tate cohomology H^{-2}. (4 declarations; Neukirch 1999; Neukirch, Schmidt & Wingberg 2008; Serre 1979)
- *theorem, exact match* — Identification of the degree-(-2) Nakayama map with the cocycle column sum and real-place fundamental class witness. (5 declarations; Neukirch 1999; Neukirch, Schmidt & Wingberg 2008; Serre 1979)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*


### S₃ Galois Closure and Discriminant Structure for Cubic Fields of Negative Discriminant

`PaperLib.NumberTheory.ClassFieldTheory.CubicArtinClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/CubicArtinClosure.lean) · 8 public theorems · 1 definitions · 483 lines

Let `K / ℚ` be a cubic number field with `NumberField.discr K < 0`. Its Galois closure `L / ℚ` cannot have order `3` because every Galois number field of odd degree over `ℚ` is totally real, so `Gal(L / ℚ) ≃ S₃`, containing a unique imaginary quadratic discriminant subfield `F ⊆ L` with `discr K = discr F * m ^ 2` (`m ≥ 1`) and a faithful cubic Artin character `ψ` of `F`.

**Main definitions**

- `PaperLib.NumberField.galEquivPerm3`: isomorphism `Gal(P.SplittingField / ℚ) ≃* Equiv.Perm (Fin 3)`.

**Main results**

- `PaperLib.NumberField.dedekindZetaCoeff_eq_of_algEquiv`: `ℚ`-isomorphic number fields share the same Dedekind zeta coefficients.
- `PaperLib.NumberField.card_gal_splittingField_cubic`, `PaperLib.NumberField.mem_fixingSubgroup_discrField_iff`: `S₃` Galois closure structure and characterization of the alternating fixing subgroup.
- `PaperLib.NumberField.cubic_discrField_properties`, `PaperLib.NumberField.cubic_discr_eq_discrField_mul_sq`: imaginary quadratic discriminant subfield `F` and discriminant index factorization `discr K = discr F * m ^ 2`.
- `PaperLib.NumberField.exists_cubic_galoisChar`, `PaperLib.NumberField.isAbelianGalois_of_card_three`, `PaperLib.NumberField.primitiveArtinCharacter_cubic_props`: faithful cubic Galois and induced primitive Artin ray-class characters.

**Literature-linked results**

- *theorem, exact match* — Identification of the Galois group of the normal closure of a non-Galois cubic field with S_3. (1 declaration; Davenport & Heilbronn 1971; Cohen & Morra 2010; Cohen 1993)
- *theorem, exact match* — Quadratic resolvent discriminant relation D_K = D_k f^2 and primitive order-3 Artin character over the resolvent. (6 declarations; Davenport & Heilbronn 1971; Davenport & Heilbronn 1969; Cohen & Morra 2010; Cohen 1993)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Davenport & Heilbronn 1971](https://doi.org/10.1098/rspa.1971.0075), *On the density of discriminants of cubic fields. II*; [Cohen & Morra 2010](https://doi.org/10.1016/j.jalgebra.2010.08.027), *Counting cubic extensions with given quadratic resolvent*; [Davenport & Heilbronn 1969](https://doi.org/10.1112/blms/1.3.345), *On the Density of Discriminants of Cubic Fields*


### Discriminant, Conductor, and Hecke-Zeta Relations in Cubic `S₃` Closures

`PaperLib.NumberTheory.ClassFieldTheory.CubicDiscriminantConductor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/CubicDiscriminantConductor.lean) · 2 public theorems · 0 definitions · 1,474 lines

This module proves the arithmetic bridge connecting an `S₃` Galois closure `L / ℚ` of a non-Galois cubic field `K₁ = L^H` (`[K₁ : ℚ] = 3`) and the quadratic subfield `F = L^{A₃}` (`ψ₀ : Gal(L / F) →* ℂˣ`, `ψ = primitiveArtinCharacter F L ψ₀`) to the global relative discriminant and conductor factorization required for weight-one dihedral modular form modularity.

**Main results**

- `PaperLib.NumberField.absNorm_relDiscr_cubicClosure_eq_absNorm_discr`: `Ideal.absNorm (TauCeti.relDiscr (𝓞 K₁) (𝓞 L)) = (NumberField.discr F).natAbs`.
- `PaperLib.NumberField.absNorm_discr_cubic_eq_discrField_mul_absNorm_conductor`: `(NumberField.discr K₁).natAbs =` ` (NumberField.discr F).natAbs * Ideal.absNorm ψ.conductor.finitePart`.

**Literature-linked results**

- *theorem, exact match* — Hasse conductor-discriminant identity relating the discriminant of a cubic field to its resolvent and conductor. (2 declarations; Davenport & Heilbronn 1971; Cohen & Morra 2010; Neukirch 1999)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Davenport & Heilbronn 1971](https://doi.org/10.1098/rspa.1971.0075), *On the density of discriminants of cubic fields. II*; [Cohen & Morra 2010](https://doi.org/10.1016/j.jalgebra.2010.08.027), *Counting cubic extensions with given quadratic resolvent*


### Euler-Factor and Divisor-Sum Bridge in Cubic `S₃` Closures

`PaperLib.NumberTheory.ClassFieldTheory.CubicDivisorBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/CubicDivisorBridge.lean) · 2 public theorems · 1 definitions · 820 lines

This module turns the local Euler-factor identities and ramification dichotomies of `CubicEulerFactors` into the global divisor-sum identity `dedekindZetaCoeff K₁ n = ∑ d ∣ n, normCoeff F ψ d` (`n ≥ 1`), together with the integrality, self-duality, integer-triviality, and conjugate-conductor support properties of the primitive cubic Artin character `ψ` of `F = L^{A₃}` needed for weight-one modular forms.

**Main results**

- `PaperLib.NumberField.dedekindZetaCoeff_eq_sum_divisors_normCoeff_cubic`: for all `n ≥ 1`, `(TauCeti.dedekindZetaCoeff K₁ n : ℂ) = ∑ d ∈ n.divisors, TauCeti.normCoeff F ... d`.
- `PaperLib.NumberField.cubic_artin_character_rayClass_props`: establishes `ψ.character ^ 2 ≠ 1`, triviality of the finite part on `ℤ`, conjugate-prime conductor support, and self-dual `normCoeff` values for `ψ`.

**Literature-linked results**

- *theorem, exact match* — Dirichlet-convolution formula for Dedekind zeta coefficients of cubic fields via the associated ray-class character. (2 declarations; Davenport & Heilbronn 1971; Cohen & Morra 2010; Neukirch 1999)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Davenport & Heilbronn 1971](https://doi.org/10.1098/rspa.1971.0075), *On the density of discriminants of cubic fields. II*; [Cohen & Morra 2010](https://doi.org/10.1016/j.jalgebra.2010.08.027), *Counting cubic extensions with given quadratic resolvent*


### Local Euler Factor and Ramification Match for S₃ Extensions

`PaperLib.NumberTheory.ClassFieldTheory.CubicEulerFactors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/CubicEulerFactors.lean) · 2 public theorems · 2 definitions · 1,231 lines

Given an `S₃` Galois extension `L / ℚ`, an index-`3` quadratic fixed field `F = L^{A₃}`, a cubic fixed field `K₁ = L^H` (for an order-`2` subgroup `H`), and a faithful cubic character `ψ₀` of `Gal(L / F)` inducing the primitive ray-class character `ψ`, this module proves the local Euler factor identity `Z_{K₁, p}(s) = (1 - p^{-s})⁻¹ L_p(ψ, s)` together with the dichotomy at every rational prime `p`: either all primes of `F` above `p` lie outside `ψ.conductor.support` and `ψ.toMultiplicativeIdealWeight (p 𝓞_F) = 1`, or all primes of `F` above `p` divide `ψ.conductor.finitePart`.

**Main results**

- `PaperLib.NumberField.ratPrime_absNorm_eq`: absolute norm of a nonzero prime ideal of `𝓞 ℚ`.
- `PaperLib.NumberField.local_eulerFactor_and_ramification_at_ratPrime`: prime-by-prime local Euler-factor identity and conductor support dichotomy.

**Literature-linked results**

- *theorem, exact match* — Matching of local Euler factors and ramification types of cubic Dedekind zeta functions at rational primes. (2 declarations; Davenport & Heilbronn 1971; Davenport & Heilbronn 1969; Cohen 1993)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Marcus 1977](https://doi.org/10.1007/978-1-4684-9356-6), *Number Fields*; [Davenport & Heilbronn 1971](https://doi.org/10.1098/rspa.1971.0075), *On the density of discriminants of cubic fields. II*; [Davenport & Heilbronn 1969](https://doi.org/10.1112/blms/1.3.345), *On the Density of Discriminants of Cubic Fields*


### Fundamental Weil Extensions and Reciprocity in Class Formations

`PaperLib.NumberTheory.ClassFieldTheory.FundamentalExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/FundamentalExtension.lean) · 65 public theorems · 17 definitions · 998 lines

This module constructs and characterizes fundamental Weil extensions of finite normal layers in class formations, develops group-theoretic transfer on finite-quotient abelian-kernel extensions, establishes the Weil transfer and reciprocity isomorphisms `Abelianization E ≃* M_F` lifting the Artin map, proves the commutator–norm-kernel identity and abelianization exact sequence, proves the splitting criterion `Nonempty S.Splitting ↔ L.degree = 1 ↔ L.top = L.ground`, and exhibits domain-authentic `[Nontrivial]` witnesses at the real archimedean place of `ℚ`.

**Main declarations**

- `TauCeti.ClassFieldTheory.exists_eq_inl_mul_of_rightHom_eq`, `extensionTransfer`, `extensionTransfer_restrict_conj`: left-kernel decomposition in group extensions, transfer `E →* M` on finite-quotient abelian-kernel extensions, and conjugation equivariance on normal subgroups.
- `TauCeti.ClassFieldTheory.ClassFormation.IsWeilExtension`, `fundamentalWeilExtension`, `isWeilExtension_subgroupRestriction`, `extensionTransfer_subgroupRestriction_coe`.
- `TauCeti.ClassFieldTheory.ClassFormation.IsWeilExtension.weilTransferEquiv`, `weilReciprocityEquiv`, `inl_mem_commutator_iff`, `exact_quotientKerNorm_abelianization`, `nonempty_splitting_iff_degree_eq_one`, `nonempty_splitting_iff_top_eq_ground`.
- `TauCeti.ClassFieldTheory.nonempty_splitting_trivialRealWeilExtension`, `not_nonempty_splitting_quadraticRealWeilExtension`, `not_isWeilExtension_trivialQuadraticReal`.

**Literature-linked results**

- *theorem, exact match* — Group-extension transfer, 2-cocycle factor sets, Weil group extensions, and the fundamental Weil group of a class formation. (5 declarations; Weil 1951; Neukirch, Schmidt & Wingberg 2008; Neukirch 1999)
- *theorem, exact match* — Splitting criterion for fundamental Weil extensions and non-splitting witness for the real Weil group W_R. (6 declarations; Weil 1951; Neukirch, Schmidt & Wingberg 2008; Neukirch 1999)

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Gras 2003](https://doi.org/10.1007/978-3-662-11323-3), *Class Field Theory*; [Weil 1951](https://doi.org/10.2969/jmsj/00310001), *Sur la Théorie du Corps de Classes*


### Schur Index and Albert--Brauer Subfield Embedding over Arbitrary Fields

`PaperLib.NumberTheory.ClassFieldTheory.GlobalBrauerAdmissibility.SchurIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/GlobalBrauerAdmissibility/SchurIndex.lean) · 24 public theorems · 1 definitions · 703 lines

This module develops the Schur index of central simple algebras and Brauer classes over arbitrary fields, establishes index reduction and splitting-field degree divisibility, and proves the Albert--Brauer subfield embedding theorem, the maximal subfield criterion, and the crossed-product division criterion:

1. **Schur index of central simple algebras and Brauer classes** (`PaperLib.BrauerGroup.index`): opposite-algebra invariance, separable splitting fields of degree `index`, well-defined descent of the central simple algebra Schur index along Brauer equivalence, evaluation on central division algebras, positivity, triviality characterization (`index x = 1 ↔ x = 1`), inversion invariance, and divisibility under scalar extension.
2. **Index reduction and Albert--Brauer subfield embedding**: `PaperLib.Algebra.index_dvd_finrank_mul_index_baseChange` and `PaperLib.BrauerGroup.index_dvd_finrank_mul_index_baseChange`, splitting-field degree divisibility, the Albert--Brauer subfield embedding theorem `PaperLib.Algebra.nonempty_algHom_centralDivisionRing_iff`, the maximal subfield criterion `PaperLib.Algebra.exists_algHom_and_finrank_eq_deg_iff`, the crossed-product division criterion `PaperLib.CrossedProduct.forall_isUnit_of_ne_zero_iff_index_eq_finrank`, and the active witness `PaperLib.BrauerGroup.index_mk_real_quaternion` on `ℍ[ℝ]`.

**Main definitions**

- `PaperLib.BrauerGroup.index`: the Schur index of a Brauer class `x : BrauerGroup K`.

**Main results**

- `PaperLib.BrauerGroup.index_eq_of_isBrauerEquivalent`, `PaperLib.BrauerGroup.index_def`, `PaperLib.BrauerGroup.index_mk`, `PaperLib.BrauerGroup.index_eq_deg_of_mk_eq_mk_divisionRing`, `PaperLib.BrauerGroup.index_pos`, `PaperLib.BrauerGroup.index_ne_zero`, `PaperLib.BrauerGroup.index_one`, `PaperLib.BrauerGroup.index_eq_one_iff`, `PaperLib.BrauerGroup.index_inv`: core algebraic API for the Schur index on `BrauerGroup K`.
- `PaperLib.Algebra.index_mulOpposite`: opposite-algebra invariance of the Schur index.
- `PaperLib.Algebra.exists_isSplittingField_isSeparable_finrank_eq_index`, `PaperLib.BrauerGroup.exists_isSplittingField_isSeparable_finrank_eq_index`, `PaperLib.BrauerGroup.exists_isSeparable_finrank_eq_index_and_baseChange_eq_one`: existence of a finite separable splitting field of degree equal to the Schur index.
- `PaperLib.Algebra.index_baseChange_dvd`, `PaperLib.BrauerGroup.index_baseChange_dvd`: scalar extension divides the Schur index.
- `PaperLib.Algebra.index_dvd_finrank_mul_index_baseChange`, `PaperLib.BrauerGroup.index_dvd_finrank_mul_index_baseChange`, `PaperLib.Algebra.index_dvd_finrank_of_isSplittingField`, `PaperLib.BrauerGroup.index_dvd_finrank_of_baseChange_eq_one`: index reduction and splitting-field degree divisibility.
- `PaperLib.Algebra.nonempty_algHom_centralDivisionRing_iff`, `PaperLib.Algebra.exists_algHom_and_finrank_eq_deg_iff`: Albert--Brauer subfield embedding theorem and maximal subfield criterion for central division algebras.
- `PaperLib.Algebra.forall_isUnit_of_ne_zero_iff_index_eq_deg`, `PaperLib.CrossedProduct.forall_isUnit_of_ne_zero_iff_index_eq_finrank`: division-ring criteria for central simple algebras and crossed-product algebras in terms of the Schur index.
- `PaperLib.BrauerGroup.index_mk_real_quaternion`: active nontrivial witness on `ℍ[ℝ]`.

**Literature-linked results**

- *theorem, exact match* — Fundamental properties of the Schur index: separable splitting fields of degree ind(A), index reduction inequalities, maximal-subfield embedding criteria, and criterion for a crossed product to be a division ring. (6 declarations; Gille & Szamuely 2006; Saltman 1999; Schacher 1968)

**Sources**: [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*; [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Saltman 1999](https://doi.org/10.1090/cbms/094), *Lectures on Division Algebras*; [Schacher 1968](https://doi.org/10.1016/0021-8693(68)90015-x), *Subfields of division rings, I*


### Conjugate-Self-Dual O-GMAs and Hecke Congruence Lattices

`PaperLib.NumberTheory.ClassFieldTheory.GlobalHecke.GaloisCohomology.GmaCongruenceLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/GlobalHecke/GaloisCohomology/GmaCongruenceLattice.lean) · 19 public theorems · 38 definitions · 1,003 lines

Faithful conjugate-self-dual DVR-GMAs, reduced off-diagonal ideals and cycle-telescoping length bounds, DVR Matlis double-dual injectivity, residual diagonal representations, Hecke-stable congruence lattices, and 3-adic ground evaluations with sharpness counterexamples.

**Public declarations** (extracted from source; the module docstring lists none)

`DirectSumIdx`, `DirectSumSpace`, `FaithfulGma`, `CsdFaithfulGma`, `directSumEmb`, `directSumLattice`, `blockIncl`, `subalgebra`, `Elem`, `idem`, `singleBlock`, `antiInv`, `antiInv_mul`, `antiInv_antiInv`, `CsdGmaRep`, `FaithfulGma.pairIdeal`, `FaithfulGma.totalReducibilityIdeal`, `FaithfulGma.pathSubmodule`, `FaithfulGma.reducedOffDiagDenom`, `FaithfulGma.ReducedOffDiag`, `FaithfulGma.reducedOffDiagIdeal`, `FaithfulGma.blockVal`, `FaithfulGma.block_eq_zpow_span`, `FaithfulGma.blockVal_eq_of_block_eq_zpow_span`, `FaithfulGma.blockVal_diag`, `FaithfulGma.blockVal_triangle`, `FaithfulGma.blockVal_add_symm_nonneg`, `CsdFaithfulGma.blockVal_dual`, `dvr_length_quot_span_pow`, `FaithfulGma.pairIdeal_eq_span_pow`, `FaithfulGma.totalReducibilityIdeal_ne_bot`, `FaithfulGma.reducedOffDiagEquivQuot`, `FaithfulGma.reducedOffDiagIdeal_eq_iSup`, `length_quot_le_sum_reducedOffDiag_row`, `dvr_eval_quot_injective`, `dvr_natCard_eq_pow_length`, `FaithfulGma.diagModHom`, `CsdGmaRep.residualDiagRep`, `IsHeckeStable`, `SurjBlockProj` …

**Sources**: [Bellaïche & Chenevier 2009](https://zbmath.org/?q=an:1192.11035), *Families of Galois representations and Selmer groups*; [Ribet 1976](https://doi.org/10.1007/bf01425476), *A modular construction of unramified p-extensions of Q(mu_p)*; [Urban 2001](https://doi.org/10.1215/s0012-7094-01-10633-9), *Selmer groups and the Eisenstein-Klingen ideal*


### Serre-Tate Good Reduction Criterion for Elliptic Curves with Complex Multiplication

`PaperLib.NumberTheory.ClassFieldTheory.GlobalHecke.Global.CmGoodReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/GlobalHecke/Global/CmGoodReduction.lean) · 24 public theorems · 15 definitions · 1,352 lines

This module develops the Serre-Tate good-reduction theory for elliptic curves with complex multiplication over number fields:

1. **Abelian Galois image and abelian division fields for CM elliptic curves**:
- `PaperLib.commute_of_commute_nonScalar_finrank_two`: two-dimensional centralizer lemma.
- `PaperLib.endomorphismTateMap`, `PaperLib.coe_proj_endomorphismTateMap`, `PaperLib.endomorphismTateMap_one`, `PaperLib.endomorphismTateMap_mul`, `PaperLib.endomorphismTateMap_neg`, and `PaperLib.cmEndomorphism_commute_tateModuleGaloisRepresentation`: functorial `F`-endomorphism action on `T_ℓ W` and Galois equivariance.
- `PaperLib.cmEllipticCurve_tateModule_commute`, `PaperLib.cmEllipticCurve_tateModule_commute_of_cmAction`, `PaperLib.cmEllipticCurve_divisionField_isAbelianGalois`, and `PaperLib.cmEllipticCurve_divisionField_isAbelianGalois_of_cmAction`: abelianness of the `ℓ`-adic Galois representation and of all `N`-division fields `F(E[N])` (`N ≥ 1`).
2. **Serre-Tate good-reduction criterion outside the Grossencharacter conductor**:
- `PaperLib.hasGoodReduction_minimal_adicCompletion_iff`, `PaperLib.HasGrossencharacterInertiaCompat`, `PaperLib.cmEllipticCurve_goodReduction_iff_not_dvd_conductor`, `PaperLib.cmEllipticCurve_goodReduction_outside_conductor`, `PaperLib.cmEllipticCurve_goodReduction_outside_modulus`, `PaperLib.cmEllipticCurve_algorithmicConductor_prime_dvd_iff`, and `PaperLib.heckeCharacter_baseChange_unramified_of_unramified` (Serre-Tate 1968, Thm. 10).
3. **Good reduction over Weber ray class fields**:
- `PaperLib.divisionFieldConductor`, `PaperLib.cmEllipticCurve_goodReduction_over_rayClassField_outside_level` (`N ≥ 3`), `PaperLib.cmEllipticCurve_goodReduction_outside_two_mul_discr` (outside `2 * Δ_K`), and `PaperLib.cmEllipticCurve_goodReduction_everywhere_over_rayClassField` (level `12`).
4. **Concrete ground cases and sharpness counterexamples**:
- `PaperLib.gaussianEllipticCurve` (`y² = x³ + x`, good outside `2`, bad at `2`), `PaperLib.eisensteinEllipticCurve` (`y² = x³ + 1`, good outside `6`), `PaperLib.multiplicativeCurve_not_potentialGoodReduction_at_two` (`y² + xy = x³ + 2`), and `PaperLib.quadraticTwist_three_twoTorsion_badReduction_at_three` (`y² = x³ - 9x`).

**Public declarations** (extracted from source; the module docstring lists none)

`commute_of_commute_nonScalar_finrank_two`, `endomorphismTateMap`, `coe_proj_endomorphismTateMap`, `endomorphismTateMap_one`, `endomorphismTateMap_mul`, `endomorphismTateMap_neg`, `cmEndomorphism_commute_tateModuleGaloisRepresentation`, `cmEllipticCurve_tateModule_commute`, `cmEllipticCurve_tateModule_commute_of_cmAction`, `cmEllipticCurve_divisionField_isAbelianGalois`, `cmEllipticCurve_divisionField_isAbelianGalois_of_cmAction`, `hasGoodReduction_minimal_adicCompletion_iff`, `HasGrossencharacterInertiaCompat`, `cmEllipticCurve_goodReduction_iff_not_dvd_conductor`, `cmEllipticCurve_goodReduction_outside_conductor`, `cmEllipticCurve_goodReduction_outside_modulus`, `cmEllipticCurve_algorithmicConductor_prime_dvd_iff`, `heckeCharacter_baseChange_unramified_of_unramified`, `divisionFieldConductor`, `cmEllipticCurve_goodReduction_over_rayClassField_outside_level`, `cmEllipticCurve_goodReduction_outside_two_mul_discr`, `cmEllipticCurve_goodReduction_everywhere_over_rayClassField`, `gaussianEllipticCurveInt`, `gaussianEllipticCurve`, `gaussianEllipticCurve_goodReduction_odd_prime`, `eisensteinEllipticCurveInt`, `eisensteinEllipticCurve`, `eisensteinEllipticCurve_goodReduction_outside_six`, `gaussianEllipticCurve_badReduction_at_two`, `multiplicativeCurveInt`, `multiplicativeCurve`, `multiplicativeCurve_not_potentialGoodReduction_at_two`, `quadraticTwistThreeInt`, `quadraticTwistThree`, `quadraticTwist_three_twoTorsion_badReduction_at_three`

**Sources**: [Serre & Tate 1968](https://doi.org/10.2307/1970722), *Good Reduction of Abelian Varieties*; [Shimura 1971](https://zbmath.org/?q=an%3A0221.10029), *Introduction to the Arithmetic Theory of Automorphic Functions*; [Silverman 1994](https://doi.org/10.1007/978-1-4612-0851-8), *Advanced Topics in the Arithmetic of Elliptic Curves*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Weber Ray Class Fields, Artin Character Reciprocity, and Conductor-Discriminant Compatibility

`PaperLib.NumberTheory.ClassFieldTheory.GlobalHecke.Global.WeberRayClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/GlobalHecke/Global/WeberRayClass.lean) · 27 public theorems · 3 definitions · 701 lines

Let `K` be a number field and `𝔪` a modulus of `K`. By global class field theory, the ray subgroup `U_𝔪` of the idele class group `C_K` determines a unique finite abelian extension `K_𝔪 = rayClassField 𝔪` of `K` inside `SeparableClosure K` whose idele-class norm group is `U_𝔪`. This module develops the classical Weber ray class field interface, Artin character reciprocity, and conductor-discriminant compatibility:

1. **Existence, uniqueness, maximality, and splitting laws**:
- `PaperLib.weberRayClassField_exists`: for every number field `K` and modulus `𝔪`, there exists a finite abelian extension `L/K` and a reciprocity isomorphism `e : Cl_𝔪 ≃* Gal(L/K)` with `[L : K] = |Cl_𝔪|`, norm group `U_𝔪`, unramified at all finite places outside `𝔪.support` and all infinite places outside `𝔪.infinitePart`, satisfying the Frobenius splitting law `IsArithFrobAt (𝓞 K) (e (idealClass 𝔪 𝔭)) Q`.
- `PaperLib.weberRayClassField_unique` and `PaperLib.weberRayClassField_le_iff_abelianConductor_dvd`: uniqueness by norm group and maximality among abelian extensions of conductor dividing `𝔪`.
- `PaperLib.weberRayClassField_tower_artin_compat`: compatibility of the ray-class Artin isomorphisms with field restriction across a divisibility tower `𝔪 ∣ 𝔫`.
- `PaperLib.weberRayClassField_splitsCompletely_iff` and `PaperLib.weberRayClassField_inertiaDeg_eq_orderOf`: Weber's splitting law and residue degree formula.
2. **Artin character reciprocity and conductor-discriminant compatibility**:
- `PaperLib.rayCharacter_artinReciprocity_equiv`: the canonical multiplicative isomorphism `RayClassCharacter 𝔪 ≃* (Gal(K_𝔪 / K) →* ℂˣ)` induced by the inverse ray-class Artin isomorphism.
- `PaperLib.rayCharacter_artinReciprocity_apply_frob`: evaluation at any arithmetic Frobenius element recovers the ideal character value `η.onIdeals 𝔭`.
- `PaperLib.rayCharacter_artinReciprocity_conductor_eq`: the Artin conductor of the fixed field of the kernel of `rayCharacter_artinReciprocity_equiv 𝔪 η` equals the ray-class character conductor `η.conductor`.
- `PaperLib.weberRayClassField_relDiscr_eq_prod_conductor` and `PaperLib.weberRayClassField_multiplicity_relDiscr_eq_sum_conductorExponent`: the conductor-discriminant formula `𝔡_{K_𝔪/K} = ∏_η 𝔣(η)` and its prime-by-prime exponent form, together with the divisibility bound `𝔡_{K_𝔪/K} ∣ 𝔪_0^{|Cl_𝔪| - 1}` (`PaperLib.weberRayClassField_relDiscr_dvd_pow`).
- `PaperLib.abelianSubextensionCharacterSubgroup`, `PaperLib.abelianSubextensionCharacterEquiv`, `PaperLib.abelianSubextension_character_conductor_eq`, and `PaperLib.abelianSubextension_relDiscr_eq_prod_rayCharacter_conductor`: restriction of the character correspondence and conductor-discriminant formula to any finite abelian extension `L/K` with admissible modulus `𝔪`.
3. **Concrete ground cases and sharpness obstructions**:
- Ground cases over `ℚ` at the trivial modulus `(1)` and at `(4)·∞`, and the Hilbert class field of `ℚ(√-5)` (degree `2`, unramified everywhere, trivial relative discriminant).
- Sharpness obstructions showing that neither the archimedean component `∞` nor the finite component `(4)` can be dropped from the admissible modulus `(4)·∞` of `ℚ(i)/ℚ`.

**Public declarations** (extracted from source; the module docstring lists none)

`weberRayClassField_exists`, `weberRayClassField_unique`, `weberRayClassField_le_iff_abelianConductor_dvd`, `weberRayClassField_conductor_eq_rayClassConductor_bot`, `weberRayClassField_conductor_dvd`, `weberRayClassField_ramifiedSupport_subset`, `weberRayClassField_tower_artin_compat`, `weberRayClassField_splitsCompletely_iff`, `weberRayClassField_splitsCompletely_iff_exists_isCongrOne`, `weberRayClassField_inertiaDeg_eq_orderOf`, `rayCharacter_artinReciprocity_equiv`, `rayCharacter_artinReciprocity_apply`, `rayCharacter_artinReciprocity_symm_apply`, `rayCharacter_artinReciprocity_apply_frob`, `rayCharacter_artinReciprocity_tower_compat`, `rayCharacter_artinReciprocity_conductor_eq`, `rayCharacter_artinReciprocity_isPrimitive_iff`, `weberRayClassField_multiplicity_relDiscr_eq_sum_conductorExponent`, `weberRayClassField_relDiscr_eq_prod_conductor`, `weberRayClassField_relDiscr_dvd_pow`, `abelianSubextensionCharacterSubgroup`, `abelianSubextensionCharacterEquiv`, `abelianSubextension_character_conductor_eq`, `abelianSubextension_relDiscr_eq_prod_rayCharacter_conductor`, `squarefree_neg_five`, `weberRayClassField_rat_trivial_finrank_and_discr`, `weberRayClassField_rat_four_inf_finrank_and_chars`, `weberRayClassField_sqrt_neg_five_hilbert_finrank_and_unramified`, `ratFiniteModulus_four_finrank_eq_one_and_not_admissible_gaussian`, `ratModulus_one_not_admissible_gaussian_and_primitive_char`

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Shimura 1971](https://zbmath.org/?q=an%3A0221.10029), *Introduction to the Arithmetic Theory of Automorphic Functions*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*


### The Local Kronecker–Weber Theorem over `ℚ_[p]`

`PaperLib.NumberTheory.ClassFieldTheory.LocalKroneckerWeber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/LocalKroneckerWeber.lean) · 22 public theorems · 0 definitions · 1,478 lines

This module proves the local Kronecker–Weber theorem over `ℚ_[p]` via finite local class field theory: every finite abelian Galois extension `L / ℚ_[p]` inside an algebraically closed extension `Ω / ℚ_[p]` is contained in `F(ζ_{p^r})` for some finite unramified extension `F / ℚ_[p]` and `r : ℕ`, and equivalently in a cyclotomic extension `ℚ_[p](ζ_n)` for some `n ≥ 1`. As a consequence, the maximal abelian extension `(ℚ_[p])^{ab}` inside `Ω` equals both the union of all cyclotomic extensions `ℚ_[p](μ_∞(Ω))` and `ℚ_[p]^{unr}(μ_{p^∞}(Ω))`, and every abstract finite abelian Galois extension of `ℚ_[p]` embeds over `ℚ_[p]` into `ℚ_[p](ζ_n)` and into `F(ζ_{p^r})`.

**Main results**

- All declarations below are in `namespace PaperLib.NumberTheory.ClassFieldTheory`:
- `mem_unitFiltration_padic_iff_unitsToZModPow_eq_one`, `mem_unitFiltration_padic_iff_norm_sub_one_le`, `unitFiltration_padic_two_one_eq_zero`: characterizations of `TauCeti.unitFiltration ℚ_[p] r` on `ℚ_[p]ˣ`.
- `exists_zpowers_sup_unitFiltration_le_of_isOpen_of_finiteIndex`: every open finite-index subgroup `N ≤ ℚ_[p]ˣ` contains `⟨p ^ [ℚ_[p]ˣ : N]⟩ · U(ℚ_[p], r)` for some `r`.
- `unramifiedExtension_sup_cyclotomic_eq`, `unramified_intermediateField_sup_cyclotomic_eq`, and `cyclotomic_le_unramifiedExtension_sup_cyclotomic`: correspondence between `F(ζ_{p^r})` and cyclotomic extensions `ℚ_[p](ζ_n)`.
- `isOpen_and_index_normGroup_padic`, `isAbelianGalois_and_normGroup_unramifiedExtension`, `finrank_and_norm_cyclotomic_padic_prime_pow`, `padic_principal_unit_pow_le`, `isAbelianGalois_cyclotomic_prime_pow_padic`, `normGroup_cyclotomic_prime_pow_padic`, and `isAbelianGalois_and_normGroup_unramifiedExtension_sup_cyclotomic`: norm subgroups of unramified extensions, `p`-power cyclotomic extensions, and `F_f(ζ_{p^r})`.
- `le_iff_normGroup_le`: norm-subgroup inclusion criterion.
- `exists_le_unramifiedExtension_sup_cyclotomic`, `exists_le_cyclotomic_of_isAbelianGalois`, and `tfae_finiteDimensional_isAbelianGalois_padic`: the Local Kronecker–Weber Theorem over `ℚ_[p]`.
- `maximalAbelianExtension_padic_eq_adjoin_rootsOfUnity` and `maximalAbelianExtension_padic_eq_maximalUnramifiedExtension_sup_adjoin`: descriptions of the maximal abelian extension `ℚ_[p]^{ab}`.
- `exists_nonempty_algHom_cyclotomic` and `exists_unramified_nonempty_algHom_cyclotomic`: abstract embedding forms of the Local Kronecker–Weber Theorem.

**Literature-linked results**

- *theorem, exact match* — Unit filtration and norm-subgroup lemmas, the Local Kronecker-Weber Theorem over Q_p, maximal abelian extension identifications, and abstract cyclotomic embedding forms. (22 declarations; Serre 1979; Serre 1968)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; Serre 1968, *Corps locaux*


### Second Hilbert Class Fields and the Principal Ideal Theorem

`PaperLib.NumberTheory.ClassFieldTheory.PrincipalIdealTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/PrincipalIdealTheorem.lean) · 43 public theorems · 6 definitions · 961 lines

This module constructs the embedded second ordinary Hilbert class field `H(H(K))` and second narrow Hilbert class field `H⁺(H⁺(K))` inside the separable closure `Kˢ` of an algebraic number field `K`, proves their Galois normality, independence of the chosen separable-closure isomorphism, and commutator subgroup identifications over `K`, and deduces the Artin–Furtwängler Principal Ideal Theorem, its narrow counterpart, and explicit capitulation witnesses over `ℚ(√-5)` and `ℚ`.

**Main declarations**

- `ClassFieldTheory.secondHilbertClassField`, `secondHilbertClassFieldEquiv`, `normal_secondHilbertClassField`, `fixedField_commutator_secondHilbertClassField`, `commutator_gal_secondHilbertClassField`: the embedded second Hilbert class field `H(H(K)) ⊆ Kˢ` and its Galois and commutator structure over `K`.
- `ClassFieldTheory.secondNarrowHilbertClassField`, `secondNarrowHilbertClassFieldEquiv`, `normal_secondNarrowHilbertClassField`, `fixedField_commutator_secondNarrowHilbertClassField`, `commutator_gal_secondNarrowHilbertClassField`, `classField_maximalAbelianLayer_eq_narrowHilbertClassField`: the embedded second narrow Hilbert class field `H⁺(H⁺(K)) ⊆ Kˢ` and its Galois and commutator structure over `K`.
- `ClassFieldTheory.extendedHom_hilbertClassField_eq_one`, `extendedHom_eq_one_of_nonempty_algHom_hilbertClassField`, `exists_spanSingleton_eq_extendedHom_hilbertClassField`, `isPrincipal_idealMap_hilbertClassField`: the Artin–Furtwängler Principal Ideal Theorem in class-group, fractional-ideal, and ideal forms.
- `NumberField.NarrowClassGroup.extendedHom_narrowHilbertClassField_eq_one`, `ClassFieldTheory.exists_isTotallyPositive_toPrincipalIdeal_eq_extendedHom`: the Narrow Principal Ideal Theorem in narrow-class-group and totally-positive generator forms.
- `ClassFieldTheory.ker_extendedHom_hilbertClassField_eq_top`, `natCard_ker_extendedHom_sqrt_neg_five`, `nontrivial_ker_extendedHom_sqrt_neg_five`, `subsingleton_ker_extendedHom_rat`, `natCard_ker_extendedHom_rat`: capitulation-kernel characterizations and `[Nontrivial]` positive (`ℚ(√-5)`) and negative (`ℚ`) witnesses.

**Literature-linked results**

- *theorem, exact match* — Second Hilbert and narrow Hilbert class fields together with their Galois group identifications. (4 declarations; Artin 1929; Furtwängler 1929; Neukirch 1999)
- *theorem, exact match* — Capitulation of all ideals in the Hilbert class field (and totally positive capitulation in the narrow Hilbert class field). (6 declarations; Furtwängler 1929; Artin 1929; Neukirch 1999)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Janusz 1995](https://doi.org/10.1090/gsm/007), *Algebraic Number Fields*; [Gras 2003](https://doi.org/10.1007/978-3-662-11323-3), *Class Field Theory*; [Artin 1929](https://doi.org/10.1007/bf02941159), *Idealklassen in oberkörpern und allgemeines reziprozitätsgesetz*; [Furtwängler 1929](https://doi.org/10.1007/bf02941157), *Beweis des hauptidealsatzes für die klassenkörper algebraischer zahlkörper*


### Ambiguous Fractional Ideals and Hilbert 90 for Quadratic Extensions

`PaperLib.NumberTheory.ClassFieldTheory.QuadraticAmbiguousIdeals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/QuadraticAmbiguousIdeals.lean) · 23 public theorems · 4 definitions · 977 lines

For a quadratic extension `K / k` of number fields, this module develops the ideal-theoretic and cohomological toolkit needed for Chevalley's ambiguous class number formula under standard Lean axioms:

- Hilbert's Theorem 90 for elements (`NumberField.hilbert90_quadratic`) and for fractional ideals (`NumberField.frac_hilbert90`) of `K / k`;
- the norm-ideal formula `I * σ(I) = N_{K/k}(I) 𝓞 K` (`NumberField.ideal_mul_map_eq_relNorm_map`);
- the Galois action on height-one primes and fractional ideals (`NumberField.heightOneMap`, `NumberField.fracGal`, `NumberField.fixedFracSubgroup`);
- injectivity of ideal extension `NumberField.extFrac` and the index formula `[I_K^G : ext(I_k)] = 2 ^ r_fin` (`NumberField.extFrac_injective_and_index`).

**Public declarations** (extracted from source; the module docstring lists none)

`hilbert90_quadratic`, `ideal_mul_map_eq_relNorm_map`, `heightOneMap`, `heightOneMap_asIdeal`, `heightOneMap_involutive`, `heightOneMap_under`, `fracGal`, `fracGal_def`, `coe_fracGal`, `fracGal_unitOfPrime`, `fracGal_involutive`, `count_fracGal`, `fracGal_toPrincipalIdeal`, `classGroupMk_fracGal`, `extFrac`, `extFrac_def`, `coe_extFrac`, `count_extFrac`, `fracGal_extFrac`, `extFrac_toPrincipalIdeal`, `exists_heightOne_over`, `quadratic_prime_trichotomy`, `frac_hilbert90`, `fixedFracSubgroup`, `fixedFracSubgroup_def`, `mem_fixedFracSubgroup_iff`, `extFrac_injective_and_index`

**Literature-linked results**

- *theorem, exact match* — Galois involution on height-one primes and fractional ideals, ideal extension map, and ambiguous fractional ideals. (4 declarations; Marcus 1977; Narkiewicz 2004; Gras 2003)
- *theorem, exact match* — Split/inert/ramified trichotomy, fractional-ideal Hilbert 90, and index of extended ideals inside ambiguous ideals. (7 declarations; Marcus 1977; Narkiewicz 2004; Gras 2003)

**Sources**: [Marcus 1977](https://doi.org/10.1007/978-1-4684-9356-6), *Number Fields*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Gras 2003](https://doi.org/10.1007/978-3-662-11323-3), *Class Field Theory*


### Relative Local Weil Groups and Norm–Transfer Duality

`PaperLib.NumberTheory.ClassFieldTheory.RelativeWeilGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/RelativeWeilGroup.lean) · 65 public theorems · 13 definitions · 1,116 lines

For a finite valuative extension `L/K` of nonarchimedean local fields embedded via `ι : L →ₐ[K] SeparableClosure K`, we prove unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) that `weilTransfer K L ι` is an open topological embedding, construct covariant (`PaperLib.NumberTheory.ClassFieldTheory.weilTransferAbelianization`) and contravariant (`PaperLib.NumberTheory.ClassFieldTheory.weilAbelianizationTransfer`) maps between `W_L^{ab}` and `W_K^{ab}` satisfying the `[L : K]`-power law and norm/inclusion/restriction compatibility with `weilArtinMap`, and construct the relative local Weil group `PaperLib.NumberTheory.ClassFieldTheory.RelativeWeilGroup K L ι` (`1 → W_L^{ab} → W(L/K) → Gal(L/K) → 1`) for finite Galois `L/K` with `W_K^{ab} ≃ₜ* W(L/K)^{ab}` (and `Kˣ ≃ₜ* W(L/K)^{ab}`, open subgroup `Lˣ`, in `CharZero K`).

**Main definitions**

- `PaperLib.NumberTheory.ClassFieldTheory.weilTransferRangeEquiv`: the topological group isomorphism `W_L ≃ₜ* range (weilTransfer K L ι)`.
- `PaperLib.NumberTheory.ClassFieldTheory.weilTransferAbelianization`: the covariant continuous homomorphism `W_L^{ab} →ₜ* W_K^{ab}` induced by `weilTransfer K L ι`.
- `PaperLib.NumberTheory.ClassFieldTheory.weilAbelianizationTransfer`: the contravariant continuous transfer `W_K^{ab} →ₜ* W_L^{ab}`.
- `PaperLib.NumberTheory.ClassFieldTheory.weilRestrictAbelianization`: the abelianized Weil restriction `W_K^{ab} →* Gal(L/K)^{ab}` for normal `L/K`.
- `PaperLib.NumberTheory.ClassFieldTheory.relativeWeilCommutator` and `PaperLib.NumberTheory.ClassFieldTheory.RelativeWeilGroup`: the closed commutator subgroup `C_{L/K} = closure [Ω_{L/K}, Ω_{L/K}] ≤ W_K` and the relative local Weil group `W(L/K) = W_K ⧸ C_{L/K}`.
- `PaperLib.NumberTheory.ClassFieldTheory.relativeWeilMk`, `PaperLib.NumberTheory.ClassFieldTheory.relativeWeilInl`, `PaperLib.NumberTheory.ClassFieldTheory.relativeWeilProj`: the quotient projection `W_K →ₜ* W(L/K)` and exact-sequence maps `1 → W_L^{ab} → W(L/K) → Gal(L/K) → 1`.
- `PaperLib.NumberTheory.ClassFieldTheory.relativeWeilAbelianizationEquiv`: the topological abelianization isomorphism `W_K^{ab} ≃ₜ* W(L/K)^{ab}`.
- `PaperLib.NumberTheory.ClassFieldTheory.unitsToRelativeWeil` and `PaperLib.NumberTheory.ClassFieldTheory.localRelativeWeilArtinEquiv`: the reciprocity map `Lˣ →ₜ* W(L/K)` and isomorphism `Kˣ ≃ₜ* W(L/K)^{ab}` in characteristic zero.

**Main results**

- `PaperLib.NumberTheory.ClassFieldTheory.isOpenEmbedding_weilTransfer`: `weilTransfer K L ι` is an open topological embedding onto an open subgroup of index `[L : K]`.
- `PaperLib.NumberTheory.ClassFieldTheory.weilTransferAbelianization_weilAbelianizationTransfer`: the degree power law `τ_{L/K}^{ab} (Ver (z)) = z ^ [L : K]`.
- `PaperLib.NumberTheory.ClassFieldTheory.weilTransferAbelianization_weilArtinMap`, `PaperLib.NumberTheory.ClassFieldTheory.weilAbelianizationTransfer_weilArtinMap`, `PaperLib.NumberTheory.ClassFieldTheory.weilRestrictAbelianization_weilArtinMap`, and `PaperLib.NumberTheory.ClassFieldTheory.ker_weilRestrictAbelianization`: norm, inclusion–transfer, and restriction compatibility of `weilArtinMap` and exactness of `W_L^{ab} → W_K^{ab} → Gal(L/K)^{ab} → 1`.
- `PaperLib.NumberTheory.ClassFieldTheory.isOpenEmbedding_relativeWeilInl`, `PaperLib.NumberTheory.ClassFieldTheory.surjective_relativeWeilProj`, and `PaperLib.NumberTheory.ClassFieldTheory.ker_relativeWeilProj`: exactness and topology of `1 → W_L^{ab} → W(L/K) → Gal(L/K) → 1`.
- `PaperLib.NumberTheory.ClassFieldTheory.isOpenEmbedding_unitsToRelativeWeil`, `PaperLib.NumberTheory.ClassFieldTheory.localRelativeWeilArtinEquiv_symm_mk_unitsToRelativeWeil`, and `PaperLib.NumberTheory.ClassFieldTheory.not_isMulCommutative_relativeWeilGroup_of_even_finrank`: characteristic-zero reciprocity and non-commutativity of even-degree relative Weil groups, illustrated over `ℚ_[2]` and `UnramifiedQuadratic`.

**Sources**: Serre 1968, *Corps locaux*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*


### Abelianized Galois Towers and Shafarevich's Theorem in Class Formations

`PaperLib.NumberTheory.ClassFieldTheory.ShafarevichTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/ShafarevichTower.lean) · 28 public theorems · 9 definitions · 811 lines

Given a refinement of finite normal layers `T : LayerRefinement old new` over the same ground subgroup `U` of a profinite group `G`, with Galois surjection `q = T.galHom : new.Gal →* old.Gal` and kernel `N = T.galHom.ker`, conjugation in `new.Gal` induces a canonical `old.Gal`-module structure on `Abelianization N`, and quotienting `new.Gal` by the characteristic subgroup `⁅N, N⁆` yields the abelian-kernel tower extension

**Main declarations**

- `TauCeti.ClassFieldTheory.LayerRefinement.kerAbelianizationAction`, `galHom_smul_of`: canonical `old.Gal`-action on `Abelianization T.galHom.ker` by conjugation in `new.Gal`.
- `TauCeti.ClassFieldTheory.LayerRefinement.abelianizedTowerInl`, `abelianizedTowerRightHom`, `abelianizedTowerExtension`, `inducesAction_abelianizedTowerExtension`, `abelianizedTowerClass`, `nonempty_splitting_abelianizedTowerExtension_iff`: the abelianized tower group extension `1 → Nᵃᵇ → new.Gal ⧸ ⁅N, N⁆ → old.Gal → 1`, its cohomology class in `H²`, and its splitting criterion.
- `TauCeti.ClassFieldTheory.LayerRefinement.subgroupLayer_ker_ground_eq_old_top`, `upperGroundEquiv`, `upperArtinRepHom`, `surjective_upperArtinRepHom`, `ker_upperArtinRepHom`: the `old.Gal`-equivariant upper-layer Artin morphism onto `Nᵃᵇ`, its surjectivity, and its norm kernel.
- `TauCeti.ClassFieldTheory.ClassFormation.map_upperArtinRepHom_fundamentalClass`: Shafarevich's theorem identifying the pushforward of `cf.fundamentalClass old` along `T.upperArtinRepHom cf` with `T.abelianizedTowerClass`.
- `TauCeti.ClassFieldTheory.abelianizedTower_realPlace_splitting`, `TauCeti.ClassFieldTheory.cyclicFourEvenSubgroup`, `TauCeti.ClassFieldTheory.not_nonempty_splitting_cyclicFourTower`: domain-authentic `[Nontrivial]` splitting and non-splitting witnesses for `abelianizedTowerExtension`, `abelianizedTowerClass`, and `upperArtinRepHom`.

**Literature-linked results**

- *theorem, exact match* — Abelianized Galois tower extension, its H^2 extension class, and upper-layer Artin reciprocity homomorphism. (6 declarations; Weil 1951; Neukirch, Schmidt & Wingberg 2008; Neukirch 1999)
- *theorem, exact match* — Shafarevich's theorem identifying the abelianized tower class with the pushforward of the fundamental class. (5 declarations; Weil 1951; Neukirch, Schmidt & Wingberg 2008; Neukirch 1999)

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Gras 2003](https://doi.org/10.1007/978-3-662-11323-3), *Class Field Theory*; [Weil 1951](https://doi.org/10.2969/jmsj/00310001), *Sur la Théorie du Corps de Classes*


### Twisted Roots of Unity and Tate's Cup-Product Steinberg Theorem

`PaperLib.NumberTheory.ClassFieldTheory.TateGaloisSymbol.CupSteinberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/TateGaloisSymbol/CupSteinberg.lean) · 71 public theorems · 13 definitions · 1,139 lines

For an arbitrary field `F` with separable closure `Fˢ` and absolute Galois group `G_F = Gal(Fˢ/F)` (`TauCeti.AbsoluteGaloisGroup F`), and an exponent `m : ℕ`, two Kummer cohomology classes in `H¹(G_F, μ_m)` cup canonically not into `H²(G_F, μ_m)` (which requires a primitive `m`-th root of unity in `F` to untwist), but into the second continuous cohomology of the diagonal Galois twist

**Main declarations**

- Twisted Galois module `μ_m^{⊗ 2}`: `TateCupSteinberg.MuTensorTwo`, `TateCupSteinberg.muTensorTwoEquivTensor`, `TateCupSteinberg.muTensorTwoPairing`, `TateCupSteinberg.muTensorTwoPairing_smul`, `TateCupSteinberg.nsmul_eq_zero`, `TateCupSteinberg.muTensorTwoPairing_comm`, `TateCupSteinberg.muTensorTwoLift`, `TateCupSteinberg.muTensorTwoLiftEquivariant`.
- Continuous cup product and Kummer pairings: `TateCupSteinberg.cupClasses`, `TateCupSteinberg.kummerCup`, `TateCupSteinberg.isUnit_prime_pow_of_ringChar_ne`, `TateCupSteinberg.primePowKummerCup`, `TateCupSteinberg.nsmul_H2_eq_zero`, `TateCupSteinberg.cupClasses_swap`, `TateCupSteinberg.explicitCoeff2_muTensorTwoLiftEquivariant_cupClasses`.
- Bilinearity, torsion, power vanishing, and norm vanishing: `TateCupSteinberg.kummerCup_mul_left`, `TateCupSteinberg.kummerCup_mul_right`, `TateCupSteinberg.nsmul_kummerCup_eq_zero`, `TateCupSteinberg.kummerCup_eq_zero_of_mem_powerSubgroup_left`, `TateCupSteinberg.kummerCup_normUnits_eq_zero`, and prime-power specializations.
- Tate's cup-product Steinberg theorem and Milnor–Steinberg consequences: `TateCupSteinberg.cupClasses_kummerMap_eq_zero_of_add_eq_one`, `TateCupSteinberg.cupClasses_kummerMap_one_sub_eq_zero`, `TateCupSteinberg.kummerCup_eq_zero_of_add_eq_one`, `TateCupSteinberg.primePowKummerCup_eq_zero_of_add_eq_one`, `TateCupSteinberg.kummerCup_neg_self`, `TateCupSteinberg.kummerCup_self_eq_neg_one`, `TateCupSteinberg.kummerCup_swap`.
- Primitive-root contraction, Brauer torsion comparison, and real non-vacuity / sharpness: `TateCupSteinberg.zetaContraction`, `TateCupSteinberg.zetaContractionEquiv`, `TateCupSteinberg.zetaContractionH2`, `TateCupSteinberg.zetaContractionH2Equiv`, `TateCupSteinberg.muNRepH2Equiv_zetaContractionH2_kummerCup`, `TateCupSteinberg.h2MuToBr_zetaContractionH2_kummerCup`, `TateCupSteinberg.primePowKummerCup_real_two_one_eq_zero_iff`, `TateCupSteinberg.primePowKummerCup_real_neg_one_neg_one_ne_zero`, `TateCupSteinberg.primePowKummerCup_real_two_neg_one_eq_zero`, `TateCupSteinberg.exists_real_units_add_ne_one_and_primePowKummerCup_ne_zero`.

**Sources**: [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*; Weibel 2013, *The K-book: An Introduction to Algebraic K-Theory*


### Local Surjectivity, Global Kernel Reduction, and Rational Bijectivity of Tate's Galois Symbol

`PaperLib.NumberTheory.ClassFieldTheory.TateGaloisSymbol.GaloisSymbolInjectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/TateGaloisSymbol/GaloisSymbolInjectivity.lean) · 57 public theorems · 6 definitions · 1,344 lines

For a field $F$ and an integer $n \ge 1$ invertible in $F$, Tate's mod-$n$ Galois symbol $$h_{F, n} : K_2^{\mathrm{M}}(F) / n K_2^{\mathrm{M}}(F) \longrightarrow H^2(G_F, \mu_n^{\otimes 2})$$ couples Milnor's algebraic $K_2$ modulo $n$ to continuous degree-$2$ Galois cohomology with coefficients in the twisted roots-of-unity tensor square $\mu_n^{\otimes 2}(F)$. Following J. Tate (*Relations between $K_2$ and Galois cohomology*, Invent. Math. **36**, 1976, 257--274), A. S. Merkurjev and A. A. Suslin (*$K$-cohomology of Severi--Brauer varieties and the norm residue homomorphism*, Math. USSR Izv. **21**, 1983, 307--340), J. Milnor (*Introduction to Algebraic K-Theory*, Princeton University Press, 1971, §11), and J.-P. Serre (*Local Fields*, Springer, 1979, Chapter XIV), this module establishes the headline local, finite-field, local-global number-field, and global rational theorems for $h_{F, n}$:

1. **Cyclotomic cohomology comparison, nonarchimedean prime-power surjectivity, tame unit annihilation, and finite-field bijectivity**: over any field containing a primitive $n$-th root of unity $\zeta$, `h2TwistedMuTrivialEquivMuNRep` intertwines `SymbolMap.tateGaloisSymbol` with `LocalImage.cyclotomicMilnorCupModHom` (`muNRepH2Equiv_twistedMuTrivialHom_comp_tateGaloisSymbol`), yielding prime-power surjectivity `tateGaloisSymbol_nonarchimedean_surjective` over nonarchimedean local fields containing $\mu_{p^n}$, root-free quadratic surjectivity `tateGaloisSymbol_nonarchimedean_two_surjective`, tame unit vanishing `tateGaloisSymbol_modSymbol_eq_zero_of_mem_unitFiltration`, and complete bijectivity `tateGaloisSymbol_finiteField_bijective` (`finiteFieldTateGaloisSymbolEquiv`) over every finite field.
2. **Global Brauer localization compatibility, Tate's local-global kernel reduction, archimedean bijectivity, and Moore--Brauer reciprocity**: over any number field $K$ containing $\zeta_n$, base change of `tateGaloisSymbol` commutes with `MilnorMod.milnorK2ModMap` into every finite and infinite completion (`brBaseChange_tateGaloisSymbol`, `brLocalization_fst_tateGaloisSymbol`, `brLocalization_snd_tateGaloisSymbol`), reducing $\ker(h_{K, n})$ to simultaneous local kernel membership across all places (`tateGaloisSymbol_eq_zero_iff_forall_places`), proving unconditional local-to-global Milnor kernel containment and local determination of $h_{K, n}$ (`ker_milnorLocalMap_le_ker_tateGaloisSymbol`, `tateGaloisSymbol_eq_of_milnorLocalMap_eq`, `ker_milnorLocalMap_two_le_ker_tateGaloisSymbol`, with automatic archimedean bijectivity at $n = 2$ via `tateGaloisSymbol_infiniteCompletion_two_bijective`), and establishing the global reciprocity law `sum_localInv_tateGaloisSymbol_eq_zero` together with impossibility of single-place ramification (`not_exists_tateGaloisSymbol_single_finitePlace`).
3. **Unconditional global bijectivity of $h_{\mathbb{Q}, 2}$**: combining `RationalIso.ratMilnorK2ModTwoEquiv` with `RationalBijection.ratH2TwistedMuTwoCoordEquiv` and upper-triangular generator diagonalization across `RationalIso.OddPrime`, we prove unconditionally that $h_{\mathbb{Q}, 2} : K_2^{\mathrm{M}}(\mathbb{Q}) / 2 \xrightarrow{\sim} H^2(G_{\mathbb{Q}}, \mu_2^{\otimes 2})$ is bijective (`ratTateGaloisSymbolTwo_bijective`, `ratTateGaloisSymbolTwoEquiv`), deduce the global-to-local Hasse principle on $K_2^{\mathrm{M}}(\mathbb{Q}) / 2$ (`milnorK2Mod_rat_two_eq_zero_iff_forall_places`), and prove global prescribed-invariant exactness (`existsUnique_milnorK2Mod_rat_two_of_sum_eq_zero`).
4. **Concrete global witnesses and unquotiented non-injectivity sharpness**: explicit nonvanishing on $\{-1, -1\}_2$, $\{2, 3\}_2$, and $\{-1, 3\}_2$, vanishing on $\{-1, 2\}_2$ and $\{4, 3\}_2$, and non-injectivity of the unreduced homomorphism `SymbolMap.tateGaloisSymbolHom ℚ 2 _` witnessed by the order-$4$ symbol $2 \cdot \{2, 5\} \neq 0$ (`not_injective_tateGaloisSymbolHom_rat_two`).

**Main declarations**

- `PaperLib.TateGaloisSymbol.SymbolInjectivity.h2TwistedMuTrivialEquivMuNRep`, `PaperLib.TateGaloisSymbol.SymbolInjectivity.h2TwistedMuTrivialEquivMuNRep_tateGaloisSymbol`, `PaperLib.TateGaloisSymbol.SymbolInjectivity.tateGaloisSymbol_nonarchimedean_surjective`, `PaperLib.TateGaloisSymbol.SymbolInjectivity.tateGaloisSymbol_nonarchimedean_two_surjective`.
- `PaperLib.TateGaloisSymbol.SymbolInjectivity.subsingleton_h2_twistedMuSquare_of_finite`, `PaperLib.TateGaloisSymbol.SymbolInjectivity.tateGaloisSymbol_finiteField_bijective`, `PaperLib.TateGaloisSymbol.SymbolInjectivity.finiteFieldTateGaloisSymbolEquiv`.
- `PaperLib.TateGaloisSymbol.SymbolInjectivity.brBaseChange_tateGaloisSymbol`, `PaperLib.TateGaloisSymbol.SymbolInjectivity.brLocalization_fst_tateGaloisSymbol`, `PaperLib.TateGaloisSymbol.SymbolInjectivity.brLocalization_snd_tateGaloisSymbol`, `PaperLib.TateGaloisSymbol.SymbolInjectivity.tateGaloisSymbol_eq_zero_iff_forall_places`, `PaperLib.TateGaloisSymbol.SymbolInjectivity.tateGaloisSymbol_infiniteCompletion_two_bijective`, `PaperLib.TateGaloisSymbol.SymbolInjectivity.ker_milnorLocalMap_le_ker_tateGaloisSymbol`.
- `PaperLib.TateGaloisSymbol.SymbolInjectivity.finiteSymbolInvAt`, `PaperLib.TateGaloisSymbol.SymbolInjectivity.infiniteSymbolInvAt`, `PaperLib.TateGaloisSymbol.SymbolInjectivity.sum_localInv_tateGaloisSymbol_eq_zero`, `PaperLib.TateGaloisSymbol.SymbolInjectivity.not_exists_tateGaloisSymbol_single_finitePlace`.
- `PaperLib.TateGaloisSymbol.SymbolInjectivity.ratTateGaloisSymbolTwo_bijective`, `PaperLib.TateGaloisSymbol.SymbolInjectivity.ratTateGaloisSymbolTwoEquiv`, `PaperLib.TateGaloisSymbol.SymbolInjectivity.milnorK2Mod_rat_two_eq_zero_iff_forall_places`, `PaperLib.TateGaloisSymbol.SymbolInjectivity.existsUnique_milnorK2Mod_rat_two_of_sum_eq_zero`.
- `PaperLib.TateGaloisSymbol.SymbolInjectivity.tateGaloisSymbol_rat_two_neg_one_neg_one_ne_zero`, `PaperLib.TateGaloisSymbol.SymbolInjectivity.tateGaloisSymbol_rat_two_two_three_ne_zero`, `PaperLib.TateGaloisSymbol.SymbolInjectivity.tateGaloisSymbol_rat_two_neg_one_three_ne_zero`, `PaperLib.TateGaloisSymbol.SymbolInjectivity.not_injective_tateGaloisSymbolHom_rat_two`.

**Sources**: [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; Weibel 2013, *The K-book: An Introduction to Algebraic K-Theory*


### Twisted Roots-of-Unity Tensor Squares and Tate's Galois Symbol

`PaperLib.NumberTheory.ClassFieldTheory.TateGaloisSymbol.GaloisSymbolMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/TateGaloisSymbol/GaloisSymbolMap.lean) · 71 public theorems · 15 definitions · 1,106 lines

For a field $F$ and an integer $n \ge 0$, we construct the discrete diagonal Galois coefficient module $\mu_n^{\otimes 2}(F) = \mu_n(F^{\mathrm{sep}}) \otimes_{\mathbb{Z}/n\mathbb{Z}} \mu_n(F^{\mathrm{sep}})$ (`TwistedMuSquare F n`) together with its $G_F$-equivariant biadditive tensor pairing `twistedMuPairing F n`. When $F$ contains a primitive $n$-th root of unity $\zeta$, the Galois action on $\mu_n(F^{\mathrm{sep}})$ is trivial and $\zeta$ determines an equivariant additive isomorphism `twistedMuTrivialEquiv ζ hζ : TwistedMuSquare F n ≃+ KummerCoeff F n` intertwining `twistedMuPairing F n` with the Kummer cup pairing `kummerCupPairing ζ hζ`, and for $n = 2$ and $\mathrm{char}(F) \neq 2$, the canonical root $-1 \in F$ furnishes the root-choice-free equivalence `twistedMuTwoEquiv F` and the cohomological identification `h2TwistedMuTwoEquivBrTorsion F` onto the $2$-torsion subgroup $\mathrm{Br}(F)[2]$.

**Main declarations**

- `PaperLib.TateGaloisSymbol.SymbolMap.TwistedMuSquare`, `PaperLib.TateGaloisSymbol.SymbolMap.twistedMuTensorEquiv`, `PaperLib.TateGaloisSymbol.SymbolMap.twistedMuPairing`, `PaperLib.TateGaloisSymbol.SymbolMap.twistedMuPairing_smul`, `PaperLib.TateGaloisSymbol.SymbolMap.nsmul_eq_zero`, `PaperLib.TateGaloisSymbol.SymbolMap.twistedMuPairing_comm`.
- `PaperLib.TateGaloisSymbol.SymbolMap.twistedMuTrivialEquiv`, `PaperLib.TateGaloisSymbol.SymbolMap.twistedMuTrivialHom`, `PaperLib.TateGaloisSymbol.SymbolMap.twistedMuTrivialEquiv_pairing`, `PaperLib.TateGaloisSymbol.SymbolMap.h2TwistedMuTrivialEquivBrTorsion`, `PaperLib.TateGaloisSymbol.SymbolMap.twistedMuTwoEquiv`, `PaperLib.TateGaloisSymbol.SymbolMap.h2TwistedMuTwoEquivBrTorsion`.
- `PaperLib.TateGaloisSymbol.SymbolMap.kummerCupTwo`, `PaperLib.TateGaloisSymbol.SymbolMap.isSteinbergSymbol_kummerCupTwo`, `PaperLib.TateGaloisSymbol.SymbolMap.tateGaloisSymbolHom`, `PaperLib.TateGaloisSymbol.SymbolMap.nsmul_h2_twistedMuSquare_eq_zero`, `PaperLib.TateGaloisSymbol.SymbolMap.tateGaloisSymbol`, `PaperLib.TateGaloisSymbol.SymbolMap.tateGaloisSymbolHom_symbol`, `PaperLib.TateGaloisSymbol.SymbolMap.tateGaloisSymbol_mk_symbol`, `PaperLib.TateGaloisSymbol.SymbolMap.tateGaloisSymbolHom_normUnits_eq_zero`, `PaperLib.TateGaloisSymbol.SymbolMap.h2MuToBr_tateGaloisSymbolHom_symbol`, `PaperLib.TateGaloisSymbol.SymbolMap.tateGaloisSymbolHom_symbol_eq_zero_iff_mem_normGroup`.
- `PaperLib.TateGaloisSymbol.SymbolMap.tateGaloisSymbol_eq_zero_of_isSepClosed`, `PaperLib.TateGaloisSymbol.SymbolMap.tateGaloisSymbol_complex_eq_zero`, `PaperLib.TateGaloisSymbol.SymbolMap.tateGaloisSymbolHom_real_neg_one_ne_zero`, `PaperLib.TateGaloisSymbol.SymbolMap.tateGaloisSymbol_real_two_surjective`, `PaperLib.TateGaloisSymbol.SymbolMap.tateGaloisSymbol_real_two_bijective`, `PaperLib.TateGaloisSymbol.SymbolMap.kummerCupTwo_real_neg_one_sharpness`.

**Sources**: [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*; Weibel 2013, *The K-book: An Introduction to Algebraic K-Theory*


### Continuous Kummer Connecting Coboundary and Hilbert's Theorem 90

`PaperLib.NumberTheory.ClassFieldTheory.TateGaloisSymbol.KummerCoboundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/TateGaloisSymbol/KummerCoboundary.lean) · 79 public theorems · 16 definitions · 1,136 lines

For a field `F` with separable closure `SeparableClosure F`, profinite absolute Galois group `G_F = AbsoluteGaloisGroup F`, and an integer `m` invertible in `F` (in particular a prime power `m = p ^ n` when `ringChar F ≠ p`), the Kummer short exact sequence of discrete `G_F`-modules `1 → μ_m → (Fˢ)ˣ → (Fˢ)ˣ → 1` induces in degree zero the continuous Kummer connecting coboundary `δ_{F, m} : Fˣ → H¹_cont(G_F, μ_m)`. Together with Hilbert's Theorem 90 (`H¹_cont(G_F, (Fˢ)ˣ) = 0`), exactness of the continuous cohomology sequence identifies the kernel of `δ_{F, p^n}` with `(Fˣ)^{p^n}` and proves surjectivity onto `H¹_cont(G_F, μ_{p^n})`, yielding the Kummer connecting isomorphism `Fˣ ⧸ (Fˣ)^{p^n} ≃* H¹_cont(G_F, μ_{p^n})`.

**Main declarations**

- `KummerGalois.isUnit_prime_pow_of_ringChar_ne`, `KummerGalois.neZero_prime_pow`: prime-power invertibility in `F` when `ringChar F ≠ p`.
- `KummerGalois.coboundary`, `KummerGalois.primePowCoboundaryHom`, `KummerGalois.primePowCoboundary`: additive and prime-power Kummer connecting coboundaries.
- `KummerGalois.coboundaryIso`, `KummerGalois.primePowCoboundaryIso`, `KummerGalois.coboundaryAddIso`, `KummerGalois.primePowCoboundaryAddIso`: multiplicative and additive Kummer connecting isomorphisms `Fˣ ⧸ (Fˣ)^{p^n} ≃ H¹(G_F, μ_{p^n})`.
- `KummerGalois.primePowCoboundary_eq_zero_iff`, `KummerGalois.primePowCoboundary_surjective`, `KummerGalois.primePowCoboundary_eq_cocycleClass`, `KummerGalois.nsmul_primePowCoboundary_eq_zero`: kernel, surjectivity, cocycle formula, and `p ^ n`-torsion annihilation.
- `KummerGalois.resHom`, `KummerGalois.corHom`, `KummerGalois.levelChangeHom`, `KummerGalois.resHom_primePowCoboundary`, `KummerGalois.corHom_primePowCoboundary`, `KummerGalois.levelChangeHom_primePowCoboundary`: restriction, corestriction–norm, and prime-power level-change compatibilities.
- `KummerGalois.rat_coboundary_two_one_neg_one_ne_zero`, `KummerGalois.rat_coboundary_two_one_two_ne_zero`, `KummerGalois.rat_coboundary_two_one_neg_one_ne_two`, `KummerGalois.rat_coboundary_two_two_four_ne_zero`: classical `ℚ` witnesses at `p = 2, n = 1, 2`.
- `KummerGalois.subsingleton_H1_kummerCoeff_ratFunc`, `KummerGalois.nontrivial_powerQuotient_ratFunc`, `KummerGalois.not_injective_powerQuotient_to_H1_ratFunc`: characteristic-`p` failure over `RatFunc (ZMod p)`.

**Sources**: [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*


### Global $n$-Torsion Brauer Exactness, Omitted-Place Realization, and Kummer Reciprocity

`PaperLib.NumberTheory.ClassFieldTheory.TateGaloisSymbol.LocalGlobalBrauer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/TateGaloisSymbol/LocalGlobalBrauer.lean) · 70 public theorems · 13 definitions · 1,206 lines

Let $K$ be an algebraic number field and $n \ge 1$ a positive integer. Because $K$ has characteristic zero, $n$ is invertible in $K$, so the Kummer sequence identifies continuous degree-2 Galois cohomology $H^2(G_K, \mu_n)$ with the $n$-torsion subgroup $\mathrm{Br}(K)[n]$ of the cohomological Brauer group. Restricting the Albert--Brauer--Hasse--Noether exact sequence $$0 \longrightarrow \mathrm{Br}(K) \longrightarrow \bigoplus_v \mathrm{Br}(K_v) \xrightarrow{\sum_v \mathrm{inv}_v} \mathbb{Q}/\mathbb{Z} \longrightarrow 0$$ to $n$-torsion yields the complete local-to-global classification of $H^2(G_K, \mu_n)$ needed for Tate's calculation of $K_2(K)/n$ and the global Galois symbol:

1. **$n$-torsion cohomological Brauer identification and local invariants**: `PaperLib.TateGaloisSymbol.BrauerGlobal.h2MuNEquivBrTorsion`, `PaperLib.TateGaloisSymbol.BrauerGlobal.finiteH2InvAt`, `PaperLib.TateGaloisSymbol.BrauerGlobal.infiniteH2InvAt`, `PaperLib.TateGaloisSymbol.BrauerGlobal.h2Support`, together with $n$-torsion annihilation, archimedean $2$-torsion and complex vanishing, finiteness of ramification, and the global reciprocity sum formula `sum_finiteH2InvAt_add_sum_infiniteH2InvAt_eq_zero`.
2. **Global Hasse principle, exactness on $n$-torsion, and odd-exponent archimedean vanishing**: `PaperLib.TateGaloisSymbol.BrauerGlobal.eq_zero_of_forall_local_h2Inv_eq_zero`, `PaperLib.TateGaloisSymbol.BrauerGlobal.existsUnique_h2MuN_of_sum_eq_zero`, and `PaperLib.TateGaloisSymbol.BrauerGlobal.infiniteH2InvAt_eq_zero_of_odd`, showing that for odd $n$ (in particular odd prime powers $p^k$) global classes in $H^2(G_K, \mu_n)$ have trivial archimedean invariants everywhere and are uniquely determined by finitely supported $n$-torsion invariants of sum zero at finite primes.
3. **Global Kummer--Brauer symbol reciprocity and omitted-place projection isomorphisms**: `PaperLib.TateGaloisSymbol.BrauerGlobal.kummerH2Class`, global reciprocity and Hasse vanishing for `kummerBrauerClass`, the universal quadratic specialization `quadraticKummerH2Class` at $\zeta = -1$, the general omitted-finite-place additive equivalence `PaperLib.TateGaloisSymbol.BrauerGlobal.omittedFinitePlaceEquiv` for every number field $K$ and every $n \ge 1$ (plus `omittedFinitePlaceEquivOfOdd`), and the canonical omitted-infinite-place isomorphism `PaperLib.TateGaloisSymbol.BrauerGlobal.ratMuTwoFinitePlaceEquiv` identifying $H^2(G_{\mathbb{Q}}, \mu_2)$ with finitely supported $2$-torsion families over all rational primes.
4. **Sharpness and explicit $(2, 3)$-ramified global witnesses**: impossibility of single-place ramification `PaperLib.TateGaloisSymbol.BrauerGlobal.not_existsUnique_finiteH2InvAt_ne_zero` and explicit nonzero classes `PaperLib.TateGaloisSymbol.BrauerGlobal.ratTwoThreeClass` ramified exclusively at $(2)$ and $(3)$ over $\mathbb{Q}$, establishing `Nontrivial (continuousCohomology 2 (muNRep n K))` for every number field $K$ and every $n \ge 2$.

**Main declarations**

- `PaperLib.TateGaloisSymbol.BrauerGlobal.h2MuNEquivBrTorsion`: additive isomorphism $H^2(G_K, \mu_n) \simeq_+ \mathrm{Br}(K)[n]$.
- `PaperLib.TateGaloisSymbol.BrauerGlobal.finiteH2InvAt`, `PaperLib.TateGaloisSymbol.BrauerGlobal.infiniteH2InvAt`, `PaperLib.TateGaloisSymbol.BrauerGlobal.h2Support`: local invariant homomorphisms and finite ramification support on $H^2(G_K, \mu_n)$.
- `PaperLib.TateGaloisSymbol.BrauerGlobal.eq_zero_of_forall_local_h2Inv_eq_zero`: Hasse principle for $H^2(G_K, \mu_n)$.
- `PaperLib.TateGaloisSymbol.BrauerGlobal.existsUnique_h2MuN_of_sum_eq_zero`: unique realization of admissible $n$-torsion local invariants of sum zero.
- `PaperLib.TateGaloisSymbol.BrauerGlobal.infiniteH2InvAt_eq_zero_of_odd`, `PaperLib.TateGaloisSymbol.BrauerGlobal.existsUnique_h2MuN_of_odd_of_sum_eq_zero`: archimedean vanishing and purely nonarchimedean classification for odd $n$.
- `PaperLib.TateGaloisSymbol.BrauerGlobal.kummerH2Class`, `PaperLib.TateGaloisSymbol.BrauerGlobal.kummerBrauerClass_eq_zero_iff`: global Kummer cup-product reciprocity and local-global vanishing criterion.
- `PaperLib.TateGaloisSymbol.BrauerGlobal.omittedFinitePlaceEquiv`, `PaperLib.TateGaloisSymbol.BrauerGlobal.omittedFinitePlaceEquivOfOdd`, `PaperLib.TateGaloisSymbol.BrauerGlobal.ratMuTwoFinitePlaceEquiv`: omitted-place free realization isomorphisms.
- `PaperLib.TateGaloisSymbol.BrauerGlobal.ratTwoThreeClass`, `PaperLib.TateGaloisSymbol.BrauerGlobal.nontrivial_h2MuN`: explicit $(2,3)$-ramified rational cohomology classes and nontriviality for all $n \ge 2$.

**Sources**: [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*


### Tate's Local Galois Symbol on $K_2^{\mathrm{M}}/n$: Surjectivity and Real Bijectivity

`PaperLib.NumberTheory.ClassFieldTheory.TateGaloisSymbol.LocalSymbolImage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/TateGaloisSymbol/LocalSymbolImage.lean) · 73 public theorems · 9 definitions · 1,080 lines

For a field $K$ containing a primitive $n$-th root of unity $\zeta \in \mu_n(K)$, Tate's local Galois symbol sends a pure degree-$2$ Milnor symbol $\{a, b\} \in K_2^{\mathrm{M}}(K)$ to the cup product $(a) \smile_\zeta (b) \in H^2(G_K, \mu_n)$ of the Kummer classes of $a, b \in K^\times$ along the chosen-root pairing $\mu_n \times \mu_n \to \mu_n$. By Tate's Steinberg theorem for cup products of Kummer classes and universal $n$-torsion of $H^2(G_K, \mu_n)$, this map factors canonically through an additive homomorphism $h_{K, n, \zeta} : K_2^{\mathrm{M}}(K) / n K_2^{\mathrm{M}}(K) \to H^2(G_K, \mu_n)$.

**Main declarations**

- `PaperLib.TateGaloisSymbol.LocalImage.quotMilnorKTwoMk`: canonical reduction map $K_2^{\mathrm{M}}(F) \to_+ K_2^{\mathrm{M}}(F) / m K_2^{\mathrm{M}}(F)$.
- `PaperLib.TateGaloisSymbol.LocalImage.cyclotomicMilnorCupHom`: cyclotomic Milnor--Galois cup homomorphism $K_2^{\mathrm{M}}(K) \to_+ H^2(G_K, \mu_n)$.
- `PaperLib.TateGaloisSymbol.LocalImage.cyclotomicMilnorCupModHom`: descended homomorphism $K_2^{\mathrm{M}}(K) / n K_2^{\mathrm{M}}(K) \to_+ H^2(G_K, \mu_n)$.
- `PaperLib.TateGaloisSymbol.LocalImage.exists_pow_pred_not_mem_powerSubgroup`: existence of a uniformizer unit $u \in K^\times$ with $u^{p^{n-1}} \notin (K^\times)^{p^n}$ for $n \ge 1$.
- `PaperLib.TateGaloisSymbol.LocalImage.localMilnorInvariantHom`: composite Brauer-invariant local symbol homomorphism $K_2^{\mathrm{M}}(K) / m K_2^{\mathrm{M}}(K) \to_+ \mathbb{Z}/m\mathbb{Z}$.
- `PaperLib.TateGaloisSymbol.LocalImage.cyclotomicMilnorCupModHom_surjective`: unconditional surjectivity of $h_{K, p^n, \zeta}$ over any nonarchimedean local field containing $\mu_{p^n}$.
- `PaperLib.TateGaloisSymbol.LocalImage.realClosedHilbertModHom`, `PaperLib.TateGaloisSymbol.LocalImage.realClosedHilbertModEquiv`: mod-$2$ Hilbert homomorphism and isomorphism $K_2^{\mathrm{M}}(R) / 2 K_2^{\mathrm{M}}(R) \simeq_+ \mathbb{Z}/2\mathbb{Z}$ over ordered real closed fields.
- `PaperLib.TateGaloisSymbol.LocalImage.realH2MuTwoEquivZMod`, `PaperLib.TateGaloisSymbol.LocalImage.cyclotomicMilnorCupModHom_real_bijective`, `PaperLib.TateGaloisSymbol.LocalImage.cyclotomicMilnorCupModEquivReal`: bijectivity and canonical equivalence $K_2^{\mathrm{M}}(\mathbb{R}) / 2 K_2^{\mathrm{M}}(\mathbb{R}) \simeq_+ H^2(G_{\mathbb{R}}, \mu_2)$.
- `PaperLib.TateGaloisSymbol.LocalImage.subsingleton_quotSMulTop_milnorK2_realClosed_of_odd`, `PaperLib.TateGaloisSymbol.LocalImage.subsingleton_quotSMulTop_two_milnorK2_complex`: sharpness counterexamples for odd exponents over real closed fields and mod $2$ over $\mathbb{C}$.

**Sources**: [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*


### Rational Archimedean Sign, Tame Residue Homomorphisms, and Milnor's Euclidean Filtration

`PaperLib.NumberTheory.ClassFieldTheory.TateGaloisSymbol.MilnorFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/TateGaloisSymbol/MilnorFiltration.lean) · 46 public theorems · 12 definitions · 1,125 lines

We construct the local symbol homomorphisms on $K_2^{\mathrm{M}}(\mathbb{Q})$ and prove the ascending filtration steps of Milnor's Euclidean descent following J. Milnor (*Introduction to Algebraic K-Theory*, Annals of Mathematics Studies 72, Princeton University Press, 1971, Theorem 11.6) and J. Tate (*Relations between $K_2$ and Galois cohomology*, Invent. Math. 36, 1976, \S 1):

1. **Archimedean sign homomorphism**: from `ratArchimedeanSignSymbol` ($(a, b)_\infty = -1$ iff $a < 0 \land b < 0$, agreeing with the Hilbert symbol over any ordered real closed field extension of $\mathbb{Q}$) we induce `ratArchimedeanSignHom : MilnorKGroup ℚ 2 →+ ZMod 2`.
2. **Odd-prime tame homomorphisms and global map**: for each odd prime `p : OddPrime`, composing `TauCeti.ratPrimeTameHom` with $\kappa_{(p)} \simeq \mathbb{Z}/p\mathbb{Z}$ yields `ratOddPrimeTameHom p` with finite support across `OddPrime`, assembling into `ratOddTameDirectSumHom` and `tateGaussHom`.
3. **Milnor's Euclidean filtration**: we define `boundedRatUnits m` and `milnorFiltration m`, prove exhaustion of $\mathbb{Q}^\times$ and $K_2^{\mathrm{M}}(\mathbb{Q})$, compute `milnorFiltration` for $m \le 2$ and composite steps, and execute Milnor's Euclidean division argument $x y = (m + 1) q + z$ at every odd prime $p = m + 1 \ge 3$ to prove `mem_milnorFiltration_of_tame_eq_zero` and `milnorFiltrationOddPrimeQuotEquiv`.

**Main declarations**

- `PaperLib.TateGaloisSymbol.RationalIso.ratArchimedeanSignSymbol`, `PaperLib.TateGaloisSymbol.RationalIso.ratArchimedeanSignHom`, `PaperLib.TateGaloisSymbol.RationalIso.OddPrime`, `PaperLib.TateGaloisSymbol.RationalIso.ratModPrimeTameHom`, `PaperLib.TateGaloisSymbol.RationalIso.ratOddPrimeTameHom`, `PaperLib.TateGaloisSymbol.RationalIso.ratOddTameDirectSumHom`, `PaperLib.TateGaloisSymbol.RationalIso.tateGaussHom`.
- `PaperLib.TateGaloisSymbol.RationalIso.boundedRatUnits`, `PaperLib.TateGaloisSymbol.RationalIso.milnorFiltration`, `PaperLib.TateGaloisSymbol.RationalIso.iSup_milnorFiltration_eq_top`, `PaperLib.TateGaloisSymbol.RationalIso.milnorFiltration_two_eq_zmultiples`, `PaperLib.TateGaloisSymbol.RationalIso.card_milnorFiltration_two`, `PaperLib.TateGaloisSymbol.RationalIso.mem_milnorFiltration_of_tame_eq_zero`, `PaperLib.TateGaloisSymbol.RationalIso.milnorFiltrationOddPrimeQuotEquiv`, `PaperLib.TateGaloisSymbol.RationalIso.card_milnorFiltration_oddPrime_quot`.

**Sources**: [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*; [Bass & Tate 1973](https://doi.org/10.1007/bfb0073733), *The Milnor ring of a global field*


### Functoriality, Mod-$m$ Quotients, and Finite-Field Vanishing for $K_2^{\mathrm{M}}$

`PaperLib.NumberTheory.ClassFieldTheory.TateGaloisSymbol.MilnorSymbolMod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/TateGaloisSymbol/MilnorSymbolMod.lean) · 76 public theorems · 18 definitions · 1,367 lines

For an arbitrary field $F$, this module develops the functorial, Galois-equivariant, mod-$m$ quotient, divisible tensor-twist, and finite-field vanishing theory of Milnor's second $K$-group $K_2^{\mathrm{M}}(F)$ underlying Tate's Galois symbol on number fields:

1. **Covariant functoriality and Galois module action**: `milnorK2Map`, `milnorK2Map_symbol`, `milnorK2Map_id`, `milnorK2Map_comp`, `milnorK2Equiv`, and `galoisMilnorK2Action` with fixed-point inclusion `milnorK2Map_algebraMap_mem_fixedPoints`.
2. **Mod-$m$ Milnor $K_2$ quotients and universal $m$-torsion Steinberg property**: `MilnorK2Mod`, `mkMod`, `modSymbol`, exactness `exact_nsmul_mkMod`, power vanishing `modSymbol_pow_left` and `modSymbol_pow_right`, universal $m$-torsion equivalences `milnorK2ModTorsionLiftEquiv` and `milnorK2ModLiftEquiv`, functoriality `milnorK2ModMap`, and surjective reduction maps `milnorK2ModReduce`.
3. **Divisible tensor twists and torsion annihilation**: torsion and $p$-power root-of-unity annihilation in $K_2^{\mathrm{M}}(F) \otimes_{\mathbb{Z}} D$ (`tmul_eq_zero_of_isOfFinAddOrder`, `tmul_eq_zero_of_pow_eq_one`), the tensor comparison `milnorK2TensorZModEquiv`, and the diagonal Galois `DistribMulAction` `galoisMilnorK2TensorAction`.
4. **Steinberg's finite-field vanishing and rational sharpness**: `exists_nonsquare_one_sub_nonsquare`, `subsingleton_milnorKGroup_two_of_fintype`, `subsingleton_milnorK2Mod_of_fintype`, finite-field vanishing over $\mathbb{F}_5$ and $\mathbb{F}_7$, and surjective mod-$2$ $p$-adic tame maps `ratPrimeModTwoTameHom` proving `Nontrivial (MilnorK2Mod ℚ 2)` and `Infinite (MilnorK2Mod ℚ 2)`.

**Main declarations**

- `PaperLib.TateGaloisSymbol.MilnorMod.hom_ext`, `PaperLib.TateGaloisSymbol.MilnorMod.milnorK2Map`, `PaperLib.TateGaloisSymbol.MilnorMod.milnorK2Map_symbol`, `PaperLib.TateGaloisSymbol.MilnorMod.milnorK2Map_id`, `PaperLib.TateGaloisSymbol.MilnorMod.milnorK2Map_comp`, `PaperLib.TateGaloisSymbol.MilnorMod.milnorK2Equiv`, `PaperLib.TateGaloisSymbol.MilnorMod.galoisMilnorK2Action`, `PaperLib.TateGaloisSymbol.MilnorMod.milnorK2Map_algebraMap_mem_fixedPoints`.
- `PaperLib.TateGaloisSymbol.MilnorMod.MilnorK2Mod`, `PaperLib.TateGaloisSymbol.MilnorMod.mkMod`, `PaperLib.TateGaloisSymbol.MilnorMod.modSymbol`, `PaperLib.TateGaloisSymbol.MilnorMod.nsmul_eq_zero_milnorK2Mod`, `PaperLib.TateGaloisSymbol.MilnorMod.exact_nsmul_mkMod`, `PaperLib.TateGaloisSymbol.MilnorMod.modSymbol_pow_left`, `PaperLib.TateGaloisSymbol.MilnorMod.modSymbol_pow_right`, `PaperLib.TateGaloisSymbol.MilnorMod.milnorK2ModTorsionLiftEquiv`, `PaperLib.TateGaloisSymbol.MilnorMod.milnorK2ModLiftEquiv`, `PaperLib.TateGaloisSymbol.MilnorMod.milnorK2ModMap`, `PaperLib.TateGaloisSymbol.MilnorMod.milnorK2ModReduce`, `PaperLib.TateGaloisSymbol.MilnorMod.milnorK2ModReduce_surjective`.
- `PaperLib.TateGaloisSymbol.MilnorMod.tmul_eq_zero_of_isOfFinAddOrder`, `PaperLib.TateGaloisSymbol.MilnorMod.tmul_eq_zero_of_pow_eq_one`, `PaperLib.TateGaloisSymbol.MilnorMod.milnorK2TensorZModEquiv`, `PaperLib.TateGaloisSymbol.MilnorMod.galoisMilnorK2TensorAction`, `PaperLib.TateGaloisSymbol.MilnorMod.galoisMilnorK2Tensor_smul_symbol_tmul`.
- `PaperLib.TateGaloisSymbol.MilnorMod.exists_nonsquare_one_sub_nonsquare`, `PaperLib.TateGaloisSymbol.MilnorMod.subsingleton_milnorKGroup_two_of_fintype`, `PaperLib.TateGaloisSymbol.MilnorMod.subsingleton_milnorK2Mod_of_fintype`, `PaperLib.TateGaloisSymbol.MilnorMod.subsingleton_milnorK2Mod_zmod_five`, `PaperLib.TateGaloisSymbol.MilnorMod.subsingleton_milnorKGroup_two_zmod_seven`, `PaperLib.TateGaloisSymbol.MilnorMod.ratPrimeModTwoTameHom`, `PaperLib.TateGaloisSymbol.MilnorMod.ratPrimeModTwoTameHom_surjective`, `PaperLib.TateGaloisSymbol.MilnorMod.nontrivial_milnorK2Mod_rat_two`, `PaperLib.TateGaloisSymbol.MilnorMod.infinite_milnorK2Mod_rat_two`.

**Sources**: [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*; Weibel 2013, *The K-book: An Introduction to Algebraic K-Theory*


### Dyadic-Omitted Rational $H^2$ Coordinates and Upper-Triangular Generator Diagonalization

`PaperLib.NumberTheory.ClassFieldTheory.TateGaloisSymbol.RationalSymbolBijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/TateGaloisSymbol/RationalSymbolBijection.lean) · 25 public theorems · 4 definitions · 813 lines

To establish the unconditional global bijectivity of Tate's quadratic Galois symbol $$h_{\mathbb{Q}, 2} : K_2^{\mathrm{M}}(\mathbb{Q}) / 2 K_2^{\mathrm{M}}(\mathbb{Q}) \longrightarrow H^2(G_{\mathbb{Q}}, \mu_2^{\otimes 2})$$ following J. Tate (*Relations between $K_2$ and Galois cohomology*, Invent. Math. **36**, 1976, §1--§2) and J. Milnor (*Introduction to Algebraic K-Theory*, Princeton University Press, 1971, §11), this module constructs the canonical dyadic-omitted coordinate isomorphism on $H^2(G_{\mathbb{Q}}, \mu_2^{\otimes 2})$, bridges its coordinates on pure rational Milnor symbols with local Hilbert invariants, and proves the abstract upper-triangular generator diagonalization criterion on $\mathbb{Z}/2\mathbb{Z} \times \bigoplus_{p \neq 2} \mathbb{Z}/2\mathbb{Z}$:

1. **Non-dyadic rational prime bijection and dyadic-omitted $H^2$ coordinates**: `oddRatPlaceEquiv` identifies `{v : HeightOneSpectrum (𝓞 ℚ) // v ≠ ratPrimeTwo}` with `RationalIso.OddPrime` via `Rat.HeightOneSpectrum.primesEquiv`, and combining `zmodEquivTorsionByRatAddCircle`, `ratArchimedeanH2InvariantsTwoEquiv`, `SymbolMap.h2TwistedMuTwoEquivBrTorsion`, `BrauerGlobal.h2MuNEquivBrTorsion`, and `BrauerGlobal.omittedFinitePlaceEquiv` yields `ratH2TwistedMuTwoCoordEquiv` identifying $H^2(G_{\mathbb{Q}}, \mu_2^{\otimes 2})$ with $\mathbb{Z}/2\mathbb{Z} \times \bigoplus_{p \neq 2} \mathbb{Z}/2\mathbb{Z}$.
2. **Odd-prime Hilbert invariant bridge on rational symbols**: `ratH2CoordEquiv_modSymbol_fst` and `ratH2CoordEquiv_modSymbol_snd` identify the archimedean and odd-prime coordinates of $h_{\mathbb{Q}, 2}(\{a, b\}_2)$ with `infiniteHilbertInvariantAt` and `finiteHilbertInvariantAt`, yielding tame integral unit vanishing `finiteHilbertInvariantAt_oddPrime_int_int_of_not_dvd`, quadratic nonresidue ramification `finiteHilbertInvariantAt_oddPrime_of_not_isSquare`, and the $3$-adic evaluation `finiteHilbertInvariantAt_oddPrime_neg_one_three`.
3. **Upper-triangular generator family and endomorphism bijectivity**: `ratH2CoordEquiv_neg_one_neg_one` evaluates $\{-1, -1\}_2$ to $(1, 0)$, `exists_oddPrime_upperTriangular_modSymbol` constructs for every odd prime $p$ a pure symbol $\{u_p, p\}_2$ that is strictly `<`-upper-triangular with diagonal entry $1$ on both the Milnor and Galois sides, and `bijective_of_upperTriangular_generators` deduces bijectivity of any additive endomorphism admitting such a generator system.

**Main declarations**

- `PaperLib.TateGaloisSymbol.RationalBijection.oddRatPlaceEquiv`, `PaperLib.TateGaloisSymbol.RationalBijection.zmodEquivTorsionByRatAddCircle`, `PaperLib.TateGaloisSymbol.RationalBijection.ratArchimedeanH2InvariantsTwoEquiv`, `PaperLib.TateGaloisSymbol.RationalBijection.ratH2TwistedMuTwoCoordEquiv`.
- `PaperLib.TateGaloisSymbol.RationalBijection.ratH2CoordEquiv_modSymbol_fst`, `PaperLib.TateGaloisSymbol.RationalBijection.ratH2CoordEquiv_modSymbol_snd`, `RationalBijection.finiteHilbertInvariantAt_oddPrime_int_int_of_not_dvd`, `PaperLib.TateGaloisSymbol.RationalBijection.finiteHilbertInvariantAt_oddPrime_of_not_isSquare`, `PaperLib.TateGaloisSymbol.RationalBijection.finiteHilbertInvariantAt_oddPrime_neg_one_three`.
- `PaperLib.TateGaloisSymbol.RationalBijection.ratH2CoordEquiv_neg_one_neg_one`, `PaperLib.TateGaloisSymbol.RationalBijection.exists_oddPrime_upperTriangular_modSymbol`, `PaperLib.TateGaloisSymbol.RationalBijection.exists_nsmul_add_finset_sum_of_upperTriangular`, `PaperLib.TateGaloisSymbol.RationalBijection.bijective_of_upperTriangular_generators`.

**Sources**: [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*


### Tate--Gauss--Milnor Determination of $K_2^{\mathrm{M}}(\mathbb{Q})$ and Mod-$2$ Structure

`PaperLib.NumberTheory.ClassFieldTheory.TateGaloisSymbol.RationalSymbolIso` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/TateGaloisSymbol/RationalSymbolIso.lean) · 28 public theorems · 4 definitions · 684 lines

Building on `PaperLib.NumberTheory.KTheory.TateGaloisSymbol.MilnorFiltration`, we establish the complete determination of $K_2^{\mathrm{M}}(\mathbb{Q})$ following J. Milnor (*Introduction to Algebraic K-Theory*, Annals of Mathematics Studies 72, Princeton University Press, 1971, Theorem 11.6) and J. Tate (*Relations between $K_2$ and Galois cohomology*, Invent. Math. 36, 1976, \S 1):

1. **Tate--Gauss--Milnor isomorphism**: descending along `milnorFiltration` proves injectivity of `tateGaussHom`, and triangular induction on odd primes proves surjectivity, yielding `tateGaussEquiv : MilnorKGroup ℚ 2 ≃+ ZMod 2 × (Π₀ p : OddPrime, Additive (ZMod p.1)ˣ)`.
2. **Unconditional torsion and divisible tensor vanishing**: every element of $K_2^{\mathrm{M}}(\mathbb{Q})$ has finite additive order (`isAddTorsion_milnorK2_rat`), so $K_2^{\mathrm{M}}(\mathbb{Q}) \otimes_{\mathbb{Z}} D$ is a subsingleton for every $\mathbb{N}$-divisible abelian group $D$ (`subsingleton_tensorProduct_milnorK2_rat`).
3. **Explicit mod-$2$ decomposition**: reducing modulo $2$ via the quadratic character at each odd prime yields `ratMilnorK2ModTwoEquiv` identifying $K_2^{\mathrm{M}}(\mathbb{Q}) / 2$ with $\mathbb{Z}/2\mathbb{Z} \times \bigoplus_{p \neq 2} \mathbb{Z}/2\mathbb{Z}$.
4. **Concrete witnesses and non-$2$-torsion sharpness**: we evaluate $\{-1, -1\}$ (order $2$), $\{2, 3\}$ (order $2$), and $\{2, 5\}$ (exact order $4$, witnessing $2 \cdot \{2, 5\} \neq 0$).

**Main declarations**

- `PaperLib.TateGaloisSymbol.RationalIso.injective_tateGaussHom`, `PaperLib.TateGaloisSymbol.RationalIso.surjective_tateGaussHom`, `PaperLib.TateGaloisSymbol.RationalIso.bijective_tateGaussHom`, `PaperLib.TateGaloisSymbol.RationalIso.tateGaussEquiv`.
- `PaperLib.TateGaloisSymbol.RationalIso.isAddTorsion_milnorK2_rat`, `PaperLib.TateGaloisSymbol.RationalIso.subsingleton_tensorProduct_milnorK2_rat`, `PaperLib.TateGaloisSymbol.RationalIso.subsingleton_tensorProduct_milnorK2_rat_rat`, `PaperLib.TateGaloisSymbol.RationalIso.subsingleton_quotSMulTop_oddPrime_zmodTwo`.
- `PaperLib.TateGaloisSymbol.RationalIso.oddPrimeModTwoHom`, `PaperLib.TateGaloisSymbol.RationalIso.oddPrimeUnitsModTwoEquiv`, `PaperLib.TateGaloisSymbol.RationalIso.ratMilnorK2ModTwoEquiv`.
- `PaperLib.TateGaloisSymbol.RationalIso.addOrderOf_milnorSymbolTwo_two_five`, `PaperLib.TateGaloisSymbol.RationalIso.ratMilnorK2ModTwoEquiv_two_five_ne_zero`, `PaperLib.TateGaloisSymbol.RationalIso.exists_milnorK2_rat_two_smul_ne_zero`.

**Sources**: [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*; [Bass & Tate 1973](https://doi.org/10.1007/bfb0073733), *The Milnor ring of a global field*


### Tate's Continuous Galois Symbol on Milnor $K_2$ and Local Tame Compatibility

`PaperLib.NumberTheory.ClassFieldTheory.TateGaloisSymbol.SymbolSynthesis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/TateGaloisSymbol/SymbolSynthesis.lean) · 78 public theorems · 16 definitions · 1,294 lines

For a field $F$ and an integer $m$ invertible in $F$ (in particular $m = p^n$ for a prime $p \ne \mathrm{char}(F)$), Tate's cup-product Steinberg theorem shows that the continuous Kummer cup pairing $(a, b) \mapsto \delta_{F, m}(a) \smile \delta_{F, m}(b)$ in $H^2(G_F, \mu_m^{\otimes 2})$ is an additive Steinberg map annihilated by $m$. By the universal property of Milnor's second $K$-group $K_2^{\mathrm{M}}(F)$ and its mod-$m$ quotient $K_2^{\mathrm{M}}(F)/m$, it descends canonically to the **Tate continuous Galois symbol** `TateGaloisSymbol.galoisSymbol : MilnorK2Mod F m →+ H²(G_F, μ_m^{⊗ 2})` and its prime-power specialization `TateGaloisSymbol.tateSymbol` (Tate 1976, Theorem 2.1, Weibel 2013, Ch. III.6, and Milnor 1971, §§11–12), proved unconditionally under standard Lean axioms.

**Main declarations**

- **Induced Tate continuous Galois symbol**: `TateGaloisSymbol.isSteinbergMap_kummerCup`, `TateGaloisSymbol.isSteinbergMap_primePowKummerCup`, `TateGaloisSymbol.galoisSymbolRaw`, `TateGaloisSymbol.galoisSymbol`, `TateGaloisSymbol.tateSymbol`, `TateGaloisSymbol.tateSymbol_symbol`, `TateGaloisSymbol.tateSymbol_comp_mk`, `TateGaloisSymbol.nsmul_tateSymbol_eq_zero`, `TateGaloisSymbol.tateSymbol_norm_eq_zero`, `TateGaloisSymbol.tateSymbol_eq_zero_of_isAlgClosed`, `TateGaloisSymbol.tateSymbol_eq_zero_of_finite`.
- **Primitive-root contraction & Brauer $p^n$-torsion symbol**: `TateGaloisSymbol.untwistedGaloisSymbol`, `TateGaloisSymbol.brauerGaloisSymbol`, `TateGaloisSymbol.brauerTateSymbol`, `TateGaloisSymbol.brauerTateSymbol_symbol`, `TateGaloisSymbol.ker_brauerTateSymbol`, `TateGaloisSymbol.tateSymbol_symbol_eq_zero_iff_kummerBrauerClass_eq_zero`, `TateGaloisSymbol.tateSymbol_two_one_symbol_eq_zero_iff_hilbertSymbol_eq_one`.
- **Local tame descent & commuting tame-compatibility diagram away from $p$**: `TateGaloisSymbol.isMulSteinbergMap_localTameSymbol`, `TateGaloisSymbol.localMilnorTameSymbol`, `TateGaloisSymbol.localMilnorTameMod`, `TateGaloisSymbol.normResidueSymbol_eq_one_of_add_eq_one`, `TateGaloisSymbol.localNormResidueMilnorHom`, `TateGaloisSymbol.residueRootsHom_localNormResidueMilnorHom_mk`, `TateGaloisSymbol.residueRootsHom_localNormResidueMilnorHom`, `TateGaloisSymbol.localNormResidueMilnorHom_eq_zero_iff`, `TateGaloisSymbol.localNormResidueQuotientEquiv`, `TateGaloisSymbol.localHilbertMilnorHom`, `TateGaloisSymbol.coe_toMul_localHilbertMilnorHom_mk_eq_quadraticChar`.
- **Classical witnesses & sharpness counterexamples**: `TateGaloisSymbol.tateSymbol_real_neg_one_neg_one_ne_zero`, `TateGaloisSymbol.milnorK2Mod_real_two_symbol_neg_one_ne_zero`, `TateGaloisSymbol.milnorK2_real_symbol_neg_one_ne_zero`, `TateGaloisSymbol.padicThree_milnor_tame_nontrivial`, `TateGaloisSymbol.subsingleton_H2_muTensorTwo_ratFunc`, `TateGaloisSymbol.padicTwo_wild_unit_unit_milnor_counterexample`, `TateGaloisSymbol.padicTwo_not_exists_tame_factorization_tateSymbol`.

**Sources**: [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*; Weibel 2013, *The K-book: An Introduction to Algebraic K-Theory*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*


### Local Tame Compatibility of the Galois Symbol Away from `p`

`PaperLib.NumberTheory.ClassFieldTheory.TateGaloisSymbol.TameCompatibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/TateGaloisSymbol/TameCompatibility.lean) · 58 public theorems · 6 definitions · 1,342 lines

For a nonarchimedean local field `K` with valuation ring `𝒪[K]`, maximal ideal `𝓂[K]`, finite residue field `𝓀[K]` of cardinality `q = Nat.card 𝓀[K]`, and normalized discrete valuation `localOrd K : Kˣ → ℤ`, this module develops the local discrete valuation tame symbol `localTameSymbol K : Kˣ → Kˣ → 𝓀[K]ˣ` and proves its exact compatibility with the cohomological local symbol, the Artin-normalized degree-`m` norm-residue symbol, and the quadratic Hilbert symbol whenever the exponent `m` (in particular `m = p ^ n`) is coprime to `ringChar 𝓀[K]`.

**Main declarations**

- `TateTameCompat.localOrd`, `TateTameCompat.unitResidue`, `TateTameCompat.localTameSymbol`: additively normalized valuation, unit reduction, and discrete valuation tame symbol with bimultiplicativity, antisymmetry, and Steinberg relation `TateTameCompat.localTameSymbol_eq_one_of_add_eq_one`.
- `TateTameCompat.tamePowerChar`, `TateTameCompat.tamePowerChar_eq_one_iff_mem_powerSubgroup`: the Kummer power character `x ↦ x ^ ((Nat.card F - 1) / m)` and its `m`-th power kernel.
- `TateTameCompat.residueRootsEquiv`, `TateTameCompat.residueRootsHom`: Henselian reduction of `m`-th roots of unity away from `ringChar 𝓀[K]` and divisibility `m ∣ Nat.card 𝓀[K] - 1`.
- `TateTameCompat.tame_unit_vanishing_prime_pow`: simultaneous vanishing of `localTameSymbol` and cohomological `localSymbol` on `unitFiltration K 0` for `m = p ^ n` away from `p`.
- `TateTameCompat.residueRootsHom_normResidueSymbol_eq_tamePowerChar`, `TateTameCompat.residueRootsHom_normResidueSymbol_prime_pow`: exact tame factorization of `TauCeti.normResidueSymbol K m a b` as `(localTameSymbol K b a) ^ ((Nat.card 𝓀[K] - 1) / m)`.
- `TateTameCompat.hilbertSymbol_eq_quadraticChar_localTameSymbol`: odd-residue `p = 2` Hilbert symbol formula via `quadraticChar 𝓀[K] (localTameSymbol K a b)`.
- `TateTameCompat.padicThree_tame_nontrivial`, `TateTameCompat.padicTwo_wild_unit_unit_counterexample`, `TateTameCompat.padicTwo_not_tame_factorization`: ternary witness at `(2, 3)` over `ℚ_[3]` and wild-ramification sharpness counterexample at `(-1, -1)` over `ℚ_[2]`.

**Sources**: [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*


### Archimedean Unramifiedness of Normal Closures and Narrow Class Extension

`PaperLib.NumberTheory.ClassFieldTheory.UnramifiedClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldTheory/UnramifiedClosure.lean) · 30 public theorems · 2 definitions · 571 lines

This module establishes the stability of unramifiedness at all infinite places under algebra equivalences, Galois conjugates, arbitrary composita, and normal closures of field extensions, together with domain-authentic positive and negative quadratic number-field witnesses over `ℚ`. It then constructs the narrow ideal-class extension homomorphism `Cl⁺(K) →* Cl⁺(L)` along an arbitrary extension of algebraic number fields `L/K` and proves its functoriality, compatibility with the forgetful map `Cl⁺ → Cl`, intertwining with idele-class extension via the narrow ray-class quotients, and the idelic criterion for narrow capitulation.

**Main declarations**

- `NumberField.isUnramifiedAtInfinitePlaces_of_ringEquiv`, `NumberField.isUnramifiedAtInfinitePlaces_of_algEquiv`, `NumberField.isUnramifiedAtInfinitePlaces_iff_of_algEquiv`, `NumberField.isUnramifiedAtInfinitePlaces_map_algHom_iff`, `NumberField.isUnramifiedAtInfinitePlaces_map_iff`, `NumberField.isUnramifiedAtInfinitePlaces_of_forall_iSup`, `NumberField.isUnramifiedAtInfinitePlaces_iSup_iff`, `NumberField.isUnramifiedAtInfinitePlaces_sup_iff`, `NumberField.isUnramifiedAtInfinitePlaces_normalClosure_iff`: stability of `NumberField.IsUnramifiedAtInfinitePlaces` under field and algebra equivalences, field embeddings, automorphism conjugates, arbitrary and binary composita, and normal closures.
- `TauCeti.Multiquadratic.isTotallyReal_candidateGenusFieldBase_iff`, `TauCeti.Multiquadratic.isUnramifiedAtInfinitePlaces_candidateGenusFieldBase_iff`, `TauCeti.Multiquadratic.nontrivial_aut_candidateGenusFieldBase`, `NumberField.exists_nontrivial_gal_isUnramifiedAtInfinitePlaces`, `NumberField.exists_nontrivial_gal_not_isUnramifiedAtInfinitePlaces`, `NumberField.subsingleton_classGroup_rat`, `NumberField.classNumber_candidateGenusFieldBase_neg_five`: sign characterization of archimedean unramifiedness on quadratic bases `ℚ(√d)/ℚ` for squarefree `d`, explicit `[Nontrivial]` positive (`ℚ(√5)/ℚ`) and negative (`ℚ(√-5)/ℚ`) witnesses, triviality of `Cl(𝓞 ℚ)`, and the class-number-`2` computation for `ℚ(√-5)`.
- `NumberField.NarrowClassGroup.narrowPrincipalSubgroup_le_ker_extended`, `NumberField.NarrowClassGroup.extendedHom`, `NumberField.NarrowClassGroup.extendedHom_def`, `NumberField.NarrowClassGroup.extendedHom_mk`, `NumberField.NarrowClassGroup.extendedHom_mk0`, `NumberField.NarrowClassGroup.toClassGroup_extendedHom`, `NumberField.NarrowClassGroup.extendedHom_self`, `NumberField.NarrowClassGroup.extendedHom_comp`, `NumberField.NarrowClassGroup.extendedHom_comp_apply`, `NumberField.NarrowClassGroup.instSubsingletonRat`, `NumberField.NarrowClassGroup.extendedHom_rat_eq_one`, `NumberField.NarrowClassGroup.extendedHom_self_ne_one`, `NumberField.NarrowClassGroup.nontrivial_narrowClassGroup_candidateGenusFieldBase_neg_five`: the narrow ideal-class extension homomorphism `Cl⁺(K) →* Cl⁺(L)`, its evaluation and tower APIs, triviality over `ℚ`, and non-triviality over `ℚ(√-5)`.
- In `TauCeti.GlobalNumberFields`: `ideleExtension_mem_ideleCongrOneSubgroup_narrowModulus`, `narrowEquivNarrowClassGroup_rayClassQuotient_ideleClassExtension`, `narrowExtendedHom_eq_one_iff_forall_ideleClassExtension_mem_raySubgroup`: preservation of narrow congruence under idele extension, intertwining of `ideleClassExtension` with `NarrowClassGroup.extendedHom`, and the idelic criterion for trivial narrow extension.

**Literature-linked results**

- *theorem, exact match* — Ideal extension homomorphism between narrow ideal class groups along a number field extension. (1 declaration; Neukirch 1999; Gras 2003; Janusz 1995)
- *theorem, exact match* — Idelic characterization of the narrow class group extension kernel in terms of ray-class subgroups. (7 declarations; Neukirch 1999; Gras 2003; Janusz 1995)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Janusz 1995](https://doi.org/10.1090/gsm/007), *Algebraic Number Fields*; [Gras 2003](https://doi.org/10.1007/978-3-662-11323-3), *Class Field Theory*


