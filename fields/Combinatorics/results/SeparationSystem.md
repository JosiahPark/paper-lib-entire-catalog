# Separation System

Area `PaperLib.Combinatorics.SeparationSystem` of DeepMind's PaperLib: 9 modules, 742 public theorems, 150 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 55 | Abstract Separation Systems, Lattices, Orientations, and Structural Submodularity |
| `Defs` | 181 | Abstract Separation Systems: Involutions, Unoriented Separations, Orientations, and Profiles |
| `Fish` | 44 | Relative Bounds, Submodular Sublevel Systems, Regular Tree Sets, and the Abstract Fish Lemma |
| `GraphSeparation` | 92 | Graph Vertex Separations and Robertson–Seymour Tangles |
| `Morphisms` | 93 | Separation Order Morphisms, Element Classes, and Canonical Bridges |
| `ProfileUncrossing` | 67 | Bundled Order-`k` Profiles, Efficiency, and Corner Uncrossing |
| `SetSeparation` | 78 | Set Separations, Set Partitions, Profiles, Tangles, and Incidence Order Functions |
| `SubmodularUniverse` | 80 | Separation Lattice Bridges, Subsystem Profiles, and Submodular Universes |
| `TreeSet` | 52 | Nestedness, Good Separations, Tree Sets, and Consistent Orientations |

### Abstract Separation Systems, Lattices, Orientations, and Structural Submodularity

`PaperLib.Combinatorics.SeparationSystem.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SeparationSystem/Basic.lean) · 55 public theorems · 13 definitions · 556 lines

Domain-agnostic theory of abstract separation systems and universes of separations in the sense of Diestel's tangle framework: partially ordered sets with an order-reversing involution, lattice universes of separations, unoriented pairs, partial and total orientations, consistent orientations, real/ordered order functions, sublevel separation systems, and structural submodularity of sublevel sets of submodular order functions (and monotone compositions thereof).

**Main declarations**

- `Combinatorics.SeparationOrder`: typeclass extending `PartialOrder` with an order-reversing involution `rev` (`rev_rev`, `rev_le_rev_iff`), together with `SeparationOrder.unoriented` and involution/order-reversal lemmas.
- `Combinatorics.SeparationLattice`: lattice universe of separations extending `Lattice` and `SeparationOrder`, with De Morgan laws `SeparationLattice.rev_sup` and `SeparationLattice.rev_inf`, and the canonical product universe `Combinatorics.instSeparationLatticeProdOrderDual` on `α × αᵒᵈ`.
- `Combinatorics.IsRevClosed`, `Combinatorics.IsPartialOrientation`, `Combinatorics.IsOrientation`, `Combinatorics.IsConsistentOrientation`: involution-closed subsystems, partial orientations (characterized via orientations on their symmetrization in `isPartialOrientation_iff_exists_isOrientation`), total orientations with restriction (`IsOrientation.inter_subset`), and consistency (`IsConsistentOrientation`).
- `Combinatorics.IsOrderFunction`, `Combinatorics.sublevel`, `Combinatorics.IsStructurallySubmodular`: order functions, sublevel sets `sublevel S f k`, and structural submodularity deduced from `TauCeti.IsSubmodular` and monotone compositions (`isStructurallySubmodular_sublevel_of_monotone_comp`, `isStructurallySubmodular_sublevel_of_isSubmodular`).
- Witnesses on `ℤ × ℤᵒᵈ`: `Combinatorics.intBox`, `Combinatorics.intBoxPos`, `Combinatorics.isRevClosed_intBox`, `Combinatorics.isOrientation_intBoxPos`, `Combinatorics.isConsistentOrientation_intBoxPos`, `Combinatorics.not_isConsistentOrientation_intInconsistentPair`, `Combinatorics.isOrderFunction_intAbsSum`, `Combinatorics.isSubmodular_intAbsSum`, `Combinatorics.isStructurallySubmodular_intSublevel`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel & Oum 2020](https://doi.org/10.1016/j.aim.2020.107470), *Tangle-tree duality in abstract separation systems*; [Diestel, Hundertmark & Lemanczyk 2018](https://doi.org/10.1007/s00493-017-3595-y), *Profiles of Separations: in Graphs, Matroids, and Beyond*


### Abstract Separation Systems: Involutions, Unoriented Separations, Orientations, and Profiles

`PaperLib.Combinatorics.SeparationSystem.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SeparationSystem/Defs.lean) · 181 public theorems · 32 definitions · 1,116 lines

