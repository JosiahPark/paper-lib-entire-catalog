# Order

Area `PaperLib.GroupTheory.Order` of DeepMind's PaperLib: 22 modules, 685 public theorems, 79 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CentralRootCount` | 38 | Power Images, Central Root Fibers, and Generalized Frobenius Divisibility |
| `CommutingGraph` | 25 | Full Commuting Graphs and Order-Super-Commuting Graphs on Groups |
| `CyclicBijection` | 41 | Order-Dividing Bijections onto Cyclic Groups and Totient Divisor Partitions |
| `CyclicSubgroups` | 27 | Cyclic Subgroups, Exact-Order Slices, and Cyclic Subgroup Counts |
| `FrobeniusCount` | 38 | Power-Solution Loci, Exact-Order Slices, Frobenius's Theorem, and Sharp Cyclicity Criteria |
| `FrobeniusRoots` | 27 | General Power-Root Loci, Frobenius's 1903 Theorem, and Relative Element Order |
| `FrobeniusSubgroup` | 35 | Subgroup Realizations of Power-Solution Loci and the Iiyori–Yamaki Theorem |
| `InvolutionRank` | 35 | Involutions and the Involution Rank of a Group |
| `LandauAsymptotic` | 5 | Landau's Asymptotic Formula for Maximum Permutation Orders |
| `MaslovaConjecture` | 7 | Maslova's Conjecture on Gruenberg–Kegel Prime Graphs |
| `MinMax` | 52 | Minimum and Maximum Element Orders, Nilpotent Exponent Attainment, and Landau's Function |
| `NPrimeGraph` | 24 | The $N$-Prime Graph of a Group |
| `OrderSequence` | 19 | Order Sequences, Order Domination, and Hall's Marriage Criterion |
| `OrderType` | 58 | Order Types, Exponent Types, Revolved Exponent Types, and Semidirect Counting |
| `PermPrimeSum` | 11 | Prime-Power Order Sums, Element Orders, and Centralizer Divisibility in Symmetric Groups |
| `PiPart` | 91 | Arithmetic $\pi$-Projections, Canonical $\pi$-Parts, and Commuting LCM Realization |
| `PrimeComplement` | 40 | Prime Graph Complements, Section Monotonicity, and Mixed-Characteristic Semidirect Products |
| `Spectrum` | 56 | Element-Order Spectra, Nilpotent Coprime Commutativity, and the Gruenberg–Kegel Prime Graph |
| `SymmSuperCommuting` | 8 | Universal Vertices, Connectedness, and Diameter of Reduced Order-Super-Commuting Graphs on Sym(n) |
| `TSolvable/AlternatingAut` | 5 | Automorphism Group and Prime Spectrum of Alternating Groups ($n \ge 7$) |
| `TSolvable/BurnsidePGroup` | 8 | Burnside's Unique-Subgroup-of-Order-$p$ Theorem and Coprime Actions |
| `TSolvable/Core` | 35 | $T$-Solvable Groups and the Frobenius Criterion |

### Power Images, Central Root Fibers, and Generalized Frobenius Divisibility

`PaperLib.GroupTheory.Order.CentralRootCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/CentralRootCount.lean) · 38 public theorems · 7 definitions · 1,073 lines

This module extends `PaperLib.GroupTheory.Order.FrobeniusCount` from roots of the identity (`x ^ n = 1`) to arbitrary target elements `x ^ r = a` in monoids and finite groups:

1. **Power images and shifted power fibers (`Monoid`, `MulEquiv`, `CommGroup`)**:
- `Monoid.powImage n M = {a : M | ∃ x : M, x ^ n = a}` ($M^n$) and `Monoid.powFiber n a = {x : M | x ^ n = a}` (matching `Monoid.powSolSet n M` at $a = 1$), direct-product and indexed-product identities, `MulEquiv` transport equivalences, and for commutative groups, identification with the range of `powMonoidHom n`.
2. **Prime-exponent order dichotomy (`Group`)**:
- When `r` is prime and `x ^ r = a`, `orderOf x = orderOf a` or `orderOf x = r * orderOf a`.
3. **Generalized Frobenius solution-count theorem (`Group`)**:
- For any finite group `G`, any `r : ℕ`, and any `a : G`, `Nat.gcd r (Nat.card (Subgroup.centralizer {a})) ∣ Nat.card (Monoid.powFiber r a)`.
- Established via centralizer reduction, `(p', p)`-splitting into `ConjAct` orbits on the `p'`-part, and prime-power central quotient induction on the `p`-part.
4. **Concrete witnesses**:
- Realization and centralizer-sharpness on `Equiv.Perm (Fin 3)` and `Multiplicative (ZMod 6)`.

**Main declarations**

- `Monoid.powImage`, `Monoid.powImage_def`, `Monoid.mem_powImage_iff`, `Monoid.powImage_zero`, `Monoid.powImage_one`, `Monoid.one_mem_powImage`, `Monoid.powImage_prod`, `Monoid.natCard_powImage_prod`, `Monoid.powImage_pi`, `Monoid.natCard_powImage_pi`, `CommGroup.powImage_eq_range_powMonoidHom`, `MulEquiv.image_powImage`, `MulEquiv.powImageEquiv`, `MulEquiv.natCard_powImage_eq`.
- `Monoid.powFiber`, `Monoid.powFiber_def`, `Monoid.mem_powFiber_iff`, `Monoid.powFiber_one_eq_powSolSet`, `Monoid.powFiber_zero_of_eq_one`, `Monoid.powFiber_zero_of_ne_one`, `Monoid.powFiber_one`, `Monoid.powFiber_prod`, `Monoid.natCard_powFiber_prod`, `MulEquiv.image_powFiber`, `MulEquiv.powFiberEquiv`, `MulEquiv.natCard_powFiber_eq`.
- `Group.orderOf_eq_or_eq_prime_mul_of_pow_eq`, `Group.powFiber_subset_centralizer`, `Group.natCard_powFiber_eq_centralizer`, `Group.prime_pow_dvd_natCard_powFiber_of_mem_center`, `Group.gcd_natCard_dvd_natCard_powFiber_of_mem_center`, `Group.gcd_natCard_centralizer_dvd_natCard_powFiber`.
- `Group.natCard_powFiber_perm_fin_three_witness`, `Group.natCard_powFiber_multiplicative_zmod_six_witness`.

**Literature-linked results**

- *theorem, close match* — Proves centralizer localization and generalized Frobenius gcd divisibility gcd(r, |C_G(a)|) | |{x in G | x^r = a}| for shifted power fibers. (6 declarations; Hall 1936; Isaacs 2008)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; Gorenstein 2007, *Finite Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Hall 1936](https://doi.org/10.1112/plms/s2-40.1.468), *On a Theorem of Frobenius*


### Full Commuting Graphs and Order-Super-Commuting Graphs on Groups

`PaperLib.GroupTheory.Order.CommutingGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/CommutingGraph.lean) · 25 public theorems · 7 definitions · 288 lines

This module develops the structural and metric theory of full commuting graphs, order-equivalence super-commuting graphs, and reduced order-super-commuting graphs on arbitrary groups (following Dalal, Mukherjee, and Patra, *Discrete Mathematics* 347 (2024), 113728):

1. **Full commuting graphs (`Group.fullCommutingGraph`)**: defined on the entire vertex set `G` (including central elements, in contrast with the center-removed commuting graph on `G \ Z(G)`), with adjacency `x ≠ y ∧ Commute x y`, characterization of universal vertices as elements of `Subgroup.center G`, connectedness, extended diameter `≤ 2`, completeness criterion for abelian groups, and isomorphism functoriality `MulEquiv.fullCommutingGraphIso`.
2. **Order-super-commuting graphs (`Group.orderSuperCommutingGraph`, `Group.reducedOrderSuperCommutingGraph`)**: construction as `(Group.fullCommutingGraph G).superGraph (Group.orderSetoid G)`, spanning subgraph inclusion, connectedness, extended diameter `≤ 2`, clique structure of conjugacy classes, centrality universality, reduced graph on non-universal vertices, and isomorphism functoriality `MulEquiv.orderSuperCommutingGraphIso` and `MulEquiv.reducedOrderSuperCommutingGraphIso`.

**Main declarations**

- **Full commuting graphs**: `Group.fullCommutingGraph`, `Group.fullCommutingGraph_def`, `Group.fullCommutingGraph_adj`, `Group.isUniversal_fullCommutingGraph_iff_mem_center`, `Group.universalVerts_fullCommutingGraph`, `Group.connected_fullCommutingGraph`, `Group.ediam_fullCommutingGraph_le_two`, `Group.fullCommutingGraph_eq_top_iff`.
- **Order-super-commuting graphs**: `Group.orderSetoid`, `Group.orderSetoid_def`, `Group.orderSetoid_rel`, `Group.orderSuperCommutingGraph`, `Group.orderSuperCommutingGraph_def`, `Group.orderSuperCommutingGraph_adj`, `Group.fullCommutingGraph_le_orderSuperCommutingGraph`, `Group.connected_orderSuperCommutingGraph`, `Group.ediam_orderSuperCommutingGraph_le_two`, `Group.isClique_orderSuperCommutingGraph_conjugacyClass`, `Group.isUniversal_orderSuperCommutingGraph_of_mem_center`, `Group.isUniversal_orderSuperCommutingGraph_of_orderOf_eq`, `Group.reducedOrderSuperCommutingGraph`, `Group.reducedOrderSuperCommutingGraph_def`, `Group.reducedOrderSuperCommutingGraph_adj`.
- **Group isomorphism functoriality**: `MulEquiv.fullCommutingGraphIso`, `MulEquiv.fullCommutingGraphIso_apply`, `MulEquiv.fullCommutingGraphIso_symm_apply`, `MulEquiv.orderSuperCommutingGraphIso`, `MulEquiv.orderSuperCommutingGraphIso_apply`, `MulEquiv.orderSuperCommutingGraphIso_symm_apply`, `MulEquiv.reducedOrderSuperCommutingGraphIso`, `MulEquiv.reducedOrderSuperCommutingGraphIso_apply`, `MulEquiv.reducedOrderSuperCommutingGraphIso_symm_apply`.

**Literature-linked results**

