# Rigidity Symmetric Frameworks

Area `PaperLib.Combinatorics.RigiditySymmetricFrameworks` of DeepMind's PaperLib: 17 modules, 787 public theorems, 165 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EquivariantRigidity/Defs` | 36 | Equivariant Bar-Joint Frameworks: Definitions and Representations |
| `EquivariantRigidity/MaxwellCalladine` | 27 | Equivariant Rigidity: Intertwining, Idempotent Splitting, and Maxwell--Calladine Counting |
| `EquivariantRigidity/SquareWitness` | 23 | Equivariant Rigidity: Centered Planar Square Witnesses under Half-Turn Symmetry |
| `FrameMatroid/Defs` | 36 | Frame Independence and Balanced Connected Components on Gain Graphs |
| `FrameMatroid/Matroid` | 25 | Zaslavsky's Frame Matroid, Cycle Specialization, and Loop Separation |
| `FrameMatroid/Rank` | 18 | Balanced Component Counts and Submodular Frame Rank |
| `GainGraph/Balanced` | 31 | Gain Graphs: Path-Gain Calculus, Homotopy Descent, Balance, and Spanning-Tree Normalization |
| `GainGraph/Defs` | 49 | Gain Graphs: Graph Isomorphisms, Path Gains, Switching, and Balance Definitions |
| `GainGraph/DerivedCovering` | 39 | Gain Graphs: Derived Voltage Coverings, Deck Actions, Path Lifting, and Witnesses |
| `GainGraph/LabelledReduction` | 100 | Labelled Multigraphs, Vertex-Deletion Edge-Addition, Split-Tightness, and Forcing Counts |
| `GainGraph/Multigraph` | 114 | Oriented Gain Multigraphs, Walk Gains, Balance, Switching, and Isomorphisms |
| `OrbitRigidity/AffineMatrix` | 88 | Affine Orbit Rigidity Matrices, Switching Invariance, and Generic Rank |
| `OrbitRigidity/BottemaWitness` | 26 | Planar $C_2$-Symmetric Bottema--Bricard $K_{3, 3}$ Mechanism and Diamond Separation |
| `OrbitRigidity/Eigenblock` | 25 | Phase-Twisted Orbit Rigidity Operators and $\chi$-Eigenblock Equivalences |
| `OrbitRigidity/QuotientGain` | 30 | Quotient Gain Graphs and Covering Reconstruction |
| `SparsityMatroid` | 89 | Sparsity, `(k, ℓ)`-Count Matroids, and Laman Combinatorics |
| `TightMultigraph` | 31 | `(k, l)`-Tight and `(2, l)`-Sparse Multigraph Combinatorics |

### Equivariant Bar-Joint Frameworks: Definitions and Representations

`PaperLib.Combinatorics.RigiditySymmetricFrameworks.EquivariantRigidity.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RigiditySymmetricFrameworks/EquivariantRigidity/Defs.lean) · 36 public theorems · 10 definitions · 415 lines

This module couples graph symmetries with orthogonal representations on real inner product spaces to define equivariant Asimow--Roth bar-joint frameworks, their joint-velocity and edge-strain representations, reversal-invariant edge strains, and full symmetric infinitesimal rigidity:

- **Graph symmetries, orthogonal representations, and equivariant configurations**: `EuclideanGeometry.IsGraphSymmetry`, `EuclideanGeometry.IsOrthogonalRepresentation`, and `EuclideanGeometry.IsEquivariantConfig` on arbitrary vertex sets and real inner product spaces.
- **Joint-velocity and edge-strain representations**: `EuclideanGeometry.velocityRep`, `EuclideanGeometry.directedEdgeRep`, `EuclideanGeometry.symEdgeStrainSubmodule`, `EuclideanGeometry.symEdgeStrainLinearEquivEdgeSet`, `EuclideanGeometry.finrank_symEdgeStrainSubmodule`, `EuclideanGeometry.symRigidityMap`, `EuclideanGeometry.symEdgeRep`, and `EuclideanGeometry.IsSymmetricallyRigid`.

**Main declarations**

- `EuclideanGeometry.IsGraphSymmetry`, `EuclideanGeometry.IsOrthogonalRepresentation`, `EuclideanGeometry.IsEquivariantConfig`: graph-automorphism actions, orthogonal representations, and $(\Gamma, \tau)$-equivariant joint configurations.
- `EuclideanGeometry.velocityRep`, `EuclideanGeometry.mem_velocityRep_invariants_iff`, `EuclideanGeometry.directedEdgeRep`: joint-velocity and directed-edge strain representations.
- `EuclideanGeometry.symEdgeStrainSubmodule`, `EuclideanGeometry.symEdgeStrainLinearEquivEdgeSet`, `EuclideanGeometry.finrank_symEdgeStrainSubmodule`, `EuclideanGeometry.symRigidityMap`, `EuclideanGeometry.ker_symRigidityMap`, `EuclideanGeometry.symEdgeRep`, `EuclideanGeometry.IsSymmetricallyRigid`: reversal-invariant edge strains, corestricted rigidity operator, restricted edge representation, and full symmetric infinitesimal rigidity.

**Sources**: [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Schulze 2009](https://doi.org/10.1007/s00454-009-9231-x), *Symmetric Versions of Laman’s Theorem*; [Connelly, Fowler, Guest et al. 2008](https://doi.org/10.1016/j.ijsolstr.2008.09.023), *When is a symmetric pin-jointed framework isostatic?*; [Asimow & Roth 1978](https://doi.org/10.1090/s0002-9947-1978-0511410-9), *The Rigidity of Graphs*


### Equivariant Rigidity: Intertwining, Idempotent Splitting, and Maxwell--Calladine Counting

`PaperLib.Combinatorics.RigiditySymmetricFrameworks.EquivariantRigidity.MaxwellCalladine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RigiditySymmetricFrameworks/EquivariantRigidity/MaxwellCalladine.lean) · 27 public theorems · 2 definitions · 444 lines

This module establishes equivariance of the Asimow--Roth rigidity operator, ambient rigid-motion conjugation, group-algebra idempotent splittings, Reynolds averaging of symmetric trivial flexes, and the cyclic symmetry-adapted Maxwell--Calladine index and mechanism-forcing theorems:

- **Equivariance and ambient conjugation**: equivariance of `asimowRothRigidityMap` and `symRigidityMap`, ambient conjugation `EuclideanGeometry.conjRigidMotion` on $\mathcal{R}(V)$ and $\mathfrak{so}(V) \times V$, and $\Gamma$-invariance of infinitesimal and trivial flex submodules.
- **Group-algebra idempotent splitting and Reynolds averaging**: group-algebra intertwining via `Representation.asAlgebraHom`, kernel splitting along idempotents $e = e^2 \in \mathbb{R}[\Gamma]$, and Reynolds averaging producing $\Gamma$-equivariant ambient rigid motions for finite $\Gamma$.
- **Cyclic Maxwell--Calladine mechanism forcing**: `EuclideanGeometry.cyclic_maxwell_calladine_index` and `EuclideanGeometry.exists_nontrivial_symmetric_flex_of_lt`.

