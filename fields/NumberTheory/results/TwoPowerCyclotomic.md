# Two Power Cyclotomic

Area `PaperLib.NumberTheory.TwoPowerCyclotomic` of DeepMind's PaperLib: 9 modules, 408 public theorems, 94 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 71 | Two-Power Cyclotomic Fields, Maximal Real Subfields, and Mod-2 Quotients |
| `CircularUnits` | 41 | Circular Units of Two-Power Cyclotomic Fields |
| `DedekindRegulator` | 11 | Dedekind Group Determinant and Two-Power Dirichlet `L`-Value Logarithm Sums |
| `GroupRingUnit` | 32 | Normalized Group-Ring Units, Small Cyclic `2`-Group Units, and `2`-Adic Subgroup Descent |
| `LocalUnits` | 34 | Kummer Unit Decomposition and Aleev's Local Unit Homomorphism for `2`-Power Cyclotomic Fields |
| `MaximalRealBasis` | 46 | Integral Bases and Nilpotent Mod-2 Ideal of the Maximal Real Two-Power Cyclotomic Subfield |
| `Sequences` | 132 | Cyclotomic Sequences in Two-Power Maximal Real Rings of Integers |
| `SinnottIndex` | 25 | Real Cyclotomic Units, Sinnott's Class Number Formula, and Weber's Conjecture |
| `SmallClassNumber` | 16 | Small-Level Class Numbers and Cyclotomic Unit Generation for Two-Power Fields |

### Two-Power Cyclotomic Fields, Maximal Real Subfields, and Mod-2 Quotients

