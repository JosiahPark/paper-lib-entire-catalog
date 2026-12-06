# Element Order Sum

Area `PaperLib.GroupTheory.ElementOrderSum` of DeepMind's PaperLib: 11 modules, 341 public theorems, 22 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianPrimary` | 32 | Exact Element-Order Sums of Finite Abelian Prime-Power Groups |
| `AverageOrder` | 18 | Average Element Order of a Finite Monoid or Group |
| `Basic` | 58 | Sums of Element Orders: Core Theory and Arithmetic Bounds |
| `CyclicMaximization` | 18 | Cyclic Maximization, Sylow Quotient Bounds, and Semidirect Formulas for Element-Order Sums |
| `CyclicSubgroup` | 37 | Subset Element-Order Sums, Cyclic Subgroup Counts, and Cyclic Subgroup Order Sums |
| `CyclicSubgroupNum` | 38 | Total Cyclic Subgroup Counts, Involution Counts, and Extremal Structural Bounds |
| `Divisibility` | 15 | Divisibility Properties of Element-Order Sums and $\psi$-Divisible Finite Groups |
| `InvOrderSum` | 43 | Reciprocal Element-Order Sums in Finite Groups |
| `NonCyclicBound` | 23 | Herzog--Longobardi--Maj Exact Upper Bound for Non-Cyclic Finite Groups |
| `Relative` | 32 | Relative Element-Order Sums Modulo a Subgroup |
| `SpecificGroups` | 27 | Sums of Element Orders on Specific Finite Groups and Maximal-Cyclic $2$-Groups |

### Exact Element-Order Sums of Finite Abelian Prime-Power Groups

`PaperLib.GroupTheory.ElementOrderSum.AbelianPrimary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ElementOrderSum/AbelianPrimary.lean) · 32 public theorems · 2 definitions · 713 lines

For a prime $p$ and exponent tuple $\alpha : \mathrm{Fin}\,k \to \mathbb{N}$ ($0 \le \alpha_0 \le \dots \le \alpha_{k - 1}$), we formalize the Tărnăuceanu--Fodor closed-form theory of the element-order sum $\psi\bigl(\prod_{i : \mathrm{Fin}\,k} C_{p^{\alpha_i}}\bigr)$ via the truncated exponent weight `Nat.abelianPGroupOrderWeight`, exact torsion-ball cardinalities, telescoping and summation-by-parts formulas, the universal monic integer polynomial `Polynomial.abelianPGroupOrderPoly`, the elementary abelian evaluation $\psi(C_p^k) = p^{k + 1} - p + 1$, and universal prime-power congruences modulo $p^{k + 1}$ and $p^{k + 2}$.

**Main declarations**

- `Nat.abelianPGroupOrderWeight`, `Nat.abelianPGroupOrderWeight_def`, `Nat.abelianPGroupOrderWeight_zero_right`, `Nat.abelianPGroupOrderWeight_of_le_one`, `Nat.abelianPGroupOrderWeight_pos`, `Nat.abelianPGroupOrderWeight_mono`, `Nat.abelianPGroupOrderWeight_eq_of_le_first`, `Nat.abelianPGroupOrderWeight_eq_of_mem_Icc`, `Nat.abelianPGroupOrderWeight_eq_of_first_le_of_le_second`, `Nat.abelianPGroupOrderWeight_eq_of_forall_le`, `Nat.abelianPGroupOrderWeight_eq_of_penultimate_le`: auxiliary weight $f_\alpha(m) = p^{\sum_{i + 1 < k} \min(m, \alpha_i)}$, monotonicity, and piecewise interval evaluations.
- `Monoid.orderOf_le_pow_iff_pow_eq_one_pi_zmod`, `Nat.card_pow_eq_one_pi_zmod_prime_pow`, `Nat.card_orderOf_le_pow_pi_zmod_prime_pow`, `Finset.card_filter_orderOf_le_pow_pi_zmod_prime_pow`, `Nat.card_pow_eq_one_pi_zmod_prime_pow_eq_mul_weight`, `Nat.card_orderOf_le_pow_pi_zmod_prime_pow_eq_mul_weight`: exact torsion-ball cardinalities on $\prod_{i : \mathrm{Fin}\,k} C_{p^{\alpha_i}}$.
- `Nat.pow_mul_abelianPGroupOrderWeight_pred_le`, `Monoid.elementOrderSum_pi_zmod_prime_pow`, `Nat.sub_one_mul_sum_abelianPGroupOrderWeight_lt`, `Monoid.elementOrderSum_pi_zmod_prime_pow_eq_sub`: Tărnăuceanu--Fodor telescoping formula and summation-by-parts closed form.
- `Polynomial.abelianPGroupOrderPoly`, `Polynomial.abelianPGroupOrderPoly_def`, `Polynomial.monic_abelianPGroupOrderPoly`, `Polynomial.degree_abelianPGroupOrderPoly`, `Polynomial.natDegree_abelianPGroupOrderPoly`, `Polynomial.abelianPGroupOrderPoly_ne_zero`, `Polynomial.eval_abelianPGroupOrderPoly`: universal monic polynomial $P_\alpha(X) \in \mathbb{Z}[X]$ evaluating at $p$ to $\psi\bigl(\prod_i C_{p^{\alpha_i}}\bigr)$.
- `Monoid.elementOrderSum_pi_zmod_prime`, `Monoid.elementOrderSum_pi_zmod_prime_pow_modEq_pow_add_two_of_one_le`, `Monoid.elementOrderSum_pi_zmod_prime_pow_modEq_pow_add_one`, `Monoid.elementOrderSum_pi_zmod_prime_pow_modEq_pow_add_two`: elementary abelian formula and congruences modulo $p^{k + 1}$ and $p^{k + 2}$.
- `Monoid.elementOrderSum_zmod_two_prod_zmod_four`, `Monoid.elementOrderSum_fin_two_zmod_three`: concrete `[Nontrivial]` evaluations $\psi(C_2 \times C_4) = 23$ and $\psi(C_3 \times C_3) = 25$.

**Literature-linked results**

- *theorem, exact match* — Closed-form telescoping and polynomial formulas for the sum of element orders of finite abelian prime-power groups, plus elementary abelian evaluation and congruence. (8 declarations; Tărnăuceanu & Fodor 2014)

**Sources**: [Fuchs 2015](https://doi.org/10.1007/978-3-319-19422-6), *Abelian Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Tărnăuceanu & Fodor 2014](https://doi.org/10.2478/aicu-2013-0013), *On the Sum of Element Orders of Finite Abelian Groups*


### Average Element Order of a Finite Monoid or Group

`PaperLib.GroupTheory.ElementOrderSum.AverageOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ElementOrderSum/AverageOrder.lean) · 18 public theorems · 1 definitions · 257 lines