- *theorem, exact match* — Establishes universal-vertex characterizations, conjugacy-class cliques, connectedness, and diameter bound &lt;= 2 for full commuting and order-super-commuting graphs. (8 declarations; Dalal, Mukherjee & Patra 2023; Morgan & Parker 2013)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Dalal, Mukherjee & Patra 2023](https://doi.org/10.1016/j.disc.2023.113728), *On the super graphs and reduced super graphs of some finite groups*; [Iranmanesh & Jafarzadeh 2008](https://doi.org/10.1142/s0219498808002710), *On the commuting graph associated with the symmetric and alternating groups*; [Morgan & Parker 2013](https://doi.org/10.1016/j.jalgebra.2013.06.031), *The diameter of the commuting graph of a finite group with trivial centre*


### Order-Dividing Bijections onto Cyclic Groups and Totient Divisor Partitions

`PaperLib.GroupTheory.Order.CyclicBijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/CyclicBijection.lean) · 41 public theorems · 6 definitions · 1,113 lines

Flags: 1 formalization caveat · states conjecture(s)

This module formalizes order-dividing bijections from finite groups onto cyclic groups of the same cardinality ($\mathrm{ord}(x) \mid \mathrm{ord}(f(x))$ for all $x \in G$), their equivalence with totient divisor partitions, unconditional theorems for cyclic, $p$-group, nilpotent, solvable, and simple ($A_5$) groups as well as unconditional $p$-part order-dividing cyclic bijections for arbitrary finite groups, sharpness and reverse-divisibility counterexamples, and Isaacs's Kourovka Notebook Problem 18.1 (`Group.IsaacsCyclicBijectionConjecture`).

**Main declarations**

- **Core predicates and equivalences (`Monoid`, `MulEquiv`, `Group`)**:
- `Monoid.HasOrderDvdCyclicBijection`, `Monoid.hasOrderDvdCyclicBijection_def`, `Monoid.hasOrderDvdCyclicBijection_iff`, `MulEquiv.hasOrderDvdCyclicBijection_iff`.
- `Group.HasOrderDvdCyclicBijection.prod_of_coprime`, `Group.HasOrderDvdCyclicBijection.pi_of_pairwise_coprime`.
- `Group.IsTotientDivisorPartition`, `Group.isTotientDivisorPartition_def`, `Group.isTotientDivisorPartition_iff`, `Group.totientDivisorPartitionOfEquiv`, `Group.totientDivisorPartitionOfEquiv_def`, `Group.totientDivisorPartitionOfEquiv_of_mem`, `Group.totientDivisorPartitionOfEquiv_of_notMem`, `Group.mem_totientDivisorPartitionOfEquiv_iff`, `Group.bijOn_totientDivisorPartitionOfEquiv`, `Group.isTotientDivisorPartition_totientDivisorPartitionOfEquiv`, `Group.hasOrderDvdCyclicBijection_of_isTotientDivisorPartition`, `Group.hasOrderDvdCyclicBijection_iff_exists_isTotientDivisorPartition`.
- `Group.elementOrderSum_le_cyclicElementOrderSum_of_orderOf_dvd`, `Group.elementOrderSum_eq_cyclicElementOrderSum_iff_of_orderOf_dvd`, `Group.forall_orderOf_eq_iff_isCyclic_of_orderOf_dvd`.
- **Unconditional theorems**:
- `IsCyclic.hasOrderDvdCyclicBijection`: all cyclic groups (finite or infinite).
- `Finite.exists_equiv_le_of_card_sublevel_le`: sublevel-domination bijection lemma.
- `IsPGroup.hasOrderDvdCyclicBijection`: all finite $p$-groups via sublevel domination.
- `Group.IsNilpotent.hasOrderDvdCyclicBijection`: all finite nilpotent groups via Sylow products.
- `Group.IsSolvable.hasOrderDvdCyclicBijection`: Ladisch's theorem for all finite solvable groups.
- `Group.hasOrderDvdCyclicBijection_perm_fin_three` and `Group.hasOrderDvdCyclicBijection_alternatingGroup_fin_five`: non-nilpotent ($S_3$) and non-solvable ($A_5$) witnesses.
- `Group.exists_equiv_zmod_orderOf_pPart_dvd`: unconditional $p$-part order-dividing bijection $\mathrm{ord}(x_p) \mid \mathrm{ord}(f(x)_p)$ for every finite group $G$ and prime $p$.
- **Sharpness, reverse-divisibility, and power-map counterexamples**:
- `Monoid.not_hasOrderDvdCyclicBijection_zmod_two`: dropping `Group` to `Monoid`.
- `Group.not_hasOrderDvdCyclicBijection_nat_arrow_zmod_two`: dropping `[Finite G]`.
- `Group.exists_not_orderOf_eq_of_not_isCyclic`: non-existence of order-preserving bijections on non-cyclic finite groups.
- `Group.isCyclic_iff_exists_equiv_zmod_orderOf_map_dvd`, `Group.not_exists_equiv_zmod_orderOf_map_dvd_of_not_isCyclic`, `Group.not_exists_equiv_zmod_orderOf_map_dvd_zmod_six_prod`, `Group.not_exists_equiv_zmod_orderOf_map_dvd_alternatingGroup_fin_five`: refutation of reverse divisibility $\mathrm{ord}(f(x)) \mid \mathrm{ord}(x)$ on non-cyclic finite groups, with concrete witnesses $C_6 \times C_6$ and $A_5$.
- `Group.not_exists_equiv_zmod_map_sq_zmod_two_prod`: refutation of square-commuting bijections $f(x^2) = f(x)^2$ from $C_2 \times C_2$ onto $C_4$.
- `Group.elementOrderSum_perm_fin_three_lt_cyclic`, `Group.elementOrderSum_zmod_two_prod_lt_cyclic`: explicit non-cyclic witnesses $\psi(S_3) = 13 < 21 = \psi(C_6)$ and $\psi(C_2 \times C_2) = 7 < 11 = \psi(C_4)$.
- **Isaacs's Kourovka Problem 18.1 and conditional general-group corollaries**:
- `Group.IsaacsCyclicBijectionConjecture`, `Group.isaacsCyclicBijectionConjecture_def`, `Group.isaacsCyclicBijectionConjecture_iff`.
- `Group.exists_equiv_zmod_and_isTotientDivisorPartition_of_hasOrderDvdCyclicBijection`, `Group.IsSolvable.exists_equiv_zmod_and_isTotientDivisorPartition`, `Group.elementOrderSum_le_cyclicElementOrderSum_of_hasOrderDvdCyclicBijection`.

**Literature-linked results**

- *theorem, close match* — Proves the totient-divisor-partition equivalence, cyclic maximization of element-order sums, unconditional order-dividing cyclic bijections for solvable groups and A_5, and p-part order-dividing bijections. (8 declarations; Amiri, Jafarian Amiri & Isaacs 2009; Herzog, Longobardi & Maj 2018)
- *conjecture, exact match* — Formalizes Isaacs's conjecture (Kourovka Notebook Problem 18.1) asserting that every finite group admits an order-dividing bijection onto the cyclic group of the same order. (1 declaration; Amiri, Jafarian Amiri & Isaacs 2009; Herzog, Longobardi & Maj 2018)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Manz & Wolf 1993](https://doi.org/10.1017/cbo9780511525971), *Representations of Solvable Groups*; [Amiri, Jafarian Amiri & Isaacs 2009](https://doi.org/10.1080/00927870802502530), *Sums of Element Orders in Finite Groups*; [Herzog, Longobardi & Maj 2018](https://doi.org/10.1016/j.jpaa.2017.07.015), *An exact upper bound for sums of element orders in non-cyclic finite groups*


### Cyclic Subgroups, Exact-Order Slices, and Cyclic Subgroup Counts

`PaperLib.GroupTheory.Order.CyclicSubgroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/CyclicSubgroups.lean) · 27 public theorems · 3 definitions · 988 lines

This module develops exact-order cyclic subgroups $C_d(G) = \{H \le G \mid H \text{ cyclic},\, |H| = d\}$ (`Group.cyclicSubgroupsOfOrder d G`) of a group $G$ on top of `Group.cyclicSubgroups` from `PaperLib.GroupTheory.ElementOrderSum.CyclicSubgroup`, establishes their exact arithmetic relationships with `Group.cyclicSubgroupCount` and exact-order element slices $\Omega_d(G)$ (`Monoid.orderSlice d G`), and computes closed-form cyclic subgroup counts $|C(G)|$ for cyclic, dihedral, generalized quaternion, and semidihedral groups.

**Main declarations**

- `Group.cyclicSubgroupsOfOrder`, `Group.cyclicSubgroupsOfOrder_def`, `Group.mem_cyclicSubgroupsOfOrder_iff`, `Group.cyclicSubgroupsOfOrder_one`, `Group.natCard_cyclicSubgroupsOfOrder_one`, `Group.natCard_cyclicSubgroupsOfOrder_eq_cyclicSubgroupCount`: exact-order cyclic subgroups.
- `MulEquiv.cyclicSubgroupsEquiv`, `MulEquiv.natCard_cyclicSubgroups_eq`, `MulEquiv.cyclicSubgroupsOfOrderEquiv`, `MulEquiv.natCard_cyclicSubgroupsOfOrder_eq`: isomorphism invariance.
- `Group.natCard_orderSlice_eq_totient_mul_natCard_cyclicSubgroupsOfOrder`, `Group.natCard_cyclicSubgroups_eq_sum_divisors`, `Group.natCard_eq_sum_divisors_totient_mul_cyclicSubgroupsOfOrder`, `Group.natCard_cyclicSubgroups_pos`, `Group.natCard_cyclicSubgroups_le_natCard`, `Group.natCard_cyclicSubgroups_eq_one_iff`, `Group.natCard_cyclicSubgroups_eq_sum_range_of_card_prime_pow`, `Group.sum_inv_orderOf_eq_sum_divisors_cyclicSubgroupsOfOrder`: exact-order slice, divisor-sum, and reciprocal-order sum identities.
- `IsCyclic.natCard_cyclicSubgroups_eq_card_divisors`, `IsCyclic.natCard_cyclicSubgroups_of_card_prime_pow`, `DihedralGroup.natCard_cyclicSubgroups`, `DihedralGroup.natCard_cyclicSubgroups_two_pow`, `QuaternionGroup.natCard_cyclicSubgroups`, `QuaternionGroup.natCard_cyclicSubgroups_two_pow`, `SemidihedralGroup.natCard_cyclicSubgroups`: exact cyclic-subgroup counts for canonical families.
- `DihedralGroup.natCard_cyclicSubgroups_four`, `QuaternionGroup.natCard_cyclicSubgroups_two`, `SemidihedralGroup.natCard_cyclicSubgroups_zero`: concrete witnesses.

**Literature-linked results**

