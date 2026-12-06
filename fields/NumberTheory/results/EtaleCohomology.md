# Etale Cohomology

Area `PaperLib.NumberTheory.EtaleCohomology` of DeepMind's PaperLib: 16 modules, 794 public theorems, 210 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CochainExponentBd` | 62 | Bounded-Norm Integral Cochain Complexes and $\ell$-Adic Torsion Exponent Bounds |
| `IwasawaDescent/CoinvariantNormQuotient` | 83 | Twisted Augmentation Divisors, Norm Transitions, and Free-Module Coinvariant Ranks |
| `IwasawaDescent/CyclicHerbrandExactness` | 38 | Cyclic Inflation-Restriction, Herbrand Quotients, and Tame Descent |
| `IwasawaDescent/CyclicHochschildSerre` | 41 | Cyclic Tower Hochschild–Serre Filtration and Concrete Witnesses |
| `IwasawaDescent/CyclotomicTwistValuation` | 63 | Principal-Unit Twist Automorphisms, Cyclotomically Twisted Modules, and Valuation Laws |
| `IwasawaDescent/LimitKernelControl` | 44 | Projective-Limit Coinvariant Descent and Torsion Stabilization in Iwasawa Towers |
| `IwasawaDescent/TamePrimeOrder` | 52 | Tame Prime-to-$p$ Valuation Stability and Reynolds Averaging Foundations |
| `IwasawaDescent/TameTowerBound` | 37 | Noncentral Character Twists, Tower Coinvariant Bounds, and Concrete Witnesses |
| `IwasawaDescent/TateTwistAlgebra` | 35 | Weierstrass Twist Invariance and Twisted Cyclotomic Valuations |
| `IwasawaDescent/TwistCharacterAction` | 113 | Character-Twist Actions on Polynomials and Formal Power Series |
| `IwasawaDescent/TwistedCoinvariantQuotient` | 28 | Weierstrass Twisted Coinvariant Growth and Uniform Pseudo-Isomorphism Bounds |
| `IwasawaDescent/WildTwistGrowth` | 20 | Wild Cyclotomic Twist Avoidance and Asymptotic Growth of Torsion Iwasawa Modules |
| `NoncentralTwistBound` | 35 | Noncentral Tate-Twist Growth Dichotomy Along $\mathbb{Z}_p$-Towers |
| `SouleChernSurjectivity/HigherTwistFiniteness` | 70 | Higher Cyclotomic Tate Twists, Bockstein Dévissage, and Soulé's Finiteness Criterion |
| `TowerCoinvariantDescent` | 20 | Tate-Twist Coinvariant Descent and Valuation Bounds in $\mathbb{Z}_p$-Towers |
| `TowerNormDescent` | 53 | Galois $\mathbb{Z}_p$-Tower Filtrations and Character-Twist Module Transport |

### Bounded-Norm Integral Cochain Complexes and $\ell$-Adic Torsion Exponent Bounds

`PaperLib.NumberTheory.EtaleCohomology.CochainExponentBd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EtaleCohomology/CochainExponentBd.lean) · 62 public theorems · 36 definitions · 1,401 lines

This module formalizes Soulé's and Gabber's bounded-norm integral cochain torsion order and $\ell$-primary exponent bounds together with the universal-coefficient $\mathbb{Z}_\ell$-torsion identification over concrete free $\mathbb{Z}$-modules (`colSqNorm`, `colEuclidNorm`, `CochainComplexStep`, `SmithFactorization`, `torsionOrder`, `padicCohomologyTorsionEquivPrimary`, `pow_padicValNat_le_of_pos`, `padicValNat_torsionOrder_le_soule_log`, `padicValNat_torsionOrder_eq_zero_of_gt`), concrete ground realizations (`twoSixSmith`, `skewThreeSmith`), and sharpness theorems (`sharp_*`).

**Public declarations** (extracted from source; the module docstring lists none)

`colSqNorm`, `colSqNorm_zero`, `colSqNorm_nonneg`, `colSqNorm_eq_zero_iff`, `colSqNorm_diagonal`, `colSqNorm_one`, `vertBlock`, `colSqNorm_vertBlock`, `diagBlock`, `colSqNorm_diagBlock`, `colSqNorm_submatrix_le`, `euclidCol`, `colEuclidNorm`, `colEuclidNorm_nonneg`, `colEuclidNorm_sq`, `norm_euclidCol_le_of_colSqNorm_le`, `dotProduct_col_sq_le_mul_colSqNorm`, `det_sq_le_prod_sum_sq_real`, `det_sq_le_prod_colSqNorm`, `det_sq_le_prod_max_one_colSqNorm`, `abs_det_le_prod_colEuclidNorm`, `submatrix_det_sq_le_prod_max_one_colSqNorm`, `submatrix_natAbs_det_le_max_one_pow`, `CochainComplexStep`, `CochainComplexStep_ext`, `IsBoundedCochainStep`, `coboundaryLinMap`, `coboundaryLinMap_apply`, `comp_coboundaryLinMap_eq_zero_iff`, `coboundarySubmodule`, `cocycleSubmodule`, `coboundarySubmodule_le_cocycleSubmodule`, `cohomologyTorsion`, `cohomologyPrimaryTorsion`, `cokernelTorsion`, `cohomologyToCokernelMap`, `cohomologyToCokernelMap_injective`, `nonempty_cohomologyTorsionEquivCokernel`, `cohomologyTorsionEquivCokernel`, `bijective_cohomologyTorsionEquivCokernel` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Bounded-Norm Integral Cochain Complexes and $\ell$-Adic Torsion Exponent Bounds. (62 declarations; Soulé 1979; Nguyen-Quang-Do 1986)

**Sources**: [Jardine 1997](https://doi.org/10.1007/978-3-0348-0066-2), *Generalized Etale Cohomology Theories*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Soulé 1979](https://doi.org/10.1007/bf01406843), *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*; [Nguyen-Quang-Do 1986](https://doi.org/10.5802/aif.1045), *Sur la Z_p-torsion de certains modules galoisiens*


### Twisted Augmentation Divisors, Norm Transitions, and Free-Module Coinvariant Ranks

`PaperLib.NumberTheory.EtaleCohomology.IwasawaDescent.CoinvariantNormQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EtaleCohomology/IwasawaDescent/CoinvariantNormQuotient.lean) · 83 public theorems · 12 definitions · 1,120 lines

In cyclotomic Iwasawa descent for étale and Galois cohomology (following Soulé and Neukirch–Schmidt–Wingberg, Chapters V and XI), twisting a module $M$ over $\Lambda = \mathcal{O}\llbracket X \rrbracket$ by a continuous character sending the topological generator $1 + X$ of $\Gamma \cong \mathbb{Z}_p$ to $\alpha \in \mathcal{O}^\times$ replaces the level-$n$ augmentation divisor $\omega_{p, n}(X) = (1 + X)^{p^n} - 1$ by the twisted cyclotomic divisor $\theta_{p, n, c}(X) = c (1 + X)^{p^n} - 1$ with $c = \alpha^{p^n}$.

**Main declarations**

