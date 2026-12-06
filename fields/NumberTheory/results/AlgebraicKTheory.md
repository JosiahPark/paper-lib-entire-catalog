# Algebraic K Theory

Area `PaperLib.NumberTheory.AlgebraicKTheory` of DeepMind's PaperLib: 18 modules, 1,260 public theorems, 713 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BocksteinModTower` | 74 | Universal-Coefficient Bockstein Towers and Pro-Zero Torsion Control |
| `CorestrictionNormTransfer` | 115 | Finite-Index Corestriction, Coset Transversals, and Galois Norm Transfer |
| `CyclotomicNormChain` | 75 | Multiplicative Norm-Compatible Chains and Circular Cyclotomic Units |
| `EtaleStickelbergerKill` | 44 | Iwasawa Tate-Twist Duality and Higher Stickelberger Annihilation of Étale Cohomology |
| `HurwitzBernoulliCongruence` | 32 | Partial Hurwitz Zeta Values, Raabe Distribution, and Coates–Sinnott $p$-adic Congruences |
| `KummerUnitClass` | 109 | Kummer Connecting Homomorphisms, $p$-Adic Unit Towers, and the Determinant Chern Class |
| `LodayTwistPairing` | 102 | Loday Twist Pairings, Frobenius Reciprocity, and Soulé's Cyclotomic Manufacture |
| `MatsumotoSteinbergSymbol` | 75 | Bimultiplicative Steinberg Symbols, Matsumoto Presentation, and Tame Residues |
| `ModPrimeTate` | 79 | Mod-$p^m$ Tate-Twisted Group Cohomology and Soulé's Regular-Twist Vanishing |
| `PadicLatticeRank` | 88 | Flat $p$-adic Base Change, Bounded-Exponent Cokernels, and Lattice Rank Matching |
| `ProjectiveTateLimit` | 58 | Projective $p$-Adic Tate Cohomology Limits and Continuous $1$-Cocycle Comparison |
| `SouleChernTower` | 71 | Higher Mod-$p^m$ Chern Towers, $p$-Adic Nakayama Lifting, and Factorial Normalization |
| `SubgroupRestrictionMap` | 94 | Subgroup Restriction, Galois Conjugation, and Prime-to-$p$ Cohomology Descent |
| `TateTwistRoots` | 58 | Modular Cyclotomic Twists, Root-of-Unity Untwisting, and Galois Invariants |
| `TorsionKernelControl` | 59 | Quillen--Borel Rank Matching and Torsion Control of Etale Chern Kernels |
| `TransferCupFormula` | 33 | Galois Descent, Shapiro Degree-Two Corestriction, and Cup-Product Projection Formulas |
| `TwistedHurwitzElement` | 42 | Higher-Weight Twisted Hurwitz–Stickelberger Group-Ring Elements and $L$-Values |
| `UnimodularPosetAcyclicity` | 52 | Unimodular Poset Acyclicity, Bass Stable Rank, and Stabilization Collapse |

### Universal-Coefficient Bockstein Towers and Pro-Zero Torsion Control

`PaperLib.NumberTheory.AlgebraicKTheory.BocksteinModTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicKTheory/BocksteinModTower.lean) · 74 public theorems · 41 definitions · 1,211 lines

For a number field $F$ with ring of integers $\mathcal{O}_F$, a rational prime $p$, and a degree $i \ge 2$, the universal-coefficient theorem for algebraic $K$-theory with $\mathbb{Z}/p^m\mathbb{Z}$ coefficients fits $K_{2i-1}(\mathcal{O}_F, \mathbb{Z}/p^m\mathbb{Z})$ into a Bockstein short exact sequence $$0 \longrightarrow K_{2i-1}(\mathcal{O}_F) / p^m \xrightarrow{\ \iota_m\ } K_{2i-1}(\mathcal{O}_F, \mathbb{Z}/p^m\mathbb{Z}) \xrightarrow{\ \beta_m\ } K_{2i-2}(\mathcal{O}_F)[p^m] \longrightarrow 0.$$ Passing to projective limits as $m \to \infty$ couples canonical quotient reduction $A / p^{m'} A \twoheadrightarrow A / p^m A$ on the left with multiplication by $p^{m' - m}$ on $p$-power torsion $B[p^{m'}] \to B[p^m]$ on the right. By Quillen's finite-generation theorem for $K_{2i-2}(\mathcal{O}_F)$, the abelian group $B$ is finitely generated over $\mathbb{Z}$, so its ascending $p$-primary torsion chain stabilizes at a uniform exponent $e_0$. Every $e_0$-step transition $B[p^{m + e_0}] \to B[p^m]$ then vanishes identically, making the torsion tower pro-zero with vanishing $\varprojlim$ and $\varprojlim^1$, while surjectivity makes the quotient tower Mittag-Leffler and turns $\varprojlim_m \iota_m$ into an isomorphism of abelian groups.

**Main declarations**

- `AlgebraicKTheory.bocksteinPPowSubmodule`, `AlgebraicKTheory.pPowQuotient`, `AlgebraicKTheory.pPowQuotientMk`, `AlgebraicKTheory.pPowQuotientReduce`, `AlgebraicKTheory.pPowQuotientTower`: mod-$p^m$ quotients, canonical reductions, and the Mittag-Leffler quotient tower (`AlgebraicKTheory.isMittagLeffler_pPowQuotientTower`).
- `AlgebraicKTheory.pPowTorsion`, `AlgebraicKTheory.pPowTorsionMul`, `AlgebraicKTheory.pPowTorsionTower`: $p^m$-torsion submodules and multiplication-by-$p$ towers.
- `AlgebraicKTheory.BocksteinExtension`, `AlgebraicKTheory.BocksteinTower`: level-$m$ Bockstein short exact sequences and inverse systems, with unconditional exactness on `lim` and `AlgebraicKTheory.BocksteinTower.middleLimOneLinearEquiv`.
- `AlgebraicKTheory.bockstein_exists_pPowTorsion_exponent_of_moduleFinite`, `AlgebraicKTheory.pPowTorsionMul_eq_zero_of_exponent`, `AlgebraicKTheory.isProZero_pPowTorsionTower_of_bounded`, `AlgebraicKTheory.isProZero_pPowTorsionTower`: Quillen finite generation implies bounded $p$-primary torsion exponent and pro-zero vanishing of `pPowTorsionTower`.
- `AlgebraicKTheory.bocksteinLimLinearEquivOfBounded`, `AlgebraicKTheory.bocksteinLimAddEquivOfBounded`, `AlgebraicKTheory.bocksteinLimLinearEquiv`, `AlgebraicKTheory.bocksteinLimAddEquiv`: projective-limit equivalences $\varprojlim_m (A / p^m A) \simeq \varprojlim_m E_m$.
- `AlgebraicKTheory.BocksteinExtension.split`, `AlgebraicKTheory.BocksteinTower.split`, `AlgebraicKTheory.bocksteinIntZeroTower`, `AlgebraicKTheory.bocksteinIntZModPowTower`, `AlgebraicKTheory.bocksteinCoprimeMixedTower`, `AlgebraicKTheory.bocksteinNonSplitZModSqExtension`: four concrete ground producers, including coprime prime-to-$p$ kernel annihilation and non-splitting of $\mathbb{Z}/p^2\mathbb{Z}$.
- `AlgebraicKTheory.bocksteinUnboundedDirectSum`, `AlgebraicKTheory.pTorsionTower_not_isProZero_unboundedDirectSum`, `AlgebraicKTheory.bocksteinRatModInt`, `AlgebraicKTheory.bockstein_not_surjective_limMap_iota_ratModInt`: sharpness counterexamples with unbounded $p$-primary torsion.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Soulé 1979](https://doi.org/10.1007/bf01406843), *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*; [Quillen 1973](https://doi.org/10.1007/bfb0067056), *Finite generation of the groups Ki of rings of algebraic integers*; [Rosenberg 1994](https://doi.org/10.1007/978-1-4612-4314-4), *Algebraic K-Theory and Its Applications*


### Finite-Index Corestriction, Coset Transversals, and Galois Norm Transfer

`PaperLib.NumberTheory.AlgebraicKTheory.CorestrictionNormTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicKTheory/CorestrictionNormTransfer.lean) · 115 public theorems · 59 definitions · 1,440 lines

This module develops the self-contained algebraic theory of degree-one group cohomology $H^1(G, M)$, finite left-coset transversals, and the finite-index corestriction (transfer) homomorphism $\mathrm{cor}_{H \le G} \colon H^1(H, M) \to H^1(G, M)$, following C. Soulé, *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*, Invent. Math. **55** (1979), no. 3, 251–295, §III.1, and W. G. Dwyer and E. M. Friedlander, *Algebraic and étale K-theory*, Trans. Amer. Math. Soc. **292** (1985), no. 1, 247–280, §4, unconditionally under standard Lean axioms:

1. **Linear Group Actions and `CohomologyH1`**: `LinearGroupAction`, `fixedSubmodule`, `trivialAction`, `restrict`, `IsOneCocycle`, `oneCocycleSubmodule`, `coboundaryToCocycle`, `oneCoboundarySubmodule`, `CohomologyH1`, and functorial subgroup restriction `resH1`.
2. **Finite Left-Coset Transversals and Corestriction**: `FiniteCosetTransversal`, automatic coset bijection `cosetEquiv : ι ≃ G ⧸ H` and `card_eq_index : Fintype.card ι = H.index`, `corCochain`, `isOneCocycle_corCochain`, `corCochain_coboundary`, and `corH1`.
3. **Transversal Independence and Tower Transitivity**: `corCochain_sub_eq_coboundary_of_mul_unit`, universal independence `corH1_indep_transversal`, `compTransversal`, and `corH1_comp_tower`.
4. **Restriction–Corestriction and Prime-to-$p$ Splitting**: `corH1_resH1_apply`, `corH1_resH1_eq_index_smul`, `resH1_injective_of_isUnit_card`, `corH1_surjective_of_isUnit_card`, `splittingEquivH1`, and prime-to-$p$ `ZMod (p ^ m)` specializations.
5. **Normal Subgroup Galois Norm and Étale Descent**: `conjCochain`, `conjH1`, `galoisActionH1`, `resH1_corH1_eq_sum_galoisAction`, and `galoisFixedIsoH1`.
6. **Concrete Arithmetic Ground Witnesses and Sharpness**: explicit producers and non-coboundary $1$-cocycles over `ZMod 9`, `ZMod 25`, and `ZMod 3`, with `sharpness_prime_dvd_index_mod_three` and `sharpness_corCochain_transversal_dependent`. Corresponds 1-to-1 (`\label{sec:corestriction-norm-transfer}`).

**Public declarations** (extracted from source; the module docstring lists none)

`LinearGroupAction`, `LinearGroupAction.ext`, `LinearGroupAction.act_one`, `LinearGroupAction.act_mul`, `LinearGroupAction.act_inv_act`, `LinearGroupAction.act_act_inv`, `LinearGroupAction.fixedSubmodule`, `LinearGroupAction.mem_fixedSubmodule_iff`, `trivialAction`, `trivialAction_act`, `LinearGroupAction.restrict`, `LinearGroupAction.restrict_act`, `IsOneCocycle`, `isOneCocycle_zero`, `IsOneCocycle.one_eq_zero`, `IsOneCocycle.map_inv`, `IsOneCocycle.add`, `IsOneCocycle.smul`, `oneCocycleSubmodule`, `mem_oneCocycleSubmodule_iff`, `oneCocycle_apply_one`, `coboundaryLinearMap`, `coboundaryLinearMap_apply`, `isOneCocycle_coboundaryLinearMap`, `coboundaryToCocycle`, `coe_coboundaryToCocycle_apply`, `ker_coboundaryToCocycle`, `oneCoboundarySubmodule`, `mem_oneCoboundarySubmodule_iff`, `CohomologyH1`, `mkH1`, `mkH1_coboundaryToCocycle`, `mkH1_eq_zero_iff`, `mkH1_eq_mkH1_iff`, `mkH1_surjective`, `resCocycleLinearMap`, `coe_resCocycleLinearMap_apply`, `oneCoboundary_le_comap_resCocycle`, `resH1`, `resH1_mkH1` …

**Sources**: [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Soulé 1979](https://doi.org/10.1007/bf01406843), *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*; [Dwyer & Friedlander 1985](https://doi.org/10.2307/2000179), *Algebraic and Etale K-Theory*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*


### Multiplicative Norm-Compatible Chains and Circular Cyclotomic Units

`PaperLib.NumberTheory.AlgebraicKTheory.CyclotomicNormChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicKTheory/CyclotomicNormChain.lean) · 75 public theorems · 30 definitions · 1,300 lines

This module develops the projective norm-compatibility theory of circular cyclotomic units and Kummer cohomology classes underlying Soulé's étale Chern kernel analysis (C. Soulé, *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*, Invent. Math. 55 (1979), 251--295) and Quillen's finite-generation framework for higher algebraic $K$-groups of rings of integers (D. Quillen, *Finite generation of the groups $K_i$ of rings of integers of number fields*, Springer Lecture Notes in Math. 341 (1973), 179--198).

**Main declarations**

- `AlgebraicKTheory.NormCompatibleChain`, `AlgebraicKTheory.NormCompatibleChain.instCommGroupNormCompatibleChain`, `AlgebraicKTheory.NormCompatibleChain.evalHom`, `AlgebraicKTheory.cyclotomicNormTransition`: projective-limit group of norm-compatible chains and multi-step transition homomorphisms.
- `AlgebraicKTheory.NormCompatibleChain.transition_term`, `AlgebraicKTheory.NormCompatibleChain.forall_transition_eq_iff`, `AlgebraicKTheory.NormCompatibleChain.mapHom`, `AlgebraicKTheory.NormCompatibleChain.mapMulEquiv`, `AlgebraicKTheory.NormCompatibleChain.zpowHom`, `AlgebraicKTheory.NormCompatibleChain.shiftHom`, `AlgebraicKTheory.NormCompatibleChain.galoisActHom`: multi-step invariance, functoriality, integer-power endomorphisms, shifts, and Galois actions.
- `AlgebraicKTheory.cyclotomicNormProdCyclotomic_mul_pow_sub_one`, `AlgebraicKTheory.cyclotomicNormProdPrimitiveRoots_Ico_prime_pow`, `AlgebraicKTheory.cyclotomicNormMultiStep_one_sub_pow`, `AlgebraicKTheory.cyclotomicNormIsUnit_one_sub_pow_prime_pow_iff`, `AlgebraicKTheory.circularChainPrimePowPUnit`, `AlgebraicKTheory.circularChainPrimePowPUnit_multiStep_prod`, `AlgebraicKTheory.cyclotomicNormIsUnit_one_sub_pow_of_two_prime_dvd`: cyclotomic norm identities, circular `p`-units in `(Localization.Away (p : A))ˣ`, and composite-conductor global units.
- `AlgebraicKTheory.cyclotomicNormPowerClassReduce`, `AlgebraicKTheory.cyclotomicNormPowerClassStep`, `AlgebraicKTheory.circularChainToPowerClassChain`, `AlgebraicKTheory.cyclotomicNormKummerLevelChange`, `AlgebraicKTheory.cyclotomicNormKummerCorStep`, `AlgebraicKTheory.circularChainToKummerChain`, `AlgebraicKTheory.circularChainKummerMulEquiv`: Kummer and power-quotient tower compatibility and projective Kummer isomorphism along finite field extensions.
- `AlgebraicKTheory.circularChainConstRatTwo`, `AlgebraicKTheory.circularChainComplexRootOfUnity`, `AlgebraicKTheory.circularChainComplexExpReal`, `AlgebraicKTheory.circularChainLocalizationAwayIntPrime`, `AlgebraicKTheory.circularChainRatPrimeNorm`, `AlgebraicKTheory.cyclotomicNormRat_pow_chain_eq_one_or_neg_one`, `AlgebraicKTheory.cyclotomicNormNot_isUnit_one_sub_zeta_prime_pow`, `AlgebraicKTheory.cyclotomicNormContrast_zeta_four_vs_six`: concrete ground producers and sharpness counterexamples.

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Soulé 1979](https://doi.org/10.1007/bf01406843), *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*; [Quillen 1973](https://doi.org/10.1007/bfb0067056), *Finite generation of the groups Ki of rings of algebraic integers*


### Iwasawa Tate-Twist Duality and Higher Stickelberger Annihilation of Étale Cohomology

`PaperLib.NumberTheory.AlgebraicKTheory.EtaleStickelbergerKill` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicKTheory/EtaleStickelbergerKill.lean) · 44 public theorems · 36 definitions · 1,418 lines

Building on `PaperLib.NumberTheory.AlgebraicKTheory.HurwitzBernoulliCongruence` and `PaperLib.NumberTheory.AlgebraicKTheory.TwistedHurwitzElement`, this module establishes Iwasawa Tate-twist, Kummer duality, complex-conjugation parity reversal, cyclotomic tower descent, and Bayer–Neukirch–Kurihara Fitting-ideal functoriality proving higher Stickelberger annihilation of $H^2_{\mathrm{et}}(\mathcal{O}_F[1/p], \mathbb{Z}_p(m))$ ($m \ge 2$, $p \neq 2$):

- J. Coates and W. Sinnott (1974), *An analogue of Stickelberger's theorem for the higher K-groups*, *Inventiones Mathematicae* **24**, 149–161 (§2–§6).
- J. Neukirch, A. Schmidt, and K. Wingberg (2008), *Cohomology of Number Fields*, 2nd ed., Grundlehren der mathematischen Wissenschaften **323**, Springer, Ch. VIII and Ch. XI.

**Public declarations** (extracted from source; the module docstring lists none)

`charTwistRingHom`, `charTwistRingHom_single`, `charTwistRingHom_comp`, `charTwistRingHom_zero`, `charTwistRingHom_invPair`, `charTwistRingHom_invPair_symm`, `charTwistAlgEquiv`, `charTwistAlgEquiv_single`, `charTwistAlgEquiv_symm`, `charTwistAlgEquiv_apply_neg`, `charTwistAlgEquiv_neg_apply`, `groupRingAntipodeRingHom`, `groupRingAntipodeRingHom_involutive`, `groupRingAntipode`, `groupRingAntipode_single`, `groupRingAntipode_involutive`, `groupRingAntipode_charTwistAlgEquiv`, `TateTwist`, `tateTwistEquiv`, `toTateTwist`, `ofTateTwist_smul`, `single_smul_tateTwist`, `ofTateTwistSemilinearEquiv`, `toTateTwistSemilinearEquiv`, `annihilator_tateTwist`, `smul_eq_zero_tateTwist_of_mem_annihilator`, `KummerDual`, `kummerDualEquiv`, `single_smul_kummerDual_apply`, `antipode_charTwist_smul_kummerDual_apply`, `smul_eq_zero_kummerDual_of_annihilator`, `evalDoubleKummerDual`, `smul_eq_zero_doubleKummerDual_of_annihilator`, `plusSubmodule`, `mem_plusSubmodule_iff`, `minusSubmodule`, `mem_minusSubmodule_iff`, `plusIdempotent`, `minusIdempotent`, `plusIdempotent_add_minusIdempotent` …

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Coates & Sinnott 1974](https://doi.org/10.1007/bf01404303), *An analogue of Stickelberger's theorem for the higher K-groups*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Bayer & Neukirch 1978](https://doi.org/10.1007/bf01406467), *On values of zeta functions and l-adic Euler characteristics*


### Partial Hurwitz Zeta Values, Raabe Distribution, and Coates–Sinnott $p$-adic Congruences

`PaperLib.NumberTheory.AlgebraicKTheory.HurwitzBernoulliCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicKTheory/HurwitzBernoulliCongruence.lean) · 32 public theorems · 3 definitions · 1,304 lines

