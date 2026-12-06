# Bass Serre Cyclic JSJ Twist

Area `PaperLib.GroupTheory.BassSerreCyclicJSJTwist` of DeepMind's PaperLib: 10 modules, 536 public theorems, 136 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BassSerreReconstruction` | 28 | Bass–Serre Fundamental Reconstruction Theorem |
| `BrittonNormalForm` | 81 | Britton's Lemma, Pinch Predicates, and One-Edge Normal-Form Specializations |
| `CyclicDehnTwist` | 39 | One-Edge Cyclic Dehn Twists and Outer Triviality / Infinite-Order Criteria |
| `CyclicSplitting` | 91 | Cyclic Splittings, Compatibility, Refinements, and Cyclic JSJ Trees |
| `EdgeDehnTwist` | 66 | Spanning-Tree Edge Orientations, Levitt Edge Dehn Twists, and Virtually Abelian Twist Subgroups |
| `EllipticHyperbolicAxes` | 77 | Elliptic–Hyperbolic Dynamics, Axis Translations, Torsion Criteria, and Free Actions |
| `ModularTwistWitness` | 34 | Canonical Witnesses for Cyclic Splittings, `SL(2, ℤ)`, and `F₂ *_{ℤ} F₂` Dehn Twists |
| `NormalWord` | 68 | Spanning-Tree Normal Words, Higgins-Britton Normal Forms, and Cyclic Reduction |
| `SplittingTwistSynthesis` | 11 | Normal-Word Hyperbolicity and Reconstructed Levitt Dehn Twists |
| `UniversalTree` | 41 | Universal Bass–Serre Trees, Quotient Isomorphisms, and Vertex Valence |

### Bass–Serre Fundamental Reconstruction Theorem

`PaperLib.GroupTheory.BassSerreCyclicJSJTwist.BassSerreReconstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerreCyclicJSJTwist/BassSerreReconstruction.lean) · 28 public theorems · 10 definitions · 604 lines

For any group `G`, any inversion-free `G`-tree `T : TauCeti.GTree.{u, v} G`, and any spanning-tree quotient lifting `L : T.Lifting` (from `TauCeti.GroupTheory.GTree.Lifting`), this module:

1. Constructs the quotient graph of groups `L.quotientGraphOfGroups` over `T.quotient` and the canonical homomorphism `L.toGroup : π₁Tree L.quotientGraphOfGroups L.tree.darts →* G`.
2. Constructs the `G`-equivariant Serre graph isomorphism `L.universalTreeIso v₀ : (L.quotientGraphOfGroups.treeBassSerreGTree L.tree v₀).toSerreGraph.Iso` `T.toSerreGraph` from the universal Bass–Serre tree of `L.quotientGraphOfGroups` onto `T`.
3. Proves Bass–Serre's fundamental group isomorphism `L.treeπ₁Equiv : π₁Tree L.quotientGraphOfGroups L.tree.darts ≃* G` and the full equivariant reconstruction theorem `TauCeti.GTree.exists_bassSerre_reconstruction`.
4. Instantiates reconstruction on `TauCeti.GTree.line` recovering `Multiplicative ℤ` and nontrivial translation under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`edgeStabilizer`, `edgeStabilizer_def`, `quotientGraphOfGroups`, `toGroup`, `toGroup_def`, `toGroup_of`, `toGroup_edge`, `universalTreeHom`, `universalTreeHom_def`, `universalTreeHom_mapV_mk`, `universalTreeHom_mapE_mk`, `universalTreeHom_mapV_smul`, `universalTreeHom_mapE_smul`, `universalTreeIso`, `universalTreeIso_def`, `universalTreeIso_equivV_treeBaseVertex`, `universalTreeIso_equivE_treeBaseDart`, `universalTreeIso_equivV_smul`, `universalTreeIso_equivE_smul`, `toGroup_bijective`, `treeπ₁Equiv`, `treeπ₁Equiv_def`, `fromGroup`, `fromGroup_def`, `treeπ₁Equiv_apply`, `treeπ₁Equiv_symm_apply`, `fromGroup_apply`, `treeπ₁Equiv_of`, `treeπ₁Equiv_edge`, `toGroup_fromGroup`, `fromGroup_toGroup`, `universalTreeIso_equivV_symm_smul`, `universalTreeIso_equivE_symm_smul`, `exists_bassSerre_reconstruction`, `exists_line_bassSerre_reconstruction`

**Literature-linked results**

- *theorem, exact match* — Bass–Serre structure theorem reconstructing a group acting without edge inversions on a tree as the fundamental group of its quotient graph of groups. (16 declarations; Serre 1980)
- *theorem, close match* — Equivariant graph isomorphism between the universal covering Bass–Serre tree of the quotient graph of groups and the original G-tree. (12 declarations; Bass 1993)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Bass 1993](https://doi.org/10.1016/0022-4049(93)90085-8), *Covering theory for graphs of groups*


### Britton's Lemma, Pinch Predicates, and One-Edge Normal-Form Specializations

`PaperLib.GroupTheory.BassSerreCyclicJSJTwist.BrittonNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerreCyclicJSJTwist/BrittonNormalForm.lean) · 81 public theorems · 17 definitions · 1,443 lines