Carrier-based foundations of abstract separation systems, nested and tree sets, consistent orientations, distinguishing families, structural submodularity, profiles, separation isomorphisms, and separation-closed sub-carriers following Diestel and Elbracht–Kneip.

**Main declarations**

- `Separation.SepInvolution`, `Separation.sepInv`, `Separation.IsOrderReversingInvolution`, `Separation.sepInv_le_iff_le_sepInv`, `Separation.le_sepInv_iff_sepInv_le`, `Separation.sepInv_lt_iff_lt_sepInv`, `Separation.lt_sepInv_iff_sepInv_lt`, `Separation.sepInvOrderIso`, `Separation.IsDegenerate`, `Separation.sepSetoid`, `Separation.UnorientedSep`, `Separation.UnorientedSep.mk`, `Separation.IsSepClosed`, `Separation.unorientedSet`, `Separation.orientedSet`, `Separation.AreNested`, `Separation.AreCrossing`, `Separation.UnorientedSep.IsNested`, `Separation.UnorientedSep.IsCrossing`, `Separation.IsNestedSet`, `Separation.IsTreeSet`, `Separation.IsOrientationOn`, `Separation.IsOrientation`, `Separation.IsConsistent`, `Separation.Distinguishes`, `Separation.DistinguishesFamily`, `Separation.IsNestedSet.isTreeSet_of_distinguishes`, `Separation.IsStructurallySubmodular`, `Separation.HasProfileProperty`, `Separation.IsProfileOn`, `Separation.SepIso`, `Separation.SepIso.mapUnoriented`, `Separation.SepSub`, `Separation.SepSub.unorientedEquiv`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel & Oum 2020](https://doi.org/10.1016/j.aim.2020.107470), *Tangle-tree duality in abstract separation systems*; [Diestel, Hundertmark & Lemanczyk 2018](https://doi.org/10.1007/s00493-017-3595-y), *Profiles of Separations: in Graphs, Matroids, and Beyond*; [Robertson & Seymour 1991](https://doi.org/10.1016/0095-8956(91)90061-n), *Graph minors. X. Obstructions to tree-decomposition*


### Relative Bounds, Submodular Sublevel Systems, Regular Tree Sets, and the Abstract Fish Lemma

`PaperLib.Combinatorics.SeparationSystem.Fish` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SeparationSystem/Fish.lean) · 44 public theorems · 4 definitions · 642 lines

Relative direction predicates (`PointsTowards`, `PointsAway`), the three-case characterization of nestedness, regular tree sets, structural submodularity of sublevel sets of symmetric submodular order functions (using `TauCeti.IsSubmodular`), relative infima and suprema (`IsGLB` / `IsLUB`) in separation posets, the abstract fish lemma, and sharpness of the crossing hypothesis in the fish lemma.

**Main declarations**

