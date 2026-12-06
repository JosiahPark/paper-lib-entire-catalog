# Centralizer

Area `PaperLib.GroupTheory.Centralizer` of DeepMind's PaperLib: 10 modules, 163 public theorems, 26 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Counting` | 8 | Centralizer Counting Formulas: Frobenius Quotients, Semidirect, Dihedral, and Quaternion |
| `Extraspecial` | 9 | Extraspecial Centralizers and Itô–Ishikawa $(p, 1)$ Reduction |
| `Invariant` | 91 | Centralizer Invariants, Central-Quotient Finiteness, and CA Criteria |
| `Isoclinism` | 17 | Group Isoclinism, Hall's Normalization, and Extraspecial Symplectic Realization |
| `MetacyclicQuotient` | 2 | Elementary Abelian $C_2^4$ and Metacyclic $D_3$ Central Quotients |
| `PrimeQuotient` | 5 | Central Quotients of Orders $p q$, $p^3$, $12$, and $A_4$ |
| `SmallCount` | 21 | Small Centralizer Counts: Universal CA-Rigidity ($n \le 9$) and Classification for $n \le 5$ |
| `SmallCountEight` | 1 | Small Centralizer Counts: Central-Quotient Order Restriction for $n = 8$ |
| `SmallCountNine` | 3 | Small Centralizer Counts: Classification for $n = 9$ and $\mathrm{Aff}_1(\mathbb{F}_7)$ |
| `SmallCountSix` | 6 | Small Centralizer Counts: Classification for $n \in \{6, 7\}$ and Affine Frobenius Groups |

### Centralizer Counting Formulas: Frobenius Quotients, Semidirect, Dihedral, and Quaternion

`PaperLib.GroupTheory.Centralizer.Counting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Centralizer/Counting.lean) · 8 public theorems · 0 definitions · 931 lines

Explicit centralizer counting formulas for finite and infinite groups:

1. **Isaacs's Lemma 12.12, Frobenius central quotients, and prime-index abelian normals**: if $K \trianglelefteq G$ is abelian with cyclic quotient $G / K$, then $|K| = |G'| \cdot |K \cap Z(G)|$; Frobenius central quotients $G / Z(G) = (K / Z(G)) \rtimes (H / Z(G))$ with $K, H$ abelian satisfy $|\mathrm{Cent}(G)| = |G'| + 2$; and any group (possibly infinite) having an abelian normal subgroup $K \trianglelefteq G$ of prime index $p$ with $Z(G) < K$, finite $K / Z(G)$, and $C_G(x) \cap K = Z(G)$ for $x \in G \setminus K$ is a $([K : Z(G)] + 2)$-centralizer CA-group.
2. **Prime-square, semidirect cyclic-by-prime, dihedral, and generalized quaternion counts**: central quotients of order $p^2$ ($p$ prime) yield $(p + 2)$-centralizer CA-groups; non-abelian central quotients $C_n \rtimes_\theta C_p$ ($p$ prime) and dihedral central quotients $D_{2n}$ yield $(n + 2)$-centralizer CA-groups; and `QuaternionGroup (n - 2)` realizes an $n$-centralizer CA-group for every $n \ge 4$.

**Main declarations**

- `Subgroup.natCard_eq_natCard_commutator_mul_inf_center`, `Group.hasCentralizerCount_commutator_add_two_of_frobenius_quotient_center`, `Group.isCAGroup_and_hasCentralizerCount_of_abelian_normal_prime_index`: Isaacs's Lemma 12.12, Frobenius central quotients, and prime-index abelian normal counting.
- `Group.isCAGroup_and_hasCentralizerCount_of_natCard_quotient_center_eq_prime_sq`, `Group.isCAGroup_and_hasCentralizerCount_of_quotient_center_semidirect_cyclic_prime`, `Group.isCAGroup_and_hasCentralizerCount_of_quotient_center_semidirect`, `Group.isCAGroup_and_hasCentralizerCount_of_quotient_center_dihedral`, `QuaternionGroup.isCAGroup_and_hasCentralizerCount`: prime-square, semidirect, dihedral, and generalized quaternion centralizer counts.

**Literature-linked results**

- *theorem, close match* — Isaacs's identity |K| = |G'| · |K ∩ Z(G)| and exact centralizer counts |Cent(G)| for Frobenius, p², semidirect, dihedral, and generalized quaternion central quotients. (7 declarations; Belcastro & Sherman 1994; Isaacs 2008)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; Gorenstein 2007, *Finite Groups*; [Belcastro & Sherman 1994](https://doi.org/10.1080/0025570x.1994.11996252), *Counting Centralizers in Finite Groups*


### Extraspecial Centralizers and Itô–Ishikawa $(p, 1)$ Reduction

`PaperLib.GroupTheory.Centralizer.Extraspecial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Centralizer/Extraspecial.lean) · 9 public theorems · 0 definitions · 719 lines