**Main declarations**

- `EuclideanGeometry.asimowRothRigidityMap_comp_velocityRep`, `EuclideanGeometry.symRigidityMap_comp_velocityRep`, `EuclideanGeometry.isIntertwining_asimowRothRigidityMap`, `EuclideanGeometry.isIntertwining_symRigidityMap`, `EuclideanGeometry.conjRigidMotion`, `EuclideanGeometry.IsInfinitesimalRigidMotion.conjRigidMotion`, `EuclideanGeometry.conjSkewSymmetricLinearMap`, `EuclideanGeometry.infinitesimalRigidMotionLinearEquiv_conjRigidMotion`, `EuclideanGeometry.restrictToConfig_conjRigidMotion`, `EuclideanGeometry.trivial_inf_invariants_le_flex_inf_invariants`, `EuclideanGeometry.IsInfinitesimallyRigid.isSymmetricallyRigid`.
- `EuclideanGeometry.asimowRothRigidityMap_comp_asAlgebraHom`, `EuclideanGeometry.symRigidityMap_comp_asAlgebraHom`, `EuclideanGeometry.map_range_asAlgebraHom_le`, `EuclideanGeometry.infinitesimalFlexSubmodule_inf_range_asAlgebraHom`, `EuclideanGeometry.ker_domRestrict_range_asAlgebraHom`, `EuclideanGeometry.exists_equivariant_rigidMotion_of_mem_trivial_inf_invariants`.
- `EuclideanGeometry.cyclic_maxwell_calladine_index`, `EuclideanGeometry.exists_nontrivial_symmetric_flex_of_lt`.

**Sources**: [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Connelly, Fowler, Guest et al. 2008](https://doi.org/10.1016/j.ijsolstr.2008.09.023), *When is a symmetric pin-jointed framework isostatic?*; [Schulze 2009](https://doi.org/10.1007/s00454-009-9231-x), *Symmetric Versions of Laman’s Theorem*; [Schulze & Whiteley 2010](https://doi.org/10.1007/s00454-010-9317-5), *The Orbit Rigidity Matrix of a Symmetric Framework*


### Equivariant Rigidity: Centered Planar Square Witnesses under Half-Turn Symmetry

`PaperLib.Combinatorics.RigiditySymmetricFrameworks.EquivariantRigidity.SquareWitness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RigiditySymmetricFrameworks/EquivariantRigidity/SquareWitness.lean) · 23 public theorems · 3 definitions · 428 lines

This module constructs concrete planar witnesses under half-turn $\mathbb{Z}^\times$ symmetry separating symmetric infinitesimal rigidity from symmetric flexibility on the centered square $((1, 0), (0, 1), (-1, 0), (0, -1))$ in $\mathbb{R}^2$:

- **Half-turn action and antipodal representation**: scoped half-turn action `EuclideanGeometry.HalfTurnFinFour` of $\mathbb{Z}^\times$ on `Fin 4` and orthogonal antipodal representation `EuclideanGeometry.antipodalRep`.
- **Positive and negative rigidity witnesses**: `EuclideanGeometry.centeredSquareConfig` and `EuclideanGeometry.centeredSquareShear`, proving that $(K_4, p)$ satisfies `IsSymmetricallyRigid` while $(C_4, p)$ satisfies `¬ IsSymmetricallyRigid` both via the explicit rhombic squeeze flex and via the symmetry-adapted Maxwell--Calladine bound $2 + 1 < 4$.

**Main declarations**

- `EuclideanGeometry.HalfTurnFinFour.instSMulIntUnitsFinFour`, `EuclideanGeometry.HalfTurnFinFour.instMulActionIntUnitsFinFour`: scoped half-turn action on `Fin 4`.
- `EuclideanGeometry.antipodalRep`, `EuclideanGeometry.isOrthogonalRepresentation_antipodalRep`, `EuclideanGeometry.centeredSquareConfig`, `EuclideanGeometry.affineSpan_range_centeredSquareConfig`, `EuclideanGeometry.isEquivariantConfig_centeredSquareConfig`, `EuclideanGeometry.isGraphSymmetry_cycleGraph_four`, `EuclideanGeometry.centeredSquareShear`: antipodal representation, centered square configuration, and rhombic squeeze flex.
- `EuclideanGeometry.isSymmetricallyRigid_top_centeredSquareConfig`, `EuclideanGeometry.centeredSquareShear_mem_flex_and_invariants_notMem_trivial`, `EuclideanGeometry.centeredSquare_cycleGraph_four_maxwell_calladine_lt`, `EuclideanGeometry.exists_nontrivial_symmetric_flex_cycleGraph_four_centeredSquareConfig`, `EuclideanGeometry.not_isSymmetricallyRigid_cycleGraph_four_centeredSquareConfig`: positive and negative symmetric rigidity witnesses separating $K_4$ from $C_4$.

**Sources**: [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Connelly, Fowler, Guest et al. 2008](https://doi.org/10.1016/j.ijsolstr.2008.09.023), *When is a symmetric pin-jointed framework isostatic?*; [Schulze 2009](https://doi.org/10.1007/s00454-009-9231-x), *Symmetric Versions of Laman’s Theorem*


### Frame Independence and Balanced Connected Components on Gain Graphs

`PaperLib.Combinatorics.RigiditySymmetricFrameworks.FrameMatroid.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RigiditySymmetricFrameworks/FrameMatroid/Defs.lean) · 36 public theorems · 4 definitions · 467 lines

Let `Γ` be a graph with fixed-point-free dart reversal (`TauCeti.SerreGraph`) and let `G` be a (not necessarily abelian) group. On the undirected geometric edge set `Γ.Edge = E₀ / ~_rev` with underlying multigraph `Γ.toGraph : Graph Γ.V Γ.Edge`, each subset `F : Set Γ.Edge` lifts to a reversal-closed preimage dart set `Γ.edgePreimageDarts F = {e ∈ Γ.E | Γ.edge e ∈ F}`.

**Main declarations**