- `EtaleCohomology.TowerDescent.twistedOmegaPoly`, `EtaleCohomology.TowerDescent.twistedOmegaSeries`, `EtaleCohomology.TowerDescent.twistedNuPoly`, `EtaleCohomology.TowerDescent.twistedNuSeries`.
- `EtaleCohomology.TowerDescent.twistedNuPoly_mul_twistedOmegaPoly`, `EtaleCohomology.TowerDescent.twistedNuSeries_mul_twistedOmegaSeries`, `EtaleCohomology.TowerDescent.twistedCoinvariantTransition`, `EtaleCohomology.TowerDescent.ker_twistedCoinvariantTransition`.
- `EtaleCohomology.TowerDescent.twistedOmegaDistinguishedPoly`, `EtaleCohomology.TowerDescent.isWeierstrassFactorizationAt_twistedOmegaSeries`, `EtaleCohomology.TowerDescent.finrank_quotSMulTop_twistedOmegaSeries_powerSeries`, `EtaleCohomology.TowerDescent.finrank_quotSMulTop_twistedOmegaSeries_pi`, `EtaleCohomology.TowerDescent.infinite_quotSMulTop_twistedOmegaSeries_pi`.
- `EtaleCohomology.TowerDescent.augmentationQuotientEquiv`, `EtaleCohomology.TowerDescent.quotSMulTopTwistedOmegaAugmentationEquiv`, `EtaleCohomology.TowerDescent.torsionBy_twistedOmegaSeries_augmentation_eq_bot_iff`, `EtaleCohomology.TowerDescent.finite_quotSMulTop_sub_one_iff`, `EtaleCohomology.TowerDescent.exists_natCard_quotSMulTop_sub_one`.
- `EtaleCohomology.TowerDescent.padicInt_three_free_twisted_coinvariant_rank`, `EtaleCohomology.TowerDescent.padicInt_three_tate_line_dichotomy`.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Soulé 1999](https://doi.org/10.1515/crll.1999.095), *Perfect forms and the Vandiver conjecture*; [Jannsen 1988](https://doi.org/10.1007/bf01456052), *Continuous étale cohomology*


### Cyclic Inflation-Restriction, Herbrand Quotients, and Tame Descent

`PaperLib.NumberTheory.EtaleCohomology.IwasawaDescent.CyclicHerbrandExactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EtaleCohomology/IwasawaDescent/CyclicHerbrandExactness.lean) · 38 public theorems · 15 definitions · 1,010 lines

For a `k`-linear representation `A : Rep k G` and a normal subgroup `S : Subgroup G`, this module establishes low-degree Hochschild–Serre / inflation-restriction descent along finite cyclic quotients `G ⧸ S`, connects the restriction kernels in degrees `1` and `2` through the Herbrand quotient `TauCeti.TateCohomology.herbrandQuotient (A.quotientToInvariants S)`, and proves prime-to-order (`Invertible (Fintype.card (G ⧸ S) : k)`) tame cohomology vanishing and invariant descent `H¹(G, A) ≃ₗ[k] H¹(S, A)^{G ⧸ S}`.

**Main declarations**

- **Cyclic quotient periodic-resolution descent**: `invariantsQuotientToInvariantsEquiv`, `quotientNormSubmodule`, `quotientNormSubmodule_le_invariants`, `cyclicQuotientH1Equiv`, `cyclicQuotientKerResH1Equiv`, `cyclicQuotientH1FullEquiv`, `cyclicQuotientH2Equiv`, `mono_and_exact_HInfRes_two`, `cyclicQuotientKerResH2Equiv`, `cyclicQuotientH2FullEquiv`.
- **Herbrand quotient exactness and cardinality bounds**: `natCard_h1_quotient_eq_normKerQuot`, `natCard_h1_quotient_eq_ker_res_h1`, `natCard_ker_res_h1_dvd_h1`, `natCard_h1_dvd_ker_res_mul_res`, `natCard_h1_two_sided_bounds`, `natCard_h2_quotient_eq_normCoinvariants`, `natCard_normCoinvariants_dvd_h2`, `natCard_h2_dvd_normCoinvariants_mul_res`, `natCard_h2_two_sided_bounds`, `herbrandQuotient_quotientToInvariants_eq_div`, `herbrandQuotient_quotientToInvariants_eq_div_h1`, `herbrandQuotient_quotientToInvariants_eq_normCoinvariants_of_isZero_h1`, `natCard_h2_quotient_eq_h1_quotient_of_finite`, `natCard_normCoinvariants_eq_ker_res_h1_of_finite`, `natCard_h1_eq_normCoinvariants_of_finite`, `natCard_h1_dvd_h2_of_finite`, `natCard_h2_dvd_h1_mul_res_of_finite`, `natCard_h2_two_sided_bounds_of_finite_invariants`.
- **Conjugation action and prime-to-order tame descent**: `conjResHom`, `conjCohomologyRepresentation`, `conjCohomologyRepresentation_one_mem_eq_self`, `h1QuotientRep`, `range_restriction_h1_le_invariants`, `isZero_quotientToInvariants_succ`, `invertibleCardQuotientZModPrimePow`, `isZero_quotientToInvariants_succ_zmod_prime_pow`, `restriction_h1_injective_of_invertible`, `exists_restriction_h1_eq_of_mem_invariants`, `tameRestrictionH1Equiv`, `tameRestrictionH1EquivZModPrimePow`, `mono_restriction_succ_of_invertible`, `mono_restriction_two_of_invertible`, `mono_restriction_two_zmod_prime_pow`.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Soulé 1999](https://doi.org/10.1515/crll.1999.095), *Perfect forms and the Vandiver conjecture*


### Cyclic Tower Hochschild–Serre Filtration and Concrete Witnesses

`PaperLib.NumberTheory.EtaleCohomology.IwasawaDescent.CyclicHochschildSerre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EtaleCohomology/IwasawaDescent/CyclicHochschildSerre.lean) · 41 public theorems · 19 definitions · 1,095 lines

Building on `CyclicHerbrandExactness`, this module establishes multi-step Hochschild–Serre inflation functoriality, intermediate step exactness, tame intermediate step isomorphisms, and explicit degree-`2` cyclic `p`-power kernel filtration along normal subgroup chains `S : ℕ → Subgroup G` for genuine representations `A : Rep k G`. It then constructs explicit non-abelian dihedral (`DihedralGroup 3` over `ZMod 3` and `ZMod 2`) and unipotent `ZMod 9` witnesses together with an explicit sharpness counterexample showing that degree-`2` inflation can vanish on a nontrivial `H²(G ⧸ S, A^S)` when `H¹(S, A) ≠ 0`.

**Main declarations**