`PaperLib.NumberTheory.TwoPowerCyclotomic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/TwoPowerCyclotomic/Basic.lean) · 71 public theorems · 17 definitions · 995 lines

For `n : ℕ`, let `K = CyclotomicField (2 ^ n) ℚ` with canonical primitive `2 ^ n`-th root of unity `α_n = twoPowZeta n`, and let `K⁺ = realCyclotomicFieldTwoPow n` be the fixed field of complex conjugation `α_n ↦ α_n⁻¹`. This module develops the foundational algebraic, Galois-theoretic, trace, mod-`2` quotient, and `2`-adic unit-group infrastructure for `K` and `K⁺`:

1. **Primitive `2 ^ n`-th roots and canonical complex embedding**: defines `twoPowZeta`, `twoPowZetaInt`, `twoPowZetaUnit`, and `twoPowComplexEmbedding`, and evaluates half-, quarter-, and eighth-period powers (`-1`, `I`, and `(√2 / 2) * (1 + I)`).
2. **Galois group, integral power basis, and trace formulas**: establishes `finrank_twoPowCyclotomic`, `card_gal_twoPowCyclotomic`, `twoPowIntegralPowerBasis`, and the exact field-trace formulas `trace_twoPowZeta_inv_pow` and `trace_mul_twoPowZeta_inv_pow`.
3. **Maximal real subfield `K⁺`**: defines `twoPowComplexConj` and `realCyclotomicFieldTwoPow`, equips `K⁺` with `NumberField`, `IsTotallyReal`, and `IsAbelianGalois ℚ` instances, computes its degree, infinite places, unit rank, and torsion order, and constructs `realRingOfIntegersMapTwoPow` and `realTwoPowEmbedding`.
4. **Mod-`2` quotient rings**: defines `twoPowFullModTwo`, `twoPowModTwo`, `twoPowFullModTwoMk`, `twoPowModTwoMk`, and `twoPowModTwoIncl`, proves `CharP _ 2` and injectivity of `twoPowModTwoIncl`, and proves the integral power-basis parity criteria `twoPowFullModTwoMk_eq_zero_iff` and `twoPowFullModTwoMk_eq_one_iff`.
5. **Gauss's `3`-power generator decomposition of `(ℤ / 2^n ℤ)ˣ`**: defines `unitThreeTwoPow`, proves `orderOf_unitThreeTwoPow` (`= 2 ^ (n - 2)` for `3 ≤ n`) and `neg_one_notMem_zpowers_unitThreeTwoPow`, and constructs `unitsTwoPowEquivThree`.
6. **Concrete `[Nontrivial]` witnesses**: separates `K⁺` inside `K` for `n ≥ 2`, evaluates `α_3 + α_3⁻¹` to `√2` in `ℝ`, exhibits nontrivial elements of `twoPowFullModTwo n`, and relates `unitThreeTwoPow 4` to `TauCeti.ZMod.unitsTwoPowEquiv` on `(ZMod 16)ˣ`.

**Main declarations**

- `NumberField.TwoPowerCyclotomic.twoPowZeta`, `NumberField.TwoPowerCyclotomic.twoPowZeta_spec`, `NumberField.TwoPowerCyclotomic.twoPowZetaInt`, `NumberField.TwoPowerCyclotomic.twoPowZetaUnit`, `NumberField.TwoPowerCyclotomic.twoPowComplexEmbedding`, `NumberField.TwoPowerCyclotomic.twoPowZeta_pow_half`, `NumberField.TwoPowerCyclotomic.twoPowComplexEmbedding_zeta_pow_quarter`, `NumberField.TwoPowerCyclotomic.twoPowComplexEmbedding_zeta_pow_eighth`.
- `NumberField.TwoPowerCyclotomic.finrank_twoPowCyclotomic`, `NumberField.TwoPowerCyclotomic.finrank_twoPowCyclotomic_zero`, `NumberField.TwoPowerCyclotomic.card_gal_twoPowCyclotomic`, `NumberField.TwoPowerCyclotomic.gal_twoPowZeta_eq`, `NumberField.TwoPowerCyclotomic.twoPowComplexEmbedding_gal_zeta`, `NumberField.TwoPowerCyclotomic.twoPowIntegralPowerBasis`, `NumberField.TwoPowerCyclotomic.trace_twoPowZeta_inv_pow`, `NumberField.TwoPowerCyclotomic.trace_mul_twoPowZeta_inv_pow`.
- `NumberField.TwoPowerCyclotomic.twoPowComplexConj`, `NumberField.TwoPowerCyclotomic.realCyclotomicFieldTwoPow`, `NumberField.TwoPowerCyclotomic.finrank_over_realCyclotomicFieldTwoPow`, `NumberField.TwoPowerCyclotomic.finrank_realCyclotomicFieldTwoPow`, `NumberField.TwoPowerCyclotomic.nrRealPlaces_realCyclotomicFieldTwoPow`, `NumberField.TwoPowerCyclotomic.nrComplexPlaces_realCyclotomicFieldTwoPow`, `NumberField.TwoPowerCyclotomic.rank_units_realCyclotomicFieldTwoPow`, `NumberField.TwoPowerCyclotomic.torsionOrder_realCyclotomicFieldTwoPow`, `NumberField.TwoPowerCyclotomic.realRingOfIntegersMapTwoPow`, `NumberField.TwoPowerCyclotomic.realTwoPowEmbedding`.
- `NumberField.TwoPowerCyclotomic.twoPowFullModTwo`, `NumberField.TwoPowerCyclotomic.twoPowModTwo`, `NumberField.TwoPowerCyclotomic.twoPowFullModTwoMk`, `NumberField.TwoPowerCyclotomic.twoPowModTwoMk`, `NumberField.TwoPowerCyclotomic.twoPowModTwoIncl`, `NumberField.TwoPowerCyclotomic.twoPowModTwoIncl_injective`, `NumberField.TwoPowerCyclotomic.twoPowFullModTwoMk_eq_zero_iff`, `NumberField.TwoPowerCyclotomic.twoPowFullModTwoMk_eq_one_iff`.
- `NumberField.TwoPowerCyclotomic.unitThreeTwoPow`, `NumberField.TwoPowerCyclotomic.orderOf_unitThreeTwoPow`, `NumberField.TwoPowerCyclotomic.neg_one_notMem_zpowers_unitThreeTwoPow`, `NumberField.TwoPowerCyclotomic.unitsTwoPowEquivThree`.
- `NumberField.TwoPowerCyclotomic.twoPowZeta_notMem_realCyclotomicFieldTwoPow`, `NumberField.TwoPowerCyclotomic.exists_realCyclotomicFieldTwoPow_three_eq_sqrt_two`, `NumberField.TwoPowerCyclotomic.twoPowFullModTwo_one_ne_zero`, `NumberField.TwoPowerCyclotomic.twoPowFullModTwoMk_zetaInt_ne_zero_and_ne_one`, `NumberField.TwoPowerCyclotomic.unitsTwoPowEquiv_unitThreeTwoPow_four`.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Gauss 1986](https://doi.org/10.1007/978-1-4939-7560-0), *Disquisitiones Arithmeticae*


### Circular Units of Two-Power Cyclotomic Fields

`PaperLib.NumberTheory.TwoPowerCyclotomic.CircularUnits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/TwoPowerCyclotomic/CircularUnits.lean) · 41 public theorems · 17 definitions · 1,107 lines