- *theorem, close match* — Proves the exact-order slice formula |Omega_d(G)| = phi(d)|C_d(G)|, divisor-sum identities, and closed-form cyclic subgroup counts for cyclic, dihedral, generalized quaternion, and semidihedral groups. (8 declarations; Richards 1984; Tărnăuceanu 2015)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Richards 1984](https://doi.org/10.1080/00029890.1984.11971498), *A Remark on the Number of Cyclic Subgroups of a Finite Group*; [Tărnăuceanu 2015](https://doi.org/10.4169/amer.math.monthly.122.03.275), *Finite Groups With a Certain Number of Cyclic Subgroups*


### Power-Solution Loci, Exact-Order Slices, Frobenius's Theorem, and Sharp Cyclicity Criteria

`PaperLib.GroupTheory.Order.FrobeniusCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/FrobeniusCount.lean) · 38 public theorems · 6 definitions · 963 lines

This module formalizes power-solution loci $S_n(M) = \{x \in M \mid x^n = 1\}$ and exact-order slices $\Omega_d(M) = \{x \in M \mid \mathrm{ord}(x) = d\}$ in monoids and groups, divisor-slice decompositions, central coprime quotient descent, Euler totient divisibility of finite exact-order slices, Frobenius's 1895 divisibility theorem ($n \mid |S_n(G)|$ whenever $n \mid |G|$, and $\gcd(n, |G|) \mid |S_n(G)|$ unconditionally), and the resulting extremal lower bounds and sharp cyclicity characterizations on finite groups.

**Main declarations**

- **Power-solution loci and exact-order slices (`Monoid`, `MulEquiv`)**:
- `Monoid.powSolSet`, `Monoid.powSolSet_def`, `Monoid.mem_powSolSet_iff`, `Monoid.powSolSet_zero`, `Monoid.powSolSet_one`.
- `Monoid.orderSlice`, `Monoid.orderSlice_def`, `Monoid.mem_orderSlice_iff`, `Monoid.orderSlice_one`.
- `MulEquiv.image_powSolSet`, `MulEquiv.image_orderSlice`, `MulEquiv.powSolSetEquiv`, `MulEquiv.orderSliceEquiv`, `MulEquiv.natCard_powSolSet_eq`, `MulEquiv.natCard_orderSlice_eq`.
- `Monoid.powSolSet_prod`, `Monoid.natCard_powSolSet_prod`.
- `Monoid.powSolSet_eq_biUnion_orderSlice`, `Monoid.pairwiseDisjoint_orderSlice`, `Monoid.natCard_powSolSet_eq_sum_divisors`.
- **Central coprime quotient descent and totient divisibility (`Group`)**:
- `Group.bijOn_mk_powSolSet_of_le_center_of_coprime`, `Group.powSolSetQuotientEquivOfLeCenterOfCoprime`, `Group.natCard_powSolSet_quotient_of_le_center_of_coprime`.
- `Group.totient_dvd_natCard_orderSlice`, `Group.totient_dvd_natCard_orderSlice_of_finite`.
- **Frobenius's 1895 solution-count theorem (`Group`)**:
- `Group.dvd_natCard_powSolSet`, `Group.gcd_natCard_dvd_natCard_powSolSet`.
- **Extremal Frobenius inequality, cyclicity criterion, and witnesses (`Group`)**:
- `Group.le_natCard_powSolSet`, `Group.isCyclic_iff_forall_dvd_natCard_powSolSet`, `Group.exists_dvd_two_mul_le_natCard_powSolSet_of_not_isCyclic`, `Group.natCard_subgroup_eq_prime_modEq_one`.
- `Group.natCard_powSolSet_perm_fin_three`, `Group.natCard_powSolSet_multiplicative_zmod_six`, `Group.natCard_subgroup_eq_two_perm_fin_three_modEq`.

**Literature-linked results**

- *theorem, exact match* — Proves Euler-totient divisibility of exact-order slices, Frobenius's 1895 divisibility theorem gcd(n, |G|) | |S_n(G)|, sharp cyclicity characterizations, and Sylow-congruence consequences. (7 declarations; Hall 1936; Isaacs 2008)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; Gorenstein 2007, *Finite Groups*; [Hall 1936](https://doi.org/10.1112/plms/s2-40.1.468), *On a Theorem of Frobenius*


### General Power-Root Loci, Frobenius's 1903 Theorem, and Relative Element Order

`PaperLib.GroupTheory.Order.FrobeniusRoots` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/FrobeniusRoots.lean) · 27 public theorems · 2 definitions · 1,142 lines

This module extends the power-solution locus machinery of `PaperLib.GroupTheory.Order.FrobeniusCount` to general power-root loci $N_{n, l}(M) = \{x \in M \mid x^n = l\}$ (`Monoid.powEqSet`), proving:

- **Frobenius's 1903 theorem**: in any finite group $G$, for every $n \in \mathbb{N}$ and $l \in G$, $\gcd(n, |C_G(l)|) \mid |N_{n, l}(G)|$.
- **Iwasaki's / Klyachko--Mkrtchyan's subgroup root-sum theorem**: for any subgroup $L \le G$ of a finite group $G$ and any $n \in \mathbb{N}$, $|L| \mid \sum_{l \in L} |N_{n, l}(G)| = |\{x \in G \mid x^n \in L\}|$.
- **Snapper's normal-subset theorem**: for any conjugation-invariant subset $L \subseteq G$ of a finite group $G$ and any $n \in \mathbb{N}$, $\gcd(n, |G|) \mid \sum_{l \in L} |N_{n, l}(G)| = |\{x \in G \mid x^n \in L\}|$.
- **Relative-order root-count bridge** (`Subgroup.relOrder` from `PaperLib.GroupTheory.Subgroup.CyclicExtension`): identifies $\{x \in G \mid x^n \in L\}$ with $\{x \in G \mid o_L(x) \mid n\}$ and deduces $|L| \mid |\{x \in G \mid o_L(x) \mid n\}|$.
- **Concrete witnesses** on $S_3 = \mathrm{Perm}(\mathrm{Fin}\ 3)$ and $D_4 = \mathrm{DihedralGroup}\ 4$.

**Main declarations**

- **Power-root loci (`Monoid`, `MulEquiv`, `Group`)**:
- `Monoid.powEqSet`, `Monoid.powEqSet_def`, `Monoid.mem_powEqSet_iff`, `Monoid.powEqSet_one_eq_powSolSet`, `Monoid.powEqSet_zero_one`, `Monoid.powEqSet_zero_of_ne_one`, `Monoid.powEqSet_one`, `Monoid.powEqSet_prod`, `Monoid.natCard_powEqSet_prod`.
- `MulEquiv.image_powEqSet`, `MulEquiv.powEqSetEquiv`, `MulEquiv.powEqSetEquiv_apply`, `MulEquiv.powEqSetEquiv_symm_apply`, `MulEquiv.powEqSetEquiv_refl`, `MulEquiv.powEqSetEquiv_trans`, `MulEquiv.natCard_powEqSet_eq`.
- `Group.powEqSet_subset_centralizer`, `Group.natCard_powEqSet_conj`.
- **Frobenius (1903), Iwasaki / Klyachko--Mkrtchyan, and Snapper (`Group`)**:
- `Group.gcd_natCard_dvd_natCard_powEqSet_of_mem_center`, `Group.gcd_natCard_centralizer_dvd_natCard_powEqSet`.
- `Group.sum_natCard_powEqSet_subgroup`, `Group.natCard_subgroup_dvd_natCard_pow_mem_subgroup`.
- `Group.sum_natCard_powEqSet_set`, `Group.gcd_natCard_dvd_natCard_pow_mem_normalSubset`.
- **Relative-order bridge (`Subgroup`) and witnesses (`Group`)**:
- `Subgroup.set_pow_mem_eq_set_relOrder_dvd`, `Subgroup.natCard_pow_mem_eq_natCard_relOrder_dvd`, `Subgroup.natCard_subgroup_dvd_natCard_relOrder_dvd`.
- `Group.frobeniusRoots_perm_fin_three_witness`, `Group.frobeniusRoots_dihedral_four_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves Frobenius's 1903 theorem gcd(n, |C_G(l)|) | |N_{n, l}(G)|, the Iwasaki and Klyachko-Mkrtchyan subgroup root-sum divisibility |L| | |{x in G | x^n in L}|, normal-subset divisibility, and the relative-order bridge. (5 declarations; Hall 1936; Klyachko & Mkrtchyan 2014)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Hall 1936](https://doi.org/10.1112/plms/s2-40.1.468), *On a Theorem of Frobenius*; [Klyachko & Mkrtchyan 2014](https://doi.org/10.1142/s0218196714500192), *How many tuples of group elements have a given property? With an appendix by Dmitrii V. Trushin*


### Subgroup Realizations of Power-Solution Loci and the Iiyori–Yamaki Theorem

`PaperLib.GroupTheory.Order.FrobeniusSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/FrobeniusSubgroup.lean) · 35 public theorems · 2 definitions · 537 lines

Flags: **1 megatheorem** (stated, not proved) · 12 results depend on megatheorems

This module develops the subgroup realization theory for power-solution loci $S_n(G) = \{x \in G \mid x^n = 1\}$ (`Monoid.powSolSet n G`), complementing the counting theory in `PaperLib.GroupTheory.Order.FrobeniusCount`:

1. **Structural API for subgroup realizations (under standard Lean axioms)**: multiplicative-closure equivalence (`Group.exists_subgroup_coe_eq_powSolSet_iff_mul_mem`), uniqueness (`Subgroup.eq_of_coe_eq_powSolSet`), characteristicity and normality (`Subgroup.characteristic_of_coe_eq_powSolSet`, `Subgroup.normal_of_coe_eq_powSolSet`), `MulEquiv` transport (`MulEquiv.map_eq_of_coe_eq_powSolSet`), exact cardinality and index formulas, and when $\gcd(n, |G| / n) = 1$, the normal Hall property, $\pi$-core identity $H = O_\pi(G)$, $\pi$-subgroup containment, and Schur–Zassenhaus complement existence.
2. **Unconditional base cases (under standard Lean axioms)**: characteristic power-solution subgroups for arbitrary (possibly infinite) commutative groups (`IsMulCommutative.powSolSubgroup`), finite groups admitting a subgroup of order $n$ (`Group.exists_subgroup_coe_eq_powSolSet_of_exists_card_eq`), finite nilpotent groups (`Group.IsNilpotent.exists_subgroup_coe_eq_powSolSet`), finite $p$-groups (`IsPGroup.exists_subgroup_coe_eq_powSolSet`), and the boundary exponents $n = 1$ and $n = |G|$.
3. **Canonical Iiyori–Yamaki megatheorem and `@[megatheorem_corollary]` `powSolSubgroup` API**: Frobenius's 1895 subgroup conjecture proved by N. Iiyori and H. Yamaki (1991/1993) via CFSG (`Group.exists_subgroup_coe_eq_powSolSet`), together with the canonical subgroup `Group.powSolSubgroup` and its characteristic, normal, Hall, $\pi$-core, and splitting corollaries.
4. **Non-abelian nilpotent witness and sharpness counterexamples (under standard Lean axioms)**: the quaternion group `QuaternionGroup 2` ($Q_8$) at $n = 2$, and sharpness counterexamples on `Equiv.Perm (Fin 3)` ($S_3$) at $n = 4 \nmid 6$ and $n = 2 \mid 6$.

**Megatheorems (literature results taken as axioms)**

- `Group.exists_subgroup_coe_eq_powSolSet` — Iiyori–Yamaki Theorem (Frobenius's 1895 Conjecture) [Iiyori & Yamaki 1991; Iiyori & Yamaki 1993]

**Main declarations**

- `Group.exists_subgroup_coe_eq_powSolSet_iff_mul_mem`, `Subgroup.eq_of_coe_eq_powSolSet`, `Subgroup.characteristic_of_coe_eq_powSolSet`, `Subgroup.normal_of_coe_eq_powSolSet`, `MulEquiv.map_eq_of_coe_eq_powSolSet`, `Subgroup.natCard_of_coe_eq_powSolSet`, `Subgroup.index_of_coe_eq_powSolSet`, `Subgroup.isHallSubgroup_of_coe_eq_powSolSet`, `Subgroup.isHallPiSubgroup_of_coe_eq_powSolSet`, `Subgroup.le_of_coe_eq_powSolSet_of_isPiGroup`, `Subgroup.eq_piCore_of_coe_eq_powSolSet`, `Subgroup.exists_right_complement'_of_coe_eq_powSolSet`.
- `IsMulCommutative.powSolSubgroup`, `IsMulCommutative.powSolSubgroup_def`, `IsMulCommutative.coe_powSolSubgroup`, `IsMulCommutative.mem_powSolSubgroup_iff`, `IsMulCommutative.instCharacteristicPowSolSubgroup`, `IsMulCommutative.exists_subgroup_coe_eq_powSolSet`.
- `Group.exists_subgroup_coe_eq_powSolSet_of_exists_card_eq`, `Group.IsNilpotent.exists_subgroup_coe_eq_powSolSet`, `IsPGroup.exists_subgroup_coe_eq_powSolSet`, `Group.coe_bot_eq_powSolSet_one`, `Group.coe_top_eq_powSolSet_natCard`.
- `Group.exists_subgroup_coe_eq_powSolSet` (canonical `megatheorem`), `Group.powSolSubgroup`, `Group.powSolSubgroup_def`, `Group.coe_powSolSubgroup`, `Group.mem_powSolSubgroup_iff`, `Group.characteristic_powSolSubgroup`, `Group.normal_powSolSubgroup`, `Group.natCard_powSolSubgroup`, `Group.index_powSolSubgroup`, `Group.isHallSubgroup_powSolSubgroup`, `Group.isHallPiSubgroup_powSolSubgroup`, `Group.eq_piCore_powSolSubgroup`, `Group.exists_right_complement'_powSolSubgroup`.
- `QuaternionGroup.witness_powSolSubgroup_two`, `Equiv.Perm.not_exists_subgroup_coe_eq_powSolSet_four_fin_three`, `Equiv.Perm.not_exists_subgroup_coe_eq_powSolSet_two_fin_three`.

**Literature-linked results**

- *theorem, exact match* — States the Iiyori-Yamaki theorem (resolving Frobenius's 1895 conjecture) that whenever n | |G| and |{x in G | x^n = 1}| = n in a finite group G, the solution locus forms a subgroup of G. (1 declaration; Iiyori & Yamaki 1991; Iiyori & Yamaki 1993)
- *theorem, close match* — Proves uniqueness, characteristicity, Hall-subgroup and pi-core characterizations of subgroup realizations of S_n(G), unconditional realizations in nilpotent and p-groups, and structural properties of Group.powSolSubgroup. (10 declarations; Hall 1936; Feit 1956; Isaacs 2008)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; Gorenstein 2007, *Finite Groups*; [Iiyori & Yamaki 1991](https://doi.org/10.1090/s0273-0979-1991-16084-2), *On a conjecture of Frobenius*; [Iiyori & Yamaki 1993](https://doi.org/10.1006/jabr.1993.1048), *Prime Graph Components of the Simple Groups of Lie Type over the Field of Even Characteristic*; [Hall 1936](https://doi.org/10.1112/plms/s2-40.1.468), *On a Theorem of Frobenius*; [Feit 1956](https://doi.org/10.1090/s0002-9939-1956-0077532-5), *On a Conjecture of Frobenius*


### Involutions and the Involution Rank of a Group

`PaperLib.GroupTheory.Order.InvolutionRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/InvolutionRank.lean) · 35 public theorems · 2 definitions · 614 lines

Flags: 1 formalization caveat

This module develops the theory of involutions (`Group.IsInvolution`) and the involution rank (`Group.involutionRank`) of an arbitrary group $G$, measuring the minimum number of involutions needed to generate $G$ (or $\infty$ if $G$ is not finitely generated by involutions).

**Main declarations**

- `Group.IsInvolution`: predicate stating that $x \in G$ satisfies $x^2 = 1$ and $x \neq 1$ (equivalently, `orderOf x = 2`), with full API (`isInvolution_def`, `isInvolution_iff`, `isInvolution_iff_orderOf_eq_two`, `IsInvolution.inv_eq`, `IsInvolution.conj`, `isInvolution_of_isConj`, `IsInvolution.map_of_injective`, `IsInvolution.not_isMulTorsionFree`).
- `Group.involutionRank`: the infimum in $\mathbb{N}_\infty$ of $n \in \mathbb{N}$ such that $G$ is generated by an $n$-tuple of involutions, with characterizations (`involutionRank_def`, `involutionRank_le_iff`, `involutionRank_le_iff_sq_eq_one`, `le_involutionRank_iff`, `le_involutionRank_of_not_closure_eq_top`, `involutionRank_eq_nat_iff`, `involutionRank_lt_top_iff`, `involutionRank_eq_top_iff`).
- `Group.involutionRank_eq_zero_iff`, `Group.involutionRank_eq_one_iff`: characterizations of involution rank $0$ (subsingletons) and $1$ (cyclic groups of order $2$).
- `Group.involutionRank_le_of_surjective`, `MulEquiv.involutionRank_eq`: monotonicity under surjective group homomorphisms and invariance under group isomorphisms.
- `Group.involutionRank_eq_top_of_isMulTorsionFree`: nontrivial torsion-free groups have infinite involution rank.
- `Group.isCommutative_commutator_of_involutionRank_le_two`, `Group.three_le_involutionRank_of_not_abelian_commutator`: every group generated by at most two involutions has an abelian commutator subgroup (dihedral structure theorem), yielding a lower bound of $3$ whenever $[G, G]$ is non-abelian.
- `Group.involutionRank_perm_fin_succ_le`: adjacent-transposition upper bound $\mathrm{irank}(S_{n+1}) \le n$.
- `Group.involutionRank_multiplicative_zmod_two`, `Group.involutionRank_perm_fin_three`, `Group.involutionRank_multiplicative_zmod_three`, `Group.involutionRank_perm_fin_four`: concrete nontrivial witnesses attaining involution ranks $1$, $2$, $\infty$, and $3$.

**Literature-linked results**

- *theorem, close match* — Proves characterizations of involution ranks 0 and 1, abelianity of the commutator subgroup when involution rank &lt;= 2 (dihedral generation), and the symmetric-group transposition bound irank(S_{n+1}) &lt;= n. (8 declarations; Humphreys 1990; Rotman 1995)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*


### Landau's Asymptotic Formula for Maximum Permutation Orders

`PaperLib.GroupTheory.Order.LandauAsymptotic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/LandauAsymptotic.lean) · 5 public theorems · 0 definitions · 1,124 lines

This module proves Landau's asymptotic theorem for the maximum element order $g(n)$ of the symmetric group $S_n$ (`Equiv.Perm.landau`): $$ \log g(n) \sim \sqrt{n \log n} \qquad (n \to \infty). $$ All results are proved under standard Lean axioms using the prime number theorem bridges `ArithmeticFunction.theta_isEquivalent_id` and `ArithmeticFunction.primeCounting_floor_isEquivalent_div_log` from `PaperLib.NumberTheory.SelbergDelange.PrimePowerSums` together with Landau's partition-LCM characterization from `PaperLib.GroupTheory.Order.MinMax`.

**Main declarations**

- `Nat.sum_primesLE_isEquivalent`: the sum of primes up to $N$ satisfies $\sum_{p \le N} p \sim N^2 / (2 \log N)$ as $N \to \infty$.
- `Equiv.Perm.sum_primeFactors_pow_factorization_le_of_mem_orderSpectrum`: every element order $m \in \omega(S_n)$ satisfies $\sum_{p \mid m} p^{v_p(m)} \le n$.
- `Equiv.Perm.log_landau_isEquivalent_sqrt_mul_log`: $\log g(n) \sim \sqrt{n \log n}$ as $n \to \infty$.
- `Equiv.Perm.tendsto_log_landau_div_sqrt_mul_log`: $\log g(n) / \sqrt{n \log n} \to 1$ as $n \to \infty$.
- `Equiv.Perm.tendsto_log_landau_floor_div_sqrt_mul_log`: $\log g(\lfloor x \rfloor) / \sqrt{x \log x} \to 1$ as $x \to \infty$.

**Literature-linked results**

- *theorem, exact match* — Proves Landau's asymptotic formula log g(n) ~ sqrt(n log n) for the maximum element order g(n) of the symmetric group S_n. (5 declarations; Miller 1987; Massias, Nicolas & Robin 1989)

**Sources**: [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3), *Finite Permutation Groups*; [Miller 1987](https://doi.org/10.1080/00029890.1987.12000673), *The Maximum Order of an Element of a Finite Symmetric Group*; [Massias, Nicolas & Robin 1989](https://doi.org/10.1090/s0025-5718-1989-0979940-4), *Effective Bounds for the Maximal Order of an Element in the Symmetric Group*


### Maslova's Conjecture on Gruenberg–Kegel Prime Graphs

`PaperLib.GroupTheory.Order.MaslovaConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/MaslovaConjecture.lean) · 7 public theorems · 3 definitions · 184 lines

Flags: states conjecture(s)

This module defines **Maslova's Conjecture** (`Group.MaslovaConjecture`) on Gruenberg–Kegel prime graphs of finite groups without $3$-cocliques (Problem 19.36 of the Kourovka Notebook; see E. I. Khukhro and V. D. Mazurov (eds.), *Unsolved Problems in Group Theory: The Kourovka Notebook*, 19th ed., Novosibirsk, 2018; I. B. Gorshkov and N. V. Maslova, *Algebra and Logic* 57 (2018), no. 2, 115–129), proves its universe-level invariance across all type universes, and records unconditional special cases (solvable and nilpotent finite groups) together with concrete witnesses on $\mathrm{Sym}(3)$ and $\mathbb{Z}/6\mathbb{Z}$.

**Main declarations**

- `Group.MaslovaConjecture`: the open conjecture stating that for every finite group $G$ whose Gruenberg–Kegel prime graph $\Gamma(G)$ has no $3$-coclique (`(Monoid.primeGraph G)ᶜ.CliqueFree 3`), there exists a finite solvable group $S$ whose prime graph is isomorphic to $\Gamma(G)$.
- `Group.maslovaConjecture_def`, `Group.maslovaConjecture_iff`: unfolding and logical equivalence lemmas for `Group.MaslovaConjecture`.
- `Group.maslovaConjecture_iff_universe`: universe invariance showing `MaslovaConjecture.{u}` is equivalent to `MaslovaConjecture.{v}` for arbitrary universes `u, v`.
- `Group.exists_solvable_primeGraph_iso_of_isSolvable`, `Group.exists_solvable_primeGraph_iso_of_isNilpotent`: unconditional satisfaction of the conclusion of Maslova's Conjecture for finite solvable and finite nilpotent groups.
- `Group.cliqueFree_three_compl_primeGraph_perm_fin_three`, `Group.cliqueFree_three_compl_primeGraph_multiplicative_zmod_six`: concrete finite group witnesses satisfying the hypothesis and conclusion of Maslova's Conjecture.

**Literature-linked results**

- *conjecture, exact match* — Formalizes Maslova's conjecture (Kourovka Notebook Problem 19.36) that every finite group whose Gruenberg-Kegel prime graph has no 3-coclique shares its prime graph up to isomorphism with a finite solvable group. (1 declaration; Gorshkov & Maslova 2018; Cameron & Maslova 2021)
- *theorem, close match* — Proves universe invariance of Maslova's conjecture, unconditional verification for solvable and nilpotent groups, and 3-coclique-free prime-graph witnesses on S_3 and C_6. (7 declarations; Gorshkov & Maslova 2018; Cameron & Maslova 2021)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Manz & Wolf 1993](https://doi.org/10.1017/cbo9780511525971), *Representations of Solvable Groups*; [Gorshkov & Maslova 2018](https://doi.org/10.1007/s10469-018-9484-7), *Finite Almost Simple Groups Whose Gruenberg–Kegel Graphs Coincide with Gruenberg–Kegel Graphs of Solvable Groups*; [Cameron & Maslova 2021](https://doi.org/10.1016/j.jalgebra.2021.12.005), *Criterion of unrecognizability of a finite group by its Gruenberg–Kegel graph*


### Minimum and Maximum Element Orders, Nilpotent Exponent Attainment, and Landau's Function

`PaperLib.GroupTheory.Order.MinMax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/MinMax.lean) · 52 public theorems · 2 definitions · 897 lines

Flags: 1 formalization caveat

Building on extended element orders `extOrderOf` (`PaperLib.GroupTheory.Torsion.PrimaryDecomposition`), the minimum nontrivial element order `Monoid.minOrder` (`Mathlib.GroupTheory.Order.Min`), and element-order spectra `Monoid.orderSpectrum` and `Monoid.primeSpectrum` (`PaperLib.GroupTheory.Order.Spectrum`), this module develops the structure of minimum and maximum element orders across finite and infinite monoids and groups, proves exact exponent attainment for arbitrary nilpotent groups of bounded positive exponent, and establishes Landau's partition-LCM characterization and arithmetic bounds for the maximum permutation order on $\mathrm{Sym}(n)$.

**Main declarations**

- `Monoid.maxOrder` (`AddMonoid.maxOrder`): the maximum extended element order $\mathfrak{M}(M) = \sup_{x \in M} \widehat{\mathrm{ord}}(x) \in \mathbb{N}_\infty$.
- `Equiv.Perm.landau`: Landau's function $g(n) = \max_{\sigma \in S_n} \mathrm{ord}(\sigma) \in \mathbb{N}$.
- `Monoid.minOrder_eq_iInf_extOrderOf`, `Monoid.minOrder_eq_sInf_primeSpectrum`, `Group.minOrder_eq_top_iff_isMulTorsionFree`, `Group.minOrder_eq_minFac_natCard`, `Monoid.minOrder_prod`: extended-order infimum and prime-spectrum formulas, group torsion-freeness equivalence, Cauchy least-prime-factor specialization, and direct-product formula for `Monoid.minOrder`.
- `Monoid.maxOrder_lt_top_iff_exponentExists`, `Monoid.exists_orderOf_eq_maxOrder`, `Monoid.maxOrder_eq_exponent_iff`: bounded-exponent dichotomy and attainment for `Monoid.maxOrder`.
- `Group.exists_orderOf_eq_exponent_of_isNilpotent`, `Group.maxOrder_eq_exponent_of_isNilpotent`: every nilpotent group of bounded positive exponent (and in particular every finite nilpotent group) realizes an element of order equal to its exponent.
- `Group.isCyclic_iff_maxOrder_eq_natCard`, `maxOrder_multiplicative_int`, `maxOrder_lt_exponent_perm_fin_three`: finite cyclicity criterion and separation witnesses on $\mathbb{Z}$ and $\mathrm{Sym}(3)$.
- `Equiv.Perm.mem_orderSpectrum_fin_iff`, `Equiv.Perm.isGreatest_landau`, `Equiv.Perm.landau_mono`, `Equiv.Perm.lcm_landau_le_landau_add`: Landau's partition-LCM characterization of $\omega(S_n)$ and $g(n)$, monotonicity, super-LCM inequality, and initial values $g(0), \dots, g(5)$.

**Literature-linked results**

- *theorem, close match* — Proves minimum-order prime-spectrum formulas, attainment of the group exponent as an element order in nilpotent groups, cyclicity via maximum order, and supermultiplicativity of Landau's function. (9 declarations; Robinson 1996; Isaacs 2008; Miller 1987)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Miller 1987](https://doi.org/10.1080/00029890.1987.12000673), *The Maximum Order of an Element of a Finite Symmetric Group*; [Massias, Nicolas & Robin 1989](https://doi.org/10.1090/s0025-5718-1989-0979940-4), *Effective Bounds for the Maximal Order of an Element in the Symmetric Group*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*


### The $N$-Prime Graph of a Group

`PaperLib.GroupTheory.Order.NPrimeGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/NPrimeGraph.lean) · 24 public theorems · 2 definitions · 471 lines

This module defines and develops the basic theory of the $N$-prime graph $\Gamma_{\mathrm{N}}(X)$ of a group $X$ (introduced by E. Pacifici, Á. del Río, and M. Vergani, *J. London Math. Soc.* 2026), as a directed refinement of the Gruenberg–Kegel prime graph `Monoid.primeGraph X` (`PaperLib.GroupTheory.Order.Spectrum`) using `Digraph` (`PaperLib.Combinatorics.Digraph.Basic`).

**Main declarations**

- `Group.nPrimeGraph`, `Group.nPrimeGraph_def`, `Group.nPrimeGraph_adj_iff`: the $N$-prime digraph $\Gamma_{\mathrm{N}}(X)$ and its definitional and adjacency characterizations.
- `Group.nPrimeGraph_isLoopless`: $\Gamma_{\mathrm{N}}(X)$ is loopless for every group $X$.
- `Group.nPrimeGraph_adj_of_zpowers`, `Group.exists_zpowers_of_nPrimeGraph_adj`: characterization of arcs $q \to p$ via cyclic normalizers $y \in N_X(\langle u \rangle)$ with $\mathrm{orderOf}(u) = p$ and $\mathrm{orderOf}(y) = q$.
- `Group.nPrimeGraph_adj_of_injective`: functoriality of $\Gamma_{\mathrm{N}}$ along injective group homomorphisms.
- `Group.nPrimeGraph_adj_of_commute`, `Group.nPrimeGraph_adj_of_primeGraph_adj`, `Group.primeGraph_toDigraph_le_nPrimeGraph`: commuting elements of distinct prime orders and undirected edges of the Gruenberg–Kegel prime graph `Monoid.primeGraph X` induce directed arcs in $\Gamma_{\mathrm{N}}(X)$.
- `Group.primeGraph_adj_of_nPrimeGraph_adj_of_not_dvd`, `Group.primeGraph_adj_of_nPrimeGraph_adj_two`: partial converse showing that an arc $q \to p$ with $q \nmid p - 1$ (in particular $p = 2$) forces an undirected edge in `Monoid.primeGraph X`.
- `Group.nPrimeGraph_eq_loopless_top_of_isNilpotent`: in any nilpotent group $X$, $\Gamma_{\mathrm{N}}(X)$ is the complete loopless digraph.
- `MulEquiv.nPrimeGraphIso`, `MulEquiv.nPrimeGraphIso_def`, `MulEquiv.nPrimeGraphIso_apply`, `MulEquiv.nPrimeGraphIso_symm_apply`, `MulEquiv.nPrimeGraphIso_symm`, `MulEquiv.nPrimeGraphIso_refl`, `MulEquiv.nPrimeGraphIso_trans`: canonical digraph isomorphism induced by a group isomorphism $G \simeq_* H$.
- `Group.nPrimeGraph_perm_fin_three_adj_two_three`, `Group.not_nPrimeGraph_perm_fin_three_adj_three_two`, `Group.not_isSymmetric_nPrimeGraph_perm_fin_three`, `Group.primeGraph_toDigraph_lt_nPrimeGraph_perm_fin_three`, `Group.nPrimeGraph_multiplicative_zmod_six_adj_two_three`, `Group.nPrimeGraph_multiplicative_zmod_six_adj_three_two`: separation witnesses on $\mathrm{Sym}(3)$ (single arc $2 \to 3$ without $3 \to 2$, strictly finer than `Monoid.primeGraph`) and $\mathbb{Z}/6\mathbb{Z}$ (bidirected $2 \leftrightarrow 3$).

**Literature-linked results**

- *theorem, exact match* — Proves cyclic-subgroup normalizer characterizations of directed arcs, containment of the Gruenberg-Kegel prime graph, non-divisibility criteria for undirected edges, completeness on nilpotent groups, and asymmetry on S_3. (7 declarations; Pacifici, del Río & Vergani 2026)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; Gorenstein 2007, *Finite Groups*; [Pacifici, del Río & Vergani 2026](https://doi.org/10.1112/jlms.70584), *The N‐prime graph and the Subgroup Isomorphism Problem*


### Order Sequences, Order Domination, and Hall's Marriage Criterion

`PaperLib.GroupTheory.Order.OrderSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/OrderSequence.lean) · 19 public theorems · 4 definitions · 577 lines

This module develops the sorted element-order sequence $\mathrm{os}(G)$ of a finite group $G$, compares groups of equal order via weak domination ($\mathrm{os}(G) \ge \mathrm{os}(H)$ entrywise) and strong domination (existence of a bijection $f : G \to H$ with $\mathrm{ord}(f(g)) \mid \mathrm{ord}(g)$ for all $g \in G$), establishes divisibility-count obstructions and Hall's marriage equivalence for strong domination, proves unique commuting coprime-order factorization in arbitrary groups, and records explicit separation witnesses on $\mathbb{Z}/4\mathbb{Z}$ and $(\mathbb{Z}/2\mathbb{Z})^2$.

**Main declarations**

- **Order sequence of a finite group**:
- `Group.orderSequence`, `Group.orderSequence_def`, `Group.length_orderSequence`, `Group.pairwise_orderSequence`, `Group.count_orderSequence`, `Group.orderSequence_eq_iff_orderType_eq`, `MulEquiv.orderSequence_eq`.
- **Weak and strong domination**:
- `Group.osDominates`, `Group.osDominates_def`, `Group.osDominates_iff_getElem`, `Group.osDominates_refl`, `Group.osDominates_trans`, `Group.orderSequence_eq_of_osDominates_of_osDominates`.
- `Group.osStronglyDominates`, `Group.osStronglyDominates_def`, `Group.osStronglyDominates_refl`, `Group.osStronglyDominates_trans`.
- **Obstructions and Hall's marriage criterion**:
- `Group.osStronglyDominates.osDominates`, `Group.not_osStronglyDominates_of_not_osDominates`, `Group.not_osStronglyDominates_of_orderMultipleCount_lt`, `Group.osStronglyDominates_iff_hall`.
- **Coprime-order commuting factorization**:
- `Group.existsUnique_mul_of_orderOf_eq_mul_of_coprime`.
- **Concrete witnesses**:
- `Group.osStronglyDominates_zmod_four_prod_zmod_two`, `Group.not_osDominates_prod_zmod_two_zmod_four`.

**Literature-linked results**

- *theorem, close match* — Proves antisymmetry of weak order-sequence domination, divisibility-count obstructions, and Hall's marriage characterization of strong order domination. (6 declarations; Hall 1935; Amiri, Jafarian Amiri & Isaacs 2009)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Amiri, Jafarian Amiri & Isaacs 2009](https://doi.org/10.1080/00927870802502530), *Sums of Element Orders in Finite Groups*; [Herzog, Longobardi & Maj 2018](https://doi.org/10.1016/j.jpaa.2017.07.015), *An exact upper bound for sums of element orders in non-cyclic finite groups*; [Hall 1935](https://doi.org/10.1112/jlms/s1-10.37.26), *On Representatives of Subsets*


### Order Types, Exponent Types, Revolved Exponent Types, and Semidirect Counting

`PaperLib.GroupTheory.Order.OrderType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/OrderType.lean) · 58 public theorems · 6 definitions · 961 lines

Flags: 3 formalization caveats

This module develops quantitative element-order invariants in monoids and groups: the *order type* $o_G(n) = |\Omega_n(G)|$, the *exponent type* $e_G(n) = |S_n(G)|$, and the *revolved exponent type* $r_G(n) = \prod_{d \mid n} e_G(n / d)^{\mu(d)} \in \mathbb{Q}$. Using additive and multiplicative Möbius inversion, we prove that $o_G$ and $e_G$ determine each other on finite groups, establish multiplicativity and exponent-support vanishing of $r_G$, record solvability closure for semidirect and finite direct products, compute $e_G$ on cyclic, dihedral, and generalized quaternion groups, and prove fiberwise and finite-order-automorphism power formulas for semidirect products.

**Main declarations**

- **Order type and exponent type**: `Monoid.orderType`, `Monoid.orderType_def`, `Monoid.orderType_one`, `Group.orderType_zero_of_finite`, `MulEquiv.orderType_eq`, `Monoid.exponentType`, `Monoid.exponentType_def`, `Monoid.exponentType_zero`, `Monoid.exponentType_one`, `Group.exponentType_pos`, `MulEquiv.exponentType_eq`, `Monoid.exponentType_prod`, `Monoid.powSolSet_pi`, `Monoid.exponentType_pi`, `Monoid.exponentType_fun`, `Monoid.powSolSet_eq_powSolSet_gcd_of_forall_pow_eq_one`, `Monoid.exponentType_eq_gcd_of_forall_pow_eq_one`, `Monoid.exponentType_eq_gcd_exponent`, `Monoid.exponentType_eq_sum_divisors`, `Group.orderType_eq_sum_moebius_exponentType`, `Group.orderType_eq_iff_exponentType_eq`, `Group.exponentType_of_pow_prime_eq_one`, `Group.orderType_of_pow_prime_eq_one`.
- **Revolved exponent type**: `Monoid.revolvedExponentType`, `Monoid.revolvedExponentType_def`, `Monoid.revolvedExponentType_zero`, `Monoid.revolvedExponentType_one`, `MulEquiv.revolvedExponentType_eq`, `Group.revolvedExponentType_pos`, `Group.revolvedExponentType_prod`, `Group.exponentType_eq_prod_revolvedExponentType`, `Group.revolvedExponentType_mul_of_coprime`, `Group.revolvedExponentType_eq_one_of_not_dvd`.
- **Solvability and canonical groups**: `SemidirectProduct.isSolvable`, `Pi.isSolvable`, `Monoid.exponentType_multiplicative_zmod`, `DihedralGroup.exponentType_eq`, `QuaternionGroup.exponentType_eq`.
- **Semidirect product power and fiber formulas**: `SemidirectProduct.pow_right`, `SemidirectProduct.pow_eq_one_iff`, `SemidirectProduct.pow_of_mem_ker`, `SemidirectProduct.exponentType_eq_sum_fibers`, `SemidirectProduct.involutionAction`, `SemidirectProduct.involutionAction_def`, `SemidirectProduct.pow_involutionAction_even`, `SemidirectProduct.pow_involutionAction_odd`, `SemidirectProduct.signInvAction`, `SemidirectProduct.signInvAction_def`, `SemidirectProduct.exponentType_signInvAction`, `SemidirectProduct.orderThreeAction`, `SemidirectProduct.orderThreeAction_def`, `SemidirectProduct.pow_orderThreeAction_left_of_dvd`, `SemidirectProduct.pow_orderThreeAction_left_of_mod_eq_one`, `SemidirectProduct.pow_orderThreeAction_left_of_mod_eq_two`.
- **Witnesses**: `Group.orderType_witness_zmod_six_vs_dihedral_three`, `Group.orderType_witness_elemAbelian_three`, `Group.orderType_witness_quaternion_two_vs_dihedral_four`.

**Literature-linked results**

- *theorem, close match* — Proves additive and multiplicative Mobius inversion between order types, exponent types, and revolved exponent types, coprime multiplicativity, and closed-form formulas for dihedral, quaternion, and semidirect-product groups. (9 declarations; Hall 1936; Isaacs 2008)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Hall 1936](https://doi.org/10.1112/plms/s2-40.1.468), *On a Theorem of Frobenius*


### Prime-Power Order Sums, Element Orders, and Centralizer Divisibility in Symmetric Groups

`PaperLib.GroupTheory.Order.PermPrimeSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/PermPrimeSum.lean) · 11 public theorems · 1 definitions · 511 lines

