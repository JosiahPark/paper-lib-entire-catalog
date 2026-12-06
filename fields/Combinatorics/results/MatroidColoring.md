# Matroid Coloring

Area `PaperLib.Combinatorics.MatroidColoring` of DeepMind's PaperLib: 7 modules, 302 public theorems, 53 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaseOrderable` | 33 | Base-Orderable and Strongly Base-Orderable Matroids |
| `GraphicReduction` | 12 | Graphic Matroid Partition-Matroid Reductions and Intersection List Coloring |
| `ListColoring` | 112 | Matroid Coloring, List Coloring, Common Coloring, and Partition-Matroid Reductions |
| `RainbowCircuit` | 58 | Rainbow Circuits, Bounded Colorings, and Color-Singular Elements |
| `RainbowExtension` | 24 | Extension Rainbow Circuits and Binary Sum Pair Theorems |
| `RankPreservingReduction` | 38 | Rank-Preserving Reductions, Lucas's Theorem, and Partition Basis Exchange |
| `StratifiedColoring` | 25 | Stratified Colorings of Binary Matroids |

### Base-Orderable and Strongly Base-Orderable Matroids

`PaperLib.Combinatorics.MatroidColoring.BaseOrderable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatroidColoring/BaseOrderable.lean) · 33 public theorems · 7 definitions · 915 lines

Develops base-orderable (`Matroid.IsBaseOrderable`) and strongly base-orderable (`Matroid.IsStronglyBaseOrderable`) matroids on `Matroid α` at full generality: `Equiv` characterizations, complement exchange, implication to base-orderability, automatic intersection fixation on `B₁ ∩ B₂`, isomorphism invariance, direct sums (`Matroid.sum`, `Matroid.disjointSum`, `Matroid.disjointSigma`), unconditional duality and minor permanence, canonical classes (unique-base, loopy, free, uniform, partition), and the graphic counterexample `M(K₄)`.

**Main declarations**

- `Matroid.IsBaseOrderable`, `Matroid.IsStronglyBaseOrderable`, `Matroid.isBaseOrderable_iff_equiv`, `Matroid.isStronglyBaseOrderable_iff_equiv`.
- `Matroid.IsStronglyBaseOrderable.exists_bijOn_compl`, `Matroid.IsStronglyBaseOrderable.isBaseOrderable`, `Matroid.IsBaseOrderable.exists_bijOn_id_inter`, `Matroid.IsStronglyBaseOrderable.exists_bijOn_id_inter`.
- `Matroid.Iso.isBaseOrderable_iff`, `Matroid.IsIso.isBaseOrderable_iff`, `Matroid.Iso.isStronglyBaseOrderable_iff`, `Matroid.IsIso.isStronglyBaseOrderable_iff`.
- `Matroid.IsStronglyBaseOrderable.sum`, `Matroid.IsStronglyBaseOrderable.disjointSum`, `Matroid.IsStronglyBaseOrderable.disjointSigma`, `Matroid.IsBaseOrderable.sum`, `Matroid.IsBaseOrderable.disjointSum`, `Matroid.IsBaseOrderable.disjointSigma`.
- `Matroid.IsStronglyBaseOrderable.dual`, `Matroid.IsStronglyBaseOrderable.contract`, `Matroid.IsStronglyBaseOrderable.restrict`, `Matroid.IsStronglyBaseOrderable.delete`, `Matroid.IsStronglyBaseOrderable.minor`.
- `Matroid.uniqueBaseOn_isStronglyBaseOrderable`, `Matroid.loopyOn_isStronglyBaseOrderable`, `Matroid.freeOn_isStronglyBaseOrderable`, `Matroid.unifOn_isStronglyBaseOrderable`, `Matroid.unif_isStronglyBaseOrderable`, `Matroid.partitionMatroid_isStronglyBaseOrderable`.
- `Matroid.not_isBaseOrderable_cycleMatroid_completeFour`, `Matroid.not_isStronglyBaseOrderable_cycleMatroid_completeFour`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Brualdi 1969](https://doi.org/10.1017/s000497270004140x), *Comments on bases in dependence structures*; [Davies & McDiarmid 1976](https://doi.org/10.1112/jlms/s2-14.1.55), *Disjoint Common Transversals and Exchange Structures*


### Graphic Matroid Partition-Matroid Reductions and Intersection List Coloring

`PaperLib.Combinatorics.MatroidColoring.GraphicReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatroidColoring/GraphicReduction.lean) · 12 public theorems · 1 definitions · 775 lines

Unit-capacity partition-matroid reductions of finite colorable graphic matroids and list-coloring bounds for the intersection of a graphic matroid with a partition matroid.

**Main declarations**