- **Normal and cyclic tower filtration control**: `quotientFactorHom`, `quotientFactorHom_surjective`, `ker_quotientFactorHom`, `towerInvariantsHom`, `towerInflation`, `towerInflation_refl`, `towerInflation_trans`, `towerInflation_comp_ambient`, `towerInflation_comp_HInfRes_f`, `subquotientEmbedHom`, `towerSubquotientCoeffHom`, `towerSubquotientRes`, `towerInflation_succ_injective_and_exact`, `towerInflation_one_injective_and_exact`, `towerInflation_two_injective_and_exact`, `isIso_towerInflation_succ_of_invertible`, `isIso_towerInflation_succ_zmod_prime_pow`, `chainInflation`, `chainInflation_refl`, `chainInflation_trans`, `chainInflation_comp_ambient`, `chainInflation_comp_HInfRes_f`, `chainInflation_one_injective_and_exact`, `chainInflation_two_injective_and_exact`, `isIso_chainInflation_succ_of_invertible`, `chainInflation_two_cyclicQuotientH2Equiv_mk`, `mem_ker_chainInflation_two_iff`, `mem_ker_chainInflation_two_prime_pow_iff`.
- **Non-abelian dihedral witnesses (tame & wild)**: `not_isMulCommutative_dihedralThree`, `dihedralThreeQuotientEquiv`, `dihedralSignUnitsHom`, `dihedralSignRep`, `isZero_dihedralSignRep_quotient_succ`, `natCard_h1_dihedralSignRep_eq_three`, `dihedralTrivialRepF2`, `isZero_res_dihedralTrivialRepF2_succ`, `natCard_h1_dihedralTrivialRepF2_eq_two`, `natCard_h2_dihedralTrivialRepF2_eq_two`, `natCard_h2_eq_h1_dihedralTrivialRepF2_quotient`.
- **Unipotent `ZMod 9` witness and degree-`2` inflation sharpness**: `zmodNineToThreeHom`, `zmodNineToThreeHom_surjective`, `zmodNineOrderThreeSubgroup`, `unipotentShearMat`, `unipotentShearZMod9Rep`, `unipotentShearZMod9Rep_nontrivial_invariants`, `natCard_h1_unipotentShearZMod9Rep_eq_three`, `natCard_h2_unipotentShearZMod9Rep_eq_three`, `natCard_h1_quotient_unipotentShearZMod9Rep_eq_three`, `natCard_h2_quotient_unipotentShearZMod9Rep_eq_three`, `HInfRes_two_f_eq_zero_unipotentShearZMod9Rep`, `not_mono_HInfRes_two_unipotentShearZMod9Rep`, `not_isZero_res_h1_unipotentShearZMod9Rep`.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Soulé 1999](https://doi.org/10.1515/crll.1999.095), *Perfect forms and the Vandiver conjecture*; [Jannsen 1988](https://doi.org/10.1007/bf01456052), *Continuous étale cohomology*


### Principal-Unit Twist Automorphisms, Cyclotomically Twisted Modules, and Valuation Laws

`PaperLib.NumberTheory.EtaleCohomology.IwasawaDescent.CyclotomicTwistValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EtaleCohomology/IwasawaDescent/CyclotomicTwistValuation.lean) · 63 public theorems · 27 definitions · 1,390 lines

Over a complete discrete valuation ring $(\mathcal{O}, \mathfrak{m})$ with uniformizer $\varpi$, every principal unit $v \in U^{(1)}(\mathcal{O}) = 1 + \mathfrak{m}$ determines an $\mathcal{O}$-algebra automorphism $\tau_v : \mathcal{O}\llbracket X \rrbracket \simeq_{\mathcal{O}} \mathcal{O}\llbracket X \rrbracket$ sending $X \mapsto v(1 + X) - 1$, and twisting scalar multiplication along $\tau_v$ defines the cyclotomic twist functor $M \mapsto M^{(v)}$ (with integer twists $M^{(u, i)} := M^{(u^i)}$). This module constructs $\tau_v$, $G^{[v]}$, and $M^{(v)}$, proves non-torsion injectivity and $p$-adic valuation laws for principal units in $\mathbb{Z}_p^\times$, establishes exact twist-invariance of $(\mu_{\mathcal{O}}(M), \lambda_{\mathcal{O}}(M))$ and of vertical torsion blocks $\mathcal{O}\llbracket X \rrbracket / (\varpi^m)$, and provides concrete ground producers and non-vacuity witnesses over $\mathbb{Z}_3\llbracket X \rrbracket$ and $\mathbb{Z}_2\llbracket X \rrbracket$.

**Main declarations**

- `EtaleCohomology.TowerDescent.principalUnits`, `EtaleCohomology.TowerDescent.padicPrincipalUnitOneAddPow`, `EtaleCohomology.TowerDescent.twistParam`, `EtaleCohomology.TowerDescent.adicEvalAlgHom`, `EtaleCohomology.TowerDescent.twistAlgEquiv`, `EtaleCohomology.TowerDescent.twistDistinguishedPoly`: principal units, canonical $p$-adic principal units $1 + p^k$, adic evaluation, wild twist $\mathcal{O}$-algebra equivalence, and normalized polynomial twist.
- `EtaleCohomology.TowerDescent.zpow_injective_of_mem_unitsPrincipal`, `EtaleCohomology.TowerDescent.zpow_injective_of_odd_mem_unitsPrincipal_one`, `EtaleCohomology.TowerDescent.zpow_injective_mem_unitsPrincipal_two`, `EtaleCohomology.TowerDescent.valuation_pow_prime_pow_sub_one_of_odd`: non-torsion injectivity and lifting-the-exponent $p$-adic valuation identities on principal units.
- `EtaleCohomology.TowerDescent.CyclotomicTwist`, `EtaleCohomology.TowerDescent.TateTwistModule`, `EtaleCohomology.TowerDescent.quotSMulTopCyclotomicTwistEquiv`, `EtaleCohomology.TowerDescent.cyclotomicTwistQuotientSpanEquiv`, `EtaleCohomology.TowerDescent.natCard_quotSMulTop_tateTwist_verticalBlock`: cyclotomically twisted module carrier, twisted coinvariant and cyclic-quotient equivalences, and vertical-block cardinality invariance.
- `EtaleCohomology.TowerDescent.padic3EisensteinTwistGen`, `EtaleCohomology.TowerDescent.padic2MixedTwistGen`, `EtaleCohomology.TowerDescent.padic3EisensteinTwistGen_ne_zero`, `EtaleCohomology.TowerDescent.padic2MixedTwistGen_ne_zero`: concrete ground producers and non-vacuity witnesses for `CyclotomicTwist`.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Washington 1982](https://doi.org/10.1007/978-1-4684-0133-2), *Introduction to Cyclotomic Fields*; [Soulé 1999](https://doi.org/10.1515/crll.1999.095), *Perfect forms and the Vandiver conjecture*; [Huber & Kings 2003](https://doi.org/10.1215/s0012-7094-03-11931-6), *Bloch-Kato conjecture and main conjecture of Iwasawa theory for Dirichlet characters*


### Projective-Limit Coinvariant Descent and Torsion Stabilization in Iwasawa Towers

`PaperLib.NumberTheory.EtaleCohomology.IwasawaDescent.LimitKernelControl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EtaleCohomology/IwasawaDescent/LimitKernelControl.lean) · 44 public theorems · 6 definitions · 1,273 lines

In Jannsen's continuous étale cohomology and Tate's Hochschild–Serre spectral sequence for a $\mathbb{Z}_p$-tower $K_\infty / K$ with Galois group $\Gamma \cong \mathbb{Z}_p$ and level-$n$ open subgroups $\Gamma_n = p^n \mathbb{Z}_p$, passing from an Iwasawa module $Y$ over $\Lambda = \mathcal{O}\llbracket X \rrbracket$ to the level-$n$ cohomology groups $H_n$ yields exact coinvariant–torsion sequences relating $Y / \omega_{p, n} Y$ and $H_n$ with the level-$n$ $\omega_{p, n}$-torsion $N[\omega_{p, n}]$ of the next-degree Iwasawa module $N$. When $Y$ sits in a short exact modification $0 \to E \to Y \to M \to 0$ (or $0 \to M \to Y \to E \to 0$) with finite (pseudo-null) defect $E$, the snake lemma produces four-term coinvariant descent sequences $K_n \to M / \omega_{p, n} M \to H_n \to N[\omega_{p, n}] \to 0$ with uniformly bounded kernels and cokernels across all levels $n \in \mathbb{N}$.

**Main declarations**

