# Boolean Space

Area `PaperLib.Topology.BooleanSpace` of DeepMind's PaperLib: 9 modules, 359 public theorems, 143 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoundedHomeomorphism` | 3 | Bounded P-Homeomorphism Uniqueness and Finite Classification |
| `CountableBoolean` | 36 | Countable Boolean Algebras, Pseudo-Indecomposability, and Omega-Stone Spaces |
| `OrbitHomeomorphism` | 13 | P-Homeomorphism API and Orbit Transitivity on Trim Partitions |
| `PartitionExistence` | 29 | Direct-Sum Gluing, Branch Spaces, and Existence of Trim Partitions |
| `PosetSystem` | 107 | PO Systems, Ideals, Congruences, and Simple Images |
| `RegularExtension` | 21 | Finite Trim Refinements, Clean Interiors, and Regular Extensions |
| `TrimIsomorphism` | 10 | Type-Preserving Vaught Isomorphisms, Trim Sets, and Primitivity |
| `TrimPartition` | 109 | Poset-Indexed Partitions, Trim Sets, and Trim-Type Ideals |
| `VaughtTheorem` | 31 | Vaught's Isomorphism Criterion and Direct-Factor Schröder–Bernstein for PI Algebras |

### Bounded P-Homeomorphism Uniqueness and Finite Classification

`PaperLib.Topology.BooleanSpace.BoundedHomeomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BooleanSpace/BoundedHomeomorphism.lean) · 3 public theorems · 1 definitions · 611 lines

Global `P`-homeomorphism uniqueness theorems for bounded trim `PosetPartition`s on second-countable Boolean spaces, proved under standard Lean axioms: global uniqueness for bounded trim partitions with matching compact-closure lower sets and discrete minimal cardinalities, and automatic boundedness when the compact-closure locus `L` or PO system `P` is finite.

**Main declarations**

- Inside `TopologicalSpace.PosetPartition`:
- `IsTrim.exists_posetHomeomorph_of_bounded`: two bounded trim `P`-partitions on second-countable Boolean spaces with the same compact-closure lower set `L` and matching discrete minimal cardinalities admit a global `P`-homeomorphism.
- `IsTrim.exists_posetHomeomorph_of_finite_lower`, `IsTrim.exists_posetHomeomorph_of_finite`: automatic boundedness and global `P`-homeomorphism uniqueness when `L` or `P` is finite.

**Sources**: [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras, Vol. 1*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; [Pierce 1972](https://doi.org/10.1090/memo/0130), *Compact zero-dimensional metric spaces of finite type*; [Hansoul 1985](https://doi.org/10.1007/bf01188060), *Primitive Boolean algebras: Hanf and Pierce reconciled*; [Hanf 1974](https://doi.org/10.1090/pspum/025/0379182), *Primitive Boolean algebras*


### Countable Boolean Algebras, Pseudo-Indecomposability, and Omega-Stone Spaces

`PaperLib.Topology.BooleanSpace.CountableBoolean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BooleanSpace/CountableBoolean.lean) · 36 public theorems · 9 definitions · 666 lines

This module develops the direct-factor preorder on Boolean algebras, pseudo-indecomposable (PI) elements and primitive generalized Boolean algebras, and the compact-open basis, zero-dimensionality, and countability duality for locally compact Boolean spaces.

**Main declarations**

- `BooleanAlgebra.IsDirectFactor`, `BooleanAlgebra.isDirectFactor_def`, `BooleanAlgebra.isDirectFactor_iff`, `BooleanAlgebra.isDirectFactor_refl`, `BooleanAlgebra.isDirectFactor_trans`, `BooleanAlgebra.isDirectFactor_of_orderIso`, `BooleanAlgebra.isDirectFactor_prod_left`, `BooleanAlgebra.isDirectFactor_prod_right`: the direct-factor preorder `A ≤_df B` (`∃ b : B, Nonempty (A ≃o Set.Iic b)`).
- `GeneralizedBooleanAlgebra.IsPseudoIndecomposable`, `GeneralizedBooleanAlgebra.isPseudoIndecomposable_def`, `GeneralizedBooleanAlgebra.isPseudoIndecomposable_iff`, `GeneralizedBooleanAlgebra.IsPseudoIndecomposable.ne_bot`, `OrderIso.isPseudoIndecomposable_iff`, `GeneralizedBooleanAlgebra.IsPrimitive`, `GeneralizedBooleanAlgebra.isPrimitive_def`, `GeneralizedBooleanAlgebra.isPrimitive_iff`: pseudo-indecomposable elements and primitive generalized Boolean algebras.
- `StoneSpectrum.secondCountableTopology`, `StoneSpectrum.instIsBooleanSpace`: second-countability and Boolean-space structure of `StoneSpectrum B`.
- `IsBooleanSpace.toZeroDimensionalSpace`, `IsBooleanSpace.of_locallyCompact_zeroDimensional`, `IsBooleanSpace.instCompactOpensSubtype`, `IsBooleanSpace.instSigma`: zero-dimensionality, locally compact zero-dimensional equivalence, compact-open subspaces, and discrete disjoint unions for `PaperLib.IsBooleanSpace`.
- `TopologicalSpace.CompactOpens.isTopologicalBasis`, `TopologicalSpace.CompactOpens.instCountable_iff_secondCountableTopology`, `TopologicalSpace.CompactOpens.subspaceCompactOpensOrderIso`, `TopologicalSpace.CompactOpens.subspaceClopensOrderIso`: compact-open basis, countable compact-open characterization of $\omega$-Stone spaces, and principal-interval subspace isomorphisms.

