# Thompson

Area `PaperLib.GroupTheory.Thompson` of DeepMind's PaperLib: 14 modules, 781 public theorems, 151 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArityCantorCoding` | 44 | $n$-Adic Cantor Coding and Subdivisions of $[0, 1]$ and $S^1$ |
| `ArityCircle` | 40 | Finite-Order Elements, Cyclic Rotations, and Non-Embeddability of $T_2$ into $T_n$ |
| `ArityGenerators` | 50 | Right-Spine Invariants, Graft-Leaves Invariance, and Canonical Generators of $F_n \le T_n$ |
| `ArityLeaf` | 110 | Ordered Leaf Addresses, Cantor Partitions, and Right-Vine Trees for `ArityTree` |
| `ArityNormalForm` | 15 | Right-Shift Homomorphism, Positive Normal Forms, and Finite Generation of $F_n$ |
| `ArityPiecewiseLinear` | 11 | Piecewise-Linear Realizations of $F_n$ and $T_n$ on $[0, 1]$ and $S^1$ |
| `ArityPrefixSubst` | 62 | Generalized Prefix-Substitution Homeomorphisms and Thompson's Groups $F_n \le T_n \le V_n$ |
| `ArityReduction` | 60 | Reduced Tree Pairs, Minimal Caret Count, and Caret-Replacement Embeddings |
| `ArityRefinement` | 60 | Leaf Grafting, Caret Splitting, Refinement, and Cone Partitions for `ArityTree` |
| `ArityWordMetric` | 13 | Cyclic Pumping Relations, `pcq` Factorization, and Word Metrics in $T_n$ |
| `BinaryTree` | 117 | Binary Addresses, Cantor Cones, and Planar Binary Trees |
| `PrefixSubst` | 89 | Prefix-Substitution Homeomorphisms and Thompson's Groups $F \le T \le V$ |
| `Support` | 54 | Clopen Support and Finite-Order Tree Permutations of $V$ |
| `Swaps` | 56 | Cone Swaps, Associative Rotations, and Swap Generation of $V$ |

### $n$-Adic Cantor Coding and Subdivisions of $[0, 1]$ and $S^1$

`PaperLib.GroupTheory.Thompson.ArityCantorCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Thompson/ArityCantorCoding.lean) · 44 public theorems · 9 definitions · 1,054 lines

This module constructs the canonical $n$-adic Cantor quotient maps onto `unitInterval` ($[0, 1]$) and `UnitAddCircle` ($S^1 = \mathbb{R} / \mathbb{Z}$) for every integer branching arity $n \ge 2$, establishes continuity, surjectivity, quotient-map properties, and lexicographic monotonicity, and identifies $n$-ary trees `ArityTree (Fin n)` with finite $n$-adic subdivisions `ThompsonGroupVn.IsNAdicSubdiv` of $[0, 1]$.

**Public declarations** (extracted from source; the module docstring lists none)

`cantorToUnitReal`, `cantorToUnitReal_def`, `summable_cantorToUnitReal`, `cantorToUnitReal_nonneg`, `cantorToUnitReal_le_one`, `cantorToUnit`, `coe_cantorToUnit`, `cantorToCircle`, `cantorToCircle_apply`, `adicLower`, `adicLower_def`, `adicUpper`, `adicUpper_def`, `adicLower_nil`, `adicUpper_nil`, `adicLower_nonneg`, `adicLower_cons`, `adicUpper_cons`, `adicLower_append`, `adicUpper_append`, `adicLower_lt_adicUpper`, `adicUpper_le_one`, `adicLower_lt_one`, `cantorToUnitReal_prependWord`, `cantorToUnitReal_mem_Icc_of_mem_wordCylinder`, `continuous_cantorToUnitReal`, `continuous_cantorToUnit`, `continuous_cantorToCircle`, `monotone_cantorToUnitReal_toLex`, `cantorToUnitReal_zero`, `cantorToUnitReal_const_max`, `surjective_cantorToUnit`, `surjective_cantorToCircle`, `isQuotientMap_cantorToUnit`, `isQuotientMap_cantorToCircle`, `cantorToUnitReal_eq_zero_iff`, `cantorToUnitReal_eq_one_iff`, `eq_of_cantorToUnitReal_eq_of_frequently_ne_zero`, `adicLower_eq_iff_of_length_eq`, `IsNAdicSubdiv` …

**Sources**: [Brown 1987](https://doi.org/10.1016/0022-4049(87)90015-6), *Finiteness properties of groups*; [Brin & Guzmán 1998](https://doi.org/10.1006/jabr.1997.7315), *Automorphisms of Generalized Thompson Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Finite-Order Elements, Cyclic Rotations, and Non-Embeddability of $T_2$ into $T_n$

`PaperLib.GroupTheory.Thompson.ArityCircle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Thompson/ArityCircle.lean) · 40 public theorems · 7 definitions · 665 lines

This module develops the torsion and finite-order theory for the generalized Thompson groups $F_n \le T_n \le V_n$ acting on the $n$-ary Cantor space `ℕ → ι` over a finite linearly ordered discrete alphabet `ι`:

1. **Tree-permutation monoid embedding and cyclic shifts** (`ThompsonGroupVn.treePerm`, `ThompsonGroupVn.cyclicPerm`): the monoid homomorphism `Equiv.Perm (Fin T.numLeaves) →* ThompsonGroupVn ι`, injectivity and `orderOf` preservation for nontrivial `ι`, membership criteria in `thompsonTn ι` and `thompsonFn ι`, and cyclic shifts `cyclicPerm` with explicit powers, order, and divisibility `orderOf σ ∣ m` for `ThompsonGroupV.IsCyclicEquiv σ`.
2. **Characterization of finite-order elements in $V_n$, $T_n$, and $F_n$** (`ThompsonGroupVn.isOfFinOrder_iff_exists_treePerm`, `ThompsonGroupVn.isOfFinOrder_iff_exists_sameTreePair_of_mem_thompsonTn`, `ThompsonGroupVn.eq_one_of_mem_thompsonFn_of_isOfFinOrder`, `ThompsonGroupVn.orderOf_dvd_numLeaves_of_mem_thompsonTn`, `ThompsonGroupVn.orderOf_dvd_numInternal_mul_sub_add_one`): every finite-order element of `ThompsonGroupVn ι` (for `2 ≤ Fintype.card ι`) is realized as `treePerm T σ` on an invariant tree partition `T : ArityTree ι`, forcing `thompsonFn ι` to be torsion-free and constraining torsion orders in `thompsonTn ι` to divide `l * (Fintype.card ι - 1) + 1`.
3. **Canonical right-vine cyclic families and non-embeddability $T_2 \not\hookrightarrow T_n$** (`ThompsonGroupVn.allRightCyclic`, `ThompsonGroupVn.allRightCyclicLeft`, `ThompsonGroupVn.no_injective_hom_thompsonTn_finTwo_of_three_le_card`, `ThompsonGroupVn.no_injective_hom_thompsonTn_finTwo`, `ThompsonGroupVn.no_injective_hom_thompsonT`): right- and left-shift cyclic elements of exact order `k * (Fintype.card ι - 1) + 1`, proving that no injective homomorphism exists from `thompsonTn (Fin 2)` (or `ThompsonGroupV.thompsonT`) into `thompsonTn ι` when `3 ≤ Fintype.card ι`.

