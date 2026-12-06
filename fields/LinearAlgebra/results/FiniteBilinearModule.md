# Finite Bilinear Module

Area `PaperLib.LinearAlgebra.FiniteBilinearModule` of DeepMind's PaperLib: 13 modules, 684 public theorems, 155 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Adjoint` | 74 | Orthogonal-complement lattice, adjoint homomorphisms, indexed sums, and integer twists |
| `BilinearWitt` | 45 | Bilinear Anisotropy, Witt Equivalence of Finite Bilinear Modules, and Minimum Generator Counts |
| `Hyperbolic` | 72 | Metabolic pairings, canonical hyperbolic modules, and primary criteria |
| `IsotropicInduction` | 29 | Rational isotropic induction and small-length leaves for finite quadratic modules |
| `Subquotient` | 48 | Isotropic subgroup correspondence, subquotient tower law, and metabolic reduction |
| `WeilBruhat` | 22 | Bruhat Operators for Odd Prime-Power Weil Representations |
| `WeilCongruence` | 6 | Congruence Subgroup Descent for Odd-Order and Index-II Weil Representations |
| `WeilOperator` | 79 | Finite quadratic Fourier transforms and Weil operators |
| `WeilRep` | 38 | The Metaplectic Weil Representation |
| `Witt/Anisotropic` | 41 | Anisotropic finite quadratic modules, anisotropic cores, and small-universe models |
| `Witt/Equivalence` | 36 | Relational composition of Lagrangians, Witt equivalence, and uniqueness of anisotropic cores |
| `Witt/Graded` | 161 | Graded premetric groups, $s$-twisted products, condensation, and Witt equivalence |
| `Witt/Group` | 33 | The Witt group of finite quadratic modules, exponent `8`, and the Gauss-sign homomorphism |

### Orthogonal-complement lattice, adjoint homomorphisms, indexed sums, and integer twists

`PaperLib.LinearAlgebra.FiniteBilinearModule.Adjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteBilinearModule/Adjoint.lean) · 74 public theorems · 11 definitions · 916 lines

Given a finite bilinear module `A`, we establish the subgroup lattice and Pontryagin quotient laws of orthogonal complements `A.orthogonalComplement`, construct the adjoint homomorphism `FiniteBilinearModule.adjoint` between nondegenerate finite bilinear modules together with its functoriality and kernel-image duality, introduce finite indexed orthogonal sums `FiniteBilinearModule.pi`, and develop integer scalar twists `FiniteBilinearModule.twist` and `FiniteQuadraticModule.twist` together with their radical, nondegeneracy, unit-square scaling isometry, and scaled Gauss-sum properties.

**Main declarations**

- `TauCeti.FiniteBilinearModule.orthogonalComplement_sup`, `TauCeti.FiniteBilinearModule.orthogonalComplement_iSup`, `TauCeti.FiniteBilinearModule.sup_orthogonalComplement_le`, `TauCeti.FiniteBilinearModule.orthogonalComplement_radical`, `TauCeti.FiniteBilinearModule.orthogonalComplement_sup_radical`, `TauCeti.FiniteBilinearModule.orthogonalComplement_sup_radical_inf_sup_radical`, `TauCeti.FiniteBilinearModule.orthogonalComplement_inf_of_radical_le_left`, `TauCeti.FiniteBilinearModule.orthogonalComplement_inf_of_radical_le_right`, `TauCeti.FiniteBilinearModule.IsNondegenerate.orthogonalComplement_inf`: orthogonal complements of subgroup sums, indexed suprema, and intersections under sharp radical criteria.
- `TauCeti.FiniteBilinearModule.orthogonalComplementOrderIso`, `TauCeti.FiniteBilinearModule.orthogonalComplementOrderIso_eq_toDual_iff`, `TauCeti.FiniteBilinearModule.IsNondegenerate.orthogonalComplement_eq_bot_iff`, `TauCeti.FiniteBilinearModule.IsNondegenerate.orthogonalComplement_eq_top_iff`, `TauCeti.FiniteBilinearModule.IsNondegenerate.orthogonalComplement_le_iff_isIsotropic`: order-reversing involution on the subgroup lattice of a nondegenerate module.
- `TauCeti.FiniteBilinearModule.quotientOrthogonalComplementEquiv`, `TauCeti.FiniteBilinearModule.orthogonalComplementEquivCharacterQuotient`: canonical Pontryagin isomorphisms `A ⧸ H⊥ ≃+ CharacterModule H` and `H⊥ ≃+ CharacterModule (A ⧸ H)`.
- `TauCeti.FiniteBilinearModule.exists_nontrivial_orthogonalComplement_inf_ne_sup`: nontrivial boundary witness showing that `(H ⊓ K)⊥ = H⊥ ⊔ K⊥` fails without the radical hypothesis.
- `TauCeti.FiniteBilinearModule.adjoint`, `TauCeti.FiniteBilinearModule.pairing_adjoint_left`, `TauCeti.FiniteBilinearModule.pairing_adjoint_right`, `TauCeti.FiniteBilinearModule.eq_adjoint_iff`, `TauCeti.FiniteBilinearModule.adjointAddEquiv`, `TauCeti.FiniteBilinearModule.adjointEndRingEquiv`: adjoint of an additive homomorphism between nondegenerate finite bilinear modules, its additive equivalence, and its involutive anti-automorphism on `AddMonoid.End A`.
- `TauCeti.FiniteBilinearModule.comap_orthogonalComplement_eq_orthogonalComplement_map_adjoint`, `TauCeti.FiniteBilinearModule.comap_adjoint_orthogonalComplement_eq_orthogonalComplement_map`, `TauCeti.FiniteBilinearModule.ker_adjoint`, `TauCeti.FiniteBilinearModule.range_adjoint`, `TauCeti.FiniteBilinearModule.injective_adjoint_iff_surjective`, `TauCeti.FiniteBilinearModule.surjective_adjoint_iff_injective`, `TauCeti.FiniteBilinearModule.map_pairing_iff_adjoint_comp_eq_id`, `TauCeti.FiniteBilinearModule.map_pairing_addEquiv_iff_adjoint_eq_symm`, `TauCeti.FiniteBilinearModule.Isometry.adjoint_toAddMonoidHom`: preimage-image and kernel-image duality, injectivity-surjectivity duality, and pairing-preservation criteria.
- `TauCeti.FiniteBilinearModule.pi`, `TauCeti.FiniteBilinearModule.pi_pairing`, `TauCeti.FiniteBilinearModule.orthogonalComplement_pi`, `TauCeti.FiniteBilinearModule.radical_pi`, `TauCeti.FiniteBilinearModule.isNondegenerate_pi_iff`, `TauCeti.FiniteBilinearModule.isIsotropic_pi_iff`, `TauCeti.FiniteBilinearModule.isLagrangian_pi_iff`, `TauCeti.FiniteBilinearModule.Isometry.pi`, `TauCeti.FiniteQuadraticModule.pi_toFiniteBilinearModule`: finite indexed orthogonal sums of finite bilinear modules and compatibility with `FiniteQuadraticModule.pi`.
- `TauCeti.FiniteBilinearModule.twist`, `TauCeti.FiniteQuadraticModule.twist`, `TauCeti.FiniteBilinearModule.IsNondegenerate.radical_twist`, `TauCeti.FiniteBilinearModule.IsNondegenerate.isNondegenerate_twist_iff`, `TauCeti.FiniteBilinearModule.IsNondegenerate.isNondegenerate_twist_of_isCoprime`, `TauCeti.FiniteQuadraticModule.twistSqIsometry`, `TauCeti.FiniteQuadraticModule.gaussSum_twist_natCast`, `TauCeti.FiniteBilinearModule.isNondegenerate_zmodStandard_three_twist_two`, `TauCeti.FiniteBilinearModule.not_isNondegenerate_zmodStandard_three_twist_three`: integer scalar twists, radical and nondegeneracy criteria, unit-square scaling isometries, scaled Gauss sums, and non-vacuity witnesses on `ZMod 3`.

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Wall 1963](https://doi.org/10.1016/0040-9383(63)90012-0), *Quadratic forms on finite groups, and related topics*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*


### Bilinear Anisotropy, Witt Equivalence of Finite Bilinear Modules, and Minimum Generator Counts

`PaperLib.LinearAlgebra.FiniteBilinearModule.BilinearWitt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteBilinearModule/BilinearWitt.lean) · 45 public theorems · 16 definitions · 1,181 lines

