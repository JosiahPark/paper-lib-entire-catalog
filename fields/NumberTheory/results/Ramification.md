# Ramification

Area `PaperLib.NumberTheory.Ramification` of DeepMind's PaperLib: 8 modules, 243 public theorems, 53 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArtinSwanDeligneMilnor/SwanDeligneMilnor` | 69 | Higher Ramification, Swan Conductors, and the Deligne–Milnor Formula |
| `AssociatedOrder` | 25 | Associated Orders and Integral Normal Basis Generators over Group Algebras |
| `ByottCriterion` | 12 | Hilbert's Valuation Formula, Vinatier's Normal Basis Criterion, and Byott's Theorem |
| `Different` | 21 | Fractional Ideal Powers, Inverse Differents, and Serre's Trace Valuation Formula |
| `LowerRamification` | 54 | Lower Ramification Filtration, Weak Ramification, and Hilbert's Formula |
| `OrbitSpan` | 4 | $p$-Group Modular Linear Independence and Nakayama Orbit Spanning |
| `PrincipalPrime` | 12 | Galois Transitivity on Principal Primes and CRT Prime Isolation |
| `RamificationDataset` | 46 | Ramification Datasets and Explicit Log-Volume Bounds |

### Higher Ramification, Swan Conductors, and the Deligne–Milnor Formula

`PaperLib.NumberTheory.Ramification.ArtinSwanDeligneMilnor.SwanDeligneMilnor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Ramification/ArtinSwanDeligneMilnor/SwanDeligneMilnor.lean) · 69 public theorems · 8 definitions · 1,401 lines

Flags: 1 formalization caveat

Higher-ramification bridges, upper-numbering integral formulas for the Swan and Artin conductors, total dimension `dimtot(V) = dim V + sw(V)`, regular and tower-induced Swan formulas, the trait vanishing-cycle sequence `0 → k_triv → k[Gal(L/K)] → R⁰Φ → 0`, the Deligne–Milnor identity, and explicit wild/tame/Artin–Schreier witnesses under standard Lean axioms.

**Main declarations**

- `AlgebraicGeometry.MilnorSwanCharacteristic.isRamificationFiltration_localLower`, `herbrand_piecewiseLinear_jump_spec`, `hasseArf_abelian_herbrand_lowerJump_int`, `upperSwanIntegrandLocal`, `setIntegral_upperSwanIntegrandLocal_eq_swanConductor`
- `AlgebraicGeometry.MilnorSwanCharacteristic.totalDimension`, `totalDimensionRat`, `artinSwanConductor_exactAdditivity_nonneg`, `swanConductor_leftRegular`, `swanConductor_indFDRep_tower`, `swanConductor_indFDRep_intermediateField`
- `AlgebraicGeometry.MilnorSwanCharacteristic.totalDimensionEulerChar`, `traitVanishingQuotient`, `totalDimension_rankPlusSwan_deligneMilnor`, `dyadicSqrtNegOne_traitVanishing_witness`, `triadicSqrtThree_traitVanishing_witness`, `exists_artinSchreier_localField_witness`

**Literature-linked results**

- *theorem, close match* — Integrality and induction properties of Artin/Swan conductors and the Deligne–Milnor vanishing-cycle total-dimension identity. (69 declarations; Swan 1960; Cohen 1993)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Swan 1960](https://doi.org/10.2307/1969944), *Induced Representations and Projective Modules*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Associated Orders and Integral Normal Basis Generators over Group Algebras

`PaperLib.NumberTheory.Ramification.AssociatedOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Ramification/AssociatedOrder.lean) · 25 public theorems · 6 definitions · 372 lines