This module extends `TauCeti.GraphOfGroups.AlternatingPath` and `TauCeti.GraphOfGroups.π₁Tree` with an explicit Britton-pinch characterization of reducedness and Britton's Lemma for graphs of groups, and specializes the theory to amalgamated free products (`Monoid.PushoutI`, `Group.IsPushoutSquare`) and HNN extensions (`HNNExtension`), all proved under standard Lean axioms.

**Main declarations**

- `TauCeti.GraphOfGroups.AlternatingPath.HasPinch`, `AlternatingPath.isReduced_iff_not_hasPinch`, `AlternatingPath.toπ₁Tree`, `AlternatingPath.toπ₁Tree_ne_one`, `AlternatingPath.toπ₁Tree_notMem_range_of`, `AlternatingPath.hasPinch_of_toπ₁Tree_eq_one`, `AlternatingPath.hasPinch_of_toπ₁Tree_mem_range_of`, `AlternatingPath.eval_eq_of_homotopic`, `AlternatingPath.edgePath_toPath_eq_of_isReduced_toπ₁Tree_eq`, `AlternatingPath.length_eq_of_isReduced_toπ₁Tree_eq`, `TauCeti.GraphOfGroups.π₁Tree.exists_isReduced_alternatingPath_eq`: Britton pinch predicate, evaluation in `π₁Tree`, and Higgins–Britton theorem on `GraphOfGroups.AlternatingPath`.
- `TauCeti.GraphOfGroups.π₁.segmentEquivPushoutI`, `π₁.segmentEquivPushoutITrue`, `Monoid.PushoutI.evalAmalgam`, `Monoid.PushoutI.HasAmalgamPinch`, `Monoid.PushoutI.exists_pinch_or_trivial_of_alternating_eq_one`, `Group.IsPushoutSquare.exists_pinch_of_alternating_eq_one`: amalgamated-product specialization and Amalgam Britton's Lemma.
- `TauCeti.GraphOfGroups.π₁.loopEquivHNNExtension`, `HNNExtension.RawWord`, `HNNExtension.RawWord.eval`, `HNNExtension.RawWord.HasPinch`, `HNNExtension.exists_pinch_of_eval_eq_one`, `HNNExtension.exists_pinch_of_eval_mem_of_range`, `HNNExtension.inf_of_range_conj_t`: HNN-extension specialization, HNN Britton's Lemma, and conjugate-intersection formula.
- Non-vacuity witnesses on `Multiplicative (ZMod 4) *_{Multiplicative (ZMod 2)} Multiplicative (ZMod 6)` and `HNNExtension (Multiplicative ℤ) (zpowers (ofAdd 2)) (zpowers (ofAdd 2)) (.refl _)`.

**Literature-linked results**

- *theorem, close match* — Reduced alternating-path normal-form theorems in graphs of groups and compatibility of segment and loop fundamental groups with pushouts and HNN extensions. (38 declarations; Higgins 1976)
- *theorem, exact match* — Britton's lemma for HNN extensions and the normal-form pinch theorem for amalgamated free products. (43 declarations; Britton 1963)

