# Finite — LeinsterGroup – ZelmanovBurnsideFdn

Area `PaperLib.GroupTheory.Finite` of DeepMind's PaperLib: 110 modules, 3,312 public theorems, 674 definitions. This file is part 2 of 2 (39 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `LeinsterGroup` | 31 | Leinster Groups, Abelian Quotients, and Coprime Multiplicativity |
| `LeinsterNormalBound` | 2 | Normal Subgroup Count Lower Bounds for Leinster Groups of Four Prime Factors |
| `LeinsterPrimePower` | 12 | Prime-Power Non-Existence, Odd Dicyclic Groups, and Order-$p^3 q$ Leinster Classification |
| `MinimalNonAbelian` | 30 | Abelian Maximal Subgroups and Minimal Non-Abelian Groups |
| `NormalSylowComplement` | 6 | Normal Sylow Complements and Two-Orbit Normality Reductions |
| `OrderBijection` | 21 | Order-Dividing Bijections to Cyclic Groups and Ladisch's Theorem |
| `OreTheorem` | 59 | Ore's Theorem, Maximal-Subgroup Conjugacy, and Counting Bound Predicates |
| `PCoreCentralizer` | 5 | $p$-Core Centralizer Stability and Subgroup-Ohm Membership |
| `PCriterion` | 51 | $p$-Closed Groups, Burnside's $p$-Nilpotency Criterion, and Quaternion $2$-Extensions |
| `PiNilpotent` | 33 | $\pi$-Sylow Subgroups, $\pi$-Nilpotent Groups, and Coprime Automorphism Stabilization |
| `PrimeIndexAbelian` | 15 | Prime-Index Abelian Normal Subgroups, Cyclic Abelianizations of $p$-Groups, |
| `PrimePowerCovering` | 51 | Prime-Power Elements, Prime-Power Covering Sets, and the Giudici–Morgan–Praeger Conjectures |
| `ProjectiveGeneralLinear` | 8 | Maximal Dihedral Sylow $2$-Subgroups of $\mathrm{PGL}_2(\mathbb{F}_7)$ |
| `Pseudocentralizer` | 86 | Pseudocentralizers, Pseudo Chermak–Delgado Measures, and Extension Lattices |
| `Quasirandom` | 14 | Quasirandom Groups |
| `QuasirandomConvolution` | 23 | Gowers Quasirandom Groups, Convolution Mixing, and Special Linear Bounds |
| `QuasirandomMixing` | 9 | Gowers's Quasirandom Mixing Inequality and Semisimple Quotient Conjecture |
| `RankGraph` | 55 | Rank Graphs of Finite Groups and Solvable Connectivity Reductions |
| `SchmidtGroup/Basic` | 15 | Minimal Non-Nilpotent (Schmidt) Groups: Solvability and Sylow Structure |
| `SchmidtGroup/CentralQuotient` | 14 | Central Structure, Frattini Intersection, and Central Quotients of Schmidt Groups |
| `SubsetFactorization/Basic` | 55 | Subset Factorizations of Groups: Core Predicates, Factor Algebra, and Coset Criteria |
| `SubsetFactorization/Conjectures` | 6 | Canonical Subset-Factorization Conjectures and Partial Normal-Subgroup Reductions |
| `SubsetFactorization/DoubleCoset` | 16 | Double-Coset Factorizations, Case 1–3 Bounds, and Conflict-Graph Criteria |
| `SubsetFactorization/Families` | 30 | Supersolvable Families, Non-Supersolvable Landscapes (`A_4`, `S_4`, `A_5`, `S_5`), and Conjectures |
| `SubsetFactorization/Reduction` | 16 | Finite-Group Reductions, Closure Divisibility, and Normalization for Subset Factorizations |
| `SurfaceStateSum` | 67 | Untwisted Dijkgraaf--Witten State Sums and Frobenius--Mednykh Surface Formulas |
| `Sylowizer` | 113 | Prime Partitions, $\pi$-Sylowizers, Complete Hall $\sigma$-Sets, and $c$-Permutability |
| `SystemNormalizer/Basic` | 34 | Hall Systems, System Normalizers, and Intersection Counts |
| `SystemNormalizer/Solvable` | 6 | Hall Systems in Finite Solvable Groups and Order-$2p^r$ Characterization |
| `TateCriterion` | 13 | Tate's $p$-Nilpotency Theorem |
| `ThompsonComplement` | 5 | Thompson's Normal $p$-Complement and Odd Nilpotent Maximal Subgroup Theorems |
| `ThompsonSubgroup` | 23 | The Thompson Subgroup, Thompson's Replacement Theorem, and Quadratic Action Obstructions |
| `TripleProduct/Basic` | 73 | The Triple Product Property for Subsets and Subgroups of a Group |
| `TripleProduct/Capacity` | 73 | Cardinality Bounds, TPP Capacities, and Neumann's Bound for Triple Product Triples |
| `TripleProduct/Conjectures` | 29 | Open Prime-Index TPP Ratio Conjectures, Reductions, and Dihedral Sharpness |
| `UpperPSeries` | 59 | Residuals, the Upper $p$-Series, $p$-Nilpotent Groups, and $p$-Length |
| `ZelmanovBurnsideFdn/KostrikinLieRing` | 24 | Associated Lie Rings, Engel Identities, and Kostrikin's Prime-Exponent Theorem |
| `ZelmanovBurnsideFdn/SandwichNilpotency` | 20 | Sandwich Nilpotency |
| `ZelmanovBurnsideFdn/ZelmanovCapstone` | 25 | Restricted Burnside Order Bounds and Associated Lie Ring Capstone |

### Leinster Groups, Abelian Quotients, and Coprime Multiplicativity

`PaperLib.GroupTheory.Finite.LeinsterGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/LeinsterGroup.lean) · 31 public theorems · 5 definitions · 1,054 lines

Flags: 1 formalization caveat

For a group $G$, let $\tau(G)$ (`Group.normalSubgroupCount G`) be the cardinality of its normal sublattice `Subgroup.normalSublattice G`, and for finite $G$ let $\sigma(G) = \sum_{N \trianglelefteq G} |N|$ (`Group.normalSubgroupOrderSum G`, extended by $0$ on infinite groups). A group $G$ is a *Leinster group* (`Group.IsLeinster G`) if it is finite and $\sigma(G) = 2|G|$.

**Main declarations**

- `Group.normalSubgroupCount`, `Group.normalSubgroupOrderSum`, `Group.IsLeinster`: core definitions and basic congruence / finiteness / simple-group lemmas (`Group.normalSubgroupCount_eq_two_iff_isSimpleGroup`, `Group.card_lt_normalSubgroupOrderSum`, `Group.IsLeinster.not_isSimpleGroup`).
- `Subgroup.normalSublatticeProdOrderIso`, `Group.normalSubgroupCount_prod_of_coprime`, `Group.normalSubgroupOrderSum_prod_of_coprime`, `Group.normalSubgroupCount_eq_mul_of_normal_isComplement`, `Group.normalSubgroupOrderSum_eq_mul_of_normal_isComplement`: coprime multiplicativity of $\tau$ and $\sigma$ for direct products and internal normal complements.
- `Group.quotient_normalSubgroupOrderSum_le`, `Group.isCyclic_quotient_of_normalSubgroupOrderSum_le`, `Group.isCyclic_abelianization_of_normalSubgroupOrderSum_le`, `Group.isLeinster_iff_isCyclic_and_perfect_of_isMulCommutative`: Leinster's abelian quotient theorem and classification of abelian Leinster groups via perfect numbers.
- `Group.even_card_odd_normalSubgroups_of_isLeinster`, `Group.even_normalSubgroupCount_of_isLeinster_of_odd`, `Group.normalSubgroupOrderSum_dihedralGroup_of_odd`, `Group.isLeinster_dihedralGroup_iff_perfect_of_odd`, `Group.not_isLeinster_dihedralGroup_of_odd_three_primes`: parity of odd-order normal subgroups, odd dihedral Leinster classification, and concrete witnesses (`Group.isLeinster_multiplicative_zmod_six`, `Group.isLeinster_multiplicative_zmod_twentyeight`, `Group.not_isLeinster_dihedralGroup_three`).

**Sources**: [Leinster 2001](https://doi.org/10.48550/arxiv.math/0104012), *Perfect numbers and groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*


### Normal Subgroup Count Lower Bounds for Leinster Groups of Four Prime Factors

`PaperLib.GroupTheory.Finite.LeinsterNormalBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/LeinsterNormalBound.lean) · 2 public theorems · 0 definitions · 1,481 lines

This module establishes the normal subgroup count lower bound $\tau(G) > 7$ for Leinster groups of order $p^2 q r$ (with $p, q, r$ pairwise distinct primes) and of squarefree order $p q r s$ (with primes $p < q < r < s$), proved under standard Lean axioms without external pillars.

**Main declarations**

- `Group.seven_lt_normalSubgroupCount_of_isLeinster_of_card_eq_prime_sq_mul_prime_mul_prime`: if $G$ is a Leinster group of order $p^2 q r$ ($p, q, r$ pairwise distinct primes), then $\tau(G) > 7$.
- `Group.seven_lt_normalSubgroupCount_of_isLeinster_of_card_eq_four_distinct_primes`: if $G$ is a Leinster group of order $p q r s$ ($p < q < r < s$ primes), then $\tau(G) > 7$.

**Sources**: [Leinster 2001](https://doi.org/10.48550/arxiv.math/0104012), *Perfect numbers and groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Prime-Power Non-Existence, Odd Dicyclic Groups, and Order-$p^3 q$ Leinster Classification

`PaperLib.GroupTheory.Finite.LeinsterPrimePower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/LeinsterPrimePower.lean) · 12 public theorems · 3 definitions · 1,477 lines

Non-existence and classification results for finite Leinster groups of prime-power and two-prime-power order, proved using standard Lean axioms:

1. No finite $p$-group (`Group.not_isLeinster_of_isPGroup`, `Group.not_isLeinster_of_card_eq_prime_pow`) or group of order $p^2 q^2$ (`Group.not_isLeinster_of_card_eq_prime_sq_mul_prime_sq`) is Leinster.
2. For odd prime $q$, `QuaternionGroup q` satisfies $\tau(Q_q) = 5$ and $\sigma(Q_q) = 3 + 7q$ (`QuaternionGroup.normalSubgroupCount_of_prime_odd`, `QuaternionGroup.normalSubgroupOrderSum_of_prime_odd`).
3. Every Leinster group of order $p^3 q$ is isomorphic to `Group.leinsterFiftySix` ($C_7 \rtimes C_8$; `Group.isLeinster_leinsterFiftySix`, `Group.isMulEquiv_leinsterFiftySix_of_isLeinster_of_card_eq_prime_cube_mul_prime`).

**Public declarations** (extracted from source; the module docstring lists none)

`not_isLeinster_of_isPGroup`, `not_isLeinster_of_card_eq_prime_pow`, `not_isLeinster_of_card_eq_prime_sq_mul_prime_sq`, `normalSubgroupCount_of_prime_odd`, `normalSubgroupOrderSum_of_prime_odd`, `leinsterFiftySixHom`, `leinsterFiftySixHom_def`, `leinsterFiftySixHom_apply`, `leinsterFiftySix`, `card_leinsterFiftySix`, `normalSubgroupCount_leinsterFiftySix`, `normalSubgroupOrderSum_leinsterFiftySix`, `isLeinster_leinsterFiftySix`, `isMulEquiv_leinsterFiftySix_of_isLeinster_of_card_eq_prime_cube_mul_prime`

**Sources**: [Leinster 2001](https://doi.org/10.48550/arxiv.math/0104012), *Perfect numbers and groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Abelian Maximal Subgroups and Minimal Non-Abelian Groups

`PaperLib.GroupTheory.Finite.MinimalNonAbelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/MinimalNonAbelian.lean) · 30 public theorems · 1 definitions · 732 lines

This module establishes the Frobenius-complement structure of core-free abelian maximal subgroups and develops the foundational theory of minimal non-abelian groups (Miller–Moreno, 1903): solvability (via Herstein's theorem in `PaperLib.GroupTheory.Subgroup.Cover.Splitting`), maximal subgroups, the nilpotency / normal-Sylow / prime-power characterization, Miller–Moreno's prime-divisor bound $|\pi(|G|)| \le 2$, small-order criteria, and concrete positive and negative separation witnesses.

**Main declarations**

- **Core-free abelian maximal subgroups**:
- `IsCoatom.isFrobeniusComplement_of_isMulCommutative_of_normalCore_eq_bot`: in an arbitrary group, a non-normal commutative maximal subgroup with trivial normal core is a Frobenius complement (`TauCeti.IsFrobeniusComplement`).
- `TauCeti.IsFrobeniusComplement.isCyclic_of_isMulCommutative`: every commutative Frobenius complement in a finite group is cyclic.
- **Minimal non-abelian groups (`Group.IsMinimalNonAbelian`)**:
- `Group.IsMinimalNonAbelian`, `Group.isMinimalNonAbelian_def`, `Group.isMinimalNonAbelian_iff`, `Group.IsMinimalNonAbelian.not_isMulCommutative`, `Group.IsMinimalNonAbelian.nontrivial`, `Group.IsMinimalNonAbelian.isMulCommutative_of_lt_top`, `Group.IsMinimalNonAbelian.isMulCommutative_of_isCoatom`, `Group.IsMinimalNonAbelian.of_mulEquiv`, `MulEquiv.isMinimalNonAbelian_congr`.
- `Group.isMinimalNonAbelian_of_natCard_eq_prime_mul_prime`, `Group.isMinimalNonAbelian_of_natCard_eq_prime_cube`: every non-commutative group of order $p q$ ($p, q$ prime) or $p^3$ ($p$ prime) is minimal non-abelian.
- `Subgroup.exists_isCoatom`, `Group.IsMinimalNonAbelian.exists_isCoatom`, `Group.IsMinimalNonAbelian.isSolvable`: maximal subgroup existence and solvability of finite minimal non-abelian groups.
- `Group.IsMinimalNonAbelian.isNilpotent_iff_card_primeFactors_eq_one`, `Group.IsMinimalNonAbelian.isNilpotent_iff_exists_prime_isPGroup`, `Group.IsMinimalNonAbelian.forall_sylow_normal_iff_exists_prime_isPGroup`, `Group.IsMinimalNonAbelian.isNilpotent_tfae`: four-way nilpotency / normal-Sylow / prime-power equivalence for finite minimal non-abelian groups.
- `Group.IsMinimalNonAbelian.one_le_card_primeFactors`, `Group.IsMinimalNonAbelian.card_primeFactors_le_two`, `Group.IsMinimalNonAbelian.card_primeFactors_eq_one_or_two`: **Miller–Moreno prime-divisor bound** ($1 \le |\pi(|G|)| \le 2$).
- **Concrete `[Nontrivial]` separation witnesses**:
- `DihedralGroup.isMinimalNonAbelian_three`, `Equiv.Perm.isMinimalNonAbelian_fin_three`, `DihedralGroup.isMinimalNonAbelian_four`, `QuaternionGroup.isMinimalNonAbelian_two`, `alternatingGroup.isMinimalNonAbelian_fin_four`, `Group.not_isMinimalNonAbelian_multiplicative_zmod`, `DihedralGroup.not_isMinimalNonAbelian_six`, `Equiv.Perm.not_isMinimalNonAbelian_fin_four`.

**Sources**: [Miller & Moreno 1903](https://doi.org/10.1090/s0002-9947-1903-1500650-9), *Non-Abelian Groups in Which Every Subgroup is Abelian*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Normal Sylow Complements and Two-Orbit Normality Reductions

`PaperLib.GroupTheory.Finite.NormalSylowComplement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/NormalSylowComplement.lean) · 6 public theorems · 1 definitions · 843 lines

This module develops reusable structural reductions for normal subgroups, cyclic prime-power subgroups, normal Hall $p'$-complements, and Sylow normality under bounded non-normal conjugacy orbits, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.Subgroup.mulEquivProdOfNormal`, `PaperLib.Subgroup.mulEquivProdOfNormal_apply`, `PaperLib.Subgroup.mulEquivProdOfNormal_symm_apply`: internal direct product isomorphism `G ≃* A × B` for complementary normal subgroups `A, B ⊴ G`.
- `PaperLib.Subgroup.isCyclic_of_forall_lt_normal`: any subgroup `H ≤ G` (without finiteness) that is not normal in `G` and whose every proper subgroup is normal in `G` is cyclic.
- `PaperLib.Subgroup.exists_unique_maximal_of_isCyclic_prime_pow`: unique maximal subgroup `P₀ = ⟨b ^ p⟩` of order `p ^ (n - 1)` inside a cyclic subgroup of prime-power order `p ^ n`.
- `PaperLib.Sylow.exists_normal_hall_complement`: existence of the normal Hall $p'$-complement `M ⊴ G` formed as the join of all Sylow `s`-subgroups (`s ≠ p`) when each is normal in `G`.
- `PaperLib.Sylow.normal_of_ne_of_two_nonnormal_orbits`: if `P ∈ Syl_p(G)` is non-normal and every non-normal subgroup of `G` is conjugate to `P` or to a fixed subgroup `K`, then every Sylow `q`-subgroup for `q ≠ p` is normal in `G`.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; Gorenstein 2007, *Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*


### Order-Dividing Bijections to Cyclic Groups and Ladisch's Theorem

`PaperLib.GroupTheory.Finite.OrderBijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/OrderBijection.lean) · 21 public theorems · 4 definitions · 714 lines

This module develops the theory of *order-dividing bijections* from a group `G` to a cyclic group of the same cardinality—bijections `f : G ≃ C` satisfying `orderOf a ∣ orderOf (f a)` for every `a : G`—together with Ladisch's theorem that every finite solvable group admits such a bijection, the open Kourovka Problem 18.1 conjecture of I. M. Isaacs (`PaperLib.Group.IsaacsOrderBijectionConjecture`) asserting the property for all finite groups, universe-polymorphic lifting from `Type 0` to arbitrary universes `Type*`, and non-abelian solvable witnesses on `Equiv.Perm (Fin 3)` and `alternatingGroup (Fin 4)`.

**Main definitions**

- `PaperLib.Group.HasOrderDividingBijection`: canonical predicate asserting an order-dividing bijection from `G` onto `Multiplicative (ZMod (Nat.card G))`.
- `PaperLib.Group.IsaacsOrderBijectionConjecture`: Isaacs' open Kourovka Problem 18.1 conjecture for finite groups in `Type 0`.

**Main results**

- **Identity preservation and cyclic transport**: `PaperLib.Group.map_one_of_forall_orderOf_dvd`, `PaperLib.Group.orderOf_eq_one_iff_of_forall_orderOf_dvd`, `PaperLib.Group.HasOrderDividingBijection.of_mulEquiv`, `PaperLib.Group.HasOrderDividingBijection.congr`, `PaperLib.MulEquiv.hasOrderDividingBijection_iff`, `PaperLib.Group.HasOrderDividingBijection.exists_equiv_cyclic`, `PaperLib.Group.HasOrderDividingBijection.of_equiv_cyclic`, `PaperLib.Group.hasOrderDividingBijection_iff_exists_equiv_cyclic`, `PaperLib.Group.HasOrderDividingBijection.of_isCyclic`, `PaperLib.Group.HasOrderDividingBijection.exists_equiv_zmod_map_one`.
- **Ladisch's theorem for finite solvable groups**: `PaperLib.Group.IsSolvable.exists_equiv_cyclic_orderOf_dvd`, `PaperLib.Group.IsSolvable.hasOrderDividingBijection`, `PaperLib.Group.IsSolvable.exists_equiv_zmod_orderOf_dvd`.
- **Universe polymorphism and non-abelian solvable witnesses**: `PaperLib.Group.IsaacsOrderBijectionConjecture.hasOrderDividingBijection`, `PaperLib.Group.IsaacsOrderBijectionConjecture.exists_equiv_cyclic`, `PaperLib.Group.hasOrderDividingBijection_perm_fin_three`, `PaperLib.Group.hasOrderDividingBijection_alternatingGroup_fin_four`.

**Sources**: [Amiri, Jafarian Amiri & Isaacs 2009](https://doi.org/10.1080/00927870802502530), *Sums of Element Orders in Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*


### Ore's Theorem, Maximal-Subgroup Conjugacy, and Counting Bound Predicates

`PaperLib.GroupTheory.Finite.OreTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/OreTheorem.lean) · 59 public theorems · 12 definitions · 1,137 lines

Structural theory of core-free maximal subgroups in finite solvable groups (Doerk–Hawkes A.15.6), Ore's conjugacy theorem (Doerk–Hawkes A.16.1), the product factorization theorem for non-conjugate maximal subgroups (Doerk–Hawkes A.16.2), maximal-subgroup conjugacy classes `Group.MaximalSubgroupConjClasses` with canonical bound under standard Lean axioms predicates (Wall's bound, relative Wall bounds, and Aschbacher–Guralnick bounds), and authentic `[Nontrivial]` witnesses on `Equiv.Perm (Fin 3)`, `Multiplicative (ZMod 2)`, and `alternatingGroup (Fin 5)`.