This module develops integral normal basis generators of $A$-submodules $M \subseteq L$, the canonical $K$-algebra action $K[\mathrm{Gal}(L/K)] \to \mathrm{End}_K(L)$ and its finite Galois trace evaluation on uniform group-algebra sums, $A$-linear evaluation maps, the associated order $\mathfrak{A}_M \subseteq K[\mathrm{Gal}(L/K)]$ of an $A$-submodule $M \subseteq L$ (and $\mathfrak{A}_{B/A}$ of an $A$-subalgebra $B \subseteq L$), associated order generators, the bridge showing that every integral normal basis generator of a $\mathrm{Gal}(L/K)$-stable submodule generates it over $\mathfrak{A}_M$, and finite Galois normal basis realizations including concrete positive and negative non-vacuity witnesses on $\mathbb{F}_4 / \mathbb{F}_2$.

**Main declarations**

- `Algebra.IsIntegralNormalBasisGenerator`, `Algebra.isIntegralNormalBasisGenerator_def`, `Algebra.isIntegralNormalBasisGenerator_iff`, `Algebra.not_isIntegralNormalBasisGenerator_zero`: integral normal basis generators of an $A$-submodule $M \subseteq L$ over $A[\mathrm{Gal}(L/K)]$.
- `Algebra.galoisGroupAlgebraToEnd`, `Algebra.galoisGroupAlgebraToEnd_def`, `Algebra.galoisGroupAlgebraToEnd_single_apply`, `Algebra.galoisGroupAlgebraToEnd_sum_single_apply`, `Algebra.galoisGroupAlgebraEval`, `Algebra.galoisGroupAlgebraEval_def`, `Algebra.galoisGroupAlgebraEval_apply`: the canonical $K$-algebra homomorphism $K[\mathrm{Gal}(L/K)] \to \mathrm{End}_K(L)$, its trace formula on uniform sums, and the $A$-linear evaluation map $\mu \mapsto \mu(x)$.
- `Algebra.associatedOrderSubalgebra`, `Algebra.associatedOrderSubalgebra_def`, `Algebra.mem_associatedOrderSubalgebra_iff`, `Algebra.associatedOrder`, `Algebra.associatedOrder_def`, `Algebra.mem_associatedOrder_iff`, `Algebra.single_algebraMap_mem_associatedOrder`: the associated order $\mathfrak{A}_M$ of $M \subseteq L$ and $\mathfrak{A}_{B/A}$ of $B \subseteq L$.
- `Algebra.IsAssociatedOrderGenerator`, `Algebra.isAssociatedOrderGenerator_def`, `Algebra.isAssociatedOrderGenerator_iff`, `Algebra.map_galoisGroupAlgebraEval_le`, `Algebra.not_isAssociatedOrderGenerator_top_zero`, `Algebra.IsIntegralNormalBasisGenerator.isAssociatedOrderGenerator`: associated order generators and the implication from integral normal basis generators of $\mathrm{Gal}(L/K)$-stable submodules.
- `Algebra.isIntegralNormalBasisGenerator_normalBasis`, `Algebra.isAssociatedOrderGenerator_normalBasis`, `Algebra.nontrivial_gal_galoisField_two_two`, `Algebra.exists_isIntegralNormalBasisGenerator`, `Algebra.exists_not_isIntegralNormalBasisGenerator`, `Algebra.exists_isAssociatedOrderGenerator`, `Algebra.exists_not_isAssociatedOrderGenerator`: normal basis realizations in finite Galois extensions and nontrivial positive and negative witnesses on $\mathbb{F}_4 / \mathbb{F}_2$.

**Literature-linked results**

- *theorem, exact match* — Freeness of B over its associated order when generated by an integral normal basis element and Noether's tame ramification criterion. (25 declarations; Leopoldt 1959; Swan 1960)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Leopoldt 1959](https://doi.org/10.1515/crll.1959.201.119), *Über die Hauptordnung der ganzen Elemente eines abelschen Zahlkörpers*; [Swan 1960](https://doi.org/10.2307/1969944), *Induced Representations and Projective Modules*


### Hilbert's Valuation Formula, Vinatier's Normal Basis Criterion, and Byott's Theorem