Flags: 1 formalization caveat

This module establishes the rational and $p$-adic arithmetic of partial Hurwitz zeta values at negative integers $1 - m$ ($m \ge 1$) and their Deligne–Ribet / Coates–Sinnott regularizations, providing the foundational analytic-algebraic input for higher-weight Stickelberger elements:

- J. Coates and W. Sinnott (1974), *An analogue of Stickelberger's theorem for the higher K-groups*, *Inventiones Mathematicae* **24**, 149–161 (§1–§2, Lemma 2.3).
- J. Neukirch, A. Schmidt, and K. Wingberg (2008), *Cohomology of Number Fields*, 2nd ed., Grundlehren der mathematischen Wissenschaften **323**, Springer, Ch. XI.

**Public declarations** (extracted from source; the module docstring lists none)

`partialHurwitzZeta`, `partialHurwitzZeta_def`, `partialHurwitzZeta_zero_left`, `partialHurwitzZeta_one`, `partialHurwitzZeta_mod_one`, `partialHurwitzZeta_two_mod_one`, `partialHurwitzZeta_mod_one_eq_zero_of_odd`, `partialHurwitzZeta_neg_of_ne_zero`, `partialHurwitzZeta_neg`, `sum_partialHurwitzZeta_add_mul`, `sum_partialHurwitzZeta_fiber`, `sum_partialHurwitzZeta_fiber_right`, `hurwitzZeta_eq_partialHurwitzZeta`, `regHurwitzDiff`, `regHurwitzDiff_def`, `sum_regHurwitzDiff_fiber`, `sum_regHurwitzDiff_add_mul`, `regHurwitzDiff_one_eq_of_quotient`, `padic_norm_le_one_of_mem_integer`, `exists_mem_integer_regHurwitzDiff_sub`, `norm_regHurwitzDiff_sub_weight_one_le`, `norm_regHurwitzDiff_sum_sub_weight_one_le`, `norm_regHurwitzDiff_sub_weight_one_succ_le`, `norm_regHurwitzDiff_le_one`, `coprime_mul_pow_mul_prime`, `toZModPow_lift_regHurwitzDiff_eq`, `not_dvd_den_regHurwitzDiff`, `bernoulliConductorDenom`, `one_lt_bernoulliConductorDenom`, `den_regHurwitzDiff_eq_one`, `partialHurwitzZeta_two_one_not_int`, `bernoulliConductorDenom_two_one`, `regHurwitzDiff_two_one_int_of_coprime_six`, `regHurwitzDiff_two_one_two_not_int`, `regHurwitzDiff_two_one_three_not_int`

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Coates & Sinnott 1974](https://doi.org/10.1007/bf01404303), *An analogue of Stickelberger's theorem for the higher K-groups*; [Deligne & Ribet 1980](https://doi.org/10.1007/bf01453237), *Values of abelian L-functions at negative integers over totally real fields*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*


### Kummer Connecting Homomorphisms, $p$-Adic Unit Towers, and the Determinant Chern Class

`PaperLib.NumberTheory.AlgebraicKTheory.KummerUnitClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicKTheory/KummerUnitClass.lean) · 109 public theorems · 70 definitions · 1,453 lines

Flags: 3 formalization caveats

Kummer connecting homomorphisms on $S$-units, $p$-adic Kummer towers, the weight-$1$ determinant Chern class $c_{1,1}$, restriction and Galois norm--corestriction transfer, mod-$3$/$5$ ground towers, and sharpness counterexamples (C. Soulé, *Invent. Math.* **55** (1979), 251--295, and W. G. Dwyer & E. M. Friedlander, *Trans. Amer. Math. Soc.* **292** (1985), 247--280).

**Public declarations** (extracted from source; the module docstring lists none)

`TwistedCocycle`, `map_mul`, `map_one`, `coboundaryCocycle`, `coboundaryHom`, `coboundaryAddSubgroup`, `KummerH1`, `toKummerH1`, `toKummerH1_coboundaryCocycle`, `toKummerH1_eq_zero_iff`, `toKummerH1_eq_iff`, `pow_nsmul_twistedCocycle_eq_zero`, `pow_nsmul_kummerH1_eq_zero`, `homCocycle`, `homCocycle_ne_zero`, `homCocycleModThree`, `homCocycleModFive`, `homCocycleModThree_ne_zero`, `homCocycleModFive_ne_zero`, `AmbientKummerExtension`, `KummerRootExtension`, `zetaPow`, `withRootChoice`, `shiftRoot`, `ratio_pow_eq_one`, `existsUnique_kummerCoeff`, `kummerCoeff`, `zetaPow_kummerCoeff`, `kummerCoeff_mul`, `kummerCocycle`, `kummerCocycle_shiftRoot`, `kummerCocycle_withRootChoice_sub_mem_coboundary`, `kummerClassRaw`, `kummerClass_withRootChoice`, `kummerClass`, `mulKummerClass`, `kummerClass_eq_zero_iff`, `powSubgroup`, `fixed_iff_mem_range`, `kummerClass_eq_zero_iff` …

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Soulé 1979](https://doi.org/10.1007/bf01406843), *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*; [Dwyer & Friedlander 1985](https://doi.org/10.2307/2000179), *Algebraic and Etale K-Theory*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*


### Loday Twist Pairings, Frobenius Reciprocity, and Soulé's Cyclotomic Manufacture

`PaperLib.NumberTheory.AlgebraicKTheory.LodayTwistPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicKTheory/LodayTwistPairing.lean) · 102 public theorems · 74 definitions · 1,438 lines

This module develops the algebraic foundations of Loday's multiplicative pairing on Tate-twisted group cohomology, the inhomogeneous cup pairings `H⁰ × H¹ → H¹` and `H¹ × H¹ → H²`, finite-index coset-transversal corestriction and Frobenius reciprocity (projection formulas), and Soulé's cyclotomic twisting-and-transfer manufacture of higher-weight étale cohomology classes (C. Soulé, *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*, Invent. Math. **55** (1979), 251--295, §§II.3--III.1, and W. G. Dwyer and E. M. Friedlander, *Algebraic and etale K-theory*, Trans. Amer. Math. Soc. **292** (1985), 247--280, §4).

**Main declarations**

