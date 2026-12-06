# Order Of Element

Area `PaperLib.GroupTheory.OrderOfElement` of DeepMind's PaperLib: 14 modules, 330 public theorems, 44 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CycleCoeffElemOrderInterop/CycleOrderBridge` | 47 | Cycle Coefficients, Monodromy, Partition-LCM Orders, and Torsion Coloring Weights |
| `ElementOrderMean/Basic` | 72 | Element-Order Means: Core Theory, Monotonicity, and Benchmark Evaluations |
| `ElementOrderMean/IndexCriteria` | 10 | Index-Based Structural Criteria for Element-Order Mean Ratios |
| `ElementOrderMean/SemidirectProd` | 27 | Semidirect-Product Element-Order Means, Real Monotonicity, and $p$-Nilpotency Criteria |
| `ElementOrderMean/SimpleCyclicIndex` | 4 | Small-Index Cyclic Subgroups of Simple Groups and Solvability Above $A_5$ |
| `ElementOrderMean/SmallOrderBounds` | 6 | Permutation, $\mathrm{PSL}_2(\mathbb{F}_q)$, and $A_5$ Automorphism Order Bounds |
| `ElementOrderMean/SumDihedralCriteria` | 8 | Structure of Finite Groups Exceeding the Dihedral Arithmetic Element-Order Mean Ratio |
| `Order/TSolvable` | 1 | $T$-Solvable Groups, the Frobenius Criterion, and Coprime Prime-Graph Obstructions |
| `OrderBijection` | 11 | Order-Dividing Bijections onto Cyclic Groups |
| `PrimeCoprimeGraph` | 24 | Prime-Coprime Graphs of Groups |
| `PrimeGraphLucidoShen/ElementOrderBounds` | 34 | Maximum Element Orders, Brauer–Fowler Bounds, Exponent-3 Nilpotency, and the $A_5$ Prime Graph |
| `PrimeGraphLucidoShen/PrimeGraphFrobenius` | 14 | Gruenberg–Kegel Prime Graphs and Involution Structure of Frobenius Groups |
| `QuaternionOrderSpecInterop/QuaternionOrderSpectrum` | 44 | Unique Involution, Element-Order Spectrum, and Dedekind/Hamiltonian Classification of `Q_{4n}` |
| `SpectrumFrobenius/SpectrumCauchyFrobenius` | 28 | Frobenius Counting, Totient Cyclicity Criteria, and EPPO Groups |

### Cycle Coefficients, Monodromy, Partition-LCM Orders, and Torsion Coloring Weights

`PaperLib.GroupTheory.OrderOfElement.CycleCoeffElemOrderInterop.CycleOrderBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OrderOfElement/CycleCoeffElemOrderInterop/CycleOrderBridge.lean) · 47 public theorems · 0 definitions · 936 lines

This module relates permutation cycle coefficients and monodromy (`Equiv.Perm.cycleCoeff`, `Equiv.Perm.monodromy` from `TauCeti.GroupTheory.Perm.Cycle.Coeff`), cycle-type partitions and element orders (`Equiv.Perm.lcm_parts_partition`, `Equiv.Perm.fullCycleType_eq_sum_subtypePerm`), domain-action stabilizers (`MulAction.stabilizer Gᵈᵐᵃ φ`), and Pólya coloring weights (`MulAction.coloringWeight`, `MulAction.smul_eq_self_iff_sameCycle` from `PaperLib.Combinatorics.Permutation.BoxMovePolyaCycleInterop.PolyaWeightBridge`).

**Main results**

- **Cycle coefficients, monodromy, and element orders**: `minimalPeriod_dvd_orderOf`, `minimalPeriod_dvd_lcm_parts_partition`, `orderOf_toPerm_dvd_orderOf`, `orderOf_toPerm_eq_orderOf_of_faithfulSMul`, `lcm_parts_partition_toPerm_dvd_orderOf`, `lcm_parts_partition_toPerm_eq_orderOf_of_faithfulSMul`, `minimalPeriod_toPerm_dvd_orderOf`, `orderOf_toPerm_dvd_card`, `lcm_parts_partition_toPerm_dvd_card`, `cycleCoeff_add`, `cycleCoeff_minimalPeriod_add`, `cycleCoeff_add_minimalPeriod`, `cycleCoeff_mul_minimalPeriod`, `cycleCoeff_eq_monodromy_pow_mul_mod`, `cycleCoeff_eq_monodromy_pow_of_minimalPeriod_dvd`, `cycleCoeff_monodromy_orderOf_dvd`, `cycleCoeff_orderOf_eq_monodromy_pow`, `cycleCoeff_lcm_parts_partition`, `cycleCoeff_eq_one_of_monodromy_eq_one`, `cycleCoeff_orderOf_eq_one_of_monodromy_eq_one`, `prod_cycleCoeff_eq_prod_pow`, `prod_cycleCoeff_coloringWeight_eq_pow`.
- **Fixed colorings, stabilizers, and fiber cycle types**: `cycleCoeff_eq_pow_of_smul_eq_self`, `monodromy_eq_pow_of_smul_eq_self`, `prod_monodromy_sameCycleQuotient_eq_coloringWeight`, `coloringWeight_eq_prod_sameCycleQuotient_of_smul_eq_self`, `orderOf_domMulAct_eq`, `mem_stabilizer_domMulAct_iff_sameCycle`, `apply_toPerm_eq_of_mem_stabilizer`, `pow_mem_stabilizer_domMulAct_iff`, `pow_orderOf_toPerm_mem_stabilizer`, `pow_lcm_parts_partition_mem_stabilizer`, `pow_orderOf_group_mem_stabilizer`, `stabilizer_domMulAct_eq_bot_of_injective`, `orderOf_stabilizer_lcm_dvd`, `card_stabilizer_domMulAct_perm_eq`, `fullCycleType_eq_sum_subtypePerm_of_mem_stabilizer`, `orderOf_toPerm_eq_lcm_subtypePerm_of_mem_stabilizer`.
- **Torsion coloring weights and monodromy triviality**: `coloringWeight_pow_eq_one_of_forall_pow_eq_one`, `coloringWeight_pow_orderOf_eq_one_simp`, `coloringWeight_apply_pow_orderOf_eq_one`, `coloringWeight_pow_orderOf_group_eq_one`, `coloringWeight_pow_card_eq_one`, `coloringWeight_pow_lcm_parts_partition_eq_one`, `coloringWeight_eq_one_of_monodromy_eq_one`, `coloringWeight_eq_one_of_smul_eq_self_of_pow_minimalPeriod`.
- **Identity cycle entropy**: `cycleEntropy_perm_one_pos`.

**Literature-linked results**

- *theorem, close match* — Bridges permutation cycle-partition lcm orders, cycle coefficients and monodromy, stabilizer fiber cycle types, and torsion exponents of Polya coloring weights. (8 declarations; Pólya 1937; Sagan 2001)

**Sources**: [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3), *Finite Permutation Groups*; [Pólya 1937](https://doi.org/10.1007/bf02546665), *Kombinatorische Anzahlbestimmungen für Gruppen, Graphen und chemische Verbindungen*


### Element-Order Means: Core Theory, Monotonicity, and Benchmark Evaluations

`PaperLib.GroupTheory.OrderOfElement.ElementOrderMean.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OrderOfElement/ElementOrderMean/Basic.lean) · 72 public theorems · 3 definitions · 1,381 lines