Centralizer structure of extraspecial $p$-groups and Itô's $(p, 1)$ Sylow reduction / Ishikawa's extraspecial isoclinism theorem for finite groups of prime conjugate type $(p, 1)$:

1. **Extraspecial $p$-group centralizers**: every non-central element of an extraspecial $p$-group $E$ has centralizer index $p$, so $E$ is an F-group (and has conjugate type $(p, 1)$ when finite); when $|E| = p^{2m+1}$, $|\mathrm{Cent}(E)| = 1 + (p^{2m} - 1) / (p - 1)$ (equal to $2^{2m}$ for $p = 2$), and $E$ is not a CA-group for $m > 1$.
2. **Itô's $(p, 1)$ reduction and Ishikawa's theorem**: in any finite group $G$ of prime conjugate type $(p, 1)$, every Sylow $p$-subgroup satisfies $P Z(G) = G$, and $G$ is isoclinic to a finite extraspecial $p$-group $E$.

**Main declarations**

- `IsExtraspecialPGroup.index_centralizer_eq_prime`, `IsExtraspecialPGroup.hasConjugateType`, `IsExtraspecialPGroup.isFGroup`, `IsExtraspecialPGroup.hasCentralizerCount`, `IsExtraspecialPGroup.hasCentralizerCount_two`, `IsExtraspecialPGroup.not_isCAGroup_of_one_lt`.
- `Group.sylow_sup_center_eq_top_of_hasConjugateType_prime`, `Group.exists_sylow_sup_center_eq_top_of_hasConjugateType_prime`, `Group.exists_isExtraspecialPGroup_isIsoclinic_of_hasConjugateType_prime`.

**Literature-linked results**

- *theorem, close match* — Centralizer index p and centralizer count 1 + (p^{2m}-1)/(p-1) on extraspecial p-groups, plus Itô–Hall isoclinism of prime conjugate-type (p, 1) groups to extraspecial p-groups. (7 declarations; Itô 1953; Hall 1940; Huppert 1967)