**Main declarations**

- **Normal cores & quotients**: `Subgroup.isCoatom_map_mulEquiv`, `Subgroup.isCoatom_conjAct_smul_iff`, `Subgroup.normalCore_conjAct_smul`, `Subgroup.isCoatom_map_mk'_of_le`, `Subgroup.normalCore_map_mk'_of_le`, `Subgroup.normalCore_map_mk'_eq_bot`, `Subgroup.conjAct_smul_eq_of_map_mk'`.
- **Coset action bridge (A.15.6)**: `Subgroup.stabilizer_quotient_mk_one`, `Subgroup.nontrivial_quotient_of_ne_top`, `Subgroup.faithfulSMul_quotient_iff_normalCore_eq_bot`, `Subgroup.isPreprimitive_quotient_iff_isCoatom`, `Subgroup.isMinimalNormal_socle_of_isCoatom_of_normalCore_eq_bot`, `Subgroup.eq_socle_of_isMinimalNormal_of_isCoatom_of_normalCore_eq_bot`, `Subgroup.exists_elementaryAbelian_socle_of_isCoatom_of_normalCore_eq_bot`, `Subgroup.isMulCommutative_socle_of_isCoatom_of_normalCore_eq_bot`, `Subgroup.centralizer_socle_eq_self_of_isCoatom_of_normalCore_eq_bot`, `Subgroup.isComplement'_socle_of_isCoatom_of_normalCore_eq_bot`, `Subgroup.center_eq_bot_of_isCoatom_of_normalCore_eq_bot_of_ne_bot`, `Subgroup.faithfulSMul_additive_socle_of_isCoatom_of_normalCore_eq_bot`, `Subgroup.isIrreducibleGModule_additive_socle_of_isCoatom_of_normalCore_eq_bot`, `Subgroup.primitive_coreFree_structure_of_isSolvable`.
- **Ore's theorem (A.16.1)**: `Subgroup.exists_socle_conjAct_smul_eq_of_isCoatom_of_normalCore_eq_bot`, `Subgroup.existsUnique_socle_conjAct_smul_eq_of_isCoatom_of_normalCore_eq_bot`, `Subgroup.exists_conjAct_smul_eq_of_isCoatom_of_normalCore_eq_bot`, `Subgroup.exists_conjAct_smul_eq_of_normalCore_eq`, `Subgroup.normalCore_eq_iff_exists_conjAct_smul_eq`.
- **Non-conjugate product (A.16.2)**: `Subgroup.mul_eq_univ_of_isCoatom_of_normalCore_ne`, `Subgroup.mul_eq_univ_of_isCoatom_of_not_conj`, `Subgroup.forall_conjAct_mul_eq_univ_of_not_conj`.
- **Conjugacy classes & bounds**: `Group.maximalSubgroupConjSetoid`, `Group.MaximalSubgroupConjClasses` (`.mk`, `.toNormalCore`, `.toNormalCore_injective_of_isSolvable`, `.natCard_le_normalSubgroup_of_isSolvable`), `Group.SatisfiesWallBound`, `Group.SatisfiesRelativeWallBound`, `Group.SatisfiesStrongRelativeWallBound`, `Group.SatisfiesAschbacherGuralnickBound`, `Group.SatisfiesStrictAschbacherGuralnickBound`, and `MulEquiv` invariance.
- **Witnesses**: `Subgroup.ore_and_product_witness_perm_fin_three`, `Group.bounds_witness_perm_fin_three`, `Subgroup.not_existsUnique_socle_conjAct_smul_multiplicative_zmod_two`, `Subgroup.ore_not_solvable_counterexample_alternatingGroup_fin_five`.

**Sources**: [Ore 1939](https://doi.org/10.1215/s0012-7094-39-00537-5), *Contributions to the theory of groups of finite order*; [Wall 1961](https://doi.org/10.1017/s1446788700026367), *Some applications of the Eulerian functions of a finite group*; [Aschbacher & Guralnick 1989](https://doi.org/10.1090/s0002-9939-1989-0982398-4), *On Abelian Quotients of Primitive Groups*; [Doerk & Hawkes 1992](https://doi.org/10.1515/9783110870138), *Finite Soluble Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### $p$-Core Centralizer Stability and Subgroup-Ohm Membership

`PaperLib.GroupTheory.Finite.PCoreCentralizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/PCoreCentralizer.lean) · 5 public theorems · 0 definitions · 368 lines

This module develops two foundational lemmas around the $p$-core $O_p(G)$ of a finite group and the subgroup-ohm functor $\Omega_1(Z)$ from `PaperLib.GroupTheory.PGroup.AgemoOhm` under standard Lean axioms, together with a concrete `[Nontrivial]` non-abelian witness on `DihedralGroup 9`:

- **Commutative subgroup-ohm membership**: when $Z \le G$ is commutative (`[IsMulCommutative Z]`), the elements of $Z.\mathrm{ohm}\;p\;k$ are precisely those $x \in Z$ with $x^{p^k} = 1$, without invoking subgroup closure.
- **Quotient and $p$-nilpotent normal subgroup absorption**: $O_p(G / O_p(G)) = \bot$, and when $O_{p'}(G) = \bot$, every normal $p$-nilpotent subgroup of $G$ lies inside $O_p(G)$.
- **Thompson $p$-core centralizer theorem**: if $Z \trianglelefteq G$ is an abelian normal subgroup satisfying $Z \le O_p(G)$ and $C_G(Z) = O_p(G)$, then $C_G(\Omega_1(Z)) = O_p(G)$ (proved by stabilizing the descending $p^k$-torsion chain in $Z$).
- **Non-abelian witness**: on `DihedralGroup 9` of order $18$ at $p = 3$, the subgroup $Z = O_3(D_{18}) = \langle r(1) \rangle$ has order $9$, $\Omega_1(Z) = \langle r(3) \rangle < Z$ has order $3$, and both satisfy $C_{D_{18}}(Z) = O_3(D_{18}) = C_{D_{18}}(\Omega_1(Z))$.

**Main declarations**

- `Subgroup.mem_ohm_iff_pow_eq_one_of_isMulCommutative`: elementwise characterization of `Z.ohm p k` when `[IsMulCommutative Z]`.
- `Subgroup.pCore_quotient_pCore_eq_bot`: $O_p(G / O_p(G)) = \bot$ for finite $G$ and prime $p$.
- `Subgroup.le_pCore_of_piCore_compl_eq_bot_of_isPNilpotent`: when $O_{p'}(G) = \bot$, every normal $p$-nilpotent subgroup $C \trianglelefteq G$ satisfies $C \le O_p(G)$.
- `Subgroup.centralizer_ohm_one_eq_pCore`: $C_G(Z.\mathrm{ohm}\;p\;1) = O_p(G)$ whenever $Z \trianglelefteq G$ is abelian, $Z \le O_p(G)$, and $C_G(Z) = O_p(G)$.
- `Subgroup.pCoreCentralizer_three_witness_dihedralGroup_nine`: concrete `[Nontrivial]` non-abelian witness on `DihedralGroup 9` at $p = 3$.

**Sources**: Gorenstein 2007, *Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*


### $p$-Closed Groups, Burnside's $p$-Nilpotency Criterion, and Quaternion $2$-Extensions

`PaperLib.GroupTheory.Finite.PCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/PCriterion.lean) · 51 public theorems · 4 definitions · 866 lines

This module develops $p$-closed groups (`Group.IsPClosed`), local prime characterizations of finite nilpotency, Burnside's smallest-prime cyclic Sylow $p$-nilpotency theorem, odd-order centrality on finite cyclic $2$-groups, coprime commuting cyclic joins, the exact characteristic criterion $n \neq 2$ for the rotation subgroup `TauCeti.quaternionRotations n` of `QuaternionGroup n` (together with the index-$2$ normal cyclic subgroup corollary for normal generalized quaternion $2$-subgroups with odd cyclic complements), and `[Nontrivial]` separation witnesses on $\mathrm{Sym}(3)$, $\mathrm{Sym}(4)$, $Q_8$, and $Q_{16}$.

**Main declarations**

- `Group.IsPClosed`, `Group.isPClosed_def`, `Group.isPClosed_iff`, `MulEquiv.isPClosed_congr`, `Group.IsPClosed.of_surjective`, `Group.IsPClosed.quotient`, `Group.IsPClosed.subgroup`, `Group.isPClosed_tfae`, `Group.isPClosed_iff_piResidual_le_pCore`, `Group.isPClosed_iff_isHallPiSubgroup_pCore`, `Group.isPClosed_iff_forall_sylow_normal`, `Group.isPClosed_iff_exists_sylow_normal`: $p$-closed groups and their six-way finite characterization.
- `Group.isNilpotent_iff_forall_isPClosed`, `Group.isNilpotent_iff_forall_isPNilpotent`: local characterizations of finite nilpotent groups via $p$-closure and $p$-nilpotency across all primes.
- `Sylow.forall_isCyclic_iff_exists`, `Group.isPNilpotent_of_isCyclic_sylow_minFac`, `Group.isPNilpotent_two_of_isCyclic_sylow`: Burnside's smallest-prime cyclic Sylow $p$-nilpotency criterion and its specialization at $p = 2$.
- `IsPGroup.isPGroup_two_mulAut_of_isCyclic`, `Subgroup.le_centralizer_of_isPGroup_two_isCyclic_of_odd_card`, `Subgroup.commute_of_isPGroup_two_isCyclic_of_odd_card`, `Subgroup.commutator_eq_bot_of_isPGroup_two_isCyclic_of_odd_card`, `Subgroup.isMulCommutative_sup_of_commute`, `Subgroup.isCyclic_sup_of_commute_of_coprime`, `Subgroup.isMulCommutative_sup_of_isPGroup_two_isCyclic_of_odd_card`, `Subgroup.isCyclic_sup_of_isPGroup_two_isCyclic_of_odd_card`: $2$-group automorphisms of finite cyclic $2$-groups, odd-order centralizer/commutativity criteria, and cyclic joins.
- `QuaternionGroup.quaternionRotations_eq_zpowers_a_one`, `QuaternionGroup.swapGeneratorsAut`, `QuaternionGroup.characteristic_quaternionRotations_iff`, `QuaternionGroup.exists_normal_isCyclic_index_two_of_normal_complement`: characteristic rotation subgroups of `QuaternionGroup n` ($n \neq 2$), the generator-swapping automorphism of $Q_8$, and index-$2$ normal cyclic subgroups of generalized quaternion $2$-extensions.
- `Group.isPClosed_three_and_isPNilpotent_two_perm_fin_three`, `Subgroup.piCore_compl_two_perm_fin_four`, `Subgroup.pCore_three_perm_fin_four`, `Group.not_isPNilpotent_and_not_isPClosed_perm_fin_four`, `QuaternionGroup.not_characteristic_quaternionRotations_two`, `QuaternionGroup.characteristic_quaternionRotations_four`: `[Nontrivial]` separation witnesses.

**Sources**: [Burnside 2012](https://doi.org/10.1017/cbo9781139237253), *Theory of Groups of Finite Order*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; Gorenstein 2007, *Finite Groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### $\pi$-Sylow Subgroups, $\pi$-Nilpotent Groups, and Coprime Automorphism Stabilization

`PaperLib.GroupTheory.Finite.PiNilpotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/PiNilpotent.lean) · 33 public theorems · 4 definitions · 955 lines

This module develops:

1. The **$\pi$-Sylow property** (`Group.SatisfiesPiSylow`): existence, domination of $\pi$-subgroups, and conjugacy of Hall $\pi$-subgroups, together with isomorphism invariance and proofs for all finite solvable groups (Philip Hall's theorem) and singleton prime sets $\{p\}$ (Sylow's theorem).
2. **$\pi$-nilpotent groups** (`Group.IsPiNilpotent`): groups $G$ for which $G / O_{\pi^c}(G)$ is a $\pi$-group, equivalence with `Group.IsPNilpotent` at $\pi = \{p\}$, isomorphism invariance, closure under quotients and subgroups, uniqueness and Hall characterization of normal $\pi^c$-complements (`eq_piCore_of_normal_isHallPiSubgroup`, `isPiNilpotent_tfae`), and the implication from nilpotency (`IsNilpotent.isPiNilpotent`).
3. **Coprime automorphism chain stabilization**: triviality of coprime-order automorphisms of a finite group stabilizing a normal series (`AddAut.eq_zero_of_stabilizes_normal_chain_of_coprime`, `eq_one_of_isPiGroup_compl_stabilizes_chain`) or acting nilpotently via iterated commutators $x \mapsto -x + \varphi(x)$ (`AddAut.eq_zero_of_coprime_of_iterated_sub_eq_zero`, `eq_one_of_isPiGroup_compl_iterated_sub_eq_zero`).
4. **Domain-authentic `[Nontrivial]` separation witnesses**: $\mathrm{Sym}(3)$ is $\{2\}$-nilpotent and satisfies `SatisfiesPiSylow π` for all $\pi$, $\mathrm{Sym}(3)$ fails `IsPiNilpotent {3}`, and $A_5$ fails `SatisfiesPiSylow {3, 5}`.

**Main declarations**

- `Group.SatisfiesPiSylow`, `Group.satisfiesPiSylow_def`, `Group.satisfiesPiSylow_iff`, `Group.SatisfiesPiSylow.exists_le_isHallPiSubgroup`, `Group.SatisfiesPiSylow.exists_isHallPiSubgroup`, `Group.SatisfiesPiSylow.exists_conj_eq`, `Group.SatisfiesPiSylow.normalCore_eq_piCore`, `MulEquiv.satisfiesPiSylow_congr`, `Group.IsSolvable.satisfiesPiSylow`, `Group.satisfiesPiSylow_singleton`.
- `Group.IsPiNilpotent`, `Group.isPiNilpotent_def`, `Group.isPiNilpotent_iff`, `Group.isPiNilpotent_singleton_iff_isPNilpotent`, `MulEquiv.isPiNilpotent_congr`, `Group.IsPiNilpotent.of_surjective`, `Group.IsPiNilpotent.quotient`, `Group.IsPiNilpotent.subgroup`, `Group.eq_piCore_of_normal_isHallPiSubgroup`, `Group.isPiNilpotent_tfae`, `Group.isPiNilpotent_iff_isHallPiSubgroup_piCore`, `Group.isPiNilpotent_iff_exists_normal_isHallPiSubgroup`, `IsNilpotent.isPiNilpotent`.
- `AddAut.eq_zero_of_stabilizes_normal_chain_of_coprime`, `AddAut.eq_one_of_stabilizes_normal_chain_of_coprime`, `eq_one_of_isPiGroup_compl_stabilizes_chain`, `hom_eq_one_of_isPiGroup_compl_stabilizes_chain`, `AddAut.eq_zero_of_coprime_of_iterated_sub_eq_zero`, `AddAut.eq_one_of_coprime_of_iterated_sub_eq_zero`, `eq_one_of_isPiGroup_compl_iterated_sub_eq_zero`, `hom_eq_one_of_isPiGroup_compl_iterated_sub_eq_zero`.
- `Group.isPiNilpotent_two_perm_fin_three`, `Group.satisfiesPiSylow_perm_fin_three`, `Group.not_isPiNilpotent_three_perm_fin_three`, `Group.not_satisfiesPiSylow_three_five_alternatingGroup_fin_five`.

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Doerk & Hawkes 1992](https://doi.org/10.1515/9783110870138), *Finite Soluble Groups*; Gorenstein 2007, *Finite Groups*


### Prime-Index Abelian Normal Subgroups, Cyclic Abelianizations of $p$-Groups,

`PaperLib.GroupTheory.Finite.PrimeIndexAbelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/PrimeIndexAbelian.lean) · 15 public theorems · 0 definitions · 753 lines