Flags: 1 formalization caveat

Foundational theory of the average element order $o(M) = \frac{\psi(M)}{|M|} = \frac{1}{|M|} \sum_{x \in M} \mathrm{ord}(x) \in \mathbb{Q}$ of a finite monoid $M$ (equal to $0$ when $M$ is infinite), coprime direct-product multiplicativity, explicit evaluation on elementary abelian $p$-groups $C_p^k$, the normal-quotient monotonicity inequality $o(G / N) \le o(G)$, and subgroup monotonicity $o(H) \le o(G)$ for finite abelian groups via Hall--Macdonald subgroup--quotient duality, together with the $S_3$ sharpness witness.

**Main declarations**

- `Monoid.averageOrder`, `Monoid.averageOrder_def`, `Monoid.averageOrder_of_infinite`, `Monoid.averageOrder_eq_sum`, `Monoid.averageOrder_congr`, `Monoid.averageOrder_pos`, `Monoid.one_le_averageOrder`, `Monoid.one_lt_averageOrder`, `Monoid.averageOrder_bot`: core definition, basic API, isomorphism invariance, and positivity bounds.
- `Monoid.averageOrder_prod_of_coprime`, `Monoid.averageOrder_pi_of_pairwise_coprime`, `Monoid.averageOrder_pi_zmod_prime`: coprime direct-product multiplicativity and elementary abelian $p$-group evaluation.
- `Subgroup.averageOrder_quotient_le`, `CommGroup.averageOrder_subgroup_le`, `Group.averageOrder_subgroup_le_of_comm`: quotient monotonicity $o(G / N) \le o(G)$ for normal subgroups of finite groups and subgroup monotonicity $o(H) \le o(G)$ for finite abelian groups.
- `Monoid.averageOrder_multiplicative_zmod_two`, `Monoid.averageOrder_kleinFour`, `Equiv.Perm.averageOrder_perm_fin_three`, `Equiv.Perm.exists_subgroup_averageOrder_gt_of_perm_fin_three`: concrete evaluations and non-abelian sharpness witness ($o(S_3) = 13 / 6 < 7 / 3 = o(A_3)$).

**Literature-linked results**

- *theorem, exact match* — Coprime multiplicativity, quotient monotonicity o(G/N) ≤ o(G), subgroup monotonicity for abelian groups, and counterexample in S₃ where o(A₃) > o(S₃). (8 declarations; Lazorec & Tărnăuceanu 2023)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Lazorec & Tărnăuceanu 2023](https://doi.org/10.1016/j.jpaa.2022.107276), *On the average order of a finite group*; [Amiri, Jafarian Amiri & Isaacs 2009](https://doi.org/10.1080/00927870802502530), *Sums of Element Orders in Finite Groups*


### Sums of Element Orders: Core Theory and Arithmetic Bounds

`PaperLib.GroupTheory.ElementOrderSum.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ElementOrderSum/Basic.lean) · 58 public theorems · 5 definitions · 896 lines

Flags: 3 formalization caveats

Foundational theory of the sum of element orders $\psi(M) = \sum_{x \in M} \mathrm{ord}(x)$ of a finite monoid $M$, the cyclic element-order sum $\psi(C_n)$, and the normalized sum $\psi'(G) = \psi(G) / \psi(C_{|G|})$ of a finite group $G$.

**Main declarations**

- `Monoid.elementOrderSum`, `Nat.cyclicElementOrderSum`, `Group.normalizedElementOrderSum`: core definitions, `_def`/`_eq_sum`/`_of_infinite`/`_congr`/`_pos` API, monotonicity, averaging, divisor-totient identity `Nat.cyclicElementOrderSum_eq_sum_divisors`, and cyclic identification.
- `Monoid.elementOrderSum_prod_of_coprime`, `Nat.Coprime.cyclicElementOrderSum_mul`, `Group.normalizedElementOrderSum_prod_of_coprime`, `Subgroup.mulEquivProdOfNormalIsComplement`, `Monoid.elementOrderSum_eq_mul_of_normal_isComplement`, `Group.normalizedElementOrderSum_eq_mul_of_normal_isComplement`, `Monoid.elementOrderSum_pi_of_pairwise_coprime`, `Group.normalizedElementOrderSum_pi_of_pairwise_coprime`: coprime direct-product multiplicativity.
- `Nat.Prime.add_one_mul_cyclicElementOrderSum_pow`, `Nat.Prime.cyclicElementOrderSum_pow`, `Nat.Prime.cast_cyclicElementOrderSum_pow`, `Nat.cyclicElementOrderSum_eq_prod_primeFactors`, `Nat.eq_minFac_pow_of_minFac_eq_maxPrimeFac`, `Nat.div_mul_sq_lt_cyclicElementOrderSum`, `Nat.div_mul_sq_le_cyclicElementOrderSum`, `Nat.Prime.pow_div_cyclicElementOrderSum_le`, `Nat.Prime.pow_div_cyclicElementOrderSum_eq_iff`: prime-power closed forms, telescoping bounds via `Nat.minFac` and `Nat.maxPrimeFac`, and the sharp $3 / 7$ odd prime-power ratio bound.
- `IsPGroup.normalizedElementOrderSum_le_one`, `Group.IsNilpotent.sylowChoiceDirectProductEquiv`, `Group.IsNilpotent.normalizedElementOrderSum_eq_prod_sylow`, `Group.IsNilpotent.normalizedElementOrderSum_le_sylow`: Sylow product decomposition and dominance for finite nilpotent groups.
- `Monoid.elementOrderSum_subgroup_prod_of_coprime`, `Monoid.seven_mul_elementOrderSum_subgroup_le_of_isCyclic_odd_card`, `Monoid.elementOrderSum_subgroup_div_le_of_isCyclic_card_eq_two_pow`, `Nat.two_pow_sub_one_add_one_div_le_one_div_three`, `Nat.one_div_seven_lt_two_pow_sub_one_add_one_div`, `Monoid.elementOrderSum_subgroup_div_le_one_div_three_of_isCyclic_card_eq_two_pow`, `Monoid.elementOrderSum_subgroup_div_eq_one_div_three_iff_of_isCyclic_card_eq_two_pow`: coprime subgroup splitting and cyclic proper-subgroup ratio bounds.

**Literature-linked results**

- *theorem, exact match* — Divisor-totient formula ψ(C_n) = ∑_{d|n} d φ(d), prime-power evaluation ψ(C_{p^a}) = (p^{2a+1}+1)/(p+1), coprime multiplicativity, Sylow factorization for nilpotent groups, and cyclic subgroup ratio bounds. (11 declarations; Amiri, Jafarian Amiri & Isaacs 2009; Amiri & Jafarian Amiri 2011; Herzog, Longobardi & Maj 2018)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Amiri, Jafarian Amiri & Isaacs 2009](https://doi.org/10.1080/00927870802502530), *Sums of Element Orders in Finite Groups*; [Herzog, Longobardi & Maj 2018](https://doi.org/10.1016/j.jpaa.2017.07.015), *An exact upper bound for sums of element orders in non-cyclic finite groups*; [Amiri & Jafarian Amiri 2011](https://doi.org/10.1142/s0219498811004057), *Sum of Element Orders on Finite Groups of the Same Order*


### Cyclic Maximization, Sylow Quotient Bounds, and Semidirect Formulas for Element-Order Sums

`PaperLib.GroupTheory.ElementOrderSum.CyclicMaximization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ElementOrderSum/CyclicMaximization.lean) · 18 public theorems · 0 definitions · 721 lines