Develops the circular difference subgroup `P(α_n)` and circular unit group `K(α_n)` in `CyclotomicField (2 ^ n) ℚ` and `K⁺ = realCyclotomicFieldTwoPow n`, constructs canonical generators `β_l` and `d_{2l+1}(n)` in `(𝓞 K)ˣ` and `(𝓞 K⁺)ˣ`, identifies `realCyclotomicUnitSubgroup n` (`C_n⁺`) with `⟨-1⟩ ⊔ D(n)`, and proves unconditionally for all `3 ≤ n` (via `SinnottIndex.lean` and Dirichlet's unit theorem) the multiplicative independence of `{d_{2l+1}(n)}` and the direct-product decompositions `K(α_n) ≃* ⟨α_n⟩ × D(n)` and `C_n⁺ ≃* ⟨-1⟩ × D(n)`.

**Main declarations**

- `twoPowCircularDiffSubgroup`, `twoPowCircularUnitSubgroup`, `mem_twoPowCircularUnitSubgroup_iff`, `twoPowZetaUnit_mem_twoPowCircularUnitSubgroup`, `twoPowCircularDiffSubgroup_eq_*`, `exists_eq_pow_mul_threePowProd_of_mem`, `norm_one_sub_twoPowZeta_pow_odd`, `zpow_mul_threePowProd_mem_twoPowCircularUnitSubgroup_iff`.
- `twoPowDUnit`, `val_twoPowDUnit`, `twoPowBetaUnit`, `twoPowBetaUnit_eq_zeta_mul_dUnit`, `prod_twoPowBetaUnit_eq_one`, `twoPowCircularUnitSubgroup_eq_zpowers_sup_beta`, `twoPowCircularUnitSubgroup_eq_zpowers_sup_betaPunctured`.
- `circularDIdx`, `twoPowDOddUnit`, `realCircularDSubgroup`, `circularDRealUnitHom`, `range_circularDRealUnitHom`, `twoPowCircularUnitSubgroup_eq_zpowers_sup_map_realCircularDSubgroup`, `realCyclotomicUnitSubgroup_eq_zpowers_sup_realCircularDSubgroup`.
- `circularDRealUnitHom_injective`, `disjoint_zpowers_neg_one_realCircularDSubgroup`, `disjoint_zpowers_twoPowZetaUnit_map_realCircularDSubgroup`, `realCircularDMulEquiv`, `twoPowCircularUnitMulEquiv`, `realCyclotomicUnitMulEquiv`, `realCircularDSubgroup_pow_relIndex`.
- `realCircularESubgroup`, `mem_realCircularESubgroup_iff`.

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Lang 1990](https://doi.org/10.1007/978-1-4612-0987-4), *Cyclotomic Fields I and II*; [Sinnott 1978](https://doi.org/10.2307/1970932), *On the Stickelberger Ideal and the Circular Units of a Cyclotomic Field*; [Sinnott 1980](https://doi.org/10.1007/bf01389158), *On the Stickelberger ideal and the circular units of an abelian field*


### Dedekind Group Determinant and Two-Power Dirichlet `L`-Value Logarithm Sums

`PaperLib.NumberTheory.TwoPowerCyclotomic.DedekindRegulator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/TwoPowerCyclotomic/DedekindRegulator.lean) · 11 public theorems · 2 definitions · 794 lines

This module establishes the analytic-algebraic regulator identities underlying Sinnott's circular unit index formula in `2`-power cyclotomic extensions:

1. **Dedekind group determinant for unit regulators** (`Matrix.norm_det_dedekind_matrix`): for any finite commutative group `G` and `f : G → ℝ`, the matrix with `1`-row all `1`'s and `τ ≠ 1` row `f (τ * σ) - f σ` has determinant norm `|G| * ∏_{χ ≠ 1} ‖∑_{σ ∈ G} χ(σ) f(σ)‖`.
2. **Primitive even Dirichlet `L(1, ψ)` logarithm formula**: for any primitive even nontrivial Dirichlet character `ψ` modulo `N ≥ 1`, `‖gaussSum ψ ZMod.stdAddChar‖ = √N` and `gaussSum ψ⁻¹ ZMod.stdAddChar * LFunction ψ 1` equals the negative cyclotomic logarithm sum over `(ZMod N)ˣ` (`DirichletCharacter.gaussSum_mul_LFunction_one_of_even_isPrimitive`, `DirichletCharacter.norm_LFunction_one_of_even_isPrimitive`).
3. **Two-power conductor classification, cyclotomic coset reduction, and nonvanishing**: every even nontrivial character `ψ` modulo `2 ^ n` has conductor `2 ^ m` with `3 ≤ m ≤ n` (`DirichletCharacter.conductor_twoPow_even_ne_one`); summing `log ‖1 - ζ_r^k z‖` over `r`-th roots of unity (`Complex.prod_one_sub_exp_shift`, `Real.sum_log_norm_one_sub_exp_shift`) reduces the `(ZMod (2 ^ n))ˣ` logarithm sum of `ψ` to the primitive `(ZMod ψ.conductor)ˣ` logarithm sum (`DirichletCharacter.sum_log_norm_twoPow_eq_primitive`), yielding its exact norm `√ψ.conductor * ‖LFunction ψ 1‖` (`DirichletCharacter.norm_sum_log_norm_twoPow`) and nonvanishing (`DirichletCharacter.sum_log_norm_twoPow_ne_zero`).

**Main declarations**

- `Matrix.norm_det_dedekind_matrix`: Dedekind group determinant identity for finite abelian groups.
- `DirichletCharacter.norm_gaussSum_eq_sqrt_of_isPrimitive`, `DirichletCharacter.gaussSum_mul_LFunction_one_of_even_isPrimitive`, `DirichletCharacter.norm_LFunction_one_of_even_isPrimitive`: Gauss-sum norm and explicit cyclotomic logarithm formula for `L(1, ψ)` of primitive even nontrivial Dirichlet characters.
- `Complex.prod_one_sub_exp_shift`, `Real.sum_log_norm_one_sub_exp_shift`: root-of-unity shift factorization of `1 - z ^ r` and its logarithmic norm sum.
- `DirichletCharacter.conductor_twoPow_even_ne_one`, `DirichletCharacter.sum_log_norm_twoPow_eq_primitive`, `DirichletCharacter.norm_sum_log_norm_twoPow`, `DirichletCharacter.sum_log_norm_twoPow_ne_zero`: `2`-power conductor lower bound, coset reduction to `ψ.primitiveCharacter`, exact norm formula, and nonvanishing at `s = 1`.

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Sinnott 1978](https://doi.org/10.2307/1970932), *On the Stickelberger Ideal and the Circular Units of a Cyclotomic Field*; [Formanek & Sibley 1991](https://doi.org/10.1090/s0002-9939-1991-1062831-1), *The Group Determinant Determines the Group*; [Johnson 1991](https://doi.org/10.1017/s0305004100069760), *On the group determinant*


### Normalized Group-Ring Units, Small Cyclic `2`-Group Units, and `2`-Adic Subgroup Descent

`PaperLib.NumberTheory.TwoPowerCyclotomic.GroupRingUnit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/TwoPowerCyclotomic/GroupRingUnit.lean) · 32 public theorems · 10 definitions · 793 lines