`PaperLib.NumberTheory.Ramification.ByottCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Ramification/ByottCriterion.lean) · 12 public theorems · 0 definitions · 641 lines

This module establishes Hilbert's counting formula for the different valuation $v_B(\mathfrak{D}_{B/A})$ of a monogenic Galois extension of discrete valuation rings (both as a finite-support sum over $i \ge 0$ and as a truncated sum up to any vanishing threshold of the lower ramification filtration, together with its specialization $v_B(\mathfrak{D}_{B/A}) = 2(|\mathrm{Gal}(L/K)| - 1)$ under weak ramification), proves Vinatier's integral normal basis criterion for $\mathfrak{p}_B^{1-e}$ over $A[\mathrm{Gal}(M/K)]$ and Byott's associated order generation theorem $B = \mathfrak{A}_{B/A} \cdot t$ for uniformizers $t \in \mathfrak{p}_B \setminus \mathfrak{p}_B^2$, and instantiates all three results on the wildly and weakly ramified dyadic Gaussian localization $\mathbb{Z}[i]_{(1+i)} / \mathbb{Z}_{(2)}$. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.Algebra.exists_forall_lowerRamificationGroup_eq_bot`, `PaperLib.Algebra.differentValuation_eq_finsum_card_lowerRamificationGroup_sub_one`, `PaperLib.Algebra.differentValuation_eq_sum_range_card_lowerRamificationGroup_sub_one`, `PaperLib.Algebra.differentValuation_eq_two_mul_card_sub_one_of_isWeaklyRamified`: eventual vanishing of the lower ramification filtration, Hilbert's counting formula for $v_B(\mathfrak{D}_{B/A})$, and its weakly ramified specialization.
- `PaperLib.Algebra.exists_unit_trace_of_mem_one_sub_notMem_two_sub`, `PaperLib.Algebra.isIntegralNormalBasisGenerator_of_mem_one_sub_notMem_two_sub`: unit-trace existence and Vinatier's integral normal basis criterion for $\mathfrak{p}_B^{1-e}$ when $v_B(\mathfrak{D}_{B/A}) = 2(e - 1)$.
- `PaperLib.Algebra.isAssociatedOrderGenerator_of_uniformizer`, `PaperLib.Algebra.isAssociatedOrderGenerator_of_isWeaklyRamified`: Byott's associated order generation criterion for uniformizers $t \in \mathfrak{p}_B \setminus \mathfrak{p}_B^2$ and its weakly ramified specialization.
- `PaperLib.GaussianInt.differentValuation_locOneAddI`, `PaperLib.GaussianInt.isAssociatedOrderGenerator_locOneAddI`, `PaperLib.GaussianInt.isIntegralNormalBasisGenerator_half_oneAddI_locOneAddI`, `PaperLib.GaussianInt.not_exists_isIntegralNormalBasisGenerator_locOneAddI`: concrete dyadic realizations in $\mathbb{Z}[i]_{(1+i)} / \mathbb{Z}_{(2)}$ computing $v_B(\mathfrak{D}_{B/A}) = 2$ and showing that $1 + i$ generates $\mathbb{Z}[i]_{(1+i)}$ over its associated order, $\frac{1}{2}(1 + i)$ generates $\mathfrak{p}^{-1}$ over $\mathbb{Z}_{(2)}[\mathrm{Gal}]$, and $\mathbb{Z}[i]_{(1+i)}$ admits no integral normal basis generator over $\mathbb{Z}_{(2)}[\mathrm{Gal}]$.

**Sources**: Serre 1968, *Corps locaux*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Fractional Ideal Powers, Inverse Differents, and Serre's Trace Valuation Formula

`PaperLib.NumberTheory.Ramification.Different` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Ramification/Different.lean) · 21 public theorems · 2 definitions · 444 lines

This module develops fractional ideal powers and inverse differents in discrete valuation rings, the valuation of the different ideal as the multiplicity of the maximal ideal, its divisibility and ramification-index lower bounds, and Serre's floor formula for the field trace of fractional ideal powers together with its specializations when $v_B(\mathfrak{D}_{B/A}) = 2(e - 1)$.