Flags: 1 formalization caveat

This module defines the prime-power order sum `Nat.primePowSum` and establishes the element-order characterization and centralizer divisibility theorem for the finite symmetric groups `Equiv.Perm (Fin n)` (following Dalal, Mukherjee, and Patra, *Discrete Mathematics* 347 (2024), 113728):

1. **Prime-power order sum (`Nat.primePowSum`)**: the sum `∑ p ∈ m.primeFactors, p ^ m.factorization p`, boundary evaluations at `0`, `1`, primes, prime powers, and products of distinct prime powers, subadditivity `L(lcm a b) ≤ L(a) + L(b)`, and prime-divisor lower bounds.
2. **Element orders in `Equiv.Perm (Fin n)` (`Equiv.Perm.exists_orderOf_eq_iff_sum_primeFactors_pow_le`)**: a natural number `m` is realized as `orderOf σ` for some `σ : Equiv.Perm (Fin n)` iff `m = 1` or `0 < m ∧ L(m) ≤ n`.
3. **Centralizer divisibility (`Equiv.Perm.orderOf_dvd_of_commute_of_sub_one_le_sum_prime_pow`)**: if `w, v : Equiv.Perm (Fin n)` commute and `orderOf w = ∏ p ∈ T₁, p ^ α p` realizes a saturated prime-power sum `n - 1 ≤ ∑ p ∈ T₁, p ^ α p`, then `orderOf v ∣ orderOf w`.

