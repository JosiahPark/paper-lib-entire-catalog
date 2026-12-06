# Box Partition

Area `PaperLib.Combinatorics.BoxPartition` of DeepMind's PaperLib: 1 modules, 56 public theorems, 29 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 56 | Multidimensional Box Partitions, Symmetry Orbits, Hook Vectors, and Hawkes' Duality |

### Multidimensional Box Partitions, Symmetry Orbits, Hook Vectors, and Hawkes' Duality

`PaperLib.Combinatorics.BoxPartition.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoxPartition/Basic.lean) · 56 public theorems · 29 definitions · 1,391 lines

Flags: 2 formalization caveats

Foundational theory of $d$-dimensional Young diagrams (`MultidimYoungDiagram d`) inside hypercube boxes $[0, n - 1]^d$, minimal bounding-box side lengths, $S_d$-permutation symmetry and orbit counts, coordinate arm lengths and strongly stable partitions, Hawkes' transpose duality $T_d(n) = T_{n - 1}(d + 1)$, and exact low-dimensional enumerations for $d = 1, 2$ and $(d, n) = (3, 2)$.

**Main declarations**

- **One-step lower sets**: `MultidimYoungDiagram.isLowerSet_iff_forall_sub_mem`, `MultidimYoungDiagram.ofOneStepLower`, `MultidimYoungDiagram.mem_ofOneStepLower`.
- **Bounding boxes & minimal box side**: `MultidimYoungDiagram.FitsInBox`, `MultidimYoungDiagram.fitsInBox_def`, `MultidimYoungDiagram.fitsInBox_iff`, `MultidimYoungDiagram.fitsInBox_bot`, `MultidimYoungDiagram.fitsInBox_mono`, `MultidimYoungDiagram.fitsInBox_zero_iff`, `BoxMultidimDiagram`, `MultidimYoungDiagram.HasMinBoxSide`, `MultidimYoungDiagram.hasMinBoxSide_def`, `MultidimYoungDiagram.hasMinBoxSide_iff`, `MultidimYoungDiagram.hasMinBoxSide_unique`, `MultidimYoungDiagram.minBoxSide`, `MultidimYoungDiagram.hasMinBoxSide_minBoxSide`, `MultidimYoungDiagram.hasMinBoxSide_iff_minBoxSide_eq`, `MultidimYoungDiagram.card_boxMultidimDiagram_filter_eq_sum`.
- **$S_d$-symmetry & orbits**: `MultidimYoungDiagram.permEquiv`, `MultidimYoungDiagram.mem_permEquiv`, `MultidimYoungDiagram.permEquiv_one`, `MultidimYoungDiagram.permEquiv_mul`, `MultidimYoungDiagram.IsTotallySymmetric`, `MultidimYoungDiagram.isTotallySymmetric_def`, `MultidimYoungDiagram.isTotallySymmetric_iff`, `MultidimYoungDiagram.isTotallySymmetric_bot`, `MultidimYoungDiagram.isTotallySymmetric_unitBox`, `MultidimYoungDiagram.isTotallySymmetric_iff_permEquiv_eq`, `MultidimYoungDiagram.orbitSetoid`, `MultidimYoungDiagram.orbitCount`, `MultidimYoungDiagram.IsTotallySymmetric.orbitCount_eq_card_filter_monotone`.
- **Hook vectors & strong stability**: `MultidimYoungDiagram.armLength`, `MultidimYoungDiagram.armLength_eq_iff`, `MultidimYoungDiagram.mem_iff_le_armLength_of_mem`, `MultidimYoungDiagram.update_add_armLength_mem`, `MultidimYoungDiagram.update_add_armLength_add_one_notMem`, `MultidimYoungDiagram.hookVector`, `MultidimYoungDiagram.IsStronglyStable`, `MultidimYoungDiagram.isStronglyStable_def`, `MultidimYoungDiagram.isStronglyStable_iff`, `MultidimYoungDiagram.isStronglyStable_bot`, `MultidimYoungDiagram.isStronglyStable_unitBox`, `MultidimYoungDiagram.isStronglyStable_iff_forall_mem_imp`, `MultidimYoungDiagram.isStronglyStable_iff_notMem_exchange`.
- **Hawkes' duality**: `MultidimYoungDiagram.MonotoneBoxTuple`, `MultidimYoungDiagram.hawkesTupleOrderIso`, `MultidimYoungDiagram.boxTotallySymmetricEquivLowerSet`, `MultidimYoungDiagram.hawkesEquiv`, `MultidimYoungDiagram.card_boxTotallySymmetric_eq_swap`.
- **Exact counts & witnesses**: `MultidimYoungDiagram.card_boxTotallySymmetric_one`, `MultidimYoungDiagram.card_boxStronglyStable_one`, `MultidimYoungDiagram.card_boxTotallySymmetric_two`, `MultidimYoungDiagram.card_boxStronglyStable_two`, `MultidimYoungDiagram.card_boxTotallySymmetric_zero`, `MultidimYoungDiagram.card_boxStronglyStable_zero`, `MultidimYoungDiagram.card_boxTotallySymmetric_box_one`, `MultidimYoungDiagram.card_boxStronglyStable_box_one`, `MultidimYoungDiagram.equivBoxPlanePartition`, `MultidimYoungDiagram.card_boxTotallySymmetric_three_two`, `MultidimYoungDiagram.card_boxMultidimDiagram_three_two`, `MultidimYoungDiagram.exists_totallySymmetric_not_stronglyStable`, `MultidimYoungDiagram.exists_stronglyStable_not_totallySymmetric`.

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Stembridge 1995](https://doi.org/10.1006/aima.1995.1023), *The Enumeration of Totally Symmetric Plane Partitions*; [Mills, Robbins & Rumsey 1986](https://doi.org/10.1016/0097-3165(86)90098-1), *Self-complementary totally symmetric plane partitions*