and Squarefree Structure

**Main declarations**

- `IsPGroup.isCyclic_of_isCyclic_quotient_commutator`, `IsPGroup.isCyclic_of_isCyclic_abelianization`.
- `Group.center_le_of_normal_isMulCommutative_index_prime`, `Group.card_eq_prime_mul_card_commutator_mul_card_center`, `Group.not_card_eq_prime_mul_card_commutator_mul_card_center_zmod_four`.
- `Group.exists_normal_complement_of_isCyclic_sylow_minFac`.
- `Subgroup.card_sup_eq_lcm_of_squarefree`, `Subgroup.card_inf_eq_gcd_of_squarefree`, `Subgroup.eq_of_normal_of_card_eq_of_squarefree`, `Group.isSolvable_of_squarefree`, `Group.isSolvable_of_not_isSimpleGroup_of_card_eq_prime_sq_mul_prime_mul_prime`.
- `IsPGroup.eq_two_and_three_of_prime_dvd_card_mulAut_of_card_sq`.

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*


### Prime-Power Elements, Prime-Power Covering Sets, and the Giudici–Morgan–Praeger Conjectures

`PaperLib.GroupTheory.Finite.PrimePowerCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/PrimePowerCovering.lean) · 51 public theorems · 15 definitions · 1,014 lines

Formalizes $p$-elements (`Group.IsPrimePowerElement`), elements of prime-power order (`Group.IsPrimePowerOrder`), subgroup prime-power sets (`Subgroup.primePowerSet`), ambient and automorphism prime-power covering sets (`Subgroup.primePowerCoveringSet`, `Subgroup.autPrimePowerCoveringSet`), the maximum prime-power automorphism/conjugacy class counts `Group.maxPrimePowerAutClasses` ($m(G)$) and `Group.maxPrimePowerConjClasses` ($m_0(G)$), the canonical external predicates (`Group.SatisfiesGuralnickSaxlCovering`, `Group.IsGMPOrderBound`) and open covering conjectures (`Group.PrimePowerCoveringConjectureOne`, `Group.PrimePowerCoveringConjectureTwo`) following `PaperLib/CONJECTURES.md`, their unconditional equivalence `Group.primePowerCoveringConjectureOne_iff_two`, and concrete `[Nontrivial]` witnesses on `alternatingGroup (Fin 4)` and `Multiplicative (ZMod 2)`.

**Main declarations**

- **Prime-power elements**: `Group.IsPrimePowerElement`, `Group.isPrimePowerElement_def`, `Group.isPrimePowerElement_iff`, `Group.isPrimePowerElement_one`, `Group.isPrimePowerElement_conj`, `Group.isPrimePowerElement_pow`, `Group.isPrimePowerElement_map_injective`, `Group.isPrimePowerElement_subtype_iff`, `Group.exists_isPrimePowerElement_mk'_eq`, `Group.IsPrimePowerOrder`, `Group.isPrimePowerOrder_def`, `Group.isPrimePowerOrder_iff`, `Group.isPrimePowerOrder_one`, `Group.isPrimePowerOrder_conj`, `Group.isPrimePowerOrder_pow`, `Group.isPrimePowerOrder_map_injective`, `Group.isPrimePowerOrder_subtype_iff`, `Group.exists_isPrimePowerOrder_mk'_eq`, `Group.closure_isPrimePowerOrder_eq_top`.
- **Prime-power sets & covering sets**: `Subgroup.primePowerSet`, `Subgroup.primePowerSet_def`, `Subgroup.mem_primePowerSet_iff`, `Subgroup.one_mem_primePowerSet`, `Subgroup.primePowerCoveringSet`, `Subgroup.primePowerCoveringSet_def`, `Subgroup.mem_primePowerCoveringSet_iff`, `Subgroup.primePowerSet_subset_primePowerCoveringSet`, `Subgroup.primePowerCoveringSet_mono`, `Subgroup.primePowerCoveringSet_eq_primePowerSet_of_normal`, `Subgroup.primePowerCoveringSet_subset_of_le_of_normal`, `Subgroup.primePowerCoveringSet_map_mulEquiv`, `Subgroup.le_of_primePowerCoveringSet_eq_of_normal`, `Subgroup.primePowerCoveringSet_inf_eq_of_normal`.
- **Class counts $m(G)$ and $m_0(G)$**: `MulAut.primePowerOrbits`, `Group.maxPrimePowerAutClasses`, `Group.maxPrimePowerAutClasses_def`, `Group.two_le_maxPrimePowerAutClasses_of_nontrivial`, `Group.two_le_maxPrimePowerAutClasses_of_isNonabelianSimple`, `ConjAct.primePowerOrbits`, `Group.maxPrimePowerConjClasses`, `Group.maxPrimePowerConjClasses_def`, `Group.maxPrimePowerAutClasses_le_maxPrimePowerConjClasses`, `MulEquiv.maxPrimePowerAutClasses_eq`, `MulEquiv.maxPrimePowerConjClasses_eq`.
- **External predicates, conjectures & equivalence**: `Subgroup.autPrimePowerCoveringSet`, `Subgroup.autPrimePowerCoveringSet_def`, `Subgroup.mem_autPrimePowerCoveringSet_iff`, `Subgroup.autPrimePowerCoveringSet_innerAut_eq`, `Group.SatisfiesGuralnickSaxlCovering`, `Group.satisfiesGuralnickSaxlCovering_def`, `Group.satisfiesGuralnickSaxlCovering_iff`, `Group.eq_top_of_autPrimePowerCoveringSet_eq_of_satisfiesGuralnickSaxlCovering`, `Group.IsGMPOrderBound`, `Group.isGMPOrderBound_def`, `Group.isGMPOrderBound_iff`, `Group.PrimePowerCoveringConjectureOne`, `Group.primePowerCoveringConjectureOne_def`, `Group.primePowerCoveringConjectureOne_iff`, `Group.PrimePowerCoveringConjectureTwo`, `Group.primePowerCoveringConjectureTwo_def`, `Group.primePowerCoveringConjectureTwo_iff`, `Group.primePowerCoveringConjectureOne_iff_two`.
- **Concrete witnesses**: `Subgroup.primePowerCoveringSet_kleinFour_alternatingGroup_fin_four`, `Subgroup.not_primePowerCoveringSet_bot_eq_top_multiplicative_zmod_two`.

**Sources**: [Guralnick & Saxl 2003](https://doi.org/10.1016/s0021-8693(03)00182-0), *Generation of finite almost simple groups by conjugates*; [Guralnick 1983](https://doi.org/10.1016/0021-8693(83)90190-4), *Subgroups of prime power index in a simple group*; [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3), *Finite Permutation Groups*; [Aschbacher 2000](https://doi.org/10.1017/cbo9781139175319), *Finite Group Theory*


### Maximal Dihedral Sylow $2$-Subgroups of $\mathrm{PGL}_2(\mathbb{F}_7)$

`PaperLib.GroupTheory.Finite.ProjectiveGeneralLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/ProjectiveGeneralLinear.lean) · 8 public theorems · 12 definitions · 762 lines

This module establishes unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) that the projective general linear group $\mathrm{PGL}_2(\mathbb{F}_7)$ (`PGL(2, ZMod 7)`) of order $336$ is non-solvable, yet every Sylow $2$-subgroup $S \in \mathrm{Syl}_2(\mathrm{PGL}_2(\mathbb{F}_7))$ is isomorphic to the dihedral group $D_{16}$ (`DihedralGroup 8`) of even order $16$ and is a nilpotent maximal subgroup of $\mathrm{PGL}_2(\mathbb{F}_7)$. This witnesses the sharpness of the odd-order hypothesis in Thompson's odd nilpotent maximal subgroup solvability theorem.

**Main results**

- `PaperLib.Matrix.ProjGenLinGroup.natCard_fin_two_zmod_seven`: $|\mathrm{PGL}_2(\mathbb{F}_7)| = 336$.
- `PaperLib.Matrix.ProjGenLinGroup.not_isSolvable_fin_two_zmod_seven`: $\mathrm{PGL}_2(\mathbb{F}_7)$ is not solvable.
- `PaperLib.Matrix.ProjGenLinGroup.nonempty_mulEquiv_dihedralGroup_eight_of_sylow_two`: every Sylow $2$-subgroup $S \in \mathrm{Syl}_2(\mathrm{PGL}_2(\mathbb{F}_7))$ is isomorphic to `DihedralGroup 8` ($D_{16}$).
- `PaperLib.Matrix.ProjGenLinGroup.natCard_sylow_two_fin_two_zmod_seven`, `PaperLib.Matrix.ProjGenLinGroup.even_natCard_sylow_two_fin_two_zmod_seven`: every Sylow $2$-subgroup of $\mathrm{PGL}_2(\mathbb{F}_7)$ has even cardinality $16$.
- `PaperLib.Matrix.ProjGenLinGroup.isNilpotent_sylow_two_fin_two_zmod_seven`: every Sylow $2$-subgroup of $\mathrm{PGL}_2(\mathbb{F}_7)$ is nilpotent.
- `PaperLib.Matrix.ProjGenLinGroup.isCoatom_sylow_two_fin_two_zmod_seven`: every Sylow $2$-subgroup of $\mathrm{PGL}_2(\mathbb{F}_7)$ is a maximal subgroup (`IsCoatom`).
- `PaperLib.Matrix.ProjGenLinGroup.not_isSolvable_and_forall_sylow_two_isCoatom_fin_two_zmod_seven`: combined sharpness witness for Thompson's odd nilpotent maximal subgroup solvability theorem on `PGL(2, ZMod 7)`.

**Sources**: Gorenstein 2007, *Finite Groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*


### Pseudocentralizers, Pseudo Chermak–Delgado Measures, and Extension Lattices

`PaperLib.GroupTheory.Finite.Pseudocentralizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/Pseudocentralizer.lean) · 86 public theorems · 9 definitions · 1,111 lines

Theory of **pseudocentralizers** relative to a homomorphism $q : G \to K$, the **pseudo Chermak–Delgado measure** $m_G^q(H)$ on finite groups, the self-dual modular **pseudo Chermak–Delgado lattice** $\mathcal{PCD}_q(G)$, and lift correspondence along surjective homomorphisms and group extensions, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Subgroup.pseudocentralizer`: pseudocentralizer $C_G^q(S) = q^{-1}(C_K(q(S)))$.
- `Subgroup.pseudoChermakDelgadoMeasure`: pseudo Chermak–Delgado measure $m_G^q(H) = \lvert H \rvert \cdot \lvert C_G^q(H) \rvert$.
- `Group.maxPseudoChermakDelgadoMeasure`: maximum measure $m^{*,q}(G)$ on a finite group $G$.
- `Subgroup.IsPseudoChermakDelgado`, `PseudoChermakDelgado`: maximizing predicate and bundled lattice carrier $\mathcal{PCD}_q(G)$.
- `PseudoChermakDelgado.pseudocentralizer`, `PseudoChermakDelgado.pseudocentralizerOrderIso`: involutive anti-isomorphism $H \mapsto C_G^q(H)$ on $\mathcal{PCD}_q(G)$.
- `PseudoChermakDelgado.comapOrderIso`: canonical order isomorphism $\mathcal{CD}(K) \simeq_o \mathcal{PCD}_q(G)$ along a surjective homomorphism $q : G \to K$.

**Main results**

- `Subgroup.pseudocentralizer_normal_of_normal`, `Subgroup.centralizer_le_pseudocentralizer`, `Subgroup.map_pseudocentralizer_eq_centralizer_map`, `Subgroup.ker_le_pseudocentralizer`, `Subgroup.pseudocentralizer_sup_eq_coe_mul`: structural and lattice laws ($P$-properties) for pseudocentralizers.
- `GroupExtension.natCard_subgroup_eq_mul`, `GroupExtension.natCard_pseudocentralizer`: cardinality decomposition formulas in arbitrary group extensions $1 \to G_1 \to G \to G_2 \to 1$.
- `Subgroup.pseudoChermakDelgadoMeasure_le_pseudocentralizer`, `Subgroup.pseudoChermakDelgadoMeasure_mul_le`, `PseudoChermakDelgado.instLattice`, `PseudoChermakDelgado.instBoundedOrder`, `PseudoChermakDelgado.instIsModularLattice`: supermodularity and self-dual bounded modular lattice structure of $\mathcal{PCD}_q(G)$.
- `GroupExtension.pseudoChermakDelgadoMeasure_eq`, `GroupExtension.isPseudoChermakDelgado_iff_map_and_ker_le`, `GroupExtension.isPseudoChermakDelgado_iff_exists_comap`: extension formulas and lift characterizations.
- `Group.maxPseudoChermakDelgadoMeasure_perm_fin_three_sign`, `Subgroup.isPseudoChermakDelgado_top_and_not_isChermakDelgado_perm_fin_three_sign`: separation witness on $\mathrm{Sym}(\mathrm{Fin}\, 3)$ via `Equiv.Perm.sign`.

**Sources**: [Chermak & Delgado 1989](https://doi.org/10.1090/s0002-9939-1989-0994774-4), *A Measuring Argument for Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*


### Quasirandom Groups

`PaperLib.GroupTheory.Finite.Quasirandom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/Quasirandom.lean) · 14 public theorems · 4 definitions · 453 lines

This module defines Gowers' notion of a $d$-quasirandom group: a group `G` in which every non-trivial finite-dimensional complex representation has dimension at least `d`.

**Main declarations**

- `Group.IsQuasirandom`: $d$-quasirandomness predicate on a group `G`.
- `Group.isQuasirandom_def`: definitional equivalence.
- `Group.IsQuasirandom.le_finrank`, `Group.isQuasirandom_iff_forall_finrank`: universe-polymorphic dimension lower bounds.
- `Group.isQuasirandom_iff_forall_isIrreducible`, `Group.isQuasirandom_iff_forall_irrepModel`, `Group.IsQuasirandom.le_dim_irrepModel`: irreducible and unitary-model characterizations for finite groups.
- `Group.isQuasirandom_two_of_isSimpleGroup`, `Group.not_isQuasirandom_two_perm_fin_three`: non-abelian simple groups are $2$-quasirandom while `Equiv.Perm (Fin 3)` is not.

**Sources**: [Gowers 2008](https://doi.org/10.1017/s0963548307008826), *Quasirandom Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*


### Gowers Quasirandom Groups, Convolution Mixing, and Special Linear Bounds

`PaperLib.GroupTheory.Finite.QuasirandomConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/QuasirandomConvolution.lean) · 23 public theorems · 5 definitions · 991 lines

A finite group $G$ is *quasirandom* in the sense of Gowers (2008) when every nontrivial finite-dimensional complex representation of $G$ has large dimension $d$. Diagonalizing the positive self-adjoint Gram operator $M = T_X^* T_X$ of left convolution by $X \subseteq G$ on the zero-sum hyperplane $V_0 \le \ell^2(G)$ and exploiting $G$-equivariance under the fixed-point-free right-regular representation forces the top eigenspace of $M$ to have dimension at least $d$. Combining this multiplicity lower bound with Bessel's inequality yields Gowers's spectral convolution estimate $d \, \lVert T_X u \rVert^2 \le \lvert G \rvert \, \lvert X \rvert \, \lVert u \rVert^2$ on $V_0$, the Babai–Nikolov–Pyber bipartite mixing inequality, and Gowers's triple-product theorem $A B C = G$ whenever $\lvert G \rvert^3 < d \, \lvert A \rvert \, \lvert B \rvert \, \lvert C \rvert$.

**Main declarations**

- `PaperLib.Group.HasMinRepDim`: predicate asserting that every nontrivial finite-dimensional complex representation of `G` has dimension at least `d`.
- `PaperLib.Group.HasMinRepDim.le_finrank`: universe-polymorphic elimination of `PaperLib.Group.HasMinRepDim` for arbitrary finite-dimensional `ℂ`-representations `(V : Type*)`.
- `PaperLib.MulEquiv.hasMinRepDim_iff`: invariance of `PaperLib.Group.HasMinRepDim` under group isomorphism.
- `PaperLib.Group.zeroSumSubspace`, `PaperLib.Group.leftConv`: the zero-sum hyperplane in `EuclideanSpace ℂ G` and the left-convolution operator `(T_X f) g = ∑ x ∈ X, f (x⁻¹ * g)`.
- `PaperLib.Group.HasMinRepDim.mul_norm_leftConv_sq_le`: Gowers's spectral convolution bound `d * ‖leftConv X u‖ ^ 2 ≤ Fintype.card G * X.card * ‖u‖ ^ 2` for `u ∈ zeroSumSubspace G`.
- `PaperLib.Group.HasMinRepDim.sq_card_mul_mem_sub_le`: the Babai–Nikolov–Pyber mixing inequality for `{(x, y) ∈ X ×ˢ Y | x * y ∈ Z}`.
- `PaperLib.Group.HasMinRepDim.mul_mul_eq_univ_finset`, `PaperLib.Group.HasMinRepDim.mul_mul_eq_univ`: Gowers's triple-product covering theorem `X * Y * Z = Finset.univ` and `A * B * C = Set.univ`.
- `PaperLib.Matrix.SpecialLinearGroup.finrank_ge_sub_one_of_charTwo`: characteristic-`2` Jordan–Schur bound `Fintype.card k - 1 ≤ Module.finrank E V` for `SL(2, k)`.
- `PaperLib.Matrix.SpecialLinearGroup.finrank_ge_half_of_nontrivial_representation`, `PaperLib.Matrix.SpecialLinearGroup.hasMinRepDim_half`, `PaperLib.Matrix.SpecialLinearGroup.mul_mul_eq_univ_of_ncard_gt`, `PaperLib.Matrix.SpecialLinearGroup.mul_mul_eq_univ_of_natCard_lt`: unconditional all-characteristic Jordan–Schur lower bound and triple-product covering theorem for `SL(2, k)`.
- `PaperLib.Group.not_hasMinRepDim_two_of_commGroup`, `PaperLib.Group.hasMinRepDim_sl2_zmod_five`: abelian obstruction at `d = 2` and positive benchmark on `SL(2, ZMod 5)`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Finite.QuasirandomConvolution` covering gowers quasirandom finite groups, spectral convolution mixing on the zero-sum subspace, the Babai–Nikolov–Pyber bipartite mixing inequality, triple-product covering ABC = G, and representation-dimension lower bounds for SL_2(k). (23 declarations; Gowers 2008; Babai, Nikolov & Pyber 2008; Tao 2015; Serre 1977)

**Sources**: [Tao 2015](https://doi.org/10.1090/gsm/164), *Expansion in Finite Simple Groups of Lie Type*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; Gorenstein 2007, *Finite Groups*; [Gowers 2008](https://doi.org/10.1017/s0963548307008826), *Quasirandom Groups*; [Babai, Nikolov & Pyber 2008](https://openalex.org/W2001753575), *Product growth and mixing in finite groups*


### Gowers's Quasirandom Mixing Inequality and Semisimple Quotient Conjecture

`PaperLib.GroupTheory.Finite.QuasirandomMixing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/QuasirandomMixing.lean) · 9 public theorems · 16 definitions · 1,075 lines

