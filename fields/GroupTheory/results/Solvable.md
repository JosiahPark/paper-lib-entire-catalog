# Solvable

Area `PaperLib.GroupTheory.Solvable` of DeepMind's PaperLib: 16 modules, 357 public theorems, 110 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AndersonIhrig/BaseTerraces` | 10 | Base-Case Terraces for Cyclic, Symmetric, Dihedral, and Even Abelian Groups |
| `AndersonIhrig/BurnsideRoquette` | 8 | Burnside–Roquette Classification of Finite Binary Two-Groups |
| `AndersonIhrig/OddNormalLift` | 5 | Odd-Order Solvable Normal Extension Theorem for Terraces |
| `AndersonIhrig/StructureProof` | 3 | Klein Four-Group Extensions and the Anderson–Ihrig Structure Proof |
| `AndersonIhrig/SymmetricLift` | 8 | Symmetric Sequencing Lift for Finite Binary Groups |
| `AndersonIhrig/TwoCoreRigidity` | 11 | Odd Core, Two-Core Centralizer Reduction, and Automorphism Rigidity |
| `DerivedLength` | 43 | Conjugation Equivariance, Derived Length, Metabelian Groups, and Cyclic Derived Factors |
| `FrattiniFittingSchurZassenhaus/AbelianSchurZassenhaus` | 41 | Frattini Subgroup, Fitting Subgroup, Burnside Basis, and Schur–Zassenhaus Theory |
| `MaximalNormal` | 26 | Torsion-Free Central Quotients, FC-Centers, and Hall's Maximal Condition on Normal Subgroups |
| `MetabelianAffine` | 40 | Affine Representations of Finitely Generated Metabelian Groups (Groves–Breuillard Theorem) |
| `PLengthCentralizer` | 27 | Burnside's $p'$-Automorphism Lemma, Thompson's $A \times B$ Lemma, and Hall–Higman Lemma 1.2.3 |
| `PruferRank` | 30 | Group Subquotients, Prüfer Rank, Extension Permanence, and Infinite-Rank Wreath Products |
| `ResiduallySolvable` | 33 | Residually Solvable Groups, Solvable Residuals, and Finite-Index Solvable Extensions |
| `SmallestIndexNormal` | 6 | Berkovich's Smallest-Index Theorem and Maximum Agreement for Solvable Groups |
| `TransfiniteDerived` | 36 | Transfinite Derived Series, the Perfect Core, and Transfinitely Solvable Groups |
| `WreathDerivedLength` | 30 | Derived Length and Torsion-Freeness of Wreath Products |

### Base-Case Terraces for Cyclic, Symmetric, Dihedral, and Even Abelian Groups

`PaperLib.GroupTheory.Solvable.AndersonIhrig.BaseTerraces` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Solvable/AndersonIhrig/BaseTerraces.lean) · 10 public theorems · 42 definitions · 1,487 lines

Explicit terrace constructions for the four base-case group families arising in the inductive proof that central quotients of finite solvable binary groups not isomorphic to `Q₈` are terraced: finite cyclic groups `ZMod n`, subgroups of `Equiv.Perm (Fin 4)` of order `≥ 8`, dihedral groups `DihedralGroup (4 * k)` and `DihedralGroup (2 ^ r)`, and even products `ZMod 2 × ZMod (2 * m)` and `DihedralGroup m × Multiplicative (ZMod 2) ≃* DihedralGroup (2 * m)` for odd `m ≥ 3`.

**Main definitions**

- `PaperLib.AndersonIhrig.dihedralGroupProdZModTwoMulEquiv`: explicit multiplicative isomorphism `(DihedralGroup m × Multiplicative (ZMod 2)) ≃* DihedralGroup (2 * m)` for odd `m`.

**Main results**

- `PaperLib.AndersonIhrig.isAddTerraced_zmod`, `PaperLib.AndersonIhrig.isTerraced_zmod`: every finite cyclic group `ZMod n` (`[NeZero n]`) is terraced.
- `PaperLib.AndersonIhrig.isTerraced_alternatingGroup_fin_four`, `PaperLib.AndersonIhrig.isTerraced_perm_fin_four`, `PaperLib.AndersonIhrig.isTerraced_of_subgroup_perm_fin_four_of_eight_le`: `A₄`, `S₄`, and every finite group of order `≥ 8` embedding into `S₄` are terraced.
- `PaperLib.AndersonIhrig.isTerraced_dihedralGroup_four_mul`, `PaperLib.AndersonIhrig.isTerraced_dihedralGroup_two_pow`: `DihedralGroup (4 * k)` (`k ≥ 1`) and `DihedralGroup (2 ^ r)` (`r ≥ 2`) are terraced.
- `PaperLib.AndersonIhrig.isAddTerraced_zmod_two_prod_two_mul_odd`, `PaperLib.AndersonIhrig.isTerraced_dihedralGroup_two_mul_odd`, `PaperLib.AndersonIhrig.isTerraced_dihedralGroup_odd_prod_zmod_two`: `ZMod 2 × ZMod (2 * m)`, `DihedralGroup (2 * m)`, and `DihedralGroup m × Multiplicative (ZMod 2)` are terraced for odd `m ≥ 3`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Base-Case Terraces for Cyclic, Symmetric, Dihedral, and Even Abelian Groups. (10 declarations; Williams 1949; Bailey 1984)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Williams 1949](https://doi.org/10.1071/ch9490149), *Experimental Designs Balanced for the Estimation of Residual Effects of Treatments*; [Bailey 1984](https://doi.org/10.1111/j.2517-6161.1984.tb01305.x), *Quasi-Complete Latin Squares: Construction and Randomization*


### Burnside–Roquette Classification of Finite Binary Two-Groups

`PaperLib.GroupTheory.Solvable.AndersonIhrig.BurnsideRoquette` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Solvable/AndersonIhrig/BurnsideRoquette.lean) · 8 public theorems · 4 definitions · 983 lines

This module establishes universal presentation and central-quotient helpers for generalized quaternion / dicyclic groups `QuaternionGroup n` together with the Burnside–Roquette classification of finite `2`-groups possessing a unique element of order `2`: every finite binary `2`-group is either cyclic or isomorphic to a generalized quaternion group `QuaternionGroup (2 ^ (m - 2))` of cardinality `2 ^ m` (`m ≥ 3`).

**Main definitions**

- `PaperLib.AndersonIhrig.qLiftFun`, `PaperLib.AndersonIhrig.qLiftHom`: universal group homomorphism `QuaternionGroup n →* G` from a pair of generators `(c, x)` satisfying the dicyclic relations.
- `PaperLib.AndersonIhrig.quaternionQuotientCenterEquiv`: central quotient isomorphism `QuaternionGroup n ⧸ Subgroup.center (QuaternionGroup n) ≃* DihedralGroup n` for `n ≥ 2`.

**Main results**