**Sources**: [Higgins 1976](https://doi.org/10.1112/jlms/s2-13.1.145), *The Fundamental Groupoid of a Graph of Groups*; [Britton 1963](https://doi.org/10.2307/1970200), *The Word Problem*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### One-Edge Cyclic Dehn Twists and Outer Triviality / Infinite-Order Criteria

`PaperLib.GroupTheory.BassSerreCyclicJSJTwist.CyclicDehnTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerreCyclicJSJTwist/CyclicDehnTwist.lean) · 39 public theorems · 13 definitions · 1,451 lines

This module specializes Levitt's edge Dehn twist theory (`EdgeDehnTwist`) to amalgamated free products (`Monoid.PushoutI`) and HNN extensions (`HNNExtension`), compares one-edge segment twists with `Monoid.PushoutI.dehnTwist` / `leftDehnTwist`, and proves centralizer, outer-triviality, and infinite-order criteria directly from Britton normal forms (`BrittonNormalForm` and `TauCeti.GroupTheory.PushoutI.Reduced`).

**Public declarations** (extracted from source; the module docstring lists none)

`congrOfMulEquiv`, `congrOfMulEquiv_def`, `congrOfMulEquiv_mk`, `congrOfMulEquiv_apply`, `congrOfMulEquiv_symm`, `preservesSubgroupFamily_iff`, `segmentSpanningTree_isAwayFrom_false`, `segmentSpanningTree_isAwayFrom_true`, `segmentSpanningTree_orientDart_false`, `segmentSpanningTree_orientDart_true`, `segmentSpanningTree_treeShadow_false`, `segmentSpanningTree_treeShadow_true`, `segmentPushoutIBoolEquiv`, `segmentPushoutIBoolEquiv_of_false`, `segmentPushoutIBoolEquiv_of_true`, `segmentPushoutIBoolEquiv_base`, `segmentPushoutIBoolEquiv_symm_of_false`, `segmentPushoutIBoolEquiv_symm_of_true`, `segmentPushoutIBoolEquiv_symm_base`, `segmentEquivBoolPushoutI`, `segmentEquivBoolPushoutI_def`, `segmentEquivBoolPushoutI_of_false`, `segmentEquivBoolPushoutI_of_true`, `segmentEquivBoolPushoutI_symm_of_false`, `segmentEquivBoolPushoutI_symm_of_true`, `orientFalseCast`, `orientFalseCast_def`, `orientTrueCast`, `orientTrueCast_def`, `leftDehnTwist_eq_mulAutCongr_edgeDehnTwist`, `dehnTwist_eq_conj_mul_mulAutCongr_edgeDehnTwist`, `mk'_dehnTwist_eq_congrOfMulEquiv_edgeOuterDehnTwistHom`, `dehnTwist_preservesSubgroupFamily`, `mk'_dehnTwist_mem_subgroupFamilyStabilizer`, `leftDehnTwist_preservesSubgroupFamily`, `mk'_leftDehnTwist_mem_subgroupFamilyStabilizer`, `dehnTwist_preservesSubgroupFamily`, `mk'_dehnTwist_mem_subgroupFamilyStabilizer`, `centralizer_of_false_range_eq`, `centralizer_of_false_eq_of_forall_conj` …

**Literature-linked results**

- *theorem, close match* — Relative subgroup-family invariance, centralizer formulas, and infinite-order criteria for outer Dehn twists on amalgamated free products and HNN extensions. (14 declarations; Rips & Sela 1997)
- *theorem, close match* — Identification of classical one-edge amalgamated Dehn twists with general graph-of-groups edge Dehn twists up to inner automorphisms. (25 declarations; Levitt 2005)

**Sources**: [Cohen & Lustig 1995](https://doi.org/10.1016/0040-9383(94)00038-m), *Very small group actions on R-trees and Dehn twist automorphisms*; [Rips & Sela 1997](https://doi.org/10.2307/2951832), *Cyclic Splittings of Finitely Presented Groups and the Canonical JSJ Decomposition*; [Levitt 2005](https://doi.org/10.1007/s10711-004-1492-1), *Automorphisms of Hyperbolic Groups and Graphs of Groups*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*


### Cyclic Splittings, Compatibility, Refinements, and Cyclic JSJ Trees

`PaperLib.GroupTheory.BassSerreCyclicJSJTwist.CyclicSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerreCyclicJSJTwist/CyclicSplitting.lean) · 91 public theorems · 19 definitions · 1,340 lines

This module develops the Bass–Serre theory of cyclic (and virtually cyclic) splittings and JSJ trees on top of `TauCeti.GTree.IsJSJ` and `TauCeti.GTree.collapse` under standard Lean axioms:

1. **Cyclic subgroup family and virtual abelianity** (`Group.cyclicSubgroupFamily`): subgroup-, conjugation-, and isomorphism-closed family of cyclic subgroups, plus the implication `IsVirtuallyCyclic G → Group.IsVirtuallyAbelian G`.
2. **Pullbacks, cyclic splittings, and one-edge specializations** (`TauCeti.GTree.comapHom`, `TauCeti.GTree.IsCyclicSplitting`, `Monoid.PushoutI.segmentSpanningTree`, `Monoid.PushoutI.segmentBassSerreGTree`, `HNNExtension.loopBassSerreGTree`, `TauCeti.GraphOfGroups.isRelative_cyclic_treeBassSerreGTree`): minimal relative cyclic $G$-trees, closure under `TauCeti.GTree.collapse` and group equivalences, and criteria for segment amalgams, HNN loops, and reconstructed graph-of-groups trees.
3. **Collapses, elliptic compatibility, and common refinements** (`TauCeti.GTree.IsEquivIso`, `TauCeti.GTree.IsCollapseOf`, `TauCeti.GTree.HasCommonRefinement`, `TauCeti.GTree.IsEllipticCompatible`): collapse vs. domination, edge-stabilizer preservation, compatibility under common refinements, and the hyperbolic-edge obstruction `TauCeti.GTree.not_hasCommonRefinement_of_hyperbolic_edge`.
4. **Cyclic JSJ trees** (`Group.IsCyclicJSJTree`): deformation-space invariance, domination characterizations, a rigid-vertex / finite-stabilizer criterion `Group.IsCyclicJSJTree.of_forall_finite_stabilizer`, and concrete witnesses on `ZMod 6`, `Multiplicative ℤ`, and incompatible torus splittings of `Multiplicative (ℤ × ℤ)`.

**Public declarations** (extracted from source; the module docstring lists none)