**Sources**: [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras, Vol. 1*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Hanf 1974](https://doi.org/10.1090/pspum/025/0379182), *Primitive Boolean algebras*; [Ketonen 1978](https://doi.org/10.2307/1970929), *The Structure of Countable Boolean Algebras*; [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*


### P-Homeomorphism API and Orbit Transitivity on Trim Partitions

`PaperLib.Topology.BooleanSpace.OrbitHomeomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BooleanSpace/OrbitHomeomorphism.lean) · 13 public theorems · 2 definitions · 995 lines

Basic algebraic and topological invariance API for `IsPosetHomeomorph`, together with the orbit-transitivity theorem for trim `PosetPartition`s on second-countable Boolean spaces, proved under standard Lean axioms: two points lie in the same `P`-automorphism orbit if and only if they share the same `trimIdeal`.

**Main declarations**

- Inside `TopologicalSpace.PosetPartition`:
- `IsPosetHomeomorph.eq_mapHomeomorph`, `IsPosetHomeomorph.refl`, `IsPosetHomeomorph.symm`, `IsPosetHomeomorph.trans`, `IsPosetHomeomorph.apply_mem_part_iff`, `IsPosetHomeomorph.type_image`, `IsPosetHomeomorph.isTrimSet_iff`, `IsPosetHomeomorph.trimIdeal_eq`, `IsPosetHomeomorph.isCompact_closure_partUnion_iff`, `IsPosetHomeomorph.isCompact_closure_part_iff`, `IsPosetHomeomorph.ncard_part`: algebraic and topological invariance properties of `P`-homeomorphisms.
- `IsTrim.exists_isPosetHomeomorph_apply_eq`, `IsTrim.trimIdeal_eq_iff_exists_isPosetHomeomorph`: two points in a trim `P`-partition of a second-countable Boolean space lie in the same `P`-homeomorphism orbit if and only if they have the same `trimIdeal`.

**Sources**: [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras, Vol. 1*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; [Pierce 1972](https://doi.org/10.1090/memo/0130), *Compact zero-dimensional metric spaces of finite type*; [Hansoul 1985](https://doi.org/10.1007/bf01188060), *Primitive Boolean algebras: Hanf and Pierce reconciled*; [Hanf 1974](https://doi.org/10.1090/pspum/025/0379182), *Primitive Boolean algebras*


### Direct-Sum Gluing, Branch Spaces, and Existence of Trim Partitions

`PaperLib.Topology.BooleanSpace.PartitionExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BooleanSpace/PartitionExistence.lean) · 29 public theorems · 17 definitions · 1,453 lines

Existence theory for trim poset-indexed partitions of Boolean spaces, following Pierce (1972), Hanf (1974), Hansoul (1985), and Apps (2023): homeomorphism transport and direct-sum / open-cover gluing of trim partitions, the compact Boolean tree-branch space of a rooted partially ordered system, and existence of second-countable Boolean spaces realizing prescribed extended PO systems.

**Main declarations**