The Amiri--Jafarian Amiri--Isaacs cyclic maximization theorem ($\psi(G) \le \psi(C_{|G|})$, with equality if and only if $G$ is cyclic), the cyclic normal Sylow quotient inequality (Isaacs), the Herzog--Longobardi--Maj semidirect-product formula for cyclic normal $p$-subgroups, and general odd-order proper-subgroup ratio bounds.

**Main declarations**

- `Subgroup.exists_isCyclic_normal_sylow_of_isCyclic_of_index_lt`: a cyclic subgroup of index strictly less than a prime $p$ contains a cyclic normal Sylow $p$-subgroup.
- `Monoid.elementOrderSum_eq_of_isComplement'_of_isCyclic_isPGroup`, `Group.normalizedElementOrderSum_eq_of_isComplement'_of_isCyclic_isPGroup`, `Monoid.elementOrderSum_eq_of_isCyclic_isPGroup_semidirect`, `Group.normalizedElementOrderSum_eq_of_isCyclic_isPGroup_semidirect`: exact semidirect-product formulas for $\psi(G)$ and $\psi'(G)$ when $G = P \rtimes H$ with $P \unlhd G$ a cyclic $p$-subgroup and $\gcd(p, |H|) = 1$.
- `Sylow.elementOrderSum_le_mul_quotient`, `Sylow.elementOrderSum_eq_mul_quotient_iff_le_center`, `Sylow.normalizedElementOrderSum_le_quotient`, `Sylow.normalizedElementOrderSum_eq_quotient_iff_le_center`: cyclic normal Sylow quotient bounds with exact centrality characterization of equality.
- `Monoid.elementOrderSum_le_cyclicElementOrderSum`, `Monoid.elementOrderSum_eq_cyclicElementOrderSum_iff`, `Group.normalizedElementOrderSum_le_one`, `Group.normalizedElementOrderSum_eq_one_iff`, `Group.normalizedElementOrderSum_eq_one_iff_nonempty_mulEquiv`, `Group.isGreatest_normalizedElementOrderSum_of_card`: Amiri--Jafarian Amiri--Isaacs cyclic maximization theorem.
- `Monoid.seven_mul_elementOrderSum_subgroup_le_of_odd_card`, `Monoid.elementOrderSum_subgroup_div_cyclicElementOrderSum_le_of_odd_card`, `Monoid.elementOrderSum_subgroup_prod_div_le_or_le_one_div_seven`: general odd-order proper-subgroup $1/7$ bound and coprime direct-product subgroup ratio dichotomy.

**Literature-linked results**

- *theorem, exact match* — Amiri–Jafarian Amiri–Isaacs (2009) theorem: ψ(G) ≤ ψ(C_{|G|}) for every finite group G, with equality iff G is cyclic, together with Isaacs' cyclic normal Sylow quotient inequality and semidirect-product formula. (10 declarations; Amiri, Jafarian Amiri & Isaacs 2009; Herzog, Longobardi & Maj 2018)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; Gorenstein 2007, *Finite Groups*; [Amiri, Jafarian Amiri & Isaacs 2009](https://doi.org/10.1080/00927870802502530), *Sums of Element Orders in Finite Groups*; [Herzog, Longobardi & Maj 2018](https://doi.org/10.1016/j.jpaa.2017.07.015), *An exact upper bound for sums of element orders in non-cyclic finite groups*


### Subset Element-Order Sums, Cyclic Subgroup Counts, and Cyclic Subgroup Order Sums

