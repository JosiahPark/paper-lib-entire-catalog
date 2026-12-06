# Cyclotomic Soule Norm Descent

Area `PaperLib.NumberTheory.CyclotomicSouleNormDescent` of DeepMind's PaperLib: 5 modules, 238 public theorems, 66 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CircularUnitDistribution` | 52 | Circular Unit Distribution Relations and Norm Compatibility |
| `CyclotomicGaloisDescent` | 52 | Cyclotomic Galois Descent, Parity, Teichmüller Projectors, and Strict Nonvanishing |
| `KummerLogDerivative` | 53 | Kummer–Coates–Wiles Logarithmic Derivatives and Non-$p$-th-Power Cyclotomic Units |
| `SouleNormClasses` | 38 | Norm-Compatible Soulé Classes in Continuous $p$-adic Galois Cohomology |
| `TateTwistCohomology` | 43 | Tate-Twisted Continuous Galois Cohomology and Projection Formulas |

### Circular Unit Distribution Relations and Norm Compatibility

`PaperLib.NumberTheory.CyclotomicSouleNormDescent.CircularUnitDistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CyclotomicSouleNormDescent/CircularUnitDistribution.lean) · 52 public theorems · 6 definitions · 1,445 lines

This module develops distribution identities, exact norm-compatibility theorems, and $S_p$-unit / global-unit membership results for circular (cyclotomic) units in cyclotomic towers over general fields and over `ℚ`, proven exclusively under standard Lean axioms.

**Main Results**

- **Root-of-unity & Kubert distribution**: `prod_one_sub_mul_eq_one_sub_pow`, `prod_one_sub_pow_add_eq_one_sub_pow`, `prod_one_sub_zpow_add_eq_one_sub_zpow`, and conjugation-parity identities `one_sub_zpow_neg_eq`, `one_sub_unit_zpow_neg_eq`, `one_sub_inv_pow_eq`.
- **Exact radical norm compatibility**: `algebra_norm_of_minpoly_X_pow_sub`, `algebra_norm_one_sub_of_minpoly_X_pow_sub`, `algebra_norm_one_sub_pow_of_minpoly_X_pow_sub`, and `algebra_norm_one_sub_zpow_of_minpoly_X_pow_sub` for all `0 < p` (both odd primes and `p = 2`), together with the Euler-factor identity `algebra_norm_one_sub_mul_of_minpoly_geom_sum`.
- **Cyclotomic towers**: `intermediateFieldNorm`, `norm_one_sub_cyclotomicTower`, the unconditional `ℚ`-tower compatibility `norm_one_sub_rat_cyclotomicTower`, and the `n = 1 → 0` Euler-factor step `norm_one_sub_rat_cyclotomic_eulerStep`.
- **Unit membership**: `one_sub_pow_dvd_prime`, `circularSpUnit`, `circularFieldUnit`, `circularQuotientUnit`, and `isUnit_one_sub_pow_of_composite` / `circularGlobalUnit` in `NumberField.RingOfIntegers K` and `Localization.Away (p : 𝓞 K)`.
- **Symmetrized real cyclotomic units**: `realCyclotomicUnit` and its conjugation invariance, square relation, and exact tower norm compatibility.
- **Concrete witnesses**: Non-vacuity witnesses for `p = 5`, `p = 7`, `p = 2`, and composite conductor `N = 15 = 3 · 5`.

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Sinnott 1978](https://doi.org/10.2307/1970932), *On the Stickelberger Ideal and the Circular Units of a Cyclotomic Field*; [Sinnott 1980](https://doi.org/10.1007/bf01389158), *On the Stickelberger ideal and the circular units of an abelian field*


### Cyclotomic Galois Descent, Parity, Teichmüller Projectors, and Strict Nonvanishing

`PaperLib.NumberTheory.CyclotomicSouleNormDescent.CyclotomicGaloisDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CyclotomicSouleNormDescent/CyclotomicGaloisDescent.lean) · 52 public theorems · 16 definitions · 1,460 lines

This module establishes the Galois-equivariant descent theory for Soulé's inverse-limit cohomology classes over cyclotomic $\mathbb{Z}_p$-towers:

- **Cohomology conjugation and Galois equivariance**: inner automorphisms act trivially on $H^1(G, M)$ (`conjH1_eq_id`), corestriction is conjugation-invariant (`explicitCor1_conjH1Subgroup`), restriction-of-corestriction satisfies the Mackey formula for open normal subgroups (`explicitRes1_explicitCor1`), and Soulé classes transform by $\chi_{\mathrm{cyc}}^{1 - i}$ (`souleClassLevel_galoisAct`, `souleElement_galoisAct`).
- **Complex conjugation parity**: existence of complex conjugation over $\mathbb{Q}$ (`exists_complexConj_rat`), even-weight vanishing for conjugation-invariant unit systems (`souleElement_eq_zero_of_even_of_complexConj_fixed`), and odd-weight invariance.
- **Teichmüller eigenspace projectors**: idempotent, mutually orthogonal linear projectors `teichmullerProj` summing to the identity for any faithful character of a finite group over an integral domain in which the group order is invertible.
- **Norm-compatible cyclotomic unit systems and unconditional nonvanishing over $\mathbb{Q}$**: construction of `cyclotomicOneSubUnitSystem` and `realCyclotomicUnitSystem`, exact level-$1$ restriction-of-corestriction formulas, vanishing of $H^0(G_{\mathbb{Q}}, (\mathbb{Z}/p\mathbb{Z})(i))$ for odd $p$ and odd $i$, and unconditional strict nonvanishing / infinite $\mathbb{Z}_p$-order both when $(p - 1) \mid (i - 1)$ and when $B_k / k \not\equiv 0 \pmod{p}$ for even $2 \le k \le p - 3$ with $k \equiv 1 - i \pmod{p - 1}$.