Flags: 3 formalization caveats

Foundational theory of the product of element orders $\rho(M) = \prod_{x \in M} \mathrm{ord}(x)$ of a finite monoid $M$, the arithmetic mean ratio $\psi''(G) = \psi(G) / |G|^2 \in \mathbb{Q}$, and the geometric mean ratio $l(G) = \rho(G)^{1 / |G|} / |G| \in \mathbb{R}$ of a finite group $G$, proved unconditionally under standard Lean axioms in `namespace PaperLib.GroupTheory.OrderOfElement`.

**Main definitions**

- `PaperLib.GroupTheory.OrderOfElement.elementOrderProd`: the element-order product $\rho(M) = \prod_{x \in M} \mathrm{ord}(x)$ on finite monoids ($0$ on infinite monoids).
- `PaperLib.GroupTheory.OrderOfElement.elementOrderSumRatio`: the arithmetic mean ratio $\psi''(G) = \psi(G) / |G|^2 \in \mathbb{Q}$ of a group $G$.
- `PaperLib.GroupTheory.OrderOfElement.elementOrderProdRatio`: the geometric mean ratio $l(G) = \rho(G)^{1 / |G|} / |G| \in \mathbb{R}$ of a group $G$.

**Main results**

- Core `_def`/`_eq_prod`/`_eq_div`/`_of_infinite`/`_congr`/`_pos` APIs for `elementOrderProd`, `elementOrderSumRatio`, `elementOrderProdRatio`, and `elementOrderProd_bot`.
- `PaperLib.GroupTheory.OrderOfElement.elementOrderProdRatio_le_elementOrderSumRatio`, `PaperLib.GroupTheory.OrderOfElement.elementOrderSumRatio_lt_one`, `PaperLib.GroupTheory.OrderOfElement.elementOrderProdRatio_lt_one`, `PaperLib.GroupTheory.OrderOfElement.elementOrderSumRatio_le_one`, `PaperLib.GroupTheory.OrderOfElement.elementOrderProdRatio_le_one`: AM-GM comparison $l(G) \le \psi''(G)$ and strict upper bounds below $1$ on nontrivial finite groups.
- `PaperLib.GroupTheory.OrderOfElement.elementOrderProd_prod_of_coprime`, `PaperLib.GroupTheory.OrderOfElement.elementOrderSumRatio_prod_of_coprime`, `PaperLib.GroupTheory.OrderOfElement.elementOrderProdRatio_prod_of_coprime`, `PaperLib.GroupTheory.OrderOfElement.elementOrderSumRatio_eq_mul_of_normal_isComplement`, `PaperLib.GroupTheory.OrderOfElement.elementOrderProdRatio_eq_mul_of_normal_isComplement`: coprime direct-product and normal complement multiplicativity.
- `PaperLib.GroupTheory.OrderOfElement.elementOrderSumRatio_lt_quotient`, `PaperLib.GroupTheory.OrderOfElement.elementOrderProdRatio_lt_quotient`, `PaperLib.GroupTheory.OrderOfElement.elementOrderSumRatio_lt_subgroup_of_isCyclic`, `PaperLib.GroupTheory.OrderOfElement.elementOrderProdRatio_lt_subgroup_of_isCyclic`: strict quotient monotonicity and strict proper-subgroup monotonicity for finite cyclic groups.
- `exists_index_zpowers_lt_inv_of_elementOrderSumRatio_gt`, `exists_index_zpowers_lt_inv_of_elementOrderProdRatio_gt`, `exists_normal_isCyclic_sylow_of_elementOrderSumRatio_gt_inv`, `exists_normal_isCyclic_sylow_of_elementOrderProdRatio_gt_inv`: averaging principle and cyclic normal Sylow criterion above $p^{-1}$.
- `PaperLib.GroupTheory.OrderOfElement.elementOrderSumRatio_zmod_pow`, `PaperLib.GroupTheory.OrderOfElement.elementOrderProd_zmod_pow`, `PaperLib.GroupTheory.OrderOfElement.elementOrderProdRatio_zmod_pow`, `PaperLib.GroupTheory.OrderOfElement.elementOrderProd_dihedralGroup`, `PaperLib.GroupTheory.OrderOfElement.elementOrderProd_quaternionGroup`, `PaperLib.GroupTheory.OrderOfElement.elementOrderSumRatio_dihedral`, `PaperLib.GroupTheory.OrderOfElement.elementOrderProd_dihedral`, `PaperLib.GroupTheory.OrderOfElement.elementOrderProdRatio_dihedral`, `PaperLib.GroupTheory.OrderOfElement.elementOrderProdRatio_zmod_pow_bounds`, `PaperLib.GroupTheory.OrderOfElement.inv_lt_elementOrderProdRatio_dihedral`, `PaperLib.GroupTheory.OrderOfElement.inv_lt_elementOrderSumRatio_dihedral`, `PaperLib.GroupTheory.OrderOfElement.elementOrderSumRatio_of_card_prime_pow`, `PaperLib.GroupTheory.OrderOfElement.elementOrderProdRatio_of_card_prime_pow`, `PaperLib.GroupTheory.OrderOfElement.elementOrderProdRatio_prime_pow_bounds`: prime-power cyclic and dihedral $D_{2 p}$ closed forms and bounds.
- Exact evaluations of `elementOrderProd`, `elementOrderSumRatio`, and `elementOrderProdRatio` on $C_2 \times C_2$, $Q_8$, $S_3$, $A_4$, $A_5$, $S_4$, $S_5$, and `elementOrderProdRatio_perm_fin_three_prod_zmod_three_eq_dihedral_nine` ($l(S_3 \times C_3) = l(D_{18})$).

**Literature-linked results**

- *theorem, exact match* — AM–GM comparison l(G) ≤ ψ''(G), coprime multiplicativity, strict quotient monotonicity, cyclic-index averaging principle, and benchmark evaluations on C_{p^k}, D_{2n}, Q_{2^k}, S₃, A₄, A₅, S₄, S₅. (12 declarations; Di Domenico, Monetta & Noce 2023; Grazian, Monetta & Noce 2024; Tărnăuceanu 2020)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; Gorenstein 2007, *Finite Groups*; [Di Domenico, Monetta & Noce 2023](https://doi.org/10.1007/s10801-023-01222-w), *Upper bounds for the product of element orders of finite groups*; [Grazian, Monetta & Noce 2024](https://doi.org/10.1080/00927872.2024.2305283), *On the structure of finite groups determined by the arithmetic and geometric means of element orders*; [Tărnăuceanu 2020](https://doi.org/10.1007/s11856-020-2033-9), *Detecting structural properties of finite groups by the sum of element orders*


### Index-Based Structural Criteria for Element-Order Mean Ratios

`PaperLib.GroupTheory.OrderOfElement.ElementOrderMean.IndexCriteria` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OrderOfElement/ElementOrderMean/IndexCriteria.lean) · 10 public theorems · 0 definitions · 1,445 lines