This module develops foundational algebra for unit groups of integral group rings and finitely generated torsion-free subgroups of commutative groups:

1. **Normalized units of monoid algebras**: `MonoidAlgebra.normalizedUnits R G` is the kernel of the augmentation homomorphism on `(MonoidAlgebra R G)ˣ`, splitting over `ℤ` for any group `G` as `(MonoidAlgebra ℤ G)ˣ ≃* ℤˣ × normalizedUnits ℤ G` (`MonoidAlgebra.unitsEquivNormalizedUnits`).
2. **Triviality of units in `ℤ[C_m]` for `m ∈ {1, 2, 4}`**: every unit of `MonoidAlgebra ℤ (Multiplicative (ZMod m))` for `m ∈ {1, 2, 4}` is a signed group element `single g ε` with `ε ∈ {1, -1}`, proved via character evaluations and Parseval's identity over `ℤ` and `ℤ[i]`, so `normalizedUnits ℤ (Multiplicative (ZMod m))` consists strictly of the canonical group elements.
3. **`2`-adic square-root subgroup descent**: for subgroups `F ≤ E ≤ D` of a commutative group `G` such that `D / F` is killed by `2 ^ m`, `Subgroup.sqrtSubgroup D F ⊓ E = F` forces `E = F` (`Subgroup.eq_of_sqrtSubgroup_inf_eq`).
4. **Finite internal direct products of infinite cyclic subgroups**: evaluation of integer exponent tuples `Subgroup.evalPiZPow g : (ι → Multiplicative ℤ) →* G`, its range `⨆ i, zpowers (g i)`, the direct-product isomorphism `Subgroup.mulEquivPiZPowOfInjective`, lattice independence `Subgroup.iSupIndep_zpowers_of_injective_evalPiZPow`, pushforward transport, and the exact `k`-th power relative index `k ^ Fintype.card ι` (`Subgroup.index_powSubgroup_of_injective_evalPiZPow`).

**Main declarations**

