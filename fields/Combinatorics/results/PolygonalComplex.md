# Polygonal Complex

Area `PaperLib.Combinatorics.PolygonalComplex` of DeepMind's PaperLib: 16 modules, 610 public theorems, 238 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Cheeger` | 113 | Weighted Cochain Norms, Cheeger Constants, and Cosystoles on Polygonal Complexes |
| `CheegerSym` | 19 | Cross-Degree Permutation Cocycle Distance and Collective Cheeger Constant |
| `Cochain` | 103 | Non-Abelian Cochains, Spanning-Tree Trivialization, and Filling Inequalities |
| `Cover` | 60 | Permutation Covering Complexes and Group Presentation Complexes |
| `FiberCriterion` | 32 | Fiberwise Simple-Connectivity Criterion for Polygonal Complexes |
| `Homotopy` | 105 | Combinatorial Homotopy, Edge-Path Groupoid, Cellular Actions, and Commuting-Generator Fibers |
| `Realization/Base` | 64 | Topological CW-Complex Realization of Polygonal Complexes: Construction and Point-Set API |
| `Realization/Covering` | 18 | Combinatorial Covering Maps and CW-Realization Covering Theorem |
| `Realization/EdgeMergeMaps` | 22 | Boundary Reparametrizations and Quotient Maps for Edge Merging |
| `Realization/FaceBoundary` | 7 | Face Boundary Vertex and Prefix Path Evaluation API |
| `Realization/FaceMerge` | 7 | Edge-Merging Construction for Polygonal Complexes |
| `Realization/FiniteCover` | 6 | Finite Covers of Polygonal Realizations and the Commensurability Obstruction |
| `Realization/FundamentalGroup` | 15 | Fundamental Group Isomorphism and Simple Connectivity of Polygonal Realizations |
| `Realization/HalfDisk` | 28 | Disk Reparametrizations and Piecewise-Linear Circle Homeomorphisms |
| `Realization/IsoRotate` | 11 | Isomorphisms and Face Rotations for Polygonal Realizations |
| `Realization/Subdivision` | 0 | Edge-Merging Homeomorphism Theorem for Polygonal Realizations |

### Weighted Cochain Norms, Cheeger Constants, and Cosystoles on Polygonal Complexes

