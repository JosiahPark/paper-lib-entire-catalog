# Iwasawa Theory

Area `PaperLib.NumberTheory.IwasawaTheory` of DeepMind's PaperLib: 15 modules, 808 public theorems, 287 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CharacteristicClassnumberMatch` | 21 | Iwasawa's Analytic Class-Number Upgrade to Exact Characteristic Equality |
| `ClassnumberMatch/FittingDivisibility` | 37 | Odd Dirichlet Characters, Minus Projectors, and Fitting-to-Characteristic Divisibility |
| `CongruenceLattice/RibetRefinement` | 31 | Ribet's Lattice Refinement and Unramified Congruence Cocycles |
| `CuspidalCongruenceLattice` | 26 | Mazur–Wiles Cuspidal Eisenstein Congruence Ideal and Concrete Ribet Lattices |
| `HerbrandBernoulliValuation` | 57 | Herbrand-Ribet Bernoulli Valuations, Adams Integrality, and Etale Twist Cohomology |
| `IwasawaLinearGrowth` | 61 | Linear Exponent Growth in Cyclotomic `ℤ_p`-Towers with Vanishing `μ`-Invariant |
| `KatoZeta/EulerSystemKolyvagin` | 78 | Kolyvagin Derivative Operators, Finite-Singular Comparison, and Selmer Annihilation |
| `KatoZeta/HeckeParityMotive` | 25 | Eichler–Shimura Hecke Polynomials, Odd Conjugation, and Hodge Periods |
| `KatoZeta/MilnorCupSymbol` | 67 | Steinberg Symbols, Milnor $K_2$, and Beilinson Cup-Product Smoothing |
| `KatoZeta/SchollMotiveWeight` | 40 | Scholl Motives and Symmetric-Power Realizations for Weight $k \ge 2$ |
| `KatoZeta/SiegelBernoulliKernel` | 131 | Periodic Second Bernoulli Distributions, Raabe Relations, and Smooth Siegel Kernels |
| `KatoZeta/SouleTwistNorm` | 65 | Soulé Cyclotomic Twisting, Tame Euler Shifts, and Ordinary `U_p`-Stabilization |
| `KatoZeta/TameValSymbol` | 53 | Discrete-Valuation Tame Symbols, $p$-adic Residues, and Sign Sharpness |
| `PseudoIsoElementary` | 43 | Pseudo-Isomorphisms and Elementary Iwasawa Torsion Modules |
| `ReflectionTwistParity` | 73 | Kummer–Spiegelung Twist Reflection and Cyclotomic Parity Splitting |

### Iwasawa's Analytic Class-Number Upgrade to Exact Characteristic Equality

`PaperLib.NumberTheory.IwasawaTheory.CharacteristicClassnumberMatch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTheory/CharacteristicClassnumberMatch.lean) · 21 public theorems · 1 definitions · 981 lines

Building on `PaperLib.NumberTheory.IwasawaTheory.ClassnumberMatch.FittingDivisibility`, this module formalizes the global multi-character product and analytic class-number upgrade step of Mazur and Wiles (1984) and Wiles (1990, Section 1.7) across any finite family $\Psi^-$ of odd characters:

1. **Finite-product divisibility upgrade across $\Psi^-$**: Multiplicative cancellation in cancellative monoids with zero and integral domains (`isUnit_of_prod_isUnit`, `forall_associated_of_prod_associated_of_dvd`, `forall_span_eq_of_prod_span_eq_of_le`), simultaneous characteristic-ideal and Fitting-ideal equality over factorial Noetherian domains and two-dimensional regular local rings (`forall_charIdeal_eq_span_of_prod_charIdeal_eq`, `forall_fittingIdeal_and_charIdeal_eq_span_of_prod_eq`), and exact equality of Weierstrass exponents and distinguished polynomials (`forall_weierstrass_eq_of_prod_associated`).
2. **Asymptotic $(\mu, \lambda)$ class-number upgrade and finite-level isomorphism upgrade**: Infinite-level $(\mu, \lambda, \nu)$ extraction for $p \ge 2$ (`eq_of_forall_exists_ge_pow_mul_add_mul_add_eq`), finite-level additive valuation and multiplicative cardinality upgrades (`forall_eq_of_forall_le_of_sum_eq_int`, `forall_eq_of_forall_le_of_sum_eq_nat`, `forall_eq_of_forall_pos_of_forall_le_of_prod_eq`), surjective finite-module isomorphism upgrade (`linearEquivOfSurjectiveProdCardEq`), lexicographic $(\mu, \lambda)$ sum upgrade (`forall_mu_and_lambda_eq_of_asymptotic_sum_eq`), and Iwasawa's coinvariant tower upgrade over $\mathcal{O}\llbracket X \rrbracket$ and $\mathbb{Z}_p\llbracket X \rrbracket$ (`forall_charIdeal_eq_span_of_asymptotic_coinvariant_sum`, `forall_charIdeal_eq_span_of_fittingIdeal_and_coinvariant_sum`, `forall_charIdeal_eq_span_of_asymptotic_coinvariant_sum_padicInt`).
3. **Multi-character classical realizations and trivial-zero sharpness**: Regular-prime Bernoulli unit upgrades (`padicRegularBernoulliUnit_upgrade`), nontrivial two-character vertical-plus-horizontal Weierstrass upgrades over $\mathbb{Z}_p\llbracket X \rrbracket$ (`padicVerticalHorizontal_simultaneous_upgrade`), polynomial upgrades over $\mathbb{Z}[X]$ (`intPoly_twoChar_simultaneous_upgrade`), and sharpness counterexamples showing that a single trivial zero ($G_\chi = 0$) destroys product cancellation (`trivial_zero_breaks_product_upgrade_poly_sharpness`, `trivial_zero_breaks_product_upgrade_padic_sharpness`).

**Main declarations**

- `Iwasawa.CharacteristicClassnumberMatch.isUnit_of_prod_isUnit`, `Iwasawa.CharacteristicClassnumberMatch.forall_associated_of_prod_associated_of_dvd`, `Iwasawa.CharacteristicClassnumberMatch.forall_span_eq_of_prod_span_eq_of_le`, `Iwasawa.CharacteristicClassnumberMatch.forall_charIdeal_eq_span_of_prod_charIdeal_eq`, `Iwasawa.CharacteristicClassnumberMatch.forall_fittingIdeal_and_charIdeal_eq_span_of_prod_eq`, `Iwasawa.CharacteristicClassnumberMatch.forall_weierstrass_eq_of_prod_associated`.
- `eq_of_forall_exists_ge_pow_mul_add_mul_add_eq`, `forall_eq_of_forall_le_of_sum_eq_int`, `forall_eq_of_forall_le_of_sum_eq_nat`, `forall_eq_of_forall_pos_of_forall_le_of_prod_eq`, `forall_card_eq_and_bijective_of_surjective_of_prod_card_eq`, `linearEquivOfSurjectiveProdCardEq`, `forall_mu_and_lambda_eq_of_asymptotic_sum_eq`, `forall_charIdeal_eq_span_of_asymptotic_coinvariant_sum`, `forall_charIdeal_eq_span_of_fittingIdeal_and_coinvariant_sum`, `forall_charIdeal_eq_span_of_asymptotic_coinvariant_sum_padicInt`.
- `Iwasawa.CharacteristicClassnumberMatch.padicRegularBernoulliUnit_upgrade`, `Iwasawa.CharacteristicClassnumberMatch.padicVerticalHorizontal_simultaneous_upgrade`, `Iwasawa.CharacteristicClassnumberMatch.intPoly_twoChar_simultaneous_upgrade`, `Iwasawa.CharacteristicClassnumberMatch.trivial_zero_breaks_product_upgrade_poly_sharpness`, `Iwasawa.CharacteristicClassnumberMatch.trivial_zero_breaks_product_upgrade_padic_sharpness`.

**Sources**: [Washington 1982](https://doi.org/10.1007/978-1-4684-0133-2), *Introduction to Cyclotomic Fields*; [Coates & Sujatha 2006](https://doi.org/10.1007/978-3-540-33069-1), *Cyclotomic Fields and Zeta Values*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Mazur & Wiles 1984](https://doi.org/10.1007/bf01388599), *Class fields of abelian extensions of Q*; [Wiles 1990](https://doi.org/10.2307/1971468), *The Iwasawa conjecture for totally real fields*; [Ribet 1976](https://doi.org/10.1007/bf01403065), *A modular construction of unramified p-extensions of Q(μ_p)*


### Odd Dirichlet Characters, Minus Projectors, and Fitting-to-Characteristic Divisibility

`PaperLib.NumberTheory.IwasawaTheory.ClassnumberMatch.FittingDivisibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTheory/ClassnumberMatch/FittingDivisibility.lean) · 37 public theorems · 6 definitions · 846 lines

