# Etale Cohomology

Area `PaperLib.AlgebraicGeometry.EtaleCohomology` of DeepMind's PaperLib: 7 modules, 298 public theorems, 128 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArtinSchreierSequence/ExactSequence` | 24 | The Artin–Schreier Short Exact Sequence, Long Exact Cohomology Sequence, and Witnesses |
| `ArtinSchreierSequence/Kernel` | 13 | The Artin–Schreier Morphism and Kernel Exactness of `(ℤ/pℤ)_S` |
| `ArtinSchreierSequence/LocallyConstant` | 39 | Locally Constant Abelian Sheaves on Big fpqc and Small Étale / Nisnevich Sites |
| `FactorialDenominatorBound` | 92 | Factorial Denominator Control and Higher Étale Chern Character Comparison |
| `PoincareCupAlgebra` | 34 | Graded Koszul Cup-Product Algebras, Proper Projection Formulas, and Trace Forms |
| `TateTwistPairing` | 44 | Torsion Tate Twists, Cyclotomic Weight Characters, and Matlis–Pontryagin Duality |
| `TopologicalInvariance` | 52 | Cohomology Functoriality and Topological Invariance of Étale Cohomology |

### The Artin–Schreier Short Exact Sequence, Long Exact Cohomology Sequence, and Witnesses

`PaperLib.AlgebraicGeometry.EtaleCohomology.ArtinSchreierSequence.ExactSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/EtaleCohomology/ArtinSchreierSequence/ExactSequence.lean) · 24 public theorems · 5 definitions · 399 lines

This module proves local surjectivity of the Artin–Schreier endomorphism `℘_S : 𝔾_a ⟶ 𝔾_a` on the small étale site `S_ét` via `TauCeti.ArtinSchreierAlg`, establishes short exactness of `0 ⟶ (ℤ/pℤ)_{S_ét} ⟶ 𝔾_a ⟶ 𝔾_a ⟶ 0`, constructs the long exact cohomology sequence and connecting homomorphism `artinSchreierDelta : Γ(S, ⊤) →+ H^1(S_ét, (ℤ/pℤ)_{S_ét})` with its quotient isomorphism under `Subsingleton (S.smallEtaleGa.H 1)`, and provides nontriviality witnesses over `Spec(𝔽_p)` alongside vanishing and surjectivity over separably closed fields.

**Main declarations**

- `AlgebraicGeometry.Scheme.isLocallySurjective_smallEtaleArtinSchreierHom`, `AlgebraicGeometry.Scheme.epi_smallEtaleArtinSchreierHom`, `AlgebraicGeometry.Scheme.smallEtaleArtinSchreierShortComplex`, `AlgebraicGeometry.Scheme.shortExact_smallEtaleArtinSchreierShortComplex`
- `AlgebraicGeometry.Scheme.injective_H0_map_smallEtaleZModToGa`, `AlgebraicGeometry.Scheme.exact_H0_smallEtaleArtinSchreier`, `AlgebraicGeometry.Scheme.artinSchreierLongExactSequence`, `AlgebraicGeometry.Scheme.exact_artinSchreierLongExactSequence`, `AlgebraicGeometry.Scheme.artinSchreierGlobalEndo`, `AlgebraicGeometry.Scheme.artinSchreierDelta`, `AlgebraicGeometry.Scheme.artinSchreierDelta_eq_zero_iff`, `AlgebraicGeometry.Scheme.mem_ker_artinSchreierDelta_iff`, `AlgebraicGeometry.Scheme.ker_artinSchreierDelta_eq_range`, `AlgebraicGeometry.Scheme.surjective_artinSchreierDelta_of_subsingleton_H1_Ga`, `AlgebraicGeometry.Scheme.artinSchreierQuotientAddEquivH1`
- `AlgebraicGeometry.Scheme.natCast_p_spec_zmod_eq_zero`, `AlgebraicGeometry.Scheme.artinSchreierDelta_one_spec_zmod_ne_zero`, `AlgebraicGeometry.Scheme.nontrivial_H1_smallEtaleZMod_spec_zmod`, `AlgebraicGeometry.Scheme.subsingleton_H_succ_smallEtaleZMod_of_isSepClosed`, `AlgebraicGeometry.Scheme.surjective_artinSchreier_of_isSepClosed`

**Sources**: [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Tamme 1994](https://doi.org/10.1007/978-3-642-78421-7), *Introduction to Étale Cohomology*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0061319), *Theorie des Topos et Cohomologie Etale des Schemas (SGA 4), Tome 2*; [Witt 1937](https://doi.org/10.1515/crll.1937.176.126), *Zyklische Körper und Algebren der Charakteristik p vom Grad p^n*


### The Artin–Schreier Morphism and Kernel Exactness of `(ℤ/pℤ)_S`

`PaperLib.AlgebraicGeometry.EtaleCohomology.ArtinSchreierSequence.Kernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/EtaleCohomology/ArtinSchreierSequence/Kernel.lean) · 13 public theorems · 20 definitions · 654 lines