- `EtaleCohomology.TowerDescent.omegaTorsion`, `EtaleCohomology.TowerDescent.omegaTorsionSup`, `EtaleCohomology.TowerDescent.AvoidsCyclotomicSupport`: level-$n$ $\omega_{p, n}$-torsion, tower supremum, and non-cyclotomic height-one support predicate.
- `EtaleCohomology.TowerDescent.omegaTorsion_le_of_le`, `EtaleCohomology.TowerDescent.monotone_omegaTorsion`, `EtaleCohomology.TowerDescent.coe_omegaTorsionSup`, `EtaleCohomology.TowerDescent.exists_omegaTorsion_stabilizes`, `EtaleCohomology.TowerDescent.exists_omegaTorsion_eq_omegaTorsionSup`, `EtaleCohomology.TowerDescent.exists_natCard_omegaTorsion_stabilizes`, `EtaleCohomology.TowerDescent.isPseudoNull_omegaTorsion_of_avoidsCyclotomicSupport`, `EtaleCohomology.TowerDescent.finite_omegaTorsion_of_avoidsCyclotomicSupport`: monotonicity, Noetherian stabilization, uniform cardinality bounds, and cyclotomic support criteria.
- `EtaleCohomology.TowerDescent.snake_six_term_exact`, `EtaleCohomology.TowerDescent.omega_snake_six_term_exact`, `EtaleCohomology.TowerDescent.natCard_ker_quotSMulTop_map_right_le`, `EtaleCohomology.TowerDescent.natCard_ker_quotSMulTop_map_left_le`, `EtaleCohomology.TowerDescent.abs_padicValNat_quotSMulTop_sub_le_of_finite_left`: six-term snake exactness and finite-defect coinvariant bounds.
- `EtaleCohomology.TowerDescent.cokerEquivOfExact`, `EtaleCohomology.TowerDescent.natCard_mul_ker_eq_natCard_mul_coker_of_exact₄`, `EtaleCohomology.TowerDescent.abs_padicValNat_sub_le_of_exact₄`, `EtaleCohomology.TowerDescent.descentEquivOfSubsingleton`, `EtaleCohomology.TowerDescent.exists_uniform_ker_coker_bounds_of_descent`, `EtaleCohomology.TowerDescent.exists_uniform_padicValNat_bound_of_descent`, `EtaleCohomology.TowerDescent.exists_padicValNat_growth_of_shortExact_descent`, `EtaleCohomology.TowerDescent.descentEquivOfNoFiniteSubmodules`: four-term descent control, asymptotic valuation transfer, and exact isomorphism theorem.
- `EtaleCohomology.TowerDescent.eq_bot_of_finite_submodule_weierstrass_quotient`, `EtaleCohomology.TowerDescent.nonSplit_extension_constant_kernel_witness`, `EtaleCohomology.TowerDescent.eisenstein_degree_two_zero_torsion_witness`, `EtaleCohomology.TowerDescent.cyclotomic_quotient_infinite_omegaTorsion_counterexample`: concrete realizations and sharpness counterexample.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Jannsen 1988](https://doi.org/10.1007/bf01456052), *Continuous étale cohomology*; [Soulé 1999](https://doi.org/10.1515/crll.1999.095), *Perfect forms and the Vandiver conjecture*


### Tame Prime-to-$p$ Valuation Stability and Reynolds Averaging Foundations

`PaperLib.NumberTheory.EtaleCohomology.IwasawaDescent.TamePrimeOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EtaleCohomology/IwasawaDescent/TamePrimeOrder.lean) · 52 public theorems · 9 definitions · 1,042 lines

This module establishes the foundational $\ell \neq p$ tame prime-to-$p$ order, $\ell$-adic valuation stability, and Reynolds averaging exactness theorems along finite layers $G_n \cong \mathbb{Z} / p^n \mathbb{Z}$ of a $\mathbb{Z}_p$-tower, following C. Soulé (1999), *Perfect forms and the Vandiver conjecture*, J. Reine Angew. Math. **517**, 209–221 (§§1.1–1.2), J. Neukirch, A. Schmidt, and K. Wingberg (2008), *Cohomology of Number Fields*, 2nd ed., Springer, Ch. VIII (§8.3) and Ch. X (§10.3), and L. C. Washington (1997), *Introduction to Cyclotomic Fields*, 2nd ed., Springer, Ch. 16.

**Main declarations**

- `EtaleCohomology.TowerDescent.padicInt_isUnit_prime_pow`, `EtaleCohomology.TowerDescent.algebra_isUnit_prime_pow`, `EtaleCohomology.TowerDescent.zmod_isUnit_prime_pow`, `EtaleCohomology.TowerDescent.padicInt_valuation_pow_prime_pow_sub_one`, `EtaleCohomology.TowerDescent.padicInt_valuation_zpow_mul_prime_pow_sub_one`, `EtaleCohomology.TowerDescent.padicInt_wild_valuation_zpow_mul_prime_pow_sub_one`: coprime prime-power invertibility and tame valuation stability versus wild valuation growth.
- `EtaleCohomology.TowerDescent.reynoldsProj`, `EtaleCohomology.TowerDescent.isProj_reynoldsProj`, `EtaleCohomology.TowerDescent.ker_reynoldsProj`, `EtaleCohomology.TowerDescent.isCompl_invariants_coinvariantsKer`, `EtaleCohomology.TowerDescent.invariantsKerProdEquiv`, `EtaleCohomology.TowerDescent.invariantsEquivCoinvariants`: Reynolds projection, direct-sum splitting $M \simeq_R M^G \times I_G M$, and canonical isomorphism $M^G \simeq_R M_G$.
- `EtaleCohomology.TowerDescent.invariantsMap_surjective`, `EtaleCohomology.TowerDescent.coinvariantsMap_injective`, `EtaleCohomology.TowerDescent.natCard_invariants_eq_mul_of_exact`, `EtaleCohomology.TowerDescent.natCard_coinvariants_eq_mul_of_exact`: strict exactness and cardinality multiplicativity of tame invariants and coinvariants.
- `EtaleCohomology.TowerDescent.counterexample_three_not_isUnit`, `EtaleCohomology.TowerDescent.counterexample_three_unipotent_not_isCompl`, `EtaleCohomology.TowerDescent.counterexample_three_unipotent_exactness_failure`: sharpness counterexamples at $\ell = p = 3$.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Soulé 1999](https://doi.org/10.1515/crll.1999.095), *Perfect forms and the Vandiver conjecture*


### Noncentral Character Twists, Tower Coinvariant Bounds, and Concrete Witnesses

`PaperLib.NumberTheory.EtaleCohomology.IwasawaDescent.TameTowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EtaleCohomology/IwasawaDescent/TameTowerBound.lean) · 37 public theorems · 10 definitions · 1,133 lines

Building on `PaperLib.NumberTheory.EtaleCohomology.IwasawaDescent.TamePrimeOrder`, this module establishes exact finite cardinalities and $\ell$-adic valuation bounds for noncentral character twists along finite layers $G_n \cong \mathbb{Z} / p^n \mathbb{Z}$ of a $\mathbb{Z}_p$-tower when $\ell \neq p$, together with Shapiro descent on induced layers, transition coherence and $O(1)$ stabilization from any fixed level $n_0$, concrete tame witnesses, and wild $\ell = p = 3$ sharpness counterexamples, following C. Soulé (1999), *Perfect forms and the Vandiver conjecture*, J. Reine Angew. Math. **517**, 209–221 (§§1.1–1.2), J. Neukirch, A. Schmidt, and K. Wingberg (2008), *Cohomology of Number Fields*, 2nd ed., Springer, Ch. VIII (§8.3) and Ch. X (§10.3), and L. C. Washington (1997), *Introduction to Cyclotomic Fields*, 2nd ed., Springer, Ch. 16.

**Main declarations**

