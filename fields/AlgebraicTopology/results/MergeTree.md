# Merge Tree

Area `PaperLib.AlgebraicTopology.MergeTree` of DeepMind's PaperLib: 6 modules, 365 public theorems, 111 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Barcode` | 87 | Extended Persistence Barcodes, Bottleneck Distance, and Mendelsohn–Dulmage Matchings |
| `Basic` | 107 | Merge Trees: Geometric Realization, Partial Order, Shift Flow, and Isomorphism Space |
| `BottleneckStability` | 20 | Bottleneck Stability of Cellular Merge Trees |
| `ElderRule` | 72 | The Elder Rule for Cellular Merge Trees |
| `Interleaving` | 36 | Merge Tree Interleavings, Interleaving Distance, Metric Space `MT`, and `δ`-Good Maps |
| `Labeled` | 43 | Labeled Merge Trees, Cophenetic Matrices, and Intrinsic Metric Equality |

### Extended Persistence Barcodes, Bottleneck Distance, and Mendelsohn–Dulmage Matchings

`PaperLib.AlgebraicTopology.MergeTree.Barcode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/MergeTree/Barcode.lean) · 87 public theorems · 21 definitions · 1,182 lines

Flags: 1 formalization caveat

This module develops extended persistence barcodes (finite and infinite birth–death intervals in $\mathbb{R} \times (\mathbb{R} \cup \{\infty\})$), partial matchings between multisets of intervals, the extended bottleneck pseudometric $d_B$, attainment of optimal matchings by finiteness, the finiteness criterion via equal infinite-bar multiplicities, the Mendelsohn–Dulmage theorem for finite partial equivalences and barcodes, and concrete benchmark witnesses.

**Main declarations**

- `AlgebraicTopology.ExtendedPersistence.BarcodeInterval`, `AlgebraicTopology.ExtendedPersistence.BarcodeInterval.length`, `AlgebraicTopology.ExtendedPersistence.BarcodeInterval.diagCost`, `AlgebraicTopology.ExtendedPersistence.intervalDist`: extended persistence intervals, length, diagonal cost, and extended $L^\infty$ distance.
- `AlgebraicTopology.ExtendedPersistence.Barcode`, `AlgebraicTopology.ExtendedPersistence.Barcode.infiniteCount`, `AlgebraicTopology.ExtendedPersistence.Barcode.finitePart`, `AlgebraicTopology.ExtendedPersistence.PartialMatching`, `AlgebraicTopology.ExtendedPersistence.PartialMatching.cost`: multiset barcodes, infinite-bar count, partial matchings, and bottleneck matching cost.
- `AlgebraicTopology.ExtendedPersistence.bottleneckDist`, `AlgebraicTopology.ExtendedPersistence.exists_partialMatching_cost_eq`, `AlgebraicTopology.ExtendedPersistence.bottleneckDist_self`, `AlgebraicTopology.ExtendedPersistence.bottleneckDist_comm`, `AlgebraicTopology.ExtendedPersistence.bottleneckDist_triangle`, `AlgebraicTopology.ExtendedPersistence.bottleneckDist_lt_top_of_infiniteCount_eq`, `AlgebraicTopology.ExtendedPersistence.bottleneckDist_eq_top_of_infiniteCount_ne`, `AlgebraicTopology.ExtendedPersistence.bottleneckRealDist`: optimal matching attainment, extended pseudometric laws, finiteness characterization, and real-valued bottleneck distance.
- `AlgebraicTopology.ExtendedPersistence.exists_pequiv_covering_of_two_injections`, `AlgebraicTopology.ExtendedPersistence.exists_partialMatching_of_two_injections`: finite Mendelsohn–Dulmage covering theorem for `PEquiv` and its barcode partial-matching corollary.

**Literature-linked results**

- *theorem, close match* — Attainment of optimal bottleneck matchings, extended pseudometric triangle inequality, and finiteness criterion via equal infinite-bar counts. (3 declarations; Cohen-Steiner, Edelsbrunner & Harer 2006)
- *theorem, exact match* — Mendelsohn–Dulmage theorem producing a partial bijection covering given domain/codomain subsets from two opposing injections, with application to barcode bottleneck bounds. (3 declarations; Mendelsohn & Dulmage 1958)

**Sources**: [Cohen-Steiner, Edelsbrunner & Harer 2009](https://doi.org/10.1007/s10208-008-9038-9), *Extending Persistence Using Poincaré and Lefschetz Duality*; [Cohen-Steiner, Edelsbrunner & Harer 2006](https://doi.org/10.1007/s00454-006-1276-5), *Stability of Persistence Diagrams*; [Mendelsohn & Dulmage 1958](https://doi.org/10.4153/cjm-1958-027-8), *Some Generalizations of the Problem of Distinct Representatives*; [Edelsbrunner & Harer 2010](https://openalex.org/W3140579943), *Computational Topology: An Introduction*; [Dulmage & Mendelsohn 1958](https://doi.org/10.4153/cjm-1958-052-0), *Coverings of Bipartite Graphs*


### Merge Trees: Geometric Realization, Partial Order, Shift Flow, and Isomorphism Space

`PaperLib.AlgebraicTopology.MergeTree.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/MergeTree/Basic.lean) · 107 public theorems · 38 definitions · 1,481 lines

