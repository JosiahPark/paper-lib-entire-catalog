# Tree Invariant

Area `PaperLib.GroupTheory.TreeInvariant` of DeepMind's PaperLib: 7 modules, 239 public theorems, 32 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FiniteType` | 39 | Geometric Products and Groups of Finite Type |
| `FixedPointProp` | 37 | Fixed-Point Proportion on Rooted Tree Automorphisms |
| `HausdorffDim` | 29 | Hausdorff Dimension of Subgroups of Rooted Tree Automorphisms |
| `TopologicalFG` | 16 | Topological Finite Generation of Iterated Wreath Subgroups |
| `Topology` | 71 | Profinite Topology on Rooted Tree Automorphisms and Iterated Wreath Subgroups |
| `WreathCharPoly` | 28 | Characteristic Polynomials and Fixed-Point Proportions of Iterated Wreath Sets |
| `WreathCosetFPP` | 19 | Burnside Coset Identities, Subgroup FPP Dichotomies, and Examples |

### Geometric Products and Groups of Finite Type

`PaperLib.GroupTheory.TreeInvariant.FiniteType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/TreeInvariant/FiniteType.lean) · 39 public theorems · 4 definitions · 687 lines

Develops geometric products `TreeAut.geometricProduct` ($K_n$), Šunić's level-stabilizer geometric-product identity, finite-type subgroups `TreeAut.finiteTypeSubgroup` ($G_P$), and the closure–regular-branch equivalence for self-similar groups, building on `PaperLib.GroupTheory.TreeInvariant.Topology`.

**Main declarations**

- `TreeAut.geometricProduct`, `TreeAut.geometricProduct_def`, `TreeAut.mem_geometricProduct_iff`, `TreeAut.geometricProduct_mono`, `TreeAut.geometricProduct_zero`, `TreeAut.geometricProduct_one_eq_branchingProduct`, `TreeAut.geometricProduct_add`, `TreeAut.geometricProduct_succ`, `TreeAut.geometricProduct_top`, `TreeAut.isClosed_geometricProduct`, `TreeAut.geometricProductMulEquiv`, `TreeAut.relIndex_geometricProduct_ne_zero`, `TreeAut.levelStabilizer_eq_geometricProduct`
- `TreeAut.finiteTypeSubgroup`, `TreeAut.finiteTypeSubgroup_def`, `TreeAut.mem_finiteTypeSubgroup_iff`, `TreeAut.finiteTypeSubgroup_mono`, `TreeAut.finiteTypeSubgroup_zero`, `TreeAut.finiteTypeSubgroup_top`, `TreeAut.finiteTypeSubgroup_bot_of_one_le`, `TreeAut.isClosed_finiteTypeSubgroup`, `TreeAut.isSelfSimilar_finiteTypeSubgroup`, `TreeAut.finiteTypeSubgroup_one_eq_iteratedWreathSubgroup`, `TreeAut.iteratedWreathSubgroup_eq_finiteTypeSubgroup`, `TreeAut.branchingProduct_levelStabilizer_le_of_finiteTypeSubgroup`, `TreeAut.levelStabilizer_le_branchingProduct_of_finiteTypeSubgroup`, `TreeAut.isRegularBranchOver_finiteTypeSubgroup_levelStabilizer`, `TreeAut.topologicalClosure_eq_finiteTypeSubgroup_of_isSelfSimilar`
- `TreeAut.nonSelfSimilarElem_mem_geometricProduct_zpowers`, `TreeAut.Fin2.odometer_notMem_geometricProduct_one`, `TreeAut.not_isRegularBranch_finiteTypeSubgroup_bot_fin2`, `TreeAut.Fin2.isRegularBranchOver_finiteTypeSubgroup_zpowers`, `TreeAut.Fin2.nonSelfSimilarElem_notMem_finiteTypeSubgroup_zpowers`, `TreeAut.Fin2.finiteTypeSubgroup_zpowers_ne_iteratedWreathSubgroup`

**Sources**: [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Grigorchuk 2006](https://doi.org/10.1007/3-7643-7447-0_5), *Solved and Unsolved Problems Around One Group*; [Bartholdi, Grigorchuk & Šunić 2003](https://doi.org/10.1016/s1570-7954(03)80078-5), *Branch groups*; [Šunić 2007](https://doi.org/10.1007/s10711-006-9106-8), *Hausdorff dimension in a family of self-similar groups*; [Grigorchuk 2000](https://doi.org/10.1007/978-1-4612-1380-2_4), *Just Infinite Branch Groups*


### Fixed-Point Proportion on Rooted Tree Automorphisms

`PaperLib.GroupTheory.TreeInvariant.FixedPointProp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/TreeInvariant/FixedPointProp.lean) · 37 public theorems · 4 definitions · 684 lines