`PaperLib.GroupTheory.ElementOrderSum.CyclicSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ElementOrderSum/CyclicSubgroup.lean) · 37 public theorems · 4 definitions · 625 lines

Flags: 3 formalization caveats

Reusable infrastructure for the subset element-order sum $\psi(S) = \sum_{x \in S} \mathrm{ord}(x)$, the collection $C(G)$ of cyclic subgroups of a group $G$, the cyclic subgroup count $n_d(G) = |\{H \le G \mid H \text{ cyclic},\; |H| = d\}|$, the cyclic subgroup order sum $\sigma(G) = \sum_{H \in C(G)} |H|$, and exact divisor-totient and divisor-sum evaluations on power-solution loci $S_m(G) = \{x \in G \mid x^m = 1\}$ and cyclic groups.

**Main declarations**

- **Subset element-order sum (`Monoid`, `MulEquiv`)**: `Monoid.setElementOrderSum`, `Monoid.setElementOrderSum_def`, `Monoid.setElementOrderSum_of_infinite`, `Monoid.setElementOrderSum_eq_sum_toFinset`, `Monoid.setElementOrderSum_coe_finset`, `Monoid.setElementOrderSum_empty`, `Monoid.setElementOrderSum_singleton`, `Monoid.setElementOrderSum_univ`, `Monoid.setElementOrderSum_subgroup`, `Monoid.setElementOrderSum_mono`, `MulEquiv.setElementOrderSum_image`, `Monoid.setElementOrderSum_powSolSet_eq_sum_divisors`.
- **Cyclic subgroups, counts $n_d(G)$, and order sum $\sigma(G)$ (`Group`, `MulEquiv`)**: `Group.cyclicSubgroups`, `Group.cyclicSubgroups_def`, `Group.mem_cyclicSubgroups_iff`, `Group.bot_mem_cyclicSubgroups`, `Group.zpowers_mem_cyclicSubgroups`, `Group.cyclicSubgroupCount`, `Group.cyclicSubgroupCount_def`, `Group.cyclicSubgroupCount_zero`, `Group.cyclicSubgroupCount_one`, `MulEquiv.cyclicSubgroupCount_eq`, `Group.cyclicSubgroupOrderSum`, `Group.cyclicSubgroupOrderSum_def`, `Group.cyclicSubgroupOrderSum_of_infinite`, `Group.cyclicSubgroupOrderSum_eq_sum`, `Group.cyclicSubgroupOrderSum_pos`, `MulEquiv.cyclicSubgroupOrderSum_eq`.
- **Slice-count bridge and power-solution formulas (`Group`)**: `Group.natCard_orderSlice_eq_totient_mul_cyclicSubgroupCount`, `Group.setElementOrderSum_powSolSet_eq_sum_divisors`, `Group.cyclicSubgroupOrderSum_eq_sum_divisors`.
- **Cyclic specializations and concrete non-vacuity witnesses (`IsCyclic`, `Group`, `Monoid`)**: `IsCyclic.cyclicSubgroups_eq_univ`, `IsCyclic.cyclicSubgroupCount_eq`, `IsCyclic.cyclicSubgroupOrderSum_eq_sigma`, `IsCyclic.setElementOrderSum_powSolSet_eq`, `Group.cyclicSubgroupOrderSum_multiplicative_zmod`, `Monoid.setElementOrderSum_powSolSet_multiplicative_zmod`, `Group.cyclicSubgroupOrderSum_perm_fin_three`, `Monoid.setElementOrderSum_powSolSet_two_perm_fin_three`, `Group.exists_mul_not_mem_powSolSet_two_perm_fin_three`, `Group.cyclicSubgroupOrderSum_multiplicative_zmod_six`.

**Literature-linked results**

- *theorem, close match* — Order-slice identity |{x : ord(x) = d}| = φ(d) n_d(G), divisor-sum formulas for ψ({x : x^k = 1}) and σ(G), and exact evaluations on cyclic groups and S₃. (6 declarations; Richards 1984; Tărnăuceanu 2015)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Richards 1984](https://doi.org/10.1080/00029890.1984.11971498), *A Remark on the Number of Cyclic Subgroups of a Finite Group*; [Tărnăuceanu 2015](https://doi.org/10.4169/amer.math.monthly.122.03.275), *Finite Groups With a Certain Number of Cyclic Subgroups*; [Amiri, Jafarian Amiri & Isaacs 2009](https://doi.org/10.1080/00927870802502530), *Sums of Element Orders in Finite Groups*


### Total Cyclic Subgroup Counts, Involution Counts, and Extremal Structural Bounds

`PaperLib.GroupTheory.ElementOrderSum.CyclicSubgroupNum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ElementOrderSum/CyclicSubgroupNum.lean) · 38 public theorems · 2 definitions · 1,027 lines

Flags: 2 formalization caveats

Reusable theory for the total cyclic subgroup count $|C(G)|$ (`Group.numCyclicSubgroups`) and the involution count $\mathcal{O}_2(G) = |\{x \in G \mid x^2 = 1,\, x \neq 1\}|$ (`Group.numInvolutions`) of a group $G$, extending `PaperLib.GroupTheory.ElementOrderSum.CyclicSubgroup`.

**Main declarations**