- **Tate-twist characters and graded `H⁰` invariants**: `TateTwistCharacter`, `twistAct`, `twistH0Submodule`, `TwistH0`, `mulTwistH0`, `cyclotomicOrientation`, and `unitHom_zpow_eq_one_of_isUnit_mem_twistH0`.
- **Inhomogeneous `1`- and `2`-cocycles, coboundaries, and `TwistH1` / `TwistH2`**: `TwistOneCocycle`, `coboundaryZero`, `TwistH1`, `mkTwistH1_ne_zero_of_mem_ker`, `TwistTwoCocycle`, `twoCoboundary_le_twoCocycle`, `coboundaryOne`, `TwistH2`, and `twoCocycleSkewFunctional`.
- **Graded Tate-twisted cup pairings**: `cupZeroOne`, `cupZeroOneUnitEquiv`, `cyclotomicKernelTwistEquiv`, `cupOneOne`, `cupH1H1`, `cupH1H1_anticomm`, and `two_nsmul_cupH1H1_self_eq_zero`.
- **Restriction, coset-transversal corestriction, and Frobenius reciprocity**: `CosetTransversal`, `CosetTransversal.index_eq_card`, `resH0`, `resH1`, `corH0`, `corH1`, `corH1_resH1`, `corH1_cupZeroOne_resH0_left`, and `corH1_cupZeroOne_resH1_right`.
- **Soulé's cyclotomic twist-transfer and torsion-tower functoriality**: `souleTwistMap`, `souleTwistTransfer`, `lodayTwistTransfer`, `souleTwistTransfer_resH1_eq_zero_of_trace_zero`, `mapRingH1`, `mapRingH2`, and `souleTwistTransfer_zmod_tower`.
- **Concrete `0`-axiom arithmetic ground producers and sharpness counterexamples**: `quadCharMod9` (`G = ZMod 2 × ℤ` over `ZMod 9`), `CyclotomicSemidirect`, `quarticCharMod25` (`p = 5` over `ZMod 25` with index-`4` cyclotomic kernel), `semidirectCharMod9`, `soule_parity_vanishing_mod9`, `naive_mul_not_oneCocycle_mod9`, and `quarticCup_ne_swapped_mod25`.

**Sources**: [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Loday 1976](https://doi.org/10.24033/asens.1312), *K-théorie algébrique et représentations de groupes*; [Soulé 1979](https://doi.org/10.1007/bf01406843), *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*; [Dwyer & Friedlander 1985](https://doi.org/10.2307/2000179), *Algebraic and Etale K-Theory*


### Bimultiplicative Steinberg Symbols, Matsumoto Presentation, and Tame Residues

`PaperLib.NumberTheory.AlgebraicKTheory.MatsumotoSteinbergSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicKTheory/MatsumotoSteinbergSymbol.lean) · 75 public theorems · 44 definitions · 1,417 lines

Following J. Milnor (1971), *Introduction to Algebraic K-Theory*, Ann. of Math. Stud. 72, Thms. 11.1 and 11.6, and J. Tate (1976), *Relations between $K_2$ and Galois cohomology*, Invent. Math. 36, 257--274, we construct `MilnorK2 F`, Steinberg symbol calculus, finite-field vanishing, torus commutator lifts, tame residues, and Tate's $K_2(\mathbb{Q})$ isomorphism (standard Lean axioms).

**Public declarations** (extracted from source; the module docstring lists none)

`IsSteinbergSymbol`, `isSteinbergSymbol_zero`, `IsSteinbergSymbol.add`, `IsSteinbergSymbol.neg`, `IsSteinbergSymbol.comp`, `steinbergSymbolSubgroup`, `mem_steinbergSymbolSubgroup`, `steinbergRelSubgroup`, `MilnorK2`, `steinbergSymbol`, `steinbergSymbol_mul_left`, `steinbergSymbol_mul_right`, `steinbergSymbol_of_add_eq_one`, `isSteinbergSymbol_steinbergSymbol`, `MilnorK2.induction_on`, `MilnorK2.hom_ext`, `liftSteinbergSymbol`, `liftSteinbergSymbol_steinbergSymbol`, `liftSteinbergSymbol_unique`, `steinbergEquivHom`, `steinbergEquivHom_apply`, `steinbergEquivHom_symm_apply`, `mapMilnorK2`, `mapMilnorK2_steinbergSymbol`, `mapMilnorK2_id`, `mapMilnorK2_comp`, `mapMilnorK2Equiv`, `mapMilnorK2Equiv_apply`, `steinbergSymbol_one_left`, `steinbergSymbol_one_right`, `steinbergSymbol_inv_left`, `steinbergSymbol_inv_right`, `steinbergSymbol_one_sub`, `steinbergSymbol_neg_self`, `neg_steinbergSymbol_neg_one_right`, `steinbergSymbol_self_eq_neg_one`, `two_nsmul_steinbergSymbol_self`, `steinbergSymbol_comm`, `steinbergSymbol_zpow_left`, `steinbergSymbol_zpow_right` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Bimultiplicative Steinberg Symbols, Matsumoto Presentation, and Tame Residues. (75 declarations; Quillen 1972; Garland 1971)

**Sources**: [Fröhlich & Taylor 1991](https://doi.org/10.1017/cbo9781139172165), *Algebraic Number Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Quillen 1972](https://doi.org/10.2307/1970825), *On the Cohomology and K-Theory of the General Linear Groups Over a Finite Field*; [Garland 1971](https://doi.org/10.2307/1970769), *A Finiteness Theorem for K2 of a Number Field*


### Mod-$p^m$ Tate-Twisted Group Cohomology and Soulé's Regular-Twist Vanishing

`PaperLib.NumberTheory.AlgebraicKTheory.ModPrimeTate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicKTheory/ModPrimeTate.lean) · 79 public theorems · 53 definitions · 1,478 lines

Flags: 2 formalization caveats

This module develops the classical algebraic theory of mod-$p^m$ Tate-twisted group cohomology $H^0(G, (\mathbb{Z}/p^m\mathbb{Z})(i))$ and $H^1(G, (\mathbb{Z}/p^m\mathbb{Z})(i))$ for compatible projective towers of cyclotomic characters $\chi_m : G \to (\mathbb{Z}/p^m\mathbb{Z})^\times$, following C. Soulé, *$K$-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*, Invent. Math. **55** (1979), 251–295 (§II.1–§II.2), and W. G. Dwyer and E. M. Friedlander, *Algebraic and étale $K$-theory*, Trans. Amer. Math. Soc. **292** (1985), 247–280 (§2–§4), under standard Lean axioms:

1. **Compatible Cyclotomic Character Towers (`CyclotomicTowerCharacter`)**: Projective families `charMod m : G →* (ZMod (p ^ m))ˣ` commuting with unit reduction, mod-$p$ character `charModOne`, trivial towers, group pullbacks `comap`, and tensor powers `pow`.
2. **Tate-Twisted Actions, $H^0$ Invariants, Crossed $1$-Cocycles, and $H^1$ (`ModPrimeTateH1`)**: Tate twist action `tateAct`, linear automorphisms `tateLinearEquiv`, invariant submodule `TateH0Submodule`, crossed $1$-cocycles `TwistedOneCocycle` and `TwistedCocycleSubmodule`, coboundaries `TwistedCoboundarySubmodule`, quotient `ModPrimeTateH1`, and restriction maps.
3. **Reduction Functoriality, Soulé's Regular-Twist Vanishing, Sah's Lemma, and Bockstein Tower**: Semilinear reductions `reduceH0`, `reduceCocycle`, and `reduceH1`, nilpotent unit lifting across $\mathbb{Z}/p^m\mathbb{Z} \to \mathbb{Z}/p\mathbb{Z}$, Soulé's $H^0 = 0$ theorem, Sah's center vanishing `sahVanishingLinearEquiv`, and the six-term Bockstein exact sequence.
4. **Concrete Ground Producers and Sharpness Counterexamples**: Trivial, parity/sign, $3$-adic generator ($n \mapsto 2^n \bmod 3^m$), and dihedral reflection characters, paired with additive and translation $1$-cocycles and sharpness theorems at critical Fermat weights $(p - 1) \mid i$ and for non-central reflections in $D_0$ and $S_3 \cong D_3$.

**Public declarations** (extracted from source; the module docstring lists none)