**Sources**: [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; Gorenstein 2007, *Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Itô 1953](https://doi.org/10.1017/s0027763000016937), *On Finite Groups with Given Conjugate Types I*; [Hall 1940](https://doi.org/10.1515/crll.1940.182.130), *The classification of prime-power groups*


### Centralizer Invariants, Central-Quotient Finiteness, and CA Criteria

`PaperLib.GroupTheory.Centralizer.Invariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Centralizer/Invariant.lean) · 91 public theorems · 18 definitions · 1,358 lines

Flags: 1 formalization caveat

Centralizer invariants under Hall's isoclinism, Neumann's central-quotient finiteness theorem, subgroup centralizer bounds and CA criteria, and concrete witnesses on `QuaternionGroup 2` ($Q_8$).

**Main declarations**

- `Group.centSet`, `Group.centSetIn`, `Group.nonabelianCentSet`, `Group.HasCentralizerCount`, `Group.HasNonabelianCentralizerCount`, `Group.IsCAGroup`, `Group.conjClassSizes`, `Group.IsIGroup`, `Group.HasConjugateType`, `Group.zSetoid`, `Group.ZClasses`, `Group.nonCommutingCardSet`, `Group.omegaENat`, `Group.omega`.
- `Group.Isoclinism.centSetOrderIso`, `Group.IsIsoclinic.nonCommutingCardSet_eq`, `Group.IsIsoclinic.omegaENat_eq`, `Group.IsIsoclinic.omega_eq`, `Group.IsIsoclinic.nonempty_zClasses_equiv`, `Group.IsIsoclinic.nonempty_centSet_equiv`, `Group.IsIsoclinic.encard_centSet_eq`, `Group.IsIsoclinic.hasCentralizerCount_iff`, `Group.IsIsoclinic.hasNonabelianCentralizerCount_iff`, `Group.IsIsoclinic.isCAGroup_iff`, `Group.IsIsoclinic.isFGroup_iff`, `Group.IsIsoclinic.conjClassSizes_eq`, `Group.IsIsoclinic.isIGroup_of_finite`.
- `Group.finite_quotient_center_of_finite_centSet`, `Group.exists_finite_isIsoclinic_of_finite_centSet`, `Group.encard_centSet_add_one_le_centSetIn`, `Group.add_one_le_omegaENat_of_orderOf_prime`, `Group.add_two_le_encard_centSet_of_orderOf_prime`,
- `Group.isCAGroup_iff_forall_nonabelian_center_eq`, `Group.quotientCenterMulEquivOfIsCAGroup`, `Group.isIsoclinic_quotient_center_of_center_commutator_eq_bot`.
- `QuaternionGroup.hasCentralizerCount_two`, `QuaternionGroup.hasConjugateType_two`, `QuaternionGroup.isIGroup_two`, `QuaternionGroup.not_isIGroup_two_prod_int`.

**Literature-linked results**

- *theorem, close match* — Element centralizer lattice subsets, CA-groups, Itô conjugate-type classes, non-commuting clique size ω(G), and centralizer order isomorphism under Hall isoclinism. (13 declarations; Hall 1940; Itô 1953; Belcastro & Sherman 1994)
- *theorem, close match* — Finiteness of G/Z(G) and finite isoclinic representative when Cent(G) is finite, prime-order centralizer lower bounds, and CA-group characterizations. (6 declarations; Hall 1940; Itô 1953; Belcastro & Sherman 1994)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Hall 1940](https://doi.org/10.1515/crll.1940.182.130), *The classification of prime-power groups*; [Itô 1953](https://doi.org/10.1017/s0027763000016937), *On Finite Groups with Given Conjugate Types I*; [Belcastro & Sherman 1994](https://doi.org/10.1080/0025570x.1994.11996252), *Counting Centralizers in Finite Groups*


### Group Isoclinism, Hall's Normalization, and Extraspecial Symplectic Realization

`PaperLib.GroupTheory.Centralizer.Isoclinism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Centralizer/Isoclinism.lean) · 17 public theorems · 1 definitions · 827 lines

Building on Philip Hall's `Group.Isoclinism` and `Group.IsIsoclinic` from `PaperLib.GroupTheory.Nilpotent.Isoclinism`, this module develops additional equivalence API, structural criteria (central supplements, commutator-disjoint quotients, abelian direct products), Hall's central-commutator normalization theorem `Z(H) ≤ [H, H]` via free abelianization splitting, symplectic isoclinism of same-order finite extraspecial $p$-groups, and concrete witnesses.

**Main declarations**