This module develops cellular merge trees over finite combinatorial trees: geometric tree realization (`isMetricTree_toUnitMetricGraph`, `isRealTree_toUnitMetricGraph`, `compactSpace_toUnitMetricGraph`), the wedge carrier `MergeTreeSpace` with its shortest-path metric and quotient topology, `MergeTree` and sublevel compactness, the ancestor `PartialOrder`, jointly continuous shift flow `iShift`, semilattice `lca`/`lcaFinset`, finite `leaves`/`branchPoints`/ `criticalValues`, local ancestor neighborhoods, height-preserving homeomorphisms `Iso`, vertex reindexing `reindex`, isomorphism moduli `MT`, constructive builder `ofRootedHeights`, and a 3-leaf witness on `Fin 4`.

**Main declarations**

- `AlgebraicTopology.isMetricTree_toUnitMetricGraph`, `AlgebraicTopology.isRealTree_toUnitMetricGraph`, `AlgebraicTopology.tripodCenter`, `AlgebraicTopology.compactSpace_toUnitMetricGraph`, `AlgebraicTopology.MergeTreeSpace`
- `AlgebraicTopology.MergeTreeSpace.toTree`, `AlgebraicTopology.MergeTreeSpace.toRay`, `AlgebraicTopology.MergeTreeSpace.projTree`, `AlgebraicTopology.MergeTreeSpace.projRay`, `AlgebraicTopology.MergeTreeSpace.continuous_iff_comp_toTree_toRay`
- `AlgebraicTopology.MergeTree`, `AlgebraicTopology.MergeTree.isCompact_sublevel`, `AlgebraicTopology.MergeTree.le`, `AlgebraicTopology.MergeTree.iShift`, `AlgebraicTopology.MergeTree.lca`, `AlgebraicTopology.MergeTree.lcaFinset`, `AlgebraicTopology.MergeTree.IsLeaf`, `AlgebraicTopology.MergeTree.IsBranchPoint`
- `AlgebraicTopology.MergeTree.leaves`, `AlgebraicTopology.MergeTree.branchPoints`, `AlgebraicTopology.MergeTree.criticalValues`, `AlgebraicTopology.MergeTree.Iso`, `AlgebraicTopology.MergeTree.reindex`, `AlgebraicTopology.MergeTree.ofRootedHeights`
- `AlgebraicTopology.MT`, `AlgebraicTopology.MergeTree.toMT`, `AlgebraicTopology.MT.numLeaves`, `AlgebraicTopology.MT.subspace`, `AlgebraicTopology.starThreeLeafTree`, `AlgebraicTopology.trivialOneLeafTree`, `AlgebraicTopology.instNontrivialMT`