`CyclotomicTowerCharacter`, `ext`, `compat_apply`, `castHom_coe_charMod_pow`, `charMod_zero_eq_one`, `charModOne`, `castHom_prime_coe_charMod_pow`, `trivial`, `trivial_charMod_apply`, `comap`, `comap_charMod_apply`, `comap_id`, `comap_comp`, `pow`, `pow_charMod_apply`, `tateAct`, `tateAct_one`, `tateAct_mul`, `tateAct_zero`, `tateAct_add`, `tateAct_neg`, `tateAct_sub`, `tateAct_smul`, `tateAct_trivial_char`, `tateAct_comap`, `tateLinearEquiv`, `TateH0Submodule`, `mem_tateH0Submodule`, `tateH0Submodule_zero_twist`, `TwistedCocycleSubmodule`, `mem_twistedCocycleSubmodule`, `TwistedOneCocycle`, `ext`, `toCocycleSubmodule`, `map_one`, `map_inv`, `coboundary`, `coboundary_toFun`, `comap`, `twistedOneCocycleLinearEquiv` …

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Soulé 1979](https://doi.org/10.1007/bf01406843), *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*; [Dwyer & Friedlander 1985](https://doi.org/10.2307/2000179), *Algebraic and Etale K-Theory*


### Flat $p$-adic Base Change, Bounded-Exponent Cokernels, and Lattice Rank Matching

`PaperLib.NumberTheory.AlgebraicKTheory.PadicLatticeRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicKTheory/PadicLatticeRank.lean) · 88 public theorems · 21 definitions · 1,356 lines

In the comparison between algebraic $K$-groups of rings of integers of number fields following Quillen (1973) and continuous $p$-adic étale cohomology following Soulé (1979), an additive Chern character map $f_0 : K \to M$ relates a finitely generated abelian group $K$ (whose rational rank is governed by Borel's regulator theorem) to a finitely generated $\mathbb{Z}_p$-module $M$ (whose $\mathbb{Q}_p$-dimension is governed by Tate's Euler–Poincaré formula). This module develops the four $p$-adic linear-algebraic pillars that convert bounded $p^c$-exponent cokernel control and rank equality into rational bijectivity and integral kernel/cokernel finiteness under standard Lean axioms:

1. **Flat $\mathbb{Z} \to \mathbb{Z}_p \to \mathbb{Q}_p$ base change and rank invariance**: canonical $\mathbb{Q}_p$-linear cancellation equivalences for iterated scalar extensions, exact rank equality $\dim_{\mathbb{Q}_p}(\mathbb{Q}_p \otimes_{\mathbb{Z}} K) = \dim_{\mathbb{Q}}(\mathbb{Q} \otimes_{\mathbb{Z}} K)$, preservation of module finiteness, and rational vanishing of torsion summands.
2. **Universal $p$-adic and rational extension of lattice maps**: unique $\mathbb{Z}_p$-linear lift `padicLiftHom`, $\mathbb{Q}_p$-linear rationalization `padicRatHom`, bundled morphism carrier `PadicLatticeMap` with its $\mathbb{Z}_p$-linear Hom–tensor adjunction `PadicLatticeMap.liftLinearEquiv`, functoriality, and product stability.
3. **Bounded $p^c$-exponent cokernels, Nakayama mod-$p$ surjectivity, and torsion control**: rational surjectivity and finite integral cokernels from $p^c M \subseteq \mathrm{im}(g)$, Nakayama mod-$p$ and mod-$p^k$ surjectivity over the local ring $\mathbb{Z}_p$, finiteness of finitely generated $\mathbb{Z}_p$-modules of $\mathbb{Q}_p$-rank zero, and rank-matching bijectivity with finite integral kernel.
4. **Concrete $0$-axiom lattice producers and hypothesis sharpness**: rank-$1$, rank-$r$, torsion-split $\mathbb{Z} \times \mathbb{Z}/n\mathbb{Z}$, and bitorsion models, paired with counterexamples establishing sharpness of finite generation over $\mathbb{Z}_p$, exponent positivity, and maximal-ideal membership in $(p)$.

**Main declarations**

- `AlgebraicKTheory.padicBaseChangeAssocEquiv`, `AlgebraicKTheory.padicRatBaseChangeEquiv`, `AlgebraicKTheory.padicBaseChangeRatToIteratedEquiv`: canonical $\mathbb{Q}_p$-linear cancellation equivalences for $\mathbb{Z} \to \mathbb{Z}_p \to \mathbb{Q}_p$ and $\mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}_p$.
- `AlgebraicKTheory.finrank_padic_tensor_eq_finrank_rat_tensor`, `AlgebraicKTheory.padicBaseChange_finrank_iterated_eq_rat`, `AlgebraicKTheory.padicBaseChange_rank_eq_rat`, `AlgebraicKTheory.padicBaseChange_moduleFinite`, `AlgebraicKTheory.padicBaseChange_finiteDimensional`, `AlgebraicKTheory.padicBaseChange_iterated_finiteDimensional`: exact rank invariance and finiteness transfer under $p$-adic scalar extension.
- `AlgebraicKTheory.padicLiftHom`, `AlgebraicKTheory.padicRatHom`, `AlgebraicKTheory.PadicLatticeMap`, `AlgebraicKTheory.PadicLatticeMap.liftLinearEquiv`: universal $\mathbb{Z}_p$-linear lift, $\mathbb{Q}_p$-linear rationalization, bundled lattice morphism carrier, and $\mathbb{Z}_p$-linear Hom–tensor adjunction.
- `AlgebraicKTheory.boundedCokernel_surjective_baseChange`, `AlgebraicKTheory.boundedCokernel_finite_quotient`, `AlgebraicKTheory.boundedCokernel_finite_of_finrank_zero`, `AlgebraicKTheory.boundedCokernel_bijective_padicRatHom_of_finrank_eq`, `AlgebraicKTheory.boundedCokernel_finite_liftKer_of_finrank_eq`: rational surjectivity, integral cokernel finiteness, zero-rank finiteness, and rank-matching bijectivity with finite kernel.
- `AlgebraicKTheory.padicNakayama_range_eq_top`, `AlgebraicKTheory.padicNakayama_surjective`, `AlgebraicKTheory.padicNakayama_surjective_of_pow`: Nakayama mod-$p$ and mod-$p^k$ surjectivity.
- `AlgebraicKTheory.PadicLatticeMap.intPowCast`, `AlgebraicKTheory.PadicLatticeMap.freePiPowCast`, `AlgebraicKTheory.PadicLatticeMap.torsionProdPowCast`, `AlgebraicKTheory.PadicLatticeMap.bitorsionPowCast`, `AlgebraicKTheory.padicNakayama_not_surjective_without_finite`, `AlgebraicKTheory.boundedCokernel_not_finite_quotient_without_finite`: concrete $0$-axiom ground producers and hypothesis-sharpness counterexamples.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Soulé 1979](https://doi.org/10.1007/bf01406843), *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*; [Quillen 1973](https://doi.org/10.1007/bfb0067056), *Finite generation of the groups Ki of rings of algebraic integers*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*


### Projective $p$-Adic Tate Cohomology Limits and Continuous $1$-Cocycle Comparison

`PaperLib.NumberTheory.AlgebraicKTheory.ProjectiveTateLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicKTheory/ProjectiveTateLimit.lean) · 58 public theorems · 61 definitions · 1,485 lines

Algebraic theory of projective mod-$p^m$ abelian and module towers, universal inverse-limit $\mathbb{Z}_p$-modules, and the comparison homomorphism from $p$-adic Tate-twisted $1$-cocycle cohomology $H^1(G, \mathbb{Z}_p(i))$ to $\varprojlim_m H^1(G, (\mathbb{Z}/p^m\mathbb{Z})(i))$, following C. Soulé, *Invent. Math.* **55** (1979), 251--295, Section II.1, and W. G. Dwyer and E. M. Friedlander, *Trans. Amer. Math. Soc.* **292** (1985), 247--280, Sections 2--4, under standard Lean axioms. Corresponds 1-to-1.

**Public declarations** (extracted from source; the module docstring lists none)