- Unit-capacity coloring helpers: `Matroid.partitionMatroid_one_colorable_of_ncard_le`, `Matroid.IsUnitPartitionMatroid.colorable_of_block_ncard_le`.
- Graph degeneracy and peeling edge assignment: `Graph.exists_induce_degree_le_of_cycleMatroid_colorable`, `Graph.exists_edge_assignment_of_forall_induce_degree_le`.
- Graphic unit-capacity partition-matroid reduction: `Graph.cycleMatroid_exists_isUnitPartitionMatroid_reduction`, `Matroid.IsGraphic.exists_isUnitPartitionMatroid_reduction`.
- Graphic + partition matroid list-coloring bounds: `Matroid.IsGraphic.isCommonChoosable_of_isPartitionMatroid`, `Matroid.IsGraphic.commonListChromaticNumber_le_of_isPartitionMatroid`, `Matroid.IsGraphic.commonListChromaticNumber_toNat_le_chain`.
- Non-vacuity and loop-obstruction witnesses: `Matroid.completeFour_cycleMatroid_reduction_witness`, `Matroid.completeFour_freeOn_commonListColoring_witness`, `Matroid.bouquet_singleton_cycleMatroid_loop_witness`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Edmonds 1965](https://doi.org/10.6028/jres.069b.004), *Minimum partition of a matroid into independent subsets*; [Galvin 1995](https://doi.org/10.1006/jctb.1995.1011), *The List Chromatic Index of a Bipartite Multigraph*


### Matroid Coloring, List Coloring, Common Coloring, and Partition-Matroid Reductions

`PaperLib.Combinatorics.MatroidColoring.ListColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatroidColoring/ListColoring.lean) · 112 public theorems · 17 definitions · 1,155 lines

Proper colorings, chromatic numbers, list colorings, and list chromatic numbers for single matroids and pairs of matroids on Mathlib's `Matroid α`, together with matroid reductions, partition and unit-capacity partition matroids, the unit-capacity reduction theorem for finite colorable partition matroids, and Galvin's list-coloring bridge.

**Main declarations**

- Single-matroid: `IsColoring`, `Colorable`, `chromaticNumber`, `colorable_iff_exists_isColoring_coe`, `colorable_iff_exists_isColoring`, `Loopless.colorable_ncard`, `chromaticNumber_ne_top_iff_loopless`, `IsIso.colorable_iff`, `IsIso.chromaticNumber_eq`, `colorable_iff_forall_ncard_le_mul_rk`, `IsListColoring`, `IsListColorable`, `IsChoosable`, `listChromaticNumber`, `isChoosable_iff_le`, `IsChoosable.isListColorable_of_le`, `IsChoosable.colorable`, `chromaticNumber_le_listChromaticNumber`, `listChromaticNumber_le_iff_isChoosable`, `IsIso.isChoosable_iff`, `IsIso.listChromaticNumber_eq`, `Loopless.isChoosable_ncard`.
- Common & reductions: `IsCommonColoring`, `CommonColorable`, `commonChromaticNumber`, `IsCommonListColoring`, `IsCommonListColorable`, `IsCommonChoosable`, `commonListChromaticNumber`, `IsCommonChoosable.isCommonListColorable_of_le`, `commonListChromaticNumber_ne_top_iff`, `IsReduction`, `IsPartitionMatroid`, `IsUnitPartitionMatroid`, `IsPartitionMatroid.exists_isUnitPartitionMatroid_reduction`, `IsUnitPartitionMatroid.isCommonChoosable_of_colorable`, `IsUnitPartitionMatroid.commonListChromaticNumber_eq_commonChromaticNumber`, `IsUnitPartitionMatroid.commonListChromaticNumber_le_of_isReduction`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Edmonds 1965](https://doi.org/10.6028/jres.069b.004), *Minimum partition of a matroid into independent subsets*; [Galvin 1995](https://doi.org/10.1006/jctb.1995.1011), *The List Chromatic Index of a Bipartite Multigraph*


### Rainbow Circuits, Bounded Colorings, and Color-Singular Elements

`PaperLib.Combinatorics.MatroidColoring.RainbowCircuit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatroidColoring/RainbowCircuit.lean) · 58 public theorems · 9 definitions · 554 lines

This module develops general rainbow coloring theory for matroids under standard Lean axioms: color classes, rainbow subsets, rainbow circuits and cycles, circuit-achromaticity, color-singular elements, $k$-bounded and $k$-uniform colorings, and general $k$-bounded defect bounds yielding unique color-singular elements in the $2$-bounded near-extremal case.

**Main definitions**