This module builds on `PaperLib.GroupTheory.Finite.Quasirandom` (`Group.IsQuasirandom`) to prove Gowers's product-free triple mixing inequality (`Group.gowers_productFree_triple_bound`) and its single-set specialization (`Group.gowers_productFree_set_bound`), together with real-threshold ceiling equivalence, abelian and cyclic non-quasirandomness witnesses, and Pratt's semisimple group-algebra quotient conjecture (`Group.QuasirandomSemisimpleQuotientConjecture`) under standard Lean axioms.

**Main declarations**

- `Group.isQuasirandom_ceil_iff`: equivalence between `Group.IsQuasirandom G ⌈D⌉₊` and real dimension lower bounds `D ≤ (n : ℝ)` on nontrivial complex representations.
- `Group.gowers_productFree_triple_bound`, `Group.gowers_productFree_set_bound`: Gowers's mixing inequality $d |A| |B| |C| \le |G|^3$ for product-free triples and the single-set product-free specialization $d |A|^3 \le |G|^3$.
- `Group.not_isQuasirandom_two_of_finite_isMulCommutative`, `Group.not_isQuasirandom_two_zmod`, `Group.gowers_productFree_triple_bound_zmod_two_witness`: non-vacuity and sharpness witnesses on nontrivial finite abelian groups and $\mathbb{Z}/2\mathbb{Z}$.
- `Group.QuasirandomSemisimpleQuotientConjecture`, `Group.quasirandomSemisimpleQuotientConjecture_def`, `Group.quasirandomSemisimpleQuotientConjecture_iff`, `Group.QuasirandomSemisimpleQuotientConjecture.finrank_quotient_jacobson_ge`: Pratt's conjecture (2022) on the dimension of $K[G] / J(K[G])$ for $|G|^{\varepsilon}$-quasirandom finite groups uniformly over all fields $K$, and its universe-polymorphic consequence.

**Sources**: [Gowers 2008](https://doi.org/10.1017/s0963548307008826), *Quasirandom Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*


### Rank Graphs of Finite Groups and Solvable Connectivity Reductions

`PaperLib.GroupTheory.Finite.RankGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/RankGraph.lean) · 55 public theorems · 11 definitions · 1,493 lines

For a group `G` and generator bound `d : ℕ`, `Group.rankGraphAt G d` ($\Gamma_d(G)$) is the simple graph on `G` joining distinct `x, y : G` that lie in a common generating finset of cardinality at most `d`, `Group.nonIsolatedRankGraphAt G d` ($\Delta_d(G)$) is its subgraph induced on non-isolated vertices (`Group.IsNonIsolatedInRankGraphAt`), and `Group.rankGraph G` ($\Delta(G) = \Delta_{d(G)}(G)$) is the rank graph at `d = Group.rank G`.

**Main declarations**

- `Group.rankGraphAt`, `Group.IsNonIsolatedInRankGraphAt`, `Group.nonIsolatedRankGraphAt`, `Group.rankGraph`, `Group.nonIsolatedRankGraphAtInduceIso`, `Group.rankGraphAt_adj_iff_exists_fin`, `Group.rankGraphAt_adj_iff_card_eq`, `Group.rankGraphAt_rank_adj_iff_card_eq`.
- `MulEquiv.rankGraphAtIso`, `MulEquiv.nonIsolatedRankGraphAtIso`, `MulEquiv.preconnected_nonIsolatedRankGraphAt_iff`, `MulEquiv.connected_nonIsolatedRankGraphAt_iff`.
- `Group.isNonIsolatedInGeneratingGraph_iff_rankGraphAt_two`, `Group.nonIsolatedGeneratingGraphIsoRankGraphAtTwo`, `Group.preconnected_nonIsolatedGeneratingGraph_iff_rankGraphAt_two`, `Group.nonempty_nonIsolatedRankGraphAt_iff`, `Group.preconnected_nonIsolatedRankGraphAt_of_rank_lt`, `Group.connected_nonIsolatedRankGraphAt_of_rank_lt`, `Group.preconnected_nonIsolatedRankGraphAt_of_isCyclic`.
- `Group.GeneratingGraphConnectedConjecture`, `Group.generatingGraphConnectedConjecture_iff`, `Group.GeneratingGraphConnectedConjecture.preconnected`.
- `Group.connected_rankGraphAt_of_quotient_frattini`, `Group.preconnected_nonIsolatedRankGraphAt_of_quotient_frattini`, `Group.exists_mul_mem_reachable_of_quotient`, `Group.exists_mul_mem_reachable_nonIsolated_of_quotient`, `Group.reachable_conj_of_isNonIsolatedInRankGraphAt`, `Group.preconnected_nonIsolatedRankGraphAt_of_isSolvable_normal`, `Group.preconnected_nonIsolatedGeneratingGraph_of_isSolvable_normal`, `Group.preconnected_nonIsolatedRankGraphAt_of_isSolvable`, `Group.preconnected_nonIsolatedGeneratingGraph_of_isSolvable`, `Group.connected_nonIsolatedRankGraphAt_of_isSolvable`, `Group.generatingGraphConnectedConjecture_iff_solvableRadical_eq_bot`.
- Concrete witnesses on `Multiplicative (ZMod 2 × ZMod 2)`, `Equiv.Perm (Fin 3)`, and `PUnit`.

**Sources**: [Lucchini & Maróti 2009](https://doi.org/10.1090/s0002-9939-09-09992-4), *On the clique number of the generating graph of a finite group*; [Breuer, Guralnick, Lucchini et al. 2010](https://doi.org/10.1112/blms/bdq017), *Hamiltonian cycles in the generating graphs of finite groups*; [Breuer, Guralnick & Kantor 2008](https://doi.org/10.1016/j.jalgebra.2007.10.028), *Probabilistic generation of finite simple groups, II*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Doerk & Hawkes 1992](https://doi.org/10.1515/9783110870138), *Finite Soluble Groups*


### Minimal Non-Nilpotent (Schmidt) Groups: Solvability and Sylow Structure

`PaperLib.GroupTheory.Finite.SchmidtGroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/SchmidtGroup/Basic.lean) · 15 public theorems · 2 definitions · 999 lines

This module defines minimal non-nilpotent groups (`PaperLib.Group.IsSchmidtGroup`)—groups that are not nilpotent while every proper subgroup is nilpotent—and proves their permanence properties, central-quotient preservation, existence inside finite non-nilpotent groups, elementary solvability via maximal-subgroup intersections and disjoint conjugate counting (without Burnside's $p^a q^b$ theorem), and Schmidt's Sylow and commutator structure theorem (Schmidt 1924, Iwasawa 1941, Golfand 1948), under standard Lean axioms.

**Main definitions**

- `PaperLib.Group.IsSchmidtGroup`: predicate for minimal non-nilpotent (Schmidt) groups.

**Main results**

- `PaperLib.Group.isSchmidtGroup_iff`, `PaperLib.Group.IsSchmidtGroup.not_isNilpotent`, `PaperLib.Group.IsSchmidtGroup.isNilpotent_of_lt_top`: definitional characterization and projections.
- `PaperLib.MulEquiv.isSchmidtGroup_iff`, `PaperLib.Group.IsSchmidtGroup.of_mulEquiv`: invariance under multiplicative group isomorphisms.
- `PaperLib.Group.IsSchmidtGroup.nontrivial`, `PaperLib.Group.IsSchmidtGroup.not_isMulCommutative`, `PaperLib.Group.IsSchmidtGroup.not_isCyclic`, `PaperLib.Group.IsSchmidtGroup.not_isPGroup`: elementary exclusions.
- `PaperLib.Group.IsSchmidtGroup.quotient_center`, `PaperLib.Group.exists_isSchmidtGroup_subgroup_of_not_isNilpotent`: central-quotient preservation and existence of Schmidt subgroups in finite non-nilpotent groups.
- `PaperLib.Group.IsSchmidtGroup.exists_normal_proper_nontrivial`, `PaperLib.Group.IsSchmidtGroup.isSolvable`: elementary existence of nontrivial proper normal subgroups and solvability.
- `PaperLib.Group.IsSchmidtGroup.exists_sylow_structure`, `PaperLib.Group.IsSchmidtGroup.sylow_structure_of_normal`: Schmidt's Sylow and commutator structure theorem.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; Gorenstein 2007, *Finite Groups*; [Ballester-Bolinches, Esteban-Romero & Robinson 2005](https://doi.org/10.1090/s0002-9939-05-07996-7), *On finite minimal non-nilpotent groups*


### Central Structure, Frattini Intersection, and Central Quotients of Schmidt Groups

`PaperLib.GroupTheory.Finite.SchmidtGroup.CentralQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/SchmidtGroup/CentralQuotient.lean) · 14 public theorems · 0 definitions · 906 lines

Building on `PaperLib.GroupTheory.Finite.SchmidtGroup.Basic`, this module establishes the fine central and Frattini structure of finite Schmidt groups (Schmidt 1924, Iwasawa 1941, Golfand 1948), the exponent and element-order obstruction for their central quotients `G ⧸ Subgroup.center G`, and explicit finite witnesses separating Schmidt groups from nilpotent and non-minimal non-nilpotent groups, under standard Lean axioms:

1. **Frattini intersection and center of `P`**: For a finite Schmidt group `G` with nontrivial normal Sylow `p`-subgroup `P` and nontrivial Sylow `q`-subgroup `Q` (`p ≠ q`), both `P ⊓ Subgroup.center G` and `P ⊓ Subgroup.centralizer (Q : Set G)` coincide with `(frattini P).map P.subtype`, proved via the multiplicative coprime trace homomorphism on the elementary abelian Frattini quotient `P ⧸ frattini P`. When `P` is non-commutative, `(Subgroup.center P).map P.subtype` also equals `(frattini P).map P.subtype`.
2. **Center decomposition and central quotient exponent (`G ⧸ Subgroup.center G`)**: `Nat.card ↥(Q ⊓ Subgroup.center G) * q = Nat.card Q`, `Subgroup.center G = (frattini P).map P.subtype ⊔ (Q ⊓ Subgroup.center G)`, `Monoid.exponent (G ⧸ Subgroup.center G) = p * q`, and for every `x : G ⧸ Subgroup.center G`, `¬ p * q ∣ orderOf x` (hence `orderOf x ≠ p * q` and `orderOf x ≠ Monoid.exponent (G ⧸ Subgroup.center G)`).
3. **Explicit finite witnesses and non-examples**: `Equiv.Perm (Fin 3)` and `alternatingGroup (Fin 4)` are Schmidt groups, whereas `DihedralGroup 4` (nilpotent $2$-group) and `Equiv.Perm (Fin 4)` (containing a proper non-nilpotent point stabilizer) are not Schmidt groups.

**Main results**

- `PaperLib.Group.IsSchmidtGroup.inf_centralizer_eq_map_frattini`, `PaperLib.Group.IsSchmidtGroup.inf_center_eq_map_frattini`, `PaperLib.Group.IsSchmidtGroup.inf_center_eq_inf_centralizer`: Frattini intersection identities.
- `PaperLib.Group.IsSchmidtGroup.map_center_eq_map_frattini_of_not_isMulCommutative`: center of a non-abelian normal Sylow `p`-subgroup equals its Frattini subgroup.
- `PaperLib.Group.IsSchmidtGroup.natCard_inf_center_mul_prime`, `PaperLib.Group.IsSchmidtGroup.center_eq_map_frattini_sup_inf_center`: center index and decomposition.
- `PaperLib.Group.IsSchmidtGroup.not_mul_dvd_orderOf_quotient_center`, `PaperLib.Group.IsSchmidtGroup.orderOf_quotient_center_ne_mul`, `PaperLib.Group.IsSchmidtGroup.exponent_quotient_center`, `PaperLib.Group.IsSchmidtGroup.orderOf_quotient_center_ne_exponent`: exponent and element-order obstruction for `G ⧸ Subgroup.center G`.
- `PaperLib.Group.isSchmidtGroup_perm_fin_three`, `PaperLib.Group.isSchmidtGroup_alternatingGroup_fin_four`, `PaperLib.Group.not_isSchmidtGroup_dihedralGroup_four`, `PaperLib.Group.not_isSchmidtGroup_perm_fin_four`: explicit finite witnesses and non-examples.

**Sources**: [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; Gorenstein 2007, *Finite Groups*; [Ballester-Bolinches, Esteban-Romero & Robinson 2005](https://doi.org/10.1090/s0002-9939-05-07996-7), *On finite minimal non-nilpotent groups*


### Subset Factorizations of Groups: Core Predicates, Factor Algebra, and Coset Criteria

`PaperLib.GroupTheory.Finite.SubsetFactorization.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/SubsetFactorization/Basic.lean) · 55 public theorems · 9 definitions · 1,185 lines

This module develops the foundational theory of multifold subset factorizations of groups without unnecessary finiteness hypotheses, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Core predicates (`PaperLib.Group.listFactorProd`, `PaperLib.Set.IsSubsetFactorizationOn`, `PaperLib.Group.IsListFactorization`, `PaperLib.Group.HasShapeFactorization`, `PaperLib.Group.IsKFactorizable`, `PaperLib.Group.IsMultifoldFactorizable`)**: API characterizations (`_def`, `@[simp, grind =] _iff` / `@[grind =] _iff`), exact correspondence with `Subgroup.IsComplement` and `Subgroup.IsFactorization`, and basic splitting equivalences (`PaperLib.Group.appendFactorEquiv`, `PaperLib.Group.consFactorEquiv`).
2. **Multiplicative-equivalence invariance**: transport of all subset-factorization predicates along `e : G ≃* H`.
3. **Factor algebra, reversal, and coset injectivity criteria**: factor refinement (`refine_factor`), block coalescing (`coalesce`, `coalesce_pair`), telescoping normalization (`PaperLib.Set.IsSubsetFactorizationOn.exists_subset_one_mem`), subgroup-subset equivalence (`PaperLib.Group.subgroup_hasShapeFactorization_iff_isSubsetFactorizationOn`), inversion reversal (`reverse_inv`, `reverse`), and left- and right-coset injectivity criteria for prepending or appending a finite-index subgroup.

**Main definitions**

- `PaperLib.Group.listFactorProd`, `PaperLib.Set.IsSubsetFactorizationOn`, `PaperLib.Group.IsListFactorization`, `PaperLib.Group.HasShapeFactorization`, `PaperLib.Group.IsKFactorizable`, `PaperLib.Group.IsMultifoldFactorizable`.
- `PaperLib.Group.appendFactorEquiv`, `PaperLib.Group.consFactorEquiv`, `PaperLib.Group.singletonFactorEquiv`.

**Main results**

- `PaperLib.Group.isListFactorization_pair_iff`, `PaperLib.Group.isListFactorization_pair_subgroup_iff`, `PaperLib.Group.isListFactorization_pair_subgroup_iff_isFactorization_and_disjoint`.
- `PaperLib.MulEquiv.isSubsetFactorizationOn_iff`, `PaperLib.MulEquiv.isListFactorization_iff`, `PaperLib.MulEquiv.hasShapeFactorization_iff`, `PaperLib.MulEquiv.isKFactorizable_iff`, `PaperLib.MulEquiv.isMultifoldFactorizable_iff`.
- `PaperLib.Set.IsSubsetFactorizationOn.refine_factor`, `PaperLib.Group.IsListFactorization.refine_factor`, `PaperLib.Group.HasShapeFactorization.refine_factor`, `PaperLib.Group.IsListFactorization.coalesce`, `PaperLib.Group.HasShapeFactorization.coalesce`, `PaperLib.Group.HasShapeFactorization.coalesce_pair`, `PaperLib.Set.IsSubsetFactorizationOn.exists_subset_one_mem`, `PaperLib.Group.subgroup_hasShapeFactorization_iff_isSubsetFactorizationOn`, `PaperLib.Group.isListFactorization_append_subgroup_of_injective_quotient`, `PaperLib.Group.isListFactorization_cons_subgroup_of_injective_quotient`, `PaperLib.Group.IsListFactorization.reverse_inv`, `PaperLib.Group.HasShapeFactorization.reverse`, `PaperLib.Group.hasShapeFactorization_reverse_iff`.

**Literature-linked results**

- *theorem, close match* — Foundational algebra of subset factorizations of groups: factor refinement, block coalescing, identity normalization, coset criteria, and inversion reversal. (6 declarations; Szabó & Sands 2009)

