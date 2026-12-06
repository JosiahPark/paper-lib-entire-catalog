# Discrete Morse

Area `PaperLib.AlgebraicTopology.DiscreteMorse` of DeepMind's PaperLib: 24 modules, 1,017 public theorems, 382 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BallComplex` | 17 | Regular CW Incidence, Upper-Ideal Complements, and Punctured-Cell Homotopy Equivalence |
| `BallDual` | 21 | Regular Ball CW Face Incidence, Dual Multigraphs, and Coboundary Ranks |
| `Basic` | 60 | Discrete Vector Fields, Gradient Paths, and Acyclicity Criteria |
| `BasisReduction` | 55 | Paired Chain Complexes, Dual-Basis Coboundary Matrices, and Collapse Shears |
| `BasisTransform` | 57 | Triangular Block Reduction, Incremental Collapse, Back Substitution, and Discrete Potentials |
| `Cancellation` | 38 | Forman Single-Pair and Hersh Simultaneous Cancellation of Critical Simplices |
| `Collapse` | 52 | Discrete Morse Supernode DAG, Morse Filtration, and Simplicial Collapsibility |
| `Defs` | 111 | Discrete Morse Matchings, Alternating Paths, Critical Simplices, and Generalised Paths |
| `Filtration` | 4 | Discrete Morse Filtrations and Elementary Collapses |
| `FormanVectorField` | 81 | Discrete Vector Fields, Gradient Paths, and Forman Collapse |
| `Fundamental` | 7 | Forman's Fundamental Theorem of Discrete Morse Theory and Sphere-Wedge Criteria |
| `FundamentalTheorem` | 7 | Fundamental Theorem of Discrete Morse Theory and Sphere-Wedge Corollary |
| `HopfTrace` | 38 | Combinatorial Hopf Trace Formula via Discrete Morse Theory |
| `HopfTraceFormula` | 9 | Combinatorial Hopf Trace Formula on Simplicial Complexes |
| `IncidenceField` | 56 | Simplicial Incidence Numbers, Transpose Coboundaries, and Discrete Vector Fields |
| `LexicographicMatching` | 24 | Lexicographic Discrete Morse Matchings and Simplicial Homotopy Helpers |
| `Matching` | 120 | Combinatorial Discrete Morse Matchings and Kozlov's Acyclicity Theorem |
| `MorseComplex` | 46 | The Forman Discrete Morse Complex and Homological Equivalence |
| `PuncturedBall` | 8 | Punctured Closed-Ball Geometry, Quadratic Ray Retractions, and Disk Local Homology |
| `SequentialPivot` | 48 | Sequential Vertex-Pivot Discrete Vector Fields and Acyclicity |
| `SimplicialBridge` | 7 | Finite Geometric Simplicial Complex Realization Bridge |
| `SphereWedge` | 19 | CW Complexes Concentrated in One Dimension as Wedges of Spheres |
| `Trajectories` | 32 | Trajectory Reversal, Incidence Weights, and Critical Chains |
| `Trajectory` | 100 | Discrete Morse `V`-Trajectories, Reversal Duality, and Gradient Vector Fields |

### Regular CW Incidence, Upper-Ideal Complements, and Punctured-Cell Homotopy Equivalence

`PaperLib.AlgebraicTopology.DiscreteMorse.BallComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/BallComplex.lean) · 17 public theorems · 5 definitions · 1,077 lines

This module develops the cellular incidence properties and upper-ideal complement deformation theory for regular finite CW complexes of dimension at most $3$:

1. **Regular CW incidence across all dimensions** (`\label{def:dm-regular-ball-complex}`):
- Injectivity of attaching maps (`Topology.CWComplex.IsRegular.injective_cellAttachingMap`), unit cellular incidence for covering pairs (`Topology.CWComplex.IsRegular.isUnit_cellularIncidence_of_lt`), and vanishing outside the face poset (`Topology.CWComplex.IsRegular.cellularIncidence_eq_zero_of_not_lt`).
2. **Upper-ideal complement subcomplexes and local-homology homotopy equivalence** (`\label{thm:dm-face-degree-two}`):
- Upper-ideal complement subcomplex `Topology.CWComplex.complCellUpperSubcomplex`, incident $3$-cells `Topology.CWComplex.incidentVolumes`, and boundary/interior face predicates (`Topology.CWComplex.IsBoundaryFace`, `Topology.CWComplex.IsInteriorFace`).
- Two-stage finite-closed-cover pasting of cellwise quadratic ray retractions proving that `complCellUpperSubcomplex C ⟨2, f⟩ ↪ C \ {x}` is a strong deformation retract and homotopy equivalence (`Topology.CWComplex.complCellUpperSubcomplexHomotopyEquiv`) for `x ∈ openCell 2 f`, identifying `H_k(C, K_other; R) ≅ H_k(C, C \ {x}; R)`.

**Main declarations**

- `Topology.CWComplex.IsRegular.injective_cellAttachingMap`
- `Topology.CWComplex.IsRegular.isUnit_cellularIncidence_of_lt`
- `Topology.CWComplex.IsRegular.cellularIncidence_eq_zero_of_not_lt`
- `Topology.CWComplex.complCellUpperSubcomplex`
- `Topology.CWComplex.incidentVolumes`
- `Topology.CWComplex.IsBoundaryFace`
- `Topology.CWComplex.IsInteriorFace`
- `Topology.CWComplex.complCellUpperSubcomplexHomotopyEquiv`
- `Topology.CWComplex.singularHomologyComplCellUpper_isIso`

**Sources**: [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Dłotko & Specogna 2013](https://doi.org/10.1016/j.cpc.2013.05.006), *Physics inspired algorithms for (co)homology computations of three-dimensional combinatorial manifolds with boundary*; [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*; Hatcher 2002, *Algebraic topology*


### Regular Ball CW Face Incidence, Dual Multigraphs, and Coboundary Ranks

`PaperLib.AlgebraicTopology.DiscreteMorse.BallDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/BallDual.lean) · 21 public theorems · 3 definitions · 1,290 lines

This module builds on `PaperLib.AlgebraicTopology.DiscreteMorse.BallComplex` to establish the face-incidence bounds, exterior-augmented dual-multigraph connectivity, Euler identity, and cellular coboundary rank formulas for regular $3$-ball CW complexes:

1. **Regular finite $3$-ball CW complexes and face-volume incidence** (`\label{def:dm-regular-ball-complex}`, `\label{thm:dm-face-degree-two}`):
- Nonemptiness of $0$-cells and $3$-cells (`nonempty_cell_zero_of_homeomorph_disk`, `nonempty_cell_three_of_homeomorph_disk`).
- Sharp face-incidence bounds `1 ≤ (incidentVolumes C f).ncard ≤ 2` (`one_le_ncard_incidentVolumes`, `ncard_incidentVolumes_le_two`) and exact topological characterizations of boundary faces (`ncard = 1`) and interior faces (`ncard = 2`).
2. **Dual multigraph connectedness, Euler identity, and coboundary ranks** (`\label{thm:dm-dual-multigraph-connected}`, `\label{thm:dm-ball-homology-ranks}`):
- Complete dual multigraph `Topology.CWComplex.dualMultigraph` with exterior vertex `none` and volume vertices `some c`, proved connected (`Topology.CWComplex.connected_dualMultigraph`) via $\mathbb{Z}/2\mathbb{Z}$ cellular homology.
- Alternating cell-count Euler identity `Topology.CWComplex.cwEulerChar_ball` (`V - E + F - T = 1`), exactness of `TauCeti.cellularCoboundary` in positive degrees, surjectivity of `δ²`, and exact `Module.finrank` formulas for `range δ²`, `range δ¹`, and `range δ⁰` over any field.

**Main declarations**

- `Topology.CWComplex.nonempty_cell_zero_of_homeomorph_disk`, `Topology.CWComplex.nonempty_cell_three_of_homeomorph_disk`, `Topology.CWComplex.one_le_ncard_incidentVolumes`, `Topology.CWComplex.ncard_incidentVolumes_le_two`, `Topology.CWComplex.ncard_incidentVolumes_eq_one_iff`, `Topology.CWComplex.ncard_incidentVolumes_eq_two_iff`, `Topology.CWComplex.isBoundaryFace_iff_openCell_subset`, `Topology.CWComplex.isInteriorFace_iff_openCell_subset`
- `Topology.CWComplex.dualMultigraph`, `Topology.CWComplex.connected_dualMultigraph`, `Topology.CWComplex.cwEulerChar_ball`, `Topology.CWComplex.exact_cellularCoboundary_ball`, `Topology.CWComplex.exact_cellularCoboundary_zero_one_ball`, `Topology.CWComplex.exact_cellularCoboundary_one_two_ball`, `Topology.CWComplex.surjective_cellularCoboundary_two_ball`, `Topology.CWComplex.finrank_range_cellularCoboundary_two_ball`, `Topology.CWComplex.finrank_range_cellularCoboundary_one_ball`, `Topology.CWComplex.finrank_range_cellularCoboundary_zero_ball`