- `MonoidAlgebra.normalizedUnits`, `MonoidAlgebra.mem_normalizedUnits_iff`, `MonoidAlgebra.of_mem_normalizedUnits`, `MonoidAlgebra.neg_one_notMem_normalizedUnits`, `MonoidAlgebra.unitsEquivNormalizedUnits`: normalized group-ring units and integral unit splitting.
- `MonoidAlgebra.isUnit_monoidAlgebra_int_zmod_one_iff`, `MonoidAlgebra.isUnit_monoidAlgebra_int_zmod_two_iff`, `MonoidAlgebra.isUnit_monoidAlgebra_int_zmod_four_iff`, `MonoidAlgebra.normalizedUnits_int_zmod_one_eq`, `MonoidAlgebra.normalizedUnits_int_zmod_two_eq`, `MonoidAlgebra.normalizedUnits_int_zmod_four_eq`: unit classifications for `ℤ[C_1]`, `ℤ[C_2]`, and `ℤ[C_4]`.
- `Subgroup.sqrtSubgroup`, `Subgroup.mem_sqrtSubgroup_iff`, `Subgroup.eq_of_sqrtSubgroup_inf_eq`: `2`-adic square-root subgroup and descent criterion.
- `Subgroup.evalPiZPow`, `Subgroup.mulEquivPiZPowOfInjective`, `Subgroup.iSupIndep_zpowers_of_injective_evalPiZPow`, `Subgroup.evalPiZPow_comp_injective`, `Subgroup.map_iSup_zpowers`, `Subgroup.index_powSubgroup_of_injective_evalPiZPow`: finite products of infinite cyclic subgroups and power-subgroup index formula.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Higman 1940](https://doi.org/10.1112/plms/s2-46.1.231), *The Units of Group-Rings*; [Cliff, Sehgal & Weiss 1981](https://doi.org/10.1016/0021-8693(81)90353-7), *Units of integral group rings of metabelian groups*; [Jespers, Parmenter & Sehgal 1996](https://doi.org/10.1090/s0002-9939-96-03398-9), *Central units of integral group rings of nilpotent groups*


### Kummer Unit Decomposition and Aleev's Local Unit Homomorphism for `2`-Power Cyclotomic Fields

`PaperLib.NumberTheory.TwoPowerCyclotomic.LocalUnits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/TwoPowerCyclotomic/LocalUnits.lean) · 34 public theorems · 14 definitions · 1,268 lines

For `n : ℕ`, let `K = CyclotomicField (2 ^ n) ℚ` with primitive `2 ^ n`-th root `α_n = twoPowZeta n` and maximal real subfield `K⁺ = realCyclotomicFieldTwoPow n`. This module develops:

1. **Kummer's unit decomposition (`Q = 1`)**: classifies `NumberField.Units.torsion K` as `Subgroup.zpowers (twoPowZetaUnit n)` for `1 ≤ n` (`torsion_twoPowCyclotomic_eq_zpowers`), proves `(𝓞 K)ˣ = ⟨α_n⟩ · (𝓞 K⁺)ˣ` (`units_twoPow_eq_zeta_pow_mul_real`), and constructs the explicit direct-product isomorphism `unitsTwoPowMulEquiv`.
2. **Aleev's local unit homomorphism `u_{χ_1}` and integral criterion**: defines `twoPowLocalUnitCoeff`, `twoPowLocalUnitElem`, and `twoPowLocalUnitRat`, proves the power-basis formula (`twoPowLocalUnitCoeff_of_sum`), proves that mod-`2`-congruent units are automatically real (`mem_realUnits_of_twoPowFullModTwoMk_eq_one`), establishes the integrality criterion `twoPowLocalUnitRat_mem_intNormalizedUnits_iff`, constructs `twoPowLocalUnitInt`, evaluates it at `-1` (`twoPowLocalUnitInt_neg_one`), and characterizes `subgroupW1`.

**Main declarations**

- `NumberField.TwoPowerCyclotomic.torsionOrder_twoPowCyclotomic`, `NumberField.TwoPowerCyclotomic.torsion_twoPowCyclotomic_eq_zpowers`, `NumberField.TwoPowerCyclotomic.units_twoPow_eq_zeta_pow_mul_real`, `NumberField.TwoPowerCyclotomic.positiveRealUnitsTwoPow`, `NumberField.TwoPowerCyclotomic.unitsTwoPowMulEquiv`.
- `NumberField.TwoPowerCyclotomic.twoPowLocalUnitCoeff`, `NumberField.TwoPowerCyclotomic.twoPowLocalUnitElem`, `NumberField.TwoPowerCyclotomic.twoPowLocalUnitCoeff_of_sum`, `NumberField.TwoPowerCyclotomic.twoPowLocalUnitRat`, `NumberField.TwoPowerCyclotomic.twoPowLocalUnitRat_injective`, `NumberField.TwoPowerCyclotomic.castNormalizedUnits`, `NumberField.TwoPowerCyclotomic.castNormalizedUnits_injective`.
- `NumberField.TwoPowerCyclotomic.mem_realUnits_of_twoPowFullModTwoMk_eq_one`, `NumberField.TwoPowerCyclotomic.twoPowLocalUnitRat_mem_intNormalizedUnits_iff`, `NumberField.TwoPowerCyclotomic.congruentRealUnitsTwoPow`, `NumberField.TwoPowerCyclotomic.twoPowLocalUnitInt`, `NumberField.TwoPowerCyclotomic.twoPowLocalUnitInt_injective`, `NumberField.TwoPowerCyclotomic.twoPowLocalUnitInt_neg_one`, `NumberField.TwoPowerCyclotomic.subgroupW1`, `NumberField.TwoPowerCyclotomic.subgroupW1_eq_comap_range`.

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Hasse 1952](https://doi.org/10.1515/9783112471388), *Über die Klassenzahl abelscher Zahlkörper*; [Higman 1940](https://doi.org/10.1112/plms/s2-46.1.231), *The Units of Group-Rings*; [Coleman 1983](https://doi.org/10.1090/s0002-9939-1983-0706497-1), *Local Units Modulo Circular Units*; [Tsuji 1999](https://doi.org/10.1006/jnth.1999.2398), *Semi-local Units Modulo Cyclotomic Units*


### Integral Bases and Nilpotent Mod-2 Ideal of the Maximal Real Two-Power Cyclotomic Subfield

`PaperLib.NumberTheory.TwoPowerCyclotomic.MaximalRealBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/TwoPowerCyclotomic/MaximalRealBasis.lean) · 46 public theorems · 12 definitions · 1,031 lines