For a scheme `S` and a prime `p` with `(p : Γ(S, ⊤)) = 0` (with no `CharP` or `IsReduced` hypothesis), this module constructs the constant-subring gluing inclusion `ι_{S, p} : (ℤ/pℤ)_S ⟶ 𝔾_a` and the Artin–Schreier endomorphism `℘_S : 𝔾_a ⟶ 𝔾_a` (`x ↦ x ^ p - x`) on `(Over S, fpqcTopology.over S)`, `S_ét`, and `S_Nis`, and proves that `(ℤ/pℤ)_S` is the categorical kernel of `℘_S` on each site.

**Main declarations**

- `AlgebraicGeometry.Scheme.zmodToGa`, `AlgebraicGeometry.Scheme.smallEtaleZModToGa`, `AlgebraicGeometry.Scheme.smallEtaleZModToGa_app_res_fiber`, `AlgebraicGeometry.Scheme.smallEtaleZModToGa_app_const`, `AlgebraicGeometry.Scheme.smallNisnevichZModToGa`, `AlgebraicGeometry.Scheme.smallNisnevichZModToGa_app_const`
- `AlgebraicGeometry.Scheme.artinSchreierHom`, `AlgebraicGeometry.Scheme.smallEtaleArtinSchreierHom`, `AlgebraicGeometry.Scheme.smallNisnevichArtinSchreierHom`
- `AlgebraicGeometry.Scheme.zmodToGa_comp_artinSchreierHom`, `AlgebraicGeometry.Scheme.isLimitZModKernelFork`, `AlgebraicGeometry.Scheme.smallEtaleZModToGa_comp_artinSchreierHom`, `AlgebraicGeometry.Scheme.smallNisnevichZModToGa_comp_artinSchreierHom`, `AlgebraicGeometry.Scheme.isLimitSmallEtaleZModKernelFork`, `AlgebraicGeometry.Scheme.isLimitSmallNisnevichZModKernelFork`, `AlgebraicGeometry.Scheme.instMonoSmallEtaleZModToGa`, `AlgebraicGeometry.Scheme.instMonoSmallNisnevichZModToGa`