`PaperLib.Combinatorics.PolygonalComplex.Cheeger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolygonalComplex/Cheeger.lean) · 113 public theorems · 29 definitions · 1,461 lines

Flags: 4 formalization caveats

Weighted cochain metrics and norms, local-to-global filling bounds, cocycle stability rates, $0$- and $1$-dimensional Cheeger constants, coboundary expansion constants, $1$-cosystoles, connected permutation cosystoles, universal $\mathrm{Sym}$-to-$\mathbb{F}_2$ comparisons, and concrete cohomology/cosystole witnesses on finite `TauCeti.PolygonalComplex`es.

**Main declarations**

- Probability distributions & cell symmetries: `FiniteProbDist`, `FiniteProbDist.IsPositive`, `FiniteProbDist.uniform`, `FiniteProbDist.equiv`, `FiniteProbDist.prodFin`, `IsRevSymmetric`, `guardedInf`.
- Cochain metrics, norms & subspace distances: `cochain0Dist`, `cochain0Norm`, `distToConst0`, `cochain1Dist`, `cochain1Norm`, `coboundary1Norm`, `distToCocycle`, `distToCoboundary`, `distToCoboundary_eq_sInf_gaugeAct`, `exists_isCocycle1_cochain1Dist_eq_distToCocycle`, `exists_isCoboundary1_cochain1Dist_eq_distToCoboundary`, `distToCocycle_eq_zero_iff_isCocycle1`, `distToCoboundary_eq_zero_iff_isCoboundary1`.
- Local-to-global filling bounds & cocycle stability rates: `expected_evalPath_le_coboundary1Norm`, `distToCoboundary_le_of_tree_faceFilling`, `distToCocycle_le_of_tree_faceFilling`, `IsCocycleStabilityRate`.
- Expansion constants & cosystoles: `setProbMass`, `cutBoundaryWeight`, `cheeger0`, `cheeger0Uniform`, `cheeger1`, `coboundaryCheeger1`, `cosystole1`, `cosystole1_eq_sInf_cochain1Norm`, `permConnectedCosystole1`, `permConnectedCosystole1Sym`, `sheetIndicator`, `perm_cochain1Norm_eq_avg_sheetIndicator`, `half_mul_le_permConnectedCosystole1_of_cheeger0`, `half_mul_le_permConnectedCosystole1Sym_of_cheeger0`.
- Fundamental relations & $\mathrm{Sym}$-to-$\mathbb{F}_2$ comparisons: `isCocycleStabilityRate_of_le_cheeger1`, `inv_le_cheeger1_of_isCocycleStabilityRate`, `exists_linear_isCocycleStabilityRate_iff_cheeger1_pos`, `coboundaryCheeger1_eq_cheeger1_of_forall_isCocycle1_imp_isCoboundary1`, `coboundaryCheeger1_eq_cheeger1_of_isSimplyConnected`, `cheeger1_zmod2Weight_eq_permDistErrWeight_two`, `coboundaryCheeger1_zmod2Weight_eq_permDistErrWeight_two`, `iInf_perm_coboundaryCheeger1_le_zmod2Weight`, `iInf_perm_cheeger1_le_zmod2Weight`, `cosystole1_zmod2Weight_eq_permDistErrWeight_two`, `permConnectedCosystole1_two_eq_cosystole1_zmod2Weight`, `permConnectedCosystole1Sym_le_cosystole1_zmod2Weight`.
- Concrete `[Nontrivial]` witnesses: `instFintypeDigonVertex`, `digonComplex_coboundaryCheeger1_eq`, `circleComplex_cosystole1_zmod2Weight_pos`, `circleComplex_permConnectedCosystole1_two_pos`.

**Literature-linked results**

- *theorem, close match* — Triangle inequalities, local-to-global coboundary/cocycle stability inequalities, and Cheeger lower bounds on connected permutation 1-cosystoles. (113 declarations; Gromov 2010; Linial & Meshulam 2006; Dotterrer & Kahle 2012)

**Sources**: [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic topology*; [Gromov 2010](https://doi.org/10.1007/s00039-010-0073-8), *Singularities, Expanders and Topology of Maps. Part 2: from Combinatorics to Topology Via Algebraic Isoperimetry*; [Linial & Meshulam 2006](https://doi.org/10.1007/s00493-006-0027-9), *Homological Connectivity Of Random 2-Complexes*; [Dotterrer & Kahle 2012](https://doi.org/10.1142/s1793525312500197), *Coboundary Expanders*


### Cross-Degree Permutation Cocycle Distance and Collective Cheeger Constant

`PaperLib.Combinatorics.PolygonalComplex.CheegerSym` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolygonalComplex/CheegerSym.lean) · 19 public theorems · 3 definitions · 277 lines

Flags: 1 formalization caveat

Cross-degree `Equiv.Perm.distErr` metric `cochain1DistSym` comparing permutation $1$-cochains of possibly differing degrees `Fin n` and `Fin m`, distance `distToCocycleSym` to the family of all permutation $1$-cocycles across `⨆_{m ≥ 2} Equiv.Perm (Fin m)`, and the collective $1$-dimensional permutation cocycle Cheeger constant `cheeger1Sym` (`h₁(C, Sym)`).

**Main declarations**

- `TauCeti.PolygonalComplex.cochain1DistSym`: expected `Equiv.Perm.distErr` distance between permutation $1$-cochains of degrees `n` and `m`.
- `TauCeti.PolygonalComplex.distToCocycleSym`: infimal cross-degree distance to `1`-cocycles of degree `m ≥ 2`.
- `TauCeti.PolygonalComplex.min_third_distToCocycle_le_distToCocycleSym`: quantitative non-degeneracy lower bound relating `distToCocycleSym` at degree `2` to fixed-degree `distToCocycle (permDistErrWeight 2)`.
- `TauCeti.PolygonalComplex.cheeger1Sym`: collective cocycle Cheeger constant $h_1(C, \mathrm{Sym})$ over all degrees `n ≥ 2`.
- `TauCeti.PolygonalComplex.le_cheeger1Sym_of_forall`: general criterion deriving `K ≤ cheeger1Sym` from uniform cross-degree stability bounds and a degree-`2` non-cocycle witness.

**Literature-linked results**

- *theorem, close match* — Nonnegativity, vanishes-on-cocycles properties, and collective cocycle-stability inequalities for the cross-degree permutation Cheeger constant. (19 declarations; Gromov 2010; Dotterrer & Kahle 2012)

**Sources**: [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic topology*; [Gromov 2010](https://doi.org/10.1007/s00039-010-0073-8), *Singularities, Expanders and Topology of Maps. Part 2: from Combinatorics to Topology Via Algebraic Isoperimetry*; [Dotterrer & Kahle 2012](https://doi.org/10.1142/s1793525312500197), *Coboundary Expanders*


### Non-Abelian Cochains, Spanning-Tree Trivialization, and Filling Inequalities

`PaperLib.Combinatorics.PolygonalComplex.Cochain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolygonalComplex/Cochain.lean) · 103 public theorems · 27 definitions · 947 lines