**Sources**: [Dłotko & Specogna 2013](https://doi.org/10.1016/j.cpc.2013.05.006), *Physics inspired algorithms for (co)homology computations of three-dimensional combinatorial manifolds with boundary*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; Hatcher 2002, *Algebraic topology*; [Kaczynski, Mischaikow & Mrozek 2004](https://doi.org/10.1007/b97315), *Computational Homology*


### Discrete Vector Fields, Gradient Paths, and Acyclicity Criteria

`PaperLib.AlgebraicTopology.DiscreteMorse.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/Basic.lean) · 60 public theorems · 14 definitions · 977 lines

Combinatorial foundations of discrete Morse theory on abstract simplicial precomplexes `PreAbstractSimplicialComplex ι`: augmented face membership `MemAug` (adjoining `∅` as the unique `(-1)`-simplex), discrete vector fields `DiscreteVectorField`, critical simplices `IsCritical`, unaugmented restriction `restrictNonempty`, `V`-paths `VPath`, gradient (acyclic) discrete vector fields `IsGradient`, the first-exit and first-return acyclicity criteria, and concrete gradient and non-gradient witnesses on the boundary of a `2`-simplex.

**Main declarations**

- `PreAbstractSimplicialComplex.MemAug`: augmented membership `σ = ∅ ∨ σ ∈ K`.
- `PreAbstractSimplicialComplex.DiscreteVectorField`: discrete vector fields (partial matchings of codimension-one face pairs in `K ∪ {∅}` with disjoint pair endpoints).
- `PreAbstractSimplicialComplex.DiscreteVectorField.IsTail`, `PreAbstractSimplicialComplex.DiscreteVectorField.IsHead`, `PreAbstractSimplicialComplex.DiscreteVectorField.IsPaired`, `PreAbstractSimplicialComplex.DiscreteVectorField.IsCritical`.
- `PreAbstractSimplicialComplex.DiscreteVectorField.restrictNonempty`, `PreAbstractSimplicialComplex.DiscreteVectorField.empty`, `PreAbstractSimplicialComplex.DiscreteVectorField.isCritical_restrictNonempty_iff`, `PreAbstractSimplicialComplex.DiscreteVectorField.isGradient_restrictNonempty_iff`.
- `PreAbstractSimplicialComplex.DiscreteVectorField.VPath`, `PreAbstractSimplicialComplex.DiscreteVectorField.VPath.IsClosed`, `PreAbstractSimplicialComplex.DiscreteVectorField.IsGradient`.
- `PreAbstractSimplicialComplex.DiscreteVectorField.VPath.two_le_of_isClosed`, `PreAbstractSimplicialComplex.DiscreteVectorField.VPath.notMem_alpha_last_castSucc_of_isClosed`, `PreAbstractSimplicialComplex.DiscreteVectorField.VPath.exists_least_notMem_of_isClosed`, `PreAbstractSimplicialComplex.DiscreteVectorField.VPath.notMem_alpha_two_of_isClosed`, `PreAbstractSimplicialComplex.DiscreteVectorField.VPath.exists_least_mem_of_isClosed`.
- `PreAbstractSimplicialComplex.DiscreteVectorField.isGradient_of_first_exit`, `PreAbstractSimplicialComplex.DiscreteVectorField.isGradient_of_first_return`.
- `PreAbstractSimplicialComplex.triangleBoundary`, `PreAbstractSimplicialComplex.DiscreteVectorField.triangleGradient`, `PreAbstractSimplicialComplex.DiscreteVectorField.isGradient_triangleGradient`, `PreAbstractSimplicialComplex.DiscreteVectorField.isCritical_triangleGradient_iff`, `PreAbstractSimplicialComplex.DiscreteVectorField.triangleCyclic`, `PreAbstractSimplicialComplex.DiscreteVectorField.not_isGradient_triangleCyclic`.

**Sources**: [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*; [Forman 2002](https://openalex.org/W2101570837), *A User's Guide to Discrete Morse Theory*; [Scoville 2019](https://doi.org/10.1090/stml/090), *Discrete Morse Theory*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*


### Paired Chain Complexes, Dual-Basis Coboundary Matrices, and Collapse Shears

`PaperLib.AlgebraicTopology.DiscreteMorse.BasisReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/BasisReduction.lean) · 55 public theorems · 14 definitions · 702 lines

Algebraic discrete Morse reduction foundations on paired chain complexes over a field `F`: paired chain complexes `(C_•, ∂_•, ⟨·, ·⟩_•)`, finite linearly independent graded frames and frame restrictions, algebraic incidence `frameIncidence` / `framePrec` and dual-basis coboundary matrices `coboundaryMatrix` (together with the Riesz equivalence `rieszDualEquiv` and representation of `(∂_{k+1})^*`), elementary collapse shear transformations `collapseStep` preserving linear independence and degreewise spans, and sequential stage reductions `reduceStage` / `reduceAlongList` along ordered pair lists.

**Main declarations**

- `DiscreteMorse.PairedChainComplex`, `DiscreteMorse.GradedFrame`, `DiscreteMorse.restrictFrame`, `DiscreteMorse.frameIncidence`, `DiscreteMorse.framePrec`, `DiscreteMorse.coboundaryMatrix`, `DiscreteMorse.rieszDualEquiv`, `DiscreteMorse.coboundaryMatrix_eq_toMatrix_dualMap_of_riesz`, `DiscreteMorse.coboundaryMatrix_eq_toMatrix_dualMap`, `DiscreteMorse.coboundaryMatrix_mul_coboundaryMatrix_eq_zero`.
- `DiscreteMorse.collapseStep`, `DiscreteMorse.span_collapseStep_eq`, `DiscreteMorse.frameIncidence_collapseStep_of_mem`, `DiscreteMorse.frameIncidence_collapseStep_of_notMem`, `DiscreteMorse.frameIncidence_collapseStep_self_of_notMem`, `DiscreteMorse.collapseStep_eq_self_of_isFree`.
- `DiscreteMorse.listDownSet`, `DiscreteMorse.listUpSet`, `DiscreteMorse.reduceStage`, `DiscreteMorse.reduceAlongList`, `DiscreteMorse.span_reduceAlongList_eq`, `DiscreteMorse.reduceAlongList_elem_of_ne`, `DiscreteMorse.reduceAlongList_elem_of_mem`, `DiscreteMorse.frameIncidence_reduceAlongList_of_mem`, `DiscreteMorse.isHomogeneousMatching_reduceAlongList`, `DiscreteMorse.frameIncidence_reduceAlongList_eq_zero_of_notMem`.