- Inside `TopologicalSpace` and `TopologicalSpace.PosetPartition`:
- `CompactOpens.mapHomeomorph`, `CompactOpens.sigmaMk`, `openCoverHomeomorph`, `PosetPartition.mapHomeomorph`, `PosetPartition.sigma`, `PosetPartition.openCover`: transport and direct-sum / pairwise-disjoint open-cover gluing of trim partitions.
- `PosetPartition.BranchSpace`, `PosetPartition.branchPartition`, `PosetPartition.branchPartition_isTrim`, `PosetPartition.branchPartition_isTrimSet_top`, `PosetPartition.branchPartition_ncard_part_root_of_mem_irreflexiveSet`: compact Boolean tree-branch space of a rooted PO system `(Q, r)` and its canonical `r`-trim `Q`-partition.
- `PosetPartition.exists_trim_partition_of_extended`, `PosetPartition.exists_bounded_trim_partition`, `PosetPartition.exists_compact_trim_partition`, `PosetPartition.exists_unbounded_trim_partition`, `PosetPartition.exists_trim_partition`, `PosetPartition.exists_bounded_and_unbounded_trim_partitions_same_invariants`: existence of second-countable Boolean spaces with prescribed trim `(P, L, f)`-partitions and a concrete bounded/unbounded realization witness.