- `TauCeti.SerreGraph.edgePreimageDarts`, `TauCeti.SerreGraph.restrictEdges`, `TauCeti.SerreGraph.toGraph_edgeVertexSpan_eq`, `TauCeti.SerreGraph.instFiniteEdge`.
- `TauCeti.SerreGraph.IsFrameIndep`, `TauCeti.SerreGraph.isFrameIndep_empty`, `TauCeti.SerreGraph.IsFrameIndep.subset`, `TauCeti.SerreGraph.isFrameIndep_switchGain_iff`, `TauCeti.SerreGraph.IsSwitchingEquiv.isFrameIndep_iff`, `TauCeti.SerreGraph.IsBalanced.isFrameIndep_iff_isKLSparseSet`.
- `TauCeti.SerreGraph.IsBalancedComponent`, `TauCeti.SerreGraph.isBalancedComponent_iff_exists_potential`, `TauCeti.SerreGraph.exists_eq_mul_const_of_component_potential`, `TauCeti.SerreGraph.isBalancedOn_edgePreimageDarts_of_isForest`, `TauCeti.SerreGraph.isBalancedComponent_of_isForest`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Zaslavsky 1989](https://doi.org/10.1016/0095-8956(89)90063-4), *Biased graphs. I. Bias, balance, and gains*; [Zaslavsky 1991](https://doi.org/10.1016/0095-8956(91)90005-5), *Biased graphs. II. The three matroids*


### Zaslavsky's Frame Matroid, Cycle Specialization, and Loop Separation

`PaperLib.Combinatorics.RigiditySymmetricFrameworks.FrameMatroid.Matroid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RigiditySymmetricFrameworks/FrameMatroid/Matroid.lean) · 25 public theorems · 4 definitions · 522 lines

This module establishes the rank-independence equivalence `frameRank_eq_ncard_iff_isFrameIndep`, constructs Zaslavsky's finite frame matroid `Γ.frameMatroid ψ hψ` via `Matroid.ofSubmodularRank`, proves exact subset-rank, independence, and vertex-potential switching-invariance laws, identifies `frameMatroid` with `countMatroid 1 1` and `cycleMatroid` under global balance, establishes the loop rank dichotomy, and provides explicit `ℤˣ`-gain separation witnesses on `SerreGraph.rose (Fin 2)`.

**Main declarations**

- `TauCeti.SerreGraph.frameRank_eq_ncard_iff_isFrameIndep`, `TauCeti.SerreGraph.frameMatroid`, `TauCeti.SerreGraph.frameMatroid_ground`, `TauCeti.SerreGraph.instFiniteFrameMatroid`, `TauCeti.SerreGraph.frameMatroid_rk_eq`, `TauCeti.SerreGraph.frameMatroid_indep_iff`, `TauCeti.SerreGraph.frameMatroid_switchGain`, `TauCeti.SerreGraph.IsSwitchingEquiv.frameMatroid_eq`.
- `TauCeti.SerreGraph.IsBalanced.frameMatroid_eq_countMatroid`, `TauCeti.SerreGraph.IsBalanced.frameMatroid_eq_cycleMatroid`, `TauCeti.SerreGraph.isBalancedOn_singleton_of_loop`, `TauCeti.SerreGraph.frameMatroid_rk_singleton_of_loop`, `TauCeti.SerreGraph.frameMatroid_indep_singleton_of_loop_iff`, `TauCeti.SerreGraph.frameMatroid_isLoop_of_loop_iff`.
- `TauCeti.SerreGraph.roseLoopEdge`, `TauCeti.SerreGraph.roseMixedGain`, `TauCeti.SerreGraph.roseAllNegGain`, `TauCeti.SerreGraph.roseMixedGain_loop_separation`, `TauCeti.SerreGraph.roseAllNegGain_circuit_witness`, `TauCeti.SerreGraph.exists_nontrivial_isFrameIndep_and_not_isFrameIndep`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Zaslavsky 1991](https://doi.org/10.1016/0095-8956(91)90005-5), *Biased graphs. II. The three matroids*; [Zaslavsky 1989](https://doi.org/10.1016/0095-8956(89)90063-4), *Biased graphs. I. Bias, balance, and gains*


### Balanced Component Counts and Submodular Frame Rank

`PaperLib.Combinatorics.RigiditySymmetricFrameworks.FrameMatroid.Rank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RigiditySymmetricFrameworks/FrameMatroid/Rank.lean) · 18 public theorems · 2 definitions · 569 lines

For a `G`-gain assignment `ψ : Γ.E → G` on a finite-vertex Serre graph `Γ`, this module defines the balanced component count `balancedComponentCount` (`c_bal(F)`) and Zaslavsky's frame rank `frameRank` (`r_ψ(F) = |V₀| - c_bal(F)`), establishes switching invariance, monotonicity, the single-edge insertion step dichotomy (`balancedComponentCount_insert_step`, `frameRank_insert_eq_or_eq_add_one`), and diminishing-returns submodularity (`isMatroidRankOn_frameRank_of_finite`, `isMatroidRankOn_frameRank`).

**Main declarations**

- `TauCeti.SerreGraph.balancedComponentCount`, `TauCeti.SerreGraph.frameRank`, `TauCeti.SerreGraph.frameRank_empty`, `TauCeti.SerreGraph.frameRank_switchGain`, `TauCeti.SerreGraph.frameRank_mono`.
- `TauCeti.SerreGraph.edgeSet_connectedComponentOf_insert_eq`, `TauCeti.SerreGraph.balancedComponentCount_insert_step`, `TauCeti.SerreGraph.frameRank_insert_eq_or_eq_add_one`, `TauCeti.SerreGraph.isMatroidRankOn_frameRank_of_finite`, `TauCeti.SerreGraph.isMatroidRankOn_frameRank`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Zaslavsky 1991](https://doi.org/10.1016/0095-8956(91)90005-5), *Biased graphs. II. The three matroids*; [Zaslavsky 1989](https://doi.org/10.1016/0095-8956(89)90063-4), *Biased graphs. I. Bias, balance, and gains*


### Gain Graphs: Path-Gain Calculus, Homotopy Descent, Balance, and Spanning-Tree Normalization

`PaperLib.Combinatorics.RigiditySymmetricFrameworks.GainGraph.Balanced` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RigiditySymmetricFrameworks/GainGraph/Balanced.lean) · 31 public theorems · 2 definitions · 396 lines

Path-group descent, switching invariance of balance, potential characterizations of global balance, and spanning-tree normalization for `G`-gain graphs on Serre graphs (`TauCeti.SerreGraph`):

1. **Path-gain calculus and homotopy descent**: path-reversal inversion (`pathGain_reverse`), invariance under backtrack homotopy (`pathGain_eq_of_homotopic`) and free path reduction (`pathGain_reduce`), and fundamental-group descent `IsGainAssignment.pathGroupHom` via `PathGroup.lift`.
2. **Switching telescoping and balance invariance**: telescoping of `switchGain` along paths (`pathGain_switchGain`), invariance of subset and global balance under potential switching, reduced-path balance criteria (`isBalancedOn_iff_reduced`), and universal balance of acyclic reversal-closed dart subsets and spanning trees.
3. **Potential characterization and spanning-tree normalization**: full three-way `List.TFAE` equivalence between global balance, endpoint-only path-gain dependence, and switching equivalence to `1` over arbitrary Serre graphs, together with spanning-tree potentials `treePotential`, normalization on tree darts, identification with fundamental based loop gains `T.loop v₀ e`, and the co-tree balance criterion.

**Main declarations**