- `Group.Isoclinism.apply_centralCommutator`, `Group.Isoclinism.symm_symm`, `Group.Isoclinism.refl_symm`, `Group.Isoclinism.refl_trans`, `Group.Isoclinism.trans_refl`, `Group.IsIsoclinic.congr_left`, `Group.IsIsoclinic.congr_right`, `Group.IsIsoclinic.isMulCommutative_iff`: supplementary isoclinism API and commutativity invariance.
- `Group.isIsoclinic_of_sup_center_eq_top`, `Group.isIsoclinic_quotient_of_disjoint_commutator`, `Group.isIsoclinic_prod_right`, `Group.isIsoclinic_prod_left`: subgroup, quotient, and direct-product criteria for isoclinism.
- `Group.exists_isIsoclinic_center_le_commutator`: **Hall's central-commutator normalization**, showing every group is isoclinic to a group $H$ with $Z(H) \le [H, H]$.
- `IsExtraspecialPGroup.isIsoclinic_of_natCard_eq`: **symplectic isoclinism of extraspecial $p$-groups**, showing any two finite extraspecial $p$-groups of the same order are isoclinic.
- `DihedralGroup.isIsoclinic_four_quaternionGroup_two`, `QuaternionGroup.isIsoclinic_two_prod_int`, `Equiv.Perm.not_isIsoclinic_fin_three_zmod_six`: concrete positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Hall's stem-group normalization theorem, isoclinism of finite extraspecial p-groups of equal order, and isoclinism of D₄ with Q₈. (7 declarations; Hall 1940; Huppert 1967)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Hall 1940](https://doi.org/10.1515/crll.1940.182.130), *The classification of prime-power groups*


### Elementary Abelian $C_2^4$ and Metacyclic $D_3$ Central Quotients

`PaperLib.GroupTheory.Centralizer.MetacyclicQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Centralizer/MetacyclicQuotient.lean) · 2 public theorems · 0 definitions · 566 lines

Structural, commutator-order, and isoclinism theorems for $6$-centralizer groups with central quotient $C_2^4$ and for groups whose central quotient is isomorphic to $S_3 \cong D_3$:

1. **Elementary abelian $C_2^4$ central quotient**: if $G / Z(G) \cong (\mathbb{Z} / 2\mathbb{Z})^4$ and $G$ is $6$-centralizer, then $|G'| = 4$ (`Group.natCard_commutator_eq_four_of_quotient_center_fin_four_zmod_two`).
2. **$S_3$ ($D_3$) isoclinism**: every group $G$ with $G / Z(G) \cong D_3$ is isoclinic to $D_3$ (`Group.isIsoclinic_dihedralGroup_three_of_quotient_center_dihedralGroup_three`).

**Main declarations**

- `Group.natCard_commutator_eq_four_of_quotient_center_fin_four_zmod_two`: $|G'| = 4$ when $G / Z(G) \cong (\mathbb{Z} / 2\mathbb{Z})^4$ and $|\mathrm{Cent}(G)| = 6$.
- `Group.isIsoclinic_dihedralGroup_three_of_quotient_center_dihedralGroup_three`: isoclinism with $D_3$ for any group with central quotient $D_3$.

**Literature-linked results**

- *theorem, close match* — Derived-subgroup order 4 for 6-centralizer groups with G/Z(G) ≅ (ℤ/2ℤ)⁴ and Hall isoclinism with D₃ when G/Z(G) ≅ D₃. (2 declarations; Belcastro & Sherman 1994; Hall 1940)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Belcastro & Sherman 1994](https://doi.org/10.1080/0025570x.1994.11996252), *Counting Centralizers in Finite Groups*; [Hall 1940](https://doi.org/10.1515/crll.1940.182.130), *The classification of prime-power groups*


### Central Quotients of Orders $p q$, $p^3$, $12$, and $A_4$

`PaperLib.GroupTheory.Centralizer.PrimeQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Centralizer/PrimeQuotient.lean) · 5 public theorems · 1 definitions · 968 lines

Structural, centralizer-counting, and commutator-order theorems for groups whose central quotient $G / Z(G)$ has prime-product order $p q$ ($p \le q$ primes), prime-cube order $p^3$ ($p$ prime), order $12$, or is isomorphic to the alternating group $A_4$:

1. **Order $p q$ ($p \le q$ primes)**: if $|G / Z(G)| = p q$, then $G$ is a $(q + 2)$-centralizer CA-group with cyclic commutator subgroup $G'$ of order $q$.
2. **Order $p^3$ ($p$ prime)**: if $|G / Z(G)| = p^3$, then $G$ is a CA-group, and either $G$ is a $(p^2 + 2)$-centralizer group with $|G'| = p^2$ or $G$ is a $(p^2 + p + 2)$-centralizer group.
3. **Order $12$ and $A_4$**: if $|G / Z(G)| = 12$, then $G$ is a CA-group; if $G / Z(G) \cong A_4$ and $G$ is $6$-centralizer, then $|G'| = 4$.

**Main declarations**

- `Group.isCAGroup_and_hasCentralizerCount_of_natCard_quotient_center_eq_prime_mul_prime`: CA-property, $(q + 2)$-centralizer count, and cyclic order-$q$ commutator subgroup when $|G / Z(G)| = p q$ ($p \le q$ primes).
- `Group.isCAGroup_of_natCard_quotient_center_eq_prime_cube`, `Group.hasCentralizerCount_of_natCard_quotient_center_eq_prime_cube`: CA-property and $(p^2 + 2)$ vs. $(p^2 + p + 2)$ centralizer-count dichotomy when $|G / Z(G)| = p^3$.
- `Group.isCAGroup_of_natCard_quotient_center_eq_twelve`, `Group.natCard_commutator_eq_four_of_quotient_center_alternatingGroup_four`: CA-property when $|G / Z(G)| = 12$ and $|G'| = 4$ for $6$-centralizer groups with $G / Z(G) \cong A_4$.

**Literature-linked results**

- *theorem, close match* — Centralizer-count classification for groups with |G/Z(G)| ∈ {pq, p³, 12} and |G'| = 4 when G/Z(G) ≅ A₄ with 6 centralizers. (5 declarations; Belcastro & Sherman 1994; Isaacs 2008)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Belcastro & Sherman 1994](https://doi.org/10.1080/0025570x.1994.11996252), *Counting Centralizers in Finite Groups*


### Small Centralizer Counts: Universal CA-Rigidity ($n \le 9$) and Classification for $n \le 5$