`ProjectiveModTower`, `transition_self_apply`, `transition_comp_apply`, `ProjectiveTowerHom`, `ext`, `id`, `comp`, `InverseLimitElement`, `ext`, `ofSuccCompat`, `evalLevel`, `evalLevel_apply`, `transition_comp_evalLevel`, `liftToInverseLimit`, `liftToInverseLimit_val`, `evalLevel_comp_liftToInverseLimit`, `liftToInverseLimit_unique`, `existsUnique_liftToInverseLimit`, `compatibleHomSubgroup`, `homInverseLimitAddEquiv`, `mapLimit`, `mapLimit_val`, `mapLimit_id`, `mapLimit_comp`, `mapLimit_injective_of_levelwise`, `mapLimit_exact_of_levelwise`, `ModPowTowerModule`, `padicSmulInverseLimit`, `evalLevel_smul_padicInt`, `IsModPowLinear`, `mapLimitLinear`, `zmodPowTower`, `padicIntToInverseLimit`, `padicIntToInverseLimit_val`, `pow_dvd_val_sub_of_zmodPowTower`, `inverseLimitToPadicInt`, `toZModPow_inverseLimitToPadicInt`, `padicIntEquivInverseLimit`, `padicTateAct`, `padicTateAct_one` …

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Soulé 1979](https://doi.org/10.1007/bf01406843), *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*; [Dwyer & Friedlander 1985](https://doi.org/10.2307/2000179), *Algebraic and Etale K-Theory*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*


### Higher Mod-$p^m$ Chern Towers, $p$-Adic Nakayama Lifting, and Factorial Normalization

`PaperLib.NumberTheory.AlgebraicKTheory.SouleChernTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicKTheory/SouleChernTower.lean) · 71 public theorems · 32 definitions · 1,416 lines

Flags: 1 formalization caveat

This module develops the algebraic foundations of compatible mod-$p^m$ higher étale Chern class towers on odd algebraic $K$-groups, topological $p$-adic Nakayama surjectivity and equal-rank isomorphism lifting, Adams weight eigenspace filtering, and signed factorial Chern-character normalization, following C. Soulé, *$K$-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*, Invent. Math. **55** (1979), 251--295, and W. G. Dwyer and E. M. Friedlander, *Algebraic and étale $K$-theory*, Trans. Amer. Math. Soc. **292** (1985), 247--280, under standard Lean axioms.

**Main declarations**

- `NumberTheory.AlgebraicKTheory.SouleChernTower.ChernLevelTower`: compatible inverse towers of additive group homomorphisms `K →+ (Fin d → ZMod (p ^ m))` commuting with canonical mod-$p^m$ projections, equipped with `AddCommGroup` and `ℤ_[p]`-module structures, contravariant pullback, assembled $p$-adic homomorphism `completedChernMap : K →+ (Fin d → ℤ_[p])`, universal recovery `toZModPow_completedChernMap`, additive equivalence `chernTowerEquivPadicHom`, and $\mathbb{Z}_p$ lattice extension `completedLinearMap`.
- `NumberTheory.AlgebraicKTheory.SouleChernTower.modPLinearMap` and `NumberTheory.AlgebraicKTheory.SouleChernTower.modPowLinearMap`: finite-level mod-$p$ and mod-$p^m$ reductions of finitely generated free `ℤ_[p]`-linear maps, inductive $p^m$-adic approximation `exists_approx_step_of_surjective_modP`, explicit `ℤ_[p]`-linear right-inverse section `nakayamaSectionMap`, three-way topological Nakayama surjectivity equivalences `surjective_iff_surjective_modPLinearMap` and `surjective_iff_forall_surjective_modPowLinearMap`, and equal-rank `ℤ_[p]`-linear isomorphism `nakayamaLinearEquiv`.
- `NumberTheory.AlgebraicKTheory.SouleChernTower.AdamsChernTower`, `NumberTheory.AlgebraicKTheory.SouleChernTower.souleFactorialFactor`, and `NumberTheory.AlgebraicKTheory.SouleChernTower.IntegralChernCharacter`: Adams-equivariant Chern towers, rational and primitive-root finite-level annihilation of non-weight-$i$ eigenspaces (`isUnit_adamsDiff_iff_zmod_pow_ne`), exact $p$-adic unit criterion `isUnit_souleFactorialFactor_padicInt_iff` ($i \le p$), canonical small-weight character `integralChernCharacterOfLePrime`, and general $(i - 1)!$ cokernel annihilation `cokernel_annihilated_by_factorial`.
- Concrete non-diagonal $3$-adic and $5$-adic ground producers (`souleShearTowerMod3`, `souleNonUnimodularTowerMod5`, `adamsMixedTowerMod3Weight2`, `adamsMixedTowerMod5Weight3`, `integralChernCharMod3Weight2`, `integralChernCharMod3Weight3`, `integralChernCharMod5Weight4`) and sharpness counterexamples (`not_surjective_souleFactorialScale_p3_i4`, `no_integralChernCharacter_idTower_p3_i4`, `sharpness_modP_surjectivity_dwyer_friedlander`, `not_isUnit_adamsDiff_congruent_weights_p3`).

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Soulé 1979](https://doi.org/10.1007/bf01406843), *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*; [Dwyer & Friedlander 1985](https://doi.org/10.2307/2000179), *Algebraic and Etale K-Theory*


### Subgroup Restriction, Galois Conjugation, and Prime-to-$p$ Cohomology Descent

`PaperLib.NumberTheory.AlgebraicKTheory.SubgroupRestrictionMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicKTheory/SubgroupRestrictionMap.lean) · 94 public theorems · 46 definitions · 1,400 lines

This module develops $R$-linear twisted group modules, non-homogeneous $1$-cocycles and $1$-coboundaries, contravariant functoriality of subgroup restriction, normal-subgroup Galois conjugation and inner-automorphism triviality on $H^1(N, M)$, the inflation--restriction exact sequence, finite-index corestriction, and prime-to-$p$ Galois descent following C. Soulé (1979), *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*, Section III.1, and W. G. Dwyer and E. M. Friedlander (1985), *Algebraic and étale K-theory*, Section 4:

1. **Twisted $G$-modules, $1$-cocycles, and functorial restriction**: `TwistedGroupModule R G M`, `OneCocycleSubmodule ρ`, `OneCoboundarySubmodule ρ`, `coboundary_le_cocycle`, `FirstCohomology`, `pullbackModule`, `restrict`, `restrictCocycle`, `restrictCoboundary`, `resH1`, `resH1_id`, and `resH1_comp`.
2. **Normal-subgroup Galois conjugation and $G/N$ descent on $H^1(N, M)$**: `conjCocycle`, `conjH1`, the inner coboundary identity `conjCocycle_inner_sub_eq_coboundary`, `conjH1_coe_subgroup_eq_id`, `quotientGaloisAction`, and `quotientGaloisAction_resH1`.
3. **Inflation--restriction exactness and Soulé's prime-to-$p$ descent**: `invariantSubmodule`, `invariantQuotModule`, `infH1`, `infH1_injective`, `range_infH1_eq_ker_resH1`, finite-order averaging `oneCocycle_mem_coboundary_of_isUnit_card`, `coresH1`, `resH1_injective_of_isUnit_quotient_card`, `resH1GaloisDescentEquiv`, `resH1_injective_zmod_pow_of_coprime`, and `resH1_injective_zmod_pow_of_dvd_pred_prime`.
4. **Concrete Tate-twisted ground representations and sharpness counterexamples**: concrete $0$-axiom representations over `ZMod 9` ($p = 3$), `ZMod 25` ($p = 5$), and `ZMod 3`, proving non-trivial Galois sign action, prime-to-$p$ restriction injectivity, failure when $p \mid [G : N]$ (`not_injective_resH1_bot_modThree`), and raw cocycle inner non-triviality (`conjCocycle_inner_dihedralKummerMod9_ne`).

**Main declarations**

- `TwistedGroupModule`, `OneCocycleSubmodule`, `OneCoboundarySubmodule`, `coboundary_le_cocycle`, `FirstCohomology`, `pullbackModule`, `restrict`, `resH1`, `resH1_id`, `resH1_comp`.
- `conjCocycle`, `conjH1`, `conjCocycle_inner_sub_eq_coboundary`, `conjH1_coe_subgroup_eq_id`, `quotientGaloisAction`, `quotientGaloisAction_resH1`, `galoisInvariantH1`.
- `invariantSubmodule`, `invariantQuotModule`, `infH1`, `infH1_injective`, `range_infH1_eq_ker_resH1`, `coresH1`, `resH1_injective_of_isUnit_quotient_card`, `resH1GaloisDescentEquiv`, `resH1_injective_zmod_pow_of_coprime`, `resH1_injective_zmod_pow_of_dvd_pred_prime`.
- `tateSignModNineProdRep`, `tateKummerModTwentyFiveDihedralRep`, `not_injective_resH1_bot_modThree`, `conjCocycle_inner_dihedralKummerMod9_ne`.

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Soulé 1979](https://doi.org/10.1007/bf01406843), *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*; [Dwyer & Friedlander 1985](https://doi.org/10.2307/2000179), *Algebraic and Etale K-Theory*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*


### Modular Cyclotomic Twists, Root-of-Unity Untwisting, and Galois Invariants

`PaperLib.NumberTheory.AlgebraicKTheory.TateTwistRoots` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicKTheory/TateTwistRoots.lean) · 58 public theorems · 38 definitions · 1,261 lines

This module develops the modular Tate-twist formalism over finite cyclic and prime-power rings $\mathbb{Z}/N\mathbb{Z}$ and $\mathbb{Z}/p^m\mathbb{Z}$ underlying Soulé's étale Chern-character descent and Quillen--Borel torsion bounds on algebraic $K$-groups of rings of integers (C. Soulé, *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*, Invent. Math. 55 (1979), 251--295, and D. Quillen, *Finite generation of the groups $K_i$ of rings of integers of number fields*, Lecture Notes in Math. 341 (1973), 179--198).

**Main declarations**