- `EtaleCohomology.TowerDescent.twistDiffScalar`, `EtaleCohomology.TowerDescent.twistDiffScalar_ne_zero`, `EtaleCohomology.TowerDescent.natCard_quotSMulTop_twistDiffScalar`, `EtaleCohomology.TowerDescent.padicValNat_natCard_quotSMulTop_twistDiffScalar_le`, `EtaleCohomology.TowerDescent.natCard_quotSMulTop_rootOfUnity_twist_eq_one`: exact cardinalities and bounds for character-twisted and root-of-unity free $\mathbb{Z}_\ell$-module quotients.
- `EtaleCohomology.TowerDescent.padicValNat_natCard_pi_twistDiffScalar_le_mul_pow`, `EtaleCohomology.TowerDescent.padicValNat_natCard_level_free_pow_twist_eq_mul_pow`, `EtaleCohomology.TowerDescent.inducedLevelCoinvariantsEquiv`, `EtaleCohomology.TowerDescent.reynoldsProj_comp_surjective`, `EtaleCohomology.TowerDescent.padicValNat_natCard_coinvariants_comp_towerCastHom_eq`: exponential-in-$p^n$ bounds, Shapiro descent, and $O(1)$ level-$n_0$ stabilization.
- `EtaleCohomology.TowerDescent.witness_five_three_valuation_eq_one`, `EtaleCohomology.TowerDescent.witness_five_three_rank_two_splitting`, `EtaleCohomology.TowerDescent.witness_three_two_swap_nontrivial_splitting`, `EtaleCohomology.TowerDescent.witness_two_three_dyadic_valuation_eq_two`, `EtaleCohomology.TowerDescent.counterexample_three_zmod_nine_not_isCompl`, `EtaleCohomology.TowerDescent.counterexample_three_wild_valuation_unbounded`: concrete tame witnesses and wild $\ell = p = 3$ sharpness counterexamples.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Soulé 1999](https://doi.org/10.1515/crll.1999.095), *Perfect forms and the Vandiver conjecture*


### Weierstrass Twist Invariance and Twisted Cyclotomic Valuations

`PaperLib.NumberTheory.EtaleCohomology.IwasawaDescent.TateTwistAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EtaleCohomology/IwasawaDescent/TateTwistAlgebra.lean) · 35 public theorems · 0 definitions · 784 lines

Building on the polynomial and formal power-series character-twist automorphisms constructed in `PaperLib.NumberTheory.EtaleCohomology.IwasawaDescent.TwistCharacterAction` (Soulé 1999, §1.2–1.3, Neukirch–Schmidt–Wingberg 2008, §5.3, §10.3, §11.1, Washington 1997, §7.1, §13.2), this module establishes the Weierstrass invariance and $p$-adic valuation laws governing Iwasawa descent under integer Tate twists:

1. **Modulo-`I` identity, distinguishedness, and Weierstrass invariance**: over any commutative ring `O` with `(u : O) - 1 ∈ I`, `twistPoly u i` and `monicTwistPoly u i` reduce modulo `I` to the identity on `(O ⧸ I)[X]`, preserving `Polynomial.IsDistinguishedAt I` on monic polynomials (including `Iwasawa.omegaPoly` and `Iwasawa.nuPoly`). When `O` is $I$-adically complete, `twistSeriesEquiv hu i` induces the identity on `(O ⧸ I)⟦X⟧`, transports formal Weierstrass factorizations (`isWeierstrassFactorizationAt_twistSeriesEquiv`), and preserves `PowerSeries.muInvariant` and `PowerSeries.lambdaInvariant` over complete discrete valuation rings.
2. **Exact $p$-adic Lifting-the-Exponent (LTE) valuations of twisted cyclotomic anchors**: for `u : ℤ_[p]ˣ` satisfying `(u : ℤ_[p]) - 1 = p ^ s * w` (`w : ℤ_[p]ˣ`) with `1 ≤ s` (`2 ≤ s` when `p = 2`), every nonzero twist `i : ℤ` and level `n : ℕ` satisfy `(u ^ (i * p ^ n) : ℤ_[p]) - 1 ≠ 0` with exact `PadicInt.valuation` and `multiplicity` equal to `s + padicValNat p i.natAbs + n` and quotient cardinality `p ^ (s + padicValNat p i.natAbs + n)`, while the twisted relative norm constant term `(twistPoly u i (nuPoly p ℤ_[p] m n)).eval 0` has exact valuation `n - m` for `m ≤ n`.
3. **Concrete $p$-adic witnesses and hypothesis sharpness**: explicit evaluations at `p = 3, u = 4` (`i = 2`, `i = -3`, and the degree-`2` Eisenstein polynomial `X ^ 2 + 3 * X + 3`), `p = 5, u = 6` (`i = 5`), and `p = 2, u = 5` (`s = 2, i = -6`), paired with sharpness counterexamples at `p = 2, u = -1` (`s = 1`, violating `2 ≤ s`) and `p = 3, u = -1` (`u - 1 ∉ (3)`, breaking distinguishedness).

**Main declarations**

- `EtaleCohomology.TowerDescent.map_quotient_twistPoly`, `EtaleCohomology.TowerDescent.map_quotient_monicTwistPoly`, `EtaleCohomology.TowerDescent.isDistinguishedAt_monicTwistPoly_iff`, `EtaleCohomology.TowerDescent.map_quotient_twistSeriesEquiv`, `EtaleCohomology.TowerDescent.isWeierstrassFactorizationAt_twistSeriesEquiv`, `EtaleCohomology.TowerDescent.muInvariant_twistSeriesEquiv`, `EtaleCohomology.TowerDescent.lambdaInvariant_twistSeriesEquiv`: modulo-`I` identity, distinguishedness, Weierstrass factorization transport, and $(\mu, \lambda)$-invariance.
- `EtaleCohomology.TowerDescent.valuation_zpow_mul_prime_pow_sub_one`, `EtaleCohomology.TowerDescent.valuation_zpow_mul_prime_pow_sub_one_odd`, `EtaleCohomology.TowerDescent.valuation_zpow_mul_two_pow_sub_one`, `EtaleCohomology.TowerDescent.multiplicity_zpow_mul_prime_pow_sub_one`, `EtaleCohomology.TowerDescent.valuation_eval_zero_twistPoly_omegaPoly`, `EtaleCohomology.TowerDescent.natCard_quotient_span_eval_zero_twistPoly_omegaPoly`, `EtaleCohomology.TowerDescent.valuation_eval_zero_twistPoly_nuPoly`: exact $p$-adic LTE valuation, multiplicity, and quotient-cardinality theorems for twisted cyclotomic and relative norm anchors.
- `EtaleCohomology.TowerDescent.witness_padicThree_four_twist_two`, `EtaleCohomology.TowerDescent.witness_padicThree_four_twist_neg_three`, `EtaleCohomology.TowerDescent.witness_padicThree_eisenstein_deg_two`, `EtaleCohomology.TowerDescent.witness_padicFive_six_twist_five`, `EtaleCohomology.TowerDescent.witness_padicTwo_five_twist_neg_six`, `EtaleCohomology.TowerDescent.counterexample_dyadic_neg_one_even_twist`, `EtaleCohomology.TowerDescent.counterexample_nonprincipal_not_distinguished`: concrete non-vacuity witnesses and sharpness counterexamples.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Soulé 1999](https://doi.org/10.1515/crll.1999.095), *Perfect forms and the Vandiver conjecture*; [Huber & Kings 2003](https://doi.org/10.1215/s0012-7094-03-11931-6), *Bloch-Kato conjecture and main conjecture of Iwasawa theory for Dirichlet characters*


### Character-Twist Actions on Polynomials and Formal Power Series

`PaperLib.NumberTheory.EtaleCohomology.IwasawaDescent.TwistCharacterAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EtaleCohomology/IwasawaDescent/TwistCharacterAction.lean) · 113 public theorems · 15 definitions · 1,173 lines

In the Iwasawa theory of $\mathbb{Z}_p$-extensions and étale cohomology over cyclotomic towers (Soulé 1999, §1.2–1.3, Neukirch–Schmidt–Wingberg 2008, §5.3, §10.3, Washington 1997, §7.1, §13.2), identifying the canonical topological generator $\gamma_0$ of $\Gamma \simeq \mathbb{Z}_p$ with the formal group-like element $1 + X$ translates the $i$-th character twist ($i \in \mathbb{Z}$) by a unit $u = \kappa(\gamma_0)$ into the coordinate substitution $1 + X \mapsto u^i (1 + X)$, or equivalently $X \mapsto u^i (1 + X) - 1$.

**Main declarations**