Flags: 2 formalization caveats

Develops the fixed-point proportion (`TreeAut.fixedPointProp`) for subsets and subgroups of `TreeAut X`, levelwise leaf-fixing ratios (`TreeAut.levelLeafFixingRatio`), antitonicity and convergence for subgroups and iterated wreath sets `W_S`, topological closure invariance, the finite-index bound (`TreeAut.fixedPointProp_le_relIndex_mul`) and null-FPP inheritance (`TreeAut.fixedPointProp_eq_zero_of_le_of_relIndex_ne_zero`), ray stabilizers (`TreeAut.rayStabilizer`), monotone-chain upper semicontinuity and Baire-category continuity (`TreeAut.limsup_fixedPointProp_le_iSup`, `TreeAut.tendsto_fixedPointProp_of_isClosed`), and positive/negative `[Nontrivial]` `Fin 2` witnesses.

**Main declarations**

- `TreeAut.levelLeafFixingRatio`, `TreeAut.fixedPointProp`, `TreeAut.levelLeafFixingRatio_subgroup_eq`, `TreeAut.antitone_levelLeafFixingRatio_subgroup`, `TreeAut.tendsto_levelLeafFixingRatio_subgroup`, `TreeAut.fixedPointProp_subgroup_eq_iInf`, `TreeAut.antitone_levelLeafFixingRatio_iteratedWreathSet`, `TreeAut.tendsto_levelLeafFixingRatio_iteratedWreathSet`, `TreeAut.fixedPointProp_iteratedWreathSet_eq_iInf`, `TreeAut.levelLeafFixingRatio_closure`, `TreeAut.fixedPointProp_topologicalClosure`, `TreeAut.fixedPointProp_subgroup_topologicalClosure`, `TreeAut.fixedPointProp_le_relIndex_mul`, `TreeAut.fixedPointProp_eq_zero_of_le_of_relIndex_ne_zero`, `TreeAut.rayStabilizer`, `TreeAut.isClosed_rayStabilizer`, `TreeAut.fixedPointProp_rayStabilizer`, `TreeAut.limsup_fixedPointProp_le_iSup`, `TreeAut.tendsto_fixedPointProp_of_isClosed`
- `TreeAut.Fin2.fixedPointProp_bot`, `TreeAut.Fin2.fixedPointProp_top`, `TreeAut.Fin2.fixedPointProp_rayStabilizer`, `TreeAut.Fin2.fixedPointProp_zpowers_odometer`, `TreeAut.Fin2.rayStabilizer_relIndex_top_eq_zero`, `TreeAut.Fin2.not_fixedPointProp_le_of_not_finiteIndex`, `TreeAut.Fin2.fixedPointProp_bot_ne_top`