Flags: 2 formalization caveats

For `n : ℕ`, let `K = CyclotomicField (2 ^ n) ℚ` with primitive `2 ^ n`-th root of unity `α_n = twoPowZeta n`, maximal real subfield `K⁺ = realCyclotomicFieldTwoPow n`, ring of integers `𝓞 K⁺`, and mod-`2` quotient `twoPowModTwo n = 𝓞 K⁺ ⧸ (2)`. We prove Waring–Chebyshev and binomial power expansions, Chebyshev and power integral bases of `𝓞 K⁺` (`2 ≤ n`), the special integral basis `B` (`3 ≤ n`) with parity criteria and mod-`2` multiplication table, and the ideal `R̃ = R_ℤ + 2 𝓞 K⁺` whose mod-`2` image squares to `⊥`.

**Main declarations**

- `NumberField.TwoPowerCyclotomic.twoPowS_even_waring_expansion`, `twoPowS_odd_waring_expansion`, `twoPowS_one_pow_even`, `twoPowS_one_pow_odd`.
- `NumberField.TwoPowerCyclotomic.twoPowChebyshevBasisFun`, `twoPowChebyshevBasis`, `twoPowRealPowerBasis`, `twoPowModTwoMk_chebyshev_sum_eq_zero_iff`, `twoPowModTwoMk_chebyshev_sum_eq_one_iff`.
- `NumberField.TwoPowerCyclotomic.twoPowSpecialBasisFun`, `twoPowSpecialBasis`, `twoPowModTwoMk_specialBasis_sum_eq_zero_iff`, `twoPowModTwoMk_specialBasis_sum_eq_one_iff`, `twoPowModTwoMk_eighth_and_twoPowR_sum_eq_zero_iff`, `twoPowS_eighth_add_eq_twoPowR_sub_twoPowS`, `twoPowS_mul_twoPowS_eq_add_twoPowR_sub`, `twoPowModTwoMk_twoPowS_mul_twoPowS_twoPowR_sub`, `twoPowModTwoMk_twoPowS_mul_twoPowS_eighth`, `twoPowModTwoMk_twoPowS_eighth_mul_twoPowR`.
- `NumberField.TwoPowerCyclotomic.twoPowSubgroupRZ`, `twoPowIdealR`, `twoPowModTwoIdealR`, `twoPowIdealR_mul_self_le_span_two`, `twoPowModTwoIdealR_mul_self_eq_bot`, `twoPowModTwoIdealR_four_ne_bot`, `twoPowModTwoMk_four_eighth_ne_zero`.

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Watkins & Zeitlin 1993](https://doi.org/10.1080/00029890.1993.11990434), *The Minimal Polynomial of cos(2π/n)*; [Gaál 2019](https://doi.org/10.1007/978-3-030-23865-0), *Diophantine Equations and Power Integral Bases*


### Cyclotomic Sequences in Two-Power Maximal Real Rings of Integers

`PaperLib.NumberTheory.TwoPowerCyclotomic.Sequences` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/TwoPowerCyclotomic/Sequences.lean) · 132 public theorems · 4 definitions · 1,059 lines

Flags: 1 formalization caveat

For `n : ℕ` and `j : ℤ`, let `K = CyclotomicField (2 ^ n) ℚ` with primitive `2 ^ n`-th root of unity `α_n = twoPowZeta n` and maximal real subfield `K⁺ = realCyclotomicFieldTwoPow n`. This module develops `twoPowS` (`s_j = α_n^j + α_n^{-j}`), `twoPowD` (`d_j = 1 + s_j`), `twoPowR` (`r_j = s_j + s_{2^{n-2}-j}`), and `twoPowT` (`t_j = 1 + s_j + s_{2j}`) in `𝓞 K⁺`, their coercions, real evaluations, Galois actions, exact algebraic identities, mod-`2` reductions, and non-vacuity witnesses.

**Main declarations**