Flags: 1 formalization caveat

This module develops the bilinear Witt theory of finite bilinear modules (`TauCeti.FiniteBilinearModule`, symmetric biadditive pairings `A × A → ℚ/ℤ`), complementing the quadratic Witt theory in `PaperLib.LinearAlgebra.FiniteBilinearModule.Witt`, together with the minimum generator count `minGenerators` of finite abelian groups and the anisotropic generator invariant `anisotropicGeneratorCount`:

1. **Bilinear anisotropy and anisotropic cores**: `TauCeti.FiniteBilinearModule.IsAnisotropic` (`∀ x : A, A.pairing x x = 0 → x = 0`), characterization via trivial isotropic subgroups, maximal isotropic subgroups `maximalIsotropicSubgroup`, and the anisotropic core `anisotropicCore A := A.orthogonalQuotient A.maximalIsotropicSubgroup`.
2. **Bilinear Lagrangian correspondences, Witt equivalence, and uniqueness of anisotropic cores**: the canonical subquotient Lagrangian correspondence `subquotientCorrespondence` in `A ⊥ (-H⊥ / H)`, relational composition `lagrangianComp` of bilinear Lagrangians, bilinear Witt equivalence `WittEquiv A B` (metabolicity of `A ⊥ (-B)`), uniqueness of anisotropic cores up to `FiniteBilinearModule.Isometry` (`WittEquiv.nonempty_isometry_of_isAnisotropic`, `IsNondegenerate.wittEquiv_iff_nonempty_isometry_anisotropicCore`), and the anisotropic-core characterization of metabolicity.
3. **Minimum generator counts and Witt-invariant anisotropic rank**: `minGenerators G` for finite abelian groups, monotonicity under quotients and subgroups (`minGenerators_le_of_surjective`, `minGenerators_subgroup_le`) via primary `p`-torsion `ZMod p`-dimension, and the Witt-invariant anisotropic generator count `anisotropicGeneratorCount A := minGenerators A.anisotropicCore` with its orthogonal-splitting bound `IsNondegenerate.anisotropicGeneratorCount_le_of_isometry_prod`.

**Main declarations**