- `Separation.PointsTowards`, `Separation.PointsAway`, `Separation.PointsTowards.symm`, `Separation.PointsAway.symm`, `Separation.pointsAway_iff_pointsTowards_sepInv`, `Separation.areNested_iff_comparable_or_pointsTowards_or_pointsAway`.
- `Separation.IsRegularTreeSet`, `Separation.IsRegularTreeSet.isTreeSet`, `Separation.IsRegularTreeSet.subset`, `Separation.SepIso.mapUnoriented_isRegularTreeSet_iff`, `Separation.SepSub.isRegularTreeSet_toAmbientUnoriented_image_iff`, `Separation.IsNestedSet.isRegularTreeSet_of_distinguishes`.
- `Separation.isSepClosed_sublevel_lt`, `Separation.isStructurallySubmodular_sublevel_lt`, `Separation.isSepClosed_sublevel_le`, `Separation.isStructurallySubmodular_sublevel_le`, `Separation.isSepClosed_enatSublevel_lt`, `Separation.isStructurallySubmodular_enatSublevel_lt`.
- `Separation.isGLB_iff_isLUB_sepInv`, `Separation.isLUB_iff_isGLB_sepInv`, `Separation.isLUB_pair_iff_isGLB_sepInv`, `Separation.isGLB_pair_iff_isLUB_sepInv`, `Separation.SepIso.isGLB_image_iff`, `Separation.SepIso.isLUB_image_iff`, `Separation.SepIso.isGLB_pair_iff`, `Separation.SepIso.isLUB_pair_iff`, `Separation.SepSub.isGLB_of_ambient`, `Separation.SepSub.isLUB_of_ambient`, `Separation.SepSub.isGLB_pair_of_ambient`, `Separation.SepSub.isLUB_pair_of_ambient`, `Separation.SepSub.isLUB_pair_sup`, `Separation.SepSub.isGLB_pair_inf`.
- `Separation.AreCrossing.isNested_of_isLUB`, `Separation.AreCrossing.isNested_of_isGLB`, `Separation.fish_lub`, `Separation.fish_glb`, `Separation.fishSharpnessSet`, `Separation.isSepClosed_fishSharpnessSet`, `Separation.exists_nested_isLUB_areCrossing`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel & Oum 2020](https://doi.org/10.1016/j.aim.2020.107470), *Tangle-tree duality in abstract separation systems*; [Diestel, Erde & Weißauer 2019](https://doi.org/10.1016/j.jcta.2019.05.001), *Structural submodularity and tangles in abstract separation systems*; [Diestel, Hundertmark & Lemanczyk 2018](https://doi.org/10.1007/s00493-017-3595-y), *Profiles of Separations: in Graphs, Matroids, and Beyond*


### Graph Vertex Separations and Robertson–Seymour Tangles

`PaperLib.Combinatorics.SeparationSystem.GraphSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SeparationSystem/GraphSeparation.lean) · 92 public theorems · 15 definitions · 845 lines

Universe structure, lattice operations, isomorphism functoriality, separator order identity, bounded-order structural submodularity, Robertson–Seymour graph $k$-tangles (`SimpleGraph.IsTangle`), and clique tangles on simple graphs, built directly on canonical `SimpleGraph.IsSeparation`, `SimpleGraph.TSepLe`, `SimpleGraph.sepSup`, `SimpleGraph.sepInf`, `SimpleGraph.sepMap`, and `SimpleGraph.IsTangle` carriers.

**Main declarations**

- `SimpleGraph.OrientedSep`, `SimpleGraph.OrientedSep.toProd`, `SimpleGraph.OrientedSep.fromProd`, `SimpleGraph.IsSeparation.toOrientedSep`, `SimpleGraph.orientedSepEquivIsSeparation`, `SimpleGraph.OrientedSep.mem_fst_or_snd`, `SimpleGraph.OrientedSep.adj_mem_fst_or_snd`, `SimpleGraph.OrientedSep.le_iff`, `SimpleGraph.OrientedSep.toProd_le_toProd_iff`, `SimpleGraph.OrientedSep.botSep`, `SimpleGraph.OrientedSep.topSep`, `SimpleGraph.OrientedSep.degSep`, `SimpleGraph.OrientedSep.isDegenerate_degSep`, `SimpleGraph.OrientedSep.botSep_ne_topSep`.
- `SimpleGraph.OrientedSep.mapIso`, `SimpleGraph.Iso.orientedSepIso`, `SimpleGraph.OrientedSep.separator`, `SimpleGraph.OrientedSep.order`, `SimpleGraph.OrientedSep.separator_sup_union_separator_inf`, `SimpleGraph.OrientedSep.separator_sup_inter_separator_inf`, `SimpleGraph.OrientedSep.order_sup_add_order_inf`.
- `SimpleGraph.boundedOrderSep`, `SimpleGraph.isSepClosed_boundedOrderSep`, `SimpleGraph.isStructurallySubmodular_boundedOrderSep`, `SimpleGraph.Iso.image_orientedSepIso_boundedOrderSep`, `SimpleGraph.Iso.boundedOrderSepIso`.
- `SimpleGraph.OrientedSep.preimage_isTangle_iff`, `SimpleGraph.IsTangle.isOrientationOn_orientedSep`, `SimpleGraph.IsTangle.isProfileOn_orientedSep`, `SimpleGraph.Iso.isTangle_sepMap_image_iff`, `SimpleGraph.cliqueTangle`, `SimpleGraph.Iso.image_sepMap_cliqueTangle`, `SimpleGraph.Iso.image_orientedSepIso_cliqueTangle`, `SimpleGraph.isTangle_cliqueTangle`, `SimpleGraph.distinguishesTangles_cliqueTangle_of_subset`, `SimpleGraph.distinguishes_orientedSep_cliqueTangle_of_subset`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Robertson & Seymour 1991](https://doi.org/10.1016/0095-8956(91)90061-n), *Graph minors. X. Obstructions to tree-decomposition*; [Diestel & Oum 2020](https://doi.org/10.1016/j.aim.2020.107470), *Tangle-tree duality in abstract separation systems*


### Separation Order Morphisms, Element Classes, and Canonical Bridges

`PaperLib.Combinatorics.SeparationSystem.Morphisms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SeparationSystem/Morphisms.lean) · 93 public theorems · 21 definitions · 679 lines