- `PaperLib.AndersonIhrig.qLiftFun_a`, `PaperLib.AndersonIhrig.qLiftFun_xa`, `PaperLib.AndersonIhrig.qLiftHom_bijective`: evaluation simp lemmas and bijectivity criterion for `qLiftHom`.
- `PaperLib.AndersonIhrig.quaternionGroup_center_eq`, `PaperLib.AndersonIhrig.quaternionGroup_natCard_center`: explicit generator and cardinality `2` of `Subgroup.center (QuaternionGroup n)` (`n ≥ 2`).
- `PaperLib.AndersonIhrig.isBinaryGroup_subgroup`, `PaperLib.AndersonIhrig.exists_lt_pow_eq_of_mem_zpowers`: binary-subgroup inheritance and bounded exponent representation in finite cyclic subgroups.
- `PaperLib.AndersonIhrig.isCyclic_or_quaternionGroup_of_isPGroup_two_of_isBinaryGroup`: the Burnside–Roquette theorem classifying finite binary `2`-groups.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Burnside–Roquette Classification of Finite Binary Two-Groups. (8 declarations; Burnside 1911; Roquette 1958; Anderson & Ihrig 1993)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Burnside 1911](https://doi.org/10.1038/088170a0), *Theory of Groups of Finite Order*; [Roquette 1958](https://doi.org/10.1007/bf01900587), *Realisierung von Darstellungen endlicher nilpotenter Gruppen*; [Anderson & Ihrig 1993](https://doi.org/10.1002/jcd.3180010103), *Every finite solvable group with a unique element of order two, except the quaternion group, has a symmetric sequencing*


### Odd-Order Solvable Normal Extension Theorem for Terraces

`PaperLib.GroupTheory.Solvable.AndersonIhrig.OddNormalLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Solvable/AndersonIhrig/OddNormalLift.lean) · 5 public theorems · 6 definitions · 1,490 lines

This module formalizes the Anderson–Ihrig normal extension theorem for terraces across normal odd-order abelian and solvable subgroups of finite groups.

**Main definitions**

- `PaperLib.AndersonIhrig.IsAddBalancedTerrace`: even-odd balanced additive terrace on an additive group of odd size `2 * k + 1`.

**Main results**

- `PaperLib.AndersonIhrig.exists_isAddBalancedTerrace_zmod_odd`: Williams's alternating sequence is an even-odd balanced additive terrace on `ZMod (2 * k + 1)`.
- `PaperLib.AndersonIhrig.exists_isAddBalancedTerrace_prod`: direct product of two finite additive commutative groups with even-odd balanced additive terraces admits one via a snake product.
- `PaperLib.AndersonIhrig.exists_isAddBalancedTerrace_of_odd`: every finite additive commutative group of odd cardinality admits an even-odd balanced additive terrace.
- `PaperLib.AndersonIhrig.isTerraced_of_odd_isMulCommutative_normal`: if `N` is a normal commutative subgroup of odd cardinality in a finite group `M` and `M ⧸ N` is terraced, then `M` is terraced.
- `PaperLib.AndersonIhrig.isTerraced_of_odd_isSolvable_normal`: if `N` is a normal solvable subgroup of odd cardinality in a finite group `M` and `M ⧸ N` is terraced, then `M` is terraced.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Odd-Order Solvable Normal Extension Theorem for Terraces. (5 declarations; Williams 1949; Anderson & Ihrig 1992; Anderson & Ihrig 1993)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Williams 1949](https://doi.org/10.1071/ch9490149), *Experimental Designs Balanced for the Estimation of Residual Effects of Treatments*; [Anderson & Ihrig 1992](https://openalex.org/W2753534842), *All groups of odd order have starter-translate 2-sequencings.*; [Anderson & Ihrig 1993](https://doi.org/10.1002/jcd.3180010103), *Every finite solvable group with a unique element of order two, except the quaternion group, has a symmetric sequencing*


### Klein Four-Group Extensions and the Anderson–Ihrig Structure Proof

`PaperLib.GroupTheory.Solvable.AndersonIhrig.StructureProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Solvable/AndersonIhrig/StructureProof.lean) · 3 public theorems · 2 definitions · 1,171 lines

This module completes the proof of the Anderson–Ihrig (1993) theorem classifying sequenceability of finite solvable binary groups:

1. Minimal-normal and Schur–Zassenhaus reduction showing that every finite group `G` possessing a nontrivial normal solvable subgroup `N` of odd cardinality with `G ⧸ N ≃* Multiplicative (ZMod 2 × ZMod 2)` reduces to an extension of the Klein four-group by `ZMod p` (`p ≥ 3` an odd prime), which is isomorphic either to `Multiplicative (ZMod 2 × ZMod (2 * p))` or to `DihedralGroup p × Multiplicative (ZMod 2)` and is therefore terraced.
2. Full structural case split on `P₀ = twoCore (G ⧸ oddCore G)` (via the Burnside–Roquette classification and `twoCore` automorphism rigidity) proving that the central quotient `G ⧸ binaryInvolutionSubgroup hbin` of every finite solvable binary group `G` not isomorphic to `QuaternionGroup 2` is terraced, and hence `G` is sequenceable by the Bailey–Anderson symmetric sequencing lift.

**Main results**

- `PaperLib.AndersonIhrig.isTerraced_of_quotient_kleinFour_of_odd_nontrivial`: every finite group with a nontrivial normal odd-order solvable subgroup whose quotient is the Klein four-group is terraced.
- `PaperLib.AndersonIhrig.isTerraced_quotient_of_isSolvable_of_isBinaryGroup`: for every finite solvable binary group `G` with `¬ Nonempty (G ≃* QuaternionGroup 2)`, the central quotient `G ⧸ binaryInvolutionSubgroup hbin` is terraced.
- `PaperLib.AndersonIhrig.isSequenceable_of_isSolvable_of_isBinaryGroup`: every finite solvable binary group not isomorphic to `QuaternionGroup 2` is sequenceable.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Klein Four-Group Extensions and the Anderson–Ihrig Structure Proof. (3 declarations; Anderson & Ihrig 1993)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Anderson & Ihrig 1993](https://doi.org/10.1002/jcd.3180010103), *Every finite solvable group with a unique element of order two, except the quaternion group, has a symmetric sequencing*


### Symmetric Sequencing Lift for Finite Binary Groups

`PaperLib.GroupTheory.Solvable.AndersonIhrig.SymmetricLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Solvable/AndersonIhrig/SymmetricLift.lean) · 8 public theorems · 2 definitions · 670 lines

A sequencing of a finite group `G` of even order `2n` is symmetric (a `2`-sequencing lift in the sense of Bailey and Anderson) when its second half reverses its first half up to multiplication by the unique central involution of `G`. In any binary group `G`, the unique element of order `2` is fixed by every inner automorphism and therefore generates a central normal subgroup `Z₂` of cardinality `2`. This module establishes the central involution API for binary groups and proves the Bailey–Anderson symmetric lifting theorem: if `G` is a finite binary group whose central quotient `G ⧸ Z₂` is terraced, then `G` is sequenceable.

**Main definitions**

- `PaperLib.AndersonIhrig.binaryInvolution`: the unique element of order `2` in a binary group `G`.
- `PaperLib.AndersonIhrig.binaryInvolutionSubgroup`: the central normal subgroup of order `2` generated by `binaryInvolution`.

**Main results**

- `PaperLib.AndersonIhrig.orderOf_binaryInvolution`, `PaperLib.AndersonIhrig.binaryInvolution_ne_one`, `PaperLib.AndersonIhrig.binaryInvolution_sq`, `PaperLib.AndersonIhrig.eq_binaryInvolution_of_orderOf_eq_two`: basic order and uniqueness API for `binaryInvolution`.
- `PaperLib.AndersonIhrig.mem_center_binaryInvolution`: the unique involution of a binary group lies in `Subgroup.center G`.
- `PaperLib.AndersonIhrig.normal_binaryInvolutionSubgroup`, `PaperLib.AndersonIhrig.natCard_binaryInvolutionSubgroup`, `PaperLib.AndersonIhrig.mem_binaryInvolutionSubgroup_iff`: normality, cardinality `2`, and two-element membership characterization of `binaryInvolutionSubgroup`.
- `PaperLib.AndersonIhrig.isSequenceable_of_isBinaryGroup_of_isTerraced_quotient`: if `G` is a finite binary group and `G ⧸ binaryInvolutionSubgroup hbin` is terraced, then `G` is sequenceable.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Symmetric Sequencing Lift for Finite Binary Groups. (8 declarations; Anderson & Ihrig 1993)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Anderson & Ihrig 1993](https://doi.org/10.1002/jcd.3180010103), *Every finite solvable group with a unique element of order two, except the quaternion group, has a symmetric sequencing*


### Odd Core, Two-Core Centralizer Reduction, and Automorphism Rigidity

`PaperLib.GroupTheory.Solvable.AndersonIhrig.TwoCoreRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Solvable/AndersonIhrig/TwoCoreRigidity.lean) · 11 public theorems · 7 definitions · 990 lines