- `TauCeti.SerreGraph.IsGainAssignment.pathGain_reverse`, `TauCeti.SerreGraph.IsGainAssignment.pathGain_reduce`, `TauCeti.SerreGraph.IsGainAssignment.pathGain_eq_of_homotopic`, `TauCeti.SerreGraph.IsGainAssignment.pathGroupHom`.
- `TauCeti.SerreGraph.pathGain_switchGain`, `TauCeti.SerreGraph.IsGainAssignment.isBalancedOn_iff_reduced`, `TauCeti.SerreGraph.IsGainAssignment.isBalancedOn_of_isAcyclic_restrict`.
- `TauCeti.SerreGraph.IsGainAssignment.isBalanced_tfae`, `TauCeti.SerreGraph.treePotential`, `TauCeti.SerreGraph.IsGainAssignment.switchGain_treePotential_eq_one_of_mem`, `TauCeti.SerreGraph.IsGainAssignment.switchGain_treePotential_eq_pathGroupHom_loop`, `TauCeti.SerreGraph.IsGainAssignment.isBalanced_iff_forall_notMem_spanningTree`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Zaslavsky 1989](https://doi.org/10.1016/0095-8956(89)90063-4), *Biased graphs. I. Bias, balance, and gains*; [Reff 2012](https://doi.org/10.1016/j.laa.2011.10.021), *Spectral properties of complex unit gain graphs*


### Gain Graphs: Graph Isomorphisms, Path Gains, Switching, and Balance Definitions

`PaperLib.Combinatorics.RigiditySymmetricFrameworks.GainGraph.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RigiditySymmetricFrameworks/GainGraph/Defs.lean) · 49 public theorems · 8 definitions · 369 lines

Core definitions and basic API for `G`-gain graphs on Serre graphs (`TauCeti.SerreGraph`), without finiteness or connectedness assumptions:

1. **Bundled Serre-graph isomorphism bridges (`section Iso`)**: re-exports `SerreGraph.Iso` and provides `toHom_def`, `symm_comp_toHom`, `toHom_comp_symm`, `toAut`, and `Aut.toIso`.
2. **Multiplicative path gains and balance (`section MonoidDefs`)**: `pathGain` (built on `Quiver.Path.weight`), `IsBalancedOn`, and `IsBalanced`, together with functoriality, monotonicity, and trivial-labelling lemmas.
3. **Gain assignments and vertex-potential switching (`section GroupDefs`)**: `IsGainAssignment`, `switchGain`, preservation of gain assignments under switching (`IsGainAssignment.switchGain`), `IsSwitchingEquiv`, and equivalence-relation laws (`isSwitchingEquiv_equivalence`).

**Main declarations**

- `TauCeti.SerreGraph.Iso.toAut`: view a self-isomorphism of `Γ` as an automorphism.
- `TauCeti.SerreGraph.Aut.toIso`: view an automorphism of `Γ` as a self-isomorphism.
- `TauCeti.SerreGraph.pathGain`, `TauCeti.SerreGraph.IsBalancedOn`, `TauCeti.SerreGraph.IsBalanced`.
- `TauCeti.SerreGraph.IsGainAssignment`, `TauCeti.SerreGraph.switchGain`, `TauCeti.SerreGraph.IsGainAssignment.switchGain`, `TauCeti.SerreGraph.IsSwitchingEquiv`, `TauCeti.SerreGraph.isSwitchingEquiv_equivalence`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Zaslavsky 1989](https://doi.org/10.1016/0095-8956(89)90063-4), *Biased graphs. I. Bias, balance, and gains*; [Reff 2012](https://doi.org/10.1016/j.laa.2011.10.021), *Spectral properties of complex unit gain graphs*


### Gain Graphs: Derived Voltage Coverings, Deck Actions, Path Lifting, and Witnesses

`PaperLib.Combinatorics.RigiditySymmetricFrameworks.GainGraph.DerivedCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RigiditySymmetricFrameworks/GainGraph/DerivedCovering.lean) · 39 public theorems · 8 definitions · 527 lines

Derived covering graphs, deck transformations, unique path lifting with monodromy, switching cover isomorphisms, and non-vacuity/separation witnesses for `G`-gain graphs on Serre graphs (`TauCeti.SerreGraph`):

1. **Derived voltage coverings and deck actions (`section DerivedCovering`)**: the derived Serre graph `derivedGraph` on `G × Γ.V` and `G × Γ.E`, covering projection `derivedProj`, free left deck automorphism action `derivedDeckHom` with fiber-orbit identifications, canonical path lifting `liftPath` with `ExistsUnique` monodromy (`existsUnique_liftPath`) and closed-lift characterization (`exists_closed_liftPath_iff`), and the `G`-equivariant covering isomorphism `derivedSwitchIso` induced by vertex-potential switching.
2. **Non-vacuity and separation witnesses (`section Witnesses`)**: explicit `ℤˣ`-gain witnesses exhibiting a non-trivial globally balanced gain assignment `segmentSignGain` on `SerreGraph.segment` and an unbalanced gain assignment `roseSignGain` on `SerreGraph.rose Unit`.

**Main declarations**