`PaperLib.GroupTheory.Centralizer.SmallCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Centralizer/SmallCount.lean) · 21 public theorems · 1 definitions · 1,365 lines

Every group $G$ with at most $9$ element centralizers is a CA-group, no group has exactly $2$ or $3$ centralizers, and the central quotient $G / Z(G)$ of any $n$-centralizer group with $n \in \{4, 5\}$ is classified completely:

1. **Lower bounds and universal CA-rigidity**: no group has $2$ or $3$ centralizers, every non-abelian $n$-centralizer group has $n \ge 4$, and every $n$-centralizer group with $n \le 9$ is a CA-group (`Group.isCAGroup_of_hasCentralizerCount_le_nine`).
2. **Central-quotient partition arithmetic and elimination criteria**: for a finite non-abelian CA-group $G$ with $n$ centralizers, the images `Group.quotientCentSet G` of the $n - 1$ proper centralizers in $Q = G / Z(G)$ form a conjugation-invariant, pairwise trivially intersecting covering of $Q$ by abelian proper nontrivial subgroups obeying $|Q| + (n - 2) = \sum_{H} |H|$, with maximal order $a_1$ and complementary factor $r_1 = |Q| / a_1$ satisfying $2 \le a_1, r_1 \le n - 2$, together with normality, Sylow counting, coprime-commutation, normal-Sylow divisibility, and congruence-partition criteria.
3. **Classification of $G / Z(G)$ for $n \in \{4, 5\}$**:
- $n = 4$: $G / Z(G) \cong C_2 \times C_2$;
- $n = 5$: $G / Z(G) \cong D_3$ or $C_3 \times C_3$.

**Main declarations**

- `Group.not_hasCentralizerCount_two`, `Group.not_hasCentralizerCount_three`, `Group.four_le_of_hasCentralizerCount_of_not_isMulCommutative`, `Group.isCAGroup_of_hasCentralizerCount_le_nine`.
- `Group.quotientCentSet`, `Group.quotientCentSet_def`, `Group.mem_quotientCentSet_iff`, `Group.ncard_quotientCentSet_eq_sub_one`, `Group.isMulCommutative_of_mem_quotientCentSet`, `Group.card_bounds_of_mem_quotientCentSet`, `Group.pairwise_inf_eq_bot_quotientCentSet`, `Group.conj_smul_mem_quotientCentSet`, `Group.sum_natCard_quotientCentSet_eq`, `Group.exists_max_natCard_quotientCentSet`.
- `Group.normal_of_unique_natCard_quotientCentSet`, `Group.card_filter_sylow_quotientCentSet_eq`, `Group.not_coprime_commute_of_mem_quotientCentSet`, `Group.not_prime_dvd_of_normal_sylow_mem_quotientCentSet`, `Group.isMulCommutative_and_exists_prime_pow_eq_one_of_quotientCentSet_card_eq_sqrt`, `Group.nonempty_mulEquiv_fin_zmod_of_pow_prime_eq_one`.
- `Group.nonempty_quotient_center_mulEquiv_of_hasCentralizerCount_four`, `Group.quotient_center_of_hasCentralizerCount_five`.

**Literature-linked results**

- *theorem, close match* — Family of proper abelian centralizer images covering the central quotient G/Z(G). (1 declaration; Belcastro & Sherman 1994)
- *theorem, exact match* — Belcastro–Sherman impossibility of 2 or 3 centralizers, CA-property for |Cent(G)| ≤ 9, and classification of G/Z(G) for 4-centralizer (C₂ × C₂) and 5-centralizer (S₃ or C₃ × C₃) groups. (7 declarations; Belcastro & Sherman 1994)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Belcastro & Sherman 1994](https://doi.org/10.1080/0025570x.1994.11996252), *Counting Centralizers in Finite Groups*


### Small Centralizer Counts: Central-Quotient Order Restriction for $n = 8$

`PaperLib.GroupTheory.Centralizer.SmallCountEight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Centralizer/SmallCountEight.lean) · 1 public theorems · 0 definitions · 1,014 lines

Building on `PaperLib.GroupTheory.Centralizer.SmallCount`, this module proves that every group $G$ (finite or infinite) with exactly $8$ element centralizers has central quotient $G / Z(G)$ of order $8$ or $12$ (`Group.natCard_quotient_center_of_hasCentralizerCount_eight`). All arithmetic candidates $|G / Z(G)| \in \{9, 15, 16, 18, 20, 24, 25, 30, 36\}$ permitted by the CA-group partition bounds are unconditionally ruled out (including the $q = 16$ partition $(4^4, 2^3)$ via the alternating commutator pairing on four pairwise disjoint $2$-planes in $\mathbb{F}_2^4$).

**Main declarations**

- `Group.natCard_quotient_center_of_hasCentralizerCount_eight`.

**Literature-linked results**