**Public declarations** (extracted from source; the module docstring lists none)

`treePerm`, `treePerm_def`, `treePerm_apply`, `treePerm_smul_prependWord`, `isOfFinOrder_treePerm`, `treePerm_injective`, `treePerm_inj`, `orderOf_treePerm`, `treePerm_mem_thompsonTn_iff`, `treePerm_mem_thompsonFn_iff`, `cyclicPerm`, `cyclicPerm_def`, `cyclicPerm_apply`, `cyclicPerm_symm_apply`, `cyclicPerm_inv_apply`, `cyclicPerm_pow_apply`, `orderOf_cyclicPerm`, `isCyclicEquiv_cyclicPerm`, `isCyclicEquiv_iff_exists_pow_cyclicPerm`, `orderOf_dvd_of_isCyclicEquiv`, `isOfFinOrder_iff_exists_treePerm`, `isOfFinOrder_iff_exists_sameTreePair_of_mem_thompsonTn`, `eq_one_of_mem_thompsonFn_of_isOfFinOrder`, `exists_treePerm_orderOf_dvd_numLeaves_of_mem_thompsonTn`, `orderOf_dvd_numLeaves_of_mem_thompsonTn`, `orderOf_dvd_numInternal_mul_sub_add_one_of_mem`, `orderOf_dvd_numInternal_mul_sub_add_one`, `allRightCyclic`, `allRightCyclic_def`, `allRightCyclic_coe`, `allRightCyclicLeft`, `allRightCyclicLeft_def`, `allRightCyclicLeft_coe`, `allRightCyclicLeft_eq_inv`, `isOfFinOrder_allRightCyclic`, `isOfFinOrder_allRightCyclicLeft`, `orderOf_allRightCyclic`, `orderOf_allRightCyclicLeft`, `no_injective_hom_thompsonTn_finTwo_of_three_le_card`, `no_injective_hom_thompsonTn_finTwo` …

**Sources**: [Brown 1987](https://doi.org/10.1016/0022-4049(87)90015-6), *Finiteness properties of groups*; [Brin & Guzmán 1998](https://doi.org/10.1006/jabr.1997.7315), *Automorphisms of Generalized Thompson Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Right-Spine Invariants, Graft-Leaves Invariance, and Canonical Generators of $F_n \le T_n$

`PaperLib.GroupTheory.Thompson.ArityGenerators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Thompson/ArityGenerators.lean) · 50 public theorems · 11 definitions · 905 lines

Right-spine measurements, right-wrapping, split commutativity, graft-leaves invariance, and the canonical infinite and finite generating sets of generalized Thompson groups $F_n \le T_n \le V_n$ over a finite linearly ordered discrete alphabet `ι` with `2 ≤ Fintype.card ι`:

1. **Right-spine measurements, right-wrapping, and split commutativity**: `ArityTree.wrapRight`, `ArityTree.rightSpineLen`, `ArityTree.offRightSpineCarets`, `ArityTree.allRightTree_splitLeaf_last`, `ArityTree.splitLeaf_splitLeaf_of_lt`, `ArityTree.graftLeavesSigmaEquiv`.
2. **Canonical generators and generating sets**: `ThompsonGroupVn.graftLeavesEquiv`, `ThompsonGroupVn.mkTreePair_graftLeaves`, `ThompsonGroupVn.xGen`, `ThompsonGroupVn.cGen`, `ThompsonGroupVn.finiteGenSetFn`, `ThompsonGroupVn.infGenSetFn`, `ThompsonGroupVn.finiteGenSetTn`, `ThompsonGroupVn.infGenSetTn`.

**Public declarations** (extracted from source; the module docstring lists none)

`wrapRight`, `wrapRight_def`, `wrapRight_allRightTree`, `numInternal_wrapRight`, `numLeaves_wrapRight`, `wrapRight_splitLeaf`, `rightSpineLen`, `rightSpineLen_def`, `rightSpineLen_leaf`, `rightSpineLen_node`, `rightSpineLen_wrapRight`, `rightSpineLen_allRightTree`, `rightSpineLen_le_numInternal`, `offRightSpineCarets`, `offRightSpineCarets_def`, `offRightSpineCarets_wrapRight`, `offRightSpineCarets_allRightTree`, `offRightSpineCarets_eq_zero_iff`, `allRightTree_splitLeaf_last`, `numLeaves_splitLeaf_allRightTree`, `lt_numLeaves_allRightTree_div`, `numLeaves_eq_numLeaves_allRightTree`, `splitLeaf_splitLeaf_of_lt`, `graftLeavesSigmaEquiv`, `graftLeavesSigmaEquiv_def`, `leafAddr_graftLeavesSigmaEquiv_symm`, `graftLeavesEquiv`, `graftLeavesEquiv_def`, `mkTreePair_graftLeaves`, `xGen`, `xGen_def`, `coe_xGen`, `xGen_eq_mkTreePair_of_lt`, `isReducedTreePair_xGen`, `numCarets_xGen`, `xGen_ne_one`, `xGen_mul_xGen_of_lt`, `xGen_conj`, `xGen_pow_conj`, `xGen_pow_nat_conj` …

**Sources**: [Brown 1987](https://doi.org/10.1016/0022-4049(87)90015-6), *Finiteness properties of groups*; [Burillo, Cleary & Stein 2000](https://doi.org/10.1090/s0002-9947-00-02650-7), *Metrics and embeddings of generalizations of Thompson's group F*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Ordered Leaf Addresses, Cantor Partitions, and Right-Vine Trees for `ArityTree`

`PaperLib.GroupTheory.Thompson.ArityLeaf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Thompson/ArityLeaf.lean) · 110 public theorems · 12 definitions · 1,067 lines