- `TauCeti.SerreGraph.derivedGraph`, `TauCeti.SerreGraph.derivedProj`, `TauCeti.SerreGraph.derivedDeckAut`, `TauCeti.SerreGraph.derivedDeckHom`.
- `TauCeti.SerreGraph.liftPath`, `TauCeti.SerreGraph.existsUnique_liftPath`, `TauCeti.SerreGraph.exists_closed_liftPath_iff`, `TauCeti.SerreGraph.derivedSwitchIso`.
- `TauCeti.SerreGraph.segmentSignGain`, `TauCeti.SerreGraph.roseSignGain`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Zaslavsky 1989](https://doi.org/10.1016/0095-8956(89)90063-4), *Biased graphs. I. Bias, balance, and gains*; [Škoviera 1986](https://doi.org/10.1016/0012-365x(86)90099-3), *A contribution to the theory of voltage graphs*


### Labelled Multigraphs, Vertex-Deletion Edge-Addition, Split-Tightness, and Forcing Counts

`PaperLib.Combinatorics.RigiditySymmetricFrameworks.GainGraph.LabelledReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RigiditySymmetricFrameworks/GainGraph/LabelledReduction.lean) · 100 public theorems · 32 definitions · 1,423 lines

This module develops oriented labelled multigraphs without gain-distinctness constraints (`Graph.LabelledGraph`), single-vertex deletion with single-edge addition (`Graph.deleteVertexAddEdge`, `Graph.Orientation.deleteVertexAddEdge`), outward-oriented edge gains (`Graph.GainGraph.outwardGain`, `Graph.GainGraph.otherEnd`, `Graph.GainGraph.reorientOutward`), split-tightness (`Graph.GainGraph.IsSplitTight`), single-vertex bouquet classification, and reduction counting / split-tightness forcing lemmas.

**Main declarations**

- `Graph.LabelledGraph`, `Graph.GainGraph.toLabelledGraph`, `Graph.LabelledGraph.restrictSubgraph`, `Graph.LabelledGraph.IsHomBalanced`, `Graph.LabelledGraph.IsBalanced`, `Graph.LabelledGraph.IsSplitTight`, `Graph.LabelledGraph.toGainGraph`, `Graph.LabelledGraph.toGainGraphOfIsSplitTight`: oriented labelled multigraphs and upgrade from `(2, 1)`- / balanced `(2, 3)`-sparsity to a validated `Graph.GainGraph`.
- `Graph.deleteVertexAddEdge`, `Graph.Orientation.deleteVertexAddEdge`: single-vertex deletion with a new candidate edge and its compatible orientation, with full subgraph dichotomy API.
- `Graph.GainGraph.outwardGain`, `Graph.GainGraph.otherEnd`, `Graph.GainGraph.reorient`, `Graph.GainGraph.reorientOutward`, `Graph.GainGraph.reorientOutwardIso`, `Graph.GainGraph.deleteVertex`, `Graph.GainGraph.deleteEdge`, `Graph.GainGraph.Iso.deleteVertexIso`, `Graph.GainGraph.Iso.deleteEdgeIso`, `Graph.GainGraph.Iso.otherEnd_eq`, `Graph.GainGraph.Iso.outwardGain_eq`: local vertex-star outward normalization and deletion primitives.
- `Graph.GainGraph.IsSplitTight`, `Graph.GainGraph.Iso.isSplitTight_iff`, `Graph.GainGraph.IsSplitTight.bouquet_iff`: `(2, 1)`-tight, `χ`-balanced `(2, 2)`-sparse, and balanced `(2, 3)`-sparse gain multigraphs and their `1`-vertex bouquet classification.
- `Graph.GainGraph.IsSplitTight.connected`, `Graph.GainGraph.IsSplitTight.two_le_degree`, `Graph.GainGraph.IsSplitTight.exists_degree_two_or_three`, `Graph.GainGraph.IsSplitTight.isSplitTight_deleteVertex_of_degree_two`, `Graph.GainGraph.IsSplitTight.isSplitTight_deleteVertex_of_degree_three_loop`, `Graph.GainGraph.IsSplitTight.ncard_edgeSet_deleteVertexAddEdge_add_eq_of_degree_three_loopless`: split-tightness forcing and reduction counting lemmas.
- `Graph.GainGraph.isSplitTight_orderTwoLoopExample`, `Graph.GainGraph.trivialChiLoopExample`, `Graph.GainGraph.not_isSplitTight_trivialChiLoopExample`: concrete positive and sharpness witnesses on `ℤˣ` and `ℤˣ × ℤˣ`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Jordán, Kaszanitzky & Tanigawa 2016](https://doi.org/10.1007/s00454-015-9755-1), *Gain-Sparsity and Symmetry-Forced Rigidity in the Plane*; [Zaslavsky 1989](https://doi.org/10.1016/0095-8956(89)90063-4), *Biased graphs. I. Bias, balance, and gains*; [Lee & Streinu 2007](https://doi.org/10.1016/j.disc.2007.07.104), *Pebble game algorithms and sparse graphs*


### Oriented Gain Multigraphs, Walk Gains, Balance, Switching, and Isomorphisms

`PaperLib.Combinatorics.RigiditySymmetricFrameworks.GainGraph.Multigraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RigiditySymmetricFrameworks/GainGraph/Multigraph.lean) · 114 public theorems · 24 definitions · 1,216 lines

Oriented `Γ`-gain multigraphs (`Graph.GainGraph α β Γ`) built directly on Mathlib's `Graph α β` and TauCeti's `Graph.Orientation`, bridged cleanly to `TauCeti.SerreGraph` and `PaperLib.Combinatorics.RigiditySymmetricFrameworks.GainGraph`:

1. **Oriented gain multigraphs (`Graph.GainGraph`)**: bundles `graph : Graph α β`, `orient : graph.Orientation`, and `gain : E(graph) → Γ` with non-trivial loop gains and parallel-edge uniqueness under same or reversed-inverse orientation.
2. **Serre-graph bridge and walk gains**: `toSerreGraph`, `dartGain`, `isGainAssignment_dartGain`, `walkGain`, `nonempty_serrePath_iff_reachable`, and `connected_iff_forall_nonempty_serrePath`.
3. **Gain space, homomorphism-balance, and balance**: `gainSpace`, `IsHomBalanced`, potential and endpoint-invariance characterizations, and `IsBalanced`.
4. **Subgraph restriction**: `restrictSubgraph`, path lifting `liftSerrePath`, and monotonicity of balance and homomorphism-balance.
5. **Switching & subgroup switching**: `switchPotential`, `switchVertex`, `IsSwitchingEquiv` (including equivalence with `Relation.ReflTransGen` of single-vertex switching on finite vertex sets), and `exists_isSwitchingEquiv_mem_subgroup`.
6. **Balanced unions**: `isHomBalanced_union_of_connected_inf`, `isHomBalanced_union_of_disjoint`, and their `IsBalanced` specializations.
7. **Bundled gain-graph isomorphisms (`GainGraph.Iso`)**: per-edge orientation reversal with gain inversion, `refl`, `symm`, `trans`, `toSerreIso`, and invariance of balance.
8. **Concrete non-vacuity witnesses**: balanced two-vertex segment gain graph and unbalanced single-vertex loop with order-2 gain `(-1 : ℤˣ)`.

**Main declarations**