This module develops the radical subgroup and automorphism-group reductions needed for the Anderson–Ihrig classification of finite solvable binary groups:

1. The *odd core* `oddCore G` ($O_{2'}(G)$), its normality and odd cardinality on finite groups, triviality of `oddCore (G ⧸ oddCore G)`, and preservation of `IsBinaryGroup` under odd-order normal quotients.
2. The *`2`-core* `twoCore G` ($O_2(G)$), the Fitting centralizer containment `C_H(twoCore H) ≤ twoCore H` when `oddCore H = ⊥` in finite solvable `H`, and the collapse `twoCore H = ⊤` whenever `MulAut (twoCore H)` is a `2`-group.
3. `2`-group automorphism rigidity for `Multiplicative (ZMod (2 ^ r))` (`r ≥ 0`) and `QuaternionGroup (2 ^ s)` (`s ≥ 2`), together with the exceptional isomorphism `MulAut (QuaternionGroup 2) ≃* Equiv.Perm (Fin 4)`.

**Main definitions**

- `PaperLib.AndersonIhrig.oddCore`: largest normal odd-order subgroup $O_{2'}(G)$.
- `PaperLib.AndersonIhrig.twoCore`: largest normal `2`-subgroup $O_2(G)$.

**Main results**

- `PaperLib.AndersonIhrig.normal_oddCore`, `PaperLib.AndersonIhrig.odd_natCard_oddCore`, `PaperLib.AndersonIhrig.le_oddCore_iff_of_normal`, `PaperLib.AndersonIhrig.oddCore_quotient_oddCore_eq_bot`, `PaperLib.AndersonIhrig.isBinaryGroup_quotient_of_odd_natCard`: odd-core and binary-quotient API.
- `PaperLib.AndersonIhrig.normal_twoCore`, `PaperLib.AndersonIhrig.isPGroup_two_twoCore`, `PaperLib.AndersonIhrig.le_twoCore_iff_of_normal`, `PaperLib.AndersonIhrig.centralizer_twoCore_le_of_oddCore_eq_bot`, `PaperLib.AndersonIhrig.eq_twoCore_of_isPGroup_two_mulAut`: Fitting `2`-core centralizer and automorphism rigidity reduction.
- `PaperLib.AndersonIhrig.isPGroup_two_mulAut_zmod_two_pow`, `PaperLib.AndersonIhrig.isPGroup_two_mulAut_quaternionGroup_two_pow`, `PaperLib.AndersonIhrig.nonempty_mulAut_quaternionGroup_two_mulEquiv_perm_fin_four`: automorphism groups of cyclic `2`-groups, higher generalized quaternion `2`-groups, and `Q₈`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Odd Core, Two-Core Centralizer Reduction, and Automorphism Rigidity. (11 declarations; Anderson & Ihrig 1993)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Anderson & Ihrig 1993](https://doi.org/10.1002/jcd.3180010103), *Every finite solvable group with a unique element of order two, except the quaternion group, has a symmetric sequencing*


### Conjugation Equivariance, Derived Length, Metabelian Groups, and Cyclic Derived Factors

`PaperLib.GroupTheory.Solvable.DerivedLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Solvable/DerivedLength.lean) · 43 public theorems · 5 definitions · 931 lines

Flags: 1 formalization caveat

This module develops four reusable group-theoretic foundations over `Mathlib` and `TauCeti`:

1. **Conjugation equivariance on invariant normal subgroups**: kernel identification `(MulAut.conjNormal (H := N)).ker = Subgroup.centralizer (N : Set G)`, conjugation equivariance for `TauCeti.Subgroup.congrOfMapEq α hN`, centralizer commutation criteria, triviality of `MulAut.mapQuotient (Subgroup.centralizer (N : Set G)) α`, and injective factorization into the centralizer of `TauCeti.Subgroup.congrOfMapEq α hN` inside `MulAut N`.
2. **Derived length, metabelian groups, and shift/quotient identities**: `Group.derivedLength`, `Group.IsMetabelian`, isomorphism invariance, subgroup and quotient permanence, and `Subgroup.derivedSeriesDerivedSeriesEquiv`, `Subgroup.quotientSubgroupOfCommutatorEquivCommutatorQuotient`, `Group.derivedLength_derivedSeries`, `Group.derivedLength_quotient_derivedSeries`, and `Group.derivedLength_derivedSeries_quotient_derivedSeries`.
3. **Concrete `[Nontrivial]` separation witnesses**: `DihedralGroup 3` (metabelian, non-abelian, derived length `2`) and `Equiv.Perm (Fin 4)` (solvable, non-metabelian, derived length `3`).
4. **Cyclic metabelian splitting and three cyclic derived factors**: fixed-point-free semidirect splitting of finite metabelian groups with cyclic derived subgroup and cyclic abelianization, and impossibility of three cyclic derived factors in a finite solvable group of derived length `3`.

**Main declarations**

- `MulAut.ker_conjNormal`, `MulAut.congrOfMapEq_mul_conjNormal_mul_inv`, `MulAut.congrOfMapEq_inv_mul_conjNormal_mul`, `MulAut.commute_congrOfMapEq_conjNormal_iff`, `MulAut.commute_congrOfMapEq_conjNormal_of_quotientGroup_congr_eq_one`, `MulAut.commute_congrOfMapEq_conjNormal_of_mapQuotient_eq_one`, `MulAut.mapQuotient_centralizer_eq_one_of_forall_commute_conjNormal`, `MulAut.quotientCentralizerToCentralizerCongrOfMapEq`, `MulAut.quotientCentralizerToCentralizerCongrOfMapEq_injective`
- `Group.derivedLength`, `Group.derivedLength_def`, `Group.derivedSeries_derivedLength_eq_bot`, `Group.derivedLength_le_iff`, `Group.lt_derivedLength_iff`, `Group.derivedLength_eq_zero_iff`, `Group.derivedLength_le_one_iff_isMulCommutative`, `Group.derivedLength_eq_one_iff`, `MulEquiv.derivedLength_eq`, `Group.derivedLength_subgroup_le`, `Group.derivedLength_quotient_le`
- `Group.IsMetabelian`, `Group.isMetabelian_iff`, `Group.isMetabelian_iff_isMulCommutative_commutator`, `Group.IsMetabelian.isMulCommutative_commutator`, `Group.derivedLength_le_two_iff_isMetabelian`, `MulEquiv.isMetabelian_congr`
- `Subgroup.map_subtype_derivedSeries`, `Subgroup.derivedSeriesDerivedSeriesEquiv`, `Subgroup.derivedSeries_quotient_eq_bot_iff`, `Subgroup.quotientSubgroupOfCommutatorEquivCommutatorQuotient`, `Group.derivedLength_derivedSeries`, `Group.derivedLength_quotient_derivedSeries`, `Group.derivedLength_derivedSeries_quotient_derivedSeries`
- `DihedralGroup.isMetabelian`, `DihedralGroup.isMetabelian_three`, `DihedralGroup.not_isMulCommutative_three`, `DihedralGroup.derivedLength_three`, `Equiv.Perm.derivedSeries_three_fin_four`, `Equiv.Perm.isSolvable_fin_four`, `Equiv.Perm.not_isMetabelian_fin_four`, `Equiv.Perm.derivedLength_fin_four`
- `Subgroup.commutator_eq_normalClosure_singleton_of_closure_pair`, `Group.IsMetabelian.exists_isComplement'_commutator_zpowers`, `Group.not_all_derivedFactors_isCyclic_of_derivedLength_eq_three`

**Literature-linked results**

- *theorem, exact match* — Proves conjugation equivariance on invariant normal subgroups, derived-length bounds/characterizations, and metabelian closure properties. (43 declarations; Robinson 1996; Isaacs 2008)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*


### Frattini Subgroup, Fitting Subgroup, Burnside Basis, and Schur–Zassenhaus Theory

`PaperLib.GroupTheory.Solvable.FrattiniFittingSchurZassenhaus.AbelianSchurZassenhaus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Solvable/FrattiniFittingSchurZassenhaus/AbelianSchurZassenhaus.lean) · 41 public theorems · 5 definitions · 1,401 lines

This module develops a unified finite-group-theoretic foundation under standard Lean axioms, covering four classical pillars of finite solvable and `p`-group theory:

1. **Frattini subgroup and non-generators**: `frattiniSubgroup`, its characterization as the set of non-generating elements (`IsNonGenerator`) when the subgroup lattice is coatomic, Frattini's Sylow argument (`frattini_sylow_argument`), and nilpotency of the Frattini subgroup of a finite group (`frattini_eq_nongenerators_and_nilpotent`).
2. **Fitting subgroup and self-centralization**: `fittingSubgroup`, Fitting's theorem on products of normal nilpotent subgroups, the inclusion `frattiniSubgroup G ≤ fittingSubgroup G`, and self-centralization of the Fitting subgroup in finite solvable groups (`fittingSubgroup_nilpotent_selfCentralizing`), with `S₃` and `A₅` witnesses.
3. **Burnside's basis theorem for finite `p`-groups**: `burnsideBasis_pGroup_frattiniRank`, identifying `frattiniSubgroup P` with the subgroup generated by `p`-th powers and commutators, computing the elementary abelian Frattini quotient of rank `Group.rank P`, lifting generating sets, and showing every minimal generating set has size `Group.rank P`, with `ℤ/4ℤ`, `ℤ/2ℤ × ℤ/2ℤ`, and `D₄` witnesses.
4. **Schur–Zassenhaus splitting and conjugacy**: general finite coprime splitting (`schurZassenhaus_exists_complement`), abelian-kernel splitting and conjugacy (`schurZassenhaus_abelianKernel_splitConjugate`), quotient and Frattini-normalizer conjugacy reductions, full solvable-kernel splitting and conjugacy (`schurZassenhaus_solvableKernel_splitConjugate`), and `S₃` / `ℤ/4ℤ` witnesses.

**Main Declarations**

- `GroupTheory.FrattiniPolynomialYangBaxter.frattiniSubgroup`
- `GroupTheory.FrattiniPolynomialYangBaxter.frattini_eq_nongenerators_and_nilpotent`
- `GroupTheory.FrattiniPolynomialYangBaxter.fittingSubgroup_nilpotent_selfCentralizing`
- `GroupTheory.FrattiniPolynomialYangBaxter.burnsideBasis_pGroup_frattiniRank`
- `GroupTheory.FrattiniPolynomialYangBaxter.schurZassenhaus_abelianKernel_splitConjugate`

**Literature-linked results**

- *theorem, exact match* — Proves Frattini's argument and nilpotency, Fitting's theorem and self-centralization in finite solvable groups, Burnside's basis theorem, and Schur–Zassenhaus splitting/conjugacy. (41 declarations; Kurzweil & Stellmacher 2004; Huppert 1967; Aschbacher 2000)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; Gorenstein 2007, *Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Kurzweil & Stellmacher 2004](https://doi.org/10.1007/b97433), *The Theory of Finite Groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Aschbacher 2000](https://doi.org/10.1017/cbo9781139175319), *Finite Group Theory*


### Torsion-Free Central Quotients, FC-Centers, and Hall's Maximal Condition on Normal Subgroups

`PaperLib.GroupTheory.Solvable.MaximalNormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Solvable/MaximalNormal.lean) · 26 public theorems · 4 definitions · 846 lines

This module develops reusable structure theory for infinite locally nilpotent, FC-central, and finitely generated metabelian groups, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Torsion-free locally nilpotent central quotients (Robinson 5.2.19)**: Power-saturation of arbitrary subset centralizers `Subgroup.powSaturated_centralizer` and centers `Subgroup.powSaturated_center` in torsion-free locally nilpotent groups, torsion-freeness of the central quotient `G ⧸ Subgroup.center G` and upper central quotients `G ⧸ Subgroup.upperCentralSeries G k`, and commutativity of any torsion-free locally nilpotent group whose central quotient is locally finite or periodic.
2. **FC-center functoriality, finite-index centralizers, and torsion-free commutativity (Robinson 14.5.9 / B. H. Neumann)**: Pullback and pushforward inclusions for `Group.fcCenter`, idempotence `Group.fcCenter ↥(Group.fcCenter G) = ⊤`, finite index of `Subgroup.centralizer (A : Set G)` for any finitely generated subgroup `A ≤ Group.fcCenter G`, periodicity of the derived subgroup of any FC-group via Schur's theorem, and commutativity `Group.instIsMulCommutativeFCCenter` of `Group.fcCenter G` for every torsion-free group `G`.
3. **Philip Hall's maximal condition on normal subgroups (`Group.HasMaxNormal`, P. Hall 1954)**: Ascending chain condition `Group.HasMaxNormal` on `{N : Subgroup G // N.Normal}`, equivalence with finite normal generation `Group.hasMaxNormal_iff_forall_normal_exists_finset_normalClosure`, surjective and quotient permanence, finite generation of `Group.fcCenter G` under `Group.HasMaxNormal G`, and Philip Hall's theorem `Group.instHasMaxNormalOfFGOfIsMetabelian` proved via Hilbert's Basis Theorem on `MonoidAlgebra ℤ (G ⧸ _root_.commutator G)`.
4. **Wreath-product permanence and `[Nontrivial]` sharpness witnesses**: Metabelianity of `RestrictedWreathProduct A Γ I` for commutative `A` and `Γ`, finite generation of `StandardRestrictedWreathProduct A Γ` for finitely generated `A` and `Γ`, the positive lamplighter witness `(ℤ/2ℤ) ≀ ℤ` (`HasMaxNormal` with non-finitely-generated normal base subgroup), and the negative witness `RestrictedBase (Multiplicative ℤ) ℕ` (commutative and torsion-free, hence metabelian, yet failing `HasMaxNormal`).

**Main definitions**

- `Group.HasMaxNormal`: maximal condition (ascending chain condition) on normal subgroups of `G`.

**Main results**

- `Subgroup.powSaturated_centralizer`, `Subgroup.powSaturated_center`, `Group.instIsMulTorsionFreeQuotientCenter`, `Group.instIsMulTorsionFreeQuotientUpperCentralSeries`, `Group.center_eq_top_of_isLocallyNilpotent_of_isMulTorsion_quotient_center`, `Group.isMulCommutative_of_isLocallyNilpotent_of_isMulTorsion_quotient_center`, `Group.isMulCommutative_of_isLocallyNilpotent_of_isLocallyFinite_quotient_center`
- `Group.comap_fcCenter_le_of_injective`, `Group.subgroupOf_fcCenter_le`, `Group.fcCenter_fcCenter_eq_top`, `Group.map_fcCenter_le_of_surjective`, `Group.centralizer_finiteIndex_of_finite_of_subset_fcCenter`, `Group.centralizer_finiteIndex_of_fg_of_le_fcCenter`, `Group.isMulTorsion_commutator_of_fcCenter_eq_top`, `Group.isMulCommutative_of_fcCenter_eq_top`, `Group.instIsMulCommutativeFCCenter`
- `Group.hasMaxNormal_iff`, `Group.hasMaxNormal_iff_forall_normal_exists_finset_normalClosure`, `Group.HasMaxNormal.exists_finset_normalClosure`, `Group.HasMaxNormal.of_surjective`, `Group.HasMaxNormal.quotient`, `MulEquiv.hasMaxNormal_iff`, `Group.instHasMaxNormalOfFinite`, `Group.fg_fcCenter_of_hasMaxNormal`, `Group.centralizer_fcCenter_finiteIndex_of_hasMaxNormal`
- `Subgroup.commutator_eq_normalClosure_image_commutatorElement`, `Group.instHasMaxNormalOfFGOfIsMetabelian`, `Group.instFGFCCenterOfFGOfIsMetabelian`, `Group.centralizer_fcCenter_finiteIndex_of_fg_of_isMetabelian`, `Group.hasMaxNormal_iff_fg_of_isMulCommutative`
- `RestrictedWreathProduct.instIsMetabelian`, `RestrictedBase.instIsMulCommutative`, `RestrictedBase.instIsMulTorsionFree`, `RestrictedBase.not_hasMaxNormal`, `RestrictedWreathProduct.not_fg_range_inl`, `StandardRestrictedWreathProduct.lamplighter_hasMaxNormal_and_not_fg_base`, `RestrictedBase.multiplicativeInt_nat_not_hasMaxNormal_witness`

**Literature-linked results**

- *theorem, exact match* — Proves power-saturation and torsion-freeness of central quotients in torsion-free locally nilpotent groups (Robinson 5.2.19). (7 declarations; Robinson 1996; Lennox & Robinson 2004)
- *theorem, exact match* — Proves B. H. Neumann's FC-center centralizer index and commutator-torsion theorems (Robinson 14.5.9). (11 declarations; Neumann 1951; Robinson 1996)
- *theorem, exact match* — Proves Philip Hall's (1954) theorem that finitely generated metabelian groups satisfy the maximal condition on normal subgroups. (8 declarations; Hall 1954; Lennox & Robinson 2004)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Lennox & Robinson 2004](https://doi.org/10.1093/acprof:oso/9780198507284.001.0001), *The Theory of Infinite Soluble Groups*; [Hall 1954](https://doi.org/10.1112/plms/s3-4.1.419), *Finiteness conditions for soluble groups*; [Neumann 1951](https://doi.org/10.1112/plms/s3-1.1.178), *Groups with Finite Classes of Conjugate Elements (In Memoriam Issai Schur)*


### Affine Representations of Finitely Generated Metabelian Groups (Groves–Breuillard Theorem)

`PaperLib.GroupTheory.Solvable.MetabelianAffine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Solvable/MetabelianAffine.lean) · 40 public theorems · 8 definitions · 977 lines

This module proves the Groves (1978) / Breuillard (2007) affine representation theorem for finitely generated metabelian groups that are not virtually nilpotent, using the explicit commutator-cocycle construction over the residue field of a minimal prime ideal of the annihilator of `[G, G]` over `ℤ[G^ab]`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Group.CommutatorModule`, `Group.CommutatorModule.mkComm`, `Group.instAddCommGroupCommutatorModule`, `Group.CommutatorModule.actRingHom`, `Group.instModuleCommutatorModule`: additive `MonoidAlgebra ℤ (Abelianization G)`-module structure on `[G, G]` for a metabelian group via conjugation.
- `Group.unitMapOfPrime`: canonical unit homomorphism `G^ab →* (ℤ[G^ab] ⧸ P)ˣ` attached to an ideal `P`.
- `Group.characterOfPrime`: multiplicative character `G →* P.ResidueFieldˣ` induced by a prime ideal `P` of `ℤ[G^ab]`.
- `Group.grovesCocycle`, `Group.grovesAffineHom`: explicit Groves translation 1-cocycle and associated affine homomorphism `G →* TauCeti.AffineGroup K`.

**Main results**

- `Group.CommutatorModule.single_smul_val`, `Group.CommutatorModule.single_one_smul_val`, `Group.CommutatorModule.mkComm_right_eq_one_sub_single_smul`, `Group.CommutatorModule.mkComm_mul_left`: conjugation action, commutator, and cocycle identities in `CommutatorModule G`.
- `Group.isNoetherianRing_monoidAlgebra_abelianization`, `Group.isFinitelyGeneratedRing_monoidAlgebra_abelianization`, `Group.moduleFinite_commutatorModule`: Noetherianity and finite generation of `ℤ[G^ab]`, and finite generation of `CommutatorModule G` over `ℤ[G^ab]`.
- `Group.isVirtuallyNilpotent_of_forall_minimalPrimes_finite_unitRange`: minimal-prime virtual nilpotency criterion for finitely generated metabelian groups.
- `Group.exists_ne_zero_linearMap_residueField`, `Group.field_fg_residueField_monoidAlgebra_abelianization`: existence of a nonzero equivariant linear functional into `P.ResidueField` (a finitely generated field) at any prime `P` containing the annihilator of a finitely generated module.
- `Group.exists_not_isOfFinOrder_of_fg_infinite`, `Group.not_isMulCommutative_of_mem_affineGroup`, `Group.not_isVirtuallyNilpotent_of_mem_affineGroup`: infinite-order linear element criterion and non-commutativity / non-virtual-nilpotency of affine subgroups.
- `Group.exists_affineGroup_hom_of_fg_isMetabelian_not_isVirtuallyNilpotent`, `Group.exists_affineGroup_hom_of_fg_isMetabelian_hasExponentialGrowth`, `BaumslagSolitarOne.isMetabelian`, `Group.exists_nontrivial_fg_isMetabelian_not_isVirtuallyNilpotent_affine`: headline Groves–Breuillard theorem, exponential-growth specialization, and concrete witness on `BaumslagSolitarOne 2`.

**Literature-linked results**

- *theorem, exact match* — Proves the Groves (1978) / Breuillard (2007) affine representation theorem for finitely generated non-virtually-nilpotent metabelian groups. (40 declarations; Groves 1978; Breuillard 2007)

**Sources**: [Lennox & Robinson 2004](https://doi.org/10.1093/acprof:oso/9780198507284.001.0001), *The Theory of Infinite Soluble Groups*; [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Groves 1978](https://doi.org/10.1215/ijm/1256048838), *Soluble groups with every proper quotient polycyclic*; [Breuillard 2007](https://doi.org/10.4310/pamq.2007.v3.n4.a4), *On Uniform Exponential Growth for Solvable Groups*


### Burnside's $p'$-Automorphism Lemma, Thompson's $A \times B$ Lemma, and Hall–Higman Lemma 1.2.3

`PaperLib.GroupTheory.Solvable.PLengthCentralizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Solvable/PLengthCentralizer.lean) · 27 public theorems · 8 definitions · 1,484 lines

Proves three foundational centralizer and coprime-action theorems for finite $p$-groups and $p$-solvable groups, upper $p$-series functoriality, and `[Nontrivial]` witnesses, all under standard Lean axioms:

1. **Burnside's Coprime Automorphism Lemma on Frattini Quotients**: `MulAction.smul_eq_self_of_frattini_quotient`, `MulAction.smul_eq_self_of_mk'_frattini_eq`, `MulAction.fixedPoints_subgroup_eq_top_of_frattini_quotient`, `MulAction.smul_eq_self_of_coprime_commutator_fixed`.
2. **Thompson's $A \times B$ Lemma**: `MulAction.isTrivial_of_coprime_commute_centralizer`, `MulAction.fixedPoints_subgroup_eq_top_of_coprime_commute_centralizer`, `MulAction.isTrivial_of_coprime_prod_centralizer`, `Subgroup.le_centralizer_of_isPGroup_commute`.
3. **Upper $p$-series functoriality and Hall–Higman Lemma 1.2.3**: `Subgroup.map_upperPSeries_le_of_surjective`, `Subgroup.upperPSeries_subgroupOf_le`, `Group.IsPLengthAtMostOne.{of_surjective,quotient,subgroup}`, `Subgroup.centralizer_pCore_le_of_isPSolvable_of_piCore_eq_bot`, `Subgroup.centralizer_pCore_eq_map_center_of_isPSolvable_of_piCore_eq_bot`, `Group.centralizer_upperPSeries_two_quotient_le`, `Subgroup.comap_centralizer_upperPSeries_two_le_of_isPSolvable`, `Group.mem_upperPSeries_two_of_forall_commutator_mem_piCore`, `Group.centralizer_upperPSeries_two_le_of_isPSolvable`.
4. **Domain-authentic `[Nontrivial]` positive and sharpness witnesses** (`Section 4`),

**Public declarations** (extracted from source; the module docstring lists none)

`smul_eq_self_of_coprime_commutator_fixed`, `smul_eq_self_of_frattini_quotient`, `smul_eq_self_of_mk'_frattini_eq`, `fixedPoints_subgroup_eq_top_of_frattini_quotient`, `isTrivial_of_coprime_commute_centralizer`, `fixedPoints_subgroup_eq_top_of_coprime_commute_centralizer`, `isTrivial_of_coprime_prod_centralizer`, `le_centralizer_of_isPGroup_commute`, `map_upperPSeries_le_of_surjective`, `upperPSeries_subgroupOf_le`, `IsPLengthAtMostOne.of_surjective`, `IsPLengthAtMostOne.quotient`, `IsPLengthAtMostOne.subgroup`, `centralizer_pCore_le_of_isPSolvable_of_piCore_eq_bot`, `centralizer_pCore_eq_map_center_of_isPSolvable_of_piCore_eq_bot`, `centralizer_upperPSeries_two_quotient_le`, `comap_centralizer_upperPSeries_two_le_of_isPSolvable`, `mem_upperPSeries_two_of_forall_commutator_mem_piCore`, `centralizer_upperPSeries_two_le_of_isPSolvable`, `MulAction.burnside_frattini_zmod_four_faithful_witness`, `MulAction.burnside_frattini_noncoprime_zmod_four_sharpness`, `MulAction.thompson_ab_v4_positive_witness`, `MulAction.thompson_ab_c3_c2_faithful_witness`, `MulAction.thompson_ab_noncoprime_sharpness`, `Group.hallHigman_perm_fin_four_three_witness`, `Group.hallHigman_perm_fin_four_two_witness`, `Group.not_centralizer_upperPSeries_two_le_alternatingGroup_fin_five`

**Literature-linked results**

- *theorem, exact match* — Proves Burnside's coprime p'-automorphism lemma on Frattini quotients of finite p-groups. (6 declarations; Gorenstein 2007; Isaacs 2008)
- *theorem, exact match* — Proves Thompson's A × B lemma for coprime actions on finite p-groups. (4 declarations; Thompson 1964; Gorenstein 2007)
- *theorem, exact match* — Proves upper p-series functoriality and Hall–Higman Lemma 1.2.3 for finite p-solvable groups. (17 declarations; Hall & Higman 1956; Gorenstein 2007)

**Sources**: Gorenstein 2007, *Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Kurzweil & Stellmacher 2004](https://doi.org/10.1007/b97433), *The Theory of Finite Groups*; [Thompson 1964](https://doi.org/10.1016/0021-8693(64)90006-7), *Normal p-complements for finite groups*; [Hall & Higman 1956](https://doi.org/10.1112/plms/s3-6.1.1), *On the p-Length of p-Soluble Groups and Reduction Theorems for Burnside's Problem*


### Group Subquotients, Prüfer Rank, Extension Permanence, and Infinite-Rank Wreath Products

`PaperLib.GroupTheory.Solvable.PruferRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Solvable/PruferRank.lean) · 30 public theorems · 2 definitions · 869 lines

This module develops the general theory of group subquotients (`PaperLib.Group.IsSubquotient`) and finite Prüfer rank (`PaperLib.Group.HasFiniteRank`) under standard Lean axioms, together with extension closure and infinite-rank obstructions for restricted direct products, standard restricted wreath products, and infinite-rank free abelian groups:

1. **Group subquotients (`PaperLib.Group.IsSubquotient`)**: universe-polymorphic definition of `Q` as a quotient `H ⧸ K` of a subgroup `H ≤ G`, equivalent characterizations via surjective homomorphisms `H →* Q` and ambient subgroups `K ≤ H ≤ G`, preorder laws (`refl`, `trans`), isomorphism invariance, and downward permanence of solvability, metabelianity, local finiteness, and virtual abelianity.
2. **Prüfer rank / finite rank (`PaperLib.Group.HasFiniteRank`)**: uniform generator bounds on finitely generated subgroups, equivalent `ℕ` and `Finset`-closure formulations, subgroup/quotient/surjection/subquotient permanence, two-way extension closure `HasFiniteRank G ↔ HasFiniteRank N ∧ HasFiniteRank (G ⧸ N)`, direct-product and finite-product instances, and finite-rank results for finite groups, cyclic groups, finitely generated commutative groups, and finitely generated virtually abelian groups.
3. **Infinite-rank wreath products and free abelian groups**: proof that `RestrictedBase A I` (`[Nontrivial A] [Infinite I]`), `StandardRestrictedWreathProduct A Γ` (`[Nontrivial A] [Infinite Γ]`), and `Multiplicative (ι →₀ ℤ)` (`[Infinite ι]`) do not have finite Prüfer rank, together with `[Nontrivial]` separation witnesses on `Multiplicative ℤ` and the lamplighter group `StandardRestrictedWreathProduct (Multiplicative (ZMod 2)) (Multiplicative ℤ)`.

**Main definitions**

- `PaperLib.Group.IsSubquotient`: group subquotient (section) relation `Q ≃* (H ⧸ K)`.
- `PaperLib.Group.HasFiniteRank`: finite Prüfer (special) rank typeclass.

**Main results**

- `PaperLib.Group.isSubquotient_iff_exists_surjective`, `PaperLib.Group.isSubquotient_iff_exists_subgroupOf`, `PaperLib.Group.IsSubquotient.refl`, `PaperLib.Group.IsSubquotient.trans`, `PaperLib.MulEquiv.isSubquotient_congr`, `PaperLib.Group.IsSubquotient.isSolvable`, `PaperLib.Group.IsSubquotient.isMetabelian`, `PaperLib.Group.IsSubquotient.isLocallyFinite`, `PaperLib.Group.IsSubquotient.isVirtuallyAbelian`.
- `PaperLib.Group.hasFiniteRank_iff`, `PaperLib.Group.hasFiniteRank_iff_exists_nat`, `PaperLib.Group.hasFiniteRank_iff_finset`, `PaperLib.MulEquiv.hasFiniteRank_iff`, `PaperLib.Group.HasFiniteRank.subgroup`, `PaperLib.Group.HasFiniteRank.of_injective`, `PaperLib.Group.HasFiniteRank.of_surjective`, `PaperLib.Group.HasFiniteRank.quotient`, `PaperLib.Group.IsSubquotient.hasFiniteRank`, `PaperLib.Group.hasFiniteRank_extension_iff`, `PaperLib.Group.HasFiniteRank.prod`, `PaperLib.Group.HasFiniteRank.pi`, `PaperLib.Group.HasFiniteRank.of_finite`, `PaperLib.Group.HasFiniteRank.of_isCyclic`, `PaperLib.Group.HasFiniteRank.of_isMulCommutative_fg`, `PaperLib.Group.HasFiniteRank.of_isVirtuallyAbelian`.
- `PaperLib.RestrictedBase.not_hasFiniteRank`, `PaperLib.RestrictedWreathProduct.not_hasFiniteRank`, `PaperLib.StandardRestrictedWreathProduct.not_hasFiniteRank`, `PaperLib.Group.not_hasFiniteRank_multiplicative_finsupp_int`, `PaperLib.RestrictedWreathProduct.instIsMetabelianOfIsMulCommutative`, `PaperLib.Group.hasFiniteRank_multiplicative_int`, `PaperLib.StandardRestrictedWreathProduct.lamplighter_fg_isMetabelian_not_hasFiniteRank`.

**Literature-linked results**

- *theorem, close match* — Proves closure of finite Prüfer rank under subquotients and extensions, and infinite-rank obstructions for wreath and direct products. (29 declarations; Lennox & Robinson 2004; Segal 1983; Neumann 1964)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Lennox & Robinson 2004](https://doi.org/10.1093/acprof:oso/9780198507284.001.0001), *The Theory of Infinite Soluble Groups*; [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Neumann 1964](https://doi.org/10.1007/bf01109904), *On the structure of standard wreath products of groups*


### Residually Solvable Groups, Solvable Residuals, and Finite-Index Solvable Extensions

`PaperLib.GroupTheory.Solvable.ResiduallySolvable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Solvable/ResiduallySolvable.lean) · 33 public theorems · 5 definitions · 773 lines

This module develops the theory of residually solvable groups (`PaperLib.Group.IsResiduallySolvable`) and residually finite-solvable groups (`PaperLib.Group.IsResiduallyFiniteSolvable`), the solvable residual (`PaperLib.Group.solvableResidual`) and its universal maximal residually solvable quotient, the residual finite-solvability of free groups of arbitrary rank (via `TauCeti`'s residual $2$-finiteness theorem), finite-index solvable-quotient extensions, and concrete `[Nontrivial]` positive and negative witnesses. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Group.IsResiduallySolvable`: a group `G` is residually solvable if every non-identity element lies outside some normal subgroup with solvable quotient.
- `PaperLib.Group.IsResiduallyFiniteSolvable`: a group `G` is residually finite-solvable if every non-identity element lies outside some finite-index normal subgroup with solvable quotient.
- `PaperLib.Group.solvableResidual`: the intersection of all normal subgroups of `G` with solvable quotient.
- `PaperLib.Group.liftSolvableResidual`: universal descent of a homomorphism into a residually solvable group through `G ⧸ PaperLib.Group.solvableResidual G`.
- `PaperLib.Group.quotientSolvableResidualEquivOfSurjective`: canonical isomorphism `H ⧸ PaperLib.Group.solvableResidual H ≃* G` induced by a surjection `π : H →* G` onto a residually solvable group with `π.ker ≤ PaperLib.Group.solvableResidual H`.

**Main results**

- `PaperLib.Group.isResiduallySolvable_iff`, `PaperLib.Group.isResiduallySolvable_iff_forall_exists_hom`, `PaperLib.Group.isResiduallyFiniteSolvable_iff`, `PaperLib.Group.isResiduallyFiniteSolvable_iff_forall_exists_hom`: quotient and homomorphism characterizations of residual solvability and residual finite-solvability.
- `PaperLib.Group.IsResiduallySolvable.of_injective`, `PaperLib.Group.IsResiduallyFiniteSolvable.of_injective`, `PaperLib.Group.IsResiduallySolvable.instSubgroup`, `PaperLib.Group.IsResiduallyFiniteSolvable.instSubgroup`, `PaperLib.Group.IsResiduallySolvable.instPi`, `PaperLib.Group.IsResiduallyFiniteSolvable.instPi`, `PaperLib.Group.isResiduallySolvable_congr`, `PaperLib.Group.isResiduallyFiniteSolvable_congr`: permanence under injective homomorphisms, subgroups, arbitrary direct products, and group isomorphisms.
- `PaperLib.Group.isResiduallySolvable_iff_solvableResidual_eq_bot`, `PaperLib.Group.instIsResiduallySolvableQuotientSolvableResidual`, `PaperLib.Group.existsUnique_monoidHom_comp_mk'_solvableResidual`, `PaperLib.Group.isResiduallySolvable_quotient_iff`, `PaperLib.Group.le_solvableResidual_of_le_commutator`, `PaperLib.Group.iInf_derivedSeries_le_solvableResidual`: universal property of the maximal residually solvable quotient, containment of perfect subgroups, and comparison with the intersection of the derived series.
- `PaperLib.FreeGroup.instIsResiduallyFiniteSolvable`, `PaperLib.FreeGroup.instIsResiduallySolvable`: free groups of arbitrary rank are residually finite-solvable and residually solvable.
- `PaperLib.Group.isResiduallyFiniteSolvable_of_normal_finiteIndex`, `PaperLib.Group.isResiduallySolvable_of_normal_finiteIndex`, `PaperLib.Group.isResiduallyFiniteSolvable_of_hom_finite_solvable_free_ker`: finite-index normal extensions of residually finite-solvable groups by finite solvable quotients remain residually finite-solvable.
- `PaperLib.FreeGroup.isResiduallyFiniteSolvable_fin_two`, `PaperLib.Group.solvableResidual_alternatingGroup_fin_five`, `PaperLib.Group.not_isResiduallySolvable_alternatingGroup_fin_five`, `PaperLib.Group.not_isResiduallyFiniteSolvable_alternatingGroup_fin_five`: concrete `[Nontrivial]` positive (`FreeGroup (Fin 2)`) and negative (`alternatingGroup (Fin 5)`) witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves universal quotient properties of the solvable residual, residual finite-solvability of free groups, and finite-index extension theorems. (33 declarations; Gruenberg 1957; Robinson 1996)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Lennox & Robinson 2004](https://doi.org/10.1093/acprof:oso/9780198507284.001.0001), *The Theory of Infinite Soluble Groups*; [Gruenberg 1957](https://doi.org/10.1112/plms/s3-7.1.29), *Residual Properties of Infinite Soluble Groups*


### Berkovich's Smallest-Index Theorem and Maximum Agreement for Solvable Groups

`PaperLib.GroupTheory.Solvable.SmallestIndexNormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Solvable/SmallestIndexNormal.lean) · 6 public theorems · 1 definitions · 969 lines

This module proves textbook results on maximal normal subgroups and smallest-index proper subgroups of solvable groups, and applies them to characterize the maximum agreement `Λ_{G, H}` of homomorphism codes when either `G` or `H` is solvable:

- In any solvable group, a normal subgroup is maximal normal iff it has prime index;
- Berkovich's theorem: in any finite solvable group, every proper subgroup of smallest index is normal;
- Every prime factor of `[G : K]` (where `K` is the `(G, H)`-irrelevant kernel) is the order of an element of `H`;
- If `H` is solvable, then `G / K` is solvable;
- Characterization of `Λ_{G, H}` when `G` or `H` is solvable (and in particular when `G` is finite abelian).

**Main definitions**

- `PaperLib.GroupTheory.IsMaximalNormal`: `N` is a proper normal subgroup with no proper normal subgroup strictly between `N` and `⊤`.

**Main results**

- `PaperLib.GroupTheory.isMaximalNormal_iff_prime_index`: in a solvable group, a normal subgroup is maximal normal iff its index is prime.
- `PaperLib.GroupTheory.normal_of_smallest_index_of_isSolvable`: Berkovich's theorem — every proper subgroup of smallest index in a finite solvable group is normal.
- `PaperLib.GroupTheory.exists_orderOf_eq_of_prime_dvd_index_irrelevantKernel`: every prime divisor of `[G : K]` is realized as the order of an element in `H`.
- `PaperLib.GroupTheory.isSolvable_quotient_irrelevantKernel`: solvability of `H` implies solvability of `G ⧸ irrelevantKernel G H`.
- `PaperLib.GroupTheory.homMaxAgreement_eq_of_isSolvable`: exact formula for `Λ_{G, H}` when `G` or `H` is solvable.
- `PaperLib.GroupTheory.homMaxAgreement_eq_of_commGroup`: specialization to finite abelian `G`.

**Sources**: [Babai, Black & Wuu 2018](https://doi.org/10.4230/lipics.approx-random.2018.29), *List-Decoding Homomorphism Codes with Arbitrary Codomains*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*


### Transfinite Derived Series, the Perfect Core, and Transfinitely Solvable Groups

`PaperLib.GroupTheory.Solvable.TransfiniteDerived` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Solvable/TransfiniteDerived.lean) · 36 public theorems · 3 definitions · 696 lines

This module develops the `Ordinal`-indexed transfinite derived series `Subgroup.transfiniteDerived` of a subgroup (and of a group via `⊤`), compares it termwise with the transfinite lower central series `Subgroup.transfiniteLowerCentral`, constructs the perfect core `Group.perfectCore` as the join of all perfect subgroups and identifies it as the terminal stabilization limit of the transfinite derived series, defines transfinitely solvable (hypoabelian) groups `Group.IsTransfinitelySolvable`, and establishes concrete nontrivial examples separating solvability, transfinite nilpotence, and transfinite solvability. All definitions and results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Subgroup.transfiniteDerived`: the `Ordinal`-indexed transfinite derived series `δ_α(H)` of a subgroup `H ≤ G`.
- `Group.perfectCore`: the perfect core (unique largest perfect subgroup) of a group `G`.
- `Group.IsTransfinitelySolvable`: typeclass for transfinitely solvable (hypoabelian, Kurosh $SI^*$) groups.

**Main results**

- `Subgroup.transfiniteDerived_zero`, `Subgroup.transfiniteDerived_add_one`, `Subgroup.transfiniteDerived_succ`, `Subgroup.transfiniteDerived_limit`, `Subgroup.transfiniteDerived_natCast`, `Subgroup.top_transfiniteDerived_natCast`, `Subgroup.transfiniteDerived_omega0`, `Subgroup.top_transfiniteDerived_omega0`: ordinal recursion, finite-ordinal identification with `Subgroup.derivedSeries`, and `ω₀`-limit formulas.
- `Subgroup.transfiniteDerived_normal`, `Subgroup.transfiniteDerived_characteristic`, `Subgroup.transfiniteDerived_antitone`, `Subgroup.transfiniteDerived_mono`, `Subgroup.map_transfiniteDerived_le`, `Subgroup.map_transfiniteDerived_mulEquiv`, `Subgroup.comap_transfiniteDerived_mulEquiv`, `Subgroup.transfiniteDerived_eq_of_le_of_add_one_eq`, `Subgroup.transfiniteDerived_le_transfiniteLowerCentral`: normality, characteristicity, monotonicity, functoriality, successor stabilization, and comparison with the transfinite lower central series.
- `Group.le_perfectCore_of_isPerfect`, `Group.instIsPerfectPerfectCore`, `Group.map_perfectCore_le`, `MulEquiv.map_perfectCore`, `Group.instCharacteristicPerfectCore`, `Group.instNormalPerfectCore`, `Group.exists_ordinal_transfiniteDerived_eq_perfectCore`, `Group.exists_nat_derivedSeries_eq_perfectCore`, `Group.perfectCore_quotient_perfectCore_eq_bot`, `Group.isSolvable_quotient_perfectCore`: universal property, stabilization of the transfinite derived series at `Group.perfectCore`, and quotient idempotence.
- `Group.isTransfinitelySolvable_iff`, `Group.isTransfinitelySolvable_iff_perfectCore_eq_bot`, `Group.isTransfinitelySolvable_iff_forall_isPerfect_subsingleton`, `Group.isTransfinitelySolvable_congr`, `Group.isTransfinitelySolvable_of_isSolvable`, `Group.isTransfinitelySolvable_of_isTransfinitelyNilpotent`, `Group.isTransfinitelySolvable_iff_isSolvable_of_finite`, `Subgroup.isTransfinitelySolvable_of_isTransfinitelySolvable`, `Group.isTransfinitelySolvable_quotient_perfectCore`, `Group.perfectCore_le_ker_of_isTransfinitelySolvable`: characterizations, hierarchy bridges, and permanence of `Group.IsTransfinitelySolvable`.
- `FreeGroup.transfiniteDerived_omega0`, `FreeGroup.isTransfinitelySolvable_finTwo_and_not_isSolvable`, `Equiv.Perm.isTransfinitelySolvable_and_not_isTransfinitelyNilpotent_fin_three`, `AlternatingGroup.perfectCore_finFive`, `AlternatingGroup.not_isTransfinitelySolvable_finFive`: concrete nontrivial separating examples.

**Literature-linked results**

- *theorem, exact match* — Proves stabilization of the transfinite derived series at the perfect core and comparison with the transfinite lower central series. (36 declarations; Robinson 1996; Lennox & Robinson 2004)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Lennox & Robinson 2004](https://doi.org/10.1093/acprof:oso/9780198507284.001.0001), *The Theory of Infinite Soluble Groups*


### Derived Length and Torsion-Freeness of Wreath Products

`PaperLib.GroupTheory.Solvable.WreathDerivedLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Solvable/WreathDerivedLength.lean) · 30 public theorems · 6 definitions · 677 lines

This module develops the normal base-subgroup decomposition, derived-length bounds, exact derived-length formulas, and torsion-freeness permanence for both Mathlib's regular wreath product `D ≀ᵣ Q` (`RegularWreathProduct D Q`) and permutation wreath products `TauCeti.PermutationWreathProduct D Q X`, and applies iterated regular wreath products to construct finite and torsion-free solvable groups of every prescribed derived length `n : ℕ`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.RegularWreathProduct.baseSubgroup`, `PaperLib.RegularWreathProduct.baseMulEquiv`, `PaperLib.RegularWreathProduct.quotientBaseMulEquiv`: the normal base subgroup `ker(rightHom)` of `D ≀ᵣ Q` and its canonical identifications with `Q → D` and `(D ≀ᵣ Q) ⧸ baseSubgroup D Q ≃* Q`.
- `PaperLib.RegularWreathProduct.single`: single-coordinate base embeddings `D →* D ≀ᵣ Q`.
- `PaperLib.PermutationWreathProduct.quotientBaseMulEquiv`: canonical quotient isomorphism `TauCeti.PermutationWreathProduct D Q X ⧸ baseSubgroup ≃* Q`.

**Main results**

- `PaperLib.RegularWreathProduct.isSolvable`, `PaperLib.RegularWreathProduct.derivedLength_le`, `PaperLib.RegularWreathProduct.derivedLength_add_one`, `PaperLib.RegularWreathProduct.isMulTorsionFree`: solvability, upper bound `derivedLength (D ≀ᵣ Q) ≤ derivedLength D + derivedLength Q`, exact formula `derivedLength (D ≀ᵣ Q) = derivedLength D + 1` for solvable `D` and nontrivial commutative `Q`, and torsion-freeness permanence.
- `PaperLib.PermutationWreathProduct.isSolvable`, `PaperLib.PermutationWreathProduct.derivedLength_le`, `PaperLib.PermutationWreathProduct.derivedLength_add_one`, `PaperLib.PermutationWreathProduct.isMulTorsionFree`: solvability, derived-length upper bound, regular-action exact derived length, and torsion-freeness for permutation wreath products.
- `PaperLib.Group.exists_finite_isSolvable_derivedLength_eq`, `PaperLib.Group.exists_torsionFree_isSolvable_derivedLength_eq`, `PaperLib.Group.exists_isSolvable_derivedLength_eq`: realization of every natural number `n : ℕ` as the derived length of a finite solvable group and of a torsion-free solvable group.
- `PaperLib.Group.sharpness_wreath_subsingleton_left`, `PaperLib.Group.sharpness_wreath_subsingleton_right`: subsingleton-factor examples showing that a subsingleton left factor collapses `D ≀ᵣ Q` to an abelian group of derived length `1` and that `[Nontrivial Q]` cannot be dropped from `PaperLib.RegularWreathProduct.derivedLength_add_one`.

**Literature-linked results**

- *theorem, exact match* — Proves exact derived-length formulas, torsion-freeness permanence, and construction of solvable groups of arbitrary derived length. (30 declarations; Neumann 1964; Neumann, Neumann & Neumann 1962; Robinson 1996)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Neumann 1964](https://doi.org/10.1007/bf01109904), *On the structure of standard wreath products of groups*; [Neumann, Neumann & Neumann 1962](https://doi.org/10.1007/bf01162367), *Wreath products and varieties of groups*


