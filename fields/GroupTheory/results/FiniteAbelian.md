# Finite Abelian

Area `PaperLib.GroupTheory.FiniteAbelian` of DeepMind's PaperLib: 21 modules, 804 public theorems, 148 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AutomorphismBound` | 20 | Coprime Direct-Product Splitting and Euler Totient Lower Bound on Automorphism Groups |
| `Capable` | 10 | Baer's Classification of Finite Capable Abelian Groups |
| `CyclicCochainCard` | 48 | Cyclic Homomorphisms, Pointed Normalized Cochains, and Symmetric Trivial-Action Cohomology |
| `CyclicSubgroupProduct` | 33 | Cyclic Subgroups of Finite Abelian Products |
| `Davenport` | 78 | Zero-Sum-Free Sequences and Davenport's Constant of Finite Abelian Groups |
| `DavenportRankTwo` | 6 | Davenport's Constant of Finite Abelian Groups of Rank at Most Two |
| `GeneratingDiameter` | 32 | Generating Diameter of Finite Abelian Groups by Addition Only |
| `HellyDimension` | 66 | Coset Helly Dimension of Groups and Exact Rank Formula for Finite Abelian Groups |
| `HillarRhea` | 27 | Hillar–Rhea Automorphism Counting Formula for Finite Abelian Groups |
| `InvariantFactors` | 53 | Canonical Invariant Factors of Finite Abelian Groups |
| `LatticeInvariantFactors` | 26 | Invariant Factors and `GL_n(ℤ)`-Orbits of Sublattices of `ℤ^n` |
| `MaximalCyclicQuotient` | 32 | Isomorphic Subgroup Counts, Maximal-Order Cyclic Quotients, and Bounded-Exponent Torsion |
| `Olson` | 29 | The Invariant-Factor Bound, Olson's Theorem, and the Non-Cyclic Davenport Gap |
| `PGroupApproximation` | 9 | Finite Approximation for Elementary Abelian $p$-Groups and Coordinate-Vanishing Criteria |
| `PrimaryUlm` | 72 | Primary Sylow Decomposition, Finite Ulm–Kaplansky Invariants, and Elementary Divisors |
| `SubgroupDuality` | 49 | Character Exactness, Subgroup--Quotient Duality, Converse of Lagrange, and Frattini Structure |
| `SubgroupExponents` | 15 | Subgroup Exponents, Minimal Generator Rank, and Torsion-Closure Bounds |
| `UlmRetract` | 52 | Additive Retracts, Finite-$p$-Socle Ulm–Kaplansky Theory, and Cyclic $p$-Primary Summand Counts |
| `VanEmdeBoas` | 17 | Zero-Sum Subsequence Counting and Logarithmic Exponent Bounds for Davenport's Constant |
| `YehSubgroupCount` | 39 | Yeh's Prime-Power Subgroup-Counting Theorem and Homocyclic Ratio Bounds |
| `ZeroSumInvariants` | 91 | Zero-Sum Invariants, Cross Numbers, and Narkiewicz Constants of Finite Abelian Groups |

### Coprime Direct-Product Splitting and Euler Totient Lower Bound on Automorphism Groups

`PaperLib.GroupTheory.FiniteAbelian.AutomorphismBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteAbelian/AutomorphismBound.lean) · 20 public theorems · 4 definitions · 756 lines

Coprime direct-product splitting of automorphism groups for arbitrary finite groups and the universal Euler totient lower bound $\varphi(|G|) \le |\mathrm{Aut}(G)|$ for finite abelian groups (both additive and multiplicative), proved via primary decomposition and an explicit upper-triangular automorphism injection on finite abelian $p$-groups.

**Main declarations**

- **Coprime direct-product splitting**: `MulAut.prodMulEquivOfCoprime`, `MulAut.prodMulEquivOfCoprime_apply_fst`, `MulAut.prodMulEquivOfCoprime_apply_snd`, `MulAut.prodMulEquivOfCoprime_symm_apply`, `MulAut.card_prod_of_coprime`, `AddAut.prodAddEquivOfCoprime`, `AddAut.prodAddEquivOfCoprime_apply_fst`, `AddAut.prodAddEquivOfCoprime_apply_snd`, `AddAut.prodAddEquivOfCoprime_symm_apply`, `AddAut.card_prod_of_coprime`.
- **Upper-triangular $p$-group automorphism injection**: `AddCommGroup.piZModPrimePowUpperAut`, `AddCommGroup.piZModPrimePowUpperAut_apply_max`, `AddCommGroup.piZModPrimePowUpperAut_apply_ne`, `AddCommGroup.piZModPrimePowUpperAut_injective`, `AddCommGroup.prod_totient_mul_prod_erase_le_card_addAut_pi_zmod_prime_pow`, `AddCommGroup.totient_card_le_card_addAut_pi_zmod_prime_pow`.
- **Universal Euler totient lower bound**: `AddCommGroup.totient_card_le_card_addAut`, `CommGroup.totient_card_le_card_mulAut`.
- **Sharpness and strict separation witnesses**: `IsAddCyclic.card_addAut`, `AddCommGroup.card_addAut_zmod_four`, `AddCommGroup.totient_card_zmod_four`, `AddCommGroup.card_addAut_zmod_two_prod_zmod_two`, `AddCommGroup.totient_card_lt_card_addAut_zmod_two_prod_zmod_two`.

**Sources**: [Hillar & Rhea 2007](https://doi.org/10.1080/00029890.2007.11920485), *Automorphisms of Finite Abelian Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*


### Baer's Classification of Finite Capable Abelian Groups

`PaperLib.GroupTheory.FiniteAbelian.Capable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteAbelian/Capable.lean) · 10 public theorems · 3 definitions · 634 lines

This module establishes Baer's 1938 classification of finite capable abelian groups via canonical invariant factors, quotient capability results for Frattini and agemo quotients, upper bounds on the Beyl--Tappe epicenter, and sharpness witnesses.

**Main declarations**

- **Baer's classification**: `CommGroup.isCapable_pi_multiplicative_zmod_of_eq_last`, `CommGroup.isCapable_iff_invariantFactors`.
- **Quotient capability and epicenter bounds**: `IsPGroup.isCapable_quotient_frattini`, `CommGroup.isCapable_quotient_agemo_pi_zmod`, `Group.isCapable_quotient_commutator_sup_agemo_of_abelianization_equiv`, `Group.epicenter_le_commutator_sup_agemo_of_abelianization_equiv`, `CommGroup.epicenter_lt_top_of_not_isCyclic`, `CommGroup.isCyclic_of_epicenter_eq_top`.
- **Non-vacuity and sharpness witnesses**: `CommGroup.isCapable_multiplicative_zmod_four_prod_zmod_four`, `CommGroup.not_isCapable_multiplicative_zmod_four_prod_zmod_two`.

**Sources**: [Baer 1938](https://doi.org/10.1090/s0002-9947-1938-1501973-3), *Groups with preassigned central and central quotient group*; [Beyl & Tappe 1982](https://doi.org/10.1007/bfb0067022), *Group Extensions, Representations, and the Schur Multiplicator*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Cyclic Homomorphisms, Pointed Normalized Cochains, and Symmetric Trivial-Action Cohomology

`PaperLib.GroupTheory.FiniteAbelian.CyclicCochainCard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteAbelian/CyclicCochainCard.lean) · 48 public theorems · 12 definitions · 580 lines

Explicit structural equivalences and exact finite cardinality formulas for homomorphisms out of cyclic groups $\mathbb{Z}/n\mathbb{Z}$, pointed normalized $1$- and $2$-cochains, the trivial-action $1$-coboundary differential, pointed symmetric $2$-cochains, and the quotient of pointed symmetric $2$-cochains modulo trivial-action $1$-coboundaries.

**Main declarations**

- `ZMod.addMonoidHomEquivTorsionBy`, `ZMod.natCard_torsionBy`, `ZMod.natCard_addMonoidHom_eq_torsionBy`, `ZMod.natCard_addMonoidHom`, `ZMod.gcd_dvd_pow_sub_one`.
- `AddGroup.pointedOneCochains`, `AddGroup.pointedOneCochainsAddEquiv`, `AddGroup.natCard_pointedOneCochains`, `AddGroup.natCard_pointedOneCochains_zmod`, `AddGroup.pointedTwoCochains`, `AddGroup.pointedTwoCochainsAddEquiv`, `AddGroup.natCard_pointedTwoCochains`, `AddGroup.natCard_pointedTwoCochains_zmod`.
- `AddGroup.trivialCoboundary₁`, `AddGroup.kerTrivialCoboundary₁AddEquiv`, `AddGroup.natCard_range_trivialCoboundary₁_mul_natCard_hom`, `AddGroup.natCard_range_trivialCoboundary₁_zmod`.
- `AddGroup.pointedSymmTwoCochains`, `AddGroup.pointedSymmTwoCochainsAddEquivSym2`, `AddGroup.natCard_pointedSymmTwoCochains`, `AddGroup.natCard_pointedSymmTwoCochains_zmod`, `AddGroup.trivialCoboundary₁ToSymm`, `AddGroup.ker_trivialCoboundary₁ToSymm_eq`, `AddGroup.natCard_range_trivialCoboundary₁ToSymm_mul_natCard_hom`, `AddGroup.natCard_range_trivialCoboundary₁ToSymm_zmod`, `AddGroup.SymmTrivialCohomologyTwo`, `AddGroup.SymmTrivialCohomologyTwo.mk`, `AddGroup.natCard_symmTrivialCohomologyTwo`, `AddGroup.natCard_symmTrivialCohomologyTwo_zmod`.
- `AddGroup.natCard_symmTrivialCohomologyTwo_zmod_four_two`, `AddGroup.nontrivial_symmTrivialCohomologyTwo_zmod_four_two`, `AddGroup.exists_pointedSymmTwoCochain_not_mem_range_trivialCoboundary₁ToSymm`, `AddGroup.exists_not_mem_pointedOneCochains`, `AddGroup.exists_pointedTwoCochain_not_mem_pointedSymmTwoCochains`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Beyl & Tappe 1982](https://doi.org/10.1007/bfb0067022), *Group Extensions, Representations, and the Schur Multiplicator*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Cyclic Subgroups of Finite Abelian Products

`PaperLib.GroupTheory.FiniteAbelian.CyclicSubgroupProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteAbelian/CyclicSubgroupProduct.lean) · 33 public theorems · 5 definitions · 867 lines