**Main declarations**

- `IsDiscreteValuationRing.maximalIdeal_pow_le_maximalIdeal_pow_iff`: order reversal $\mathfrak{p}_B^m \le \mathfrak{p}_B^n \iff n \le m$ for maximal ideal powers in a discrete valuation ring.
- `IsDiscreteValuationRing.differentValuation`, `IsDiscreteValuationRing.differentValuation_self`, `IsDiscreteValuationRing.pow_dvd_differentIdeal_iff_le_differentValuation`, `IsDiscreteValuationRing.ramificationIdx_sub_one_le_differentValuation`, `IsDiscreteValuationRing.differentIdeal_eq_maximalIdeal_pow`: the valuation $v_B(\mathfrak{D}_{B/A}) \in \mathbb{N}$ of the different ideal, Dedekind's lower bound, and the factorization $\mathfrak{D}_{B/A} = \mathfrak{p}_B^{v_B(\mathfrak{D}_{B/A})}$.
- `FractionalIdeal.spanSingleton_zpow`, `FractionalIdeal.maximalIdeal_zpow_eq_spanSingleton`, `FractionalIdeal.maximalIdeal_ne_zero`, `FractionalIdeal.maximalIdeal_zpow_le_maximalIdeal_zpow_iff`, `FractionalIdeal.spanSingleton_algebraMap_zpow_eq_maximalIdeal_zpow`, `FractionalIdeal.inv_mul_mem_maximalIdeal_zpow_iff`: integer-exponent fractional ideal powers and uniformizer valuation shifts in discrete valuation rings.
- `FractionalIdeal.inverseDifferent`, `FractionalIdeal.mem_inverseDifferent_iff`, `FractionalIdeal.coe_inverseDifferent`, `FractionalIdeal.inverseDifferent_eq_maximalIdeal_zpow`: the inverse different $\mathfrak{D}_{B/A}^{-1}$ as the trace dual of $1$ and its factorization $\mathfrak{D}_{B/A}^{-1} = \mathfrak{p}_B^{-v_B(\mathfrak{D}_{B/A})}$.
- `FractionalIdeal.trace_maximalIdeal_zpow_le_iff`, `FractionalIdeal.map_trace_maximalIdeal_zpow`, `FractionalIdeal.map_trace_one`, `FractionalIdeal.map_trace_maximalIdeal_zpow_one_sub`, `FractionalIdeal.map_trace_maximalIdeal_zpow_two_sub`: Serre's trace valuation formula $\mathrm{Tr}_{L/K}(\mathfrak{p}_B^{-d+i}) = \mathfrak{p}_A^{\lfloor i / e \rfloor}$ and its specializations when $v_B(\mathfrak{D}_{B/A}) = 2(e - 1)$.

**Literature-linked results**

- *theorem, exact match* — Valuation characterization of the different ideal, tame vs. wild ramification-index bounds, and Serre's trace floor formula. (21 declarations; Serre 1979)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*


### Lower Ramification Filtration, Weak Ramification, and Hilbert's Formula