**Sources**: [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Tamme 1994](https://doi.org/10.1007/978-3-642-78421-7), *Introduction to Étale Cohomology*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0061319), *Theorie des Topos et Cohomologie Etale des Schemas (SGA 4), Tome 2*


### Locally Constant Abelian Sheaves on Big fpqc and Small Étale / Nisnevich Sites

`PaperLib.AlgebraicGeometry.EtaleCohomology.ArtinSchreierSequence.LocallyConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/EtaleCohomology/ArtinSchreierSequence/LocallyConstant.lean) · 39 public theorems · 16 definitions · 425 lines

This module constructs the big fpqc sheaf of locally constant abelian-group-valued functions on `Scheme.{u}`, restricts it to the small étale and small Nisnevich sites of a scheme `S`, specializes to the constant `ℤ/nℤ`-sheaves `(ℤ/nℤ)_{S_ét}` and `(ℤ/nℤ)_{S_Nis}`, and establishes the degree-`0` étale cohomology identifications for locally constant sheaves and `𝔾_a`.

**Main declarations**

- `AlgebraicGeometry.locallyConstantPresheafAb`, `AlgebraicGeometry.locallyConstantPresheafAbMap`, `AlgebraicGeometry.isSheaf_fpqcTopology_locallyConstantPresheafAb`, `AlgebraicGeometry.locallyConstantFpqcSheafAb`
- `AlgebraicGeometry.Scheme.instIsContinuousForgetCompOverForgetSmallEtaleFpqc`, `AlgebraicGeometry.Scheme.instIsContinuousForgetCompOverForgetSmallNisnevichFpqc`
- `AlgebraicGeometry.Scheme.smallEtaleLocallyConstantAb`, `AlgebraicGeometry.Scheme.smallEtaleLocallyConstantAbMap`, `AlgebraicGeometry.Scheme.smallNisnevichLocallyConstantAb`, `AlgebraicGeometry.Scheme.smallNisnevichLocallyConstantAbMap`, `AlgebraicGeometry.Scheme.zmodSheaf`, `AlgebraicGeometry.Scheme.smallEtaleZMod`, `AlgebraicGeometry.Scheme.smallNisnevichZMod`
- `AlgebraicGeometry.Scheme.smallEtaleLocallyConstantH0AddEquiv`, `AlgebraicGeometry.Scheme.smallEtaleLocallyConstantH0AddEquivOfConnected`, `AlgebraicGeometry.Scheme.smallEtaleZModH0AddEquiv`, `AlgebraicGeometry.Scheme.smallEtaleZModH0AddEquivOfConnected`, `AlgebraicGeometry.Scheme.smallEtaleGaH0AddEquiv`

**Sources**: [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0061319), *Theorie des Topos et Cohomologie Etale des Schemas (SGA 4), Tome 2*; [Tamme 1994](https://doi.org/10.1007/978-3-642-78421-7), *Introduction to Étale Cohomology*


### Factorial Denominator Control and Higher Étale Chern Character Comparison

`PaperLib.AlgebraicGeometry.EtaleCohomology.FactorialDenominatorBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/EtaleCohomology/FactorialDenominatorBound.lean) · 92 public theorems · 27 definitions · 1,430 lines

Flags: 1 formalization caveat

This module develops the $\ell$-adic factorial valuation bounds and module-theoretic comparison between Soulé's higher étale Chern classes $c_{i,k}$ and higher étale Chern character components $\mathrm{ch}_{i,k}$ following C. Soulé (1979, *Invent. Math.* 55, Section II.1, pp. 263–267), Legendre's prime-power factorial valuation formula, and C. A. Weibel (2013, *The K-Book*, Chapter V Section 11 and Chapter VI Section 8).

**Main declarations**

- `not_dvd_fact_pred_of_le`, `padicValNat_fact_pred_zero`, `coprime_fact_pred_prime_pow`: prime non-divisibility, zero valuation, and prime-power coprimality of $(i - 1)!$ when $2 \le i \le \ell$.
- `isUnit_padicInt_fact_pred`, `isUnit_zmod_pow_fact_pred`, `padicIntFactorialUnit`, `zmodPowFactorialUnit`: $\mathbb{Z}_\ell$-unit and $(\mathbb{Z}/\ell^r\mathbb{Z})$-unit theorems and explicit unit constructors for $(i - 1)!$.
- `padicValNat_fact_eq_sum_Ico`, `mul_padicValNat_fact_add_digits`, `souleValBound`, `padicValNat_fact_pred_le_div`, `padicValNat_fact_pred_le_half`, `mul_padicValNat_fact_eq_iff`: Legendre's finite sum, base-$\ell$ digit identity, Soulé's sharp denominator bound, and prime-power equality characterization.
- `factorialPrimeFreePart`, `isUnit_padicInt_primeFreePart`, `isUnit_zmod_pow_primeFreePart`: canonical unit-times-prime-power factorization $(i - 1)! = u_{\ell,i} \cdot \ell^{v_\ell((i - 1)!)}$.
- `ChernPair`, `IsSoulePair`, `RationalizedChernPair`, `IsCompatibleRationalization`: linear-algebraic carriers and predicates for higher Chern maps and $\ell$-adic rationalizations.
- `ker_chMap_eq_ker_cMap_padicInt`, `range_chMap_eq_padicInt`, `padicIntCokernelEquiv`, `zmodPowCokernelEquiv`, `pow_padicVal_smul_mem_ker`, `pow_souleBound_smul_mem_ker`, `rationalCokernelEquiv`, `padicCokernelEquiv`: integral large-prime equivalences, small-prime bounded torsion control, and rational coincidence.
- `largePrimePairFiveThree`, `modPowPairFiveThree`, `smallPrimePairThreeFour`, `smallPrimePairThreeTen`, `torsionPairThreeFour`, `modThreeSharpPair`, `ratComparisonThreeFour`, `ratComparisonThreeTen`: concrete multi-component examples and sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Factorial Denominator Control and Higher Étale Chern Character Comparison. (92 declarations; Jannsen 1988; Soulé 1979)