Cyclic generator equivalence, covering relations in cyclic subgroup posets, and exact Hampejs–Tóth cyclic subgroup enumeration for products $\mathbb{Z}/N_1\mathbb{Z} \times \mathbb{Z}/N_2\mathbb{Z}$.

**Main declarations**

- `AddCommGroup.zmultiples_eq_zmultiples_iff_exists_int_coprime`, `AddCommGroup.zmultiples_eq_zmultiples_iff_exists_coprime_nsmul`, `AddCommGroup.zmultiples_eq_zmultiples_iff_exists_lt_coprime_nsmul`, `AddCommGroup.card_generators_zmultiples`, `AddCommGroup.sameZMultiplesSetoid`, `AddCommGroup.quotientSameZMultiplesEquivCyclic`: generator equivalence, Euler-totient generator counts, and the quotient bijection with `{H : AddSubgroup G // IsAddCyclic H}`.
- `ZMod.addOrderOf_eq_div_gcd`, `ZMod.addOrderOf_prod_eq_lcm`: element order formulas in $\mathbb{Z}/N\mathbb{Z}$ and $\mathbb{Z}/N_1\mathbb{Z} \times \mathbb{Z}/N_2\mathbb{Z}$.
- `ZMod.addSubgroupOrderIsoDivisors`, `ZMod.le_addSubgroup_iff_natCard_dvd`, `ZMod.zmultiples_div_le_zmultiples_div_iff`, `ZMod.covBy_addSubgroup_iff`, `ZMod.zmultiples_div_covBy_zmultiples_div_iff`, `AddCommGroup.covBy_zmultiples_iff_exists_primeFactors`, `AddCommGroup.covBy_zmultiples_iff`: subgroup–divisor order isomorphism for `ZMod N` and prime-index Hasse covering characterizations.
- `ZMod.natCard_cyclicAddSubgroup_prod_cell`, `ZMod.natCard_cyclicAddSubgroup_prod`, `ZMod.natCard_quotient_sameZMultiples_prod`: cell-level $\varphi(\gcd(D_1, D_2))$ count and Hampejs–Tóth cyclic subgroup enumeration for $\mathbb{Z}/N_1\mathbb{Z} \times \mathbb{Z}/N_2\mathbb{Z}$.
- `ZMod.natCard_cyclicAddSubgroup_prod_of_coprime`, `ZMod.sum_divisors_totient_gcd_self`, `ZMod.natCard_cyclicAddSubgroup_prod_self`, `ZMod.natCard_cyclicAddSubgroup_prod_prime_pow`, `ZMod.natCard_cyclicAddSubgroup_prod_prime_pow_rat`, `ZMod.natCard_cyclicAddSubgroup_prod_prime`: coprime, diagonal-square, prime-power square, and prime-square specializations.
- Concrete `[Nontrivial]` witnesses on $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/3\mathbb{Z}$, $\mathbb{Z}/4\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$, $\mathbb{Z}/4\mathbb{Z}$, and $\mathbb{Z}/30\mathbb{Z} \times \mathbb{Z}/30\mathbb{Z}$.

**Sources**: [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*; [Butler 1994](https://doi.org/10.1090/memo/0539), *Subgroup lattices and symmetric functions*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Zero-Sum-Free Sequences and Davenport's Constant of Finite Abelian Groups

`PaperLib.GroupTheory.FiniteAbelian.Davenport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteAbelian/Davenport.lean) · 78 public theorems · 10 definitions · 872 lines

Flags: 2 formalization caveats

Foundational theory of zero-sum-free finite sequences in additive commutative monoids, one-product-free finite sequences in multiplicative commutative monoids, and Davenport's constant $D(G)$ of finite abelian groups, including the prefix-sum pigeonhole bound, cyclic evaluations, homomorphism monotonicity, short-exact subgroup--quotient extension inequalities, and finite product bounds.

**Main declarations**

- **Zero-sum-free and one-product-free sequences**: `AddCommMonoid.IsZeroSumFree`, `AddCommMonoid.isZeroSumFree_zero`, `AddCommMonoid.isZeroSumFree_one_iff`, `AddCommMonoid.IsZeroSumFree.ne_zero`, `AddCommMonoid.IsZeroSumFree.comp_injective`, `AddCommMonoid.IsZeroSumFree.of_map`, `AddCommMonoid.IsZeroSumFree.map_of_injective`, `AddEquiv.isZeroSumFree_comp_iff`, `AddCommMonoid.isZeroSumFree_const_one_zmod`, `AddCommMonoid.isZeroSumFree_fin_three_zmod_four`, `AddCommMonoid.not_isZeroSumFree_fin_four_zmod_four`, `CommMonoid.IsOneProdFree`, `CommMonoid.isZeroSumFree_ofMul_comp_iff`, `CommMonoid.isOneProdFree_ofAdd_comp_iff`, `MulEquiv.isOneProdFree_comp_iff`.
- **Pigeonhole bound, Davenport's constant, and cyclic evaluation**: `AddCommGroup.not_isZeroSumFree_of_card_le`, `AddCommGroup.davenportConstant`, `AddCommGroup.davenportConstant_pos`, `AddCommGroup.one_le_davenportConstant`, `AddCommGroup.not_isZeroSumFree_of_davenportConstant_le`, `AddCommGroup.exists_isZeroSumFree_of_lt_davenportConstant`, `AddCommGroup.exists_isZeroSumFree_davenportConstant_sub_one`, `AddCommGroup.davenportConstant_le_iff`, `AddCommGroup.lt_davenportConstant_iff`, `AddCommGroup.davenportConstant_eq_iff`, `AddCommGroup.davenportConstant_le_card`, `AddCommGroup.davenportConstant_eq_one_iff`, `AddCommGroup.davenportConstant_eq_one_iff_card_eq_one`, `AddCommGroup.davenportConstant_congr`, `AddCommGroup.davenportConstant_zmod`, `IsAddCyclic.davenportConstant_eq_card`.
- **Monotonicity, short-exact extensions, Product & `Pi` bounds, and `CommGroup` API**: `AddCommGroup.davenportConstant_le_of_injective`, `AddCommGroup.davenportConstant_addSubgroup_le`, `AddCommGroup.davenportConstant_le_of_surjective`, `AddCommGroup.davenportConstant_quotient_le`, `AddCommGroup.add_davenportConstant_le_succ`, `AddCommGroup.add_davenportConstant_sub_one_le`, `AddCommGroup.davenportConstant_le_mul_quotient`, `AddCommGroup.add_davenportConstant_sub_one_le_prod`, `AddCommGroup.davenportConstant_prod_le_mul`, `AddCommGroup.one_add_sum_davenportConstant_sub_one_le_pi`, `AddCommGroup.davenportConstant_pi_le_prod`, `AddCommGroup.one_add_sum_sub_one_le_davenportConstant_pi_zmod`, `CommGroup.davenportConstant`, `IsCyclic.davenportConstant_eq_card`, `CommGroup.add_davenportConstant_sub_one_le`, `CommGroup.davenportConstant_le_mul_quotient`.

**Sources**: [Olson 1969](https://doi.org/10.1016/0022-314x(69)90021-3), *A combinatorial problem on finite Abelian groups, I*; [Gao & Geroldinger 2006](https://doi.org/10.1016/j.exmath.2006.07.002), *Zero-sum problems in finite abelian groups: A survey*; [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*


### Davenport's Constant of Finite Abelian Groups of Rank at Most Two

`PaperLib.GroupTheory.FiniteAbelian.DavenportRankTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteAbelian/DavenportRankTwo.lean) · 6 public theorems · 3 definitions · 434 lines

This module proves unconditionally that Davenport's constant $D(G)$ coincides with the invariant-factor zero-sum bound $D^*(G) = 1 + \sum_{i=1}^r (d_i - 1)$ for every finite abelian group $G$ of minimal generator rank at most $2$ (Olson, 1969; van Emde Boas–Kruyswijk, 1969), together with the divisibility-chain cyclic-product formula $D(\mathbb{Z}/n_1\mathbb{Z} \times \mathbb{Z}/n_2\mathbb{Z}) = n_1 + n_2 - 1$ ($n_1 \mid n_2$), the general binary cyclic-product formula via $\gcd$ and $\mathrm{lcm}$, and the multiplicative counterpart for `CommGroup`.

**Main declarations**

- `AddCommGroup.exists_nonempty_zero_sum_card_le_prime_zmod_prod`: bounded-length zero-sum theorem $\eta(\mathbb{Z}/p\mathbb{Z} \times \mathbb{Z}/p\mathbb{Z}) \le 3p - 2$ for prime $p$.
- `AddCommGroup.davenportConstant_zmod_prod_zmod_of_dvd`: exact Davenport constant $D(\mathbb{Z}/n_1\mathbb{Z} \times \mathbb{Z}/n_2\mathbb{Z}) = n_1 + n_2 - 1$ for $0 < n_1$, $0 < n_2$, and $n_1 \mid n_2$.
- `AddCommGroup.davenportConstant_zmod_prod_zmod`: exact Davenport constant $D(\mathbb{Z}/a\mathbb{Z} \times \mathbb{Z}/b\mathbb{Z}) = \gcd(a, b) + \mathrm{lcm}(a, b) - 1$ for $0 < a$ and $0 < b$.
- `AddCommGroup.davenportConstant_eq_invariantFactorDavenportBound_of_rank_le_two`: $D(G) = D^*(G)$ for every finite additive abelian group $G$ with $\mathrm{rk}(G) \le 2$.
- `CommGroup.davenportConstant_eq_invariantFactorDavenportBound_of_rank_le_two`: multiplicative counterpart for every finite commutative group $G$ with $\mathrm{rk}(G) \le 2$.
- `AddCommGroup.davenportConstant_zmod_two_prod_zmod_six`: composite rank-$2$ witness $D(\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}) = 7$.