This module establishes the single-character algebraic and arithmetic foundations for Mazur–Wiles and Wiles main-conjecture arguments (Ribet 1976, Mazur–Wiles 1984, Wiles 1990):

1. **Odd Dirichlet characters and minus-idempotent projection** (`minusProjector`, `plusProjector`, `plusMinusEquiv`): Non-triviality (`odd_ne_one`), modulus lower bound $N \ge 3$ (`three_le_of_odd`), parity multiplication and inversion rules, character-sum vanishing (`sum_eq_zero_of_odd`), orthogonal idempotent decomposition $M \simeq \mathrm{im}(e^+) \times \mathrm{im}(e^-)$, preservation of odd $\chi$-isotypic projectors, and annihilation of even $\chi$-isotypic projectors.
2. **Fitting-to-characteristic divisibility, $\Lambda[1/\varpi]$ descent, and valuation bounds**: Bidirectional comparison between `TauCeti.fittingIdeal` and `TauCeti.Iwasawa.charIdeal` over Noetherian unique factorization domains (`span_le_charIdeal_and_dvd_of_span_le_fittingIdeal`, `charIdeal_le_span_iff_fittingIdeal_le_span`), identification of module and generator $(\mu, \lambda)$-invariants (`muInvariant_eq_seriesMu_of_charIdeal_eq_span`, `lambdaInvariant_eq_seriesLambda_of_charIdeal_eq_span`), Wiles's $\Lambda[1/\varpi] \to \Lambda$ integral Fitting descent (`dvd_charGen_of_C_pow_mul_mem_fittingIdeal`), and finite-level coinvariant cardinality and $p$-adic valuation monotonicity (`finite_and_padicValNat_le_quotSMulTop_of_dvd`).
3. **Explicit odd quadratic characters modulo $3$ and $4$ and one-sided sharpness**: Primitive odd quadratic Dirichlet characters `quadCharModThree` and `quadCharModFour` with explicit generalized Bernoulli numbers $B_{1,\chi_{-3}} = -1/3$ and $B_{1,\chi_{-4}} = -1/2$, together with strict single-character divisibility and even-character minus-projector counterexamples.

**Main declarations**

- `Iwasawa.CharacteristicClassnumberMatch.odd_ne_one`, `Iwasawa.CharacteristicClassnumberMatch.three_le_of_odd`, `Iwasawa.CharacteristicClassnumberMatch.even_of_odd_mul_odd`, `Iwasawa.CharacteristicClassnumberMatch.odd_of_odd_mul_even`, `Iwasawa.CharacteristicClassnumberMatch.odd_of_even_mul_odd`, `Iwasawa.CharacteristicClassnumberMatch.odd_inv_of_odd`, `Iwasawa.CharacteristicClassnumberMatch.sum_eq_zero_of_odd`, `Iwasawa.CharacteristicClassnumberMatch.minusProjector`, `Iwasawa.CharacteristicClassnumberMatch.plusProjector`, `Iwasawa.CharacteristicClassnumberMatch.plusMinusEquiv`, `Iwasawa.CharacteristicClassnumberMatch.minusProjector_comp_isotypicProjector_of_odd`, `Iwasawa.CharacteristicClassnumberMatch.minusProjector_comp_isotypicProjector_of_even`.
- `Iwasawa.CharacteristicClassnumberMatch.span_le_charIdeal_and_dvd_of_span_le_fittingIdeal`, `Iwasawa.CharacteristicClassnumberMatch.charIdeal_le_span_iff_fittingIdeal_le_span`, `Iwasawa.CharacteristicClassnumberMatch.muInvariant_eq_seriesMu_of_charIdeal_eq_span`, `Iwasawa.CharacteristicClassnumberMatch.lambdaInvariant_eq_seriesLambda_of_charIdeal_eq_span`, `Iwasawa.CharacteristicClassnumberMatch.dvd_charGen_of_C_pow_mul_mem_fittingIdeal`, `Iwasawa.CharacteristicClassnumberMatch.seriesMu_and_seriesLambda_le_of_span_le_charIdeal`, `Iwasawa.CharacteristicClassnumberMatch.finite_and_padicValNat_le_quotSMulTop_of_dvd`.
- `Iwasawa.CharacteristicClassnumberMatch.quadCharModThree`, `Iwasawa.CharacteristicClassnumberMatch.quadCharModFour`, `Iwasawa.CharacteristicClassnumberMatch.odd_and_isPrimitive_quadCharModThree_and_Four`, `Iwasawa.CharacteristicClassnumberMatch.generalizedBernoulli_one_quadCharModThree_rat`, `Iwasawa.CharacteristicClassnumberMatch.generalizedBernoulli_one_quadCharModFour_rat`, `Iwasawa.CharacteristicClassnumberMatch.isUnit_natCast_padicInt_of_not_dvd`, `Iwasawa.CharacteristicClassnumberMatch.single_char_strict_divisibility_poly_sharpness`, `Iwasawa.CharacteristicClassnumberMatch.single_char_strict_divisibility_padic_sharpness`, `Iwasawa.CharacteristicClassnumberMatch.even_dirichlet_and_swap_minusProjector_sharpness`.