**Main declarations**

- **Prime-power order sum**: `Nat.primePowSum`, `Nat.primePowSum_def`, `Nat.primePowSum_zero`, `Nat.primePowSum_one`, `Nat.primePowSum_prime_pow`, `Nat.primePowSum_prime`, `Nat.primePowSum_prod_prime_pow`, `Nat.primePowSum_lcm_le`, `Nat.minFac_le_primePowSum`, `Nat.prime_le_primePowSum_of_mem_primeFactors`.
- **Symmetric group orders and centralizer divisibility**: `Equiv.Perm.exists_orderOf_eq_iff_sum_primeFactors_pow_le`, `Equiv.Perm.orderOf_dvd_of_commute_of_sub_one_le_sum_prime_pow`.

**Literature-linked results**

- *theorem, exact match* — Proves the prime-power sum criterion for element orders in S_n and the Dalal-Mukherjee-Patra centralizer divisibility theorem when n - 1 &lt;= primePowSum(ord(g)). (3 declarations; Dalal, Mukherjee & Patra 2023; Miller 1987)

**Sources**: [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3), *Finite Permutation Groups*; [Dalal, Mukherjee & Patra 2023](https://doi.org/10.1016/j.disc.2023.113728), *On the super graphs and reduced super graphs of some finite groups*; [Miller 1987](https://doi.org/10.1080/00029890.1987.12000673), *The Maximum Order of an Element of a Finite Symmetric Group*


### Arithmetic $\pi$-Projections, Canonical $\pi$-Parts, and Commuting LCM Realization

`PaperLib.GroupTheory.Order.PiPart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/PiPart.lean) · 91 public theorems · 8 definitions · 902 lines

Flags: 4 formalization caveats

Arithmetic $\pi$-projections `Nat.piProj`, canonical power-based $(\pi', \pi)$-decompositions (`Monoid.piFreePart`, `Group.piPart`) in monoids and groups, the explicit subgroup witness `Group.commutingLcmElem` realizing $\mathrm{lcm}(\mathrm{ord}(x), \mathrm{ord}(y))$ for commuting finite-order elements, sharp extension bounds for `Monoid.exponent` on $(\mathbb{Z}/2\mathbb{Z}) \times (\mathbb{Z}/2\mathbb{Z})$ and $\mathbb{Z}/4\mathbb{Z}$, and an explicit $(\pi', \pi)$-decomposition and LCM calculation in $\mathbb{Z}/12\mathbb{Z}$.

**Main declarations**

- `Nat.piProj`: the $\pi$-projection $\prod_{p \in \mathcal{P}(n) \cap \pi} p^{v_p(n)}$.
- `Monoid.piFreeExponent`, `Monoid.piFreePart`: Euler-totient exponent and $\pi'$-part.
- `Group.piPart`: canonical $\pi$-part $(x_{\pi'})^{-1} x$ and `TauCeti.pPart` bridge.
- `Group.commutingLcmElem`: witness $x_\pi y_{\pi'}$ of least-common-multiple order.
- `Subgroup.exponentExists_iff_normal_and_quotient`, `Subgroup.lcm_exponent_normal_quotient_dvd`, `Subgroup.exponent_dvd_mul_normal_quotient`, `Subgroup.exponent_eq_mul_of_coprime`.
- `zmodTwoProdFstSubgroup`, `zmodFourTwoSubgroup`, `zmodTwelveGen`: concrete witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes existence, uniqueness, and commutativity of canonical (pi', pi)-decompositions, realization of lcm(ord(x), ord(y)) for commuting elements, and sharp normal-extension bounds for Monoid.exponent. (10 declarations; Gorenstein 2007; Isaacs 2008; Rotman 1995)

**Sources**: Gorenstein 2007, *Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*


### Prime Graph Complements, Section Monotonicity, and Mixed-Characteristic Semidirect Products

`PaperLib.GroupTheory.Order.PrimeComplement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/PrimeComplement.lean) · 40 public theorems · 7 definitions · 955 lines