- `EtaleCohomology.TowerDescent.twistPolyParam`, `EtaleCohomology.TowerDescent.twistPoly`, `EtaleCohomology.TowerDescent.twistPolyAlgEquiv`, `EtaleCohomology.TowerDescent.twistPolyEquiv`, `EtaleCohomology.TowerDescent.monicTwistPoly`, `EtaleCohomology.TowerDescent.quotientSpanTwistPolyEquiv`: polynomial character-twist parameters, automorphisms, monic normalizations, and shifted quotient ring equivalences.
- `EtaleCohomology.TowerDescent.twistPoly_omegaPoly`, `EtaleCohomology.TowerDescent.eval_zero_twistPoly_omegaPoly`, `EtaleCohomology.TowerDescent.twistPoly_nuPoly_mul_twistPoly_omegaPoly`, `EtaleCohomology.TowerDescent.eval_zero_twistPoly_nuPoly_mul`: action on shifted cyclotomic and relative norm polynomials.
- `EtaleCohomology.TowerDescent.zpow_sub_one_mem_of_sub_one_mem`, `EtaleCohomology.TowerDescent.twistSeriesParam`, `EtaleCohomology.TowerDescent.twistSeriesAlgHom`, `EtaleCohomology.TowerDescent.twistSeriesAlgEquiv`, `EtaleCohomology.TowerDescent.twistSeriesEquiv`, `EtaleCohomology.TowerDescent.quotientSpanTwistSeriesEquiv`, `EtaleCohomology.TowerDescent.padicTwistSeriesAlgEquiv`, `EtaleCohomology.TowerDescent.padicTwistSeriesEquiv`: formal power-series character-twist automorphisms over $I$-adically complete rings and `ℤ_[p]`.
- `EtaleCohomology.TowerDescent.unitFourPadicThree`, `EtaleCohomology.TowerDescent.unitFivePadicTwo`, `EtaleCohomology.TowerDescent.witness_padicThree_quadratic_twist_action`, `EtaleCohomology.TowerDescent.witness_padicTwo_five_omegaPoly_twist`, `EtaleCohomology.TowerDescent.counterexample_central_twist_zero`, `EtaleCohomology.TowerDescent.counterexample_central_twist_zero_series`: concrete realizations and central-twist vanishing.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Salomaa & Soittola 1978](https://doi.org/10.1007/978-1-4612-6264-0), *Automata-Theoretic Aspects of Formal Power Series*; [Soulé 1999](https://doi.org/10.1515/crll.1999.095), *Perfect forms and the Vandiver conjecture*


### Weierstrass Twisted Coinvariant Growth and Uniform Pseudo-Isomorphism Bounds

`PaperLib.NumberTheory.EtaleCohomology.IwasawaDescent.TwistedCoinvariantQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EtaleCohomology/IwasawaDescent/TwistedCoinvariantQuotient.lean) · 28 public theorems · 0 definitions · 908 lines

Building on `EtaleCohomology.TowerDescent.CoinvariantNormQuotient`, this module analyzes twisted coinvariant quotients $M / \theta_{p, n, c} M$ across elementary vertical and horizontal Weierstrass blocks over $\Lambda = \mathcal{O}\llbracket X \rrbracket$, proves $\theta$-independent kernel-cokernel cardinality bounds across pseudo-isomorphisms, and constructs concrete realizations and cyclotomic sharpness counterexamples over $\mathbb{Z}_3\llbracket X \rrbracket$:

1. **Vertical Weierstrass blocks**: on $V_m = \mathcal{O}\llbracket X \rrbracket / (\varpi^m)$, multiplication by $\theta_{p, n, u}$ ($u \in \mathcal{O}^\times$, $u - 1 \in \mathfrak{m}$) has trivial kernel and finite cokernel of exact cardinality $q^{m p^n}$.
2. **Horizontal Weierstrass blocks and twisted asymptotic growth**: on $H = \mathcal{O}\llbracket X \rrbracket / (F)$ for distinguished $F \in \mathcal{O}[X]$ of degree $d$, finiteness of $H / \theta H$, injectivity $H[\theta] = 0$, and nonvanishing norm $N_{H/\mathcal{O}}(\overline{\theta}) \neq 0$ are equivalent. When $\alpha - 1 \in \mathfrak{m}$ and $n \ge n_0 > d e$, $\lvert H / \theta_{p, n, \alpha^{p^n}} H \rvert = \lvert H / \theta_{p, n_0, \alpha^{p^{n_0}}} H \rvert \cdot q^{e d (n - n_0)}$.
3. **Uniform kernel-cokernel and pseudo-isomorphism bounds**: for any $R$-linear map $f : M \to N$ with finite kernel and finite cokernel (including any pseudo-isomorphism of $\mathcal{O}\llbracket X \rrbracket$-modules), $\lvert N / \theta N \rvert \le \lvert \mathrm{coker}\, f \rvert \cdot \lvert M / \theta M \rvert$ and $\lvert M / \theta M \rvert \le \lvert \ker f \rvert \cdot \lvert \mathrm{coker}\, f \rvert \cdot \lvert N / \theta N \rvert$ uniformly in $\theta$, sharpening to $\lvert \ker f \rvert \cdot \lvert N / \theta N \rvert$ when $N[\theta]$ is finite.
4. **Explicit $\mathbb{Z}_3\llbracket X \rrbracket$ realizations and sharpness**: exact evaluations on the vertical block $\mathbb{Z}_3\llbracket X \rrbracket / (9)$, the linear horizontal block $\mathbb{Z}_3\llbracket X \rrbracket / (X - 3)$, and the degree-$2$ Eisenstein block $\mathbb{Z}_3\llbracket X \rrbracket / (X^2 + 3X + 3)$ at $\alpha = 4$, contrasted with untwisted cyclotomic failure at $c = 1$ on $\mathbb{Z}_3\llbracket X \rrbracket / (X^2 + 3X + 3)$ and $\mathbb{Z}_3\llbracket X \rrbracket / (X)$.

**Main declarations**

- `EtaleCohomology.TowerDescent.torsionBy_twistedOmegaSeries_quotient_span_C_pow_eq_bot`, `EtaleCohomology.TowerDescent.natCard_quotSMulTop_twistedOmegaSeries_quotient_span_C_pow`, `EtaleCohomology.TowerDescent.finite_quotSMulTop_twistedOmegaSeries_quotient_span_C_pow`.
- `EtaleCohomology.TowerDescent.finite_quotSMulTop_weierstrass_iff_torsionBy_eq_bot`, `EtaleCohomology.TowerDescent.finite_quotSMulTop_weierstrass_iff_norm_ne_zero`, `EtaleCohomology.TowerDescent.norm_mk_twistedOmegaSeries_eq_resultant`, `EtaleCohomology.TowerDescent.natCard_quotSMulTop_twistedNuSeries_quotient_span`, `EtaleCohomology.TowerDescent.natCard_quotSMulTop_twistedOmegaSeries_quotient_span`.
- `EtaleCohomology.TowerDescent.finite_quotSMulTop_iff_of_finite_ker_coker`, `EtaleCohomology.TowerDescent.natCard_quotSMulTop_target_le_of_finite_ker_coker`, `EtaleCohomology.TowerDescent.natCard_quotSMulTop_source_le_of_finite_ker_coker`, `EtaleCohomology.TowerDescent.natCard_quotSMulTop_source_le_of_finite_torsionBy`, `EtaleCohomology.TowerDescent.isPseudoIsomorphism_quotSMulTop_uniform_bounds`.
- `EtaleCohomology.TowerDescent.padicInt_three_vertical_twisted_coinvariant`, `EtaleCohomology.TowerDescent.padicInt_three_linear_twisted_coinvariant`, `EtaleCohomology.TowerDescent.padicInt_three_eisenstein_quadratic_twisted_coinvariant`, `EtaleCohomology.TowerDescent.padicInt_three_augmentation_untwisted_vs_twisted`.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Soulé 1999](https://doi.org/10.1515/crll.1999.095), *Perfect forms and the Vandiver conjecture*; [Jannsen 1988](https://doi.org/10.1007/bf01456052), *Continuous étale cohomology*


### Wild Cyclotomic Twist Avoidance and Asymptotic Growth of Torsion Iwasawa Modules

`PaperLib.NumberTheory.EtaleCohomology.IwasawaDescent.WildTwistGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EtaleCohomology/IwasawaDescent/WildTwistGrowth.lean) · 20 public theorems · 1 definitions · 1,401 lines

