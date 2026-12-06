# Norm

Area `PaperLib.RingTheory.Norm` of DeepMind's PaperLib: 5 modules, 230 public theorems, 33 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Charpoly` | 53 | Projective Characteristic Polynomials, Trace Expansions, Regular Elements, and Quotient Norms |
| `Fitting` | 29 | Fitting Ideal Norms, Projective Cokernel Multiplicativity, and Singular Orders |
| `PolynomialLaw` | 42 | Projective Determinant and Norm Polynomial Laws and Roby Algebras |
| `Projective` | 52 | Projective Algebra Norms: Units, Products, Stalk Ranks, Tower Transitivity, and Congruences |
| `WeilRestriction` | 54 | Affine Space, Closed Subscheme, and Principal Open Presentations of Weil Restrictions |

### Projective Characteristic Polynomials, Trace Expansions, Regular Elements, and Quotient Norms

`PaperLib.RingTheory.Norm.Charpoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Norm/Charpoly.lean) · 53 public theorems · 4 definitions · 886 lines

Reversed and constant-rank monic characteristic polynomials, first-order trace expansions, dual-number derivatives, Cayley–Hamilton divisibility, non-zero-divisor detection, and total quotient ring extensions for `LinearMap.projectiveDet` and `Algebra.projectiveNorm`.

**Main definitions**

- `PaperLib.Algebra.projectiveCharpolyRev`, `PaperLib.LinearMap.projectiveCharpoly`, `PaperLib.Algebra.projectiveCharpoly`: reversed and degree-`d` reflected projective characteristic polynomials for endomorphisms and finite projective algebras.
- `PaperLib.Algebra.projectiveFractionNorm`: canonical multiplicative extension of `Algebra.projectiveNorm` to total quotient rings.

**Main results**

- `PaperLib.LinearMap.eval_neg_projectiveCharpolyRev`, `PaperLib.LinearMap.exists_projectiveDet_one_sub_smul`, `PaperLib.LinearMap.exists_projectiveDet_one_add_smul`, `PaperLib.Algebra.projectiveCharpolyRev_eq_projectiveNorm`, `PaperLib.Algebra.eval_projectiveCharpolyRev`, `PaperLib.Algebra.eval_neg_projectiveCharpolyRev`, `PaperLib.Algebra.projectiveCharpolyRev_baseChange`, `PaperLib.Algebra.projectiveCharpolyRev_eq_of_algEquiv`, `PaperLib.Algebra.projectiveCharpolyRev_prod`, `PaperLib.Algebra.projectiveCharpolyRev_eq_reverse_charpoly`, `PaperLib.Algebra.coeff_projectiveCharpolyRev_one`, `PaperLib.Algebra.exists_projectiveNorm_one_sub_smul`, `PaperLib.Algebra.exists_projectiveNorm_one_add_smul`, `PaperLib.Algebra.projectiveNorm_one_add_inr_tmul`: line evaluations, base change, isomorphism invariance, products, first-order trace expansions, and dual-number derivatives.
- `PaperLib.Module.rankAtStalk_baseChange_eq`, `PaperLib.LinearMap.projectiveCharpoly_finrank_eq_charpoly`, `PaperLib.LinearMap.projectiveCharpoly_eq_charpoly`, `PaperLib.LinearMap.projectiveCharpoly_eq_projectiveDet`, `PaperLib.LinearMap.monic_projectiveCharpoly`, `PaperLib.LinearMap.natDegree_projectiveCharpoly`, `PaperLib.LinearMap.coeff_projectiveCharpolyRev_of_rankAtStalk_eq`, `PaperLib.LinearMap.coeff_projectiveCharpoly_zero`, `PaperLib.LinearMap.coeff_projectiveCharpoly_sub_one`, `PaperLib.LinearMap.aeval_self_projectiveCharpoly`, `PaperLib.Algebra.projectiveCharpoly_baseChange`, `PaperLib.Algebra.projectiveCharpoly_eq_projectiveNorm`, `PaperLib.Algebra.monic_projectiveCharpoly`, `PaperLib.Algebra.natDegree_projectiveCharpoly`, `PaperLib.Algebra.coeff_projectiveCharpoly_zero`, `PaperLib.Algebra.coeff_projectiveCharpoly_sub_one`, `PaperLib.Algebra.aeval_self_projectiveCharpoly`: monic constant-rank characteristic polynomials and Cayley–Hamilton identities.
- `PaperLib.Algebra.isLeftRegular_iff_projectiveNorm_mem_nonZeroDivisors`, `PaperLib.Algebra.dvd_algebraMap_projectiveNorm`, `PaperLib.Algebra.projectiveNorm_mem_nonZeroDivisors_iff`: unconditional Cayley–Hamilton divisibility and regular-element detection.
- `PaperLib.Algebra.projectiveFractionNorm_algebraMap`, `PaperLib.Algebra.projectiveFractionNorm_mk'`, `PaperLib.Algebra.projectiveFractionNorm_mul_projectiveNorm_denominator`, `PaperLib.Algebra.projectiveFractionNorm_unique`, `PaperLib.Algebra.projectiveFractionNorm_eq_fractionNorm`, `PaperLib.Algebra.projectiveFractionNorm_zero`, `PaperLib.Algebra.projectiveFractionNorm_naturality`, `PaperLib.Algebra.projectiveFractionNorm_trans`, `PaperLib.Algebra.projectiveNorm_intProd_regular_and_zeroDivisor`: total quotient ring norm calculus and concrete non-domain witness over `ℤ × ℤ`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Fitting Ideal Norms, Projective Cokernel Multiplicativity, and Singular Orders