`PaperLib.NumberTheory.Ramification.LowerRamification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Ramification/LowerRamification.lean) · 54 public theorems · 14 definitions · 1,097 lines

Serre's lower ramification filtration `G_i(L/K)` at a local integral closure `B` of `A` in `L`, wild (`G_1 ≠ ⊥`) and weak (`G_2 = ⊥`) ramification, Hilbert's monogenic different formulas, and dyadic DVR witnesses in `ℤ[i]_{(1 + i)}` and `ℤ[√2]_{(√2)}` over `ℤ_{(2)}`.

**Main declarations**

- `Algebra.lowerRamificationGroup`, `Algebra.IsWildlyRamified`, `Algebra.IsWeaklyRamified`
- `Algebra.differentIdeal_eq_prod_span_sub_of_adjoin_eq_top`, `Algebra.differentIdeal_eq_maximalIdeal_pow_of_isWeaklyRamified`
- `GaussianInt.IntLocTwo`, `GaussianInt.LocOneAddI`, `GaussianInt.quotientMaximalIdealIntLocTwoEquivZModTwo`, `Zsqrtd.IntLocTwoSqrtTwo`, `Zsqrtd.LocSqrtTwo`

**Literature-linked results**

- *theorem, exact match* — Normal subgroup filtration properties, Hilbert's different valuation formula ∑_{i ≥ 0} (|G_i| - 1), and dyadic ℤ[i]/ℤ[√2] witnesses. (54 declarations; Serre 1979; Swan 1960)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Swan 1960](https://doi.org/10.2307/1969944), *Induced Representations and Projective Modules*


### $p$-Group Modular Linear Independence and Nakayama Orbit Spanning

`PaperLib.NumberTheory.Ramification.OrbitSpan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Ramification/OrbitSpan.lean) · 4 public theorems · 9 definitions · 425 lines

This module establishes modular linear independence modulo the maximal ideal and Nakayama orbit spanning for finite $p$-groups acting $A$-linearly on modules over local commutative rings of prime residue characteristic $p$, together with the free-rank linear independence criterion for $G$-indexed spanning families and a concrete nontrivial 2-group orbit-spanning witness over $\mathbb{F}_2$.

**Main declarations**

- `IsPGroup.mem_maximalIdeal_of_sum_smul_mem`: if a finite $p$-group $G$ acts $A$-linearly on $M$, $J \le M$ is $G$-invariant, $\mathfrak{p}_A \cdot \alpha \subseteq J$, and $\sum_{g \in G} g \cdot \alpha \notin J$, then $\sum_{g \in G} a_g (g \cdot \alpha) \in J$ forces $a_g \in \mathfrak{p}_A$ for all $g \in G$.
- `IsPGroup.span_orbit_eq_of_sum_notMem`: if $I \le M$ is a $G$-invariant $A$-submodule admitting a $G$-indexed $A$-basis and $\alpha \in I$ satisfies $\sum_{g \in G} g \cdot \alpha \notin \mathfrak{p}_A I$, then $I = \mathrm{span}_A\{g \cdot \alpha : g \in G\}$.
- `Module.Basis.linearIndependent_of_span_eq`: over a nontrivial commutative ring $A$, any $G$-indexed family spanning an $A$-submodule $I$ equipped with a $G$-indexed $A$-basis (`G` finite) is $A$-linearly independent.
- `IsPGroup.span_orbit_zpowers_swap_eq_top`: concrete nontrivial 2-group non-vacuity witness on $(\mathbb{Z}/2\mathbb{Z})^2$ realizing both `IsPGroup.span_orbit_eq_of_sum_notMem` and `Module.Basis.linearIndependent_of_span_eq`.

**Literature-linked results**

