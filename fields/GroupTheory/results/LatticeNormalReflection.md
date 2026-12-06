# Lattice Normal Reflection

Area `PaperLib.GroupTheory.LatticeNormalReflection` of DeepMind's PaperLib: 23 modules, 443 public theorems, 39 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BrandlClassification` | 2 | Brandl's Classification of Finite Groups with $\gamma(G) = 1$ |
| `BrandlPGroup` | 1 | Brandl's Theorem for Finite $p$-Groups |
| `BrandlReduction` | 1 | Normalizer Reduction for Finite $p$-Groups with $\gamma(G) = 1$ |
| `ClassCountBounds` | 15 | Lower Bounds on Conjugacy Classes of Non-Self-Normalizing Subgroups |
| `CyclicityDegree` | 37 | Cyclicity Degree of Finite Groups and Coprime Product Multiplicativity |
| `DedekindPGroup` | 20 | Dedekind $p$-Groups with Unique Prime-Order Subgroup and $\gamma(G) = 1$ Helpers |
| `LatticeReflection` | 55 | Modular Lattice Elements, Permutable Subgroups, and Lattice Reflection of Dedekind Groups |
| `MousaviCases` | 2 | Case Analysis for Mousavi's Non-Nilpotent Theorem ($\gamma(G) = 2$) |
| `MousaviCentralQuotient` | 5 | Central-Quotient Reductions for Mousavi's $p$-Group Theorem |
| `MousaviClassTwo` | 19 | Nilpotency-Class-2 Infrastructure and Odd-Prime Exclusion for $\gamma(G) = 2$ |
| `MousaviClassification` | 4 | Mousavi's Classification of Finite Groups with $\gamma(G) = 2$ |
| `MousaviConverse` | 6 | Explicit Families of Finite Groups with $\gamma(G) = 2$ |
| `MousaviDedekind` | 11 | Cyclic-Maximal Exclusions and Commutator Structure of Dedekind $p$-Groups |
| `MousaviNonnilpotent` | 2 | Mousavi's Classification: Non-Nilpotent and Composite Nilpotent Cases ($\gamma(G) = 2$) |
| `MousaviPGroup` | 1 | Mousavi's Theorem for Finite $p$-Groups |
| `MousaviTwoConverse` | 11 | Auxiliary Infrastructure for Mousavi's Theorem on Finite $p$-Groups |
| `MousaviTwoGroup` | 1 | Classification of Finite $2$-Groups with $∣G'∣ = 2$ and $\gamma(G) = 2$ |
| `NonSelfNormalizing` | 43 | Conjugacy Classes of Nontrivial Non-Self-Normalizing Subgroups |
| `NonnormalConjClasses` | 16 | Conjugacy Classes of Non-Normal Subgroups |
| `NormalLattice` | 50 | The Complete Modular Sublattice of Normal Subgroups and Adjoint Reflections |
| `Quasihamiltonian` | 58 | Binary Subgroup Permutability, Quasihamiltonian Groups, and Subgroup Commutativity Degree |
| `RelativeCommutativityDegree` | 38 | Relative Subgroup Commutativity Degree and Two-Degree Criteria |
| `Witnesses` | 45 | Normal-Sublattice Reflection Bridges and Quaternion–Dihedral Separation Witnesses |

### Brandl's Classification of Finite Groups with $\gamma(G) = 1$

`PaperLib.GroupTheory.LatticeNormalReflection.BrandlClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/BrandlClassification.lean) · 2 public theorems · 0 definitions · 519 lines

This module proves **Brandl's Theorem (1995)** classifying all finite groups with a unique conjugacy class of non-normal subgroups ($\gamma(G) = \mathrm{nonNormalConjClassCount}(G) = 1$).

**Main declarations**

- `Group.nonNormalConjClassCount_eq_one_iff`: a finite group $G$ satisfies $\gamma(G) = 1$ if and only if either:
- $G \simeq* \mathrm{ModularMaximalCyclicGroup}\ p\ k$ for a prime $p$ and $k \in \mathbb{N}$ with $p \neq 2 \lor 0 < k$ (the nilpotent / $p$-group case, $M(p^{k+3})$); or
- $G \simeq* \mathrm{SplitMetacyclicGroup}\ p\ (q^n)\ u\ hu$ for primes $p, q$, integer $n \ge 1$, and unit $u \in (\mathbb{Z}/p\mathbb{Z})^\times$ of order $q$ (the non-nilpotent case, $\mathbb{Z}_p \rtimes \mathbb{Z}_{q^n}$ with $[\mathbb{Z}_p, \Phi(\mathbb{Z}_{q^n})] = 1$).

**Sources**: [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Brandl 1995](https://doi.org/10.1080/00927879508825330), *Groups with few non-normal subgroups*; [Poland & Rhemtulla 1996](https://doi.org/10.1080/00927879608825745), *The number of conjugacy classes of non-normal subgroups in nilpotent groups*


### Brandl's Theorem for Finite $p$-Groups

`PaperLib.GroupTheory.LatticeNormalReflection.BrandlPGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/BrandlPGroup.lean) · 1 public theorems · 0 definitions · 1,321 lines

This module proves the $p$-group case of Brandl's classification theorem (1995): every finite $p$-group $G$ with $\gamma(G) = \mathrm{nonNormalConjClassCount}(G) = 1$ is isomorphic to `ModularMaximalCyclicGroup p k` for some $k \in \mathbb{N}$ with $p \neq 2 \lor 0 < k$.

**Main declarations**

- `Group.brandl_of_isPGroup`: every finite $p$-group with $\gamma(G) = 1$ is isomorphic to `ModularMaximalCyclicGroup p k` with $p \neq 2 \lor 0 < k$.