`PaperLib.RingTheory.Norm.Fitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Norm/Fitting.lean) · 29 public theorems · 1 definitions · 875 lines

This module connects projective endomorphism determinants (`LinearMap.projectiveDet`) and projective algebra norms (`Algebra.projectiveNorm`) to zeroth Fitting ideals (`TauCeti.fittingIdeal · · 0`) over arbitrary commutative rings, develops the Dedekind-free Fitting ideal norm `PaperLib.Ideal.fittingNorm`, proves its calculus and agreement with the classical Dedekind relative ideal norm `Ideal.relNorm`, and exhibits its failure of multiplicativity on non-principal ideals of singular quadratic orders:

1. **Projective endomorphism cokernels and exact extensions**: For a finitely generated projective $R$-module $P$ and $\varphi \in \mathrm{End}_R(P)$, any surjection $\pi : P \twoheadrightarrow M''$ with $\ker(\pi) = \mathrm{im}(\varphi)$ presents a finitely generated $R$-module with $\mathrm{Fitt}_0(M'') = (\det^{\mathrm{proj}}_{P/R}(\varphi))$ (`PaperLib.LinearMap.fittingIdeal_zero_eq_span_projectiveDet_of_ker_eq_range`, `PaperLib.LinearMap.fittingIdeal_coker_zero_eq_span_projectiveDet`). Along any short exact sequence $0 \to M' \to M \to M'' \to 0$ with $M'$ finite over $R$ and $M''$ presented as such a projective cokernel, $M$ is automatically finite over $R$ and $\mathrm{Fitt}_0(M) = \mathrm{Fitt}_0(M') \cdot (\det^{\mathrm{proj}}_{P/R}(\varphi)) = \mathrm{Fitt}_0(M') \cdot \mathrm{Fitt}_0(M'')$ (`PaperLib.Norm.exists_finite_fittingIdeal_zero_eq_mul_of_exact`, `PaperLib.Norm.fittingIdeal_zero_eq_mul_span_projectiveDet_of_exact`, `PaperLib.Norm.fittingIdeal_zero_eq_mul_of_exact_of_projective_ker_eq_range`).
2. **Fitting ideal norm and its calculus**: For a finite commutative $R$-algebra $S$ and $I \subseteq S$, `PaperLib.Ideal.fittingNorm R I` sets $\mathrm{N}^{\mathrm{Fitt}}_{S/R}(I) := \mathrm{Fitt}_0(S / I)$, satisfying self-evaluation (`PaperLib.Ideal.fittingNorm_self`), unit-ideal detection (`PaperLib.Ideal.fittingNorm_top`, `PaperLib.Ideal.fittingNorm_eq_top_iff`), monotonicity (`PaperLib.Ideal.fittingNorm_mono`), contraction containment (`PaperLib.Ideal.fittingNorm_le_comap`), comaximal multiplicativity (`PaperLib.Ideal.fittingNorm_mul_of_isCoprime`, `PaperLib.Ideal.fittingNorm_inf_of_isCoprime`), isomorphism invariance (`PaperLib.Ideal.fittingNorm_map_algEquiv`, `PaperLib.Ideal.fittingNorm_comap_algEquiv`), and base-change / pushout / localization naturality (`PaperLib.Ideal.fittingNorm_baseChange`, `PaperLib.Ideal.fittingNorm_isPushout`, `PaperLib.Ideal.fittingNorm_localization`). When $S$ is projective over $R$, principal ideals evaluate to $(\mathrm{Nm}_{S/R}(x))$ (`PaperLib.Ideal.fittingNorm_span_singleton`), vanishing at $\bot$ detects everywhere-positive stalk rank (`PaperLib.Ideal.fittingNorm_bot_eq_bot_iff`), and regular elements factor multiplicatively (`PaperLib.Ideal.fittingNorm_span_singleton_mul_eq_mul_span`, `PaperLib.Ideal.fittingNorm_span_singleton_mul`). When $R$ and $S$ are Dedekind domains with $S$ finite and torsion-free over $R$, `PaperLib.Ideal.fittingNorm_eq_relNorm` identifies `PaperLib.Ideal.fittingNorm R I` with `Ideal.relNorm R I`.
3. **Failure of multiplicativity on singular quadratic orders**: Over $S = \mathbb{Z}[X] / (X^2 + 3)$ and $\mathfrak{m} = (2, 1 + \omega)$, $\mathfrak{m}^2 = 2 \mathfrak{m}$ has Fitting norm $8\mathbb{Z}$ while $\mathrm{N}^{\mathrm{Fitt}}(\mathfrak{m})^2 = 4\mathbb{Z}$ (`PaperLib.Ideal.fittingNorm_adjoinRoot_X_sq_add_three_counterexample`, `PaperLib.Ideal.exists_fittingNorm_mul_ne_mul`).

**Main definitions**

- `PaperLib.Ideal.fittingNorm`: the Fitting ideal norm $\mathrm{N}^{\mathrm{Fitt}}_{S/R}(I) := \mathrm{Fitt}_0^R(S / I)$ of an ideal $I \subseteq S$ in a finite commutative $R$-algebra $S$.

**Main results**

- `PaperLib.LinearMap.fittingIdeal_zero_eq_span_projectiveDet_of_ker_eq_range`, `PaperLib.LinearMap.fittingIdeal_coker_zero_eq_span_projectiveDet`: zeroth Fitting ideals of cokernels of endomorphisms of finite projective modules.
- `PaperLib.Norm.exists_finite_fittingIdeal_zero_eq_mul_of_exact`, `PaperLib.Norm.fittingIdeal_zero_eq_mul_span_projectiveDet_of_exact`, `PaperLib.Norm.fittingIdeal_zero_eq_mul_of_exact_of_projective_ker_eq_range`: exact multiplicativity of $\mathrm{Fitt}_0$ against projective cokernels.
- `PaperLib.Ideal.fittingNorm_def`, `PaperLib.Ideal.fittingNorm_self`, `PaperLib.Ideal.fittingNorm_top`, `PaperLib.Ideal.fittingNorm_eq_top_iff`, `PaperLib.Ideal.fittingNorm_mono`, `PaperLib.Ideal.fittingNorm_le_comap`, `PaperLib.Ideal.fittingNorm_inf_of_isCoprime`, `PaperLib.Ideal.fittingNorm_mul_of_isCoprime`, `PaperLib.Ideal.fittingNorm_inf_of_sup_eq_top`, `PaperLib.Ideal.fittingNorm_mul_of_sup_eq_top`, `PaperLib.Ideal.fittingNorm_map_algEquiv`, `PaperLib.Ideal.fittingNorm_comap_algEquiv`, `PaperLib.Ideal.fittingNorm_baseChange`, `PaperLib.Ideal.fittingNorm_isPushout`, `PaperLib.Ideal.fittingNorm_localization`: general calculus and functoriality of `PaperLib.Ideal.fittingNorm`.
- `PaperLib.Ideal.fittingNorm_span_singleton`, `PaperLib.Ideal.fittingNorm_bot`, `PaperLib.Ideal.fittingNorm_bot_eq_bot_iff`, `PaperLib.Ideal.fittingNorm_span_singleton_mul_eq_mul_span`, `PaperLib.Ideal.fittingNorm_span_singleton_mul`, `PaperLib.Ideal.fittingNorm_mul_span_singleton`, `PaperLib.Ideal.fittingNorm_eq_relNorm`: projective principal evaluation, regular-element multiplicativity, and agreement with `Ideal.relNorm` on Dedekind domains.
- `PaperLib.Ideal.fittingNorm_adjoinRoot_X_sq_add_three_counterexample`, `PaperLib.Ideal.exists_fittingNorm_mul_ne_mul`: counterexample to multiplicativity on singular quadratic orders.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Projective Determinant and Norm Polynomial Laws and Roby Algebras

`PaperLib.RingTheory.Norm.PolynomialLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Norm/PolynomialLaw.lean) · 42 public theorems · 7 definitions · 864 lines