**Sources**: [Jardine 1997](https://doi.org/10.1007/978-3-0348-0066-2), *Generalized Etale Cohomology Theories*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Jannsen 1988](https://doi.org/10.1007/bf01456052), *Continuous étale cohomology*; [Soulé 1979](https://doi.org/10.1007/bf01406843), *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*


### Graded Koszul Cup-Product Algebras, Proper Projection Formulas, and Trace Forms

`PaperLib.AlgebraicGeometry.EtaleCohomology.PoincareCupAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/EtaleCohomology/PoincareCupAlgebra.lean) · 34 public theorems · 24 definitions · 980 lines

On a separated finite-type scheme $X$ over a field, ordinary étale cohomology $H^\bullet(X, R)$ forms an associative, Koszul graded-commutative $R$-algebra under cup product, while compactly supported cohomology $H^\bullet_c(X, R)$ forms a graded bimodule covariant under proper morphisms and contravariant under étale morphisms (Deligne, SGA 4½, *Arcata*, §IV–V, and Milne, *Étale Cohomology*, Ch. V, §1 and Ch. VI, §11). This module develops:

1. **Koszul commutation signs (`koszulSign`) and complementary-degree parity**: proving symmetry, involutivity, additivity, even-degree triviality, odd skew-symmetry, and the complementary-degree law `koszulSign i j = (-1) ^ i` whenever `i + j = 2 * d`.
2. **Graded cup-product algebras, compactly supported modules, and trace forms (`GradedCupAlgebra`, `CompactCupModule`, `FundamentalTraceForm`)**: explicit degree-indexed cup pairings without dependent transport casts, iterated cup powers `GradedCupAlgebra.cupPow`, odd-degree 2-torsion skew-symmetry, tautological proper self-modules, and top-degree linear trace equivalences with canonical cotrace generators.
3. **Proper–étale projection formula and coprime-degree transfer splitting (`ProperEtaleHom`)**: identity and composition of proper–étale morphisms, the degree-`m` transfer identity `f_* (f^* y) = m • y`, and split injectivity of `f^*` whenever `m` is invertible in `R` (in particular over `ZMod (ℓ ^ n)` when `Nat.Coprime m ℓ`).
4. **Concrete ground models (`finiteEtaleCupAlgebra`, `projectiveCupAlgebra`)**: zero-dimensional rank-`m` finite étale algebras with diagonal pullback and summation pushforward, and the even-degree truncated polynomial algebra `R[h]/(h^{d+1})` of projective space `ℙ^d` in arbitrary dimension `d ≥ 0`.

**Main declarations**

- `AlgebraicGeometry.EtaleCohomology.koszulSign`, `AlgebraicGeometry.EtaleCohomology.koszulSign_symm`, `AlgebraicGeometry.EtaleCohomology.koszulSign_mul_self`, `AlgebraicGeometry.EtaleCohomology.koszulSign_even_left`, `AlgebraicGeometry.EtaleCohomology.koszulSign_even_right`, `AlgebraicGeometry.EtaleCohomology.koszulSign_one_one`, `AlgebraicGeometry.EtaleCohomology.koszulSign_eq_neg_one_pow_of_add_eq_two_mul`
- `AlgebraicGeometry.EtaleCohomology.GradedCupAlgebra`, `AlgebraicGeometry.EtaleCohomology.GradedCupAlgebra.cupPow`, `AlgebraicGeometry.EtaleCohomology.GradedCupAlgebra.two_smul_cup_self_of_odd`, `AlgebraicGeometry.EtaleCohomology.CompactCupModule`, `AlgebraicGeometry.EtaleCohomology.GradedCupAlgebra.toCompactCupModule`, `AlgebraicGeometry.EtaleCohomology.FundamentalTraceForm`
- `AlgebraicGeometry.EtaleCohomology.ProperEtaleHom`, `AlgebraicGeometry.EtaleCohomology.ProperEtaleHom.id`, `AlgebraicGeometry.EtaleCohomology.ProperEtaleHom.comp`, `AlgebraicGeometry.EtaleCohomology.ProperEtaleHom.pushforward_pullback_eq_degree_smul`, `AlgebraicGeometry.EtaleCohomology.ProperEtaleHom.injective_pullback_of_isUnit_degree`, `AlgebraicGeometry.EtaleCohomology.ProperEtaleHom.injective_pullback_zmod_pow_of_coprime`
- `AlgebraicGeometry.EtaleCohomology.FiniteEtaleCohomMod`, `AlgebraicGeometry.EtaleCohomology.finiteEtaleCupAlgebra`, `AlgebraicGeometry.EtaleCohomology.finiteEtaleCompactModule`, `AlgebraicGeometry.EtaleCohomology.pointTraceForm`, `AlgebraicGeometry.EtaleCohomology.finiteEtaleProperHom`, `AlgebraicGeometry.EtaleCohomology.ProjCohomMod`, `AlgebraicGeometry.EtaleCohomology.projectiveCupAlgebra`, `AlgebraicGeometry.EtaleCohomology.projectiveCompactModule`, `AlgebraicGeometry.EtaleCohomology.projectiveTraceForm`, `AlgebraicGeometry.EtaleCohomology.projectiveHyperplaneClass`, `AlgebraicGeometry.EtaleCohomology.projectiveHyperplaneClass_pow_ne_zero`, `AlgebraicGeometry.EtaleCohomology.projectiveLinePowerProperHom`

**Sources**: [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Freitag & Kiehl 1988](https://doi.org/10.1007/978-3-662-02541-3), *Etale Cohomology and the Weil Conjecture*; [Artin, Grothendieck & Verdier 1973](https://doi.org/10.1007/bfb0070714), *Theorie des Topos et Cohomologie Etale des Schemas (SGA 4), Tome 3*; [Deligne 1977](https://doi.org/10.1007/bfb0091516), *Cohomologie Étale (SGA 4½)*


### Torsion Tate Twists, Cyclotomic Weight Characters, and Matlis–Pontryagin Duality

`PaperLib.AlgebraicGeometry.EtaleCohomology.TateTwistPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/EtaleCohomology/TateTwistPairing.lean) · 44 public theorems · 18 definitions · 830 lines