`cyclicSubgroupFamily`, `cyclicSubgroupFamily_def`, `mem_cyclicSubgroupFamily_iff`, `bot_mem_cyclicSubgroupFamily`, `zpowers_mem_cyclicSubgroupFamily`, `cyclicSubgroupFamily_mono`, `cyclicSubgroupFamily_map_conj`, `cyclicSubgroupFamily_map_mulEquiv`, `IsVirtuallyCyclic.isVirtuallyAbelian`, `comapHom`, `comapHom_def`, `comapHom_smul_vertex`, `comapHom_smul_dart`, `stabilizer_comapHom_vertex`, `stabilizer_comapHom_dart`, `comapHom_isElliptic_iff`, `comapHom_isHyperbolic_iff`, `comapHom_isMinimal_of_surjective`, `IsCyclicSplitting`, `isCyclicSplitting_def`, `isCyclicSplitting_iff`, `IsCyclicSplitting.isMinimal`, `IsCyclicSplitting.isRelative`, `IsCyclicSplitting.isCyclic_stabilizer_dart`, `IsCyclicSplitting.isEllipticSubgroup`, `IsCyclicSplitting.mono_relative`, `IsCyclicSplitting.collapse`, `IsCyclicSplitting.mapGroupEquiv`, `Lifting.isCyclic_stabilizer_dart_of_quotient`, `segmentSpanningTree`, `segmentSpanningTree_darts_nonempty`, `segmentBassSerreGTree`, `segmentBassSerreGTree_def`, `segmentBassSerreGTree_toSerreGraph`, `segmentBassSerreLeftVertex`, `segmentBassSerreLeftVertex_def`, `segmentBassSerreRightVertex`, `segmentBassSerreRightVertex_def`, `segmentBassSerreBaseDart`, `segmentBassSerreBaseDart_def` …

**Literature-linked results**

- *theorem, close match* — Properties of relative cyclic splittings, deformation-space invariance of universally elliptic cyclic JSJ trees, and incompatible cyclic-splitting witnesses. (35 declarations; Rips & Sela 1997)
- *theorem, close match* — Collapse preservation of minimality and peripheral structures, deformation-space dominance, and elliptic-compatibility obstructions to common refinements. (56 declarations; Guirardel & Levitt 2017)