- **Total cyclic subgroup count (`Group`, `MulEquiv`)**: `Group.numCyclicSubgroups`, `Group.numCyclicSubgroups_def`, `Group.numCyclicSubgroups_pos`, `Group.numCyclicSubgroups_eq_card`, `Group.numCyclicSubgroups_eq_sum_cyclicSubgroupCount`, `Group.numCyclicSubgroups_eq_sum_totient_inv`, `Group.numCyclicSubgroups_prod_of_coprime`, `MulEquiv.numCyclicSubgroups_eq`.
- **Involution count (`Group`, `MulEquiv`)**: `Group.numInvolutions`, `Group.numInvolutions_def`, `Group.numInvolutions_eq_card`, `Group.numInvolutions_eq_natCard_orderSlice_two`, `Group.numInvolutions_eq_cyclicSubgroupCount_two`, `Group.numInvolutions_le_card`, `Group.numInvolutions_le_card_sub_one`, `Group.numInvolutions_prod`, `MulEquiv.numInvolutions_eq`.
- **Order-two partition identities and parity (`Group`)**: `Group.natCard_eq_one_add_numInvolutions_add_sum`, `Group.numCyclicSubgroups_eq_one_add_numInvolutions_add_sum`, `Group.even_natCard_sub_one_sub_numInvolutions`.
- **Normality criteria, $G \times C_p$ scaling, and extremal bounds (`Group`)**: `Group.normal_of_unique_cyclicSubgroup`, `Group.normal_of_cyclicSubgroupCount_eq_one`, `Group.numCyclicSubgroups_prod_zmod_prime`, `Group.numCyclicSubgroups_bounds_of_numInvolutions`, `Group.numInvolutions_eq_card_sub_one_iff`.
- **Cyclic, dihedral, and generalized quaternion specializations**: `IsCyclic.numCyclicSubgroups_eq`, `IsCyclic.numInvolutions_eq`, `Group.numCyclicSubgroups_multiplicative_zmod`, `Group.numInvolutions_multiplicative_zmod`, `Group.numInvolutions_multiplicative_zmod_zero`, `DihedralGroup.numCyclicSubgroups_eq`, `DihedralGroup.numInvolutions_eq`, `QuaternionGroup.numCyclicSubgroups_eq`, `QuaternionGroup.numInvolutions_eq`.
- **Concrete non-vacuity and extremal witnesses**: `Group.numCyclicSubgroups_multiplicative_zmod_eight`, `Group.numCyclicSubgroups_quaternionGroup_four`, `Group.numInvolutions_dihedralGroup_four`, `Group.numCyclicSubgroups_quaternionGroup_two`, `Group.numInvolutions_quaternionGroup_two`, `Group.numCyclicSubgroups_kleinFour`.

**Literature-linked results**

- *theorem, exact match* — Totient-reciprocal identity |C(G)| = ∑ 1/φ(ord(x)), coprime multiplicativity, involution-count bounds on |C(G)|, and closed forms for C_n, D_{2n}, and Q_{2^k}. (9 declarations; Richards 1984; Tărnăuceanu 2015)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; Gorenstein 2007, *Finite Groups*; [Richards 1984](https://doi.org/10.1080/00029890.1984.11971498), *A Remark on the Number of Cyclic Subgroups of a Finite Group*; [Tărnăuceanu 2015](https://doi.org/10.4169/amer.math.monthly.122.03.275), *Finite Groups With a Certain Number of Cyclic Subgroups*


### Divisibility Properties of Element-Order Sums and $\psi$-Divisible Finite Groups

`PaperLib.GroupTheory.ElementOrderSum.Divisibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ElementOrderSum/Divisibility.lean) · 15 public theorems · 2 definitions · 1,340 lines

Flags: states conjecture(s)

Divisibility arithmetic of the sum of element orders $\psi(M) = \sum_{x \in M} \mathrm{ord}(x)$ and structural characterizations of $\psi$-divisible finite groups:

1. **Multiplicativity equivalence (`Monoid.elementOrderSum_prod_eq_mul_iff`)**: for finite groups $G_1, G_2$, $\psi(G_1 \times G_2) = \psi(G_1) \psi(G_2)$ if and only if $\gcd(|G_1|, |G_2|) = 1$ (Amiri--Jafarian Amiri 2011).
2. **Prime-power divisibility and coprimality**:
- `Nat.Prime.cyclicElementOrderSum_pow_dvd_iff`: for a prime $p$ and $a, b \in \mathbb{N}$, $\psi(C_{p^a}) \mid \psi(C_{p^b})$ if and only if $(2a + 1) \mid (2b + 1)$.
- `Nat.Prime.coprime_cyclicElementOrderSum_pow`: for a prime $p$ and coprime odd numbers $2a + 1$ and $2b + 1$, $\gcd(\psi(C_{p^a}), \psi(C_{p^b})) = 1$, specializing to pairwise coprimality of $\psi(C_p)$, $\psi(C_{p^2})$, and $\psi(C_{p^3})$.
3. **$\psi$-divisible groups (`Group.IsPsiDivisible`)**: a group $G$ is $\psi$-divisible when $\psi(H) \mid \psi(G)$ for every subgroup $H \le G$ (intended for finite groups; infinite groups satisfy the predicate vacuously via the junk value $\psi(G) = 0$). A finite commutative group is $\psi$-divisible if and only if it is cyclic of squarefree order (Harrington--Jones--Lamarche 2014, `Group.isPsiDivisible_iff_isCyclic_and_squarefree`), and an arbitrary finite group has every subgroup $\psi$-divisible if and only if it is cyclic of squarefree order (Lazorec 2021, `Group.forall_subgroup_isPsiDivisible_iff`).

**Main declarations**

- `Monoid.elementOrderSum_prod_lt_mul_of_not_coprime`, `Monoid.elementOrderSum_prod_eq_mul_iff`.
- `Nat.Prime.cyclicElementOrderSum_pow_dvd_iff`, `Nat.Prime.coprime_cyclicElementOrderSum_pow`, `Nat.Prime.coprime_cyclicElementOrderSum_one_two`, `Nat.Prime.coprime_cyclicElementOrderSum_one_three`, `Nat.Prime.coprime_cyclicElementOrderSum_two_three`, `Nat.NoMutualPrimeCyclicOrderSumOneTwoDvdConjecture`, `Nat.noMutualPrimeCyclicOrderSumOneTwoDvdConjecture_def`, `Nat.noMutualPrimeCyclicOrderSumOneTwoDvdConjecture_iff`.
- `Group.IsPsiDivisible`, `Group.isPsiDivisible_def`, `Group.isPsiDivisible_iff`, `MulEquiv.isPsiDivisible_iff`, `Group.IsPsiDivisible.of_isCyclic_squarefree`, `Group.isPsiDivisible_iff_isCyclic_and_squarefree`, `Group.forall_subgroup_isPsiDivisible_iff`.

**Literature-linked results**

- *conjecture, exact match* — Open cyclotomic divisibility conjecture: no primes p, q satisfy both ψ(C_p) ∣ ψ(C_{q²}) and ψ(C_q) ∣ ψ(C_{p²}), i.e. (p² - p + 1) ∣ (q⁴ - q³ + q² - q + 1) and symmetrically. (1 declaration; Harrington, Jones & Lamarche 2014)
- *theorem, exact match* — Exact multiplicativity criterion ψ(G₁ × G₂) = ψ(G₁)ψ(G₂) iff gcd(|G₁|, |G₂|) = 1 (Amiri–Jafarian Amiri 2011), prime-power coprimality laws, and characterization of ψ-divisible finite abelian groups and hereditarily ψ-divisible finite groups as cyclic of squarefree order. (11 declarations; Amiri & Jafarian Amiri 2011; Harrington, Jones & Lamarche 2014)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Harrington, Jones & Lamarche 2014](https://doi.org/10.1155/2014/835125), *Characterizing Finite Groups Using the Sum of the Orders of the Elements*; [Amiri & Jafarian Amiri 2011](https://doi.org/10.1142/s0219498811004057), *Sum of Element Orders on Finite Groups of the Same Order*


### Reciprocal Element-Order Sums in Finite Groups

`PaperLib.GroupTheory.ElementOrderSum.InvOrderSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ElementOrderSum/InvOrderSum.lean) · 43 public theorems · 2 definitions · 1,274 lines