Order-theoretic API extending `Combinatorics.SeparationOrder` with duality for arbitrary extrema, canonical bridges from `BooleanAlgebra`, `InvolutionLattice`, `SetSeparation`, and `α × αᵒᵈ`, involution-closed subsystems (`SeparationOrder.Subsep`), morphisms (`SeparationOrder.Hom` and `SeparationOrder.Iso`), and element classifications (`IsDegenerate`, `IsSmall`, `IsCoSmall`, `IsTrivial`, `IsCoTrivial`, `IsRegular`).

**Main declarations**

- `Combinatorics.IsRevClosed.sUnion`, `Combinatorics.IsRevClosed.iUnion`, `Combinatorics.IsRevClosed.sdiff`: closure of `IsRevClosed` under arbitrary unions and set differences.
- `Combinatorics.SeparationOrder.selfDualOrderIso`, `Combinatorics.SeparationOrder.rev_lt_iff_lt_rev`, `Combinatorics.SeparationOrder.lt_rev_iff_rev_lt`, `Combinatorics.SeparationOrder.isLUB_rev_image_iff_isGLB`, `Combinatorics.SeparationOrder.isGLB_rev_image_iff_isLUB`: order self-duality, strict reversal equivalences, and De Morgan laws for arbitrary suprema and infima.
- `Combinatorics.SeparationOrder.ofBooleanAlgebra`, `Combinatorics.SeparationOrder.ofInvolutionLattice`, `Combinatorics.SeparationOrder.Subsep`, `Combinatorics.SeparationOrder.Hom`, `Combinatorics.SeparationOrder.Iso`: canonical separation orders, bundled subsystems, homomorphisms, and isomorphisms.
- `Combinatorics.SeparationOrder.IsDegenerate`, `Combinatorics.SeparationOrder.IsSmall`, `Combinatorics.SeparationOrder.IsCoSmall`, `Combinatorics.SeparationOrder.IsTrivial`, `Combinatorics.SeparationOrder.IsCoTrivial`, `Combinatorics.SeparationOrder.IsRegular`: element classifications and characterizations on powersets, `SetSeparation V`, and `α × αᵒᵈ`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel & Oum 2020](https://doi.org/10.1016/j.aim.2020.107470), *Tangle-tree duality in abstract separation systems*; [Diestel, Hundertmark & Lemanczyk 2018](https://doi.org/10.1007/s00493-017-3595-y), *Profiles of Separations: in Graphs, Matroids, and Beyond*


### Bundled Order-`k` Profiles, Efficiency, and Corner Uncrossing

`PaperLib.Combinatorics.SeparationSystem.ProfileUncrossing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SeparationSystem/ProfileUncrossing.lean) · 67 public theorems · 16 definitions · 796 lines

Bundled order-bounded profiles (`Combinatorics.ProfileOf`) over `Combinatorics.SubmodularUniverse`, restriction `ProfileOf.induce`, profile classes (`IsRegular`, `IsClosed`, `IsHereditarilyClosed`, `IsRobust`), separation distinguishing and minimum-order efficiency (`Distinguishes`, `Distinguishable`, `EfficientlyDistinguishes`, `EfficientlyDistinguishesSet`), the Diestel-- Hundertmark--Lemanczyk corner uncrossing theorem (`efficientlyDistinguishes_corner_of_lt`), and a concrete finite submodular universe benchmark on `Set (Fin 3)`.

**Main declarations**

- `Combinatorics.ProfileOf`, `Combinatorics.ProfileOf.emptyProfile`, `Combinatorics.ProfileOf.induce`: bundled `(order, seps)` pairs with induction to smaller orders.
- `Combinatorics.ProfileOf.IsRegular`, `Combinatorics.ProfileOf.IsClosed`, `Combinatorics.ProfileOf.IsHereditarilyClosed`, `Combinatorics.ProfileOf.IsRobust`, `Combinatorics.ProfileOf.IsClosed.isHereditarilyClosed_of_isOrderBoundedChainClosed`: regularity, chain-closedness, hereditary closedness, and robustness of bundled profiles.
- `Combinatorics.ProfileOf.Distinguishes`, `Combinatorics.ProfileOf.Distinguishable`, `Combinatorics.ProfileOf.EfficientlyDistinguishes`, `Combinatorics.ProfileOf.EfficientlyDistinguishesSet`, `Combinatorics.ProfileOf.exists_distinguishes_of_order_eq_of_ne`, `Combinatorics.ProfileOf.exists_efficientlyDistinguishes_of_distinguishable`: distinguishing and minimum-order efficiency predicates.
- `Combinatorics.ProfileOf.efficientlyDistinguishes_corner_of_lt`: corner uncrossing theorem (Lemma 3.6 of Diestel, Hundertmark, and Lemanczyk, *Combinatorica* 39 (2019), 37--75).
- `Combinatorics.ProfileOf.finThreeOrd`, `Combinatorics.ProfileOf.finThreeSubmodularUniverse`, `Combinatorics.ProfileOf.finThreeProfileZero`, `Combinatorics.ProfileOf.finThreeProfileOne`, `Combinatorics.ProfileOf.finThreeSubmodularUniverse_spec`: finite benchmark on `Set (Fin 3)`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel, Hundertmark & Lemanczyk 2018](https://doi.org/10.1007/s00493-017-3595-y), *Profiles of Separations: in Graphs, Matroids, and Beyond*; [Diestel & Oum 2020](https://doi.org/10.1016/j.aim.2020.107470), *Tangle-tree duality in abstract separation systems*


### Set Separations, Set Partitions, Profiles, Tangles, and Incidence Order Functions

`PaperLib.Combinatorics.SeparationSystem.SetSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SeparationSystem/SetSeparation.lean) · 78 public theorems · 25 definitions · 901 lines