**Sources**: [Rips & Sela 1997](https://doi.org/10.2307/2951832), *Cyclic Splittings of Finitely Presented Groups and the Canonical JSJ Decomposition*; [Guirardel & Levitt 2017](https://arxiv.org/abs/1602.05139), *JSJ decompositions of groups*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*


### Spanning-Tree Edge Orientations, Levitt Edge Dehn Twists, and Virtually Abelian Twist Subgroups

`PaperLib.GroupTheory.BassSerreCyclicJSJTwist.EdgeDehnTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerreCyclicJSJTwist/EdgeDehnTwist.lean) · 66 public theorems · 21 definitions · 1,455 lines

This module develops Levitt's centralizer edge Dehn twist theory on fundamental groups of graphs of groups `π₁Tree 𝔸 T.darts` and outer automorphism groups `MulAut.OutAut (π₁Tree 𝔸 T.darts)`:

1. **Subgroup-family preservation in `MulAut` and `MulAut.OutAut`** (`MulAut.PreservesSubgroupFamily`, `MulAut.subgroupFamilyStabilizer`, `MulAut.OutAut.subgroupFamilyStabilizer`, `QuotientGroup.mk' (MulAut.innerAut G)`), plus `Group.IsVirtuallyAbelian.pi` for finite products of virtually abelian groups.
2. **Spanning-tree orientation and shadow components** (`TauCeti.SerreGraph.SpanningTree.IsAwayFrom`, `orientDart`, `treeShadow`): canonical orientation of tree edges away from a base vertex `v₀` and nesting/disjointness of the resulting connected components.
3. **Levitt edge Dehn twists and virtual-abelian / finite twist subgroups** (`TauCeti.GraphOfGroups.dartDehnTwist`, `edgeDehnTwist`, `edgeDehnTwistHom`, `edgeOuterDehnTwistHom`, `commute_edgeDehnTwist`, `edgeDehnTwist_preservesSubgroupFamily`, `edgeOuterDehnTwistHom_mem_subgroupFamilyStabilizer`, `centralTwistSubgroup`, `centralOuterTwistSubgroup`, `centralizerTwistSubgroup`, `centralizerOuterTwistSubgroup`, `isVirtuallyAbelian_centralizerTwistSubgroup`, `finite_centralizerTwistSubgroup`): covariant Dehn twist homomorphisms for both separating tree edges and non-tree HNN edges, pairwise commutativity across distinct geometric edges, preservation of vertex-group conjugacy classes, commutativity of central twist subgroups, and Levitt's virtual-abelianity and finiteness theorems for finite graphs of groups.

**Public declarations** (extracted from source; the module docstring lists none)

`PreservesSubgroupFamily`, `preservesSubgroupFamily_def`, `preservesSubgroupFamily_iff`, `subgroupFamilyStabilizer`, `subgroupFamilyStabilizer_def`, `mem_subgroupFamilyStabilizer_iff`, `subgroupFamilyStabilizer`, `subgroupFamilyStabilizer_def`, `mk'_mem_subgroupFamilyStabilizer_iff`, `IsVirtuallyAbelian.pi`, `IsAwayFrom`, `isAwayFrom_def`, `isAwayFrom_iff`, `isAwayFrom_or_rev`, `IsAwayFrom.mem_darts`, `IsAwayFrom.not_rev`, `orientDart`, `orientDart_def`, `orientDart_of_mem_of_isAwayFrom`, `orientDart_of_mem_of_not_isAwayFrom`, `orientDart_of_notMem`, `toGeomEdge_orientDart`, `isAwayFrom_orientDart`, `orientDart_injective`, `orientDart_ne_rev_orientDart`, `treeShadow`, `treeShadow_def`, `mem_treeShadow_iff`, `base_notMem_treeShadow`, `tgt_mem_treeShadow_of_isAwayFrom`, `length_path_src_lt_of_mem_treeShadow`, `src_notMem_treeShadow`, `src_mem_treeShadow_iff_tgt_mem`, `treeShadow_subset_of_src_mem`, `treeShadow_inter_dichotomy`, `dartDehnTwist`, `edgeDehnTwist`, `edgeDehnTwist_def`, `dartDehnTwist_one`, `dartDehnTwist_mul` …

**Literature-linked results**

- *theorem, close match* — Tree-shadow dichotomy, pairwise commutation of twists along distinct geometric edges, and relative subgroup-family preservation by edge Dehn twists. (50 declarations; Cohen & Lustig 1995)
- *theorem, exact match* — Abelianness of central edge twist subgroups and virtual abelianness of centralizer edge Dehn twist subgroups when edge centralizers are virtually abelian. (16 declarations; Levitt 2005)

**Sources**: [Levitt 2005](https://doi.org/10.1007/s10711-004-1492-1), *Automorphisms of Hyperbolic Groups and Graphs of Groups*; [Cohen & Lustig 1995](https://doi.org/10.1016/0040-9383(94)00038-m), *Very small group actions on R-trees and Dehn twist automorphisms*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*


### Elliptic–Hyperbolic Dynamics, Axis Translations, Torsion Criteria, and Free Actions

`PaperLib.GroupTheory.BassSerreCyclicJSJTwist.EllipticHyperbolicAxes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerreCyclicJSJTwist/EllipticHyperbolicAxes.lean) · 77 public theorems · 14 definitions · 1,313 lines

Flags: 1 formalization caveat

Develops group transport and subgroup restriction on Serre `G`-trees (`TauCeti.GTree`), tree geodesics, nearest-vertex convex projections, isometric `ℤ`-axis parameterizations (`IsHyperbolic.axisIntEquiv`), pairwise elliptic/hyperbolic translation-length formulas, the signed centralizer axis-translation homomorphism, Serre's torsion and finite-generation fixed-point theorems, Serre's free-action characterization of free groups with Nielsen–Schreier, and non-vacuity witnesses on `GTree.line` and `GTree.cayley (Fin 2)`, all under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`mapGroupEquiv`, `mapGroupEquiv_def`, `mapGroupEquiv_toSerreGraph`, `mapGroupEquiv_smul_vertex`, `mapGroupEquiv_smul_dart`, `mapGroupEquiv_dist`, `mapGroupEquiv_translationLength`, `mapGroupEquiv_isElliptic_iff`, `mapGroupEquiv_isHyperbolic_iff`, `stabilizer_mapGroupEquiv_vertex`, `stabilizer_mapGroupEquiv_dart`, `ofSubgroup`, `ofSubgroup_def`, `ofSubgroup_toSerreGraph`, `ofSubgroup_smul_vertex`, `ofSubgroup_smul_dart`, `ofSubgroup_dist`, `ofSubgroup_translationLength`, `ofSubgroup_isElliptic_iff`, `ofSubgroup_isHyperbolic_iff`, `mem_stabilizer_ofSubgroup_vertex`, `stabilizer_ofSubgroup_vertex`, `stabilizer_ofSubgroup_dart`, `IsTree.geodesicPath`, `IsTree.geodesicPath_def`, `IsTree.geodesicPath_isReduced`, `IsTree.eq_geodesicPath_of_isReduced`, `IsTree.length_geodesicPath`, `IsTree.geodesicPath_self`, `IsTree.reverse_geodesicPath`, `IsTree.reduce_eq_geodesicPath`, `IsTree.homotopic_of_isTree`, `IsTree.existsUnique_dist_le_of_isConvex`, `IsTree.convexProj`, `IsTree.convexProj_def`, `IsTree.convexProj_mem`, `IsTree.dist_convexProj_le`, `IsTree.eq_convexProj_of_dist_le`, `IsTree.convexProj_eq_self`, `IsTree.dist_eq_dist_convexProj_add` …

**Literature-linked results**

- *theorem, exact match* — Uniqueness of tree geodesics and convex projections, hyperbolic axis structure, elliptic fixed-vertex theorems, and Schreier's theorem via free G-trees. (62 declarations; Serre 1980)
- *theorem, close match* — Translation-length additivity under disjoint or coherently overlapping axes, signed translation homomorphisms on centralizers, and centralizer trichotomy for hyperbolic elements. (15 declarations; Bowditch 1998)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Bowditch 1998](https://doi.org/10.1007/bf02392898), *Cut points and canonical splittings of hyperbolic groups*


### Canonical Witnesses for Cyclic Splittings, `SL(2, ℤ)`, and `F₂ *_{ℤ} F₂` Dehn Twists

`PaperLib.GroupTheory.BassSerreCyclicJSJTwist.ModularTwistWitness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerreCyclicJSJTwist/ModularTwistWitness.lean) · 34 public theorems · 19 definitions · 1,478 lines

This module constructs non-vacuity and sharpness witnesses for `CyclicSplitting`, `EdgeDehnTwist`, and `CyclicDehnTwist` on genuine canonical groups:

1. **Modular Amalgam `SL(2, ℤ) ≃* (ℤ/4ℤ) *_{ℤ/2ℤ} (ℤ/6ℤ)`**: exhibits the Bass–Serre `(4, 6; 2)` biregular cyclic JSJ tree of `SL(2, ℤ)` with vertex stabilizers of orders `4` and `6`, elliptic torsion generators (`S`, `T * S`), the hyperbolic Anosov matrix `!![2, 1; 1, 1]` of translation length `4`, finite centralizer twist subgroups, and a nontrivial order-`2` inner `edgeDehnTwist` with trivial outer class at `Group.sl2zLeftTwistParam`.
2. **Free-by-Free Amalgam `F₂ *_{[a, b]} F₂`**: exhibits a genuine cyclic splitting over `ℤ` with hyperbolic element `of false a * of true a` of translation length `2`, an infinite-order outer Dehn twist via `Monoid.PushoutI.not_isOfFinOrder_mk'_dehnTwist_of_not_isOfFinOrder` at `Group.freeGroupCommTwistParam`, and virtually abelian centralizer twist subgroups via `IsFreeGroup.isMulCommutative_centralizer`.

**Public declarations** (extracted from source; the module docstring lists none)

`sl2zLeftMap`, `sl2zLeftMap_def`, `sl2zLeftMap_apply`, `sl2zLeftMap_ofAdd_one`, `sl2zLeftMap_injective`, `sl2zLeftMap_range_ne_top`, `sl2zRightMap`, `sl2zRightMap_def`, `sl2zRightMap_apply`, `sl2zRightMap_ofAdd_one`, `sl2zRightMap_injective`, `sl2zRightMap_range_ne_top`, `sl2zAmalgamEquiv`, `sl2zAmalgamEquiv_def`, `sl2zAmalgamEquiv_of_false`, `sl2zAmalgamEquiv_of_true`, `sl2zAmalgamEquiv_symm_S`, `sl2zAmalgamEquiv_symm_TS`, `sl2zAmalgamTree`, `sl2zAmalgamTree_def`, `sl2zAmalgamTree_toSerreGraph`, `isCyclicSplitting_sl2zAmalgamTree`, `sl2zHyperbolicMatrix`, `sl2zHyperbolicMatrix_def`, `sl2zHyperbolic_translationLength`, `sl2zLeftTwistParam`, `sl2zLeftTwistParam_def`, `sl2zLeftTwistParam_coe`, `sl2zInnerTwist_nontrivial_outer_one`, `freeGroupComm`, `freeGroupComm_def`, `freeGroupComm_ne_one`, `not_isOfFinOrder_freeGroupComm`, `freeGroupAmalgamBaseMap`, `freeGroupAmalgamBaseMap_def`, `freeGroupAmalgamBaseMap_apply`, `freeGroupAmalgamBaseMap_injective`, `freeGroupAmalgamSplit`, `isCyclicSplitting_freeGroupAmalgamSplit`, `freeGroupCommTwistParam` …

**Literature-linked results**

- *theorem, close match* — Verification of the cyclic Bass–Serre splitting of SL(2, ℤ), hyperbolic translation length, and nontrivial inner Dehn twist with trivial outer class. (23 declarations; Serre 1980)
- *theorem, close match* — Nontriviality, reduced-word witnesses, and infinite-order outer Dehn twists on the cyclic amalgam F₂ *_{⟨[a,b]⟩} F₂. (11 declarations; Rips & Sela 1997)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Rips & Sela 1997](https://doi.org/10.2307/2951832), *Cyclic Splittings of Finitely Presented Groups and the Canonical JSJ Decomposition*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Spanning-Tree Normal Words, Higgins-Britton Normal Forms, and Cyclic Reduction

`PaperLib.GroupTheory.BassSerreCyclicJSJTwist.NormalWord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerreCyclicJSJTwist/NormalWord.lean) · 68 public theorems · 9 definitions · 988 lines

This module develops spanning-tree independence and `PathGroup` compatibility for fundamental groups of graphs of groups `π₁(𝔸, T)`, edge-group embeddings and adjacent vertex-group intersections, Higgins-Britton normal-word bijections on `π₁Tree`, and concatenation, powers, cyclic reduction, infinite-order criteria, and conjugacy reduction on `TauCeti.GraphOfGroups.AlternatingPath`, all proved under standard Lean axioms.

**Main declarations**

- `TauCeti.SerreGraph.SpanningTree.π₁TreeEquiv_changeBase`, `TauCeti.SerreGraph.SpanningTree.π₁TreeEquiv_edge_of_mem`, `TauCeti.SerreGraph.SpanningTree.π₁TreeEquiv_comp_pathGroupEquivTreePresentation`: basepoint change, tree-dart evaluation, and compatibility with `PathGroup` for `π₁TreeEquiv`.
- `TauCeti.GraphOfGroups.π₁.dartEdgeHom`, `TauCeti.GraphOfGroups.π₁.inf_range_vertexHom_ofDart`, `TauCeti.GraphOfGroups.π₁.inf_range_vertexHom_cons_ofDart`, `TauCeti.GraphOfGroups.π₁Tree.edgeHom`, `TauCeti.GraphOfGroups.π₁Tree.inf_range_of_edge_conj`, `TauCeti.GraphOfGroups.π₁Tree.normalWordEquiv`, `TauCeti.GraphOfGroups.π₁Tree.existsUnique_normalWord`, `TauCeti.GraphOfGroups.π₁Tree.mem_range_of_iff_normalWord_length_zero`, `TauCeti.GraphOfGroups.AlternatingPath.IsReduced.toπ₁Tree_ne_one`: edge-group embeddings, adjacent vertex-group intersections, and Higgins-Britton reduced normal-form theorems on `π₁Tree`.
- `TauCeti.GraphOfGroups.AlternatingPath.head`, `mulHead`, `append`, `pow`, `TauCeti.GraphOfGroups.AlternatingPath.IsCyclicallyReduced`, `TauCeti.GraphOfGroups.AlternatingPath.exists_isCyclicallyReduced_conj`, `TauCeti.GraphOfGroups.π₁Tree.exists_isCyclicallyReduced_conj`: alternating-path concatenation, powers, cyclic reduction, infinite-order criteria, and conjugacy reduction.

**Literature-linked results**

- *theorem, exact match* — Existence and uniqueness of transversal normal words in graph-of-groups fundamental groups and injectivity of vertex and edge group embeddings. (22 declarations; Serre 1980)
- *theorem, close match* — Reduced concatenation calculus, cyclic reduction conjugacy, and infinite-order criteria for cyclically reduced alternating loops. (46 declarations; Higgins 1976)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Higgins 1976](https://doi.org/10.1112/jlms/s2-13.1.145), *The Fundamental Groupoid of a Graph of Groups*


### Normal-Word Hyperbolicity and Reconstructed Levitt Dehn Twists

`PaperLib.GroupTheory.BassSerreCyclicJSJTwist.SplittingTwistSynthesis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerreCyclicJSJTwist/SplittingTwistSynthesis.lean) · 11 public theorems · 2 definitions · 340 lines