- *theorem, close match* — Modular linear independence and Nakayama orbit-spanning criteria for finite p-group actions over local rings of residue characteristic p. (4 declarations; Swan 1960; Leopoldt 1959)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Swan 1960](https://doi.org/10.2307/1969944), *Induced Representations and Projective Modules*; [Leopoldt 1959](https://doi.org/10.1515/crll.1959.201.119), *Über die Hauptordnung der ganzen Elemente eines abelschen Zahlkörpers*


### Galois Transitivity on Principal Primes and CRT Prime Isolation

`PaperLib.NumberTheory.Ramification.PrincipalPrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Ramification/PrincipalPrime.lean) · 12 public theorems · 0 definitions · 416 lines

This module establishes Galois transitivity of principality across prime ideals lying over a common base prime in a finite Galois extension of Dedekind domains, deduces integral-norm criteria for principality and non-principality of primes over rational primes in Galois extensions over $\mathbb{Q}$, and proves Chinese Remainder Theorem prime-ideal isolation together with the resulting coprime integral-norm multiplier construction over $\mathbb{Z}$.

**Main results**

- `PaperLib.Ideal.isPrincipal_iff_of_mem_primesOver_of_isGalois`: in a finite Galois extension $F / K$ of a Dedekind domain $D$ with integral closure $R$, two prime ideals $P, Q \in \mathrm{primesOver}\,p\,R$ satisfy `P.IsPrincipal ↔ Q.IsPrincipal`.
- `PaperLib.Ideal.not_isPrincipal_of_mem_primesOver_of_isGalois`: if $P \in \mathrm{primesOver}\,p\,R$ is not principal in a finite Galois extension, then no $Q \in \mathrm{primesOver}\,p\,R$ is principal.
- `PaperLib.Algebra.natAbs_intNorm_ne_of_mem_primesOver_not_isPrincipal`: over $\mathbb{Z}$ and $\mathbb{Q}$, if $P \in \mathrm{primesOver}\,((p), R)$ is not principal for a prime $p$, then `(|N_ℤ^R(x)|) ≠ p` for all $x \in R$.
- `PaperLib.Ideal.exists_prime_and_mem_primesOver_of_isMaximal`: every maximal ideal $Q$ of a Dedekind domain $R$ finite and free over $\mathbb{Z}$ lies over $(q)$ for a prime $q \in \mathbb{N}$ and satisfies `Q.absNorm = q ^ Q.inertiaDeg ℤ`.
- `PaperLib.Ideal.exists_isPrincipal_mem_primesOver_of_natAbs_intNorm_eq_pow`: if an element $x \in R$ has `(|N_ℤ^R(x)|) = p ^ P.inertiaDeg ℤ`, then some prime ideal $Q$ over $(p)$ is principal.
- `PaperLib.Ideal.isPrincipal_of_mem_primesOver_of_natAbs_intNorm_eq_pow`: under the same integral-norm hypothesis, every prime ideal $Q \in \mathrm{primesOver}\,((p), R)$ is principal.
- `PaperLib.Algebra.natAbs_intNorm_ne_pow_of_mem_primesOver_not_isPrincipal`: if $P \in \mathrm{primesOver}\,((p), R)$ is not principal, then `(|N_ℤ^R(x)|) ≠ p ^ P.inertiaDeg ℤ` for all $x \in R$.
- `PaperLib.Ideal.exists_mem_notMem_sq_and_forall_primesOver_notMem`: for any nonzero maximal ideal $p$ of a domain $D$ and $P \in \mathrm{primesOver}\,p\,R$ in a torsion-free Dedekind $D$-algebra $R$, there exists $\gamma \in P \setminus P^2$ lying outside every $Q \in \mathrm{primesOver}\,p\,R$ with $Q \ne P$.
- `PaperLib.Ideal.exists_mul_eq_span_singleton_and_forall_primesOver_not_le`: there exist $\gamma \in R$ and a nonzero ideal $I \ne \bot$ such that $(\gamma) = P I$ and $I \not\le Q$ for all $Q \in \mathrm{primesOver}\,p\,R$.
- `PaperLib.Ideal.not_dvd_absNorm_of_forall_primesOver_not_le`: if $I \ne \bot$ is not contained in any prime ideal over $(p)$ in a Dedekind domain finite and free over $\mathbb{Z}$, then $p \nmid I.\mathrm{absNorm}$.
- `PaperLib.Algebra.exists_natAbs_intNorm_eq_pow_inertiaDeg_mul_not_dvd`: for any prime $P$ over $(p)$, there exist $b \in \mathbb{N}$ and $\gamma \in R$ with $p \nmid b$, `(|N_ℤ^R(γ)|) = p ^ P.inertiaDeg ℤ * b`, and $\gamma \mid p b$ in $R$.
- `PaperLib.Nat.eq_of_pow_mul_eq_pow_mul_of_not_dvd`: prime-power exponent uniqueness $k = f$ from $p^k c = p^f b$ when $p$ is prime and $p \nmid c$, $p \nmid b$.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Janusz 1995](https://doi.org/10.1090/gsm/007), *Algebraic Number Fields*


### Ramification Datasets and Explicit Log-Volume Bounds

`PaperLib.NumberTheory.Ramification.RamificationDataset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Ramification/RamificationDataset.lean) · 46 public theorems · 14 definitions · 752 lines