In $\ell$-adic étale cohomology over a scheme $X$ on which $\ell$ is invertible (Deligne, SGA 4½, *Dualité*, §1, and Milne, *Étale Cohomology*, Ch. V, §1 and Ch. VI, §11), top-degree trace maps and Gysin pushforwards shift cohomological degrees by even integers while twisting Galois and Frobenius actions by integer tensor powers of $\mu_{\ell^n}$. Because $\Lambda_n = \mathbb{Z}/\ell^n\mathbb{Z}$ is a finite self-injective ring rather than a field for $n \ge 2$, Poincaré duality is formulated via Matlis–Pontryagin $\Lambda_n$-linear duality $M^\vee = \mathrm{Hom}_{\Lambda_n}(M, \Lambda_n)$. This module develops:

1. **Torsion Tate twist modules and cyclotomic actions (`TateTwistMod`, `CyclotomicAction`)**: rank-one $\mathbb{Z}/\ell^n\mathbb{Z}$-modules indexed by Tate weights $r \in \mathbb{Z}$, canonical basis generators `tateTwistGen`, weight-zero trivialization `tateTwistZeroEquiv`, and linear Galois/Frobenius representations acting via integer powers $\chi(g)^r \in (\mathbb{Z}/\ell^n\mathbb{Z})^\times$.
2. **Tensor additivity, dual twist inversion, equivariance, and adic reduction**: the bilinear twist pairing `tateTwistCup`, the tensor-product isomorphism `tateTwistTensorEquiv : Λ_n(r) ⊗ Λ_n(s) ≃ₗ[Λ_n] Λ_n(r + s)`, dual twist inversion `tateTwistDualEquiv : Dual Λ_n (Λ_n(r)) ≃ₗ[Λ_n] Λ_n(-r)`, cyclotomic equivariance of both operations, and surjective projective-limit transitions `tateTwistReduce` for $m \le n$.
3. **Matlis–Pontryagin reflexivity and perfect bilinear pairings (`IsMatlisReflexive`)**: closure of Matlis reflexivity under `ZMod N`, `TateTwistMod`, finite products, and finite indexed families, together with the fundamental upgrade theorem proving that any two-sided nondegenerate `ZMod N`-bilinear pairing between finite Matlis-reflexive modules enforces equal cardinalities and upgrades both left and right adjoint transposes to `LinearEquiv`s.

