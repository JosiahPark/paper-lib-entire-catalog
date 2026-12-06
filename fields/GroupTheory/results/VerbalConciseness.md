# Verbal Conciseness

Area `PaperLib.GroupTheory.VerbalConciseness` of DeepMind's PaperLib: 7 modules, 302 public theorems, 47 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 45 | Word Values, Bounded Conciseness, Commutator Bounds, and Minimal Non-Abelian Finite Groups |
| `ExtendedWord` | 41 | Extended Outer Commutator Words and Outer Commutator Terms |
| `NormalSubset` | 61 | Normal Subsets, Bounded-Length Product Powers, and Commutator Linearity |
| `OlshanskiiWord` | 36 | Ol'shanskii's Non-Concise Word and Finite-Law Commutativity |
| `OuterCommutator` | 66 | Outer Commutator Words, Trees, and Normal-Subgroup Evaluation |
| `OuterCommutatorHeight` | 11 | Unique Bracket Decomposition and Height of Outer Commutator Words |
| `Profinite` | 42 | Closed Verbal Subgroups, Strong Conciseness, and Profinite Structure Criteria |

### Word Values, Bounded Conciseness, Commutator Bounds, and Minimal Non-Abelian Finite Groups

`PaperLib.GroupTheory.VerbalConciseness.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/VerbalConciseness/Basic.lean) · 45 public theorems · 7 definitions · 1,244 lines

This module develops foundational theory of word values, concise and boundedly concise group words inside arbitrary classes of groups, the boundedness of the derived subgroup of a verbal subgroup with finitely many word values (`[DeMoShEng1, Lemma 4]`), explicit bounded conciseness of the commutator word `[x, y]` (`[SegSh99]`), B. H. Neumann's bounded finite conjugacy class (BFC) theorem, and the metabelianity of minimal non-abelian finite groups together with `[Nontrivial]` finite and infinite witnesses.

**Main declarations**

- **Word values and conciseness predicates**: `Group.wordValues`, `Group.wordValues_def`, `Group.mem_wordValues_iff`, `Group.one_mem_wordValues`, `Group.conj_mem_wordValues`, `Group.conjugatesOf_subset_wordValues`, `Group.map_wordValues_le`, `Group.map_wordValues_of_surjective`, `MulEquiv.image_wordValues`, `Group.wordValues_commutatorWord`, `Group.verbalSubgroup_singleton_eq_closure_wordValues`, `Group.verbalSubgroup_singleton_commutatorWord`, `Group.centralizer_verbalSubgroup_eq_iInf_centralizer_wordValues`, `Group.IsConciseIn`, `Group.IsConcise`, `Group.IsBoundedlyConciseIn`, `Group.IsBoundedlyConcise`, `Group.IsBoundedlyConciseIn.isConciseIn`, `Group.IsBoundedlyConciseIn.mono`.
- **Boundedness of `|[w(G), w(G)]|`**: `Group.verbalDerivedBound`, `Group.index_centralizer_singleton_le_of_card_wordValues_le`, `Group.finiteIndex_center_verbalSubgroup_of_finite_wordValues`, `Group.index_center_verbalSubgroup_le_of_card_wordValues_le`, `Group.finite_commutator_verbalSubgroup_of_finite_wordValues`, `Group.card_commutator_verbalSubgroup_le_of_card_wordValues_le`.
- **Bounded conciseness of `[x, y]` and B. H. Neumann's BFC theorem**: `Group.conjugatesOf_subset_image_mul_commutatorSet`, `Group.index_centralizer_singleton_le_of_card_commutatorSet_le`, `Group.orderOf_commutatorElement_le_sq`, `Group.card_le_prod_orderOf_of_commGroup_closure`, `Group.commutatorConcisenessBound`, `Group.finite_commutator_of_card_commutatorSet_le`, `Group.card_commutator_le_of_card_commutatorSet_le`, `Group.finite_commutator_of_finite_commutatorSet`, `Group.isBoundedlyConcise_commutatorWord`, `Group.finite_commutator_of_bounded_conjugatesOf`.
- **Minimal non-abelian finite groups and witnesses**: `Group.exists_isMetabelian_not_isMulCommutative_subgroup_of_finite`, `Group.dihedral_three_finite_metabelian_nonAbelian_witness`, `Group.perm_fin_four_nonMetabelian_sharpness_witness`, `Group.dihedral_three_prod_multiplicative_int_bfc_witness`, `Group.multiplicative_int_infinite_wordValues_witness`.

**Sources**: [Segal 2009](https://openalex.org/W624974117), *Words: Notes on Verbal Width in Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Turner-Smith 1966](https://doi.org/10.1112/jlms/s1-41.1.166), *Finiteness Conditions for Verbal Subgroups*; [Fernández-Alcober & Morigi 2010](https://doi.org/10.1112/jlms/jdq047), *Outer commutator words are uniformly concise*; [Segal 1999](https://doi.org/10.1093/qjmath/50.200.505), *On groups with bounded conjugacy classes*; [Detomi, Morigi & Shumyatsky 2019](https://doi.org/10.1142/s1664360719500127), *Words of Engel type are concise in residually finite groups*; [Neumann 1954](https://doi.org/10.1112/jlms/s1-29.2.236), *Groups Covered By Permutable Subsets*; [Neumann 1951](https://doi.org/10.1112/plms/s3-1.1.178), *Groups with Finite Classes of Conjugate Elements (In Memoriam Issai Schur)*; [Miller & Moreno 1903](https://doi.org/10.1090/s0002-9947-1903-1500650-9), *Non-Abelian Groups in Which Every Subgroup is Abelian*


### Extended Outer Commutator Words and Outer Commutator Terms

`PaperLib.GroupTheory.VerbalConciseness.ExtendedWord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/VerbalConciseness/ExtendedWord.lean) · 41 public theorems · 10 definitions · 963 lines