This module develops the ordered leaf-address theory and Cantor-space dictionary for uniform `ι`-ary rooted trees `ArityTree ι` over a finite linearly ordered branching alphabet `ι`:

1. **Canonical ordered alphabet** (`ArityTree.orderedAlphabet`): strictly increasing list of `ι` with `Bool` and `Fin n` specializations.
2. **Prefix-incomparability and horizontal order** (`ArityTree.AddrIncomparable`, `ArityTree.AddrLt`): cylinder disjointness, strict horizontal partial order, trichotomy, `List.Lex` / `Pi.Lex` characterizations, and `Bool` bridges to `PiNat`.
3. **Ordered leaf addresses and child-leaf decomposition** (`ArityTree.leaves`, `ArityTree.nodeLeafEquiv`, `ArityTree.leafAddr`, `ArityTree.minBranch`, `ArityTree.maxBranch`): left-to-right leaf enumeration, order-preserving child-leaf decomposition, strict monotonicity of `leafAddr`, and extreme leaf endpoints.
4. **Cantor-space decomposition** (`ArityTree.leafIdx`, `ArityTree.leafTail`): unique clopen cone partition of `ℕ → ι` indexed by `Fin t.numLeaves`, reassembly, and continuity.
5. **Right-vine trees and `BinaryTree Unit` bridges** (`ArityTree.allRightTree`, `ArityTree.leaves_boolEquivBinaryTree`, `ArityTree.leafAddr_boolEquivBinaryTree`).

**Public declarations** (extracted from source; the module docstring lists none)

`orderedAlphabet`, `orderedAlphabet_def`, `length_orderedAlphabet`, `nodup_orderedAlphabet`, `pairwise_orderedAlphabet`, `mem_orderedAlphabet`, `orderedAlphabet_bool`, `orderedAlphabet_fin`, `AddrIncomparable`, `addrIncomparable_def`, `addrIncomparable_iff`, `AddrIncomparable.symm`, `addrIncomparable_comm`, `not_addrIncomparable_self`, `AddrIncomparable.ne`, `addrIncomparable_append_left`, `addrIncomparable_append_of_addrIncomparable`, `addrIncomparable_cons_cons_of_ne`, `disjoint_wordCylinder_iff_addrIncomparable`, `AddrLt`, `addrLt_def`, `addrLt_iff`, `addrLt_cons_cons_of_lt`, `addrLt_append_left`, `addrLt_append_of_addrLt`, `AddrLt.addrIncomparable`, `AddrLt.irrefl`, `AddrLt.ne`, `AddrLt.asymm`, `AddrLt.trans`, `addrIncomparable_iff_addrLt_or_addrLt`, `AddrLt.lex`, `addrLt_iff_lex_of_addrIncomparable`, `addrLt_iff_addrIncomparable_and_lex`, `addrLt_iff_forall_mem_wordCylinder_piLex`, `addrLt_iff_forall_mem_wordCylinder_toLex_lt`, `addrIncomparable_bool_iff`, `addrLt_bool_iff`, `leaves`, `leaves_def` …

**Sources**: [Brown 1987](https://doi.org/10.1016/0022-4049(87)90015-6), *Finiteness properties of groups*; [Brin & Guzmán 1998](https://doi.org/10.1006/jabr.1997.7315), *Automorphisms of Generalized Thompson Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Right-Shift Homomorphism, Positive Normal Forms, and Finite Generation of $F_n$

`PaperLib.GroupTheory.Thompson.ArityNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Thompson/ArityNormalForm.lean) · 15 public theorems · 7 definitions · 883 lines

Right-shift endomorphism, positive normal form for right-vine reduction, finite generation of $F_n$, and linear word-metric bounds on $F_n$ over a finite linearly ordered discrete alphabet `ι` with `2 ≤ Fintype.card ι`:

1. **Right-shift homomorphism**: `ThompsonGroupVn.wrapRightEquiv`, `ThompsonGroupVn.shiftRightHomVn`, `ThompsonGroupVn.shiftRightHom`, `ThompsonGroupVn.shiftRightHom_xGen`.
2. **Positive normal form and finite generation of $F_n$**: `ThompsonGroupVn.toAllRight`, `ThompsonGroupVn.exists_posNormalForm_to_allRight`, `ThompsonGroupVn.closure_finiteGenSetFn_eq_top`, `ThompsonGroupVn.closure_infGenSetFn_eq_top`.
3. **Word-length bounds in $F_n$**: `ThompsonGroupVn.wordLength_finiteGenSetFn_prod_le`, `ThompsonGroupVn.wordLength_finiteGenSetFn_to_allRight_le`, `ThompsonGroupVn.wordLength_finiteGenSetFn_le_six_mul_numCarets`, `ThompsonGroupVn.numCarets_le_three_mul_wordLength_finiteGenSetFn`.

**Public declarations** (extracted from source; the module docstring lists none)

`wrapRightEquiv`, `wrapRightEquiv_def`, `shiftRightHomVn`, `shiftRightHomVn_def`, `shiftRightHomVn_mkTreePair`, `shiftRightHomVn_mem_thompsonFn`, `shiftRightHom`, `shiftRightHom_def`, `coe_shiftRightHom`, `shiftRightHom_xGen`, `toAllRight`, `toAllRight_def`, `exists_posNormalForm_to_allRight`, `closure_finiteGenSetFn_eq_top`, `closure_infGenSetFn_eq_top`, `wordLength_finiteGenSetFn_prod_le`, `wordLength_finiteGenSetFn_to_allRight_le`, `wordLength_finiteGenSetFn_le_six_mul_numCarets`, `numCarets_le_three_mul_wordLength_finiteGenSetFn`

**Sources**: [Brown 1987](https://doi.org/10.1016/0022-4049(87)90015-6), *Finiteness properties of groups*; [Burillo, Cleary & Stein 2000](https://doi.org/10.1090/s0002-9947-00-02650-7), *Metrics and embeddings of generalizations of Thompson's group F*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Piecewise-Linear Realizations of $F_n$ and $T_n$ on $[0, 1]$ and $S^1$

`PaperLib.GroupTheory.Thompson.ArityPiecewiseLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Thompson/ArityPiecewiseLinear.lean) · 11 public theorems · 12 definitions · 926 lines