Over a complete mixed-characteristic $(0, p)$ discrete valuation ring $(\mathcal{O}, \mathfrak{m})$ with finite residue field $k = \mathcal{O} / \mathfrak{m}$ ($q = p^f$) and absolute ramification index $e = v_{\mathcal{O}}(p)$, twisting an $\mathcal{O}\llbracket X \rrbracket$-module $M$ by powers of a non-torsion principal unit $u \in U^{(1)}(\mathcal{O})$ preserves all structural Iwasawa invariants while avoiding cyclotomic zeros of horizontal Weierstrass factors outside an explicit finite set of exceptional twists (Soulé 1999, §1.4 and §2.1–2.3, and Neukirch–Schmidt–Wingberg 2008, Ch. V §5.3 and Ch. XI Theorem 11.1.8 and Corollary 11.3.5).

**Public declarations** (extracted from source; the module docstring lists none)

`isPseudoNull_cyclotomicTwist_iff`, `isPseudoIsomorphism_cyclotomicTwist`, `muInvariant_cyclotomicTwist`, `charPoly_cyclotomicTwist`, `lambdaInvariant_cyclotomicTwist`, `muInvariant_tateTwistModule`, `lambdaInvariant_tateTwistModule`, `forall_finite_quotSMulTop_omegaSeries_iff_single_level`, `soule_twist_avoidance_distinguished_poly`, `soule_zero_avoidance_powerSeries`, `soule_twist_avoidance_torsion_module`, `soule_twist_avoidance_powerSeries_padicInt`, `exists_padicValNat_tateTwist_omegaSeries`, `exists_padicValNat_tateTwist_omegaSeries_padicInt`, `soule_generic_wild_growth_padicInt`, `linear_growth_tateTwist_of_moduleFinite`, `linear_growth_tateTwist_of_moduleFinite_padicInt`, `padicInt3_eisenstein_twist_linear_growth_witness`, `padicInt_mixed_vertical_horizontal_growth_witness`, `padicInt3_exceptional_twist_infinite_counterexample`

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Soulé 1999](https://doi.org/10.1515/crll.1999.095), *Perfect forms and the Vandiver conjecture*; [Jannsen 1988](https://doi.org/10.1007/bf01456052), *Continuous étale cohomology*


### Noncentral Tate-Twist Growth Dichotomy Along $\mathbb{Z}_p$-Towers

`PaperLib.NumberTheory.EtaleCohomology.NoncentralTwistBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EtaleCohomology/NoncentralTwistBound.lean) · 35 public theorems · 5 definitions · 1,408 lines

Along a $\mathbb{Z}_p$-tower $K_\infty / K$ with $\Gamma \cong \mathbb{Z}_p$ and finite layers $G_n \cong \mathbb{Z} / p^n \mathbb{Z}$, the $\ell$-adic cohomology of noncentral Tate twists $\mathbb{Z}_\ell(i)$ ($i \neq 0$) obeys a prime-to-$p$ vs. $p$-primary dichotomy, following C. Soulé (1999), *Perfect forms and the Vandiver conjecture*, J. Reine Angew. Math. **517**, 209–221, and J. Neukirch, A. Schmidt, and K. Wingberg (2008), *Cohomology of Number Fields*, 2nd ed., Springer, Ch. VIII–XI:

1. **Tame ($\ell \neq p$)**: invertibility of $p^n$ stabilizes Reynolds projectors and fixed-rank coinvariants at $O(1)$, makes positive-degree Hochschild–Serre chain inflations isomorphisms, and bounds level-$n$ Shapiro products by $(r \, v_\ell(u^i - 1)) p^n$.
2. **Wild ($\ell = p$)**: outside a finite set $E_{\mathrm{exc}} \subset \mathbb{Z}$ of size at most $\lambda_{\mathcal{O}}(M) \, p^{\lambda_{\mathcal{O}}(M) e + 1}$ (and for $\lvert i \rvert > B$), both $M^{(u, i)} / \omega_{p, n}$ and $M^{(u, i)}[\omega_{p, n}]$ are finite, every four-term descent tower $H_n(i)$ satisfies $\lvert v_p(\lvert H_n(i) \rvert) - \mathfrak{m}_{p, \mathcal{O}}(M, n) \rvert \le C_i$, and $\mu = 0$ gives linear $O(n)$ bounds.
3. **Multi-prime products and witnesses**: $v_q(\lvert A \rvert) = 0$ for $q \neq \ell$ isolates wild and tame factors, realized at $(\ell, p) = (5, 3)$ vs. $(3, 3)$, $p = 5$ with $(\mu, \lambda) = (1, 2)$, and $(\ell, p) = (2, 3)$, with $i = 0$ and $i = -1$ counterexamples.

**Main declarations**

- `tameTwistValuation`, `tameInducedCeiling`, `wildIwasawaMainTerm`, `padicWildMainTerm`.
- `galois_tateTwist_add_and_neg_cancel`, `galoisCyclicQuotientTameInvariantsEquivCoinvariants`, `galois_cyclicQuotient_tame_natCard_invariants`, `galois_tateTwist_prime_pow_quotient_natCard`, `tame_tower_reynolds_and_padicValNat_stabilize`, `tame_hochschildSerre_tower_stabilization`, `tame_fixed_vs_induced_noncentral_twist_bounds`.
- `finite_omegaTorsion_of_forall_finite_quotSMulTop`, `twisted_fourTerm_descent_iwasawa_growth`, `twisted_shortExact_descent_exact_growth`, `soule_wild_cohomological_descent`, `soule_wild_cohomological_descent_padicInt`, `soule_simultaneous_pair_twist_descent_padicInt`, `twisted_linear_descent_of_moduleFinite`, `soule_linear_wild_descent_of_moduleFinite_padicInt`, `soule_padicInt_avoidsTwistedSupport`.
- `padicValNat_natCard_eq_zero_of_ne_padicInt_module`, `noncentral_twist_anchor_prime_dichotomy`, `multiPrime_noncentral_twist_product_dichotomy`, `multiPrime_stabilized_and_induced_product_bounds`.
- `dualPrime_three_five_noncentral_twist_realization`, `mixed_padicFive_and_dyadic_noncentral_realization`, `central_twist_zero_infinite_counterexample`, `exceptional_noncentral_twist_infinite_counterexample`.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Soulé 1999](https://doi.org/10.1515/crll.1999.095), *Perfect forms and the Vandiver conjecture*; [Jannsen 1988](https://doi.org/10.1007/bf01456052), *Continuous étale cohomology*


### Higher Cyclotomic Tate Twists, Bockstein Dévissage, and Soulé's Finiteness Criterion

`PaperLib.NumberTheory.EtaleCohomology.SouleChernSurjectivity.HigherTwistFiniteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EtaleCohomology/SouleChernSurjectivity/HigherTwistFiniteness.lean) · 70 public theorems · 31 definitions · 1,427 lines