**Literature-linked results**

- *theorem, close match* — Real-tree metric structure, compactness, unique tripod centers, and isomorphism characterization on the merge tree moduli space. (4 declarations; Gasparovic, Munch, Oudot et al. 2024)

**Sources**: [Gasparovic, Munch, Oudot et al. 2024](https://doi.org/10.1007/s44007-024-00143-9), *Intrinsic Interleaving Distance for Merge Trees*; [Edelsbrunner & Harer 2010](https://openalex.org/W3140579943), *Computational Topology: An Introduction*


### Bottleneck Stability of Cellular Merge Trees

`PaperLib.AlgebraicTopology.MergeTree.BottleneckStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/MergeTree/BottleneckStability.lean) · 20 public theorems · 5 definitions · 731 lines

Flags: states conjecture(s)

This module proves bottleneck stability of the Elder Rule persistence barcode for finite cellular merge trees with respect to the interleaving distance under standard Lean axioms, together with sharp leaf-count bounds, the one-leaf intrinsic subspace base case, and canonical open geodesic conjectures on the merge tree moduli space `MT`.

**Main declarations**

- `AlgebraicTopology.cophDeath`, `AlgebraicTopology.diag_le_cophDeath`, `AlgebraicTopology.cophInterval`, `AlgebraicTopology.cophBarcodeWith`: cophenetic matrix Elder Rule barcode along an index permutation.
- `AlgebraicTopology.LabeledMergeTree.bottleneckDist_cophBarcodeWith_eq_zero`, `AlgebraicTopology.LabeledMergeTree.bottleneckDist_le_labeledInterleavingDist`, `AlgebraicTopology.MergeTree.bottleneckDist_le_interleavingDist`, `AlgebraicTopology.MergeTree.bottleneckRealDist_le_interleavingDist`, `AlgebraicTopology.MT.bottleneckPseudoMetric_dist_le_dist`: labeled bridge and bottleneck stability of the Elder Rule barcode.
- `AlgebraicTopology.MT.one_le_numLeaves`, `AlgebraicTopology.MT.subspace_zero_eq_empty`, `AlgebraicTopology.MT.not_exists_numLeaves_zero`, `AlgebraicTopology.MT.OptimalGeodesicLeafBoundConjecture`, `AlgebraicTopology.MT.RestrictedIntrinsicGapConjecture`, `AlgebraicTopology.MT.not_exists_path_subspace_of_numLeaves_one_right`, `AlgebraicTopology.MT.subspace_one_intrinsicDist_eq`: leaf bounds, open geodesic conjectures, and one-leaf intrinsic isometry.

**Literature-linked results**

- *theorem, close match* — Bottleneck stability d_B(B(T₁), B(T₂)) ≤ d_I(T₁, T₂) of the Elder Rule barcode of cellular merge trees under the interleaving distance. (5 declarations; Beers & Grindstaff 2025)
- *conjecture, exact match* — Open conjectures on optimal geodesic leaf-count bounds and intrinsic subspace distance gaps on the merge tree moduli space MT. (2 declarations; Beers & Grindstaff 2025)

**Sources**: [Beers & Grindstaff 2025](https://arxiv.org/abs/2509.02755), *Intrinsic Bottleneck Distance for Merge Trees*; [Gasparovic, Munch, Oudot et al. 2024](https://doi.org/10.1007/s44007-024-00143-9), *Intrinsic Interleaving Distance for Merge Trees*


### The Elder Rule for Cellular Merge Trees

`PaperLib.AlgebraicTopology.MergeTree.ElderRule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/MergeTree/ElderRule.lean) · 72 public theorems · 18 definitions · 1,448 lines

This module formalizes the Elder Rule assigning a canonical extended persistence barcode to any finite cellular merge tree `T : MergeTree V`. Starting from monotone leaf orderings `MonoLeafOrder T`, we construct the elder death point `T.elderDeath ord i hi` for each non-initial leaf index `i > 0`, characterize it as the unique ancestor above `ord i` and some earlier leaf minimizing height, prove that the elder death points exhaust all branch points of `T`, and define the ordered barcode `T.elderBarcodeWith ord`.