- `AlgebraicKTheory.modCyclotomicPow`, `AlgebraicKTheory.modCyclotomicReduce`, `AlgebraicKTheory.modCyclotomicAutChar`, `AlgebraicKTheory.modCyclotomicGalChar`: integer-power modular characters, prime-power reduction, and Galois modular cyclotomic characters.
- `AlgebraicKTheory.ModTateTwist`, `AlgebraicKTheory.tateTwistModSMul`, `AlgebraicKTheory.modTateTwistRep`, `AlgebraicKTheory.tateTwistModCharRep`, `AlgebraicKTheory.tateTwistModLine`: modular Tate-twist carrier $M(i)$ and representations.
- `AlgebraicKTheory.tateTwistModZeroEquiv`, `AlgebraicKTheory.tateTwistModIterEquiv`, `AlgebraicKTheory.tateTwistModTensorEquiv`, `AlgebraicKTheory.tateTwistModDualEquiv`, `AlgebraicKTheory.tateTwistModRestrictEquiv`, `AlgebraicKTheory.tateTwistModReduceLine`: functoriality, monoidal additivity, contragredient duality, restriction, and tower reduction.
- `AlgebraicKTheory.tateTwistModUntwistSubgroupEquiv`, `AlgebraicKTheory.rootTwistBasis`, `AlgebraicKTheory.rootTwistMap`, `AlgebraicKTheory.rootTwistEquiv`, `AlgebraicKTheory.rootTwistTensorEquiv`, `AlgebraicKTheory.smul_rootTwistMap`: untwisting over $\ker(\chi) = \mathrm{Gal}(L / F(\mu_{p^m}))$ and Soulé's $(i - 1)$-fold root-twist map.
- `AlgebraicKTheory.modTateTwistInvariants`, `AlgebraicKTheory.tateTwistModInvariantIdeal`, `AlgebraicKTheory.modTateTwistInvariants_eq_bot_of_unitsMap_ne_one`, `AlgebraicKTheory.tateTwistModInvariantIdeal_eq_span_of_range_eq_zpowers`, `AlgebraicKTheory.tateTwistModInvariantIdeal_card_of_range_eq_zpowers`: Galois-invariant annihilators, mod-$p$ vanishing, and cyclic $\gcd(p^m, \dots)$ order formulas.
- `AlgebraicKTheory.modCyclotomicFieldChar`, `AlgebraicKTheory.tateTwistModTrivZeroGen`, `AlgebraicKTheory.tateTwistModFullUnitGen`, `AlgebraicKTheory.tateTwistModThreeOddGen`, `AlgebraicKTheory.tateTwistModThreeEvenGen`, `AlgebraicKTheory.tateTwistModFiveNonDivGen`, `AlgebraicKTheory.tateTwistModFiveDivGen`, `AlgebraicKTheory.tateTwistModCyclotomicFieldGen`: ground producers and odd-prime versus $2$-primary sharpness theorems.

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Soulé 1979](https://doi.org/10.1007/bf01406843), *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*; [Quillen 1973](https://doi.org/10.1007/bfb0067056), *Finite generation of the groups Ki of rings of algebraic integers*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*


### Quillen--Borel Rank Matching and Torsion Control of Etale Chern Kernels

`PaperLib.NumberTheory.AlgebraicKTheory.TorsionKernelControl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicKTheory/TorsionKernelControl.lean) · 59 public theorems · 21 definitions · 1,304 lines

Given a prime $p$, an abelian group $K$, and a $\mathbb{Z}_p$-module $M$, an additive homomorphism $ch_0 : K \to M$ induces a $\mathbb{Z}_p$-linear map $ch_p : \mathbb{Z}_p \otimes_{\mathbb{Z}} K \to M$ and a rationalized $\mathbb{Q}_p$-linear map $ch_{\mathbb{Q}_p} : \mathbb{Q}_p \otimes_{\mathbb{Z}} K \to \mathbb{Q}_p \otimes_{\mathbb{Z}_p} M$. Following Quillen (1973) and Soulé (1979), we establish under standard Lean axioms:

1. **Dimension-matching bijectivity and torsion containment**: surjectivity of $ch_{\mathbb{Q}_p}$ under bounded $\mathbb{Q}_p$-dimension forces equal $\mathbb{Q}_p$-dimensions and bijectivity of $ch_{\mathbb{Q}_p}$, while injectivity of $ch_{\mathbb{Q}_p}$ forces $\ker(ch_0) \le K_{\mathrm{tors}}$.
2. **Quillen finite generation and kernel finiteness**: when $K$ is finitely generated over $\mathbb{Z}$, $K_{\mathrm{tors}}$ is finite of bounded positive exponent, and injectivity of $ch_{\mathbb{Q}_p}$ makes both $\ker(ch_0)$ and $\ker(ch_p)$ finite with bounded $p^e$-exponent on $\ker(ch_p)$.
3. **Soulé's prime-to-$p$ versus $p$-primary splitting**: $K_{\mathrm{tors}}^{(p')} \le \ker(ch_0)$ unconditionally, flatness of $\mathbb{Z}_p$ over $\mathbb{Z}$ identifies the kernel of $x \mapsto 1 \otimes x \in \mathbb{Z}_p \otimes_{\mathbb{Z}} K$ with $K_{\mathrm{tors}}^{(p')}$, $\ker(ch_0)[p^\infty]$ injects into $\ker(ch_p)$, and rational injectivity splits $\ker(ch_0) \simeq \ker(ch_0)[p^\infty] \times K_{\mathrm{tors}}^{(p')}$.
4. **Concrete ground producers and sharpness counterexamples**: explicit models on $\mathbb{Z}$, $\mathbb{Z} \times \mathbb{Z}/(pq)\mathbb{Z}$, $\mathbb{Z}/48\mathbb{Z}$, and $\mathbb{Z}/p^{k+d}\mathbb{Z}$, plus counterexamples showing sharpness of the rank bound and of finite generation over $\mathbb{Z}$.

**Main declarations**

- `AlgebraicKTheory.ChernKernelHom`: bundled Chern homomorphism wrapping `toAddMonoidHom : K →+ M`.
- `AlgebraicKTheory.ChernKernelHom.bijective_rationalMap_of_surjective_of_finrank_le`, `AlgebraicKTheory.ChernKernelHom.finrank_eq_of_surjective_of_finrank_le`, `AlgebraicKTheory.ChernKernelHom.rationalLinearEquivOfSurjectiveOfFinrankLe`: dimension-matching bijectivity over `ℚ_[p]`.
- `AlgebraicKTheory.chernKernel_one_tmul_padic_eq_zero_iff`, `AlgebraicKTheory.ChernKernelHom.ker_le_torsion_of_injective_rationalMap`: rational pure-tensor vanishing and integral torsion containment.
- `AlgebraicKTheory.chernKernel_finite_torsion_of_finite`, `AlgebraicKTheory.ChernKernelHom.finite_ker_of_injective_rationalMap`, `AlgebraicKTheory.ChernKernelHom.exists_uniform_padicPow_exponent_ker_padicMap`, `AlgebraicKTheory.ChernKernelHom.finite_ker_padicMap_of_injective_rationalMap`: finiteness and bounded exponent of integral and $p$-adic Chern kernels.
- `AlgebraicKTheory.primeToPKernelSubgroup`, `AlgebraicKTheory.padicKernelPrimarySubgroup`, `AlgebraicKTheory.chernKernel_one_tmul_padicInt_eq_zero_iff`, `AlgebraicKTheory.ChernKernelHom.injective_pPrimaryKerToPadicKer`, `AlgebraicKTheory.ChernKernelHom.ker_eq_primeToPKernel_of_ker_padicMap_eq_bot`, `AlgebraicKTheory.ChernKernelHom.kerSplittingEquiv`: Soulé's prime-to-$p$ annihilation and canonical torsion splitting of $\ker(ch_0)$.
- `AlgebraicKTheory.chernKernelIntCast`, `AlgebraicKTheory.chernKernelMixedZMod`, `AlgebraicKTheory.chernKernelZMod48`, `AlgebraicKTheory.chernKernelPrimePowTorsion`, `AlgebraicKTheory.chernKernelRankTwoCounterexample`, `AlgebraicKTheory.chernKernelInfiniteTorsionCounterexample`: concrete ground producers and sharpness counterexamples.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Quillen 1973](https://doi.org/10.1007/bfb0067056), *Finite generation of the groups Ki of rings of algebraic integers*; [Soulé 1979](https://doi.org/10.1007/bf01406843), *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*; [Weibel 2009](https://doi.org/10.1112/jtopol/jtp013), *The norm residue isomorphism theorem*


### Galois Descent, Shapiro Degree-Two Corestriction, and Cup-Product Projection Formulas

`PaperLib.NumberTheory.AlgebraicKTheory.TransferCupFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicKTheory/TransferCupFormula.lean) · 33 public theorems · 23 definitions · 1,426 lines

This module unifies subgroup restriction, normal-subgroup Galois conjugation, and coset-transversal corestriction on graded Tate-twisted group cohomology, and constructs degree-two Shapiro corestriction $\mathrm{cor}^2_T : H^2(H, R(k)) \to_R H^2(G, R(k))$ together with both Soulé--Dwyer--Friedlander Frobenius reciprocity projection formulas for $H^1 \times H^1 \to H^2$, following C. Soulé, *$K$-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*, Invent. Math. **55** (1979), 251--295, and W. G. Dwyer and E. M. Friedlander, *Algebraic and étale $K$-theory*, Trans. Amer. Math. Soc. **292** (1985), 247--280.

**Main declarations**

