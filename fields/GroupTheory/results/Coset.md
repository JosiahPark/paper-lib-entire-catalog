# Coset

Area `PaperLib.GroupTheory.Coset` of DeepMind's PaperLib: 14 modules, 605 public theorems, 80 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Affine` | 133 | Affine Cosets, Ternary Heap Closure, and the Complete Lattice of Coset Subsets |
| `ConjugateCoset` | 22 | Cosets Contained in a Single Conjugacy Class and the Guralnick–Navarro Theorems |
| `Cover` | 55 | Irredundant Coset Coverings, Index Multiplicities, and Herzog–Schönheim–Mirsky Theorems |
| `DoubleCoset/Commensurable` | 33 | Double-Coset Product Splittings, Commensurability, Orbit Bijections, and 2-Transitivity |
| `DoubleCoset/Involution` | 26 | Double-Coset Set Realization, Quotient Inversion, and Self-Inverse Parity |
| `DoubleCoset/Product` | 22 | Pointwise Multiplication, Collapse Criteria, and Normalizer Actions on Double Cosets |
| `DoubleCoset/Quotient` | 43 | Double-Coset Quotient Equivalences, Functoriality, and Surjective Descent |
| `Equivariant` | 69 | Equivariant Coset Functoriality, Normalizer Weyl Automorphisms, and Product Decompositions |
| `FixedPointCoset` | 33 | Fixed-Point-Free Automorphisms and Conjugate Coset Solvability Reductions |
| `Helly` | 34 | Helly-Type Theorems for Cosets of Integers and the Circle Group |
| `MultiCover` | 31 | Multiple Left-Coset Coverings and Sun's Theorem |
| `SubgroupCover` | 47 | Proper Subgroup Coverings and Scorza's Three-Subgroup Theorem |
| `SubgroupCoverProduct` | 5 | Coprime-Order Product and Primary-Component Subgroup Covering Formulas |
| `Transversal` | 52 | Two-Sided Transversals, Common Coset Representatives, and Double-Coset Degree Criteria |

### Affine Cosets, Ternary Heap Closure, and the Complete Lattice of Coset Subsets

`PaperLib.GroupTheory.Coset.Affine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coset/Affine.lean) · 133 public theorems · 8 definitions · 1,018 lines

This module develops the left–right symmetric theory of coset subsets and ternary-closed affine subsets of a group $G$ under the Prüfer–Baer heap operation $(x, y, z) \mapsto x y^{-1} z$, together with their additive counterparts via `@[to_additive]`.

**Main declarations**

- `Subgroup.IsMulCoset`, `AddSubgroup.IsAddCoset`, `Subgroup.IsMulTernaryClosed`, `AddSubgroup.IsAddTernaryClosed`, `AddSubgroup.isAddTernaryClosed_iff_sub_add`: coset and ternary-closure predicates with pointwise characterizations $S S^{-1} S = S$.
- `Subgroup.IsMulTernaryClosed.rightDirectionSubgroup`, `Subgroup.IsMulTernaryClosed.leftDirectionSubgroup`, `Subgroup.isMulCoset_tfae`: direction subgroups $S^{-1} S$ and $S S^{-1}$ and the Prüfer–Baer five-way characterization.
- `Subgroup.inv_leftCoset_mul_leftCoset`, `Subgroup.leftCoset_mul_inv_leftCoset`, `Subgroup.rightCoset_mul_inv_rightCoset`, `Subgroup.inv_rightCoset_mul_rightCoset`, `Subgroup.leftCoset_eq_leftCoset_iff`, `Subgroup.rightCoset_eq_rightCoset_iff`, `Subgroup.inv_leftCoset_mul_eq_mul_inv_iff_mem_normalizer`, `Subgroup.inv_leftCoset_mul_eq_mul_inv_iff_exists_leftCoset_and_rightCoset`, `Subgroup.IsMulCoset.exists_eq_coe_subgroup_iff`: direction uniqueness and bilateral symmetry.
- `Subgroup.leftCoset_inter_leftCoset_of_mem`, `AffineMulCoset`, `AffineAddCoset`, `AffineMulCoset.instCompleteLattice`, `AffineMulCoset.ofLeftCoset`, `Subgroup.mulCosetClosure`, `AddSubgroup.addCosetClosure`, `Subgroup.mulCosetClosure_eq_smul_closure`, `Subgroup.closure_inv_smul_eq_closure_inv_mul`, `Subgroup.mulCosetClosure_eq_smul_closure_inv_mul`, `Subgroup.mulCosetClosure_eq_op_smul_closure_mul_inv`: complete lattice and coset closure.
- `Subgroup.IsMulTernaryClosed.image`, `Subgroup.IsMulCoset.image`, `Subgroup.image_leftCoset`, `Subgroup.image_rightCoset`, `Subgroup.mulCosetClosure_image`, `Subgroup.IsMulTernaryClosed.preimage`, `Subgroup.preimage_leftCoset_eq_empty_iff`, `Subgroup.preimage_leftCoset_of_mem`, `Subgroup.preimage_leftCoset_dichotomy`: homomorphisms.
- `AddSubgroup.isAddCoset_odd_int`, `AddSubgroup.zero_notMem_odd_int`, `AddSubgroup.not_isAddTernaryClosed_zero_one_three_int`, `AddSubgroup.addCosetClosure_zero_one_three_int`, `Subgroup.permFinThree_leftCoset_inv_mul_ne_mul_inv`, `Subgroup.not_isMulTernaryClosed_permFinThree_triple`: nontrivial witnesses in $\mathbb{Z}$ and $\mathrm{Sym}(\mathrm{Fin}\, 3)$.

**Literature-linked results**

- *theorem, close match* — Establishes left-right coset conjugation symmetry and non-abelian sharpness witnesses for ternary heap closure. (3 declarations; Baer 1929; Bourbaki 1998)

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Baer 1929](https://doi.org/10.1515/crll.1929.160.199), *Zur Einführung des Scharbegriffs.*


### Cosets Contained in a Single Conjugacy Class and the Guralnick–Navarro Theorems

`PaperLib.GroupTheory.Coset.ConjugateCoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coset/ConjugateCoset.lean) · 22 public theorems · 1 definitions · 712 lines

Flags: **1 megatheorem** (stated, not proved) · 3 results depend on megatheorems

This module studies left cosets $x N$ of a subgroup $N \le G$ whose elements all belong to a single conjugacy class of $G$:

1. **Equivalent coset-conjugacy formulations and inheritance**: equivalence of $x \cdot N \subseteq x^G$, pairwise conjugacy across $x \cdot N$, pointwise conjugacy $\forall n \in N,\, x \sim_G x n$, and (when $N \trianglelefteq G$) right class absorption $x^G N = x^G$, together with subgroup inheritance, quotient inheritance, and triviality ($x = 1$ and $N = \bot$) whenever $x \in N$.
2. **Guralnick–Navarro solvability theorem**: canonical `megatheorem` `Subgroup.isSolvable_of_forall_mem_isConj_mul` establishing that if $N \trianglelefteq G$ is a normal subgroup of a finite group $G$ and $x \in G$ satisfies $\forall n \in N,\, x \sim_G x n$, then $N$ is solvable, together with `@[megatheorem_corollary]` interfaces for coset inclusion, right class absorption, and right-coset conjugacy.
3. **Guralnick–Navarro normal $p$-complement theorem**: proved under standard Lean axioms (`Subgroup.isPNilpotent_of_forall_mem_isConj_mul` and its coset/absorption interfaces) without the Classification of Finite Simple Groups, combining normal-subgroup coset character-sum vanishing, cyclotomic prime-power degree divisibility, and Thompson's character-degree normal $p$-complement theorem on $N P$ ($P \in \mathrm{Syl}_p(G)$).
4. **Solvable base cases and concrete witnesses under standard Lean axioms**:
- Solvable base cases when $x \in N$ (`Subgroup.isSolvable_of_mem_of_forall_mem_isConj_mul`) and when $x$ is a $p$-element whose normal $p$-complement $O_{p'}(N)$ has order dividing $q^b r^c$ via Burnside's $p^a q^b$ theorem (`Subgroup.isSolvable_of_isPrimePowerElement_of_natCard_piCore_dvd`).
- Positive witnesses on $\mathrm{Sym}(3)$ ($N = A_3$, $p = 2$), $A_4$ ($N = V_4$ non-cyclic, $p = 3$), and `DihedralGroup 4` ($N = Z(D_4)$ with $2 \mid |N|$, $p = 2$).
- Hypothesis-sharpness counterexamples on $A_5$ (both for $N = \top$ and for generation by the conjugacy class of $3$-cycles) and on $\mathrm{Sym}(4)$ ($N = A_4$ at $p = 2$).

**Megatheorems (literature results taken as axioms)**

- `isSolvable_of_forall_mem_isConj_mul` — Guralnick–Navarro Solvability Theorem for Conjugate Cosets [Guralnick & Navarro 2015]

**Main declarations**

- **Coset-conjugacy equivalences and inheritance**: `Subgroup.smul_subset_carrier_iff_forall_mem_isConj_mul`, `Subgroup.forall_mem_smul_isConj_iff_forall_mem_isConj_mul`, `Subgroup.carrier_mul_eq_iff_forall_mem_isConj_mul`, `Subgroup.forall_mem_isConj_mul_left_iff_forall_mem_isConj_mul`, `Subgroup.forall_mem_isConj_mul_of_le`, `Subgroup.forall_mem_isConj_mul_quotient`, `Subgroup.eq_one_and_eq_bot_of_mem_of_forall_mem_isConj_mul`.
- **Canonical Guralnick–Navarro solvability megatheorem and corollaries**: `Subgroup.isSolvable_of_forall_mem_isConj_mul`, `Subgroup.isSolvable_of_smul_subset_carrier`, `Subgroup.isSolvable_of_carrier_mul_eq`, `Subgroup.isSolvable_of_forall_mem_isConj_mul_left`.
- **Guralnick–Navarro normal $p$-complement theorem (under standard Lean axioms)**: `Subgroup.isPNilpotent_of_forall_mem_isConj_mul`, `Subgroup.isPNilpotent_of_smul_subset_carrier`, `Subgroup.isPNilpotent_of_carrier_mul_eq`, `Subgroup.isPNilpotent_of_forall_mem_isConj_mul_left`.
- **Base cases and concrete witnesses (under standard Lean axioms)**: `Subgroup.isSolvable_of_mem_of_forall_mem_isConj_mul`, `Subgroup.isSolvable_of_isPrimePowerElement_of_natCard_piCore_dvd`, `Equiv.Perm.coset_alternating_fin_three_witness`, `alternatingGroup.coset_kleinFour_fin_four_witness`, `DihedralGroup.coset_center_four_witness`, `alternatingGroup.not_forall_mem_isConj_mul_top_fin_five`, `alternatingGroup.three_cycle_conjClass_closure_fin_five_sharpness`, `Equiv.Perm.not_forall_mem_isConj_mul_alternating_fin_four_swap`.

**Literature-linked results**

- *theorem, exact match* — States the Guralnick-Navarro theorem (Proc. Amer. Math. Soc. 144(5), 2016, Theorem 2.1): if N is a normal subgroup of a finite group G and every element of xN is conjugate to x in G, then N is solvable. (1 declaration; Guralnick & Navarro 2015)
- *theorem, close match* — Proves equivalent coset-conjugacy formulations, triviality when 1 lies in the conjugate coset, and coset/class-product corollaries of the Guralnick-Navarro theorem. (4 declarations; Guralnick & Navarro 2015; Camina 1978)

**Sources**: Gorenstein 2007, *Finite Groups*; [Guralnick & Navarro 2015](https://doi.org/10.1090/proc/12874), *Squaring a conjugacy class and cosets of normal subgroups*; [Camina 1978](https://doi.org/10.1007/bf02760546), *Some conditions which almost characterize Frobenius groups*


### Irredundant Coset Coverings, Index Multiplicities, and Herzog–Schönheim–Mirsky Theorems

`PaperLib.GroupTheory.Coset.Cover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coset/Cover.lean) · 55 public theorems · 9 definitions · 1,022 lines

Irredundant and disjoint finite left-coset coverings of groups (`Subgroup`) and additive groups (`AddSubgroup`) without unnecessary finiteness, commutativity, or decidability hypotheses:

1. **Irredundant and disjoint coverings**: `Subgroup.IsIrredundantLeftCosetCover`, `Subgroup.IsDisjointLeftCosetCover`, `Finset.erase` bridge, reindexing, and left translation.
2. **Neumann finiteness and intersection separation**: irredundant subcoverings, finite index of subgroups and intersections, coset separation, and `s.card ≤ (⨅ i ∈ s, H i).index`.
3. **Harmonic subdensity and quotient descent**: `∑ i ∈ s, ((H i).index : ℚ)⁻¹ ≤ 1`, equality and unfiltered exactness criteria, and normal-quotient descent across `G ⧸ N`.
4. **Prime-part and `p`-power Herzog–Schönheim**: repetition of maximum `ordProj[p]`, divisibility by `p` of maximum-index multiplicity for `p`-power indices, and finite `p`-group corollaries.
5. **Co-cyclic and cyclic Mirsky–Newman–Herzog–Schönheim**: `(H i₀).index ∣ (H j).index`, maximum-index repetition, non-injectivity of indices, and `ℤ = 2ℤ ⊔ (1 + 4ℤ) ⊔ (3 + 4ℤ)` witness.
6. **Concrete `[Nontrivial]` witnesses**: `ZMod 2 × ZMod 2` irredundant non-disjoint covering and `DihedralGroup 4` non-normal disjoint covering.

**Main declarations**

- `Subgroup.IsIrredundantLeftCosetCover`, `Subgroup.IsDisjointLeftCosetCover` (and `AddSubgroup` counterparts), `Subgroup.exists_subset_isIrredundantLeftCosetCover`, `Subgroup.IsDisjointLeftCosetCover.isIrredundantLeftCosetCover`.
- `Subgroup.IsIrredundantLeftCosetCover.finiteIndex`, `finiteIndex_biInf`, `finiteIndex_biInf_normalCore`, `exists_coset_subset_and_disjoint`, `card_le_index_biInf`, `two_le_index`, `ne_top`.
- `Subgroup.sum_inv_index_le_one_of_pairwiseDisjoint`, `Subgroup.sum_inv_index_eq_one_iff_iUnion_eq_univ_of_pairwiseDisjoint`, `Subgroup.isDisjointLeftCosetCover_iff_finiteIndex_and_sum_inv_index_eq_one`, `Subgroup.isIrredundantLeftCosetCover_map_mk'_iff`, `Subgroup.isDisjointLeftCosetCover_map_mk'_iff`, `Subgroup.index_map_mk'_eq_index_of_le`.
- `Subgroup.IsDisjointLeftCosetCover.exists_ne_ordProj_index_eq_of_max`, `le_and_dvd_card_filter_index_eq_max_of_prime_pow`, `not_injOn_index_of_prime_pow`, `le_and_dvd_card_filter_index_eq_max_of_isPGroup`, `not_injOn_index_of_isPGroup`.
- `Subgroup.IsDisjointLeftCosetCover.exists_ne_and_dvd_index`, `exists_ne_and_index_eq_of_max`, `not_injOn_index`, `exists_ne_and_dvd_index_of_isCyclic`, `exists_ne_and_index_eq_of_max_of_isCyclic`, `not_injOn_index_of_isCyclic`.
- `AddSubgroup.kleinFourCoverSubgroup`, `AddSubgroup.isIrredundantLeftCosetCover_kleinFour`, `AddSubgroup.not_forall_exists_ne_index_dvd_self_int`, `Subgroup.dihedralFourCoverSubgroup`, `Subgroup.isDisjointLeftCosetCover_dihedralFour`.

**Literature-linked results**

- *theorem, close match* — Establishes index-reciprocity sums, finite-index consequences for irredundant coset covers, and Herzog-Schönheim / Mirsky-Newman index-multiplicity phenomena. (3 declarations; Neumann 1954; Sun 2006)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Neumann 1954](https://doi.org/10.1112/jlms/s1-29.2.236), *Groups Covered By Permutable Subsets*; [Sun 2006](https://doi.org/10.1142/s0129167x06003813), *Finite covers of groups by cosets or subgroups*


### Double-Coset Product Splittings, Commensurability, Orbit Bijections, and 2-Transitivity

`PaperLib.GroupTheory.Coset.DoubleCoset.Commensurable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coset/DoubleCoset/Commensurable.lean) · 33 public theorems · 9 definitions · 669 lines

For subgroups $H$ and $K$ of a group $G$ and an element $a \in G$, this module establishes the computable representative-independent embedding $H / (H \cap a K a^{-1}) \hookrightarrow G / K$, representative-independence and injectivity of the left-coset family $i \mapsto (r(i) \cdot a) K$ for any coset-representative section $r$, the general section-parametrized and canonical product bijections $(H / (H \cap a K a^{-1})) \times K \simeq H a K$, unconditional cardinality and finiteness identities for single double cosets, symmetry of conjugate relative indices for equicardinal finite subgroups, double-coset characterizations of subgroup commensurability and the commensurator, bijections between double-coset quotients $K \backslash G / H$ and $K$-orbit spaces on cosets and transitive $G$-sets, maximality (`IsCoatom`) of subgroups having exactly two double cosets (with a counterexample in $\mathbb{Z} / 3\mathbb{Z}$ to the converse), and the Burnside–Wielandt characterization of $2$-pretransitive actions via double cosets of a point stabilizer. All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.DoubleCoset.leftCosetQuotientEmbedding`: computable canonical embedding $H / (H \cap a K a^{-1}) \hookrightarrow G / K$ sending $h (H \cap a K a^{-1})$ to $(h a) K$, with `PaperLib.DoubleCoset.leftCosetQuotientEmbedding_def` and `PaperLib.DoubleCoset.leftCosetQuotientEmbedding_mk`.
- `PaperLib.DoubleCoset.leftCosetQuotientEmbedding_eq_of_rep`, `PaperLib.DoubleCoset.leftCoset_quotient_mk_mul_injective_of_rep`, `PaperLib.DoubleCoset.leftCoset_rep_mul_eq_out`, `PaperLib.DoubleCoset.leftCoset_mul_injective_of_rep`, `PaperLib.DoubleCoset.leftCoset_out_mul_injective`: representative-independence and injectivity of the left-coset indexing maps into $G / K$ and on `Set G` for arbitrary coset-representative sections and for `Quotient.out`.
- `PaperLib.DoubleCoset.doubleCosetEquivQuotientProdOfRep`: section-parametrized equivalence $(H / (H \cap a K a^{-1})) \times K \simeq H a K$ sending $(i, k)$ to $(r(i) \cdot a) \cdot k$, with `PaperLib.DoubleCoset.doubleCosetEquivQuotientProdOfRep_def`, `PaperLib.DoubleCoset.coe_doubleCosetEquivQuotientProdOfRep_apply`, `PaperLib.DoubleCoset.doubleCosetEquivQuotientProdOfRep_symm_mk`, and `PaperLib.DoubleCoset.mul_coe_doubleCosetEquivQuotientProdOfRep_symm_apply`.
- `PaperLib.DoubleCoset.doubleCosetEquivQuotientProd`: canonical equivalence $(H / (H \cap a K a^{-1})) \times K \simeq H a K$ via `Quotient.out`, with `PaperLib.DoubleCoset.doubleCosetEquivQuotientProd_def`, `PaperLib.DoubleCoset.coe_doubleCosetEquivQuotientProd_apply`, `PaperLib.DoubleCoset.doubleCosetEquivQuotientProd_symm_mk`, and `PaperLib.DoubleCoset.mul_coe_doubleCosetEquivQuotientProd_symm_apply`.
- `PaperLib.DoubleCoset.card_doubleCoset_eq_relIndex_mul_card`: unconditional cardinality identity $|H a K| = [H : H \cap a K a^{-1}] \cdot |K|$.
- `PaperLib.DoubleCoset.finite_doubleCoset_iff`: a double coset $H a K$ is finite if and only if both $H$ and $K$ are finite.
- `PaperLib.DoubleCoset.relIndex_conj_eq_relIndex_conj_inv_of_card_eq`, `PaperLib.DoubleCoset.relIndex_conj_self_eq_inv`: equality of left and right relative indices for finite subgroups of equal cardinality.
- `PaperLib.DoubleCoset.finite_leftDecomp_iff`, `PaperLib.DoubleCoset.finite_rightDecomp_iff`, `PaperLib.DoubleCoset.commensurable_conj_iff_finite_decompositions`, `PaperLib.DoubleCoset.mem_commensurator_iff_finite_decompositions`: characterizations of finite relative index, commensurability of $H$ with $g K g^{-1}$, and membership in the commensurator of $H$ via finiteness of the left- and right-coset decomposition quotients.
- `PaperLib.DoubleCoset.quotientEquivLeftCosetOrbit`: equivalence $K \backslash G / H \simeq K \backslash (G / H)$, with `PaperLib.DoubleCoset.quotientEquivLeftCosetOrbit_def`, `PaperLib.DoubleCoset.quotientEquivLeftCosetOrbit_mk`, and `PaperLib.DoubleCoset.quotientEquivLeftCosetOrbit_symm_mk`.
- `PaperLib.DoubleCoset.quotientStabilizerEquivOrbit`: equivalence $K \backslash G / G_{x_0} \simeq K \backslash X$ for a pretransitive $G$-action on $X$, with `PaperLib.DoubleCoset.quotientStabilizerEquivOrbit_def`, `PaperLib.DoubleCoset.quotientStabilizerEquivOrbit_mk`, and `PaperLib.DoubleCoset.quotientStabilizerEquivOrbit_symm_mk_smul`.
- `PaperLib.DoubleCoset.card_quotient_self_eq_one_iff`, `PaperLib.DoubleCoset.card_quotient_self_eq_two_iff`, `PaperLib.DoubleCoset.isCoatom_of_card_quotient_self_eq_two`, `PaperLib.DoubleCoset.card_quotient_stabilizer_eq_two_iff_isMultiplyPretransitive`: classification of $|B \backslash G / B| \in \{1, 2\}$, maximality of two-double-coset subgroups (with counterexample in $\mathbb{Z} / 3\mathbb{Z}$), and the Burnside–Wielandt $2$-transitivity criterion (with example on $S_3$).

**Literature-linked results**

- *theorem, close match* — Double-coset cardinality formula |H a K| = [H : H ∩ a K a⁻¹]|K|, commensurator characterization via finite single-coset decompositions, and 2-transitivity iff |G_x \ G / G_x| = 2. (8 declarations; Krieg 1990; Dixon & Mortimer 1996; Robinson 1996)

**Sources**: [Krieg 1990](https://doi.org/10.1090/memo/0435), *Hecke algebras*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Double-Coset Set Realization, Quotient Inversion, and Self-Inverse Parity

`PaperLib.GroupTheory.Coset.DoubleCoset.Involution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coset/DoubleCoset/Involution.lean) · 26 public theorems · 2 definitions · 404 lines

For subgroups `H, K ≤ G`, this module develops the injectivity and pairwise-disjointness API of Mathlib's set-realization map `DoubleCoset.quotToDoubleCoset : H \ G / K → Set G`, right and two-sided subgroup membership invariance for `DoubleCoset.doubleCoset`, the constructive quotient inversion equivalence `PaperLib.DoubleCoset.quotientInvEquiv : H \ G / K ≃ K \ G / H` together with left finite-index finiteness and the right-subgroup index sum formula, and the theory of self-inverse double cosets `PaperLib.DoubleCoset.IsSelfInverse` in `H \ G / H` including parity modulo `2` and the existence of non-identity self-inverse classes when `H \ G / H` is finite of even cardinality. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.DoubleCoset.quotientInvEquiv`: constructive equivalence `H \ G / K ≃ K \ G / H` induced by group inversion `g ↦ g⁻¹`.
- `PaperLib.DoubleCoset.instFiniteQuotientOfFiniteIndexLeft`: `Finite (H \ G / K)` when `H` has finite index in `G` (scoped in `PaperLib.DoubleCoset`).
- `PaperLib.DoubleCoset.IsSelfInverse`: predicate for double-coset classes in `H \ G / H` fixed by `PaperLib.DoubleCoset.quotientInvEquiv H H`.

**Main results**

- `PaperLib.DoubleCoset.quotToDoubleCoset_mk`, `PaperLib.DoubleCoset.quotToDoubleCoset_nonempty`, `PaperLib.DoubleCoset.quotToDoubleCoset_injective`, `PaperLib.DoubleCoset.quotToDoubleCoset_inj`, `PaperLib.DoubleCoset.pairwise_disjoint_quotToDoubleCoset`: evaluation, nonemptiness, injectivity, and pairwise disjointness of `DoubleCoset.quotToDoubleCoset`.
- `PaperLib.DoubleCoset.mem_mul_doubleCoset_iff`, `PaperLib.DoubleCoset.mul_mem_mul_doubleCoset_iff`: right-subgroup and two-sided subgroup invariance of membership in `H a K`.
- `PaperLib.DoubleCoset.quotientInvEquiv_def`, `PaperLib.DoubleCoset.quotientInvEquiv_mk`, `PaperLib.DoubleCoset.quotientInvEquiv_symm`, `PaperLib.DoubleCoset.quotientInvEquiv_trans`, `PaperLib.DoubleCoset.quotientInvEquiv_mk_one`, `PaperLib.DoubleCoset.quotToDoubleCoset_quotientInvEquiv`, `PaperLib.DoubleCoset.card_quotient_comm`, `PaperLib.Subgroup.sum_card_quotToDoubleCoset_div_card_right_eq_index`: evaluation, algebraic, and cardinality laws for `PaperLib.DoubleCoset.quotientInvEquiv`.
- `PaperLib.DoubleCoset.quotientInvEquiv_involutive`, `PaperLib.DoubleCoset.isSelfInverse_def`, `PaperLib.DoubleCoset.isSelfInverse_iff`, `PaperLib.DoubleCoset.isSelfInverse_iff_quotToDoubleCoset_inv`, `PaperLib.DoubleCoset.isSelfInverse_mk_iff_inv_mem`, `PaperLib.DoubleCoset.isSelfInverse_mk_iff_inv_eq`, `PaperLib.DoubleCoset.isSelfInverse_mk_one`, `PaperLib.DoubleCoset.isSelfInverse_mk_of_sq_mem`: involution property and characterizations of `PaperLib.DoubleCoset.IsSelfInverse`.
- `PaperLib.DoubleCoset.even_card_not_isSelfInverse`, `PaperLib.DoubleCoset.card_quotient_modEq_card_isSelfInverse`, `PaperLib.DoubleCoset.exists_ne_mk_one_isSelfInverse_of_even_card`: parity of non-self-inverse and self-inverse double-coset counts on finite `H \ G / H`.

**Literature-linked results**

- *theorem, close match* — Pairwise disjointness and index-sum identity for double cosets, involutivity of inversion on H \ G / H, and parity congruence |H \ G / H| ≡ |self-inverse| (mod 2). (8 declarations; Krieg 1990; Rotman 1995; Lang 2002)

**Sources**: [Krieg 1990](https://doi.org/10.1090/memo/0435), *Hecke algebras*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*


### Pointwise Multiplication, Collapse Criteria, and Normalizer Actions on Double Cosets

`PaperLib.GroupTheory.Coset.DoubleCoset.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coset/DoubleCoset/Product.lean) · 22 public theorems · 1 definitions · 512 lines

This module develops the multiplicative calculus of double cosets over monoids and groups, exact collapse criteria reducing a product of two double cosets to a single double coset or reducing a self-double coset $H g H$ to a single left or right coset, and the commuting bimodule actions of normalizers and Weyl-type normalizer quotients on double-coset quotients $H \backslash G / K$. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.DoubleCoset.instMulActionNormalizerLeft`, `PaperLib.DoubleCoset.instMulActionNormalizerRightOp`, `PaperLib.DoubleCoset.instSMulCommClassNormalizer`, `PaperLib.DoubleCoset.instMulActionNormalizerQuotientLeft`: commuting left `Subgroup.normalizer` and opposite right `Subgroup.normalizer` actions on `DoubleCoset.Quotient (H : Set G) K`, together with the descended left action of `N_G(H) ⧸ H` (scoped in `PaperLib.DoubleCoset`).
- `PaperLib.DoubleCoset.normalizerQuotientEmbedding`: canonical orbit embedding $N_G(H) / H \hookrightarrow H \backslash G / H$ acting on the identity double coset `mk H H 1`.

**Main results**

- `PaperLib.DoubleCoset.doubleCoset_mul_doubleCoset_eq_mul`, `PaperLib.DoubleCoset.doubleCoset_mul_doubleCoset_eq_iUnion`, `PaperLib.DoubleCoset.doubleCoset_mul_subset_doubleCoset_mul_doubleCoset`, `PaperLib.DoubleCoset.doubleCoset_mul_doubleCoset_eq_iUnion_of_rep`, `PaperLib.DoubleCoset.doubleCoset_mul_doubleCoset_eq_iUnion_quotient`: pointwise product identities and indexed union decompositions of $(S a K)(K b T)$ over a submonoid $K$, together with the irredundant quotient decomposition of $(H a K)(K b L)$ indexed by $K / (K \cap b L b^{-1})$ for any choice of coset representatives (and via `Quotient.out`).
- `PaperLib.DoubleCoset.doubleCoset_mul_doubleCoset_eq_iff`, `PaperLib.DoubleCoset.doubleCoset_mul_doubleCoset_of_conj_le_left`, `PaperLib.DoubleCoset.doubleCoset_mul_doubleCoset_of_conj_inv_le_right`, `PaperLib.DoubleCoset.doubleCoset_mul_doubleCoset_of_mem_normalizer_left`, `PaperLib.DoubleCoset.doubleCoset_mul_doubleCoset_of_mem_normalizer_right`: necessary and sufficient single-cell collapse characterization $(H a K)(K b L) = H(a b)L$ and sufficient conjugate-subgroup and normalizer conditions.
- `PaperLib.DoubleCoset.doubleCoset_eq_leftCoset_iff`, `PaperLib.DoubleCoset.doubleCoset_eq_leftCoset_of_mem_normalizer`, `PaperLib.DoubleCoset.doubleCoset_eq_rightCoset_iff`, `PaperLib.DoubleCoset.mem_normalizer_iff_doubleCoset_eq_cosets`, `PaperLib.DoubleCoset.doubleCoset_eq_leftCoset_iff_mem_normalizer`, `PaperLib.DoubleCoset.doubleCoset_eq_rightCoset_iff_mem_normalizer`: characterizations of when $H g H$ collapses to the left coset $g H$, the right coset $H g$, or both, including one-sided normalizer equivalences when $H$ is finite.
- `PaperLib.DoubleCoset.normalizer_smul_mk`, `PaperLib.DoubleCoset.normalizer_op_smul_mk`, `PaperLib.DoubleCoset.normalizerQuotient_mk_smul_mk`, `PaperLib.DoubleCoset.normalizerQuotientEmbedding_def`, `PaperLib.DoubleCoset.normalizerQuotientEmbedding_mk`, `PaperLib.DoubleCoset.mem_range_normalizerQuotientEmbedding_iff`: representative formulas for normalizer actions and exact characterization of the image of `normalizerQuotientEmbedding H` as the double cosets contained in `Subgroup.normalizer (H : Set G)`.

**Sources**: [Krieg 1990](https://doi.org/10.1090/memo/0435), *Hecke algebras*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Double-Coset Quotient Equivalences, Functoriality, and Surjective Descent

`PaperLib.GroupTheory.Coset.DoubleCoset.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coset/DoubleCoset/Quotient.lean) · 43 public theorems · 13 definitions · 848 lines

This module develops structural equivalences and homomorphism functoriality for double-coset quotients `DoubleCoset.Quotient (H : Set G) K` ($H \backslash G / K$), complementing the subgroup inclusion maps, right-conjugation equivalence, and isomorphism transport in `TauCeti.GroupTheory.DoubleCoset.Map`:

1. **Boundary equivalences and terminal instances**: constructive identifications $\{1\} \backslash G / K \simeq G / K$, $H \backslash G / \{1\} \simeq G \backslash_{\mathrm{r}} H$, and $H \backslash G / \{1\} \simeq G / H$ (via $g \mapsto g^{-1}$), together with `Unique` instances on $G \backslash G / K$ and $H \backslash G / G$.
2. **Normal subgroup collapse**: when $H \trianglelefteq G$, every double coset $H a K$ equals the left coset $a (H \sqcup K)$ and $H \backslash G / K \simeq G / (H \sqcup K)$; symmetrically, when $K \trianglelefteq G$, every double coset $H a K$ equals the right coset $(H \sqcup K) a$ and $H \backslash G / K \simeq G / (H \sqcup K)$ via $a \mapsto a^{-1}$.
3. **Left and simultaneous conjugation**: constructive equivalences identifying $H \backslash G / K$ with $(g H g^{-1}) \backslash G / K$ via left translation by $g$ and with $(g H g^{-1}) \backslash G / (g K g^{-1})$ via inner automorphism by $g$.
4. **Homomorphism functoriality**: the natural map $H \backslash G / K \to H' \backslash G' / K'$ induced by a group homomorphism $f : G \to G'$ satisfying $H \le f^{-1}(H')$ and $K \le f^{-1}(K')$, together with its identity, composition, and surjectivity laws.
5. **Kernel absorption and surjective quotient descent**: preimage characterizations of mapped double cosets $f(H) f(a) f(K)$ via $H \sqcup \ker f$ and $K \sqcup \ker f$, the exact injectivity criterion for `PaperLib.DoubleCoset.quotientMap`, and induced equivalences for surjective homomorphisms and quotient projections $G \to G / N$.

**Main definitions**

- `PaperLib.DoubleCoset.quotientBotLeftEquiv`, `PaperLib.DoubleCoset.quotientBotRightEquivRightRel`, `PaperLib.DoubleCoset.quotientBotRightEquiv`: boundary equivalences for trivial left or right subgroups.
- `PaperLib.DoubleCoset.instUniqueQuotientTopLeft`, `PaperLib.DoubleCoset.instUniqueQuotientTopRight`: `Unique` instances when either flanking subgroup is `⊤` (scoped in `PaperLib.DoubleCoset`).
- `PaperLib.DoubleCoset.quotientEquivQuotientSupOfNormalLeft`, `PaperLib.DoubleCoset.quotientEquivQuotientSupOfNormalRight`: equivalences collapsing $H \backslash G / K$ to $G / (H \sqcup K)$ when $H$ or $K$ is normal.
- `PaperLib.DoubleCoset.quotientConjLeft`, `PaperLib.DoubleCoset.quotientConj`: left-conjugation and simultaneous two-sided conjugation equivalences on double-coset quotients.
- `PaperLib.DoubleCoset.quotientMap`: functorial map on double-coset quotients along a group homomorphism.
- `PaperLib.DoubleCoset.quotientEquivMapOfSurjectiveSupLeft`, `PaperLib.DoubleCoset.quotientEquivMapOfSurjectiveSupRight`, `PaperLib.DoubleCoset.quotientEquivMapOfSurjective`, `PaperLib.DoubleCoset.quotientEquivQuotientGroup`: bijective descent equivalences along surjective group homomorphisms and quotient groups.

**Main results**

- `PaperLib.DoubleCoset.quotientBotLeftEquiv_def`, `PaperLib.DoubleCoset.quotientBotLeftEquiv_mk`, `PaperLib.DoubleCoset.quotientBotLeftEquiv_symm_mk`, `PaperLib.DoubleCoset.quotientBotRightEquivRightRel_def`, `PaperLib.DoubleCoset.quotientBotRightEquivRightRel_mk`, `PaperLib.DoubleCoset.quotientBotRightEquivRightRel_symm_mk`, `PaperLib.DoubleCoset.quotientBotRightEquiv_def`, `PaperLib.DoubleCoset.quotientBotRightEquiv_mk`, `PaperLib.DoubleCoset.quotientBotRightEquiv_symm_mk`: structural and evaluation laws for the boundary equivalences.
- `PaperLib.DoubleCoset.doubleCoset_eq_leftCoset_sup_of_normal_left`, `PaperLib.DoubleCoset.quotientEquivQuotientSupOfNormalLeft_def`, `PaperLib.DoubleCoset.quotientEquivQuotientSupOfNormalLeft_mk`, `PaperLib.DoubleCoset.quotientEquivQuotientSupOfNormalLeft_symm_mk`, `PaperLib.DoubleCoset.doubleCoset_eq_rightCoset_sup_of_normal_right`, `PaperLib.DoubleCoset.quotientEquivQuotientSupOfNormalRight_def`, `PaperLib.DoubleCoset.quotientEquivQuotientSupOfNormalRight_mk`, `PaperLib.DoubleCoset.quotientEquivQuotientSupOfNormalRight_symm_mk`: normal-subgroup collapse identities and evaluation laws.
- `PaperLib.DoubleCoset.quotientConjLeft_def`, `PaperLib.DoubleCoset.quotientConjLeft_apply_mk`, `PaperLib.DoubleCoset.quotientConjLeft_symm_apply_mk`, `PaperLib.DoubleCoset.quotientConj_def`, `PaperLib.DoubleCoset.quotientConj_apply_mk`, `PaperLib.DoubleCoset.quotientConj_symm_apply_mk`: unfolding and representative laws for conjugation equivalences.
- `PaperLib.DoubleCoset.quotientMap_def`, `PaperLib.DoubleCoset.quotientMap_mk`, `PaperLib.DoubleCoset.quotientMap_id`, `PaperLib.DoubleCoset.quotientMap_comp`, `PaperLib.DoubleCoset.quotientMap_surjective`: evaluation, functoriality, and surjectivity of `PaperLib.DoubleCoset.quotientMap`.
- `PaperLib.DoubleCoset.apply_mem_doubleCoset_map_iff_left`, `PaperLib.DoubleCoset.apply_mem_doubleCoset_map_iff_right`, `PaperLib.DoubleCoset.quotientMap_injective_iff`: kernel-absorption characterizations and injectivity criterion for `PaperLib.DoubleCoset.quotientMap`.
- `PaperLib.DoubleCoset.quotientEquivMapOfSurjectiveSupLeft_def`, `PaperLib.DoubleCoset.quotientEquivMapOfSurjectiveSupLeft_apply_mk`, `PaperLib.DoubleCoset.quotientEquivMapOfSurjectiveSupLeft_symm_apply_mk`, `PaperLib.DoubleCoset.quotientEquivMapOfSurjectiveSupRight_def`, `PaperLib.DoubleCoset.quotientEquivMapOfSurjectiveSupRight_apply_mk`, `PaperLib.DoubleCoset.quotientEquivMapOfSurjectiveSupRight_symm_apply_mk`, `PaperLib.DoubleCoset.quotientEquivMapOfSurjective_def`, `PaperLib.DoubleCoset.quotientEquivMapOfSurjective_apply_mk`, `PaperLib.DoubleCoset.quotientEquivMapOfSurjective_symm_apply_mk`, `PaperLib.DoubleCoset.quotientEquivQuotientGroup_def`, `PaperLib.DoubleCoset.quotientEquivQuotientGroup_apply_mk`, `PaperLib.DoubleCoset.quotientEquivQuotientGroup_symm_apply_mk`: forward and inverse evaluation laws for surjective descent equivalences.

**Literature-linked results**

- *theorem, close match* — Functoriality, surjectivity, and injectivity characterization of induced maps between double-coset quotients. (6 declarations; Lang 2002; Rotman 1995)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Equivariant Coset Functoriality, Normalizer Weyl Automorphisms, and Product Decompositions

`PaperLib.GroupTheory.Coset.Equivariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coset/Equivariant.lean) · 69 public theorems · 15 definitions · 942 lines

This module develops equivariant functoriality, automorphism classification, and indexed product decompositions for left-coset spaces `G ⧸ H` of arbitrary (not necessarily normal or finite-index) subgroups `H ≤ G`:

1. **Covariant equivariant coset maps (`Subgroup.quotientMap`)**: the `f`-equivariant map `G ⧸ H →ₑ[f] G' ⧸ K` along `f : G →* G'` when `H ≤ K.comap f`, together with its identity, composition, `Subgroup.quotientMapOfLE`, and `QuotientGroup.map` compatibility laws.
2. **Injectivity, surjectivity, kernel-absorption descent, and non-normal congruence**: `Subgroup.quotientMap_injective_iff`, `Subgroup.quotientMap_surjective_iff`, `Subgroup.quotientMap_bijective_iff`, `Subgroup.quotientEquivOfComapEq`, surjective kernel-absorption descent `Subgroup.quotientEquivMapOfSurjective` when `f.ker ≤ H` without normality of `H`, and non-normal isomorphism congruence `Subgroup.quotientCongr`.
3. **Classification of `G`-equivariant coset maps** **(`Subgroup.equivariantQuotientHomEquivFixedPoints`)**: conjugation characterizations of `H`-fixed cosets in `G ⧸ K`, the evaluation bijection `(G ⧸ H →[G] G ⧸ K) ≃ MulAction.fixedPoints H (G ⧸ K)`, surjectivity and normalizer injectivity of `Subgroup.rightCosetEndo`, and bijectivity when `[Finite H]`.
4. **Weyl group isomorphism (`Subgroup.weylCentralizerMulEquiv`)**: canonical group isomorphism `N_G(H) ⧸ H ≃* C_{Sym(G ⧸ H)}(λ_H(G))` sending `n H` to right translation by `n⁻¹`, inverse characterization, and centralizer cardinality `H.relIndex N_G(H)`.
5. **Indexed product decomposition (`QuotientGroup.piEquiv`, `QuotientGroup.piMulEquiv`)**: equivariant bijection `((i : ι) → G i) ⧸ Subgroup.pi Set.univ H ≃ ((i : ι) → G i ⧸ H i)`, quotient group isomorphism when `[∀ i, (H i).Normal]`, and unconditional natural-number index multiplicativity `Subgroup.index_pi_univ` over `[Fintype ι]`.
6. **Concrete `[Nontrivial]` witnesses**: Weyl centralizer contrasts on `Equiv.Perm (Fin 3)` and an infinite-index surjective non-injective `G`-equivariant endomorphism on `TauCeti.AffineGroup ℚ`.

**Main declarations**

- `Subgroup.quotientMap`, `AddSubgroup.quotientMap`, `Subgroup.quotientMap_mk`, `Subgroup.quotientMap_one`, `Subgroup.quotientMap_id`, `Subgroup.quotientMap_comp`, `Subgroup.quotientMap_id_eq_quotientMapOfLE`, `Subgroup.coe_quotientMap_eq_quotientGroupMap`.
- `Subgroup.quotientMap_injective_iff`, `Subgroup.quotientMap_surjective_iff`, `Subgroup.quotientMap_surjective_of_surjective`, `Subgroup.quotientMap_bijective_iff`, `Subgroup.quotientEquivOfComapEq`, `Subgroup.comap_map_eq_self_of_ker_le`, `Subgroup.quotientEquivMapOfSurjective`, `Subgroup.quotientCongr`.
- `Subgroup.mk_mem_fixedPoints_iff_le_map_conj`, `Subgroup.mk_mem_fixedPoints_iff_map_conj_inv_le`, `Subgroup.mk_mem_fixedPoints_iff`, `Subgroup.equivariantQuotientHomEquivFixedPoints`, `Subgroup.rightCosetEndo`, `Subgroup.rightCosetEndo_surjective`, `Subgroup.rightCosetEndo_injective_iff`, `Subgroup.rightCosetEndo_bijective_iff`, `Subgroup.bijective_of_equivariantEndo_of_finite`.
- `Subgroup.weylCentralizerMulEquiv`, `Subgroup.coe_weylCentralizerMulEquiv_apply_mk_apply`, `Subgroup.weylCentralizerMulEquiv_symm_apply`, `Subgroup.card_centralizer_range_toPerm_quotient`.
- `QuotientGroup.piEquiv`, `QuotientAddGroup.piEquiv`, `Subgroup.instNormalPi`, `QuotientGroup.piMulEquiv`, `QuotientAddGroup.piAddEquiv`, `Subgroup.index_pi_univ`.
- `Subgroup.subsingleton_centralizer_toPerm_closure_swap_fin_three`, `Subgroup.card_centralizer_toPerm_alternatingGroup_fin_three`, `Subgroup.ratAffineIntSubgroup`, `Subgroup.ratAffineHalfEndo`, `Subgroup.surjective_and_not_injective_ratAffineHalfEndo`, `Subgroup.exists_surjective_not_injective_equivariantEndo`.

**Literature-linked results**

- *theorem, close match* — Characterizes injectivity and bijectivity of equivariant coset maps and exhibits non-co-Hopfian surjective equivariant endomorphisms on infinite-index coset spaces. (3 declarations; tom Dieck 1987)

**Sources**: [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Fixed-Point-Free Automorphisms and Conjugate Coset Solvability Reductions

`PaperLib.GroupTheory.Coset.FixedPointCoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coset/FixedPointCoset.lean) · 33 public theorems · 5 definitions · 990 lines

This module develops the Classification-free structural theory of left cosets `x N` contained in a single conjugacy class (`∀ n ∈ N, IsConj x (x * n)`), establishing the bidirection between fixed-point-free group automorphisms and conjugate cosets in semidirect products, unconditional solvability for central-square and involutive coset representatives, Camina class-size divisibility, and the minimal-counterexample reduction to perfect minimal normal subgroups. All results are proved under standard Lean axioms:

1. **Fixed-point-free automorphisms and Rowley holomorph reduction**:
- `PaperLib.MulAut.IsFixedPointFree` (`∀ k : K, α k = k → k = 1`), its unfolding lemma `PaperLib.MulAut.isFixedPointFree_iff`, and inversion invariance `PaperLib.MulAut.isFixedPointFree_inv_iff`.
- Three concrete fixed-point-free automorphisms on distinct finite groups of cardinality at least `3`: `PaperLib.GroupTheory.Coset.zmodThreeInvAut` of order `2` on `Multiplicative (ZMod 3)`, `PaperLib.GroupTheory.Coset.zmodFiveDoubleAut` of order `4` on `Multiplicative (ZMod 5)`, and `PaperLib.GroupTheory.Coset.kleinFourCycleAut` of order `3` on `Multiplicative (ZMod 2 × ZMod 2)`.
- Twisted coboundary bijections `h ↦ α⁻¹ h * h⁻¹` and `h ↦ h⁻¹ * α h` on finite groups, semidirect-product coset conjugacy in `K ⋊[φ] Q` along `SemidirectProduct.rightHom.ker` (with exact equivalence when `q ∈ Subgroup.center Q` or `Q` is commutative), the holomorph reduction `PaperLib.GroupTheory.Coset.fpf_aut_isSolvable_of_conjugateCoset_solvable` of Rowley's fixed-point-free automorphism solvability theorem to Guralnick–Navarro's conjugate-coset theorem, and Burnside's Classification-free involution theorem `PaperLib.GroupTheory.Coset.burnside_involution_fpf_aut`.
2. **Central-square and involution coset-conjugacy solvability**:
- For arbitrary (not necessarily finite) groups `G`, subgroups `N ≤ G` (not necessarily normal), and `x : G` with `x ^ 2 ∈ Subgroup.center G` and `∀ n ∈ N, IsConj x (x * n)`, proof that `(x * n) ^ 2 = x ^ 2`, conjugation by `x` and `x⁻¹` inverts every element of `N`, and `N` is commutative and solvable.
- Specialization to involutions (`x ^ 2 = 1`), oddness of `Nat.card N` when `[Finite N]` and `x` has no nontrivial fixed points in `N`, and sharpness on `DihedralGroup 4` where `N = Subgroup.center (DihedralGroup 4)` has even cardinality `2`.
3. **Camina class-absorption divisibility, commutator bounds, and solvable-radical lift**:
- Two-sided `N`-absorption of `(ConjClasses.mk x).carrier` when `N ◁ G`, coset-fiber divisibility `Nat.card N ∣ Nat.card (ConjClasses.mk x).carrier`, orbit-stabilizer divisibility `Nat.card N * Nat.card (Subgroup.centralizer {x}) ∣ Nat.card G`, inclusion `N ⊓ Subgroup.center G ≤ commutator G`, triviality `N = ⊥` when `x ∈ Subgroup.center G` or `IsMulCommutative G`, and the solvable-radical extension lift `PaperLib.GroupTheory.Coset.isSolvable_of_normal_le_of_map_quotient_isSolvable`.
4. **Perfect minimal normal chief-factor reduction**:
- Exact Classification-free reduction `PaperLib.GroupTheory.Coset.exists_perfect_minimal_normal_quotient_of_not_isSolvable` from any hypothetical finite non-solvable normal conjugate-coset configuration `(G, N, x)` to a quotient `G ⧸ K` carrying a nontrivial perfect minimal normal subgroup `M̄` satisfying coset conjugacy under `QuotientGroup.mk' K x`, together with the universe-exact equivalence `PaperLib.GroupTheory.Coset.conjugateCoset_solvable_iff_no_perfect_minimal_normal`.

**Main definitions**

- `PaperLib.MulAut.IsFixedPointFree`
- `PaperLib.GroupTheory.Coset.zmodThreeInvAut`
- `PaperLib.GroupTheory.Coset.zmodFiveDoubleAut`
- `PaperLib.GroupTheory.Coset.kleinFourCycleAut`
- `PaperLib.GroupTheory.Coset.IsMinimalNormal`

**Main results**

- `PaperLib.MulAut.isFixedPointFree_iff`, `PaperLib.MulAut.isFixedPointFree_inv_iff`.
- `PaperLib.GroupTheory.Coset.zmodThreeInvAut_apply`, `PaperLib.GroupTheory.Coset.isFixedPointFree_zmodThreeInvAut`, `PaperLib.GroupTheory.Coset.orderOf_zmodThreeInvAut`, `PaperLib.GroupTheory.Coset.zmodFiveDoubleAut_apply`, `PaperLib.GroupTheory.Coset.isFixedPointFree_zmodFiveDoubleAut`, `PaperLib.GroupTheory.Coset.orderOf_zmodFiveDoubleAut`, `PaperLib.GroupTheory.Coset.kleinFourCycleAut_apply`, `PaperLib.GroupTheory.Coset.isFixedPointFree_kleinFourCycleAut`, `PaperLib.GroupTheory.Coset.orderOf_kleinFourCycleAut`.
- `PaperLib.GroupTheory.Coset.isFixedPointFree_iff_bijective_inv_mul_inv`, `PaperLib.GroupTheory.Coset.isFixedPointFree_iff_bijective_inv_mul_apply`, `PaperLib.GroupTheory.Coset.semidirectProduct_exists_conj_inl_of_isFixedPointFree`, `PaperLib.GroupTheory.Coset.semidirectProduct_forall_mem_ker_isConj_of_isFixedPointFree`, `PaperLib.GroupTheory.Coset.semidirectProduct_forall_mem_ker_isConj_iff_isFixedPointFree`, `PaperLib.GroupTheory.Coset.semidirectProduct_forall_mem_ker_isConj_iff_of_comm`, `PaperLib.GroupTheory.Coset.fpf_aut_isSolvable_of_conjugateCoset_solvable`, `PaperLib.GroupTheory.Coset.burnside_involution_fpf_aut`.
- `PaperLib.GroupTheory.Coset.mul_sq_eq_sq_of_sq_mem_center`, `PaperLib.GroupTheory.Coset.conj_eq_inv_of_sq_mem_center`, `PaperLib.GroupTheory.Coset.isMulCommutative_and_isSolvable_of_sq_mem_center`, `PaperLib.GroupTheory.Coset.isMulCommutative_and_isSolvable_of_sq_eq_one`, `PaperLib.GroupTheory.Coset.odd_natCard_of_sq_eq_one_of_conj_fixed_eq_one`, `PaperLib.GroupTheory.Coset.dihedralFour_center_involution_even`.
- `PaperLib.GroupTheory.Coset.conjClass_mul_and_left_mul_eq`, `PaperLib.GroupTheory.Coset.camina_natCard_dvd_conjClass_and_group`, `PaperLib.GroupTheory.Coset.inf_center_le_commutator`, `PaperLib.GroupTheory.Coset.eq_bot_and_isSolvable_of_mem_center_or_comm`, `PaperLib.GroupTheory.Coset.isSolvable_of_normal_le_of_map_quotient_isSolvable`, `PaperLib.GroupTheory.Coset.isMinimalNormal_iff`, `PaperLib.GroupTheory.Coset.exists_perfect_minimal_normal_quotient_of_not_isSolvable`, `PaperLib.GroupTheory.Coset.conjugateCoset_solvable_iff_no_perfect_minimal_normal`.

**Literature-linked results**

- *theorem, close match* — Proves the commutator-map bijectivity criterion for fixed-point-free automorphisms on finite groups, semidirect-product conjugate-coset realization, and minimal-normal reduction to perfect groups. (3 declarations; Gorenstein 2007; Thompson 1959; Guralnick & Navarro 2015)

**Sources**: Gorenstein 2007, *Finite Groups*; [Thompson 1959](https://doi.org/10.1073/pnas.45.4.578), *Finite groups with fixed-point-free automorphisms of prime order*; [Rowley 1995](https://doi.org/10.1006/jabr.1995.1148), *Finite Groups Admitting a Fixed-Point-Free Automorphism Group*; [Guralnick & Navarro 2015](https://doi.org/10.1090/proc/12874), *Squaring a conjugacy class and cosets of normal subgroups*


### Helly-Type Theorems for Cosets of Integers and the Circle Group

`PaperLib.GroupTheory.Coset.Helly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coset/Helly.lean) · 34 public theorems · 3 definitions · 737 lines

This module establishes Helly-type intersection theorems for cosets in $\mathbb{Z}$ and closed cosets in the unit circle group $S^1$, together with sharpness witnesses demonstrating that finiteness in $\mathbb{Z}$ and topological closedness in $S^1$ cannot be omitted:

1. **Integer cosets**: any pairwise intersecting finite family of additive cosets in $\mathbb{Z}$ has nonempty total intersection, proved via a three-coset Bézout intersection lemma and size reduction. Finiteness is essential, as shown by an antitone sequence of cosets of $4^n \mathbb{Z}$ with empty countable intersection.
2. **Closed subgroups and cosets of `Circle`**: every closed subgroup of `Circle` is either `⊤` or a finite cyclic subgroup `Subgroup.zpowers α` (`orderOf α ≠ 0`), and hence every closed coset of `Circle` is either `Set.univ` or finite.
3. **Circle Helly theorem**: any pairwise intersecting (possibly infinite) family of closed cosets in `Circle` has nonempty total intersection, proved by reducing three-coset intersections to $\mathbb{Z}$ via roots of unity and passing from finite subfamilies to arbitrary families via compactness of `Circle`. Closedness is essential, as witnessed by three pairwise intersecting (non-closed) cosets in `Circle` with empty triple intersection.

**Main declarations**

- `AddSubgroup.zmultiples_inter_vadd_zmultiples_nonempty`, `AddSubgroup.inter_inter_nonempty_of_isAddCoset`, `AddSubgroup.sInter_nonempty_of_finite_isAddCoset`, `AddSubgroup.iInter_nonempty_of_finite_isAddCoset`: Helly-type intersection theorems for finite families of additive cosets of `ℤ`.
- `AddSubgroup.hellySharpnessIntOffset`, `AddSubgroup.hellySharpnessIntCoset`, `AddSubgroup.isAddCoset_hellySharpnessIntCoset`, `AddSubgroup.antitone_hellySharpnessIntCoset`, `AddSubgroup.pairwise_nonempty_inter_hellySharpnessIntCoset`, `AddSubgroup.iInter_hellySharpnessIntCoset_eq_empty`, `AddSubgroup.exists_countable_isAddCoset_pairwise_inter_iInter_empty`: countable sharpness witness in `ℤ`.
- `Circle.eq_top_or_exists_zpowers_finite_of_isClosed`, `Circle.eq_top_or_finite_of_isClosed`, `Circle.isClosed_leftCoset_iff`, `Circle.eq_univ_or_finite_of_isClosed_isMulCoset`, `ClosedSubgroup.eq_top_or_exists_zpowers_circle`, `ClosedSubgroup.eq_top_or_finite_circle`: classification of closed subgroups and closed cosets of `Circle`.
- `Circle.inter_inter_nonempty_of_isClosed_isMulCoset`, `Circle.sInter_nonempty_of_isClosed_isMulCoset`, `Circle.iInter_nonempty_of_isClosed_isMulCoset`, `ClosedSubgroup.iInter_leftCoset_nonempty_circle`: Helly-type intersection theorems for arbitrary families of closed cosets of `Circle`.
- `Circle.hellySharpnessCircleTriple`, `Circle.isMulCoset_hellySharpnessCircleTriple`, `Circle.pairwise_nonempty_inter_hellySharpnessCircleTriple`, `Circle.not_isClosed_hellySharpnessCircleTriple_fst`, `Circle.inter_inter_hellySharpnessCircleTriple_eq_empty`, `Circle.exists_three_isMulCoset_pairwise_inter_inter_empty_circle`: three-coset non-closed sharpness witness on `Circle`.

**Literature-linked results**

- *theorem, close match* — Proves the Helly property (Chinese remainder compatibility) for finite families of integer cosets and closed circle cosets together with countable and non-closed counterexamples. (4 declarations; Bourbaki 1998; Lang 2002)

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Multiple Left-Coset Coverings and Sun's Theorem

`PaperLib.GroupTheory.Coset.MultiCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coset/MultiCover.lean) · 31 public theorems · 4 definitions · 767 lines

Finite `k`-fold left-coset coverings of arbitrary groups (`Subgroup`) and additive groups (`AddSubgroup`) without unnecessary finiteness, commutativity, or decidability hypotheses:

1. **Multi-cover predicate and basic API**: `Subgroup.IsLeftCosetMultiCover` (via `Set.ncard`, requiring no `[DecidableEq]` or `[DecidablePred]`), `_def`, `_iff`, `Finset.filter` characterization, `0`-fold and `1`-fold equivalences, monotonicity in multiplicity, index set, and subgroups, cardinality and nonemptiness bounds, reindexing along embeddings and equivalences, left translation, and normal-quotient descent.
2. **Sun's infinite-index omission theorem**: `Subgroup.IsLeftCosetMultiCover.filter_finiteIndex`, proved via B. H. Neumann's `Subgroup.exists_finiteIndex_of_leftCoset_cover`.
3. **Sun's index-reciprocal bound and exactness criteria**: `Subgroup.IsLeftCosetMultiCover.le_sum_inv_index`, exact multiplicity characterization `Subgroup.IsLeftCosetMultiCover.sum_inv_index_eq_iff`, and the Neumann–Sun index bound `Subgroup.IsLeftCosetMultiCover.exists_finiteIndex_and_mul_index_le_card`.
4. **Concrete examples and sharpness witnesses**: positive `k = 2` witness on `ℤ` (`2ℤ, 1 + 2ℤ, 2ℤ, 1 + 2ℤ`), negative sharpness witness on `ZMod 2 × ZMod 2` via `AddSubgroup.kleinFourCoverSubgroup` (reciprocal sum `3 / 2 < 2` and failure at `(1, 0)`), and a non-coset sharpness witness (`AddSubgroup.puncturedTwoZCoverSet`) showing omission of infinite-index-like subsets fails if non-cosets are permitted.

**Main declarations**

- `Subgroup.IsLeftCosetMultiCover`, `AddSubgroup.IsLeftCosetMultiCover`, `Subgroup.isLeftCosetMultiCover_iff`, `Subgroup.isLeftCosetMultiCover_iff_card_filter`, `Subgroup.isLeftCosetMultiCover_one_iff`, `Subgroup.IsLeftCosetMultiCover.mono_left`, `Subgroup.IsLeftCosetMultiCover.mono_subset`, `Subgroup.isLeftCosetMultiCover_map`, `Subgroup.isLeftCosetMultiCover_mul_left`, `Subgroup.isLeftCosetMultiCover_map_mk'_iff`.
- `Subgroup.IsLeftCosetMultiCover.filter_finiteIndex`, `AddSubgroup.IsLeftCosetMultiCover.filter_finiteIndex`.
- `Subgroup.IsLeftCosetMultiCover.le_sum_inv_index`, `AddSubgroup.IsLeftCosetMultiCover.le_sum_inv_index`, `Subgroup.IsLeftCosetMultiCover.sum_inv_index_eq_iff`, `Subgroup.IsLeftCosetMultiCover.exists_finiteIndex_and_mul_index_le_card`.
- `AddSubgroup.twoZMultiCoverSubgroup`, `AddSubgroup.twoZMultiCoverRep`, `AddSubgroup.isLeftCosetMultiCover_twoZMultiCover`, `AddSubgroup.sum_inv_index_twoZMultiCover`, `AddSubgroup.ncard_kleinFour_one_zero`, `AddSubgroup.not_isLeftCosetMultiCover_kleinFour`, `AddSubgroup.puncturedTwoZCoverSet`, `AddSubgroup.two_le_ncard_puncturedTwoZCoverSet`, `AddSubgroup.not_isAddCoset_puncturedTwoZCoverSet_two`, `AddSubgroup.ncard_puncturedTwoZCoverSet_erase_four_zero`.

**Literature-linked results**

- *theorem, close match* — Establishes Sun's index-density and cardinality inequalities for k-fold left-coset coverings of groups. (3 declarations; Sun 2006; Neumann 1954)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Neumann 1954](https://doi.org/10.1112/jlms/s1-29.2.236), *Groups Covered By Permutable Subsets*; [Sun 2006](https://doi.org/10.1142/s0129167x06003813), *Finite covers of groups by cosets or subgroups*


### Proper Subgroup Coverings and Scorza's Three-Subgroup Theorem

`PaperLib.GroupTheory.Coset.SubgroupCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coset/SubgroupCover.lean) · 47 public theorems · 3 definitions · 929 lines

This module develops the theory of finite proper subgroup coverings of multiplicative groups (`Subgroup`) and additive groups (`AddSubgroup`), without unnecessary finiteness, commutativity, or decidability hypotheses:

1. **Proper subgroup coverings and covering number (`ℕ∞`)**: `Subgroup.IsProperCover`, `Subgroup.IsCoverable`, and `Subgroup.coveringNumber` (together with their `@[to_additive]` `AddSubgroup` counterparts), complete `ℕ∞` characterization lemmas (`coveringNumber_eq_top_iff`, `coveringNumber_ne_top_iff`, `coveringNumber_lt_top_iff`, `le_coveringNumber_iff`, `coveringNumber_le_of_cover`, `coveringNumber_le_card_of_isProperCover`, `coveringNumber_eq_nat_iff`), and isomorphism invariance (`Subgroup.coveringNumber_congr`, `AddEquiv.addSubgroupCoveringNumber_eq`).
2. **Impossible sizes $0, 1, 2$, cyclic obstruction, and quotient bounds**: no group is covered by at most two proper subgroups (`Subgroup.union_proper_ne_univ`, `Subgroup.three_le_coveringNumber`), cyclic and subsingleton groups are not coverable (`Subgroup.not_isCoverable_of_isCyclic`, `Subgroup.coveringNumber_eq_top_of_isCyclic`, `Subgroup.coveringNumber_eq_top_of_subsingleton`), and surjective pullbacks and normal quotients satisfy `Subgroup.coveringNumber_le_of_surjective`, `Subgroup.coveringNumber_le_quotient`, `Subgroup.coveringNumber_quotient_le_of_cover`, and `Subgroup.coveringNumber_quotient_eq_of_cover`.
3. **Scorza's Theorem (1926)**: complete structural decomposition of any three-subgroup cover $G = H_0 \cup H_1 \cup H_2$ without commutativity or finiteness (pairwise intersections equal $K = H_0 \cap H_1 \cap H_2$, relative indices $[H_i : K] = 2$, automatic normality $K \trianglelefteq G$ of index $4$, universal square-membership $g^2 \in K$, and explicit isomorphism $G / K \simeq (\mathbb{Z}/2\mathbb{Z})^2$ carrying $H_0, H_1, H_2$ to the three lines of $(\mathbb{Z}/2\mathbb{Z})^2$), culminating in `Subgroup.coveringNumber_eq_three_iff`, `AddSubgroup.coveringNumber_eq_three_iff`, and `AddSubgroup.coveringNumber_eq_three_iff_comm`.
4. **Domain-authentic `[Nontrivial]` witnesses**: `ZMod 2 × ZMod 2` ($\sigma = 3$), `ℤ` ($\sigma = \infty$), and `ZMod 4` ($\sigma = \infty$).

**Main declarations**

- `Subgroup.IsProperCover`, `AddSubgroup.IsProperCover`, `Subgroup.IsCoverable`, `AddSubgroup.IsCoverable`, `Subgroup.coveringNumber`, `AddSubgroup.coveringNumber`, `Subgroup.coveringNumber_eq_top_iff`, `Subgroup.coveringNumber_ne_top_iff`, `Subgroup.le_coveringNumber_iff`, `Subgroup.coveringNumber_le_of_cover`, `Subgroup.coveringNumber_le_card_of_isProperCover`, `Subgroup.coveringNumber_eq_nat_iff`, `Subgroup.coveringNumber_congr`, `AddEquiv.addSubgroupCoveringNumber_eq`.
- `Subgroup.union_proper_ne_univ`, `AddSubgroup.union_proper_ne_univ`, `Subgroup.three_le_coveringNumber`, `AddSubgroup.three_le_coveringNumber`, `Subgroup.not_isCoverable_of_isCyclic`, `Subgroup.coveringNumber_eq_top_of_isCyclic`, `AddSubgroup.coveringNumber_eq_top_of_isAddCyclic`, `Subgroup.coveringNumber_le_of_surjective`, `Subgroup.isProperCover_map_mk'_of_le`, `Subgroup.coveringNumber_quotient_le_of_cover`, `Subgroup.coveringNumber_quotient_eq_of_cover`.
- `Subgroup.inf_eq_inf_inf_of_union_three_eq_univ`, `Subgroup.relIndex_inf_inf_eq_two_of_union_three_eq_univ`, `Subgroup.normal_inf_inf_of_union_three_eq_univ`, `Subgroup.sq_mem_inf_inf_of_union_three_eq_univ`, `Subgroup.index_inf_inf_eq_four_of_union_three_eq_univ`, `AddSubgroup.exists_addEquiv_quotient_inf_inf_of_union_three_eq_univ`, `Subgroup.exists_mulEquiv_quotient_inf_inf_of_union_three_eq_univ`, `Subgroup.coveringNumber_eq_three_iff`, `AddSubgroup.coveringNumber_eq_three_iff`, `AddSubgroup.coveringNumber_eq_three_iff_comm`.
- `AddSubgroup.coveringNumber_zmod_two_prod_zmod_two`, `AddSubgroup.coveringNumber_int`, `AddSubgroup.coveringNumber_zmod_four`.

**Literature-linked results**

- *theorem, exact match* — Proves Scorza's theorem that a group has subgroup covering number 3 if and only if it admits a quotient isomorphic to the Klein four-group C_2 × C_2. (3 declarations; Cohn 1997; Haber & Rosenfeld 1959; Bhargava 2009)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cohn 1997](https://doi.org/10.7146/math.scand.a-12873), *Groups as the union of proper subgroups.*; [Haber & Rosenfeld 1959](https://doi.org/10.2307/2310634), *Groups as Unions of Proper Subgroups*; [Neumann 1954](https://doi.org/10.1112/jlms/s1-29.2.236), *Groups Covered By Permutable Subsets*; [Bhargava 2009](https://doi.org/10.1080/00029890.2009.11920955), *Groups as Unions of Proper Subgroups*


### Coprime-Order Product and Primary-Component Subgroup Covering Formulas

`PaperLib.GroupTheory.Coset.SubgroupCoverProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coset/SubgroupCoverProduct.lean) · 5 public theorems · 1 definitions · 263 lines

This module establishes product splitting and exact minimum/infimum formulas for subgroup covering numbers (`Subgroup.coveringNumber` and `AddSubgroup.coveringNumber`) of coprime-order direct products and finite commutative groups:

1. **Coprime-torsion and coprime-cardinality product formulas**: building on `AreCoprimeMulTorsion.eq_prod_map` and `AreCoprimeAddTorsion.eq_prod_map`, any finite subgroup cover of a direct product splits into Cartesian rectangles, giving `AreCoprimeMulTorsion.coveringNumber_prod`, `Subgroup.coveringNumber_prod_of_coprime`, and the cardinality-coprime splitting `Subgroup.eq_prod_map_of_coprime` (together with `@[to_additive]` counterparts).
2. **Finite product and primary-component infimum formulas**: for any finite family of pairwise coprime-order groups, `Subgroup.coveringNumber_pi_of_pairwise_coprime` reduces the covering number to `⨅ i, coveringNumber (G i)`, and combining with `TauCeti.AddCommGroup.primaryDecomposition` yields `AddSubgroup.coveringNumber_eq_iInf_primaryComponent` for any finite abelian group `A`.

**Main declarations**

- `AreCoprimeMulTorsion.coveringNumber_prod`, `AreCoprimeAddTorsion.coveringNumber_prod`
- `Subgroup.eq_prod_map_of_coprime`, `AddSubgroup.eq_prod_map_of_coprime`
- `Subgroup.coveringNumber_prod_of_coprime`, `AddSubgroup.coveringNumber_prod_of_coprime`
- `Subgroup.coveringNumber_pi_of_pairwise_coprime`, `AddSubgroup.coveringNumber_pi_of_pairwise_coprime`
- `AddSubgroup.coveringNumber_eq_iInf_primaryComponent`

**Literature-linked results**

- *theorem, exact match* — Proves Goursat/coprime subgroup product splitting and the formula σ(G × H) = min(σ(G), σ(H)) for coprime torsion groups and p-primary components. (5 declarations; Cohn 1997; Bhargava 2009)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cohn 1997](https://doi.org/10.7146/math.scand.a-12873), *Groups as the union of proper subgroups.*; [Bhargava 2009](https://doi.org/10.1080/00029890.2009.11920955), *Groups as Unions of Proper Subgroups*


### Two-Sided Transversals, Common Coset Representatives, and Double-Coset Degree Criteria

`PaperLib.GroupTheory.Coset.Transversal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Coset/Transversal.lean) · 52 public theorems · 6 definitions · 935 lines

For subgroups $H, K \le G$ of an arbitrary group $G$, this module formalizes two-sided transversals `Subgroup.IsTwoSidedTransversal` and common left transversals `Subgroup.IsCommonLeftTransversal` (with additive counterparts in `AddSubgroup`), establishes their inversion and normality laws, proves Ore's complete bipartite coset incidence inside each double coset $H a K$ with explicit left/right coset fiber bijections, proves Ore's unconditional double-coset degree criterion and pointed upgrade ($1 \in S$), establishes the Miller–Hall theorems for subgroups of equal finite index in arbitrary groups, and exhibits `[Nontrivial]` witnesses on $S_3$ and $\mathbb{Q} \rtimes \mathbb{Q}^\times$.

**Main declarations**

- `Subgroup.IsTwoSidedTransversal`, `AddSubgroup.IsTwoSidedTransversal`, `Subgroup.IsCommonLeftTransversal`, `AddSubgroup.IsCommonLeftTransversal`: two-sided and common left coset transversal predicates with inversion, normality, and subgroup-complement laws.
- `Subgroup.leftCoset_inter_rightCoset_nonempty_of_mem_doubleCoset`, `Subgroup.doubleCosetLeftCosetEquiv`, `Subgroup.doubleCosetRightCosetEquiv`: complete bipartite coset incidence and explicit left/right coset fiber bijections inside $H a K$.
- `Subgroup.exists_isComplement_left_right_iff`, `Subgroup.exists_isTwoSidedTransversal_iff`, `Subgroup.IsTwoSidedTransversal.exists_one_mem`: Ore's unconditional double-coset degree criterion and pointed upgrade ($1 \in S$).
- `Subgroup.IsCommonLeftTransversal.index_eq`, `Subgroup.relIndex_map_conj_eq_of_index_eq`, `Subgroup.exists_left_right_transversal_of_index_eq`, `Subgroup.exists_isTwoSidedTransversal`, `Subgroup.exists_isCommonLeftTransversal_of_index_eq`, `Subgroup.exists_isCommonLeftTransversal_iff_index_eq`: Miller–Hall finite-index theorems.
- `Subgroup.perm_fin_three_common_twoSided_transversal_witness`, `Subgroup.affine_rat_ore_infinite_index_sharpness_witness`: `[Nontrivial]` witnesses on $S_3$ and $\mathbb{Q} \rtimes \mathbb{Q}^\times$.

**Literature-linked results**

- *theorem, close match* — Proves unconditional existence of a simultaneous left-right transversal for any subgroup H ≤ G and characterizes existence of a common left transversal for finite-index H, K via [G : H] = [G : K]. (3 declarations; Perfect & Pym 1966; Gorenstein 2007)

**Sources**: Gorenstein 2007, *Finite Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Perfect & Pym 1966](https://doi.org/10.1017/s0305004100039736), *An extension of Banach's mapping theorem, with applications to problems concerning common representatives*