Non-abelian $0$- and $1$-cochains with coefficients in an arbitrary group $G$, gauge actions, spanning-tree trivialization, combinatorial filling inequalities for bi-invariant weights, and concrete cohomology witnesses on `TauCeti.PolygonalComplex`.

**Main declarations**

- Cochains & gauge action: `Cochain0`, `Cochain1`, `Cochain1.map`, `Cochain1.comap`, `Cochain1.gaugeAct`, `coboundary0`, `coboundary0_eq_gaugeAct_one`, `evalPath`, `coboundary1`, `IsCocycle1`, `IsCoboundary1`, `IsCocycle1.fundamentalGroupHom`.
- Spanning-tree trivialization & vanishing criterion: `treeGauge`, `gaugeAct_treeGauge_eq_one_of_mem_tree`, `exists_gaugeAct_tree_eq_one`, `cocycleOfFundamentalGroupHom`, `IsCocycle1.isCoboundary1_iff_fundamentalGroupHom_eq_one`, `isCoboundary1_iff_isCocycle1_and_forall_fundamentalGroupHom_eq_one`, `isCocycle1_iff_isCoboundary1_of_isSimplyConnected`.
- Filling inequality: `BiInvariantWeight`, `permDistErrWeight`, `zmod2Weight`, `zmod2ToPerm2MulEquiv`, `FaceFilling`, `pathHomotopic_nil_iff_exists_faceFilling`, `BiInvariantWeight.evalPath_le_sum_coboundary1`, `BiInvariantWeight.evalPath_le_length_mul`.
- Witnesses: `digonComplex_isCocycle1_iff_isCoboundary1`, `circleSignCocycle`, `isCocycle1_circleSignCocycle`, `not_isCoboundary1_circleSignCocycle`.

**Literature-linked results**

- *theorem, close match* — Bijection between gauge classes of non-abelian 1-cocycles and fundamental-group homomorphisms via spanning-tree trivialization, plus face-filling inequalities. (103 declarations; Gromov 2010; Stillwell 1993; Ballmann & Brin 1994)