**Sources**: [Olson 1969](https://doi.org/10.1016/0022-314x(69)90037-7), *A combinatorial problem on finite Abelian groups, II*; [Gao & Geroldinger 2006](https://doi.org/10.1016/j.exmath.2006.07.002), *Zero-sum problems in finite abelian groups: A survey*; [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*


### Generating Diameter of Finite Abelian Groups by Addition Only

`PaperLib.GroupTheory.FiniteAbelian.GeneratingDiameter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteAbelian/GeneratingDiameter.lean) · 32 public theorems · 4 definitions · 1,210 lines

Flags: 3 formalization caveats

This module develops the theory of generating finite abelian groups by addition only (without taking inverses), following B. Klopsch and V. F. Lev, "Generating abelian groups by addition only", *Forum Mathematicum* 21(1), 23--41 (2009), under standard Lean axioms.

**Main declarations**

- `AddCommGroup.boundedSums`, `AddCommGroup.addSubmonoid_closure_eq_top_iff_addSubgroup_closure_eq_top`, `AddCommGroup.exists_boundedSums_eq_univ`: sums of at most $k$ elements from $H$ and finite saturation for subgroup-generating sets.
- `AddCommGroup.genDiamWith`, `AddCommGroup.genDiam`: generating diameter of a subset $H$ and worst-case generating diameter $\mathrm{diam}^+(G)$ over all generating subsets.
- `AddCommGroup.genDiam_eq_sum_invariantFactors_sub_one`: the Klopsch--Lev invariant-factor formula $\mathrm{diam}^+(G) = \sum (d_i - 1)$, with corollaries `AddCommGroup.genDiam_eq_zero_iff`, `AddCommGroup.genDiam_pos_of_nontrivial`, `AddCommGroup.genDiam_le_card_sub_one`, `AddCommGroup.genDiam_zmod`, and `AddCommGroup.genDiam_klein`.
- `AddCommGroup.maxGenSetCardAtDiam`, `ZMod.maxGenSetCardAtDiam_eq`, `ZMod.maxGenSetCardAtDiam_half_add_one`: extremal cardinality of generating subsets at prescribed generating diameter and exact evaluation on $\mathbb{Z}/\delta\mathbb{Z}$.

**Sources**: [Klopsch & Lev 2009](https://doi.org/10.1515/forum.2009.002), *Generating abelian groups by addition only*; [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*


### Coset Helly Dimension of Groups and Exact Rank Formula for Finite Abelian Groups

`PaperLib.GroupTheory.FiniteAbelian.HellyDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteAbelian/HellyDimension.lean) · 66 public theorems · 4 definitions · 950 lines

Flags: 1 formalization caveat

This module develops left cosets as subsets (`Group.IsCoset`, `AddGroup.IsCoset`), the $d$-Helly property for finite families of cosets (`Group.HasCosetHellyBound`, `AddGroup.HasCosetHellyBound`), the coset Helly dimension $\kappa(G)$ (`Group.cosetHellyDim`, `AddGroup.cosetHellyDim`), functorial monotonicity along subgroups and surjective homomorphisms, the coprime direct-product maximum law, and the Domokos--Szabó theorem $\kappa(G) = 1 + \mathrm{rk}(G)$ for every finite abelian group $G$.

**Main declarations**

- `Group.IsCoset`, `AddGroup.IsCoset`: left cosets $g H = \{x \in G \mid g^{-1} x \in H\}$ and $x + H = \{y \in G \mid -x + y \in H\}$, `Pointwise` characterization, nonempty intersection closure, and homomorphism image/preimage functoriality.
- `Group.HasCosetHellyBound`, `AddGroup.HasCosetHellyBound`: $d$-Helly property for cosets, with `Fintype` and contrapositive characterizations (`hasCosetHellyBound_iff_fintype`, `hasCosetHellyBound_iff_nonempty_iInter`).
- `Group.cosetHellyDim`, `AddGroup.cosetHellyDim`: coset Helly dimension $\kappa(G)$, guarded `sInf` API, isomorphism invariance, subgroup and surjective-quotient monotonicity, and coprime product maximum law (`cosetHellyDim_prod_of_coprime`).
- `AddCommGroup.hasCosetHellyBound_one_add_rank`, `AddCommGroup.cosetHellyDim_eq_one_add_rank`, `CommGroup.hasCosetHellyBound_one_add_rank`, `CommGroup.cosetHellyDim_eq_one_add_rank`: exact formula $\kappa(G) = 1 + \mathrm{rk}(G)$ for finite abelian groups.
- `AddCommGroup.cosetHellyDim_le_two_iff_isAddCyclic`, `CommGroup.cosetHellyDim_le_two_iff_isCyclic`, `AddCommGroup.cosetHellyDim_zmod_six`, `AddCommGroup.cosetHellyDim_zmod_two_prod_zmod_six`: cyclic criterion and concrete evaluations.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Hillar–Rhea Automorphism Counting Formula for Finite Abelian Groups

`PaperLib.GroupTheory.FiniteAbelian.HillarRhea` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteAbelian/HillarRhea.lean) · 27 public theorems · 4 definitions · 564 lines

Exact cardinality formulas for automorphism groups of finite additive abelian groups in the non-decreasing prime-power exponent convention of Hillar and Rhea (2007):

1. **Structural block-boundary indices**: 1-indexed upper and lower block-boundary indices `AddCommGroup.hillarRheaMaxIdx` ($d_k = |\{l \mid e_l \le e_k\}|$) and `AddCommGroup.hillarRheaMinIdx` ($c_k = |\{l \mid e_l < e_k\}| + 1$), together with exact monotonicity, constant-tuple, strict-monotonicity, and block-interval characterizations.
2. **Hillar–Rhea $p$-group formula**: `AddCommGroup.card_addAut_pi_zmod_prime_pow_hillarRhea`, expressing $|\mathrm{AddAut}(\prod_{k=0}^{r-1} \mathbb{Z}/p^{e_k}\mathbb{Z})|$ for prime $p$ and $1 \le e_0 \le \cdots \le e_{r-1}$ as a three-product formula in $d_k$ and $c_k$, together with homocyclic and elementary-abelian specializations.
3. **Primary-component factorization and concrete evaluations**: pairwise-coprime indexed product multiplicativity `AddAut.card_pi_of_pairwise_coprime`, primary Sylow product factorization `AddCommGroup.card_addAut_eq_prod_primaryComponent`, and concrete evaluations on $\mathbb{Z}/3\mathbb{Z} \times \mathbb{Z}/3\mathbb{Z}$, $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/4\mathbb{Z}$, and $\mathbb{Z}/6\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$.

**Main declarations**