- `TauCeti.FiniteBilinearModule.IsAnisotropic`, `isAnisotropic_def`, `isAnisotropic_iff_forall_isIsotropic_eq_bot`, `isAnisotropic_orthogonalQuotient_iff_maximal`, `exists_maximal_isIsotropic`, `maximalIsotropicSubgroup`, `anisotropicCore`, `isAnisotropic_anisotropicCore`, `IsNondegenerate.isNondegenerate_anisotropicCore`.
- `TauCeti.FiniteBilinearModule.zero`, `smallModel`, `smallModelIsometry`, `subquotientCorrespondence`, `IsNondegenerate.isLagrangian_subquotientCorrespondence`, `lagrangianComp`, `IsNondegenerate.isLagrangian_lagrangianComp`, `WittEquiv`, `IsNondegenerate.wittEquiv_refl`, `wittEquiv_symm`, `IsNondegenerate.wittEquiv_trans`, `IsNondegenerate.wittEquiv_prod_of_isMetabolic`, `IsNondegenerate.wittEquiv_anisotropicCore`, `WittEquiv.nonempty_isometry_of_isAnisotropic`, `IsNondegenerate.wittEquiv_iff_nonempty_isometry_anisotropicCore`, `IsNondegenerate.isMetabolic_iff_subsingleton_anisotropicCore`.
- `TauCeti.FiniteBilinearModule.minGenerators`, `minGenerators_le_of_span`, `minGenerators_le_of_surjective`, `minGenerators_subgroup_le`, `TauCeti.FiniteBilinearModule.anisotropicGeneratorCount`, `Isometry.anisotropicGeneratorCount_eq`, `WittEquiv.anisotropicGeneratorCount_eq`, `IsNondegenerate.anisotropicGeneratorCount_le_of_isometry_prod`.

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Wall 1963](https://doi.org/10.1016/0040-9383(63)90012-0), *Quadratic forms on finite groups, and related topics*


### Metabolic pairings, canonical hyperbolic modules, and primary criteria

`PaperLib.LinearAlgebra.FiniteBilinearModule.Hyperbolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteBilinearModule/Hyperbolic.lean) · 72 public theorems · 11 definitions · 1,043 lines

A finite quadratic module `(A, q)` is metabolic when it possesses a quadratic Lagrangian `H ≤ A` (`q|_H = 0` and `H = H⊥`). This file introduces the bilinear counterpart `TauCeti.FiniteBilinearModule.IsMetabolic`, develops metabolic closure laws under orthogonal sums, form negation, and opposite-form diagonals `A ⊥ (-A)`, constructs the canonical hyperbolic finite bilinear and quadratic modules `H_bil(G)` and `H(G)` on `G × CharacterModule G` for any finite abelian group `G`, establishes the split-metabolic recognition theorem characterizing modules isometric to `H(G)` via complementary isotropic subgroups, exhibits non-hyperbolic metabolic odd cyclic modules `q_θ^{(p)}(p^{2j})` alongside non-metabolic dyadic cyclic modules `q_θ^{(2)}(2^k)`, and proves prime-by-prime primary decomposition criteria for Lagrangians, metabolicity, Gauss sums, and modulo-`8` Gauss signs.

**Main declarations**

- `TauCeti.FiniteBilinearModule.IsMetabolic`, `TauCeti.FiniteBilinearModule.isMetabolic_def`, `TauCeti.FiniteBilinearModule.isMetabolic_of_subsingleton`, `TauCeti.FiniteBilinearModule.IsMetabolic.isSquare_natCard`, `TauCeti.FiniteBilinearModule.Isometry.isMetabolic_iff`, `TauCeti.FiniteBilinearModule.IsMetabolic.prod`, `TauCeti.FiniteBilinearModule.isMetabolic_neg_iff`, `TauCeti.FiniteBilinearModule.IsNondegenerate.isMetabolic_prod_neg`, `TauCeti.FiniteQuadraticModule.isMetabolic_of_subsingleton`, `TauCeti.FiniteQuadraticModule.IsMetabolic.toFiniteBilinearModule`, `isMetabolic_toFiniteBilinearModule_and_not_isMetabolic_zmodStandard_two_prod`, `nontrivial_and_isMetabolic_bilinear_not_quadratic_zmodStandard_two_prod`, `TauCeti.FiniteQuadraticModule.IsMetabolic.prod`, `TauCeti.FiniteQuadraticModule.isMetabolic_neg_iff`, `TauCeti.FiniteQuadraticModule.IsNondegenerate.isMetabolic_prod_neg`: metabolic closure laws, diagonal metabolics, and separation of quadratic from bilinear metabolicity on `(ℤ/2ℤ)²`.
- `TauCeti.FiniteBilinearModule.hyperbolic`, `TauCeti.FiniteQuadraticModule.hyperbolic`, `TauCeti.FiniteQuadraticModule.gaussSum_hyperbolic`, `TauCeti.FiniteQuadraticModule.gaussSign_hyperbolic`, `TauCeti.FiniteQuadraticModule.hyperbolicCongr`, `TauCeti.FiniteQuadraticModule.hyperbolicNegIsometry`, `TauCeti.FiniteQuadraticModule.hyperbolicProdIsometry`, `TauCeti.FiniteQuadraticModule.dyadicUIsometryHyperbolic`: canonical hyperbolic modules `H_bil(G)` and `H(G)`, complementary Lagrangian axes, Gauss invariants, functoriality, negation and product isometries, and identification with `dyadicU k`.
- `TauCeti.FiniteQuadraticModule.isLagrangian_of_isCompl_of_isLagrangian`, `TauCeti.FiniteQuadraticModule.hyperbolicIsometryOfIsCompl`, `TauCeti.FiniteQuadraticModule.exists_isometry_hyperbolic_iff`, `TauCeti.FiniteQuadraticModule.exists_isometry_hyperbolic_iff_exists_isCompl_isIsotropic`: split-metabolic recognition theorem.
- `TauCeti.FiniteQuadraticModule.isLagrangian_zmultiples_oddCyclic_even_pow`, `TauCeti.FiniteQuadraticModule.isMetabolic_oddCyclic_even_pow`, `TauCeti.FiniteQuadraticModule.not_nonempty_isometry_hyperbolic_oddCyclic_even_pow`, `TauCeti.FiniteQuadraticModule.isMetabolic_and_not_hyperbolic_oddCyclic_nine`, `TauCeti.FiniteQuadraticModule.not_isMetabolic_dyadicCyclic`, `TauCeti.FiniteQuadraticModule.nontrivial_and_not_isMetabolic_dyadicCyclic_two`: even-exponent odd cyclic non-hyperbolic metabolics and non-metabolicity of dyadic cyclic generators.
- `TauCeti.FiniteBilinearModule.addSubgroup_eq_iff_primaryPart_eq`, `TauCeti.FiniteBilinearModule.subsingleton_primaryComponent_of_not_dvd`, `TauCeti.FiniteBilinearModule.isLagrangian_iff_primaryPart`, `TauCeti.FiniteQuadraticModule.isLagrangian_iff_primaryPart`, `TauCeti.FiniteBilinearModule.isMetabolic_iff_forall_primaryComponent`, `TauCeti.FiniteBilinearModule.isMetabolic_iff_forall_primeFactors`, `TauCeti.FiniteQuadraticModule.isMetabolic_iff_forall_primaryComponent`, `TauCeti.FiniteQuadraticModule.isMetabolic_iff_forall_primeFactors`, `TauCeti.FiniteQuadraticModule.gaussSum_eq_prod_primaryComponent`, `TauCeti.FiniteQuadraticModule.IsNondegenerate.gaussSign_eq_sum_primaryComponent`: local-to-global primary decomposition of Lagrangians, metabolicity, Gauss sums, and Gauss signs.

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Wall 1963](https://doi.org/10.1016/0040-9383(63)90012-0), *Quadratic forms on finite groups, and related topics*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*


### Rational isotropic induction and small-length leaves for finite quadratic modules

`PaperLib.LinearAlgebra.FiniteBilinearModule.IsotropicInduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteBilinearModule/IsotropicInduction.lean) · 29 public theorems · 10 definitions · 1,178 lines

Flags: 1 formalization caveat