This module develops two Bass–Serre and outer-automorphism synthesis results:

1. **Normal Words vs. Elliptic–Hyperbolic Dynamics** (`PaperLib.GraphOfGroups`): characterizes elliptic elements on `𝔸.treeBassSerreGTree T a` as conjugates of vertex-group elements, proves that every positive-length cyclically reduced closed alternating path acts hyperbolically on `𝔸.treeBassSerreGTree T a`, and combines conjugacy reduction with the elliptic/hyperbolic dichotomy.
2. **Reconstructed Bass–Serre Twist Subgroups** (`PaperLib.GTree.Lifting`): transports Levitt's `centralizerTwistSubgroup` and `centralizerOuterTwistSubgroup` across Bass–Serre reconstruction `L.treeπ₁Equiv : π₁Tree L.quotientGraphOfGroups L.tree.darts ≃* G` into `MulAut G` and `MulAut.OutAut G`, proving preservation of the full vertex-stabilizer family of `T` up to conjugation, virtual abelianity, and finiteness criteria for finite quotients.

**Public declarations** (extracted from source; the module docstring lists none)

`treeBassSerreGTree_isElliptic_iff_isConj_of`, `AlternatingPath.IsCyclicallyReduced.isHyperbolic_treeBassSerreGTree`, `π₁Tree.isElliptic_or_exists_cyclicallyReduced_isHyperbolic`, `centralizerTwistSubgroup_le_subgroupFamilyStabilizer`, `centralizerOuterTwistSubgroup_le_subgroupFamilyStabilizer`, `reconstructedTwistSubgroup`, `mem_reconstructedTwistSubgroup_iff`, `reconstructedOuterTwistSubgroup`, `mem_reconstructedOuterTwistSubgroup_iff`, `reconstructedTwistSubgroup_le_subgroupFamilyStabilizer`, `reconstructedOuterTwistSubgroup_le_subgroupFamilyStabilizer`, `isVirtuallyAbelian_reconstructedTwistSubgroup`, `finite_reconstructedTwistSubgroup`