**Main declarations**

- `AlgebraicGeometry.EtaleCohomology.TateTwistMod`, `AlgebraicGeometry.EtaleCohomology.tateTwistGen`, `AlgebraicGeometry.EtaleCohomology.tateTwistCoordEquiv`, `AlgebraicGeometry.EtaleCohomology.tateTwistZeroEquiv`
- `AlgebraicGeometry.EtaleCohomology.CyclotomicAction`, `AlgebraicGeometry.EtaleCohomology.CyclotomicAction.act`, `AlgebraicGeometry.EtaleCohomology.trivialCyclotomicAction`, `AlgebraicGeometry.EtaleCohomology.unitGroupCyclotomicAction`
- `AlgebraicGeometry.EtaleCohomology.tateTwistCup`, `AlgebraicGeometry.EtaleCohomology.tateTwistTensorEquiv`, `AlgebraicGeometry.EtaleCohomology.tateTwistDualEquiv`, `AlgebraicGeometry.EtaleCohomology.CyclotomicAction.act_tateTwistCup`, `AlgebraicGeometry.EtaleCohomology.CyclotomicAction.tateTwistDual_equivariant`, `AlgebraicGeometry.EtaleCohomology.tateTwistReduce`, `AlgebraicGeometry.EtaleCohomology.surjective_tateTwistReduce`, `AlgebraicGeometry.EtaleCohomology.tateTwistReduce_comp`
- `AlgebraicGeometry.EtaleCohomology.IsMatlisReflexive`, `AlgebraicGeometry.EtaleCohomology.instIsMatlisReflexivePUnit`, `AlgebraicGeometry.EtaleCohomology.instIsMatlisReflexiveZMod`, `AlgebraicGeometry.EtaleCohomology.instIsMatlisReflexiveTateTwistMod`, `AlgebraicGeometry.EtaleCohomology.instIsMatlisReflexiveProd`, `AlgebraicGeometry.EtaleCohomology.instIsMatlisReflexivePi`, `AlgebraicGeometry.EtaleCohomology.isMatlisReflexive_of_linearEquiv`, `AlgebraicGeometry.EtaleCohomology.card_eq_of_nondegenerate_pairing`, `AlgebraicGeometry.EtaleCohomology.bijective_left_of_nondegenerate_pairing`, `AlgebraicGeometry.EtaleCohomology.bijective_right_of_nondegenerate_pairing`, `AlgebraicGeometry.EtaleCohomology.perfectLeftEquivOfNondegenerate`, `AlgebraicGeometry.EtaleCohomology.perfectRightEquivOfNondegenerate`, `AlgebraicGeometry.EtaleCohomology.bijective_eval_zmod`, `AlgebraicGeometry.EtaleCohomology.bijective_eval_tateTwistMod`
- `AlgebraicGeometry.EtaleCohomology.nontrivial_tateTwistMod_witness`, `AlgebraicGeometry.EtaleCohomology.nontrivial_cyclotomicAction_zmod4_witness`