**Sources**: [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*; Gorenstein 2007, *Finite Groups*; [Brandl 1995](https://doi.org/10.1080/00927879508825330), *Groups with few non-normal subgroups*; [Poland & Rhemtulla 1996](https://doi.org/10.1080/00927879608825745), *The number of conjugacy classes of non-normal subgroups in nilpotent groups*


### Normalizer Reduction for Finite $p$-Groups with $\gamma(G) = 1$

`PaperLib.GroupTheory.LatticeNormalReflection.BrandlReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/BrandlReduction.lean) · 1 public theorems · 0 definitions · 1,058 lines

This module isolates the first major structural reduction in Brandl's classification of finite $p$-groups with a unique conjugacy class of non-normal subgroups ($\gamma(G) = 1$).

**Main declarations**

- `Group.brandl_isPGroup_normalizer_reduction`: under the inductive classification for quotients by order-$p$ normal subgroups, any finite $p$-group with $\gamma(G) = 1$ has $|H| = p$, $[G : N_G(H)] = p$ with $N_G(H) \triangleleft G$ Dedekind, and $|\langle H^G \rangle| = p^2$.

**Sources**: [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*; Gorenstein 2007, *Finite Groups*; [Brandl 1995](https://doi.org/10.1080/00927879508825330), *Groups with few non-normal subgroups*; [Poland & Rhemtulla 1996](https://doi.org/10.1080/00927879608825745), *The number of conjugacy classes of non-normal subgroups in nilpotent groups*


### Lower Bounds on Conjugacy Classes of Non-Self-Normalizing Subgroups

`PaperLib.GroupTheory.LatticeNormalReflection.ClassCountBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/ClassCountBounds.lean) · 15 public theorems · 0 definitions · 536 lines

This module establishes quantitative lower bounds for the invariants `Group.nonSelfNormalizingClassCount` and `Group.nonSelfNormalizingClassCountIn` defined in `PaperLib.GroupTheory.LatticeNormalReflection.NonSelfNormalizing`, together with concrete group-theoretic examples.

**Main declarations**

- **$p$-group tower lower bounds** (`namespace IsPGroup`): `IsPGroup.exists_finset_nonSelfNormalizing_lt`, `IsPGroup.card_sub_one_le_nonSelfNormalizingClassCount_of_le`, `IsPGroup.card_le_nonSelfNormalizingClassCount_of_not_isSelfNormalizing`, `IsPGroup.card_sub_one_le_nonSelfNormalizingClassCountIn_of_le`, and `IsPGroup.card_le_nonSelfNormalizingClassCountIn_of_lt_not_isSelfNormalizing`.
- **Frattini normal-subgroup lower bounds** (`namespace Subgroup`): `Subgroup.not_normalizer_le_of_sylow_normal`, `Subgroup.not_isSelfNormalizing_sylow_map_of_normal`, `Subgroup.sum_padicValNat_le_nonSelfNormalizingClassCountIn_of_normal`, `Subgroup.sum_padicValNat_le_nonSelfNormalizingClassCount_of_normal`, `Subgroup.card_primeFactors_le_nonSelfNormalizingClassCountIn_of_normal`, `Subgroup.card_primeFactors_le_nonSelfNormalizingClassCount_of_normal`, and `Subgroup.sub_one_le_nonSelfNormalizingClassCountIn_of_natCard_eq_pow`.
- **Concrete examples**: `Group.nonSelfNormalizingClassCount_multiplicative_zmod_prime`, `DihedralGroup.two_le_nonSelfNormalizingClassCount_four`, and `Group.two_le_nonSelfNormalizingClassCount_perm_fin_three_prod_zmod_two`.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; Gorenstein 2007, *Finite Groups*; [Brandl 1995](https://doi.org/10.1080/00927879508825330), *Groups with few non-normal subgroups*; [Poland & Rhemtulla 1996](https://doi.org/10.1080/00927879608825745), *The number of conjugacy classes of non-normal subgroups in nilpotent groups*; [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*


### Cyclicity Degree of Finite Groups and Coprime Product Multiplicativity

`PaperLib.GroupTheory.LatticeNormalReflection.CyclicityDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/CyclicityDegree.lean) · 37 public theorems · 5 definitions · 628 lines

Flags: 1 formalization caveat

This module develops Tărnăuceanu and Tóth's *cyclicity degree* of finite groups (`Group.cyclicityDegree`), its basic order-theoretic and isomorphism-invariance properties, its coprime direct-product multiplicativity across binary and finite indexed families (`AreCoprimeMulTorsion`, `ArePairwiseCoprimeMulTorsion`), and concrete non-modular witnesses including the non-coprime sharpness counterexample $C_2 \times C_2$ and the order-$8$ dihedral group $D_4$ (`DihedralGroup 4`).

**Main declarations**

- **Cyclic subgroups and cyclicity degree**: `Group.cyclicSubgroupSet`, `Group.cyclicSubgroupSet_def`, `Group.mem_cyclicSubgroupSet_iff`, `Group.bot_mem_cyclicSubgroupSet`, `Group.one_le_natCard_cyclicSubgroupSet`, `Group.cyclicityDegree`, `Group.cyclicityDegree_def`, `Group.cyclicityDegree_eq_div`, `Group.cyclicityDegree_of_infinite`, `Group.cyclicityDegree_congr`, `Group.cyclicityDegree_pos`, `Group.cyclicityDegree_nonneg`, `Group.cyclicityDegree_le_one`, `Group.cyclicityDegree_eq_one_iff`, `Group.cyclicityDegree_eq_one_of_isCyclic`, `Group.cyclicityDegree_multiplicative_zmod`.
- **Coprime direct-product multiplicativity**: `AreCoprimeMulTorsion.isCyclic_prod_iff`, `AreCoprimeMulTorsion.isCyclic_subgroup_iff`, `AreCoprimeMulTorsion.cyclicSubgroupOrderIso`, `AreCoprimeMulTorsion.cyclicSubgroupOrderIso_def`, `AreCoprimeMulTorsion.cyclicSubgroupOrderIso_apply_fst`, `AreCoprimeMulTorsion.cyclicSubgroupOrderIso_apply_snd`, `AreCoprimeMulTorsion.cyclicSubgroupOrderIso_symm_apply`, `AreCoprimeMulTorsion.natCard_cyclicSubgroupSet_prod_eq`, `Group.cyclicityDegree_prod_of_areCoprimeMulTorsion`, `Group.cyclicityDegree_prod_of_coprime`, `ArePairwiseCoprimeMulTorsion.subgroup`, `ArePairwiseCoprimeMulTorsion.isCyclic_pi_iff`, `ArePairwiseCoprimeMulTorsion.isCyclic_pi_subgroup_iff`, `ArePairwiseCoprimeMulTorsion.isCyclic_subgroup_iff`, `ArePairwiseCoprimeMulTorsion.cyclicSubgroupEquiv`, `ArePairwiseCoprimeMulTorsion.cyclicSubgroupEquiv_def`, `ArePairwiseCoprimeMulTorsion.cyclicSubgroupEquiv_apply`, `ArePairwiseCoprimeMulTorsion.cyclicSubgroupEquiv_symm_apply`, `ArePairwiseCoprimeMulTorsion.natCard_cyclicSubgroupSet_pi_eq_prod`, `Group.cyclicityDegree_pi_of_arePairwiseCoprimeMulTorsion`, `Group.cyclicityDegree_pi_of_pairwise_coprime`.
- **Non-modular witnesses and sharpness counterexamples**: `Group.cyclicityDegree_dihedralGroup_two`, `Group.cyclicityDegree_zmod_two_prod`, `Group.cyclicityDegree_zmod_two_prod_ne_mul`, `Group.cyclicityDegree_dihedralGroup_four`.

**Sources**: [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Tărnăuceanu & Tóth 2015](https://doi.org/10.1007/s10474-015-0480-2), *Cyclicity degrees of finite groups*; [Tărnăuceanu 2009](https://doi.org/10.1016/j.jalgebra.2009.02.010), *Subgroup commutativity degrees of finite groups*


### Dedekind $p$-Groups with Unique Prime-Order Subgroup and $\gamma(G) = 1$ Helpers

`PaperLib.GroupTheory.LatticeNormalReflection.DedekindPGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/DedekindPGroup.lean) · 20 public theorems · 1 definitions · 1,366 lines

This module provides reusable $p$-group and metacyclic infrastructure supporting Brandl's classification of finite groups with $\gamma(G) = 1$:

1. **Universal recognition for `SplitMetacyclicGroup`** (`SplitMetacyclicGroup.mulEquivOfOrder`).
2. **Structure of the unique non-normal conjugacy class** (`Group.isCyclic_and_card_prime_pow_of_orbit_all`): if every non-normal subgroup of a finite group $G$ is conjugate to $H$, then $H$ is cyclic of prime-power order $q^n$ ($n \ge 1$).
3. **Finite Dedekind $p$-groups with a unique subgroup of order $p$**:
- Every finite commutative $p$-group with a unique subgroup of order $p$ is cyclic (`Group.isCyclic_of_isPGroup_of_isMulCommutative_of_unique_order_prime`).
- Every finite Dedekind $p$-group with a unique subgroup of order $p$ is either commutative (hence cyclic) or a $2$-group of order $8$ generated by two order-$4$ elements inverting each other with equal squares, i.e., $Q_8$ (`Group.isMulCommutative_or_quaternion_two_of_isDedekind_unique_order_prime`).
4. **Suzuki-family exclusions from $\gamma(G) = 1$**:
- `DihedralGroup (2 ^ m)` ($m \ge 2$), `QuaternionGroup (2 ^ m)` ($m \ge 1$), and `SemidihedralGroup k` never satisfy `Group.nonNormalConjClassCount G = 1`.

**Main declarations**

- `SplitMetacyclicGroup.mulEquivOfOrder`
- `Group.isCyclic_and_card_prime_pow_of_orbit_all`
- `Group.isCyclic_of_isPGroup_of_isMulCommutative_of_unique_order_prime`
- `Group.isMulCommutative_or_quaternion_two_of_isDedekind_unique_order_prime`
- `Group.nonNormalConjClassCount_dihedral_two_pow_ne_one`
- `Group.nonNormalConjClassCount_quaternion_two_pow_ne_one`
- `Group.nonNormalConjClassCount_semidihedral_ne_one`

**Sources**: [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*; Gorenstein 2007, *Finite Groups*; [Brandl 1995](https://doi.org/10.1080/00927879508825330), *Groups with few non-normal subgroups*; [Cappitt 1971](https://doi.org/10.1016/0021-8693(71)90013-5), *Generalized dedekind groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Modular Lattice Elements, Permutable Subgroups, and Lattice Reflection of Dedekind Groups

`PaperLib.GroupTheory.LatticeNormalReflection.LatticeReflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/LatticeReflection.lean) · 55 public theorems · 4 definitions · 788 lines

This module develops Kurosh–Schmidt modular elements in general lattices, permutable (quasinormal) and modular subgroups of groups, Dedekind and Hamiltonian groups, and reflection of subgroup-lattice modularity and subgroup-normality across lattice homomorphisms and projectivities (subgroup-lattice order isomorphisms):

- **Kurosh–Schmidt modular elements (`Order.IsModularElement`)**: elements $m \in L$ of a lattice satisfying both $(u \sqcup m) \sqcap v = u \sqcup (m \sqcap v)$ for $u \le v$ and $(u \sqcup m) \sqcap v = (u \sqcap v) \sqcup m$ for $m \le v$, together with boundary instances, characterization of modular lattices (`Order.isModularLattice_iff_forall_isModularElement`), and reflection and preservation along injective and surjective lattice homomorphisms and order isomorphisms.
- **Permutable subgroups (`Subgroup.IsPermutable`)**: subgroups $M \le G$ commuting setwise with every subgroup $H \le G$ ($MH = HM$), join-as-product characterization (`Subgroup.isPermutable_iff_forall_coe_sup_eq_mul`), lattice closure under $\bot$, $\top$, and $\sqcup$, functorial transport along surjective group homomorphisms and group isomorphisms, and the normal $\implies$ permutable $\implies$ modular subgroup hierarchy via Dedekind's modular law (`Subgroup.Normal.isPermutable`, `Subgroup.IsPermutable.isModularElement`, `Subgroup.Normal.isModularElement`).
- **Dedekind and Hamiltonian groups (`Group.IsDedekind`, `Group.IsHamiltonian`)**: equivalences characterizing Dedekind groups via normality of all subgroups, cyclic subgroups, elementwise power conjugation, normal closures, and normal cores (`Group.isDedekind_tfae`), subgroup-lattice modularity (`Group.IsDedekind.isModularLattice`), hereditary closure under subgroups, quotients, injective/surjective homomorphisms, and multiplicative equivalences, and lattice reflection of modularity and Dedekind structure along subgroup-lattice embeddings and projectivities (`Group.isModularLattice_subgroup_of_injective_latticeHom_of_isDedekind`, `Group.orderIso_normal_reflection_tfae`, `Group.isDedekind_iff_of_orderIso_normalClosure`, `Group.isDedekind_iff_of_orderIso_normalCore`).
- **Domain-authentic separation witnesses**: concrete positive and negative witnesses on `Multiplicative ℤ`, `QuaternionGroup 2`, `Equiv.Perm (Fin 3)`, and `DihedralGroup 4` separating abelian Dedekind groups, Hamiltonian groups, modular non-permutable subgroups, and non-modular subgroups.

**Main declarations**

- `Order.IsModularElement`, `Order.isModularElement_iff`, `Order.isModularLattice_iff_forall_isModularElement`, `Order.IsModularElement.of_map_injective`, `Order.IsModularElement.map_of_surjective`, `Order.isModularElement_orderIso_iff`, `Order.isModularLattice_of_injective_latticeHom`, `Order.isModularLattice_of_surjective_latticeHom`, `Order.isModularLattice_congr`: Kurosh–Schmidt modular elements and lattice modularity reflection and preservation.
- `Subgroup.IsPermutable`, `Subgroup.isPermutable_iff`, `Subgroup.IsPermutable.coe_sup_eq_mul`, `Subgroup.IsPermutable.coe_sup_eq_mul_right`, `Subgroup.isPermutable_iff_forall_coe_sup_eq_mul`, `Subgroup.Normal.isPermutable`, `Subgroup.IsPermutable.sup`, `Subgroup.IsPermutable.map_of_surjective`, `Subgroup.isPermutable_comap_iff_of_surjective`, `Subgroup.isPermutable_map_mulEquiv_iff`, `Subgroup.IsPermutable.isModularElement`, `Subgroup.Normal.isModularElement`: permutable subgroups and the normal–permutable–modular subgroup hierarchy.
- `Group.IsDedekind`, `Group.IsHamiltonian`, `Group.isDedekind_iff`, `Group.isHamiltonian_iff`, `Group.isDedekind_iff_forall_zpowers_normal`, `Group.isDedekind_iff_forall_conj_mem_zpowers`, `Group.isDedekind_iff_forall_normalClosure_eq_self`, `Group.isDedekind_iff_forall_normalCore_eq_self`, `Group.isDedekind_tfae`, `Group.IsDedekind.isModularLattice`, `Group.IsDedekind.subgroup`, `Group.IsDedekind.quotient`, `Group.IsDedekind.of_injective`, `Group.IsDedekind.of_surjective`, `Group.isDedekind_congr`, `Group.isHamiltonian_congr`: Dedekind and Hamiltonian groups, equivalent characterizations, and hereditary/functorial closure.
- `Group.isModularLattice_subgroup_of_injective_latticeHom_of_isDedekind`, `Group.isModularLattice_subgroup_of_orderIso_of_isDedekind`, `Group.orderIso_normal_iff_normalClosure`, `Group.orderIso_normal_iff_normalCore`, `Group.orderIso_normalClosure_iff_normalCore`, `Group.orderIso_normal_reflection_tfae`, `Group.isDedekind_iff_of_orderIso_normal`, `Group.isDedekind_iff_of_orderIso_normalClosure`, `Group.isDedekind_iff_of_orderIso_normalCore`: reflection of subgroup-lattice modularity and Dedekind normality along lattice embeddings and projectivities.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*; [Cappitt 1971](https://doi.org/10.1016/0021-8693(71)90013-5), *Generalized dedekind groups*


### Case Analysis for Mousavi's Non-Nilpotent Theorem ($\gamma(G) = 2$)

`PaperLib.GroupTheory.LatticeNormalReflection.MousaviCases` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/MousaviCases.lean) · 2 public theorems · 0 definitions · 1,042 lines

This module proves the three structural cases of the non-nilpotent half of **Mousavi's Theorem (1999)** for a finite group $G = M \rtimes P$ where $P$ is a non-normal Sylow $p$-subgroup, $M \trianglelefteq G$ is the Hall $p'$-subgroup, and $K$ is the second non-normal conjugacy class representative:

- `Group.mousavi_caseA`: $K \le M$ forces $G \simeq^* A_4$.
- `Group.mousavi_caseB`: $K < P$ forces $G \simeq^* \mathrm{SplitMetacyclicGroup}\ q\ (p^n)\ u\ hu$ with $n \ge 2$ and $\mathrm{orderOf}\ u = p^2$.

**Sources**: [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*; Gorenstein 2007, *Finite Groups*; [Mousavi 1999](https://doi.org/10.1080/00927879908826617), *On finite groups with few non-normal subgroups*; [Brandl 1995](https://doi.org/10.1080/00927879508825330), *Groups with few non-normal subgroups*


### Central-Quotient Reductions for Mousavi's $p$-Group Theorem

`PaperLib.GroupTheory.LatticeNormalReflection.MousaviCentralQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/MousaviCentralQuotient.lean) · 5 public theorems · 0 definitions · 968 lines

When a finite $p$-group $G$ satisfies $\gamma(G) = \mathrm{nonNormalConjClassCount}(G) = 2$ and possesses a central subgroup $Z \le Z(G)$ of prime order $p$ omitting at least one non-normal subgroup $H \le G$, the quotient $\bar{G} := G / Z$ has $\gamma(\bar{G}) \le 1$.

**Main declarations**

- `Group.nonNormalConjClassCount_quotient_ne_two_of_le_center_of_not_le`
- `Group.not_dedekind_quotient_of_le_commutator`
- `Group.mousavi_of_brandl_quotient_le_commutator`

**Sources**: [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*; Gorenstein 2007, *Finite Groups*; [Mousavi 1999](https://doi.org/10.1080/00927879908826617), *On finite groups with few non-normal subgroups*; [Brandl 1995](https://doi.org/10.1080/00927879508825330), *Groups with few non-normal subgroups*; [Poland & Rhemtulla 1996](https://doi.org/10.1080/00927879608825745), *The number of conjugacy classes of non-normal subgroups in nilpotent groups*


### Nilpotency-Class-2 Infrastructure and Odd-Prime Exclusion for $\gamma(G) = 2$

`PaperLib.GroupTheory.LatticeNormalReflection.MousaviClassTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/MousaviClassTwo.lean) · 19 public theorems · 0 definitions · 1,085 lines

This module develops nilpotency-class-2 commutator and power calculus for finite $p$-groups whose derived subgroup has prime order $p$, and proves that no finite $p$-group for an odd prime $p$ satisfies $|G'| = p$ and $\gamma(G) = 2$.

**Main declarations**

- **Nilpotency-class-2 and prime-order commutator API**:
- `Group.sup_commutator_eq_of_mem_orbit`
- `Group.commutator_le_center_of_card_prime`
- `Group.not_normal_iff_of_commutator_eq_zpowers`
- `Group.exists_centralizer_not_mem_of_lt`
- `Group.pow_pred_not_mem_zpowers`
- `Group.not_mem_zpowers_of_pow_pred_not_mem`
- `Group.eq_of_mem_zpowers_ord_two`
- `Group.mul_sq_of_commutator_card_two`
- `Group.mul_pow_four_of_commutator_card_two`
- `Group.mul_pow_two_pow_of_ge_two`
- **Odd-prime exclusion when $|G'| = p$ and $\gamma(G) = 2$**:
- `Group.not_gamma_two_of_commutator_card_prime_odd`

**Sources**: Gorenstein 2007, *Finite Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Mousavi 1999](https://doi.org/10.1080/00927879908826617), *On finite groups with few non-normal subgroups*; [Poland & Rhemtulla 1996](https://doi.org/10.1080/00927879608825745), *The number of conjugacy classes of non-normal subgroups in nilpotent groups*; [Brandl 1995](https://doi.org/10.1080/00927879508825330), *Groups with few non-normal subgroups*


### Mousavi's Classification of Finite Groups with $\gamma(G) = 2$

`PaperLib.GroupTheory.LatticeNormalReflection.MousaviClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/MousaviClassification.lean) · 4 public theorems · 0 definitions · 207 lines

This module combines the converse evaluations (`MousaviConverse`, `MousaviTwoConverse`), the non-nilpotent and composite-nilpotent classifications (`MousaviNonnilpotent`), and the finite $p$-group classification (`MousaviPGroup`) to prove **Mousavi's Theorem (1999)** characterizing all finite groups with exactly two conjugacy classes of non-normal subgroups ($\gamma(G) = \mathrm{nonNormalConjClassCount}(G) = 2$).

**Main declarations**

- `Group.nonNormalConjClassCount_eq_two_iff`: complete eight-branch characterization of finite groups with $\gamma(G) = 2$ (combining $n = 2$ and $n \ge 3$ in the split metacyclic $2$-group family $M(2^n, 4, 1 + 2^{n-1})$).
- `Group.nonNormalConjClassCount_eq_two_iff_nine_families`: equivalent nine-branch formulation separating $n = 2$ ($\mathbb{Z}_4 \rtimes_{-1} \mathbb{Z}_4$) from $n \ge 3$ ($\mathbb{Z}_{2^n} \rtimes_{1 + 2^{n-1}} \mathbb{Z}_4$), matching the nine-item enumeration of Mousavi (1999) and Lazorec–Tărnăuceanu (2018).
- `Group.nonNormalConjClassCount_dihedralGroup_four_witness`: concrete $2$-group witness $\gamma(D_4) = 2$.
- `Group.nonNormalConjClassCount_alternatingGroup_four_witness`: concrete non-nilpotent witness $\gamma(A_4) = 2$.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; Gorenstein 2007, *Finite Groups*; [Brandl 1995](https://doi.org/10.1080/00927879508825330), *Groups with few non-normal subgroups*; [Poland & Rhemtulla 1996](https://doi.org/10.1080/00927879608825745), *The number of conjugacy classes of non-normal subgroups in nilpotent groups*; [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*


### Explicit Families of Finite Groups with $\gamma(G) = 2$

`PaperLib.GroupTheory.LatticeNormalReflection.MousaviConverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/MousaviConverse.lean) · 6 public theorems · 0 definitions · 1,202 lines

This module characterizes finite groups with $\gamma(G) = 2$ in terms of two distinct conjugacy orbits of non-normal subgroups and proves that all five explicit infinite/sporadic families in Mousavi's classification outside the $p$-group case satisfy `Group.nonNormalConjClassCount G = 2`:

1. The alternating group $A_4$ (`Group.nonNormalConjClassCount_alternatingGroup_four`).
2. Split metacyclic groups $\mathbb{Z}_q \rtimes \mathbb{Z}_{p^n}$ with $p, q$ prime, $n \ge 2$, and acting unit of order $p^2$ (`Group.nonNormalConjClassCount_splitMetacyclic_prime_pow_sq`).
3. Direct products $(\mathbb{Z}_r \rtimes \mathbb{Z}_{p^n}) \times \mathbb{Z}_q$ with $p, q, r$ prime, $p \neq q$, $q \neq r$, $n \ge 1$, and acting unit of order $p$ (`Group.nonNormalConjClassCount_splitMetacyclic_prod_zmod`).
4. Split metacyclic groups $\mathbb{Z}_{q^2} \rtimes \mathbb{Z}_{p^n}$ with distinct primes $p, q$, $n \ge 1$, and acting unit of order $p$ (`Group.nonNormalConjClassCount_splitMetacyclic_prime_sq`).
5. Direct products $\mathrm{Mod}_{p, k} \times \mathbb{Z}_q$ with distinct primes $p, q$ and $p \neq 2 \lor 0 < k$ (`Group.nonNormalConjClassCount_modularMaximalCyclic_prod_zmod`).

**Main declarations**

- `Group.nonNormalConjClassCount_eq_two_iff_exists_orbits`
- `Group.nonNormalConjClassCount_alternatingGroup_four`
- `Group.nonNormalConjClassCount_splitMetacyclic_prime_pow_sq`
- `Group.nonNormalConjClassCount_splitMetacyclic_prod_zmod`
- `Group.nonNormalConjClassCount_splitMetacyclic_prime_sq`
- `Group.nonNormalConjClassCount_modularMaximalCyclic_prod_zmod`

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; Gorenstein 2007, *Finite Groups*; [Brandl 1995](https://doi.org/10.1080/00927879508825330), *Groups with few non-normal subgroups*; [Poland & Rhemtulla 1996](https://doi.org/10.1080/00927879608825745), *The number of conjugacy classes of non-normal subgroups in nilpotent groups*; [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*


### Cyclic-Maximal Exclusions and Commutator Structure of Dedekind $p$-Groups

`PaperLib.GroupTheory.LatticeNormalReflection.MousaviDedekind` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/MousaviDedekind.lean) · 11 public theorems · 0 definitions · 1,283 lines

This module supplies two key building blocks for Mousavi's classification (1999) of finite $p$-groups with $\gamma(G) = \mathrm{nonNormalConjClassCount}(G) = 2$:

1. **Suzuki-family exclusions from $\gamma(G) = 2$ and cyclic-maximal $p$-group classification**:
- `Group.nonNormalConjClassCount_dihedral_two_pow_ne_two`: $\gamma(D_{2^m}) \neq 2$ ($m \ge 3$).
- `Group.nonNormalConjClassCount_quaternion_two_pow_ne_two`: $\gamma(Q_{2^m}) \neq 2$ ($m \ge 3$).
- `Group.nonNormalConjClassCount_semidihedral_ne_two`: $\gamma(SD_k) \neq 2$ for all $k$.
- `Group.mousavi_of_cyclic_maximal`: a finite $p$-group with $\gamma(G) = 2$ and a cyclic subgroup of index $p$ has $p = 2$ and is isomorphic to $D_8$ or $Q_{16}$.
2. **Derived-subgroup structure of finite non-abelian Dedekind $p$-groups**:
- `Group.dedekind_pgroup_commutator`: every finite non-abelian Dedekind $p$-group $Q$ has $p = 2$, $|Q'| = 2$, $q^2 \in Q'$ for all $q \in Q$, and elements $a, b \in Q$ of order $4$ with $a^2 = b^2 = [b, a]$ generating $Q'$.

**Main declarations**

- `Group.nonNormalConjClassCount_dihedral_two_pow_ne_two`
- `Group.nonNormalConjClassCount_quaternion_two_pow_ne_two`
- `Group.nonNormalConjClassCount_semidihedral_ne_two`
- `Group.mousavi_of_cyclic_maximal`
- `Group.dedekind_pgroup_commutator`

**Sources**: [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*; Gorenstein 2007, *Finite Groups*; [Mousavi 1999](https://doi.org/10.1080/00927879908826617), *On finite groups with few non-normal subgroups*; [Cappitt 1971](https://doi.org/10.1016/0021-8693(71)90013-5), *Generalized dedekind groups*; [Brandl 1995](https://doi.org/10.1080/00927879508825330), *Groups with few non-normal subgroups*


### Mousavi's Classification: Non-Nilpotent and Composite Nilpotent Cases ($\gamma(G) = 2$)

`PaperLib.GroupTheory.LatticeNormalReflection.MousaviNonnilpotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/MousaviNonnilpotent.lean) · 2 public theorems · 0 definitions · 1,062 lines

This module proves the **non-nilpotent** and **composite nilpotent** halves of **Mousavi's Theorem (1999)** classifying finite groups with exactly two conjugacy classes of non-normal subgroups ($\gamma(G) = \mathrm{nonNormalConjClassCount}(G) = 2$). Combined with the converse computations in `MousaviConverse.lean`, this completely settles Types (1)–(5) of Mousavi's classification.

**Main declarations**

- `Group.mousavi_of_isNilpotent_not_isPGroup`: a finite nilpotent group $G$ which is not a $p$-group for any prime $p$ and satisfies $\gamma(G) = 2$ is isomorphic to $\mathrm{ModularMaximalCyclicGroup}\ p\ k \times$ $\mathrm{Multiplicative}\ (\mathbb{Z}/q\mathbb{Z})$ for distinct primes $p, q$ and $k \in \mathbb{N}$ with $p \neq 2 \lor 0 < k$ (Type (5)).
- `Group.mousavi_of_not_isNilpotent`: a finite non-nilpotent group $G$ with $\gamma(G) = 2$ is isomorphic to one of the four non-nilpotent families:
- $A_4 = \mathrm{alternatingGroup}\ (\mathrm{Fin}\ 4)$;
- $\mathrm{SplitMetacyclicGroup}\ q\ (p^n)\ u\ hu$ with $p, q$ prime, $n \ge 2$, $\mathrm{orderOf}\ u = p^2$;
- $\mathrm{SplitMetacyclicGroup}\ r\ (p^n)\ u\ hu \times$ $\mathrm{Multiplicative}\ (\mathbb{Z}/q\mathbb{Z})$ with primes $p, q, r$, $p \neq q$, $q \neq r$, $n \ge 1$, $\mathrm{orderOf}\ u = p$;
- $\mathrm{SplitMetacyclicGroup}\ (q^2)\ (p^n)\ u\ hu$ with distinct primes $p, q$, $n \ge 1$, $\mathrm{orderOf}\ u = p$.

**Sources**: [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*; Gorenstein 2007, *Finite Groups*; [Mousavi 1999](https://doi.org/10.1080/00927879908826617), *On finite groups with few non-normal subgroups*; [Brandl 1995](https://doi.org/10.1080/00927879508825330), *Groups with few non-normal subgroups*


### Mousavi's Theorem for Finite $p$-Groups

`PaperLib.GroupTheory.LatticeNormalReflection.MousaviPGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/MousaviPGroup.lean) · 1 public theorems · 0 definitions · 1,118 lines

This module completes Mousavi's classification (1999) of finite $p$-groups $G$ with $\gamma(G) = \mathrm{nonNormalConjClassCount}(G) = 2$ (Theorem 2.2, types (6)–(9) of `arXiv:1801.09133`), and re-exports the converse $\gamma = 2$ evaluations from `PaperLib.GroupTheory.LatticeNormalReflection.MousaviTwoConverse`:

1. `DihedralGroup 4` ($D_8$, order $8$);
2. `QuaternionGroup 4` ($Q_{16}$, order $16$);
3. `SplitMetacyclicGroup (2 ^ n) 4 u hu` with $n \ge 2$ and $u = 1 + 2^{n-1} \in (\mathbb{Z}/2^n\mathbb{Z})^{\times}$ (giving $\mathbb{Z}_4 \rtimes_{-1} \mathbb{Z}_4$ at $n = 2$ and $\mathbb{Z}_{2^n} \rtimes_{1 + 2^{n-1}} \mathbb{Z}_4$ for $n \ge 3$).

**Main declarations**

- `Group.mousavi_of_isPGroup`: complete classification of finite $p$-groups with $\gamma(G) = 2$.

**Sources**: [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*; Gorenstein 2007, *Finite Groups*; [Mousavi 1999](https://doi.org/10.1080/00927879908826617), *On finite groups with few non-normal subgroups*; [Poland & Rhemtulla 1996](https://doi.org/10.1080/00927879608825745), *The number of conjugacy classes of non-normal subgroups in nilpotent groups*; [Brandl 1995](https://doi.org/10.1080/00927879508825330), *Groups with few non-normal subgroups*


### Auxiliary Infrastructure for Mousavi's Theorem on Finite $p$-Groups

`PaperLib.GroupTheory.LatticeNormalReflection.MousaviTwoConverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/MousaviTwoConverse.lean) · 11 public theorems · 0 definitions · 797 lines

This module establishes the converse direction ($\gamma(G) = 2$) for all four $2$-group families in Mousavi's classification (1999) of finite $p$-groups with exactly two conjugacy classes of non-normal subgroups, together with general $\gamma(G) = 2$ structural API.

**Main declarations**

- **General $\gamma(G) = 2$ API**:
- `Group.nonNormalConjClassCount_eq_of_ker_le_nonNormal`: invariance of $\gamma(G)$ under surjective homomorphisms whose kernel lies in every non-normal subgroup.
- **Converse direction ($\gamma(G) = 2$) for the four $2$-group families**:
- `Group.nonNormalConjClassCount_dihedralGroup_four`: $\gamma(D_8) = 2$.
- `Group.nonNormalConjClassCount_quaternionGroup_four`: $\gamma(Q_{16}) = 2$.
- `Group.nonNormalConjClassCount_splitMetacyclic_two_pow_four`: $\gamma(M(2^n, 4, 1 + 2^{n-1})) = 2$ for every $n \ge 2$.
- `Group.nonNormalConjClassCount_z4_semidirect_z4`: $\gamma(\mathbb{Z}_4 \rtimes \mathbb{Z}_4) = 2$.

**Sources**: [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*; Gorenstein 2007, *Finite Groups*; [Mousavi 1999](https://doi.org/10.1080/00927879908826617), *On finite groups with few non-normal subgroups*; [Poland & Rhemtulla 1996](https://doi.org/10.1080/00927879608825745), *The number of conjugacy classes of non-normal subgroups in nilpotent groups*; [Brandl 1995](https://doi.org/10.1080/00927879508825330), *Groups with few non-normal subgroups*


### Classification of Finite $2$-Groups with $|G'| = 2$ and $\gamma(G) = 2$

`PaperLib.GroupTheory.LatticeNormalReflection.MousaviTwoGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/MousaviTwoGroup.lean) · 1 public theorems · 0 definitions · 1,392 lines

This module completes the classification of finite $p$-groups $G$ with prime-order derived subgroup ($|G'| = p$) and $\gamma(G) = 2$ by classifying the $p = 2$ case according to the minimal order $2^e$ ($e = 1$, $e = 2$, or $e \ge 3$) of an element generating a non-normal cyclic subgroup.

**Main declarations**

- `Group.mousavi_of_commutator_card_prime`: every finite $p$-group $G$ with $\mathrm{Nat.card}(\mathrm{commutator}\ G) = p$ and $\gamma(G) = 2$ has $p = 2$ and is isomorphic to `DihedralGroup 4`, `SplitMetacyclicGroup 4 4 (-1) _`, or `SplitMetacyclicGroup (2 ^ n) 4 u hu` ($n \ge 3$, $u = 1 + 2^{n-1}$).

**Sources**: [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*; Gorenstein 2007, *Finite Groups*; [Mousavi 1999](https://doi.org/10.1080/00927879908826617), *On finite groups with few non-normal subgroups*; [Poland & Rhemtulla 1996](https://doi.org/10.1080/00927879608825745), *The number of conjugacy classes of non-normal subgroups in nilpotent groups*


### Conjugacy Classes of Nontrivial Non-Self-Normalizing Subgroups

`PaperLib.GroupTheory.LatticeNormalReflection.NonSelfNormalizing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/NonSelfNormalizing.lean) · 43 public theorems · 7 definitions · 830 lines

Flags: 2 formalization caveats

This module develops the general theory of nontrivial non-self-normalizing subgroups of a group $G$, their $G$-conjugacy classes $\mathcal{D}(G)$, and the relative classes $\mathcal{D}_G(N)$ strictly contained in a subgroup $N \le G$, together with quotient decomposition and distinct-class lower-bound techniques for finite groups.

**Main declarations**

- **Self-normalizing subgroups**: `Subgroup.IsSelfNormalizing`, `Subgroup.isSelfNormalizing_def`, `Subgroup.isSelfNormalizing_iff`, `Subgroup.IsSelfNormalizing.normalizer_eq`, `Subgroup.not_isSelfNormalizing_iff_lt_normalizer`, `Subgroup.IsSelfNormalizing.eq_top_of_normal`, `Subgroup.normal_not_isSelfNormalizing_of_ne_top`, `Subgroup.isSelfNormalizing_top`, `Subgroup.isSelfNormalizing_bot_iff`, `Subgroup.map_isSelfNormalizing_iff`, `Subgroup.conj_smul_isSelfNormalizing_iff`, `Subgroup.conjAct_smul_isSelfNormalizing_iff`, `Subgroup.isSelfNormalizing_iff_of_mem_orbit`, `Subgroup.mem_conjAct_orbit_iff_exists_mulAut_conj`, `Subgroup.map_conjAct_orbit`, `Subgroup.map_mulAut_conj_orbit`, and `Subgroup.comap_mk'_isSelfNormalizing_iff`.
- **Conjugacy classes and counts**: `Group.nonSelfNormalizingSubgroups`, `Group.nonSelfNormalizingConjClasses`, `Group.nonSelfNormalizingClassCount`, `Group.nonSelfNormalizingSubgroupsIn`, `Group.nonSelfNormalizingConjClassesIn`, `Group.nonSelfNormalizingClassCountIn`, together with `*_def`, `mem_*_iff`, and `orbit_mem_*` characterizations, isomorphism invariance (`Group.nonSelfNormalizingClassCount_congr`, `Group.nonSelfNormalizingClassCountIn_congr`), vanishing on subsingletons and prime-order groups (`Group.nonSelfNormalizingClassCount_eq_zero_of_subsingleton`, `Group.nonSelfNormalizingClassCount_eq_zero_of_natCard_prime`), zero characterization and transfer (`Group.nonSelfNormalizingClassCount_eq_zero_iff`, `Group.nonSelfNormalizingClassCountIn_eq_zero_iff`, `Group.nonSelfNormalizingClassCount_eq_zero_of_nonSelfNormalizingClassCountIn_eq_zero`), and the quotient decomposition inequality `Group.nonSelfNormalizingClassCount_quotient_add_countIn_add_one_le` (with subtraction and monotonicity corollaries).
- **Distinct-classes lower bounds**: `Group.card_le_nonSelfNormalizingClassCount_of_pairwise_not_mem_orbit`, `Group.card_le_nonSelfNormalizingClassCount_of_injOn_natCard`, `Group.card_le_nonSelfNormalizingClassCountIn_of_pairwise_not_mem_orbit`, and `Group.card_le_nonSelfNormalizingClassCountIn_of_injOn_natCard`.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; Gorenstein 2007, *Finite Groups*; [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*; [Brandl 1995](https://doi.org/10.1080/00927879508825330), *Groups with few non-normal subgroups*; [Poland & Rhemtulla 1996](https://doi.org/10.1080/00927879608825745), *The number of conjugacy classes of non-normal subgroups in nilpotent groups*


### Conjugacy Classes of Non-Normal Subgroups

`PaperLib.GroupTheory.LatticeNormalReflection.NonnormalConjClasses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/NonnormalConjClasses.lean) · 16 public theorems · 4 definitions · 934 lines

Flags: 1 formalization caveat

This module develops the general theory of conjugacy classes of non-normal subgroups of a group $G$ and their count $\gamma(G) = \mathrm{nonNormalConjClassCount}(G)$, together with the explicit classification families attaining $\gamma(G) = 1$ in Brandl's theorem (1995).

**Main declarations**

- **Conjugacy classes of non-normal subgroups**: `Group.nonNormalSubgroups`, `Group.nonNormalConjClasses`, `Group.nonNormalConjClassCount`, and basic API (`Group.mem_toConjAct_smul_iff`, `Group.nonNormalConjClassCount_eq_zero_iff`, `Group.nonNormalConjClassCount_eq_zero_of_isDedekind`, `Group.nonNormalConjClassCount_eq_one_iff_exists_orbit`, `Group.nonNormalConjClassCount_congr`, `Group.nonNormalConjClassCount_quotient_le`, `Group.nonNormalConjClassCount_prod_of_isDedekind_right`).
- **Universal homomorphism and explicit $\gamma(G) = 1$ families**: `SplitMetacyclicGroup.liftHom`, `SplitMetacyclicGroup.nonNormalConjClassCount_eq_one` for $\mathbb{Z}_p \rtimes \mathbb{Z}_{q^n}$ ($p, q$ prime, $1 \le n$, action of order $q$), and `ModularMaximalCyclicGroup.nonNormalConjClassCount_eq_one` for $\mathrm{Mod}_{p, k}$ ($p$ prime, $p \neq 2 \lor 0 < k$).
- **Concrete witnesses**: `Group.nonNormalConjClassCount_quaternionGroup_two`, `Group.nonNormalConjClassCount_modularMaximalCyclicGroup_three_zero`, `Group.nonNormalConjClassCount_modularMaximalCyclicGroup_two_one`.

**Sources**: [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*; Gorenstein 2007, *Finite Groups*; [Brandl 1995](https://doi.org/10.1080/00927879508825330), *Groups with few non-normal subgroups*; [Poland & Rhemtulla 1996](https://doi.org/10.1080/00927879608825745), *The number of conjugacy classes of non-normal subgroups in nilpotent groups*


### The Complete Modular Sublattice of Normal Subgroups and Adjoint Reflections

`PaperLib.GroupTheory.LatticeNormalReflection.NormalLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/NormalLattice.lean) · 50 public theorems · 9 definitions · 709 lines

For any group $G$, arbitrary suprema (`sSup`, `⨆`) and arbitrary infima (`sInf`, `⨅`) of normal subgroups in `Subgroup G` remain normal, so the normal subgroups assemble into a complete sublattice `Subgroup.normalSublattice G : CompleteSublattice (Subgroup G)`. Because the subgroup join of two normal subgroups coincides with their pointwise set product, Dedekind's modular law makes `Subgroup.normalSublattice G` a modular lattice, canonically order-isomorphic to the lattice `Con G` of multiplicative congruence relations on $G$.

**Main declarations**

- `Subgroup.normal_sInf`: closure of `Subgroup.Normal` under arbitrary setwise infima `sInf` (complementing Mathlib's `Subgroup.normal_iInf_normal`, `Subgroup.iSup_normal`, `Subgroup.biSup_normal`, and `Subgroup.sSup_normal`).
- `Subgroup.normalSublattice`, `Subgroup.instNormalCoeNormalSublattice`, `Subgroup.instIsModularLatticeNormalSublattice`, `Subgroup.normalSublatticeOrderIsoCon`: the complete modular sublattice of normal subgroups of $G$ and its order isomorphism with `Con G`.
- `Subgroup.normalClosureSubgroup`, `Subgroup.normalCoreSubgroup`, `Subgroup.giNormalClosureSubgroup`, `Subgroup.gciNormalCoreSubgroup`, `Subgroup.normalClosureOperator`: left-adjoint normal-closure `GaloisInsertion`, right-adjoint normal-core `GaloisCoinsertion`, and bundled `ClosureOperator` on `Subgroup G`.
- `Subgroup.normal_iff_normalClosure_eq_self`, `Subgroup.normal_iff_normalCore_eq_self`, `Subgroup.normal_iff_normalClosure_eq_normalCore`, `Subgroup.normalClosure_sup`, `Subgroup.normalClosure_iSup`, `Subgroup.normalClosure_sSup`, `Subgroup.normalCore_inf`, `Subgroup.normalCore_iInf`, `Subgroup.normalCore_sInf`: normality characterizations and join/meet preservation laws for `Subgroup.normalClosure` and `Subgroup.normalCore`.
- `Subgroup.normal_map_iff_of_surjective_of_ker_le`, `Subgroup.normal_subgroupOf_range_map_iff_of_injective`, `Subgroup.comap_normalCore_of_surjective`, `Subgroup.map_normalClosure_subgroup_of_surjective`, `Subgroup.comap_normalClosure_of_surjective`, `Subgroup.normalSublatticeComap`: homomorphism normality reflection, surjective exactness for normal core and normal closure, and contravariant `sInfHom` pullback on `Subgroup.normalSublattice`.
- `QuotientGroup.normalSublatticeOrderIsoIci`, `QuotientGroup.comap_mk'_normalCore`, `QuotientGroup.map_mk'_normalClosure`, `QuotientGroup.comap_mk'_normalClosure`: the Fourth Isomorphism Theorem for normal subgroup lattices and quotient reflection exactness.
- `Subgroup.not_mem_normalSublattice_zpowers_swap_fin_three`, `Subgroup.normalCore_zpowers_swap_fin_three`, `Subgroup.normalClosure_zpowers_swap_fin_three`, `Subgroup.mem_normalSublattice_ker_sign_fin_three`: concrete non-vacuity and separation witnesses on `Equiv.Perm (Fin 3)`.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to lattices and order*


### Binary Subgroup Permutability, Quasihamiltonian Groups, and Subgroup Commutativity Degree

`PaperLib.GroupTheory.LatticeNormalReflection.Quasihamiltonian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/Quasihamiltonian.lean) · 58 public theorems · 4 definitions · 829 lines

This module develops binary subgroup permutability (`Subgroup.ArePermutable`), quasihamiltonian (Iwasawa) groups (`Group.IsQuasihamiltonian`), permutable-partner sets (`Group.permutableSubgroupSet`), and Tărnăuceanu's subgroup commutativity degree (`Group.subgroupCommutativityDegree`) for finite groups, together with concrete witnesses on `QuaternionGroup 2`, `DihedralGroup 3`, and `DihedralGroup 4`.

**Main declarations**

- **Binary permutability**: `Subgroup.ArePermutable`, `Subgroup.arePermutable_def`, `Subgroup.arePermutable_iff`, `Subgroup.ArePermutable.symm`, `Subgroup.ArePermutable.refl`, `Subgroup.ArePermutable.of_le`, `Subgroup.ArePermutable.of_ge`, `Subgroup.ArePermutable.of_commutator_eq_bot`, `Subgroup.ArePermutable.of_normal_left`, `Subgroup.ArePermutable.of_normal_right`, `Subgroup.ArePermutable.of_le_normalizer_left`, `Subgroup.ArePermutable.of_le_normalizer_right`, `Subgroup.ArePermutable.coe_sup_eq_mul`, `Subgroup.arePermutable_iff_coe_sup_eq_mul`, `Subgroup.arePermutable_bot_left`, `Subgroup.arePermutable_bot_right`, `Subgroup.arePermutable_top_left`, `Subgroup.arePermutable_top_right`, `Subgroup.isPermutable_iff_forall_arePermutable`, `Subgroup.ArePermutable.map`, `Subgroup.arePermutable_comap_iff_of_surjective`, `Subgroup.arePermutable_map_mulEquiv_iff`, `Subgroup.arePermutable_map_subtype_iff`, `Subgroup.prod_arePermutable_iff`, `AreCoprimeMulTorsion.prod_arePermutable_iff`.
- **Quasihamiltonian groups**: `Group.IsQuasihamiltonian`, `Group.isQuasihamiltonian_iff`, `Group.isQuasihamiltonian_iff_forall_isPermutable`, `Group.IsQuasihamiltonian.isModularLattice`, `Group.IsQuasihamiltonian.of_isDedekind`, `Group.IsQuasihamiltonian.of_commGroup`, `Group.IsQuasihamiltonian.subgroup`, `Group.IsQuasihamiltonian.quotient`, `Group.IsQuasihamiltonian.of_surjective`, `Group.isQuasihamiltonian_congr`, `Group.IsQuasihamiltonian.prod_iff_of_areCoprimeMulTorsion`.
- **Subgroup commutativity degree**: `Group.permutableSubgroupSet`, `Group.permutableSubgroupSet_def`, `Group.mem_permutableSubgroupSet_iff`, `Group.bot_mem_permutableSubgroupSet`, `Group.top_mem_permutableSubgroupSet`, `Group.one_le_natCard_permutableSubgroupSet`, `Group.subgroupCommutativityDegree`, `Group.subgroupCommutativityDegree_def`, `Group.subgroupCommutativityDegree_eq_sum_natCard_permutableSubgroupSet`, `Group.subgroupCommutativityDegree_pos`, `Group.subgroupCommutativityDegree_nonneg`, `Group.subgroupCommutativityDegree_le_one`, `Group.subgroupCommutativityDegree_eq_one_iff`, `Group.subgroupCommutativityDegree_eq_one_of_isDedekind`, `Group.subgroupCommutativityDegree_eq_one_of_commGroup`, `Group.subgroupCommutativityDegree_congr`, `Group.subgroupCommutativityDegree_subgroup_mul_le`, `Group.subgroupCommutativityDegree_ge_of_normal`, `Group.subgroupCommutativityDegree_ge_of_normal_isQuasihamiltonian`, `Group.subgroupCommutativityDegree_ge_of_index_prime`, `Group.subgroupCommutativityDegree_prod_of_areCoprimeMulTorsion`.
- **Witnesses**: `Group.isQuasihamiltonian_quaternionGroup_two`, `Group.subgroupCommutativityDegree_quaternionGroup_two`, `Group.not_isQuasihamiltonian_dihedralGroup_three`, `Group.subgroupCommutativityDegree_dihedralGroup_three_lt_one`, `Group.not_isQuasihamiltonian_dihedralGroup_four`.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; Gorenstein 2007, *Finite Groups*; [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*; [Tărnăuceanu 2009](https://doi.org/10.1016/j.jalgebra.2009.02.010), *Subgroup commutativity degrees of finite groups*


### Relative Subgroup Commutativity Degree and Two-Degree Criteria

`PaperLib.GroupTheory.LatticeNormalReflection.RelativeCommutativityDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/RelativeCommutativityDegree.lean) · 38 public theorems · 2 definitions · 795 lines

This module develops Tărnăuceanu's relative subgroup commutativity degree `Group.relSubgroupCommutativityDegree` $sd(H, G)$ of a subgroup $H \le G$ in a finite group $G$, its image `Group.relSubgroupCommutativityDegreeRange` $\mathrm{Im}(sd(\cdot, G)) \subseteq \mathbb{Q}$, coprime-product multiplicativity, the two-value lower bound on $sd(G)$, and concrete witnesses on `QuaternionGroup 2` and `DihedralGroup 3`.

**Main declarations**

- **Relative subgroup commutativity degree**: `Group.relSubgroupCommutativityDegree`, `Group.relSubgroupCommutativityDegree_def`, `Group.relSubgroupCommutativityDegree_eq_sum_natCard_permutableSubgroupSet`, `Group.relSubgroupCommutativityDegree_pos`, `Group.relSubgroupCommutativityDegree_nonneg`, `Group.relSubgroupCommutativityDegree_le_one`, `Group.relSubgroupCommutativityDegree_bot`, `Group.relSubgroupCommutativityDegree_top`, `Group.relSubgroupCommutativityDegree_eq_one_iff`, `Group.relSubgroupCommutativityDegree_lt_one_iff`, `Group.relSubgroupCommutativityDegree_eq_one_of_le`, `Group.relSubgroupCommutativityDegree_eq_one_of_isQuasihamiltonian`, `Group.relSubgroupCommutativityDegree_eq_one_of_isDedekind`, `Group.relSubgroupCommutativityDegree_map_mulEquiv`, `Group.relSubgroupCommutativityDegree_conj`, `Group.relSubgroupCommutativityDegree_prod_of_areCoprimeMulTorsion`, `Group.relSubgroupCommutativityDegree_prod_subgroup_of_areCoprimeMulTorsion`.
- **Range of relative subgroup commutativity degrees**: `Group.relSubgroupCommutativityDegreeRange`, `Group.relSubgroupCommutativityDegreeRange_def`, `Group.mem_relSubgroupCommutativityDegreeRange_iff`, `Group.relSubgroupCommutativityDegree_mem_range`, `Group.one_mem_relSubgroupCommutativityDegreeRange`, `Group.subgroupCommutativityDegree_mem_relSubgroupCommutativityDegreeRange`, `Group.relSubgroupCommutativityDegreeRange_finite`, `Group.instFiniteRelSubgroupCommutativityDegreeRange`, `Group.relSubgroupCommutativityDegreeRange_congr`, `Group.natCard_relSubgroupCommutativityDegreeRange_pos`, `Group.relSubgroupCommutativityDegreeRange_eq_singleton_one_iff`, `Group.natCard_relSubgroupCommutativityDegreeRange_eq_one_iff`, `Group.two_le_natCard_relSubgroupCommutativityDegreeRange_of_not_isQuasihamiltonian`, `Group.relSubgroupCommutativityDegreeRange_prod_of_areCoprimeMulTorsion`, `Group.relSubgroupCommutativityDegreeRange_prod_of_isQuasihamiltonian_right`, `Group.relSubgroupCommutativityDegreeRange_prod_of_isQuasihamiltonian_left`.
- **Two-degree lower bound and strict-inequality criteria**: `Group.le_subgroupCommutativityDegree_of_natCard_relRange_eq_two`, `Group.natCard_relSubgroupCommutativityDegreeRange_ne_two_of_lt`, `Group.two_lt_natCard_relSubgroupCommutativityDegreeRange_of_lt`, `Group.two_lt_natCard_relSubgroupCommutativityDegreeRange_of_not_isDedekind`, `Group.subgroupCommutativityDegree_lt_criterion_of_isDedekind`.
- **Witnesses**: `Group.natCard_relSubgroupCommutativityDegreeRange_quaternionGroup_two`, `Group.two_le_natCard_relSubgroupCommutativityDegreeRange_dihedralGroup_three`, `Group.quaternionGroup_two_lt_criterion_and_natCard_relRange_eq_one`.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; Gorenstein 2007, *Finite Groups*; [Tărnăuceanu 2009](https://doi.org/10.1016/j.jalgebra.2009.02.010), *Subgroup commutativity degrees of finite groups*; [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*


### Normal-Sublattice Reflection Bridges and Quaternion–Dihedral Separation Witnesses

`PaperLib.GroupTheory.LatticeNormalReflection.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeNormalReflection/Witnesses.lean) · 45 public theorems · 3 definitions · 816 lines

This module completes the theory of normal subgroup reflection, Dedekind subgroup lattices, and concrete finite separation witnesses connecting `Subgroup.normalSublattice`, `Order.IsModularElement`, `Subgroup.IsPermutable`, `Group.IsDedekind`, and `Group.IsHamiltonian`:

- **Quotient and surjective pushforward of normal cores**: for any surjective group homomorphism $f : G \to G'$ and kernel-saturated subgroup $H \le G$ ($\ker f \le H$), direct image commutes with `Subgroup.normalCore` (`Subgroup.normalCore_map_of_surjective_of_ker_le`), specializing to `QuotientGroup.normalCore_map_mk'_of_le` for $N \trianglelefteq G$ with $N \le H$, together with commutation of `(QuotientGroup.normalSublatticeOrderIsoIci N).symm` with `Subgroup.normalClosureSubgroup` and `Subgroup.normalCoreSubgroup`.
- **Normal-sublattice Dedekind characterization, preimage reflection, and projectivities**: a group $G$ is Dedekind if and only if `Subgroup.normalSublattice G = ⊤` (`Group.isDedekind_iff_normalSublattice_eq_top`), Dedekind subgroups pull back to Dedekind subgroups along injective group homomorphisms (`Group.IsDedekind.comap_of_injective`), subgroup lattice embeddings into Dedekind groups reflect elementwise modularity (`Group.isModularElement_subgroup_of_injective_latticeHom_of_isDedekind`), and every normality-preserving projectivity $\Phi : \mathrm{Subgroup}\,G \simeq_o \mathrm{Subgroup}\,G'$ restricts to an explicit order isomorphism `Subgroup.normalSublatticeOrderIsoOfOrderIso` between normal sublattices intertwining `Subgroup.normalClosureSubgroup` and `Subgroup.normalCoreSubgroup`.
- **Quaternion group $Q_8$ (`QuaternionGroup 2`, order $8$)**: explicit conjugation dichotomy $g y g^{-1} \in \{y, y^{-1}\}$ (`QuaternionGroup.conj_eq_self_or_inv`), non-commutativity, full normal sublattice `Subgroup.normalSublattice (QuaternionGroup 2) = ⊤`, and existential non-vacuity of finite nontrivial Hamiltonian groups (`Group.exists_isHamiltonian`).
- **Dihedral groups $D_3$ (`DihedralGroup 3`, order $6$) and $D_4$ (`DihedralGroup 4`, order $8$)**: in $D_3$, `Subgroup (DihedralGroup 3)` is a modular lattice (`instIsModularLatticeSubgroupThree`) even though $D_3$ is non-Dedekind and $H = \langle sr_0 \rangle$ is neither normal nor permutable with $\langle sr_1 \rangle$ and exhibits the maximal strict normal sandwich $\mathrm{core}_{D_3}(H) = \bot < H < \top = \mathrm{ncl}_{D_3}(H)$; in $D_4$, $H = \langle sr_0 \rangle$ is neither normal, nor permutable, nor modular, realizing the pentagon sublattice $N_5$ via $U = \langle sr_1 \rangle < V = \langle sr_1, r_2 \rangle$ with $U \sqcup (H \sqcap V) = U < V = (U \sqcup H) \sqcap V$ (`DihedralGroup.pentagon_lt_four`) and the strict sandwich $\mathrm{core}_{D_4}(H) = \bot < H < \langle r_2, sr_0 \rangle = \mathrm{ncl}_{D_4}(H) < \top$.

**Main declarations**

- `Subgroup.normalCore_map_of_surjective_of_ker_le`, `QuotientGroup.normalCore_map_mk'_of_le`, `QuotientGroup.normalSublatticeOrderIsoIci_symm_normalClosureSubgroup`, `QuotientGroup.normalSublatticeOrderIsoIci_symm_normalCoreSubgroup`: pushforward exactness for `Subgroup.normalCore` and quotient `normalSublattice` adjoint commutation.
- `Group.isDedekind_iff_normalSublattice_eq_top`, `Group.IsDedekind.normalSublattice_eq_top`, `Group.IsDedekind.comap_of_injective`, `Group.isModularElement_subgroup_of_injective_latticeHom_of_isDedekind`: normal-sublattice characterization, injective preimage hereditary closure, and elementwise modular reflection for Dedekind groups.
- `Subgroup.normalSublatticeOrderIsoOfOrderIso`, `Subgroup.normalSublatticeOrderIsoOfOrderIso_normalClosureSubgroup`, `Subgroup.normalSublatticeOrderIsoOfOrderIso_normalCoreSubgroup`: restriction of a normality-intertwining subgroup-lattice projectivity to `Subgroup.normalSublattice`.
- `QuaternionGroup.card_two`, `QuaternionGroup.not_isMulCommutative_two`, `QuaternionGroup.conj_eq_self_or_inv`, `Group.normalSublattice_quaternionGroup_two_eq_top`, `Group.exists_isHamiltonian`: structural conjugation law and Hamiltonian witness on $Q_8$.
- `DihedralGroup.not_normal_zpowers_sr_zero_three`, `DihedralGroup.not_isDedekind_three`, `DihedralGroup.not_isPermutable_zpowers_sr_zero_three`, `DihedralGroup.normalCore_zpowers_sr_zero_three`, `DihedralGroup.normalClosure_zpowers_sr_zero_three`, `DihedralGroup.instIsModularLatticeSubgroupThree`, `DihedralGroup.isModularElement_zpowers_sr_zero_three`, `Group.exists_isModularLattice_subgroup_not_isDedekind`, `Subgroup.exists_isModularElement_not_isPermutable`: modular non-Dedekind subgroup lattice and maximal strict normal sandwich in $D_3$.
- `DihedralGroup.not_normal_zpowers_sr_zero_four`, `DihedralGroup.not_isPermutable_zpowers_sr_zero_four`, `DihedralGroup.pentagon_lt_four`, `DihedralGroup.pentagon_sup_inf_lt_four`, `DihedralGroup.normalCore_zpowers_sr_zero_four`, `DihedralGroup.normalClosure_zpowers_sr_zero_four`: pentagon $N_5$ modularity failure and normal sandwich in $D_4$.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; Gorenstein 2007, *Finite Groups*; [Schmidt 1994](https://doi.org/10.1515/9783110868647), *Subgroup Lattices of Groups*; [Tărnăuceanu 2009](https://doi.org/10.1016/j.jalgebra.2009.02.010), *Subgroup commutativity degrees of finite groups*