This file lifts `LinearMap.projectiveDet` and `Algebra.projectiveNorm` on finite projective modules and algebras over an arbitrary commutative ring `R` to multiplicative Roby polynomial laws, establishes invariance, binary product, base-change, and constant-rank homogeneity criteria, constructs the universal classifying `R`-algebra homomorphisms out of `DividedPowerAlgebra.RobyAlgebra`, and exhibits separation and noncommutative witnesses over `ℚ × ℚ` and `Matrix (Fin 2) (Fin 2) ℤ`.

**Main definitions**

- `PaperLib.LinearMap.projectiveDetPolynomialLaw`, `PaperLib.Algebra.projectiveNormPolynomialLaw`: projective determinant and algebra norm polynomial laws.
- `PaperLib.LinearMap.projectiveDetRobyAlgHom`, `PaperLib.LinearMap.detRobyAlgHom`, `PaperLib.Algebra.projectiveNormRobyAlgHom`, `PaperLib.Algebra.normRobyAlgHom`: classifying `R`-algebra homomorphisms out of `DividedPowerAlgebra.RobyAlgebra`.

**Main results**

- `PaperLib.LinearMap.ground_projectiveDetPolynomialLaw`, `PaperLib.LinearMap.isMultiplicative_projectiveDetPolynomialLaw`, `PaperLib.LinearMap.projectiveDetPolynomialLaw_eq_detPolynomialLaw`, `PaperLib.LinearMap.projectiveDetPolynomialLaw_comp_conj`, `PaperLib.LinearMap.isHomogeneousOfDegree_projectiveDetPolynomialLaw_iff`: ground map, multiplicativity, free comparison, conjugation invariance, and constant-rank homogeneity criterion for `PaperLib.LinearMap.projectiveDetPolynomialLaw`.
- `PaperLib.Algebra.ground_projectiveNormPolynomialLaw`, `PaperLib.Algebra.isMultiplicative_projectiveNormPolynomialLaw`, `PaperLib.Algebra.projectiveNormPolynomialLaw_eq_normPolynomialLaw`, `PaperLib.Algebra.projectiveNormPolynomialLaw_comp_algEquiv`, `PaperLib.Algebra.projectiveNormPolynomialLaw_prod`, `PaperLib.Algebra.rid_comp_baseChange_projectiveNormPolynomialLaw`, `PaperLib.Algebra.isHomogeneousOfDegree_projectiveNormPolynomialLaw_iff`: ground map, multiplicativity, free comparison, isomorphism invariance, binary products, base-change compatibility, and constant-rank homogeneity criterion for `PaperLib.Algebra.projectiveNormPolynomialLaw`.
- `PaperLib.LinearMap.toPolynomialLaw_comp_gamma_projectiveDetRobyAlgHom`, `PaperLib.LinearMap.eq_projectiveDetRobyAlgHom_of_comp_gamma`, `PaperLib.LinearMap.projectiveDetRobyAlgHom_eq_detRobyAlgHom`, `PaperLib.Algebra.toPolynomialLaw_comp_gamma_projectiveNormRobyAlgHom`, `PaperLib.Algebra.eq_projectiveNormRobyAlgHom_of_comp_gamma`, `PaperLib.Algebra.projectiveNormRobyAlgHom_eq_normRobyAlgHom`: universal recovery, uniqueness, and free comparisons for Roby homomorphisms.
- `PaperLib.Algebra.exists_nonHomogeneous_projectiveNormPolynomialLaw_rat_prod`, `PaperLib.Algebra.normRobyAlgHom_matrix_fin_two_int_ground_gamma`, `PaperLib.Algebra.projectiveNormRobyAlgHom_matrix_fin_two_int_ground_gamma`, `PaperLib.Algebra.rankAtStalk_matrix_fin_two_int`: non-homogeneous separation witness over `ℚ × ℚ` and noncommutative rank-`4` Roby norm witnesses over `ℤ`.