- `Graph.GainGraph`, `Graph.GainGraph.toSerreGraph`, `Graph.GainGraph.dartGain`, `Graph.GainGraph.walkGain`, `Graph.GainGraph.nonempty_serrePath_iff_reachable`, `Graph.GainGraph.connected_iff_forall_nonempty_serrePath`.
- `Graph.GainGraph.gainSpace`, `Graph.GainGraph.IsHomBalanced`, `Graph.GainGraph.IsBalanced`, `Graph.GainGraph.isHomBalanced_iff_exists_potential`, `Graph.GainGraph.isHomBalanced_iff_walkGain_eq`, `Graph.GainGraph.isBalanced_iff_exists_potential`.
- `Graph.GainGraph.restrictSubgraph`, `Graph.GainGraph.liftSerrePath`.
- `Graph.GainGraph.switchPotential`, `Graph.GainGraph.switchVertex`, `Graph.GainGraph.IsSwitchingEquiv`, `Graph.GainGraph.isSwitchingEquiv_iff_reflTransGen_switchVertex`, `Graph.GainGraph.exists_isSwitchingEquiv_mem_subgroup`.
- `Graph.GainGraph.isHomBalanced_union_of_connected_inf`, `Graph.GainGraph.isHomBalanced_union_of_disjoint`, `Graph.GainGraph.isBalanced_union_of_connected_inf`, `Graph.GainGraph.isBalanced_union_of_disjoint`.
- `Graph.GainGraph.Iso`, `Graph.GainGraph.segmentExample`, `Graph.GainGraph.orderTwoLoopExample`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Zaslavsky 1989](https://doi.org/10.1016/0095-8956(89)90063-4), *Biased graphs. I. Bias, balance, and gains*; [Jordán, Kaszanitzky & Tanigawa 2016](https://doi.org/10.1007/s00454-015-9755-1), *Gain-Sparsity and Symmetry-Forced Rigidity in the Plane*


### Affine Orbit Rigidity Matrices, Switching Invariance, and Generic Rank

`PaperLib.Combinatorics.RigiditySymmetricFrameworks.OrbitRigidity.AffineMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RigiditySymmetricFrameworks/OrbitRigidity/AffineMatrix.lean) · 88 public theorems · 28 definitions · 1,476 lines

Affine orbit rigidity operators for gain multigraphs acting by Euclidean isometries:

- `Graph.GainGraph.derivedSimpleGraph`, `derivedSimpleGraph_adj`, `derivedSimpleGraph_adj_left_mul`
- `EuclideanGeometry.isometryLinearPart_inv_sub`, `EuclideanGeometry.sub_isometry_eq`
- `EuclideanGeometry.liftedAffineConfig`, `EuclideanGeometry.symAffineVelocitySubmodule`, `EuclideanGeometry.symAffineVelocityLinearEquiv`, `EuclideanGeometry.affineOrbitRigidityMap`, `EuclideanGeometry.affineOrbitRigidityMap_apply_nonloop`, `EuclideanGeometry.affineOrbitRigidityMap_apply_loop`, `EuclideanGeometry.kerDerivedFlexEquivKerAffineOrbit`
- `EuclideanGeometry.affineOrbitRigidityRow`, `EuclideanGeometry.linearIndependent_affineOrbitRigidityRow_iff_surjective`, `EuclideanGeometry.trivialAffineSymFlexSubmodule`, `EuclideanGeometry.trivialAffineSymFlexSubmodule_le_ker_affineOrbitRigidityMap`, `EuclideanGeometry.symRigidMotionSubmodule`, `EuclideanGeometry.symRigidMotion_restrict_mem_trivial`
- `EuclideanGeometry.IsOrbitSymRigid`, `EuclideanGeometry.orbitRank`, `EuclideanGeometry.IsOrbitGeneric`, `EuclideanGeometry.IsOrbitRigid`, `EuclideanGeometry.IsOrbitIndep`, `EuclideanGeometry.IsOrbitMinimallyRigid`, `EuclideanGeometry.isOrbitIndep_iff_exists_surjective`, `EuclideanGeometry.isOrbitIndep_iff_forall_isOrbitGeneric`, `EuclideanGeometry.isOrbitIndep_iff_orbitRank_eq`, `EuclideanGeometry.isOrbitRigid_iff_exists_isOrbitGeneric`
- `EuclideanGeometry.affineOrbitRigidityMap_switchPotential`, `Graph.GainGraph.IsSwitchingEquiv.isOrbitRigid_iff`, `Graph.GainGraph.IsSwitchingEquiv.isOrbitIndep_iff`, `Graph.GainGraph.IsSwitchingEquiv.isOrbitMinimallyRigid_iff`, `Graph.GainGraph.Iso.orbitRank_eq`, `Graph.GainGraph.Iso.isOrbitGeneric_iff`, `Graph.GainGraph.Iso.isOrbitSymRigid_iff`, `Graph.GainGraph.Iso.isOrbitRigid_iff`, `Graph.GainGraph.Iso.isOrbitIndep_iff`, `Graph.GainGraph.Iso.isOrbitMinimallyRigid_iff`
- `EuclideanGeometry.configToCoord`, `EuclideanGeometry.coordToConfig`, `EuclideanGeometry.affineOrbitRigidityEntryPoly`, `EuclideanGeometry.affineOrbitRigidityMatrix`, `EuclideanGeometry.exists_isOrbitGeneric_and_mvPoly_ne_zero`
- `EuclideanGeometry.xAxisReflection`, `EuclideanGeometry.xAxisReflectionHom`, `EuclideanGeometry.isOrbitMinimallyRigid_orderTwoLoopExample`, `EuclideanGeometry.not_isOrbitIndep_orderTwoLoopExample_one`, `EuclideanGeometry.not_isOrbitRigid_segmentExample_xAxisReflection`

**Public declarations** (extracted from source; the module docstring lists none)

`derivedSimpleGraph`, `derivedSimpleGraph_adj_def`, `derivedSimpleGraph_adj`, `derivedSimpleGraph_adj_tail_head`, `derivedSimpleGraph_adj_left_mul`, `isometryLinearPart_sub`, `sub_isometry_eq`, `isometryLinearPart_inv_sub`, `isometry_apply_eq_linearPart_add`, `liftedAffineConfig`, `liftedAffineConfig_def`, `liftedAffineConfig_apply`, `symAffineVelocitySubmodule`, `symAffineVelocitySubmodule_def`, `mem_symAffineVelocitySubmodule_iff`, `symAffineVelocityLinearEquiv`, `symAffineVelocityLinearEquiv_apply`, `symAffineVelocityLinearEquiv_symm_apply`, `affineOrbitRigidityMap`, `affineOrbitRigidityMap_def`, `affineOrbitRigidityMap_apply`, `affineOrbitRigidityMap_apply_nonloop`, `affineOrbitRigidityMap_apply_loop`, `kerDerivedFlexEquivKerAffineOrbit`, `kerDerivedFlexEquivKerAffineOrbit_apply`, `kerDerivedFlexEquivKerAffineOrbit_symm_apply`, `affineOrbitRigidityRow`, `affineOrbitRigidityRow_def`, `affineOrbitRigidityRow_apply`, `linearIndependent_affineOrbitRigidityRow_iff_surjective`, `trivialAffineSymFlexSubmodule`, `trivialAffineSymFlexSubmodule_def`, `mem_trivialAffineSymFlexSubmodule_iff`, `trivialAffineSymFlexSubmodule_le_ker_affineOrbitRigidityMap`, `symRigidMotionSubmodule`, `symRigidMotionSubmodule_def`, `mem_symRigidMotionSubmodule_iff`, `symRigidMotion_restrict_mem_trivial`, `IsOrbitSymRigid`, `isOrbitSymRigid_def` …

**Sources**: [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Schulze & Whiteley 2010](https://doi.org/10.1007/s00454-010-9317-5), *The Orbit Rigidity Matrix of a Symmetric Framework*; [Jordán, Kaszanitzky & Tanigawa 2016](https://doi.org/10.1007/s00454-015-9755-1), *Gain-Sparsity and Symmetry-Forced Rigidity in the Plane*; [Schulze 2009](https://doi.org/10.1007/s00454-009-9231-x), *Symmetric Versions of Laman’s Theorem*


### Planar $C_2$-Symmetric Bottema--Bricard $K_{3, 3}$ Mechanism and Diamond Separation

`PaperLib.Combinatorics.RigiditySymmetricFrameworks.OrbitRigidity.BottemaWitness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RigiditySymmetricFrameworks/OrbitRigidity/BottemaWitness.lean) · 26 public theorems · 6 definitions · 643 lines

Under half-turn symmetry $\mathbb{Z}^\times$ acting via `antipodalRep`, the complete bipartite graph $K_{3, 3}$ (`bipartiteK33` on $\mathbb{Z}^\times \times \mathrm{Fin}\,3$) is a Laman graph whose symmetric and anti-symmetric (`signIntUnitsChar`) blocks have dimensions $(6, 6, 1)$ (on affinely spanning placements) and $(6, 3, 2)$, forcing a nontrivial anti-symmetric infinitesimal flex on every equivariant placement (instantiated on the affinely spanning `bottemaK33Config`), whereas `diamondSimpleGraph` on `centeredSquareConfig` is Laman and both globally and symmetrically infinitesimally rigid.

**Main declarations**