Structural group-theoretic criteria derived from element-order arithmetic and geometric mean ratios $\psi''(G) = \psi(G) / |G|^2$ and $l(G) = \rho(G)^{1 / |G|} / |G|$ via the averaging principle for cyclic-subgroup index bounds, proved unconditionally under standard Lean axioms in `namespace PaperLib.GroupTheory.OrderOfElement`.

**Main declarations**

- `PaperLib.GroupTheory.OrderOfElement.isCyclic_of_elementOrderSumRatio_gt_zmod_two_prod`, `PaperLib.GroupTheory.OrderOfElement.isCyclic_of_elementOrderProdRatio_gt_zmod_two_prod`: cyclicity criteria above $C_2 \times C_2$.
- `isMulCommutative_of_elementOrderSumRatio_gt_quaternionGroup_two`, `isMulCommutative_of_elementOrderProdRatio_gt_quaternionGroup_two` (in `PaperLib.GroupTheory.OrderOfElement`): commutativity criteria above $Q_8$.
- `PaperLib.GroupTheory.OrderOfElement.isNilpotent_of_elementOrderSumRatio_gt_perm_fin_three`, `PaperLib.GroupTheory.OrderOfElement.isNilpotent_of_elementOrderProdRatio_gt_perm_fin_three`: nilpotency criteria above $S_3$.
- `isSupersolvable_of_elementOrderSumRatio_gt_alternatingGroup_fin_four`, `isSupersolvable_of_elementOrderProdRatio_gt_alternatingGroup_fin_four`, `isPNilpotent_two_of_elementOrderSumRatio_gt_alternatingGroup_fin_four`, `isPNilpotent_two_of_elementOrderProdRatio_gt_alternatingGroup_fin_four` (in `PaperLib.GroupTheory.OrderOfElement`): supersolvability and $2$-nilpotency criteria above $A_4$.

**Literature-linked results**