Flags: 2 formalization caveats

Foundational theory of the sum of reciprocals of element orders $m(M) = \sum_{x \in M} \frac{1}{\mathrm{ord}(x)} \in \mathbb{Q}$ of a finite monoid $M$ and the cyclic reciprocal sum $m(C_n)$, together with the five structural inequalities of Azad, Khosravi, and Rashidi (2023):

1. **Core API and subgroup monotonicity**: `Monoid.invOrderSum`, `Nat.cyclicInvOrderSum`, isomorphism invariance, strict positivity on finite monoids, bounds $1 \le m(M) \le |M|$ (strict for nontrivial finite left-cancellative monoids), and strict subgroup monotonicity $m(H) \le m(K)$ with equality iff $H = K$.
2. **Prime-power formula and direct-product inequality**: $m(C_{p^n}) = 1 + n (p - 1) / p$ for prime $p$, the supermultiplicative inequality $m(G) m(H) \le m(G \times H)$ with equality iff $\gcd(|G|, |H|) = 1$, and indexed coprime product multiplicativity.
3. **Normal quotient inequality**: $m(G / N) \le m(G)$ for any $N \unlhd G$, with equality iff $N = \bot$.
4. **Cyclic normal Sylow inequality**: for a cyclic normal Sylow $p$-subgroup $P \unlhd G$, each coset $x P$ satisfies $m(P) / \mathrm{ord}(P x) \le \sum_{a \in P} 1 / \mathrm{ord}(x a)$ with equality iff $x \in C_G(P)$, yielding $m(P) m(G / P) \le m(G)$ with equality iff $P \le Z(G)$.
5. **Cyclic minimization theorem**: via the Frobenius--Euler identity $m(G) = \sum_{d \mid |G|} \frac{\varphi(|G| / d)}{|G|} |S_d(G)|$ and Frobenius's divisibility theorem $d \mid |S_d(G)|$, every finite group satisfies $m(C_{|G|}) \le m(G)$, with equality iff $G$ is cyclic.

**Main declarations**

- `Monoid.invOrderSum`, `Nat.cyclicInvOrderSum`: reciprocal element-order sums.
- `Monoid.invOrderSum_subgroup_le`, `Monoid.invOrderSum_subgroup_eq_iff`: subgroup monotonicity.
- `Monoid.invOrderSum_mul_le_prod`, `Monoid.invOrderSum_prod_eq_iff_coprime`, `Monoid.invOrderSum_prod_of_coprime`, `Nat.Coprime.cyclicInvOrderSum_mul`: direct-product inequality and coprime multiplicativity.
- `Group.invOrderSum_quotient_le`, `Group.invOrderSum_quotient_eq_iff`: normal quotient inequality.
- `Sylow.invOrderSum_coset_le`, `Sylow.invOrderSum_coset_eq_iff_mem_centralizer`, `Sylow.invOrderSum_mul_quotient_le`, `Sylow.invOrderSum_mul_quotient_eq_iff_le_center`: cyclic normal Sylow coset and quotient inequalities.
- `Group.invOrderSum_eq_sum_divisors_natCard_powSolSet`, `Group.cyclicInvOrderSum_le_invOrderSum`, `Group.cyclicInvOrderSum_eq_invOrderSum_iff`: Azad--Khosravi--Rashidi cyclic minimization.
- `Group.invOrderSum_perm_fin_three`, `Group.invOrderSum_kleinFour`: concrete `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, close match* — Strict subgroup monotonicity, submultiplicativity with equality iff coprime orders, quotient and cyclic normal Sylow inequalities, Frobenius–Euler formula, and cyclic minimization m(C_{|G|}) ≤ m(G) with equality iff G is cyclic. (11 declarations; Amiri, Jafarian Amiri & Isaacs 2009; Baniasad Azad & Khosravi 2021)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Amiri, Jafarian Amiri & Isaacs 2009](https://doi.org/10.1080/00927870802502530), *Sums of Element Orders in Finite Groups*; [Baniasad Azad & Khosravi 2021](https://doi.org/10.4153/s0008439521000047), *On two conjectures about the sum of element orders*


### Herzog--Longobardi--Maj Exact Upper Bound for Non-Cyclic Finite Groups

`PaperLib.GroupTheory.ElementOrderSum.NonCyclicBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ElementOrderSum/NonCyclicBound.lean) · 23 public theorems · 3 definitions · 1,083 lines

Flags: 1 formalization caveat

Formalization of the Herzog--Longobardi--Maj (2018) sharp upper bound on the normalized element-order sum $\psi'(G) = \psi(G) / \psi(C_{|G|})$ of a non-cyclic finite group $G$ in terms of the smallest prime divisor $q = \mathrm{minFac}(|G|)$ of its order, together with the complete characterization of groups attaining equality and the universal $7 / 11$ bound.

**Main declarations**