**Sources**: [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynomes et lois formelles en théorie des modules*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Katz & Mazur 1985](https://doi.org/10.1515/9781400881710), *Arithmetic moduli of elliptic curves*


### Projective Algebra Norms: Units, Products, Stalk Ranks, Tower Transitivity, and Congruences

`PaperLib.RingTheory.Norm.Projective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Norm/Projective.lean) · 52 public theorems · 4 definitions · 782 lines

For a commutative ring $R$ and an associative unital finite projective $R$-algebra $S$, `TauCeti.RingTheory.Norm.Projective` defines `Algebra.projectiveNorm R : S →* R` via Goldman's `LinearMap.projectiveDet`. Extending `TauCeti` and `PaperLib.LinearAlgebra.End.Projective`, this module establishes unit-group norms (`PaperLib.Algebra.projectiveNormUnits`), binary and finite indexed product decompositions (`PaperLib.Module.Projective.instPi`, `PaperLib.LinearMap.projectiveDet_piMap`, `PaperLib.Algebra.projectiveNorm_pi_apply`), stalkwise scalar power formulas and constant-rank scaling (`PaperLib.Algebra.algEquivOfRankAtStalkEqOne`), the clopen rank-zero idempotent characterization of $\mathrm{Nm}_{S/R}(0)$, unconditional tower transitivity along $R \to S \to M$ and $R \to S \to C$, ideal congruences and quotient reduction, and non-free separation on $K \times K \to K$.

**Main definitions**

- `PaperLib.Algebra.projectiveNormUnits`, `PaperLib.Algebra.algEquivOfRankAtStalkEqOne`.

**Main results**

- `PaperLib.Algebra.projectiveNorm_self`, `PaperLib.Algebra.projectiveNorm_prod_apply`, `PaperLib.Module.Projective.instPi`, `PaperLib.LinearMap.projectiveDet_piMap`, `PaperLib.LinearMap.projectiveDet_pi`, `PaperLib.Algebra.projectiveNorm_pi_apply`, `PaperLib.Algebra.projectiveNormUnits_pi_apply`, `PaperLib.Algebra.projectiveNormUnits_eq_normUnits`, `PaperLib.Algebra.projectiveNormUnits_eq_of_algEquiv`.
- `PaperLib.Algebra.algebraMap_projectiveNorm_algebraMap`, `PaperLib.Algebra.projectiveNorm_smul`, `PaperLib.Algebra.projectiveNorm_algebraMap_of_rankAtStalk_eq`, `PaperLib.Algebra.isIdempotentElem_projectiveNorm_zero`, `PaperLib.Algebra.projectiveNorm_zero_mem_iff_rankAtStalk_pos`, `PaperLib.Algebra.projectiveNorm_zero_eq_zero_iff`, `PaperLib.Algebra.projectiveNorm_zero_eq_one_iff`.
- `PaperLib.LinearMap.projectiveDet_restrictScalars_eq_projectiveNorm`, `PaperLib.LinearMap.projectiveDet_restrictScalars_of_tower`, `PaperLib.Algebra.projectiveNorm_projectiveNorm`, `PaperLib.Algebra.projectiveNorm_projectiveNorm_of_tower`, `PaperLib.Algebra.projectiveNormUnits_projectiveNormUnits`, `PaperLib.Algebra.projectiveNormUnits_projectiveNormUnits_of_tower`.
- `PaperLib.Algebra.projectiveNorm_sub_mem_of_sub_mem_smul_top`, `PaperLib.Algebra.projectiveNorm_sub_mem_of_sub_mem_map`, `PaperLib.Module.Finite.instQuotientIdealMap`, `PaperLib.Module.Projective.instQuotientIdealMap`, `PaperLib.Algebra.projectiveNorm_quotient_mk`, `PaperLib.Ideal.map_algebraMap_eq_top_iff_of_rankAtStalk_pos`.
- `PaperLib.Algebra.finite_of_algebraMap_eq_fst`, `PaperLib.Algebra.projective_of_algebraMap_eq_fst`, `PaperLib.Algebra.not_free_of_algebraMap_eq_fst`, `PaperLib.Algebra.projectiveNorm_of_algebraMap_eq_fst`, `PaperLib.Algebra.rankAtStalk_ker_fst_of_algebraMap_eq_fst`, `PaperLib.Algebra.rankAtStalk_ker_snd_of_algebraMap_eq_fst`, `PaperLib.Algebra.exists_nonfree_projectiveNorm_separation`.

**Literature-linked results**

- *theorem, exact match* — Binary and finite-product decompositions of `Algebra.projectiveNorm`, stalkwise scalar power laws, clopen rank-zero idempotent characterization of `Nm_{S/R}(0)`, unconditional tower transitivity `Nm_{S/R} ∘ Nm_{C/S} = Nm_{C/R}`, and quotient/ideal congruences. (52 declarations; Goldman 1961; Knus & Ojanguren 1974; Knus 1991; Bourbaki 1989)

**Sources**: [Knus & Ojanguren 1974](https://doi.org/10.1007/bfb0057799), *Théorie de la Descente et Algèbres d'Azumaya*; [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Goldman 1961](https://doi.org/10.1017/s002776300000221x), *Determinants in Projective Modules*


### Affine Space, Closed Subscheme, and Principal Open Presentations of Weil Restrictions

`PaperLib.RingTheory.Norm.WeilRestriction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Norm/WeilRestriction.lean) · 54 public theorems · 17 definitions · 1,037 lines