- **Structural block-boundary indices**: `AddCommGroup.hillarRheaMaxIdx`, `AddCommGroup.hillarRheaMaxIdx_def`, `AddCommGroup.hillarRheaMaxIdx_le`, `AddCommGroup.hillarRheaMaxIdx_eq_of_eq`, `AddCommGroup.hillarRheaMaxIdx_const`, `AddCommGroup.sub_hillarRheaMaxIdx_eq_card_filter_lt`, `AddCommGroup.lt_hillarRheaMaxIdx_iff_of_monotone`, `AddCommGroup.le_hillarRheaMaxIdx_of_monotone`, `AddCommGroup.hillarRheaMaxIdx_of_strictMono`, `AddCommGroup.hillarRheaMinIdx`, `AddCommGroup.hillarRheaMinIdx_def`, `AddCommGroup.one_le_hillarRheaMinIdx`, `AddCommGroup.hillarRheaMinIdx_le`, `AddCommGroup.hillarRheaMinIdx_eq_of_eq`, `AddCommGroup.hillarRheaMinIdx_const`, `AddCommGroup.add_one_sub_hillarRheaMinIdx_eq_card_filter_le`, `AddCommGroup.hillarRheaMinIdx_le_add_one_iff_of_monotone`, `AddCommGroup.hillarRheaMinIdx_le_of_monotone`, `AddCommGroup.hillarRheaMinIdx_of_strictMono`, `AddCommGroup.hillarRheaMinIdx_le_hillarRheaMaxIdx_of_monotone`, `AddCommGroup.eq_iff_hillarRheaMinIdx_le_and_le_hillarRheaMaxIdx`.
- **Hillar–Rhea $p$-group theorem and homocyclic corollaries**: `AddCommGroup.card_addAut_pi_zmod_prime_pow_hillarRhea`, `AddCommGroup.card_addAut_fin_pi_zmod_prime_pow`, `AddCommGroup.card_addAut_fin_pi_zmod_prime`.
- **Primary-component factorization and concrete evaluations**: `AddAut.card_pi_of_pairwise_coprime`, `AddCommGroup.card_addAut_eq_prod_primaryComponent`, `AddCommGroup.card_addAut_zmod_three_prod_zmod_three`, `AddCommGroup.card_addAut_zmod_two_prod_zmod_four`, `AddCommGroup.card_addAut_zmod_six_prod_zmod_six`.

**Sources**: [Hillar & Rhea 2007](https://doi.org/10.1080/00029890.2007.11920485), *Automorphisms of Finite Abelian Groups*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Canonical Invariant Factors of Finite Abelian Groups

`PaperLib.GroupTheory.FiniteAbelian.InvariantFactors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteAbelian/InvariantFactors.lean) · 53 public theorems · 12 definitions · 904 lines

This module establishes the canonical invariant-factor decomposition of finite abelian groups, explicit Bézout GCD--LCM cyclic recombination, and invariant-factor formulas for group order, exponent, cyclicity, and minimal generator rank, together with multiplicative counterparts.

**Main declarations**

- `ZMod.prodGcdLcmAddEquiv`: computable Bézout GCD--LCM cyclic recombination $\mathbb{Z}/a\mathbb{Z} \times \mathbb{Z}/b\mathbb{Z} \simeq_+ \mathbb{Z}/\gcd(a, b)\mathbb{Z} \times \mathbb{Z}/\mathrm{lcm}(a, b)\mathbb{Z}$.
- `AddCommGroup.IsInvariantFactorChain`: divisibility chain $1 < d_1 \mid \cdots \mid d_r$.
- `AddCommGroup.invariantFactors`, `AddCommGroup.existsUnique_invariantFactors`, `AddCommGroup.nonempty_addEquiv_iff_invariantFactors_eq`: canonical invariant factors and isomorphism classification.
- `AddCommGroup.prod_invariantFactors`, `AddCommGroup.getLastD_invariantFactors_eq_exponent`, `AddCommGroup.isAddCyclic_iff_length_invariantFactors_le_one`, `AddCommGroup.rank_eq_length_invariantFactors`: order, exponent, cyclicity, and rank formulas (alongside `AddGroup.exponent_dvd_nat_card` and `AddMonoid.exists_addOrderOf_eq_exponent`).
- `CommGroup.invariantFactors`, `CommGroup.existsUnique_invariantFactors`, `CommGroup.nonempty_mulEquiv_iff_invariantFactors_eq`: multiplicative counterparts (alongside `Group.exponent_dvd_nat_card` and `Monoid.exists_orderOf_eq_exponent`).

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*


### Invariant Factors and `GL_n(ℤ)`-Orbits of Sublattices of `ℤ^n`

`PaperLib.GroupTheory.FiniteAbelian.LatticeInvariantFactors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteAbelian/LatticeInvariantFactors.lean) · 26 public theorems · 11 definitions · 1,403 lines

This module develops the Smith normal form divisibility chain and `GL_n(ℤ)`-orbit classification for `ℤ`-submodules of `Fin n → ℤ`.

**Main results**

- `Submodule.snfChain`, `Submodule.snfChain_eq_iff_exists_glInt_map_eq` — canonical SNF chain `1 ≤ d₁ ∣ ⋯ ∣ dᵣ` (`r ≤ n`) classifying `GL_n(ℤ)`-orbits of submodules of `Fin n → ℤ`.
- `Submodule.snfChain_eq_of_forall_quotient_smul_addEquiv` — determination of `snfChain` from the finite quotients `(Fin n → ℤ) ⧸ (M ⊔ (m : ℤ) • ⊤)` for all `m > 0`.
- `Submodule.invariantFactors_quotient_of_snfChain`, `Submodule.index_eq_prod_snfChain`, `Submodule.finiteIndex_glInt_invariant_iff_eq_smul_top` — invariant factors, index, and `GL_n(ℤ)`-invariant finite-index sublattices `(m : ℤ) • ⊤`.
- `Submodule.card_index_prime_eq_geomSum`, `Submodule.card_index_prime_eq_div`, `Submodule.finite_finiteIndex_of_index_eq`, `Submodule.glIntOrbitQuotientEquivInvariantFactorChain` — prime-index count, finiteness, and `GL_n(ℤ)`-orbit classification at fixed positive index `m`.
- All results are proved under standard Lean axioms.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Isomorphic Subgroup Counts, Maximal-Order Cyclic Quotients, and Bounded-Exponent Torsion

`PaperLib.GroupTheory.FiniteAbelian.MaximalCyclicQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteAbelian/MaximalCyclicQuotient.lean) · 32 public theorems · 12 definitions · 963 lines

Reusable structure and counting theory for finite additive abelian groups:

1. **Isomorphic subgroup counts & primary multiplicativity**: `AddCommGroup.isoSubgroupCount`, `AddCommGroup.zmodPowSubgroupCount`, coprime product multiplicativity, and primary factorization.
2. **Maximal-exponent cyclic summand splitting & quotient uniqueness**: every cyclic subgroup $C \le G$ of order $\exp(G)$ in a finite additive abelian group $G$ splits as a direct summand ($G \simeq_+ C \times (G / C)$), so all quotients $G / C$ by cyclic subgroups of order $\exp(G)$ are isomorphic, with a sharpness counterexample on $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/4\mathbb{Z}$.
3. **Bounded-exponent torsion & maximal homocyclic divisor**: `AddCommGroup.nsmulKerSubgroup G d` and, for finite $G$ annihilated by $n > 0$ and any $M \in \mathbb{N}$, a divisor $d \mid n$ with $\exp(G[d]) = d$, a copy of $(\mathbb{Z}/d\mathbb{Z})^M$ in $G[d]$, and $|G| \le n^{M - 1}\,|G[d]|$.

**Main declarations**

- `AddCommGroup.isoSubgroupCount`, `AddCommGroup.isoSubgroupCount_prod_of_areCoprime`, `AddCommGroup.isoSubgroupCount_eq_prod_primaryComponent`, `AddCommGroup.zmodPowSubgroupCount`, `AddCommGroup.zmodPowSubgroupCount_eq_prod_primeFactors`.
- `AddCommGroup.exists_isCompl_of_isAddCyclic_card_eq_exponent`, `AddCommGroup.nonempty_addEquiv_prod_quotient_of_isAddCyclic_card_eq_exponent`, `AddCommGroup.nonempty_quotient_addEquiv_of_isAddCyclic_card_eq_exponent`, `AddCommGroup.nonempty_quotient_addEquiv_of_addEquiv_zmod_exponent`, `AddCommGroup.isoSubgroupCount_quotient_eq_of_isAddCyclic_card_eq_exponent`, `AddCommGroup.zmodPowSubgroupCount_quotient_eq_of_addEquiv_zmod_exponent`, `AddCommGroup.exists_isAddCyclic_nonMaximal_isEmpty_quotient_addEquiv`.
- `AddCommGroup.nsmulKerSubgroup`, `AddEquiv.nsmulKerSubgroupCongr`, `AddCommGroup.exponent_nsmulKerSubgroup_dvd`, `AddCommGroup.exists_divisor_nsmulKerSubgroup_card_bound`, `AddCommGroup.zmodPowSubgroupCount_zmod_six_six_one`, `AddCommGroup.zmodPowSubgroupCount_klein_two_one`.

**Sources**: [Butler 1994](https://doi.org/10.1090/memo/0539), *Subgroup lattices and symmetric functions*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Fuchs 1970](https://openalex.org/W591591544), *Infinite Abelian Groups*


### The Invariant-Factor Bound, Olson's Theorem, and the Non-Cyclic Davenport Gap

`PaperLib.GroupTheory.FiniteAbelian.Olson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteAbelian/Olson.lean) · 29 public theorems · 2 definitions · 668 lines