**Sources**: [Washington 1982](https://doi.org/10.1007/978-1-4684-0133-2), *Introduction to Cyclotomic Fields*; [Coates & Sujatha 2006](https://doi.org/10.1007/978-3-540-33069-1), *Cyclotomic Fields and Zeta Values*; [Lang 1990](https://doi.org/10.1007/978-1-4612-0987-4), *Cyclotomic Fields I and II*; [Mazur & Wiles 1984](https://doi.org/10.1007/bf01388599), *Class fields of abelian extensions of Q*; [Wiles 1990](https://doi.org/10.2307/1971468), *The Iwasawa conjecture for totally real fields*


### Ribet's Lattice Refinement and Unramified Congruence Cocycles

`PaperLib.NumberTheory.IwasawaTheory.CongruenceLattice.RibetRefinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTheory/CongruenceLattice/RibetRefinement.lean) · 31 public theorems · 11 definitions · 1,129 lines

Purely algebraic formalization of Ribet's lattice refinement theorem (Ribet 1976, Proposition 2.1, and Wiles 1990, Proposition 1.2) on $2 \times 2$ general linear group representations over the fraction field of a discrete valuation ring:

1. **Involution eigenbases and generic irreducibility**: `mat2`, `trace_fin2`, `mul_apply_fin2`, `mulVec_apply_fin2`, `diag_mul_fin2`, `mul_diag_fin2`, `det_isUnit_gl2`, `IsIrreducibleGL2`, `conjGL2Rep`, `exists_conj_diag_of_involution`, and `isIrreducibleGL2_iff_offDiag_of_diag_involution`.
2. **Ribet lattices, upper-triangular cocycles, and unramified cyclic quotients**: `resChar`, `coe_resChar`, `charKer`, `mem_charKer_iff`, `RibetLattice`, `RibetLattice.submodule`, `RibetLattice.submodule_stable`, `RibetLattice.submoduleLinearEquiv`, `RibetLattice.map_mod_eq_upperTriangular`, `RibetLattice.kappa_mul`, `RibetLattice.normCocycle_mul`, `RibetLattice.not_exists_coboundary`, `RibetLattice.not_exists_conj_diagonal`, `RibetLattice.kappa_commutator_c`, `RibetLattice.exists_isUnit_restrictedHom`, `RibetLattice.inertia_le_ker_restrictedHom`, `RibetLattice.restrictedHom_eq_one_of_coprime_order`, `RibetLattice.surjective_restrictedHom_of_zmod`, `diag_entries_congr_of_trace_congr`, and `exists_ribetLattice`.

**Public declarations** (extracted from source; the module docstring lists none)

`mat2`, `mat2_zero_zero`, `mat2_zero_one`, `mat2_one_zero`, `mat2_one_one`, `mat2_ext`, `trace_fin2`, `mul_apply_fin2`, `mulVec_apply_fin2`, `diag_mul_fin2`, `mul_diag_fin2`, `det_isUnit_gl2`, `IsIrreducibleGL2`, `conjGL2Rep`, `exists_conj_diag_of_involution`, `isIrreducibleGL2_iff_offDiag_of_diag_involution`, `resChar`, `coe_resChar`, `charKer`, `mem_charKer_iff`, `RibetLattice`, `submodule`, `kappa`, `normCocycle`, `submodule_stable`, `submoduleLinearEquiv`, `map_mod_eq_upperTriangular`, `kappa_mul`, `kappa_one`, `kappa_c`, `normCocycle_mul`, `restrictedHom`, `toAdd_restrictedHom`, `not_exists_coboundary`, `not_exists_conj_diagonal`, `kappa_commutator_c`, `exists_isUnit_restrictedHom`, `inertia_le_ker_restrictedHom`, `restrictedHom_eq_one_of_coprime_order`, `surjective_restrictedHom_of_zmod` …

**Sources**: [Washington 1982](https://doi.org/10.1007/978-1-4684-0133-2), *Introduction to Cyclotomic Fields*; [Hida 1993](https://doi.org/10.1017/cbo9780511623691), *Elementary Theory of L-functions and Eisenstein Series*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Ribet 1976](https://doi.org/10.1007/bf01403065), *A modular construction of unramified p-extensions of Q(μ_p)*; [Mazur & Wiles 1984](https://doi.org/10.1007/bf01388599), *Class fields of abelian extensions of Q*; [Hida 1986](https://doi.org/10.1007/bf01390329), *Galois representations into GL2 (Z p [[X]]) attached to ordinary cusp forms*


### Mazur–Wiles Cuspidal Eisenstein Congruence Ideal and Concrete Ribet Lattices

`PaperLib.NumberTheory.IwasawaTheory.CuspidalCongruenceLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTheory/CuspidalCongruenceLattice.lean) · 26 public theorems · 28 definitions · 1,074 lines

Algebraic formalization of the ordinary Hecke–Eisenstein congruence pushout, constant-term divisibility from Kubota–Leopoldt $p$-adic $L$-series, concrete ground representations, and sharpness counterexamples for Ribet's lattice refinement (Ribet 1976, Wiles 1990):

1. **Ordinary Hecke–Eisenstein algebra splitting and congruence pushout**: `EisensteinHeckeAlgebra`, `EisensteinHeckeAlgebra.cuspidalKernel`, `EisensteinHeckeAlgebra.eisensteinIdeal`, `EisensteinHeckeAlgebra.cuspidalEisensteinIdeal`, `EisensteinHeckeAlgebra.eisensteinCongruenceIdeal`, `EisensteinHeckeAlgebra.cuspidalCongruenceAlgEquiv`, `EisensteinHeckeAlgebra.kerCuspidalLinearEquiv`, and constant-term / normalized Eisenstein divisibility criteria `EisensteinHeckeAlgebra.eisensteinCongruenceIdeal_le_span_of_constantTerm` and `EisensteinHeckeAlgebra.eisensteinCongruenceIdeal_le_span_of_eisensteinLift`.
2. **Fiber-product and Kubota–Leopoldt Bernoulli instances**: `congruenceFiberSubalgebra`, `fiberEisensteinHeckeAlgebra`, `mazurBernoulliSeries_oneAddPUnit_mem_maximalIdeal`, `mazurBernoulliEisensteinAlgebra`, `nontrivial_mazurBernoulliCuspidalQuotient`, `polyEisensteinHeckeAlgebra`, and `nontrivial_polyEisenstein_and_subsingleton_split`.
3. **Concrete ground representations and sharpness counterexamples**: `dihedralCongruenceSubgroup`, `dihedralRibetRep_irreducible`, `dihedralRibetLattice`, `pythagoreanSubgroup`, `pythagoreanNaiveModThree_isDiagonal`, `exists_pythagoreanRibetLattice`, `reducibleDiagRep`, `not_isIrreducibleGL2_reducibleDiagRep`, `coboundary_of_conj_reducibleDiagRep`, `isEmpty_ribetLattice_reducibleDiagRep`, and `ramifiedInertia_not_le_ker_dihedral`.

**Public declarations** (extracted from source; the module docstring lists none)

`EisensteinHeckeAlgebra`, `cuspidalKernel`, `eisensteinIdeal`, `cuspidalEisensteinIdeal`, `eisensteinCongruenceIdeal`, `eisAug_surjective`, `prod_injective`, `mem_cuspidalEisensteinIdeal_iff`, `mem_eisensteinCongruenceIdeal_iff`, `cuspidalCongruenceAlgEquiv`, `cuspidalCongruenceAlgEquiv_mk`, `kerCuspidalLinearEquiv`, `kerCuspidalLinearEquiv_apply`, `nontrivial_cuspidalQuotient_iff`, `eisensteinCongruenceIdeal_le_span_of_constantTerm`, `eisensteinCongruenceIdeal_le_span_of_eisensteinLift`, `quotientToSubquotientAlgHom`, `quotientToSubquotientAlgHom_surjective`, `quotientToSpanAlgHom`, `quotientToSpanAlgHom_surjective`, `quotientToSpanAlgHom_mk`, `ker_subquotientFactor_eq_bot_iff`, `congruenceFiberSubalgebra`, `mem_congruenceFiberSubalgebra_iff`, `congruenceFiberFst`, `congruenceFiberSnd`, `fiberEisensteinHeckeAlgebra`, `eisensteinCongruenceIdeal_fiber`, `mazurBernoulliSeries_oneAddPUnit_mem_maximalIdeal`, `mazurBernoulliEisensteinAlgebra`, `nontrivial_mazurBernoulliCuspidalQuotient`, `polyEisensteinHeckeAlgebra`, `nontrivial_polyEisenstein_and_subsingleton_split`, `invCGL`, `invSGL`, `dihedralCongruenceSubgroup`, `dihedralInvC`, `dihedralInvS`, `dihedralRep`, `dihedralDetChar` …