**Sources**: [Szabó & Sands 2009](https://doi.org/10.1201/9781420090475), *Factoring Groups into Subsets*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


### Canonical Subset-Factorization Conjectures and Partial Normal-Subgroup Reductions

`PaperLib.GroupTheory.Finite.SubsetFactorization.Conjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/SubsetFactorization/Conjectures.lean) · 6 public theorems · 1 definitions · 173 lines

Flags: states conjecture(s)

This module defines the open conjecture for alternating groups (`PaperLib.Group.AlternatingGroupMultifoldConjecture`), proves that no symmetric group of degree `≥ 3` possesses a normal subgroup of order `2` (`PaperLib.Equiv.Perm.not_exists_normal_card_two`), and derives the sharp even-endpoint conditional bridge from `PaperLib.Group.AlternatingGroupMultifoldConjecture` to `Equiv.Perm (Fin n)` (`n > 5`), alongside unconditional low-degree verification for `S_2, S_3, S_4, S_5`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Group.AlternatingGroupMultifoldConjecture`.

**Main results**

- `PaperLib.Group.alternatingGroupMultifoldConjecture_def`, `PaperLib.Group.alternatingGroupMultifoldConjecture_iff`, and (in `PaperLib.Group`) `AlternatingGroupMultifoldConjecture.hasShapeFactorization_perm_of_two_dvd_endpoint`.
- `PaperLib.Equiv.Perm.not_exists_normal_card_two`, `PaperLib.Equiv.Perm.isMultifoldFactorizable_fin_two`, `PaperLib.Equiv.Perm.isMultifoldFactorizable_of_le_five`.

**Literature-linked results**

- *conjecture, exact match* — Kabenyuk's alternating-group multifold subset-factorization conjecture (2024, Conjecture 6.1): every finite alternating group A_n with n > 5 is multifold-factorizable. (1 declaration; Kabenyuk 2024)

**Sources**: [Kabenyuk 2024](https://doi.org/10.48550/arxiv.2401.09306), *Factorizations of simple groups of order 168 and 360*; [Szabó & Sands 2009](https://doi.org/10.1201/9781420090475), *Factoring Groups into Subsets*


### Double-Coset Factorizations, Case 1–3 Bounds, and Conflict-Graph Criteria

`PaperLib.GroupTheory.Finite.SubsetFactorization.DoubleCoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/SubsetFactorization/DoubleCoset.lean) · 16 public theorems · 4 definitions · 1,080 lines

This module develops double-coset criteria, normalization and binomial counting bounds, and the independent-set conflict-graph criterion for multifold subset factorizations, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Double-coset factorization criterion**: for subgroups `A, B ≤ G` and a double-coset transversal `T` of `A \ G / B`, `IsListFactorization G [(A : Set G), T, (B : Set G)]` holds if and only if `∀ x : G, MulAut.conj x • A ⊓ B = ⊥` (`PaperLib.Group.isListFactorization_doubleCoset_iff`), with coprime-order specialization `PaperLib.Group.hasShapeFactorization_of_coprime_card`.
2. **Coset-transversal counting & General Cases 1–2**: exact `Nat.choose` formulas for normalized `(B.ncard - 1)`-subsets avoiding `A * D` inside a right transversal `W` of `A` (`PaperLib.Group.transversal_candidate_card`), normalization of 4-factorizations in Case 1 (subgroups `A, D ≤ G` with `∀ x, MulAut.conj x • A ⊓ D = ⊥`) and Case 2 (`A ≤ G` and subset `D` with distinct right cosets, plus its left-coset dual for `D ≤ G` and `A`), and candidate counts in `V'` and `G \ (A * B * D)`.
3. **General Case 3 (conflict graph)**: `PaperLib.Group.factorConflictGraph A B D` on `V := {x : G | ((A : Set G) * B * {x} * D).ncard = m}` and the independent-set theorem `PaperLib.Group.isListFactorization_of_isIndepSet_factorConflictGraph`.

**Main definitions**

- `PaperLib.DoubleCoset.IsSubsetTransversal`, `PaperLib.Group.factorConflictGraph`.

**Main results**

- `PaperLib.DoubleCoset.exists_isSubsetTransversal`, `PaperLib.DoubleCoset.IsSubsetTransversal.ncard_eq_card_quotient`.
- `PaperLib.Group.isListFactorization_doubleCoset_iff`, `PaperLib.Group.hasShapeFactorization_of_coprime_card`.
- `PaperLib.Set.ncard_powersetCard_eq_choose`, `PaperLib.Group.transversal_candidate_card`.
- `PaperLib.Group.exists_normalized_caseOne`, `PaperLib.Group.caseOne_candidate_cards`, `PaperLib.Group.exists_normalized_caseTwo_left`, `PaperLib.Group.caseTwo_left_bounds`, `PaperLib.Group.exists_normalized_caseTwo_right`, `PaperLib.Group.caseTwo_right_bounds`.
- `PaperLib.Group.factorConflictGraph_adj`, `PaperLib.Group.isListFactorization_of_isIndepSet_factorConflictGraph`.

**Literature-linked results**

- *theorem, exact match* — Double-coset 3-factorization criterion, binomial candidate bounds, and conflict-graph independent-set construction for 4-factorizations. (8 declarations; Kabenyuk 2024; Szabó & Sands 2009)

**Sources**: [Kabenyuk 2024](https://doi.org/10.48550/arxiv.2401.09306), *Factorizations of simple groups of order 168 and 360*; [Szabó & Sands 2009](https://doi.org/10.1201/9781420090475), *Factoring Groups into Subsets*


### Supersolvable Families, Non-Supersolvable Landscapes (`A_4`, `S_4`, `A_5`, `S_5`), and Conjectures

`PaperLib.GroupTheory.Finite.SubsetFactorization.Families` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/SubsetFactorization/Families.lean) · 30 public theorems · 6 definitions · 1,168 lines

Flags: states conjecture(s)

This module develops the structural classification of multifold subset factorizations across group classes, establishes the sharp dichotomy among alternating and symmetric groups of degrees `4` and `5`, and formulates pure `Prop` definitions of open subset-factorization conjectures, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Supersolvable and nilpotent families**:
- `PaperLib.Group.IsSupersolvable.isMultifoldFactorizable`: every finite supersolvable group is multifold-factorizable, with corollaries for finite nilpotent groups, `p`-groups, abelian groups, `Z`-groups, dihedral groups (`PaperLib.DihedralGroup.instIsSupersolvable`, `PaperLib.DihedralGroup.isMultifoldFactorizable`), and generalized quaternion groups (`PaperLib.QuaternionGroup.isMultifoldFactorizable`).
2. **Sharp `A_4` vs. `S_4` dichotomy**:
- `PaperLib.alternatingGroup.not_hasShapeFactorization_fin_four_two_three_two`: `A_4` has no `[2, 3, 2]` factorization (hence is not `3`-factorizable or multifold-factorizable), yet IS `2`-factorizable (`PaperLib.alternatingGroup.isTwoFactorizable_fin_four`).
- `PaperLib.Equiv.Perm.isMultifoldFactorizable_fin_four`: `S_4` (solvable, non-supersolvable, order `24`) IS multifold-factorizable, combining prime-index reduction from a Sylow `2`-subgroup of order `8` with an explicit `[2, 3, 2, 2]` coset factorization.
3. **Sharp `A_5` vs. `S_5` dichotomy**:
- `PaperLib.alternatingGroup.not_hasShapeFactorization_fin_five_two_fifteen_two`: `A_5` (simple, order `60`) has no `[2, 15, 2]` factorization (nor `[2, 3, 5, 2]` or `[2, 5, 3, 2]`), proved via cycle-type characterization and conjugate-involution obstruction, yet `A_5` IS `2`-factorizable (`PaperLib.alternatingGroup.isTwoFactorizable_fin_five`) and realizes `10` of the `12` prime `4`-shapes (`[2, 2, 3, 5]`, `[2, 3, 2, 5]`, `[3, 2, 2, 5]`, `[2, 5, 2, 3]`, `[2, 2, 5, 3]` and their reversals).
- `PaperLib.Equiv.Perm.isMultifoldFactorizable_fin_five`: `S_5` (unsolvable, order `120`) IS multifold-factorizable, lifting the `10` realized `4`-shapes of `A_5` (index `2`) together with `S_4 ≤ S_5` (index `5`) to realize all `20` prime `5`-shapes of `120`.
4. **Open conjectures (pure `Prop` definitions, zero `axiom`/`sorry`)**:
- `PaperLib.Group.TwoFactorizationConjecture`, `PaperLib.Group.SimpleGroupTwoFactorizationConjecture`, and `PaperLib.Group.SymmetricGroupMultifoldConjecture` with `_def`, `@[grind =] _iff_perm`, and universe-polymorphic `_iff.{u}` characterizations, plus conditional implications and unconditional refutations of naive universal `3`-factorization (`PaperLib.Group.not_forall_isThreeFactorizable`) and simple-group `3`-factorization (`PaperLib.Group.not_forall_simple_isThreeFactorizable`).

**Main definitions**

- `PaperLib.Group.TwoFactorizationConjecture`, `PaperLib.Group.SimpleGroupTwoFactorizationConjecture`, `PaperLib.Group.SymmetricGroupMultifoldConjecture`.

**Main results**

- `PaperLib.Group.IsSupersolvable.isMultifoldFactorizable`, `PaperLib.Group.isMultifoldFactorizable_of_isNilpotent`, `PaperLib.IsPGroup.isMultifoldFactorizable`, `PaperLib.Group.isMultifoldFactorizable_of_isMulCommutative`, `PaperLib.IsZGroup.isMultifoldFactorizable`, `PaperLib.DihedralGroup.instIsSupersolvable`, `PaperLib.DihedralGroup.isMultifoldFactorizable`, `PaperLib.QuaternionGroup.isMultifoldFactorizable`.
- `PaperLib.alternatingGroup.not_hasShapeFactorization_fin_four_two_three_two`, `PaperLib.alternatingGroup.not_isThreeFactorizable_fin_four`, `PaperLib.alternatingGroup.not_isMultifoldFactorizable_fin_four`, `PaperLib.alternatingGroup.isTwoFactorizable_fin_four`, `PaperLib.Equiv.Perm.isMultifoldFactorizable_fin_four`.
- `PaperLib.alternatingGroup.not_hasShapeFactorization_fin_five_two_fifteen_two`, `PaperLib.alternatingGroup.not_isThreeFactorizable_fin_five`, `PaperLib.alternatingGroup.not_isMultifoldFactorizable_fin_five`, `PaperLib.alternatingGroup.isTwoFactorizable_fin_five`, `PaperLib.alternatingGroup.hasShapeFactorization_fin_five_four_shapes`, `PaperLib.Equiv.Perm.isMultifoldFactorizable_fin_five`.
- `PaperLib.Group.TwoFactorizationConjecture.simpleGroupTwoFactorizationConjecture`, `PaperLib.Group.SymmetricGroupMultifoldConjecture.isKFactorizable`, `PaperLib.Group.not_forall_isThreeFactorizable`, `PaperLib.Group.not_forall_simple_isThreeFactorizable`.

**Literature-linked results**

- *theorem, exact match* — Multifold factorizability of finite supersolvable groups and sharp dichotomy between A_4, A_5 (2-factorizable but not 3-factorizable) and S_4, S_5 (multifold-factorizable). (14 declarations; Kabenyuk 2024; Szabó & Sands 2009)
- *conjecture, exact match* — Two-Factorization Conjecture: every finite group is 2-factorizable into subsets of every nontrivial divisor pair of its order. (1 declaration; Szabó & Sands 2009; Kabenyuk 2024)
- *conjecture, exact match* — Simple Group Two-Factorization Conjecture: every finite simple group is 2-factorizable. (1 declaration; Kabenyuk 2024; Szabó & Sands 2009)
- *conjecture, exact match* — Symmetric Group Multifold Factorization Conjecture: every finite symmetric group S_n is multifold-factorizable. (1 declaration; Kabenyuk 2024; Szabó & Sands 2009)

**Sources**: [Kabenyuk 2024](https://doi.org/10.48550/arxiv.2401.09306), *Factorizations of simple groups of order 168 and 360*; [Szabó & Sands 2009](https://doi.org/10.1201/9781420090475), *Factoring Groups into Subsets*


### Finite-Group Reductions, Closure Divisibility, and Normalization for Subset Factorizations

`PaperLib.GroupTheory.Finite.SubsetFactorization.Reduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/SubsetFactorization/Reduction.lean) · 16 public theorems · 0 definitions · 716 lines

This module builds on `PaperLib.GroupTheory.Finite.SubsetFactorization.Basic` to establish the finite-group reduction theorems, boundary closure divisibility and even-order pair constraints, identity normalization, and concrete examples, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Reduction theorems**: reduction to `Ω(|G|)` (`PaperLib.Group.IsMultifoldFactorizable.of_isKFactorizable_cardFactors`), finite-index subgroup append and cons (`append_index`, `cons_index`), normal subgroup insertion at arbitrary position (`insertIdx_card_of_normal`), the sharp prime-index theorem (`of_subgroup_prime_index` and prime-entries specialization `of_subgroup_prime_index_of_primes`), and prime-order normal extension (`of_normal_prime_card`).
2. **Closure divisibility, even-order pairs, and normalization**: `PaperLib.Group.IsListFactorization.head_ncard_dvd_card_closure`, `PaperLib.Group.IsListFactorization.getLast_ncard_dvd_card_closure`, `PaperLib.Group.IsListFactorization.even_orderOf_head_pair`, `PaperLib.Group.IsListFactorization.even_orderOf_getLast_pair`, `PaperLib.Group.IsListFactorization.exists_one_mem`, and `PaperLib.Group.HasShapeFactorization.exists_one_mem`.
3. **Concrete examples**: finite cyclic groups (`PaperLib.IsCyclic.isMultifoldFactorizable`), `Equiv.Perm (Fin 3)` (`PaperLib.Equiv.Perm.isMultifoldFactorizable_fin_three`), and `DihedralGroup 4` (`PaperLib.DihedralGroup.isMultifoldFactorizable_four`).

**Main results**

- `PaperLib.Group.IsMultifoldFactorizable.of_isKFactorizable_cardFactors`, `PaperLib.Group.HasShapeFactorization.append_index`, `PaperLib.Group.HasShapeFactorization.cons_index`, `PaperLib.Group.HasShapeFactorization.insertIdx_card_of_normal`, `PaperLib.Group.HasShapeFactorization.of_subgroup_prime_index`, `PaperLib.Group.HasShapeFactorization.of_subgroup_prime_index_of_primes`, `PaperLib.Group.IsMultifoldFactorizable.of_normal_prime_card`.
- `PaperLib.Group.IsListFactorization.head_ncard_dvd_card_closure`, `PaperLib.Group.IsListFactorization.getLast_ncard_dvd_card_closure`, `PaperLib.Group.IsListFactorization.even_orderOf_head_pair`, `PaperLib.Group.IsListFactorization.even_orderOf_getLast_pair`, `PaperLib.Group.IsListFactorization.exists_one_mem`, `PaperLib.Group.HasShapeFactorization.exists_one_mem`.
- `PaperLib.IsCyclic.isMultifoldFactorizable`, `PaperLib.Equiv.Perm.isMultifoldFactorizable_fin_three`, `PaperLib.DihedralGroup.isMultifoldFactorizable_four`.

**Literature-linked results**

- *theorem, exact match* — Prime-index and normal-subgroup reduction theorems, boundary closure divisibility, and even-order pair constraints for multifold subset factorizations. (10 declarations; Kabenyuk 2024; Szabó & Sands 2009)

**Sources**: [Kabenyuk 2024](https://doi.org/10.48550/arxiv.2401.09306), *Factorizations of simple groups of order 168 and 360*; [Szabó & Sands 2009](https://doi.org/10.1201/9781420090475), *Factoring Groups into Subsets*


### Untwisted Dijkgraaf--Witten State Sums and Frobenius--Mednykh Surface Formulas

`PaperLib.GroupTheory.Finite.SurfaceStateSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/SurfaceStateSum.lean) · 67 public theorems · 11 definitions · 1,022 lines

This module develops the untwisted Dijkgraaf--Witten partition function $\mathcal{Z}_G(\pi)$ of a monoid or fundamental group $\pi$ with finite gauge group $G$ as the Baez--Dolan homotopy cardinality of the conjugation action groupoid of flat $G$-bundles, constructs the commutator element $\Omega_G$ and square-sum element $\Sigma_G$ in $k[G]$, establishes their central scalar action on irreducible representations and Fourier coefficient expansions, proves the Mednykh--Frobenius orientable and Frobenius--Schur nonorientable closed-surface state-sum formulas in arbitrary genus, and evaluates low-genus, finite abelian, and $D_4$ vs.\ $Q_8$ state sums.

**Main definitions**

- `PaperLib.SurfaceGroup.Orientable.closedHomEquiv`, `PaperLib.SurfaceGroup.Nonorientable.closedHomEquiv`: closed-surface word bijections and finiteness of $\mathrm{Hom}(S^\pm(g, m), G)$ for finite $G$
- `PaperLib.MonoidAlgebra.commutatorElement`, `PaperLib.MonoidAlgebra.squareSumElement`: central commutator and square-sum elements $\Omega_G, \Sigma_G \in k[G]$
- `PaperLib.CategoryTheory.Groupoid.dijkgraafWittenPartition`: untwisted Dijkgraaf--Witten partition function $\mathcal{Z}_G(\pi) = \lvert G \ltimes \mathrm{Hom}(\pi, G) \rvert_{\mathrm{hom}}$

**Main results**

- `PaperLib.CategoryTheory.Groupoid.dijkgraafWittenPartition_eq_div`, `PaperLib.CategoryTheory.Groupoid.dijkgraafWittenPartition_eq_homotopyCard_singleObj_functor`: evaluation $\mathcal{Z}_G(\pi) = \lvert \mathrm{Hom}(\pi, G) \rvert / \lvert G \rvert$ and bridge to `PaperLib.CategoryTheory.Groupoid.homotopyCard (SingleObj π ⥤ SingleObj G)`
- `PaperLib.RepresentationTheory.characterDegree_cast_ne_zero`, `PaperLib.MonoidAlgebra.asAlgebraHom_commutatorElement`, `PaperLib.MonoidAlgebra.asAlgebraHom_squareSumElement`, `PaperLib.MonoidAlgebra.card_orientableWord_eq_sum`, `PaperLib.MonoidAlgebra.card_commutator_eq_card_mul_sum_div`, `PaperLib.MonoidAlgebra.card_nonorientableWord_succ_eq_sum`: central scalar action, Fourier coefficient inversion, and Frobenius's commutator formula
- `PaperLib.SurfaceGroup.card_monoidHom_orientable_eq_card_mul_sum`, `PaperLib.CategoryTheory.Groupoid.dijkgraafWittenPartition_orientable_cast`, `PaperLib.SurfaceGroup.card_monoidHom_nonorientable_succ_eq_card_mul_sum`, `PaperLib.CategoryTheory.Groupoid.dijkgraafWittenPartition_nonorientable_succ_cast`: Mednykh--Frobenius orientable and Frobenius--Schur nonorientable closed-surface state-sum formulas
- `PaperLib.CategoryTheory.Groupoid.dijkgraafWittenPartition_orientable_of_commGroup`, `dijkgraafWittenPartition_dihedralGroupFour_orientable_eq`, `dijkgraafWittenPartition_dihedralGroupFour_nonorientable_one_zero_ne`: low-genus evaluations, finite abelian state sums, and $D_4$ vs.\ $Q_8$ separation

**Literature-linked results**

- *theorem, close match* — Closed surface-group homomorphism varieties, Frobenius commutator and square-sum central elements in k[G], and the untwisted Dijkgraaf–Witten groupoid partition function. (7 declarations; Dijkgraaf & Witten 1990; Baez & Dolan 2001; Isaacs 2008)
- *theorem, close match* — Frobenius–Mednykh orientable and Frobenius–Schur nonorientable character state-sum formulas, together with D₄ vs Q₈ isospectrality on orientable surfaces and separation on ℝP². (6 declarations; Dijkgraaf & Witten 1990; Isaacs 2008)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Dijkgraaf & Witten 1990](https://doi.org/10.1007/bf02096988), *Topological gauge theories and group cohomology*; [Baez & Dolan 2001](https://doi.org/10.1007/978-3-642-56478-9_3), *From Finite Sets to Feynman Diagrams*


### Prime Partitions, $\pi$-Sylowizers, Complete Hall $\sigma$-Sets, and $c$-Permutability

`PaperLib.GroupTheory.Finite.Sylowizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/Sylowizer.lean) · 113 public theorems · 12 definitions · 1,223 lines

Structural infrastructure for prime-partition ($\sigma$-) methods and Gaschütz $\pi$-sylowizers:

1. **Prime partitions, $\sigma(G)$, and $\pi$-numbers**: `Group.IsPrimePartition`, active indices `Group.sigmaIndices σ G`, `Group.sigmaSet σ G = σ '' Group.sigmaIndices σ G`, and positive $\pi$-numbers `Nat.IsPiNumber π n` with Hall cardinality and index bridges.
2. **Gaschütz $\pi$-sylowizers** (`Subgroup.IsPiSylowizer`): subgroups $S \le G$ maximal with respect to containing $R$ as a Hall $\pi$-subgroup, `isHallPiSubgroup_subgroupOf_iff_finite`, `MulEquiv` invariance, and finite-group existence `Subgroup.exists_isPiSylowizer_ge`.
3. **Complete Hall $\sigma$-sets, $\sigma$-full groups, and Sylow type**: `Subgroup.IsCompleteHallSigmaSet`, quotient and normal-subgroup reductions, `Group.IsSigmaFull`, `Group.IsSigmaFullOfSylowType`, subgroup/quotient/homomorphic-image closure, and `Group.IsSolvable.isSigmaFullOfSylowType`.
4. **Permutability, $c$-permutability, $\sigma$-permutability, and finite-group helpers**: join/meet cardinality on `Subgroup.ArePermutable`, `Subgroup.AreCPermutable`, `Subgroup.IsSigmaPermutable`, `Subgroup.mul_eq_univ_of_coprime_index`, maximal subgroups of prime index in finite nilpotent groups (`Group.IsNilpotent.normal_and_prime_index_of_isCoatom`, `Group.IsNilpotent.exists_isCoatom_index_eq`), and Frattini restriction to Hall subgroups of finite nilpotent groups (`Group.IsNilpotent.subgroupOf_frattini_le_frattini`).
5. **Domain-authentic `[Nontrivial]` separation witnesses**: `Group.evenOddPrimePartition`, $\sigma$-fullness of Sylow type, sylowizers, and `AreCPermutable` vs. `¬ ArePermutable` on $\mathrm{Sym}(3)$, and failure of `Group.IsSigmaFull` on $A_5$ for `Group.threeFivePrimePartition`.

**Main declarations**

- `Group.IsPrimePartition`, `Group.sigmaIndices`, `Group.sigmaSet`, `Group.IsPrimePartition.finite_sigmaIndices`, `Group.IsPrimePartition.finite_sigmaSet`, `Nat.IsPiNumber`, `Group.isPiGroup_iff_isPiNumber_card`, `Subgroup.IsHallPiSubgroup.isPiNumber_card`, `Subgroup.IsHallPiSubgroup.isPiNumber_compl_index`.
- `Subgroup.IsPiSylowizer`, `Subgroup.isHallPiSubgroup_subgroupOf_iff_finite`, `Subgroup.exists_isPiSylowizer_ge`, `Subgroup.exists_isPiSylowizer`.
- `Subgroup.IsHallPiSubgroup.map_of_surjective`, `Subgroup.IsHallPiSubgroup.subgroupOf_inf_normal`, `Subgroup.IsCompleteHallSigmaSet`, `Subgroup.IsCompleteHallSigmaSet.map_quotient`, `Subgroup.IsCompleteHallSigmaSet.inf_normal`, `Group.IsSigmaFull`, `Group.isSigmaFull_iff_forall_exists`, `Group.IsSigmaFullOfSylowType`, `Group.IsSigmaFullOfSylowType.isSigmaFull`, `Group.IsSigmaFullOfSylowType.subgroup`, `Group.IsSigmaFullOfSylowType.of_surjective`, `Group.IsSigmaFullOfSylowType.quotient`, `MulEquiv.isSigmaFullOfSylowType_congr`, `Group.IsSolvable.isSigmaFullOfSylowType`.
- `Subgroup.ArePermutable.sup_card_mul_inf_card`, `Subgroup.AreCPermutable`, `Subgroup.IsSigmaPermutable`, `Subgroup.mul_eq_univ_of_coprime_index`, `Group.IsNilpotent.normal_and_prime_index_of_isCoatom`, `Group.IsNilpotent.exists_isCoatom_index_eq`, `Group.IsNilpotent.subgroupOf_frattini_le_frattini`.
- `Group.evenOddPrimePartition`, `Group.isPrimePartition_evenOddPrimePartition`, `Group.isSigmaFullOfSylowType_evenOdd_perm_fin_three`, `Subgroup.isPiSylowizer_alternatingGroup_and_swap_perm_fin_three`, `Subgroup.areCPermutable_and_not_arePermutable_perm_fin_three`, `Group.threeFivePrimePartition`, `Group.not_isSigmaFull_threeFive_alternatingGroup_fin_five`.

**Sources**: [Skiba 2015](https://doi.org/10.1016/j.jalgebra.2015.04.010), *On σ-subnormal and σ-permutable subgroups of finite groups*; [Gaschütz 1971](https://doi.org/10.1007/bf01110166), *Sylowisatoren*; [Doerk & Hawkes 1992](https://doi.org/10.1515/9783110870138), *Finite Soluble Groups*; [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*


### Hall Systems, System Normalizers, and Intersection Counts

`PaperLib.GroupTheory.Finite.SystemNormalizer.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/SystemNormalizer/Basic.lean) · 34 public theorems · 4 definitions · 615 lines

Flags: 1 formalization caveat

This module develops the foundational theory of Hall systems and system normalizers in finite groups over `Mathlib`, `TauCeti`, and `PaperLib`:

1. **Hall systems (`PaperLib.Subgroup.IsHallSystem`)**: collections of subgroups containing a unique Hall $\pi$-subgroup for each subset $\pi \subseteq \pi(G)$ of prime divisors of $|G|$ whose members pairwise permute as subgroups, together with boundary members ($\bot$ and $\top$), uniqueness of normal Hall members, conjugation and isomorphism invariance, and uniqueness in finite nilpotent groups.
2. **System normalizers (`PaperLib.Subgroup.systemNormalizer`, `PaperLib.Subgroup.IsSystemNormalizer`)**: the intersection $\bigcap_{K \in \mathcal{H}} N_G(K)$ of the normalizers of all members of a Hall system $\mathcal{H}$, conjugation equivariance, isomorphism invariance, and identification $D = \top$ in finite nilpotent groups.
3. **Minimum system-normalizer intersection count (`PaperLib.Group.minSystemNormalizerInterCount`)**: the least positive number of system normalizers of $G$ whose intersection equals the hypercenter $Z_\infty(G)$, together with Finset and indexed-family comparison bounds and isomorphism invariance.

**Main definitions**

- `PaperLib.Subgroup.IsHallSystem`: Hall system of a finite group.
- `PaperLib.Subgroup.systemNormalizer`: system normalizer $D(\mathcal{H})$ of a collection of subgroups.
- `PaperLib.Subgroup.IsSystemNormalizer`: predicate for being a system normalizer of a group.
- `PaperLib.Group.minSystemNormalizerInterCount`: minimum positive number of system normalizers whose intersection equals the hypercenter.

**Main results**

- `PaperLib.Subgroup.IsHallSystem.bot_mem`, `PaperLib.Subgroup.IsHallSystem.top_mem`, `PaperLib.Subgroup.IsHallPiSubgroup.eq_of_normal`, `PaperLib.Subgroup.IsHallSystem.mem_of_normal`: boundary and normal Hall members.
- `PaperLib.Subgroup.IsHallSystem.map_mulEquiv`, `PaperLib.Subgroup.isHallSystem_image_map_mulEquiv_iff`, `PaperLib.Subgroup.IsHallSystem.conj_smul`, `PaperLib.Subgroup.systemNormalizer_map_mulEquiv`, `PaperLib.Subgroup.systemNormalizer_conj_smul`, `PaperLib.Subgroup.IsSystemNormalizer.conj_smul`, `PaperLib.Subgroup.IsSystemNormalizer.map_mulEquiv`, `PaperLib.Subgroup.isSystemNormalizer_map_mulEquiv_iff`: conjugation and isomorphism invariance.
- `PaperLib.Subgroup.isSystemNormalizer_of_isNilpotent`: nilpotent characterization.
- `PaperLib.Group.minSystemNormalizerInterCount_le_of_exists`, `PaperLib.Group.le_minSystemNormalizerInterCount_of_forall`, `PaperLib.Group.minSystemNormalizerInterCount_eq_of_bounds`, `PaperLib.Group.le_minSystemNormalizerInterCount_of_forall_family`, `PaperLib.Group.minSystemNormalizerInterCount_le_of_exists_family`, `PaperLib.MulEquiv.minSystemNormalizerInterCount_eq`: intersection-count bounds and isomorphism invariance.

**Sources**: [Hall 1938](https://doi.org/10.1112/plms/s2-43.6.507), *On the System Normalizers of a Soluble Group*; [Doerk & Hawkes 1992](https://doi.org/10.1515/9783110870138), *Finite Soluble Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


### Hall Systems in Finite Solvable Groups and Order-$2p^r$ Characterization

`PaperLib.GroupTheory.Finite.SystemNormalizer.Solvable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/SystemNormalizer/Solvable.lean) · 6 public theorems · 0 definitions · 761 lines

This module develops existence and structural characterizations for Hall systems and system normalizers in finite solvable groups:

1. **Philip Hall's existence theorem (`PaperLib.Group.IsSolvable.exists_isHallSystem`, `PaperLib.Group.IsSolvable.exists_isSystemNormalizer`)**: every finite solvable group admits at least one Hall system and hence at least one system normalizer, constructed via intersecting a family of Sylow $p$-complements.
2. **Order-$2p^r$ characterization (`PaperLib.Subgroup.isSystemNormalizer_iff_of_card_eq_two_mul_prime_pow`)**: if $p$ is an odd prime, $r \ge 1$, and $G$ is a finite group of order $2p^r$ possessing a normal subgroup $P \trianglelefteq G$ of order $p^r$, then the system normalizers of $G$ are precisely $N_G(T)$ as $T$ ranges over the subgroups of $G$ of order $2$.
3. **Concrete `[Nontrivial]` evaluations**: exact system-normalizer characterization and minimum intersection counts on $\mathrm{Sym}(3)$ (`PaperLib.Group.minSystemNormalizerInterCount = 2`) and $D_4$ (`PaperLib.Group.minSystemNormalizerInterCount = 1`).

**Main results**

- `PaperLib.Group.IsSolvable.exists_isHallSystem`, `PaperLib.Group.IsSolvable.exists_isSystemNormalizer`: Philip Hall's existence theorem for Hall systems and system normalizers in finite solvable groups.
- `PaperLib.Subgroup.isSystemNormalizer_iff_of_card_eq_two_mul_prime_pow`: system normalizers in groups of order $2p^r$ with a normal Sylow $p$-subgroup.
- `PaperLib.Equiv.Perm.isSystemNormalizer_fin_three_iff`, `PaperLib.Equiv.Perm.minSystemNormalizerInterCount_fin_three`, `PaperLib.DihedralGroup.minSystemNormalizerInterCount_four`: concrete computations on $\mathrm{Sym}(3)$ and $D_4$.

**Sources**: [Hall 1938](https://doi.org/10.1112/plms/s2-43.6.507), *On the System Normalizers of a Soluble Group*; [Doerk & Hawkes 1992](https://doi.org/10.1515/9783110870138), *Finite Soluble Groups*; [Gong, Lu, Yang & Zeng 2026](https://doi.org/10.48550/arxiv.2609.22764), *On Intersections of System Normalizers*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


### Tate's $p$-Nilpotency Theorem

`PaperLib.GroupTheory.Finite.TateCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/TateCriterion.lean) · 13 public theorems · 11 definitions · 1,131 lines

This module proves **Tate's $p$-nilpotency theorem** (Tate, 1964) under standard Lean axioms via the homological five-term exact sequence and Sylow corestriction over $\mathbb{Z} / p\mathbb{Z}$: if $G$ is a finite group, $p$ is a prime, $P \in \mathrm{Syl}_p(G)$ is a Sylow $p$-subgroup of $G$, and $N \trianglelefteq G$ is a normal subgroup satisfying $N \cap P \le \Phi(P)$ (equivalently `N.subgroupOf (P : Subgroup G) ≤ frattini (P : Subgroup G)`), then both $N \sqcup P$ and $N$ are $p$-nilpotent (`Group.IsPNilpotent p`).

**Main results**

- `Subgroup.subgroupOf_le_iff_inf_le_map_subtype`: lattice equivalence between `N.subgroupOf H ≤ K` and `N ⊓ H ≤ K.map H.subtype`.
- `Group.isPNilpotent_sup_of_normal_subgroupOf_le_frattini`, `Group.isPNilpotent_of_normal_subgroupOf_le_frattini`: Tate's $p$-nilpotency theorem on $N \sqcup P$ and $N$ via `N.subgroupOf P ≤ frattini P`.
- `Group.isPNilpotent_sup_of_normal_inf_le_map_frattini`, `Group.isPNilpotent_of_normal_inf_le_map_frattini`: intersection formulation using `N ⊓ P ≤ (frattini P).map P.subtype`.
- `Group.isPNilpotent_of_isPGroup_quotient_of_subgroupOf_le_frattini`, `Group.isPNilpotent_of_isPGroup_quotient_of_inf_le_map_frattini`: Roquette–Tate ambient $p$-nilpotency criterion when $G / N$ is a $p$-group.
- `QuaternionGroup.center_eq_zpowers_a_two`, `Group.isPNilpotent_two_center_quaternionGroup_two`, `Group.isPNilpotent_two_quaternionGroup_three`: `[Nontrivial]` positive witnesses with nontrivial Frattini intersection $N \cap P = \Phi(P) \neq \bot$ on $Q_8$ and $\mathrm{Dic}_3$.
- `alternatingGroup.not_top_subgroupOf_sylow_le_frattini_fin_four`, `Group.not_isPNilpotent_two_alternatingGroup_fin_four`, `Group.not_le_frattini_and_not_isPNilpotent_two_alternatingGroup_fin_four`: `[Nontrivial]` sharpness counterexample on $A_4$ at $p = 2$.

**Sources**: [Tate 1964](https://doi.org/10.1016/0040-9383(64)90008-4), *Nilpotent quotient groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Thompson's Normal $p$-Complement and Odd Nilpotent Maximal Subgroup Theorems

`PaperLib.GroupTheory.Finite.ThompsonComplement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/ThompsonComplement.lean) · 5 public theorems · 7 definitions · 1,338 lines

This module establishes **Thompson's 1964 normal $p$-complement theorem** and **Thompson's odd nilpotent maximal subgroup solvability theorem** by mutual strong induction on $|G|$ in Lean under standard Lean axioms, building on `CoprimeComplement` and `PCoreCentralizer`, and provides concrete `[Nontrivial]` positive ($A_4$ at $p = 3$) and odd-prime sharpness ($\mathrm{Sym}(4)$ at $p = 2$) witnesses.

**Main declarations**

- `Group.isPNilpotent_of_isPNilpotent_centralizer_center_and_normalizer_thompsonSubgroup`, `Group.isPNilpotent_iff_isPNilpotent_centralizer_center_and_normalizer_thompsonSubgroup`: Thompson's normal $p$-complement theorem at odd primes $p \ge 3$.
- `Group.isSolvable_of_isCoatom_of_isNilpotent_of_odd_natCard`: every finite group possessing a nilpotent maximal subgroup of odd order is solvable.
- `Group.thompson_three_witness_alternatingGroup_fin_four`, `Group.thompson_two_sharpness_perm_fin_four`: concrete `[Nontrivial]` positive and sharpness witnesses on $A_4$ and $\mathrm{Sym}(4)$.

**Sources**: [Thompson 1964](https://doi.org/10.1016/0021-8693(64)90006-7), *Normal p-complements for finite groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; Gorenstein 2007, *Finite Groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*


### The Thompson Subgroup, Thompson's Replacement Theorem, and Quadratic Action Obstructions

`PaperLib.GroupTheory.Finite.ThompsonSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/ThompsonSubgroup.lean) · 23 public theorems · 4 definitions · 1,036 lines

This module develops John Thompson's characteristic subgroup $J(G)$ generated by the abelian subgroups of maximum cardinality (`Subgroup.thompsonSubgroup`), proves its self-centralizing maximizers, center containment, and overgroup heredity, establishes **Thompson's replacement theorem** (`Subgroup.exists_mem_maxAbelianSubgroups_replacement`) and the **quadratic offender theorem** (`Subgroup.exists_mem_maxAbelianSubgroups_not_le_centralizer_and_commutator_eq_bot`) on finite nilpotent groups, proves the **odd-prime quadratic coprime faithful action obstruction** in both $\mathbb{F}_p$-linear and elementary abelian group-action forms under standard Lean axioms, and evaluates $J(D_8) = D_8$ on `DihedralGroup 4`.

**Main declarations**

- `Group.maxAbelianCard`, `MulEquiv.maxAbelianCard_eq`, `Subgroup.natCard_le_maxAbelianCard`, `Group.maxAbelianCard_pos`, `Group.one_lt_maxAbelianCard_of_nontrivial`: maximum cardinality $d(G)$ of abelian subgroups of $G$, isomorphism invariance, and positivity bounds.
- `Subgroup.maxAbelianSubgroups`, `Subgroup.mem_maxAbelianSubgroups_iff`, `Subgroup.maxAbelianSubgroups_nonempty`, `Subgroup.centralizer_eq_self_of_mem_maxAbelianSubgroups`, `Subgroup.center_le_of_mem_maxAbelianSubgroups`: the family $\mathcal{A}(G)$ of maximum-order abelian subgroups and their self-centralizer property $C_G(A) = A$.
- `Subgroup.thompsonSubgroup`, `MulEquiv.map_thompsonSubgroup`, `Subgroup.instCharacteristicThompsonSubgroup`, `Subgroup.instNormalThompsonSubgroup`, `Subgroup.center_le_thompsonSubgroup`, `Subgroup.thompsonSubgroup_ne_bot`, `Subgroup.map_thompsonSubgroup_of_le`, `Subgroup.thompsonSubgroup_eq_subgroupOf_of_le`: the Thompson subgroup $J(G)$, characteristicity, nontriviality, and heredity $J(Q) = J(G)$ for $J(G) \le Q \le G$.
- `Subgroup.exists_mem_maxAbelianSubgroups_replacement`, `Subgroup.exists_mem_maxAbelianSubgroups_lt_card_inf_and_le_normalizer`, `Subgroup.exists_mem_maxAbelianSubgroups_not_le_centralizer_and_commutator_eq_bot`: Thompson's abelian-subgroup replacement theorem and existence of a quadratic offender $A \in \mathcal{A}(P)$ with $[V, A, A] = \bot$ whenever $J(P) \not\le C_P(V)$.
- `LinearEquiv.false_of_odd_prime_quadratic_faithful_coprime_action`, `Subgroup.false_of_odd_prime_quadratic_faithful_action`: impossibility of a faithful coprime action normalized nontrivially by an odd-prime-order quadratic element.
- `Group.maxAbelianCard_dihedralGroup_four`, `Subgroup.thompsonSubgroup_dihedralGroup_four`: concrete evaluation $d(D_8) = 4$ and $J(D_8) = \top$ on `DihedralGroup 4`.

**Sources**: [Thompson 1964](https://doi.org/10.1016/0021-8693(64)90006-7), *Normal p-complements for finite groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; Gorenstein 2007, *Finite Groups*; [Aschbacher 2000](https://doi.org/10.1017/cbo9781139175319), *Finite Group Theory*


### The Triple Product Property for Subsets and Subgroups of a Group

`PaperLib.GroupTheory.Finite.TripleProduct.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/TripleProduct/Basic.lean) · 73 public theorems · 5 definitions · 909 lines

This module develops the foundational theory of right quotient sets and the triple product property (TPP) for nonempty subsets and subgroups of an arbitrary group `G` (`open scoped Pointwise`), proved under standard Lean axioms:

1. **Right quotient sets**: the right quotient set `PaperLib.Set.rightQuotient X Y = X * Y⁻¹` and self-quotient `PaperLib.Set.quotientSet X = X * X⁻¹`, together with membership characterizations, inversion symmetry, unit inclusions `X ∪ X⁻¹ ⊆ PaperLib.Set.quotientSet X` when `1 ∈ X`, and idempotence `PaperLib.Set.quotientSet (S : Set G) = S` on subgroup carriers.
2. **Subset and basic triple product properties**: `PaperLib.Set.IsTripleProduct S T U` and the normalized variant `PaperLib.Set.IsBasicTripleProduct S T U` (`S ∩ T ∩ U = {1}`), pairwise subsingleton intersections, and exact pairwise `{1}` intersections for basic triples.
3. **Hedtke–Murthy quotient-set criterion**: characterization of `PaperLib.Set.IsTripleProduct S T U` on nonempty subsets by `quotientSet S ∩ (quotientSet T * quotientSet U) = {1}` and `quotientSet T ∩ quotientSet U = {1}`.
4. **Symmetry, translation, transport, and subgroup restriction**: full `Equiv.Perm (Fin 3)` permutation invariance, two-sided translation invariance `(S, T, U) ↦ ({d} * S * {a}, {d} * T * {b}, {d} * U * {c})` with `Nat.card` preservation, right-translation normalization to basic TPP triples, transport along injective group homomorphisms and `MulEquiv`s, and restrictions to subgroups.
5. **Subgroup triple product property**: `PaperLib.Subgroup.IsTripleProduct S T U` (`s * t * u = 1 → s = 1 ∧ t = 1 ∧ u = 1`), carrier-intersection criterion `(S : Set G) ∩ (T * U) = {1} ∧ (T : Set G) ∩ U = {1}`, pairwise subgroup disjointness, permutation and homomorphism invariance, `subgroupOf` and `⊓` restrictions, and trivial / obstruction checks.

**Main definitions**

- `PaperLib.Set.rightQuotient`, `PaperLib.Set.quotientSet`: right quotient and self-quotient sets of subsets of a group.
- `PaperLib.Set.IsTripleProduct`, `PaperLib.Set.IsBasicTripleProduct`: the triple product property and basic triple product property for subsets of a group.
- `PaperLib.Subgroup.IsTripleProduct`: the subgroup triple product property.

**Main results**

- `PaperLib.Set.one_mem_quotientSet`, `PaperLib.Set.inv_quotientSet`, `PaperLib.Set.union_inv_subset_quotientSet_of_one_mem`, `PaperLib.Subgroup.coe_quotientSet`: basic properties of self-quotient sets.
- `PaperLib.Set.IsTripleProduct.subsingleton_inter_left_mid`, `PaperLib.Set.IsTripleProduct.subsingleton_inter_mid_right`, `PaperLib.Set.IsTripleProduct.subsingleton_inter_left_right`, `PaperLib.Set.IsTripleProduct.subsingleton_inter_all`, `PaperLib.Set.isBasicTripleProduct_iff_one_mem`: intersection and normalization properties.
- `PaperLib.Set.isTripleProduct_iff_quotientSet_inter`, `PaperLib.Subgroup.isTripleProduct_iff_coe_inter`: Hedtke–Murthy quotient-set criterion.
- `PaperLib.Set.IsTripleProduct.perm`, `PaperLib.Set.IsBasicTripleProduct.perm`, `PaperLib.Subgroup.IsTripleProduct.perm`: full `Equiv.Perm (Fin 3)` invariance.
- `PaperLib.Set.IsTripleProduct.translate`, `PaperLib.Set.natCard_mul_singleton`, `PaperLib.Set.natCard_singleton_mul_mul_singleton`, `PaperLib.Set.IsTripleProduct.toBasic`: two-sided translation invariance, cardinality preservation, and reduction to basic TPP triples.
- `PaperLib.Set.IsTripleProduct.image_of_injective`, `PaperLib.MulEquiv.isTripleProduct_image_iff`, `PaperLib.MulEquiv.isBasicTripleProduct_image_iff`, `PaperLib.Subgroup.IsTripleProduct.map_of_injective`, `PaperLib.MulEquiv.subgroupIsTripleProduct_map_iff`: transport under injective homomorphisms and group isomorphisms.
- `PaperLib.Set.IsTripleProduct.preimage_subtypeVal`, `PaperLib.Set.IsBasicTripleProduct.preimage_subtypeVal`, `PaperLib.Set.IsBasicTripleProduct.inter_subgroup`, `PaperLib.Subgroup.IsTripleProduct.subgroupOf`, `PaperLib.Subgroup.IsTripleProduct.inf_subgroup`: subgroup restrictions.
- `PaperLib.Subgroup.isTripleProduct_top_bot_bot`, `PaperLib.Subgroup.isTripleProduct_bot_top_bot`, `PaperLib.Subgroup.isTripleProduct_bot_bot_top`, `PaperLib.Subgroup.not_isTripleProduct_top_top_bot`: trivial and obstruction subgroup witnesses.

**Literature-linked results**

- *theorem, exact match* — Quotient-set symmetries, Hedtke–Murthy quotient-set criterion, cyclic and full S₃ permutation invariance, two-sided translation invariance, MulEquiv transport, and subgroup-restriction closure. (20 declarations; Cohn & Umans 2004; Neumann 2011; Hedtke & Murthy 2012)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Cohn & Umans 2004](https://doi.org/10.1109/sfcs.2003.1238217), *A group-theoretic approach to fast matrix multiplication*; [Cohn, Kleinberg, Szegedy & Umans 2005](https://doi.org/10.1109/sfcs.2005.39), *Group-theoretic Algorithms for Matrix Multiplication*; [Neumann 2011](https://doi.org/10.1112/s1461157010000288), *A note on the triple product property for subsets of finite groups*; [Hedtke & Murthy 2012](https://doi.org/10.1515/gcc-2012-0006), *Search and test algorithms for triple product property triples*


### Cardinality Bounds, TPP Capacities, and Neumann's Bound for Triple Product Triples

`PaperLib.GroupTheory.Finite.TripleProduct.Capacity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/TripleProduct/Capacity.lean) · 73 public theorems · 6 definitions · 1,222 lines

Flags: 4 formalization caveats

This module develops pairwise and abelian cardinality bounds for triple product property (TPP) triples, introduces the subset and subgroup TPP capacities and ratios of a finite group, proves Neumann's universal capacity bound, and evaluates the exact capacities and ratios on the symmetric group `Equiv.Perm (Fin 3)`, proved under standard Lean axioms:

1. **Pairwise inverse-product injectivity and Neumann's sum-product bound**: for any TPP triple `(S, T, U)` in an arbitrary group `G`, each pairwise map `(x, y) ↦ x⁻¹ * y` is injective, so `Nat.card (S⁻¹ * T) = Nat.card S * Nat.card T` (and `Nat.card (S * T) = Nat.card S * Nat.card T` whenever `S⁻¹ = S`, in particular for subgroups). When `G` is finite, Neumann's sum-product inequality `Nat.card S * (Nat.card T + Nat.card U - 1) ≤ Nat.card G` holds, and equality `Nat.card S * Nat.card T = Nat.card G` forces `Nat.card U = 1` (hence `U = {1}` for basic TPP triples).
2. **Abelian group triple-product injectivity**: when `[IsMulCommutative G]` holds (covering both commutative groups and abelian subgroups `H ≤ G`), `(s, t, u) ↦ s⁻¹ * t * u` is injective on `S × T × U`, giving `Nat.card (S⁻¹ * T * U) = Nat.card S * Nat.card T * Nat.card U`, subgroup join cardinality `Nat.card (S ⊔ T ⊔ U) = Nat.card S * Nat.card T * Nat.card U`, and the upper bound `Nat.card S * Nat.card T * Nat.card U ≤ Nat.card G` for finite `G`.
3. **TPP capacities and ratios**: `PaperLib.Group.tppSizes G` and `PaperLib.Group.subgroupTppSizes G` record realized triple sizes `Nat.card S * Nat.card T * Nat.card U`, and for `[Finite G]` their suprema define `PaperLib.Group.tppCapacity G`, `PaperLib.Group.subgroupTppCapacity G`, `PaperLib.Group.tppRatio G`, and `PaperLib.Group.subgroupTppRatio G`, together with attainment, monotonicity, exact abelian evaluations (`tppCapacity G = Nat.card G`, `tppRatio G = 1`), and `MulEquiv` invariance.
4. **Neumann's universal capacity bound**: for every finite group `G`, `(PaperLib.Group.tppCapacity G : ℝ) ≤ ((1 + Real.sqrt (1 + 8 * Nat.card G)) / 4) ^ 3`, which is strictly less than `(Nat.card G : ℝ) ^ (3 / 2 : ℝ)` whenever `G` is nontrivial.
5. **Non-abelian benchmark (`Equiv.Perm (Fin 3)`)**: the three transposition subgroups of `Equiv.Perm (Fin 3)` form a subgroup TPP triple of size `8`, matching Neumann's bound at `Nat.card G = 6` and proving `PaperLib.Group.subgroupTppCapacity (Equiv.Perm (Fin 3)) =` `PaperLib.Group.tppCapacity (Equiv.Perm (Fin 3)) = 8` and `PaperLib.Group.subgroupTppRatio (Equiv.Perm (Fin 3)) =` `PaperLib.Group.tppRatio (Equiv.Perm (Fin 3)) = 4 / 3`.

**Main definitions**

- `PaperLib.Group.tppSizes`, `PaperLib.Group.subgroupTppSizes`: sets of realized triple sizes `Nat.card S * Nat.card T * Nat.card U` for subset and subgroup TPP triples.
- `PaperLib.Group.tppCapacity`, `PaperLib.Group.subgroupTppCapacity`: the subset TPP capacity `β(G)` and subgroup TPP capacity `β₀(G)`.
- `PaperLib.Group.tppRatio`, `PaperLib.Group.subgroupTppRatio`: the normalized TPP ratio `ρ(G) = β(G) / |G|` and subgroup TPP ratio `ρ₀(G) = β₀(G) / |G|`.

**Main results**

- **Pairwise injectivity and Neumann's sum-product bound**: `PaperLib.Set.IsTripleProduct.injective_inv_mul_left_mid`, `PaperLib.Set.IsTripleProduct.injective_inv_mul_mid_right`, `PaperLib.Set.IsTripleProduct.injective_inv_mul_left_right`, `PaperLib.Set.IsTripleProduct.natCard_inv_mul_left_mid`, `PaperLib.Set.IsTripleProduct.natCard_inv_mul_mid_right`, `PaperLib.Set.IsTripleProduct.natCard_inv_mul_left_right`, `PaperLib.Set.IsTripleProduct.natCard_mul_of_inv_eq_self`, `PaperLib.Subgroup.IsTripleProduct.natCard_mul_left_mid`, `PaperLib.Subgroup.IsTripleProduct.natCard_mul_mid_right`, `PaperLib.Subgroup.IsTripleProduct.natCard_mul_left_right`, `PaperLib.Set.IsTripleProduct.natCard_mul_le`, `PaperLib.Set.IsTripleProduct.natCard_mid_mul_right_le`, `PaperLib.Set.IsTripleProduct.natCard_left_mul_right_le`, `PaperLib.Set.IsTripleProduct.natCard_mul_add_sub_one_le`, `PaperLib.Set.IsTripleProduct.natCard_right_eq_one_of_natCard_mul_eq`, `PaperLib.Set.IsBasicTripleProduct.right_eq_singleton_one_of_natCard_mul_eq`.
- **Abelian triple-product injectivity and subgroup joins**: `PaperLib.Set.IsTripleProduct.injective_inv_mul_mul`, `PaperLib.Set.IsTripleProduct.natCard_inv_mul_mul`, `PaperLib.Set.IsTripleProduct.natCard_triple_mul_le`, `PaperLib.Subgroup.coe_sup_of_isMulCommutative`, `PaperLib.Subgroup.coe_sup_three_of_isMulCommutative`, `PaperLib.Subgroup.IsTripleProduct.natCard_sup_three`, `PaperLib.Subgroup.IsTripleProduct.natCard_triple_mul_le`.
- **TPP capacity bounds, abelian evaluations, and isomorphism invariance**: `PaperLib.Group.exists_isTripleProduct_natCard_eq_tppCapacity`, `PaperLib.Group.exists_isTripleProduct_natCard_eq_subgroupTppCapacity`, `PaperLib.Set.IsTripleProduct.natCard_mul_le_tppCapacity`, `PaperLib.Subgroup.IsTripleProduct.natCard_mul_le_subgroupTppCapacity`, `PaperLib.Group.tppCapacity_le_iff`, `PaperLib.Group.subgroupTppCapacity_le_iff`, `PaperLib.Group.tppRatio_le_iff`, `PaperLib.Group.subgroupTppRatio_le_iff`, `PaperLib.Group.tppCapacity_of_isMulCommutative`, `PaperLib.Group.subgroupTppCapacity_of_isMulCommutative`, `PaperLib.Group.tppRatio_of_isMulCommutative`, `PaperLib.Group.subgroupTppRatio_of_isMulCommutative`, `PaperLib.MulEquiv.tppSizes_eq`, `PaperLib.MulEquiv.subgroupTppSizes_eq`, `PaperLib.MulEquiv.tppCapacity_eq`, `PaperLib.MulEquiv.subgroupTppCapacity_eq`, `PaperLib.MulEquiv.tppRatio_eq`, `PaperLib.MulEquiv.subgroupTppRatio_eq`.
- **Neumann's universal capacity bound and `S₃` benchmark**: `PaperLib.Group.tppCapacity_le_neumannBound`, `PaperLib.Group.neumannBound_lt_rpow_three_halves`, `PaperLib.Group.tppCapacity_lt_natCard_rpow_three_halves`, `PaperLib.Group.subgroupTppCapacity_perm_fin_three`, `PaperLib.Group.tppCapacity_perm_fin_three`, `PaperLib.Group.subgroupTppRatio_perm_fin_three`, `PaperLib.Group.tppRatio_perm_fin_three`, `PaperLib.Group.tppCapacity_perm_fin_three_eq_neumannBound`.

**Literature-linked results**

- *theorem, exact match* — Subset and subgroup TPP size sets, capacities β(G) and β₀(G), and normalized ratios ρ(G) = β(G)/|G| and ρ₀(G) = β₀(G)/|G|. (6 declarations; Neumann 2011; Hedtke & Murthy 2012; Murthy 2025)
- *theorem, exact match* — Pairwise and abelian product bounds, attainment of β₀(G), P. M. Neumann's universal bound β(G) ≤ ((1 + √(1 + 8|G|))/4)³ &lt; |G|^{3/2} (for |G| ≥ 2), and sharp attainment β(S₃) = β₀(S₃) = 8 (ρ(S₃) = 4/3). (11 declarations; Neumann 2011; Cohn & Umans 2004; Hedtke & Murthy 2012)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; Gorenstein 2007, *Finite Groups*; [Neumann 2011](https://doi.org/10.1112/s1461157010000288), *A note on the triple product property for subsets of finite groups*; [Hedtke & Murthy 2012](https://doi.org/10.1515/gcc-2012-0006), *Search and test algorithms for triple product property triples*; [Murthy 2025](https://doi.org/10.48550/arxiv.2512.16730), *A note on the triple product property for finite groups with abelian normal subgroups of prime index*; [Cohn & Umans 2004](https://doi.org/10.1109/sfcs.2003.1238217), *A group-theoretic approach to fast matrix multiplication*


### Open Prime-Index TPP Ratio Conjectures, Reductions, and Dihedral Sharpness

`PaperLib.GroupTheory.Finite.TripleProduct.Conjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/TripleProduct/Conjectures.lean) · 29 public theorems · 5 definitions · 623 lines

This module formulates the open Hedtke–Murthy and Murthy triple product property (TPP) ratio conjectures for finite groups admitting cyclic subgroups of prime index as `Prop` predicates, and establishes their unconditional structural reductions, threshold monotonicity properties, and dihedral benchmark evaluations under standard Lean axioms:

1. **Hedtke–Murthy index-two cyclic subgroup TPP ratio conjecture**: `PaperLib.Group.CyclicIndexTwoTppConjecture` asserts `PaperLib.Group.tppRatio G ≤ 4 / 3` for every finite group `G` containing a cyclic subgroup `H ≤ G` of index `2`, accompanied by `_def`/`_iff` characterizations and universe-polymorphic elimination lemmas (`PaperLib.Group.CyclicIndexTwoTppConjecture.tppRatio_le`, `PaperLib.Group.CyclicIndexTwoTppConjecture.tppCapacity_le`, `PaperLib.Group.CyclicIndexTwoTppConjecture.natCard_triple_mul_le`) transported via `Finite.equivFin`.
2. **Murthy prime-index cyclic normal subgroup TPP ratio conjecture**: `PaperLib.Group.CyclicPrimeIndexTppConjecture` asserts `PaperLib.Group.tppRatio G ≤ p ^ 2 / (2 * p - 1)` for every finite group `G` containing a cyclic normal subgroup `H ◁ G` of prime index `p`, together with `_def`/`_iff` characterizations and universe-polymorphic elimination lemmas.
3. **Proved reductions and threshold monotonicity**:
- Specialization at `p = 2` (`PaperLib.Group.CyclicPrimeIndexTppConjecture.cyclicIndexTwoTppConjecture`) via automatic normality of index-`2` subgroups (`Subgroup.normal_of_index_eq_two`).
- Strict monotonicity of `x ↦ x ^ 2 / (2 * x - 1)` on `[1, ∞)` (`PaperLib.Group.strictMonoOn_primeIndexTppBound`) and prime-threshold bounds `1 < 4 / 3 ≤ p ^ 2 / (2 * p - 1) < q ^ 2 / (2 * q - 1)` for primes `p < q`.
- Automatic normality when `H.index = p` equals the smallest prime factor `(Nat.card G).minFac` (`PaperLib.Group.CyclicPrimeIndexTppConjecture.tppRatio_le_of_index_eq_minFac_card`, `PaperLib.Group.CyclicPrimeIndexTppConjecture.natCard_triple_mul_le_of_index_eq_minFac_card`).
4. **Sharpness benchmarks and dihedral evaluations**:
- Exact attainment of `4 / 3 = 2 ^ 2 / (2 * 2 - 1)` on `Equiv.Perm (Fin 3)` with cyclic normal index-`2` subgroup `alternatingGroup (Fin 3)` and impossibility of lowering `4 / 3` (`PaperLib.Group.not_forall_tppRatio_le_of_lt_four_thirds`).
- Unconditional lower bound `4 / 3 ≤ PaperLib.Group.subgroupTppRatio (DihedralGroup (3 * k)) ≤` `PaperLib.Group.tppRatio (DihedralGroup (3 * k))` across the infinite family `DihedralGroup (3 * k)` (`k ≥ 1`), each containing a cyclic normal rotation subgroup of index `2`.
- Exact evaluation `PaperLib.Group.subgroupTppCapacity (DihedralGroup 4) =` `PaperLib.Group.tppCapacity (DihedralGroup 4) = 8` and `PaperLib.Group.tppRatio (DihedralGroup 4) = 1` on the non-abelian dihedral group `DihedralGroup 4` of order `8`.

**Main definitions**

- `PaperLib.Group.CyclicIndexTwoTppConjecture`: the Hedtke–Murthy conjecture that every finite group `G` with a cyclic subgroup of index `2` satisfies `PaperLib.Group.tppRatio G ≤ 4 / 3`.
- `PaperLib.Group.CyclicPrimeIndexTppConjecture`: Murthy's conjecture that every finite group `G` with a cyclic normal subgroup of prime index `p` satisfies `PaperLib.Group.tppRatio G ≤ p ^ 2 / (2 * p - 1)`.

**Main results**

- **Hedtke–Murthy index-`2` conjecture**: `PaperLib.Group.cyclicIndexTwoTppConjecture_def`, `PaperLib.Group.cyclicIndexTwoTppConjecture_iff`, `PaperLib.Group.CyclicIndexTwoTppConjecture.tppRatio_le`, `PaperLib.Group.CyclicIndexTwoTppConjecture.tppCapacity_le`, `PaperLib.Group.CyclicIndexTwoTppConjecture.natCard_triple_mul_le`.
- **Murthy prime-index conjecture**: `PaperLib.Group.cyclicPrimeIndexTppConjecture_def`, `PaperLib.Group.cyclicPrimeIndexTppConjecture_iff`, `PaperLib.Group.CyclicPrimeIndexTppConjecture.tppRatio_le`, `PaperLib.Group.CyclicPrimeIndexTppConjecture.tppCapacity_le`, `PaperLib.Group.CyclicPrimeIndexTppConjecture.natCard_triple_mul_le`.
- **Reductions and prime-threshold monotonicity**: `PaperLib.Group.CyclicPrimeIndexTppConjecture.cyclicIndexTwoTppConjecture`, `PaperLib.Group.strictMonoOn_primeIndexTppBound`, `PaperLib.Group.four_thirds_le_primeIndexTppBound`, `PaperLib.Group.one_lt_primeIndexTppBound`, `PaperLib.Group.primeIndexTppBound_lt_of_lt`, `PaperLib.Group.CyclicPrimeIndexTppConjecture.tppRatio_le_of_index_eq_minFac_card`, `PaperLib.Group.CyclicPrimeIndexTppConjecture.natCard_triple_mul_le_of_index_eq_minFac_card`.
- **Sharpness and dihedral benchmarks**: `PaperLib.Group.isCyclic_alternatingGroup_fin_three`, `PaperLib.Group.tppRatio_perm_fin_three_eq_primeIndexTppBound_two`, `PaperLib.Group.exists_isCyclic_normal_index_two_perm_fin_three`, `PaperLib.Group.not_forall_tppRatio_le_of_lt_four_thirds`, `PaperLib.Group.eight_mul_le_subgroupTppCapacity_dihedralGroup_three_mul`, `PaperLib.Group.four_thirds_le_subgroupTppRatio_dihedralGroup_three_mul`, `PaperLib.Group.four_thirds_le_tppRatio_dihedralGroup_three_mul`, `PaperLib.Group.exists_isCyclic_normal_index_two_dihedralGroup_three_mul`, `PaperLib.Group.tppCapacity_dihedralGroup_four`, `PaperLib.Group.subgroupTppCapacity_dihedralGroup_four`, `PaperLib.Group.tppRatio_dihedralGroup_four`, `PaperLib.Group.subgroupTppRatio_dihedralGroup_four`.

**Literature-linked results**

- *theorem, exact match* — Open Hedtke–Murthy conjecture: every finite group with a cyclic subgroup of index 2 satisfies ρ(G) ≤ 4/3. (1 declaration; Hedtke & Murthy 2012)
- *theorem, exact match* — Open Murthy prime-index conjecture: every finite group with a cyclic normal subgroup of prime index p satisfies ρ(G) ≤ p²/(2p − 1). (1 declaration; Murthy 2025)
- *theorem, close match* — Specialization of Murthy's conjecture at p = 2 to Hedtke–Murthy, monotonicity of p²/(2p − 1), smallest-prime-factor normality reduction, sharpness of 4/3 on S₃ and D_{6k}, and ρ(D₈) = 1. (12 declarations; Hedtke & Murthy 2012; Murthy 2025; Neumann 2011)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; Gorenstein 2007, *Finite Groups*; [Hedtke & Murthy 2012](https://doi.org/10.1515/gcc-2012-0006), *Search and test algorithms for triple product property triples*; [Murthy 2025](https://doi.org/10.48550/arxiv.2512.16730), *A note on the triple product property for finite groups with abelian normal subgroups of prime index*; [Neumann 2011](https://doi.org/10.1112/s1461157010000288), *A note on the triple product property for subsets of finite groups*


### Residuals, the Upper $p$-Series, $p$-Nilpotent Groups, and $p$-Length

`PaperLib.GroupTheory.Finite.UpperPSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/UpperPSeries.lean) · 59 public theorems · 6 definitions · 932 lines