This module completes the zero-sum and Davenport-constant theory for finite abelian groups by introducing the invariant-factor zero-sum bound $D^*(G)$, proving Olson's alternating zero-sum congruence and the exact Davenport constant of finite abelian $p$-groups (both in cyclic-product and intrinsic Ulm–Kaplansky form), and establishing the extremal cyclicity characterization $D(G) = |G| \iff G \text{ is cyclic}$ together with the sharp universal three-quarters non-cyclic bound $4\,D(G) \le 3\,|G|$ and its Klein-four equality witness $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$.

**Main declarations**

- **Invariant-factor zero-sum bound $D^*(G)$**: `AddCommGroup.invariantFactorDavenportBound`, `AddCommGroup.invariantFactorDavenportBound_def`, `AddCommGroup.invariantFactorDavenportBound_pos`, `AddCommGroup.one_le_invariantFactorDavenportBound`, `AddCommGroup.invariantFactorDavenportBound_eq_one_iff`, `AddCommGroup.invariantFactorDavenportBound_congr`, `AddCommGroup.invariantFactorDavenportBound_zmod`, `IsAddCyclic.invariantFactorDavenportBound_eq_card`, `AddCommGroup.invariantFactorDavenportBound_le_davenportConstant`, `CommGroup.invariantFactorDavenportBound`, `IsCyclic.invariantFactorDavenportBound_eq_card`, `CommGroup.invariantFactorDavenportBound_le_davenportConstant`.
- **Olson's congruence and exact $p$-group Davenport formulas**: `AddCommGroup.sum_neg_one_pow_card_filter_sum_eq_zero`, `AddCommGroup.davenportConstant_pi_zmod_prime_pow`, `AddCommGroup.davenportConstant_zmod_prime_pow_prod`, `IsAddPGroup.davenportConstant_eq_invariantFactorDavenportBound`, `IsAddPGroup.invariantFactorDavenportBound_eq_one_add_sum_ulmInvariant`, `IsAddPGroup.davenportConstant_eq_one_add_sum_ulmInvariant`, `IsPGroup.davenportConstant_eq_invariantFactorDavenportBound`.
- **Extremal cyclicity, three-quarters non-cyclic bound, and Klein-four sharpness**: `AddCommGroup.four_mul_davenportConstant_le_three_mul_card_of_not_isAddCyclic`, `AddCommGroup.davenportConstant_eq_card_iff_isAddCyclic`, `CommGroup.four_mul_davenportConstant_le_three_mul_card_of_not_isCyclic`, `CommGroup.davenportConstant_eq_card_iff_isCyclic`, `AddCommGroup.davenportConstant_zmod_two_prod_zmod_two`, `AddCommGroup.not_isAddCyclic_zmod_two_prod_zmod_two`, `AddCommGroup.four_mul_davenportConstant_zmod_two_prod_zmod_two`.

**Sources**: [Olson 1969](https://doi.org/10.1016/0022-314x(69)90021-3), *A combinatorial problem on finite Abelian groups, I*; [Gao 1996](https://doi.org/10.1006/jnth.1996.0067), *A Combinatorial Problem on Finite Abelian Groups*; [Gao & Geroldinger 2006](https://doi.org/10.1016/j.exmath.2006.07.002), *Zero-sum problems in finite abelian groups: A survey*; [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*


### Finite Approximation for Elementary Abelian $p$-Groups and Coordinate-Vanishing Criteria

`PaperLib.GroupTheory.FiniteAbelian.PGroupApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteAbelian/PGroupApproximation.lean) · 9 public theorems · 4 definitions · 1,151 lines

This module constructs uniform coordinate-finite-approximation subgroups in finite powers $\mathrm{Fin}\,t \to A$ of finite elementary abelian $p$-groups (in both additive and multiplicative form, and in `Module (ZMod p) A` form), together with join-top, lattice-complement, and coordinate-kernel union criteria over Mathlib's `Subgroup.pi` / `AddSubgroup.pi`:

1. **Lattice-complement and coordinate-kernel criteria**: `Subgroup.mul_eq_univ_of_sup_eq_top`, `Subgroup.isCompl_iff_unique_mul`, and `Subgroup.subset_iUnion_ker_evalMonoidHom_iff` (with `@[to_additive]` counterparts) characterize join-top, lattice complements, and vanishing in at least one coordinate.
2. **Additive finite-approximation theorem** (`AddCommGroup.exists_addSubgroup_approximation_pGroup` and `AddCommGroup.exists_addSubgroup_approximation_pGroup_of_module`): for any prime $p$, finite elementary abelian $p$-group $A$ of $\mathbb{F}_p$-dimension $d$, and $k \in \mathbb{N}$, taking $r = \max(1, k)$, $m = \max(k, d r) + 1$, and $X$ the set of leading-one normalized vectors in $\mathbb{F}_p^m$ (so $t = |X| \ge m > k$), the $A$-linear span $R \le (\mathrm{Fin}\,t \to A)$ of evaluations of degree-$r$ homogeneous polynomials on $X$ is diagonally $\mathrm{End}(A)$-invariant, satisfies $\forall f \in R,\, \exists j,\, f(j) = 0$ (by Chevalley–Warning on $d$ forms of degree $\le r$ in $m > d r$ variables), and for every $J \subseteq \mathrm{Fin}\,t$ with $|J| \le k$ admits an enlarged subset $J' \supseteq J$ with $R \oplus \mathrm{AddSubgroup.pi}\,(J')\,(\lambda \_ \mapsto \bot) = A^t$ and an explicit $\mathbb{Z}$-matrix retraction $\pi : A^t \to \mathrm{AddSubgroup.pi}\,(J')\,(\lambda \_ \mapsto \bot)$ with $\ker(\pi) = R$.
3. **Multiplicative transport and evaluation formulas**: `CommGroup.exists_subgroup_approximation_pGroup` transports the additive theorem along `Additive`/`Multiplicative`, and `CommGroup.exists_subgroup_approximation_pGroup_apply_eval` computes $\pi(f)_j = \prod_i f_i^{n_{i j}}$ and the diagonal evaluation $\pi(\mathrm{const}\,c) = \prod_{j \notin J'} \mathrm{mulSingle}\,j\,(c^{\sum_i n_{i j}})$.
4. **Nontrivial witnesses**: `AddCommGroup.exists_addSubgroup_approximation_zmod_two_prod` and `CommGroup.exists_subgroup_approximation_multiplicative_zmod_two_prod` instantiate the theorems on the rank-$2$ elementary abelian $2$-group $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$.

**Main declarations**

- **Lattice and coordinate-kernel criteria**: `Subgroup.mul_eq_univ_of_sup_eq_top`, `AddSubgroup.add_eq_univ_of_sup_eq_top`, `Subgroup.isCompl_iff_unique_mul`, `AddSubgroup.isCompl_iff_unique_add`, `Subgroup.subset_iUnion_ker_evalMonoidHom_iff`, `AddSubgroup.subset_iUnion_ker_evalAddMonoidHom_iff`.
- **Main approximation theorems**: `AddCommGroup.exists_addSubgroup_approximation_pGroup`, `AddCommGroup.exists_addSubgroup_approximation_pGroup_of_module`, `CommGroup.exists_subgroup_approximation_pGroup`, `CommGroup.exists_subgroup_approximation_pGroup_apply_eval`, `AddCommGroup.exists_addSubgroup_approximation_pGroup_apply_eval`.
- **Nontrivial witnesses**: `AddCommGroup.exists_addSubgroup_approximation_zmod_two_prod`, `CommGroup.exists_subgroup_approximation_multiplicative_zmod_two_prod`.

**Sources**: [Fuchs 1970](https://openalex.org/W591591544), *Infinite Abelian Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Primary Sylow Decomposition, Finite Ulm–Kaplansky Invariants, and Elementary Divisors

`PaperLib.GroupTheory.FiniteAbelian.PrimaryUlm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteAbelian/PrimaryUlm.lean) · 72 public theorems · 17 definitions · 1,022 lines

Canonical primary Sylow decomposition, Ulm filtration and finite Ulm–Kaplansky invariants, and multi-prime elementary-divisor uniqueness and isomorphism theorems for finite additive abelian groups, building on `Mathlib.GroupTheory.FiniteAbelian.Basic` and `TauCeti`.

**Main declarations**