**Sources**: [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Freitag & Kiehl 1988](https://doi.org/10.1007/978-3-662-02541-3), *Etale Cohomology and the Weil Conjecture*; [Deligne 1977](https://doi.org/10.1007/bfb0091516), *Cohomologie Étale (SGA 4½)*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*


### Cohomology Functoriality and Topological Invariance of Étale Cohomology

`PaperLib.AlgebraicGeometry.EtaleCohomology.TopologicalInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/EtaleCohomology/TopologicalInvariance.lean) · 52 public theorems · 18 definitions · 1,061 lines

Every scheme morphism $f : X \to Y$ induces the continuous, finite-limit-preserving base-change functor $f^{-1}_{\text{ét}} : Y_{\text{ét}} \to X_{\text{ét}}$ and exact inverse-image functor $f^*_{\text{ét}} : \mathbf{Sh}(Y_{\text{ét}}, \mathbf{Ab}) \to \mathbf{Sh}(X_{\text{ét}}, \mathbf{Ab})$ left adjoint to $f_{*,\text{ét}}$. This module packages contravariant pullback and covariant Leray edge maps on étale cohomology and proves Grothendieck's topological invariance theorem across arbitrary thickenings of schemes:

1. **Pullback and Leray edge maps**: `Hom.smallEtaleCohomologyPullback` and `Hom.smallEtaleLerayEdge`, with naturality, `ShortExact` preservation, `Sheaf.H.δ` compatibility, degree-`0` bijectivity, degree-`1` injectivity, Leray acyclicity, unit factorization, and agreement with `f.appTop` on $H^0(-, \mathbb{G}_a)$.
2. **Affine étale lifting and $1$-hypercover density**: affine étale schemes lift along surjective ring maps (`Scheme.exists_etale_Spec_lift_of_surjective`), surjective morphisms reflect étale covering sieves, and `i.smallEtaleBaseChange` is `1`-hypercover dense for thickenings $i$.
3. **Topological invariance and infinitesimal witness**: along any thickening $i$, `Hom.smallEtaleSheafEquiv` is an equivalence of étale topoi and `i.smallEtaleLerayEdge` and `i.smallEtaleCohomologyPullback` are bijective in all degrees, specializing to `X.nilradical.subschemeι` and `specRatToDualNumber : Spec ℚ ⟶ Spec (DualNumber ℚ)`.

**Main declarations**

- `Hom.instFinalSmallEtaleBaseChange`, `Hom.smallEtaleConstantSheafComparison`, `Hom.smallEtaleCohomologyPullback`, `Hom.smallEtaleLerayEdge`, `Hom.smallEtaleHigherDirectImage`
- `Hom.smallEtaleCohomologyPullback_naturality`, `Hom.shortExact_map_smallEtalePullback`, `Hom.smallEtaleCohomologyPullback_δ`, `Hom.smallEtaleLerayEdge_naturality`, `Hom.bijective_smallEtaleLerayEdge_zero`, `Hom.injective_smallEtaleLerayEdge_one`, `Hom.bijective_smallEtaleLerayEdge_of_isZero_higherDirectImage`, `Hom.smallEtaleLerayEdge_unit_apply`, `Hom.smallEtaleStructureSheafPushforwardHom`, `Hom.smallEtaleGaPushforwardHom`, `Hom.smallEtaleGaCohomologyMap`, `Hom.smallEtaleGaH0AddEquiv_smallEtaleGaCohomologyMap_zero`
- `Scheme.exists_etale_Spec_lift_of_surjective`, `Hom.exists_smallEtaleBaseChange_covering`, `Hom.functorPushforward_smallEtaleBaseChange_mem_iff`, `Hom.instIsCoverDenseSmallEtaleBaseChange`, `Hom.instIsDenseSubsiteSmallEtaleBaseChange`, `Hom.instIsOneHypercoverDenseSmallEtaleBaseChange`
- `Hom.instIsEquivalenceSmallEtalePushforward`, `Hom.smallEtaleSheafEquiv`, `Hom.instIsEquivalenceSmallEtalePullback`, `Hom.bijective_smallEtaleLerayEdge`, `Hom.smallEtaleLerayEdgeAddEquiv`, `Hom.bijective_smallEtaleCohomologyPullback`, `Hom.smallEtaleCohomologyPullbackAddEquiv`, `Scheme.nilradicalSmallEtaleSheafEquiv`, `Scheme.nilradicalSmallEtaleLerayEdgeAddEquiv`, `Scheme.nilradicalSmallEtaleCohomologyPullbackAddEquiv`, `Scheme.specToSpecDualNumber`, `Scheme.specRatToDualNumber`, `Scheme.not_isIso_specRatToDualNumber`, `Scheme.specDualNumberGaH0AddEquiv`, `Scheme.mem_ker_smallEtaleGaCohomologyMap_specToSpecDualNumber_iff`, `Scheme.mem_ker_smallEtaleGaCohomologyMap_specRatToDualNumber_iff`, `Scheme.exists_ne_zero_mem_ker_smallEtaleGaCohomologyMap_specRatToDualNumber`, `Scheme.bijective_smallEtaleCohomologyPullback_specRatToDualNumber`, `Scheme.bijective_smallEtaleLerayEdge_specRatToDualNumber`

**Sources**: [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0061319), *Theorie des Topos et Cohomologie Etale des Schemas (SGA 4), Tome 2*; [Tamme 1994](https://doi.org/10.1007/978-3-642-78421-7), *Introduction to Étale Cohomology*; [Fu 2015](https://doi.org/10.1142/9569), *Etale Cohomology Theory*