- `Nat.nonCyclicElementOrderBound`, `Real.nonCyclicElementOrderBound`: the Herzog--Longobardi--Maj bound function $f(q) = \frac{((q^2 - 1) q + 1)(q + 1)}{q^5 + 1}$ over $\mathbb{Q}$ and $\mathbb{R}$, with `_def`, `_natCast`, evaluations at $2$ and $3$, strict antitonicity on $[2, \infty)$, and the upper bound $f(x) < 1 / (x - 1)$.
- `Group.not_isCyclic_zmod_prime_prod`, `Group.normalizedElementOrderSum_zmod_prime_prod`: elementary abelian groups $C_q \times C_q$ ($q$ prime) are non-cyclic and attain $\psi' = f(q)$.
- `Group.exists_isCyclic_normal_sylow_three_of_card_eq_two_pow_mul_three_pow`: every non-cyclic finite group of order $2^a 3^b$ ($a, b \ge 1$) with $\psi'(G) \ge 37 / 63$ has a cyclic normal Sylow $3$-subgroup.
- `Group.normalizedElementOrderSum_le_nonCyclicElementOrderBound`, `Group.normalizedElementOrderSum_eq_nonCyclicElementOrderBound_iff`: the exact bound $\psi'(G) \le f(\mathrm{minFac}(|G|))$ for non-cyclic finite groups and its equality characterization $G \simeq^* (C_q \times C_q) \times C_m$ with $\gcd(m, q!) = 1$.
- `Group.normalizedElementOrderSum_le_seven_div_eleven`, `Group.normalizedElementOrderSum_eq_seven_div_eleven_iff`: the universal $7 / 11$ upper bound for non-cyclic finite groups and its equality characterization $G \simeq^* (C_2 \times C_2) \times C_m$ with $m$ odd.
- `Group.normalizedElementOrderSum_lt_one_div_minFac_sub_one`, `Group.minFac_card_eq_two_of_not_isCyclic_of_one_half_le`, `Group.two_dvd_card_of_not_isCyclic_of_one_half_le`: strict $1 / (q - 1)$ bound and even-order consequences of $\psi'(G) \ge 1 / 2$ for non-cyclic finite groups.
- `Group.normalizedElementOrderSum_zmod_two_prod_eq_bound`, `Group.normalizedElementOrderSum_zmod_three_prod`: concrete `[Nontrivial]` non-cyclic witnesses attaining $f(2) = 7 / 11$ and $f(3) = 25 / 61$.

**Literature-linked results**

- *theorem, exact match* — Herzog–Longobardi–Maj (2018) theorem: every non-cyclic finite group G satisfies ψ'(G) ≤ f(minFac |G|) ≤ 7/11, with complete characterization of equality (G ≅ C_q × C_q × C_m, gcd(q, m) = 1; and 7/11 at q = 2). (9 declarations; Herzog, Longobardi & Maj 2018; Amiri, Jafarian Amiri & Isaacs 2009)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Herzog, Longobardi & Maj 2018](https://doi.org/10.1016/j.jpaa.2017.07.015), *An exact upper bound for sums of element orders in non-cyclic finite groups*; [Amiri, Jafarian Amiri & Isaacs 2009](https://doi.org/10.1080/00927870802502530), *Sums of Element Orders in Finite Groups*


### Relative Element-Order Sums Modulo a Subgroup

`PaperLib.GroupTheory.ElementOrderSum.Relative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ElementOrderSum/Relative.lean) · 32 public theorems · 1 definitions · 556 lines

Flags: 1 formalization caveat

For a group $G$ and a subgroup $H \le G$, the relative element-order sum $\psi_H(G) = \sum_{x \in G} \mathrm{ord}_H(x)$ sums the relative return exponents `H.relOrder x` ($[\langle x \rangle : \langle x \rangle \cap H]$) across $G$ when $G$ is finite (and equals $0$ when $G$ is infinite). It specializes to $\psi(G)$ at $H = \bot$ and to $|G|$ at $H = \top$, reverses subgroup inclusions on finite groups, satisfies the unconditional normal quotient formula $\psi_H(G) = |H|\,\psi(G / H)$ when $H \unlhd G$, and characterizes trivial cyclic intersections $\langle x \rangle \cap H = \bot$ ($x \notin H$) via equality in $\psi_H(G) \le |H| + \psi(G) - \psi(H)$.

**Main declarations**

- `Subgroup.relElementOrderSum`, `Subgroup.relElementOrderSum_def`, `Subgroup.relElementOrderSum_eq_sum`, `Subgroup.relElementOrderSum_of_infinite`, `Subgroup.relElementOrderSum_bot`, `Subgroup.relElementOrderSum_top`, `Subgroup.relElementOrderSum_map_mulEquiv`, `Subgroup.relElementOrderSum_congr`, `Subgroup.relElementOrderSum_conj_smul`, `Subgroup.relElementOrderSum_pos`, `Subgroup.card_le_relElementOrderSum`, `Subgroup.relElementOrderSum_anti`: definition, boundary specializations, isomorphism/conjugacy invariance, positivity, cardinality lower bound, and subgroup antitonicity.
- `Subgroup.relOrder_mul_natCard_zpowers_inf`, `Subgroup.relOrder_eq_orderOf_iff`, `Subgroup.relOrder_eq_orderOf_div_natCard_zpowers_inf`, `Subgroup.relOrder_eq_orderOf_div_of_finite`, `Subgroup.relOrder_le_orderOf`, `Subgroup.relOrder_le_orderOf_of_finite`, `Subgroup.relOrder_lt_orderOf_iff`: unconditional and finite-order cyclic-intersection formulas comparing `H.relOrder x` with `orderOf x`.
- `Monoid.elementOrderSum_le_of_subgroup`, `Subgroup.relElementOrderSum_eq_card_add_sum_compl`, `Subgroup.relElementOrderSum_eq_card_add_sum_orderOf_div`, `Monoid.elementOrderSum_eq_subgroup_add_sum_compl`, `Subgroup.relElementOrderSum_le_card_add_sub`, `Subgroup.relElementOrderSum_eq_card_add_sub_iff`: complement decompositions and the isolation characterization $\langle x \rangle \cap H = \bot$ for all $x \notin H$.
- `Subgroup.relElementOrderSum_eq_card_mul_quotient`, `Subgroup.card_mul_quotient_sub_one_le_elementOrderSum_sub`, `Subgroup.elementOrderSum_sub_eq_card_mul_quotient_sub_one_iff`: unconditional normal-subgroup quotient identity $\psi_H(G) = |H|\,\psi(G / H)$ and normal isolation inequality.
- `Subgroup.multiplicativeZModFour_relElementOrderSum_witness`, `Subgroup.permFinThree_swap_relElementOrderSum_witness`, `Subgroup.permFinThree_alternating_relElementOrderSum_witness`: concrete `[Nontrivial]` evaluations on $C_4$ and $S_3$.

**Literature-linked results**

- *theorem, close match* — Specialization to ψ(G) at H = ⊥ and |G| at H = ⊤, antitonicity in H, normal-quotient identity ψ_N(G) = |N| ψ(G/N), and the inequality |N|(ψ(G/N) - 1) ≤ ψ(G) - ψ(N). (9 declarations; Amiri, Jafarian Amiri & Isaacs 2009; Herzog, Longobardi & Maj 2021)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Amiri, Jafarian Amiri & Isaacs 2009](https://doi.org/10.1080/00927870802502530), *Sums of Element Orders in Finite Groups*; [Herzog, Longobardi & Maj 2021](https://doi.org/10.1016/j.jpaa.2020.106531), *The second maximal groups with respect to the sum of element orders*


### Sums of Element Orders on Specific Finite Groups and Maximal-Cyclic $2$-Groups

`PaperLib.GroupTheory.ElementOrderSum.SpecificGroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ElementOrderSum/SpecificGroups.lean) · 27 public theorems · 0 definitions · 641 lines