**Main declarations**

- `AlgebraicTopology.MergeTree.MonoLeafOrder`, `AlgebraicTopology.MergeTree.MonoLeafOrder.leavesEquiv`, `AlgebraicTopology.MergeTree.MonoLeafOrder.indexOf`, `AlgebraicTopology.MergeTree.MonoLeafOrder.ofOrderKey`, `AlgebraicTopology.MergeTree.MonoLeafOrder.monotone_ofOrderKey`, `AlgebraicTopology.MergeTree.defaultMonoLeafOrder`, `AlgebraicTopology.MergeTree.exists_monoLeafOrder`, `AlgebraicTopology.MergeTree.MonoLeafOrder.ofIso`, `AlgebraicTopology.MergeTree.MonoLeafOrder.perm`, `AlgebraicTopology.MergeTree.MonoLeafOrder.swap`, `AlgebraicTopology.MergeTree.MonoLeafOrder.swapAdjacent`: monotone leaf orderings and operations.
- `AlgebraicTopology.MergeTree.elderDeath`, `AlgebraicTopology.MergeTree.le_elderDeath`, `AlgebraicTopology.MergeTree.exists_lt_le_elderDeath`, `AlgebraicTopology.MergeTree.elderDeath_le_of_le`, `AlgebraicTopology.MergeTree.toFun_le_toFun_elderDeath`, `AlgebraicTopology.MergeTree.existsUnique_elderDeath`, `AlgebraicTopology.MergeTree.isBranchPoint_elderDeath`, `AlgebraicTopology.MergeTree.exists_elderDeath_eq_of_isBranchPoint`: elder death points and branch-point correspondence.
- `AlgebraicTopology.ExtendedPersistence.BarcodeInterval.shift`, `AlgebraicTopology.MergeTree.elderInterval`, `AlgebraicTopology.MergeTree.elderBarcodeWith`, `AlgebraicTopology.MergeTree.elderBarcodeWith_swapAdjacent`, `AlgebraicTopology.MergeTree.elderBarcodeWith_eq_of_eq`, `AlgebraicTopology.MergeTree.elderBarcode`, `AlgebraicTopology.MergeTree.elderBarcode_eq_elderBarcodeWith`, `AlgebraicTopology.MergeTree.elderBarcode_card`, `AlgebraicTopology.MergeTree.elderBarcode_infiniteCount`, `AlgebraicTopology.MergeTree.Iso.elderBarcode_eq`, `AlgebraicTopology.MergeTree.elderBarcode_shiftHeight`: elder barcode and invariance theorems.
- `AlgebraicTopology.MT.elderBarcode`, `AlgebraicTopology.toMT_elderBarcode`, `AlgebraicTopology.MT.bottleneckPseudoMetric`, `AlgebraicTopology.MT.bottleneckPseudoMetric_dist`, `AlgebraicTopology.trivialOneLeafTree_elderBarcode`, `AlgebraicTopology.starThreeLeafTree_elderBarcode`, `AlgebraicTopology.bottleneckPseudoMetric_dist_trivialOneLeafTree_starThreeLeafTree`: moduli barcode, bottleneck pseudometric, and concrete witnesses.

**Literature-linked results**

- *theorem, close match* — Uniqueness of elder death branch points, order-independence of the Elder Rule barcode under equal-height leaf swaps, and merge-tree isomorphism invariance. (4 declarations; Beers & Grindstaff 2025)

**Sources**: [Edelsbrunner & Harer 2010](https://openalex.org/W3140579943), *Computational Topology: An Introduction*; [Beers & Grindstaff 2025](https://arxiv.org/abs/2509.02755), *Intrinsic Bottleneck Distance for Merge Trees*; [Gasparovic, Munch, Oudot et al. 2024](https://doi.org/10.1007/s44007-024-00143-9), *Intrinsic Interleaving Distance for Merge Trees*


### Merge Tree Interleavings, Interleaving Distance, Metric Space `MT`, and `δ`-Good Maps

`PaperLib.AlgebraicTopology.MergeTree.Interleaving` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/MergeTree/Interleaving.lean) · 36 public theorems · 7 definitions · 882 lines