This module defines $n$-adic piecewise-linear homeomorphisms of `unitInterval` ($[0, 1]$) and `UnitAddCircle` ($S^1 = \mathbb{R} / \mathbb{Z}$) for every integer branching arity $n \ge 2$, proves that endpoint compatibility on $S^1$ forces piecewise-linear interval permutations to be cyclic shifts, constructs canonical group homomorphisms `intervalHomeomorph` and `circleHomeomorph` from `ThompsonGroupVn.thompsonFn (Fin n)` and `ThompsonGroupVn.thompsonTn (Fin n)`, and establishes group isomorphisms onto `ThompsonGroupVn.thompsonFnIntervalSubgroup` and `ThompsonGroupVn.thompsonTnCircleSubgroup`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsNAdicPLInterval`, `isNAdicPLInterval_def`, `IsNAdicPLCircle`, `isNAdicPLCircle_def`, `isCyclicEquiv_of_isNAdicPLCircle`, `intervalHomeomorph`, `intervalHomeomorph_cantorToUnit`, `circleHomeomorph`, `circleHomeomorph_cantorToCircle`, `intervalHomeomorph_injective`, `circleHomeomorph_injective`, `mem_range_intervalHomeomorph_iff`, `mem_range_circleHomeomorph_iff`, `thompsonFnIntervalSubgroup`, `mem_thompsonFnIntervalSubgroup_iff`, `thompsonFnEquivIntervalSubgroup`, `thompsonTnCircleSubgroup`, `mem_thompsonTnCircleSubgroup_iff`, `thompsonTnEquivCircleSubgroup`

**Sources**: [Brown 1987](https://doi.org/10.1016/0022-4049(87)90015-6), *Finiteness properties of groups*; [Brin & Guzmán 1998](https://doi.org/10.1006/jabr.1997.7315), *Automorphisms of Generalized Thompson Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Generalized Prefix-Substitution Homeomorphisms and Thompson's Groups $F_n \le T_n \le V_n$

`PaperLib.GroupTheory.Thompson.ArityPrefixSubst` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Thompson/ArityPrefixSubst.lean) · 62 public theorems · 15 definitions · 1,353 lines

This module constructs generalized prefix-substitution (tree-pair) homeomorphisms of the $n$-ary Cantor space `ℕ → ι` over an arbitrary finite linearly ordered branching alphabet `ι`, proves invariance of induced homeomorphisms, cyclic adjacency break counts (`ThompsonGroupV.cyclicBreakCountEquiv`), and order equivalences (`ThompsonGroupV.IsOrderEquiv`) under simultaneous caret splits and general tree refinements, defines the generalized Thompson groups $F_n \le T_n \le V_n$ inside `(ℕ → ι) ≃ₜ (ℕ → ι)`, establishes alphabet-isomorphism transport and the $n = 2$ identifications with `ThompsonGroupV`, `ThompsonGroupV.thompsonT`, and `ThompsonGroupV.thompsonF`, and proves strictness $F_n < T_n < V_n$ for every nontrivial alphabet (`2 ≤ Fintype.card ι`).

**Public declarations** (extracted from source; the module docstring lists none)

`treePairHomeomorph`, `treePairHomeomorph_def`, `treePairHomeomorph_apply`, `treePairHomeomorph_prependWord`, `image_treePairHomeomorph_wordCylinder`, `symm_treePairHomeomorph`, `inv_treePairHomeomorph`, `preimage_treePairHomeomorph_wordCylinder`, `treePairHomeomorph_refl`, `treePairHomeomorph_mul_same`, `leafAddr_eq_of_treePairHomeomorph_eq`, `range_eq_of_treePairHomeomorph_eq`, `treePairHomeomorph_eq_iff_same_domain`, `treePairHomeomorph_injective_right`, `treePairHomeomorph_inj_right`, `splitLeafEquiv`, `treePairHomeomorph_splitLeaf`, `cyclicBreakCountEquiv_splitLeafEquiv`, `isCyclicEquiv_splitLeafEquiv_iff`, `isOrderEquiv_splitLeafEquiv_iff`, `exists_refinement_treePair`, `cyclicBreakCountEquiv_eq_of_treePairHomeomorph_eq`, `isCyclicEquiv_iff_of_treePairHomeomorph_eq`, `isOrderEquiv_iff_of_treePairHomeomorph_eq`, `thompsonVnSubgroup`, `ThompsonGroupVn`, `mem_thompsonVnSubgroup_iff`, `treePairHomeomorph_mem_thompsonVnSubgroup`, `mem_thompsonVnSubgroup_iff_exists_cone_partition`, `mkTreePair`, `coe_mkTreePair`, `smul_def`, `mkTreePair_smul_prependWord`, `mkTreePair_refl`, `mkTreePair_inv`, `mkTreePair_mul_same`, `mkTreePair_splitLeaf`, `exists_mkTreePair`, `mkTreePair_eq_iff_same_domain`, `mkTreePair_inj_right` …

**Sources**: [Brown 1987](https://doi.org/10.1016/0022-4049(87)90015-6), *Finiteness properties of groups*; [Brin & Guzmán 1998](https://doi.org/10.1006/jabr.1997.7315), *Automorphisms of Generalized Thompson Groups*; [Brin 2004](https://doi.org/10.1007/s10711-004-8122-9), *Higher Dimensional Thompson Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Reduced Tree Pairs, Minimal Caret Count, and Caret-Replacement Embeddings

`PaperLib.GroupTheory.Thompson.ArityReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Thompson/ArityReduction.lean) · 60 public theorems · 14 definitions · 1,376 lines

This module develops reduced tree-pair representatives, the minimal caret-count norm `numCarets`, and caret-replacement embeddings `caretEmbed` for $F_n \le T_n \le V_n$ over finite linearly ordered discrete alphabets:

1. **Reduced tree pairs and cone-affineness** (`IsConeAffine`, `InAffineSet`, `IsReducedTreePair`).
2. **Minimal caret count** (`numCarets`): zero characterization, inversion, and subadditivity.
3. **Caret replacement** (`ArityTree.replaceLeafEquiv`, `ArityTree.replaceCarets`, `ArityTree.replaceWord`).
4. **Graft invariance, embeddings, and right-vine lower bounds** (`ArityTree.graftAtLeafSumEquiv`, `graftAtLeafEquiv`, `mkTreePair_graftAtLeaf`, `caretEmbed`, `caretEmbed_thompsonTn`, `caretEmbed_thompsonFn`, `numCarets_caretEmbed_le`, `not_inAffineSet_replaceWord_caretEmbed_allRightTree`, `numCarets_le_numCarets_caretEmbed_allRightTree`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsConeAffine`, `isConeAffine_def`, `isConeAffine_iff`, `InAffineSet`, `inAffineSet_def`, `inAffineSet_iff`, `InAffineSet.append`, `IsReducedTreePair`, `isReducedTreePair_def`, `isReducedTreePair_iff`, `isReducedTreePair_leaf`, `IsReducedTreePair.symm`, `isReducedTreePair_iff_not_isInternalPath_inAffineSet`, `exists_reducedTreePair_le`, `exists_reducedTreePair`, `IsReducedTreePair.isRefinement_left`, `IsReducedTreePair.isRefinement_right`, `unique_reducedTreePair`, `numCarets`, `numCarets_def`, `numCarets_eq_of_isReduced`, `numCarets_le_of_mkTreePair`, `numCarets_one`, `numCarets_eq_zero_iff`, `numCarets_inv`, `numCarets_mul_le`, `replaceLeafEquiv`, `replaceLeafEquiv_def`, `replaceCarets`, `replaceCarets_def`, `replaceCarets_leaf`, `replaceCarets_node`, `replaceWord`, `replaceWord_def`, `replaceWord_nil`, `replaceWord_cons`, `replaceWord_append`, `numLeaves_replaceCarets`, `numInternal_replaceCarets`, `leaves_replaceCarets` …

**Sources**: [Burillo, Cleary & Stein 2000](https://doi.org/10.1090/s0002-9947-00-02650-7), *Metrics and embeddings of generalizations of Thompson's group F*; [Brown 1987](https://doi.org/10.1016/0022-4049(87)90015-6), *Finiteness properties of groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Leaf Grafting, Caret Splitting, Refinement, and Cone Partitions for `ArityTree`

`PaperLib.GroupTheory.Thompson.ArityRefinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Thompson/ArityRefinement.lean) · 60 public theorems · 9 definitions · 955 lines

This module develops grafting, single-leaf caret splitting, tree refinement, least common refinements, and Cantor cone-partition reconstruction for uniform `ι`-ary rooted trees `ArityTree ι` over a finite linearly ordered branching alphabet `ι`:

1. **Leaf grafting (`ArityTree.graftAtLeaf`, `ArityTree.graftLeaves`)**: single-leaf subtree replacement and simultaneous multi-leaf grafting, internal/leaf counts, and ordered leaf-address formulas.
2. **Single-leaf caret splitting (`ArityTree.splitLeaf`, `ArityTree.splitLeafSumEquiv`)**: expansion of a leaf into `corolla ι`, count and leaf-address formulas, and the canonical index decomposition equivalence `Fin (t.splitLeaf i).numLeaves ≃ {k : Fin t.numLeaves // k ≠ i} ⊕ ι`.
3. **Tree refinement and common refinement (`ArityTree.IsRefinement`, `ArityTree.SplitStar`, `ArityTree.supTree`)**: prefix characterization, internal-path inclusion characterization, equivalence of `IsRefinement` and finite split chains `SplitStar`, and the join-semilattice operation `supTree`.
4. **Antichain completion and cone-partition reconstruction (`ArityTree.exists_tree_of_pairwise_addrIncomparable`, `ArityTree.exists_unique_tree_of_cone_partition`)**: unique `ArityTree ι` determined by a finite clopen word-cylinder partition of `ℕ → ι`, plus `Bool` bridges to `BinaryTree Unit`.

**Public declarations** (extracted from source; the module docstring lists none)

`graftAtLeaf`, `graftAtLeaf_def`, `graftAtLeaf_leaf`, `graftAtLeaf_node_symm`, `graftAtLeaf_leaf_right`, `numInternal_graftAtLeaf`, `numLeaves_graftAtLeaf_add_one`, `numLeaves_graftAtLeaf`, `numLeaves_graftAtLeaf_eq_add`, `leaves_graftAtLeaf`, `graftLeaves`, `graftLeaves_def`, `graftLeaves_leaf`, `graftLeaves_node`, `graftLeaves_const_leaf`, `numInternal_graftLeaves`, `numLeaves_graftLeaves`, `leaves_graftLeaves`, `branchOrderEquiv`, `branchOrderEquiv_symm_apply`, `splitLeaf`, `splitLeaf_def`, `numInternal_splitLeaf`, `numLeaves_splitLeaf`, `leaves_corolla`, `leaves_splitLeaf`, `leafAddr_splitLeaf_of_lt`, `leafAddr_splitLeaf_mid`, `leafAddr_splitLeaf_of_gt`, `splitLeafSumEquiv`, `leafAddr_splitLeafSumEquiv_symm_inl`, `leafAddr_splitLeafSumEquiv_symm_inr`, `IsRefinement`, `isRefinement_def`, `isRefinement_iff`, `IsRefinement.refl`, `IsRefinement.trans`, `isRefinement_leaf_left`, `isRefinement_leaf_right_iff`, `isRefinement_graftAtLeaf` …