- `PaperLib.Matroid.colorClass`: the color class of a color `s` in `M.E` under `c`.
- `PaperLib.Matroid.IsRainbowSubset`: a subset `A ⊆ M.E` on which `c` is injective.
- `PaperLib.Matroid.IsRainbowCircuit`: a circuit of `M` on which `c` is injective.
- `PaperLib.Matroid.IsRainbowCycle`: a nonempty cycle of `M` on which `c` is injective.
- `PaperLib.Matroid.HasRainbowCircuit`: existence of a rainbow circuit in `(M, c)`.
- `PaperLib.Matroid.IsCircuitAchromatic`: absence of rainbow circuits in `(M, c)`.
- `PaperLib.Matroid.IsColorSingular`: an element `e ∈ M.E` whose color class is `{e}`.
- `PaperLib.Matroid.IsColorBounded`: every color class has extended cardinality at most `k`.
- `PaperLib.Matroid.IsColorUniform`: every color class has extended cardinality `k`.

**Main results**

- `PaperLib.Matroid.IsRainbowCycle.exists_isRainbowCircuit_subset`: every rainbow cycle contains a rainbow circuit.
- `PaperLib.Matroid.IsCircuitAchromatic.ncard_image_le_rank`: in a finite circuit-achromatic matroid, the number of used colors is at most `M.rank`.
- `PaperLib.Matroid.IsCircuitAchromatic.mul_rank_sub_ncard_image_le_of_isColorBounded`, `PaperLib.Matroid.IsCircuitAchromatic.ncard_image_eq_rank_of_isColorBounded_of_lt`, `PaperLib.Matroid.IsCircuitAchromatic.sum_colorClass_defect_eq_of_isColorBounded`, `PaperLib.Matroid.IsCircuitAchromatic.existsUnique_colorClass_ncard_eq_sub_one_of_isColorBounded`: general $k$-bounded defect bounds when `M.E.ncard + d = k * M.rank`.
- `PaperLib.Matroid.IsCircuitAchromatic.existsUnique_isColorSingular`: a finite circuit-achromatic matroid with a $2$-bounded coloring and `|E| + 1 = 2 * r(M)` has a unique color-singular element.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Edmonds 1965](https://doi.org/10.6028/jres.069b.004), *Minimum partition of a matroid into independent subsets*; [Brualdi 1969](https://doi.org/10.1017/s000497270004140x), *Comments on bases in dependence structures*


### Extension Rainbow Circuits and Binary Sum Pair Theorems

`PaperLib.Combinatorics.MatroidColoring.RainbowExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatroidColoring/RainbowExtension.lean) · 24 public theorems · 9 definitions · 1,143 lines

This module develops rainbow coloring theory for matroid extensions and binary sums: `e`-rainbow circuits and cycles in an extension `N` of `M`, `T`-short rainbow circuit/cycle collections (`T`-SRCP, `T`-SRCT), near `T`-short rainbow circuit/cycle pairs, `x`-semi-short rainbow circuit/cycle pairs, the binary extension short `e`-rainbow circuit theorem, and short rainbow circuit pairs in binary `2`-sums and `3`-sums.

**Main declarations**

- Extension rainbow collections: `Matroid.IsExtRainbowCircuit`, `Matroid.IsExtRainbowCycle`, `Matroid.IsExtRainbowCycle.exists_isExtRainbowCircuit`, `Matroid.IsSetExtRainbowCircuitCollection`, `Matroid.IsSetExtRainbowCycleCollection`, `Matroid.IsSetExtRainbowCycleCollection.exists_isSetExtRainbowCircuitCollection`, `Matroid.IsNearSetExtRainbowCircuitPair`, `Matroid.IsNearSetExtRainbowCyclePair`, `Matroid.IsNearSetExtRainbowCyclePair.exists_isNearSetExtRainbowCircuitPair`, `Matroid.IsSemiExtRainbowCircuitPair`, `Matroid.IsSemiExtRainbowCyclePair`, `Matroid.IsSemiExtRainbowCyclePair.exists_isSemiExtRainbowCircuitPair`.
- Binary extension and sum theorems: `Matroid.IsCircuitAchromatic.exists_isExtRainbowCircuit_of_isBinary`, `Matroid.HasRainbowCircuit.exists_isShortRainbowCircuitPair_of_isBinaryTwoSum`, `Matroid.HasRainbowCircuit.exists_isShortRainbowCircuitPair_of_isBinaryThreeSum`, `Matroid.exists_isExtRainbowCircuit_witness`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Edmonds 1965](https://doi.org/10.6028/jres.069b.004), *Minimum partition of a matroid into independent subsets*; [Seymour 1980](https://doi.org/10.1016/0095-8956(80)90075-1), *Decomposition of regular matroids*


### Rank-Preserving Reductions, Lucas's Theorem, and Partition Basis Exchange

`PaperLib.Combinatorics.MatroidColoring.RankPreservingReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatroidColoring/RankPreservingReduction.lean) · 38 public theorems · 7 definitions · 1,451 lines