This module formalizes extended words (`Group.ExtendedWord`), their auxiliary-variable degree and count, free-group embeddings, normal-subset and subgroup evaluations, the `[Fe-Pi]` Lemma 3.2 bounded-length product absorption bound (`Group.ExtendedWord.evalSet_subset_subsetPow`), and outer commutator terms (`Group.OuterCommutatorTerm`) for substituting tuples of normal subgroups.

**Main declarations**

- **Extended words**: `Group.ExtendedWord`, `Group.ExtendedWord.degree`, `Group.ExtendedWord.auxCount`, `Group.ExtendedWord.eval`, `Group.ExtendedWord.toFreeGroup`, `Group.ExtendedWord.evalWord_toFreeGroup`, `Group.ExtendedWord.isOuterCommutatorOn_toFreeGroup`, `Group.ExtendedWord.evalSet`, `Group.ExtendedWord.mem_evalSet_iff`, `Group.ExtendedWord.eval_mem_evalSet`, `Group.ExtendedWord.evalSet_eq_wordSubsetValues`, `Group.ExtendedWord.isNormalSubset_evalSet`, `Group.ExtendedWord.evalSubgroup`, `Group.ExtendedWord.evalSubgroup_normal`, `Group.ExtendedWord.evalSubgroup_closure_eq_closure_evalSet`, `Group.ExtendedWord.evalSubgroup_eq_closure_evalSet`, `Group.ExtendedWord.evalSet_subset_subsetPow`, `Group.ExtendedWord.evalSet_subset_subsetPow_const`.
- **Outer commutator terms**: `Group.OuterCommutatorTerm`, `Group.OuterCommutatorTerm.evalSet`, `Group.OuterCommutatorTerm.evalSubgroup`, `Group.OuterCommutatorTerm.isNormalSubset_evalSet`, `Group.OuterCommutatorTerm.evalSubgroup_normal`, `Group.OuterCommutatorTerm.evalSubgroup_closure_eq_closure_evalSet`, `Group.OuterCommutatorTerm.evalSubgroup_le_of_mem_range`, `Group.OuterCommutatorTerm.evalSubgroup_le_component`, `Group.OuterCommutatorTerm.evalSet_subset_subsetPow`, `Group.OuterCommutatorTerm.evalSet_subset_subsetPow_of_mem_range`.
- **Concrete witness**: `Group.ExtendedWord.extendedWord_solvable_witness`.