- `EuclideanGeometry.signIntUnitsChar`, `EuclideanGeometry.bipartiteK33`, `EuclideanGeometry.isLamanGraph_bipartiteK33`, `EuclideanGeometry.finrank_invariants_velocityRep_bipartite`, `EuclideanGeometry.finrank_invariants_symEdgeRep_bipartiteK33`, `EuclideanGeometry.finrank_trivialFlex_inf_invariants_bipartite`, `EuclideanGeometry.finrank_chiVelocitySubmodule_bipartite`, `EuclideanGeometry.finrank_eigenspace_neg_one_symEdgeRep_bipartiteK33`, `EuclideanGeometry.finrank_trivialFlex_inf_chiVelocity_bipartite`, `EuclideanGeometry.exists_nontrivial_antisymmetric_flex_bipartiteK33`, `EuclideanGeometry.not_isInfinitesimallyRigid_bipartiteK33`, `EuclideanGeometry.bottemaK33Config`, `EuclideanGeometry.diamondSimpleGraph`, `EuclideanGeometry.isLamanGraph_diamondSimpleGraph`, `EuclideanGeometry.isInfinitesimallyRigid_diamondSimpleGraph_centeredSquareConfig`, `EuclideanGeometry.isSymmetricallyRigid_diamondSimpleGraph_centeredSquareConfig`.

**Sources**: [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Schulze 2009](https://doi.org/10.1007/s00454-009-9231-x), *Symmetric Versions of Laman’s Theorem*; [Connelly, Fowler, Guest et al. 2008](https://doi.org/10.1016/j.ijsolstr.2008.09.023), *When is a symmetric pin-jointed framework isostatic?*; [Schulze & Whiteley 2010](https://doi.org/10.1007/s00454-010-9317-5), *The Orbit Rigidity Matrix of a Symmetric Framework*


### Phase-Twisted Orbit Rigidity Operators and $\chi$-Eigenblock Equivalences

`PaperLib.Combinatorics.RigiditySymmetricFrameworks.OrbitRigidity.Eigenblock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RigiditySymmetricFrameworks/OrbitRigidity/Eigenblock.lean) · 25 public theorems · 10 definitions · 464 lines

This module defines the phase-twisted Schulze--Whiteley orbit rigidity operator $O_{\psi, \tau, \chi, O, q} \colon V^{V_0} \to \mathbb{R}^O$ and its fully symmetric specialization $O^{\mathrm{sym}}_{\psi, \tau, O, q}$ ($\chi = 1$), lifts base configurations to $(G, \tau)$- equivariant configurations on $G \times V_0$, constructs the $\chi$-equivariant velocity and strain submodules $\mathcal{U}_\chi$ and $\mathcal{S}_\chi$ with sheet-$1$ restriction equivalences, and proves the exact $\chi$-eigenblock intertwining identity, kernel isomorphism, Asimow--Roth comparison on derived simple support graphs, and symmetric flex equivalence.

**Main declarations**

- `EuclideanGeometry.LeftSheetAction.instSMulLeftSheet`, `EuclideanGeometry.LeftSheetAction.instMulActionLeftSheet`, `EuclideanGeometry.LeftSheetAction.smul_leftSheet`.
- `EuclideanGeometry.orbitRigidityMap`, `EuclideanGeometry.symOrbitRigidityMap`, `EuclideanGeometry.liftedConfig`, `EuclideanGeometry.isEquivariantConfig_liftedConfig`, `EuclideanGeometry.liftedStrainMap`.
- `EuclideanGeometry.chiVelocitySubmodule`, `EuclideanGeometry.chiVelocitySubmodule_one_eq_invariants`, `EuclideanGeometry.chiStrainSubmodule`, `EuclideanGeometry.chiVelocityLinearEquiv`, `EuclideanGeometry.chiStrainLinearEquiv`.
- `EuclideanGeometry.chiStrainLinearEquiv_liftedStrainMap`, `EuclideanGeometry.kerLiftedInfChiEquivKerOrbit`, `EuclideanGeometry.ker_liftedStrainMap_eq_ker_asimowRothRigidityMap`, `EuclideanGeometry.symFlexDerivedEquivKerSymOrbit`.

**Sources**: [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Schulze & Whiteley 2010](https://doi.org/10.1007/s00454-010-9317-5), *The Orbit Rigidity Matrix of a Symmetric Framework*; [Schulze 2009](https://doi.org/10.1007/s00454-009-9231-x), *Symmetric Versions of Laman’s Theorem*


### Quotient Gain Graphs and Covering Reconstruction

`PaperLib.Combinatorics.RigiditySymmetricFrameworks.OrbitRigidity.QuotientGain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RigiditySymmetricFrameworks/OrbitRigidity/QuotientGain.lean) · 30 public theorems · 7 definitions · 462 lines