- **Multiple subgroups and order identity**: `AddCommGroup.nsmulSubgroup`, `AddEquiv.nsmulSubgroupCongr`, `AddCommGroup.nsmulSubgroupProdEquiv`, `AddCommGroup.nsmulSubgroupPiEquiv`, `AddCommGroup.card_nsmulSubgroup_mul_card_torsionBy`.
- **Primary Sylow decomposition**: `AddCommGroup.primaryComponent_eq_torsionBy_pow_factorization`, `TauCeti.AddCommGroup.natCard_primaryComponent`, `AddCommGroup.primaryComponent_eq_bot_of_not_dvd`, `AddCommGroup.primaryComponentDirectSumEquiv`, `TauCeti.AddCommGroup.primaryDecomposition`, `AddCommGroup.primaryDecomposition_single`, `AddCommGroup.primaryDecomposition_symm_coe`, `AddEquiv.primaryComponentCongr`, `AddCommGroup.nonempty_addEquiv_iff_forall_prime_primaryComponent`.
- **$p$-rank, Ulm filtration, quotients, and invariants**: `AddCommGroup.pRank`, `AddCommGroup.ulmSubgroup`, `AddCommGroup.UlmQuotient`, `AddCommGroup.ulmQuotientMk`, `AddCommGroup.ulmInvariant`, `AddEquiv.ulmSubgroupCongr`, `AddEquiv.ulmQuotientCongr`, `AddCommGroup.ulmQuotientProdEquiv`, `AddCommGroup.ulmQuotientPiEquiv`, `AddCommGroup.card_ulmSubgroup_zmod`, `AddCommGroup.ulmInvariant_zmod`, `AddCommGroup.ulmInvariant_zmod_prime_pow`, `AddCommGroup.ulmInvariant_prod`, `AddCommGroup.ulmInvariant_pi`, `AddCommGroup.ulmInvariant_eq_zero_of_le_factorization`, `AddCommGroup.sum_ulmInvariant_eq_pRank`, `AddCommGroup.exists_pi_zmod_prime_pow_pos_addEquiv`, `AddCommGroup.sum_succ_mul_ulmInvariant_eq_factorization`.
- **Classification and order-$4$ separation**: `AddCommGroup.exists_equiv_prime_pow_of_addEquiv`, `AddCommGroup.nonempty_addEquiv_iff_forall_prime_ulmInvariant_eq`, `AddCommGroup.ulmInvariant_zmod_four_two_zero`, `AddCommGroup.ulmInvariant_zmod_four_two_one`, `AddCommGroup.ulmInvariant_klein_two_zero`, `AddCommGroup.ulmInvariant_klein_two_one`, `AddCommGroup.nontrivial_and_card_zmod_four_and_klein`, `AddCommGroup.isEmpty_addEquiv_zmod_four_prod_zmod_two`.

**Sources**: [Fuchs 1970](https://openalex.org/W591591544), *Infinite Abelian Groups*; [Kaplansky 1954](https://openalex.org/W1551313231), *Infinite Abelian groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Character Exactness, Subgroup--Quotient Duality, Converse of Lagrange, and Frattini Structure

`PaperLib.GroupTheory.FiniteAbelian.SubgroupDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteAbelian/SubgroupDuality.lean) · 49 public theorems · 5 definitions · 763 lines

This module develops contravariant character duality for finite abelian groups, subgroup--quotient self-duality (Hall--Macdonald duality), subgroup rank monotonicity, the converse of Lagrange's theorem, the prime-power intersection formula for the Frattini subgroup of arbitrary abelian groups and abelian `p`-groups, and the quaternion non-abelian sharpness counterexample `QuaternionGroup 2`.

**Main declarations**

- `MonoidHom.dualHom`: contravariant dual homomorphism `(K →* Mˣ) →* (G →* Mˣ)` induced by precomposing characters with `f : G →* K`, with `MonoidHom.dualHom_def`, `MonoidHom.dualHom_apply`, `MonoidHom.dualHom_id`, `MonoidHom.dualHom_comp`, `MonoidHom.dualHom_one`, `MonoidHom.dualHom_mul`, `MonoidHom.dualHom_inv`, `MonoidHom.dualHom_pow`, and `MonoidHom.mem_ker_dualHom_iff`.
- `MulEquiv.dualMulEquiv`: contravariant character-group isomorphism `(K →* Mˣ) ≃* (G →* Mˣ)` induced by `e : G ≃* K`.
- `CommGroup.quotientAnnihilatorMulEquiv`: canonical group isomorphism `((G →* Mˣ) ⧸ (subgroupOrderIsoSubgroupMonoidHom G M H).ofDual) ≃* (H →* Mˣ)` induced by character restriction to `H ≤ G`, with `CommGroup.quotientAnnihilatorMulEquiv_mk`, `CommGroup.quotientAnnihilatorMulEquiv_symm_domRestrict`, and `CommGroup.domRestrict_quotientAnnihilatorMulEquiv_symm`.
- `CommGroup.annihilatorMulEquivQuotientDual`: canonical group isomorphism `(subgroupOrderIsoSubgroupMonoidHom G M H).ofDual ≃* ((G ⧸ H) →* Mˣ)` identifying the annihilator of `H` with the character group of `G ⧸ H`, with `CommGroup.annihilatorMulEquivQuotientDual_apply_mk` and `CommGroup.coe_annihilatorMulEquivQuotientDual_symm_apply`.
- `MonoidHom.ker_dualHom_eq_annihilator_range`, `MonoidHom.range_dualHom_eq_annihilator_ker`, `MonoidHom.surjective_dualHom_iff_injective`, `MonoidHom.injective_dualHom_iff_surjective`, and `MonoidHom.mulExact_dualHom_iff`: kernel--image annihilator adjointness and Pontryagin exactness for homomorphisms between finite abelian groups.
- `CommGroup.annihilator_pow_range_eq_pow_ker` and `CommGroup.annihilator_pow_ker_eq_pow_range`: annihilator duality between `n`-th power subgroups and `n`-torsion subgroups.
- `CommGroup.nonempty_subgroupOrderIsoDual`, `AddCommGroup.nonempty_addSubgroupOrderIsoDual`: self-duality of the subgroup lattice of any finite abelian group.
- `CommGroup.exists_subgroup_mulEquiv_quotient_and_quotient_mulEquiv`, `AddCommGroup.exists_addSubgroup_addEquiv_quotient_and_quotient_addEquiv`: Hall--Macdonald subgroup--quotient duality (`K ≃* G ⧸ H` and `G ⧸ K ≃* H` simultaneously).
- `Group.rank_subgroup_le`, `AddGroup.rank_addSubgroup_le`, `Group.rank_le_of_injective`, `AddGroup.rank_le_of_injective`: monotonicity of minimal generator rank for subgroups and injective homomorphisms of finite abelian groups.
- `Group.IsNilpotent.exists_normal_card_eq_of_dvd_card`, `AddCommGroup.exists_addSubgroup_card_eq_of_dvd`: converse of Lagrange's theorem for finite abelian groups.
- `CommGroup.frattini_eq_iInf_pow_prime`, `AddCommGroup.frattini_eq_iInf_nsmul_prime`: `frattini G = ⨅ (p : ℕ) (_ : p.Prime), (powMonoidHom p).range` for arbitrary (not necessarily finite) abelian groups `G`.
- `IsPGroup.frattini_eq_pow_prime` and `CommGroup.annihilator_frattini_eq_pow_ker`: `frattini G = (powMonoidHom p).range` for arbitrary abelian `p`-groups and its dual `p`-torsion characterization in the finite case.
- `QuaternionGroup.exists_normal_subgroup_not_exists_subgroup_mulEquiv_quotient`: in `QuaternionGroup 2` (order `8`), the central subgroup `Z` of order `2` has Klein-four quotient `QuaternionGroup 2 ⧸ Z` isomorphic to no subgroup of `QuaternionGroup 2`, showing commutativity is sharp in Hall--Macdonald duality.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Butler 1994](https://doi.org/10.1090/memo/0539), *Subgroup lattices and symmetric functions*; [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Subgroup Exponents, Minimal Generator Rank, and Torsion-Closure Bounds

`PaperLib.GroupTheory.FiniteAbelian.SubgroupExponents` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteAbelian/SubgroupExponents.lean) · 15 public theorems · 3 definitions · 771 lines

Injective monotonicity of `yehRankCount`, elementary-divisor exponent bounds for subgroups of finite abelian $p$-groups, minimal-generator-rank bounds for subgroup orders, and the closure–torsion product divisibility and cardinality inequality for finite additive abelian groups (proved under standard Lean axioms).

**Main declarations**

- `AddCommGroup.yehRankCount_le_of_injective`, `AddCommGroup.yehRankCount_addSubgroup_le`: monotonicity of `yehRankCount` under injective homomorphisms and subgroup inclusions.
- `AddCommGroup.rank_eq_of_addEquiv_pi_zmod_prime_pow`, `AddCommGroup.rank_eq_card_of_addEquiv_pi_zmod_prime_pow`: minimal generator rank of a finite abelian $p$-group equals the number of nontrivial cyclic prime-power factors.
- `AddCommGroup.exists_antitone_addEquiv_pi_zmod_prime_pow_le`, `AddCommGroup.exists_addEquiv_pi_zmod_pow_le_of_le`, `AddCommGroup.natCard_addSubgroup_le_pow_sum_of_antitone_of_rank_le`, `AddCommGroup.natCard_closure_pi_zmod_prime_pow_le`: elementary-divisor exponent majorization and rank-bounded subgroup cardinality bounds in finite abelian $p$-groups.
- `AddCommGroup.rank_primaryComponent_closure_le`, `AddCommGroup.natCard_closure_mul_card_ker_nsmul_dvd`, `AddCommGroup.natCard_closure_mul_card_ker_nsmul_le`, `AddCommGroup.natCard_closure_le_mul_pow_div_card_ker_nsmul`: primary-part rank bound and the closure–torsion divisibility and inequality `Nat.card (AddSubgroup.closure (X : Set G)) * Nat.card (nsmulAddMonoidHom κ).ker ∣ Nat.card G * κ ^ X.card`.
- `AddCommGroup.natCard_closure_mul_card_ker_nsmul_eq_zmod_two_cube`, `AddCommGroup.natCard_closure_mul_card_ker_nsmul_eq_zmod_eight`, `AddCommGroup.natCard_closure_mul_card_ker_nsmul_lt_zmod_four_prod_zmod_two`: sharpness and strict-inequality witnesses.

**Sources**: [Yeh 1948](https://doi.org/10.1090/s0002-9904-1948-08995-9), *On prime power Abelian groups*; [Butler 1994](https://doi.org/10.1090/memo/0539), *Subgroup lattices and symmetric functions*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*


### Additive Retracts, Finite-$p$-Socle Ulm–Kaplansky Theory, and Cyclic $p$-Primary Summand Counts

`PaperLib.GroupTheory.FiniteAbelian.UlmRetract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteAbelian/UlmRetract.lean) · 52 public theorems · 7 definitions · 814 lines