**Sources**: [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Jones 2013](https://doi.org/10.5802/pmb.a-154), *Galois representations from pre-image trees: an arboreal survey*; [Boston & Jones 2007](https://doi.org/10.1007/s10711-006-9113-9), *Arboreal Galois representations*; [Abért & Virág 2004](https://doi.org/10.1090/s0894-0347-04-00467-9), *Dimension and randomness in groups acting on rooted trees*


### Hausdorff Dimension of Subgroups of Rooted Tree Automorphisms

`PaperLib.GroupTheory.TreeInvariant.HausdorffDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/TreeInvariant/HausdorffDim.lean) · 29 public theorems · 2 definitions · 589 lines

Flags: 2 formalization caveats

Develops the relative and absolute Hausdorff dimensions `TreeAut.relHausdorffDim` and `TreeAut.hausdorffDim` of subgroups of `TreeAut X` via finite-level truncations, closure and finite-index invariance, and the exact formula for closed iterated wreath subgroups `W_H`, building on `PaperLib.GroupTheory.TreeInvariant.Topology`.

**Main declarations**

- `TreeAut.relHausdorffDim`, `TreeAut.relHausdorffDim_def`, `TreeAut.hausdorffDim`, `TreeAut.hausdorffDim_def`
- `TreeAut.relHausdorffDim_nonneg`, `TreeAut.relHausdorffDim_le_one`, `TreeAut.relHausdorffDim_mem_Icc`, `TreeAut.relHausdorffDim_mono_right`, `TreeAut.relHausdorffDim_bot`, `TreeAut.hausdorffDim_nonneg`, `TreeAut.hausdorffDim_le_one`, `TreeAut.hausdorffDim_mem_Icc`, `TreeAut.hausdorffDim_mono`, `TreeAut.hausdorffDim_bot`, `TreeAut.tendsto_card_map_truncHom_atTop`, `TreeAut.tendsto_log_card_map_truncHom_atTop`, `TreeAut.relHausdorffDim_self`, `TreeAut.hausdorffDim_top`
- `TreeAut.relHausdorffDim_topologicalClosure_right`, `TreeAut.relHausdorffDim_topologicalClosure_left`, `TreeAut.hausdorffDim_topologicalClosure`, `TreeAut.relHausdorffDim_eq_of_relIndex_ne_zero`, `TreeAut.hausdorffDim_eq_of_relIndex_ne_zero`
- `TreeAut.relHausdorffDim_iteratedWreathSubgroup`, `TreeAut.hausdorffDim_iteratedWreathSubgroup`, `TreeAut.hausdorffDim_iteratedWreathSubgroup_pos_iff`
- `TreeAut.Fin2.hausdorffDim_top`, `TreeAut.Fin3.hausdorffDim_iteratedWreathSubgroup_cycle`, `TreeAut.Fin3.hausdorffDim_iteratedWreathSubgroup_cycle_pos`, `TreeAut.Fin2.exists_nontrivial_relIndex_ne_zero_relHausdorffDim_bot_ne_self`, `TreeAut.Fin2.relHausdorffDim_bot_ne_top`

**Sources**: [Dixon, Du Sautoy, Mann & Segal 1999](https://doi.org/10.1017/cbo9780511470882), *Analytic Pro-p Groups*; [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Barnea & Shalev 1997](https://doi.org/10.1090/s0002-9947-97-01918-1), *Hausdorff dimension, pro-p groups, and Kac-Moody algebras*; [Abért & Virág 2004](https://doi.org/10.1090/s0894-0347-04-00467-9), *Dimension and randomness in groups acting on rooted trees*; [Šunić 2007](https://doi.org/10.1007/s10711-006-9106-8), *Hausdorff dimension in a family of self-similar groups*


### Topological Finite Generation of Iterated Wreath Subgroups

`PaperLib.GroupTheory.TreeInvariant.TopologicalFG` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/TreeInvariant/TopologicalFG.lean) · 16 public theorems · 7 definitions · 888 lines

Develops finite-index invariance of topological finite generation (`TauCeti.IsTopologicallyFinitelyGenerated`) and Bondarenko's criterion for topological finite generation of iterated wreath subgroups `TreeAut.iteratedWreathSubgroup`, building on `PaperLib.GroupTheory.TreeInvariant.Topology` and `TauCeti.Topology.Algebra.Group.Generation`.

**Main declarations**

- `TauCeti.IsTopologicallyFinitelyGenerated.of_finiteIndex_subgroup`, `TauCeti.IsTopologicallyFinitelyGenerated.of_isOpen_finiteIndex`, `TauCeti.IsTopologicallyFinitelyGenerated.iff_of_isClosed_finiteIndex`
- `TreeAut.iteratedWreathAbelianizationPiHom`, `TreeAut.iteratedWreathAbelianizationPiHom_apply`, `TreeAut.continuous_iteratedWreathAbelianizationPiHom`, `TreeAut.surjective_iteratedWreathAbelianizationPiHom`, `TreeAut.not_isTopologicallyFinitelyGenerated_iteratedWreathSubgroup_of_commutator_ne_top`
- `TreeAut.iteratedWreathRayPiHom`, `TreeAut.iteratedWreathRayPiHom_apply`, `TreeAut.continuous_iteratedWreathRayPiHom`, `TreeAut.surjective_iteratedWreathRayPiHom`, `TreeAut.not_isTopologicallyFinitelyGenerated_iteratedWreathSubgroup_of_fixed`
- `TreeAut.isTopologicallyFinitelyGenerated_iteratedWreathSubgroup_iff`
- `TreeAut.Fin2.not_isTopologicallyFinitelyGenerated_iteratedWreathSubgroup_top`, `TreeAut.Fin3.not_isTopologicallyFinitelyGenerated_iteratedWreathSubgroup_stabilizer`, `TreeAut.Fin5.isTopologicallyFinitelyGenerated_iteratedWreathSubgroup_alternating`
- Also proves (in `TreeAut`) `isTopologicallyFinitelyGenerated_iteratedWreathSubgroup_of_isPretransitive_of_commutator_eq_top`.

**Sources**: [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Wilson 1998](https://doi.org/10.1093/oso/9780198500827.001.0001), *Profinite Groups*; [Bondarenko 2010](https://doi.org/10.1007/s00013-010-0169-2), *Finite generation of iterated wreath products*


### Profinite Topology on Rooted Tree Automorphisms and Iterated Wreath Subgroups

`PaperLib.GroupTheory.TreeInvariant.Topology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/TreeInvariant/Topology.lean) · 71 public theorems · 8 definitions · 982 lines