**Sources**: [Washington 1982](https://doi.org/10.1007/978-1-4684-0133-2), *Introduction to Cyclotomic Fields*; [Hida 1993](https://doi.org/10.1017/cbo9780511623691), *Elementary Theory of L-functions and Eisenstein Series*; [Lang 1990](https://doi.org/10.1007/978-1-4612-0987-4), *Cyclotomic Fields I and II*; [Ribet 1976](https://doi.org/10.1007/bf01403065), *A modular construction of unramified p-extensions of Q(μ_p)*; [Mazur & Wiles 1984](https://doi.org/10.1007/bf01388599), *Class fields of abelian extensions of Q*; [Wiles 1990](https://doi.org/10.2307/1971468), *The Iwasawa conjecture for totally real fields*


### Herbrand-Ribet Bernoulli Valuations, Adams Integrality, and Etale Twist Cohomology

`PaperLib.NumberTheory.IwasawaTheory.HerbrandBernoulliValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTheory/HerbrandBernoulliValuation.lean) · 57 public theorems · 5 definitions · 1,044 lines

Flags: 1 formalization caveat

This file develops the `l`-adic valuation arithmetic of even-index Bernoulli numbers `B_{2m}`, normalized Riemann zeta factors `B_{2m} / (4m)`, cyclotomic `H^1` torsion cardinalities `w_{2m}(Q)^{(l)}`, and second etale cohomology cardinalities over `Spec Z[1 / l]` for odd primes `l >= 3` and positive half-weights `m >= 1`.

**Public declarations** (extracted from source; the module docstring lists none)

`zetaBernRatio`, `zetaBernRatio_zero`, `zetaBernRatio_eq`, `bernoulli_even_ne_zero`, `zetaBernRatio_ne_zero`, `padicValRat_four_zero`, `padicValNat_two_mul`, `IsPoleWeight`, `isPoleWeight_iff`, `cycTorsionExp`, `cycTorsionCard`, `cycTorsionExp_of_dvd`, `cycTorsionExp_of_not_pole`, `cycTorsionCard_of_not_pole`, `cycTorsionCard_pos`, `padicVal_cycTorsionCard`, `zetaBernRatio_val_pole`, `pole_cancel_padicVal`, `pole_cancel_not_dvd_den`, `pole_cancel_not_dvd_num`, `not_dvd_bernoulli_den`, `bernoulli_val_of_ndvd`, `bernoulli_val_nonneg`, `ratio_val_of_not_dvd_m`, `adams_div_pow_not_dvd_den`, `adams_bernoulli_val_ge`, `adams_dvd_bernoulli_num`, `zetaBernRatio_val_nonneg`, `zetaBernRatio_not_dvd_den`, `herbrandEtaleExp`, `herbrandEtaleExp_of_pole`, `herbrandEtaleExp_cast_eq`, `birchTate_prod_padicVal`, `birchTate_prod_not_dvd_den`, `herbrandEtaleExp_sub_eq`, `herbrand_ribet_pos_iff`, `herbrand_ribet_zero_iff`, `bernoulli_two_eq`, `zetaBernRatio_one`, `bernoulli_four_eq` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Herbrand-Ribet Bernoulli Valuations, Adams Integrality, and Etale Twist Cohomology. (57 declarations; Wiles 1990; Bayer & Neukirch 1978)

**Sources**: [Hida 2000](https://doi.org/10.1017/cbo9780511526046), *Modular Forms and Galois Cohomology*; [Fröhlich & Taylor 1991](https://doi.org/10.1017/cbo9781139172165), *Algebraic Number Theory*; [Wiles 1990](https://doi.org/10.2307/1971468), *The Iwasawa conjecture for totally real fields*; [Bayer & Neukirch 1978](https://doi.org/10.1007/bf01406467), *On values of zeta functions and l-adic Euler characteristics*


### Linear Exponent Growth in Cyclotomic `ℤ_p`-Towers with Vanishing `μ`-Invariant

`PaperLib.NumberTheory.IwasawaTheory.IwasawaLinearGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTheory/IwasawaLinearGrowth.lean) · 61 public theorems · 19 definitions · 1,400 lines

This module develops the `p`-adic operator and sublattice-index theory underlying the Iwasawa-Washington asymptotic class-exponent formula `e_n = λ n + ν` (for `n ≥ n_0`) and the explicit all-layer linear upper bound `e_n ≤ λ n + C_0` (for every `n ≥ 0`) across `μ = 0` cyclotomic `ℤ_p`-towers at odd primes `p ≥ 3`:

- `omegaPoly`, `nuStepPoly`, `nuTowerPoly` and `omegaOp`, `nuStepOp`, `nuTowerOp`: distinguished cyclotomic polynomials in `ℤ_[p][X]` and endomorphisms on `Module.End ℤ_[p] L`.
- `IsTopologicallyNilpotent`, `IsUnitMultiple`: mod-`p` nilpotency and Washington's unit-times-`p` stabilization mechanism (Washington, *GTM 83*, Lemmas 13.14-13.15).
- `HasLinearGrowth`, `HasUniformBound`: asymptotic linear growth and uniform all-layer bounds (Iwasawa, *Bull. AMS* 65 (1959) and *Ann. of Math.* 98 (1973), Thm. 11; Washington, Thm. 13.13).
- `ElementaryTower`, `IsDistinguishedTower`, `towerSubmodule`, `eisensteinThreeTower`, `ramifiedFiveTower`, `evenObstructionMat`: concrete realizations (`ν > 0` and `ν < 0`) and sharpness obstructions (`μ > 0` exponential growth and `p = 2` base-step jump).

**Public declarations** (extracted from source; the module docstring lists none)

`omegaPoly`, `nuStepPoly`, `nuTowerPoly`, `omegaPoly_zero`, `eval_zero_omegaPoly`, `eval_zero_nuStepPoly`, `omegaPoly_succ_eq_mul`, `omegaPoly_eq_mul_nuTowerPoly`, `monic_omegaPoly`, `natDegree_omegaPoly`, `monic_nuStepPoly`, `natDegree_nuStepPoly`, `map_toZMod_omegaPoly`, `map_residue_omegaPoly`, `dvd_coeff_omegaPoly_of_lt`, `dvd_choose_pow_of_lt`, `nuStepPoly_eq_sum_omegaPoly_pow`, `omegaOp`, `nuStepOp`, `nuTowerOp`, `IsTopologicallyNilpotent`, `IsUnitMultiple`, `omegaOp_zero`, `omegaOp_eq_pow_sub_one`, `nuStepOp_eq_sum`, `omegaOp_succ_eq_mul`, `omegaOp_eq_mul_nuTowerOp`, `range_omegaOp_le_of_le`, `exists_omegaOp_eq_p_smul`, `exists_nuStepOp_eq_p_smul_one_add`, `isUnit_one_add_p_smul_matrix`, `isUnit_one_add_p_smul_end`, `isUnitMultiple_nuStepOp_of_le`, `range_mul_of_isUnitMultiple`, `range_omegaOp_succ_eq_p_smul`, `range_omegaOp_eq_p_pow_smul`, `finite_quotient_p_smul`, `natCard_quotient_p_smul`, `padicValNat_quotient_p_smul`, `natCard_quotient_p_pow_smul` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Linear Exponent Growth in Cyclotomic `ℤ_p`-Towers with Vanishing `μ`-Invariant. (61 declarations; Iwasawa 1969; Iwasawa 1962)