Flags: 2 formalization caveats

Canonical lattice universes of oriented separations (`SetSeparation V`) and bipartitions (`SetPartition V`) of an arbitrary set `V`, together with profiles, regularity, three-set tangle consistency, and submodular incidence-based order functions.

**Main declarations**

- `Combinatorics.SetSeparation`: oriented set separations `(A, B)` with `A ∪ B = Set.univ`, equipped with `SeparationLattice (SetSeparation V)`, `SetSeparation.sides`, `SetSeparation.sepSet`, `SetSeparation.ofCompl`, and `SetSeparation.unoriented_eq_iff_sides`.
- `Combinatorics.SetPartition`: oriented bipartitions `(A, B)` with `Disjoint A B` and `A ∪ B = Set.univ`, equipped with `SeparationLattice (SetPartition V)` and the lattice homomorphism `SetPartition.toLatticeHom : LatticeHom (SetPartition V) (SetSeparation V)`.
- `Combinatorics.IsTripleFree`, `Combinatorics.IsSetTangle`, `Combinatorics.IsRegular`, `Combinatorics.IsProfileProp`, `Combinatorics.IsProfile`, `Combinatorics.IsRegularProfile`, `Combinatorics.IsSetTangle.toIsRegularProfile`, `Combinatorics.IsPartitionTripleFree`, `Combinatorics.IsPartitionTangle`: tangle and profile axioms on set separations and partitions.
- `Combinatorics.fiberOrder`, `Combinatorics.incidenceOrder`, `Combinatorics.partitionFiberOrder`, `Combinatorics.partitionIncidenceOrder`: incidence-based order functions, symmetry, nonnegativity, `two_mul_fiberOrder_eq`, and submodularity (`isSubmodular_fiberOrder`, `isSubmodular_incidenceOrder`, `isSubmodular_partitionFiberOrder`, `isSubmodular_partitionIncidenceOrder`).
- Witnesses on `Fin 3` and `Fin 4`: `Combinatorics.fin3PrincipalPartitionTangle`, `Combinatorics.isPartitionTangle_fin3Principal`, `Combinatorics.fin4SmallSepOrientation`, `Combinatorics.isSetTangle_fin4SmallSep`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Robertson & Seymour 1991](https://doi.org/10.1016/0095-8956(91)90061-n), *Graph minors. X. Obstructions to tree-decomposition*; [Diestel, Hundertmark & Lemanczyk 2018](https://doi.org/10.1007/s00493-017-3595-y), *Profiles of Separations: in Graphs, Matroids, and Beyond*; [Diestel, Erde & Weißauer 2019](https://doi.org/10.1016/j.jcta.2019.05.001), *Structural submodularity and tangles in abstract separation systems*


### Separation Lattice Bridges, Subsystem Profiles, and Submodular Universes

`PaperLib.Combinatorics.SeparationSystem.SubmodularUniverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SeparationSystem/SubmodularUniverse.lean) · 80 public theorems · 15 definitions · 585 lines

Lattice-level bridges between `Combinatorics.SeparationLattice`, `InvolutionLattice`, `BooleanAlgebra`, and `Combinatorics.SetSeparation`, together with subuniverses (`Subuniv`), profiles of separation subsystems (`SeparationLattice.IsProfile`, `IsRegularProfile`, `IsClosedProfile`), profile distinction (`Distinguishes`, `DistinguishesSet`), and submodular universes (`Combinatorics.SubmodularUniverse`, `ordSubsys`, `IsOrderBoundedChainClosed`, `IsOrderProfile`).

**Main declarations**

- `Combinatorics.SeparationLattice.toInvolutionLattice`, `Combinatorics.SeparationLattice.ofInvolutionLattice`, `Combinatorics.SeparationLattice.ofBooleanAlgebra`: canonical bridges connecting `SeparationLattice`, `InvolutionLattice`, and `BooleanAlgebra`.
- `Combinatorics.SeparationLattice.IsSubuniverse`, `Combinatorics.SeparationLattice.Subuniv`: subuniverses closed under `rev`, `⊔`, and `⊓`.
- `Combinatorics.SeparationLattice.IsProfile`, `Combinatorics.SeparationLattice.IsRegularProfile`, `Combinatorics.SeparationLattice.IsClosedProfile`, `Combinatorics.SeparationLattice.Distinguishes`, `Combinatorics.SeparationLattice.DistinguishesSet`, `Combinatorics.SeparationLattice.exists_distinguishes_of_ne`: profiles of arbitrary subsystems, regularity, chain-closedness, and separation distinguishing.
- `Combinatorics.isProfile_setSeparation_iff`, `Combinatorics.isRegularProfile_setSeparation_iff`, `Combinatorics.isProfile_of_isSetTangle`: bridges to `SetSeparation V` profiles and tangles.
- `Combinatorics.SubmodularUniverse`, `Combinatorics.SubmodularUniverse.isOrderFunction_ord`, `Combinatorics.SubmodularUniverse.ordSubsys`, `Combinatorics.SubmodularUniverse.isStructurallySubmodular_ordSubsys`, `Combinatorics.SubmodularUniverse.IsOrderBoundedChainClosed`, `Combinatorics.SubmodularUniverse.IsOrderProfile`, `Combinatorics.SeparationLattice.Subuniv.instSubmodularUniverse`: submodular separation universes, bounded-order sublevel systems, and `k`-profiles.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel, Erde & Weißauer 2019](https://doi.org/10.1016/j.jcta.2019.05.001), *Structural submodularity and tangles in abstract separation systems*; [Diestel & Oum 2020](https://doi.org/10.1016/j.aim.2020.107470), *Tangle-tree duality in abstract separation systems*; [Diestel, Hundertmark & Lemanczyk 2018](https://doi.org/10.1007/s00493-017-3595-y), *Profiles of Separations: in Graphs, Matroids, and Beyond*


### Nestedness, Good Separations, Tree Sets, and Consistent Orientations

`PaperLib.Combinatorics.SeparationSystem.TreeSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SeparationSystem/TreeSet.lean) · 52 public theorems · 9 definitions · 574 lines