Develops the profinite topology on `TreeAut X`, continuity and closure permanence for subgroups and regular branch structures, and closed iterated wreath subsets `W_S` and subgroups `W_H` with exact finite-level cardinalities, building on `PaperLib.GroupTheory.GroupAction.BranchGroup.RegularBranch`.

**Main declarations**

- `TruncatedTreeAut.instTopologicalSpace`, `TruncatedTreeAut.instDiscreteTopology`, `TreeAut.truncPiHom`, `TreeAut.instTopologicalSpace`, `TreeAut.isClosedEmbedding_truncPiHom`, `TreeAut.instT2Space`, `TreeAut.instTotallyDisconnectedSpace`, `TreeAut.instIsTopologicalGroup`, `TreeAut.instCompactSpace`
- `TreeAut.continuous_truncHom`, `TreeAut.continuous_levelHom`, `TreeAut.continuous_firstLevelHom`, `TreeAut.continuous_restrict`, `TreeAut.continuous_restrictLetter`, `TreeAut.continuous_wreathMk`, `TreeAut.wreathContinuousMulEquiv`
- `TreeAut.isOpen_levelStabilizer_top`, `TreeAut.isClosed_levelStabilizer_top`, `TreeAut.isOpen_levelStabilizer`, `TreeAut.isClosed_levelStabilizer`, `TreeAut.mem_topologicalClosure_subgroup_iff`, `TreeAut.map_truncHom_topologicalClosure`, `TreeAut.IsSelfSimilar.topologicalClosure`, `TreeAut.ActsTransitivelyOnLevel.topologicalClosure`, `TreeAut.IsLevelTransitive.topologicalClosure`, `TreeAut.IsRegularBranchOver.topologicalClosure`, `TreeAut.IsRegularBranch.topologicalClosure`
- `TreeAut.iteratedWreathSet`, `TreeAut.isClosed_iteratedWreathSet`, `TreeAut.iteratedWreathSubgroup`, `TreeAut.isClosed_iteratedWreathSubgroup`, `TreeAut.isSelfSimilar_iteratedWreathSubgroup`, `TreeAut.actsTransitivelyOnLevel_iteratedWreathSubgroup_iff`, `TreeAut.isLevelTransitive_iteratedWreathSubgroup_iff`, `TreeAut.isRegularBranchOver_iteratedWreathSubgroup_levelStabilizer_one`
- `TruncatedTreeAut.iteratedWreathSet`, `TruncatedTreeAut.iteratedWreathSubgroup`, `TruncatedTreeAut.card_iteratedWreathSet_succ`, `TruncatedTreeAut.card_iteratedWreathSet`, `TruncatedTreeAut.card_iteratedWreathSubgroup`
- `TreeAut.finitarySubgroup`, `TreeAut.not_isClosed_finitarySubgroup_fin2`, `TreeAut.not_discreteTopology_fin2`