- `NumberField.TwoPowerCyclotomic.twoPowS`, `NumberField.TwoPowerCyclotomic.twoPowD`, `NumberField.TwoPowerCyclotomic.twoPowR`, `NumberField.TwoPowerCyclotomic.twoPowT`.
- `NumberField.TwoPowerCyclotomic.realTwoPowEmbedding_twoPowS`, `NumberField.TwoPowerCyclotomic.realTwoPowEmbedding_twoPowD`, `NumberField.TwoPowerCyclotomic.realTwoPowEmbedding_twoPowR`, `NumberField.TwoPowerCyclotomic.realTwoPowEmbedding_twoPowT`, `NumberField.TwoPowerCyclotomic.restrictNormalHom_galEquivZMod_symm_smul_twoPowS`, `NumberField.TwoPowerCyclotomic.restrictNormalHom_galEquivZMod_symm_smul_twoPowD`.
- `NumberField.TwoPowerCyclotomic.twoPowS_mul_twoPowS`, `NumberField.TwoPowerCyclotomic.twoPowS_sq`, `NumberField.TwoPowerCyclotomic.twoPowD_sq`, `NumberField.TwoPowerCyclotomic.twoPowD_mul_twoPowD`, `NumberField.TwoPowerCyclotomic.two_sub_twoPowS_mul_twoPowD_sq`, `NumberField.TwoPowerCyclotomic.one_sub_twoPowZeta_zpow_three_mul`, `NumberField.TwoPowerCyclotomic.twoPowR_eq_twoPowS_eighth_mul`.
- `NumberField.TwoPowerCyclotomic.twoPowS_mul_twoPowD`, `NumberField.TwoPowerCyclotomic.twoPowS_mul_twoPowR`, `NumberField.TwoPowerCyclotomic.twoPowD_mul_twoPowR`, `NumberField.TwoPowerCyclotomic.twoPowD_mul_twoPowR_two_mul`.
- `NumberField.TwoPowerCyclotomic.twoPowModTwoMk_twoPowS_pow_two_pow`, `NumberField.TwoPowerCyclotomic.twoPowModTwoMk_twoPowD_pow_two_pow`, `NumberField.TwoPowerCyclotomic.twoPowModTwoMk_twoPowD_pow_quarter`, `NumberField.TwoPowerCyclotomic.twoPowModTwoMk_twoPowR_mul_twoPowR`, `NumberField.TwoPowerCyclotomic.twoPowModTwoMk_four_twoPowS_one_ne_zero`, `NumberField.TwoPowerCyclotomic.twoPowModTwoMk_four_twoPowR_one_ne_zero`, `NumberField.TwoPowerCyclotomic.twoPowD_three_one_mul_neg_one_add_twoPowS`.

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Lang 1990](https://doi.org/10.1007/978-1-4612-0987-4), *Cyclotomic Fields I and II*; [Watkins & Zeitlin 1993](https://doi.org/10.1080/00029890.1993.11990434), *The Minimal Polynomial of cos(2π/n)*; [Sinnott 1978](https://doi.org/10.2307/1970932), *On the Stickelberger Ideal and the Circular Units of a Cyclotomic Field*


### Real Cyclotomic Units, Sinnott's Class Number Formula, and Weber's Conjecture

`PaperLib.NumberTheory.TwoPowerCyclotomic.SinnottIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/TwoPowerCyclotomic/SinnottIndex.lean) · 25 public theorems · 8 definitions · 1,031 lines

Flags: 1 formalization caveat · states conjecture(s)

Constructs the real cyclotomic units `realCyclotomicUnitTwoPow n a ∈ (𝓞 K_n⁺)ˣ` for `K_n⁺ = realCyclotomicFieldTwoPow n`, identifies `Gal(K_n⁺ / ℚ) →* ℂˣ` with `TauCeti.DirichletCharacter.evenSubgroup ℂ (2 ^ n)`, proves the conductor–discriminant formula for `|discr K_n⁺|`, establishes Sinnott's real class number formula `h(K_n⁺) = [(𝓞 K_n⁺)ˣ : C_n⁺]` unconditionally for all `n : ℕ`, and defines Weber's conjecture with base cases `n ≤ 3`.

**Main declarations**

- `realCyclotomicUnitTwoPow`, `realCyclotomicUnitTwoPow_one`, `realCyclotomicUnitTwoPow_neg`, `norm_twoPowComplexEmbedding_realCyclotomicUnitTwoPow`, `gal_realCyclotomicUnitTwoPow_eq_or_neg`, `norm_twoPowComplexEmbedding_gal_realCyclotomicUnitTwoPow`, `realCyclotomicUnitSubgroup`, `torsion_realCyclotomicFieldTwoPow_eq_zpowers_neg_one`.
- `galRealTwoPowCharEquivEvenDirichlet`, `natAbs_discr_realCyclotomicFieldTwoPow`, `galRealTwoPowEquivInfinitePlace`, `classNumber_realCyclotomicFieldTwoPow_eq_index`, `index_realCyclotomicUnitSubgroup_ne_zero`, `finiteIndex_realCyclotomicUnitSubgroup`.
- `WeberClassNumberConjectureAt`, `WeberClassNumberConjecture`, `weberClassNumberConjectureAt_iff_index_eq_one`, `weberClassNumberConjectureAt_of_le_three`, `weberClassNumberConjectureAt_iff_realCyclotomicUnitSubgroup_eq_top`, `realTwoPowEmbedding_realCyclotomicUnitTwoPow_three_unitThree`.

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Lang 1990](https://doi.org/10.1007/978-1-4612-0987-4), *Cyclotomic Fields I and II*; [Sinnott 1978](https://doi.org/10.2307/1970932), *On the Stickelberger Ideal and the Circular Units of a Cyclotomic Field*; [Sinnott 1980](https://doi.org/10.1007/bf01389158), *On the Stickelberger ideal and the circular units of an abelian field*; [Weber 1886](https://doi.org/10.1007/bf02417089), *Theorie der Abel'schen Zahlkörper*; [van der Linden 1982](https://doi.org/10.1090/s0025-5718-1982-0669662-5), *Class Number Computations of Real Abelian Number Fields*; [Miller 2014](https://doi.org/10.4064/aa164-4-4), *Class numbers of totally real fields and applications to the Weber class number problem*


### Small-Level Class Numbers and Cyclotomic Unit Generation for Two-Power Fields

`PaperLib.NumberTheory.TwoPowerCyclotomic.SmallClassNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/TwoPowerCyclotomic/SmallClassNumber.lean) · 16 public theorems · 10 definitions · 1,486 lines