Flags: 2 formalization caveats

This module defines finite ramification datasets and the associated explicit $p$-adic and Archimedean log-volume bounds, verified under standard Lean axioms:

1. **Ramification datasets**: `NumberTheory.RamificationDataset`, packaging an odd base prime $l_0 \ge 5$, base ramification index $e_0 \ge 1$, generic multiplicative ramification set $S_{\mathrm{gen}}^{\mathrm{multi}}$, finite set of special primes $S_0$, and per-prime good and multiplicative ramification index sets $S_p^{\mathrm{good}}$ and $S_p^{\mathrm{multi}}$.
2. **Numerical log-volume algorithm**: `lStar`, `lFactor`, `scaleFactor`, `B0`, `B1`, `allowedU`, `allowedTuples`, `B2`, `activePrimes`, `logVol`, `maxIndexAt`, and `maxDiffAt`.
3. **Positivity, lower bounds, and large-prime vanishing**: nonnegativity of `B0`, `B1`, `B2`, and `logVol`; the strict inequality `Real.log Real.pi < R.logVol` whenever each special prime has at least one good ramification index; and vanishing `R.B2 p = 0` for non-special primes $p \ge e_0 l_0 + 2$.
4. **Concrete witnesses**: `trivialDataset` for any prime $l \ge 5$, strict positivity of `logVol` at $l = 5$, and negative witnesses ruling out $l_0 = 3$ or $e_0 = 0$.

**Public declarations** (extracted from source; the module docstring lists none)

`RamificationDataset`, `RamificationDataset.lStar`, `RamificationDataset.lStar_def`, `RamificationDataset.lFactor`, `RamificationDataset.lFactor_def`, `RamificationDataset.scaleFactor`, `RamificationDataset.scaleFactor_def`, `RamificationDataset.B0`, `RamificationDataset.B0_def`, `RamificationDataset.B1`, `RamificationDataset.B1_def`, `RamificationDataset.allowedU`, `RamificationDataset.allowedU_def`, `RamificationDataset.allowedTuples`, `RamificationDataset.allowedTuples_def`, `RamificationDataset.B2`, `RamificationDataset.B2_def`, `RamificationDataset.activePrimes`, `RamificationDataset.activePrimes_def`, `RamificationDataset.logVol`, `RamificationDataset.logVol_def`, `RamificationDataset.maxIndexAt`, `RamificationDataset.maxIndexAt_def`, `RamificationDataset.maxDiffAt`, `RamificationDataset.maxDiffAt_def`, `RamificationDataset.basePrime_odd`, `RamificationDataset.lStar_pos`, `RamificationDataset.two_mul_lStar`, `RamificationDataset.lFactor_pos`, `RamificationDataset.lFactor_le_basePrime`, `RamificationDataset.genMultIndices_pos`, `RamificationDataset.le_baseIndex_mul_basePrime`, `RamificationDataset.le_baseIndex_mul_lFactor`, `RamificationDataset.scaleFactor_denom_pos`, `RamificationDataset.scaleFactor_gt_one`, `RamificationDataset.zero_mem_allowedU`, `RamificationDataset.mem_allowedTuples_of_notMem`, `RamificationDataset.mem_allowedTuples_of_mem_good`, `RamificationDataset.mem_allowedTuples_of_mem_mult`, `RamificationDataset.le_maxIndexAt_of_mem` …

**Literature-linked results**

- *theorem, close match* — Monotonicity, convexity, and global root-discriminant/log-volume upper bounds from local ramification constraints. (46 declarations; Serre 1979; Davenport 1980)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*