**Sources**: [Segal 2009](https://openalex.org/W624974117), *Words: Notes on Verbal Width in Groups*; [Neumann 1967](https://doi.org/10.1007/978-3-642-88599-0), *Varieties of Groups*; [Fernández-Alcober & Pintonello 2024](https://doi.org/10.48550/arxiv.2404.00023), *Conciseness on normal subgroups and new concise words from outer commutator words*; [Fernández-Alcober & Morigi 2010](https://doi.org/10.1112/jlms/jdq047), *Outer commutator words are uniformly concise*


### Normal Subsets, Bounded-Length Product Powers, and Commutator Linearity

`PaperLib.GroupTheory.VerbalConciseness.NormalSubset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/VerbalConciseness/NormalSubset.lean) · 61 public theorems · 5 definitions · 970 lines

This module develops conjugation-invariant subsets of a group (`Group.IsNormalSubset`), symmetric bounded-length product powers (`Group.subsetPow`), the normal-subset commutator calculus (`Group.commutatorSubset` and `Subgroup.commutator_closure_eq_closure_commutatorSubset`), Schur-type finiteness and cardinality bounds for the derived subgroup of the closure of a finite normal subset, linearity of commutators modulo a normal subgroup under homomorphisms modulo a lower normal subgroup (`Subgroup.commutatorLeftModHom`, `Subgroup.commutatorRightModHom`), and concrete `[Nontrivial]` witnesses on `Equiv.Perm (Fin 3)` and `DihedralGroup 8`.

**Main declarations**

- **Normal subsets**: `Group.IsNormalSubset`, `Group.isNormalSubset_def`, `Group.isNormalSubset_iff`, `Group.isNormalSubset_empty`, `Group.isNormalSubset_singleton_one`, `Group.isNormalSubset_univ`, `Group.IsNormalSubset.inv`, `Group.IsNormalSubset.mul`, `Group.IsNormalSubset.union`, `Group.IsNormalSubset.insert_one`, `Group.IsNormalSubset.sInter`, `Group.IsNormalSubset.iInter`, `Group.IsNormalSubset.conjugatesOf_subset`, `Group.IsNormalSubset.conjugatesOfSet_eq`, `Group.isNormalSubset_conjugatesOf`, `Group.isNormalSubset_conjugatesOfSet`, `Group.IsNormalSubset.normalClosure_eq_closure`, `Group.IsNormalSubset.normal_closure`, `Group.isNormalSubset_of_normal`, `Group.isNormalSubset_wordValues`.
- **Symmetric bounded-length product powers**: `Group.subsetPow`, `Group.subsetPow_zero`, `Group.subsetPow_succ`, `Group.subsetPow_eq_pow`, `Group.subsetPow_one`, `Group.one_mem_subsetPow`, `Group.subset_subsetPow_one`, `Group.inv_subset_subsetPow_one`, `Group.subsetPow_mono`, `Group.subset_subsetPow`, `Group.mul_subsetPow`, `Group.mul_mem_subsetPow`, `Group.inv_mem_subsetPow`, `Group.inv_subsetPow`, `Group.subsetPow_subsetPow`, `Group.IsNormalSubset.subsetPow`, `Group.subsetPow_subset_closure`, `Group.finite_subsetPow`, `Group.ncard_subsetPow_le`, `Group.card_subsetPow_le`.
- **Normal-subset commutator calculus and derived-subgroup bounds**: `Group.commutatorSubset`, `Group.commutatorSubset_def`, `Group.mem_commutatorSubset_iff`, `Group.IsNormalSubset.commutatorSubset`, `Subgroup.commutator_closure_eq_closure_commutatorSubset`, `Group.IsNormalSubset.commutatorElement_mem_subsetPow_two_left`, `Group.IsNormalSubset.commutatorElement_mem_subsetPow_two_right`, `Group.IsNormalSubset.commutatorElement_mem_subsetPow_two_mul_left`, `Group.IsNormalSubset.commutatorElement_mem_subsetPow_two_mul_right`, `Group.IsNormalSubset.commutatorElement_mem_commutatorSubset_subsetPow`, `Subgroup.finite_commutator_closure_of_isNormalSubset`, `Subgroup.card_commutator_closure_le_of_isNormalSubset`.
- **Commutator linearity modulo a normal subgroup**: `Subgroup.commutator_left_isMultiplicative_mod`, `Subgroup.commutator_left_one_mod`, `Subgroup.commutatorLeftModHom`, `Subgroup.commutatorLeftModHom_def`, `Subgroup.commutatorLeftModHom_apply`, `Subgroup.commutatorLeftModHom_zpow`, `Subgroup.commutator_right_isMultiplicative_mod`, `Subgroup.commutator_right_one_mod`, `Subgroup.commutatorRightModHom`, `Subgroup.commutatorRightModHom_def`, `Subgroup.commutatorRightModHom_apply`, `Subgroup.commutatorRightModHom_zpow`.
- **Concrete `[Nontrivial]` witnesses**: `Group.perm_fin_three_normalSubset_subsetPow_witness`, `Group.dihedral_eight_commutatorLeftModHom_witness`.

**Sources**: [Segal 2009](https://openalex.org/W624974117), *Words: Notes on Verbal Width in Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Fernández-Alcober & Morigi 2010](https://doi.org/10.1112/jlms/jdq047), *Outer commutator words are uniformly concise*; [Fernández-Alcober & Pintonello 2024](https://doi.org/10.48550/arxiv.2404.00023), *Conciseness on normal subgroups and new concise words from outer commutator words*; [Schur 1907](https://doi.org/10.1515/crll.1907.132.85), *Untersuchungen über die Darstellung der endlichen Gruppen durch gebrochene lineare Substitutionen*


### Ol'shanskii's Non-Concise Word and Finite-Law Commutativity

`PaperLib.GroupTheory.VerbalConciseness.OlshanskiiWord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/VerbalConciseness/OlshanskiiWord.lean) · 36 public theorems · 3 definitions · 513 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