**Sources**: [Hida 2000](https://doi.org/10.1017/cbo9780511526046), *Modular Forms and Galois Cohomology*; [Fröhlich & Taylor 1991](https://doi.org/10.1017/cbo9781139172165), *Algebraic Number Theory*; [Iwasawa 1969](https://doi.org/10.2307/1970817), *On p-Adic L-Functions*; [Iwasawa 1962](https://doi.org/10.2307/1970270), *A Class Number Formula for Cyclotomic Fields*


### Kolyvagin Derivative Operators, Finite-Singular Comparison, and Selmer Annihilation

`PaperLib.NumberTheory.IwasawaTheory.KatoZeta.EulerSystemKolyvagin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTheory/KatoZeta/EulerSystemKolyvagin.lean) · 78 public theorems · 29 definitions · 1,405 lines

This module develops Kolyvagin derivative operators in cyclic tame group algebras, Galois-invariant Kolyvagin classes modulo $p^r$, finite-singular local comparison pairings, Poitou-Tate global reciprocity reductions, and inductive Selmer annihilation and cardinality bounds:

1. **Kolyvagin derivative and norm operators (`cyclicNormOp`, `kolyvaginDerivOp`)**:
- `cyclicNormOp`, `kolyvaginDerivOp`, `smulSubmodule`, `sub_id_comp_kolyvaginDerivOp_general`, `sub_id_comp_kolyvaginDerivOp`, `kolyvaginDerivOp_comp_sub_id`: cyclic norm and Kolyvagin derivative operators and universal/cyclic telescoping $(\sigma - \mathrm{id}) \circ D_m(\sigma) = m \cdot \mathrm{id} - N_m(\sigma)$.
- `multiKolyvaginDerivOp`, `multiCyclicNormOp`, `kolyvaginDeriv_galois_invariant_mod`, `multiKolyvaginDeriv_galois_invariant_mod`: squarefree multi-prime operators and Galois invariance modulo $p^r M$ when $p^r \mid m$.
2. **Finite-singular comparison and Poitou-Tate reciprocity (`FiniteSingularPrime`)**:
- `FiniteSingularPrime`, `FiniteSingularPrime.quotFinEquivSing`, `FiniteSingularPrime.singFinDualPairing`: local finite-singular exact sequence and induced non-degenerate singular-to-finite-dual Tate pairing.
- `poitouTate_single_prime_singular_eq_zero`, `poitouTate_two_place_reciprocity_transfer`, `poitouTate_two_place_singular_transfer`: one-prime singular annihilation and two-place $(p, \ell)$ reciprocity transfer.
3. **Euler-Kolyvagin Selmer bounds and sharpness (`EulerKolyvaginBound`)**:
- `EulerKolyvaginBound`, `EulerKolyvaginBound.pow_smul_dualSelmer_eq_zero`, `EulerKolyvaginBound.dualSelmer_eq_bot_of_field`, `kolyvagin_chain_exponent_bound`, `kolyvagin_chain_annihilates_by_base_index`, `kolyvagin_chain_card_le_pow_base_index`: Chebotarev-Kolyvagin strict-Selmer elimination, integral $p^t$-annihilation, rational rank-zero vanishing, and multi-step prime-chain exponent/cardinality bounds.
- `zmodEulerKolyvaginBound`, `ratEulerKolyvaginBound`, `intVanishingLValueBound`, `ratVanishingLValueBound`, `kolyvaginDeriv_not_galois_invariant_mod_three`: concrete hyperbolic realizations over `ZMod (p ^ r)` and `ℚ`, plus sharpness counterexamples.

**Public declarations** (extracted from source; the module docstring lists none)

`cyclicNormOp`, `kolyvaginDerivOp`, `smulSubmodule`, `cyclicNormOp_apply_of_fixed`, `two_smul_kolyvaginDerivOp_apply_of_fixed`, `sub_id_comp_cyclicNormOp`, `cyclicNormOp_comp_sub_id`, `sigma_cyclicNormOp_eq_of_pow_eq_id`, `sub_id_comp_kolyvaginDerivOp_general`, `kolyvaginDerivOp_comp_sub_id_general`, `sub_id_comp_kolyvaginDerivOp`, `kolyvaginDerivOp_comp_sub_id`, `kolyvaginDerivOp_sub_apply`, `cyclicNormOp_comm`, `kolyvaginDerivOp_comm`, `cyclicNormOp_kolyvaginDerivOp_comm`, `end_comp_kolyvaginDerivOp_comm`, `multiKolyvaginDerivOp`, `multiCyclicNormOp`, `multiKolyvaginDerivOp_insert`, `sub_id_comp_multiKolyvaginDerivOp_insert`, `kolyvaginDeriv_galois_invariant_mod`, `kolyvaginDeriv_quotient_fixed_mod`, `kolyvaginDeriv_fixed_zmod`, `multiKolyvaginDeriv_galois_invariant_mod`, `FiniteSingularPrime`, `FiniteSingularPrime.quotFinEquivSing`, `FiniteSingularPrime.quotFinPairing`, `FiniteSingularPrime.singFinDualPairing`, `FiniteSingularPrime.singFinDualPairing_singMap`, `FiniteSingularPrime.singFinDualPairing_eq_zero_left_iff`, `FiniteSingularPrime.singFinDualPairing_eq_zero_right_iff`, `FiniteSingularPrime.kolyvagin_local_comparison`, `poitouTate_sum_finset_eq_zero`, `poitouTate_single_prime_eq_zero`, `poitouTate_single_prime_singular_eq_zero`, `poitouTate_two_place_reciprocity_transfer`, `poitouTate_two_place_singular_transfer`, `EulerKolyvaginBound`, `EulerKolyvaginBound.selmerSubmodule` …

**Sources**: [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Washington 1982](https://doi.org/10.1007/978-1-4684-0133-2), *Introduction to Cyclotomic Fields*; [Mazur & Rubin 2004](https://doi.org/10.1090/memo/0799), *Kolyvagin systems*; [Kato 2018](https://doi.org/10.24033/ast.639), *p-adic Hodge theory and values of zeta functions of modular forms*; [Scholl 1998](https://doi.org/10.1017/cbo9780511662010.011), *An introduction to Kato's Euler systems*


### Eichler–Shimura Hecke Polynomials, Odd Conjugation, and Hodge Periods

`PaperLib.NumberTheory.IwasawaTheory.KatoZeta.HeckeParityMotive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTheory/KatoZeta/HeckeParityMotive.lean) · 25 public theorems · 16 definitions · 733 lines

Flags: 2 formalization caveats

Algebraic and linear-algebraic structure of the $2$-dimensional eigenform realization cut out inside A. J. Scholl's Kuga–Sato Chow motive (*Invent. Math.* 100 (1990), §§1–4), covering Eichler–Shimura Hecke characteristic polynomials, odd complex-conjugation eigenspace decompositions, critical-strip Hodge filtration transversality, and Kato's $\pm$-period isomorphisms (*Astérisque* 295 (2004), §2, §§4.9–4.10):

1. **Eichler–Shimura Hecke polynomials and Newton recurrences**: defines `heckeEulerPoly`, `heckeCharPoly`, and `heckePowerSum`, and proves `charpoly_eq_heckeCharPoly`, `frob_cayley_hamilton`, `det_one_sub_smul_frob`, `trace_frob_pow_add_two`, and `trace_frob_pow_eq_heckePowerSum` on any $2$-dimensional $E$-vector space.
2. **Odd complex conjugation and critical-strip Hodge transversality**: characterizes `IsOddModularInvolution` via $\det(c) = -1 \iff \mathrm{tr}(c) = 0 \iff \dim_E V^\pm = 1$, establishes step properties of `modularHodgeFil`, and proves `critical_strip_hodge_transversality` and period isomorphisms `hodgeToPlusEquiv`, `hodgeToMinusEquiv` across $1 \le j \le k - 1$.
3. **Even-involution sharpness and Ramanujan $\Delta$ witness**: proves vanishing of one $\pm$-eigenspace when $\det(c) = +1$ (`even_involution_eigenspace_vanishes`, `not_isCompl_both_eigenspaces_of_det_one`) and instantiates all hypotheses on Ramanujan's weight-$12$ $\Delta$-form at $p = 2$ over $\mathbb{Q}$ (`ramanujanDeltaAtTwo_witness`).

**Main declarations**

- `NumberTheory.IwasawaTheory.KatoZeta.heckeEulerPoly`, `NumberTheory.IwasawaTheory.KatoZeta.heckeCharPoly`, `NumberTheory.IwasawaTheory.KatoZeta.heckePowerSum`, `NumberTheory.IwasawaTheory.KatoZeta.frob_cayley_hamilton`, `NumberTheory.IwasawaTheory.KatoZeta.det_one_sub_smul_frob`, `NumberTheory.IwasawaTheory.KatoZeta.trace_frob_pow_eq_heckePowerSum`.
- `NumberTheory.IwasawaTheory.KatoZeta.IsOddModularInvolution`, `NumberTheory.IwasawaTheory.KatoZeta.plusEigenspace`, `NumberTheory.IwasawaTheory.KatoZeta.minusEigenspace`, `NumberTheory.IwasawaTheory.KatoZeta.modularHodgeFil`, `NumberTheory.IwasawaTheory.KatoZeta.critical_strip_hodge_transversality`, `NumberTheory.IwasawaTheory.KatoZeta.hodgeToPlusEquiv`, `NumberTheory.IwasawaTheory.KatoZeta.hodgeToMinusEquiv`.
- `NumberTheory.IwasawaTheory.KatoZeta.even_involution_eigenspace_vanishes`, `NumberTheory.IwasawaTheory.KatoZeta.not_isCompl_both_eigenspaces_of_det_one`, `NumberTheory.IwasawaTheory.KatoZeta.ramanujanDeltaAtTwo_witness`.