**Sources**: [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras, Vol. 1*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; Engelking 1989, *General Topology*; [Pierce 1972](https://doi.org/10.1090/memo/0130), *Compact zero-dimensional metric spaces of finite type*; [Hansoul 1985](https://doi.org/10.1007/bf01188060), *Primitive Boolean algebras: Hanf and Pierce reconciled*; [Hanf 1974](https://doi.org/10.1090/pspum/025/0379182), *Primitive Boolean algebras*


### PO Systems, Ideals, Congruences, and Simple Images

`PaperLib.Topology.BooleanSpace.PosetSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BooleanSpace/PosetSystem.lean) · 107 public theorems · 53 definitions · 1,007 lines

Partially ordered systems (PO systems, formalized via `Order.PosetOrder`)---sets equipped with a transitive, antisymmetric binary relation `<` that need not be irreflexive---together with induced partial orders, ideal completions, separation and compactness, morphisms, congruences, and the Pierce--Hansoul Simple Image Theorem.

**Main declarations**

- `Order.PosetOrder`, `Order.PartialOrder.toPosetOrder`, and inside `Order.PosetOrder`: `le`, `toPartialOrder`, `sstrict`, `reflexiveSet`, `irreflexiveSet`, `lowerClosure`, `upperClosure`, `minElems`, `maxElems`, `Dual`, `IsLowerSet`, `IsUpperSet`, `IsFiniteFoundation`, `HasFiniteFoundation`, `finiteFoundationSet`, `Ideal`, `Ideal.principal`, `Ideal.irreflexiveSet_eq`, `IsLUB`, `IsSeparated`, `IsCompact`, `Embedding`, `IsWeaklySeparated`, `IsOmegaComplete`, `Hom`, `Iso`, `Congruence`, `Hom.kerCongruence`, `Hom.quotientKerIsoOfSurjective`, `Hom.existsUnique_factor_of_surjective`, `IsSimple`, `isSimple_iff_injective_hom`, `maxCongruence`, `SimpleImage`, `simpleImageHom`, `isSimple_simpleImage`, `unique_surjective_hom_simpleImage`, `existsUnique_iso_simpleImage_of_isSimple`, `eq_refl_of_iso_simpleImage`, `existsUnique_factor_simpleImage`.

**Sources**: [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras, Vol. 1*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; [Pierce 1972](https://doi.org/10.1090/memo/0130), *Compact zero-dimensional metric spaces of finite type*; [Hansoul 1985](https://doi.org/10.1007/bf01188060), *Primitive Boolean algebras: Hanf and Pierce reconciled*


### Finite Trim Refinements, Clean Interiors, and Regular Extensions

`PaperLib.Topology.BooleanSpace.RegularExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BooleanSpace/RegularExtension.lean) · 21 public theorems · 3 definitions · 1,083 lines

Structural refinement and extension theorems for semi-trim and trim `PosetPartition`s of Boolean spaces, following Pierce (1972), Hansoul (1985), and Apps (2023): finite minimal-type generators, finite pairwise-disjoint trim refinements of compact-open sets, finite foundations of compact closures, closedness and finiteness of minimal parts, clean interiors, non-separatedness of non-trim indices, and the preservation and existence of regular extensions.

**Main declarations**

- Inside `TopologicalSpace.PosetPartition`:
- `IsSemiTrim.finite_minElems_and_upperClosure`, `IsSemiTrim.finite_minElems_type`, `IsSemiTrim.type_eq_upperClosure_minElems`, `IsSemiTrim.exists_finset_trim_partition`: finite minimal types and pairwise-disjoint trim refinements of compact-open subsets.
- `IsSemiTrim.hasFiniteFoundation_of_isCompact_closure_partUnion`, `IsSemiTrim.mem_finiteFoundationSet_of_isCompact_closure_part`, `IsTrim.isClosed_part_of_mem_minElems`, `IsTrim.finite_part_iff`: finite foundations of compact closures and finiteness characterization of parts.
- `cleanInterior`, `cleanInterior_part`, `cleanInterior_isTrimSet_iff`, `cleanInterior_isTrim`: the clean interior of a semi-trim `P`-partition as a trim `↥X.trimIndex`-partition with identical trim sets.
- `IsSemiTrim.not_isSeparated_of_notMem_trimIndex`: indices outside `X.trimIndex` are not separated in `P`.
- `IsRegularExtension`, `IsRegularExtension.isTrimSet_iff`, `IsRegularExtension.trimIndex_eq`, `IsRegularExtension.image_irreflexiveSet_eq`, `IsRegularExtension.isSemiTrim`: regular extensions preserve trim sets, trim indices, irreflexive elements, and semi-trimness.
- `IsTrim.exists_complete_isSemiTrim_regular_extension`: existence of complete semi-trim regular extensions on second-countable Boolean spaces.

**Sources**: [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras, Vol. 1*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; [Pierce 1972](https://doi.org/10.1090/memo/0130), *Compact zero-dimensional metric spaces of finite type*; [Hansoul 1985](https://doi.org/10.1007/bf01188060), *Primitive Boolean algebras: Hanf and Pierce reconciled*


### Type-Preserving Vaught Isomorphisms, Trim Sets, and Primitivity

`PaperLib.Topology.BooleanSpace.TrimIsomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BooleanSpace/TrimIsomorphism.lean) · 10 public theorems · 8 definitions · 1,253 lines

Back-and-forth isomorphism and homeomorphism theorems for semi-trim and trim `PosetPartition`s on second-countable Boolean spaces, proved under standard Lean axioms following Pierce (1972), Hansoul (1985), and Apps (2023): two-space type-and-multiplicity-preserving Vaught relations, isomorphism and pseudo-indecomposability of trim compact-open sets, and primitivity of compact-open generalized Boolean algebras admitting semi-trim partitions.

**Main declarations**

- Inside `TopologicalSpace.PosetPartition`:
- `IsSemiTrim.exists_compactOpen_orderIso`, `IsTrim.exists_compactOpen_posetHomeomorph`, `IsTrim.exists_posetHomeomorph_of_compact`: two-space type-preserving order isomorphisms and part- and ideal-preserving homeomorphisms between compact-open subsets and compact spaces.
- `IsSemiTrim.nonempty_orderIso_of_isTrimSet`, `IsSemiTrim.nonempty_homeomorph_of_isTrimSet`, `IsTrim.exists_homeomorph_of_isTrimSet`, `IsSemiTrim.isPseudoIndecomposable_of_isTrimSet`, `IsTrim.isPseudoIndecomposable_of_isTrimSet`: isomorphism and pseudo-indecomposability of trim sets.
- `IsSemiTrim.isPrimitive`, `IsTrim.isPrimitive`: any second-countable Boolean space admitting a semi-trim or trim `P`-partition has a primitive algebra of compact-open sets.

**Sources**: [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras, Vol. 1*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; [Pierce 1972](https://doi.org/10.1090/memo/0130), *Compact zero-dimensional metric spaces of finite type*; [Hansoul 1985](https://doi.org/10.1007/bf01188060), *Primitive Boolean algebras: Hanf and Pierce reconciled*; [Hanf 1974](https://doi.org/10.1090/pspum/025/0379182), *Primitive Boolean algebras*


### Poset-Indexed Partitions, Trim Sets, and Trim-Type Ideals

`PaperLib.Topology.BooleanSpace.TrimPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BooleanSpace/TrimPartition.lean) · 109 public theorems · 28 definitions · 1,469 lines

Theory of partitions of topological and Boolean spaces indexed by partially ordered systems (`Order.PosetOrder`), following Pierce (1972), Hansoul (1985), and Apps (2023): trim compact-open neighborhoods, trim, strongly semi-trim, and semi-trim partitions, relabellings, subspace restrictions, trim-set splitting, trim-type ideals, and ideal realization on second-countable Boolean spaces.

**Main declarations**

- Inside `TopologicalSpace` and `TopologicalSpace.PosetPartition`: `PosetPartition`, `support`, `partUnion`, `label`, `type`, `IsTrimSet`, `trimSets`, `allTrimSets`, `trimIndex`, `trimNhds`, `trimTypeSet`, `IsClean`, `IsComplete`, `HasTrimBasis`, `IsFull`, `AllClean`, `CleanDense`, `TrimPartsClean`, `IsTrim`, `IsSemiTrim`, `IsStronglySemiTrim`, `IsPosetHomeomorph`, `relabel`, `restrict`, `isUpperSet_type`, `part_subset_closure_part_iff`, `IsTrimSet.sup`, `IsSemiTrim.exists_trimSet_le_and_sdiff`, `semiTrimIdeal`, `trimIdeal`, `isLUB_trimNhds_basis`, `IsSemiTrim.isLUB_trimTypeSet`, `IsSemiTrim.isClean_iff_exists_principal`, `IsTrim.trimIdeal_eq_principal_iff`, `IsSemiTrim.isClean_of_mem_irreflexiveSet`, `countable_trimIndex`, `IsTrim.countable`, `IsSemiTrim.exists_mem_semiTrimIdeal_eq`, `IsTrim.exists_mem_trimIdeal_eq`.

**Sources**: [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras, Vol. 1*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; Engelking 1989, *General Topology*; [Pierce 1972](https://doi.org/10.1090/memo/0130), *Compact zero-dimensional metric spaces of finite type*; [Hansoul 1985](https://doi.org/10.1007/bf01188060), *Primitive Boolean algebras: Hanf and Pierce reconciled*; [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*


### Vaught's Isomorphism Criterion and Direct-Factor Schröder–Bernstein for PI Algebras

`PaperLib.Topology.BooleanSpace.VaughtTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BooleanSpace/VaughtTheorem.lean) · 31 public theorems · 22 definitions · 860 lines

This module establishes clopen transport isomorphisms for topological spaces, Vaught's back-and-forth isomorphism criterion for countable Boolean algebras, and the Vaught–Hanf direct-factor Schröder–Bernstein and product-absorption theorems for countable pseudo-indecomposable Boolean and generalized Boolean algebras.

**Main declarations**

- `TopologicalSpace.Clopens.subspaceOrderIso`, `TopologicalSpace.Clopens.sumOrderIso`, `TopologicalSpace.Clopens.orderIsoOfHomeomorph`, `TopologicalSpace.Clopens.complSumHomeomorph`: clopen principal-interval, disjoint-union, homeomorphism transport, and clopen-partition maps.
- `BooleanAlgebra.IsVaughtRelation`, `BooleanAlgebra.IsVaughtRelation.symm`, `BooleanAlgebra.IsVaughtRelation.ofOrderIso`, `BooleanAlgebra.IsVaughtRelation.ofDenselyOrdered`: elementwise Vaught relations between Boolean algebras in independent universes.
- `BooleanAlgebra.IsVaughtRelation.exists_orderIso_mem_atom_rel`, `BooleanAlgebra.IsVaughtRelation.nonempty_orderIso`, `BooleanAlgebra.IsVaughtRelation.exists_orderIso_of_sup_closed`: Vaught's Isomorphism Criterion for countable Boolean algebras via finite partitions.
- `BooleanAlgebra.prod_isDirectFactor`, `BooleanAlgebra.isDirectFactor_or_of_isPseudoIndecomposable_prod`, `BooleanAlgebra.nonempty_orderIso_of_isPseudoIndecomposable_of_isDirectFactor`: the Vaught–Hanf Schröder–Bernstein theorem for countable pseudo-indecomposable Boolean algebras.
- `GeneralizedBooleanAlgebra.IsPseudoIndecomposable.top_iic`, `GeneralizedBooleanAlgebra.orderIso_prod_of_isPseudoIndecomposable_of_disjoint`, `GeneralizedBooleanAlgebra.orderIso_self_prod_of_isPseudoIndecomposable_of_disjoint`, `GeneralizedBooleanAlgebra.orderIso_prod_of_isPseudoIndecomposable`: direct-product absorption corollaries for pseudo-indecomposable intervals in countable generalized Boolean algebras, with positive and negative witnesses under standard Lean axioms.

**Sources**: [Koppelberg 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras, Vol. 1*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; [Hanf 1974](https://doi.org/10.1090/pspum/025/0379182), *Primitive Boolean algebras*; [Ketonen 1978](https://doi.org/10.2307/1970929), *The Structure of Countable Boolean Algebras*