**Sources**: [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Wilson 1998](https://doi.org/10.1093/oso/9780198500827.001.0001), *Profinite Groups*; [Grigorchuk 2000](https://doi.org/10.1007/bf02675625), *Branch groups*; [Abért & Virág 2004](https://doi.org/10.1090/s0894-0347-04-00467-9), *Dimension and randomness in groups acting on rooted trees*; [Bartholdi, Grigorchuk & Šunić 2003](https://doi.org/10.1016/s1570-7954(03)80078-5), *Branch groups*


### Characteristic Polynomials and Fixed-Point Proportions of Iterated Wreath Sets

`PaperLib.GroupTheory.TreeInvariant.WreathCharPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/TreeInvariant/WreathCharPoly.lean) · 28 public theorems · 3 definitions · 936 lines

Flags: 1 formalization caveat

Develops the characteristic polynomial `Equiv.Perm.iteratedWreathCharPoly` of a subset $S \subseteq \mathrm{Sym}(X)$, its derivatives and strict concavity on $[0, 1]$, the finite-level recurrence and greatest-fixed-point characterization of `TreeAut.fixedPointProp (iteratedWreathSet X S)`, the `0`/`1` dichotomy when $f_S'(0) \le 1$, algebraic-number criteria over $\mathbb{Z}$, $\mathbb{Q}$, and $\mathbb{Z}[1/|S|]$, and the repaired integrality criteria (`TreeAut.isIntegral_fixedPointProp_iteratedWreathSet` and `TreeAut.isIntegral_fixedPointProp_iteratedWreathSet_of_one_mem`).

**Main declarations**

- `Equiv.Perm.derangementCount`, `Equiv.Perm.derangementCount_def`, `Equiv.Perm.derangementCount_conj`, `Equiv.Perm.sum_derangementCount_eq_card`, `Equiv.Perm.iteratedWreathCharPoly`, `Equiv.Perm.iteratedWreathCharPoly_def`, `Equiv.Perm.iteratedWreathCharPoly_conj`, `Equiv.Perm.iteratedWreathCharPoly_eval_zero`, `Equiv.Perm.iteratedWreathCharPoly_eval_one`, `Equiv.Perm.iteratedWreathCharPoly_eval_mem_Icc`, `Equiv.Perm.iteratedWreathCharPoly_monotoneOn`, `Equiv.Perm.derivative_iteratedWreathCharPoly`, `Equiv.Perm.derivative_derivative_iteratedWreathCharPoly`, `Equiv.Perm.eval_derivative_iteratedWreathCharPoly_nonneg`, `Equiv.Perm.eval_derivative_derivative_iteratedWreathCharPoly_nonpos`, `Equiv.Perm.natDegree_iteratedWreathCharPoly_gt_one_iff`, `Equiv.Perm.strictConcaveOn_iteratedWreathCharPoly`, `Equiv.Perm.ncard_fixedPoints_iteratedWreathCharPoly_le_two`
- `TreeAut.levelLeafFixingRatio_iteratedWreathSet_eq`, `TreeAut.levelLeafFixingRatio_iteratedWreathSet_succ`, `TreeAut.fixedPointProp_iteratedWreathSet_isGreatest`, `TreeAut.fixedPointProp_iteratedWreathSet_eq_one_iff`, `TreeAut.fixedPointProp_iteratedWreathSet_eq_zero_iff`, `TreeAut.fixedPointProp_iteratedWreathSet_eq_one_or_zero_of_deriv_le_one`, `TreeAut.exists_int_poly_root_fixedPointProp_iteratedWreathSet`, `TreeAut.exists_rat_poly_root_fixedPointProp_iteratedWreathSet`, `TreeAut.exists_invCard_poly_root_fixedPointProp_iteratedWreathSet`, `TreeAut.isIntegral_fixedPointProp_iteratedWreathSet`, `TreeAut.isIntegral_fixedPointProp_iteratedWreathSet_of_one_mem`

**Sources**: [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Juul 2018](https://doi.org/10.4064/aa8535-2-2018), *Fixed point proportions for Galois groups of non-geometric iterated extensions*; [Jones 2013](https://doi.org/10.5802/pmb.a-154), *Galois representations from pre-image trees: an arboreal survey*; [Boston & Jones 2007](https://doi.org/10.1007/s10711-006-9113-9), *Arboreal Galois representations*


### Burnside Coset Identities, Subgroup FPP Dichotomies, and Examples

`PaperLib.GroupTheory.TreeInvariant.WreathCosetFPP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/TreeInvariant/WreathCosetFPP.lean) · 19 public theorems · 4 definitions · 993 lines