**Public declarations** (extracted from source; the module docstring lists none)

`smulAddMonoidHom`, `smulAddMonoidHom_apply`, `conjContinuousMonoidHom`, `conjContinuousMonoidHom_apply`, `continuous_smulAddMonoidHom`, `conjH1`, `conjH1_eq_id`, `conjSubgroupContinuousMonoidHom`, `coe_conjSubgroupContinuousMonoidHom`, `smulAddMonoidHom_conjSubgroup_equiv`, `conjH1Subgroup`, `conjH1Subgroup_def`, `explicitCor1_conjH1Subgroup`, `explicitRes1_explicitCor1`, `cyclotomicLayerAut`, `coe_cyclotomicLayerAut`, `cyclotomicLayerAut_one`, `cyclotomicLayerAut_mul`, `cyclotomicLayerNormUnits_map_cyclotomicLayerAut`, `galoisActUnitSystem`, `galoisActUnitSystem_unit`, `conjH1Subgroup_kummerTateClass`, `conjH1Subgroup_kummerTwistClass`, `souleClassLevel_galoisAct`, `souleElement_galoisAct`, `exists_complexConj_rat`, `souleElement_complexConj`, `souleElement_eq_zero_of_even_of_complexConj_fixed`, `souleElement_complexConj_of_odd`, `teichmullerProj`, `teichmullerProj_apply`, `teichmullerProj_smul`, `teichmullerProj_comp_self`, `teichmullerProj_comp_of_ne`, `sum_teichmullerProj_eq_id`, `cyclotomicOneSubUnit`, `coe_cyclotomicOneSubUnit`, `cyclotomicOneSubUnitSystem`, `cyclotomicOneSubUnitSystem_unit`, `realCyclotomicLayerUnit` …

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Soulé 1981](https://doi.org/10.1007/bfb0089530), *On higher p-adic regulators*; [Mazur & Wiles 1984](https://doi.org/10.1007/bf01388599), *Class fields of abelian extensions of Q*


### Kummer–Coates–Wiles Logarithmic Derivatives and Non-$p$-th-Power Cyclotomic Units

`PaperLib.NumberTheory.CyclotomicSouleNormDescent.KummerLogDerivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CyclotomicSouleNormDescent/KummerLogDerivative.lean) · 53 public theorems · 15 definitions · 1,487 lines

Flags: 2 formalization caveats

This module constructs the mod-$p$ reduction homomorphism from $\mathcal{O}_{\mathbb{Q}(\mu_p)}$ to $\mathbb{F}_p[T]/(T^{p-1})$, the Kummer / Coates–Wiles logarithmic derivative homomorphisms $\varphi_k$ ($1 \le k \le p - 2$), their exact Bernoulli evaluation on circular quotient units and Teichmüller-projected global cyclotomic units, the unconditional non-$p$-th-power theorem whenever $p \nmid B_k/k$, and the interpolation formula for the Kubota–Leopoldt $p$-adic $L$-function `PadicComplex.padicLFunction` at even negative integers. All results are proven exclusively under standard Lean axioms.

**Main Results**

- **Mod-$p$ cyclotomic reduction**: `TruncPoly`, `cyclotomicModPRed`, `truncPoly_pow_prime_eq_const`, and `cyclotomicModPRed_eq_const_of_isPowPrime`.
- **Kummer logarithmic derivatives**: `logDerivOp`, `kummerLogDeriv`, `kummerLogDerivHom`, `kummerLogDeriv_const`, and `kummerLogDeriv_cyclotomicModPRed_eq_zero_of_isPowPrime`.
- **Exact Bernoulli evaluation & non-$p$-th-power theorems**: `bernoulliDivModP`, `kummerLogDeriv_circularQuotientUnit`, `teichmullerCyclotomicUnit`, `kummerLogDeriv_teichmullerCyclotomicUnit`, `teichmullerCyclotomicUnit_not_pow_p`, and `prod_one_sub_pow_teichmuller_not_pow_p`.
- **$p$-adic $L$-function bridge & witnesses**: `padicLFunction_teichmullerPow_one_sub_even`, `witness_bernoulliDivModP_p5_k2`, and `witness_bernoulliDivModP_p7_k4`.

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Lang 1978](https://doi.org/10.1007/978-1-4612-9945-5), *Cyclotomic Fields*; [Coates & Wiles 1977](https://doi.org/10.1007/bf01402975), *On the conjecture of Birch and Swinnerton-Dyer*; [Washington 1982](https://doi.org/10.1007/978-1-4684-0133-2), *Introduction to Cyclotomic Fields*


### Norm-Compatible Soulé Classes in Continuous $p$-adic Galois Cohomology

`PaperLib.NumberTheory.CyclotomicSouleNormDescent.SouleNormClasses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CyclotomicSouleNormDescent/SouleNormClasses.lean) · 38 public theorems · 18 definitions · 1,241 lines