This module develops `ε`-interleavings between finite cellular merge trees, their algebraic calculus (`symm`, `trans`, `weaken`, shift-flow commutation, and correspondence with `Iso` at `ε = 0`), finite upper bounds, the interleaving distance `interleavingDist`, compactness attainment of optimal interleavings (`exists_isInterleaving_of_interleavingDist`), the `MetricSpace` structure on isomorphism classes `MT`, concrete distance witnesses, and `δ`-good maps in the sense of Touli–Wang (2022).

**Main declarations**

- `AlgebraicTopology.MergeTree.continuous_iShift_const`, `AlgebraicTopology.MergeTree.IsInterleaving`, `AlgebraicTopology.MergeTree.IsInterleaving.monotone_fwd`, `AlgebraicTopology.MergeTree.IsInterleaving.monotone_bwd`, `AlgebraicTopology.MergeTree.IsInterleaving.comm_iShift_fwd`, `AlgebraicTopology.MergeTree.IsInterleaving.comm_iShift_bwd`, `AlgebraicTopology.MergeTree.IsInterleaving.symm`, `AlgebraicTopology.MergeTree.IsInterleaving.trans`, `AlgebraicTopology.MergeTree.IsInterleaving.weaken`, `AlgebraicTopology.MergeTree.Iso.isInterleaving`, `AlgebraicTopology.MergeTree.IsInterleaving.toIso`, `AlgebraicTopology.MergeTree.exists_isInterleaving_upper_bound`
- `AlgebraicTopology.MergeTree.interleavingDist`, `AlgebraicTopology.MergeTree.interleavingDist_nonneg`, `AlgebraicTopology.MergeTree.interleavingDist_le`, `AlgebraicTopology.MergeTree.interleavingDist_self`, `AlgebraicTopology.MergeTree.interleavingDist_symm`, `AlgebraicTopology.MergeTree.interleavingDist_triangle`, `AlgebraicTopology.MergeTree.exists_isInterleaving_of_lt`, `AlgebraicTopology.MergeTree.exists_isInterleaving_of_interleavingDist`, `AlgebraicTopology.MergeTree.exists_isInterleaving_of_le`, `AlgebraicTopology.MergeTree.interleavingDist_eq_zero_iff_nonempty_iso`, `AlgebraicTopology.MergeTree.Iso.interleavingDist_eq_left`, `AlgebraicTopology.MergeTree.Iso.interleavingDist_eq_right`
- `AlgebraicTopology.MT.dist`, `AlgebraicTopology.instMetricSpaceMT`, `AlgebraicTopology.toMT_dist_eq`, `AlgebraicTopology.MergeTree.shiftHeight`, `AlgebraicTopology.MergeTree.shiftHeightHomeomorph`, `AlgebraicTopology.MergeTree.interleavingDist_shiftHeight_eq`, `AlgebraicTopology.MergeTree.interleavingDist_shiftHeight_left`, `AlgebraicTopology.starThreeLeafTree_shiftHeight_dist`, `AlgebraicTopology.trivialOneLeafTree_toMT_ne_starThreeLeafTree`, `AlgebraicTopology.dist_pos_trivialOneLeafTree_starThreeLeafTree`
- `AlgebraicTopology.MergeTree.IsGoodMap`, `AlgebraicTopology.MergeTree.IsInterleaving.isGoodMap_fwd`

**Literature-linked results**

- *theorem, close match* — Metric properties, compactness attainment of optimal interleavings, and faithfulness d_I(T₁, T₂) = 0 ↔ T₁ ≅ T₂ on MT. (3 declarations; Gasparovic, Munch, Oudot et al. 2024)