Establishes four classical results on two-power cyclotomic fields `K_n = CyclotomicField (2 ^ n) ℚ` and their maximal real subfields `K_n⁺ = realCyclotomicFieldTwoPow n` under standard Lean axioms:

1. **Washington's unit generation and Hasse's unit index `Q = 1`**: proves that `C_n⁺` is generated by `-1` together with `realCyclotomicUnitTwoPow n k` for odd `1 < k < 2 ^ (n - 1)`, that `twoPowCircularUnitSubgroup n` is generated by `twoPowZetaUnit n` and the image of `C_n⁺`, and that `⟨α_n⟩ · (𝓞 K_n⁺)ˣ = (𝓞 K_n)ˣ` for every `n : ℕ`.
2. **Odd class numbers (`2 ∤ h(K_n)` and `2 ∤ h(K_n⁺)`)**: proves by Galois descent on the maximal `2`-subextension of the Hilbert class field and inertia at the unique prime above `2` that both `NumberField.classNumber (CyclotomicField (2 ^ n) ℚ)` and `NumberField.classNumber (realCyclotomicFieldTwoPow n)` are odd for every `n : ℕ`.
3. **Exact discriminants for `n = 4, 5`**: proves `(NumberField.discr (realCyclotomicFieldTwoPow 4)).natAbs = 2 ^ 11` and `(NumberField.discr (realCyclotomicFieldTwoPow 5)).natAbs = 2 ^ 31`.
4. **Masley–Montgomery (`h(K_4⁺) = h(K_5⁺) = 1`) and Weber's conjecture for `n ≤ 5`**: proves `WeberClassNumberConjectureAt n` for all `n ≤ 5`, and `twoPowCircularUnitSubgroup n = ⊤` for `2 ≤ n ≤ 5` (together with `n = 0, 1` sharpness witnesses and `⊔ ⟨-1⟩` generation for `n ≤ 5`).

**Main declarations**

- `realCyclotomicUnitSubgroup_eq_zpowers_neg_one_sup_closure_odd_lt`
- `twoPowCircularUnitSubgroup_eq_zpowers_sup_map_realCyclotomicUnitSubgroup`
- `twoPowCircularUnitSubgroup_eq_zpowers_sup_closure_odd_lt`
- `hasseUnitIndex_twoPowCyclotomic_eq_one`
- `odd_classNumber_twoPowCyclotomic`, `odd_classNumber_realCyclotomicFieldTwoPow`
- `natAbs_discr_realCyclotomicFieldTwoPow_four`, `natAbs_discr_realCyclotomicFieldTwoPow_five`
- `weberClassNumberConjectureAt_four`, `weberClassNumberConjectureAt_five`
- `weberClassNumberConjectureAt_of_le_five`, `realCyclotomicUnitSubgroup_eq_top_of_le_five`
- `twoPowCircularUnitSubgroup_eq_top_of_le_five`, `twoPowCircularUnitSubgroup_sup_zpowers_neg_one_eq_top_of_le_five`

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Masley & Montgomery 1976](https://doi.org/10.1515/crll.1976.286-287.248), *Cyclotomic fields with unique factorization*; [Iwasawa 1956](https://doi.org/10.1007/bf03374563), *A note on class numbers of algebraic number fields*