Let `A` be a commutative ring, `B` a finite projective `A`-algebra, and `C` a commutative `B`-algebra. Following Bosch--Lütkebohmert--Raynaud (*Néron Models*, §7.6), this module establishes presentations for the Weil restriction `WeilRestriction A B C` of polynomial algebras, quotient algebras (closed subschemes), and principal localizations (principal open subschemes), proved unconditionally under standard Lean axioms:

1. **Coordinate-Free Affine Line and Basis Polynomial Presentations**: `PaperLib.WeilRestriction.universalCoefficientLinearMap A B c` extracts universal coefficients linearly in the dual; `PaperLib.WeilRestriction.symmetricDualAlgEquiv A B` gives `WeilRestriction A B (Polynomial B) ≃ₐ[A] SymmetricAlgebra A (Module.Dual A B)`; and for a finite `A`-basis `b` of `B`, `PaperLib.WeilRestriction.polynomialAlgEquiv b` and `PaperLib.WeilRestriction.mvPolynomialAlgEquiv σ b` identify `WeilRestriction A B (Polynomial B) ≃ₐ[A] MvPolynomial ι A` and `WeilRestriction A B (MvPolynomial σ B) ≃ₐ[A] MvPolynomial (σ × ι) A`.
2. **Closed Subschemes and Quotient Kernels**: For `J : Ideal C`, `PaperLib.WeilRestriction.quotientIdeal A B J` satisfies `PaperLib.WeilRestriction.quotientIdeal_le_ker_iff`, reduces to spanning sets and coordinate systems (`quotientIdeal_span`, `quotientIdeal_span_of_coords`, `quotientIdeal_span_of_basis`), preserves finite generation (`quotientIdeal_fg`), equals `ker (map A B (Ideal.Quotient.mkₐ B J))` (`ker_map_quotientMk`), and induces `PaperLib.WeilRestriction.quotientAlgEquiv`.
3. **Principal Open Subschemes and Universal Projective Norm**: `PaperLib.WeilRestriction.universalNorm A B` applies `Algebra.projectiveNorm` to the commuted universal point without freeness on `B`, commutes with base change (`map_universalNorm`), detects units (`isUnit_map_universalNorm_iff`), and identifies `WeilRestriction A B C_f` with localization away from `universalNorm A B f` (`localizationAwayAlgEquiv`, `isLocalizationAway_universalNorm`).
4. **Nontriviality and Separation over `ℤ × ℤ`**: Over `B = ℤ × ℤ` and `C = Polynomial B`, `universalNorm` separates `1` from `Polynomial.X`, and `quotientIdeal` of `Ideal.span {Polynomial.X}` is neither `⊤` nor `⊥`.