Builds on `PaperLib.GroupTheory.TreeInvariant.WreathCharPoly` to establish the Burnside coset identities for `Equiv.Perm.iteratedWreathCharPoly`, the `{0, 1}` dichotomy for left cosets of transitive subgroups, the full trichotomy and algebraic-integer properties for iterated wreath subgroups `W_H`, the level-1 Burnside and factorial upper bounds for level-transitive subgroups, and concrete examples on `Fin 2` and `Fin 4` illustrating strict `(0, 1)` fixed-point proportion, failure of algebraic integrality without the subgroup/identity hypothesis, and failure of monotone continuity along increasing chains of closed subgroups.

**Main declarations**

- `Equiv.Perm.eval_derivative_iteratedWreathCharPoly_zero`, `Equiv.Perm.eval_derivative_iteratedWreathCharPoly_zero_normalizing_coset`, `Equiv.Perm.eval_derivative_iteratedWreathCharPoly_zero_coset_of_isPretransitive`, `Equiv.Perm.forall_exists_fixed_iff_existsUnique_coset`, `Equiv.Perm.eval_derivative_iteratedWreathCharPoly_zero_subgroup`
- `TreeAut.fixedPointProp_iteratedWreathSet_coset_eq_one_or_zero`, `TreeAut.fixedPointProp_iteratedWreathSubgroup_eq_zero_iff`, `TreeAut.fixedPointProp_iteratedWreathSubgroup_eq_one_iff`, `TreeAut.fixedPointProp_iteratedWreathSubgroup_mem_Ioo_iff`, `TreeAut.isIntegral_fixedPointProp_iteratedWreathSubgroup`, `TreeAut.exists_int_poly_root_fixedPointProp_iteratedWreathSubgroup`, `TreeAut.fixedPointProp_top_eq_zero`, `TreeAut.fixedPointProp_le_one_sub_div_card_map_firstLevelHom`, `TreeAut.fixedPointProp_le_one_sub_div_factorial`
- `TreeAut.Fin2.fixedPointProp_top_eq_zero`, `TreeAut.Fin2.fixedPointProp_le_one_half_of_actsTransitivelyOnLevel`, `TreeAut.Fin4.fixedPointProp_iteratedWreathSubgroup_doubleSwap_mem_Ioo`, `TreeAut.Fin4.fixedPointProp_iteratedWreathSet_not_isIntegral`, `TreeAut.Fin4.exists_monotone_isClosed_fixedPointProp_zero_iSup_pos`

**Sources**: [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3), *Finite Permutation Groups*; [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Jones 2013](https://doi.org/10.5802/pmb.a-154), *Galois representations from pre-image trees: an arboreal survey*; [Boston & Jones 2007](https://doi.org/10.1007/s10711-006-9113-9), *Arboreal Galois representations*


