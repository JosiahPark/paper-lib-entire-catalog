# Partition

Area `PaperLib.Order.Partition` of DeepMind's PaperLib: 38 modules, 1,525 public theorems, 455 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArcDiagram` | 69 | Linear Arc Diagrams, $k$-Crossings, and $k$-Nestings of Finite Set Partitions |
| `BipartiteKernel` | 19 | Kernel-Compatible Bipartite Pairings and Label-Preserving Permutations |
| `BipartitePairing` | 14 | Bipartite Color-Alternating Pairings and Factorial Enumeration |
| `BlockIntersection` | 60 | Partition Block-Size Trichotomy and Excess Block-Intersection Bounds |
| `Coarsening` | 40 | Coarsening, Two-Block Merging, and Kernel Partitions |
| `Coatomic` | 32 | Coatoms and Coatomicity of Equivalence Relations and Set Partitions |
| `ColoredHalfDiagram` | 45 | Colored Half-Diagrams, Cell Bilinear Form, and Planar Endpoint Matching |
| `ColoredMeanderDeterminant` | 33 | Universal Colored Meander Determinant |
| `Crosscut` | 12 | Upper-Set Möbius Crosscut Formula and Partition Lattice Specialization |
| `CzabarkaConjecture` | 41 | Czabarka's Partition Erdős–Ko–Rado Conjecture |
| `DistinctTuple` | 26 | Distinct-Tuple Sums, Partition Möbius Inversion, Peeling Recurrences, and Permutation Orbits |
| `EquipartitionGrid` | 22 | Exact Set Equipartitions and Subset-Aligned Rectangular Grids |
| `FussCatalanCounting` | 10 | Dyck and Fuss–Catalan Stack Walk Counts and Even Noncrossing Partition Fattening |
| `GramMatrix` | 23 | Equivalence-Relation Kronecker Symbols and Partition Join-Gram Matrices |
| `HanlonWales` | 7 | Hanlon–Wales Orthogonal Content Gram Determinant on Pair Partitions |
| `IntegerRefinement` | 41 | Integer Partition Refinement Order, Set-Partition Enumeration, and Unit-Part Padding |
| `IntersectionGraph` | 70 | Partition Linear Spaces, Bipartite Intersection Graphs, and Arboreal Pairs |
| `Join` | 71 | Equivalence-Relation Isomorphism and the Partition Join Lattice |
| `KernelPartition` | 10 | Kernel Partitions and Fiberwise Enumeration |
| `MeanderDeterminant` | 26 | Chebyshev Meander Determinants, Kreweras–Touchard Excess, and Orthogonal Content Products |
| `MeanderGram` | 40 | Partition Gram Determinants, Fattening Bijections, and the Meander Determinant |
| `MeanderRootMultiplicity` | 26 | Chebyshev Divisibility Periodicity, Pascal-Reflection Positivity, and Cleared Meanders |
| `Mobius` | 103 | Möbius Function, Block Enumeration, and Interval Coarsening for Finite Partitions |
| `Noncrossing` | 80 | Non-Crossing Partitions, Inner and Outer Blocks, and the Belinschi–Nica Tight Order |
| `OrderedQuotient` | 26 | Order-Connected Setoids and Linearly Ordered Quotients |
| `PairCosetFactorization` | 36 | Hyperoctahedral Pair-Coset Factorization and Pairing Join Loops |
| `Pairing` | 31 | Pair-Partition Removal, Insertion, and Double-Factorial Enumeration |
| `PairingRotation` | 65 | Pairing Rotation, Partner Involution, and Permutation-Quotient Enumeration |
| `PrimeDecomposition` | 83 | Prime Non-Crossing Partition Decompositions, Interval Closures, and Marked Coarsenings |
| `RotaCumulant` | 27 | Rota Partition Cumulants, Lindström Upper-Set Determinants, and Monic Gram Degrees |
| `SetoidRank` | 31 | Equivalence Relation Rank, Two-Element Merges, and Sylvester Inequality |
| `SingletonSplitting` | 10 | Easy Partition Subfamilies and Householder Singleton-Splitting Gram Factorizations |
| `TwoRefinement` | 132 | Covers, 2-Refinements, Pairings, and Möbius Ratios for Finite Partitions |
| `TwoRowCategory` | 66 | Two-Row Set Partitions, Partition Categories, and Kronecker Partition Matrices |
| `TwoRowNoncrossing` | 20 | Noncrossing Two-Row Set Partitions and Free Partition Categories |
| `VacillatingTableau` | 37 | Vacillating Tableaux and the Chen–Deng–Du–Stanley–Yan Bijection |
| `WeingartenAsymptotics` | 10 | Kronecker Linear Independence and Weingarten Truncated-Character Asymptotics |
| `WhitmanEmbedding` | 31 | Whitman--Jónsson Lattice Embeddings into Equivalence Relations and Partitions |

### Linear Arc Diagrams, $k$-Crossings, and $k$-Nestings of Finite Set Partitions