**Sources**: [Sköldberg 2006](https://doi.org/10.1090/s0002-9947-05-04079-1), *Morse theory from an algebraic viewpoint*; [Harker, Mischaikow, Mrozek & Nanda 2014](https://doi.org/10.1007/s10208-013-9145-0), *Discrete Morse Theoretic Algorithms for Computing Homology of Complexes and Maps*; [Dłotko & Specogna 2013](https://doi.org/10.1016/j.cpc.2013.05.006), *Physics inspired algorithms for (co)homology computations of three-dimensional combinatorial manifolds with boundary*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Kaczynski, Mischaikow & Mrozek 2004](https://doi.org/10.1007/b97315), *Computational Homology*; [Jöllenbeck & Welker 2009](https://doi.org/10.1090/memo/0923), *Minimal resolutions via algebraic discrete Morse theory*


### Triangular Block Reduction, Incremental Collapse, Back Substitution, and Discrete Potentials

`PaperLib.AlgebraicTopology.DiscreteMorse.BasisTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/BasisTransform.lean) · 57 public theorems · 24 definitions · 1,317 lines

Flags: 2 formalization caveats

Upper-triangularity and invertibility of the matched pivot block `matchedSubmatrix`, matched and critical index splittings and block-triangular rank decomposition `rank_coboundaryMatrix_reduceAlongList`, incremental greedy sequential collapses `IsIncrementalCollapseSeq` / `incrementalCollapse`, backward-recursive back substitution `backSubstitute` and discrete potentials `discretePotential` for complete acyclic matchings, and concrete non-degenerate rational witnesses on the two-triangle planar simplicial complex.

**Main declarations**

- `DiscreteMorse.critColFinset`, `DiscreteMorse.critRowFinset`, `DiscreteMorse.matchedSubmatrix`, `DiscreteMorse.nodup_map_fst_of_pairwise`, `DiscreteMorse.nodup_map_snd_of_pairwise`, `DiscreteMorse.matchedSubmatrix_isUpperTriangular`, `DiscreteMorse.det_matchedSubmatrix_ne_zero`, `DiscreteMorse.isUnit_det_matchedSubmatrix`, `DiscreteMorse.isUnit_matchedSubmatrix`, `DiscreteMorse.matchedSubmatrixInvertible`, `DiscreteMorse.matchedSubmatrix_reduceAlongList`.
- `DiscreteMorse.colSplitEquiv`, `DiscreteMorse.rowSplitEquiv`, `DiscreteMorse.upperRightSubmatrix`, `DiscreteMorse.criticalSubmatrix`, `DiscreteMorse.coboundaryMatrix_reduceAlongList_submatrix`, `DiscreteMorse.coboundaryMatrix_reduceAlongList_eq_reindex`, `DiscreteMorse.rank_coboundaryMatrix_reduceAlongList`.
- `DiscreteMorse.IsRawIncrementalSeq`, `DiscreteMorse.IsIncrementalCollapseSeq`, `DiscreteMorse.incrementalCollapse`, `DiscreteMorse.span_incrementalCollapse_eq`, `DiscreteMorse.pairwise_not_framePrec_incrementalCollapse`, `DiscreteMorse.matchedSubmatrix_incrementalCollapse_isUpperTriangular`, `DiscreteMorse.isUnit_matchedSubmatrix_incrementalCollapse`, `DiscreteMorse.frameIncidence_incrementalCollapse_eq_zero`.
- `DiscreteMorse.backSubstitute`, `DiscreteMorse.backSubstitute_eq`, `DiscreteMorse.matchedSubmatrix_mulVec_backSubstitute`, `DiscreteMorse.backSubstitute_eq_inv_mulVec`, `DiscreteMorse.eq_inv_mulVec_iff_forall_backSubstitute`, `DiscreteMorse.extendFromMatched`, `DiscreteMorse.sum_Ioi_eq_sum_boundarySet_sdiff`, `DiscreteMorse.discretePotential`, `DiscreteMorse.mem_range_coboundaryMatrix_iff_mulVec_discretePotential`, `DiscreteMorse.mulVec_discretePotential_of_mem_range`, `DiscreteMorse.discretePotential_unique`.
- `DiscreteMorse.twoTriangleComplex`, `DiscreteMorse.twoTriangleFrame`, `DiscreteMorse.twoTriangleInternalCollapse`, `DiscreteMorse.twoTriangleCompleteList`, `DiscreteMorse.twoTriangle_backSubstitute_complete_potential`.

**Sources**: [Dłotko & Specogna 2013](https://doi.org/10.1016/j.cpc.2013.05.006), *Physics inspired algorithms for (co)homology computations of three-dimensional combinatorial manifolds with boundary*; [Harker, Mischaikow, Mrozek & Nanda 2014](https://doi.org/10.1007/s10208-013-9145-0), *Discrete Morse Theoretic Algorithms for Computing Homology of Complexes and Maps*; [Mischaikow & Nanda 2013](https://doi.org/10.1007/s00454-013-9529-6), *Morse Theory for Filtrations and Efficient Computation of Persistent Homology*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Kaczynski, Mischaikow & Mrozek 2004](https://doi.org/10.1007/b97315), *Computational Homology*


### Forman Single-Pair and Hersh Simultaneous Cancellation of Critical Simplices

`PaperLib.AlgebraicTopology.DiscreteMorse.Cancellation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/Cancellation.lean) · 38 public theorems · 27 definitions · 820 lines

Reversal of gradient discrete vector fields along codimension-one step `V`-trajectories, Forman single-pair cancellation, critical-cell/step-trajectory bijections, and Hersh simultaneous cancellation.

**Public declarations** (extracted from source; the module docstring lists none)

`unpairedListAux`, `prefixAt`, `suffixAt`, `mapOfEq`, `stepPairs_mapOfEq`, `pairedSet`, `unpairedList`, `unpairedSet`, `allFacesSet`, `upperGet`, `lowerGet`, `upperGet_zero`, `lowerGet_last`, `prefixTrajectory`, `suffixStepTrajectory`, `prefixTrajectory_appendStep_suffixStepTrajectory`, `length_prefixTrajectory`, `pairedSet_subset`, `disjoint_pairedSet_unpairedSet`, `disjoint_sdiff_unpairedSet`, `equivOfEq`, `weight_equivOfEq`, `reverseAlong`, `reverseAlong_def`, `mem_reverseAlong_iff`, `mem_reverseAlong_iff_of_card_ne`, `mem_reverseAlong_iff_of_not_mem_allFacesSet`, `isDiscreteVectorField_reverseAlong`, `isCritical_reverseAlong_iff`, `IsCancellablePair`, `isCancellablePair_def`, `isCancellablePair_iff`, `isCritical_upper`, `isCritical_lower`, `uniqueTrajectory`, `eq_uniqueTrajectory`, `cancelPair`, `cancelPair_def`, `IsSimultaneouslyCancellable`, `isSimultaneouslyCancellable_def` …