- *theorem, close match* — Elimination of non-realizable abelian subgroup partitions to restrict |G/Z(G)| of any 8-centralizer group to 8 or 12. (1 declaration; Belcastro & Sherman 1994; Isaacs 2008)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Belcastro & Sherman 1994](https://doi.org/10.1080/0025570x.1994.11996252), *Counting Centralizers in Finite Groups*


### Small Centralizer Counts: Classification for $n = 9$ and $\mathrm{Aff}_1(\mathbb{F}_7)$

`PaperLib.GroupTheory.Centralizer.SmallCountNine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Centralizer/SmallCountNine.lean) · 3 public theorems · 2 definitions · 1,105 lines

Building on `PaperLib.GroupTheory.Centralizer.SmallCount` and `PaperLib.GroupTheory.Centralizer.SmallCountSix`, this module classifies the central quotient $G / Z(G)$ of every $9$-centralizer group (finite or infinite) and establishes the affine Frobenius realization $\mathrm{Aff}_1(\mathbb{F}_7)$:

- $n = 9$: either $G / Z(G) \cong \mathrm{Aff}_1(\mathbb{F}_7)$ or $|G / Z(G)| \in \{14, 21, 49\}$;
- every group $G$ (finite or infinite) with $G / Z(G) \cong \mathrm{Aff}_1(\mathbb{F}_7)$ is a $9$-centralizer group, and `TauCeti.AffineGroup (ZMod 7)` itself has centralizer count $9$.

**Main declarations**

- `Group.quotient_center_of_hasCentralizerCount_nine`.
- `Group.hasCentralizerCount_of_quotient_center_affineGroup_zmod_seven`, `Group.hasCentralizerCount_affineGroup_zmod_seven`.

**Literature-linked results**

- *theorem, close match* — Classification of G/Z(G) for 9-centralizer groups into Aff₁(𝔽₇) or orders {14, 21, 49}, and 9-centralizer verification on Aff₁(𝔽₇). (3 declarations; Belcastro & Sherman 1994; Camina 1978)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Belcastro & Sherman 1994](https://doi.org/10.1080/0025570x.1994.11996252), *Counting Centralizers in Finite Groups*; [Camina 1978](https://doi.org/10.1007/bf02760546), *Some conditions which almost characterize Frobenius groups*


### Small Centralizer Counts: Classification for $n \in \{6, 7\}$ and Affine Frobenius Groups

`PaperLib.GroupTheory.Centralizer.SmallCountSix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Centralizer/SmallCountSix.lean) · 6 public theorems · 3 definitions · 973 lines

Building on `PaperLib.GroupTheory.Centralizer.SmallCount` (universal CA-rigidity for $n \le 9$ and central-quotient partition criteria), this module classifies the central quotient $G / Z(G)$ for $n \in \{6, 7\}$ and analyzes groups whose central quotient is the affine Frobenius group $\mathrm{Aff}_1(\mathbb{F}_p)$ for an odd prime $p$:

- $n = 6$: $G / Z(G) \cong D_4$, $A_4$, $C_2^3$, or $C_2^4$;
- $n = 7$: $G / Z(G) \cong \mathrm{Aff}_1(\mathbb{F}_5)$ or $|G / Z(G)| \in \{10, 25\}$;
- for any odd prime $p$ and any group $G$ (finite or infinite) with $G / Z(G) \cong \mathrm{Aff}_1(\mathbb{F}_p)$, the derived subgroup $G'$ is cyclic of order $p$ and $G$ has centralizer count $p + 2$; in particular, when $G / Z(G) \cong \mathrm{Aff}_1(\mathbb{F}_5)$, `Group.HasCentralizerCount G 7` holds, and `TauCeti.AffineGroup (ZMod 5)` is itself a $7$-centralizer group.

**Main declarations**

- `Group.quotient_center_of_hasCentralizerCount_six`, `Group.quotient_center_of_hasCentralizerCount_seven`.
- `Group.commutator_of_quotient_center_affineGroup_zmod_prime`, `Group.hasCentralizerCount_of_quotient_center_affineGroup_zmod_prime`, `Group.hasCentralizerCount_of_quotient_center_affineGroup_zmod_five`, `Group.hasCentralizerCount_affineGroup_zmod_five`.

**Literature-linked results**

- *theorem, close match* — Classification of G/Z(G) for 6-centralizer groups (D₄, A₄, C₂³, C₂⁴) and 7-centralizer groups, plus (p + 2)-centralizer formula when G/Z(G) ≅ Aff₁(𝔽_p). (5 declarations; Belcastro & Sherman 1994; Camina 1978)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Belcastro & Sherman 1994](https://doi.org/10.1080/0025570x.1994.11996252), *Counting Centralizers in Finite Groups*; [Camina 1978](https://doi.org/10.1007/bf02760546), *Some conditions which almost characterize Frobenius groups*