This module develops the $\pi$-residual $O^\pi(G)$, Sylow generation of $O^{p'}(G)$, Hall and Higman's upper $p$-series $O_n^{(p)}(G)$, characterizations of finite $p$-nilpotent groups and abelian Sylow $p$-subgroups, $p$-solvability and $p$-length at most $1$, the commutator–$p'$-residual squeeze theorems for $[G, G] \sqcup O^{p'}(G)$, and `[Nontrivial]` separation witnesses on $\mathrm{Sym}(3)$, $Q_8$, $\mathrm{Sym}(4)$, and $A_5$.

**Main declarations**

- `Subgroup.piResidual`, `MulEquiv.map_piResidual`, `Subgroup.piResidual_le_iff_isPiGroup_quotient`, `Subgroup.piResidual_compl_singleton_eq_iSup_sylow`, `Subgroup.piResidual_compl_singleton_eq_closure_isPGroup`: $\pi$-residuals and Sylow generation.
- `Subgroup.upperPSeries`, `Subgroup.upperPSeries_one`, `Subgroup.upperPSeries_two`, `Subgroup.upperPSeries_three`, `MulEquiv.map_upperPSeries`, `Subgroup.upperPSeries_mono`, `Subgroup.isPGroup_upperPSeries_two_quotient_piCore`: the upper $p$-series $O_n^{(p)}(G)$.
- `Group.IsPNilpotent`, `Group.isPNilpotent_tfae`, `Group.IsPNilpotent.subgroup`, `Group.isPNilpotent_and_forall_sylow_isMulCommutative_iff_commutator_le_piCore`: $p$-nilpotency, normal $p$-complements, and abelian Sylow $p$-subgroups.
- `Group.IsPSolvable`, `Group.IsPLengthAtMostOne`, `Subgroup.commutator_sup_piResidual_le_upperPSeries_two_iff`, `Subgroup.commutator_sup_piResidual_le_pCore_iff`: $p$-solvability, $p$-length at most $1$, and commutator–$p'$-residual squeeze theorems.