**Sources**: [Gasparovic, Munch, Oudot et al. 2024](https://doi.org/10.1007/s44007-024-00143-9), *Intrinsic Interleaving Distance for Merge Trees*; [Edelsbrunner & Harer 2010](https://openalex.org/W3140579943), *Computational Topology: An Introduction*


### Labeled Merge Trees, Cophenetic Matrices, and Intrinsic Metric Equality

`PaperLib.AlgebraicTopology.MergeTree.Labeled` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/MergeTree/Labeled.lean) · 43 public theorems · 22 definitions · 1,441 lines

This module develops labeled merge trees `LabeledMergeTree`, their induced cophenetic matrices and labeled interleaving distance $d_{\mathrm{I}}^{\mathrm{L}}$, the characterization of cophenetic (reverse-ultrametric) matrices `Matrix.IsCopheneticMatrix`, the minimax Floyd–Warshall subdominant ultrametric projection `Matrix.subdominantUltrametric`, constructive realization of cophenetic matrices as cellular merge trees `treeOfCopheneticMatrix`, the upper bound $d_{\mathrm{I}} \le d_{\mathrm{I}}^{\mathrm{L}}$, $1$-Lipschitz paths in $\mathrm{MT}_n$ from convex combinations of cophenetic matrices, labeled reductions from $\delta$-good maps and $\delta$-interleavings, and the global equality $d_{\mathrm{I}} = \widehat{d}_{\mathrm{I}}$ with geodesic realization in $\mathrm{MT}_{n+m}$ (Gasparovic et al. 2025).

**Main declarations**

- `Matrix.IsCopheneticMatrix`, `Matrix.isCopheneticMatrix_iff`, `Matrix.subdominantUltrametric`, `Matrix.abs_sub_subdominantUltrametric_le`, `Matrix.isCopheneticMatrix_subdominantUltrametric`, `Matrix.IsCopheneticMatrix.subdominantUltrametric_eq`
- `AlgebraicTopology.LabeledMergeTree`, `AlgebraicTopology.LabeledMergeTree.pos_n`, `AlgebraicTopology.LabeledMergeTree.leaves_card_le`, `AlgebraicTopology.LabeledMergeTree.copheneticMatrix`, `AlgebraicTopology.LabeledMergeTree.copheneticMatrix_isCopheneticMatrix`, `AlgebraicTopology.LabeledMergeTree.labeledInterleavingDist`
- `AlgebraicTopology.ClusterVertex`, `AlgebraicTopology.treeOfCopheneticMatrix`, `AlgebraicTopology.labeledOfCopheneticMatrix`, `AlgebraicTopology.copheneticMatrix_labeledOfCopheneticMatrix`
- `AlgebraicTopology.LabeledMergeTree.interleavingDist_le_labeledInterleavingDist`, `AlgebraicTopology.LabeledMergeTree.exists_lip_path_toMT_subspace_of_labeled`, `AlgebraicTopology.LabeledMergeTree.nonempty_iso_of_copheneticMatrix_eq`
- `AlgebraicTopology.MergeTree.exists_labeled_of_isGoodMap`, `AlgebraicTopology.MergeTree.exists_labeled_of_isInterleaving`, `AlgebraicTopology.MergeTree.exists_labeled_eq_interleavingDist`
- `AlgebraicTopology.intrinsicDist_eq_dist_MT`, `AlgebraicTopology.exists_isIntrinsicGeodesic_MT_subspace`

**Literature-linked results**

- *theorem, exact match* — Bijection between labeled merge trees and cophenetic matrices, realization of d_I via optimal leaf labelings, intrinsic metric equality, and geodesic existence on MT. (6 declarations; Gasparovic, Munch, Oudot et al. 2024)

**Sources**: [Gasparovic, Munch, Oudot et al. 2024](https://doi.org/10.1007/s44007-024-00143-9), *Intrinsic Interleaving Distance for Merge Trees*; [Beers & Grindstaff 2025](https://arxiv.org/abs/2509.02755), *Intrinsic Bottleneck Distance for Merge Trees*