This module develops discrete cyclotomic Tate twists $\mu_m^{\otimes i}$, $\ell$-adic Tate twists $\mathbb{Z}_\ell(i)$, cohomological Bockstein dévissage from prime level $\ell$ to prime-power levels $\ell^n$, and Soulé's projective-limit and $\mathbb{Z}_\ell$-module finiteness criteria for $H^2(G, \mathbb{Z}_\ell(i))$ ($i \ge 2$), following C. Soulé, *Invent. Math.* **55** (1979), 251--295, §II.1--II.3 and Theorem 5.

**Main definitions and results**

- `cyclotomicCharMod`, `MuTwistPower`: continuous mod-$m$ cyclotomic character, choice-free discrete twists, tensor multiplicativity, and cohomology trivialization over $\ker(\chi_m)$.
- `natCard_le_mul_of_exact_addMonoidHom`, `finite_continuousCohomology_bocksteinTower`, `muTwistPowerBocksteinShortExact`: quantitative Bockstein cohomology dévissage from $\ell$ to $\ell^n$.
- `InverseLimitTower`, `soule_finite_padicModule_of_bockstein_exact`, `PadicTwistPower`: uniform-bound projective-limit finiteness, Soulé's Bockstein criterion, number-field invariant vanishing, concrete mod-$3$ witnesses, and the weight $i = 1$ infinite-tower counterexample.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Soulé 1979](https://zbmath.org/?q=an%3A0437.12008), *K-theorie des anneaux d'entiers de corps de nombres et cohomologie etale*; [Jannsen 1988](https://doi.org/10.1007/bf01456052), *Continuous étale cohomology*


### Tate-Twist Coinvariant Descent and Valuation Bounds in $\mathbb{Z}_p$-Towers

`PaperLib.NumberTheory.EtaleCohomology.TowerCoinvariantDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EtaleCohomology/TowerCoinvariantDescent.lean) · 20 public theorems · 1 definitions · 1,002 lines

Building on the Galois $\mathbb{Z}_p$-tower norm filtrations and $\Lambda$-algebra character-twist module bridges established in `PaperLib.NumberTheory.EtaleCohomology.TowerNormDescent`, this module proves the Soulé–Jannsen coinvariant descent theorems, prime-support finiteness criteria, uniform kernel/cokernel and $p$-adic valuation transfer bounds, Iwasawa $(\mu, \lambda, \nu)$ growth transfer, and cyclotomic $\mathbb{Z}_3$- and $\mathbb{Z}_5$-tower realizations with central cyclotomic sharpness counterexamples.

**Main declarations**

- `EtaleCohomology.CoinvariantDescent.exists_natCard_tateOmegaTorsion_stabilizes`, `EtaleCohomology.CoinvariantDescent.finite_tateOmegaTorsion_of_avoidsTwistedSupport`, `EtaleCohomology.CoinvariantDescent.finite_quotSMulTop_omegaSeries_iff_avoidsSupport`, `EtaleCohomology.CoinvariantDescent.finite_quotSMulTop_tateOmega_iff_avoidsTwistedSupport`.
- `EtaleCohomology.CoinvariantDescent.tateOmega_snake_six_term_exact`, `EtaleCohomology.CoinvariantDescent.natCard_ker_coker_tateOmega_shortExact_left`, `EtaleCohomology.CoinvariantDescent.abs_padicValNat_tateOmega_shortExact_right`, `EtaleCohomology.CoinvariantDescent.exists_uniform_ker_coker_of_twisted_descent`, `EtaleCohomology.CoinvariantDescent.finite_descent_iff_avoidsTwistedSupport`, `EtaleCohomology.CoinvariantDescent.exists_uniform_padicValNat_of_twisted_descent`, `EtaleCohomology.CoinvariantDescent.exists_padicValNat_growth_of_twisted_descent`, `EtaleCohomology.CoinvariantDescent.twistedDescentEquivOfNoFiniteSubmodules`, `EtaleCohomology.CoinvariantDescent.isPseudoIsomorphism_tateOmega_uniform_bounds`.
- `EtaleCohomology.CoinvariantDescent.ratCyclotomicThree_twisted_descent_witness`, `EtaleCohomology.CoinvariantDescent.ratCyclotomicFive_exact_descent_witness`, `EtaleCohomology.CoinvariantDescent.padicThree_linear_avoidsCyclotomicSupport_witness`, `EtaleCohomology.CoinvariantDescent.padicFive_eisenstein_avoidsCyclotomicSupport_witness`, `EtaleCohomology.CoinvariantDescent.central_cyclotomic_infinite_descent_counterexample`.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Jannsen 1988](https://doi.org/10.1007/bf01456052), *Continuous étale cohomology*; [Soulé 1999](https://doi.org/10.1515/crll.1999.095), *Perfect forms and the Vandiver conjecture*


### Galois $\mathbb{Z}_p$-Tower Filtrations and Character-Twist Module Transport

`PaperLib.NumberTheory.EtaleCohomology.TowerNormDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EtaleCohomology/TowerNormDescent.lean) · 53 public theorems · 23 definitions · 1,205 lines

Along a profinite $\mathbb{Z}_p$-extension $L / K$ with Galois group $\Gamma = \mathrm{Gal}(L / K) \cong \mathbb{Z}_p$ and canonical open normal subgroups $\Gamma_n$ of index $p^n$, Soulé's and Jannsen's Iwasawa descent bridges Galois-theoretic Hochschild–Serre norm coinvariants along finite cyclic quotients $\Gamma / \Gamma_n$ and $\Lambda$-algebraic character-twisted modules over $\Lambda = \mathcal{O}\llbracket X \rrbracket$.

**Main declarations**

- `EtaleCohomology.CoinvariantDescent.zpLevelSubgroup`, `EtaleCohomology.CoinvariantDescent.absZpLevelSubgroup`, `EtaleCohomology.CoinvariantDescent.tateTwistRep`, `EtaleCohomology.CoinvariantDescent.zpTowerChainInflation`, `EtaleCohomology.CoinvariantDescent.invariants_tateLine_rat_padicInt_eq_bot`, `EtaleCohomology.CoinvariantDescent.zpTowerKerResH2Equiv`, `EtaleCohomology.CoinvariantDescent.zpTower_res_h2_injective_iff_subsingleton_h1`, `EtaleCohomology.CoinvariantDescent.absZpTateTwistKerResH2Equiv`, `EtaleCohomology.CoinvariantDescent.zpTowerTameRestrictionH1Equiv`.
- `EtaleCohomology.CoinvariantDescent.tateOmegaSeries`, `EtaleCohomology.CoinvariantDescent.tateNuSeries`, `EtaleCohomology.CoinvariantDescent.tateOmegaTorsion`, `EtaleCohomology.CoinvariantDescent.AvoidsTwistedSupport`, `EtaleCohomology.CoinvariantDescent.TwistedIwasawaModule`, `EtaleCohomology.CoinvariantDescent.twistedCoinvariantLinearEquiv`, `EtaleCohomology.CoinvariantDescent.twistedTorsionLinearEquiv`, `EtaleCohomology.CoinvariantDescent.twistedQuotientSpanLinearEquiv`, `EtaleCohomology.CoinvariantDescent.avoidsCyclotomicSupport_twistedIwasawaModule_iff`.
- `EtaleCohomology.CoinvariantDescent.padicThreeTwistedLinearGenerator`, `EtaleCohomology.CoinvariantDescent.padicTwoTwistedEisensteinGenerator`, `EtaleCohomology.CoinvariantDescent.twistedIwasawaModule_ground_witnesses`, `EtaleCohomology.CoinvariantDescent.h2_restriction_inflation_noninjective_counterexample`.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Jannsen 1988](https://doi.org/10.1007/bf01456052), *Continuous étale cohomology*; [Soulé 1999](https://doi.org/10.1515/crll.1999.095), *Perfect forms and the Vandiver conjecture*