**Sources**: [Hida 1993](https://doi.org/10.1017/cbo9780511623691), *Elementary Theory of L-functions and Eisenstein Series*; [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Shimura 2010](https://doi.org/10.1090/surv/082), *Arithmeticity in the Theory of Automorphic Forms*; [Kato 2018](https://doi.org/10.24033/ast.639), *p-adic Hodge theory and values of zeta functions of modular forms*; [Scholl 1990](https://doi.org/10.1007/bf01231194), *Motives for modular forms*; [Manin 1996](https://doi.org/10.1142/9789812830517_0013), *Periods of parabolic forms and p-adic Hecke series*


### Steinberg Symbols, Milnor $K_2$, and Beilinson Cup-Product Smoothing

`PaperLib.NumberTheory.IwasawaTheory.KatoZeta.MilnorCupSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTheory/KatoZeta/MilnorCupSymbol.lean) · 67 public theorems · 24 definitions · 1,053 lines

This module develops the algebraic theory of Steinberg bimultiplicative symbols over commutative rings and fields, constructs the universal Milnor $K_2$ symbol group $K_2^{\mathrm{symb}}(R)$ together with its covariant functoriality, product-ring surjectivity, and evaluation $K_2^{\mathrm{symb}}(\mathbb{Z}) \cong \mathbb{Z}/2\mathbb{Z}$, and establishes Beilinson's $(c, d)$-smoothed cup-product operators and Kato's bilinear elimination identities (Milnor, *Introduction to Algebraic K-Theory*, §§9–11, Beilinson, 1984, and Kato, *Astérisque* 295, §§1.3, 1.9–1.10).

**Main declarations**

- `NumberTheory.IwasawaTheory.KatoZeta.IsSteinbergBimult`
- `NumberTheory.IwasawaTheory.KatoZeta.map_neg_self_of_field_steinberg`
- `NumberTheory.IwasawaTheory.KatoZeta.isSteinbergBimult_of_field_steinberg`
- `NumberTheory.IwasawaTheory.KatoZeta.SteinbergRelGen`
- `NumberTheory.IwasawaTheory.KatoZeta.steinbergRelSubgroup`
- `NumberTheory.IwasawaTheory.KatoZeta.MilnorSymbK2`
- `NumberTheory.IwasawaTheory.KatoZeta.milnorSymb`
- `NumberTheory.IwasawaTheory.KatoZeta.MilnorSymbK2.lift`
- `NumberTheory.IwasawaTheory.KatoZeta.MilnorSymbK2.map`
- `NumberTheory.IwasawaTheory.KatoZeta.MilnorSymbK2.prodHom`
- `NumberTheory.IwasawaTheory.KatoZeta.milnorSymbK2IntEquiv`
- `NumberTheory.IwasawaTheory.KatoZeta.ringActUnit`
- `NumberTheory.IwasawaTheory.KatoZeta.smoothUnit`
- `NumberTheory.IwasawaTheory.KatoZeta.smoothedCup`
- `NumberTheory.IwasawaTheory.KatoZeta.smoothedCupPair`
- `NumberTheory.IwasawaTheory.KatoZeta.beilinsonElim`

**Sources**: [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Rosenberg 1994](https://doi.org/10.1007/978-1-4612-4314-4), *Algebraic K-Theory and Its Applications*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Milnor 1972](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory*; [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*; [Soulé 1979](https://doi.org/10.1007/bf01406843), *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*; [Kato 2018](https://doi.org/10.24033/ast.639), *p-adic Hodge theory and values of zeta functions of modular forms*


### Scholl Motives and Symmetric-Power Realizations for Weight $k \ge 2$

`PaperLib.NumberTheory.IwasawaTheory.KatoZeta.SchollMotiveWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTheory/KatoZeta/SchollMotiveWeight.lean) · 40 public theorems · 31 definitions · 1,278 lines

Algebraic and representation-theoretic foundations of A. J. Scholl's canonical Kuga–Sato Chow-motive projector $\varepsilon_k$ for cuspidal modular forms of weight $k \ge 2$ (*Invent. Math.* 100 (1990), 419–430, §§1–4) and the $\mathrm{Sym}^{k-2}$ coefficient realization underlying K. Kato's Euler system (*Astérisque* 295 (2004), §2, §§4.9–4.10):

1. **Kuga–Sato symmetries and Scholl's projector $\varepsilon_k$**: `KugaSatoModule` actions of $((\mathbb{Z}/N\mathbb{Z})^2)^r \rtimes (\mu_2^r \rtimes S_r)$, rational projectors `transAvgMap`, `signAltMap`, `permAltMap`, pairwise commutativity across semidirect twists, and composite idempotence `schollProj_idem` and `mem_range_schollProj_iff`.
2. **Koszul sign cancellation and $\mathrm{GL}_2$-equivariant $\mathrm{Sym}^{k-2}$ realization**: Künneth parity vanishing (`signAltMap_kunneth_eq_zero_of_ne_one`), Koszul sign cancellation (`koszul_sign_mul_self`, `schollProj_h1KugaSatoModule_eq_symTensorMap`) on `TensorSpace2D E r`, $M_2(E)$-equivariant isomorphism `symTensorHomogPolyEquiv` onto `HomogSymPoly E r`, rank $k - 1$ (`finrank_modularSymWeight`), and explicit low-weight formulas for $k = 2, 3, 4$.
3. **Small-characteristic sharpness**: breakdown of $(k - 2)!$ for primes $p \le k - 2$ (`not_isUnit_factorial_two_zmod_two`, `unnormalizedSym_eq_zero_on_diag_mod_two`, `isUnit_factorial_weight_sub_two_zmod_iff`), characterizing the Fontaine–Lafaille prime range $p > k - 2$.

**Main declarations**

- `NumberTheory.IwasawaTheory.KatoZeta.KugaSatoModule`, `NumberTheory.IwasawaTheory.KatoZeta.transAvgMap`, `NumberTheory.IwasawaTheory.KatoZeta.signAltMap`, `NumberTheory.IwasawaTheory.KatoZeta.permAltMap`, `NumberTheory.IwasawaTheory.KatoZeta.schollProj`, `NumberTheory.IwasawaTheory.KatoZeta.schollProj_idem`, `NumberTheory.IwasawaTheory.KatoZeta.mem_range_schollProj_iff`.
- `NumberTheory.IwasawaTheory.KatoZeta.TensorSpace2D`, `NumberTheory.IwasawaTheory.KatoZeta.HomogSymPoly`, `NumberTheory.IwasawaTheory.KatoZeta.schollProj_h1KugaSatoModule_eq_symTensorMap`, `NumberTheory.IwasawaTheory.KatoZeta.symTensorHomogPolyEquiv`, `NumberTheory.IwasawaTheory.KatoZeta.symTensorHomogPolyEquiv_matAct`, `NumberTheory.IwasawaTheory.KatoZeta.finrank_modularSymWeight`.
- `NumberTheory.IwasawaTheory.KatoZeta.not_isUnit_factorial_two_zmod_two`, `NumberTheory.IwasawaTheory.KatoZeta.unnormalizedSym_eq_zero_on_diag_mod_two`, `NumberTheory.IwasawaTheory.KatoZeta.isUnit_factorial_weight_sub_two_zmod_iff`.