**Sources**: [Brown 1987](https://doi.org/10.1016/0022-4049(87)90015-6), *Finiteness properties of groups*; [Burillo, Cleary & Stein 2000](https://doi.org/10.1090/s0002-9947-00-02650-7), *Metrics and embeddings of generalizations of Thompson's group F*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Cyclic Pumping Relations, `pcq` Factorization, and Word Metrics in $T_n$

`PaperLib.GroupTheory.Thompson.ArityWordMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Thompson/ArityWordMetric.lean) · 13 public theorems · 1 definitions · 710 lines

Right-vine cyclic pumping relations, `pcq` normal-form decompositions, finite generation of $T_n$, linear word-metric bounds in $T_n$, and undistorted / quasi-isometric embeddings of $F_n$ and right-vine caret-replacement subgroups into $T_m$ over a finite linearly ordered discrete alphabet `ι` with `2 ≤ Fintype.card ι`:

1. **Cyclic pumping and `pcq` factorization**: `ThompsonGroupVn.xGen_mul_cGen_pow`, `ThompsonGroupVn.cGen_pow_inv_eq`, `ThompsonGroupVn.exists_pcq_factorization`, `ThompsonGroupVn.closure_finiteGenSetTn_eq_top`, `ThompsonGroupVn.closure_infGenSetTn_eq_top`.
2. **Word-length estimates in $T_n$**: `ThompsonGroupVn.wordLength_finiteGenSetTn_cGen_pow_lt`, `ThompsonGroupVn.numCarets_le_three_mul_wordLength_finiteGenSetTn`, `ThompsonGroupVn.wordLength_finiteGenSetTn_le_nine_mul_numCarets_add`, `ThompsonGroupVn.wordLength_finiteGenSetTn_le_paper`.
3. **Undistorted and quasi-isometric embeddings**: `ThompsonGroupVn.wordLength_finiteGenSetTn_le_finiteGenSetFn`, `ThompsonGroupVn.wordLength_finiteGenSetFn_le_eighteen_mul_finiteGenSetTn`, `ThompsonGroupVn.isQuasiIsometricEmbedding_inclusion_thompsonFn_thompsonTn`, `ThompsonGroupVn.isQuasiIsometricEmbedding_caretEmbed_thompsonTn_allRightTree`.

**Public declarations** (extracted from source; the module docstring lists none)

`xGen_mul_cGen_pow`, `cGen_pow_inv_eq`, `exists_pcq_factorization`, `closure_finiteGenSetTn_eq_top`, `closure_infGenSetTn_eq_top`, `wordLength_finiteGenSetTn_cGen_pow_lt`, `numCarets_le_three_mul_wordLength_finiteGenSetTn`, `wordLength_finiteGenSetTn_le_nine_mul_numCarets_add`, `wordLength_finiteGenSetTn_le_paper`, `wordLength_finiteGenSetTn_le_finiteGenSetFn`, `wordLength_finiteGenSetFn_le_eighteen_mul_finiteGenSetTn`, `isQuasiIsometricEmbedding_inclusion_thompsonFn_thompsonTn`, `isQuasiIsometricEmbedding_caretEmbed_thompsonTn_allRightTree`

**Sources**: [Burillo, Cleary & Stein 2000](https://doi.org/10.1090/s0002-9947-00-02650-7), *Metrics and embeddings of generalizations of Thompson's group F*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Binary Addresses, Cantor Cones, and Planar Binary Trees

`PaperLib.GroupTheory.Thompson.BinaryTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Thompson/BinaryTree.lean) · 117 public theorems · 11 definitions · 1,079 lines

This module develops the combinatorial and topological dictionary between finite binary addresses `List Bool`, clopen word cylinders (`PiNat.wordCylinder`) in Cantor space `ℕ → Bool`, and finite rooted planar binary trees (`BinaryTree Unit`) underlying Richard Thompson's groups $F \le T \le V$:

1. **Incomparability and strict horizontal order on binary addresses** (`PiNat.Incomparable`, `PiNat.AddrLt`): prefix-incomparability, equivalence with disjointness of Cantor cones, the strict partial order $u \prec v$ witnessing divergence $p \frown 0 \frown u'$ versus $p \frown 1 \frown v'$, trichotomy on incomparable pairs, agreement with `List.Lex (· < ·)` on incomparable words, and the conewise lexicographic characterization via `Pi.Lex` on `ℕ → Bool`.
2. **Ordered leaf addresses of planar binary trees** (`BinaryTree.leaves`, `BinaryTree.leafAddr`): left-to-right enumeration of leaf words of `t : BinaryTree Unit`, length agreement with `t.numLeaves`, nodup and pairwise `PiNat.AddrLt` monotonicity (`BinaryTree.addrLt_leafAddr_iff`), pairwise prefix-incomparability, and the constant-`false` / constant-`true` endpoints in the first and last leaf cones.
3. **Canonical Cantor-space decomposition along a tree** (`BinaryTree.leafIdx`, `BinaryTree.leafTail`): unique clopen cone partition of `ℕ → Bool` indexed by `Fin t.numLeaves`, reassembly `PiNat.prependWord (t.leafAddr (t.leafIdx x)) (t.leafTail x) = x`, and continuity.
4. **Leaf grafting, caret splitting, refinement, common refinement, and cone partitions** (`BinaryTree.graftAtLeaf`, `BinaryTree.splitLeaf`, `BinaryTree.IsRefinement`, `BinaryTree.SplitStar`, `BinaryTree.supTree`, `BinaryTree.exists_tree_of_pairwise_incomparable`, `BinaryTree.exists_unique_tree_of_cone_partition`): leaf-list and leaf-address formulas, equivalence of refinement with `SplitStar`, least upper bounds via `supTree`, antichain completion, and unique tree reconstruction from finite clopen cone partitions of Cantor space.

**Main declarations**

- `PiNat.Incomparable`, `PiNat.disjoint_wordCylinder_iff_incomparable`, `PiNat.AddrLt`, `PiNat.incomparable_iff_addrLt_or_addrLt`, `PiNat.addrLt_iff_lex_of_incomparable`, `PiNat.addrLt_iff_forall_mem_wordCylinder_piLex`, `PiNat.addrLt_iff_forall_mem_wordCylinder_toLex_lt`.
- `BinaryTree.leaves`, `BinaryTree.length_leaves`, `BinaryTree.nodup_leaves`, `BinaryTree.leafAddr`, `BinaryTree.leafAddr_injective`, `BinaryTree.incomparable_leafAddr_of_ne`, `BinaryTree.incomparable_of_mem_leaves`, `BinaryTree.addrLt_leafAddr_iff`, `BinaryTree.const_false_mem_wordCylinder_leafAddr_zero`, `BinaryTree.const_true_mem_wordCylinder_leafAddr_last`.
- `BinaryTree.leafIdx`, `BinaryTree.leafTail`, `BinaryTree.prependWord_leafAddr_leafTail`, `BinaryTree.mem_wordCylinder_leafAddr_iff`, `BinaryTree.leafIdx_prependWord`, `BinaryTree.leafTail_prependWord`, `BinaryTree.iUnion_wordCylinder_leafAddr`, `BinaryTree.pairwise_disjoint_wordCylinder_leafAddr`, `BinaryTree.isClopen_preimage_leafIdx`, `BinaryTree.continuous_leafIdx`, `BinaryTree.continuous_leafTail`.
- `BinaryTree.graftAtLeaf`, `BinaryTree.splitLeaf`, `BinaryTree.numLeaves_graftAtLeaf`, `BinaryTree.numLeaves_splitLeaf`, `BinaryTree.leaves_graftAtLeaf`, `BinaryTree.leaves_splitLeaf`, `BinaryTree.leafAddr_splitLeaf_of_lt`, `BinaryTree.leafAddr_splitLeaf_left`, `BinaryTree.leafAddr_splitLeaf_right`, `BinaryTree.leafAddr_splitLeaf_of_gt`.
- `BinaryTree.IsRefinement`, `BinaryTree.SplitStar`, `BinaryTree.isRefinement_iff_splitStar`, `BinaryTree.supTree`, `BinaryTree.supTree_minimal`, `BinaryTree.exists_tree_of_pairwise_incomparable`, `BinaryTree.exists_unique_tree_of_cone_partition`.