- *theorem, exact match* — Structural criteria detecting cyclicity (above C₂×C₂), commutativity (above Q₈), nilpotency (above S₃), supersolvability and 2-nilpotency (above A₄) via ψ''(G) and l(G). (10 declarations; Tărnăuceanu 2020; Baniasad Azad & Khosravi 2021; Grazian, Monetta & Noce 2024)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Tărnăuceanu 2020](https://doi.org/10.1007/s11856-020-2033-9), *Detecting structural properties of finite groups by the sum of element orders*; [Baniasad Azad & Khosravi 2021](https://doi.org/10.4153/s0008439521000047), *On two conjectures about the sum of element orders*; [Grazian, Monetta & Noce 2024](https://doi.org/10.1080/00927872.2024.2305283), *On the structure of finite groups determined by the arithmetic and geometric means of element orders*


### Semidirect-Product Element-Order Means, Real Monotonicity, and $p$-Nilpotency Criteria

`PaperLib.GroupTheory.OrderOfElement.ElementOrderMean.SemidirectProd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OrderOfElement/ElementOrderMean/SemidirectProd.lean) · 27 public theorems · 1 definitions · 1,446 lines

Flags: 1 formalization caveat

Exact semidirect-product formulas for the product of element orders $\rho(G)$ and geometric element-order mean ratio $l(G)$ of a finite group $G$, cyclic normal Sylow quotient bounds and nilpotent Sylow product decompositions, the auxiliary function $\theta_p(x)$ and the dichotomy for self-centralizing prime-order semidirect products $C_p \rtimes C_q$, real monotonicity bounds and the cyclic odd-order prime-divisor bound against $l(D_{2 p})$, and Frattini, $\pi$-core, and supersolvable $p$-nilpotency criteria under standard Lean axioms in `namespace PaperLib.GroupTheory.OrderOfElement`.

**Main declarations**

- `PaperLib.GroupTheory.OrderOfElement.elementOrderProd_eq_of_isComplement'_of_isCyclic_isPGroup` and `PaperLib.GroupTheory.OrderOfElement.elementOrderProd_eq_of_isCyclic_isPGroup_semidirect`: exact semidirect-product formulas for $\rho(G)$ when $G = P \rtimes H$ with $P \unlhd G$ a cyclic $p$-subgroup and $\gcd(p, |H|) = 1$.
- `PaperLib.GroupTheory.OrderOfElement.sylow_elementOrderProd_le_mul_pow_quotient`, `PaperLib.GroupTheory.OrderOfElement.sylow_elementOrderProd_eq_pow_quotient_iff_le_center`, `PaperLib.GroupTheory.OrderOfElement.sylow_elementOrderProdRatio_le_mul_quotient`, `PaperLib.GroupTheory.OrderOfElement.sylow_elementOrderProdRatio_eq_mul_quotient_iff_le_center`, `PaperLib.GroupTheory.OrderOfElement.elementOrderProdRatio_pi_of_pairwise_coprime`, `PaperLib.GroupTheory.OrderOfElement.elementOrderProdRatio_eq_prod_sylow_of_isNilpotent`: cyclic normal Sylow quotient inequalities with central equality characterizations, and coprime/nilpotent Sylow product decompositions.
- `PaperLib.GroupTheory.OrderOfElement.elementOrderTheta`, `PaperLib.GroupTheory.OrderOfElement.elementOrderTheta_def`, `PaperLib.GroupTheory.OrderOfElement.elementOrderTheta_zero_right`, `PaperLib.GroupTheory.OrderOfElement.elementOrderTheta_one_left`, `PaperLib.GroupTheory.OrderOfElement.elementOrderTheta_pos`, `PaperLib.GroupTheory.OrderOfElement.strictAntiOn_elementOrderTheta`, `PaperLib.GroupTheory.OrderOfElement.elementOrderProdRatio_eq_theta_mul_of_prime_card`, `elementOrderProdRatio_eq_theta_mul_of_prime_selfCentralizing`, `dihedral_or_bounds_of_prime_selfCentralizing_prime_complement` (in `PaperLib.GroupTheory.OrderOfElement`): the function $\theta_p(x) = p^{(-1 + p - p x) / (p x)}$, exact evaluation $l(G) = \theta_p(|H|) l(H)$ for self-centralizing $P \cong C_p$, and the $D_{2 p}$ vs. $(p^{-1}, l(D_{2 p}))$ dichotomy when $|H| = q$ is prime.
- `PaperLib.GroupTheory.OrderOfElement.strictMonoOn_rpow_neg_inv_sub_one`, `PaperLib.GroupTheory.OrderOfElement.strictAntiOn_dihedralProdRatio`, `PaperLib.GroupTheory.OrderOfElement.elementOrderProdRatio_dihedral_strictAnti`, `PaperLib.GroupTheory.OrderOfElement.strictAntiOn_dihedralOverPrimeProdRatio`, `PaperLib.GroupTheory.OrderOfElement.strictAntiOn_dihedralOverPrimeSumRatio`, `elementOrderProdRatio_gt_dihedral_of_odd_card_primeFactors_le` (in `PaperLib.GroupTheory.OrderOfElement`): real monotonicity theorems for $x^{-1 / (x - 1)}$, $l(D_{2 p})$, $l(D_{2 p}) / l(C_p)$, and $\psi''(D_{2 p}) / \psi''(C_p)$, and the lower bound $l(D_{2 p}) < l(G)$ for odd-order cyclic groups with at most $(p + 1) / 2$ prime factors.
- `PaperLib.GroupTheory.OrderOfElement.piCore_map_subtype_le_of_normal`, `PaperLib.GroupTheory.OrderOfElement.isPNilpotent_of_quotient_piCore`, `PaperLib.GroupTheory.OrderOfElement.isPNilpotent_of_quotient_frattini`, `PaperLib.GroupTheory.OrderOfElement.isPNilpotent_two_of_isSupersolvable`, `PaperLib.GroupTheory.OrderOfElement.not_isPNilpotent_dihedral`: hereditary $\pi$-core containment, $p$-nilpotency lifting across $G / O_{p'}(G)$ and $G / \Phi(G)$, $2$-nilpotency of finite supersolvable groups, and the sharpness witness on $D_{2 p}$.

**Literature-linked results**

- *theorem, close match* — Semidirect-product formulas for ρ(G) and l(G), cyclic normal Sylow quotient bounds, monotonicity of θ_p and dihedral ratios, and p-nilpotency criteria. (11 declarations; Grazian, Monetta & Noce 2024; Di Domenico, Monetta & Noce 2023)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; Gorenstein 2007, *Finite Groups*; [Grazian, Monetta & Noce 2024](https://doi.org/10.1080/00927872.2024.2305283), *On the structure of finite groups determined by the arithmetic and geometric means of element orders*; [Di Domenico, Monetta & Noce 2023](https://doi.org/10.1007/s10801-023-01222-w), *Upper bounds for the product of element orders of finite groups*


### Small-Index Cyclic Subgroups of Simple Groups and Solvability Above $A_5$

`PaperLib.GroupTheory.OrderOfElement.ElementOrderMean.SimpleCyclicIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OrderOfElement/ElementOrderMean/SimpleCyclicIndex.lean) · 4 public theorems · 3 definitions · 1,116 lines

Flags: 5 results depend on megatheorems

CFSG characterization of finite nonabelian simple groups admitting a cyclic subgroup of index at most $18$ (forcing $T \simeq^* A_5$ and $|T| = 60$), together with the resulting solvability criteria for finite groups satisfying $\psi''(A_5) < \psi''(G)$ or $l(A_5) < l(G)$, in `namespace PaperLib.GroupTheory.OrderOfElement`.

**Main results**

- `isNonabelianSimple_nonempty_mulEquiv_alternatingGroup_fin_five_of_isCyclic_index_le`, `PaperLib.GroupTheory.OrderOfElement.isNonabelianSimple_natCard_eq_sixty_of_isCyclic_index_le`: CFSG classification of finite nonabelian simple groups with a cyclic subgroup of index at most $18$.
- `isSolvable_of_elementOrderSumRatio_gt_alternatingGroup_fin_five`, `isSolvable_of_elementOrderProdRatio_gt_alternatingGroup_fin_five`: CFSG solvability criteria for $\psi''(A_5) < \psi''(G)$ and $l(A_5) < l(G)$ (in `PaperLib.GroupTheory.OrderOfElement`).

**Literature-linked results**

- *theorem, exact match* — Every finite nonabelian simple group admitting a cyclic subgroup of index ≤ 18 is isomorphic to A₅ (order 60), proved via CFSG corollary machinery. (2 declarations; Kleidman & Liebeck 1990; Gorenstein, Lyons & Solomon 1994; Grazian, Monetta & Noce 2024)
- *theorem, exact match* — Solvability criteria: if ψ''(G) > ψ''(A₅) or l(G) > l(A₅), then the finite group G is solvable. (2 declarations; Baniasad Azad & Khosravi 2018; Herzog, Longobardi & Maj 2018; Tărnăuceanu 2020; Grazian, Monetta & Noce 2024)

**Sources**: [Gorenstein, Lyons & Solomon 1994](https://doi.org/10.1090/surv/040.1), *The Classification of the Finite Simple Groups*; [Gorenstein 1982](https://doi.org/10.1007/978-1-4684-8497-7), *Finite Simple Groups*; [Wilson, Conway & Norton 1985](https://openalex.org/W12766527), *ATLAS of Finite Groups*; [Kleidman & Liebeck 1990](https://doi.org/10.1017/cbo9780511629235), *The Subgroup Structure of the Finite Classical Groups*; [Grazian, Monetta & Noce 2024](https://doi.org/10.1080/00927872.2024.2305283), *On the structure of finite groups determined by the arithmetic and geometric means of element orders*; [Baniasad Azad & Khosravi 2018](https://doi.org/10.1016/j.jalgebra.2018.09.009), *A criterion for solvability of a finite group by the sum of element orders*; [Herzog, Longobardi & Maj 2018](https://doi.org/10.1016/j.jalgebra.2018.06.015), *Two new criteria for solvability of finite groups*; [Tărnăuceanu 2020](https://doi.org/10.1007/s11856-020-2033-9), *Detecting structural properties of finite groups by the sum of element orders*


### Permutation, $\mathrm{PSL}_2(\mathbb{F}_q)$, and $A_5$ Automorphism Order Bounds

`PaperLib.GroupTheory.OrderOfElement.ElementOrderMean.SmallOrderBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OrderOfElement/ElementOrderMean/SmallOrderBounds.lean) · 6 public theorems · 22 definitions · 1,240 lines

Landau element-order upper bounds on symmetric groups of degree at most $18$ ($g(6) = 6$, $g(7) = 12$, $g(18) = 210$), the uniform element-order upper bound $q + 1$ in $\mathrm{PSL}_2(\mathbb{F}_q)$, and the identification $|\mathrm{Aut}(A_5)| = 120$ and $S_5 \simeq* \mathrm{Aut}(A_5)$ under standard Lean axioms in `namespace PaperLib.GroupTheory.OrderOfElement`.

**Main definitions**

- `PaperLib.GroupTheory.OrderOfElement.mulAutAlternatingGroupFinFiveMulEquiv`: the conjugation isomorphism $S_5 \simeq* \mathrm{Aut}(A_5)$ (with application identity `PaperLib.GroupTheory.OrderOfElement.mulAutAlternatingGroupFinFiveMulEquiv_apply`).

**Main results**

- `PaperLib.GroupTheory.OrderOfElement.perm_orderOf_le_of_card_le_eighteen`, `PaperLib.GroupTheory.OrderOfElement.perm_orderOf_fin_six_le`, `PaperLib.GroupTheory.OrderOfElement.perm_orderOf_fin_seven_le`: Landau symmetric-group element-order upper bounds for $|X| \le 18$, $S_6$, and $S_7$.
- `PaperLib.GroupTheory.OrderOfElement.pslTwo_orderOf_le_card_add_one`: uniform bound $\mathrm{ord}(x) \le q + 1$ in $\mathrm{PSL}_2(\mathbb{F}_q)$.
- `PaperLib.GroupTheory.OrderOfElement.natCard_mulAut_alternatingGroup_fin_five`: $|\mathrm{Aut}(A_5)| = 120$.

**Literature-linked results**

- *theorem, narrower than source* — Explicit Landau maximal-order upper bounds on symmetric groups of degree ≤ 18: g(6) ≤ 6, g(7) ≤ 12, and g(n) ≤ 210 for n ≤ 18. (3 declarations; Massias, Nicolas & Robin 1989)
- *theorem, exact match* — Uniform element-order bound ord(g) ≤ q + 1 in PSL₂(𝔽_q), |Aut(A₅)| = 120, and conjugation action of S₅ ≃* Aut(A₅). (3 declarations; Gorenstein 2007; Dixon & Mortimer 1996)

**Sources**: Gorenstein 2007, *Finite Groups*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Massias, Nicolas & Robin 1989](https://doi.org/10.1090/s0025-5718-1989-0979940-4), *Effective Bounds for the Maximal Order of an Element in the Symmetric Group*


### Structure of Finite Groups Exceeding the Dihedral Arithmetic Element-Order Mean Ratio

`PaperLib.GroupTheory.OrderOfElement.ElementOrderMean.SumDihedralCriteria` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OrderOfElement/ElementOrderMean/SumDihedralCriteria.lean) · 8 public theorems · 0 definitions · 496 lines

Baniasad Azad–Khosravi (2021) structure theorems for finite groups $G$ satisfying $\psi''(G) > \psi''(D_{2 p})$ for an odd prime $p > 2$: supersolvability, commutativity of the derived subgroup $G'$, metabelianity $[G', G'] \le Z(G)$, $p$-nilpotency, normal complementation of $O_p(G)$ and $O_{p'}(G)$, direct-product decomposition $G \cong O_p(G) \times O_{p'}(G)$, and cyclicity of the $p$-core $O_p(G)$, proved under standard Lean axioms in `namespace PaperLib.GroupTheory.OrderOfElement`.

**Main declarations**

- `PaperLib.GroupTheory.OrderOfElement.isSupersolvable_of_elementOrderSumRatio_gt_dihedral`: supersolvability of $G$.
- `isMulCommutative_commutator_of_elementOrderSumRatio_gt_dihedral` (in `PaperLib.GroupTheory.OrderOfElement`): commutativity of $G' = [G, G]$.
- `commutator_commutator_le_center_of_elementOrderSumRatio_gt_dihedral` (in `PaperLib.GroupTheory.OrderOfElement`): central containment $[G', G'] \le Z(G)$.
- `PaperLib.GroupTheory.OrderOfElement.isPNilpotent_of_elementOrderSumRatio_gt_dihedral`: $p$-nilpotency of $G$.
- `isComplement'_pCore_piCore_of_elementOrderSumRatio_gt_dihedral` (in `PaperLib.GroupTheory.OrderOfElement`): complementation of $O_p(G)$ by $O_{p'}(G)$ in $G$.
- `PaperLib.GroupTheory.OrderOfElement.eq_pCore_mul_piCore_of_elementOrderSumRatio_gt_dihedral`: set factorization $G = O_p(G) \cdot O_{p'}(G)$.
- `mulEquiv_pCore_prod_piCore_of_elementOrderSumRatio_gt_dihedral` (in `PaperLib.GroupTheory.OrderOfElement`): group isomorphism $G \simeq^* O_p(G) \times O_{p'}(G)$.
- `PaperLib.GroupTheory.OrderOfElement.isCyclic_pCore_of_elementOrderSumRatio_gt_dihedral`: cyclicity of $O_p(G)$.

**Literature-linked results**

- *theorem, close match* — Structure theorems for finite groups satisfying ψ''(G) > ψ''(D_{2p}) for an odd prime p: supersolvability, abelian derived subgroup, p-nilpotency, direct product G ≅ O_p(G) × O_{p'}(G), and cyclicity of O_p(G). (8 declarations; Baniasad Azad & Khosravi 2021; Tărnăuceanu 2020; Grazian, Monetta & Noce 2024)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Baniasad Azad & Khosravi 2021](https://doi.org/10.4153/s0008439521000047), *On two conjectures about the sum of element orders*; [Tărnăuceanu 2020](https://doi.org/10.1007/s11856-020-2033-9), *Detecting structural properties of finite groups by the sum of element orders*; [Grazian, Monetta & Noce 2024](https://doi.org/10.1080/00927872.2024.2305283), *On the structure of finite groups determined by the arithmetic and geometric means of element orders*


### $T$-Solvable Groups, the Frobenius Criterion, and Coprime Prime-Graph Obstructions

`PaperLib.GroupTheory.OrderOfElement.Order.TSolvable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OrderOfElement/Order/TSolvable.lean) · 1 public theorems · 0 definitions · 878 lines

This module proves the Frobenius-criterion prime-graph complement obstruction for finite strictly $T$-solvable groups (together with private `[Nontrivial]` sanity checks on $A_7$ and $C_{11} \times A_7$), building on:

- `PaperLib.GroupTheory.Order.TSolvable.Core`: `Group.IsTSolvable`, `Group.IsStrictlyTSolvable`, closure API, and `Group.SatisfiesFrobeniusCriterion`.
- `PaperLib.GroupTheory.Order.TSolvable.BurnsidePGroup`: Burnside's theorem for finite $p$-groups without a $C_p \times C_p$ subgroup and the fixed-point-free coprime action obstruction `IsPGroup.satisfiesFrobeniusCriterion_of_fixedPointFree_act`.
- `PaperLib.GroupTheory.Order.TSolvable.AlternatingAut`: $\mathrm{Aut}(A_n) \cong S_n$ and $\pi(A_n) = \pi(S_n) = \pi(\mathrm{Aut}(A_n))$ for $n \ge 7$.

**Main results**

- `PaperLib.GroupTheory.OrderOfElement.primeGraphCompl_not_adj_of_not_satisfiesFrobeniusCriterion`: if $G$ is a finite strictly $T$-solvable group ($T$ finite nonabelian simple with $\pi(T) = \pi(\mathrm{Aut}(T))$), $r \in \pi(T)$ is a prime whose Sylow $r$-subgroups in $T$ fail the Frobenius criterion, and $p \in \pi(G) \setminus \pi(T)$, then $r$ and $p$ are non-adjacent in $\overline{\Gamma}(G)$ (i.e. $r p \in \omega(G)$).

**Literature-linked results**

- *theorem, close match* — Proves the Frobenius-criterion prime-graph-complement non-adjacency obstruction for strictly T-solvable finite groups. (1 declaration; Williams 1981; Lucido 1999)

**Sources**: Gorenstein 2007, *Finite Groups*; [Manz & Wolf 1993](https://doi.org/10.1017/cbo9780511525971), *Representations of Solvable Groups*; [Williams 1981](https://doi.org/10.1016/0021-8693(81)90218-0), *Prime graph components of finite groups*; [Lucido 1999](https://doi.org/10.1515/jgth.1999.011), *The diameter of the prime graph of a finite group*


### Order-Dividing Bijections onto Cyclic Groups

`PaperLib.GroupTheory.OrderOfElement.OrderBijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OrderOfElement/OrderBijection.lean) · 11 public theorems · 1 definitions · 987 lines

This module develops order-dividing maps and bijections between finite groups and cyclic groups: an equivalence $f : G \simeq C_{|G|}$ such that $\mathrm{ord}(x) \mid \mathrm{ord}(f(x))$ for every $x \in G$.

**Main declarations**

- `PaperLib.Group.IsOrderDividingMap`, `PaperLib.Group.isOrderDividingMap_def`, `PaperLib.Group.isOrderDividingMap_iff`, `PaperLib.Group.elementOrderSum_le_of_equiv_orderOf_dvd`.
- `PaperLib.Group.exists_equiv_orderOf_dvd_of_isSolvable`: Ladisch's order-dividing bijection theorem for all finite solvable groups.
- `PaperLib.Group.exists_equiv_orderOf_dvd_alternatingGroup_fin_five`: non-solvable base case on $A_5$.
- `PaperLib.Group.not_nonempty_equiv_zmod_multiplicative_nat_fun_zmod_two`, `PaperLib.Group.not_exists_equiv_orderOf_eq_perm_fin_three`, `PaperLib.Group.not_nonempty_mulEquiv_perm_fin_three_zmod_six`: sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Proves element-order-sum monotonicity under order-dividing bijections, existence of order-dividing bijections onto cyclic groups for all finite solvable groups and A_5, and sharpness counterexamples. (5 declarations; Amiri, Jafarian Amiri & Isaacs 2009; Herzog, Longobardi & Maj 2018)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Manz & Wolf 1993](https://doi.org/10.1017/cbo9780511525971), *Representations of Solvable Groups*; [Amiri, Jafarian Amiri & Isaacs 2009](https://doi.org/10.1080/00927870802502530), *Sums of Element Orders in Finite Groups*; [Herzog, Longobardi & Maj 2018](https://doi.org/10.1016/j.jpaa.2017.07.015), *An exact upper bound for sums of element orders in non-cyclic finite groups*


### Prime-Coprime Graphs of Groups

`PaperLib.GroupTheory.OrderOfElement.PrimeCoprimeGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OrderOfElement/PrimeCoprimeGraph.lean) · 24 public theorems · 3 definitions · 328 lines

Flags: 1 formalization caveat

This module develops the foundational theory of the prime-coprime graph (also known as the coprime order graph) `PaperLib.Group.primeCoprimeGraph G` of a group `G`, together with the set `PaperLib.Group.primeIdentitySet G` of elements of order `1` or prime order:

1. **Prime-coprime graph (`PaperLib.Group.primeCoprimeGraph`)**: for any `[Group G]`, two distinct elements `u, v : G` are adjacent if and only if `gcd (orderOf u) (orderOf v)` is either `1` or a prime. Establishes identity adjacency, diameter-`2` connectedness (`PaperLib.Group.connected_primeCoprimeGraph`), and functorial graph isomorphisms from group isomorphisms (`PaperLib.MulEquiv.primeCoprimeGraphIso`).
2. **Prime-order and identity set (`PaperLib.Group.primeIdentitySet`)**: defines $P(G) = \{g \in G \mid \mathrm{ord}(g) = 1 \text{ or } \mathrm{ord}(g) \text{ is prime}\}$, connects it to prime factors of $|G|$ for finite groups, proves every element of $P(G)$ is a universal vertex of `primeCoprimeGraph G` (`PaperLib.Group.isUniversal_of_mem_primeIdentitySet`) and hence $P(G)$ induces a clique (`PaperLib.Group.isClique_primeCoprimeGraph_primeIdentitySet`).
3. **Completeness characterization (Adhikari–Banerjee)**: proves that `primeCoprimeGraph G = ⊤` if and only if every element of `G` belongs to `primeIdentitySet G` (`PaperLib.Group.primeCoprimeGraph_eq_top_iff`), and specializes to finite groups without elements of composite order (`PaperLib.Group.primeCoprimeGraph_eq_top_iff_no_composite_order`), alongside concrete nontrivial witnesses on `Multiplicative (ZMod 3)`, `Multiplicative (ZMod 4)`, and `Multiplicative (ZMod 6)`.

**Main declarations**

- `PaperLib.Group.primeCoprimeGraph`, `PaperLib.Group.primeCoprimeGraph_def`, `PaperLib.Group.primeCoprimeGraph_adj`, `PaperLib.Group.primeCoprimeGraph_adj_one_left`, `PaperLib.Group.primeCoprimeGraph_adj_one_right`, `PaperLib.Group.connected_primeCoprimeGraph`.
- `PaperLib.MulEquiv.primeCoprimeGraphIso`, `PaperLib.MulEquiv.primeCoprimeGraphIso_apply`, `PaperLib.MulEquiv.primeCoprimeGraphIso_symm_apply`, `PaperLib.MulEquiv.primeCoprimeGraphIso_refl`, `PaperLib.MulEquiv.primeCoprimeGraphIso_symm`, `PaperLib.MulEquiv.primeCoprimeGraphIso_trans`.
- `PaperLib.Group.primeIdentitySet`, `PaperLib.Group.primeIdentitySet_def`, `PaperLib.Group.mem_primeIdentitySet_iff`, `PaperLib.Group.one_mem_primeIdentitySet`, `PaperLib.Group.mem_primeIdentitySet_iff_mem_primeFactors`, `PaperLib.Group.mem_primeIdentitySet_map_iff`, `PaperLib.Group.isUniversal_of_mem_primeIdentitySet`, `PaperLib.Group.isClique_primeCoprimeGraph_primeIdentitySet`.
- `PaperLib.Group.primeCoprimeGraph_eq_top_iff`, `PaperLib.Group.primeCoprimeGraph_eq_top_iff_no_composite_order`, `PaperLib.Group.primeCoprimeGraph_zmod_three_eq_top`, `PaperLib.Group.primeCoprimeGraph_zmod_four_ne_top`, `PaperLib.Group.mem_primeIdentitySet_zmod_six`, `PaperLib.Group.not_mem_primeIdentitySet_zmod_four`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Ma, Wei & Yang 2014](https://doi.org/10.22108/ijgt.2014.4363), *The coprime graph of a group*; [Cameron & Ghosh 2011](https://doi.org/10.1016/j.disc.2010.02.011), *The power graph of a finite group*


### Maximum Element Orders, Brauer–Fowler Bounds, Exponent-3 Nilpotency, and the $A_5$ Prime Graph

`PaperLib.GroupTheory.OrderOfElement.PrimeGraphLucidoShen.ElementOrderBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OrderOfElement/PrimeGraphLucidoShen/ElementOrderBounds.lean) · 34 public theorems · 4 definitions · 1,211 lines

This module develops element-order bounds, involution parity, the Brauer–Fowler theorem, the Levi–van der Waerden theorem for exponent `3`, and the spectrum and prime graph of `A_5`, building unconditionally under standard Lean axioms on `Monoid.orderSpectrum`, `Monoid.primeSpectrum`, and `Monoid.primeGraph` in `namespace PaperLib.GroupTheory.OrderOfElement`:

1. **Maximum element order**: `maxElementOrder` (`sSup (Monoid.orderSpectrum G)`) for a group `G`, with order bounds, exponent comparison, nilpotent equality with `Monoid.exponent`, cyclic characterization, and `MulEquiv` invariance.
2. **Involution parity and the Brauer–Fowler theorem (1955)**: odd count of involutions in every even-order finite group via inverse pairing, existence of a non-identity element with centralizer index at most `|C_G(t)|^2` for any involution `t : G`, and the finite simple-group cardinality bound `|G| ≤ (|C_G(t)|^2)!`.
3. **Element-order bounds on nilpotency class and $A_5$**: commutativity and nilpotency class at most `1` when `maxElementOrder G ≤ 2`, the Levi–van der Waerden theorem (1933) that every group satisfying `g ^ 3 = 1` for all `g` is `2`-Engel and nilpotent of class at most `3`, and the complete order spectrum `{1, 2, 3, 5}` and edgeless disconnected prime graph of `alternatingGroup (Fin 5)`.

**Main definitions**

- `PaperLib.GroupTheory.OrderOfElement.maxElementOrder`: the supremum `sSup (Monoid.orderSpectrum G) : ℕ`.

**Main results**

- `PaperLib.GroupTheory.OrderOfElement.maxElementOrder_le_iff`, `PaperLib.GroupTheory.OrderOfElement.maxElementOrder_eq_one_iff`, `PaperLib.GroupTheory.OrderOfElement.maxElementOrder_eq_exponent_of_isNilpotent`, `PaperLib.GroupTheory.OrderOfElement.maxElementOrder_eq_natCard_iff_isCyclic`, `PaperLib.GroupTheory.OrderOfElement.maxElementOrder_eq_of_mulEquiv`: semantic API for maximum element orders in finite groups.
- `PaperLib.GroupTheory.OrderOfElement.odd_natCard_involutions_of_even`, `PaperLib.GroupTheory.OrderOfElement.even_natCard_iff_exists_involution`: parity of the involution count in finite groups of even order.
- `PaperLib.GroupTheory.OrderOfElement.exists_ne_one_centralizer_index_le_sq`, `PaperLib.GroupTheory.OrderOfElement.involutionParity_brauerFowler_centralizerBound`, `PaperLib.GroupTheory.OrderOfElement.natCard_le_factorial_sq_centralizer_of_isSimpleGroup`: the Brauer–Fowler centralizer index bound and finite simple-group cardinality bound.
- `isNilpotent_and_nilpotencyClass_le_one_of_maxElementOrder_le_two`, `commutator_right_self_eq_one_of_pow_three_eq_one`, `commutator_four_eq_one_of_pow_three_eq_one`, `isNilpotent_and_nilpotencyClass_le_three_of_pow_three_eq_one`, `PaperLib.GroupTheory.OrderOfElement.shenShi_maxElementOrder_bounds_groupClass`: element-order nilpotency class bounds and the Levi–van der Waerden theorem for exponent `3`.
- `PaperLib.GroupTheory.OrderOfElement.orderSpectrum_alternatingGroup_fin_five`, `PaperLib.GroupTheory.OrderOfElement.primeSpectrum_alternatingGroup_fin_five`, `PaperLib.GroupTheory.OrderOfElement.maxElementOrder_alternatingGroup_fin_five`, `PaperLib.GroupTheory.OrderOfElement.primeGraph_alternatingGroup_fin_five_eq_bot`, `PaperLib.GroupTheory.OrderOfElement.not_connected_primeGraph_alternatingGroup_fin_five`: order spectrum, prime spectrum, and Gruenberg–Kegel prime graph of `alternatingGroup (Fin 5)`.

**Sources**: Gorenstein 2007, *Finite Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Gruenberg–Kegel Prime Graphs and Involution Structure of Frobenius Groups

`PaperLib.GroupTheory.OrderOfElement.PrimeGraphLucidoShen.PrimeGraphFrobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OrderOfElement/PrimeGraphLucidoShen/PrimeGraphFrobenius.lean) · 14 public theorems · 0 definitions · 558 lines

This module proves the fixed-point-free involution structure theorem for even-order Frobenius complements, the Gruenberg–Kegel prime-graph disconnection theorem for finite Frobenius groups and fixed-point-free semidirect products, and the exact involution count ($C_2$-count) of even-order Frobenius groups by elementary, character-free methods.

**Main results**

- `PaperLib.GroupTheory.OrderOfElement.existsUnique_involution_and_mem_center_of_fixedPointFree`: in any fixed-point-free action $\varphi : H \to \mathrm{Aut}(K)$ on a nontrivial finite group $K$, an involution $t \in H$ acts by inversion, forces $K$ to be abelian, is the unique involution of $H$, and lies in $Z(H)$.
- `PaperLib.GroupTheory.OrderOfElement.frobeniusComplement_involution_structure`: if $H \le G$ is an even-order Frobenius complement with normal Frobenius kernel $K$ (`K.IsComplement' H`), then $K$ is abelian and $H$ contains a unique involution $t$, which lies in $Z(H)$ and acts on $K$ by conjugation as inversion.
- `PaperLib.GroupTheory.OrderOfElement.not_adj_primeGraph_of_dvd_index_of_dvd_card`: in a finite Frobenius group with complement $H$, no prime dividing $[G : H]$ is adjacent in `Monoid.primeGraph G` to any prime dividing $|H|$.
- `PaperLib.GroupTheory.OrderOfElement.gruenbergKegelGraph_frobeniusGroup_disconnected`: for any finite Frobenius group with complement $H$ (`TauCeti.IsFrobeniusComplement H`), the prime graph `Monoid.primeGraph G` is disconnected.
- `PaperLib.GroupTheory.OrderOfElement.gruenbergKegelGraph_semidirectProduct_disconnected`: for any fixed-point-free action $\varphi : H \to \mathrm{Aut}(K)$ between nontrivial finite groups $K$ and $H$, the prime graph of $K \rtimes_\varphi H$ is disconnected and $\pi(K)$ is disjoint from $\pi(H)$.
- `PaperLib.GroupTheory.OrderOfElement.natCard_involutions_frobeniusGroup_eq_index` and `PaperLib.GroupTheory.OrderOfElement.natCard_involutions_frobeniusGroup_eq_card_kernel`: in a finite Frobenius group with even-order complement $H$ and normal kernel $K$, the number of involutions in $G$ equals $[G : H] = |K|$.
- `PaperLib.GroupTheory.OrderOfElement.natCard_involutions_perm_fin_three`: concrete involution count $|\{g \in \mathrm{Sym}(3) : \mathrm{ord}(g) = 2\}| = 3$.

**Literature-linked results**

- *theorem, exact match* — Proves uniqueness and centrality of involutions in even-order Frobenius complements, disconnectedness of the Gruenberg-Kegel prime graph of Frobenius groups, and exact involution counts. (7 declarations; Williams 1981; Camina 1978; Chillag & Macdonald 1984)

**Sources**: Gorenstein 2007, *Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Williams 1981](https://doi.org/10.1016/0021-8693(81)90218-0), *Prime graph components of finite groups*; [Camina 1978](https://doi.org/10.1007/bf02760546), *Some conditions which almost characterize Frobenius groups*; [Chillag & Macdonald 1984](https://doi.org/10.1007/bf02760510), *Generalized Frobenius groups*


### Unique Involution, Element-Order Spectrum, and Dedekind/Hamiltonian Classification of `Q_{4n}`

`PaperLib.GroupTheory.OrderOfElement.QuaternionOrderSpecInterop.QuaternionOrderSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OrderOfElement/QuaternionOrderSpecInterop/QuaternionOrderSpectrum.lean) · 44 public theorems · 1 definitions · 913 lines

This module bridges `TauCeti`'s coset-parity and rotation-subgroup infrastructure for the generalized quaternion (dicyclic) groups `QuaternionGroup n` ($Q_{4n}$, $n \in \mathbb{N}$) with their exact element-order spectrum (`Monoid.orderSpectrum`), prime spectrum and Gruenberg–Kegel prime graph (`Monoid.primeSpectrum`, `Monoid.primeGraph`), unique involution rigidity, exact element counts by order, and the classification of Dedekind and Hamiltonian generalized quaternion groups (`Group.IsDedekind`, `Group.IsHamiltonian`).

**Main definitions**

- None; this module provides interoperability results connecting `QuaternionGroup`, `TauCeti.quaternionCosetParity`, `TauCeti.quaternionRotations`, `Monoid.orderSpectrum`, `Monoid.primeSpectrum`, `Monoid.primeGraph`, `Group.IsDedekind`, and `Group.IsHamiltonian`.

**Main results**

- **Coset parity and rotation subgroup**: `PaperLib.GroupTheory.OrderOfElement.quaternionCosetParity_ker_eq_rotations`, `PaperLib.GroupTheory.OrderOfElement.quaternionCosetParity_eq_one_iff`, `PaperLib.GroupTheory.OrderOfElement.quaternionCosetParity_ne_one_iff`, `PaperLib.GroupTheory.OrderOfElement.quaternionCosetParity_eq_ofAdd_one_iff`, `PaperLib.GroupTheory.OrderOfElement.quaternionRotations_isCoatom`, and `PaperLib.GroupTheory.OrderOfElement.quaternionCosetParity_maximalCyclicIndexTwo`.
- **Element-order spectrum, prime graph, and unique involution**: `PaperLib.GroupTheory.OrderOfElement.mem_quaternionGroup_orderSpectrum_iff`, `PaperLib.GroupTheory.OrderOfElement.quaternionTwoPow_orderSpectrum`, `PaperLib.GroupTheory.OrderOfElement.quaternionEight_orderSpectrum`, `PaperLib.GroupTheory.OrderOfElement.quaternionZero_orderSpectrum`, `PaperLib.GroupTheory.OrderOfElement.quaternionZero_range_orderOf`, `PaperLib.GroupTheory.OrderOfElement.mem_quaternionGroup_primeSpectrum_iff`, `PaperLib.GroupTheory.OrderOfElement.quaternionEight_primeSpectrum`, `PaperLib.GroupTheory.OrderOfElement.quaternionGroup_connected_primeGraph`, `PaperLib.GroupTheory.OrderOfElement.quaternionGroup_uniqueElement_orderTwo`, `PaperLib.GroupTheory.OrderOfElement.quaternionGroup_card_orderOf_eq_two`, `PaperLib.GroupTheory.OrderOfElement.quaternionGroup_card_orderOf_eq_four_of_odd`, `PaperLib.GroupTheory.OrderOfElement.quaternionGroup_card_orderOf_eq_four_of_even`, and `PaperLib.GroupTheory.OrderOfElement.quaternionEight_order_counts`.
- **Dedekind and Hamiltonian characterization**: `PaperLib.GroupTheory.OrderOfElement.quaternionEight_subgroup_classification`, `PaperLib.GroupTheory.OrderOfElement.quaternionEight_isDedekind`, `PaperLib.GroupTheory.OrderOfElement.quaternionEight_isHamiltonian`, `PaperLib.GroupTheory.OrderOfElement.quaternionGroup_isDedekind_iff`, `PaperLib.GroupTheory.OrderOfElement.quaternionGroup_isHamiltonian_iff`, `PaperLib.GroupTheory.OrderOfElement.quaternionGroup_zero_not_isDedekind`, and concrete separation theorems for `QuaternionGroup 1`, `QuaternionGroup 2`, `QuaternionGroup 4`, and `DihedralGroup 4`.

**Literature-linked results**

- *theorem, exact match* — Establishes the exact element-order and prime spectra of Q_{4n}, connectedness of its Gruenberg-Kegel prime graph, unique central involution rigidity, and the Dedekind/Hamiltonian classification within generalized quaternion groups. (8 declarations; Robinson 1996; Isaacs 2008)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*


### Frobenius Counting, Totient Cyclicity Criteria, and EPPO Groups

`PaperLib.GroupTheory.OrderOfElement.SpectrumFrobenius.SpectrumCauchyFrobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/OrderOfElement/SpectrumFrobenius/SpectrumCauchyFrobenius.lean) · 28 public theorems · 6 definitions · 1,192 lines

Flags: 2 formalization caveats

This module builds on the canonical order spectrum (`Monoid.orderSpectrum`), prime spectrum (`Monoid.primeSpectrum`), and Gruenberg–Kegel prime graph (`Monoid.primeGraph`) from `PaperLib.GroupTheory.Order.Spectrum` to establish Frobenius's power-solution divisibility theorem, Euler-totient characterizations of finite cyclic groups, and spectral/prime-graph characterizations of finite $p$-groups and EPPO groups, proved entirely under standard Lean axioms.

**Main definitions**

- `PaperLib.GroupTheory.OrderOfElement.solutionCount`: `solutionCount M n = Nat.card {g : M | g ^ n = 1}`.
- `PaperLib.GroupTheory.OrderOfElement.orderCount`: `orderCount M d = Nat.card {g : M | orderOf g = d}`.
- `PaperLib.GroupTheory.OrderOfElement.IsEPPOGroup`: a group `G` in which every non-identity element has prime-power order.

**Main results**

- **Frobenius counting (`solutionCount`, `orderCount`)**: Frobenius's theorem `solutionCount_pow_eq_one_dvd_gcd` (`Nat.gcd n (Nat.card G) ∣ solutionCount G n`) and `solutionCount_pow_eq_one_dvd_of_dvd`, positivity, divisor-sum decomposition, totient divisibility `totient_dvd_orderCount`, product multiplicativity, and isomorphism invariance.
- **Euler-totient cyclicity characterizations**: `cyclic_iff_totient_orderCount`, `cyclic_iff_eq_totient_orderCount`, `cyclic_iff_solutionCount_le`, and `cyclic_iff_solutionCount_eq`.
- **EPPO and finite $p$-group characterizations**: `isEPPOGroup_def`, `isEPPOGroup_iff_orderSpectrum`, `isEPPOGroup_iff_primeGraph_eq_bot`, `isEPPOGroup_subgroup`, `isEPPOGroup_congr`, `isPGroup_iff_primeSpectrum_subset_singleton`, `isPGroup_iff_orderSpectrum_subset_pow`, and `isPGroup_implies_isEPPOGroup`.
- **Sharpness and separation examples**: Internal unnamed `example` verifications on `Equiv.Perm (Fin 3)`, `Multiplicative (ZMod 6)`, and `DihedralGroup 4`.

**Literature-linked results**

- *theorem, exact match* — Proves Frobenius's gcd divisibility theorem, Euler-totient cyclicity criteria, and edgeless-prime-graph characterizations of Higman's EPPO groups and finite p-groups. (5 declarations; Williams 1981; Higman 1957; Hall 1936)

**Sources**: Gorenstein 2007, *Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Williams 1981](https://doi.org/10.1016/0021-8693(81)90218-0), *Prime graph components of finite groups*; [Higman 1957](https://doi.org/10.1112/jlms/s1-32.3.335), *Finite Groups in Which Every Element Has Prime Power Order*; [Hall 1936](https://doi.org/10.1112/plms/s2-40.1.468), *On a Theorem of Frobenius*