For a finite quadratic module `(A, q)` and `a ∈ ℚ/ℤ`, `normGradedSubspace A a ⊆ (A → ℚ)` is the rational subspace supported on `{x ∈ A | q(x) = a}`. For each quadratically isotropic subgroup `H ≤ A`, `isotropicIndRat A H hH : (H⊥ / H → ℚ) →ₗ[ℚ] (A → ℚ)` pulls back functions along `H⊥ ↠ H⊥ / H` and extends by zero outside `H⊥`. It preserves the norm grading, agrees with complex isotropic induction `WeilOperator.isotropicInd` under `ℚ ↪ ℂ`, and satisfies transitivity along `orthogonalQuotientTowerIsometry`.

**Main declarations**

- `TauCeti.FiniteQuadraticModule.normGradedSubspace`, `normGradedSubspace_def`, `mem_normGradedSubspace_iff`, `single_mem_normGradedSubspace`: norm-graded rational subspace.
- `TauCeti.FiniteQuadraticModule.isotropicIndRat`, `isotropicIndRatGraded`, `isotropicIndRat_single`, `isotropicIndRat_mem_normGradedSubspace`, `ratCast_isotropicIndRat_eq_isotropicInd`, `isotropicIndRat_comp_isotropicIndRat`: rational isotropic induction, coset-sum formula, complex compatibility, and tower transitivity.
- `TauCeti.FiniteQuadraticModule.pTorsion`, `pLength`, `card_pTorsion_eq_pow_pLength`, `pLength_eq_zero_of_not_dvd_card`, `two_nsmul_quadratic_eq_zero_iff_pairing_self_eq_zero`: `p`-torsion `ZMod p`-vector space, `p`-length, and `2`-torsion polar norm criterion.
- `TauCeti.FiniteQuadraticModule.single_mem_iSup_isotropicIndRat_of_two_dim_isotropic`, `normGradedSubspace_eq_iSup_isotropicIndRat_of_odd_prime`, `normGradedSubspace_eq_iSup_isotropicIndRat_of_two`: 2-dimensional and large-length spanning.
- `TauCeti.FiniteQuadraticModule.HasSmallPrimaryLengths`, `Isometry.hasSmallPrimaryLengths_iff`, `normGradedSubspace_eq_iSup_isotropicIndRat_hasSmallPrimaryLengths`: small-length leaf predicate, isometry invariance, and spanning by small-length orthogonal quotients.
- `TauCeti.FiniteQuadraticModule.hasSmallPrimaryLengths_zmodStandard_two`, `hasSmallPrimaryLengths_pi_six_zmodStandard_two`, `not_hasSmallPrimaryLengths_pi_three_hyperbolic_zmod_two`, `exists_nontrivial_hasSmallPrimaryLengths_dichotomy`: nontrivial positive, negative, and boundary witnesses.