This module constructs Soulé's twisting-and-corestriction classes in $H^1_{\mathrm{cont}}(G_K, \mathbb{Z}_p(i))$ from norm-compatible systems of units in the cyclotomic $\mathbb{Z}_p$-tower and proves their exact inverse-system compatibility.

**Main Results**

- **Compatible root towers and cyclotomic layers**: `CyclotomicRootTower`, `CyclotomicRootTower.exists`, `cyclotomicLayer`, `cyclotomicFixingSubgroup`, `tateTwistGen`, and `kummerCoeffToTateTwistOne`.
- **Norm-compatible unit systems and Soulé elements**: `NormCompatibleUnitTower`, `kummerTateClass`, `kummerTwistClass`, `souleClassLevel`, the exact inverse-system compatibility theorem `reduce_souleClassLevel_succ`, the assembled inverse-limit element `souleElement`, and the concrete witness `witness_souleNormClasses_rat_p5`.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Soulé 1981](https://doi.org/10.1007/bfb0089530), *On higher p-adic regulators*; [Sinnott 1980](https://doi.org/10.1007/bf01389158), *On the Stickelberger ideal and the circular units of an abelian field*


### Tate-Twisted Continuous Galois Cohomology and Projection Formulas

`PaperLib.NumberTheory.CyclotomicSouleNormDescent.TateTwistCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CyclotomicSouleNormDescent/TateTwistCohomology.lean) · 43 public theorems · 11 definitions · 608 lines

This module develops the general cohomological foundations used in Soulé's construction of norm-compatible $p$-adic cohomology classes:

- **Projection formulas in degree $(1, 0)$**: `smul_subgroupInclusion_eq`, `explicitCor1_explicitCoeff1`, `explicitCor1Le_explicitCoeff1`, `explicitCor1_explicitCup10_explicitRes0`, and `explicitCor1Le_explicitCup10_explicitRes0Le`.
- **Tate-twisted coefficients and pairings**: `absCyclotomicChar`, `tateTwistChar`, `TateTwist`, `tateTwistPairing`, and `tateTwistPairingOneSub`.
- **Continuous $p$-adic inverse-limit cohomology**: `ContinuousH1ZpTwist`, its `AddCommGroup` and `Module ℤ_[p]` structures, `ContinuousH1ZpTwist.ofStepCompat`, and $\mathbb{Z}_p$-torsion-freeness under vanishing of $H^0$ modulo $p$ (`noZeroSMulDivisors_continuousH1ZpTwist_of_subsingleton_H0`).
- **Unramified cohomology outside a set of places**: `unramifiedH1Outside`, `unramifiedH1Outside_mono`, `explicitCoeff1_mem_unramifiedH1Outside`, and `explicitCup10_mem_unramifiedH1Outside`.

**Public declarations** (extracted from source; the module docstring lists none)

`restrictDistribMulActionHom`, `restrictDistribMulActionHom_apply`, `restrictSubgroupDistribMulActionHom`, `restrictSubgroupDistribMulActionHom_apply`, `smul_subgroupInclusion_eq`, `continuous_restrictDistribMulActionHom`, `continuous_restrictSubgroupDistribMulActionHom`, `explicitCoeff1_congr`, `explicitCor1_explicitCoeff1`, `explicitCoeff1_explicitMap1_comm`, `smul_subgroupOf_eq`, `explicitCor1Le_eq_explicitCor1_explicitMap1`, `explicitCor1Le_explicitCoeff1`, `explicitCor1_explicitCup10_explicitRes0`, `explicitCor1Le_explicitCup10_explicitRes0Le`, `absCyclotomicChar`, `absCyclotomicChar_apply`, `tateTwistChar`, `tateTwistChar_apply`, `tateTwistChar_one`, `TateTwist`, `tateTwistPairing`, `val_tateTwistPairing`, `continuous_tateTwistPairing`, `tateTwistPairing_smul`, `reduce_tateTwistPairing`, `tateTwistPairingOneSub`, `val_tateTwistPairingOneSub`, `continuous_tateTwistPairingOneSub`, `tateTwistPairingOneSub_smul`, `reduce_tateTwistPairingOneSub`, `ContinuousH1ZpTwist`, `ext`, `level_zero`, `level_add`, `level_neg`, `level_sub`, `level_nsmul`, `level_zsmul`, `level_smul` …

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Soulé 1981](https://doi.org/10.1007/bfb0089530), *On higher p-adic regulators*; [Mazur & Wiles 1984](https://doi.org/10.1007/bf01388599), *Class fields of abelian extensions of Q*