This module develops the complement $\overline{\Gamma}(M)$ (`Monoid.primeGraphCompl`) of the Gruenberg–Kegel prime graph $\Gamma(M)$ (`Monoid.primeGraph`), its functoriality under isomorphisms and group sections (subgroups and torsion quotients), isolation of prime vertices in direct products, and element-order / prime-graph-complement characterizations for semidirect products of mixed-characteristic $p$-groups acting coordinatewise.

**Main declarations**

- `Monoid.primeGraphCompl`: the complement $\overline{\Gamma}(M) \coloneqq \Gamma(M)^c$ of the Gruenberg–Kegel prime graph on `Monoid.primeSpectrum M`, where distinct primes $p, q \in \pi(M)$ are adjacent if and only if $p q \notin \omega(M)$.
- `MulEquiv.primeGraphComplIso`: canonical graph isomorphism $\overline{\Gamma}(M_1) \simeq_g \overline{\Gamma}(M_2)$ induced by a monoid isomorphism $M_1 \simeq_* M_2$.
- `Monoid.primeGraphCompl_adj_of_injective`, `Group.primeGraphCompl_adj_subgroup`, `Group.primeSpectrum_quotient_subset`, `Group.primeGraphCompl_adj_of_surjective`, `Group.primeGraphCompl_adj_quotient`, `Group.primeGraphCompl_adj_section`: section monotonicity showing that edges of $\overline{\Gamma}(G)$ restricted to the prime spectrum of any subgroup, torsion quotient, or finite section $H \cong K / N$ persist in $\overline{\Gamma}(H)$.
- `Monoid.primeGraphCompl_not_adj_prod_of_mem`, `Monoid.primeGraphCompl_prod_adj_iff_of_notMem_left`, `Monoid.primeGraphCompl_prod_isolated_of_primeSpectrum_subset`: direct-product non-adjacency of cross-factor primes, preservation of edges off the left spectrum, and isolation of vertices when $\pi(M_1) \subseteq \pi(M_2)$.
- `MulAut.piHom`: coordinatewise automorphism action $G \to_* \mathrm{Aut}(\prod_i V_i)$ induced by a family of actions $G \to_* \mathrm{Aut}(V_i)$.
- `Group.orderOf_mul_mem_orderSpectrum_semidirectProduct_iff`: single-factor mixed-order criterion for $r q \in \omega(N \rtimes_\varphi G)$ when $N$ is an abelian $r$-group and $q \neq r$ is prime, via fixed points of order-$q$ elements of $G$.
- `Group.primeSpectrum_semidirectProduct_pi`, `Group.primeGraphCompl_semidirectProduct_pi`, `Group.primeGraphCompl_semidirectProduct_pi_of_nonempty`: prime spectrum preservation and factor-by-factor characterization of adjacency in $\overline{\Gamma}\bigl((\prod_{r \in R} V_r) \rtimes G\bigr)$.
- `Group.mul_mem_orderSpectrum_semidirectProduct_prod_right_iff`, `Group.primeGraphCompl_semidirectProduct_prod_right`: independence of internal $\pi(H)$-edges in $\overline{\Gamma}\bigl((\prod_i V_i) \rtimes (H \times K)\bigr)$ from a coprime direct factor $K$ and from $p_i$-factors with $p_i \notin \pi(H)$.
- `primeGraphCompl_perm_fin_three_eq_top`, `primeGraphCompl_multiplicative_zmod_six_eq_bot`, `primeGraphCompl_prod_zmod_two_perm_fin_three_eq_bot`: concrete `[Nontrivial]` witnesses on $\mathrm{Sym}(3)$, $\mathbb{Z}/6\mathbb{Z}$, and $(\mathbb{Z}/2\mathbb{Z}) \times \mathrm{Sym}(3)$.