`PaperLib.Order.Partition.ArcDiagram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/ArcDiagram.lean) · 69 public theorems · 13 definitions · 1,012 lines

This module develops the linear arc-diagram representation of finite set partitions `Finpartition s` over an arbitrary finite subset `s : Finset α` of a linearly ordered type `α`, together with $k$-crossings, $k$-nestings, $k$-noncrossing partitions, and $k$-nonnesting partitions following Chen, Deng, Du, Stanley, and Yan (2007).

**Main definitions**

- `Finpartition.IsArc`, `Finpartition.arcs`: linear-representation arcs `(i, j)` of `P : Finpartition s` and the finite set of all arcs of `P`.
- `Finpartition.IsArcSet`, `Finpartition.ofArcSet`, `Finpartition.equivArcSet`: valid arc sets on `s`, reconstruction of a partition from a valid arc set, and the canonical equivalence `Finpartition s ≃ {A : Finset (α × α) // IsArcSet s A}`.
- `Finpartition.HasKCrossing`, `Finpartition.IsKNoncrossing`, `Finpartition.HasKNesting`, `Finpartition.IsKNonnesting`: $k$-crossings, $k$-noncrossing partitions, $k$-nestings, and $k$-nonnesting partitions, together with decidability instances.
- `Finpartition.rainbowFin6`: the $3$-nested, $2$-noncrossing rainbow partition `{{0, 5}, {1, 4}, {2, 3}}` on `Fin 6`.

**Main results**

- `Finpartition.IsArc.right_unique`, `Finpartition.IsArc.left_unique`, `Finpartition.SameBlock.exists_isArc_le`, `Finpartition.sameBlock_iff_reflTransGen_isArc`: out-degree and in-degree uniqueness, next-element arc existence, and directed reachability.
- `Finpartition.isArcSet_arcs`, `Finpartition.isArc_ofArcSet_iff`, `Finpartition.arcs_ofArcSet`, `Finpartition.ofArcSet_arcs`, `Finpartition.arcs_eq_empty_iff`: bijection properties between `Finpartition s` and valid arc sets.
- `Finpartition.hasKCrossing_succ_iff`, `Finpartition.hasKNesting_succ_iff`, `Finpartition.IsKNoncrossing.mono`, `Finpartition.IsKNonnesting.mono`: endpoint characterizations and parameter monotonicity.
- `Finpartition.isArc_comap_iff`, `Finpartition.isKNoncrossing_comap_iff`, `Finpartition.isKNonnesting_comap_iff`, `Finpartition.isKNoncrossing_comap_orderIso_iff`, `Finpartition.isKNonnesting_comap_orderIso_iff`: invariance under strictly monotone pullbacks and order isomorphisms.
- `Finpartition.isKNoncrossing_two_iff_isNoncrossing`: equivalence between $2$-noncrossing partitions (`IsKNoncrossing 2`) and classical non-crossing partitions (`IsNoncrossing`).
- `Finpartition.isKNonnesting_bot_fin`, `Finpartition.isKNonnesting_top_fin`, `Finpartition.exists_isKNoncrossing_two_and_not_isKNonnesting_three`: extremal non-nesting results for `⊥` and `⊤` and separation of $2$-noncrossing from $3$-nonnesting.

**Literature-linked results**

- *theorem, close match* — Bijection between finite set partitions and valid arc sets, coincidence of 2-noncrossing with Kreweras noncrossing partitions, and separation of k-noncrossing from k-nonnesting predicates. (69 declarations; Chen, Deng, Du et al. 2007)

**Sources**: [Chen, Deng, Du et al. 2007](https://doi.org/10.1090/s0002-9947-06-04210-3), *Crossings and nestings of matchings and partitions*; [Kreweras 1972](https://doi.org/10.1016/0012-365x(72)90041-6), *Sur les partitions non croisees d'un cycle*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Kernel-Compatible Bipartite Pairings and Label-Preserving Permutations

`PaperLib.Order.Partition.BipartiteKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/BipartiteKernel.lean) · 19 public theorems · 9 definitions · 764 lines

This module develops the refinement decomposition of bipartite (color-alternating) pairings (`Finpartition.IsBipartitePairing`) below a coarser partition `P` and, in particular, below the kernel partition `Finpartition.ker idx` of an index tuple `idx : ι → β`. Restriction to coarse blocks and juxtaposition (`Finpartition.bind`) assemble into a canonical equivalence between bipartite pairings refining `P` and families of bipartite pairings on the individual blocks of `P`, yielding multiplicative enumeration formulas and block-weight factorizations. On balanced disjoint sums `Fin k ⊕ Fin k` colored by `Sum.elim (fun _ ↦ false) (fun _ ↦ true)`, bipartite pairings are placed in explicit bijection with `Equiv.Perm (Fin k)`, identifying kernel-compatible bipartite pairings under `Sum.elim i j` with label-preserving permutations `{σ // ∀ r, i (σ r) = j r}`.

**Main definitions**

- `Finpartition.bipartitePairingLeEquiv`: canonical equivalence between bipartite pairings of `s` refining `P` and dependent families of bipartite pairings on the blocks `B ∈ P.parts`.
- `Finpartition.bipartitePairingLeKerEquiv`: specialization of `bipartitePairingLeEquiv` to the kernel partition `Finpartition.ker idx`.
- `Finpartition.bipartitePairingEquivCongr`: bijection between kernel-compatible bipartite pairings induced by a color- and label-intertwining bijection `e : ι ≃ κ`.
- `Finpartition.bipartitePairingSumEquivPerm`: canonical bijection between bipartite pairings of `Fin k ⊕ Fin k` and `Equiv.Perm (Fin k)`.
- `Finpartition.bipartitePairingSumLeKerEquivPerm`: restriction of `bipartitePairingSumEquivPerm` to kernel-compatible bipartite pairings under `Sum.elim i j` and label-preserving permutations `{σ : Equiv.Perm (Fin k) // ∀ r, i (σ r) = j r}`.

**Main results**

- `Finpartition.IsBipartitePairing.restrict_of_le`, `Finpartition.isBipartitePairing_bind`, `Finpartition.bipartitePairingLeEquiv_apply`, `Finpartition.bipartitePairingLeEquiv_symm_apply`, `Finpartition.bipartitePairingLeKerEquiv_apply`, `PaperLib.Finpartition.bipartitePairingLeKerEquiv_symm_apply`: restriction, juxtaposition, and evaluation formulas for refinement equivalences.
- `Finpartition.card_filter_isBipartitePairing_le`, `Finpartition.card_filter_isBipartitePairing_le_ker`, `Finpartition.card_filter_isBipartitePairing_le_ker_eq_prod_image`, `Finpartition.sum_prod_isBipartitePairing_le_ker`: multiplicative cardinality and block-product factorizations across coarse blocks and tuple fibers.
- `PaperLib.Finpartition.bipartitePairingEquivCongr_apply_parts`, `PaperLib.Finpartition.bipartitePairingEquivCongr_symm_apply_parts`, `PaperLib.Finpartition.bipartitePairingSumEquivPerm_apply_eq_iff`, `PaperLib.Finpartition.bipartitePairingSumEquivPerm_symm_apply_parts`, `PaperLib.Finpartition.bipartitePairingSumLeKerEquivPerm_apply_coe`, `PaperLib.Finpartition.bipartitePairingSumLeKerEquivPerm_symm_apply_coe`, `Finpartition.card_filter_isBipartitePairing_sum_le_ker`: explicit characterization and cardinality identity for label-preserving permutations on `Fin k ⊕ Fin k`.
- `Finpartition.card_filter_isBipartitePairing_sum_le_ker_fin_two`, `Finpartition.forall_not_isBipartitePairing_sum_le_ker_disjoint_fin_one`: positive (`2! = 2` on `Fin 2 ⊕ Fin 2`) and disjoint-label vanishing (`0` on `Fin 1 ⊕ Fin 1`) examples.

**Literature-linked results**

- *theorem, close match* — Blockwise restriction and bind decomposition of bipartite pairings, multiplicative kernel-compatible enumeration, and identification with label-preserving permutations. (19 declarations; Tarrago & Weber 2016)

**Sources**: [Tarrago & Weber 2016](https://doi.org/10.1093/imrn/rnw185), *Unitary Easy Quantum Groups: The Free Case and the Group Case*; [Collins & Śniady 2006](https://doi.org/10.1007/s00220-006-1554-3), *Integration with Respect to the Haar Measure on Unitary, Orthogonal and Symplectic Group*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Bipartite Color-Alternating Pairings and Factorial Enumeration

`PaperLib.Order.Partition.BipartitePairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/BipartitePairing.lean) · 14 public theorems · 4 definitions · 534 lines

This module formalizes color-alternating (bipartite / walled-Brauer) pairings of a finite set `s : Finset α` with respect to a two-coloring `c : α → Bool`. A partition `P : Finpartition s` satisfies `P.IsBipartitePairing c` when `P` is a pairing (`#B = 2` for every `B ∈ P.parts`) and every pair `{x, y} ∈ P.parts` joins elements of opposite colors (`c x ≠ c y`). Such pairings govern Wick contraction formulas for complex Gaussian variables and the Tannakian representation category of the unitary group.

**Main declarations**

- `Finpartition.IsBipartitePairing`, `Finpartition.isBipartitePairing_def`, `Finpartition.isBipartitePairing_iff`, `Finpartition.IsBipartitePairing.isPairing`, `Finpartition.IsBipartitePairing.color_ne_of_mem_parts`, `Finpartition.IsBipartitePairing.color_ne_of_mem_block`: definition and characterizations of color-alternating pairings.
- `Finpartition.IsBipartitePairing.existsUnique_true_partner`, `Finpartition.eraseBipartitePairEquiv`: unique opposite-color partner decomposition and pair deletion/insertion bijection.
- `Finpartition.card_filter_isBipartitePairing`, `Finpartition.card_subtype_isBipartitePairing`, `Finpartition.IsBipartitePairing.card_filter_false_eq_card_filter_true`, `Finpartition.not_isBipartitePairing_of_card_filter_ne`: exact factorial count `p!` when the two color classes in `s` have equal cardinality `p`, and vanishing (`0`) otherwise.
- `Finpartition.card_filter_isBipartitePairing_fin_four`, `Finpartition.exists_isBipartitePairing_fin_four`, `Finpartition.forall_not_isBipartitePairing_monochromatic_fin_two`: concrete balanced (`2! = 2` on `Fin 4`) and unbalanced (`0` on monochromatic `Fin 2`) witnesses.

**Literature-linked results**

- *theorem, close match* — Color-balance necessity, unique opposite-color partner decomposition, and exact factorial enumeration k! on balanced 2k-element sets. (14 declarations; Tarrago & Weber 2016)

**Sources**: [Tarrago & Weber 2016](https://doi.org/10.1093/imrn/rnw185), *Unitary Easy Quantum Groups: The Free Case and the Group Case*; [Brauer 1937](https://doi.org/10.2307/1968843), *On Algebras Which are Connected with the Semisimple Continuous Groups*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Partition Block-Size Trichotomy and Excess Block-Intersection Bounds

`PaperLib.Order.Partition.BlockIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/BlockIntersection.lean) · 60 public theorems · 8 definitions · 615 lines

This module classifies finite partitions (`Finpartition s`) by block cardinalities, proves their mutually exclusive trichotomy with `Finpartition.IsPairing` from `TauCeti.Order.Partition.Pairing`, and establishes excess block-intersection lower bounds between pairs of finite partitions together with sharpness witnesses on `Fin 6`.

**Main declarations**

- `Finpartition.singletonBlocks`: the finset of singleton blocks `{B ∈ P.parts | #B = 1}` of `P`.
- `Finpartition.HasSingletonPart`: predicate asserting that some block of `P` has cardinality `1`.
- `Finpartition.IsAtLeastTwoPart`: predicate asserting that every block of `P` has cardinality at least `2`.
- `Finpartition.IsHigherBlockPart`: predicate asserting that every block of `P` has cardinality at least `2` and some block has cardinality at least `3`.
- `Finpartition.hasSingletonPart_or_isHigherBlockPart_or_isPairing`: mutually exclusive block-size trichotomy of finite partitions.
- `Finpartition.IsAtLeastTwoPart.two_mul_card_parts_le`: if every block of `P` has size at least `2`, then `2 * #P.parts ≤ #s`.
- `Finpartition.IsHigherBlockPart.two_mul_card_parts_add_one_le`: if `P` is a higher-block partition of `s`, then `2 * #P.parts + 1 ≤ #s`.
- `Finpartition.intersectingPartsCount`: the number of blocks of `π` having nonempty intersection with a finset `K`.
- `Finpartition.forall_intersectingPartsCount_eq_one_iff_le`: every block of `κ` meets exactly one block of `π` if and only if `κ ≤ π`.
- `Finpartition.one_le_sum_intersectingPartsCount_sub_one_of_not_le`: if `¬ (κ ≤ π)`, the excess block-intersection sum over `κ.parts` is at least `1`.
- `Finpartition.card_singletonBlocks_le_two_mul_sum_intersectingPartsCount_sub_one`: if `κ` has all blocks of cardinality at least `2`, the number of singleton blocks of `π` is at most twice the excess block-intersection sum over `κ.parts`.
- `Finpartition.examplePairPartitionFinSix`, `Finpartition.exampleFourTwoPartitionFinSix`, `Finpartition.exampleFourSingletonsPartitionFinSix`: explicit partitions on `Fin 6` witnessing sharpness of the excess block-intersection lower bounds.

**Literature-linked results**

- *theorem, broader than source* — Mutually exclusive block-size trichotomy of finite set partitions (singleton part, higher block, or pairing), part-count bounds, and excess block-intersection inequalities. (60 declarations; Rota 1964)

**Sources**: [Rota 1964](https://doi.org/10.1080/00029890.1964.11992270), *The Number of Partitions of a Set*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Coarsening, Two-Block Merging, and Kernel Partitions

`PaperLib.Order.Partition.Coarsening` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/Coarsening.lean) · 40 public theorems · 4 definitions · 559 lines

Refinement and strict-coarsening characterizations for finite partitions (`Finpartition`) in bounded-below modular lattices and finite sets, the elementary two-block merge operation `Finpartition.mergeParts`, and kernel partitions `Finpartition.ker` of finite index tuples together with block-representative extraction `Finpartition.partRep`, the block-constant equivalence `Finpartition.constOnPartsEquiv`, and fiberwise sum-product factorizations.

**Main declarations**

- `Finpartition.lt_top_of_two_le_card_parts`, `Finpartition.lt_top_iff_two_le_card_parts`: characterization `P < ⊤ ↔ 2 ≤ #P.parts` on any lattice with `⊥`.
- `Finpartition.card_parts_lt_of_lt`: strict coarsening `P < Q` strictly decreases `#Q.parts` in any modular lattice with `⊥`.
- `Finpartition.le_iff_sup_filter_eq`, `Finpartition.le_iff_eq_biUnion`: characterization of refinement `P ≤ Q` via partwise suprema in modular lattices and partwise unions on finsets.
- `Finpartition.bot_lt_of_card_parts_lt`, `Finpartition.bot_lt_iff_card_parts_lt`: characterization `⊥ < Q ↔ #Q.parts < #s` on finsets.
- `Finpartition.sup_insert_sup_erase_erase`, `Finpartition.bot_notMem_insert_sup_erase_erase`, `Finpartition.supIndep_insert_sup_erase_erase`, `Finpartition.mergeParts`, `Finpartition.mergeParts_def`, `Finpartition.parts_mergeParts`, `Finpartition.mergeParts_self`, `Finpartition.mergeParts_comm`: coarsening of `Q` obtained by merging two parts `I, J ∈ Q.parts` into `I ⊔ J`.
- `Finpartition.le_mergeParts`, `Finpartition.card_parts_mergeParts_add_one`, `Finpartition.lt_mergeParts`, `Finpartition.exists_lt_mergeParts_fin_three`, `Finpartition.nontrivial_fin_three`: refinement, part-count decrement, strict coarsening for distinct blocks, and nontrivial `Fin 3` separation witnesses.
- `Finpartition.partRep`, `Finpartition.partRep_def`, `Finpartition.partRep_mem`, `Finpartition.part_partRep`: chosen element of a block `B ∈ P.parts`.
- `Finpartition.ker`, `Finpartition.ker_def`, `Finpartition.mem_part_ker_iff`, `Finpartition.part_ker_eq_filter`, `Finpartition.mem_parts_ker_iff`, `Finpartition.eq_of_mem_parts_ker`, `Finpartition.mem_of_mem_parts_ker_iff`, `Finpartition.ne_of_mem_parts_ker_of_ne`: kernel partition of `univ` induced by `s : ι → α`.
- `Finpartition.le_ker_iff`, `Finpartition.apply_eq_apply_partRep_of_le_ker`, `Finpartition.le_ker_comp_part`, `Finpartition.constOnPartsEquiv`, `Finpartition.constOnPartsEquiv_apply`, `Finpartition.constOnPartsEquiv_symm_apply`: refinement characterization `P ≤ ker s` and equivalence `{s : ι → α // P ≤ ker s} ≃ (P.parts → α)`.
- `Finpartition.sum_fiberwise_ker`, `Finpartition.sum_univ_ker`, `Finpartition.sum_prod_of_le_ker_eq_prod_sum`, `Finpartition.sum_prod_of_ker_eq_le_prod_sum`: fiberwise decompositions and sum-product factorizations over kernel partitions.
- `Finpartition.exists_lt_ker_lt_top_fin_three`, `Finpartition.exists_not_le_ker_fin_three`: positive and negative kernel-partition refinement witnesses on `Fin 3`.

**Literature-linked results**

- *theorem, close match* — Refinement and strict-coarsening part-count characterizations in modular lattices and finite sets, two-block merge laws, and fiberwise sum-product factorizations over kernel partitions. (40 declarations; Grätzer 2011)

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Coatoms and Coatomicity of Equivalence Relations and Set Partitions

`PaperLib.Order.Partition.Coatomic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/Coatomic.lean) · 32 public theorems · 5 definitions · 607 lines

Coatom characterizations, coatomistic infimum decompositions, order isomorphisms between finite partitions (`Finpartition`), equivalence relations (`Setoid`), and setoid partitions (`Setoid.Partitions`), upper-interval bijections for 2-block coarsenings, and exact Stirling enumerations of coatoms.

**Main definitions**

- `Finpartition.univSetoid`: kernel equivalence relation on `α` induced by a finite partition of `Finset.univ`.
- `Finpartition.setoidOrderIso`, `Finpartition.partitionsOrderIso`: canonical order isomorphisms `Finpartition (Finset.univ : Finset α) ≃o Setoid α` and `Finpartition (Finset.univ : Finset α) ≃o Setoid.Partitions α`.
- `Finpartition.twoBlockPartitionsIciEquiv`: bijection between coatoms of `Finpartition s` above `P` and coatoms of `Finpartition P.parts`.

**Main results**

- `Setoid.isCoatom_ker_prop`, `Setoid.isCoatom_iff`, `Setoid.sInf_coatoms_above_eq`, `Setoid.isCoatomistic`, `Setoid.isCoatomic`: characterization of coatoms of `Setoid α` as two-class equivalence relations, infimum recovery from coatoms above `r`, and coatomicity of `Setoid α`.
- `Setoid.Partitions.isCoatom_iff`, `Setoid.Partitions.isCoatom_iff_exists_compl`, `Setoid.Partitions.sInf_coatoms_above_eq`, `Setoid.Partitions.isCoatomistic`, `Setoid.Partitions.isCoatomic`: corresponding coatom characterizations, infimum recovery, and coatomicity for `Setoid.Partitions α`.
- `Finpartition.univSetoid_le_iff`, `Finpartition.univSetoid_ofSetoid`, `Finpartition.ofSetoid_univSetoid`: refinement-order preservation and mutual inverse identities underlying the order isomorphisms with `Setoid α` and `Setoid.Partitions α`.
- `Finpartition.isCoatom_iff_card_parts_eq_two`, `Finpartition.isCoatom_iff_mem_twoBlockPartitions`, `Finpartition.isCoatomic`, `Finpartition.inf_coatoms_above_eq`, `Finpartition.inf_twoBlockPartitions_above_eq`: 2-block characterization of coatoms in `Finpartition s` and recovery of every finite partition as the finset infimum of all coatoms above it.
- `Finpartition.card_twoBlockPartitions`, `Finpartition.card_twoBlockPartitions_above`: exact closed forms `2 ^ (#s - 1) - 1` and `2 ^ (#P.parts - 1) - 1` for 2-block partitions and coatoms above `P`.

**Literature-linked results**

- *theorem, close match* — Characterization of coatoms in equivalence-relation and set-partition lattices as two-block partitions, coatomistic infimum recovery, coatomicity, and Stirling counts of coatoms. (32 declarations; Grätzer 2011)

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Colored Half-Diagrams, Cell Bilinear Form, and Planar Endpoint Matching

`PaperLib.Order.Partition.ColoredHalfDiagram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/ColoredHalfDiagram.lean) · 45 public theorems · 22 definitions · 1,494 lines

This file develops colored noncrossing half-diagrams on `Fin n`, their associated noncrossing partitions, the cell bilinear form and Gram matrix, the planar two-involution endpoint-matching involution `ColoredHalfDiagram.endMatch`, and adjacent open-strand capping.

**Main Definitions**

- `PaperLib.Finpartition.ColoredHalfDiagram`: colored noncrossing half-diagrams on `Fin n` with open word `w`.
- `PaperLib.Finpartition.ColoredHalfDiagram.toFinpartition`: associated noncrossing partition of `Fin n`.
- `PaperLib.Finpartition.ColoredHalfDiagram.openList`: strictly increasing list of open vertices.
- `PaperLib.Finpartition.coloredHalfDiagramNilEquiv`: bijection with color-preserving noncrossing pairings.
- `PaperLib.Finpartition.coloredCellInner`, `PaperLib.Finpartition.coloredGramMatrix`: cell bilinear form and Gram matrix.
- `PaperLib.Finpartition.ColoredHalfDiagram.boundaryIdx`, `PaperLib.Finpartition.ColoredHalfDiagram.endMatch`: circular boundary ordering and endpoint-matching involution on `H₁ ⊔ H₂`.
- `PaperLib.Finpartition.ColoredHalfDiagram.capAdjacent`: capping two consecutive equal-color open strands.

**Main Theorems**

- `PaperLib.Finpartition.ColoredHalfDiagram.isNoncrossing_toFinpartition`: noncrossingness of `toFinpartition`.
- `PaperLib.Finpartition.coloredCellInner_nil`, `PaperLib.Finpartition.coloredCellInner_symm`: closed loop formula and symmetry of the cell bilinear form.
- `PaperLib.Finpartition.ColoredHalfDiagram.sameBlock_sup_iff_eq_or_endMatch`, `PaperLib.Finpartition.ColoredHalfDiagram.endMatch_noncrossing`: connectivity and planarity of `endMatch`.
- `PaperLib.Finpartition.ColoredHalfDiagram.toFinpartition_capAdjacent`, `PaperLib.Finpartition.ColoredHalfDiagram.exists_unique_adj_self_pair`, `PaperLib.Finpartition.ColoredHalfDiagram.capAdjacent_cellInner_eq`: partition join, unique adjacent self-matched pair, and cell inner product formulas for adjacent open-strand capping.

**Literature-linked results**

- *theorem, close match* — Involution and noncrossing properties of colored half-diagrams, symmetry of the cell bilinear form, bijection with colored noncrossing pairings at empty boundary word, and capping identities. (45 declarations; Bisch & Jones 1997)

**Sources**: [Bisch & Jones 1997](https://doi.org/10.1007/s002220050137), *Algebras associated to intermediate subfactors*; [Di Francesco 1998](https://doi.org/10.1016/s0550-3213(98)00603-8), *New integrable lattice models from Fuss-Catalan algebras*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*


### Universal Colored Meander Determinant

`PaperLib.Order.Partition.ColoredMeanderDeterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/ColoredMeanderDeterminant.lean) · 33 public theorems · 11 definitions · 1,492 lines

This file proves Di Francesco's universal colored meander determinant formula via recursive `snoc` decomposition of colored half-diagrams, adjacent open-strand capping, Chebyshev telescoping identities, and a division-free block Schur-complement factorization. All proofs use only standard Lean axioms.

**Main Definitions & Theorems**

- `PaperLib.Finpartition.coloredTrailingRun`, `PaperLib.Finpartition.coloredWalkCount`, `PaperLib.Finpartition.coloredWalkDownSteps`, `PaperLib.Finpartition.chebEval`: run-length, walk counts, and evaluated Chebyshev polynomials.
- `PaperLib.Finpartition.ColoredHalfDiagram.snocUp`, `PaperLib.Finpartition.ColoredHalfDiagram.snocDown`, `PaperLib.Finpartition.ColoredHalfDiagram.capAt`, `PaperLib.Finpartition.card_coloredHalfDiagram_eq_coloredWalkCount`: recursive boundary decomposition, trailing capping, and enumeration.
- `PaperLib.Finpartition.det_coloredGramMatrix_snoc_zero`, `PaperLib.Finpartition.det_coloredGramMatrix_snoc_pos`, `PaperLib.Finpartition.det_coloredGramMatrix_mul_prod_chebEval`, `PaperLib.Finpartition.det_coloredGramMatrix_mul_prod_meanderChebyshev`: division-free Schur-complement recurrences and universal colored meander determinant identity over `R` and in `ℤ[X]`.

**Literature-linked results**

- *theorem, close match* — Enumeration of colored half-diagrams by colored stack walks and Di Francesco's universal colored meander Gram determinant formula via division-free Schur complements and Chebyshev polynomials. (33 declarations; Di Francesco 1998)

**Sources**: [Di Francesco 1998](https://doi.org/10.1016/s0550-3213(98)00603-8), *New integrable lattice models from Fuss-Catalan algebras*; [Bisch & Jones 1997](https://doi.org/10.1007/s002220050137), *Algebras associated to intermediate subfactors*


### Upper-Set Möbius Crosscut Formula and Partition Lattice Specialization

`PaperLib.Order.Partition.Crosscut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/Crosscut.lean) · 12 public theorems · 1 definitions · 410 lines

This module develops the minimal-element operator `IncidenceAlgebra.minElems` on finite sets in a partial order and proves (under standard Lean axioms) Rota's inclusion–exclusion / crosscut formula for finite upper sets: for any finite upper set `U` in a locally finite bounded join-semilattice `P` and any commutative ring `𝕜`, `∑ x ∈ U, mu 𝕜 x ⊤ = ∑ J ∈ (minElems U).powerset.filter (fun J ↦ J.Nonempty ∧ J.sup id = ⊤),` `(-1 : 𝕜) ^ (#J + 1)`.

**Main definitions**

- `IncidenceAlgebra.minElems`: minimal elements of a finite subset of a partial order.

**Main results**

- `IncidenceAlgebra.minElems_def`, `IncidenceAlgebra.mem_minElems_iff`, `IncidenceAlgebra.minElems_subset`, `IncidenceAlgebra.exists_mem_minElems_le`, `IncidenceAlgebra.mem_upperSet_iff_exists_minElems`: membership, inclusion, and upper-set generation API for `minElems`.
- `IncidenceAlgebra.sum_mu_top_of_isUpperSet`: upper-set Möbius crosscut formula over any commutative ring `𝕜`.
- `IncidenceAlgebra.sum_mu_top_eq_zero_of_forall_minElems_le`, `IncidenceAlgebra.sum_mu_top_eq_zero_of_sup_minElems_ne_top`, `IncidenceAlgebra.sum_mu_top_eq_one_of_eq_singleton_top`, `IncidenceAlgebra.sum_mu_top_eq_neg_one_of_minElems_pair`: vanishing and exact-value corollaries.
- `IncidenceAlgebra.sum_mu_top_finpartition_of_isUpperSet`: specialization to upper sets in the partition lattice `Finpartition s`.
- `IncidenceAlgebra.exists_finpartition_upperSet_sum_mu_top_eq_neg_one_fin_four`: concrete nontrivial witness on `Fin 4` with `π₁ = {{0, 1}, {2, 3}}`, `π₂ = {{0, 3}, {1, 2}}`, `π₁ ⊔ π₂ = ⊤`, and Möbius sum `-1` over `{π₁, π₂, ⊤}`.

**Literature-linked results**

- *theorem, close match* — Rota's upper-set Möbius crosscut / inclusion-exclusion formula on locally finite bounded join-semilattices, vanishing criteria, and specialization to finite partition lattices. (12 declarations; Rota 1964)

**Sources**: [Rota 1964](https://doi.org/10.1007/bf00531932), *On the foundations of combinatorial theory I. Theory of Möbius Functions*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Czabarka's Partition Erdős–Ko–Rado Conjecture

`PaperLib.Order.Partition.CzabarkaConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/CzabarkaConjecture.lean) · 41 public theorems · 9 definitions · 757 lines

This module develops Czabarka's partition Erdős–Ko–Rado conjecture on pair-intersecting families of `ℓ`-block partitions of a `v`-element finite set, together with lattice-theoretic characterizations of pair-sharing, exact Stirling enumeration of extremal pair-stars, unconditional boundary cases, and endpoint/super-quadratic sharpness witnesses, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Finpartition.SharesPair`: pair-sharing relation on `Finpartition s`.
- `PaperLib.Finpartition.IsPairIntersecting`: pair-intersecting families of finite partitions.
- `PaperLib.Finpartition.pairStar`: the `ℓ`-block pair-star centered at `(x, y)`.
- `PaperLib.Finpartition.CzabarkaConjectureAt`, `PaperLib.Finpartition.CzabarkaConjecture`: Czabarka's partition Erdős–Ko–Rado conjecture at `(v, ℓ)` and across `ℓ + 2 ≤ v`, `v + 1 ≤ 2 * ℓ`.
- `PaperLib.Finpartition.SharpCzabarkaConjectureAt`, `PaperLib.Finpartition.SharpCzabarkaConjecture`: pair-star uniqueness strengthenings.

**Main results**

- `PaperLib.Finpartition.sharesPair_iff_bot_lt_inf`, `PaperLib.Finpartition.sharesPair_self_iff_bot_lt`, `PaperLib.Finpartition.SharesPair.mono`: lattice meet characterization and monotonicity of pair-sharing.
- `PaperLib.Finpartition.isPairIntersecting_pairStar`, `PaperLib.Finpartition.card_pairStar`, `PaperLib.Finpartition.exists_isPairIntersecting_card_eq_stirlingSecond`: pair-intersection and exact Stirling enumeration `(#s - 1).stirlingSecond ℓ` of pair-stars.
- `PaperLib.Finpartition.czabarkaConjectureAt_of_lt`, `PaperLib.Finpartition.czabarkaConjectureAt_self`, `PaperLib.Finpartition.sharpCzabarkaConjectureAt_sub_one`, `PaperLib.Finpartition.czabarkaConjectureAt_sub_one`, `PaperLib.Finpartition.CzabarkaConjecture.czabarkaConjectureAt_of_le_two_mul`: unconditional boundary cases and extension across `v + 1 ≤ 2 * ℓ`.
- `PaperLib.Finpartition.not_czabarkaConjectureAt_four_two`, `PaperLib.Finpartition.not_sharpCzabarkaConjectureAt_four_two`, `PaperLib.Finpartition.not_czabarkaConjectureAt_of_sq_lt`: endpoint and super-quadratic counterexample witnesses.

**Literature-linked results**

- *theorem, close match* — Lattice characterization of pair-sharing via nontrivial meet, exact Stirling cardinality S(v-1, l) of pair-stars, unconditional boundary cases, and super-quadratic counterexamples. (41 declarations; Erdős & Székely 2000)

**Sources**: [Erdős & Székely 2000](https://doi.org/10.1007/978-1-4757-6048-4_11), *Erdös-Ko-Rado Theorems of Higher Order*; [Meagher & Moura 2005](https://doi.org/10.37236/1937), *Erdős-Ko-Rado theorems for uniform set-partition systems*; [Erdős, Ko & Rado 1961](https://doi.org/10.1093/qmath/12.1.313), *INTERSECTION THEOREMS FOR SYSTEMS OF FINITE SETS*


### Distinct-Tuple Sums, Partition Möbius Inversion, Peeling Recurrences, and Permutation Orbits

`PaperLib.Order.Partition.DistinctTuple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/DistinctTuple.lean) · 26 public theorems · 3 definitions · 583 lines

Reusable infrastructure for sums over injective tuples `ι ↪ α` (`Finpartition.injPowerSum` and general multiplicative weights), kernel-partition characterization of injectivity, Rota Möbius inversion on the partition lattice expressing injective-tuple sums via block-coincidence partitions, fast one-step and two-step peeling recurrences avoiding exponential Bell-number expansions, and permutation-to-embedding orbit multiplicity sums.

**Main declarations**

- `Finpartition.ker_eq_bot_iff_injective`: `ker s = ⊥ ↔ Function.Injective s`.
- `Finpartition.sum_prod_of_le_ker_eq_prod_sum_prod`: sum-product factorization of `∏ i, f i (s i)` over tuples `s : ι → α` with `κ ≤ ker s`.
- `Finpartition.sum_embedding_prod_eq_sum_mu`, `Finpartition.sum_embedding_prod_eq_sum_finpartition`: general Möbius inversion formula expressing `∑ s : ι ↪ α, ∏ i, f i (s i)` as a weighted sum over `Finpartition (univ : Finset ι)`.
- `Finpartition.sum_embedding_pow_eq_sum_finpartition`: power-sum specialization `∑ s : ι ↪ α, ∏ i, z (s i) ^ e i` in terms of block-summed exponents.
- `Finpartition.embeddingFinSuccEquiv`, `Finpartition.sum_embedding_fin_succ_subtype`, `Finpartition.sum_embedding_fin_succ`, `Finpartition.sum_embedding_fin_succ_tail`: canonical head-tail decomposition and one-step peeling of `Fin (m + 1) ↪ α` sums.
- `Finpartition.injPowerSum`, `Finpartition.injPowerSum_def`, `Finpartition.injPowerSum_zero`, `Finpartition.injPowerSum_one`, `Finpartition.injPowerSum_succ`, `Finpartition.injPowerSum_succ_tail`, `Finpartition.injPowerSum_two`, `Finpartition.injPowerSum_eq_sum_finpartition`, `Finpartition.injPowerSum_const_zero`, `Finpartition.injPowerSum_comp_perm`: injective power sums and their one-step recurrence.
- `Finpartition.sum_sdiff_univ_sq_sub`, `Finpartition.sum_embedding_fin_add_two_emb`, `Finpartition.sum_embedding_fin_add_two`, `Finpartition.sum_embedding_fin_add_two_sq_sub`: two-step pair peeling and squared-difference complement identity.
- `Finpartition.sum_perm_comp_embedding_of_fintype`, `Finpartition.sum_perm_comp_embedding`, `Finpartition.sum_perm_comp_castLE`: permutation-to-embedding orbit sum theorems with fiber multiplicity `(n - v)!`.

**Literature-linked results**

- *theorem, close match* — Kernel-partition characterization of injective tuples, Möbius inversion on the partition lattice expressing distinct-tuple sums via block-coincidence partitions, peeling recurrences, and permutation orbit sums. (30 declarations; Rota 1964)

**Sources**: [Rota 1964](https://doi.org/10.1007/bf00531932), *On the foundations of combinatorial theory I. Theory of Möbius Functions*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Exact Set Equipartitions and Subset-Aligned Rectangular Grids

`PaperLib.Order.Partition.EquipartitionGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/EquipartitionGrid.lean) · 22 public theorems · 4 definitions · 394 lines

This module develops exact `k`-equipartitions `Set.IsEquipartition` on arbitrary sets `S : Set α`, their bridge to Mathlib's `Finpartition.IsEquipartition`, and rectangular and subset-aligned grid equipartitions induced by bijections `S ≃ Fin c₁ × Fin c₂`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Set.IsEquipartition`: exact `k`-equipartition of `S : Set α` into `k` pairwise disjoint blocks of equal cardinality `m`.
- `Set.IsEquipartition.toFinpartition`: bridge from an exact `k`-equipartition with positive block size on a finite set `S` to `Finpartition hS.toFinset`.
- `Set.gridRows`, `Set.gridCols`: row and column blocks of a rectangular grid on `S` induced by `e : S ≃ Fin c₁ × Fin c₂`.

**Main results**

- `Set.isEquipartition_def`, `Set.IsEquipartition.subset`, `Set.IsEquipartition.nonempty_of_pos`, `Set.IsEquipartition.exists_block_ncard`, `Set.IsEquipartition.ncard_eq_mul`: basic API and the multiplicative cardinality identity `S.ncard = k * m` for finite sets.
- `Set.IsEquipartition.mem_toFinpartition_parts`, `Set.IsEquipartition.card_mem_toFinpartition_parts`, `Set.IsEquipartition.finpartition_isEquipartition`: parts characterization and `Finpartition.IsEquipartition` bridge.
- `Set.gridRows_def`, `Set.gridCols_def`, `Set.mem_gridRows_iff`, `Set.mem_gridCols_iff`, `Set.gridRows_subset`, `Set.gridCols_subset`, `Set.gridRows_inter_gridCols`, `Set.ncard_gridRows_inter_gridCols`, `Set.isEquipartition_gridRows`, `Set.isEquipartition_gridCols`: row and column equipartitions and singleton intersections.
- `Set.exists_grid_equiv`, `Set.exists_aligned_grid_equiv`, `Set.gridRows_inter_nonempty_of_aligned`, `Set.gridCols_inter_nonempty_iff_of_aligned`: existence of rectangular grid coordinates and subset-aligned grid coordinates placing `W ⊆ Y` of cardinality `c₃ * c₇` into the first `c₇` columns of a `c₃ × c₄` grid.

**Literature-linked results**

- *theorem, broader than source* — Multiplicative cardinality law for exact equipartitions, orthogonal singleton intersections of grid rows and columns, and existence of subset-aligned rectangular grid coordinates. (22 declarations; Stanley 2012)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Dyck and Fuss–Catalan Stack Walk Counts and Even Noncrossing Partition Fattening

`PaperLib.Order.Partition.FussCatalanCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/FussCatalanCounting.lean) · 10 public theorems · 40 definitions · 1,491 lines

Combinatorial counting theorems for colored stack walks (`coloredWalkCount`, `coloredWalkDownSteps`, `listWalkCount`, `listWalkDownSteps`), one-color Dyck (`coloredWalkDownSteps_unit`) and two-color `(abba)^s` Fuss–Catalan (`abbaColor`, `coloredWalkDownSteps_abba`) down-step counts, and even-block noncrossing fattening (`ncEvenFatteningEquiv`, `card_parts_sup_ncEvenFatteningEquiv`).

**Public declarations** (extracted from source; the module docstring lists none)

`listWalkCount`, `listWalkCount_nil`, `listWalkCount_append_singleton`, `listWalkDownSteps`, `listWalkDownSteps_nil`, `listWalkDownSteps_append_singleton`, `coloredWalkCount_eq_listWalkCount`, `coloredWalkDownSteps_eq_listWalkDownSteps`, `coloredWalkDownSteps_unit`, `abbaColor`, `abbaColor_apply`, `coloredWalkDownSteps_abba`, `ncEvenFatteningEquiv`, `card_parts_sup_ncEvenFatteningEquiv`

**Literature-linked results**

- *theorem, close match* — Exact binomial formulas for one-color Dyck and two-color (abba)^s Fuss-Catalan down-step counts and join block-count identity under even noncrossing fattening. (10 declarations; Bisch & Jones 1997)

**Sources**: [Bisch & Jones 1997](https://doi.org/10.1007/s002220050137), *Algebras associated to intermediate subfactors*; [Di Francesco 1998](https://doi.org/10.1016/s0550-3213(98)00603-8), *New integrable lattice models from Fuss-Catalan algebras*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*


### Equivalence-Relation Kronecker Symbols and Partition Join-Gram Matrices

`PaperLib.Order.Partition.GramMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/GramMatrix.lean) · 23 public theorems · 3 definitions · 320 lines

This module develops the Kronecker indicator symbols and join-Gram matrices associated with equivalence relations (set partitions) `Setoid ι` on a finite index type `ι`. Given an equivalence relation `ε : Setoid ι` and an index tuple `x : ι → α`, the Kronecker indicator `Setoid.kroneckerDelta ε x` takes the value `1` when `x` is constant on every equivalence class of `ε` (`ε ≤ Setoid.ker x`) and `0` otherwise. Multiplying two Kronecker indicators at the same tuple collapses to the indicator of the lattice join `ε ⊔ η`, and summing over a finite alphabet `α` produces the partition join-Gram matrix `G(ε, η) = N ^ Nat.card (Quotient (ε ⊔ η))` at `N = Fintype.card α`.

**Main declarations**

- `Setoid.kroneckerDelta`, `Setoid.kroneckerDelta_def`, `Setoid.kroneckerDelta_of_le_ker`, `Setoid.kroneckerDelta_of_not_le_ker`, `Setoid.kroneckerDelta_bot`, `Setoid.kroneckerDelta_mul`: Kronecker indicator `δ_ε(x) ∈ {0, 1}` and multiplicative collapse `δ_ε(x) * δ_η(x) = δ_{ε ⊔ η}(x)`.
- `Setoid.constOnClassesEquiv`, `Setoid.card_subtype_le_ker`, `Setoid.card_filter_le_ker`, `Setoid.sum_kroneckerDelta`: universal quotient-lifting equivalence `{x : ι → α // ε ≤ Setoid.ker x} ≃ (Quotient ε → α)` and exact alphabet summation `(Fintype.card α) ^ Nat.card (Quotient ε)`.
- `Setoid.gramMatrix`, `Setoid.gramMatrix_def`, `Setoid.gramMatrix_apply`, `Setoid.gramMatrix_symm_apply`, `Setoid.isSymm_gramMatrix`, `Setoid.gramMatrix_self`, `Setoid.gramMatrix_bot_left`, `Setoid.gramMatrix_bot_right`, `Setoid.gramMatrix_top_left`, `Setoid.gramMatrix_top_right`: join-Gram matrix `G(ε, η) = N ^ Nat.card (Quotient (ε ⊔ η))` and its symmetry, diagonal, and boundary evaluations.
- `Setoid.sum_kroneckerDelta_mul`, `Setoid.quadForm_gramMatrix_eq_sum_sq`, `Setoid.quadForm_gramMatrix_nat_nonneg`, `Setoid.posSemidef_gramMatrix_nat`: inner-product factorization over `ι → α`, sum-of-squares quadratic-form identity at natural loop parameter `N = n`, and positive semidefiniteness over `ℝ`.
- `Setoid.gramMatrix_fin_two_bot_top`, `Setoid.exists_not_posSemidef_gramMatrix_fin_two`: concrete evaluation and non-positivity witness at non-integer parameter `N = 1 / 2` on `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Multiplicative join law for Kronecker indicators, positive semidefiniteness of partition join-Gram matrices at natural parameters N, and failure of positive semidefiniteness at non-integer N = 1/2. (23 declarations; Banica & Speicher 2009)

**Sources**: [Banica & Speicher 2009](https://doi.org/10.1016/j.aim.2009.06.009), *Liberation of orthogonal Lie groups*; [Lindström 1969](https://doi.org/10.1090/s0002-9939-1969-0238738-4), *Determinants on Semilattices*


### Hanlon–Wales Orthogonal Content Gram Determinant on Pair Partitions

`PaperLib.Order.Partition.HanlonWales` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/HanlonWales.lean) · 7 public theorems · 8 definitions · 1,401 lines

This module proves the Hanlon–Wales determinant formula for the join-Gram matrix on pair partitions `Finpartition.pairingFinset (2 * l)` under standard Lean axioms, via the hyperoctahedral Gelfand pair $(S_{2l}, B_l)$, the Zinn-Justin–Matsumoto Jucys–Murphy factorization from `PaperLib.Order.Partition.PairCosetFactorization`, and the Jucys–Murphy odd-to-even content shift on the Gelfand–Tsetlin eigenbasis of complex Specht modules.

**Main declarations**

- `PaperLib.Finpartition.doubleRowPartition`: doubles every part of a partition `μ : l.Partition` to obtain a partition `2μ : (2 * l).Partition`.
- `PaperLib.Finpartition.cells_ofPartition_doubleRowPartition`: identifies the cells of `YoungDiagram.ofPartition (doubleRowPartition μ)` with the horizontal cell-doubling of `YoungDiagram.ofPartition μ`.
- `PaperLib.Finpartition.det_gramMatrixSubfamily_pairingFinset_even_int`: proves that `(gramMatrixSubfamily ℤ N (pairingFinset (2 * l))).det` equals `∏ μ : l.Partition, (∏ c ∈ (YoungDiagram.ofPartition μ).cells, (N + 2 * c.2 - c.1)) ^ f^{2μ}`.

**Literature-linked results**

- *theorem, close match* — Cell-doubling Young diagram identities and the Hanlon-Wales orthogonal-content product formula for the join-Gram determinant on pair partitions. (7 declarations; Hanlon & Wales 1989)

**Sources**: [Hanlon & Wales 1989](https://doi.org/10.1016/0021-8693(89)90076-8), *On the decomposition of Brauer's centralizer algebras*; [Zinn-Justin 2010](https://doi.org/10.1007/s11005-009-0365-9), *Jucys–Murphy Elements and Weingarten Matrices*; [Matsumoto 2013](https://doi.org/10.1142/s2010326313500019), *Weingarten Calculus for Matrix Ensembles Associated with Compact Symmetric Spaces*


### Integer Partition Refinement Order, Set-Partition Enumeration, and Unit-Part Padding

`PaperLib.Order.Partition.IntegerRefinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/IntegerRefinement.lean) · 41 public theorems · 6 definitions · 740 lines

Bridges `Finpartition.toUnivSetoid` (`PaperLib.GroupTheory.MonoidSemidirect.SetoidAction`), the partition join lattice (`PaperLib.Order.Partition.Join`), and `PaperLib.Finpartition.perm` / `PaperLib.Finpartition.toNatPartition` (`PaperLib.Probability.Exchangeability.FiniteEPPF`), and develops the integer partition refinement poset `Nat.Partition.Refinement`, cover characterization, set-partition count identities, and unit-part padding order isomorphisms:

1. **Finpartition bridges**: injectivity, lattice preservation (`⊥`, `⊤`, `⊓`, `⊔`, `Finset.sup`), and permutation equivariance for `Finpartition.toUnivSetoid` and `PaperLib.Finpartition.perm`, together with `PaperLib.Finpartition.toNatPartition` bridges and `Nat.Partition.canonicalFinpartition`.
2. **Integer partition refinement order**: set-partition refinement criteria `Nat.Partition.isCoarser_of_finpartition_le` and `Nat.Partition.isCoarser_iff_exists_finpartition`, strict part-count monotonicity `Nat.Partition.card_parts_lt_of_strict_isCoarser`, part merging `Nat.Partition.isCoarser_merge`, cover characterization `Nat.Partition.covBy_refinement_iff`, and the bundled graded bounded finite poset `Nat.Partition.Refinement`.
3. **Set-partition count formula**: `Nat.Partition.setPartitionCount_eq_card_subtype`, `Nat.Partition.setPartitionCount_mul_prod_eq_factorial`, and `Nat.Partition.setPartitionCount_eq_factorial_div`.
4. **Padding by unit parts**: `Nat.Partition.padOnes`, `Nat.Partition.exists_eq_padOnes_of_isCoarser`, and `Nat.Partition.Refinement.padOnesIccOrderIso`.
5. **Concrete witnesses**: benchmark chains and set-partition counts on `Fin 4` and `k = 4`.

**Main declarations**

- `Finpartition.toUnivSetoid_injective`, `Finpartition.toUnivSetoid_sup`, `Finpartition.toUnivSetoid_finset_sup`, `Finpartition.toUnivSetoid_perm`, `Finpartition.perm_le_iff`, `Finpartition.perm_sup`, `Finpartition.perm_finset_sup`, `Nat.Partition.canonicalFinpartition`, `Nat.Partition.toNatPartition_canonicalFinpartition`.
- `Nat.Partition.isCoarser_of_finpartition_le`, `Nat.Partition.isCoarser_iff_exists_finpartition`, `Nat.Partition.card_parts_lt_of_strict_isCoarser`, `Nat.Partition.isCoarser_merge`, `Nat.Partition.covBy_refinement_iff`, `Nat.Partition.Refinement`, `Nat.Partition.Refinement.covBy_iff`.
- `Nat.Partition.setPartitionCount_eq_card_subtype`, `Nat.Partition.setPartitionCount_mul_prod_eq_factorial`, `Nat.Partition.setPartitionCount_eq_factorial_div`.
- `Nat.Partition.padOnes`, `Nat.Partition.exists_eq_padOnes_of_isCoarser`, `Nat.Partition.Refinement.padOnesIccOrderIso`.
- `Nat.Partition.nontrivial_finpartition_fin_four`, `Nat.Partition.partition_refinement_witnesses_four`.

**Literature-linked results**

- *theorem, close match* — Lattice-homomorphic bridges between Finpartition and Setoid, two-part merge characterization of covering relations in integer-partition refinement, class-size factorial counts, and interval stability under padding ones. (41 declarations; Stanley 2012)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Partition Linear Spaces, Bipartite Intersection Graphs, and Arboreal Pairs

`PaperLib.Order.Partition.IntersectionGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/IntersectionGraph.lean) · 70 public theorems · 25 definitions · 1,429 lines

Flags: 2 formalization caveats

Given a finite set partition `P` of a finite type `α`, its *partition linear space* `Finpartition.linearSpace P` consists of all functions `x : α → ℝ` constant on every block of `P`. When `α = Fin (n + 1)`, the *coordinate slice* `Finpartition.sliceZero P` consists of vectors `x : Fin n → ℝ` whose zero-extension `Fin.cons 0 x` lies in `P.linearSpace`.

**Main declarations**

- `Finpartition.linearSpace`, `Finpartition.linearSpaceEquiv`, `Finpartition.finrank_linearSpace`: partition linear space `L(P) ≤ (α → ℝ)`, isomorphism `(P.parts → ℝ) ≃ₗ[ℝ] P.linearSpace`, and dimension `P.parts.card`.
- `Finpartition.rootPart`, `Finpartition.sliceZero`, `Finpartition.sliceZeroEquiv`, `Finpartition.finrank_sliceZero`: root block, coordinate slice `L(P)|_{x_0 = 0}`, isomorphism from functions on non-root parts, and dimension `P.parts.card - 1`.
- `Finpartition.leftEndpoint`, `Finpartition.rightEndpoint`, `Finpartition.intersectionSimpleGraph`, `Finpartition.IsSimpleIntersectionEdge`, `Finpartition.IsArborealPair`, `Finpartition.isArborealPair_iff_connected_and_card`: bipartite intersection graph, simplicity, arboreality, and characterization via connectedness and `P.parts.card + Q.parts.card = n + 1`.
- `Finpartition.exists_cycle_functional_of_not_isSimpleIntersectionEdge_or_not_isAcyclic`, `Finpartition.not_subsingleton_sliceZero_inter_of_not_connected`, `Finpartition.existsUnique_of_isArborealPair`: the three parts of the arboreal decomposition criterion.
- `Finpartition.arborealSolLeft`, `Finpartition.arborealSolRight`, `Finpartition.blockVal_cons_arborealSolLeft`, `Finpartition.blockVal_arborealSolRight`: alternating-sum path formulas for the unique arboreal decomposition along the unique simple path to `Sum.inl (rootPart P)`.
- `Finpartition.treePath_eq_cons_otherEndpoint_of_out`, `Finpartition.strictAntiOn_edgeOfWalk_treePath_of_out_lt`, `Finpartition.strictAntiOn_edgeOfWalk_treePath_of_out_weight_lt`: greedy outgoing-edge characterization of the unique path to the root.
- `Finpartition.exampleArborealLeftFinThree`, `Finpartition.exampleArborealRightFinTwo`, `Finpartition.exampleParallelLeftFinThree`, `Finpartition.exampleDiscreteRightFinTwo`: concrete worked examples on `Fin 3` (`n = 2`).

**Literature-linked results**

- *theorem, close match* — Linear isomorphisms and dimension formulas for partition linear spaces and zero-pinned slices. (23 declarations; Orlik & Terao 1992)
- *theorem, broader than source* — Unique-solution and direct-sum decomposition characterizations of arboreal partition pairs via tree acyclicity, leaf peeling, and alternating path sums. (47 declarations; Diestel 2025)

**Sources**: [Orlik & Terao 1992](https://doi.org/10.1007/978-3-662-02772-1), *Arrangements of Hyperplanes*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Equivalence-Relation Isomorphism and the Partition Join Lattice

`PaperLib.Order.Partition.Join` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/Join.lean) · 71 public theorems · 5 definitions · 720 lines

This module establishes the canonical order isomorphism `Finpartition.orderIsoSetoid` between finite set partitions `Finpartition s` of an arbitrary finite set `s : Finset α` and equivalence relations `Setoid ↥s` on the subtype `↥s`, transports the supremum of equivalence relations to equip `Finpartition s` with `SemilatticeSup` and `Lattice` instances compatible (with zero diamonds) with `Mathlib`'s `PartialOrder`, `SemilatticeInf`, `OrderBot`, and `OrderTop` instances, bridges equivalence-class counts `Setoid.numClasses` and covering relations `CovBy` across `Finpartition.toSetoid`, and identifies the modular two-block merge `Finpartition.mergeParts` with the lattice join `P ⊔ Finpartition.pairPartition s x y hxy`.

**Main declarations**

- `Finpartition.toSetoid`, `Finpartition.toSetoid_def`, `Finpartition.toSetoid_r_iff`, `Finpartition.instDecidableRelToSetoid`, `Finpartition.toSetoid_le_iff`, `Finpartition.toSetoid_injective`: equivalence relation on `↥s` induced by `Finpartition.SameBlock` together with decidability, refinement reflection, and injectivity.
- `Finpartition.subtypeClass`, `Finpartition.ofSubtypeSetoid`, `Finpartition.ofSubtypeSetoid_def`, `Finpartition.parts_ofSubtypeSetoid`, `Finpartition.mem_parts_ofSubtypeSetoid_iff`, `Finpartition.toSetoid_ofSubtypeSetoid`, `Finpartition.ofSubtypeSetoid_toSetoid`: finite partition of `s` induced by an equivalence relation `r : Setoid ↥s` and mutual inverse identities with `Finpartition.toSetoid`.
- `Finpartition.orderIsoSetoid`, `Finpartition.orderIsoSetoid_apply`, `Finpartition.orderIsoSetoid_symm_apply`, `Finpartition.quotientToSetoidEquivParts`, `Finpartition.numClasses_toSetoid`, `Finpartition.card_parts_ofSubtypeSetoid`, `Finpartition.covBy_iff_toSetoid_covBy`: canonical order isomorphism `Finpartition s ≃o Setoid ↥s`, quotient-to-parts bijection, rank equality `P.toSetoid.numClasses = #P.parts`, and covering-relation equivalence.
- `Finpartition.instSemilatticeSup`, `Finpartition.instLattice`, `Finpartition.sup_def`, `Finpartition.toSetoid_sup`, `Finpartition.orderIsoSetoid_sup`, `Finpartition.orderIsoSetoid_inf`, `Finpartition.sameBlock_sup_iff`, `Finpartition.sameBlock_sup_iff_forall`, `Finpartition.sup_le_iff_toSetoid`, `Finpartition.sup_le_iff_sameBlock`, `Finpartition.le_sup_iff_toSetoid`, `Finpartition.le_sup_iff_sameBlock`, `Finpartition.card_parts_add_card_parts_le`: diamond-free join-semilattice and lattice instances on `Finpartition s`, transitive-closure and universal characterizations of `(P ⊔ Q).SameBlock`, refinement criteria, and Sylvester submodularity for part counts.
- `Finpartition.pairPartition_le_iff`, `Finpartition.toSetoid_pairPartition`, `Finpartition.sameBlock_sup_pairPartition_iff`, `Finpartition.mergeParts_eq_sup_pairPartition`, `Finpartition.mergeParts_part_eq_sup_pairPartition`, `Finpartition.card_parts_sup_pairPartition_add_one`: setoid image of `Finpartition.pairPartition`, identification `P.mergeParts hI hJ = P ⊔ pairPartition s x y hxy`, and one-step part-count decrement.
- `Finpartition.pairPartition_zero_one_sup_one_two_fin_three`, `Finpartition.exists_sup_eq_top_of_lt_top_fin_three`, `Finpartition.card_parts_pairPartition_zero_one_sup_two_three_fin_four`, `Finpartition.pairPartition_zero_one_sup_two_three_lt_top_fin_four`, `Finpartition.exists_bot_lt_sup_lt_top_fin_four`: concrete join witnesses on `Fin 3` and `Fin 4`.

**Literature-linked results**

- *theorem, close match* — Compatibility of equivalence-relation joins and meets with finite set partitions, class-count and covering preservation, and identification of two-block merges with pair-partition joins. (71 declarations; Grätzer 2011)

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Kernel Partitions and Fiberwise Enumeration

`PaperLib.Order.Partition.KernelPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/KernelPartition.lean) · 10 public theorems · 0 definitions · 183 lines

Kernel-partition invariance under postcomposition by injective maps, falling-factorial fiber counts for tuples taking values in an arbitrary finite subset, Stirling-number collapse of sums depending only on part counts, and fiberwise falling-factorial power decompositions.

**Main declarations**

- `Finpartition.ker_comp_injective`, `Finpartition.ker_comp_coe`: invariance of `Finpartition.ker` under postcomposition with an injective map or subtype coercion.
- `Finpartition.card_filter_ker_finset_eq`: count `(#T).descFactorial #τ.parts` of tuples `s : ι → α` taking values in `T : Finset α` whose kernel partition equals `τ`.
- `Finpartition.sum_comp_card_parts`, `Finpartition.sum_comp_card_parts_mul`, `Finpartition.sum_comp_card_parts_fin`: fiberwise collapse of sums over `Finpartition (Finset.univ : Finset ι)` depending only on `#τ.parts` into Stirling sums of the second kind over `AddCommMonoid` and `Semiring` targets.
- `Finpartition.card_pow_eq_sum_descFactorial`, `Finpartition.finset_card_pow_eq_sum_descFactorial`, `Finpartition.natCast_pow_eq_sum_descFactorial`: fiberwise power identities equating `n ^ Fintype.card ι` (and `(#T) ^ Fintype.card ι`, `(n : R) ^ Fintype.card ι`) to the sum of falling factorials over all kernel partitions.
- `Finpartition.exists_ker_finset_card_witness`: concrete non-vacuity witness on `Fin 3` and `{0, 1, 2, 3} : Finset ℕ`.

**Literature-linked results**

- *theorem, close match* — Invariance of kernel partitions under postcomposition by injections, falling-factorial fiber counts, Stirling-number collapse of block-count sums, and the twelvefold-way power identity n^k = ∑ S(k, j) (n)_j. (10 declarations; Stanley 2012)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Rota 1964](https://doi.org/10.1080/00029890.1964.11992270), *The Number of Partitions of a Set*


### Chebyshev Meander Determinants, Kreweras–Touchard Excess, and Orthogonal Content Products

`PaperLib.Order.Partition.MeanderDeterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/MeanderDeterminant.lean) · 26 public theorems · 9 definitions · 1,191 lines

Exact determinant formulas and polynomial degree obstructions for the partition join-Gram matrix `G_D(π, σ) = N ^ #(π ⊔ σ).parts` on the classical and free easy partition families `P_2(k)`, `P_12(k)`, `NC_2(k)`, `NC(k)`, `NC_12(k)`, and `NC_even(k)`:

1. **Monic second-kind Chebyshev polynomials and Di Francesco multiplicities**: recursive definition of `Finpartition.chebyshevP R r` (`P_0 = 1`, `P_1 = X`, `P_{r + 2} = X * P_{r + 1} - P_r`), proving monicity, exact degree `r`, ring-homomorphism functoriality, and strict real positivity `P_r(x) ≥ r + 1 > 0` for `x ≥ 2`, together with `meanderF`, `meanderD`, `hyperMeanderF`, and `hyperMeanderD`.
2. **Kreweras–Catalan block-excess identity, Touchard recursion, and the `k = 6` crossing discrepancy**: using the Kreweras complement bijection on `NC(k)`, we prove `2 * ∑ π ∈ ncFinset k, #π.parts = (k + 1) * catalan k` and `blockExcessSum k (ncFinset k) = catalan k` for `k ≥ 1`. Using Touchard's polynomial recurrence on `P(k)`, we prove `blockExcessSum k univ = blockExcessSum k (ncFinset k)` for `1 ≤ k ≤ 5`, whereas at `k = 6` crossing partitions fail to cancel (`130 ≠ 132`), yielding infinitely many `N = m^2 ≥ 4` refuting the `P(6)`-exponent formula on `NC(6)`.
3. **Hanlon–Wales orthogonal content and Di Francesco meander determinant theorems**: unconditional proofs (under standard Lean axioms) of the classical zonal-content Gram determinant on `P_2(2l)` (Hanlon–Wales 1989) and Di Francesco's cleared polynomial meander determinant identities on `NC_2(2s)`, `NC(k)`, and `NC_even(2s)` (Di Francesco 1998; Banica–Curran 2010), together with corollaries for `P_2(k)`, `P_12(k)`, `NC_2(k)`, `NC(k)`, `NC_12(k)`, and `NC_even(k)`.

**Main declarations**

- `Finpartition.chebyshevP`, `Finpartition.monic_chebyshevP`, `Finpartition.natDegree_chebyshevP`, `Finpartition.eval_chebyshevP_ge_succ`, `Finpartition.eval_chebyshevP_pos`, `Finpartition.meanderF`, `Finpartition.meanderD`, `Finpartition.hyperMeanderF`, `Finpartition.hyperMeanderD`: monic Chebyshev polynomials and Di Francesco multiplicities.
- `Finpartition.two_mul_sum_card_parts_ncFinset`, `Finpartition.blockExcessSum_ncFinset`, `Finpartition.touchardPoly`, `Finpartition.sum_X_pow_card_parts_eq_touchardPoly`, `Finpartition.blockExcessSum_univ_eq_ncFinset_of_le_five`, `Finpartition.blockExcessSum_univ_six_ne_ncFinset_six`, `Finpartition.exists_sq_det_gram_ncFinset_six_ne_allExcess`: Kreweras Catalan block excess, Touchard recursion, and the `k = 6` polynomial degree disproof.
- `Finpartition.youngDiagramsOfSize`, `Finpartition.orthogonalContent`, `Finpartition.twoMulYoungDiagram`, `Finpartition.hanlonWales_det_gramMatrix_pairing`, `Finpartition.det_gramMatrixSubfamily_pairingFinset`, `Finpartition.det_gramMatrixSubfamily_pairOrSingletonFinset`, `Finpartition.diFrancesco_det_gramPoly_ncPairing`, `Finpartition.diFrancesco_det_gramPoly_nc`, `Finpartition.diFrancesco_det_gramPoly_ncEven`, `Finpartition.det_gramMatrixSubfamily_ncPairingFinset`, `Finpartition.det_gramMatrixSubfamily_ncFinset`, `Finpartition.det_gramMatrixSubfamily_ncPairOrSingletonFinset`, `Finpartition.det_gramMatrixSubfamily_ncEvenFinset`: classical and free Gram determinants.

**Literature-linked results**

- *theorem, close match* — Di Francesco's Chebyshev Gram determinant formulas on NC_2(k), NC(k), NC_12(k), and NC_even(k), Kreweras block-excess Catalan identity, and k = 6 crossing discrepancy. (20 declarations; Di Francesco 1998)
- *theorem, close match* — Hanlon-Wales orthogonal-content determinant formula on P_2(k) and Householder lift to P_12(k). (3 declarations; Hanlon & Wales 1989)
- *theorem, close match* — Touchard polynomial recurrence and evaluation of total block-excess sums on full partition lattices. (3 declarations; Touchard 1956)

**Sources**: [Di Francesco 1998](https://doi.org/10.1007/s002200050277), *Meander Determinants*; [Hanlon & Wales 1989](https://doi.org/10.1016/0021-8693(89)90076-8), *On the decomposition of Brauer's centralizer algebras*; [Touchard 1956](https://doi.org/10.4153/cjm-1956-034-1), *Nombres Exponentiels Et Nombres De Bernoulli*; [Banica & Speicher 2009](https://doi.org/10.1016/j.aim.2009.06.009), *Liberation of orthogonal Lie groups*


### Partition Gram Determinants, Fattening Bijections, and the Meander Determinant

`PaperLib.Order.Partition.MeanderGram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/MeanderGram.lean) · 40 public theorems · 19 definitions · 1,490 lines

Flags: 1 formalization caveat

Linear-algebraic and combinatorial theory of full, noncrossing, and meander partition Gram matrices:

1. **Zeta–Möbius inversion and Lindström's full partition Gram determinant**: `Finpartition.zetaMatrix` and `Finpartition.mobiusMatrix` are mutually inverse matrices of determinant `1`, factoring `Finpartition.partitionGramMatrix` via `Finpartition.lindstromMatrix` and giving `(partitionGramMatrix R ι x).det` in descending-factorial form, together with monicity and degree `∑ P, #P.parts` of `Finpartition.subGramMatrix`.
2. **Fattening–shrinking bijection `NC(k) ≃ NC_2(2k)` and Gram matrix conjugation**: `Finpartition.fatteningEquiv` relates `NC(k)` and `NC_2(2k)` with join block-count law `#(fatten π ⊔ fatten σ).parts + #π.parts + #σ.parts = k + 2 * #(π ⊔ σ).parts` and evaluates low base cases (`NC_2(0)`, `NC_2(2)`, `NC_2(4)`, `NC(3)`, `NC_2(6)`).
3. **Di Francesco's Chebyshev meander Gram determinant and noncrossing corollary**: `Finpartition.det_meanderGramMatrix_even_zpow` (Di Francesco 1998), parity extension `Finpartition.det_meanderGramMatrix_zpow`, Kreweras exponent sum `Finpartition.sum_two_mul_card_parts_sub_nc_eq_catalan`, and noncrossing Gram determinant `Finpartition.det_ncGramMatrix_sq_zpow`.

**Main declarations**

- `Finpartition.zetaMatrix`, `Finpartition.mobiusMatrix`, `Finpartition.descFactorialPoly`, `Finpartition.lindstromMatrix`, `Finpartition.partitionGramMatrix`, `Finpartition.subGramMatrix`
- `Finpartition.det_partitionGramMatrix`, `Finpartition.det_partitionGramMatrix_eq_prod_pow`, `Finpartition.monic_det_subGramMatrix_X`, `Finpartition.natDegree_det_subGramMatrix_X`
- `Finpartition.doublePermMatching`, `Finpartition.shrinkPairing`, `Finpartition.fatteningEquiv`, `Finpartition.card_parts_sup_fatteningEquiv`, `Finpartition.meanderGramMatrix`, `Finpartition.ncGramMatrix`
- `PaperLib.Polynomial.Chebyshev.meanderChebyshev`, `Finpartition.meanderBallotF`, `Finpartition.meanderExpD`, `Finpartition.meanderExpFrac`, `Finpartition.det_meanderGramMatrix_even_zpow`, `Finpartition.det_meanderGramMatrix_zpow`, `Finpartition.sum_two_mul_card_parts_sub_nc_eq_catalan`, `Finpartition.det_ncGramMatrix_sq_zpow`

**Literature-linked results**

- *theorem, exact match* — Di Francesco's Chebyshev polynomial product formula for the determinant of the meander Gram matrix of noncrossing pairings on 2k points. (1 declaration; Di Francesco 1998)
- *theorem, close match* — Gram matrix conjugation under noncrossing fattening, low-order meander determinants, general-parity meander Gram determinant corollary, and noncrossing Gram determinant corollary. (22 declarations; Di Francesco 1998)
- *theorem, close match* — Zeta-Möbius matrix inversion, Lindström's descending-factorial determinant formula for the full partition Gram matrix, and monic polynomial degree of sub-Gram determinants. (17 declarations; Lindström 1969)

**Sources**: [Di Francesco 1998](https://doi.org/10.1007/s002200050277), *Meander Determinants*; [Lindström 1969](https://doi.org/10.1090/s0002-9939-1969-0238738-4), *Determinants on Semilattices*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*


### Chebyshev Divisibility Periodicity, Pascal-Reflection Positivity, and Cleared Meanders

`PaperLib.Order.Partition.MeanderRootMultiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/MeanderRootMultiplicity.lean) · 26 public theorems · 7 definitions · 1,319 lines

This file establishes three elementary algebraic and combinatorial pillars used to specialize Di Francesco's cleared polynomial meander determinant identity in `ℤ[X]` to arbitrary fields `K` of characteristic zero, including at roots of the monic second-kind Chebyshev polynomials `P_r ∈ R[X]`:

1. **Chebyshev algebraic identities, squarefreeness, and divisibility periodicity**: the Cassini identity `P_{r + 1}^2 - P_r P_{r + 2} = 1`, addition law, boundary values at `±2`, differential identity `(X^2 - 4) P_r' = r X P_r - 2(r + 1) P_{r - 1}`, squarefreeness of `P_r` over `ℚ[X]`, and divisibility periodicity `q ∣ P_r ↔ m ∣ (r + 1)` for irreducible `q ∈ ℚ[X]`.
2. **Pascal-reflection positivity of cyclotomic meander defect sums**: comparison between upper-half-plane ballot walks and strip-restricted signed walks, proving `1 ≤ ∑_{1 ≤ r ≤ k, m ∣ r + 1} d_{k, r}` for all `k ≥ 1` and `2 ≤ m ≤ k + 1`.
3. **Unconditional characteristic-zero specialization**: evaluating cleared identities `D(X) ∏ P_r(X)^{(-d_{k, r})^+} = ∏ P_r(X)^{(d_{k, r})^+}` at every `x : K` (both away from and at Chebyshev roots).

**Main declarations**

- `PaperLib.Finpartition.meanderChebyshev_cassini`, `PaperLib.Finpartition.meanderChebyshev_add_shift`, `PaperLib.Finpartition.meanderChebyshev_eval_two`, `PaperLib.Finpartition.meanderChebyshev_eval_neg_two`, `PaperLib.Finpartition.X_sq_sub_four_mul_derivative_meanderChebyshev`, `PaperLib.Finpartition.not_sq_dvd_meanderChebyshev_rat`, `PaperLib.Finpartition.irreducible_dvd_meanderChebyshev_iff`
- `PaperLib.Finpartition.cInt`, `PaperLib.Finpartition.walkStep`, `PaperLib.Finpartition.walkPlus`, `PaperLib.Finpartition.walkStrip`, `PaperLib.Finpartition.walkDiff`, `PaperLib.Finpartition.ballotF`, `PaperLib.Finpartition.ballotF_def`, `PaperLib.Finpartition.ballotExpD`, `PaperLib.Finpartition.ballotF_int_eq`, `PaperLib.Finpartition.ballotExpD_eq_diff`, `PaperLib.Finpartition.walkPlus_nonneg`, `PaperLib.Finpartition.walkPlus_ballot_pos`, `PaperLib.Finpartition.walkDiff_two_mul_zero`, `PaperLib.Finpartition.one_le_sum_ballotExpD_dvd`
- `PaperLib.Finpartition.eval_cleared_meander_eq_zpow`, `PaperLib.Finpartition.eval_meander_eq_zpow_of_unit_walk`

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Chebyshev Divisibility Periodicity, Pascal-Reflection Positivity, and Cleared Meanders. (26 declarations; Di Francesco 1998)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Di Francesco 1998](https://doi.org/10.1007/s002200050277), *Meander Determinants*


### Möbius Function, Block Enumeration, and Interval Coarsening for Finite Partitions

`PaperLib.Order.Partition.Mobius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/Mobius.lean) · 103 public theorems · 24 definitions · 1,070 lines

Bounded locally finite order structure, sub-block restriction, equivalence transport, canonical linear-order block enumeration, disjoint-union factorization, coarsening order isomorphisms (via `Finpartition.comap`/`pushforward`), interval decompositions, and Rota's Möbius function formula.

**Public declarations** (extracted from source; the module docstring lists none)

`subparts`, `subparts_def`, `mem_subparts_iff`, `subparts_subset_parts`, `subparts_self`, `subparts_of_mem_parts`, `biUnion_subparts_of_le`, `biUnion_subparts_eq_parts`, `pairwiseDisjoint_subparts`, `subparts_nonempty_of_le`, `subparts_bot`, `subpartCount`, `subpartCount_def`, `subpartCount_pos_of_le`, `subpartCount_self`, `subpartCount_of_mem_parts`, `subpartCount_bot`, `sum_subpartCount_eq_card_parts`, `sum_subpartCount_sub_one_eq`, `subparts_eq_singleton_of_subpartCount_eq_one`, `restrictPart`, `parts_restrictPart`, `card_parts_restrictPart`, `restrictPart_eq_restrict`, `restrictPart_mono`, `restrictPart_self`, `mapBlock`, `mem_mapBlock`, `mapBlock_symm_self`, `mapSetEquiv`, `mapSetEquiv_def`, `card_parts_mapSetEquiv`, `mapSetEquiv_symm_self`, `mapSetEquiv_le_iff`, `orderIsoOfSetEquiv`, `orderIsoOfSetEquiv_apply`, `orderIsoOfSetEquiv_symm_apply`, `orderIsoOfEquiv`, `parts_orderIsoOfEquiv`, `card_parts_orderIsoOfEquiv` …

**Literature-linked results**

- *theorem, close match* — Product decomposition of intervals [P, Q] in the partition lattice and Rota's explicit signed-factorial formula for the Möbius function μ(P, Q). (103 declarations; Rota 1964)

**Sources**: [Rota 1964](https://doi.org/10.1007/bf00531932), *On the foundations of combinatorial theory I. Theory of Möbius Functions*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Non-Crossing Partitions, Inner and Outer Blocks, and the Belinschi–Nica Tight Order

`PaperLib.Order.Partition.Noncrossing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/Noncrossing.lean) · 80 public theorems · 11 definitions · 840 lines

This module develops the same-block relation on finite set partitions, interval partitions $\mathrm{Int}(V)$, the decomposition of a partition into inner blocks $\mathrm{Inner}(\pi)$ and outer blocks $\mathrm{Outer}(\pi)$, prime non-crossing partitions $\mathrm{NC}'(V)$ and their unique outer block $B^o(\pi)$, and the Belinschi–Nica tight refinement order $\pi \ll \sigma$ on canonical `Finpartition V` carriers over a finite linearly ordered set `V`, building directly on `Finpartition.IsNoncrossing` from `TauCeti.Combinatorics.NoncrossingPartition.Basic`.

**Main declarations**

- `Finpartition.SameBlock`: same-block relation $i \sim_\pi j$ on `Finpartition V`, together with symmetry, reflexivity on `V`, transitivity, refinement monotonicity, `Finpartition.part` characterizations, and `Finpartition.isNoncrossing_iff_sameBlock`.
- `Finpartition.IsIntervalPartition`: interval partitions $\mathrm{Int}(V)$ with order-convex blocks in `V`, `Finpartition.IsIntervalPartition.isNoncrossing`, `isIntervalPartition_bot`, and `isIntervalPartition_top`.
- `Finpartition.IsInnerBlock`, `Finpartition.IsOuterBlock`, `Finpartition.innerBlocks`, `Finpartition.outerBlocks`: inner and outer blocks of a partition, the non-crossing strict enclosure characterization `Finpartition.IsNoncrossing.isInnerBlock_iff_forall`, disjoint union decomposition, and interval-partition characterization `Finpartition.IsNoncrossing.innerBlocks_eq_empty_iff_isIntervalPartition`.
- `Finpartition.IsNCPrime`, `Finpartition.outerBlockPrime`: prime non-crossing partitions $\mathrm{NC}'(V)$ and their unique outer block $B^o(\pi)$, outer/inner block decompositions `Finpartition.outerBlocks_eq_singleton_outerBlockPrime` and `Finpartition.innerBlocks_eq_erase_outerBlockPrime`, and singleton-removal bounds `Finpartition.IsNCPrime.card_outerBlockPrime_ne_one` and `Finpartition.IsNCPrime.one_le_card_parts_sdiff_of_forall_card_eq_one`.
- `Finpartition.NCTightLe`: the Belinschi–Nica tight refinement order $\pi \ll \sigma$, its partial-order laws (`ncTightLe_refl`, `ncTightLe_antisymm`, `NCTightLe.trans`), and prime partition characterizations (`isNCPrime_iff_ncTightLe_top`, `NCTightLe.isNCPrime`).

**Literature-linked results**

- *theorem, close match* — Four-point crossing characterization of noncrossing partitions and inclusion of interval partitions inside noncrossing partitions. (24 declarations; Kreweras 1972)
- *theorem, close match* — Partition into inner and outer blocks, characterization of prime noncrossing partitions by unique outer blocks, and reflexivity, antisymmetry, and transitivity of the Belinschi-Nica tight order. (56 declarations; Belinschi & Nica 2008)

**Sources**: [Kreweras 1972](https://doi.org/10.1016/0012-365x(72)90041-6), *Sur les partitions non croisees d'un cycle*; [Belinschi & Nica 2008](https://doi.org/10.1512/iumj.2008.57.3285), *On a remarkable semigroup of homomorphisms with respect to free multiplicative convolution*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Simion 2000](https://doi.org/10.1016/s0012-365x(99)00273-3), *Noncrossing partitions*


### Order-Connected Setoids and Linearly Ordered Quotients

`PaperLib.Order.Partition.OrderedQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/OrderedQuotient.lean) · 26 public theorems · 7 definitions · 355 lines

An equivalence relation `r : Setoid X` on a preordered type `X` is *order-connected* (order-convex) if every equivalence class is an order-connected subset of `X`. When `X` is linearly ordered, the quotient `PaperLib.Setoid.OrderedQuotient r hr` inherits a canonical `LinearOrder` for which the quotient projection `PaperLib.Setoid.OrderedQuotient.mkOrderHom` is monotone, coarsening relations `r₁ ≤ r₂` induce functorial order homomorphisms `PaperLib.Setoid.OrderedQuotient.mapOfLe`, and every monotone map `f : X → Y` into a partial order factors as an order isomorphism `PaperLib.Setoid.OrderedQuotient.kerOrderIsoRange` from the kernel quotient onto `Set.range f`.

**Main definitions**

- `PaperLib.Setoid.IsOrdConnected`: order-connectedness (order-convexity of equivalence classes) for a setoid on a preorder.
- `PaperLib.Setoid.OrderedQuotient`: quotient of a linear order by an order-connected setoid, with canonical projection `PaperLib.Setoid.OrderedQuotient.mk`, bundled order homomorphism `PaperLib.Setoid.OrderedQuotient.mkOrderHom`, and descent `PaperLib.Setoid.OrderedQuotient.lift`.
- `PaperLib.Setoid.OrderedQuotient.mapOfLe`: functorial order homomorphism induced by `r₁ ≤ r₂`.
- `PaperLib.Setoid.OrderedQuotient.kerOrderIsoRange`: first order-isomorphism theorem `OrderedQuotient (Setoid.ker f) _ ≃o Set.range f` for monotone maps into a partial order.

**Main results**

- `PaperLib.Setoid.isOrdConnected_iff_forall`: interval characterization of order-connectedness.
- `PaperLib.Setoid.isOrdConnected_ker_of_monotone`, `PaperLib.Setoid.isOrdConnected_bot`, `PaperLib.Setoid.isOrdConnected_top`, `PaperLib.Setoid.exists_not_isOrdConnected_fin3`: monotone kernels and extreme relations are order-connected, while `Fin 3` admits a non-order-connected setoid.
- `PaperLib.Setoid.OrderedQuotient.instLinearOrder`: canonical `LinearOrder` on `PaperLib.Setoid.OrderedQuotient r hr`.
- `PaperLib.Setoid.OrderedQuotient.mk_le_mk_iff_le_or_rel`, `PaperLib.Setoid.OrderedQuotient.mk_lt_mk_iff_forall_lt`: order and strict-order criteria.
- `PaperLib.Setoid.OrderedQuotient.mapOfLe_unique`, `PaperLib.Setoid.OrderedQuotient.mapOfLe_refl`, `PaperLib.Setoid.OrderedQuotient.mapOfLe_comp`: uniqueness and functoriality under coarsening.

**Literature-linked results**

- *theorem, broader than source* — Characterization of order-connected setoids, linear-order inheritance on quotients by convex equivalence relations, functoriality under coarsening, and monotone first isomorphism theorem. (26 declarations; Grätzer 2011)

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Hyperoctahedral Pair-Coset Factorization and Pairing Join Loops

`PaperLib.Order.Partition.PairCosetFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/PairCosetFactorization.lean) · 36 public theorems · 15 definitions · 1,178 lines

This module develops the combinatorial and group-algebraic foundations of the hyperoctahedral pair subgroup $B_d \le S_{2d}$ stabilizing the base pairing $\{\{2r, 2r+1\} \mid r < d\}$:

1. **Hyperoctahedral pair subgroup and idempotent**: defines `PaperLib.Finpartition.basePairPerm d`, `PaperLib.Finpartition.pairSubgroup d`, its order `2 ^ d * d!`, and its averaging idempotent `PaperLib.Finpartition.pairIdem d` in $\mathbb{C}[S_{2d}]$.
2. **Jucys–Murphy shift and Zinn-Justin–Matsumoto factorization**: proves the odd-to-even Jucys–Murphy shift `jucysMurphy_odd_mul_pairIdem` and the factorization `pairOrthoSum d z = evenPairJMProd d z * pairIdem d` of the coset-component weighted sum.
3. **Hyperoctahedral Gelfand pair commutativity**: proves that every double coset $B_d \sigma B_d$ is closed under inversion and deduces that the Hecke algebra $e_d \mathbb{C}[S_{2d}] e_d$ is commutative (`PaperLib.Finpartition.pairIdem_hecke_comm`).

**Main declarations**

- `PaperLib.Finpartition.basePairPerm`, `PaperLib.Finpartition.pairSubgroup`, `PaperLib.Finpartition.card_pairSubgroup`, `PaperLib.Finpartition.pairIdem`, `PaperLib.Finpartition.pairIdem_mul_self`: base involution, centralizer pair subgroup, order formula, and group-algebra idempotent.
- `PaperLib.Finpartition.jucysMurphy_odd_mul_pairIdem`, `PaperLib.Finpartition.evenPairJMProd`: Jucys–Murphy shift and even Jucys–Murphy product.
- `PaperLib.Finpartition.pairCosetLoop`, `PaperLib.Finpartition.pairCosetCompSetoid`, `PaperLib.Finpartition.pairCosetCompCount`, `PaperLib.Finpartition.pairOrthoSum`, `PaperLib.Finpartition.pairOrthoSum_eq_evenPairJMProd_mul_pairIdem`: coset-loop components and Zinn-Justin–Matsumoto factorization.
- `PaperLib.Finpartition.pairIdem_hecke_comm`: commutativity of the hyperoctahedral Hecke algebra $e_d \mathbb{C}[S_{2d}] e_d$.

**Literature-linked results**

- *theorem, close match* — Order 2^d d! of the hyperoctahedral pair subgroup, odd-to-even Jucys-Murphy shift against the pair idempotent, Zinn-Justin-Matsumoto coset-sum factorization, and commutativity of the Hecke algebra of (S_{2d}, B_d). (36 declarations; Zinn-Justin 2010)

**Sources**: [Zinn-Justin 2010](https://doi.org/10.1007/s11005-009-0365-9), *Jucys–Murphy Elements and Weingarten Matrices*; [Matsumoto 2013](https://doi.org/10.1142/s2010326313500019), *Weingarten Calculus for Matrix Ensembles Associated with Compact Symmetric Spaces*; [Hanlon & Wales 1989](https://doi.org/10.1016/0021-8693(89)90076-8), *On the decomposition of Brauer's centralizer algebras*


### Pair-Partition Removal, Insertion, and Double-Factorial Enumeration

`PaperLib.Order.Partition.Pairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/Pairing.lean) · 31 public theorems · 3 definitions · 434 lines

Combinatorics of finite pair partitions (`Finpartition.IsPairing`, where every block has cardinality `2`): odd-cardinality obstruction and nontrivial `Fin 2` witnesses, the pair-removal (`Finpartition.erasePair`) and pair-insertion (`Finpartition.insertPair`) operations, the canonical bijection `Finpartition.erasePairEquiv` isolating a prescribed pair block `{x, y}`, unique partner extraction, the step recurrence for multiplicative block weights (Wick expansion step), and the exact double-factorial enumeration `(#s - 1)‼` when `#s` is even.

**Main declarations**

- `Finpartition.not_isPairing_of_not_even`: odd-cardinality obstruction to `Finpartition.IsPairing`.
- `Finpartition.exists_isPairing_fin_two`, `Finpartition.exists_not_isPairing_fin_two`: positive and negative witnesses on `Fin 2`.
- `Finpartition.sup_parts_erase_pair`, `Finpartition.erasePair`, `Finpartition.erasePair_def`, `Finpartition.erasePair_parts`, `Finpartition.IsPairing.erasePair`: removal of a pair block `{x, y} ∈ P.parts`.
- `Finpartition.disjoint_erase_erase_pair`, `Finpartition.sup_erase_erase_pair`, `Finpartition.insertPair`, `Finpartition.insertPair_def`, `Finpartition.insertPair_parts`, `Finpartition.mem_insertPair_parts`, `Finpartition.IsPairing.insertPair`: extension of a partition of `(s.erase x).erase y` by `{x, y}`.
- `Finpartition.insertPair_erasePair`, `Finpartition.erasePair_insertPair`, `Finpartition.erasePairEquiv`, `Finpartition.erasePairEquiv_apply`, `Finpartition.erasePairEquiv_symm_apply`: mutual inverses and bundled equivalence on pairings.
- `Finpartition.IsPairing.exists_partner`, `Finpartition.IsPairing.existsUnique_partner`: existence and uniqueness of the partner `y ∈ s.erase x` with `{x, y} ∈ P.parts`.
- `Finpartition.sum_filter_isPairing_and_mem_parts`, `Finpartition.sum_filter_isPairing_eq_sum_erase`, `Finpartition.card_filter_isPairing_and_mem_parts`, `Finpartition.card_filter_isPairing_eq_sum_erase`: weighted product and cardinality recurrences.
- `Finpartition.card_filter_isPairing`, `Finpartition.card_subtype_isPairing`, `Finpartition.card_filter_isPairing_univ`, `Finpartition.card_filter_isPairing_fin`: double-factorial `(n - 1)‼` formulas for the number of pairings.
- `Finpartition.card_filter_isPairing_fin_four`, `Finpartition.exists_isPairing_fin_four`, `Finpartition.card_filter_isPairing_fin_three`, `Finpartition.forall_not_isPairing_fin_three`: nontrivial positive (`Fin 4`, `3` pairings) and negative (`Fin 3`, `0` pairings) witnesses.

**Literature-linked results**

- *theorem, broader than source* — Even-cardinality criterion, Wick-style multiplicative step recurrence over partner choices, and exact double-factorial enumeration (2n - 1)!! of pair partitions. (31 declarations; Brauer 1937)

**Sources**: [Brauer 1937](https://doi.org/10.2307/1968843), *On Algebras Which are Connected with the Semisimple Continuous Groups*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Pairing Rotation, Partner Involution, and Permutation-Quotient Enumeration

`PaperLib.Order.Partition.PairingRotation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/PairingRotation.lean) · 65 public theorems · 24 definitions · 1,012 lines

Odd double-factorial identities, the computable partner involution on arbitrary finite pair partitions (`Finpartition.IsPairing`), general pairing extension and rotation operations with their bridge to `TauCeti.PerfectMatching.reconnect`, and the specialization to pair partitions of `Finset.Icc 1 (2 * n)` (`Finpartition.IccPairing n`): Stanley's permutation-quotient enumeration `(2 * n)! / (2 ^ n * n !) = (2 * n - 1)‼`, Prodinger's step equivalence `IccPairing (n + 1) ≃ IccPairing n × Finset.Icc 1 (2 * n + 1)`, and the additive-split count `(1 + (2 * n - 2)) * (2 * n - 3)‼ = (2 * n - 1)‼`.

**Main declarations**

- `Nat`: `doubleFactorial_two_mul_add_one_sub_one`, `doubleFactorial_two_mul_sub_one_eq_prod_range`, `doubleFactorial_two_mul_sub_one_eq_prod_Icc`, `doubleFactorial_two_mul_sub_one_eq_prod_fin`, `one_add_two_mul_sub_two_mul_doubleFactorial`, `factorial_two_mul_eq`, `factorial_two_mul_div_two_pow_mul_factorial`.
- `Finpartition.IsPairing`: `partner`, `partner_def`, `partner_mem_part`, `partner_ne`, `partner_mem`, `partner_eq_iff`, `part_eq_pair_partner`, `pair_partner_mem_parts`, `partner_eq_iff_pair_mem_parts`, `partner_eq_of_pair_mem_parts`, `partner_partner`, `partner_eq_toPerfectMatching`.
- `Finpartition`: `insertOwnPair`, `rotatePair`, `toPerfectMatching_insertOwnPair_reconnect`, `toFinpartition_reconnect_toPerfectMatching_insertOwnPair`, `pairGrowStep`, `pairLastPartner`, `pairReduceStep`, `pairStepEquiv`.
- `Finpartition.IccPairing`: `IccPairing`, `ofParts`, `zero`, `one`, `insertOwnPair`, `rotatePair`, `growStep`, `lastLetter`, `reduceStep`, `stepEquiv`, `ofPerm`, `ofPermFiberEquiv`, `ofPerm_surjective`, `card_fiber_ofPerm`, `card_mul_two_pow_mul_factorial`, `card_eq_factorial_div`, `card_eq_doubleFactorial`, `card_filter_ownPair_mem`, `card_filter_ownPair_notMem`, `card_ownPair_add_card_not_ownPair`, `card_ownPair_add_card_not_ownPair_eq_doubleFactorial`, `exampleTwoOwnPair`, `exampleTwoRotated`, `nontrivial_two`.

**Literature-linked results**

- *theorem, close match* — Odd double-factorial identities, involutive partner calculus, inductive step equivalence IccPairing(n+1) ≃ IccPairing(n) × Icc(1, 2n+1), and permutation-quotient count (2n)! / (2^n n!) = (2n - 1)!!. (65 declarations; Stanley 2012)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Brauer 1937](https://doi.org/10.2307/1968843), *On Algebras Which are Connected with the Semisimple Continuous Groups*; [Rota 1964](https://doi.org/10.1080/00029890.1964.11992270), *The Number of Partitions of a Set*


### Prime Non-Crossing Partition Decompositions, Interval Closures, and Marked Coarsenings

`PaperLib.Order.Partition.PrimeDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/PrimeDecomposition.lean) · 83 public theorems · 18 definitions · 1,477 lines

This module develops canonical combinatorial decompositions of non-crossing and prime non-crossing partitions on finite linearly ordered sets `V : Finset α`, extending `PaperLib.Order.Partition.Noncrossing` and `PaperLib.Order.Partition.BlockIntersection`:

1. **Block intervals and outermost interval closure**: block spans `blockInterval V A`, the interval closure `intervalClosure π hπ`, the canonical bijection `ncEquivIntervalPrime` between $\mathrm{NC}(V)$ and $\Sigma_{\sigma \in \mathrm{Int}(V)} \prod_{I \in \sigma} \mathrm{NC}'(I)$, and outer/inner weighted sum factorization `sum_isNoncrossing_prod_outer_inner`.
2. **Inner singletons and endpoint-containing subsets**: `innerSingletons`, `nonSingletonInnerBlocks`, `endpointSubsets V hV`, `ncPrimeInnerSingletonEquiv`, cardinality $2^{|V|-2}$ for $|V| \ge 2$, `sum_endpointSubsets_eq_sum_ncPrime_innerSingleton`, `sum_ncPrime_singletonSubsets_zero_eq_sum_endpointSubsets`, and `sum_endpointSubsets_comp`.
3. **Marked prime non-crossing partitions and tight coarsening**: `NCPrimeMarked V`, `markedBlocksOfTightLe`, `NCPrimeMarked.toCoarsening`, `ncPrimeMarkedEquivTightCoarsening`, `ncPrimeMarkedEquivNestedPrime`, and `sum_ncPrimeMarked_eq_sum_nestedPrime`.
4. **Catalan enumeration of prime non-crossing partitions**: `ncPrimeEquivNoncrossingEraseMax`, `card_isNCPrime_eq_catalan` ($|\mathrm{NC}'(V)| = C_{|V|-1}$), small-$n$ counts, and witnesses.

**Main declarations**

- `Finpartition.instDecidablePredIsNCPrime`, `Finpartition.instDecidableNCTightLe`
- `Finpartition.blockInterval`, `Finpartition.intervalClosure`, `Finpartition.ncEquivIntervalPrime`, `Finpartition.sum_isNoncrossing_prod_outer_inner`
- `Finpartition.innerSingletons`, `Finpartition.nonSingletonInnerBlocks`, `Finpartition.endpointSubsets`, `Finpartition.partitionOfEndpointSubset`, `Finpartition.ncPrimeInnerSingletonEquiv`, `Finpartition.sum_endpointSubsets_eq_sum_ncPrime_innerSingleton`, `Finpartition.sum_ncPrime_singletonSubsets_zero_eq_sum_endpointSubsets`, `Finpartition.sum_endpointSubsets_comp`
- `Finpartition.NCPrimeMarked`, `Finpartition.markedBlocksOfTightLe`, `Finpartition.ncPrimeMarkedOfTightLe`, `Finpartition.NCPrimeMarked.coarsenedBlock`, `Finpartition.NCPrimeMarked.toCoarsening`, `Finpartition.ncPrimeMarkedEquivTightCoarsening`, `Finpartition.ncPrimeMarkedEquivNestedPrime`, `Finpartition.sum_ncPrimeMarked_eq_sum_nestedPrime`
- `Finpartition.ncPrimeEquivNoncrossingEraseMax`, `Finpartition.card_isNCPrime_eq_catalan`

**Literature-linked results**

- *theorem, close match* — Canonical decomposition of noncrossing partitions into interval partitions of prime noncrossing blocks, bijection of marked prime partitions with tight coarsening pairs, and Catalan enumeration C_{|V|-1} of prime noncrossing partitions. (83 declarations; Belinschi & Nica 2008)

**Sources**: [Belinschi & Nica 2008](https://doi.org/10.1512/iumj.2008.57.3285), *On a remarkable semigroup of homomorphisms with respect to free multiplicative convolution*; [Kreweras 1972](https://doi.org/10.1016/0012-365x(72)90041-6), *Sur les partitions non croisees d'un cycle*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*


### Rota Partition Cumulants, Lindström Upper-Set Determinants, and Monic Gram Degrees

`PaperLib.Order.Partition.RotaCumulant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/RotaCumulant.lean) · 27 public theorems · 6 definitions · 723 lines

Flags: 1 formalization caveat

Combinatorial moment–cumulant inversion on the full partition lattice `Finpartition s` together with exact Lindström determinant factorizations on coarsening-closed partition families and monic polynomial degree bounds on arbitrary partition subfamilies:

1. **Multiplicative partition moments and Rota cumulants**: for any scalar moment sequence `m : ℕ → R` over a commutative ring `R`, `Finpartition.rotaMoment m P` multiplies `m #B` over all blocks `B ∈ P.parts`, and `Finpartition.rotaCumulant m Q` applies lower-interval Möbius inversion `∑ P ∈ Iic Q, μ_R(P, Q) M_P`, with scalar cumulants `Finpartition.rotaCumulantSeq m n` on `Fin n`. Using the interval factorization `Finpartition.IicOrderIso`, we establish the four equivalent Rota moment–cumulant formulas, block multiplicativity `rotaCumulant m Q = ∏ B ∈ Q.parts, rotaCumulantSeq m #B`, and the binomial Leibniz step recursion `m (n + 1) = ∑ j ∈ range (n + 1), C(n, j) * k(j + 1) * m(n - j)` (when `m 0 = 1`) together with its uniqueness theorem.
2. **Lindström's Gram determinant formula on coarsening-closed upper sets**: for any finite index type `ι`, loop count `N : ℕ`, and coarsening-closed family `U : Finset (Finpartition univ)` (`IsUpperSet (U : Set _)`), the restricted Gram matrix `G_U(P, Q) = N ^ #(P ⊔ Q).parts` has exact determinant `∏ P ∈ U, (N.descFactorial #P.parts : R)`, specialized to all partitions and to all even-block partitions.
3. **Strict diagonal dominance and monic Gram determinant polynomials**: for any finite subfamily `D : Finset (Finpartition univ)` over a nontrivial commutative ring `R`, the polynomial Gram determinant `det_{P, Q ∈ D} (X ^ #(P ⊔ Q).parts) ∈ R[X]` is monic of exact degree `∑ P ∈ D, #P.parts`.

**Main declarations**

- `Finpartition.rotaMoment`, `Finpartition.rotaCumulant`, `Finpartition.rotaCumulantSeq`, `Finpartition.sum_Iic_rotaCumulant`, `Finpartition.eq_rotaCumulant_iff_forall_sum_Iic`, `Finpartition.rotaCumulant_eq_prod_rotaCumulantSeq`, `Finpartition.apply_eq_sum_rotaCumulant`, `Finpartition.rotaCumulantSeq_eq_sum_mu_mul_rotaMoment`, `Finpartition.succ_eq_sum_choose_mul_rotaCumulantSeq`, `Finpartition.eq_rotaCumulantSeq_of_succ_eq_sum_choose`: Rota's four equivalent moment–cumulant formulas, block multiplicativity, and Leibniz recursion characterization.
- `Finpartition.gramMatrixSubfamily`, `Finpartition.det_gramMatrixSubfamily_of_isUpperSet`, `Finpartition.det_gramMatrixSubfamily_univ`, `Finpartition.evenBlockFinset`, `Finpartition.isUpperSet_evenBlockFinset`, `Finpartition.det_gramMatrixSubfamily_evenBlockFinset`: Lindström's Gram determinant theorem on upper sets, full partition lattices, and even-block partition semilattices.
- `Finpartition.gramPolyMatrix`, `Finpartition.monic_det_gramPolyMatrix`, `Finpartition.natDegree_det_gramPolyMatrix`: monicity and exact degree `∑ P ∈ D, #P.parts` of the polynomial partition Gram determinant on arbitrary subfamilies `D`.

**Literature-linked results**

- *theorem, close match* — Equivalence of the moment-cumulant sum, Möbius inversion, block-multiplicativity, and binomial Leibniz recurrence characterizations of classical cumulants. (17 declarations; Rota & Shen 2000)
- *theorem, close match* — Lindström's descending-factorial Gram determinant theorem on coarsening-closed upper sets of partitions and monicity/degree of polynomial Gram determinants. (10 declarations; Lindström 1969)

**Sources**: [Rota & Shen 2000](https://doi.org/10.1006/jcta.1999.3017), *On the Combinatorics of Cumulants*; [Lindström 1969](https://doi.org/10.1090/s0002-9939-1969-0238738-4), *Determinants on Semilattices*; [Speed 1983](https://doi.org/10.1111/j.1467-842x.1983.tb00391.x), *Cumulants and partition lattices*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Equivalence Relation Rank, Two-Element Merges, and Sylvester Inequality

`PaperLib.Order.Partition.SetoidRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/SetoidRank.lean) · 31 public theorems · 3 definitions · 554 lines

The class-count rank `Setoid.numClasses` on equivalence relations (`Setoid X`), the elementary two-element merge equivalence relation `Setoid.pairSetoid` relating a pair `x, y : X`, the exact one-step class-count decrement formula for adjoining `pairSetoid x y`, and the Sylvester-type submodularity inequality `ε.numClasses + η.numClasses ≤ (ε ⊔ η).numClasses + Fintype.card X` (with its `[Finite X]` `Nat.card X` form) together with nontrivial equality and strict-inequality witnesses on `Fin 3` and `Fin 4`.

**Main declarations**

- `Setoid.numClasses`, `Setoid.numClasses_def`, `Setoid.numClasses_eq_fintype_card`: cardinality `Nat.card (Quotient ε)` of equivalence classes of `ε : Setoid X`.
- `Setoid.numClasses_bot_eq_natCard`, `Setoid.numClasses_bot`, `Setoid.numClasses_top`, `Setoid.numClasses_of_isEmpty`, `Setoid.numClasses_pos`, `Setoid.numClasses_le_natCard`, `Setoid.numClasses_le_card`: boundary values and basic bounds for `Setoid.numClasses`.
- `Setoid.numClasses_anti`, `Setoid.numClasses_eq_iff_eq_of_le`, `Setoid.numClasses_lt_of_lt`, `Setoid.numClasses_eq_natCard_iff`, `Setoid.numClasses_eq_card_iff`, `Setoid.numClasses_eq_one_iff`: antitonicity, strict decrease under strict coarsening, and extremal characterizations on finite types.
- `Setoid.pairSetoid`, `Setoid.pairSetoid_def`, `Setoid.pairSetoid_iff`, `Setoid.pairSetoid_self`, `Setoid.pairSetoid_comm`, `Setoid.pairSetoid_le_iff`, `Setoid.sup_pairSetoid_eq_left`, `Setoid.sup_pairSetoid_r_iff`: elementary two-element merge equivalence relation and explicit formula for `ε ⊔ pairSetoid x y`.
- `Setoid.numClasses_sup_pairSetoid_add_one`, `Setoid.numClasses_le_numClasses_sup_pairSetoid_add_one`, `Setoid.exists_eq_sup_pairSetoid_of_ne_bot`: one-step class-count decrement and splitting of non-discrete equivalence relations.
- `Setoid.numClasses_add_numClasses_le_natCard`, `Setoid.numClasses_add_numClasses_le`: Sylvester inequality for equivalence relations on finite types.
- `Setoid.nontrivial_setoid_fin_three`, `Setoid.exists_numClasses_sup_pairSetoid_add_one_fin_three`, `Setoid.exists_sylvester_eq_fin_three`, `Setoid.exists_sylvester_strict_fin_four`: non-vacuity, active decrement witness, equality case, and strict-inequality case on `Fin 3` and `Fin 4`.

**Literature-linked results**

- *theorem, close match* — Strict antitonicity of class counts under coarsening, unit class-count drop under non-redundant pair merges, and the Sylvester-type submodular inequality on equivalence-class counts. (31 declarations; Grätzer 2011)

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Easy Partition Subfamilies and Householder Singleton-Splitting Gram Factorizations

`PaperLib.Order.Partition.SingletonSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/SingletonSplitting.lean) · 10 public theorems · 12 definitions · 1,236 lines

Canonical finite partition subfamilies (`P_2(k)`, `P_12(k)`, `NC(k)`, `NC_2(k)`, `NC_12(k)`, and `NC_even(k)`), signed block-excess sums `blockExcessSum`, and the Householder unitriangular singleton-splitting Gram determinant reductions `P_12(k) → P_2(2l)` and `NC_12(k) → NC_2(2l)`:

1. **Easy partition subfamilies and block-excess sums**: `Finpartition.pairingFinset`, `Finpartition.pairOrSingletonFinset`, `Finpartition.ncFinset`, `Finpartition.ncPairingFinset`, `Finpartition.ncPairOrSingletonFinset`, `Finpartition.ncEvenFinset`, and `Finpartition.blockExcessSum`.
2. **Householder singleton-splitting Gram determinant reduction**: rotating the Kronecker indicator vectors of any downward-closed pair-or-singleton family by a symmetric Householder reflection isolating the diagonal all-ones vector establishes `det G_{P_12(k), m + 1} = (m + 1) ^ a_k * ∏ l ∈ Icc 1 (k / 2), (det G_{P_2(2l), m}) ^ C(k, 2l)` and the identical reduction `NC_12(k) → NC_2(2l)` over any commutative ring `R`.

**Main declarations**

- `Finpartition.pairingFinset`, `Finpartition.pairOrSingletonFinset`, `Finpartition.ncFinset`, `Finpartition.ncPairingFinset`, `Finpartition.ncPairOrSingletonFinset`, `Finpartition.ncEvenFinset`, `Finpartition.blockExcessSum`, `Finpartition.le_two_mul_card_parts_of_mem_pairOrSingletonFinset`: easy partition subfamilies and block-excess bounds.
- `Finpartition.det_gramMatrixSubfamily_pairOrSingleton_succ`, `Finpartition.det_gramMatrixSubfamily_ncPairOrSingleton_succ`: Householder singleton-splitting Gram determinant reductions `P_12(k) → P_2(2l)` and `NC_12(k) → NC_2(2l)`.

**Literature-linked results**

- *theorem, close match* — Unitriangular Householder singleton-splitting Gram determinant reductions factoring det G_{P_12(k)} and det G_{NC_12(k)} into products of pair-partition Gram determinants. (10 declarations; Banica & Speicher 2009)

**Sources**: [Banica & Speicher 2009](https://doi.org/10.1016/j.aim.2009.06.009), *Liberation of orthogonal Lie groups*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*


### Covers, 2-Refinements, Pairings, and Möbius Ratios for Finite Partitions

`PaperLib.Order.Partition.TwoRefinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/TwoRefinement.lean) · 132 public theorems · 19 definitions · 1,199 lines

Flags: 1 formalization caveat

Covering relations (`CovBy`) in `Finpartition s` bridged to `Finpartition.mergeParts`, the 2-refinement relation `IsTwoRefinement`, canonical block sets (`splitParts`, `unchangedPartsRight`, `mergedParts`, `unchangedPartsLeft`), canonical finsets (`twoRefinements`, `twoRefinementsWithSplit`, `twoCoarsenings`, `twoCoarseningsWithMerged`, `coversAt`, `twoBlockPartitions`), bundled bijections (`twoRefinementsWithSplitEquiv`, `coversAtEquivTwoBlockPartitions`, `twoCoarseningsWithMergedEquiv`), Möbius ratio identities, `disjUnionCompl` compatibility, and nontrivial witnesses on `Fin 3` and `Fin 4`.

**Public declarations** (extracted from source; the module docstring lists none)

`subparts_mergeParts_union`, `subpartCount_mergeParts_union`, `subparts_mergeParts_other`, `subpartCount_mergeParts_other`, `covBy_of_mergeParts`, `covBy_iff_exists_mergeParts`, `covBy_iff_card_parts`, `covBy_iff_subpartCount`, `IsTwoRefinement`, `isTwoRefinement_def`, `isTwoRefinement_iff`, `IsTwoRefinement.le`, `IsTwoRefinement.subpartCount_le`, `IsTwoRefinement.refl`, `IsTwoRefinement.subpartCount_eq_one_or_two`, `isTwoRefinement_of_covBy`, `isTwoRefinement_mergeParts`, `IsTwoRefinement.of_le_left`, `IsTwoRefinement.of_le_right`, `splitParts`, `splitParts_def`, `mem_splitParts_iff`, `splitParts_subset_parts`, `splitParts_self`, `unchangedPartsRight`, `unchangedPartsRight_def`, `mem_unchangedPartsRight_iff`, `unchangedPartsRight_subset_parts`, `unchangedPartsRight_self`, `mergedParts`, `mergedParts_def`, `mem_mergedParts_iff`, `mergedParts_subset_parts`, `mergedParts_self`, `unchangedPartsLeft`, `unchangedPartsLeft_def`, `mem_unchangedPartsLeft_iff`, `unchangedPartsLeft_subset_parts`, `unchangedPartsLeft_self`, `unchangedPartsRight_eq_unchangedPartsLeft` …

**Literature-linked results**

- *theorem, close match* — Characterization of covering relations in Finpartition via two-block merges, bijective enumeration of 2-refinements and 2-coarsenings, and Möbius function ratio identities. (132 declarations; Rota 1964)

**Sources**: [Rota 1964](https://doi.org/10.1007/bf00531932), *On the foundations of combinatorial theory I. Theory of Möbius Functions*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Two-Row Set Partitions, Partition Categories, and Kronecker Partition Matrices

`PaperLib.Order.Partition.TwoRowCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/TwoRowCategory.lean) · 66 public theorems · 31 definitions · 1,498 lines

Combinatorial and linear-algebraic foundations of Banica–Speicher partition categories and partition Gram matrices. All proofs use only standard Lean axioms.

**Main declarations**

- `PaperLib.Finpartition.kroneckerInd`, `PaperLib.Finpartition.kroneckerInd_mul`, `PaperLib.Finpartition.card_subtype_le_ker`, `PaperLib.Finpartition.sum_kroneckerInd`, `PaperLib.Finpartition.gramEntry`, `PaperLib.Finpartition.sum_kroneckerInd_mul_eq_gramEntry_card`, `PaperLib.Finpartition.sum_kroneckerInd_mul_eq_gramEntry`, `PaperLib.Finpartition.card_filter_ker_eq`, `PaperLib.Finpartition.gramEntry_eq_sum_descFactorial`: Kronecker block indicators, partition Gram matrix formula, exact-kernel descending-factorial count, and Lindström triangular factorization.
- `PaperLib.Finpartition.TwoRow`, `PaperLib.Finpartition.TwoRow.flip`, `PaperLib.Finpartition.TwoRow.hconcat`, `PaperLib.Finpartition.TwoRow.vcomp`, `PaperLib.Finpartition.TwoRow.middleLoops`, `PaperLib.Finpartition.TwoRow.idPartition`, `PaperLib.Finpartition.TwoRow.pairCap`, `PaperLib.Finpartition.TwoRow.pairCup`, `PaperLib.Finpartition.TwoRow.swapPartition`: two-row partitions and categorical operations.
- `PaperLib.Finpartition.TwoRow.kroneckerDelta`, `PaperLib.Finpartition.TwoRow.partitionMatrix`, `PaperLib.Finpartition.TwoRow.partitionMatrix_idPartition`, `PaperLib.Finpartition.TwoRow.transpose_partitionMatrix`, `PaperLib.Finpartition.TwoRow.partitionMatrix_vcomp`: Kronecker partition matrices and categorical functoriality.
- `PaperLib.Finpartition.TwoRow.IsPartitionCategory`, `PaperLib.Finpartition.TwoRow.IsClassicalPartitionCategory`, `PaperLib.Finpartition.TwoRow.allPartitions`, `PaperLib.Finpartition.TwoRow.evenPartitions`, `PaperLib.Finpartition.TwoRow.pairPartitions`: general and classical partition categories and strict separation witness.

**Literature-linked results**

- *theorem, close match* — Functoriality of Kronecker partition matrices, closure of P, P_even, and P_2 as classical partition categories, and strict inclusion P_even(1, 1) != P(1, 1). (66 declarations; Banica & Speicher 2009)

**Sources**: [Banica & Speicher 2009](https://doi.org/10.1016/j.aim.2009.06.009), *Liberation of orthogonal Lie groups*; [Brauer 1937](https://doi.org/10.2307/1968843), *On Algebras Which are Connected with the Semisimple Continuous Groups*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*


### Noncrossing Two-Row Set Partitions and Free Partition Categories

`PaperLib.Order.Partition.TwoRowNoncrossing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/TwoRowNoncrossing.lean) · 20 public theorems · 13 definitions · 800 lines

Combinatorial foundations of noncrossing two-row set partitions (`NC` and `NC_2`) via the clockwise boundary representation, proving noncrossingness of fundamental generators, closure under upside-down turning, horizontal concatenation, and vertical composition, and instantiating Banica–Speicher's `PaperLib.Finpartition.TwoRow.IsPartitionCategory` (while refuting `PaperLib.Finpartition.TwoRow.IsClassicalPartitionCategory`). All proofs use only standard Lean axioms.

**Main declarations**

- `PaperLib.Finpartition.TwoRow.boundaryEquiv`, `PaperLib.Finpartition.TwoRow.boundaryPartition`, `PaperLib.Finpartition.TwoRow.IsNoncrossing`, `PaperLib.Finpartition.TwoRow.isNoncrossing_iff_sameBlock`: clockwise boundary bijection `(Fin m ⊕ Fin n) ≃ Fin (m + n)` and noncrossing two-row predicate.
- `PaperLib.Finpartition.TwoRow.isNoncrossing_idPartition`, `PaperLib.Finpartition.TwoRow.isNoncrossing_pairCap`, `PaperLib.Finpartition.TwoRow.isNoncrossing_pairCup`, `PaperLib.Finpartition.TwoRow.not_isNoncrossing_swapPartition`: generator noncrossingness and crossing witness `swapPartition`.
- `PaperLib.Finpartition.TwoRow.isNoncrossing_flip`, `PaperLib.Finpartition.TwoRow.isNoncrossing_hconcat`, `PaperLib.Finpartition.TwoRow.isNoncrossing_vcomp`: closure of `IsNoncrossing` under categorical operations.
- `PaperLib.Finpartition.TwoRow.noncrossingPartitions`, `PaperLib.Finpartition.TwoRow.noncrossingPairPartitions`, `PaperLib.Finpartition.TwoRow.isPartitionCategory_noncrossingPartitions`, `PaperLib.Finpartition.TwoRow.isPartitionCategory_noncrossingPairPartitions`, `PaperLib.Finpartition.TwoRow.not_isClassicalPartitionCategory_noncrossingPartitions`, `PaperLib.Finpartition.TwoRow.not_isClassicalPartitionCategory_noncrossingPairPartitions`, `PaperLib.Finpartition.TwoRow.noncrossingPairPartitions_ne_noncrossingPartitions`, `PaperLib.Finpartition.TwoRow.noncrossingPartitions_ne_allPartitions`: noncrossing partition categories `NC` and `NC_2` and strict separation witnesses.

**Literature-linked results**

- *theorem, close match* — Preservation of two-row noncrossingness under flip, hconcat, and vcomp; closure of NC and NC_2 as partition categories; non-classicality via swapPartition; and strict inclusion witnesses. (20 declarations; Banica & Speicher 2009)

**Sources**: [Banica & Speicher 2009](https://doi.org/10.1016/j.aim.2009.06.009), *Liberation of orthogonal Lie groups*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*


### Vacillating Tableaux and the Chen–Deng–Du–Stanley–Yan Bijection

`PaperLib.Order.Partition.VacillatingTableau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/VacillatingTableau.lean) · 37 public theorems · 15 definitions · 1,230 lines

This module develops vacillating sequences of Young diagrams and formalizes the Chen–Deng–Du–Stanley–Yan (2007) bijection between set partitions of `{0, …, n}` and vacillating tableaux of length `2n`, together with the resulting symmetry and equinumerosity between `k`-noncrossing and `k`-nonnesting partitions of `Fin m`.

**Main declarations**

- `YoungDiagram.IsAddAtMostOne`, `YoungDiagram.IsVacillatingSeq`, `YoungDiagram.VacillatingSeq`: single-step inclusion/cardinality relation and vacillating Young-diagram sequences.
- `YoungDiagram.transposeVacillating`: diagram-transpose involution on vacillating sequences.
- `Finpartition.equivVacillating`: bijection between `Finpartition (Finset.univ : Finset (Fin (n + 1)))` and `YoungDiagram.VacillatingSeq n`.
- `Finpartition.hasKNesting_iff_exists_le_rowLen_equivVacillating`, `Finpartition.hasKCrossing_iff_exists_le_colLen_equivVacillating`: first-row and first-column characterizations of `k`-nestings and `k`-crossings.
- `Finpartition.transposeArcDual`, `Finpartition.isKNoncrossingEquivIsKNonnesting`, `Finpartition.card_isKNoncrossing_eq_isKNonnesting`: crossing/nesting involution, explicit bijection, and cardinality equality for all `m, k : ℕ`.

**Literature-linked results**

- *theorem, close match* — Bijection between set partitions and vacillating tableaux, interchange of k-noncrossing and k-nonnesting under diagram transposition, and equinumerosity of k-noncrossing and k-nonnesting partitions. (20 declarations; Chen, Deng, Du et al. 2007)
- *theorem, close match* — Corner/addable-cell, vertical-strip, interlacing, and transpose-invariance properties of single-cell diagram steps. (17 declarations; Krattenthaler 2006)

**Sources**: [Chen, Deng, Du et al. 2007](https://doi.org/10.1090/s0002-9947-06-04210-3), *Crossings and nestings of matchings and partitions*; [Krattenthaler 2006](https://doi.org/10.1016/j.aam.2005.12.006), *Growth diagrams, and increasing and decreasing chains in fillings of Ferrers shapes*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Kronecker Linear Independence and Weingarten Truncated-Character Asymptotics

`PaperLib.Order.Partition.WeingartenAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/WeingartenAsymptotics.lean) · 10 public theorems · 1 definitions · 397 lines

Linear-independence criteria for Kronecker partition indicator vectors from Gram determinants, the `s`-divisible noncrossing partition families `NC^{(s)}(k)`, and the universal Weingarten asymptotic trace formula for truncated character moments over arbitrary finite partition families:

1. **`s`-divisible noncrossing partition families**: `Finpartition.ncDivisibleFinset s k` (`NC^{(s)}(k)`), recovering `NC(k)` at `s = 1` and `NC_even(k)` at `s = 2`, and always contained in `NC(k)`.
2. **Strict join block bound and Kronecker Gram linear independence**: for distinct partitions `P ≠ Q`, `2 * #(P ⊔ Q).parts < #P.parts + #Q.parts`; whenever `det G_{D, N} ≠ 0` over a field `K`, the Kronecker indicator vectors `(ξ_P)_{P ∈ D}` in `(ι → Fin N) → K` are `K`-linearly independent and span a subspace of dimension `#D` (and likewise for any subset `D' ⊆ D`).
3. **Universal Weingarten truncated-character asymptotic formula**: for any finite family `D` of partitions of `Fin k` and real truncation parameter `t ≥ 0`, `lim_{N → ∞} Tr((G_{D, N})⁻¹ * G_{D, ⌊t * N⌋₊}) = ∑ P ∈ D, t ^ #P.parts`.

**Main declarations**

- `Finpartition.ncDivisibleFinset`, `Finpartition.mem_ncDivisibleFinset_iff`, `Finpartition.ncDivisibleFinset_one`, `Finpartition.ncDivisibleFinset_two`, `Finpartition.ncDivisibleFinset_subset_ncFinset`: `s`-divisible noncrossing partition families.
- `Finpartition.two_mul_card_parts_sup_lt_of_ne`, `Finpartition.linearIndependent_kroneckerInd_of_det_ne_zero`, `Finpartition.finrank_span_kroneckerInd_of_det_ne_zero`, `Finpartition.linearIndependent_kroneckerInd_of_subset`, `Finpartition.trace_inv_gramMatrixSubfamily_self`: strict join block bound, Kronecker linear independence, span dimension `#D`, and untruncated Weingarten trace `#D`.
- `Finpartition.tendsto_trace_inv_gramMatrixSubfamily_mul_floor`: universal Weingarten asymptotic limit `∑ P ∈ D, t ^ #P.parts` for truncated character moments.

**Literature-linked results**

- *theorem, close match* — Strict join block-count inequality 2 #(P ⊔ Q) &lt; #P + #Q for distinct partitions, linear independence of Kronecker partition vectors from nonvanishing Gram determinants, and universal Weingarten truncated-character trace asymptotics. (10 declarations; Banica & Speicher 2009)

**Sources**: [Banica & Speicher 2009](https://doi.org/10.1016/j.aim.2009.06.009), *Liberation of orthogonal Lie groups*; [Collins & Śniady 2006](https://doi.org/10.1007/s00220-006-1554-3), *Integration with Respect to the Haar Measure on Unitary, Orthogonal and Symplectic Group*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*


### Whitman--Jónsson Lattice Embeddings into Equivalence Relations and Partitions

`PaperLib.Order.Partition.WhitmanEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Partition/WhitmanEmbedding.lean) · 31 public theorems · 38 definitions · 1,164 lines

Explicit colimit proof under standard Lean axioms of Whitman's lattice representation theorem (1946) via Jónsson's four-step equivalence-relation handle extension (1953), in both bounded and unbounded forms, together with equational completeness of equivalence-relation and set-partition lattices for lattice and bounded-lattice identities.

**Main declarations**

- `Lattice.WhitmanCarrier`, `Lattice.WhitmanCarrier.instNontrivial`: direct-limit universe `U` constructed by iterating Jónsson's simultaneous four-edge handle extension over all join defects.
- `Lattice.whitmanBoundedSetoidHom`, `Lattice.whitmanBoundedSetoidEmbedding`, `Lattice.exists_boundedSetoidEmbedding`: every bounded lattice `L` embeds into `Setoid (WhitmanCarrier L)` preserving `⊥`, `⊤`, `⊓`, and `⊔` (with nontrivial carrier whenever `L` is nontrivial).
- `Lattice.whitmanBoundedPartitionHom`, `Lattice.whitmanBoundedPartitionEmbedding`, `Lattice.exists_boundedPartitionEmbedding`: dual `{⊥, ⊤, ⊓, ⊔}`-preserving order embedding of every bounded lattice `L` into the refinement partition lattice `(Setoid.Partitions (WhitmanCarrier Lᵒᵈ))ᵒᵈ`, with nontrivial carrier when `L` is nontrivial, together with sharpness for subsingleton lattices (`Lattice.not_exists_boundedSetoidEmbedding_of_subsingleton`, `Lattice.not_exists_boundedPartitionEmbedding_of_subsingleton`).
- `Lattice.whitmanSetoidHom`, `Lattice.whitmanSetoidEmbedding`, `Lattice.exists_setoidEmbedding`, `Lattice.whitmanPartitionHom`, `Lattice.whitmanPartitionEmbedding`, `Lattice.exists_partitionEmbedding`: Whitman's theorem for arbitrary lattices `L` via `WithBot (WithTop L)`.
- `LatticeTerm.evalBounded`, `LatticeTerm.eval_eq_of_forall_setoid`, `LatticeTerm.eval_eq_of_forall_partitions`, `LatticeTerm.evalBounded_eq_of_forall_setoid`, `LatticeTerm.evalBounded_eq_of_forall_partitions`: equational completeness of equivalence-relation and partition lattices across arbitrary universes.

**Literature-linked results**

- *theorem, close match* — Jónsson's bounded-lattice representation theorem into equivalence-relation and partition lattices, subsingleton sharpness counterexamples, and equational completeness for bounded-lattice identities. (23 declarations; Jónsson 1953)
- *theorem, close match* — Whitman's theorem that every lattice embeds into a lattice of equivalence relations (and dually into a partition lattice), together with equational completeness for lattice identities. (8 declarations; Whitman 1946)

**Sources**: [Jónsson 1953](https://doi.org/10.7146/math.scand.a-10377), *On the representation of lattices*; [Whitman 1946](https://doi.org/10.1090/s0002-9904-1946-08602-4), *Lattices, equivalence relations, and subgroups*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