Given a free group action $\alpha \colon G \to \mathrm{Aut}(\Gamma)$ without dart inversions on a graph with fixed-point-free dart reversal (`TauCeti.SerreGraph`), this module constructs the quotient Serre graph $G \backslash \Gamma$, the vertex-orbit section dart lift $\widetilde{e}_s$, and the associated quotient gain assignment $\psi_s \colon E(G \backslash \Gamma) \to G$, proves gain antisymmetry and the section-change switching law $\psi_{s'} = \psi_s^\eta$, and establishes the $G$-equivariant covering reconstruction isomorphism $\widetilde{\Gamma}_0(\psi_s) \xrightarrow{\sim} \Gamma$.

**Main declarations**

- `TauCeti.SerreGraph.orbitSetoidV`, `TauCeti.SerreGraph.orbitSetoidE`, `TauCeti.SerreGraph.orbitQuotientGraph`, `TauCeti.SerreGraph.quotientProj`.
- `TauCeti.SerreGraph.sectionDartLift`, `TauCeti.SerreGraph.quotientGain`, `TauCeti.SerreGraph.isGainAssignment_quotientGain`, `TauCeti.SerreGraph.quotientGain_smul_inv_section`.
- `TauCeti.SerreGraph.derivedQuotientIso`, `TauCeti.SerreGraph.quotientProj_comp_derivedQuotientIso`, `TauCeti.SerreGraph.derivedQuotientIso_equivV_deck`, `TauCeti.SerreGraph.derivedQuotientIso_equivE_deck`.
- `TauCeti.SerreGraph.exists_nontrivial_quotientGain_derivedGraph_segment`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Schulze & Whiteley 2010](https://doi.org/10.1007/s00454-010-9317-5), *The Orbit Rigidity Matrix of a Symmetric Framework*; [Škoviera 1986](https://doi.org/10.1016/0012-365x(86)90099-3), *A contribution to the theory of voltage graphs*; [Zaslavsky 1989](https://doi.org/10.1016/0095-8956(89)90063-4), *Biased graphs. I. Bias, balance, and gains*


### Sparsity, `(k, ℓ)`-Count Matroids, and Laman Combinatorics

`PaperLib.Combinatorics.RigiditySymmetricFrameworks.SparsityMatroid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RigiditySymmetricFrameworks/SparsityMatroid.lean) · 89 public theorems · 13 definitions · 1,109 lines

This module develops incident vertex spans (`Graph.edgeVertexSpan`), subset and graph-level `(k, ℓ)`-sparsity and `(k, ℓ)`-tightness (`Graph.IsKLSparseSet`, `Graph.IsKLTightSet`, `Graph.IsKLSparse`, `Graph.IsKLTight`), Laman sparsity and Laman graphs (`Graph.IsLamanSparse`, `Graph.IsLamanGraph`), and Lee--Streinu `(k, ℓ)`-count matroids (`Graph.countMatroid`) on multigraphs `G : Graph α β`.

**Main declarations**

- `Graph.edgeVertexSpan`: incident vertex span `{x ∈ V(G) | ∃ e ∈ F, G.Inc e x}` of `F`.
- `Graph.IsKLSparseSet`, `Graph.IsKLTightSet`, `Graph.IsKLSparse`, `Graph.IsKLTight`, `Graph.IsLamanSparse`, `Graph.IsLamanGraph`: subset and graph-level `(k, ℓ)`-sparsity, `(k, ℓ)`-tightness, and Laman `(2, 3)` specializations.
- `Graph.ncard_edgeVertexSpan_union_add_inter_le`, `Graph.IsLamanSparse.simple`, `Graph.IsLamanGraph.two_le_degree`, `Graph.IsLamanGraph.exists_degree_bounds`: vertex-span submodularity, Laman simplicity, and sharp Laman degree bounds.
- `Graph.IsKLTightSet.union_and_inter_of_inter_nonempty`, `Graph.IsKLTightSet.union_of_two_le_ncard_inter`, `Graph.IsKLTightSet.union_of_le_of_inter_nonempty`: overlap closure of `(k, ℓ)`-tight subsets.
- `Graph.countMatroid`, `Graph.countMatroid_isLoop_iff`, `Graph.countMatroid_one_one_eq_cycleMatroid`, `Graph.IsKLTight.countMatroid_isBase_edgeSet`, `Graph.IsKLTight.countMatroid_rank_eq`: Lee--Streinu `(k, ℓ)`-count matroid, loop criterion, graphic cycle matroid equality at `(1, 1)`, and tight base/rank formulas.
- `Graph.completeThreeGraph`, `Graph.diamondFourGraph`, `Graph.cycleFourGraph`, `Graph.completeFourGraph`: concrete `[Nontrivial]` witnesses on `Fin 3` and `Fin 4`.

**Sources**: [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Lee & Streinu 2007](https://doi.org/10.1016/j.disc.2007.07.104), *Pebble game algorithms and sparse graphs*; [Whiteley 1988](https://doi.org/10.1137/0401025), *The Union of Matroids and the Rigidity of Frameworks*


### `(k, l)`-Tight and `(2, l)`-Sparse Multigraph Combinatorics

`PaperLib.Combinatorics.RigiditySymmetricFrameworks.TightMultigraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RigiditySymmetricFrameworks/TightMultigraph.lean) · 31 public theorems · 2 definitions · 733 lines

This module extends `PaperLib.Combinatorics.RigiditySymmetricFrameworks.SparsityMatroid` using `Mathlib.Combinatorics.Graph.Lattice` and compatible graph unions, developing general subgraph-level `(k, l)`-sparsity, `(k, l)`-tightness, connectivity, lattice closure, graph-isomorphism invariance, union-sparsity, and `(2, 1)`-tight degree combinatorics on Mathlib multigraphs `G : Graph α β`.

**Main declarations**

- `Graph.IsKLSparse.mono_le`, `Graph.IsKLSparse.ncard_edgeSet_add_le_of_nonempty`, `Graph.isKLSparse_iff_forall_subgraph`, `Graph.IsKLSparse.ncard_edgeSet_add_le_of_one_le`, `Graph.IsKLSparse.ncard_edgeSet_add_le_of_two_le`, `Graph.IsKLSparse.edgeSet_eq_empty_of_ncard_vertexSet_eq_one`: subgraph monotonicity, characterization, and unconditional edge bounds for `(k, l)`-sparse multigraphs.
- `Graph.Compatible.ncard_edgeSet_union_add_inter`, `Graph.Compatible.ncard_vertexSet_union_add_inter`, `Graph.Compatible.ncard_edgeSet_union_add_inter_add_eq`: union/intersection inclusion--exclusion count identities for compatible finite multigraphs.
- `Graph.connected_of_ncard_vertexSet_eq_one`, `Graph.IsKLTight.connected_of_edgeSet_nonempty`, `Graph.IsKLTight.connected_two_one`, `Graph.IsKLTight.connected_two_two`, `Graph.IsKLTight.connected_two_three`, `Graph.IsKLTight.union_and_inf_isKLTight`, `Graph.IsKLTight.union_and_inf_isKLTight_of_two_le`: Lee--Streinu connectivity and lattice closure of `(k, l)`-tight multigraphs.
- `Graph.Iso.isKLSparse_iff`, `Graph.Iso.isKLTight_iff`: invariance of `(k, l)`-sparsity and `(k, l)`-tightness under multigraph isomorphisms.
- `Graph.connected_or_two_isolated_of_isKLSparse_two_three`: connectivity dichotomy for near-tight `(2, 3)`-sparse multigraphs satisfying `|E(H)| + 4 = 2 * |V(H)|`.
- `Graph.isKLSparse_two_three_union_of_ncard_inter_le_one`, `Graph.isKLSparse_two_three_union_of_ncard_inter_eq_one`, `Graph.isKLSparse_two_two_union_of_ncard_inter_le_two`, `Graph.isKLSparse_two_two_union_of_ncard_inter_eq_two`: sparsity preservation under unions of `(2, 3)`-sparse multigraphs meeting in at most one or two vertices.
- `Graph.ncard_vertexSet_deleteVerts_singleton`, `Graph.ncard_edgeSet_deleteVerts_singleton_add_incidenceCount`, `Graph.IsKLTight.one_le_ncard_vertexSet_of_two_one`, `Graph.IsKLTight.two_le_degree_of_two_one`, `Graph.IsKLTight.exists_degree_two_or_three_of_two_one`, `Graph.IsKLTight.not_isLoopAt_of_degree_two_of_two_one`, `Graph.IsKLTight.bouquet_of_ncard_eq_one_of_two_one`: single-vertex deletion counts, degree bounds, looplessness of degree-`2` vertices, and single-vertex classification for `(2, 1)`-tight multigraphs.
- `Graph.isKLTight_two_one_bouquet_singleton`, `Graph.connected_bouquet_singleton`, `Graph.isKLTight_two_one_banana_three`, `Graph.not_isKLSparse_two_one_banana_four`: concrete examples on `Fin 1`, `Fin 2`, `Fin 3`, and `Fin 4`.

**Sources**: [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Lee & Streinu 2007](https://doi.org/10.1016/j.disc.2007.07.104), *Pebble game algorithms and sparse graphs*; [Jordán, Kaszanitzky & Tanigawa 2016](https://doi.org/10.1007/s00454-015-9755-1), *Gain-Sparsity and Symmetry-Forced Rigidity in the Plane*