**Main definitions**

- `PaperLib.WeilRestriction.universalCoefficientLinearMap`, `PaperLib.WeilRestriction.symmetricDualAlgEquiv`, `PaperLib.WeilRestriction.polynomialAlgEquiv`, `PaperLib.WeilRestriction.mvPolynomialAlgEquiv`: coordinate-free symmetric-algebra and basis polynomial presentations of Weil restrictions.
- `PaperLib.WeilRestriction.quotientIdeal`, `PaperLib.WeilRestriction.quotientAlgEquiv`: universal coefficient ideal and closed-subscheme quotient presentation.
- `PaperLib.WeilRestriction.universalNorm`, `PaperLib.WeilRestriction.universalNormMonoidHom`, `PaperLib.WeilRestriction.localizationAwayAlgEquiv`: universal projective norm and principal-open localization presentation.

**Main results**

- `PaperLib.WeilRestriction.symmetricDualAlgEquiv_universalCoefficient_X`, `PaperLib.WeilRestriction.homEquiv_comp_symmetricDualAlgEquiv_X`, `PaperLib.WeilRestriction.homEquiv_comp_symmetricDualAlgEquiv_X_of_coords`, `PaperLib.WeilRestriction.polynomialAlgEquiv_universalCoefficient_X_of_dual`, `PaperLib.WeilRestriction.homEquiv_comp_polynomialAlgEquiv_X`, `PaperLib.WeilRestriction.homEquiv_comp_mvPolynomialAlgEquiv_X`: generator and `T`-point characterizations of the symmetric-algebra and polynomial presentations.
- `PaperLib.WeilRestriction.quotientIdeal_span`, `PaperLib.WeilRestriction.quotientIdeal_span_of_coords`, `PaperLib.WeilRestriction.quotientIdeal_span_of_basis`, `PaperLib.WeilRestriction.quotientIdeal_fg`, `PaperLib.WeilRestriction.quotientIdeal_le_ker_iff`, `PaperLib.WeilRestriction.ker_map_quotientMk`, `PaperLib.WeilRestriction.quotientAlgEquiv_mk`, `PaperLib.WeilRestriction.quotientAlgEquiv_symm_universalCoefficient`: spanning-set and coordinate reductions, finite generation, kernel adjunction, and quotient exactness.
- `PaperLib.WeilRestriction.universalNorm_algebraMap`, `PaperLib.WeilRestriction.universalNorm_eq_norm`, `PaperLib.WeilRestriction.map_universalNorm`, `PaperLib.WeilRestriction.isUnit_map_universalNorm_iff`, `PaperLib.WeilRestriction.isUnit_universalNorm_iff`, `PaperLib.WeilRestriction.isUnit_map_universalNorm_of_isLocalizationAway`, `PaperLib.WeilRestriction.localizationAwayAlgEquiv_comp_map`, `PaperLib.WeilRestriction.isLocalizationAway_universalNorm`: base-change compatibility, free-basis agreement, unit detection, and principal-open localization isomorphism.

**Literature-linked results**

- *theorem, exact match* — Bosch–Lütkebohmert–Raynaud (§7.6) affine presentations `Res_{B/A}(B[X]) ≃_A Sym_A(B^∨)`, closed-subscheme compatibility `Res_{B/A}(C/J) ≃_A Res_{B/A}(C) / quotientIdeal(J)` preserving finite generation, and principal open localization `Res_{B/A}(C_f) ≃_A Res_{B/A}(C)_{Nm(f)}`. (54 declarations; Bosch, Lütkebohmert & Raynaud 1990; Grothendieck & Dieudonné 1971; Goldman 1961)

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Goldman 1961](https://doi.org/10.1017/s002776300000221x), *Determinants in Projective Modules*