**Sources**: [Hida 1993](https://doi.org/10.1017/cbo9780511623691), *Elementary Theory of L-functions and Eisenstein Series*; [Shimura 2010](https://doi.org/10.1090/surv/082), *Arithmeticity in the Theory of Automorphic Forms*; [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Scholl 1990](https://doi.org/10.1007/bf01231194), *Motives for modular forms*; [Kato 2018](https://doi.org/10.24033/ast.639), *p-adic Hodge theory and values of zeta functions of modular forms*; [Scholl 1998](https://doi.org/10.1017/cbo9780511662010.011), *An introduction to Kato's Euler systems*


### Periodic Second Bernoulli Distributions, Raabe Relations, and Smooth Siegel Kernels

`PaperLib.NumberTheory.IwasawaTheory.KatoZeta.SiegelBernoulliKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTheory/KatoZeta/SiegelBernoulliKernel.lean) · 131 public theorems · 16 definitions · 1,456 lines

Flags: 2 formalization caveats

This module develops the periodic second Bernoulli function $\widetilde{B}_2(x) = \{x\}^2 - \{x\} + 1/6$ on $\mathbb{Q}$ and $\mathbb{Z}/N\mathbb{Z}$, Raabe's multiplication law and prime-level Euler norm compatibility, Kato's $c$-smoothed distribution ${_c\theta}$ with $(c, d)$-commutation symmetry and twelve-denominator integrality when $\gcd(c, 6) = 1$, two-variable symplectic Siegel regulator kernels on $(\mathbb{Z}/N\mathbb{Z})^2$ with $\mathrm{SL}_2(\mathbb{Z}/N\mathbb{Z})$ invariance and Galois scaling along $Y_1(N)$ cusp sections, `DirichletCharacter` eigenspace projections to $B_{2,\chi}$ with Euler factor $(1 - p\,\chi(p))$, and sharpness witnesses.

**Main declarations**

- `ratFract`, `periodicBernoulli2`, `levelBernoulli2`, `neg_one_twelfth_le_periodicBernoulli2`, `periodicBernoulli2_le_one_sixth`, `periodicBernoulli2_raabe`, `sum_levelBernoulli2`.
- `fiberLift`, `sum_levelBernoulli2_fiber`, `sum_levelBernoulli2_units_fiber_of_dvd`, `sum_levelBernoulli2_units_fiber_of_coprime`.
- `smoothedBernoulli2`, `levelSmoothedBernoulli2`, `smoothedBernoulli2_comm`, `smoothedBernoulli2_raabe`, `twelve_dvd_sq_sub_one_of_isCoprime_six`, `exists_two_mul_intCast_eq_mul_smoothedBernoulli2`, `exists_intCast_eq_two_mul_smoothedBernoulli2`.
- `symplecticPairing`, `siegelRegulatorKernel`, `smoothedSiegelKernel`, `smoothedSiegelDivisorPairing`, `galoisScale`, `siegelCharProjection`, `smoothedSiegelCharProjection`, `generalizedBernoulli2`, `generalizedBernoulli2_changeLevel_prime`.

**Sources**: [Kubert & Lang 1981](https://doi.org/10.1007/978-1-4757-1741-9), *Modular Units*; [Washington 1982](https://doi.org/10.1007/978-1-4684-0133-2), *Introduction to Cyclotomic Fields*; [Lang 1990](https://doi.org/10.1007/978-1-4612-0987-4), *Cyclotomic Fields I and II*; [Kato 2018](https://doi.org/10.24033/ast.639), *p-adic Hodge theory and values of zeta functions of modular forms*; [Scholl 1998](https://doi.org/10.1017/cbo9780511662010.011), *An introduction to Kato's Euler systems*


### Soulé Cyclotomic Twisting, Tame Euler Shifts, and Ordinary `U_p`-Stabilization

`PaperLib.NumberTheory.IwasawaTheory.KatoZeta.SouleTwistNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTheory/KatoZeta/SouleTwistNorm.lean) · 65 public theorems · 49 definitions · 1,364 lines

Flags: 1 formalization caveat

Formal theory of cyclotomic norm towers, Soulé's mod-`p ^ n` cyclotomic twisting operator, tame Euler-polynomial shifting `P_ℓ(X) ↦ P_ℓ(ℓ ^ (-j) X)` over squarefree tame levels, Coleman-ordinary `U_p`-stabilization along wild `p`-power towers, and sharpness obstructions in the zero-slope and trivial-zero regimes (K. Kato, *Astérisque* 295 (2004), §§5.1–5.4, §§8.1–8.4, §8.10, and C. Soulé, *Invent. Math.* 55 (1979), 251–295).

**Main declarations**

- `zmodCastLe`, `unitCastLe`, `kerUnitCastStep`, `cyclotomicPowChar`, `kerStepMulEquiv`, `natCard_kerUnitCastStep`: mod-`p ^ n` unit reductions, step kernels, and power characters.
- `CyclotomicNormTower`, `ModPowLayer`, `souleTwistedTower`, `isNormCompatible_modPowSeq`, `souleGroupRingTwistEquiv`: norm towers, kernel trace, and Soulé's mod-`p ^ n` twisting.
- `groupAlgebraTower`, `unitGroupAlgebraTower`, `padicTateTwistTower`, `padicTateTwistEquivNormCompatible`: concrete towers and `TauCeti.PadicTateTwist` comparison.
- `aeval_twistedFrobInv`, `souleCharProj_tameNorm_modularEuler`, `iteratedTameNorm_twisted_eq_listProd`, `iteratedTameNorm_perm_eq`, `iteratedTameNorm_finset_eq_noncommProd`: tame Euler shifts and squarefree induction.
- `IsWildHeckeNormFamily`, `pStabilizedSeq`, `isNormCompatible_pStabilizedSeq`, `no_unit_hecke_root_of_ap_zero_eps_zero`, `no_normCompatible_stabilization_of_norm_zero`, `tameNorm_twisted_eq_zero_of_trivialZero`: ordinary `U_p`-stabilization and sharpness.

**Sources**: [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Washington 1982](https://doi.org/10.1007/978-1-4684-0133-2), *Introduction to Cyclotomic Fields*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Soulé 1979](https://doi.org/10.1007/bf01406843), *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*; [Kato 2018](https://doi.org/10.24033/ast.639), *p-adic Hodge theory and values of zeta functions of modular forms*; [Scholl 1998](https://doi.org/10.1017/cbo9780511662010.011), *An introduction to Kato's Euler systems*


### Discrete-Valuation Tame Symbols, $p$-adic Residues, and Sign Sharpness

`PaperLib.NumberTheory.IwasawaTheory.KatoZeta.TameValSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTheory/KatoZeta/TameValSymbol.lean) · 53 public theorems · 12 definitions · 938 lines

Flags: 1 formalization caveat

This module develops discrete-valuation residue structures, defines the tame symbol $\partial_V : F^\times \times F^\times \to k^\times$, proves Milnor's tame symbol Steinberg theorem across all four valuation regimes to descend $\partial_V : K_2^{\mathrm{symb}}(F) \to k^\times$, constructs the unconditional $p$-adic tame residue on $\mathbb{Q}$ proving nontriviality of $K_2^{\mathrm{symb}}(\mathbb{Q})$, establishes boundary tame residue formulas for Beilinson's $(c, d)$-smoothed cup products, and proves the sharpness of the sign factor $(-1)^{\mathrm{ord}(u)\,\mathrm{ord}(w)}$ in odd residue characteristic (Milnor, *Introduction to Algebraic K-Theory*, §11, and Kato, *Astérisque* 295, §§1.4, 1.9–1.10).

**Main declarations**

- `NumberTheory.IwasawaTheory.KatoZeta.discreteValSubring`
- `NumberTheory.IwasawaTheory.KatoZeta.DiscreteValResidue`
- `NumberTheory.IwasawaTheory.KatoZeta.tameSymbol`
- `NumberTheory.IwasawaTheory.KatoZeta.tameSymbol_steinberg`
- `NumberTheory.IwasawaTheory.KatoZeta.tameResidueHom`
- `NumberTheory.IwasawaTheory.KatoZeta.ratPadicResidue`
- `NumberTheory.IwasawaTheory.KatoZeta.nontrivial_milnorSymbK2_rat`
- `NumberTheory.IwasawaTheory.KatoZeta.tameSymbol_smoothedCup`
- `NumberTheory.IwasawaTheory.KatoZeta.unsignedTameSymbol`
- `NumberTheory.IwasawaTheory.KatoZeta.not_isSteinbergBimult_unsignedTameSymbol_rat_three`

**Sources**: [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Milnor 1972](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory*; [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*; [Kato 2018](https://doi.org/10.24033/ast.639), *p-adic Hodge theory and values of zeta functions of modular forms*


### Pseudo-Isomorphisms and Elementary Iwasawa Torsion Modules

`PaperLib.NumberTheory.IwasawaTheory.PseudoIsoElementary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTheory/PseudoIsoElementary.lean) · 43 public theorems · 15 definitions · 1,432 lines