**Sources**: [Brown 1987](https://doi.org/10.1016/0022-4049(87)90015-6), *Finiteness properties of groups*; [Burillo, Cleary & Stein 2000](https://doi.org/10.1090/s0002-9947-00-02650-7), *Metrics and embeddings of generalizations of Thompson's group F*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Prefix-Substitution Homeomorphisms and Thompson's Groups $F \le T \le V$

`PaperLib.GroupTheory.Thompson.PrefixSubst` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Thompson/PrefixSubst.lean) · 89 public theorems · 19 definitions · 1,265 lines

This module constructs prefix-substitution (tree-pair) homeomorphisms of Cantor space `ℕ → Bool`, develops the combinatorics and spectral gap of cyclic adjacency breaks on leaf bijections, proves invariance under single-leaf caret splits and general tree refinements, and defines Richard Thompson's groups $F \le T \le V$ on Cantor space:

1. **Tree-pair homeomorphisms** (`ThompsonGroupV.treePairHomeomorph`): prefix substitution on leaf cones of `D, R : BinaryTree Unit`, continuity, explicit inverse, same-middle composition, and equal-domain uniqueness of range tree and leaf bijection.
2. **Cyclic shifts and cyclic adjacency breaks** (`ThompsonGroupV.IsCyclicEquiv`, `ThompsonGroupV.IsOrderEquiv`, `ThompsonGroupV.cyclicBreakCountEquiv`): zero-break characterization of cyclic shifts, inversion symmetry, invariance under cyclic shifts, and the spectral gap `cyclicBreakCountEquiv σ ∉ {1, 2}`.
3. **Caret-split lifting and confluence** (`ThompsonGroupV.splitLeafEquiv`, `ThompsonGroupV.exists_refinement_treePair`): invariance of induced homeomorphisms, cyclic break counts, and `IsOrderEquiv` under simultaneous caret splits and general refinements, yielding confluence via `BinaryTree.supTree`.
4. **Thompson's groups $V$, $T$, and $F$** (`thompsonVSubgroup`, `ThompsonGroupV`, `ThompsonGroupV.mkTreePair`, `ThompsonGroupV.cyclicBreakCount`, `ThompsonGroupV.thompsonT`, `ThompsonGroupV.thompsonF`): subgroup structure in `(ℕ → Bool) ≃ₜ (ℕ → Bool)`, cone-partition characterization of $V$, $T$-bi-invariance and spectral gap of `cyclicBreakCount`, lexicographic monotonicity characterization of $F$, and strictness / double-coset witnesses (`thompsonF < thompsonT`, `thompsonT < ⊤`, break counts $0, 3, 4$).

**Main declarations**

- `ThompsonGroupV.treePairHomeomorph`, `ThompsonGroupV.treePairHomeomorph_prependWord`, `ThompsonGroupV.image_treePairHomeomorph_wordCylinder`, `ThompsonGroupV.treePairHomeomorph_mul_same`, `ThompsonGroupV.range_eq_of_treePairHomeomorph_eq`, `ThompsonGroupV.treePairHomeomorph_eq_iff_same_domain`.
- `ThompsonGroupV.IsCyclicEquiv`, `ThompsonGroupV.IsOrderEquiv`, `ThompsonGroupV.cyclicBreakCountEquiv`, `ThompsonGroupV.cyclicBreakCountEquiv_eq_zero_iff`, `ThompsonGroupV.cyclicBreakCountEquiv_symm`, `ThompsonGroupV.cyclicBreakCountEquiv_trans_of_isCyclicEquiv_left`, `ThompsonGroupV.cyclicBreakCountEquiv_trans_of_isCyclicEquiv_right`, `ThompsonGroupV.cyclicBreakCountEquiv_ne_one`, `ThompsonGroupV.cyclicBreakCountEquiv_ne_two`, `ThompsonGroupV.not_isCyclicEquiv_iff_three_le_cyclicBreakCountEquiv`.
- `ThompsonGroupV.splitLeafEquiv`, `ThompsonGroupV.treePairHomeomorph_splitLeaf`, `ThompsonGroupV.cyclicBreakCountEquiv_splitLeafEquiv`, `ThompsonGroupV.isOrderEquiv_splitLeafEquiv_iff`, `ThompsonGroupV.exists_refinement_treePair`, `ThompsonGroupV.cyclicBreakCountEquiv_eq_of_treePairHomeomorph_eq`, `ThompsonGroupV.isCyclicEquiv_iff_of_treePairHomeomorph_eq`, `ThompsonGroupV.isOrderEquiv_iff_of_treePairHomeomorph_eq`.
- `thompsonVSubgroup`, `mem_thompsonVSubgroup_iff_exists_cone_partition`, `ThompsonGroupV`, `ThompsonGroupV.mkTreePair`, `ThompsonGroupV.cyclicBreakCount`, `ThompsonGroupV.thompsonT`, `ThompsonGroupV.mem_thompsonT_iff_cyclicBreakCount_eq_zero`, `ThompsonGroupV.notMem_thompsonT_iff_three_le_cyclicBreakCount`, `ThompsonGroupV.cyclicBreakCount_mul_left_of_mem_thompsonT`, `ThompsonGroupV.cyclicBreakCount_mul_right_of_mem_thompsonT`, `ThompsonGroupV.thompsonF`, `ThompsonGroupV.thompsonF_le_thompsonT`, `ThompsonGroupV.mem_thompsonF_iff_strictMono_toLex`, `ThompsonGroupV.thompsonF_lt_thompsonT`, `ThompsonGroupV.thompsonT_lt_top`.

**Sources**: [Brown 1987](https://doi.org/10.1016/0022-4049(87)90015-6), *Finiteness properties of groups*; [Bleak & Quick 2017](https://doi.org/10.4171/ggd/433), *The infinite simple group V of Richard J. Thompson: presentations by permutations*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Clopen Support and Finite-Order Tree Permutations of $V$

`PaperLib.GroupTheory.Thompson.Support` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Thompson/Support.lean) · 54 public theorems · 12 definitions · 865 lines