**Sources**: Gorenstein 2007, *Finite Groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Associated Lie Rings, Engel Identities, and Kostrikin's Prime-Exponent Theorem

`PaperLib.GroupTheory.Finite.ZelmanovBurnsideFdn.KostrikinLieRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/ZelmanovBurnsideFdn/KostrikinLieRing.lean) · 24 public theorems · 4 definitions · 431 lines

This module develops the canonical link between prime-exponent groups, their associated graded Lie rings, bounded Engel identities in characteristic `p`, and local nilpotency results of Kostrikin type.

**Main Results**

- `zmodModuleOfNsmulZero` and `zmodLieAlgebraOfNsmulZero`: canonical `ZMod p`-Lie algebra structure on any `p`-torsion Lie ring.
- `associatedLieRing_charP_and_engel` and `associatedLieRing_ad_pow_eq_zero`: the associated graded Lie ring `L(G)` of a group of prime exponent `p` has characteristic dividing `p` and satisfies the `(p - 1)`-Engel identity `ad(x)^(p - 1) = 0`.
- `ad_pow_prime_isDerivation`: in characteristic `p`, the `p`-th power of an inner derivation `ad(x)^p` is again a derivation.
- `isNilpotent_of_isBoundedEngel_two` and `associatedLieRing_isNilpotent_of_exp_three`: every `2`-Engel Lie ring is nilpotent of class at most `3`, hence `L(G)` is nilpotent for every group of exponent `3`.
- `kostrikin_solvable_charP`, `kostrikin_small_prime_charP`, and `kostrikin_finiteDimensional_charP`: unconditional nilpotency and local nilpotency theorems for `(p - 1)`-Engel Lie algebras of prime characteristic `p`.
- `adSquareZero_triple_eq_zero_of_odd_prime`: Kostrikin's thin-sandwich identity `[a, [x, [a, y]]] = 0` for `ad`-square-zero elements in odd prime characteristic.

**Literature-linked results**

- *theorem, exact match* — Wave-C textbook foundation module (KostrikinLieRing): Associated Lie Rings, Engel Identities, and Kostrikin's Prime-Exponent Theorem (430 lines, 20 verified public declarations, standard Lean axioms only). (20 declarations; source)

**Sources**: source


### Sandwich Nilpotency

`PaperLib.GroupTheory.Finite.ZelmanovBurnsideFdn.SandwichNilpotency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/ZelmanovBurnsideFdn/SandwichNilpotency.lean) · 20 public theorems · 9 definitions · 824 lines