**Literature-linked results**

- *theorem, close match* — Proves monotonicity of prime-graph non-adjacency across subgroups, torsion quotients, and sections, vertex isolation in direct products, and prime-graph-complement structure for mixed-characteristic semidirect products. (7 declarations; Williams 1981; Lucido 1999)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; Gorenstein 2007, *Finite Groups*; [Williams 1981](https://doi.org/10.1016/0021-8693(81)90218-0), *Prime graph components of finite groups*; [Lucido 1999](https://doi.org/10.1515/jgth.1999.011), *The diameter of the prime graph of a finite group*


### Element-Order Spectra, Nilpotent Coprime Commutativity, and the Gruenberg–Kegel Prime Graph

`PaperLib.GroupTheory.Order.Spectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/Spectrum.lean) · 56 public theorems · 4 definitions · 847 lines

This module develops the arithmetic and graph-theoretic invariants of finite-order elements in monoids and groups: the order spectrum $\omega(M)$ (`Monoid.orderSpectrum`), the prime spectrum $\pi(M)$ (`Monoid.primeSpectrum`), and the Gruenberg–Kegel prime graph $\Gamma(M)$ (`Monoid.primeGraph`), together with coprime-order commutativity in arbitrary nilpotent groups, central-prime connectedness of $\Gamma(G)$, and explicit separation witnesses on $\mathrm{Sym}(3)$ and $\mathbb{Z}/6\mathbb{Z}$.

**Main declarations**

- `Monoid.orderSpectrum`: the set $\omega(M) \subseteq \mathbb{N}$ of positive element orders realized by finite-order elements of a monoid $M$.
- `Monoid.primeSpectrum`: the set $\pi(M) \subseteq \mathbb{N}$ of prime element orders of $M$.
- `Monoid.primeGraph`: the Gruenberg–Kegel simple graph $\Gamma(M)$ on $\pi(M)$ with $p \sim q$ whenever $p \neq q$ and $p q \in \omega(M)$.
- `Monoid.orderSpectrum_eq_singleton_one_tfae`, `Group.orderSpectrum_eq_singleton_one_tfae`: three-way and four-way equivalences characterizing the absence of nontrivial finite-order elements and torsion-freeness.
- `Monoid.orderSpectrum_prod`, `Monoid.primeSpectrum_prod`: least-common-multiple and union formulas for spectra of direct products $M_1 \times M_2$.
- `Commute.of_coprime_orderOf_of_isNilpotent`: elements of coprime `orderOf` in any nilpotent group (not assumed finite) commute.
- `Group.mul_mem_orderSpectrum_of_coprime_of_isNilpotent`: coprime orders in $\omega(G)$ multiply within $\omega(G)$ for any nilpotent group $G$.
- `MulEquiv.primeGraphIso`: canonical graph isomorphism $\Gamma(M_1) \simeq_g \Gamma(M_2)$ induced by a monoid isomorphism $M_1 \simeq_* M_2$.
- `Group.primeGraph_eq_top_of_isNilpotent`, `CommGroup.primeGraph_eq_top`: completeness of $\Gamma(G)$ for nilpotent and commutative groups.
- `Group.connected_primeGraph_of_primeSpectrum_center_nonempty`, `Group.connected_primeGraph_of_center_nontrivial`: connectedness (with walk diameter at most $2$) of $\Gamma(G)$ whenever $Z(G)$ realizes a prime order or $G$ is finite with nontrivial center.
- `primeGraph_perm_fin_three_eq_bot`, `primeGraph_multiplicative_zmod_six_eq_top`: concrete separation witnesses on $\mathrm{Sym}(3)$ and $\mathbb{Z}/6\mathbb{Z}$ sharing prime spectrum $\{2, 3\}$ with edgeless disconnected vs. complete connected prime graphs.

**Literature-linked results**

- *theorem, exact match* — Proves Cauchy prime-divisor characterization of pi(G), coprime-order commutativity and completeness of Gamma(G) for nilpotent groups, and connectedness with diameter &lt;= 2 when Z(G) is nontrivial. (7 declarations; Williams 1981; Lucido 1999; Isaacs 2008)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; Gorenstein 2007, *Finite Groups*; [Williams 1981](https://doi.org/10.1016/0021-8693(81)90218-0), *Prime graph components of finite groups*; [Lucido 1999](https://doi.org/10.1515/jgth.1999.011), *The diameter of the prime graph of a finite group*


### Universal Vertices, Connectedness, and Diameter of Reduced Order-Super-Commuting Graphs on Sym(n)

`PaperLib.GroupTheory.Order.SymmSuperCommuting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/SymmSuperCommuting.lean) · 8 public theorems · 2 definitions · 772 lines

This module characterizes the universal (dominant) vertices, connectedness, extended diameter bound `≤ 3`, and exact diameter `3` for the order-super-commuting graph `Group.orderSuperCommutingGraph (Equiv.Perm (Fin n))` and its reduced graph `Group.reducedOrderSuperCommutingGraph (Equiv.Perm (Fin n))` (Dalal, Mukherjee, and Patra, *Discrete Mathematics* 347 (2024), 113728):