**Sources**: [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic topology*; [Gromov 2010](https://doi.org/10.1007/s00039-010-0073-8), *Singularities, Expanders and Topology of Maps. Part 2: from Combinatorics to Topology Via Algebraic Isoperimetry*; [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*; [Ballmann & Brin 1994](https://doi.org/10.1007/bf01265309), *Polygonal complexes and combinatorial group theory*


### Permutation Covering Complexes and Group Presentation Complexes

`PaperLib.Combinatorics.PolygonalComplex.Cover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolygonalComplex/Cover.lean) · 60 public theorems · 35 definitions · 1,206 lines

Construction and classification of $n$-sheeted permutation covering complexes `C.permCover α hα` associated to non-abelian $1$-cocycles `α : Cochain1 C (Equiv.Perm (Fin n))`, finite-index subgroup correspondence for $\pi_1(C, v_0)$, covering composition cocycles, and $1$-vertex group presentation complexes `presentationComplex S R hR` whose $1$-cocycles and fundamental group are canonically identified with `PresentedGroup`.

**Main declarations**

- Covering complexes: `coverGraph`, `permCover`, `coverVert`, `coverDart`, `coverFace`, `permCoverVertEquiv`, `permCoverDartEquiv`, `permCoverFaceEquiv`, `liftCoverPath`, `permCoverProj`, `permCover_path_snd_and_eq_lift`, `permCoverProj_faceBoundary_homotopic_nil`, `permCoverFundamentalGroupHom`, `permCover_isPathConnected_iff`, `permCoverFundamentalGroupHom_injective`, `permCoverFundamentalGroupHom_range`, `permCoverSubgroup`, `permCoverSubgroup_index`, `isCoboundary1_comap_permCoverProj_of_le`, `forall_perm_isCoboundary1_iff_no_finiteIndex_subgroup`, `compCoverCocycle`, `isCocycle1_compCoverCocycle`, `circleSignCover_isPathConnected`.
- Presentation complexes: `presentationGraph`, `evalSignedGen`, `evalRelatorWord`, `relatorWordToFreeGroup`, `presentationComplex`, `presentationCochain1Equiv`, `presentationCocycleEquiv`, `presentationCocycleEquivPresentedGroupHom`, `presentationFundamentalGroupMulEquiv`, `isCoboundary1_presentationComplex_iff`.

**Literature-linked results**

- *theorem, close match* — Path-lifting identities, subgroup correspondence for permutation coverings, and identification of the fundamental group and 1-cocycles of a presentation complex with the presented group. (60 declarations; Stillwell 1993; Hatcher 2001; Ballmann & Brin 1994)

**Sources**: [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic topology*; [Ballmann & Brin 1994](https://doi.org/10.1007/bf01265309), *Polygonal complexes and combinatorial group theory*


### Fiberwise Simple-Connectivity Criterion for Polygonal Complexes

`PaperLib.Combinatorics.PolygonalComplex.FiberCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolygonalComplex/FiberCriterion.lean) · 32 public theorems · 7 definitions · 757 lines

Combinatorial fiberwise path-lifting, homotopy reflection, and simple-connectivity criterion for cellular $1$-skeleton maps $\pi : M^{[1]} \to B^{[1]}$ between polygonal complexes (`TauCeti.PolygonalComplex`), following Bakalov–Kirillov and Hatcher–Lochak–Schneps.

**Main declarations**

- Canonical maps and vertical-path API: `OneSkeletonMap.id`, `OneSkeletonMap.const`, `OneSkeletonMap.mapPath_cast`, `OneSkeletonMap.isVerticalPath_nil`, `OneSkeletonMap.isVerticalPath_cons`, `OneSkeletonMap.isVerticalPath_comp`, `OneSkeletonMap.isVerticalPath_reverse`, `OneSkeletonMap.pathHomotopic_of_isVerticalPath`.
- Path lifting and connectedness: `OneSkeletonMap.exists_path_lift`, `OneSkeletonMap.isPathConnected_of_fiberCriterion`.
- Lift uniqueness and homotopy reflection: `OneSkeletonMap.pathHomotopic_of_mapPath_eq`, `OneSkeletonMap.pathHomotopic_of_mapPath_homotopic`.
- Fiberwise criterion and corollaries: `OneSkeletonMap.SatisfiesFiberCriterion`, `OneSkeletonMap.satisfiesFiberCriterion_iff`, `OneSkeletonMap.isSimplyConnected_of_fiberCriterion`, `OneSkeletonMap.SatisfiesFiberCriterion.isPathConnected`, `OneSkeletonMap.SatisfiesFiberCriterion.isSimplyConnected`, `OneSkeletonMap.isRelSimplyConnected_of_fiberCriterion`, `OneSkeletonMap.satisfiesFiberCriterion_of_trivialFiber`, `OneSkeletonMap.isSimplyConnected_of_trivialFiber`, `OneSkeletonMap.mapPath_pathHomotopic`, `OneSkeletonMap.fundamentalGroupHom`, `OneSkeletonMap.bijective_fundamentalGroupHom_of_fiberCriterion`.
- Sharpness counterexamples: `pointGraph`, `pointComplex`, `isSimplyConnected_pointComplex`, `circleToDigon`, `fiberCriterion_id_circleComplex_not_isSimplyConnected`, `const_circleComplex_pointComplex_sharpness`, `circleToDigon_sharpness`.

**Literature-linked results**

- *theorem, close match* — Proof that a cellular 1-skeleton map satisfying fiberwise connectivity and face/homotopy lifting reflects simple connectivity from base polygonal complex to total complex. (32 declarations; Hatcher 2001; Stillwell 1993; Bridson & Haefliger 1999)

**Sources**: [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic topology*; [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*


### Combinatorial Homotopy, Edge-Path Groupoid, Cellular Actions, and Commuting-Generator Fibers

`PaperLib.Combinatorics.PolygonalComplex.Homotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolygonalComplex/Homotopy.lean) · 105 public theorems · 53 definitions · 1,480 lines

Flags: 1 formalization caveat

Combinatorial path homotopy for `TauCeti.PolygonalComplex`, its edge-path `CategoryTheory.Groupoid` and fundamental group, equivalence with `SimpleGraph.IsRelSimplyConnected`, cellular $1$-skeleton maps (`OneSkeletonMap`), cellular group actions (`CellularAction`) with the orbit-permutation stabilizer exact sequence and torsion-free freeness theorem, commuting-generator vertical fiber contraction, and nontrivial digon/circle witnesses.

**Main declarations**

- Homotopy: `serrePath_eq_of_darts_eq`, `dartPath`, `darts_dartPath`, `dartPath_rev`, `faceBase`, `faceBoundary`, `darts_faceBoundary`, `PathHomotopic`, `pathSetoid`, `polygonalComplexOfPaths`, `polygonalComplexOfPaths_graph`, `polygonalComplexOfPaths_face`, `polygonalComplexOfPaths_sides`, `faceBase_polygonalComplexOfPaths`, `faceBoundary_polygonalComplexOfPaths`, `polygonalComplexOfPaths_pathHomotopic_nil`.
- Groupoid: `PathGroupoid`, `PathClass`, `instGroupoidPathGroupoid`, `FundamentalGroup`, `instGroupFundamentalGroup`, `IsPathConnected`, `IsSimplyConnected`, `isSimplyConnected_iff_nonempty_and_unique_hom`, `isSimplyConnected_of_connected_basepoint`, `subsingleton_fundamentalGroup_of_isSimplyConnected`, `isSimplyConnected_iff_connected_and_forall_subsingleton_fundamentalGroup`.
- `SimpleGraph` bridge: `ofSimpleGraph`, `pathHomotopic_ofSimpleGraph_iff`, `isSimplyConnected_ofSimpleGraph_iff`.
- Cellular maps & actions: `OneSkeletonMap`, `OneSkeletonMap.mapPath`, `OneSkeletonMap.IsVerticalPath`, `Cell`, `cellVertices`, `CellularAction`, `CellularAction.orbitPermHom`, `CellularAction.exact_cellPointStabilizer_orbitPerm`, `CellularAction.finite_stabilizer_of_finite_vert_stabilizers`, `CellularAction.isCancelSMul_of_finite_vert_stabilizers`.
- Commuting generators: `CommutingLatticeAction`, `wordExponent`, `CommutingLatticeAction.wordPath`, `CommutingLatticeAction.wordPath_homotopic_nil_of_wordExponent_eq_zero`.
- Witnesses: `digonComplex`, `isSimplyConnected_digonComplex`, `circleComplex`, `isPathConnected_circleComplex`, `not_isSimplyConnected_circleComplex`.

**Literature-linked results**

- *theorem, close match* — Groupoid laws for combinatorial path homotopy, equivalence with relative graph simple connectivity, cellular stabilizer/orbit properties, and simple connectivity of digon versus circle witnesses. (105 declarations; Stillwell 1993; Hatcher 2001; Bridson & Haefliger 1999; Ballmann & Brin 1994)

**Sources**: [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic topology*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Ballmann & Brin 1994](https://doi.org/10.1007/bf01265309), *Polygonal complexes and combinatorial group theory*


### Topological CW-Complex Realization of Polygonal Complexes: Construction and Point-Set API

`PaperLib.Combinatorics.PolygonalComplex.Realization.Base` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolygonalComplex/Realization/Base.lean) · 64 public theorems · 30 definitions · 1,492 lines

This module constructs the canonical 2-dimensional CW-complex geometric realization `C.Realization` of any `TauCeti.PolygonalComplex.{0, 0, 0}` on genuine `Mathlib` and `TauCeti` topological spaces, starting from the discrete vertex space, attaching 1-disks for geometric edges to form `C.OneSkeleton`, and attaching 2-disks for faces along `C.faceBoundaryPath f` to form `C.Realization`.

**Main declarations**

- **Disk and Polar-Coordinate Helpers**: `diskOneHomeomorphI`, `diskBoundaryOneHomeomorphBool`, `diskBoundaryTwoHomeomorphCircle`, `diskTwoHomeomorphComplexClosedBall`, `diskTwoPolar`, `diskTwoRadius`, `diskTwoAngle`.
- **1-Skeleton and 2-Dimensional CW Realization**: `VertSpace`, `geomEdgeRep`, `edgeAttachingMap`, `OneSkeleton`, `oneSkeletonVert`, `oneSkeletonEdge`, `dartPathTop`, `dartPathTop_rev`, `oneSkeletonLift`, `oneSkeleton_hom_ext`, `serrePathToTopPath`, `faceBoundaryPath`, `faceBoundaryPath_homotopic_serrePathToTopPath`, `faceAttachingMap`, `Realization`, `realizationIncl`, `realizationVert`, `realizationFace`, `instT2SpaceOneSkeleton`, `instCWComplexOneSkeleton`, `instT2SpaceRealization`, `instCWComplexRealization`, `instFiniteDimensionalRealization`, `instFiniteRealization`, `instLocallyPathConnectedSpaceRealization`, `instSemilocallySimplyConnectedSpaceRealization`, `cellZeroEquivRealization`, `cellOneEquivRealization`, `cellTwoEquivRealization`, `isEmpty_cell_realization`.

**Literature-linked results**

- *theorem, close match* — Continuity, open-cell homeomorphisms, disjointness of cell interiors, and quotient-induction universal properties for 2-dimensional realizations of polygonal complexes. (64 declarations; Hatcher 2001; Bridson & Haefliger 1999)

**Sources**: [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic topology*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*


### Combinatorial Covering Maps and CW-Realization Covering Theorem

`PaperLib.Combinatorics.PolygonalComplex.Realization.Covering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolygonalComplex/Realization/Covering.lean) · 18 public theorems · 11 definitions · 1,490 lines

This module defines combinatorial covering maps `CoveringMap C' C` between polygonal complexes, constructs their topological realizations `CoveringMap.toOneSkeleton` and `CoveringMap.toRealization`, proves `CoveringMap.isCoveringMap_toRealization`, and provides surjectivity, corner-bijection, and `sideCount`-preservation APIs.

**Main declarations**

- `CoveringMap`: combinatorial covering map `C' → C` of polygonal complexes.
- `CoveringMap.toOneSkeleton`, `CoveringMap.toRealization`, `CoveringMap.isCoveringMap_toRealization`: continuous and topological covering-map lifts.
- `CoveringMap.exists_vert_of_toRealization_eq`, `CoveringMap.mapV_surjective`, `CoveringMap.mapE_surjective`, `CoveringMap.mapF_surjective`, `CoveringMap.dartCornerEquiv`, `CoveringMap.sideCount_mapE`, `CoveringMap.corner_bijective`, `CoveringMap.cornerEquiv`, `CoveringMap.ofCornerBijective`: corner, surjectivity, and side-count API.

**Literature-linked results**

- *theorem, exact match* — Unique combinatorial dart/path lifting and proof that the geometric realization of any combinatorial covering map of polygonal complexes is a topological covering map. (18 declarations; Hatcher 2001; Stillwell 1993)

**Sources**: [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic topology*; [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*


### Boundary Reparametrizations and Quotient Maps for Edge Merging

`PaperLib.Combinatorics.PolygonalComplex.Realization.EdgeMergeMaps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolygonalComplex/Realization/EdgeMergeMaps.lean) · 22 public theorems · 10 definitions · 1,045 lines

This module constructs the boundary circle reparametrizations and continuous quotient realization maps used to prove topological invariance under merging two faces across a strictly interior edge.

**Main declarations**

- `TauCeti.PolygonalComplex.mergeArc₁`, `TauCeti.PolygonalComplex.mergeArc₂`: boundary circle reparametrizations for the two merged polygons.
- `TauCeti.PolygonalComplex.mergeFacesSplitC`: piecewise-linear circle break for the merged cell.
- `TauCeti.PolygonalComplex.mergeFacesFwd`: forward map `(C.mergeFaces h).Realization → C.Realization`.
- `TauCeti.PolygonalComplex.mergeFacesBwdSkel`, `TauCeti.PolygonalComplex.mergeFacesBwdFace`: `1`-skeleton and `2`-cell lifts for the inverse realization map.

**Literature-linked results**

- *theorem, close match* — Boundary compatibility and skeleton/face commutation identities for forward and backward edge-merging realization maps. (22 declarations; Stillwell 1993; Mohar & Thomassen 2001)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*


### Face Boundary Vertex and Prefix Path Evaluation API

`PaperLib.Combinatorics.PolygonalComplex.Realization.FaceBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolygonalComplex/Realization/FaceBoundary.lean) · 7 public theorems · 0 definitions · 65 lines

Evaluation and unfolding lemmas for `TauCeti.PolygonalComplex.faceVertex`, `TauCeti.PolygonalComplex.facePrefix`, and `TauCeti.PolygonalComplex.faceBoundary`.

**Main declarations**

- `TauCeti.PolygonalComplex.faceVertex_of_lt`: evaluation of `faceVertex f k` for `k < C.sides f`.
- `TauCeti.PolygonalComplex.faceVertex_of_le`: evaluation of `faceVertex f k` for `C.sides f ≤ k`.
- `TauCeti.PolygonalComplex.faceVertex_zero`: identity `C.faceVertex f 0 = C.faceBase f`.
- `TauCeti.PolygonalComplex.faceVertex_sides`: identity `C.faceVertex f (C.sides f) = C.faceBase f`.
- `TauCeti.PolygonalComplex.facePrefix_zero`: evaluation of `facePrefix f 0`.
- `TauCeti.PolygonalComplex.facePrefix_succ`: inductive step equation for `facePrefix f (k + 1)`.
- `TauCeti.PolygonalComplex.faceBoundary_def`: definitional unfolding of `faceBoundary`.

**Literature-linked results**

- *theorem, close match* — Boundary-vertex and prefix-walk unfolding lemmas for polygonal face boundary paths. (7 declarations; Stillwell 1993; Hatcher 2001)

**Sources**: [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic topology*


### Edge-Merging Construction for Polygonal Complexes

`PaperLib.Combinatorics.PolygonalComplex.Realization.FaceMerge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolygonalComplex/Realization/FaceMerge.lean) · 7 public theorems · 3 definitions · 253 lines

This module defines the mergeability predicate `IsMergeableFacePair` for two distinct faces of a `TauCeti.PolygonalComplex.{0, 0, 0}` sharing a strictly interior edge, constructs the merged polygonal complex `mergeFaces C h`, and provides `@[simp]` evaluation lemmas for its vertices, faces, and side counts.

**Main declarations**

- `TauCeti.PolygonalComplex.IsMergeableFacePair`: specification for two distinct faces sharing a strictly interior edge.
- `TauCeti.PolygonalComplex.mergeFaces`, `TauCeti.PolygonalComplex.mergeFaces_graph_V`, `TauCeti.PolygonalComplex.mergeFaces_Face`, `TauCeti.PolygonalComplex.mergeFaces_sides_none`, `TauCeti.PolygonalComplex.mergeFaces_sides_some`: merged polygonal complex and `@[simp]` API.

**Literature-linked results**

- *theorem, close match* — Vertex, face-set, and side-count formulas for the polygonal complex obtained by merging two adjacent faces across an interior edge. (7 declarations; Stillwell 1993; Mohar & Thomassen 2001)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*


### Finite Covers of Polygonal Realizations and the Commensurability Obstruction

`PaperLib.Combinatorics.PolygonalComplex.Realization.FiniteCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolygonalComplex/Realization/FiniteCover.lean) · 6 public theorems · 2 definitions · 259 lines

This module establishes the fundamental-group finite-index theorem for topological finite covers `TauCeti.IsFiniteCover`, deduces the **topological finite-cover commensurability obstruction** (`TauCeti.not_exists_common_finiteCover_of_not_commensurable`), and shows that combinatorial covering maps with finite vertex fibers (in particular positive-degree permutation covers `C.permCover α hα`) induce topological finite covers on CW realizations.

**Main declarations**

- `TauCeti.IsFiniteCover.mapOfEq_injective_and_finiteIndex`: a finite cover `p : E → X` induces an injective finite-index homomorphism `π₁(E, e₀) →* π₁(X, x₀)`.
- `TauCeti.isAbstractlyCommensurable_of_common_finiteCover`: any two spaces admitting a common nonempty finite cover have abstractly commensurable fundamental groups.
- `TauCeti.not_exists_common_finiteCover_of_not_commensurable`: if `π₁(X₁, x₁)` and `π₁(X₂, x₂)` are not abstractly commensurable, then `X₁` and `X₂` admit no common nonempty finite cover.
- `TauCeti.PolygonalComplex.CoveringMap.fiberVertEquiv`, `TauCeti.PolygonalComplex.CoveringMap.surjective_toRealization`, `TauCeti.PolygonalComplex.CoveringMap.isFiniteCover_toRealization`: finite-fiber combinatorial covering maps induce topological `TauCeti.IsFiniteCover` maps on realizations.
- `TauCeti.PolygonalComplex.permCoverCoveringMap`, `TauCeti.PolygonalComplex.isFiniteCover_toRealization_permCover`: canonical combinatorial and topological finite covers associated to permutation `1`-cocycles `α`.

**Literature-linked results**

- *theorem, close match* — Injectivity and finite-index pi_1 image under topological finite covers, abstract commensurability necessity for common finite covers, and finite-cover realization of permutation covers. (6 declarations; Hatcher 2001; Bridson & Haefliger 1999)

**Sources**: [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic topology*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*


### Fundamental Group Isomorphism and Simple Connectivity of Polygonal Realizations

`PaperLib.Combinatorics.PolygonalComplex.Realization.FundamentalGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolygonalComplex/Realization/FundamentalGroup.lean) · 15 public theorems · 2 definitions · 996 lines

This module proves that for any path-connected polygonal complex `C`, its 1-skeleton `C.OneSkeleton` and 2-dimensional realization `C.Realization` are path-connected, establishes the universal property `exists_mapOfEq_comp_toTopFundamentalGroup` and injectivity of `toTopFundamentalGroup` via `K(π₁, 1)`, proves surjectivity via skeletal compression and spanning-tree collapse onto a wedge of circles, and deduces the canonical group isomorphism `C.FundamentalGroup v₀ ≃* FundamentalGroup C.Realization (C.realizationVert v₀)` together with `SimplyConnectedSpace C.Realization` when `C.IsSimplyConnected`.

**Main declarations**

- `oneSkeleton_mem_or_exists_edge`, `realization_mem_or_exists_face`, `pathConnectedSpace_oneSkeleton`, `pathConnectedSpace_realization`.
- `faceBoundaryPath_map_realizationIncl_homotopic_refl`, `serrePathToTopPath_map_homotopic_of_pathHomotopic`, `toTopFundamentalGroup`.
- `exists_mapOfEq_comp_toTopFundamentalGroup`, `toTopFundamentalGroup_injective`, `surjective_map_realizationIncl`, `exists_serrePathToTopPath_homotopic_of_loop`, `toTopFundamentalGroup_surjective`, `fundamentalGroupRealizationEquiv`, `simplyConnectedSpace_realization_of_isSimplyConnected`.

**Literature-linked results**

- *theorem, exact match* — Path-connectedness of polygonal realizations, isomorphism of combinatorial and topological fundamental groups, and topological simple connectivity of simply connected polygonal complexes. (15 declarations; Hatcher 2001; Stillwell 1993)

**Sources**: [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic topology*; [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*


### Disk Reparametrizations and Piecewise-Linear Circle Homeomorphisms

`PaperLib.Combinatorics.PolygonalComplex.Realization.HalfDisk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolygonalComplex/Realization/HalfDisk.lean) · 28 public theorems · 12 definitions · 644 lines

Flags: 1 formalization caveat

Helper homeomorphisms of `Circle`, `Metric.closedBall (0 : ℂ) 1`, and `TopCat.disk.{0} 2` supporting cyclic face rotations and two-cell merging along a chord:

- `rotDisk`: rotation of `TopCat.disk.{0} 2` by angle `θ`.
- `radialHomeomorph`: radial extension of any circle homeomorphism `h : Circle ≃ₜ Circle` to `TopCat.disk.{0} 2 ≃ₜ TopCat.disk.{0} 2`.
- `circleBreakEquiv`: piecewise-linear homeomorphism of `Circle` sending break parameter `u` to `v`.
- `upperFold`, `lowerFold`, `upperUnfold`, `lowerUnfold`: upper/lower half-disk shearing maps splitting the closed unit disk `Metric.closedBall (0 : ℂ) 1` along `[-1, 1]`.

**Public declarations** (extracted from source; the module docstring lists none)

`rotComplexClosedBall`, `rotDisk`, `rotDisk_boundary`, `radialHomeomorph`, `radialHomeomorph_boundary`, `radialHomeomorph_symm_boundary`, `plIntervalFun`, `plIntervalFun_le`, `plIntervalFun_ge`, `plIntervalFun_zero`, `plIntervalFun_one`, `plIntervalFun_comp`, `circleBreakEquiv`, `circleBreakEquiv_unitToCircle`, `circleBreakEquiv_symm_unitToCircle`, `normSq_le_one_of_mem_closedBall`, `mem_closedBall_of_re_im_sq_le_one`, `upperFold`, `lowerFold`, `upperUnfold`, `lowerUnfold`, `continuous_upperFold`, `continuous_lowerFold`, `continuous_upperUnfold`, `continuous_lowerUnfold`, `upperFold_im_nonneg`, `lowerFold_im_nonpos`, `upperUnfold_upperFold`, `lowerUnfold_lowerFold`, `upperFold_upperUnfold`, `lowerFold_lowerUnfold`, `upperFold_mem_sphere_of_im_nonneg`, `lowerFold_mem_sphere_of_im_nonpos`, `upperFold_diameter`, `lowerFold_diameter`, `upperUnfold_on_diameter`, `lowerUnfold_on_diameter`

**Literature-linked results**

- *theorem, close match* — Boundary equivariance of radial disk homeomorphisms and mutual-inverse identities for half-disk folding and unfolding across the real diameter. (28 declarations; Stillwell 1993; Hatcher 2001)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic topology*


### Isomorphisms and Face Rotations for Polygonal Realizations

`PaperLib.Combinatorics.PolygonalComplex.Realization.IsoRotate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolygonalComplex/Realization/IsoRotate.lean) · 11 public theorems · 12 definitions · 661 lines

This module establishes the invariance of `C.Realization` under combinatorial isomorphisms (`Iso.toRealizationHomeomorph`) and cyclic rotation of a face boundary (`rotateFace_realizationHomeomorph`).

**Main declarations**

- `TauCeti.PolygonalComplex.Iso`, `Iso.refl`, `Iso.symm`, `Iso.trans`, `Iso.toOneSkeletonHomeomorph`, `Iso.toRealizationHomeomorph`.
- `TauCeti.PolygonalComplex.rotateFace`, `TauCeti.PolygonalComplex.rotateFace_realizationHomeomorph`.

**Literature-linked results**

- *theorem, close match* — Compatibility of induced realization homeomorphisms with vertex/face inclusions and invariance of realization homeomorphism type under cyclic face rotation. (11 declarations; Stillwell 1993; Mohar & Thomassen 2001)

**Sources**: [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*


### Edge-Merging Homeomorphism Theorem for Polygonal Realizations

`PaperLib.Combinatorics.PolygonalComplex.Realization.Subdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PolygonalComplex/Realization/Subdivision.lean) · 0 public theorems · 2 definitions · 739 lines

This module establishes the topological invariance of `C.Realization` under merging two distinct faces `f₁` and `f₂` across a strictly interior shared edge (`mergeFaces_realizationHomeomorph`).

**Main declarations**

- `TauCeti.PolygonalComplex.mergeFaces_realizationHomeomorph`: homeomorphism `(C.mergeFaces h).Realization ≃ₜ C.Realization`.

**Sources**: [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic topology*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*