- **Character Congruence, Restriction Tower Functoriality, and Prime-to-$p$ Galois Descent**:
- `twistAct_congr_char`, `congrCharH1`, `congrCharH2`, and `congrCharH2_cupH1H1`: canonical $R$-linear cohomology equivalences along pointwise character equalities, intertwining the graded cup product `cupH1H1`.
- `twistedModuleOfTate`, `twistH1EquivFirstCohomology`, `resH1_tower_comp`, `conjActH1_resH1_eq`, `galoisInvariantTwistH1`, and `twistH1GaloisDescentEquiv`: contravariant subgroup-tower composition for $K \le H \le G$, conjugation invariance, and Soulé's prime-to-$p$ Galois descent isomorphism onto $G/H$-invariant classes.
- **Coset-Transversal Corestriction, Mackey Galois Norm, and Prime-to-$p$ Splitting**:
- `toFiniteCosetTransversal`, `linearActionOfTate`, and `twistH1EquivCohomologyH1`: canonical equivalence intertwining coset-transversal corestriction.
- `corH1_indep_transversal`, `resH1_corH1_eq_sum_conjActH1`, `twistH1SplittingEquivZModPow`, and `twistH1GaloisFixedEquivOfTransversal`: universal transversal independence, normal-subgroup Mackey conjugation sum, and prime-to-$p$ direct-sum splitting.
- **Degree-Two Restriction, Shapiro Corestriction, and Cup Projection Formulas**:
- `resTwoCocycle`, `resH2`, `resH2_cupH1H1`, `corTwoCocycle`, `corTwoCocycle_coboundaryOne`, `corH2`, and `corH2_resH2`: restriction and Shapiro coset-transversal corestriction on $H^2$ satisfying the index degree identity $\mathrm{cor}^2_T \circ \mathrm{res}^2 = |\iota| \cdot 1$.
- `corH2_cupH1H1_resH1_left` and `corH2_cupH1H1_resH1_right`: left and right Soulé--Dwyer--Friedlander projection formulas in $H^2(G, R(i + j))$.
- **Concrete $p = 3$ and $p = 5$ Cyclotomic Evaluations and Sharpness Counterexamples**:
- `concrete_projection_and_descent_mod9_mod25`, `normalBasis_not_mem_range_resH1`, `sharpness_corH2_cup_not_multiplicative_without_res`, and `sharpness_wild_index_resH1_not_injective`: explicit non-trivial $3$-adic and $5$-adic descent and projection witnesses, refutation of naive corestriction multiplicativity $\mathrm{cor}^2(x \cup y) \neq \mathrm{cor}^1(x) \cup \mathrm{cor}^1(y)$ outside $\mathrm{im}(\mathrm{res}^1)$, and failure of restriction injectivity when $p \mid [G : H]$.

**Sources**: [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Soulé 1979](https://doi.org/10.1007/bf01406843), *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*; [Dwyer & Friedlander 1985](https://doi.org/10.2307/2000179), *Algebraic and Etale K-Theory*; [Loday 1976](https://doi.org/10.24033/asens.1312), *K-théorie algébrique et représentations de groupes*


### Higher-Weight Twisted Hurwitz–Stickelberger Group-Ring Elements and $L$-Values

`PaperLib.NumberTheory.AlgebraicKTheory.TwistedHurwitzElement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicKTheory/TwistedHurwitzElement.lean) · 42 public theorems · 20 definitions · 1,158 lines

Building on `PaperLib.NumberTheory.AlgebraicKTheory.HurwitzBernoulliCongruence`, this module constructs higher-weight rational, $p$-adic, and global integral Stickelberger group-ring elements $\Theta_{m - 1}(f, \alpha, c)$ for finite abelian Galois extensions, proves their Euler-factor compatibility across conductor divisibility $f \mid f'$, establishes $p$-adic invertibility of higher Euler factors ($m \ge 2$), and develops finite-level Dirichlet character $L$-evaluations and parity vanishing:

- J. Coates and W. Sinnott (1974), *An analogue of Stickelberger's theorem for the higher K-groups*, *Inventiones Mathematicae* **24**, 149–161 (§1–§2).
- J. Neukirch, A. Schmidt, and K. Wingberg (2008), *Cohomology of Number Fields*, 2nd ed., Grundlehren der mathematischen Wissenschaften **323**, Springer, Ch. XI.

**Public declarations** (extracted from source; the module docstring lists none)

`AbelianArtinConductor`, `AbelianArtinConductor.complexConj`, `AbelianArtinConductor.complexConj_def`, `AbelianArtinConductor.complexConj_sq`, `cyclotomicArtinConductor`, `trivialArtinConductor`, `modFourQuadraticHom`, `quadraticModFourConductor`, `quadraticModFourConductor_complexConj_ne_one`, `mapCoeffRingHom`, `mapCoeffRingHom_single`, `mapCoeffRingHom_comp`, `mapCoeffRingHom_apply_coeff`, `rawStickelberger`, `rawStickelberger_def`, `regularizerFactor`, `regularizerFactor_def`, `twistedStickelbergerQ`, `twistedStickelbergerQ_def`, `twistedStickelbergerQ_eq_sum_regHurwitzDiff`, `mapDomain_rawStickelberger`, `mapDomain_twistedStickelbergerQ`, `twistedStickelbergerPadic`, `twistedStickelbergerPadic_def`, `coe_twistedStickelbergerPadic`, `mapModPow_twistedStickelbergerPadic_eq_twist_weight_one`, `twistedStickelbergerInt`, `mapCoeff_intCast_twistedStickelbergerInt`, `exists_int_groupRing_eq_twistedStickelbergerQ`, `mapCoeff_padicInt_twistedStickelbergerInt`, `eulerFactor`, `eulerFactor_def`, `rawStickelberger_mul_of_dvd`, `rawStickelberger_mul_prime_of_not_dvd`, `rawStickelberger_mul_prime`, `conductorEulerProduct`, `rawStickelberger_of_dvd`, `twistedStickelbergerQ_of_dvd`, `twistedStickelbergerPadic_mul_prime_pow`, `isUnit_one_sub_prime_pow_single_padicInt` …

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Coates & Sinnott 1974](https://doi.org/10.1007/bf01404303), *An analogue of Stickelberger's theorem for the higher K-groups*; [Deligne & Ribet 1980](https://doi.org/10.1007/bf01453237), *Values of abelian L-functions at negative integers over totally real fields*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*


### Unimodular Poset Acyclicity, Bass Stable Rank, and Stabilization Collapse

`PaperLib.NumberTheory.AlgebraicKTheory.UnimodularPosetAcyclicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlgebraicKTheory/UnimodularPosetAcyclicity.lean) · 52 public theorems · 41 definitions · 1,430 lines

This file develops Bass stable rank for commutative rings and Dedekind domains, split unimodular frames, the simplicial chain complex of partial unimodular frames, elementary transvection transitivity, link suspension isomorphisms, and stabilization coinvariant collapse following Bass (1964), van der Kallen (1980), and Knudson (2001).

**Public declarations** (extracted from source; the module docstring lists none)

`IsUnimodularRow`, `isUnimodularRow_iff_ideal_span_eq_top`, `isUnimodularRow_iff_span_top`, `isUnimodularRow_piSingle`, `stdBasisZero`, `isUnimodularRow_stdBasisZero`, `isUnimodularRow_mulVec_iff`, `not_isUnimodularRow_zero`, `isUnimodularRow_int_three_seven`, `HasBassStableRankAtMost`, `HasBassStableRankAtMost.mono`, `hasBassStableRankAtMost_one_of_field`, `hasBassStableRankAtMost_dedekind`, `hasBassStableRankAtMost_euclidean`, `hasBassStableRankAtMost_int_two`, `hasBassStableRankAtMost_gaussInt`, `hasBassStableRankAtMost_intRing`, `not_hasBassStableRankAtMost_int_one`, `SplitUnimodularFrame`, `SplitUnimodularFrame.ext`, `IsBiorthogonalFrame`, `frameSynthesisMap`, `frameAnalysisMap`, `frameAnalysis_comp_synthesis`, `frameComplementProjection`, `frameComplementProjection_idempotent`, `rank_le_of_isBiorthogonalFrame`, `groundSplitFrameAlpha`, `groundSplitFrameBeta`, `isBiorthogonal_groundFrameAlpha`, `isBiorthogonal_groundFrameBeta`, `IsUnimodularFrame`, `isUnimodularFrame_groundAlphaVectors`, `rank_le_of_isUnimodularFrame`, `glActFrame`, `IsUnimodularFrame.glAct`, `SplitUnimodularFrame.faceDelete`, `IsBiorthogonalFrame.faceDelete`, `faceDelete_faceDelete_of_lt`, `ValidFrame` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Unimodular Poset Acyclicity, Bass Stable Rank, and Stabilization Collapse. (52 declarations; Quillen 1972; Garland 1971)

**Sources**: [Fröhlich & Taylor 1991](https://doi.org/10.1017/cbo9781139172165), *Algebraic Number Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Quillen 1972](https://doi.org/10.2307/1970825), *On the Cohomology and K-Theory of the General Linear Groups Over a Finite Field*; [Garland 1971](https://doi.org/10.2307/1970769), *A Finiteness Theorem for K2 of a Number Field*