1. **Universal vertices (`Equiv.Perm.isUniversal_orderSuperCommutingGraph_iff`)**: for `n ≥ 3`, the identity permutation `1` is the unique universal vertex (proved via Bertrand's postulate modulo `4` in doubling intervals), whereas at `n = 2` every element is universal.
2. **Connectedness and universal diameter bound (`Equiv.Perm.connected_reducedOrderSuperCommutingGraph_iff`, `Equiv.Perm.ediam_reducedOrderSuperCommutingGraph_le_three`)**: for `n ≥ 4`, the reduced graph is connected if and only if neither `n` nor `n - 1` is prime, in which case its extended and natural-number diameters are at most `3`.
3. **Exact diameter `3` (`Equiv.Perm.diam_reducedOrderSuperCommutingGraph_eq_three_iff`)**: for `n ≥ 4` with `n` and `n - 1` composite, exact arithmetic characterization of diameter `3` via disjoint prime-power partitions, together with the concrete realization on `Fin 9`.

**Main declarations**

- **Universal vertices**: `Equiv.Perm.isUniversal_orderSuperCommutingGraph_iff`, `Equiv.Perm.universalVerts_orderSuperCommutingGraph`, `Equiv.Perm.universalVerts_orderSuperCommutingGraph_two`.
- **Connectedness and diameter `≤ 3`**: `Equiv.Perm.connected_reducedOrderSuperCommutingGraph_iff`, `Equiv.Perm.ediam_reducedOrderSuperCommutingGraph_le_three`, `Equiv.Perm.diam_reducedOrderSuperCommutingGraph_le_three`.
- **Exact diameter `3` criterion and witness**: `Equiv.Perm.diam_reducedOrderSuperCommutingGraph_eq_three_iff`, `Equiv.Perm.diam_reducedOrderSuperCommutingGraph_nine`.

**Literature-linked results**

- *theorem, exact match* — Proves the Dalal-Mukherjee-Patra characterization of universal vertices of the order-super-commuting graph on S_n and connectedness with sharp diameter 3 for the reduced order-super-commuting graph. (7 declarations; Dalal, Mukherjee & Patra 2023; Iranmanesh & Jafarzadeh 2008)

**Sources**: [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3), *Finite Permutation Groups*; [Dalal, Mukherjee & Patra 2023](https://doi.org/10.1016/j.disc.2023.113728), *On the super graphs and reduced super graphs of some finite groups*; [Iranmanesh & Jafarzadeh 2008](https://doi.org/10.1142/s0219498808002710), *On the commuting graph associated with the symmetric and alternating groups*


### Automorphism Group and Prime Spectrum of Alternating Groups ($n \ge 7$)

`PaperLib.GroupTheory.Order.TSolvable.AlternatingAut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/TSolvable/AlternatingAut.lean) · 5 public theorems · 2 definitions · 1,153 lines

For a finite type $\alpha$, conjugation in $\mathrm{Sym}(\alpha)$ preserves $A_\alpha$ and induces a group homomorphism `alternatingGroup.conjPermHom : Equiv.Perm α →* MulAut (alternatingGroup α)`. This module establishes:

1. **Injectivity and isomorphism for $A_n$**: `alternatingGroup.conjPermHom` is injective when `4 ≤ Nat.card α` (`alternatingGroup.conjPermHom_injective`) and an isomorphism `alternatingGroup.mulAutEquivPerm` for `Fin n` with `7 ≤ n`.
2. **Prime spectra of $A_n$, $S_n$, and $\mathrm{Aut}(A_n)$**: `alternatingGroup.primeSpectrum_eq_primeSpectrum_perm` for `4 ≤ n` and `alternatingGroup.primeSpectrum_eq_primeSpectrum_mulAut` for `7 ≤ n`.

**Main declarations**

- `alternatingGroup.conjPermHom`
- `alternatingGroup.conjPermHom_injective`
- `alternatingGroup.mulAutEquivPerm`
- `alternatingGroup.primeSpectrum_eq_primeSpectrum_perm`
- `alternatingGroup.primeSpectrum_eq_primeSpectrum_mulAut`

**Literature-linked results**

- *theorem, exact match* — Proves Aut(A_n) ~=* S_n for n >= 7 and equality of prime spectra pi(A_n) = pi(S_n) = pi(Aut(A_n)). (4 declarations; Rotman 1995; Williams 1981)

**Sources**: [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3), *Finite Permutation Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Williams 1981](https://doi.org/10.1016/0021-8693(81)90218-0), *Prime graph components of finite groups*


### Burnside's Unique-Subgroup-of-Order-$p$ Theorem and Coprime Actions

`PaperLib.GroupTheory.Order.TSolvable.BurnsidePGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/TSolvable/BurnsidePGroup.lean) · 8 public theorems · 0 definitions · 1,268 lines

This module establishes Burnside's classification of finite $p$-groups without a subgroup isomorphic to $C_p \times C_p$ and the resulting fixed-point-free coprime action obstruction:

1. **Burnside's odd-prime theorem** (`IsPGroup.isCyclic_of_odd_of_no_elemAbelian_sq`): every finite $p$-group ($p$ an odd prime) with no subgroup isomorphic to $C_p \times C_p$ is cyclic.
2. **Burnside's $p = 2$ theorem** (`IsPGroup.isCyclic_or_quaternion_of_two_of_no_elemAbelian_sq`): every finite $2$-group with no subgroup isomorphic to $C_2 \times C_2$ is either cyclic or generalized quaternion $Q_{2^k}$ ($k \ge 1$).
3. **Frobenius criterion and coprime actions**: every finite $p$-group without a $C_p \times C_p$ subgroup satisfies `Group.SatisfiesFrobeniusCriterion` (`IsPGroup.satisfiesFrobeniusCriterion_of_no_elemAbelian_sq`); in particular, any finite $r$-group acting fixed-point-freely by automorphisms on a nontrivial finite $q$-group ($r \neq q$) satisfies `Group.SatisfiesFrobeniusCriterion` (`IsPGroup.satisfiesFrobeniusCriterion_of_fixedPointFree_act`).

**Main declarations**

- `IsPGroup.isCyclic_of_odd_of_no_elemAbelian_sq`
- `IsPGroup.isCyclic_or_quaternion_of_two_of_no_elemAbelian_sq`
- `IsPGroup.satisfiesFrobeniusCriterion_of_no_elemAbelian_sq`
- `IsPGroup.satisfiesFrobeniusCriterion_of_fixedPointFree_act`
- `IsPGroup.existsUnique_subgroup_card_eq_prime_iff`
- `IsPGroup.not_existsUnique_subgroup_card_eq_prime_multiplicative_zmod_one`
- `IsPGroup.existsUnique_subgroup_card_eq_two_quaternion_two`
- `IsPGroup.not_existsUnique_subgroup_card_eq_three_zmod_three_prod`

**Literature-linked results**

- *theorem, exact match* — Proves Burnside's classification of finite p-groups without C_p x C_p subgroups as cyclic or generalized quaternion, uniqueness of order-p subgroups, and the Frobenius criterion under fixed-point-free coprime actions. (5 declarations; Gorenstein 2007; Robinson 1996; Manz & Wolf 1993)

**Sources**: Gorenstein 2007, *Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Manz & Wolf 1993](https://doi.org/10.1017/cbo9780511525971), *Representations of Solvable Groups*


### $T$-Solvable Groups and the Frobenius Criterion

`PaperLib.GroupTheory.Order.TSolvable.Core` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Order/TSolvable/Core.lean) · 35 public theorems · 3 definitions · 1,070 lines

This module develops two foundational (under standard Lean axioms) notions for finite groups and their prime graph complements:

1. **$T$-solvable and strictly $T$-solvable groups** (`Group.IsTSolvable`, `Group.IsStrictlyTSolvable`): groups admitting a composition series whose nonabelian step factors are all isomorphic to a fixed group $T$, with isomorphism invariance, Jordan–Hölder single-series characterization, closure under normal extensions, direct products, and semidirect products, and section monotonicity on prime spectra and prime graph complements.
2. **The Frobenius criterion** (`Group.SatisfiesFrobeniusCriterion`): groups that are cyclic, finite dihedral (`DihedralGroup n`, $n \ge 2$), or finite generalized quaternion (`QuaternionGroup n`, $n \ge 2$), together with isomorphism invariance and closure under subgroups (`Group.SatisfiesFrobeniusCriterion.subgroup`) and quotients (`Group.SatisfiesFrobeniusCriterion.of_surjective`).

**Main declarations**

- `Group.IsTSolvable`, `Group.isTSolvable_def`, `Group.isTSolvable_iff`, `Group.isTSolvable_iff_exists_compositionSeries`, `Group.IsStrictlyTSolvable`, `Group.isStrictlyTSolvable_def`, `Group.isStrictlyTSolvable_iff`, `MulEquiv.isTSolvable_iff`, `MulEquiv.isStrictlyTSolvable_iff`, `Group.IsTSolvable.of_isSolvable`, `Group.IsTSolvable.of_self`, `Group.IsStrictlyTSolvable.of_self`, `Group.isStrictlyTSolvable_iff_not_isSolvable_of_isTSolvable`, `Group.isTSolvable_iff_normal_and_quotient`, `Group.isStrictlyTSolvable_of_normal_or_quotient`, `Group.isTSolvable_prod_iff`, `Group.isStrictlyTSolvable_prod_iff`, `Group.isTSolvable_semidirectProduct_iff`, `Group.isStrictlyTSolvable_semidirectProduct_of_right`, `Group.IsStrictlyTSolvable.exists_section_mulEquiv`, `Group.IsStrictlyTSolvable.primeSpectrum_subset`, `Group.IsStrictlyTSolvable.primeGraphCompl_adj`.
- `Group.SatisfiesFrobeniusCriterion`, `Group.satisfiesFrobeniusCriterion_def`, `Group.satisfiesFrobeniusCriterion_iff`, `MulEquiv.satisfiesFrobeniusCriterion_iff`, `Group.satisfiesFrobeniusCriterion_of_isCyclic`, `Group.satisfiesFrobeniusCriterion_dihedralGroup`, `Group.satisfiesFrobeniusCriterion_quaternionGroup`, `Group.satisfiesFrobeniusCriterion_kleinFour`, `Group.SatisfiesFrobeniusCriterion.subgroup`, `Group.SatisfiesFrobeniusCriterion.of_surjective`.
- Concrete `[Nontrivial]` witnesses on `DihedralGroup 3`, `alternatingGroup (Fin 5)`, `Multiplicative (ZMod 2) × alternatingGroup (Fin 5)`, `DihedralGroup 2`, `QuaternionGroup 2`, and `Multiplicative (ZMod 3) × Multiplicative (ZMod 3)`.

**Literature-linked results**

- *theorem, close match* — Proves Jordan-Holder and extension closure for T-solvable groups, section realization and prime-graph-complement descent, and the Frobenius criterion for cyclic, dihedral, and quaternion groups. (7 declarations; Isaacs 2008; Williams 1981; Robinson 1996)

**Sources**: Gorenstein 2007, *Finite Groups*; [Manz & Wolf 1993](https://doi.org/10.1017/cbo9780511525971), *Representations of Solvable Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Williams 1981](https://doi.org/10.1016/0021-8693(81)90218-0), *Prime graph components of finite groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