**Sources**: [Bruinier 2002](https://doi.org/10.1007/b83278), *Borcherds Products on O(2, l) and Chern Classes of Heegner Divisors*; [Scheithauer 2015](https://doi.org/10.1215/00277630-3335405), *Some constructions of modular forms for the Weil representation of SL 2 (ℤ)*; [Strömberg 2013](https://doi.org/10.1007/s00209-013-1145-x), *Weil representations associated with finite quadratic modules*


### Isotropic subgroup correspondence, subquotient tower law, and metabolic reduction

`PaperLib.LinearAlgebra.FiniteBilinearModule.Subquotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteBilinearModule/Subquotient.lean) · 48 public theorems · 9 definitions · 1,003 lines

For an isotropic subgroup `H` of a finite bilinear module `A` (or a quadratically isotropic subgroup `H` of a finite quadratic module `A`), restricting the form to `H⊥` and dividing by `H` produces the orthogonal quotient `H⊥ / H` (`TauCeti.FiniteBilinearModule.orthogonalQuotient` and `TauCeti.FiniteQuadraticModule.orthogonalQuotient`). We establish three structural laws:

1. **Isotropic subgroup correspondence**: pullback and pushforward along `π_H : H⊥ →+ H⊥ / H` define an order isomorphism between `AddSubgroup (H⊥ / H)` and `{ K : AddSubgroup A // H ≤ K ∧ K ≤ H⊥ }`, identifying `Kbar⊥ = π_H(K⊥)` and matching bilinear and quadratic isotropy and Lagrangianity between `H⊥ / H` and `A`.
2. **Transitive subquotient tower law**: for nested subgroups `H ≤ K ≤ H⊥` (bilinear) or nested quadratically isotropic subgroups `H ≤ K` (quadratic) with image `Kbar = π_H(K ∩ H⊥)`, descending `π_K` yields an explicit canonical isometry `(H⊥ / H) // Kbar ≅ K⊥ / K`.
3. **Metabolic invariance under isotropic reduction**: if `H⊥ / H` is metabolic for isotropic `H`, then `A` is unconditionally metabolic. Conversely, when `A` is nondegenerate, for every isotropic `H ≤ A` and Lagrangian `L ≤ A`, `π_H(L ∩ H⊥)` is a Lagrangian of `H⊥ / H`, so `H⊥ / H` is metabolic if and only if `A` is metabolic.

**Main declarations**

- In both `TauCeti.FiniteBilinearModule` and `TauCeti.FiniteQuadraticModule`:
- `orthogonalQuotientSubgroupOrderIso`: order isomorphism between `AddSubgroup (H⊥ / H)` and `{ K : AddSubgroup A // H ≤ K ∧ K ≤ H⊥ }` for isotropic `H`.
- `orthogonalComplement_map_orthogonalQuotientMk`, `orthogonalComplement_orthogonalQuotient_eq_map`: identification `Kbar⊥ = π_H(K⊥)` for `H ≤ K ≤ H⊥` and its dual starting from `Kbar`.
- `isIsotropic_map_orthogonalQuotientMk_iff`, `isIsotropic_orthogonalQuotientSubgroupOrderIso_iff`, `isLagrangian_map_orthogonalQuotientMk_iff`, `isLagrangian_orthogonalQuotientSubgroupOrderIso_iff`: isotropic and Lagrangian correspondence between `H⊥ / H` and `A`.
- `orthogonalQuotientTowerIsometry`: transitive subquotient tower isometry `((H⊥ / H) // Kbar) ≅ (K⊥ / K)` with `@[simp, grind =]` representative formulas.
- `isMetabolic_of_isMetabolic_orthogonalQuotient`, `IsNondegenerate.isLagrangian_map_orthogonalQuotientMk`, `IsNondegenerate.isMetabolic_orthogonalQuotient_iff`: unconditional metabolic lift, nondegenerate Lagrangian descent `π_H(L ∩ H⊥)`, and nondegenerate metabolic invariance under isotropic reduction.
- `TauCeti.FiniteQuadraticModule.exists_nontrivial_nested_tower_hyperbolic_zmod_four`, `TauCeti.FiniteQuadraticModule.exists_nontrivial_nested_tower_hyperbolic_zmod_eight`, `TauCeti.FiniteQuadraticModule.exists_nontrivial_nondegenerate_not_metabolic_subquotient`: nontrivial nested isotropic tower and positive/negative subquotient metabolicity witnesses.

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*; [Wall 1963](https://doi.org/10.1016/0040-9383(63)90012-0), *Quadratic forms on finite groups, and related topics*


### Bruhat Operators for Odd Prime-Power Weil Representations

`PaperLib.LinearAlgebra.FiniteBilinearModule.WeilBruhat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteBilinearModule/WeilBruhat.lean) · 22 public theorems · 5 definitions · 809 lines

Flags: 1 formalization caveat

For a nondegenerate finite quadratic module `A` of odd order annihilated by an odd prime power `p ^ k`, this module develops the finite Bruhat generators on `A → ℂ`: the quadratic phase operator `weilCongruenceU`, the quadratic Gauss-sum twist ratio `weilTwistRatio`, the scaling-multiplier operator `weilCongruenceD`, and the Fourier reflection `weilCongruenceW`, together with their multiplicative laws and the Bruhat Weyl relation `w * u(x) * w = u(-x⁻¹) * d(x) * w * u(-x⁻¹)` for `x : (ZMod (p ^ k))ˣ`.

**Main declarations**

- `TauCeti.FiniteQuadraticModule.odd_of_pow_kill`: any module annihilated by a power of an odd number has odd cardinality.
- `TauCeti.FiniteQuadraticModule.exists_isometry_pi_oddCyclic_of_odd`: Nikulin's generator decomposition specialized to odd-order nondegenerate modules as an orthogonal sum of odd cyclic components.
- `TauCeti.FiniteQuadraticModule.weilCongruenceU`: unipotent upper-triangular action `weilCongruenceU A x f γ = expCircle (x.val • A.quadratic γ) * f γ`, with `weilCongruenceU_def`, `weilCongruenceU_apply`, `weilCongruenceU_add`, `weilCongruenceU_zero`, `weilCongruenceU_one`.
- `TauCeti.FiniteQuadraticModule.weilTwistRatio`: Gauss-sum ratio `(A.twist a.1.val).gaussSum / A.gaussSum`, with `weilTwistRatio_mul`, `weilTwistRatio_sq`, `weilTwistRatio_ne_zero`, `weilTwistRatio_one`, `weilTwistRatio_neg_one`.
- `TauCeti.FiniteQuadraticModule.weilCongruenceD`: diagonal torus operator scaling by `weilTwistRatio A a` and permuting by `a⁻¹`, with `weilCongruenceD_apply`, `weilCongruenceD_mul`, `weilCongruenceD_one`, `weilCongruenceD_mul_weilCongruenceU`.
- `TauCeti.FiniteQuadraticModule.weilCongruenceW`: normalized `S`-reflection `weilRepEquiv hA mpS`, with `weilCongruenceW_def`, `weilCongruenceW_apply`, `weilCongruenceD_mul_weilCongruenceW`, `weilCongruenceW_sq_eq_weilCongruenceD_neg_one`, `weilCongruenceW_mul_weilCongruenceU_mul_weilCongruenceW`.

**Sources**: [Bruinier 2002](https://doi.org/10.1007/b83278), *Borcherds Products on O(2, l) and Chern Classes of Heegner Divisors*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*; [Strömberg 2013](https://doi.org/10.1007/s00209-013-1145-x), *Weil representations associated with finite quadratic modules*; [Scheithauer 2015](https://doi.org/10.1215/00277630-3335405), *Some constructions of modular forms for the Weil representation of SL 2 (ℤ)*


### Congruence Subgroup Descent for Odd-Order and Index-II Weil Representations

`PaperLib.LinearAlgebra.FiniteBilinearModule.WeilCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteBilinearModule/WeilCongruence.lean) · 6 public theorems · 6 definitions · 1,376 lines

Using the Bruhat generator calculus from `WeilBruhat`, this module constructs the explicit finite congruence representation `modPrimePowWeilRep` of `SL(2, ZMod (p ^ k))` on `A → ℂ` for any nondegenerate finite quadratic module `A` killed by an odd prime power `p ^ k`, proves compatibility with `weilRepSL2Z` under congruence reduction, and concludes that `CongruenceSubgroup.Gamma N ≤ ker (weilRepSL2Z ...)` for every nondegenerate odd-order module `A` annihilated by `N`. In addition, it establishes `Gamma 2 ≤ ker (weilRepSL2Z ...)` for every nondegenerate module `A` satisfying the index-`II` condition `∀ γ : A, 2 • A.quadratic γ = 0`.

**Main declarations**

- `TauCeti.FiniteQuadraticModule.modPrimePowWeilRep`: finite congruence representation `SL(2, ZMod (p ^ k)) →* (A → ℂ) →ₗ[ℂ] (A → ℂ)` for an odd prime `p` and `A` killed by `p ^ k`.
- `TauCeti.FiniteQuadraticModule.modPrimePowWeilRep_map`: compatibility of `modPrimePowWeilRep` with `weilRepSL2Z` along `Matrix.SpecialLinearGroup.map (Int.castRingHom (ZMod (p ^ k)))`.
- `TauCeti.FiniteQuadraticModule.weilRepSL2Z_eq_id_of_mem_gamma_of_odd`: for any nondegenerate finite quadratic module `A` of odd order killed by `N`, `M ∈ CongruenceSubgroup.Gamma N` acts trivially under `weilRepSL2Z`.
- `TauCeti.FiniteQuadraticModule.two_nsmul_eq_zero_of_two_nsmul_quadratic_eq_zero`, `TauCeti.FiniteQuadraticModule.two_nsmul_gaussSign_eq_zero_of_two_nsmul_quadratic_eq_zero`, `TauCeti.FiniteQuadraticModule.four_nsmul_gaussSign_eq_zero_of_two_nsmul_quadratic_eq_zero`, `TauCeti.FiniteQuadraticModule.weilRepSL2Z_eq_id_of_mem_gamma_two_of_two_nsmul_quadratic_eq_zero`: Gauss-sign doubling and `Gamma 2`-invariance for nondegenerate modules of index `II`.

**Sources**: [Bruinier 2002](https://doi.org/10.1007/b83278), *Borcherds Products on O(2, l) and Chern Classes of Heegner Divisors*; [Strömberg 2013](https://doi.org/10.1007/s00209-013-1145-x), *Weil representations associated with finite quadratic modules*; [Scheithauer 2015](https://doi.org/10.1215/00277630-3335405), *Some constructions of modular forms for the Weil representation of SL 2 (ℤ)*; [Boylan 2014](https://doi.org/10.1007/978-3-319-12916-7), *Jacobi Forms, Finite Quadratic Modules and Weil Representations over Number Fields*


### Finite quadratic Fourier transforms and Weil operators

`PaperLib.LinearAlgebra.FiniteBilinearModule.WeilOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteBilinearModule/WeilOperator.lean) · 79 public theorems · 11 definitions · 961 lines

Flags: 1 formalization caveat

For a finite quadratic module `(A, q)` with polar bilinear pairing `b`, the complex function space `A → ℂ` carries the positive-definite Hermitian inner product `weilInner A f g = ∑ᶠ x : A, conj (f x) * g x` and the canonical `ℂ`-linear operators generating the finite Weil (metaplectic) representation: charge conjugation `chargeConj`, the quadratic phase operator `weilT` (with inverse `weilTInv`), the unnormalized bilinear Fourier transform `weilFourier`, and the normalized Fourier operator `weilS = (√|A|)⁻¹ • weilFourier`.

**Main declarations**

- `weilInner`, `chargeConj`, `chargeConjEquiv`, `weilT`, `weilTInv`, `weilTEquiv`, `weilFourier`, `weilS`, `orthogonalAction`, `isotropicInd`, `isotropicRes`: Hermitian pairing, Weil operators, `O(A)` permutation representation, and isotropic subquotient intertwiners on `A → ℂ`.
- `weilT_comp_weilFourier_braid`: universal twisted braid identity `T ∘ 𝓕 ∘ T ∘ 𝓕 ∘ T = G(A) • 𝓕`.
- `IsNondegenerate.weilFourier_comp_weilFourier`, `IsNondegenerate.weilS_comp_weilS`, `IsNondegenerate.weilS_pow_four`, `IsNondegenerate.weilT_comp_weilS_braid`, `IsNondegenerate.weilS_mul_weilT_pow_three`, `IsNondegenerate.weilS_mul_weilT_pow_three_eq_chargeConj_iff`, `weilS_mul_weilT_pow_three_ne_chargeConj_zmodStandard_two`: Fourier inversion, Plancherel unitarity, projective `SL₂(ℤ)` modular relation, `gaussSign = 0` criterion, and `A₁` witness.
- `isotropicRes_orthogonalQuotientMk`, `weilInner_isotropicInd`, `isotropicRes_comp_isotropicInd`, `weilFourier_comp_isotropicInd`, `isotropicRes_comp_weilFourier`, `IsNondegenerate.weilS_comp_isotropicInd`, `IsNondegenerate.isotropicRes_comp_weilS`: coset well-definedness, subquotient adjointness, and Weil intertwining.

**Sources**: [Bruinier 2002](https://doi.org/10.1007/b83278), *Borcherds Products on O(2, l) and Chern Classes of Heegner Divisors*; [Borcherds 1998](https://doi.org/10.1007/s002220050232), *Automorphic forms with singularities on Grassmannians*; [Strömberg 2013](https://doi.org/10.1007/s00209-013-1145-x), *Weil representations associated with finite quadratic modules*; [Scheithauer 2015](https://doi.org/10.1215/00277630-3335405), *Some constructions of modular forms for the Weil representation of SL 2 (ℤ)*


### The Metaplectic Weil Representation

`PaperLib.LinearAlgebra.FiniteBilinearModule.WeilRep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteBilinearModule/WeilRep.lean) · 38 public theorems · 9 definitions · 730 lines

This module constructs the unitary metaplectic Weil representation `weilRep` of `ModularGroup.Mp2Z` on `A → ℂ` for any nondegenerate finite quadratic module `A`, its standard orthonormal basis `{weilE A γ}`, its compatibility with orthogonal-group actions, isometries, isotropic subquotient induction/restriction, and tensor products over orthogonal direct sums, and its factorization `weilRepSL2Z` through `SL(2, ℤ)` whenever `4 • A.gaussSign = 0` (including all odd-order nondegenerate modules).

**Main declarations**

- `TauCeti.FiniteQuadraticModule.weilE`, `TauCeti.FiniteQuadraticModule.weilBasis`: standard orthonormal basis `{e_γ}_{γ ∈ A}` of `A → ℂ` and dimension formula `finrank_fun_eq_natCard`.
- `TauCeti.FiniteQuadraticModule.weilSEquiv`, `TauCeti.FiniteQuadraticModule.weilRepEquiv`, `TauCeti.FiniteQuadraticModule.weilRep`: unitary metaplectic Weil representation `ModularGroup.Mp2Z →* (A → ℂ) →ₗ[ℂ] (A → ℂ)`, generator formulas (`weilRep_mpT`, `weilRep_mpS`, `weilRep_mpZ`, `weilRep_mpJ`, `weilRep_weilE_mpT`, `weilRep_weilE_mpS`), unitarity (`weilInner_weilRep`), `O(A)`-equivariance (`weilRep_comp_orthogonalAction`), subquotient intertwining (`weilRep_comp_isotropicInd`, `isotropicRes_comp_weilRep`), isometry functoriality (`weilRep_comp_isometryLinearEquiv`), and tensor-product decomposition (`prodTensorEquiv`, `weilRep_prod_intertwine`).
- `TauCeti.FiniteQuadraticModule.four_nsmul_gaussSign_eq_zero_of_odd`, `TauCeti.FiniteQuadraticModule.weilRepSL2Z`: descent to `SL(2, ℤ)` when `4 • A.gaussSign = 0`.

**Sources**: [Bruinier 2002](https://doi.org/10.1007/b83278), *Borcherds Products on O(2, l) and Chern Classes of Heegner Divisors*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*; [Borcherds 1998](https://doi.org/10.1007/s002220050232), *Automorphic forms with singularities on Grassmannians*; [Strömberg 2013](https://doi.org/10.1007/s00209-013-1145-x), *Weil representations associated with finite quadratic modules*


### Anisotropic finite quadratic modules, anisotropic cores, and small-universe models

`PaperLib.LinearAlgebra.FiniteBilinearModule.Witt.Anisotropic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteBilinearModule/Witt/Anisotropic.lean) · 41 public theorems · 8 definitions · 395 lines

For a finite quadratic module `(A, q)`, we introduce anisotropy (`IsAnisotropic`), prove its equivalence with the absence of nontrivial quadratic-isotropic subgroups and its prime-by-prime primary decomposition criterion, characterize maximal quadratic-isotropic subgroups `H ≤ A` by anisotropy of `H⊥ / H`, construct the anisotropic core `A.anisotropicCore`, and record positive and negative nontrivial witnesses (`dyadicCyclic 1 1` and `dyadicU 1`).

**Main declarations**

- `neg_neg`, `IsAnisotropic`, `isAnisotropic_def`, `IsAnisotropic.eq_zero_of_quadratic_eq_zero`, `isAnisotropic_iff_forall_isIsotropic_eq_bot`, `isAnisotropic_of_subsingleton`, `IsAnisotropic.restrict`, `Isometry.isAnisotropic_iff`, `isAnisotropic_neg_iff`, `isAnisotropic_iff_forall_primaryComponent`, `isAnisotropic_iff_forall_primeFactors`, `isAnisotropic_orthogonalQuotient_iff_maximal`, `exists_maximal_isIsotropic`, `maximalIsotropicSubgroup`, `maximalIsotropicSubgroup_def`, `maximal_maximalIsotropicSubgroup`, `isIsotropic_maximalIsotropicSubgroup`, `anisotropicCore`, `anisotropicCore_def`, `isAnisotropic_anisotropicCore`, `IsNondegenerate.isNondegenerate_anisotropicCore`, `IsNondegenerate.gaussSign_anisotropicCore`, `isAnisotropic_dyadicCyclic_one`, `isAnisotropic_oddCyclic_prime`, `not_isAnisotropic_dyadicU`, `nontrivial_and_isAnisotropic_dyadicCyclic_one`, `nontrivial_and_not_isAnisotropic_dyadicU_one`: anisotropy, primary decomposition, maximal isotropic reduction, anisotropic cores, and witnesses.
- `zero`, `zero_def`, `instSubsingletonZero`, `natCard_zero`, `isNondegenerate_zero`, `isMetabolic_zero`, `isAnisotropic_zero`, `gaussSign_zero`, `prodSubsingletonLeftIsometry`, `prodSubsingletonRightIsometry`, `smallModel`, `smallModel_def`, `smallModelIsometry`, `smallModelIsometry_def`, `isNondegenerate_smallModel_iff`, `IsNondegenerate.smallModel`, `isMetabolic_smallModel_iff`, `isAnisotropic_smallModel_iff`, `natCard_smallModel`, `gaussSum_smallModel`, `gaussSign_smallModel`: canonical trivial module and small-universe model.

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Wall 1963](https://doi.org/10.1016/0040-9383(63)90012-0), *Quadratic forms on finite groups, and related topics*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*


### Relational composition of Lagrangians, Witt equivalence, and uniqueness of anisotropic cores

`PaperLib.LinearAlgebra.FiniteBilinearModule.Witt.Equivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteBilinearModule/Witt/Equivalence.lean) · 36 public theorems · 7 definitions · 547 lines

We define relational composition `lagrangianComp` of correspondences and prove via the four-factor orthogonal-complement intersection law that composing quadratic Lagrangians preserves the Lagrangian property. Defining Witt equivalence `WittEquiv A B` as metabolicity of `A ⊥ (-B)`, we establish equivalence and congruence laws, Gauss-sign invariance, the canonical subquotient Lagrangian correspondence `A ~_W (H⊥ / H)`, metabolic characterization via `zero`, stable isometry characterizations (`wittEquiv_iff_exists_isometry_prod_metabolic` and its same-universe variant), and nontrivial positive/negative witnesses.

**Main declarations**

- `lagrangianComp`, `lagrangianComp_def`, `mem_lagrangianComp_iff`, `IsIsotropic.lagrangianComp`, `IsNondegenerate.isLagrangian_lagrangianComp`, `WittEquiv`, `wittEquiv_def`, `wittEquiv_iff_exists_isLagrangian`, `IsNondegenerate.wittEquiv_refl`, `wittEquiv_symm`, `wittEquiv_comm`, `IsNondegenerate.wittEquiv_trans`, `Isometry.wittEquiv`, `IsNondegenerate.wittEquiv_prod_assoc`, `Isometry.wittEquiv_iff`, `WittEquiv.prod`, `wittEquiv_neg_iff`, `WittEquiv.gaussSign_eq`, `subquotientCorrespondence`, `subquotientCorrespondence_def`, `mem_subquotientCorrespondence_iff`, `isIsotropic_subquotientCorrespondence`, `IsNondegenerate.isLagrangian_subquotientCorrespondence`, `IsNondegenerate.wittEquiv_orthogonalQuotient`, `IsNondegenerate.wittEquiv_anisotropicCore`, `wittEquiv_of_subsingleton_iff`, `wittEquiv_zero_iff`, `zero_wittEquiv_iff`, `IsNondegenerate.wittEquiv_prod_of_isMetabolic`, `IsNondegenerate.wittEquiv_iff_exists_isometry_prod_metabolic`, `IsNondegenerate.wittEquiv_iff_exists_isometry_prod_metabolic_sameUniverse`, `nontrivial_and_wittEquiv_not_isometric_dyadicU_oddCyclic_nine`, `nontrivial_and_not_wittEquiv_dyadicCyclic_one_dyadicU_one`: Lagrangian composition, Witt equivalence, subquotient correspondence, stable isometry, and witnesses.
- `WittEquiv.nonempty_isometry_of_isAnisotropic`, `IsNondegenerate.wittEquiv_iff_nonempty_isometry_of_isAnisotropic`, `IsNondegenerate.nonempty_isometry_orthogonalQuotient_of_maximal`, `IsNondegenerate.nonempty_isometry_orthogonalQuotient_anisotropicCore`, `IsNondegenerate.wittEquiv_iff_nonempty_isometry_anisotropicCore`, `IsNondegenerate.isMetabolic_iff_subsingleton_anisotropicCore`: uniqueness of anisotropic cores.

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*; [Wall 1963](https://doi.org/10.1016/0040-9383(63)90012-0), *Quadratic forms on finite groups, and related topics*


### Graded premetric groups, $s$-twisted products, condensation, and Witt equivalence

`PaperLib.LinearAlgebra.FiniteBilinearModule.Witt.Graded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteBilinearModule/Witt/Graded.lean) · 161 public theorems · 44 definitions · 1,436 lines

For abelian grading and value groups `A` and `C` with a syllepsis exponent `σ : A →+ A →+ C`, we formalize finite `A`-graded `C`-valued premetric groups `GradedPremetricGroup A C`, the `s`-twist cross term `twistCross σ x y = σ x y + 2 • σ y x`, the `s`-twisted product `twistedProd σ X Y`, and the `s`-opposite `sOpposite σ X` with `c = 3` shift `3 • σ (X.grade x) (X.grade x)`.

**Public declarations** (extracted from source; the module docstring lists none)

`SyllepsisExponent`, `twistCross`, `twistCross_def`, `twistCross_zero`, `twistCross_zero_left`, `twistCross_zero_right`, `twistCross_neg_left`, `twistCross_neg_right`, `twistCross_add_left`, `twistCross_add_right`, `twistCross_self`, `twistCross_add_swap`, `GradedPremetricGroup`, `pairing`, `pairing_def`, `pairing_apply`, `polar_eq_pairing`, `pairing_comm`, `pairing_self`, `gradeZero`, `gradeZero_def`, `mem_gradeZero_iff`, `orthogonalComplement`, `orthogonalComplement_def`, `mem_orthogonalComplement_iff`, `orthogonalComplement_anti`, `orthogonalComplement_bot`, `le_orthogonalComplement_orthogonalComplement`, `IsIsotropic`, `isIsotropic_def`, `IsIsotropic.mono`, `isIsotropic_bot`, `IsIsotropic.pairing_eq_zero`, `IsIsotropic.le_orthogonalComplement`, `IsLagrangian`, `isLagrangian_def`, `IsLagrangian.le_gradeZero`, `IsLagrangian.isIsotropic`, `IsLagrangian.orthogonalComplement_eq`, `isLagrangian_iff_of_le_gradeZero_of_isIsotropic` …

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Joyal & Street 1993](https://doi.org/10.1006/aima.1993.1055), *Braided Tensor Categories*; [Davydov, Müger, Nikshych & Ostrik 2012](https://doi.org/10.1515/crelle.2012.014), *The Witt group of non-degenerate braided fusion categories*


### The Witt group of finite quadratic modules, exponent `8`, and the Gauss-sign homomorphism

`PaperLib.LinearAlgebra.FiniteBilinearModule.Witt.Group` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteBilinearModule/Witt/Group.lean) · 33 public theorems · 8 definitions · 530 lines

Transporting arbitrary nondegenerate finite quadratic modules to `Type 0` via `smallModel`, we construct the abelian Witt group `WittGroup` as the quotient of `{ A : FiniteQuadraticModule.{0} // A.IsNondegenerate }` by `WittEquiv` (`wittSetoid`), prove that orthogonal sums, form negation, orthogonal quotients, anisotropic cores, and finite indexed sums descend cleanly to `WittGroup`, establish that `WittGroup` has exponent `8` (and exponent `4` on odd-order modules), descend `gaussSign` to a surjective homomorphism `gaussSignHom : WittGroup →+ ZMod 8` attaining `1` on the order-`8` class of `q_1^{(2)}(2)`, and show that Nikulin's anisotropic module `q_2^{(5)}(5)` defines an element of exact order `2` in `ker gaussSignHom`.

**Main declarations**

- `wittSetoid`, `wittSetoid_rel_iff`, `WittGroup`, `instZeroWittGroup`, `instNegWittGroup`, `instAddWittGroup`, `instAddCommGroupWittGroup`, `wittClass`, `wittClass_def`, `wittClass_eq_iff`, `wittClass_zero`, `wittClass_eq_zero_iff`, `Isometry.wittClass_eq`, `wittClass_prod`, `wittClass_neg`, `wittClass_orthogonalQuotient`, `wittClass_anisotropicCore`, `wittClass_pi`, `exists_wittClass_eq`, `exists_anisotropic_wittClass_eq`, `WittGroup.induction_on`: the abelian Witt group and its quotient calculus.
- `wittClass_dyadicU`, `two_nsmul_wittClass_dyadicV`, `four_nsmul_wittClass_oddCyclic`, `eight_nsmul_wittClass_dyadicCyclic`, `eight_nsmul_eq_zero`, `eight_zsmul_eq_zero`, `four_nsmul_wittClass_eq_zero_of_odd`: exponent `8` of `WittGroup` and exponent `4` on odd-order modules.
- `gaussSignHom`, `gaussSignHom_def`, `gaussSignHom_wittClass`, `gaussSign_dyadicCyclic_one_one`, `gaussSignHom_surjective`, `addOrderOf_wittClass_dyadicCyclic_one_one`, `instNontrivialWittGroup`, `isNondegenerate_oddCyclic_five_two`, `isAnisotropic_oddCyclic_five_two`, `gaussSign_oddCyclic_five_two`, `oddCyclicFiveTwoNegIsometry`, `gaussSignHom_wittClass_oddCyclic_five_two`, `wittClass_oddCyclic_five_two_ne_zero`, `addOrderOf_wittClass_oddCyclic_five_two`, `ker_gaussSignHom_ne_bot`: surjective modulo-`8` Gauss-sign homomorphism and sharp order-`8` and order-`2` kernel witnesses.

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Wall 1963](https://doi.org/10.1016/0040-9383(63)90012-0), *Quadratic forms on finite groups, and related topics*; [Boylan 2014](https://doi.org/10.1007/978-3-319-12916-7), *Jacobi Forms, Finite Quadratic Modules and Weil Representations over Number Fields*; [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*