**Sources**: [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*; [Hersh 2005](https://doi.org/10.1016/j.aam.2005.04.001), *On optimizing discrete Morse functions*; [Forman 2002](https://openalex.org/W2101570837), *A User's Guide to Discrete Morse Theory*; [Scoville 2019](https://doi.org/10.1090/stml/090), *Discrete Morse Theory*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*


### Discrete Morse Supernode DAG, Morse Filtration, and Simplicial Collapsibility

`PaperLib.AlgebraicTopology.DiscreteMorse.Collapse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/Collapse.lean) · 52 public theorems · 8 definitions · 1,413 lines

Combinatorial order-theoretic and collapsing foundations for Forman's discrete Morse theory on `PreAbstractSimplicialComplex` and `AbstractSimplicialComplex`: the supernode poset/DAG (`MorseSupernode`, `SupernodeLtOne`, `SupernodeLt`), directed-path bridge to the modified Hasse diagram, irreflexivity and finite well-foundedness, order ideals and induced subcomplexes (`IsSupernodeLowerSet`, `supernodeSubcomplex`), non-straddling of `unpairEmpty M`, step-by-step Morse filtrations on finite simplicial complexes, Forman's collapsibility characterization via acyclic matchings with a unique critical simplex, and the equivalence between the critical supernode order and generalised `M`-paths.

**Main declarations**

- `PreAbstractSimplicialComplex.MorseSupernode`, `PreAbstractSimplicialComplex.MorseSupernode.maxFace`, `PreAbstractSimplicialComplex.MorseSupernode.faces`, `PreAbstractSimplicialComplex.supernodeSet`, `PreAbstractSimplicialComplex.SupernodeLtOne`, `PreAbstractSimplicialComplex.SupernodeLt`.
- `PreAbstractSimplicialComplex.IsAcyclicMatching.transGen_modifiedHasseStep_of_supernodeLt`, `PreAbstractSimplicialComplex.IsAcyclicMatching.irrefl_supernodeLt`, `PreAbstractSimplicialComplex.IsAcyclicMatching.wellFounded_supernodeLt`.
- `PreAbstractSimplicialComplex.IsSupernodeLowerSet`, `PreAbstractSimplicialComplex.supernodeSubcomplex`, `PreAbstractSimplicialComplex.supernodeSubcomplex_le`, `PreAbstractSimplicialComplex.IsMorseMatching.mem_supernodeSubcomplex_iff_of_mem_unpairEmpty`, `PreAbstractSimplicialComplex.IsMorseMatching.isCritical_restrictMatching_supernodeSubcomplex_iff` .
- `PreAbstractSimplicialComplex.IsAcyclicMatching.exists_morseFiltration`.
- `PreAbstractSimplicialComplex.IsAcyclicMatching.collapsesTo_supernodeSubcomplex`, `PreAbstractSimplicialComplex.IsAcyclicMatching.collapsible_of_unique_isCritical`, `PreAbstractSimplicialComplex.Collapsible.exists_isAcyclicMatching_unique_isCritical`, `PreAbstractSimplicialComplex.collapsible_iff_exists_isAcyclicMatching_unique_isCritical`, `AbstractSimplicialComplex.IsAcyclicMatching.collapsible_of_unique_isCritical`, `AbstractSimplicialComplex.collapsible_iff_exists_isAcyclicMatching_unique_isCritical`.
- `PreAbstractSimplicialComplex.IsAcyclicMatching.supernodeLt_critical_iff_exists_isGenMorsePath`, `AbstractSimplicialComplex.IsAcyclicMatching.supernodeLt_critical_iff_exists_isGenMorsePath`.

**Sources**: [Chari 2000](https://doi.org/10.1016/s0012-365x(99)00258-7), *On discrete Morse functions and combinatorial decompositions*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*; [Scoville 2019](https://doi.org/10.1090/stml/090), *Discrete Morse Theory*


### Discrete Morse Matchings, Alternating Paths, Critical Simplices, and Generalised Paths

`PaperLib.AlgebraicTopology.DiscreteMorse.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/Defs.lean) · 111 public theorems · 21 definitions · 1,441 lines

Foundational combinatorial definitions and equivalences for Forman's discrete Morse theory on `PreAbstractSimplicialComplex` and `AbstractSimplicialComplex`: discrete Morse matchings, alternating paths and single-step relations, acyclicity equivalences (transitivity irreflexivity, modified directed Hasse diagram irreflexivity, and finite well-foundedness), critical simplices and critical face counts, empty-face unpairing, existence of a critical `0`-simplex on finite nonempty complexes, generalised Morse paths and maximal-face obstructions, subcomplex restriction and vertex-relabeling transport, and concrete `Fin 3` benchmark witnesses.

**Main declarations**

- `PreAbstractSimplicialComplex.IsMorseMatching`, `PreAbstractSimplicialComplex.MorseStep`, `PreAbstractSimplicialComplex.IsMorsePath`, `PreAbstractSimplicialComplex.IsAcyclicMatching`, `PreAbstractSimplicialComplex.ModifiedHasseStep`, `PreAbstractSimplicialComplex.transGen_morseStep_iff_exists_isMorsePath`, `PreAbstractSimplicialComplex.isAcyclicMatching_iff_irrefl_transGen_morseStep`, `PreAbstractSimplicialComplex.IsMorseMatching.isAcyclicMatching_iff_irrefl_modifiedHasseStep`, `PreAbstractSimplicialComplex.IsAcyclicMatching.wellFounded_morseStep`, `PreAbstractSimplicialComplex.isAcyclicMatching_iff_wellFounded_morseStep`.
- `PreAbstractSimplicialComplex.IsCritical`, `PreAbstractSimplicialComplex.unpairEmpty`, `PreAbstractSimplicialComplex.IsMaximalFace`, `PreAbstractSimplicialComplex.criticalCount`, `PreAbstractSimplicialComplex.IsMorseMatching.isCritical_iff_forall_mem`, `PreAbstractSimplicialComplex.IsMorseMatching.isCritical_singleton_of_isMaximalFace`, `PreAbstractSimplicialComplex.IsAcyclicMatching.exists_isCritical_singleton`, `PreAbstractSimplicialComplex.IsAcyclicMatching.one_le_criticalCount_zero`.
- `PreAbstractSimplicialComplex.IsGenMorsePath`, `PreAbstractSimplicialComplex.GenMorseReachable`, `PreAbstractSimplicialComplex.IsMorseMatching.genMorseReachable_unpairEmpty_iff`, `PreAbstractSimplicialComplex.IsMorseMatching.eq_of_genMorseReachable_of_isMaximalFace`.
- `PreAbstractSimplicialComplex.restrictMatching`, `PreAbstractSimplicialComplex.mapMatching`, `PreAbstractSimplicialComplex.IsMorseMatching.isCritical_restrictMatching_iff`, `PreAbstractSimplicialComplex.criticalCount_map`.
- `AbstractSimplicialComplex.IsMorseMatching`, `AbstractSimplicialComplex.IsAcyclicMatching`, `AbstractSimplicialComplex.IsCritical`, `AbstractSimplicialComplex.IsMaximalFace`, `AbstractSimplicialComplex.criticalCount`, `PreAbstractSimplicialComplex.finThreeSimplexMatching`, `PreAbstractSimplicialComplex.finThreeBoundaryAcyclicMatching`, `PreAbstractSimplicialComplex.finThreeBoundaryCyclicMatching`.

**Sources**: [Chari 2000](https://doi.org/10.1016/s0012-365x(99)00258-7), *On discrete Morse functions and combinatorial decompositions*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*; [Forman 2002](https://openalex.org/W2101570837), *A User's Guide to Discrete Morse Theory*; [Scoville 2019](https://doi.org/10.1090/stml/090), *Discrete Morse Theory*


### Discrete Morse Filtrations and Elementary Collapses

`PaperLib.AlgebraicTopology.DiscreteMorse.Filtration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/Filtration.lean) · 4 public theorems · 5 definitions · 760 lines

Every gradient discrete vector field `V` on a finite abstract simplicial precomplex `K` partitions the nonempty faces of `K` into singleton critical blocks `{σ}` and paired blocks `{α, β}` of the unaugmented restriction `V.restrictNonempty`. Acyclicity of `V` guarantees that the strict face inclusion relation between distinct blocks is acyclic and hence admits a topological ordering, producing a finite subcomplex filtration `⊥ = K_0 ≤ K_1 ≤ ⋯ ≤ K_m = K` in which every step either adjoins one critical simplex on top of all of its proper nonempty faces or extends by a free pair `(α, β)` via an elementary collapse `K_{r+1} ↘ K_r`.

**Main declarations**

- `PreAbstractSimplicialComplex.DiscreteVectorField.DiscreteMorseStep`: single step of a discrete Morse filtration (adjoining a critical simplex or performing a free-pair extension).
- `PreAbstractSimplicialComplex.DiscreteVectorField.DiscreteMorseStep.le`: monotonicity `K₀ ≤ K₁`.
- `PreAbstractSimplicialComplex.DiscreteVectorField.not_isCritical_of_mem_restrictNonempty`: neither member of an unaugmented pair `(α, β) ∈ V.restrictNonempty` is critical in `V`.
- `PreAbstractSimplicialComplex.DiscreteVectorField.exists_filtration`: existence of a finite discrete Morse filtration from `⊥` to `K` for any gradient vector field on a finite precomplex.
- `DiscreteVectorField.not_exists_filtration_step_empty_triangleCyclic`: sharpness witness showing `triangleCyclic` admits no acyclic block ordering starting collapse at every pair.

**Sources**: [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Scoville 2019](https://doi.org/10.1090/stml/090), *Discrete Morse Theory*; [Chari 2000](https://doi.org/10.1016/s0012-365x(99)00258-7), *On discrete Morse functions and combinatorial decompositions*


### Discrete Vector Fields, Gradient Paths, and Forman Collapse

`PaperLib.AlgebraicTopology.DiscreteMorse.FormanVectorField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/FormanVectorField.lean) · 81 public theorems · 31 definitions · 1,297 lines

Foundational Forman discrete Morse theory on `PreAbstractSimplicialComplex`: discrete vector fields, the critical / up-paired / down-paired partition, `V`-trajectories and co-`V`-trajectories, gradient vector fields, and Forman's equivalence between gradient collapse and finite simplicial collapse.

**Main declarations**

- `PreAbstractSimplicialComplex.FormanVectorField`, `FormanVectorField.bot`, `FormanVectorField.restrict`, `FormanVectorField.sdiffSingleton`: discrete vector fields on simplicial precomplexes and basic sub-field operations.
- `FormanVectorField.IsCritical`, `FormanVectorField.IsUpPaired`, `FormanVectorField.IsDownPaired`, `FormanVectorField.critSet`, `FormanVectorField.upSet`, `FormanVectorField.downSet`, `FormanVectorField.pairUp`, `FormanVectorField.pairDown`: the trichotomy partition and pairing uniqueness API.
- `FormanVectorField.VTrajectory`, `FormanVectorField.CoVTrajectory`, `FormanVectorField.IsGradient`: alternating gradient paths, dual co-paths, and acyclicity.
- `FormanVectorField.FormanCollapsesTo`, `PreAbstractSimplicialComplex.formanCollapsesTo_iff_collapsesTo`, `PreAbstractSimplicialComplex.collapsible_iff_exists_formanVectorField`, `PreAbstractSimplicialComplex.exists_gradient_formanVectorField_fin_two`: Forman gradient collapse characterization of simplicial collapse, collapsibility, and finite witness.

**Sources**: [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*; [Forman 2002](https://openalex.org/W2101570837), *A User's Guide to Discrete Morse Theory*; [Scoville 2019](https://doi.org/10.1090/stml/090), *Discrete Morse Theory*


### Forman's Fundamental Theorem of Discrete Morse Theory and Sphere-Wedge Criteria

`PaperLib.AlgebraicTopology.DiscreteMorse.Fundamental` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/Fundamental.lean) · 7 public theorems · 28 definitions · 1,478 lines

Topological consequences of acyclic discrete Morse matchings on finite abstract simplicial complexes: canonical pointed sphere-wedge models (`wedgeOfCriticalSpheres`, `wedgeOfPositiveSpheres`), Forman's Fundamental Theorem identifying `K.Realization` up to homotopy equivalence with a compact Hausdorff CW complex whose `d`-cells are counted by `K.criticalCount M d`, Kozlov's generalised `M`-path wedge-of-spheres criterion, Forman's single-dimension sphere-wedge corollary, and the maximal-critical simplex wedge-of-spheres recognition theorem.

**Main declarations**

- `AbstractSimplicialComplex.CriticalSphereIndex`, `AbstractSimplicialComplex.criticalSphereDim`, `AbstractSimplicialComplex.wedgeOfCriticalSpheres`, `AbstractSimplicialComplex.PositiveSphereIndex`, `AbstractSimplicialComplex.wedgeOfPositiveSpheres`, `AbstractSimplicialComplex.wedgeOfCriticalSpheresHomeomorphPositiveSpheres`, `AbstractSimplicialComplex.wedgeOfPositiveSpheresHomeomorphSingleDim`.
- `AbstractSimplicialComplex.IsAcyclicMatching.exists_homotopyEquiv_cwComplex`.
- `AbstractSimplicialComplex.IsAcyclicMatching.exists_homotopyEquiv_wedgeOfPositiveSpheres`.
- `AbstractSimplicialComplex.IsAcyclicMatching.exists_homotopyEquiv_wedge_sphere_of_single_dim`.
- `AbstractSimplicialComplex.IsAcyclicMatching.` `collapsible_or_exists_homotopyEquiv_wedgeOfCriticalSpheres`.

**Sources**: [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*; [Forman 2002](https://openalex.org/W2101570837), *A User's Guide to Discrete Morse Theory*; [Scoville 2019](https://doi.org/10.1090/stml/090), *Discrete Morse Theory*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; Hatcher 2002, *Algebraic topology*


### Fundamental Theorem of Discrete Morse Theory and Sphere-Wedge Corollary

`PaperLib.AlgebraicTopology.DiscreteMorse.FundamentalTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/FundamentalTheorem.lean) · 7 public theorems · 1 definitions · 625 lines

Establishes the topological fundamental theorem of discrete Morse theory and its sphere-wedge corollary for finite abstract simplicial precomplexes `K : PreAbstractSimplicialComplex ι` and finite abstract simplicial complexes `A : AbstractSimplicialComplex ι`, strictly under standard Lean axioms.

**Main declarations**

- `PreAbstractSimplicialComplex.DiscreteVectorField.exists_cwComplex_homotopyEquiv`: **Fundamental theorem of discrete Morse theory** for finite simplicial precomplexes.
- `PreAbstractSimplicialComplex.DiscreteVectorField.exists_cwComplex_homotopyEquiv_abstract`: **Fundamental theorem of discrete Morse theory** for finite abstract simplicial complexes.
- `PreAbstractSimplicialComplex.DiscreteVectorField.exists_homotopyEquiv_sphereBouquet`: **Sphere-wedge corollary** for finite simplicial precomplexes.
- `PreAbstractSimplicialComplex.DiscreteVectorField.exists_homotopyEquiv_sphereBouquet_abstract`: **Sphere-wedge corollary** for finite abstract simplicial complexes.
- Concrete base-case and sharpness witnesses: `PreAbstractSimplicialComplex.DiscreteVectorField.triangleGradient_homotopyEquiv_sphereBouquet`, `PreAbstractSimplicialComplex.DiscreteVectorField.point_empty_homotopyEquiv_sphereBouquet`, `PreAbstractSimplicialComplex.DiscreteVectorField.triangleCyclic_no_empty_cw_model`.

**Sources**: [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*; [Forman 2002](https://openalex.org/W2101570837), *A User's Guide to Discrete Morse Theory*; [Scoville 2019](https://doi.org/10.1090/stml/090), *Discrete Morse Theory*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*


### Combinatorial Hopf Trace Formula via Discrete Morse Theory

`PaperLib.AlgebraicTopology.DiscreteMorse.HopfTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/HopfTrace.lean) · 38 public theorems · 10 definitions · 1,183 lines

Flags: 1 formalization caveat

This module develops the basis-replacement lemmas, standard coordinate inner product, signed incidence helpers, discrete Morse basis $\widetilde{S}_q^{(V)}$ of $C_q(K; R)$, and the vanishing of critical-chain boundaries on up-paired cells on finite simplicial complexes equipped with a gradient discrete vector field over any commutative ring `R`.

**Main declarations**

- `Module.Basis.replace`, `Module.Basis.replaceList`: single and iterated basis replacement lemmas for free modules over a commutative ring `R`.
- `PreAbstractSimplicialComplex.FormanVectorField.innerProd`: standard coordinate inner product on `TauCeti.OrderedSimplicialChain K R q`.
- `PreAbstractSimplicialComplex.FormanVectorField.upCell`, `PreAbstractSimplicialComplex.FormanVectorField.downCell`, `PreAbstractSimplicialComplex.FormanVectorField.upTilde`, `PreAbstractSimplicialComplex.FormanVectorField.upList`: up/down pairing maps, $\widetilde{\alpha} = \partial(V(\alpha))$, and topological ordering of up-paired cells.
- `PreAbstractSimplicialComplex.FormanVectorField.critBasis`, `PreAbstractSimplicialComplex.FormanVectorField.morseBasis`: intermediate critical basis and the full discrete Morse basis $\widetilde{S}_q^{(V)}$ of $C_q(K; R)$.
- `PreAbstractSimplicialComplex.FormanVectorField.boundary_criticalChain_apply_upSet`: vanishing of $(\partial_q(\overrightarrow{\tau}^{(V)}))_\alpha$ on up-paired simplices $\alpha$.

**Sources**: [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; Hatcher 2002, *Algebraic topology*


### Combinatorial Hopf Trace Formula on Simplicial Complexes

`PaperLib.AlgebraicTopology.DiscreteMorse.HopfTraceFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/HopfTraceFormula.lean) · 9 public theorems · 7 definitions · 1,473 lines

This module completes the discrete Morse homology and combinatorial Hopf trace development:

- `PreAbstractSimplicialComplex.FormanVectorField.finite_pairs`: finiteness of the set of pairs of any discrete vector field on a finite simplicial complex.
- `PreAbstractSimplicialComplex.FormanVectorField.cycle_eq_sum_criticalChain`: any `q`-cycle supported on critical and down-paired simplices equals the corresponding linear combination of critical chains $\overrightarrow{\sigma}^{(V)}$.
- `PreAbstractSimplicialComplex.FormanVectorField.boundary_criticalChain_eq_sum` and `PreAbstractSimplicialComplex.FormanVectorField.boundary_criticalChain`: explicit trajectory-sum formula for $\partial_q(\overrightarrow{\tau}^{(V)})$.
- `PreAbstractSimplicialComplex.FormanVectorField.morseBasis_repr_critical`: the critical-vs-co-critical inner product duality $\langle \xi, \overrightarrow{\sigma}^{(V)} \rangle_{\widetilde{S}_q^{(V)}} = \langle \overleftarrow{\sigma}^{(V)}, \xi \rangle_{S_q}$.
- `PreAbstractSimplicialComplex.FormanVectorField.chainMap_downPaired_diag_eq`: cancellation between down-paired and up-paired diagonal trace entries for any chain map.
- `PreAbstractSimplicialComplex.FormanVectorField.combinatorial_hopf_trace_formula` and `PreAbstractSimplicialComplex.FormanVectorField.combinatorial_hopf_trace_formula_hom`: the combinatorial Hopf trace formula for any chain map $\phi_\#$ on $C_\#(K; R)$ over any commutative ring `R`.

**Public declarations** (extracted from source; the module docstring lists none)

`finite_pairs`, `cycle_eq_sum_criticalChain`, `boundary_criticalChain_eq_sum`, `boundary_criticalChain`, `morseBasis_repr_critical`, `chainMap_downPaired_diag_aux`, `chainMap_downPaired_diag_eq`, `combinatorial_hopf_trace_formula`, `combinatorial_hopf_trace_formula_hom`

**Sources**: [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*; [Scoville 2019](https://doi.org/10.1090/stml/090), *Discrete Morse Theory*; Hatcher 2002, *Algebraic topology*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*


### Simplicial Incidence Numbers, Transpose Coboundaries, and Discrete Vector Fields

`PaperLib.AlgebraicTopology.DiscreteMorse.IncidenceField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/IncidenceField.lean) · 56 public theorems · 13 definitions · 762 lines

Flags: 1 formalization caveat

Simplicial incidence numbers on ordered realization cells over arbitrary unital rings, finitely supported transpose simplicial coboundaries and concrete simplicial cohomology on finite vertex sets, and Forman discrete vector fields and critical simplices on abstract simplicial complexes.

**Main declarations**

- `AbstractSimplicialComplex.RealizationCell.incidence`, `AbstractSimplicialComplex.RealizationCell.intIncidence`, `AbstractSimplicialComplex.RealizationCell.intCast_intIncidence`, `AbstractSimplicialComplex.RealizationCell.commute_incidence`, `AbstractSimplicialComplex.RealizationCell.intIncidence_eq_one_or_neg_one_of_subset`, `AbstractSimplicialComplex.RealizationCell.incidence_mul_self_of_subset`: universal integral and ring-valued simplicial incidence numbers, centrality over arbitrary unital rings, and unit-square identities on codimension-one subfaces.
- `AbstractSimplicialComplex.finite_face`, `AbstractSimplicialComplex.finite_realizationCell`, `AbstractSimplicialComplex.transposeCoboundaryCell`, `AbstractSimplicialComplex.transposeCoboundary`, `AbstractSimplicialComplex.transposeInCoboundary`, `AbstractSimplicialComplex.transposeCoboundary_comp_transposeCoboundary`, `AbstractSimplicialComplex.TransposeSimplicialCohomology`, `AbstractSimplicialComplex.transposeSimplicialCochainComplex`, `AbstractSimplicialComplex.transposeSimplicialCochainComplexCohomologyEquiv`: finiteness of faces and cells on finite vertex sets, transpose coboundary operators, square-zero coboundary identity, concrete simplicial cohomology modules, and categorical cochain-complex cohomology isomorphism.
- `AbstractSimplicialComplex.FacePair`, `AbstractSimplicialComplex.IsDiscreteVectorField`, `AbstractSimplicialComplex.IsFieldCritical`, `AbstractSimplicialComplex.FieldCriticalCell`, `AbstractSimplicialComplex.criticalCellEmptyEquiv`, `AbstractSimplicialComplex.exists_nonempty_isDiscreteVectorField_fin_three`, `AbstractSimplicialComplex.exists_not_isDiscreteVectorField_fin_three`: Forman discrete vector fields, hereditary and pairwise-disjointness properties, critical simplices, empty-field cell equivalence, and positive and negative `Fin 3` witnesses.

**Sources**: [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*; [Scoville 2019](https://doi.org/10.1090/stml/090), *Discrete Morse Theory*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*


### Lexicographic Discrete Morse Matchings and Simplicial Homotopy Helpers

`PaperLib.AlgebraicTopology.DiscreteMorse.LexicographicMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/LexicographicMatching.lean) · 24 public theorems · 7 definitions · 1,032 lines

Flags: 1 formalization caveat

Constructs the sequential vertex-by-vertex (lexicographic) discrete Morse matching on any simplicial precomplex `K : PreAbstractSimplicialComplex (Fin n)`, establishes its acyclicity and critical-simplex characterization, and packages reusable simplicial homotopy tools for geometric realizations (`CollapsesTo`, `Collapsible`, `IsCone`, connected `1`-dimensional complexes, vertex-disjoint unions, and one-sphere bouquets), all strictly under standard Lean axioms.

**Main declarations**

- `PreAbstractSimplicialComplex.DiscreteVectorField.lexUnmatched`, `PreAbstractSimplicialComplex.DiscreteVectorField.lexStagePairs`, `PreAbstractSimplicialComplex.DiscreteVectorField.lexMatching`: the vertex-by-vertex greedy matching on `PreAbstractSimplicialComplex (Fin n)`.
- `PreAbstractSimplicialComplex.DiscreteVectorField.lexMatching_isGradient`, `PreAbstractSimplicialComplex.DiscreteVectorField.lexMatching_isCritical_iff`: acyclicity and exact identification of critical simplices as the faces surviving all `n` stages.
- `PreAbstractSimplicialComplex.CollapsesTo.nonempty_homotopyEquiv`, `PreAbstractSimplicialComplex.Collapsible.contractibleSpace_realization_pre`, `PreAbstractSimplicialComplex.IsCone.contractibleSpace_realization`: homotopy invariance under simplicial collapses and contractibility of collapsible precomplexes and finite cones.
- `PreAbstractSimplicialComplex.exists_homotopyEquiv_sphereBouquet_of_oneDim_connected`: every finite connected `1`-dimensional precomplex is homotopy equivalent to a bouquet of `|E| + 1 - |V|` circles.
- `PreAbstractSimplicialComplex.realizationISupHomeomorphSigma`, `PreAbstractSimplicialComplex.realizationSupHomeomorphSum`: homeomorphism between the geometric realization of a vertex-disjoint union of precomplexes and the topological disjoint union of their realizations.
- `PreAbstractSimplicialComplex.nonempty_homeomorph_sphere_of_sphereBouquet_one`, `PreAbstractSimplicialComplex.nonempty_homotopyEquiv_sphere_of_sphereBouquet_one`: identification of `TopCat.sphereBouquet 1 d` with `TopCat.sphere d`.
- Concrete witnesses on `triangleBoundary` and `diamondGraph`.

**Sources**: [Hersh 2005](https://doi.org/10.1016/j.aam.2005.04.001), *On optimizing discrete Morse functions*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; Hatcher 2002, *Algebraic topology*; [Scoville 2019](https://doi.org/10.1090/stml/090), *Discrete Morse Theory*


### Combinatorial Discrete Morse Matchings and Kozlov's Acyclicity Theorem

`PaperLib.AlgebraicTopology.DiscreteMorse.Matching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/Matching.lean) · 120 public theorems · 30 definitions · 1,076 lines

Combinatorial foundations of Forman–Kozlov discrete Morse theory on binary incidence relations and graded families: boundary and coboundary sets, coboundary degrees, free/flat/internal elements, left-unique versus full Kozlov partial matchings, the matched/critical partition and matching equivalence `downSet M ≃ upSet M`, Morse cycles, the induced pair relation `pairRel`, Kozlov's topological-ordering theorem, homogeneous graded matchings with lifting and consecutive-degree unions, and explicit finite positive and sharpness witnesses on `Fin 4` and `Fin 3`.

**Main declarations**

- `DiscreteMorse.boundarySetOf`, `DiscreteMorse.coboundarySetOf`, `DiscreteMorse.boundarySet`, `DiscreteMorse.coboundarySet`, `DiscreteMorse.degree`, `DiscreteMorse.IsFree`, `DiscreteMorse.IsFlat`, `DiscreteMorse.IsInternal`.
- `DiscreteMorse.IsLeftMatching`, `DiscreteMorse.IsMatching`, `DiscreteMorse.downSet`, `DiscreteMorse.upSet`, `DiscreteMorse.criticalSet`, `DiscreteMorse.matchingEquiv`, `DiscreteMorse.IsMatching.card_criticalSet_add_two_mul_card`.
- `DiscreteMorse.IsMorseCycle`, `DiscreteMorse.IsAcyclic`, `DiscreteMorse.pairRel`, `DiscreteMorse.isAcyclic_iff_not_transGen_pairRel`, `DiscreteMorse.isAcyclic_iff_exists_list`.
- `DiscreteMorse.IsHomogeneousMatching`, `DiscreteMorse.gradedRel`, `DiscreteMorse.liftMatching`, `DiscreteMorse.isMatching_liftMatching_iff`, `DiscreteMorse.isAcyclic_liftMatching_iff`, `DiscreteMorse.isMatching_and_isAcyclic_liftMatching_union_iff`.
- `DiscreteMorse.acyclicWitnessMatching`, `DiscreteMorse.cycleWitnessMatching`, `DiscreteMorse.leftOnlyCollisionMatching`, `DiscreteMorse.chainOverlapMatching`.

**Sources**: [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Chari 2000](https://doi.org/10.1016/s0012-365x(99)00258-7), *On discrete Morse functions and combinatorial decompositions*; [Dłotko & Specogna 2013](https://doi.org/10.1016/j.cpc.2013.05.006), *Physics inspired algorithms for (co)homology computations of three-dimensional combinatorial manifolds with boundary*; [Scoville 2019](https://doi.org/10.1090/stml/090), *Discrete Morse Theory*


### The Forman Discrete Morse Complex and Homological Equivalence

`PaperLib.AlgebraicTopology.DiscreteMorse.MorseComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/MorseComplex.lean) · 46 public theorems · 36 definitions · 858 lines

Flags: 2 formalization caveats

Forman's discrete Morse complexes over unital rings, coboundary duality, flow stabilization, `∂² = 0`, `δ² = 0`, and simplicial-to-Morse homology/cohomology linear isomorphisms. Errata: None.

**Public declarations** (extracted from source; the module docstring lists none)

`DiscreteMorseChain`, `MorsePrevCell`, `MorsePrevChain`, `morseRestrict`, `morseRestrict_apply`, `discreteMorseBoundaryCoeff`, `discreteMorseBoundaryCoeff_def`, `discreteMorseBoundaryCoeff_eq_sum`, `morseCoboundaryCoeff`, `morseCoboundaryCoeff_def`, `morseCoboundaryCoeff_eq_sum`, `morseCoboundaryCoeff_eq_morseBoundaryCoeff`, `morseBoundaryCell`, `morseBoundary`, `morseBoundary_def`, `morseBoundary_single_one`, `morseOutBoundary`, `morseOutBoundary_zero`, `morseOutBoundary_succ`, `morseCoboundaryCell`, `morseCoboundary`, `morseCoboundary_def`, `morseCoboundary_single_one`, `morseInCoboundary`, `morseInCoboundary_zero`, `morseInCoboundary_succ`, `morseBoundaryCell_apply`, `morseBoundary_single_apply`, `morseBoundary_apply`, `morseCoboundaryCell_apply`, `morseCoboundary_single_apply`, `morseCoboundary_single_one_apply`, `morseCoboundary_apply`, `intCast_morseBoundaryCoeff`, `commute_morseBoundaryCoeff`, `discreteMorseBoundaryCoeff_empty`, `morseHomotopyCell`, `morseHomotopy`, `morseFlowMap`, `boundary_comp_morseFlowMap` …

**Sources**: [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*; [Forman 2002](https://openalex.org/W2101570837), *A User's Guide to Discrete Morse Theory*; [Scoville 2019](https://doi.org/10.1090/stml/090), *Discrete Morse Theory*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Batzies & Welker 2002](https://doi.org/10.1515/crll.2002.012), *Discrete Morse theory for cellular resolutions*


### Punctured Closed-Ball Geometry, Quadratic Ray Retractions, and Disk Local Homology

`PaperLib.AlgebraicTopology.DiscreteMorse.PuncturedBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/PuncturedBall.lean) · 8 public theorems · 9 definitions · 510 lines

This module develops the geometric and local-homological foundations for closed Euclidean balls and `TopCat.disk n`:

1. **Convexity and contractibility of boundary-punctured closed balls**:
- Strict Cauchy--Schwarz convexity `Topology.CWComplex.convex_closedBall_sdiff_singleton_of_mem_sphere` and contractibility `Topology.CWComplex.contractibleSpace_closedBall_sdiff_singleton_of_mem_sphere` of `closedBall (0 : E) 1 \ {y}` for any `y ∈ sphere (0 : E) 1` in a real inner product space `E`.
2. **Explicit quadratic ray strong deformation retractions**:
- `Topology.CWComplex.puncturedClosedBallSphereRetraction` and `Topology.CWComplex.puncturedClosedBallSphereDeformationRetract` retracting `closedBall (0 : E) 1 \ {y}` onto `sphere (0 : E) 1 \ {y}` along rays from `y ∈ sphere 0 1` with scale `s(x) = 2(1 - ⟪y, x⟫) / ‖x - y‖² ≥ 1`.
- `Topology.CWComplex.puncturedClosedBallInteriorRetraction` and `Topology.CWComplex.puncturedClosedBallInteriorDeformationRetract` retracting `closedBall (0 : E) 1 \ {y₀}` onto `sphere (0 : E) 1` along rays from `y₀ ∈ ball 0 1` with scale `s(x) = (-b + √(b² + a c)) / a ≥ 1`.
3. **Local singular homology of `TopCat.disk n`**:
- Vanishing in every degree at boundary points (`Topology.CWComplex.isZero_singularHomology_disk_complSingleton_of_mem_boundary`).
- Concentration in degree `n` (`≅ R`) at interior points (`Topology.CWComplex.singularHomologyDiskComplSingletonIsoOfMemBall`, `Topology.CWComplex.isZero_singularHomology_disk_complSingleton_of_mem_ball_of_ne`).

**Main declarations**

- `Topology.CWComplex.convex_closedBall_sdiff_singleton_of_mem_sphere`
- `Topology.CWComplex.contractibleSpace_closedBall_sdiff_singleton_of_mem_sphere`
- `Topology.CWComplex.puncturedClosedBallSphereRetraction`
- `Topology.CWComplex.puncturedClosedBallSphereDeformationRetract`
- `Topology.CWComplex.puncturedClosedBallInteriorRetraction`
- `Topology.CWComplex.puncturedClosedBallInteriorDeformationRetract`
- `Topology.CWComplex.isZero_singularHomology_disk_complSingleton_of_mem_boundary`
- `Topology.CWComplex.singularHomologyDiskComplSingletonIsoOfMemBall`
- `Topology.CWComplex.isZero_singularHomology_disk_complSingleton_of_mem_ball_of_ne`

**Sources**: Hatcher 2002, *Algebraic topology*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*


### Sequential Vertex-Pivot Discrete Vector Fields and Acyclicity

`PaperLib.AlgebraicTopology.DiscreteMorse.SequentialPivot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/SequentialPivot.lean) · 48 public theorems · 8 definitions · 513 lines

Single-vertex pivot extensions and sequential vertex-pivot discrete vector fields on abstract simplicial complexes, universal gradient acyclicity of sequential vertex pivots, critical-simplex characterizations, full-simplex cone-collapse and boundary-sphere critical witnesses, and computable `Finset` counterparts on finite complexes.

**Main declarations**

- `AbstractSimplicialComplex.pivotPairs`, `pivotStep`, `IsDiscreteVectorField.pivotStep`, `sequentialPivot`, `isDiscreteVectorField_sequentialPivot`, `isGradientVectorField_sequentialPivot`.
- `AbstractSimplicialComplex.isCritical_pivotStep_iff`, `isCritical_top_sequentialPivot_singleton_iff`, `uniqueCriticalCellTopSequentialPivotSingleton`, `isCritical_boundary_sequentialPivot_singleton_iff`.
- `AbstractSimplicialComplex.criticalFacesFinset`, `pivotPairsFinset`, `pivotStepFinset`, `sequentialPivotFinset`, and coercion compatibility theorems.

**Sources**: [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Hersh 2005](https://doi.org/10.1016/j.aam.2005.04.001), *On optimizing discrete Morse functions*; [Scoville 2019](https://doi.org/10.1090/stml/090), *Discrete Morse Theory*


### Finite Geometric Simplicial Complex Realization Bridge

`PaperLib.AlgebraicTopology.DiscreteMorse.SimplicialBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/SimplicialBridge.lean) · 7 public theorems · 4 definitions · 663 lines

This module implements the simplicial realization bridge (`\label{prop:dm-simplicial-realization-bridge}`), connecting finite geometric simplicial complexes `K : Geometry.SimplicialComplex ℝ E` (in a real normed space `E`, and specifically `EuclideanSpace ℝ (Fin 3)`) with the regular CW complex framework of `PaperLib.AlgebraicTopology.DiscreteMorse.BallComplex` and `PaperLib.AlgebraicTopology.DiscreteMorse.BallDual`:

1. **Regularity of weak simplicial realizations**: `Topology.CWComplex.isRegular_realizationCWComplex` equips `Set.univ : Set K.Realization` with `Topology.CWComplex.IsRegular` via `RelCWComplex.isRegular_iff_injOn`.
2. **Active-complex geometric realization homeomorphism**: for any finite `K : Geometry.SimplicialComplex ℝ E`, `Geometry.SimplicialComplex.activeComplexRealizationHomeomorph` constructs a canonical homeomorphism `K.toPreAbstractSimplicialComplex.activeComplex.Realization ≃ₜ K.space`, carrying barycentric coordinates to convex combinations in `E` and mapping distinct open simplices to disjoint intrinsic interiors of faces of `K`.
3. **Dimension bound and transferred `3`-ball face incidence & dual multigraph**: in `EuclideanSpace ℝ (Fin 3)`, affine independence bounds every face cardinality to at most `4` (`Geometry.SimplicialComplex.card_le_four_of_mem_faces`), so every cell has dimension at most `3`. When `K.space ≃ₜ TopCat.disk 3`, every `2`-simplex `f` has `1 ≤ deg ≤ 2` incident `3`-simplices (`Geometry.SimplicialComplex.one_le_ncard_incidentTetrahedra`, `Geometry.SimplicialComplex.ncard_incidentTetrahedra_le_two`), and the tetrahedral dual multigraph `Geometry.SimplicialComplex.dualMultigraph K` is connected (`Geometry.SimplicialComplex.connected_dualMultigraph`).

**Main declarations**

- `Topology.CWComplex.isRegular_realizationCWComplex`
- `Geometry.SimplicialComplex.activeComplexRealizationHomeomorph`
- `Geometry.SimplicialComplex.card_le_four_of_mem_faces`
- `Geometry.SimplicialComplex.incidentTetrahedra`
- `Geometry.SimplicialComplex.one_le_ncard_incidentTetrahedra`
- `Geometry.SimplicialComplex.ncard_incidentTetrahedra_le_two`
- `Geometry.SimplicialComplex.dualMultigraph`
- `Geometry.SimplicialComplex.connected_dualMultigraph`

**Sources**: [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Dłotko & Specogna 2013](https://doi.org/10.1016/j.cpc.2013.05.006), *Physics inspired algorithms for (co)homology computations of three-dimensional combinatorial manifolds with boundary*; Hatcher 2002, *Algebraic topology*


### CW Complexes Concentrated in One Dimension as Wedges of Spheres

`PaperLib.AlgebraicTopology.DiscreteMorse.SphereWedge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/SphereWedge.lean) · 19 public theorems · 18 definitions · 881 lines

This module proves that any Hausdorff CW complex whose cells consist of a single `0`-cell together with an arbitrary indexed family of `d`-cells (`d ≥ 1`), or solely of an `Option J`-indexed family of `0`-cells (`d = 0`), is homeomorphic to the corresponding wedge of spheres `TopCat.sphereWedge (fun _ : J ↦ d)` — with no finiteness assumption on `J`.

**Main declarations**

- `Topology.CWComplex.discreteTopology_of_isEmpty_cell_pos`: a Hausdorff CW complex with no cells of dimension `≥ 1` has the discrete topology.
- `Topology.CWComplex.discreteTopology_sphereWedgeZero`, `Topology.CWComplex.optionEquivSphereWedgeZero`: a wedge of `0`-spheres `⋁_{j : J} S^0` is discrete and in explicit bijection with `Option J`.
- `Topology.CWComplex.subspaceHomeomorphSphereWedgeZero`, `Topology.CWComplex.homeomorphSphereWedgeZero`: homeomorphism `C ≃ₜ ⋁_{j : J} S^0` (respectively `W ≃ₜ ⋁_{j : J} S^0`) for a Hausdorff CW complex with `Option J`-many `0`-cells and no higher cells.
- `Topology.CWComplex.subspaceHomeomorphSphereWedge`, `Topology.CWComplex.homeomorphSphereWedge`: homeomorphism `C ≃ₜ ⋁_{j : J} S^d` (respectively `W ≃ₜ ⋁_{j : J} S^d`) for a Hausdorff CW complex with one `0`-cell, `J`-many `d`-cells (`d ≠ 0`), and no other cells.
- `Topology.CWComplex.homeomorphSphereBouquetZero`, `Topology.CWComplex.homeomorphSphereBouquet`: constructive specializations to `TopCat.sphereBouquet k d`.
- `Topology.CWComplex.exists_subspaceHomeomorph_sphereBouquet_of_cell_card`, `Topology.CWComplex.exists_homeomorph_sphereBouquet_of_cell_card`: unified existence of a homeomorphism onto `TopCat.sphereBouquet k d` for all `k, d : ℕ` from the single cell-cardinality formula `Nat.card (cell C p) = (if p = 0 then 1 else 0) + (if p = d then k else 0)`.
- Positive witnesses: `Topology.CWComplex.subsingleton_sphereBouquet_zero`, `Topology.CWComplex.nat_card_sphereBouquet_two_zero`, `Topology.CWComplex.nonempty_sphere_homeomorph_sphereBouquet_one`, `Topology.CWComplex.nonempty_sphereOne_homeomorph_sphereBouquet_one_one`, `Topology.CWComplex.nonempty_wedgeCircles_homeomorph_sphereBouquet_two_one`.

**Sources**: Hatcher 2002, *Algebraic topology*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*


### Trajectory Reversal, Incidence Weights, and Critical Chains

`PaperLib.AlgebraicTopology.DiscreteMorse.Trajectories` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/Trajectories.lean) · 32 public theorems · 15 definitions · 1,254 lines

Flags: 1 formalization caveat

Reversal bijections between `V`-trajectories and co-`V`-trajectories, finiteness of trajectory and co-trajectory spaces for gradient vector fields on finite simplicial complexes, signed incidence coefficients `[σ : τ]`, trajectory weights, and critical / co-critical chains in `TauCeti.OrderedSimplicialChain`.

**Main declarations**

- `PreAbstractSimplicialComplex.FormanVectorField.VTrajectory.toCoVTrajectory`, `PreAbstractSimplicialComplex.FormanVectorField.CoVTrajectory.toVTrajectory`, `PreAbstractSimplicialComplex.FormanVectorField.VTrajectory.toCoVTrajectoryEquiv`, `PreAbstractSimplicialComplex.FormanVectorField.VTrajectory.reverseWithPair`, `PreAbstractSimplicialComplex.FormanVectorField.CoVTrajectory.closedToVTrajectory`, `PreAbstractSimplicialComplex.FormanVectorField.VTrajectory.closedToCoVTrajectory`: explicit reversal maps and bijections between `V`-trajectories and co-`V`-trajectories.
- `PreAbstractSimplicialComplex.FormanVectorField.IsGradient.no_closed_coVTrajectory`, `PreAbstractSimplicialComplex.FormanVectorField.IsGradient.co_beta_injective`, `PreAbstractSimplicialComplex.FormanVectorField.IsGradient.finite_vTrajectory`, `PreAbstractSimplicialComplex.FormanVectorField.IsGradient.finite_coVTrajectory`: acyclicity of co-trajectories and finiteness of `V`- and co-`V`-trajectories on finite complexes.
- `AbstractSimplicialComplex.incidence`, `AbstractSimplicialComplex.incidence_eq_boundaryCell`, `AbstractSimplicialComplex.incidence_sq_eq_one`, `AbstractSimplicialComplex.incidence_int_cast`: signed simplicial incidence coefficients.
- `PreAbstractSimplicialComplex.FormanVectorField.VTrajectory.weight`, `PreAbstractSimplicialComplex.FormanVectorField.CoVTrajectory.weight`, `PreAbstractSimplicialComplex.FormanVectorField.VTrajectory.weight_trans`, `PreAbstractSimplicialComplex.FormanVectorField.VTrajectory.toCoVTrajectory_weight`, `PreAbstractSimplicialComplex.FormanVectorField.VTrajectory.reverseWithPair_weight`, `PreAbstractSimplicialComplex.FormanVectorField.CoVTrajectory.closedToVTrajectory_weight`: signed trajectory weights and reversal weight identities.
- `PreAbstractSimplicialComplex.FormanVectorField.criticalChain`, `PreAbstractSimplicialComplex.FormanVectorField.coCriticalChain`: critical and co-critical chains associated with a gradient discrete vector field on a finite simplicial complex.

**Sources**: [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*; [Scoville 2019](https://doi.org/10.1090/stml/090), *Discrete Morse Theory*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*


### Discrete Morse `V`-Trajectories, Reversal Duality, and Gradient Vector Fields

`PaperLib.AlgebraicTopology.DiscreteMorse.Trajectory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DiscreteMorse/Trajectory.lean) · 100 public theorems · 44 definitions · 868 lines

Same-dimension and codimension-one Forman `V`-trajectories and co-`V`-trajectories on abstract simplicial complexes, alternating trajectory weights, step-trajectory reversal duality, closed-trajectory duality, Forman gradient vector fields, acyclicity, finiteness, and witnesses.

**Main declarations**

- `AbstractSimplicialComplex.Trajectory`, `StepTrajectory`, `CoTrajectory`, `StepCoTrajectory`, and their `ext_stepPairs` injectivity theorems.
- `AbstractSimplicialComplex.Trajectory.weight`, `StepTrajectory.weight`, `CoTrajectory.weight`, `StepCoTrajectory.weight`, `stepTrajectoryRevEquiv`, and `weight_stepTrajectoryRevEquiv`.
- `AbstractSimplicialComplex.exists_nontrivialClosed_trajectory_iff_coTrajectory`, `IsGradientVectorField`, `nodup_upperCells`, `nodup_lowerFaces_stepTrajectory`, `finite_trajectory`, and three-vertex witnesses.

**Sources**: [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*; [Scoville 2019](https://doi.org/10.1090/stml/090), *Discrete Morse Theory*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Forman 2002](https://openalex.org/W2101570837), *A User's Guide to Discrete Morse Theory*