Flags: states conjecture(s)

Rank-preserving reductions (rank-preserving weak maps) on Mathlib's `Matroid α`, linear representability and binarity of unit-capacity partition matroids, Lucas's proper-flat theorem for rank-preserving reductions of finite binary matroids, the Greene–Magnanti partition basis exchange theorem, and the Bérczi–Schwarcz–Yamaguchi partition-reduction conjecture.

**Main declarations**

- `Matroid.IsRankPreservingReduction`, `Matroid.isRankPreservingReduction_iff_forall_isBase`, `Matroid.disjointSum_restrict_contract_isRankPreservingReduction`, `Matroid.isRankPreservingReduction_disjointSum_restrict_contract_iff`, and `Matroid.exists_rankInfinite_isRankPreservingReduction_not_isBase`.
- `Matroid.partitionMatroid_one_isRepresentableOver`, `Matroid.partitionMatroid_one_isBinary`, `Matroid.IsUnitPartitionMatroid.isRepresentableOver`, `Matroid.IsUnitPartitionMatroid.isBinary`.
- `Matroid.IsBinary.exists_proper_isFlat_isRankPreservingReduction`, `Matroid.IsBinary.exists_nonempty_isFlat_isRankPreservingReduction`, and `Matroid.exists_isBinary_isRankPreservingReduction_not_loopless_no_proper_isFlat`.
- `Matroid.IsBase.exists_partition_exchange` and `Matroid.IsBase.exists_subset_exchange`.
- `Matroid.BercziSchwarczYamaguchiPartitionReductionConjecture`, unit-capacity equivalence, conditional common list-chromatic bounds, and `Matroid.IsGraphic.exists_isPartitionMatroid_reduction_two_mul`.

**Literature-linked results**

- *conjecture, exact match* — Canonical Prop formulation of the Bérczi–Schwarcz–Yamaguchi partition-reduction conjecture (2019): every finite k-colorable matroid admits a (2k)-colorable partition-matroid reduction. (1 declaration; Edmonds 1965; Lucas 1975)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Edmonds 1965](https://doi.org/10.6028/jres.069b.004), *Minimum partition of a matroid into independent subsets*; [Lucas 1975](https://doi.org/10.1090/s0002-9947-1975-0371693-2), *Weak Maps of Combinatorial Geometries*; [Greene & Magnanti 1975](https://doi.org/10.1137/0129045), *Some Abstract Pivot Algorithms*


### Stratified Colorings of Binary Matroids

`PaperLib.Combinatorics.MatroidColoring.StratifiedColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatroidColoring/StratifiedColoring.lean) · 25 public theorems · 3 definitions · 1,273 lines

This module formalizes stratified colorings of matroids, proves the Bérczi–Schwarcz equivalence between circuit-achromaticity and stratification for binary matroids via rank-preserving reductions into unit-capacity partition matroids, and establishes parallel-class, cocircuit, and simple rainbow-circuit corollaries.

**Main declarations**

- Stratified colorings: `Matroid.stratPrefix`, `Matroid.IsStratification`, `Matroid.IsStratifiedColoring`, `Matroid.IsStratification.rk_stratPrefix_eq`, `Matroid.IsStratification.colorClass_nonempty`, `Matroid.IsStratifiedColoring.isCircuitAchromatic`.
- Bérczi–Schwarcz theorem: `Matroid.IsBinary.isStratifiedColoring_of_isCircuitAchromatic`, `Matroid.IsBinary.isCircuitAchromatic_iff_isStratifiedColoring`, `Matroid.IsBinary.isCircuitAchromatic_iff_loopless_and_isStratifiedColoring`.
- Corollaries and witnesses: `Matroid.IsBinary.exists_colorClass_eq_parallelClass_of_isCircuitAchromatic`, `Matroid.IsBinary.exists_colorClass_isCocircuit_of_isCircuitAchromatic`, `Matroid.IsBinary.hasRainbowCircuit_of_not_isColorSingular`, `Matroid.IsBinary.hasRainbowCircuit_of_isColorUniform`, `Matroid.IsBinary.not_isColoop_isColorSingular`, `Matroid.exists_isStratifiedColoring_and_not_loopless_witness`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Lucas 1975](https://doi.org/10.1090/s0002-9947-1975-0371693-2), *Weak Maps of Combinatorial Geometries*; [Edmonds 1965](https://doi.org/10.6028/jres.069b.004), *Minimum partition of a matroid into independent subsets*