Concrete Iwasawa structure theory over `ℤ_[p]⟦X⟧` and `ℤ_[p][X]` for a prime `p`: Weierstrass preparation `g = p ^ μ * P * u`, quotient isomorphism `ℤ_[p]⟦X⟧ ⧸ (P) ≃ₐ[ℤ_[p]] ℤ_[p][X] ⧸ (P)`, pseudo-nullity and pseudo-isomorphisms with finite-layer defect bounds and non-symmetry sharpness at `p = 3`, additive `(μ, λ)` invariants, height-one elementary structure homomorphism (Washington, GTM 83, Theorem 13.12), and invariance of `(μ, λ)` under pseudo-isomorphism.

**Public declarations** (extracted from source; the module docstring lists none)

`IsIwasawaFactorization`, `exists_p_pow_mul_residue_ne_zero`, `exists_isIwasawaFactorization`, `seriesMuOrder`, `seriesDistinguished`, `seriesUnit`, `seriesMuOrder_zero`, `isIwasawaFactorization_series`, `isIwasawaFactorization_unique`, `isIwasawaFactorization_eq_series`, `distinguishedQuotEquiv`, `distinguishedPowerBasis`, `distinguishedPowerBasis_dim`, `finrank_quotient_distinguished`, `finite_quotient_p_pow_distinguished`, `natCard_quotient_p_pow_distinguished`, `isDistinguished_X_pow_add_p`, `IsPseudoNull`, `IsPseudoIsomorphism`, `isPseudoNull_submodule`, `isPseudoNull_quotient`, `isPseudoNull_extension`, `isPseudoNull_iff_annihilated`, `isPseudoIsomorphism_id`, `isPseudoIsomorphism_linearEquiv`, `isPseudoIsomorphism_comp`, `isPseudoIsomorphism_piMap`, `padicValNat_card_defect_le`, `maxIdealIncl`, `isPseudoIsomorphism_maxIdealIncl`, `natCard_coker_maxIdealIncl`, `not_isPseudoIso_reverse_maxIdeal`, `not_isPseudoIso_reverse_mixed`, `infinite_coker_disjoint_support`, `IsElementaryAdmissible`, `muInvariant`, `lambdaInvariant`, `characteristicPoly`, `muInvariant_append`, `lambdaInvariant_append` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Pseudo-Isomorphisms and Elementary Iwasawa Torsion Modules. (43 declarations; Iwasawa 1969; Iwasawa 1962)

**Sources**: [Hida 2000](https://doi.org/10.1017/cbo9780511526046), *Modular Forms and Galois Cohomology*; [Fröhlich & Taylor 1991](https://doi.org/10.1017/cbo9781139172165), *Algebraic Number Theory*; [Iwasawa 1969](https://doi.org/10.2307/1970817), *On p-Adic L-Functions*; [Iwasawa 1962](https://doi.org/10.2307/1970270), *A Class Number Formula for Cyclotomic Fields*


### Kummer–Spiegelung Twist Reflection and Cyclotomic Parity Splitting

`PaperLib.NumberTheory.IwasawaTheory.ReflectionTwistParity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/IwasawaTheory/ReflectionTwistParity.lean) · 73 public theorems · 25 definitions · 1,467 lines

This module develops the algebraic Kummer–Spiegelung twist-reflection formalism, Hensel–Teichmüller character lifting from `(ZMod l)ˣ` to `(ZMod (l ^ k))ˣ`, involution plus/minus eigenspace decomposition, `(ZMod l)ˣ`-isotypic group-ring projectors, Pontryagin-dual cardinality reflection, and Stickelberger–Bernoulli regular-prime vanishing over concrete modular rings.

**Main declarations**

- `neg_one_sq_units`, `neg_one_ne_one_units`, `teichLift`, `teichLift_val_def`, `teichLift_cast_mod`, `teichLift_injective`, `teichLift_pow_pred`, `teichLift_neg_one`: units parity and the Hensel–Teichmüller multiplicative lift `(ZMod l)ˣ →* (ZMod (l ^ k))ˣ`.
- `spiegelDual`, `spiegelDual_involutive`, `spiegelDual_even_iff_odd`, `spiegelDual_zpow_mul`, `neg_one_zpow_even_weight`, `neg_one_zpow_spiegelDual`, `teichLift_spiegel_parity`: integer Kummer–Spiegelung exponent duality `i ↦ 1 - i` and parity reversal at `-1`.
- `ordModUnit`, `twoModUnit`, `IsInvolutionEndo`, `isInvolutionEndo_neg_one`, `plusProj`, `minusProj`, `plusSub`, `minusSub`, `isCompl_plusSub_minusSub`, `eigenSub`, `HasEigenWeight`, `isotypicEndo`, `isotypicEndo_equivariant`, `teichLift_char_sum_dvd`, `teichLift_char_sum_eq_zero`, `isotypicEndo_idem`, `isotypicEndo_orthog`, `isotypicEndo_sum_range`, `range_isotypicEndo_eq`, `isotypicEndo_spiegel_minus`: plus/minus splitting, `(ZMod l)ˣ`-isotypic projectors, and minus-submodule containment.
- `SpiegelungPairing`, `IsSpiegelungEquiv`, `IsLeftNondegen`, `IsPerfectSpiegelung`, `spiegelung_eigen_orthog`, `spiegelung_teich_orthog`, `spiegelung_pair_proj_eq`, `spiegelDualMap`, `spiegelDualMap_injective`, `subsingleton_of_spiegel_zero`, `card_eq_one_of_spiegel_zero`, `natCard_dual_zmod`, `card_dvd_spiegelDual_eigen`, `spiegelDualEquiv`, `card_eq_of_perfectSpiegelung`: Kummer–Spiegelung bilinear duality.
- `IsRegularPair`, `regBernoulliUnit`, `eigenSub_bot_of_stickelberger`, `spiegel_subsingleton_of_reg`, `spiegel_card_eq_one_of_reg`, `isRegularPair_one`, `isRegularPair_two`, `spiegel_card_one_weight_two`, `spiegel_card_one_weight_four`, `scalarTwistAct`, `prodTwistAct`, `spiegelFivePair`, `spiegelSevenSq`, `spiegelIrregPair`, `sharpness_char_two_involution`, `sharpness_irreg_691_nonvanish`: regular-prime vanishing, closed producers, and sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Kummer–Spiegelung Twist Reflection and Cyclotomic Parity Splitting. (73 declarations; Sinnott 1980; Sinnott 1978)

**Sources**: [Hida 2000](https://doi.org/10.1017/cbo9780511526046), *Modular Forms and Galois Cohomology*; [Fröhlich & Taylor 1991](https://doi.org/10.1017/cbo9781139172165), *Algebraic Number Theory*; [Sinnott 1980](https://doi.org/10.1007/bf01389158), *On the Stickelberger ideal and the circular units of an abelian field*; [Sinnott 1978](https://doi.org/10.2307/1970932), *On the Stickelberger Ideal and the Circular Units of a Cyclotomic Field*