Flags: 1 formalization caveat

Extension of finite Ulm–Kaplansky theory from `PaperLib.GroupTheory.FiniteAbelian.PrimaryUlm` to arbitrary additive commutative groups $G$ whose $p$-socle $G[p]$ is finite (in particular all finitely generated abelian groups, including infinite groups with free summands), together with additive retracts, $(\mathbb{Z}/m\mathbb{Z})^c$ direct summands, and the total cyclic $p$-primary summand count $\sum_{k=0}^\infty u_p(k, G)$.

**Main declarations**

- **Additive retracts and cyclic summands**: `AddCommGroup.HasAddRetract` (`refl`, `trans`, `of_addEquiv`, `prod_left`, `prod_right`, `pi_eval`, `congr`, `prod_map`, `finite_torsionBy`), `AddCommGroup.HasZModSummands` (`zero`, `mono_le`, `of_hasAddRetract`, `add_prod`), `AddCommGroup.pPrimarySummandCount` (`_def`).
- **Finite-$p$-socle Ulm theory**: `AddCommGroup.instModuleZModUlmQuotient`, `AddCommGroup.finite_ulmSubgroup_of_finite_torsionBy`, `AddCommGroup.finite_ulmQuotient_of_finite_torsionBy`, `AddCommGroup.card_torsionBy_prime_eq_pow_pRank_of_finite_torsionBy`, `AddCommGroup.card_ulmQuotient_eq_pow_ulmInvariant_of_finite_torsionBy`, `AddCommGroup.finrank_ulmQuotient_eq_ulmInvariant`, `AddCommGroup.ulmQuotientMap`, `AddCommGroup.ulmQuotientLinearMap`, `AddCommGroup.ulmQuotientLinearMap_injective_of_retract`, `AddCommGroup.pRank_le_of_hasAddRetract`, `AddCommGroup.ulmInvariant_le_of_hasAddRetract`.
- **Products, cyclic powers, and summand counts**: `AddCommGroup.pRank_prod_of_finite_torsionBy`, `AddCommGroup.pRank_pi_of_finite_torsionBy`, `AddCommGroup.ulmInvariant_prod_of_finite_torsionBy`, `AddCommGroup.ulmInvariant_pi_of_finite_socle`, `AddCommGroup.ulmInvariant_fin_zmod_prime_pow`, `AddCommGroup.le_ulmInvariant_of_hasZModSummands`, `AddCommGroup.torsionBy_int_eq_bot`, `AddCommGroup.ulmInvariant_int`, `AddCommGroup.exists_forall_ulmInvariant_eq_zero`, `AddCommGroup.summable_ulmInvariant`, `AddCommGroup.pPrimarySummandCount_eq_sum_range_of_vanishing`, `AddCommGroup.ulmInvariant_le_pPrimarySummandCount`, `AddCommGroup.pPrimarySummandCount_le_of_hasAddRetract`, `AddCommGroup.pPrimarySummandCount_congr`, `AddCommGroup.pPrimarySummandCount_zmod_prime_pow`, `AddCommGroup.pPrimarySummandCount_int`, `AddCommGroup.pPrimarySummandCount_prod`, `AddCommGroup.pPrimarySummandCount_pi`, `AddCommGroup.pPrimarySummandCount_le_pRank`, `AddCommGroup.pPrimarySummandCount_eq_sum_range`.
- **Concrete `[Nontrivial]` witnesses**: `AddCommGroup.hasAddRetract_zmod_four_int_prod`, `AddCommGroup.not_hasAddRetract_zmod_four_zmod_two`, `AddCommGroup.ulmInvariant_int_prod_zmod_four_zmod_two`, `AddCommGroup.pPrimarySummandCount_int_prod_zmod_four_zmod_two`.

**Sources**: [Fuchs 1970](https://openalex.org/W591591544), *Infinite Abelian Groups*; [Kaplansky 1954](https://openalex.org/W1551313231), *Infinite Abelian groups*


### Zero-Sum Subsequence Counting and Logarithmic Exponent Bounds for Davenport's Constant

`PaperLib.GroupTheory.FiniteAbelian.VanEmdeBoas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteAbelian/VanEmdeBoas.lean) · 17 public theorems · 3 definitions · 1,181 lines

This module develops two foundational quantitative results on zero-sum subsequences and Davenport's constant $D(G)$ of a finite abelian group $G$:

1. **Zero-sum subsequence counting (van Emde Boas--Kruyswijk 1969 / Alford--Granville--Pomerance 1994, Proposition 1.2)**: For any finite additive abelian group $G$ with $s = D(G)$, any natural numbers $s \le t \le v$, and any sequence $g : \mathrm{Fin}\,v \to G$, the collection `AddCommGroup.zeroSumSubseqFinsets g t s` of subsets $I \subseteq \mathrm{Fin}\,v$ satisfying $t - s < |I| \le t$ (with truncated $\mathbb{N}$ subtraction) and $\sum_{i \in I} g_i = 0$ satisfies \[ \binom{v}{t} \le |\mathcal{Z}_{t, s}(g)| \cdot \binom{v}{s}, \] and similarly for multiplicative commutative groups (`CommGroup.oneProdSubseqFinsets`).
2. **Exponent-logarithm upper bound (van Emde Boas--Kruyswijk 1969, Theorem 2 / Meshulam 1990, Theorem 1)**: For every finite abelian group $G$ of order $|G|$ and exponent $\exp(G)$, \[ D(G) \le \exp(G)\,\Bigl(1 + \log\frac{|G|}{\exp(G)}\Bigr), \] with strict inequality whenever $G$ is not cyclic. Specializing to $(\mathbb{Z}/L\mathbb{Z})^\times$ for any natural number $L \ge 1$ expresses the bound in terms of Euler's totient $\varphi(L)$ and Carmichael's function $\lambda(L)$, accompanied by verified cyclic equality ($L = 3$) and non-cyclic strict inequality ($L = 8$) witnesses.

**Main declarations**

- **Zero-sum and one-product subsequence finsets and fiberwise counting**: `AddCommGroup.zeroSumSubseqFinsets`, `AddCommGroup.zeroSumSubseqFinsets_def`, `AddCommGroup.mem_zeroSumSubseqFinsets_iff`, `AddCommGroup.choose_le_card_zeroSumSubseqFinsets_mul_choose`, `AddCommGroup.choose_div_choose_le_card_zeroSumSubseqFinsets`, `CommGroup.oneProdSubseqFinsets`, `CommGroup.oneProdSubseqFinsets_def`, `CommGroup.mem_oneProdSubseqFinsets_iff`, `CommGroup.oneProdSubseqFinsets_eq_zeroSumSubseqFinsets`, `CommGroup.choose_le_card_oneProdSubseqFinsets_mul_choose`, `CommGroup.choose_div_choose_le_card_oneProdSubseqFinsets`.
- **Exponent-logarithm bounds and $(\mathbb{Z}/L\mathbb{Z})^\times$ specializations**: `AddCommGroup.davenportConstant_le_exponent_mul_one_add_log`, `AddCommGroup.davenportConstant_lt_exponent_mul_one_add_log_of_not_isAddCyclic`, `CommGroup.davenportConstant_le_exponent_mul_one_add_log`, `CommGroup.davenportConstant_lt_exponent_mul_one_add_log_of_not_isCyclic`, `ZMod.units_davenportConstant_le`, `ZMod.units_davenportConstant_lt_of_carmichael_lt_totient`.
- **Concrete witnesses**: `ZMod.units_davenportConstant_three_eq`, `ZMod.units_davenportConstant_eight_lt`.

**Sources**: [Gao & Geroldinger 2006](https://doi.org/10.1016/j.exmath.2006.07.002), *Zero-sum problems in finite abelian groups: A survey*; [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*; [Olson 1969](https://doi.org/10.1016/0022-314x(69)90037-7), *A combinatorial problem on finite Abelian groups, II*


### Yeh's Prime-Power Subgroup-Counting Theorem and Homocyclic Ratio Bounds

`PaperLib.GroupTheory.FiniteAbelian.YehSubgroupCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteAbelian/YehSubgroupCount.lean) · 39 public theorems · 10 definitions · 1,292 lines