This module develops the topological support theory and finite-order classification for Richard Thompson's group $V$ (`ThompsonGroupV`) acting on Cantor space `ℕ → Bool`:

1. **Moved-point set versus clopen topological support** (`ThompsonGroupV.movedSet`, `ThompsonGroupV.clopenSupport`, `ThompsonGroupV.HasSmallSupport`, `ThompsonGroupV.HasSmallClopenSupport`, `ThompsonGroupV.dyadicShiftF`): open moved-point sets, cone-wise fixed-point analysis via periodic tails, exact union-of-cones formula and clopenness of topological support, cone-fixing characterization of small clopen support, and the standard dyadic shift witness in $F$ whose moved-point set is open and dense but not closed.
2. **Symmetric tree permutations and finite-order elements** (`ThompsonGroupV.treePerm`, `ThompsonGroupV.isOfFinOrder_iff_exists_treePerm`): the injective monoid homomorphism `Equiv.Perm (Fin D.numLeaves) →* ThompsonGroupV`, equality of open and clopen supports on tree permutations, characterization of finite-order elements of $V$ as symmetric tree permutations via iterated least common refinements of image partitions, and torsion-freeness of $F$.

**Main declarations**

- `ThompsonGroupV.movedSet`, `ThompsonGroupV.isOpen_movedSet`, `ThompsonGroupV.clopenSupport`, `ThompsonGroupV.clopenSupport_mkTreePair`, `ThompsonGroupV.isClopen_clopenSupport`, `ThompsonGroupV.HasSmallSupport`, `ThompsonGroupV.HasSmallClopenSupport`, `ThompsonGroupV.hasSmallClopenSupport_iff_exists_wordCylinder_fixed`, `ThompsonGroupV.dyadicShiftF`, `ThompsonGroupV.movedSet_dyadicShiftF`, `ThompsonGroupV.not_isClosed_movedSet_dyadicShiftF`, `ThompsonGroupV.clopenSupport_dyadicShiftF`.
- `ThompsonGroupV.treePerm`, `ThompsonGroupV.treePerm_injective`, `ThompsonGroupV.movedSet_treePerm`, `ThompsonGroupV.movedSet_treePerm_eq_clopenSupport`, `ThompsonGroupV.isOfFinOrder_iff_exists_treePerm`, `ThompsonGroupV.movedSet_eq_clopenSupport_of_isOfFinOrder`, `ThompsonGroupV.isClopen_movedSet_of_isOfFinOrder`, `ThompsonGroupV.eq_one_of_mem_thompsonF_of_isOfFinOrder`.

**Sources**: [Bleak & Quick 2017](https://doi.org/10.4171/ggd/433), *The infinite simple group V of Richard J. Thompson: presentations by permutations*; [Belk, Bleak, Quick & Skipper 2025](https://doi.org/10.1007/s00013-025-02136-8), *The maximality of T in Thompson's group V*; [Brown 1987](https://doi.org/10.1016/0022-4049(87)90015-6), *Finiteness properties of groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Cone Swaps, Associative Rotations, and Swap Generation of $V$

`PaperLib.GroupTheory.Thompson.Swaps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Thompson/Swaps.lean) · 56 public theorems · 12 definitions · 1,344 lines

This module develops elementary cone transpositions, cone three-cycles, and the Bleak–Quick even swap generation theorem for Richard Thompson's group $V$ (`ThompsonGroupV`), building on the topological support and finite-order theory in `PaperLib.GroupTheory.Thompson.Support`:

1. **Cone swaps and cone three-cycles** (`ThompsonGroupV.coneSwap`, `ThompsonGroupV.IsConeSwap`, `ThompsonGroupV.coneThreeCycle`): prefix-independent elementary transpositions and $3$-cycles on disjoint Cantor cones, involutivity, order-$2$ and order-$3$ laws, clopen supports, `treePerm` realizations, and explicit cyclic break counts $0, 3, 4$.
2. **Conjugation, swap splitting, associative rotations, and even swap generation** (`ThompsonGroupV.conj_coneSwap_of_smul_prependWord`, `ThompsonGroupV.conj_coneThreeCycle_of_smul_prependWord`, `ThompsonGroupV.commute_coneSwap_of_incomparable`, `ThompsonGroupV.coneSwap_eq_mul_append_bool`, `ThompsonGroupV.treeRotation`, `ThompsonGroupV.closure_setOf_isConeSwap_eq_top`, `ThompsonGroupV.exists_even_list_isConeSwap_prod_eq`, `ThompsonGroupV.monoidHom_eq_one_of_isConeSwap_eq_const`): conjugation under pure prefix substitutions, splitting of any cone swap into two commuting small-support child swaps, three-swap factorization of associative tree rotations, generation of $V$ by products of an even number of cone swaps, and the absence of nontrivial homomorphisms constant on cone swaps.

**Main declarations**

- `ThompsonGroupV.coneSwap`, `ThompsonGroupV.treePerm_swap`, `ThompsonGroupV.movedSet_coneSwap`, `ThompsonGroupV.coneSwap_false_true_mem_thompsonT`, `ThompsonGroupV.cyclicBreakCount_coneSwap_00_01`, `ThompsonGroupV.cyclicBreakCount_coneSwap_00_10`, `ThompsonGroupV.IsConeSwap`, `ThompsonGroupV.coneThreeCycle`, `ThompsonGroupV.movedSet_coneThreeCycle`.
- `ThompsonGroupV.incomparable_of_smul_prependWord`, `ThompsonGroupV.conj_coneSwap_of_smul_prependWord`, `ThompsonGroupV.conj_coneThreeCycle_of_smul_prependWord`, `ThompsonGroupV.commute_coneSwap_of_incomparable`, `ThompsonGroupV.coneSwap_eq_mul_append_bool`, `ThompsonGroupV.treeRotation`, `ThompsonGroupV.treeRotation_eq_mul_coneSwap`, `ThompsonGroupV.closure_setOf_isConeSwap_eq_top`, `ThompsonGroupV.exists_even_list_isConeSwap_prod_eq`, `ThompsonGroupV.monoidHom_eq_one_of_isConeSwap_eq_const`.

**Sources**: [Bleak & Quick 2017](https://doi.org/10.4171/ggd/433), *The infinite simple group V of Richard J. Thompson: presentations by permutations*; [Belk, Bleak, Quick & Skipper 2025](https://doi.org/10.1007/s00013-025-02136-8), *The maximality of T in Thompson's group V*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