Theory of nested and crossing separations, good separations in subsets of a separation order, tree sets and regular tree sets, downward-closure characterizations of consistent orientations, Zorn existence of consistent orientations on regular subsystems, and concrete finite and infinite witnesses on `Set (Fin 3)`, `KleeneThreeChain`, and `Set ℕ`.

**Main declarations**

- `Combinatorics.SeparationOrder.IsNestedPair`, `Combinatorics.SeparationOrder.Crosses`, `Combinatorics.SeparationOrder.IsNested`, `Combinatorics.SeparationOrder.IsGood`, `Combinatorics.SeparationOrder.IsTreeSet`, `Combinatorics.SeparationOrder.IsRegularTreeSet`: nestedness, crossing, good separations, and tree sets.
- `Combinatorics.SeparationOrder.Hom.isNestedPair`, `Combinatorics.SeparationOrder.IsRegularTreeSet.isTreeSet`, `Combinatorics.SeparationOrder.isGood_sUnion_of_isChain`: preservation of nestedness, regular tree sets as tree sets, and closure of good powerset separations under chain unions.
- `Combinatorics.IsOrientation.not_isDegenerate`, `Combinatorics.IsConsistentOrientation.inter_subset`, `Combinatorics.isConsistentOrientation_iff_forall_not_rev_lt`, `Combinatorics.isConsistentOrientation_iff_mem_of_le_of_ne_rev`, `Combinatorics.IsConsistentOrientation.mem_of_le_of_not_isCoSmall`, `Combinatorics.IsConsistentOrientation.mem_of_isTrivial`, `Combinatorics.exists_isConsistentOrientation_of_regular`, `Combinatorics.SeparationOrder.exists_isConsistentOrientation`: consistency characterizations and Zorn existence on regular involution-closed subsystems and regular tree sets.
- `Combinatorics.SeparationOrder.finThreeRegularTreeSet_spec`, `Combinatorics.SeparationOrder.kleeneThreeChain_not_isRegular`, `Combinatorics.SeparationOrder.natRayRegularTreeSet_spec`: concrete benchmarks.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel & Oum 2020](https://doi.org/10.1016/j.aim.2020.107470), *Tangle-tree duality in abstract separation systems*; [Diestel, Hundertmark & Lemanczyk 2018](https://doi.org/10.1007/s00493-017-3595-y), *Profiles of Separations: in Graphs, Matroids, and Beyond*; [Diestel, Erde & Weißauer 2019](https://doi.org/10.1016/j.jcta.2019.05.001), *Structural submodularity and tangles in abstract separation systems*