**Public declarations** (extracted from source; the module docstring lists none)

`adWord`, `IsSandwich`, `IsThickSandwich`, `isSandwich_of_isAdSquareZero_of_invertible_two`, `isSandwich_of_isAdSquareZero_of_odd_prime`, `ad_range_isLieAbelian_of_isSandwich`, `ad_bracket_sq_of_isSandwich`, `isThickSandwich_bracket_of_isThickSandwich`, `ThreeGrading`, `ThreeGrading.jordanTriplePos`, `ThreeGrading.jordanTripleNeg`, `jordanTriplePos_symm`, `jordanTriplePos_fundamental`, `isAdSquareZero_iff_absZeroDivisor_of_threeGrading`, `idealLcs`, `isNilpotent_sup_of_isNilpotent`, `nilpotentRadical`, `isLocallyNilpotent_nilpotentRadical`, `nilpotentRadical_eq_bot_iff_no_nonzero_abelian_ideal`, `two_sandwich_lieSpan_isNilpotent`, `three_sandwich_lieSpan_isNilpotent`, `IsMultilinearEngel`, `isBoundedEngel_of_isMultilinearEngel`, `isMultilinearEngel_two_of_isBoundedEngel_two`, `isNilpotent_of_isMultilinearEngel_of_isNoetherian`, `isNilpotent_of_isMultilinearEngel_of_isSolvable_charP`, `isNilpotent_of_isMultilinearEngel_small_prime_charP`

**Literature-linked results**

- *theorem, exact match* — Wave-C textbook foundation module (SandwichNilpotency): Sandwich Algebras, Jordan Pairs, and Local Nilpotency of Engel Lie Algebras (816 lines, 20 verified public declarations, standard Lean axioms only). (20 declarations; source)

**Sources**: source


### Restricted Burnside Order Bounds and Associated Lie Ring Capstone

`PaperLib.GroupTheory.Finite.ZelmanovBurnsideFdn.ZelmanovCapstone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Finite/ZelmanovBurnsideFdn/ZelmanovCapstone.lean) · 25 public theorems · 4 definitions · 675 lines

This module establishes unconditional order bounds for finitely generated groups of bounded exponent and bounded nilpotency class via lower central series factorisation, proves the unconditional Restricted Burnside Theorem for exponents `1`, `2`, and `3` (including the Levi–van der Waerden class-3 nilpotency theorem for exponent `3`), and synthesises the associated Lie ring characteristic-`p` Engel, Kostrikin, and sandwich criteria.

**Public declarations** (extracted from source; the module docstring lists none)

`IsDGenerated`, `HasExponentDividing`, `lcs`, `lcsStep`, `finite_and_card_le_pow_of_commGroup`, `finite_and_card_le_of_lowerCentralSeries_eq_bot`, `restricted_burnside_exp_one`, `restricted_burnside_exp_two`, `restricted_burnside_exp_three`, `restricted_burnside_small_exponents`, `finite_dGenerated_prime_exp_nilpotent_synthesis`, `associatedLieRing_zmod_kostrikin_solvable`, `associatedLieRing_zmod_kostrikin_finiteDimensional`, `associatedLieRing_sandwich_of_exp_three`

**Literature-linked results**

- *theorem, exact match* — Wave-C textbook foundation module (ZelmanovCapstone): Zelmanov Solution of the Restricted Burnside Problem (674 lines, 20 verified public declarations, standard Lean axioms only). (20 declarations; source)

**Sources**: source