Exact evaluations of `Monoid.elementOrderSum` ($\psi$) and `Group.normalizedElementOrderSum` ($\psi'$) on canonical small finite groups ($S_3$, $A_4$, $A_5$, $Q_8$), proper-subgroup ratio bounds for $Q_8$ and $C_2 \times C_2$, and closed-form formulas for all five families of finite $2$-groups having a cyclic subgroup of index $2$: $C_2 \times C_{2^{n-1}}$, $M(2^n)$, $D_{2^n}$, $Q_{2^n}$, and $SD_{2^n}$.

**Main declarations**

- `Group.normalizedElementOrderSum_eq_of_card_eq_two_pow`: normalization helper for $2$-groups.
- `Group.elementOrderSum_perm_fin_three`, `Group.normalizedElementOrderSum_perm_fin_three`, `Group.elementOrderSum_alternatingGroup_fin_four`, `Group.normalizedElementOrderSum_alternatingGroup_fin_four`, `Group.elementOrderSum_alternatingGroup_fin_five`, `Group.normalizedElementOrderSum_alternatingGroup_fin_five`, `Group.elementOrderSum_quaternionGroup_two`, `Group.normalizedElementOrderSum_quaternionGroup_two`: exact values on $S_3$, $A_4$, $A_5$, $Q_8$.
- `Monoid.elementOrderSum_subgroup_quaternionGroup_two_div_card_le`, `Monoid.elementOrderSum_subgroup_zmod_two_prod_div_card_le`: proper-subgroup ratio bounds.
- `Monoid.three_mul_elementOrderSum_zmod_two_prod_two_pow`, `Group.normalizedElementOrderSum_zmod_two_prod_two_pow`: formulas for $C_2 \times C_{2^{n-1}}$.
- `ModularMaximalCyclicGroup.three_mul_elementOrderSum_two`, `ModularMaximalCyclicGroup.normalizedElementOrderSum_two`, `ModularMaximalCyclicGroup.three_mul_elementOrderSum_two_sub_three`, `ModularMaximalCyclicGroup.normalizedElementOrderSum_two_sub_three`: formulas for $M(2^n)$.
- `DihedralGroup.elementOrderSum`, `DihedralGroup.three_mul_elementOrderSum_two_pow`, `DihedralGroup.normalizedElementOrderSum_two_pow`: formulas for $D_m$ and $D_{2^n}$.
- `QuaternionGroup.elementOrderSum`, `QuaternionGroup.three_mul_elementOrderSum_two_pow`, `QuaternionGroup.normalizedElementOrderSum_two_pow`: formulas for $Q_m$ and $Q_{2^n}$.
- `SemidihedralGroup.three_mul_elementOrderSum`, `SemidihedralGroup.normalizedElementOrderSum`, `SemidihedralGroup.three_mul_elementOrderSum_sub_four`, `SemidihedralGroup.normalizedElementOrderSum_sub_four`: formulas for $SD_{2^n}$.

**Literature-linked results**

- *theorem, exact match* — Exact evaluations of ψ(G) and ψ'(G) on S₃, A₄, A₅, Q₈, D_{2n}, Q_{2^n}, and all five maximal-cyclic 2-group families. (14 declarations; Amiri, Jafarian Amiri & Isaacs 2009; Jafarian Amiri 2013; Shen, Chen & Wu 2015; Herzog, Longobardi & Maj 2018)

**Sources**: Gorenstein 2007, *Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Amiri, Jafarian Amiri & Isaacs 2009](https://doi.org/10.1080/00927870802502530), *Sums of Element Orders in Finite Groups*; [Jafarian Amiri 2013](https://doi.org/10.1080/00927872.2011.653070), *Second Maximum Sum of Element Orders of Finite Nilpotent Groups*; [Shen, Chen & Wu 2015](https://doi.org/10.1080/00927872.2014.900686), *On Groups with the Second Largest Value of the Sum of Element Orders*; [Herzog, Longobardi & Maj 2018](https://doi.org/10.1016/j.jpaa.2017.07.015), *An exact upper bound for sums of element orders in non-cyclic finite groups*; [Herzog, Longobardi & Maj 2018](https://doi.org/10.1016/j.jalgebra.2018.06.015), *Two new criteria for solvability of finite groups*