This module defines Ol'shanskii's alternating sign sequence `FreeGroup.olshanskiiEps`, the commutator-power law word `FreeGroup.olshanskiiVWord`, and Ol'shanskii's two-variable word `FreeGroup.olshanskiiWord`, proves their metabelian and finite-group identities in Lean with standard axioms, establishes bounded conciseness in metabelian groups and at the boundary parameters `d = 0` and `h = 0`, and records the canonical non-conciseness megatheorem together with its `@[megatheorem_corollary]` consequences.

**Megatheorems (literature results taken as axioms)**

- `olshanskii_exists_single_nontrivial_value_infinite_verbal` — Ol'shanskii's Non-Concise Word Theorem [Olshanskii 1991; Ol'shanskii 1986]

**Main declarations**

- **Ol'shanskii sign sequence and words**: `FreeGroup.olshanskiiEps`, `FreeGroup.olshanskiiEps_def`, `FreeGroup.olshanskiiEps_zero`, `FreeGroup.olshanskiiEps_ten_mul_add_one` through `FreeGroup.olshanskiiEps_ten_mul_add_ten`, `FreeGroup.sum_olshanskiiEps_block`, `FreeGroup.sum_olshanskiiEps_range`, `FreeGroup.olshanskiiVWord`, `FreeGroup.olshanskiiVWord_def`, `FreeGroup.olshanskiiVWord_zero`, `FreeGroup.evalWord_olshanskiiVWord`, `FreeGroup.olshanskiiWord`, `FreeGroup.olshanskiiWord_def`, `FreeGroup.evalWord_olshanskiiWord`, `FreeGroup.olshanskiiWord_zero_h`, `FreeGroup.olshanskiiWord_zero_d`, `FreeGroup.olshanskiiWord_zero_d_of_mod_ten_eq_one`.
- **Metabelian and finite-group theorems (under standard Lean axioms)**: `Group.satisfiesIdentity_olshanskiiVWord_of_isMetabelian`, `Group.evalWord_olshanskiiWord_eq_commutator_of_satisfiesIdentity`, `Group.wordValues_olshanskiiWord_eq_commutatorSet_of_satisfiesIdentity_vWord`, `Group.verbalSubgroup_singleton_olshanskiiWord_of_satisfiesIdentity_vWord`, `Group.wordValues_olshanskiiWord_eq_commutatorSet_of_isMetabelian`, `Group.verbalSubgroup_singleton_olshanskiiWord_of_isMetabelian`, `Group.isMulCommutative_of_finite_of_satisfiesIdentity_olshanskiiWord`.
- **Base cases and parameter-sharpness witnesses (under standard Lean axioms)**: `Group.isBoundedlyConciseIn_olshanskiiWord_satisfiesVWord`, `Group.isBoundedlyConciseIn_olshanskiiWord_isMetabelian`, `Group.isBoundedlyConcise_olshanskiiWord_zero_d`, `Group.isBoundedlyConcise_olshanskiiWord_zero_h`, `Group.dihedral_three_not_satisfiesIdentity_olshanskiiWord`.
- **Canonical Ol'shanskii non-conciseness pillar and corollaries**: `Group.olshanskii_exists_single_nontrivial_value_infinite_verbal`, `Group.olshanskii_exists_not_isConcise`, `Group.olshanskii_exists_infinite_nonabelian_satisfiesIdentity`.

**Sources**: [Olshanskii 1991](https://doi.org/10.1007/978-94-011-3618-1), *Geometry of Defining Relations in Groups*; [Segal 2009](https://openalex.org/W624974117), *Words: Notes on Verbal Width in Groups*; [Ol'shanskii 1986](https://doi.org/10.1070/sm1986v054n01abeh002960), *Varieties in which all finite groups are abelian*; [Ivanov 1989](https://openalex.org/W2780221562), *P. Hall's conjecture on the finiteness of verbal subgroups*


### Outer Commutator Words, Trees, and Normal-Subgroup Evaluation

`PaperLib.GroupTheory.VerbalConciseness.OuterCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/VerbalConciseness/OuterCommutator.lean) · 66 public theorems · 13 definitions · 1,189 lines

This module develops word evaluation on tuples of subsets and subgroups (`Group.wordSubsetValues`, `Group.wordSubgroup`), outer commutator trees (`Group.OuterCommutatorTree`), inductive outer commutator predicates directly on `FreeGroup α` (`FreeGroup.IsOuterCommutatorOn`), generating normal-subset closure for outer commutator words, bounded-length absorption (`2 ^ height` and bilinear power-product absorption) for outer commutator trees, and concrete `[Nontrivial]` tree witnesses on `Equiv.Perm (Fin 4)` and `Equiv.Perm (Fin 3)`.

**Main declarations**

- **Subset and subgroup word evaluation**: `Group.wordSubsetValues`, `Group.wordSubsetValues_def`, `Group.mem_wordSubsetValues_iff`, `Group.wordSubsetValues_univ`, `Group.wordSubsetValues_of`, `Group.isNormalSubset_wordSubsetValues`, `Group.wordSubsetValues_mono`, `Group.evalWord_eq_of_mem_closure`, `Group.wordSubsetValues_lift_eq_of_disjoint`, `Group.wordSubgroup`, `Group.wordSubgroup_def`, `Group.wordSubgroup_univ`, `Group.normal_wordSubgroup_of_isNormalSubset`, `Group.wordSubgroup_mono`, `Group.wordSubgroup_lift_eq_of_disjoint`.
- **Outer commutator trees**: `Group.OuterCommutatorTree`, `Group.OuterCommutatorTree.arity`, `Group.OuterCommutatorTree.arity_pos`, `Group.OuterCommutatorTree.instNeZeroArity`, `Group.OuterCommutatorTree.height`, `Group.OuterCommutatorTree.height_le_arity_sub_one`, `Group.OuterCommutatorTree.toFreeGroup`, `Group.OuterCommutatorTree.toFreeGroupIn`, `Group.OuterCommutatorTree.toFreeGroupIn_leaf`, `Group.OuterCommutatorTree.toFreeGroupIn_comm`, `Group.OuterCommutatorTree.evalSet`, `Group.OuterCommutatorTree.mem_evalSet_iff`, `Group.OuterCommutatorTree.evalSet_eq_wordSubsetValues`, `Group.OuterCommutatorTree.evalSet_eq_wordSubsetValues_comp`, `Group.OuterCommutatorTree.isNormalSubset_evalSet`, `Group.OuterCommutatorTree.evalSet_mono`, `Group.OuterCommutatorTree.evalSubgroup`, `Group.OuterCommutatorTree.evalSubgroup_normal`, `Group.OuterCommutatorTree.evalSubgroup_closure_eq_closure_evalSet`, `Group.OuterCommutatorTree.evalSubgroup_eq_closure_evalSet`, `Group.OuterCommutatorTree.evalSubgroup_eq_wordSubgroup`, `Group.OuterCommutatorTree.evalSubgroup_le_component`, `Group.OuterCommutatorTree.evalSubgroup_mono`, `Group.OuterCommutatorTree.evalSet_subset_subsetPow`, `Group.OuterCommutatorTree.evalSet_subset_subsetPow_arity_sub_one`, `Group.OuterCommutatorTree.evalSet_subset_subsetPow_of_height_le_one`, `Group.OuterCommutatorTree.evalSet_subsetPow_prod`, `Group.OuterCommutatorTree.instFiniteSubtypeArity`, `Group.OuterCommutatorTree.nilpotentTree`, `Group.OuterCommutatorTree.solvableTree`.
- **Free-group outer commutator predicate and closure equivalence**: `FreeGroup.IsOuterCommutatorOn`, `FreeGroup.isOuterCommutatorOn_toFreeGroupIn`, `FreeGroup.isOuterCommutatorOn_toFreeGroup`, `FreeGroup.exists_outerCommutatorTree_of_isOuterCommutatorOn`, `FreeGroup.isOuterCommutatorOn_commutatorWord`, `FreeGroup.isOuterCommutatorOn_nilpotentWord`, `FreeGroup.isOuterCommutatorOn_solvableWord`, `Group.wordSubgroup_eq_evalSubgroup_of_toFreeGroupIn`, `Group.wordSubgroup_closure_eq_of_isOuterCommutatorOn`, `Group.wordSubgroup_closure_eq_of_isOuterCommutatorOn_univ`.
- **Concrete `[Nontrivial]` witnesses**: `Group.solvableTree_two_perm_fin_four_witness`, `Group.nilpotentTree_two_perm_fin_three_witness`.

**Sources**: [Segal 2009](https://openalex.org/W624974117), *Words: Notes on Verbal Width in Groups*; [Neumann 1967](https://doi.org/10.1007/978-3-642-88599-0), *Varieties of Groups*; [Turner-Smith 1966](https://doi.org/10.1112/jlms/s1-41.1.166), *Finiteness Conditions for Verbal Subgroups*; [Wilson 1974](https://doi.org/10.4153/cjm-1974-058-1), *On Outer-Commutator Words*; [Fernández-Alcober & Morigi 2010](https://doi.org/10.1112/jlms/jdq047), *Outer commutator words are uniformly concise*; [Fernández-Alcober & Pintonello 2024](https://doi.org/10.48550/arxiv.2404.00023), *Conciseness on normal subgroups and new concise words from outer commutator words*


### Unique Bracket Decomposition and Height of Outer Commutator Words

`PaperLib.GroupTheory.VerbalConciseness.OuterCommutatorHeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/VerbalConciseness/OuterCommutatorHeight.lean) · 11 public theorems · 3 definitions · 444 lines

Flags: 1 formalization caveat

This module proves unique bracket decomposition for outer commutator words in `FreeGroup α` (`FreeGroup.commutatorElement_inj_of_isOuterCommutatorOn`), uniqueness of the underlying `Group.OuterCommutatorTree` representing a free-group outer commutator word (`Group.OuterCommutatorTree.eq_of_toFreeGroupIn_eq`), and well-definedness and basic API for the height `FreeGroup.ocwHeight` of an outer commutator word.

**Main declarations**

- **Bracket uniqueness and tree rigidity**: `FreeGroup.commutatorElement_inj_of_isOuterCommutatorOn`, `Group.OuterCommutatorTree.eq_of_toFreeGroupIn_eq`, `Group.OuterCommutatorTree.height_eq_of_toFreeGroupIn_eq`.
- **Height of free-group outer commutator words**: `FreeGroup.ocwHeight`, `FreeGroup.ocwHeight_toFreeGroupIn`, `FreeGroup.ocwHeight_toFreeGroup`, `FreeGroup.ocwHeight_of`, `FreeGroup.ocwHeight_comm`, `FreeGroup.ocwHeight_eq_zero_of_not_isOuterCommutator`, `FreeGroup.ocwHeight_nilpotentWord`, `FreeGroup.ocwHeight_solvableWord`.
- **Height separation witness**: `FreeGroup.ocwHeight_witness`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Neumann 1967](https://doi.org/10.1007/978-3-642-88599-0), *Varieties of Groups*; [Wilson 1974](https://doi.org/10.4153/cjm-1974-058-1), *On Outer-Commutator Words*; [Fernández-Alcober & Morigi 2010](https://doi.org/10.1112/jlms/jdq047), *Outer commutator words are uniformly concise*


### Closed Verbal Subgroups, Strong Conciseness, and Profinite Structure Criteria

`PaperLib.GroupTheory.VerbalConciseness.Profinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/VerbalConciseness/Profinite.lean) · 42 public theorems · 6 definitions · 1,294 lines

This module develops the foundational theory of closed verbal subgroups and strong conciseness in profinite groups (`[DeKlSh20]`):

1. **Closed verbal subgroups and strong conciseness**: `ProfiniteGrp.closedVerbalSubgroup G w` (the topological closure of `Group.verbalSubgroup G {w}`), normality, coincidence with the abstract verbal subgroup when finite in a `T1` topological group, functoriality under continuous and compact-to-Hausdorff surjective homomorphisms, and the predicates `ProfiniteGrp.IsStronglyConciseIn` and `ProfiniteGrp.IsStronglyConcise` (boundedness of `closedVerbalSubgroup G w` whenever `w` takes strictly fewer than `𝔠 = 2 ^ ℵ₀` values), together with their implication to `Group.IsConciseIn`.
2. **Continuum conjugacy-class dichotomy (`[DeKlSh20, Lemma 2.2]`)**: In any profinite group `G`, every closed subgroup `H` that is not open satisfies `𝔠 ≤ #(G ⧸ H)` (`ProfiniteGrp.continuum_le_quotient_of_closed_not_isOpen`), built via a strictly descending chain of open subgroups above `H` and Cantor-tree nested cosets. Passing to `H = Subgroup.centralizer {g}` yields that any conjugacy class of cardinality `< 𝔠` has open centralizer and is finite (`ProfiniteGrp.finite_conjugatesOf_of_card_lt_continuum`).
3. **Baire BFC theorem and strong conciseness of `[x, y]` (`[DeKlSh20]`)**: Via the Baire category theorem on compact Hausdorff spaces, any profinite group whose conjugacy classes are all finite has uniformly bounded conjugacy class sizes (`ProfiniteGrp.bounded_conjugatesOf_of_forall_finite_conjugatesOf`). Combined with B. H. Neumann's BFC theorem (`Group.finite_commutator_of_bounded_conjugatesOf`), this proves `ProfiniteGrp.finite_commutator_of_card_commutatorSet_lt_continuum` and strong conciseness of `FreeGroup.commutatorWord` (`ProfiniteGrp.isStronglyConcise_commutatorWord`).
4. **Prosoluble series, quotient reductions, open centers, and virtually abelian cores**: Characterization of prosolubility (`TauCeti.IsProC TauCeti.finiteGroupClassSolvable`), prosolubility of finite closed normal series with prosoluble factors, identity and commutativity descent from open normal quotients (including prosoluble groups with `G' ≤ (G'')^cl`), Schur finiteness of `_root_.commutator G` when `Subgroup.center G` is open, open normal abelian cores via `Subgroup.normalCore`, and `[Nontrivial]` positive and `< 𝔠`-sharpness witnesses.

**Main declarations**

- `ProfiniteGrp.closedVerbalSubgroup`, `ProfiniteGrp.closedVerbalSubgroup_def`, `ProfiniteGrp.isClosed_closedVerbalSubgroup`, `ProfiniteGrp.instNormalClosedVerbalSubgroup`, `ProfiniteGrp.verbalSubgroup_le_closedVerbalSubgroup`, `ProfiniteGrp.closedVerbalSubgroup_eq_of_isClosed`, `ProfiniteGrp.closedVerbalSubgroup_eq_of_finite`, `ProfiniteGrp.closedVerbalSubgroup_commutatorWord`, `ProfiniteGrp.closedVerbalSubgroup_eq_bot_iff_satisfiesIdentity`, `ProfiniteGrp.satisfiesIdentity_quotient_iff_closedVerbalSubgroup_le`, `ProfiniteGrp.map_closedVerbalSubgroup_le`, `ProfiniteGrp.map_closedVerbalSubgroup_of_surjective`, `ProfiniteGrp.IsStronglyConciseIn`, `ProfiniteGrp.isStronglyConciseIn_def`, `ProfiniteGrp.isStronglyConciseIn_iff`, `ProfiniteGrp.IsStronglyConciseIn.mono`, `ProfiniteGrp.IsStronglyConciseIn.finite_verbalSubgroup`, `ProfiniteGrp.IsStronglyConciseIn.isConciseIn`, `ProfiniteGrp.IsStronglyConcise`, `ProfiniteGrp.isStronglyConcise_def`, `ProfiniteGrp.isStronglyConcise_iff`, `ProfiniteGrp.IsStronglyConcise.finite_verbalSubgroup`, `ProfiniteGrp.IsStronglyConcise.isConciseIn`.
- `ProfiniteGrp.continuum_le_quotient_of_closed_not_isOpen`, `ProfiniteGrp.quotientCentralizerEquivConjugatesOf`, `ProfiniteGrp.quotientCentralizerEquivConjugatesOf_mk`, `ProfiniteGrp.card_quotient_centralizer_eq_card_conjugatesOf`, `ProfiniteGrp.isOpen_centralizer_of_card_conjugatesOf_lt_continuum`, `ProfiniteGrp.finite_conjugatesOf_of_card_lt_continuum`.
- `ProfiniteGrp.bounded_conjugatesOf_of_forall_finite_conjugatesOf`, `ProfiniteGrp.finite_commutator_of_card_commutatorSet_lt_continuum`, `ProfiniteGrp.isStronglyConcise_commutatorWord`.
- `ProfiniteGrp.isProSolvable_iff_forall_openNormalSubgroup`, `ProfiniteGrp.isProSolvable_of_finite_quotient_isSolvable`, `ProfiniteGrp.isProC_of_closedNormalSubgroup`, `ProfiniteGrp.isProSolvable_of_closed_normal_series`, `ProfiniteGrp.satisfiesIdentity_iff_forall_openNormalSubgroup_quotient`, `ProfiniteGrp.isMulCommutative_of_forall_openNormalSubgroup_quotient`, `ProfiniteGrp.isMulCommutative_of_commutator_le_topologicalClosure_derivedTwo`, `ProfiniteGrp.instNormalTopologicalClosureDerivedSeries`, `ProfiniteGrp.isMetabelian_quotient_topologicalClosure_derivedTwo`, `ProfiniteGrp.finite_commutator_of_isOpen_center`, `ProfiniteGrp.exists_openNormalSubgroup_isMulCommutative_of_isOpen`, `ProfiniteGrp.exists_openNormalSubgroup_isMulCommutative_of_isVirtuallyAbelian`.
- `ProfiniteGrp.zmodTwo_proSolvable_commutator_witness`, `ProfiniteGrp.dihedralThree_prod_cantor_proSolvable_openCenter_witness`, `ProfiniteGrp.cantor_bot_quotient_continuum_sharpness_witness`, `ProfiniteGrp.pi_dihedralThree_lt_continuum_sharpness_witness`.

**Sources**: [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Wilson 1998](https://doi.org/10.1093/oso/9780198500827.001.0001), *Profinite Groups*; [Segal 2009](https://openalex.org/W624974117), *Words: Notes on Verbal Width in Groups*; [Detomi, Klopsch & Shumyatsky 2020](https://doi.org/10.1112/jlms.12342), *Strong conciseness in profinite groups*; [Neumann 1954](https://doi.org/10.1112/jlms/s1-29.2.236), *Groups Covered By Permutable Subsets*; [Schur 1907](https://doi.org/10.1515/crll.1907.132.85), *Untersuchungen über die Darstellung der endlichen Gruppen durch gebrochene lineare Substitutionen*