**Literature-linked results**

- *theorem, close match* — Elliptic-versus-hyperbolic classification in Bass–Serre fundamental groups via vertex-group conjugacy and cyclically reduced loops. (3 declarations; Serre 1980)
- *theorem, close match* — Virtual abelianness and peripheral-family stabilization of reconstructed edge-twist subgroups for Bass–Serre splittings. (8 declarations; Levitt 2005)

**Sources**: [Levitt 2005](https://doi.org/10.1007/s10711-004-1492-1), *Automorphisms of Hyperbolic Groups and Graphs of Groups*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*


### Universal Bass–Serre Trees, Quotient Isomorphisms, and Vertex Valence

`PaperLib.GroupTheory.BassSerreCyclicJSJTwist.UniversalTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BassSerreCyclicJSJTwist/UniversalTree.lean) · 41 public theorems · 12 definitions · 804 lines

For an arbitrary graph of groups `𝔸 : GraphOfGroups.{u, v, w, x} Γ` over a Serre graph `Γ`, base vertex `a : Γ.V`, and spanning tree `T : Γ.SpanningTree`, this module extends the canonical upstream Bass–Serre tree `TauCeti.GraphOfGroups.bassSerreTree` (`TauCeti.GroupTheory.GraphOfGroups.BassSerreTree`):

1. Pulls back `bassSerreTree 𝔸 a` to the spanning-tree fundamental group `π₁Tree 𝔸 T.darts` (`treeBassSerreGTree`, `treeVertexMk`, `treeDartMk`, `treeBaseVertex`, `treeBaseDart`), proving stabilizer and orbit characterizations and the quotient graph isomorphism `treeQuotientIso : (𝔸.treeBassSerreGTree T a).quotient.Iso Γ`.
2. Constructs the local incident-dart bijection `bassSerreIncidentDartEquiv` and proves the coset-index vertex-valence formulas `natCard_bassSerreIncidentDarts` and `card_bassSerreIncidentDarts`.
3. Constructs Serre's `(2, 3)`-biregular Bass–Serre tree for the amalgamated product `ZMod 4 *_{ZMod 2} ZMod 6`.

**Public declarations** (extracted from source; the module docstring lists none)

`bassSerreTree_vertex_induction_on`, `bassSerreTree_dart_induction_on`, `bassSerreVertex_eq_iff`, `bassSerreDart_eq_dart_iff`, `orbit_bassSerreTreeVertex_eq_iff`, `orbit_bassSerreTreeDart_eq_iff`, `treeBassSerreGTree`, `treeBassSerreGTree_def`, `treeBassSerreGTree_toSerreGraph`, `treeBassSerreGTree_smul_vertex`, `treeBassSerreGTree_smul_dart`, `treeVertexMk`, `treeVertexMk_def`, `treeDartMk`, `treeDartMk_def`, `treeBassSerre_src_mk`, `treeBassSerre_tgt_mk`, `treeBassSerre_rev_mk`, `treeBassSerreGTree_smul_vertex_mk`, `treeBassSerreGTree_smul_dart_mk`, `treeBaseVertex`, `treeBaseVertex_def`, `bassSerreProjection_mapV_treeBaseVertex`, `treeBaseDart`, `treeBaseDart_def`, `bassSerreProjection_mapE_treeBaseDart`, `treeBassSerre_src_baseDart`, `treeBassSerre_tgt_baseDart`, `treeBassSerre_tgt_baseDart_of_mem`, `treeBassSerre_rev_baseDart`, `treeBassSerre_rev_baseDart_of_mem`, `stabilizer_treeVertexMk`, `stabilizer_treeBaseVertex`, `stabilizer_treeBaseDart`, `orbit_treeBassSerreVertex_eq_iff`, `orbit_treeBassSerreDart_eq_iff`, `treeQuotientIso`, `treeQuotientIso_toHom_comp_quotientMap`, `treeQuotientIso_equivV_quotientMap`, `treeQuotientIso_equivE_quotientMap` …

**Literature-linked results**

- *theorem, exact match* — Vertex and dart stabilizer identifications, orbit-coset bijections, and quotient recovery for the universal Bass–Serre tree. (36 declarations; Serre 1980)
- *theorem, close match* — Index-sum degree formulas for incident darts in Bass–Serre trees and explicit biregular (2, 3)-tree witnesses. (5 declarations; Bass 1993)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Bass 1993](https://doi.org/10.1016/0022-4049(93)90085-8), *Covering theory for graphs of groups*