Subgroup-counting theory for finite additive abelian groups:

1. Orbit–stabilizer identity (`isoSubgroupCount_mul_card_aut_eq_card_injective_hom`), intrinsic threshold rank (`yehRankCount`), and ascending-type cutoff (`yehThreshold`).
2. Injective homomorphism and automorphism counts for prime-power abelian groups (`card_injective_hom_pi_zmod_prime_pow`, `card_addEquiv_pi_zmod_prime_pow`).
3. Yeh's 1948 prime-power subgroup-counting theorem: division-free in $\mathbb{N}$ (`isoSubgroupCount_pi_zmod_prime_pow_mul_aut`) and exact $\mathbb{R}$ formulas (`yeh_isoSubgroupCount_eq_real`, `yeh_isoSubgroupCount_monotone_eq_real`).
4. Homocyclic specialization, quotient ratio bounds (`zmodPowSubgroupCount_lower_bound`, `zmodPowSubgroupCount_le_card_pow`, `zmodPowSubgroupCount_quotient_ratio_bound`), and `[Nontrivial]` witnesses.

**Main declarations**

- `AddCommGroup.isoSubgroupCount_mul_card_aut_eq_card_injective_hom`, `AddCommGroup.yehRankCount`, `AddCommGroup.yehRankCount_eq_pRank_nsmulSubgroup`, `AddCommGroup.yehThreshold`, `AddCommGroup.card_ulmSubgroup_eq_pow_yehRankCount`, `AddCommGroup.card_nsmulKerSubgroup_pow_eq_mul_pow_yehRankCount`, `AddCommGroup.yehRankCount_pi_zmod_prime_pow`.
- `AddCommGroup.card_injective_hom_pi_zmod_prime_pow`, `AddCommGroup.card_addEquiv_pi_zmod_prime_pow`.
- `AddCommGroup.yehBlockExponents`, `AddCommGroup.yehExponent`, `AddCommGroup.isoSubgroupCount_pi_zmod_prime_pow_mul_aut`, `AddCommGroup.yeh_isoSubgroupCount_eq_real`, `AddCommGroup.yeh_isoSubgroupCount_monotone_eq_real`.
- `AddCommGroup.zmodPowSubgroupLowerConst`, `AddCommGroup.zmodPowSubgroupCount_prime_pow_mul_denom`, `AddCommGroup.zmodPowSubgroupCount_prime_pow_lower_bound`, `AddCommGroup.zmodPowSubgroupCount_lower_bound_nat`, `AddCommGroup.zmodPowSubgroupCount_lower_bound`, `AddCommGroup.zmodPowSubgroupCount_le_card_pow`, `AddCommGroup.zmodPowSubgroupCount_quotient_le_card_pow`, `AddCommGroup.zmodPowSubgroupCount_quotient_ratio_bound_nat`, `AddCommGroup.zmodPowSubgroupCount_quotient_ratio_bound`.
- `AddCommGroup.isoSubgroupCount_zmod_four_prod_zmod_two_zmod_two`, `AddCommGroup.isoSubgroupCount_zmod_four_prod_zmod_two_zmod_four`, `AddCommGroup.zmodPowSubgroupCount_fin_three_zmod_two`.

**Sources**: [Yeh 1948](https://doi.org/10.1090/s0002-9904-1948-08995-9), *On prime power Abelian groups*; [Butler 1994](https://doi.org/10.1090/memo/0539), *Subgroup lattices and symmetric functions*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*


### Zero-Sum Invariants, Cross Numbers, and Narkiewicz Constants of Finite Abelian Groups

`PaperLib.GroupTheory.FiniteAbelian.ZeroSumInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteAbelian/ZeroSumInvariants.lean) · 91 public theorems · 13 definitions · 1,440 lines

Flags: 3 formalization caveats

This module develops the zero-sum sequence theory of finite abelian groups in the free commutative monoid `Multiset G`, extending `PaperLib.GroupTheory.FiniteAbelian.{Davenport, InvariantFactors, Olson}` with:

- the small Davenport constant $d(G) = D(G) - 1$, small invariant-factor bound $d^*(G) = D^*(G) - 1$, and Davenport excess $\delta(G) = D(G) - D^*(G) = d(G) - d^*(G)$;
- zero-sum-free sequences (`AddCommMonoid.IsZeroSumFreeSeq`) and minimal zero-sum sequences (`AddCommMonoid.IsMinimalZeroSumSeq`) in `Multiset M`, bridged to `Fin n → M` and $D(G)$;
- Krause's cross number $\mathsf{k}(S) = \sum_{g \in S} \mathrm{ord}(g)^{-1}$ and little cross number $\mathsf{k}(G) = \sup\{\mathsf{k}(S) \mid S \text{ zero-sum-free over } G\}$;
- the squarefree labeling map $\tau : \mathrm{Multiset}\,G \to \mathrm{Multiset}\,(G \times \mathbb{N})$, labeled minimal zero-sum factorizations $\mathsf{Z}(\tau(B))$, and Narkiewicz's $k$-th factorization constants $\mathsf{N}_k(G)$, including the Geroldinger--Halter-Koch chain $D(G) \le \mathsf{N}_1(G) \le \cdots \le \mathsf{N}_k(G) \le \mathsf{N}_1(G) + (k - 1)\,D(G)$.

**Main declarations**

- **Small Davenport constant, small invariant-factor bound, and Davenport excess**: `AddCommGroup.smallDavenportConstant`, `AddCommGroup.smallInvariantFactorBound`, `AddCommGroup.davenportExcess`, `AddCommGroup.davenportConstant_eq_smallDavenportConstant_add_one`, `AddCommGroup.invariantFactorDavenportBound_eq_smallInvariantFactorBound_add_one`, `AddCommGroup.davenportExcess_eq_small_sub`, `AddCommGroup.smallInvariantFactorBound_le_smallDavenportConstant`, `AddCommGroup.smallInvariantFactorBound_zmod`, `AddCommGroup.smallDavenportConstant_zmod`.
- **Zero-sum-free and minimal zero-sum sequences in `Multiset M`**: `AddCommMonoid.IsZeroSumFreeSeq`, `AddCommMonoid.IsMinimalZeroSumSeq`, `AddCommMonoid.isZeroSumFree_iff_isZeroSumFreeSeq_ofFn`, `AddEquiv.isZeroSumFreeSeq_map_iff`, `AddEquiv.isMinimalZeroSumSeq_map_iff`, `AddCommMonoid.IsMinimalZeroSumSeq.card_le_davenportConstant`, `AddCommGroup.lt_davenportConstant_iff_exists_isZeroSumFreeSeq`, `AddCommGroup.le_smallDavenportConstant_of_isZeroSumFreeSeq`, `AddCommGroup.exists_isZeroSumFreeSeq_smallDavenportConstant`.
- **Cross number and little cross number**: `AddCommMonoid.crossNumber`, `AddCommMonoid.crossNumber_mono`, `AddCommMonoid.crossNumber_map_of_injective`, `AddCommMonoid.crossNumber_map_addEquiv`, `AddCommGroup.littleCrossNumber`, `AddCommGroup.bddAbove_crossNumber_isZeroSumFreeSeq`, `AddCommGroup.crossNumber_le_littleCrossNumber_of_isZeroSumFreeSeq`, `AddCommGroup.littleCrossNumber_le_smallDavenportConstant`, `AddCommGroup.littleCrossNumber_congr`.
- **Squarefree labeling, labeled factorizations, and Narkiewicz constants**: `AddCommGroup.labelSeq`, `AddCommGroup.labelSeq_nodup`, `AddCommGroup.map_fst_labelSeq`, `AddCommGroup.IsLabeledZeroSumFactorization`, `AddCommGroup.labeledFactorizations`, `AddCommGroup.finite_labeledFactorizations`, `AddCommGroup.labeledFactorizationCount`, `AddCommGroup.labeledFactorizationCount_zero`, `AddCommGroup.labeledFactorizationCount_eq_one_of_isMinimalZeroSumSeq`, `AddCommGroup.card_le_card_sub_one_mul_davenportConstant_of_labeledFactorizationCount_le_one`, `AddCommGroup.narkiewiczConstant`, `AddCommGroup.bddAbove_narkiewiczSet`, `AddCommGroup.davenportConstant_le_narkiewiczConstant_one`, `AddCommGroup.narkiewiczConstant_mono`, `AddCommGroup.narkiewiczConstant_le_add_mul_davenportConstant`, `AddCommGroup.narkiewiczConstant_congr`.

**Sources**: [Narkiewicz 1979](https://doi.org/10.4064/cm-42-1-319-330), *Finite abelian groups and factorization problems*; [Gao & Geroldinger 2006](https://doi.org/10.1016/j.exmath.2006.07.002), *Zero-sum problems in finite abelian groups: A survey*; [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*


