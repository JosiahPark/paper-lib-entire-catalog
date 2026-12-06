# Graph Minor — PlanarAccessBond – Subdivision

Area `PaperLib.Combinatorics.GraphMinor` of DeepMind's PaperLib: 298 modules, 7,628 public theorems, 1,819 definitions. This file is part 3 of 4 (85 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `PlanarAccessBond` | 28 | Edge-Cut Submodularity, Bonds, and Finite-Boundary End Partitions |
| `PlanarAccessBound` | 9 | Three-Branch Witness Bound, Isometric Tree Betti Bound, and Master Orbit Bound |
| `PlanarAccessBranch` | 15 | Branch-Path Operations Preserving 3-Connected Subdivisions |
| `PlanarAccessCover` | 6 | Covering Vertices and Edges by Finite 3-Connected Subdivisions |
| `PlanarAccessCut` | 12 | Cycle-Space Generation, Two-Stage Uncrossing, and Vertex-Accessibility |
| `PlanarAccessDecomp` | 4 | Tutte Torso 3-Connectivity and 2-Connected to 3-Connected Reduction |
| `PlanarAccessDual` | 3 | Dual Uncrossing, Bounded Cycle-Space Generation, and Dunwoody–Hamann Planar Accessibility |
| `PlanarAccessEmbed` | 9 | Canonical Planar Rotation Map and Dual Graph for Infinite 3-Connected Planar Graphs |
| `PlanarAccessExhaust` | 19 | Finite 3-Connected Subdivision Exhaustions of Infinite 3-Connected Graphs |
| `PlanarAccessExpand` | 30 | Vertex Contraction, Expansion, and Degree-2 Suppression on Spherical Maps |
| `PlanarAccessFace` | 60 | Dual Graph, Primal Boundary, Cycle-Span Decomposition, and Dual Empty-Vertex Witness |
| `PlanarAccessMap` | 56 | Combinatorial Spherical Rotation Maps and Whitney Uniqueness |
| `PlanarAccessMenger` | 20 | Infinite Menger Lifting and Canonical Tutte Pairs |
| `PlanarAccessPeriph` | 11 | Dual Cycle Separation, Peripheral Cycles, and Whitney Uniqueness |
| `PlanarAccessReduce` | 19 | Connected-Component and Block Reductions for Planar Vertex-Accessibility |
| `PlanarAccessSubdiv` | 24 | Spherical Maps and Whitney Uniqueness for Subdivisions of 3-Connected Graphs |
| `PlanarAccessSurgery` | 31 | Combinatorial Surgery on Spherical Rotation Maps |
| `PlanarAccessTorso` | 27 | Canonical Tutte Torsos and Torso Graphs |
| `PlanarAccessTree` | 38 | Nested Cut Sets and Dunwoody Structure Trees |
| `PlanarAccessTutte` | 14 | Tutte Contractible Edges, K4 Base Map, and Cyclic Arc Splits |
| `PlanarAccessWhitney` | 1 | Whitney–Thomassen Spherical Embedding of Finite 3-Connected Wagner-Planar Graphs |
| `PlanarClosedWalk` | 36 | Closed-Walk Generation and Hamann's Planar Closed-Walk Theorem |
| `PlanarClosedWalk/Basic` | 64 | Closed Vertex-Sequence Walk Algebra and Finite-Orbit Generators |
| `PlanarClosedWalk/BlockDecomp` | 19 | Infinite Block-Cut Tree Decomposition and Reduction to 2-Connected Graphs |
| `PlanarClosedWalk/BranchLifting` | 1 | Partition-Tree Branch-Contraction Lifting for Closed Walks |
| `PlanarClosedWalk/BranchTree` | 20 | Partition Trees and Subtree Branch Contractions |
| `PlanarClosedWalk/BufferEmbed` | 6 | Finite Planar Realization of Infinite-Face Buffers |
| `PlanarClosedWalk/CanonicalMap` | 23 | Canonical Planar Rotation Scheme and Infinite Whitney Rigidity |
| `PlanarClosedWalk/ComponentContract` | 18 | Component Contraction and Finite 2-Connected Exhaustion |
| `PlanarClosedWalk/DunwoodyTree` | 3 | Dunwoody Canonical Uncrossing and Accessibility Reduction |
| `PlanarClosedWalk/EdgeInsert` | 30 | Pendant-Edge and Face-Chord Insertion on Finite Planar Maps |
| `PlanarClosedWalk/FaceBuffer` | 36 | Infinite-Face Buffer Graph and Rotation Scheme |
| `PlanarClosedWalk/FaceCut` | 4 | Face-Cut Contiguity in 3-Connected Locally Planar Maps |
| `PlanarClosedWalk/FaceMirror` | 40 | Infinite-Face Mirror Double |
| `PlanarClosedWalk/FacialGlue` | 31 | Gluing Two Finite Planar Maps Along Induced Facial Paths |
| `PlanarClosedWalk/GluePlanar` | 1 | Planarity of Glued Finite Planar Maps |
| `PlanarClosedWalk/InfiniteMap` | 6 | Infinite Locally Planar Maps and One-End Facial Generation |
| `PlanarClosedWalk/MirrorEmbed` | 3 | Local Planarity of the Mirror Double and Hamann's Theorem |
| `PlanarClosedWalk/MirrorScheme` | 13 | Alternating-Orientation Rotation Scheme on `mirrorGraph G R` |
| `PlanarClosedWalk/MirrorTree` | 20 | Finite Planar Realization of Mirror-Tree Patches |
| `PlanarClosedWalk/PlanarAccess` | 13 | Planar Accessibility for 3-Connected All-Finite-Face Maps |
| `PlanarClosedWalk/PlanarContract` | 1 | Edge Contraction in Planar Maps |
| `PlanarClosedWalk/PlanarCycles` | 31 | Facial Walks and Cycle-Space Generation in Finite Planar Maps |
| `PlanarClosedWalk/PlanarEmbed` | 13 | Finite Planar Map Surgery and Local-Planarity Criterion |
| `PlanarClosedWalk/PlanarExistence` | 2 | Existence of Genus-0 Planar Maps for Finite 3-Connected Wagner-Planar Graphs |
| `PlanarClosedWalk/PlanarFace` | 24 | Face-Corner Geometry, Chordlessness, and Tripod Helpers in 3-Connected Planar Maps |
| `PlanarClosedWalk/PlanarJordan` | 24 | Combinatorial Jordan Curve Theorem for Finite Planar Maps |
| `PlanarClosedWalk/PlanarLink` | 6 | Simple Face Cycles and the Link Cycle Lemma in Finite Planar Maps |
| `PlanarClosedWalk/PlanarOmit` | 5 | Omitted-Face Generation and Converse Wagner Planarity |
| `PlanarClosedWalk/PlanarWhitney` | 2 | Finite Whitney Uniqueness for 3-Connected Planar Maps |
| `PlanarClosedWalk/RotationMap` | 39 | Combinatorial Rotation Systems and Euler Characteristic |
| `PlanarClosedWalk/SegmentAttach` | 6 | Triangulated Rim-Segment Attachment on Finite Planar Maps |
| `PlanarClosedWalk/ThomassenMinor` | 12 | Thomassen's Contraction Lemma, $K_4$ Base Map, and Cyclic Minor Obstructions |
| `PlanarClosedWalk/TightCut` | 52 | Tight Edge Cuts and Structure Trees of Nested Cut Systems |
| `PlanarClosedWalk/TreeLifting` | 19 | Tree Decomposition Leaf-Peeling, Tight Bag Fibers, and Adhesion-Clique Torso Lifting |
| `PlanarClosedWalk/TutteDecomp` | 34 | Canonical Tutte Tree Decomposition and Reduction to 3-Connected Graphs |
| `PlanarClosedWalk/TutteSep` | 33 | Proper 2-Separations, Crossing Theory, and the Degree-2 Theorem |
| `PlanarClosedWalk/WalkAlgebra` | 37 | Bounded-Length Closed-Walk Algebra and Connected-Component Reduction |
| `PlanarCubicLine` | 6 | Connectivity, Planarity, and Topological Minors for Cubic Line Graphs |
| `PlanarFaceInsert` | 13 | Facial Cycle Lists, Link-Face Extraction, and Apex Insertion on Combinatorial Planar Maps |
| `PumpkinBlock` | 26 | Biconnected Graphs, Cut-Vertex Separations, and Block Confinement of Pumpkin Models |
| `PumpkinMinor` | 71 | Pumpkin Minors, Subgraph Models, and Star-Subtree Models |
| `PumpkinPacking` | 50 | Edge Pumpkin Packings, Hitting Sets, Duality, and Max-Degree Transfer |
| `PumpkinTreewidth` | 7 | Single-Pumpkin Treewidth Threshold (Reed–Wood Lemma 3.2) |
| `PumpkinVertexPacking` | 49 | Vertex Pumpkin Packings, Hitting Sets, Duality, and Separation Bounds |
| `RobertsonSeymour` | 18 | The Robertson–Seymour Graph Minor Well-Quasi-Ordering Theorem |
| `RootedMinor` | 38 | Vertex-Onto Contraction and Rooted Graph Minors |
| `SeparatorExpansion` | 26 | Disjoint-Union and Partition Treewidth, 2/3-Balanced Separation Triples, and Isoperimetry |
| `SeymourPathwidth` | 7 | Seymour's Conjecture on Biconnected Graphs of Large Pathwidth (Huynh–Joret–Micek–Wood) |
| `SeymourThomasDuality` | 21 | Seymour–Thomas Treewidth–Bramble Duality |
| `ShallowMinor/Brambles` | 78 | Depth-$r$ Brambles, $t$-Brambles, Tangles, and Touching-Set Distance Bounds |
| `ShallowMinor/Defs` | 110 | Shallow Graph Minors, Bounded/Polynomial Expansion, and Strong Coloring Numbers |
| `ShallowMinor/Linkedness` | 50 | Depth-$r$ $k$-Linked Sets and Well-Linked Sets |
| `ShallowMinor/StronglyOneShallow` | 65 | Strongly One-Shallow Graph Minors and Center-Switching Lift to Odd Minors |
| `SocietyLinearDecomp` | 11 | Linear Decompositions of Societies and the Depth Bound |
| `SocietyNest` | 28 | Graph Bridges, Strip Societies, Nests, and Vortex Depth |
| `SocietyTransaction` | 56 | Graph Societies, Cyclic Orderings, Transactions, and Renditions |
| `SplitSlideEscape` | 10 | Incident Split Contractions and Cycle-Chord Minor Models |
| `SubcubicSubdivisionWall` | 28 | Elementary Subcubic Wall Graphs and Treewidth Wall Forcing |
| `Subdivision/Basic` | 31 | Subdivisions and Topological Minor Basics |
| `Subdivision/Bounded` | 40 | Edge Subdivisions, Bounded Induced Subdivisions, and Small-Order Bridges |
| `Subdivision/EvenSubdivision` | 61 | Edge-Cut Even Subdivisions and Odd-Path Topological Minors |
| `Subdivision/Induced` | 101 | Induced Subdivisions, Bounded-Length, and Relative Induced Subdivisions |
| `Subdivision/Subcubic` | 11 | Subcubic Minor-Topological Equivalence and the Petersen Separation |
| `Subdivision/SubcubicOddMinor` | 13 | Subcubic Odd-Minor and Even-Subdivision Equivalence |

### Edge-Cut Submodularity, Bonds, and Finite-Boundary End Partitions

`PaperLib.Combinatorics.GraphMinor.PlanarAccessBond` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarAccessBond.lean) · 28 public theorems · 6 definitions · 803 lines

This module develops edge boundaries of vertex cuts, submodularity of edge cuts, tight connected edge-cuts (bonds), Thomassen--Woess Prop 4.1 finiteness of bounded-order bonds, inner vertex boundaries, finite-edge-boundary end partitions, and minimal end-separators.

**Main declarations**

- `SimpleGraph.paEdgeBdy`, `SimpleGraph.paEdgeBdy_submodular`: edge boundaries and submodularity of finite-boundary edge-cuts.
- `SimpleGraph.IsBond`, `SimpleGraph.finite_bonds_containing_edge`, `SimpleGraph.finite_bonds_separating_vertices`, `SimpleGraph.finite_bonds_crossing`: bonds and Thomassen--Woess Prop 4.1 finiteness theorems.
- `SimpleGraph.innerBoundary`, `SimpleGraph.endInCut`, `SimpleGraph.endSmul`, `SimpleGraph.endComponent_ne_of_endInCut`, `SimpleGraph.exists_finite_edgeBoundary_separating_ends`, `SimpleGraph.IsMinEndSeparator`, `SimpleGraph.IsMinEndSeparator.isBond`: end-side predicates, group transport of ends, and the bond property of minimal end-separating cuts.

**Literature-linked results**

- *theorem, close match* — Proves edge-cut submodularity, Thomassen-Woess finiteness of bounded-order bonds containing an edge or separating vertices, and bond properties of minimal end separators. (28 declarations; Thomassen & Woess 1993; Dunwoody 1982)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Thomassen & Woess 1993](https://doi.org/10.1006/jctb.1993.1042), *Vertex-Transitive Graphs and Accessibility*; [Dunwoody 1982](https://doi.org/10.1007/bf02579278), *Cutting up graphs*


### Three-Branch Witness Bound, Isometric Tree Betti Bound, and Master Orbit Bound

`PaperLib.Combinatorics.GraphMinor.PlanarAccessBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarAccessBound.lean) · 9 public theorems · 8 definitions · 895 lines

Flags: 1 formalization caveat

This module builds on `PaperLib.Combinatorics.GraphMinor.PlanarAccessTree` to establish:

1. The 3-branch witness counting bound on arbitrary trees (`SimpleGraph.IsTree.branch3_finite_and_ncard_le`),
2. The `ZMod 2` rank-nullity Betti bound for isometric group actions on trees, permitting edge inversions (`SimpleGraph.IsTree.card_edgeOrbits_le`), and
3. The unified master structure-tree orbit bound (`SimpleGraph.NestedCuts.card_unorientedCut_orbits_le`), which does **not** require `H` to be locally finite and therefore applies both to primal graphs and to planar duals with infinite faces.

**Main declarations**

- `SimpleGraph.branch3`, `SimpleGraph.IsTree.branch3_finite_and_ncard_le`: 3-branch witness bound.
- `SimpleGraph.edgeMulAction`, `SimpleGraph.EdgeOrbits`, `SimpleGraph.mkEdgeOrbit`, `SimpleGraph.IsTree.card_edgeOrbits_le`: `ZMod 2` Betti bound for isometric tree actions.
- `SimpleGraph.masterCutOrbitBound`, `SimpleGraph.NestedCuts.treeVertexAction`, `SimpleGraph.NestedCuts.unorientedAction`, `SimpleGraph.NestedCuts.card_unorientedCut_orbits_le`: the unified master structure-tree orbit bound.

**Literature-linked results**

- *theorem, close match* — Proves the 3-branch tree bound, the Bass-Serre / isometric tree action orbit bound, and the master orbit bound on nested cut systems. (9 declarations; Dunwoody 1985; Hamann 2018; Dicks 1980)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Dunwoody 1985](https://doi.org/10.1007/bf01388581), *The accessibility of finitely presented groups*; [Hamann 2018](https://doi.org/10.1007/s00493-017-3361-1), *Accessibility in Transitive Graphs*; [Dicks 1980](https://doi.org/10.1007/bfb0088143), *Groups acting on graphs*


### Branch-Path Operations Preserving 3-Connected Subdivisions

`PaperLib.Combinatorics.GraphMinor.PlanarAccessBranch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarAccessBranch.lean) · 15 public theorems · 3 definitions · 1,487 lines

This module defines the `SameBranchPath` relation on subdivisions of 3-connected graphs and proves that the three core augmentation operations preserve `IsSubdivThreeConn`:

1. `IsSubdivThreeConn.addEdge_of_not_sameBranchPath`: adding an edge between vertices not on a common closed branch path.
2. `subdivEdgeOneGraph`, `IsSubdivThreeConn.subdivEdgeOne`: subdividing an existing edge by a new vertex.
3. `addVertexThreeGraph`, `IsSubdivThreeConn.addVertexThree`: attaching a new degree-3 vertex to three distinct branch vertices.

**Public declarations** (extracted from source; the module docstring lists none)

`SameBranchPath`, `IsSubdivThreeConn.addEdge_of_not_sameBranchPath`, `subdivEdgeOneGraph`, `IsSubdivThreeConn.subdivEdgeOne`, `addVertexThreeGraph`, `IsSubdivThreeConn.addVertexThree`

**Literature-linked results**

- *theorem, close match* — Proves 3-connectivity preservation and topological minor / subdivision properties of edge subdivisions and degree-3 vertex additions. (15 declarations; Tutte 1961; Whitney 1932; Thomassen 1980)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Tutte 1961](https://doi.org/10.1016/s1385-7258(61)50045-5), *A theory of 3-connected graphs*; [Whitney 1932](https://doi.org/10.1090/s0002-9947-1932-1501641-2), *Non-separable and planar graphs*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90083-0), *Planarity and duality of finite and infinite graphs*


### Covering Vertices and Edges by Finite 3-Connected Subdivisions

`PaperLib.Combinatorics.GraphMinor.PlanarAccessCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarAccessCover.lean) · 6 public theorems · 0 definitions · 1,084 lines

This module builds on `PlanarAccessExhaust` to prove the finite-exhaustion theorems for infinite locally finite 3-vertex-connected graphs:

1. `exists_base_subdivThreeConn`: every infinite 3-vertex-connected graph contains a finite `IsSubdivThreeConn` subgraph (a subdivision of `K₄`).
2. `exists_subdivThreeConn_cover_vertex`: extending any finite `IsSubdivThreeConn` subgraph to cover an additional vertex `x : V`.
3. `exists_subdivThreeConn_cover_edge`: extending any finite `IsSubdivThreeConn` subgraph to include an additional `G`-edge between two of its vertices.
4. `exists_subdivThreeConn_extend`: extending any finite `IsSubdivThreeConn` subgraph of a locally finite 3-vertex-connected graph to cover any prescribed finite set `S : Finset V` and all `G`-edges incident to `S`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_base_subdivThreeConn`, `exists_subdivThreeConn_cover_vertex`, `exists_subdivThreeConn_cover_edge`, `exists_subdivThreeConn_extend`

**Literature-linked results**

- *theorem, close match* — Proves finite bounded-length facial cycle generation of the cycle space for planar graphs. (6 declarations; Hamann 2018; Thomassen 1980; Dunwoody 1985)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Hamann 2018](https://doi.org/10.1007/s00493-017-3361-1), *Accessibility in Transitive Graphs*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90083-0), *Planarity and duality of finite and infinite graphs*; [Dunwoody 1985](https://doi.org/10.1007/bf01388581), *The accessibility of finitely presented groups*


### Cycle-Space Generation, Two-Stage Uncrossing, and Vertex-Accessibility

`PaperLib.Combinatorics.GraphMinor.PlanarAccessCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarAccessCut.lean) · 12 public theorems · 4 definitions · 960 lines

This module proves that every connected, locally finite, quasi-transitive simple graph whose $\mathbb{F}_2$ cycle space is generated by closed walks of length at most $L$ is vertex-accessible (`SimpleGraph.isVertexAccessible_of_cycleSpace_generated_le`).

**Main declarations**

- `SimpleGraph.walkEdgeParity`, `SimpleGraph.sum_edgeBoundary_walkEdgeParity`, `SimpleGraph.CycleSpaceGeneratedLe`, `SimpleGraph.exists_short_closed_walk_meeting_partition`: $\mathbb{F}_2$ walk edge-parity and $L$-cycle bond connectivity.
- `SimpleGraph.ballFinset`, `SimpleGraph.emptyVertex_exists_three_branch_witness`: radius-$L$ balls and the empty-vertex 3-branch witness lemma for primal graphs.
- `SimpleGraph.finite_edgeOrbits_of_locallyFinite`, `SimpleGraph.isVertexAccessible_of_cycleSpace_generated_le`: two-stage Dunwoody uncrossing combined with `SimpleGraph.NestedCuts.card_unorientedCut_orbits_le`.

**Literature-linked results**

- *theorem, close match* — Proves cycle-bond orthogonality over F_2 and deduces finite-diameter bounds on minimal bonds when bounded-length cycles generate the cycle space. (12 declarations; Thomassen 1980; Hamann 2018; Dunwoody 1985)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90083-0), *Planarity and duality of finite and infinite graphs*; [Hamann 2018](https://doi.org/10.1007/s00493-017-3361-1), *Accessibility in Transitive Graphs*; [Dunwoody 1985](https://doi.org/10.1007/bf01388581), *The accessibility of finitely presented groups*


### Tutte Torso 3-Connectivity and 2-Connected to 3-Connected Reduction

`PaperLib.Combinatorics.GraphMinor.PlanarAccessDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarAccessDecomp.lean) · 4 public theorems · 0 definitions · 1,418 lines

This module completes the Tutte 2-separation reduction for locally finite quasi-transitive graphs:

1. Every infinite Tutte torso `B` of a locally finite 2-vertex-connected graph `G` has a 3-vertex-connected torso graph `G.torsoGraph B`.
2. Every vertex `u` belongs to only finitely many Tutte torsos, so every torso graph inherits quasi-transitivity from `G`.
3. A locally finite 2-vertex-connected quasi-transitive graph `G` is vertex-accessible whenever every 3-vertex-connected torso graph `G.torsoGraph B` is vertex-accessible.

**Main declarations**

- `SimpleGraph.IsTorso.finite_or_threeConnected`: every torso is finite or 3-vertex-connected.
- `SimpleGraph.finite_isTorso_mem`: only finitely many torsos contain a given vertex.
- `SimpleGraph.IsTorso.isQuasiTransitive_torsoGraph`: torso graphs inherit quasi-transitivity.
- `SimpleGraph.isVertexAccessible_of_forall_torso_threeConnected`: 2-connected to 3-connected reduction for vertex-accessibility.

**Literature-linked results**

- *theorem, close match* — Combines Tutte 2-separation tree decompositions with 3-connected torso cycle-space bounds to establish planar accessibility. (4 declarations; Droms, Servatius & Servatius 1995; Hamann 2018; Thomassen & Woess 1993)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Droms, Servatius & Servatius 1995](https://doi.org/10.37236/1211), *The Structure of Locally Finite Two-Connected Graphs*; [Hamann 2018](https://doi.org/10.1007/s00493-017-3361-1), *Accessibility in Transitive Graphs*; [Thomassen & Woess 1993](https://doi.org/10.1006/jctb.1993.1042), *Vertex-Transitive Graphs and Accessibility*


### Dual Uncrossing, Bounded Cycle-Space Generation, and Dunwoody–Hamann Planar Accessibility

`PaperLib.Combinatorics.GraphMinor.PlanarAccessDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarAccessDual.lean) · 3 public theorems · 2 definitions · 633 lines

This module completes the proof of the Dunwoody–Hamann vertex-accessibility theorem for locally finite, quasi-transitive, Wagner-planar graphs:

1. **Dual Dunwoody uncrossing (`exists_cycleSpaceGeneratedLe_of_threeConnected_isWagnerPlanar`)**: On the canonical dual graph `dualGraph M` of an infinite, locally finite, 3-vertex-connected, quasi-transitive Wagner-planar graph `G`, assuming for contradiction that no uniform cycle-length bound `L` generates the $\mathbb{F}_2$ cycle space of `G`, two-stage uncrossing constructs `orientPresAut M`-invariant nested families of dual bonds with arbitrarily many unoriented orbits, contradicting `NestedCuts.card_unorientedCut_orbits_le` at `masterCutOrbitBound (dualGraph M) (orientPresAut M) (incidentFacesFinset M) + 1`.
2. **3-connected accessibility (`isVertexAccessible_of_threeConnected_isWagnerPlanar`)**: Combines bounded cycle-space generation with `isVertexAccessible_of_cycleSpace_generated_le` (and handles the finite case via `isEmpty_graphEnd_of_finite`).
3. **Full reduction (`dunwoody_isVertexAccessible_of_isWagnerPlanar_proof`)**: Chains the connected-component, block, and Tutte 2-separation torso reductions to establish `G.IsVertexAccessible` for every locally finite, quasi-transitive, Wagner-planar simple graph.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_cycleSpaceGeneratedLe_of_canonicalMap`, `isVertexAccessible_of_threeConnected_isWagnerPlanar`, `dunwoody_isVertexAccessible_of_isWagnerPlanar_proof`

**Literature-linked results**

- *theorem, close match* — Establishes Dunwoody-Hamann vertex accessibility of locally finite quasi-transitive Wagner-planar graphs via planar cycle-cut duality. (3 declarations; Hamann 2018; Dunwoody 1985; Thomassen 1980)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Hamann 2018](https://doi.org/10.1007/s00493-017-3361-1), *Accessibility in Transitive Graphs*; [Dunwoody 1985](https://doi.org/10.1007/bf01388581), *The accessibility of finitely presented groups*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90083-0), *Planarity and duality of finite and infinite graphs*


### Canonical Planar Rotation Map and Dual Graph for Infinite 3-Connected Planar Graphs

`PaperLib.Combinatorics.GraphMinor.PlanarAccessEmbed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarAccessEmbed.lean) · 9 public theorems · 1 definitions · 1,413 lines

This module constructs the canonical combinatorial embedding `M : RotationMap G` of any infinite, locally finite, 3-vertex-connected Wagner-planar graph `G` as the projective limit of the unique spherical rotation maps on finite `IsSubdivThreeConn` exhaustions from `PlanarAccessCover`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsWagnerPlanar.of_le`, `IsWagnerPlanar.of_le_induce`, `RotationMap.IsSpherical.exists_submap_of_subgraphExtends`, `IsSubdivThreeConn.edge_eq_of_faceOf_eq`, `IsOrientedCover`, `exists_canonical_rotationMap`

**Literature-linked results**

- *theorem, close match* — Proves sphericality and automorphism-lifting properties of oriented map covers. (9 declarations; Whitney 1932; Thomassen 1980)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Ellis-Monaghan & Moffatt 2013](https://doi.org/10.1007/978-1-4614-6971-1), *Graphs on Surfaces*; [Whitney 1932](https://doi.org/10.1090/s0002-9947-1932-1501641-2), *Non-separable and planar graphs*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90083-0), *Planarity and duality of finite and infinite graphs*


### Finite 3-Connected Subdivision Exhaustions of Infinite 3-Connected Graphs

`PaperLib.Combinatorics.GraphMinor.PlanarAccessExhaust` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarAccessExhaust.lean) · 19 public theorems · 1 definitions · 1,496 lines

This module proves that any infinite 3-vertex-connected graph `G` admits an exhaustion by finite subgraphs `H` that are subdivisions of finite 3-connected graphs (`IsSubdivThreeConn H`):

1. `exists_subdivEdge_walk`, `exists_attachPath_of_not_sameBranchPath`, `exists_attachFanThree`: attaching internally disjoint `G`-paths and 3-fans while preserving `IsSubdivThreeConn` and subgraph containment.
2. `exists_maximal_branchPath` and `IsSubdivThreeConn.branchPath_support_eq`: maximal branch paths in `IsSubdivThreeConn` graphs, their closure under `SameBranchPath`, and uniqueness.
3. `exists_base_subdivThreeConn`, `exists_subdivThreeConn_cover_vertex`, `exists_subdivThreeConn_cover_edge`, and `exists_subdivThreeConn_extend`: constructing a base $K_4$-subdivision and extending any finite `IsSubdivThreeConn` subgraph to cover any prescribed finite set of vertices and all `G`-edges incident to them.

**Public declarations** (extracted from source; the module docstring lists none)

`SubgraphExtends`, `exists_subdivEdge_walk`, `exists_attachPath_of_not_sameBranchPath`, `exists_attachFanThree`, `exists_maximal_branchPath`, `IsSubdivThreeConn.branchPath_eq`, `exists_branch_chord`, `attach_branch_chord_splits`

**Literature-linked results**

- *theorem, close match* — Proves compact exhaustion of infinite locally finite 3-connected planar graphs by finite subdivisions of 3-connected planar graphs. (19 declarations; Thomassen 1980; Droms, Servatius & Servatius 1995; Tutte 1961)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90083-0), *Planarity and duality of finite and infinite graphs*; [Droms, Servatius & Servatius 1995](https://doi.org/10.37236/1211), *The Structure of Locally Finite Two-Connected Graphs*; [Tutte 1961](https://doi.org/10.1016/s1385-7258(61)50045-5), *A theory of 3-connected graphs*


### Vertex Contraction, Expansion, and Degree-2 Suppression on Spherical Maps

`PaperLib.Combinatorics.GraphMinor.PlanarAccessExpand` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarAccessExpand.lean) · 30 public theorems · 9 definitions · 1,468 lines

This module implements (under standard Lean axioms) vertex contraction, vertex expansion, and degree-2 vertex suppression for finite spherical rotation maps:

1. **Vertex contraction** (`contractVertex`, `contractVertexIso`, `contractVertex_isMinor`, `IsWagnerPlanar.contractVertex`): contracting an edge preserves Wagner-planarity.
2. **Vertex expansion** (`permCycleDist`, `expandGraph`, `expandVertexMap`, `RotationMap.IsSpherical.expandVertex`, `expandVertexMap_faces_spec`): splitting a vertex along two distinct darts in its cyclic rotation preserves sphericity and places the two opposite darts of the new edge on distinct faces.
3. **Degree-2 vertex suppression** (`suppressVertexMap`, `RotationMap.IsSpherical.suppressVertex`): smoothing a degree-2 vertex with non-adjacent neighbors preserves sphericity and the exact cyclic rotation order at all remaining vertices.

**Public declarations** (extracted from source; the module docstring lists none)

`contractVertex`, `contractVertexIso`, `contractVertex_isMinor`, `IsWagnerPlanar.contractVertex`, `permCycleDist`, `expandGraph`, `expandDartIncl`, `expandArcSet`, `expandVertexMap`, `RotationMap.IsSpherical.expandVertex`, `suppressDartIncl`, `suppressVertexMap`, `RotationMap.IsSpherical.suppressVertex`

**Literature-linked results**

- *theorem, close match* — Proves spherical Euler-characteristic preservation under vertex expansion and degree-2 suppression. (30 declarations; Tutte 1961; Whitney 1932)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Tutte 1961](https://doi.org/10.1016/s1385-7258(61)50045-5), *A theory of 3-connected graphs*; [Whitney 1932](https://doi.org/10.1090/s0002-9947-1932-1501641-2), *Non-separable and planar graphs*


### Dual Graph, Primal Boundary, Cycle-Span Decomposition, and Dual Empty-Vertex Witness

`PaperLib.Combinatorics.GraphMinor.PlanarAccessFace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarAccessFace.lean) · 60 public theorems · 9 definitions · 1,482 lines

Given a canonical rotation map `M : RotationMap G` on a locally finite graph `G` with no dual loops or multiple edges, this module develops:

1. The orientation-preserving automorphism subgroup `orientPresAut M ≤ (G ≃g G)`, its isometric actions on `G` and on `dualGraph M`, finiteness of vertex, face, and dual-edge orbits, and the equivariant incident-faces witness `incidentFacesFinset M`.
2. The primal edge boundary `primalBoundary M A` and its `ZMod 2` indicator `primalBoundaryVec M A`, establishing the bijection with `(dualGraph M).paEdgeBdy A`, disjoint-union additivity, the even-degree property at every vertex via `M.rot` and `M.faceOf_rot_symm`, and strong induction decomposing every finite even-degree edge set into closed walks of length at most its cardinality (`mem_inCycleSpanLe_of_even_finset`).
3. Minimality implies dual bond (`dual_isBond_of_min_not_inCycleSpanLe`), every dual bond is the edge set of a single nonempty closed walk (`dual_isBond_exists_closed_walk`), and the dual empty-vertex 3-branch witness lemma (`dual_emptyVertex_witness`) feeding directly into `SimpleGraph.NestedCuts.card_unorientedCut_orbits_le`.

**Public declarations** (extracted from source; the module docstring lists none)

`orientPresAut`, `orientPresAut_isQuasiTransitiveAction`, `dualGraph`, `dualGraph_connected`, `finite_faceOrbits`, `chooseDart`, `toDualEdgeVal`, `dualEdgeEquiv`, `finite_dualEdgeOrbits`, `incidentFacesFinset`, `primalBoundary`, `primalBoundaryVec`, `InCycleSpanLe`, `mem_inCycleSpanLe_of_even_finset`, `mem_inCycleSpanLe_of_ncard_le`, `dual_isBond_of_min_not_inCycleSpanLe`, `dual_isBond_exists_closed_walk`, `dual_emptyVertex_witness`

**Literature-linked results**

- *theorem, close match* — Proves dual connectivity, facial boundary generation of the cycle space of spherical maps, and automorphism equivariance of facial cycles. (60 declarations; Whitney 1932; Tutte 1963; Thomassen 1980)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Ellis-Monaghan & Moffatt 2013](https://doi.org/10.1007/978-1-4614-6971-1), *Graphs on Surfaces*; [Whitney 1932](https://doi.org/10.1090/s0002-9947-1932-1501641-2), *Non-separable and planar graphs*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90083-0), *Planarity and duality of finite and infinite graphs*


### Combinatorial Spherical Rotation Maps and Whitney Uniqueness

`PaperLib.Combinatorics.GraphMinor.PlanarAccessMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarAccessMap.lean) · 56 public theorems · 13 definitions · 1,337 lines

This module develops combinatorial rotation maps on simple graphs (`RotationMap G`) and proves, purely algebraically via the Euler bound (`Equiv.Perm.orbitCount_add_orbitCount_add_orbitCount_mul_le`) and $\mathbb{F}_2$ linear algebra, the core structural theorems for finite spherical maps:

- **1-vertex split (2-connected)**: every face is a simple cycle of length at least 3, and every edge lies on two distinct faces (`RotationMap.IsSpherical.not_sameCycle_facePerm_of_twoConnected`).
- **2-vertex split (3-connected)**: every face is an induced cycle with no chords, and two distinct faces share at most one edge (and share two distinct vertices iff those vertices form their unique common edge).
- **$\mathbb{F}_2$ Dual Cycle Separation**: the facial boundary operator has image equal to the $\mathbb{F}_2$ cycle space `ker ∂`.
- **Tutte's Peripheral Cycle Characterization**: in any spherical rotation map on a finite 3-connected graph, the facial cycles are precisely the peripheral (non-separating induced) cycles.
- **Whitney's Uniqueness Theorem**: any two spherical rotation maps on a finite 3-connected graph are equal up to global orientation reversal (`M₂ = M₁ ∨ M₂ = M₁.reverse`).

**Public declarations** (extracted from source; the module docstring lists none)

`paDartSymm`, `RotationMap`, `facePerm`, `reverse`, `isoDartEquiv`, `mapIso`, `Face`, `faceOf`, `inFace`, `edgeInFace`, `IsSpherical`, `IsSpherical.not_sameCycle_facePerm_of_twoConnected`, `IsSpherical.not_sameCycle_facePerm_symm_of_twoConnected`, `faceWalkAux`, `faceCycle`, `IsSpherical.isCycle_faceCycle`, `IsSpherical.two_vertex_split_of_threeConnected`, `IsSpherical.face_isInduced_of_threeConnected`, `IsSpherical.faces_inter_of_threeConnected`

**Literature-linked results**

- *theorem, close match* — Proves orbit-counting identities, facial walk periodicity, reversal invariance, and spherical Euler bounds for rotation maps. (56 declarations; Tutte 1963; Whitney 1932)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Ellis-Monaghan & Moffatt 2013](https://doi.org/10.1007/978-1-4614-6971-1), *Graphs on Surfaces*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Whitney 1932](https://doi.org/10.1090/s0002-9947-1932-1501641-2), *Non-separable and planar graphs*


### Infinite Menger Lifting and Canonical Tutte Pairs

`PaperLib.Combinatorics.GraphMinor.PlanarAccessMenger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarAccessMenger.lean) · 20 public theorems · 3 definitions · 652 lines

Infinite-graph Menger lifting (both pair form and fan form, lifted from `TauCeti`'s finite Menger theorems) together with canonical uncrossed 2-separators (Tutte pairs) and their local finiteness in locally finite 2-vertex-connected graphs.

**Main declarations**

- `SimpleGraph.Separates`, `SimpleGraph.exists_paths_of_forall_reachable_induce`, `SimpleGraph.IsVertexConnected.exists_paths`, `SimpleGraph.IsVertexConnected.exists_fan_infinite`, `SimpleGraph.finite_twoSep_separating`: infinite-graph Menger lifting and finiteness of 2-separators separating two given vertices.
- `SimpleGraph.IsTwoSep`, `SimpleGraph.IsTuttePair`, `SimpleGraph.Iso.isTuttePair_iff`, `SimpleGraph.IsTwoSep.exists_adj_in_component`, `SimpleGraph.finite_isTwoSep_mem`, `SimpleGraph.finite_isTuttePair_mem`: canonical uncrossed 2-separators (Tutte pairs) and local finiteness of 2-separators containing a given vertex.

**Literature-linked results**

- *theorem, close match* — Proves Menger 3-path connectivity equivalences and structural properties of 2-separations and Tutte pairs. (20 declarations; Tutte 1961; Göring 2000; Dirac 1966)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Tutte 1961](https://doi.org/10.1016/s1385-7258(61)50045-5), *A theory of 3-connected graphs*; [Göring 2000](https://doi.org/10.1016/s0012-365x(00)00088-1), *Short proof of Menger's Theorem*; [Dirac 1966](https://doi.org/10.1112/s0025579300004162), *Short proof of Menger's graph theorem*


### Dual Cycle Separation, Peripheral Cycles, and Whitney Uniqueness

`PaperLib.Combinatorics.GraphMinor.PlanarAccessPeriph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarAccessPeriph.lean) · 11 public theorems · 3 definitions · 1,405 lines

This module proves $\mathbb{F}_2$ Dual Cycle Separation for finite connected spherical rotation maps, Tutte's peripheral cycle characterization of facial cycles in 3-connected spherical maps, and Whitney's Uniqueness Theorem (`RotationMap.IsSpherical.eq_or_eq_reverse_of_threeConnected`).

**Public declarations** (extracted from source; the module docstring lists none)

`vertexBoundaryMap`, `faceBoundaryMap`, `IsSpherical.range_faceBoundaryMap_eq_ker_vertexBoundaryMap`, `IsSpherical.exists_faceSet_boundary_eq`, `IsPeripheralCycle`, `IsSpherical.isPeripheralCycle_faceCycle`, `IsSpherical.exists_face_eq_of_isPeripheralCycle`, `IsSpherical.eq_or_eq_reverse_of_threeConnected`

**Literature-linked results**

- *theorem, exact match* — Proves Tutte's characterization identifying facial cycles of a 3-connected spherical rotation map with peripheral cycles. (11 declarations; Tutte 1963; Whitney 1933)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Whitney 1932](https://doi.org/10.1090/s0002-9947-1932-1501641-2), *Non-separable and planar graphs*; [Whitney 1933](https://doi.org/10.2307/2371127), *2-Isomorphic Graphs*


### Connected-Component and Block Reductions for Planar Vertex-Accessibility

`PaperLib.Combinatorics.GraphMinor.PlanarAccessReduce` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarAccessReduce.lean) · 19 public theorems · 6 definitions · 1,024 lines

Under standard Lean axioms, reduction lemmas for vertex-accessibility of locally finite quasi-transitive Wagner-planar simple graphs:

1. **Isomorphism invariance** of `SimpleGraph.IsVertexAccessible` and induced-subgraph inheritance of `LocallyFinite` and `SimpleGraph.IsWagnerPlanar`.
2. **Connected-component reduction**: a locally finite quasi-transitive graph is vertex-accessible if every connected component is vertex-accessible, and each connected component inherits connectedness, local finiteness, quasi-transitivity, and Wagner-planarity.
3. **Bounded degree**: every locally finite quasi-transitive graph has uniformly bounded vertex degree.

**Main declarations**

- `SimpleGraph.Iso.isVertexAccessible_iff`
- `SimpleGraph.IsQuasiTransitive.connectedComponent_isQuasiTransitive`
- `SimpleGraph.isVertexAccessible_of_forall_connectedComponent`
- `SimpleGraph.IsQuasiTransitive.exists_degree_le`

**Literature-linked results**

- *theorem, close match* — Proves preservation of local finiteness, quasi-transitivity, Wagner planarity, and end accessibility across connected components and finite deletions. (19 declarations; Dunwoody 1985; Thomassen & Woess 1993)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Dunwoody 1982](https://doi.org/10.1007/bf02579278), *Cutting up graphs*; [Thomassen & Woess 1993](https://doi.org/10.1006/jctb.1993.1042), *Vertex-Transitive Graphs and Accessibility*; [Dunwoody 1985](https://doi.org/10.1007/bf01388581), *The accessibility of finitely presented groups*


### Spherical Maps and Whitney Uniqueness for Subdivisions of 3-Connected Graphs

`PaperLib.Combinatorics.GraphMinor.PlanarAccessSubdiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarAccessSubdiv.lean) · 24 public theorems · 4 definitions · 1,402 lines

This module develops spherical rotation maps and structural operations for finite subdivisions of simple 3-vertex-connected graphs (`IsSubdivThreeConn`):

1. **Degree-2 unsuppression** (`unsuppressVertexMap`, `isSpherical_suppressVertexMap_iff`, `RotationMap.IsSpherical.unsuppressVertex`, `suppressVertexMap_injective`, `suppressVertexMap_reverse`): inverting degree-2 suppression preserves sphericity and uniquely recovers the rotation map.
2. **Subdivisions of 3-connected graphs** (`HasDegTwo`, `IsSubdivThreeConn`, `IsSubdivThreeConn.exists_spherical_rotationMap`, `IsSubdivThreeConn.eq_or_eq_reverse`, `IsSubdivThreeConn.isVertexConnected_two`, `IsSubdivThreeConn.contractVertex_any`): existence and Whitney uniqueness up to reversal for all finite Wagner-planar 3-connected subdivisions.

**Public declarations** (extracted from source; the module docstring lists none)

`unsuppressVertexMap`, `isSpherical_suppressVertexMap_iff`, `RotationMap.IsSpherical.unsuppressVertex`, `HasDegTwo`, `IsSubdivThreeConn`, `contractVertexIsoOfIso`, `IsSubdivThreeConn.contractVertex_any`, `IsSubdivThreeConn.isVertexConnected_two`, `IsSubdivThreeConn.exists_spherical_rotationMap`, `IsSubdivThreeConn.eq_or_eq_reverse`

**Literature-linked results**

- *theorem, close match* — Proves induction and spherical-map lifting between subdivisions of 3-connected graphs and their suppressed 3-connected cores. (24 declarations; Tutte 1961; Droms, Servatius & Servatius 1995; Whitney 1932)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Tutte 1961](https://doi.org/10.1016/s1385-7258(61)50045-5), *A theory of 3-connected graphs*; [Droms, Servatius & Servatius 1995](https://doi.org/10.37236/1211), *The Structure of Locally Finite Two-Connected Graphs*; [Whitney 1932](https://doi.org/10.1090/s0002-9947-1932-1501641-2), *Non-separable and planar graphs*


### Combinatorial Surgery on Spherical Rotation Maps

`PaperLib.Combinatorics.GraphMinor.PlanarAccessSurgery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarAccessSurgery.lean) · 31 public theorems · 7 definitions · 1,308 lines

This module implements (under standard Lean axioms) combinatorial surgery operations on finite spherical rotation maps:

1. **Permutation extensions** (`extendPerm`, `orbitCount_extendPerm_compl_pair`, `card_orbits_extendPerm_isolated_pair`): extending permutations across an injection whose complement is a pair of points.
2. **Edge deletion** (`deleteEdgeMap`, `RotationMap.IsSpherical.deleteEdge`, `RotationMap.IsSpherical.exists_submap_of_le`): deleting an edge (or passing to any spanning subgraph) preserves sphericity and the cyclic rotation order at untouched vertices.
3. **Facial edge addition** (`paAddEdge`, `addFaceEdgeMap`, `RotationMap.IsSpherical.addFaceEdge`): adding a non-edge between two vertices on a common face splits that face into two, preserves sphericity, and leaves all other faces pointwise unchanged.

**Public declarations** (extracted from source; the module docstring lists none)

`extendPerm`, `deleteEdgeDartIncl`, `deleteEdgeExtRot`, `deleteEdgeMap`, `RotationMap.IsSpherical.deleteEdge`, `RotationMap.IsSpherical.exists_submap_of_le`, `paAddEdge`, `addEdgeDartIncl`, `addFaceEdgeMap`, `RotationMap.IsSpherical.addFaceEdge`

**Literature-linked results**

- *theorem, close match* — Proves preservation of sphericality and face-count transformations under non-bridge edge deletion and facial chord insertion. (31 declarations; Tutte 1963; Whitney 1932)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Whitney 1932](https://doi.org/10.1090/s0002-9947-1932-1501641-2), *Non-separable and planar graphs*


### Canonical Tutte Torsos and Torso Graphs

`PaperLib.Combinatorics.GraphMinor.PlanarAccessTorso` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarAccessTorso.lean) · 27 public theorems · 6 definitions · 918 lines

This module constructs the canonical Tutte torsos of a locally finite 2-vertex-connected graph as maximal sets unseparated by any Tutte pair, equips each torso `B` with its virtual-edge graph `G.torsoGraph B`, proves that each torso contains at least three vertices, characterizes the connected components of `G - B` by their bounding Tutte pairs, and proves that `G.torsoGraph B` is a locally finite minor of `G` (hence Wagner-planar when `G` is Wagner-planar) with exact separation equivalence to `G`.

**Main declarations**

- `SimpleGraph.sepComp`, `SimpleGraph.IsUnseparated`, `SimpleGraph.IsTorso`, `SimpleGraph.exists_isTorso_superset`, `SimpleGraph.IsTorso.exists_three`, `SimpleGraph.IsTorso.exists_tuttePair_of_notMem`: canonical Tutte torsos and characterization of components of `G - B`.
- `SimpleGraph.torsoGraph`, `SimpleGraph.Iso.torsoGraph`, `SimpleGraph.locallyFiniteTorsoGraph`, `SimpleGraph.isMinor_torsoGraph`, `SimpleGraph.IsWagnerPlanar.torsoGraph`, `SimpleGraph.torsoGraph_reachable_iff`: torso graph construction, local finiteness, minor heredity, and separation equivalence.

**Literature-linked results**

- *theorem, close match* — Proves that Tutte 2-separation torsos embed as faithful minors of G and inherit Wagner planarity and quasi-transitivity. (27 declarations; Droms, Servatius & Servatius 1995; Tutte 1961; Thomassen 1980)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Droms, Servatius & Servatius 1995](https://doi.org/10.37236/1211), *The Structure of Locally Finite Two-Connected Graphs*; [Tutte 1961](https://doi.org/10.1016/s1385-7258(61)50045-5), *A theory of 3-connected graphs*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90083-0), *Planarity and duality of finite and infinite graphs*


### Nested Cut Sets and Dunwoody Structure Trees

`PaperLib.Combinatorics.GraphMinor.PlanarAccessTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarAccessTree.lean) · 38 public theorems · 13 definitions · 877 lines

This module develops crossing cuts, Dunwoody's opposite-corner crossing inequality (`SimpleGraph.ncard_cross_opposite_corners_lt`), discrete nested cut sets (`SimpleGraph.NestedCuts`), their Dunwoody structure trees (`SimpleGraph.NestedCuts.cutTree`), the canonical bijection between tree edges and unoriented cuts (`SimpleGraph.NestedCuts.cutTreeEdgeEquiv`), and the empty-vertex minimal-cut partition theorem (`SimpleGraph.NestedCuts.emptyVertex_minimal_partition`).

**Main declarations**

- `SimpleGraph.PaCutCross`, `SimpleGraph.not_cutCrosses_inter_of_not_cross`, `SimpleGraph.cutCrosses_of_cutCrosses_inter_of_nested`, `SimpleGraph.ncard_cross_opposite_corners_lt`: crossing cuts and opposite-corner minimization.
- `SimpleGraph.NestedCuts`, `SimpleGraph.NestedCuts.UnorientedCut`, `SimpleGraph.NestedCuts.TreeVertex`, `SimpleGraph.NestedCuts.principalVertex`, `SimpleGraph.NestedCuts.edgeVertex`, `SimpleGraph.NestedCuts.cutTree`, `SimpleGraph.NestedCuts.cutTree_isTree`, `SimpleGraph.NestedCuts.cutTreeEdgeEquiv`, `SimpleGraph.NestedCuts.mem_treeSide_edgeVertex_iff`, `SimpleGraph.NestedCuts.minimalCuts`, `SimpleGraph.NestedCuts.emptyVertex_minimal_partition`: structure trees of nested cut sets.

**Literature-linked results**

- *theorem, exact match* — Proves Dunwoody's structure tree theorem establishing that cutTree is a tree whose edges correspond bijectively to unoriented cuts. (38 declarations; Dunwoody 1982; Dunwoody 1985; Dicks 1980)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Dunwoody 1982](https://doi.org/10.1007/bf02579278), *Cutting up graphs*; [Dunwoody 1985](https://doi.org/10.1007/bf01388581), *The accessibility of finitely presented groups*; [Dicks 1980](https://doi.org/10.1007/bfb0088143), *Groups acting on graphs*


### Tutte Contractible Edges, K4 Base Map, and Cyclic Arc Splits

`PaperLib.Combinatorics.GraphMinor.PlanarAccessTutte` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarAccessTutte.lean) · 14 public theorems · 6 definitions · 1,316 lines

This module supplies the combinatorial ingredients for Thomassen's inductive proof of Whitney's spherical embedding theorem:

1. **Tutte's Contractible Edge Theorem** (`exists_contractible_edge_of_threeConnected`): every finite $3$-connected graph on at least $5$ vertices has an edge whose contraction remains $3$-connected.
2. **Base Case $K_4$** (`completeGraphFin4Map`, `exists_spherical_rotationMap_of_card_four`): explicit spherical rotation map on $K_4$, verified without `native_decide`.
3. **Cyclic Arc Split Lemma** (`cyclicDist`, `exists_cyclic_arc_split`): on `Fin k` ($k \ge 2$), two covering predicates without $3$ common points and without an alternating $4$-tuple admit a clean partition into two complementary cyclic arcs.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_contractible_edge_of_threeConnected`, `k4RotFun`, `completeGraphFin4Map`, `isSpherical_completeGraphFin4Map`, `exists_spherical_rotationMap_of_card_four`, `cyclicDist`, `paRotF`

**Literature-linked results**

- *theorem, close match* — Proves Tutte's contractible-edge reduction and inductive existence of spherical rotation maps for finite 3-connected Wagner-planar graphs. (14 declarations; Tutte 1961; Tutte 1963; Thomassen 1980)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Tutte 1961](https://doi.org/10.1016/s1385-7258(61)50045-5), *A theory of 3-connected graphs*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90083-0), *Planarity and duality of finite and infinite graphs*


### Whitney–Thomassen Spherical Embedding of Finite 3-Connected Wagner-Planar Graphs

`PaperLib.Combinatorics.GraphMinor.PlanarAccessWhitney` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarAccessWhitney.lean) · 1 public theorems · 0 definitions · 1,238 lines

This module completes the (under standard Lean axioms) Thomassen induction proving that every finite $3$-vertex-connected Wagner-planar simple graph admits a spherical combinatorial rotation map (`exists_spherical_rotationMap_of_threeConnected_isWagnerPlanar`):

1. **Rim-Cycle Facial Paths & Minor Models**: around a contracted vertex $z$ of a spherical $3$-connected map, deleting $z$ from its incident faces yields internally disjoint simple paths whose half-open cyclic arcs assemble $K_5$ (from $3$ common neighbors) or $K_{3,3}$ (from an alternating $4$-tuple).
2. **Thomassen Induction** (`exists_spherical_rotationMap_of_threeConnected_isWagnerPlanar`): expand $z$ via `expandVertexMap` and restore the at most $2$ extra edges across distinct faces via `addFaceEdgeMap`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_spherical_rotationMap_of_threeConnected_isWagnerPlanar`

**Literature-linked results**

- *theorem, exact match* — Proves Whitney's theorem that every finite 3-connected spherical graph admits a unique spherical rotation map up to global orientation reversal. (1 declaration; Whitney 1932; Whitney 1933; Tutte 1963)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Whitney 1932](https://doi.org/10.1090/s0002-9947-1932-1501641-2), *Non-separable and planar graphs*; [Whitney 1933](https://doi.org/10.2307/2371127), *2-Isomorphic Graphs*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*


### Closed-Walk Generation and Hamann's Planar Closed-Walk Theorem

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk.lean) · 36 public theorems · 5 definitions · 811 lines

Flags: 4 formalization caveats

This module builds on the combinatorial homotopy algebra of closed vertex-sequence walks and invariant finite-orbit generating sets (re-exported from `PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.Basic`) to establish unconditional base cases under standard Lean axioms (finite graphs and the bi-infinite path `SimpleGraph.hasse ℤ`), integer winding-number sharpness obstructions (`SimpleGraph.cycleGraph 3` and the locally finite Wagner-planar disjoint triangle union `SimpleGraph.disjointTrianglesGraph`), and a complete proof in standard Lean axioms of Hamann's planar closed-walk generation theorem with its universe-polymorphic and automorphism-group consequences.

**Main declarations**

- `SimpleGraph.WalkStep`, `SimpleGraph.IsSeqWalk`, `SimpleGraph.IsClosedSeqWalk`, `SimpleGraph.closedSeqWalks`: vertex-sequence walks and closed walks of a simple graph.
- `SimpleGraph.rotateSeqWalk`, `SimpleGraph.sumSeqWalk`, `SimpleGraph.ClosedWalkGenerated`, `SimpleGraph.GeneratesClosedWalks`: elementary closed-walk operations and inductive generation.
- `SimpleGraph.IsInvariantWalkSet`, `SimpleGraph.HasFiniteWalkOrbits`, `SimpleGraph.HasFiniteOrbitClosedWalkGenerator`, `SimpleGraph.hasFiniteOrbitClosedWalkGenerator_iff_exists_invariant`: finite-orbit closed-walk generating sets under group actions.
- `SimpleGraph.generatesClosedWalks_length_le_of_finite`, `SimpleGraph.hasFiniteOrbitClosedWalkGenerator_of_finite`, `SimpleGraph.generatesClosedWalks_singletons_hasse_int`, `SimpleGraph.hasFiniteOrbitClosedWalkGenerator_hasse_int`: base cases in Lean with standard axioms.
- `SimpleGraph.c3StepWind`, `SimpleGraph.c3ChainWind`, `SimpleGraph.c3CyclicWind`, `SimpleGraph.c3CyclicWind_eq_zero_of_closedWalkGenerated`, `SimpleGraph.not_closedWalkGenerated_cycleGraph_three`, `SimpleGraph.not_generatesClosedWalks_cycleGraph_three`, `SimpleGraph.disjointTrianglesGraph`, `SimpleGraph.isWagnerPlanar_disjointTrianglesGraph`, `SimpleGraph.compCyclicWind`, `SimpleGraph.not_hasFiniteOrbitClosedWalkGenerator_disjointTriangles`: winding-number obstructions and quasi-transitivity sharpness.
- `SimpleGraph.hamann_hasFiniteOrbitClosedWalkGenerator_of_isWagnerPlanar`: Hamann's planar closed-walk finite-orbit generation theorem (Hamann 2018).
- `SimpleGraph.hasFiniteOrbitClosedWalkGenerator_of_isWagnerPlanar_general`, `SimpleGraph.hasFiniteOrbitClosedWalkGenerator_aut_of_isWagnerPlanar`: universe-polymorphic and automorphism-group corollaries.

**Literature-linked results**

- *theorem, close match* — Proves base cases, tree/ray vanishing, and hypothesis-sharpness counterexamples for bounded-length closed-walk generation on planar graphs. (36 declarations; Hamann 2018; Dunwoody 1985; Thomassen & Woess 1993)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Hamann 2018](https://doi.org/10.1007/s00493-017-3361-1), *Accessibility in Transitive Graphs*; [Dunwoody 1985](https://doi.org/10.1007/bf01388581), *The accessibility of finitely presented groups*; [Thomassen & Woess 1993](https://doi.org/10.1006/jctb.1993.1042), *Vertex-Transitive Graphs and Accessibility*


### Closed Vertex-Sequence Walk Algebra and Finite-Orbit Generators

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/Basic.lean) · 64 public theorems · 11 definitions · 646 lines

Flags: 2 formalization caveats

This module formalizes the combinatorial homotopy algebra of closed vertex-sequence walks in simple graphs (closed under cyclic rotations, reflections, adding/deleting repetitions and spurs, and based walk sums), together with group-invariant walk sets, finite walk orbits, and finite-orbit closed-walk generating sets.

**Main declarations**

- `SimpleGraph.WalkStep`, `SimpleGraph.IsSeqWalk`, `SimpleGraph.IsClosedSeqWalk`, `SimpleGraph.closedSeqWalks`: vertex-sequence walks and closed walks of a simple graph, including support embedding `SimpleGraph.Walk.isClosedSeqWalk_support` and graph-isomorphism / isometric-action invariance.
- `SimpleGraph.rotateSeqWalk`, `SimpleGraph.sumSeqWalk`, `SimpleGraph.ClosedWalkGenerated`, `SimpleGraph.GeneratesClosedWalks`: elementary closed-walk operations and inductive generation, with closure properties under rotation, cyclic swap, reflection, repetitions, spurs, based walk sums, subgraph inclusion, transitivity, and isometric group actions.
- `SimpleGraph.IsInvariantWalkSet`, `SimpleGraph.HasFiniteWalkOrbits`, `SimpleGraph.HasFiniteOrbitClosedWalkGenerator`, `SimpleGraph.hasFiniteOrbitClosedWalkGenerator_iff_exists_invariant`, `SimpleGraph.isInvariantWalkSet_singletons_perm_fin2`, `SimpleGraph.not_isInvariantWalkSet_singleton_perm_fin2`, `SimpleGraph.hasFiniteWalkOrbits_singletons_perm_fin2`, `SimpleGraph.not_hasFiniteWalkOrbits_univ_perm_fin2`: finite-orbit closed-walk generating sets under group actions and (under standard Lean axioms) separation witnesses.

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Diestel 2005](https://doi.org/10.1017/s0963548304006686), *The Cycle Space of an Infinite Graph*; [Thomassen & Woess 1993](https://doi.org/10.1006/jctb.1993.1042), *Vertex-Transitive Graphs and Accessibility*


### Infinite Block-Cut Tree Decomposition and Reduction to 2-Connected Graphs

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.BlockDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/BlockDecomp.lean) · 19 public theorems · 3 definitions · 605 lines

This module extends the block-cut tree decomposition to arbitrary (possibly infinite) connected simple graphs via Zorn's lemma, proves that `G.blockCutGraph` with carrier bags `G.blockCutBag` forms an `Aut(G)`-canonical, adhesion-`≤ 1`, tight-edge-separation tree decomposition whose adhesion torsos are the induced subgraphs on individual blocks and cut vertices, and derives the reduction under standard Lean axioms of `HasBoundedClosedWalkGenerator` from general locally finite, quasi-transitive, Wagner-planar graphs (optionally with at most one end) to 2-vertex-connected ones.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_isBlock_superset_infinite`, `exists_isBlock_mem_infinite`, `Adj.exists_isBlock_superset_pair_infinite`, `IsCutVertex.exists_isBlock_ne_infinite`, `Iso.isCutVertex`, `Iso.induceImage`, `Iso.isBlock_image`, `blockCutBag`, `blockCutMulAction`, `blockCutGraph_isTree_infinite`, `isTreeDecomposition_blockCutGraph`, `isCanonicalTreeDecomposition_blockCutGraph`, `hasAdhesionLe_one_blockCutGraph`, `hasTightEdgeSeparations_blockCutGraph`, `adhesionSupergraph_blockCutGraph_eq`, `adhesionTorso_blockCutGraph_eq`, `connected_induce_connectedComponent`, `HasAtMostOneEnd.induce_connectedComponent`, `hasBoundedClosedWalkGenerator_of_forall_twoConnected`, `hasBoundedClosedWalkGenerator_of_forall_twoConnected_oneEnd`

**Sources**: [Tutte 1966](https://doi.org/10.3138/9781487584863), *Connectivity in Graphs*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90083-0), *Planarity and duality of finite and infinite graphs*; [Thomassen & Woess 1993](https://doi.org/10.1006/jctb.1993.1042), *Vertex-Transitive Graphs and Accessibility*


### Partition-Tree Branch-Contraction Lifting for Closed Walks

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.BranchLifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/BranchLifting.lean) · 1 public theorems · 6 definitions · 1,359 lines

This module proves the uniform branch-contraction lifting theorem `IsCanonicalPartitionTree.hasBoundedClosedWalkGenerator`: if `(T, R)` is an `Aut(H)`-canonical partition tree of a locally finite, quasi-transitive graph `H`, and every single-node branch contraction `branchContract H T R t` has a bounded-length closed-walk generator, then `H` itself has a bounded-length closed-walk generator.

**Public declarations** (extracted from source; the module docstring lists none)

`IsCanonicalPartitionTree.hasBoundedClosedWalkGenerator`

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Dunwoody 1985](https://doi.org/10.1007/bf01388581), *The accessibility of finitely presented groups*; [Thomassen & Woess 1993](https://doi.org/10.1006/jctb.1993.1042), *Vertex-Transitive Graphs and Accessibility*; [Hamann 2018](https://doi.org/10.37236/7888), *Planar Transitive Graphs*


### Partition Trees and Subtree Branch Contractions

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.BranchTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/BranchTree.lean) · 20 public theorems · 11 definitions · 796 lines

This module develops the structural theory of canonical partition trees `(T, R)` of locally finite, quasi-transitive graphs `H`:

1. **Partition trees and branch sides**: `branchSide`, `cutEdges`, `IsPartitionTree`, `IsCanonicalPartitionTree`, and finiteness of `Aut(H)`-orbits on directed tree edges (`finite_directedEdge_orbits`) and tree vertices (`finite_tree_orbits`).
2. **Subtree branch contractions**: `SubtreeVertex`, `subtreeBranch`, `subtreeContract`, `branchContract`, exact contraction minor status (`isMinor_subtreeContract`, `isMinor_branchContract`), local finiteness (`locallyFiniteSubtreeContract`), quasi-transitivity at single nodes (`isQuasiTransitive_branchContract`), isomorphism along `Aut(H)` (`branchContractIso`), and uniform cut-boundary diameter bounds (`exists_cut_diam_bound`).

**Public declarations** (extracted from source; the module docstring lists none)

`branchSide`, `cutEdges`, `IsPartitionTree`, `IsCanonicalPartitionTree`, `IsPartitionTree.exists_unique_part`, `IsPartitionTree.disjoint_branchSide`, `IsPartitionTree.branchSide_union_eq_univ`, `IsPartitionTree.finite_separating_edges`, `IsCanonicalPartitionTree.finite_directedEdge_orbits`, `IsCanonicalPartitionTree.finite_tree_orbits`, `SubtreeVertex`, `subtreeBranch`, `subtreeContract`, `branchContract`, `IsPartitionTree.subtreeBranch_partition`, `IsPartitionTree.isMinor_subtreeContract`, `IsPartitionTree.isMinor_branchContract`, `IsPartitionTree.locallyFiniteSubtreeContract`, `branchStabilizerAction`, `IsCanonicalPartitionTree.isQuasiTransitive_branchContract`, `IsCanonicalPartitionTree.branchContractIso`, `IsCanonicalPartitionTree.exists_cut_diam_bound`

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Tutte 1966](https://doi.org/10.3138/9781487584863), *Connectivity in Graphs*; [Dunwoody 1982](https://doi.org/10.1007/bf02579278), *Cutting up graphs*; [Thomassen & Woess 1993](https://doi.org/10.1006/jctb.1993.1042), *Vertex-Transitive Graphs and Accessibility*; [Hamann 2018](https://doi.org/10.1007/s00493-017-3361-1), *Accessibility in Transitive Graphs*


### Finite Planar Realization of Infinite-Face Buffers

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.BufferEmbed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/BufferEmbed.lean) · 6 public theorems · 4 definitions · 722 lines

This module constructs finite genus-0 planar maps realizing arbitrary finite portions of the buffered graph `(bufGraph G R, bufRotScheme R)` around any finite collection of pairwise distinct infinite faces.

**Main declarations**

- `SimpleGraph.segDart`, `SimpleGraph.RimSet`, `SimpleGraph.RimInt`, `SimpleGraph.BufDom`: finite buffered domains determined by a vertex subset `B` and a list of infinite-face segments.
- `SimpleGraph.exists_finite_planar_buffer`: given a locally finite 3-connected graph `G` with locally planar rotation scheme `R`, a finite vertex set `S_V`, and pairwise face-disjoint segments `segs`, produces a finite genus-0 planar map `(U, M, RM)` realizing `BufDom B segs` with exact adjacency, exact facial rim paths ready for `FacialGlue.glueRot`, and exact full neighborhoods and rotations at all interior vertices.

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Hamann 2018](https://doi.org/10.37236/7888), *Planar Transitive Graphs*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90083-0), *Planarity and duality of finite and infinite graphs*


### Canonical Planar Rotation Scheme and Infinite Whitney Rigidity

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.CanonicalMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/CanonicalMap.lean) · 23 public theorems · 3 definitions · 1,436 lines

This module extends finite 3-connected planarity (`PlanarExistence.lean`), planar edge contraction (`PlanarContract.lean`), and finite Whitney uniqueness (`PlanarWhitney.lean`) to arbitrary (possibly infinite) locally finite, 3-vertex-connected, Wagner-planar graphs:

1. **Finite planar quotient contraction (`exists_isPlanarMap_contractPartition`)**: iterating `exists_isPlanarMap_contractEdge` contracts connected fibers while preserving cyclic rotations on vertices whose closed neighborhoods have singleton fibers.
2. **Canonical local planar scheme (`IsLocalPlanarScheme`)**: existence, infinite Whitney uniqueness (`IsLocalPlanarScheme.eq_or_eq_rev`), and automorphism rigidity.
3. **Orientation-preserving subgroup (`orientPresSubgroup`)**: index `≤ 2`, free action on darts, finite dart orbits under quasi-transitivity, uniform finite-face length bound, and face simplicity (simple cycles for finite faces, vertex-simple double rays for infinite faces).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_isPlanarMap_contractPartition`, `exists_isPlanarMap_componentContract_refine`, `IsLocalPlanarScheme`, `closedNbhd`, `exists_isLocalPlanarScheme_of_threeConnected_isWagnerPlanar`, `IsLocalPlanarScheme.eq_or_eq_rev`, `IsLocalPlanarScheme.mapRotationScheme_eq_or_rev`, `orientPresSubgroup`, `orientPresSubgroup_eq_one_of_fix_dart`, `IsLocalPlanarScheme.isQuasiTransitiveAction_orientPres`, `IsLocalPlanarScheme.finite_dart_orbits_orientPres`, `IsLocalPlanarScheme.exists_faceLen_bound`, `IsLocalPlanarScheme.faceWalk_nodup_and_three_le`, `IsLocalPlanarScheme.facePerm_zpow_fst_injective`

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90083-0), *Planarity and duality of finite and infinite graphs*; [Whitney 1932](https://doi.org/10.2307/2371086), *Congruent Graphs and the Connectivity of Graphs*; [Whitney 1933](https://doi.org/10.2307/2371127), *2-Isomorphic Graphs*


### Component Contraction and Finite 2-Connected Exhaustion

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.ComponentContract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/ComponentContract.lean) · 18 public theorems · 4 definitions · 992 lines

This module provides the finite-approximation machinery for locally finite 3-connected graphs:

1. **Component contraction (`componentContract`)**: contracting each connected component of `G - B` to a single vertex yields a finite 3-vertex-connected minor of `G` whenever `B` is finite, `4 ≤ B.encard`, and `G[B]` is 2-vertex-connected.
2. **2-connected finite exhaustion (`exists_finite_twoConnected_superset`)**: by iterative ear addition, every finite vertex subset in a 3-vertex-connected graph extends to a finite 2-vertex-connected subset of cardinality `≥ 4`.

**Public declarations** (extracted from source; the module docstring lists none)

`CompContractV`, `compBranch`, `compProj`, `componentContract`, `isMinor_componentContract`, `finite_compContractV`, `isVertexConnected_three_componentContract`, `exists_finite_twoConnected_superset`

**Sources**: [Tutte 1966](https://doi.org/10.3138/9781487584863), *Connectivity in Graphs*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90083-0), *Planarity and duality of finite and infinite graphs*; [Tutte 1961](https://doi.org/10.1016/s1385-7258(61)50045-5), *A theory of 3-connected graphs*


### Dunwoody Canonical Uncrossing and Accessibility Reduction

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.DunwoodyTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/DunwoodyTree.lean) · 3 public theorems · 1 definitions · 994 lines

Building on `TightCut.lean`, this module proves Dunwoody's canonical uncrossing extension at a multi-ended bag of a nested tight-cut structure tree (`exists_larger_cutSystem_of_not_oneEnd`) and deduces the accessibility reduction (`hasBoundedClosedWalkGenerator_of_nestedCut_orbit_bound`): any connected, locally finite, quasi-transitive, Wagner-planar graph with a uniform upper bound on `(cutOrbits G ℰ).ncard` across all nested tight-cut systems `IsCutSystem G ℰ` has a bounded-length closed-walk generator.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_larger_cutSystem_of_not_oneEnd`, `hasBoundedClosedWalkGenerator_of_nestedCut_orbit_bound`

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Dunwoody 1982](https://doi.org/10.1007/bf02579278), *Cutting up graphs*; [Dunwoody 1985](https://doi.org/10.1007/bf01388581), *The accessibility of finitely presented groups*; [Thomassen & Woess 1993](https://doi.org/10.1006/jctb.1993.1042), *Vertex-Transitive Graphs and Accessibility*


### Pendant-Edge and Face-Chord Insertion on Finite Planar Maps

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.EdgeInsert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/EdgeInsert.lean) · 30 public theorems · 8 definitions · 813 lines

This module implements explicit genus-0 planar map surgery for adding a single edge to a finite planar map:

- `SimpleGraph.addEdgeGraph`: adds the edge `s(u, v)` to `M`.
- `SimpleGraph.addPendantRot` and `SimpleGraph.addPendantRot_isPlanarMap`: attaches a pendant edge to an isolated vertex `v` inside a chosen face corner immediately after `d_in`, preserving `IsPlanarMap` with exact `rot` and `facePerm` formulas.
- `SimpleGraph.addFaceChordRot` and `SimpleGraph.addFaceChordRot_isPlanarMap`: inserts a chord connecting two distinct corners on the same face of `(M, R)`, preserving `IsPlanarMap` with exact `rot` and `facePerm` formulas.

**Public declarations** (extracted from source; the module docstring lists none)

`addEdgeGraph`, `addEdgeDartLift`, `addEdgeNewDart`, `addEdgeDartSplit`, `spliceOnePerm`, `addPendantRot`, `addPendantRot_isPlanarMap`, `spliceTwoPerm`, `addFaceChordRot`, `addFaceChordRot_isPlanarMap`

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Stahl 1978](https://doi.org/10.1002/jgt.3190020106), *Generalized Embedding Schemes*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*


### Infinite-Face Buffer Graph and Rotation Scheme

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.FaceBuffer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/FaceBuffer.lean) · 36 public theorems · 14 definitions · 979 lines

Given a graph `G` with rotation scheme `R`, this module inserts a vertex-disjoint bi-infinite rim buffer along every infinite face of `(G, R)`. The resulting graph `bufGraph G R` on `BufV G R := V ⊕ InfDart R` equipped with `bufRotScheme R` has the following key properties:

- Every original finite face of `(G, R)` is preserved verbatim, while every infinite-face edge and corner is triangulated against the new rim vertices.
- The only remaining infinite faces of `(bufGraph G R, bufRotScheme R)` are the pairwise vertex-disjoint bi-infinite outer rims (one per infinite face of `(G, R)`).
- `bufRetract : BufV G R → V` preserves `WalkStep` and has section `Sum.inl`.
- When `G` is locally finite, 3-connected, and `R` is locally planar, `bufGraph G R` is locally finite and 3-connected, and every orientation-preserving automorphism of `(G, R)` lifts to an automorphism of `bufGraph G R`.

**Main declarations**

- `SimpleGraph.InfDart`, `SimpleGraph.infFacePerm`, `SimpleGraph.InfFace`: infinite-face darts, their facial successor permutation, and the set of infinite faces.
- `SimpleGraph.BufV`, `SimpleGraph.bufGraph`, `SimpleGraph.bufRetract`: the buffered graph and its walk-step-preserving retraction to `G`.
- `SimpleGraph.bufGraphLocallyFinite`, `SimpleGraph.bufGraph_isVertexConnected_three`: local finiteness and 3-connectivity of `bufGraph G R`.
- `SimpleGraph.bufRotScheme`: exact rotation scheme on `bufGraph G R`, with explicit `rot` and `facePerm` evaluation lemmas.
- `SimpleGraph.bufIsoOfOrientPres`, `SimpleGraph.infFaceEquivOfOrientPres`: lifts of `orientPresSubgroup R` to `bufGraph G R` and `InfFace G R`.

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Hamann 2018](https://doi.org/10.37236/7888), *Planar Transitive Graphs*; [Bruhn 2004](https://doi.org/10.1016/j.jctb.2004.03.005), *The cycle space of a 3-connected locally finite graph is generated by its finite and infinite peripheral circuits*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90083-0), *Planarity and duality of finite and infinite graphs*


### Face-Cut Contiguity in 3-Connected Locally Planar Maps

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.FaceCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/FaceCut.lean) · 4 public theorems · 0 definitions · 549 lines

This module proves that in a 3-connected, locally finite graph `G` equipped with a locally planar rotation scheme `R`, no tight edge cut `A` can alternate four times along a finite facial cycle `R.faceWalk d₀` (`face_cut_no_alternating_four`). Consequently, every finite face crossed by a tight cut `A` has at most one exit dart (`face_cut_unique_exit`) and a unique re-entry dart (`face_cut_existsUnique_reentry`).

**Public declarations** (extracted from source; the module docstring lists none)

`face_cut_no_alternating_four`, `face_cut_unique_exit`, `face_cut_existsUnique_reentry`

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bruhn & Diestel 2006](https://doi.org/10.1017/s0963548305007261), *Duality in Infinite Graphs*; [Dunwoody 1982](https://doi.org/10.1007/bf02579278), *Cutting up graphs*; [Hamann 2018](https://doi.org/10.37236/7888), *Planar Transitive Graphs*


### Infinite-Face Mirror Double

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.FaceMirror` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/FaceMirror.lean) · 40 public theorems · 18 definitions · 801 lines

Given a locally finite 3-connected graph `G` with locally planar rotation scheme `R`, this module constructs the universal face-mirror graph `mirrorGraph G R` obtained by gluing copies of `bufGraph G R` indexed by reduced words `RedWord (InfFace G R)` along their infinite-face rims.

**Main declarations**

- `SimpleGraph.RedWord`, `SimpleGraph.EvenWord`, `SimpleGraph.stepLeft`, `SimpleGraph.stepRight`: reduced words over an alphabet with left/right Coxeter involutions and parity tracking.
- `SimpleGraph.MirrorV`, `SimpleGraph.mirrorGraph`, `SimpleGraph.sheetMk`: the face-mirror graph and canonical sheet embeddings.
- `SimpleGraph.mirrorRetract`, `SimpleGraph.mirrorRetract_walkStep`: walk-step-preserving retraction back to `G`.
- `SimpleGraph.mirrorGraphLocallyFinite`, `SimpleGraph.mirrorGraph_isVertexConnected_three`, `SimpleGraph.mirrorGraph_isQuasiTransitive`: structural properties of `mirrorGraph G R`.

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Hamann 2018](https://doi.org/10.37236/7888), *Planar Transitive Graphs*; [Droms 2006](https://doi.org/10.1515/jgt.2006.032), *Infinite-ended groups with planar Cayley graphs*


### Gluing Two Finite Planar Maps Along Induced Facial Paths

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.FacialGlue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/FacialGlue.lean) · 31 public theorems · 13 definitions · 1,260 lines

Flags: 1 formalization caveat

Given two finite genus-0 planar maps `(M₁, R₁)` and `(M₂, R₂)` and two induced facial paths `p₁ : Fin (m + 1) → U₁` (traversed forward by `R₁.facePerm`) and `p₂ : Fin (m + 1) → U₂` (traversed backward by `R₂.facePerm`) with `m ≥ 1`, this module constructs the glued graph `glueGraph M₁ M₂ p₁ p₂` on `GlueV U₁ p₂ := U₁ ⊕ {u : U₂ // u ∉ Set.range p₂}` and its genus-0 planar rotation scheme `glueRot`.

**Main declarations**

- `SimpleGraph.GlueV`, `SimpleGraph.glueInl`, `SimpleGraph.glueInr`, `SimpleGraph.glueGraph`: vertex type, canonical embeddings, and glued simple graph.
- `SimpleGraph.glueRot` and `SimpleGraph.glueRot_isPlanarMap`: genus-0 planar rotation scheme on `glueGraph`.
- `SimpleGraph.glueRot_rot_inl_of_notMem`, `SimpleGraph.glueRot_rot_inr_of_notMem`, `SimpleGraph.glueRot_rot_path_interior_*`: exact rotation formulas at non-path and interior path vertices.
- `SimpleGraph.glueRot_facePerm_inl_of_snd_notMem`, `SimpleGraph.glueRot_facePerm_inr_of_snd_notMem`: exact preservation of `facePerm` on all darts whose head lies outside the glued path.

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Stahl 1978](https://doi.org/10.1002/jgt.3190020106), *Generalized Embedding Schemes*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*


### Planarity of Glued Finite Planar Maps

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.GluePlanar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/GluePlanar.lean) · 1 public theorems · 0 definitions · 652 lines

Proves `SimpleGraph.glueRot_isPlanarMap`: gluing two finite genus-0 planar maps along induced facial paths of length `m ≥ 1` yields a finite genus-0 planar map.

**Public declarations** (extracted from source; the module docstring lists none)

`glueRot_isPlanarMap`

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Giblin 2010](https://doi.org/10.1017/cbo9780511779534), *Graphs, Surfaces and Homology*; [Stahl 1978](https://doi.org/10.1002/jgt.3190020106), *Generalized Embedding Schemes*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*


### Infinite Locally Planar Maps and One-End Facial Generation

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.InfiniteMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/InfiniteMap.lean) · 6 public theorems · 0 definitions · 1,333 lines

This module develops infinite Jordan side colorings and finite-side facial generation for 3-connected locally finite locally planar graphs, concluding bounded-length closed-walk generation for all locally finite, quasi-transitive, Wagner-planar graphs with at most one end.

**Main Results**

- `SimpleGraph.exists_finite_connected_superset`: enclosing any finite nonempty set in a finite connected set.
- `SimpleGraph.IsCycleSide.unique_of_connected`: uniqueness of Jordan side colorings on connected graphs.
- `SimpleGraph.IsLocalPlanarScheme.exists_cycle_side`: canonical Jordan side coloring for every simple cycle in a 3-connected locally finite locally planar graph, coherently agreeing with every finite 2-connected component contraction.
- `SimpleGraph.IsLocalPlanarScheme.closedWalkGenerated_of_one_finite_side`: if one Jordan side of a simple cycle `L` is finite, then `L` is generated by genuine finite faces of `(G, R)` and singletons.
- `SimpleGraph.hasBoundedClosedWalkGenerator_of_threeConnected_oneEnd` and `SimpleGraph.hasBoundedClosedWalkGenerator_of_isWagnerPlanar_oneEnd`: bounded-length closed-walk generation for all locally finite, quasi-transitive, Wagner-planar graphs with at most one end.

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90083-0), *Planarity and duality of finite and infinite graphs*; [Bruhn 2004](https://doi.org/10.1016/j.jctb.2004.03.005), *The cycle space of a 3-connected locally finite graph is generated by its finite and infinite peripheral circuits*; [Diestel 2005](https://doi.org/10.1017/s0963548304006686), *The Cycle Space of an Infinite Graph*


### Local Planarity of the Mirror Double and Hamann's Theorem

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.MirrorEmbed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/MirrorEmbed.lean) · 3 public theorems · 1 definitions · 369 lines

This module completes the proof of Hamann's planar closed-walk generation theorem:

1. `SimpleGraph.mirrorGraph_isLocalPlanarScheme_and_isWagnerPlanar`: assembles the finite mirror-tree planar realizations from `MirrorTree` and `BufferEmbed` into the master local planarity criterion `PlanarEmbed.isLocalPlanarScheme_and_isWagnerPlanar_of_finite_embed` to establish that `(mirrorGraph G R, mirrorRotScheme R)` is locally planar and Wagner-planar.
2. `SimpleGraph.hasBoundedClosedWalkGenerator_of_threeConnected_isWagnerPlanar`: applies the all-finite-faces theorem `PlanarAccess.hasBoundedClosedWalkGenerator_of_allFiniteFaces` to `mirrorGraph G R` and retracts the bounded closed-walk generator back to `G` along `mirrorRetract G R`.
3. `SimpleGraph.hamann_hasFiniteOrbitClosedWalkGenerator_of_isWagnerPlanar_proved`: combines Tutte's 3-connected reduction (`TutteDecomp.hasBoundedClosedWalkGenerator_of_forall_threeConnected`) with `WalkAlgebra.hasFiniteOrbitClosedWalkGenerator_of_bounded` to prove Hamann's theorem in full generality.

**Public declarations** (extracted from source; the module docstring lists none)

`mirrorGraph_isLocalPlanarScheme_and_isWagnerPlanar`, `hasBoundedClosedWalkGenerator_of_threeConnected_isWagnerPlanar`, `hamann_hasFiniteOrbitClosedWalkGenerator_of_isWagnerPlanar_proved`

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Hamann 2018](https://doi.org/10.37236/7888), *Planar Transitive Graphs*; [Hamann 2018](https://doi.org/10.1007/s00493-017-3361-1), *Accessibility in Transitive Graphs*; [Thomassen & Woess 1993](https://doi.org/10.1006/jctb.1993.1042), *Vertex-Transitive Graphs and Accessibility*


### Alternating-Orientation Rotation Scheme on `mirrorGraph G R`

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.MirrorScheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/MirrorScheme.lean) · 13 public theorems · 5 definitions · 856 lines

Constructs the alternating-orientation rotation scheme `mirrorRotScheme` on the infinite-face mirror graph `mirrorGraph G R` and proves that every face of `mirrorRotScheme` is finite.

**Main declarations**

- `SimpleGraph.sheetDart`: lift of a `bufGraph G R`-dart to `mirrorGraph G R` on sheet `w`.
- `SimpleGraph.mirrorRotScheme`: alternating-orientation rotation scheme on `mirrorGraph G R`.
- `SimpleGraph.mirrorRotScheme_rot_sheetDart_even`, `SimpleGraph.mirrorRotScheme_rot_sheetDart_odd`, `SimpleGraph.mirrorRotScheme_rot_inr_cycle`: explicit rotation formulas on interior and rim darts.
- `SimpleGraph.mirrorRotScheme_hasFiniteFace_all`: every face of `mirrorRotScheme` is finite.

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Hamann 2018](https://doi.org/10.37236/7888), *Planar Transitive Graphs*; [Stahl 1978](https://doi.org/10.1002/jgt.3190020106), *Generalized Embedding Schemes*


### Finite Planar Realization of Mirror-Tree Patches

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.MirrorTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/MirrorTree.lean) · 20 public theorems · 7 definitions · 1,485 lines

Flags: 1 formalization caveat

Inductively glues finite genus-0 planar buffers from `BufferEmbed` along facial rim segments using `FacialGlue.glueRot` and `GluePlanar.glueRot_isPlanarMap` to construct finite genus-0 planar realizations of arbitrary finite tail-closed trees of sheets in `mirrorGraph G R`.

**Main declarations**

- `SimpleGraph.RotationScheme.facePerm_rev_of_facePerm`, `SimpleGraph.RotationScheme.rot_rev_match_of_rot_match`: orientation-reversal transfer lemmas.
- `SimpleGraph.tailWord`, `SimpleGraph.IsTailClosed`, `SimpleGraph.MirrorDom`: finite tree-shaped domains of `mirrorGraph G R`.
- `SimpleGraph.IsMirrorPatch`: planar realization invariant on `MirrorDom T B segs`.
- `SimpleGraph.exists_mirror_tree_patch`: main inductive theorem realizing any finite tail-closed sheet tree `T` inside a finite genus-0 planar map.

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Hamann 2018](https://doi.org/10.37236/7888), *Planar Transitive Graphs*; [Droms 2006](https://doi.org/10.1515/jgt.2006.032), *Infinite-ended groups with planar Cayley graphs*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90083-0), *Planarity and duality of finite and infinite graphs*


### Planar Accessibility for 3-Connected All-Finite-Face Maps

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.PlanarAccess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/PlanarAccess.lean) · 13 public theorems · 5 definitions · 1,122 lines

Flags: 2 formalization caveats

This module proves that every 3-connected, locally finite, quasi-transitive, Wagner-planar graph `G` admitting a locally planar rotation scheme `R` with all faces finite (`∀ d, R.HasFiniteFace d`) has uniformly bounded `Aut(G)`-orbits for every nested tight-cut system `G.IsCutSystem ℰ`, and therefore admits a bounded-length closed-walk generator (`hasBoundedClosedWalkGenerator_of_allFiniteFaces`).

**Public declarations** (extracted from source; the module docstring lists none)

`chainParity`, `closedParity`, `closedParity_eq_false_of_closedWalkGenerated`, `crossDarts`, `DualStep`, `dualStep_single_cycle`, `IsMinimalCutFor`, `cutOrbits_ncard_le_of_allFiniteFaces`, `hasBoundedClosedWalkGenerator_of_allFiniteFaces`

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Dunwoody 1985](https://doi.org/10.1007/bf01388581), *The accessibility of finitely presented groups*; [Hamann 2018](https://doi.org/10.37236/7888), *Planar Transitive Graphs*; [Thomassen & Woess 1993](https://doi.org/10.1006/jctb.1993.1042), *Vertex-Transitive Graphs and Accessibility*


### Edge Contraction in Planar Maps

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.PlanarContract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/PlanarContract.lean) · 1 public theorems · 2 definitions · 966 lines

This module establishes **planar edge contraction (`SimpleGraph.exists_isPlanarMap_contractEdge`)**: contracting any edge `s(x, y)` of a finite genus-0 planar map `(G, R)` yields a genus-0 planar map `R'` on `G.contractEdge s(x, y)` whose cyclic rotation agrees identically with `R` at every vertex `z ∉ {x, y}` not adjacent to `y` (in particular, every vertex adjacent to neither `x` nor `y`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_isPlanarMap_contractEdge`

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Stahl 1978](https://doi.org/10.1002/jgt.3190020106), *Generalized Embedding Schemes*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90083-0), *Planarity and duality of finite and infinite graphs*


### Facial Walks and Cycle-Space Generation in Finite Planar Maps

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.PlanarCycles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/PlanarCycles.lean) · 31 public theorems · 5 definitions · 1,112 lines

Flags: 2 formalization caveats

This module builds on `RotationMap` to establish:

1. **Facial walks** (`RotationScheme.HasFiniteFace`, `RotationScheme.faceLen`, `RotationScheme.faceWalk`, `RotationScheme.finiteFaceWalks`), uniform for finite and locally finite infinite rotation schemes.
2. **Facial cycle-space generation** (`IsPlanarMap.generatesClosedWalks_faces`): in any finite genus-0 planar map `(G, R)`, facial walks and singletons generate all closed walks of `G`.

**Public declarations** (extracted from source; the module docstring lists none)

`RotationScheme.HasFiniteFace`, `RotationScheme.hasFiniteFace_of_finite`, `RotationScheme.faceLen`, `RotationScheme.faceWalk`, `RotationScheme.isClosedSeqWalk_faceWalk`, `RotationScheme.finiteFaceWalks`, `countEdgeSteps`, `generatesClosedWalks_singletons_of_all_bridges`, `IsPlanarMap.generatesClosedWalks_faces`

**Sources**: [Giblin 2010](https://doi.org/10.1017/cbo9780511779534), *Graphs, Surfaces and Homology*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Mac Lane 1937](https://doi.org/10.4064/fm-28-1-22-32), *A combinatorial condition for planar graphs*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*


### Finite Planar Map Surgery and Local-Planarity Criterion

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.PlanarEmbed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/PlanarEmbed.lean) · 13 public theorems · 4 definitions · 1,164 lines

This module provides finite planar map construction primitives (empty graphs, disjoint unions, bridge and chord addition, edge deletion and isolated-vertex restriction preserving local rotations) and proves the **Master Local-Planarity Theorem** (`SimpleGraph.isLocalPlanarScheme_and_isWagnerPlanar_of_finite_embed`): if every finite subset of a connected locally finite graph `(H, R)` embeds into a finite genus-0 planar map preserving edges on `F` and full neighborhoods and `R.rot` at interior vertices of `F`, then `H` is both Wagner-planar and locally planar with rotation scheme `R`.

**Main declarations**

- `SimpleGraph.botRot`, `SimpleGraph.sumGraph`, `SimpleGraph.sumRot`, `SimpleGraph.isPlanarMap_sum`: empty graphs and disjoint unions of finite planar maps.
- `SimpleGraph.isPlanarMap_of_deleteEdgeDart_bridge`, `SimpleGraph.isPlanarMap_of_deleteEdgeDart_chord`: adding a bridge or face-splitting chord.
- `SimpleGraph.exists_isPlanarMap_deleteEdges_outside`, `SimpleGraph.isPlanarMap_induce_of_isolated_compl`: restricting a finite planar map to an induced subgraph while preserving local rotations.
- `SimpleGraph.isLocalPlanarScheme_and_isWagnerPlanar_of_finite_embed`: Master Local-Planarity Theorem deducing both `IsLocalPlanarScheme` and `IsWagnerPlanar` from finite local planar realizability.

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Dirac & Schuster 1954](https://doi.org/10.1016/s1385-7258(54)50043-0), *A Theorem of Kuratowski*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90083-0), *Planarity and duality of finite and infinite graphs*; [Wagner 1937](https://doi.org/10.1007/bf01594196), *Über eine Eigenschaft der ebenen Komplexe*


### Existence of Genus-0 Planar Maps for Finite 3-Connected Wagner-Planar Graphs

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.PlanarExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/PlanarExistence.lean) · 2 public theorems · 3 definitions · 1,486 lines

This module completes the finite half of Kuratowski / Wagner / Thomassen's planarity theorem:

1. **Star Insertion Into a Simple Face** (`exists_isPlanarMap_insertVertex_in_simpleFace`): given a finite genus-0 planar map `(G.induce {v₀}ᶜ, RH)` and a simple facial cycle `L` containing all `r ≥ 2` neighbors of `v₀` in `G`, inserting `v₀` inside `L` yields a genus-0 planar map `(G, RG)` whose facial cycle `F_{r-1}` is simple and contains `v₀` together with the outer arc of `L`.
2. **Finite 3-Connected Planarity** (`exists_isPlanarMap_of_threeConnected_isWagnerPlanar`): every finite 3-connected Wagner-planar graph admits a genus-0 planar map `R` (`IsPlanarMap R`), proved by strong induction via Thomassen's contraction lemma, the link cycle lemma, the cyclic order trichotomy, `K₅` / `K₃,₃` minor obstructions, and two successive star insertions.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_isPlanarMap_insertVertex_in_simpleFace`, `exists_isPlanarMap_of_threeConnected_isWagnerPlanar`

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90083-0), *Planarity and duality of finite and infinite graphs*; [Thomassen 1981](https://doi.org/10.1002/jgt.3190050304), *Kuratowski's theorem*; [Wagner 1937](https://doi.org/10.1007/bf01594196), *Über eine Eigenschaft der ebenen Komplexe*; [Kuratowski 1930](https://doi.org/10.4064/fm-15-1-271-283), *Sur le problème des courbes gauches en Topologie*


### Face-Corner Geometry, Chordlessness, and Tripod Helpers in 3-Connected Planar Maps

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.PlanarFace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/PlanarFace.lean) · 24 public theorems · 1 definitions · 1,057 lines

This module develops the facial geometry needed for Whitney's unique embedding theorem on finite 3-connected genus-0 planar maps:

1. **Off-cycle side color (`IsCycleSide.eq_false_of_faceWalk`)**: every off-cycle dart starting on a simple facial cycle `F = R.faceWalk d₀` has color `false` under any Jordan side coloring of `F` in `R`.
2. **Chordlessness (`IsPlanarMap.faceWalk_no_chord_of_threeConnected`)**: no edge connects two non-consecutive vertices of any facial cycle `F = R.faceWalk d₀` in a finite 3-connected planar map.
3. **Component attachment obstructions**: tripod extraction (`exists_tripod_of_component`), no alternating 4-tuples (`not_alternating_four_of_components`), two-path simple cycles (`isClosedSeqWalk_cycle_of_two_paths`), and avoiding-arc paths (`exists_cycle_arc_avoiding`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsPlanarMap.faceWalk_no_chord_of_threeConnected`, `liftInduceWalk`

**Sources**: [Tutte 1966](https://doi.org/10.3138/9781487584863), *Connectivity in Graphs*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Whitney 1932](https://doi.org/10.2307/2371086), *Congruent Graphs and the Connectivity of Graphs*


### Combinatorial Jordan Curve Theorem for Finite Planar Maps

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.PlanarJordan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/PlanarJordan.lean) · 24 public theorems · 3 definitions · 1,494 lines

This module proves the purely combinatorial Jordan Curve Theorem for finite genus-0 planar maps (`SimpleGraph.IsPlanarMap`) and derives its structural separation corollaries:

- `SimpleGraph.cycleOrderedPairs`, `SimpleGraph.cycleEdgeSet`: directed and undirected edges of a simple cycle `L : List V`.
- `SimpleGraph.IsPlanarMap.exists_cycle_side`: every simple cycle `L` in a finite planar map `(G, R)` admits a 2-coloring `χ : G.Dart → Bool` constant on faces, symmetric across edges off `L`, flipping across edges of `L`, and taking `true` on forward darts of `L`.
- `SimpleGraph.IsCycleSide.eq_of_fst_eq_of_not_mem`, `SimpleGraph.IsCycleSide.eq_along_walk`, `SimpleGraph.IsCycleSide.rot_eq_iff`: exact side invariance off `L`, path propagation, and two-arc rotation split at every vertex of `L`.
- `SimpleGraph.IsPlanarMap.not_same_side_crossing_paths`: no two internally vertex-disjoint paths off `L` connecting alternating quadruples on `L` can lie on the same side of `L`.

**Public declarations** (extracted from source; the module docstring lists none)

`cycleOrderedPairs`, `cycleEdgeSet`, `IsCycleSide`, `IsPlanarMap.exists_cycle_side`, `IsPlanarMap.not_same_side_crossing_paths`

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Giblin 2010](https://doi.org/10.1017/cbo9780511779534), *Graphs, Surfaces and Homology*; [Thomassen 1992](https://doi.org/10.2307/2324180), *The Jordan-Schonflies Theorem and the Classification of Surface*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*


### Simple Face Cycles and the Link Cycle Lemma in Finite Planar Maps

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.PlanarLink` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/PlanarLink.lean) · 6 public theorems · 0 definitions · 921 lines

This module establishes two key structural properties of finite genus-0 planar maps needed for Thomassen's inductive proof of Wagner's / Kuratowski's planarity theorem:

1. **Simple Face Cycles** (`IsPlanarMap.faceWalk_nodup_of_twoConnected`): in any finite 2-connected planar map `(G, R)`, every facial walk `R.faceWalk d` is a simple cycle (`Nodup` and length `≥ 3`).
2. **Vertex Deletion and the Link Cycle Lemma** (`exists_link_faceWalk`): in any finite 3-connected planar map `(G, R)`, deleting a vertex `z` yields a genus-0 planar map `(G.induce {z}ᶜ, R')` having a single simple facial cycle `R'.faceWalk d₀` that contains every neighbor of `z` in `G`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsPlanarMap.faceWalk_nodup_of_twoConnected`, `exists_deleteVertex_planarMap`, `exists_link_faceWalk`

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90083-0), *Planarity and duality of finite and infinite graphs*; [Thomassen 1981](https://doi.org/10.1002/jgt.3190050304), *Kuratowski's theorem*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*


### Omitted-Face Generation and Converse Wagner Planarity

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.PlanarOmit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/PlanarOmit.lean) · 5 public theorems · 0 definitions · 1,114 lines

This module proves two foundational finite planar-map theorems:

- `SimpleGraph.ClosedWalkGenerated.map_walkStep`: pushforward of `ClosedWalkGenerated` along any `WalkStep`-preserving map.
- `SimpleGraph.IsPlanarMap.generatesClosedWalks_faces_except_one`: in any finite genus-0 planar map `(G, R)`, omitting any single face `F(d₀)` still leaves a generating set of all closed walks (together with singletons).
- `SimpleGraph.IsPlanarMap.exists_of_isMinor` and `SimpleGraph.IsPlanarMap.isWagnerPlanar`: every finite minor of a finite genus-0 planar map admits a genus-0 planar map, and every finite genus-0 planar map is Wagner-planar (`K₅` and `K₃,₃` are not minors).

**Public declarations** (extracted from source; the module docstring lists none)

`ClosedWalkGenerated.map_walkStep`, `IsPlanarMap.generatesClosedWalks_faces_except_one`, `IsPlanarMap.exists_of_isMinor`, `IsPlanarMap.isWagnerPlanar`

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Giblin 2010](https://doi.org/10.1017/cbo9780511779534), *Graphs, Surfaces and Homology*; [Mac Lane 1937](https://doi.org/10.4064/fm-28-1-22-32), *A combinatorial condition for planar graphs*; [Wagner 1937](https://doi.org/10.1007/bf01594196), *Über eine Eigenschaft der ebenen Komplexe*; [Whitney 1932](https://doi.org/10.1090/s0002-9947-1932-1501641-2), *Non-separable and planar graphs*


### Finite Whitney Uniqueness for 3-Connected Planar Maps

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.PlanarWhitney` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/PlanarWhitney.lean) · 2 public theorems · 0 definitions · 1,129 lines

This module completes the proof of **Whitney's Unique Embedding Theorem** for finite 3-connected genus-0 planar maps (`SimpleGraph.IsPlanarMap.eq_or_eq_rev_of_threeConnected`): any two genus-0 rotation schemes `R₁, R₂` on a finite 3-connected graph `G` satisfy `R₂ = R₁ ∨ R₂ = R₁.rev`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsPlanarMap.connected_induce_compl_faceWalk`, `IsPlanarMap.eq_or_eq_rev_of_threeConnected`

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Tutte 1966](https://doi.org/10.3138/9781487584863), *Connectivity in Graphs*; [Whitney 1932](https://doi.org/10.2307/2371086), *Congruent Graphs and the Connectivity of Graphs*; [Whitney 1933](https://doi.org/10.2307/2371127), *2-Isomorphic Graphs*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*


### Combinatorial Rotation Systems and Euler Characteristic

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.RotationMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/RotationMap.lean) · 39 public theorems · 17 definitions · 1,356 lines

Flags: 6 formalization caveats

This module develops combinatorial rotation systems on simple graphs (`SimpleGraph.RotationScheme`), pure permutation-algebra orbit counting under transpositions (`permOrbitCount_swap_mul`), edge-deletion face-count identities, Euler's inequality `χ(G, R) ≤ 2 c(G)`, genus-0 planar maps (`SimpleGraph.IsPlanarMap`), and spanning-subgraph heredity.

**Main declarations**

- `SimpleGraph.permOrbitCount`, `SimpleGraph.permOrbitCount_swap_mul_of_sameCycle`, `SimpleGraph.permOrbitCount_swap_mul_of_not_sameCycle`: cycle-count change of a permutation under left multiplication by a transposition.
- `SimpleGraph.RotationScheme`, `SimpleGraph.RotationScheme.facePerm`, `SimpleGraph.RotationScheme.rev`, `SimpleGraph.RotationScheme.deleteEdge`, `SimpleGraph.Iso.mapRotationScheme`: combinatorial rotation systems on simple graphs.
- `SimpleGraph.RotationScheme.faceCount`, `SimpleGraph.RotationScheme.eulerChar`, `SimpleGraph.IsPlanarMap`: finite Euler characteristic and genus-0 planarity.
- `SimpleGraph.RotationScheme.faceCount_deleteEdgeDart`, `SimpleGraph.RotationScheme.eulerChar_le_and_even`, `SimpleGraph.IsPlanarMap.deleteEdgeDart`, `SimpleGraph.IsPlanarMap.deleteEdge`, `SimpleGraph.IsPlanarMap.exists_of_le`: Euler's inequality, edge-deletion heredity, and face-separation characterization of bridges.

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Stahl 1978](https://doi.org/10.1002/jgt.3190020106), *Generalized Embedding Schemes*; [Whitney 1932](https://doi.org/10.1090/s0002-9947-1932-1501641-2), *Non-separable and planar graphs*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*


### Triangulated Rim-Segment Attachment on Finite Planar Maps

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.SegmentAttach` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/SegmentAttach.lean) · 6 public theorems · 1 definitions · 962 lines

This module constructs genus-0 planar map surgery attaching one or several disjoint triangulated rim segments along facial dart chains inside a finite planar map.

**Main declarations**

- `SimpleGraph.isPlanarMap_botRot`: the empty graph on a finite vertex set is a genus-0 planar map.
- `SimpleGraph.dartLiftOfLe`: lift of a dart along a subgraph inclusion `M ≤ M'`.
- `SimpleGraph.attachBufferSegment`: attaches a single triangulated rim segment `b 0, ..., b m` along a facial dart chain `d_in ↦ e 0 ↦ ... ↦ e m` using pendant and chord insertions from `EdgeInsert.lean`, preserving `IsPlanarMap` and exact `facePerm` outside `{d_in, e 0, ..., e m}`.
- `SimpleGraph.attachBufferSegments`: iterates `attachBufferSegment` over finitely many pairwise dart-disjoint facial chains.

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Stahl 1978](https://doi.org/10.1002/jgt.3190020106), *Generalized Embedding Schemes*; [Hamann 2018](https://doi.org/10.37236/7888), *Planar Transitive Graphs*


### Thomassen's Contraction Lemma, $K_4$ Base Map, and Cyclic Minor Obstructions

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.ThomassenMinor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/ThomassenMinor.lean) · 12 public theorems · 8 definitions · 1,203 lines

Flags: 2 formalization caveats

This module establishes the graph-minor and finite-connectivity pillars for the existence of genus-0 planar maps on finite 3-connected Wagner-planar graphs:

1. **Thomassen's Contraction Lemma (`SimpleGraph.exists_contractEdge_threeConnected`)**: every finite 3-connected graph on at least 5 vertices admits an edge `s(u, v)` whose contraction `G.contractEdge s(u, v)` remains 3-connected.
2. **Base case $K_4$ (`SimpleGraph.exists_isPlanarMap_of_threeConnected_card_le_four`)**: an explicit genus-0 tetrahedral rotation scheme on `completeGraph (Fin 4)`, yielding a planar map for every finite 3-connected graph on at most 4 vertices.
3. **Cyclic-order trichotomy and $K_5$ / $K_{3,3}$ minor constructions**: for two neighbor index sets `A, B ⊆ Fin n` (`|A|, |B| ≥ 2`) on a simple cycle `L` off an edge `s(x, y)`, either `|A ∩ B| ≥ 3` (yielding a $K_5$ minor), or `(A, B)` has an alternating 4-tuple (yielding a $K_{3,3}$ minor), or `A` and `B` separate into two complementary closed cyclic arcs.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_contractEdge_threeConnected`, `k4Next`, `k4RotPerm`, `k4RotationScheme`, `k4FaceOppProd`, `k4FaceOpp`, `isPlanarMap_k4RotationScheme`, `exists_isPlanarMap_of_threeConnected_card_le_four`, `InCyclicArc`, `cyclic_split_or_obstruction`, `cycleHalfOpen`, `isMinor_completeGraph_fin5_of_cycle_common_triple`, `isMinor_completeBipartiteGraph_fin3_of_cycle_alternating`

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90083-0), *Planarity and duality of finite and infinite graphs*; [Tutte 1961](https://doi.org/10.1016/s1385-7258(61)50045-5), *A theory of 3-connected graphs*; [Thomassen 1981](https://doi.org/10.1002/jgt.3190050304), *Kuratowski's theorem*


### Tight Edge Cuts and Structure Trees of Nested Cut Systems

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.TightCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/TightCut.lean) · 52 public theorems · 13 definitions · 1,171 lines

This module develops the theory of tight edge cuts and canonical structure trees for locally finite, connected graphs `G`:

1. **Tight edge cuts**: `edgeBoundary`, `IsTightCut`, `CutNested`, `CutCrosses`, submodularity (`edgeBoundary_submodular`), Thomassen–Woess finiteness (`finite_tightCuts_separating`, `finite_tightCuts_crossing`), and extraction of an infinite tight cut from a multi-ended graph (`component_of_compl_isTightCut`, `exists_infinite_tightCut_of_not_hasAtMostOneEnd`).
2. **Structure tree of a nested cut system**: `cutOrbitSetoid`, `cutOrbits`, `IsCutSystem`, `CutNode`, `cutTree`, `cutPart`, proving `isTree_cutTree`, `branchSide_cutTree_eq`, `exists_edge_of_mem_cutSystem`, and `isCanonicalPartitionTree_cutTree`.

**Public declarations** (extracted from source; the module docstring lists none)

`edgeBoundary`, `edgeBoundary_submodular`, `IsTightCut`, `CutNested`, `CutCrosses`, `finite_tightCuts_separating`, `finite_tightCuts_crossing`, `exists_infinite_tightCut_of_not_hasAtMostOneEnd`, `cutOrbitSetoid`, `cutOrbits`, `IsCutSystem`, `principalOrient`, `CutNode`, `principalCutNode`, `cutTree`, `cutPart`, `isTree_cutTree`, `cutNodeAction`, `isCanonicalPartitionTree_cutTree`

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Dunwoody 1982](https://doi.org/10.1007/bf02579278), *Cutting up graphs*; [Thomassen & Woess 1993](https://doi.org/10.1006/jctb.1993.1042), *Vertex-Transitive Graphs and Accessibility*


### Tree Decomposition Leaf-Peeling, Tight Bag Fibers, and Adhesion-Clique Torso Lifting

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.TreeLifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/TreeLifting.lean) · 19 public theorems · 8 definitions · 1,474 lines

This module develops (under standard Lean axioms) lifting machinery for tree decompositions of locally finite, quasi-transitive graphs:

1. **Finite subtrees and leaf-peeling**: convex hulls of finite subsets of a tree, existence of a leaf in any finite subtree of size at least `2`, and deletion of a leaf preserving treehood.
2. **Tight bag fibers and canonical orbits**: in a locally finite graph, every tree decomposition with tight edge-separations has finite vertex fibers `{t | v ∈ X t}`; for canonical decompositions of quasi-transitive graphs with finite fibers, there are finitely many bag orbits, finitely many adhesion-pair orbits, and each bag stabilizer acts quasi-transitively on its bag.
3. **Adhesion-clique supergraph and torsos (`adhesionSupergraph`, `adhesionTorso`)**:
- Local finiteness, quasi-transitivity, minor property (for tight adhesion-`≤ 2` decompositions, hence preserving Wagner planarity), and `HasAtMostOneEnd` preservation.
- Leaf-peeling closed-walk generation in `adhesionSupergraph` from bag closed walks.
- Bounded closed-walk lifting from `{adhesionTorso G T X t}` to `G` via `WalkRealization`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsTree.exists_finite_subtree_superset`, `IsTree.exists_leaf_of_finite_two_le`, `IsTreeDecomposition.finite_fiber_of_hasTightEdgeSeparations`, `IsCanonicalTreeDecomposition.finite_bag_orbits`, `bagStabilizerAction`, `IsCanonicalTreeDecomposition.finite_stabilizer_bag_orbits`, `IsCanonicalTreeDecomposition.finite_adhesion_pair_orbits`, `adhesionSupergraph`, `le_adhesionSupergraph`, `adhesionTorso`, `IsTreeDecomposition.adhesionSupergraph`, `IsTreeDecomposition.exists_neighbor_adhesion`, `IsTreeDecomposition.locallyFiniteAdhesionTorso`, `IsCanonicalTreeDecomposition.adhesionTorsoIso`, `IsCanonicalTreeDecomposition.isQuasiTransitive_adhesionTorso`, `IsTreeDecomposition.disjoint_strict_sides`, `IsTreeDecomposition.isMinor_adhesionTorso_of_adhesion_le_two`, `IsTreeDecomposition.hasAtMostOneEnd_adhesionTorso`, `IsTreeDecomposition.generatesClosedWalks_adhesionSupergraph`, `IsCanonicalTreeDecomposition.hasBoundedClosedWalkGenerator_of_adhesionTorso`

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Robertson & Seymour 1986](https://doi.org/10.1016/0196-6774(86)90023-4), *Graph minors. II. Algorithmic aspects of tree-width*; [Carmesin, Diestel, Hamann & Hundertmark 2015](https://doi.org/10.1016/j.jctb.2014.04.001), *Canonical tree-decompositions of finite graphs I. Existence and algorithms*; [Thomassen & Woess 1993](https://doi.org/10.1006/jctb.1993.1042), *Vertex-Transitive Graphs and Accessibility*; [Hamann 2018](https://doi.org/10.37236/7888), *Planar Transitive Graphs*


### Canonical Tutte Tree Decomposition and Reduction to 3-Connected Graphs

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.TutteDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/TutteDecomp.lean) · 34 public theorems · 7 definitions · 1,444 lines

This module constructs the canonical Tutte tree decomposition of an arbitrary locally finite, 2-vertex-connected simple graph `G` from the totally nested set `tutteSepSet G` of proper 2-separations, and proves the reduction under standard Lean axioms of `HasBoundedClosedWalkGenerator` from general locally finite, quasi-transitive, Wagner-planar graphs (optionally with at most one end) to 3-vertex-connected ones:

1. **Totally nested proper 2-separations (`tutteSepSet`)** and local finiteness:
- `finite_tutteSepSet_between`: only finitely many separations in `tutteSepSet G` strictly separate any two vertices `x, y`.
- `finite_tutteSepSet_mem_inter`: only finitely many separations in `tutteSepSet G` contain a given vertex `v` in their separator.
2. **Consistent orientations (`TutteNode`, `tutteTree`, `tutteBag`)**:
- Clique extension (`exists_tutteNode_subset_bag_of_clique`), connectedness, unique-flip rigidity, acyclicity (`tutteTree_isTree`), exact `treeSide` and `edgeSep` identities, and `Aut(G)`-canonicity (`isCanonicalTreeDecomposition_tutteTree`).
- Tight edge-separations and adhesion `≤ 2`.
3. **3-connectivity of infinite adhesion torsos**:
- Every adhesion torso `adhesionTorso G (tutteTree G) (tutteBag G) O` of an infinite bag is 2-vertex-connected, lifts proper 2-separations to `G`, restricts crossing separations back to the torso, and hence by `finite_of_forall_properTwoSep_crossed` is 3-vertex-connected.
4. **Reduction to 3-vertex-connected graphs**:
- `hasBoundedClosedWalkGenerator_of_forall_threeConnected` and `hasBoundedClosedWalkGenerator_of_forall_threeConnected_oneEnd`.

**Public declarations** (extracted from source; the module docstring lists none)

`tutteSepSet`, `tutteSepSet_swap`, `IsProperTwoSep.not_sepLE_swap`, `tutteSepSet_ne_swap`, `tutteSepMap`, `Iso.tutteSepMap_mem`, `finite_tutteSepSet_between`, `finite_tutteSepSet_mem_inter`, `IsTutteNode`, `TutteNode`, `TutteNode.eq_of_subset`, `tutteTree`, `tutteBag`, `tutteTree_unique_flip`, `inter_subset_tutteBag_of_flip`, `exists_tutteNode_subset_bag_of_clique`, `tutteTree_connected`, `tutteTree_isAcyclic`, `tutteTree_isTree`, `mem_treeSide_tutteTree_iff`, `exists_maximal_flip_of_mem`, `edgeSep_tutteTree_eq`, `tutteBag_nonempty`, `isTreeDecomposition_tutteTree`, `hasTightEdgeSeparations_tutteTree`, `adhesion_tutteTree_eq`, `hasAdhesionLe_two_tutteTree`, `tutteMulAction`, `isCanonicalTreeDecomposition_tutteTree`, `isVertexConnected_two_adhesionTorso_tutteTree`, `isVertexConnected_three_adhesionTorso_of_infinite`, `hasBoundedClosedWalkGenerator_of_forall_threeConnected`, `hasBoundedClosedWalkGenerator_of_forall_threeConnected_oneEnd`

**Sources**: [Tutte 1966](https://doi.org/10.3138/9781487584863), *Connectivity in Graphs*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Richter 2004](https://doi.org/10.37236/1778), *Decomposing Infinite 2-Connected Graphs into 3-Connected Components*; [Carmesin, Diestel, Hamann & Hundertmark 2015](https://doi.org/10.1016/j.jctb.2014.04.001), *Canonical tree-decompositions of finite graphs I. Existence and algorithms*; [Cunningham & Edmonds 1980](https://doi.org/10.4153/cjm-1980-057-7), *A Combinatorial Decomposition Theory*; [Hamann 2018](https://doi.org/10.37236/7888), *Planar Transitive Graphs*


### Proper 2-Separations, Crossing Theory, and the Degree-2 Theorem

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.TutteSep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/TutteSep.lean) · 33 public theorems · 3 definitions · 1,290 lines

This module develops the (under standard Lean axioms) separation theory for arbitrary (possibly infinite) 2-vertex-connected simple graphs needed for the canonical Tutte tree decomposition:

1. **Proper 2-separations (`IsProperTwoSep`)** and automatic tightness in 2-vertex-connected graphs (`IsVertexConnected.isTightSeparation_of_isProperTwoSep`).
2. **Separation order and nestedness (`SepLE`, `SepNested`)** together with corner separations.
3. **Exact crossing criterion** for proper 2-separations in 2-vertex-connected graphs:
- Separators of crossing 2-separations are either disjoint or equal (`|S ∩ T| = 1` always forces nestedness).
- If `G - S` has at least `3` components, every single-component separation `(K ∪ S, Kᶜ)` is totally nested with all proper 2-separations of `G`.
- Crossing 2-separations with disjoint separators split each other's separators `1 + 1`, have non-adjacent separator vertices, and have connected strict sides.
4. **Degree-2 Theorem (`finite_of_forall_properTwoSep_crossed`)**: any 2-vertex-connected graph on at least `4` vertices that has a proper 2-separation and in which every proper 2-separation is crossed is necessarily finite (a cycle).

**Public declarations** (extracted from source; the module docstring lists none)

`IsProperTwoSep`, `IsProperTwoSep.symm`, `IsProperTwoSep.exists_pair_inter`, `IsProperTwoSep.inter_finite`, `Iso.isProperTwoSep_image`, `IsSeparation.componentCompl_subset_diff_left`, `IsVertexConnected.not_proper_sep_of_encard_le_one`, `IsVertexConnected.componentCompl_has_adj_of_encard_eq_two`, `IsVertexConnected.isTightSeparation_of_isProperTwoSep`, `SepLE`, `SepLE.refl`, `SepLE.antisymm`, `SepLE.trans`, `SepLE.swap`, `SepNested`, `SepNested.refl`, `SepNested.symm`, `SepNested.swap_left`, `SepNested.swap_right`, `IsSeparation.corner`, `corner_inter_eq`, `corner_diff_left_eq`, `IsSeparation.sepLE_iff_quadrant_empty`, `IsVertexConnected.sepLE_of_corner_empty`, `IsVertexConnected.sepNested_of_inter_encard_eq_one`, `IsVertexConnected.crossing_disjoint_or_eq`, `crossing_eq_sep_quadrants`, `IsVertexConnected.crossing_disjoint_sep_structure`, `IsVertexConnected.component_sep_totally_nested`, `finite_of_forall_properTwoSep_crossed`

**Sources**: [Tutte 1966](https://doi.org/10.3138/9781487584863), *Connectivity in Graphs*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Cunningham & Edmonds 1980](https://doi.org/10.4153/cjm-1980-057-7), *A Combinatorial Decomposition Theory*; [Richter 2004](https://doi.org/10.37236/1778), *Decomposing Infinite 2-Connected Graphs into 3-Connected Components*


### Bounded-Length Closed-Walk Algebra and Connected-Component Reduction

`PaperLib.Combinatorics.GraphMinor.PlanarClosedWalk.WalkAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarClosedWalk/WalkAlgebra.lean) · 37 public theorems · 6 definitions · 1,085 lines

This module provides algebraic tools for `SimpleGraph.ClosedWalkGenerated` used in the proof of Hamann's planar closed-walk generation theorem:

- `SimpleGraph.HasBoundedClosedWalkGenerator`: uniform length-bound formulation equivalent to `SimpleGraph.HasFiniteOrbitClosedWalkGenerator` for locally finite quasi-transitive actions.
- Path-detour, spur-chain, edge-replacement, vertex-repeat splitting, and simple-cycle generation lemmas for `SimpleGraph.ClosedWalkGenerated`.
- Realization homomorphisms lifting bounded-length closed-walk generation from auxiliary graphs (such as torsos and star-torsos) back to `G`.
- Reduction of `SimpleGraph.HasBoundedClosedWalkGenerator` to connected components, and the `SimpleGraph.HasAtMostOneEnd` predicate.

**Public declarations** (extracted from source; the module docstring lists none)

`HasBoundedClosedWalkGenerator`, `HasAtMostOneEnd`, `hasAtMostOneEnd_of_finite`, `Iso.hasBoundedClosedWalkGenerator_iff`, `Iso.hasAtMostOneEnd_iff`, `finite_isSeqWalk_head_eq_length_le`, `hasFiniteOrbitClosedWalkGenerator_of_bounded`, `ClosedWalkGenerated.sum_at_head`, `ClosedWalkGenerated.cons_dup`, `ClosedWalkGenerated.of_cons_dup`, `ClosedWalkGenerated.addWalkStepSpur`, `ClosedWalkGenerated.delWalkStepSpur`, `ClosedWalkGenerated.addPathSpur`, `ClosedWalkGenerated.delPathSpur`, `ClosedWalkGenerated.singleton_of_walkStep`, `ClosedWalkGenerated.singleton_of_reachable`, `ClosedWalkGenerated.replace_step_by_path`, `closedWalkGenerated_of_split_repeat`, `generatesClosedWalks_of_simpleCycles`, `hasBoundedClosedWalkGenerator_of_finite`, `ClosedWalkGenerated.map_induce`, `WalkRealization`, `WalkRealization.realizeChain`, `WalkRealization.realize`, `WalkRealization.closedWalkGenerated`, `mem_connectedComponent_of_isClosedSeqWalk`, `locallyFiniteInduce`, `isQuasiTransitive_induce_connectedComponent`, `hasBoundedClosedWalkGenerator_of_connectedComponents`

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Halin 1964](https://doi.org/10.1007/bf01362670), *Über unendliche Wege in Graphen*; [Thomassen & Woess 1993](https://doi.org/10.1006/jctb.1993.1042), *Vertex-Transitive Graphs and Accessibility*; [Hamann 2018](https://doi.org/10.37236/7888), *Planar Transitive Graphs*


### Connectivity, Planarity, and Topological Minors for Cubic Line Graphs

`PaperLib.Combinatorics.GraphMinor.PlanarCubicLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarCubicLine.lean) · 6 public theorems · 2 definitions · 1,471 lines

This module establishes connectivity, triangle-freeness, truncation-planarity, $K_{3,3}$-subdivision extraction, and line-graph minor functoriality for finite $3$-regular cyclically $4$-connected simple graphs and their line graphs.

**Main declarations**

- `isVertexConnected_three_of_cubic_isCyclicallyFourConnected`, `six_le_natCard_of_cubic_isCyclicallyFourConnected_not_planar_lineGraph`, `cliqueFree_three_of_cubic_isCyclicallyFourConnected`.
- `isTopologicallyPlanar_lineGraph_of_cubic_isWagnerPlanar`, `isTopologicalMinor_k33_of_cubic_isCyclicallyFourConnected_not_planar_lineGraph`, `isMinor_lineGraph_of_isTopologicalMinor`.

**Sources**: [Martinov 1982](https://doi.org/10.1002/jgt.3190060310), *Uncontractable 4‐connected graphs*


### Facial Cycle Lists, Link-Face Extraction, and Apex Insertion on Combinatorial Planar Maps

`PaperLib.Combinatorics.GraphMinor.PlanarFaceInsert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PlanarFaceInsert.lean) · 13 public theorems · 2 definitions · 925 lines

This module provides cyclic-interval combinatorics (`InCyclicArc`, `cyclic_split_or_obstruction`), ordered facial vertex lists (`faceWalkList`) for `SimpleGraph.PlanarMap`, link-face extraction upon vertex deletion in `3`-vertex-connected planar maps (`exists_link_faceWalk`), and apex-star insertion along an arc of a simple face cycle (`exists_planarMap_insertVertex_in_simpleFace`).

**Main declarations**

- `PaperLib.Combinatorics.GraphMinor.InCyclicArc`, `PaperLib.Combinatorics.GraphMinor.inCyclicArc_iff`, `PaperLib.Combinatorics.GraphMinor.cyclic_split_or_obstruction`.
- `PaperLib.Combinatorics.GraphMinor.faceWalkList`, `PaperLib.Combinatorics.GraphMinor.length_faceWalkList`, `PaperLib.Combinatorics.GraphMinor.getElem_faceWalkList`, `PaperLib.Combinatorics.GraphMinor.faceWalkList_ofIso`, `PaperLib.Combinatorics.GraphMinor.length_faceWalkList_pow`, `PaperLib.Combinatorics.GraphMinor.getElem_faceWalkList_pow`, `PaperLib.Combinatorics.GraphMinor.faceWalk_adj_mod`.
- `PaperLib.Combinatorics.GraphMinor.planarMap_isWagnerPlanar`, `PaperLib.Combinatorics.GraphMinor.planarMap_isTopologicallyPlanar`, `PaperLib.Combinatorics.GraphMinor.exists_planarMap_of_threeConnected_planar`, `PaperLib.Combinatorics.GraphMinor.exists_link_faceWalk`, `PaperLib.Combinatorics.GraphMinor.exists_planarMap_insertVertex_in_simpleFace`.

**Sources**: [Martinov 1982](https://doi.org/10.1002/jgt.3190060310), *Uncontractable 4‐connected graphs*


### Biconnected Graphs, Cut-Vertex Separations, and Block Confinement of Pumpkin Models

`PaperLib.Combinatorics.GraphMinor.PumpkinBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PumpkinBlock.lean) · 26 public theorems · 1 definitions · 655 lines

This module connects `SimpleGraph.IsBiconnected` to `TauCeti`'s `IsCutVertex` and `IsVertexConnected 2` API and proves block confinement and exact additivity of edge-disjoint $\theta_r$-packings and edge-hitting covers across $1$-vertex separations:

1. **Biconnectedness (`SimpleGraph.IsBiconnected`)**: `G.Connected ∧ ∀ v, ¬ G.IsCutVertex v`, bridged to `TauCeti`'s `G.IsVertexConnected 2` via `isVertexConnected_two_iff_isBiconnected`, isomorphism invariance, vertex-deletion connectedness (`IsBiconnected.connected_induce_compl_singleton_of_pos_degree`), and $1$-vertex separation existence when `¬ G.IsBiconnected`.
2. **Walk retraction and model confinement**: across any $1$-vertex separation `(U₁, U₂)` with `U₁ ∩ U₂ ⊆ {v}` and no edges between `U₁ \ U₂` and `U₂ \ U₁`, connected sets retract into `A ∩ U₁`, and every subgraph $\theta_r$-model (`1 ≤ r`) restricts to a $\theta_r$-model in `U₁` or in `U₂`.
3. **Exact block-separation additivity and biconnected reduction**: `pumpkinEdgePack_eq_add_of_inter_subset_singleton`, `pumpkinEdgeCover_eq_add_of_inter_subset_singleton`, and the strong-induction reduction `pumpkinEdgeCover_le_of_biconnected_bound` transferring superadditive cover bounds from biconnected graphs to all finite simple graphs.
4. **Nontrivial separation witnesses**: `completeGraph (Fin 3)` is biconnected while `pathGraph 3` has cut vertex `1` and is not biconnected.

**Main declarations**

- `SimpleGraph.IsBiconnected`, `SimpleGraph.isBiconnected_def`, `SimpleGraph.isBiconnected_iff`, `SimpleGraph.isVertexConnected_two_iff_isBiconnected`, `SimpleGraph.IsVertexConnected.isBiconnected`, `SimpleGraph.Iso.isCutVertex_iff`, `SimpleGraph.Iso.isBiconnected_iff`, `SimpleGraph.Connected.isCutVertex_iff_not_preconnected`, `SimpleGraph.IsBiconnected.preconnected_induce_compl_singleton`, `SimpleGraph.IsBiconnected.connected_induce_compl_singleton_of_nontrivial`, `SimpleGraph.IsBiconnected.connected_induce_compl_singleton_of_pos_degree`.
- `SimpleGraph.exists_disjoint_separation_of_not_preconnected`, `SimpleGraph.exists_cutVertex_separation_of_isCutVertex`, `SimpleGraph.exists_separation_of_not_isBiconnected`.
- `SimpleGraph.Connected.induce_inter_of_nonempty_of_inter_subset_singleton`, `SimpleGraph.IsEdgePumpkinModel.induce_inter_left_or_right_of_inter_subset_singleton`, `SimpleGraph.Subgraph.disjoint_edgeSet_of_verts_subset_of_inter_subset_singleton`.
- `SimpleGraph.pumpkinEdgePack_induce_add_le_union_of_inter_subset_singleton`, `SimpleGraph.pumpkinEdgePack_induce_union_eq_add_of_inter_subset_singleton`, `SimpleGraph.pumpkinEdgePack_eq_add_of_inter_subset_singleton`, `SimpleGraph.pumpkinEdgeCover_le_add_of_inter_subset_singleton`, `SimpleGraph.pumpkinEdgeCover_eq_add_of_inter_subset_singleton`, `SimpleGraph.pumpkinEdgeCover_le_of_biconnected_bound`.
- `SimpleGraph.isBiconnected_completeGraph_fin3`, `SimpleGraph.not_isBiconnected_pathGraph_three`, `SimpleGraph.exists_nontrivial_isBiconnected_and_not`.

**Literature-linked results**

- *theorem, related* — Equivalence with 2-vertex-connectivity, block confinement of edge-pumpkin models, and additivity of edge-pumpkin packing and cover numbers. (2 declarations; Reed & Wood 2011; Robertson & Seymour 1991; Robertson, Seymour & Thomas 1994)
- *theorem, related* — Equivalence with 2-vertex-connectivity, block confinement of edge-pumpkin models, and additivity of edge-pumpkin packing and cover numbers. (18 declarations; Reed & Wood 2011; Robertson & Seymour 1991; Robertson, Seymour & Thomas 1994)
- *theorem, related* — Equivalence with 2-vertex-connectivity, block confinement of edge-pumpkin models, and additivity of edge-pumpkin packing and cover numbers. (6 declarations; Reed & Wood 2011; Robertson & Seymour 1991; Robertson, Seymour & Thomas 1994)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Reed & Wood 2011](https://doi.org/10.1016/j.ejc.2011.09.004), *Polynomial treewidth forces a large grid-like-minor*; [Robertson & Seymour 1991](https://doi.org/10.1016/0095-8956(91)90061-n), *Graph minors. X. Obstructions to tree-decomposition*; [Robertson, Seymour & Thomas 1994](https://doi.org/10.1006/jctb.1994.1073), *Quickly Excluding a Planar Graph*


### Pumpkin Minors, Subgraph Models, and Star-Subtree Models

`PaperLib.Combinatorics.GraphMinor.PumpkinMinor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PumpkinMinor.lean) · 71 public theorems · 7 definitions · 825 lines

This module develops edge-induced subgraphs, cross-edge sets, vertex and subgraph (edge) models of the $r$-edge pumpkin multigraph $\theta_r$ (two vertices joined by $r$ parallel edges), support equivalence between vertex and edge models, and star-subtree constructions on canonical `SimpleGraph` and `SimpleGraph.Subgraph` carriers:

1. **Edge-induced subgraphs and cross-edges (`SimpleGraph.edgeInducedSubgraph`, `SimpleGraph.crossEdges`)**: canonical subgraphs induced by an edge set `F : Set (Sym2 V)` and sets of edges crossing between vertex subsets `A B : Set V`, with `_def`/`@[simp]` APIs.
2. **Vertex pumpkin models (`SimpleGraph.IsVertexPumpkinModel`, `SimpleGraph.HasPumpkinMinor`)**: direct `ENat`-guarded predicate requiring nonempty disjoint connected branch sets `A, B : Set V` with `(r : ENat) ≤ (G.crossEdges A B).encard`, `ncard` equivalences on finite graphs, symmetry, monotonicity, isomorphism invariance, induced-subgraph transfer, and `r = 0, 1` characterizations.
3. **Subgraph pumpkin models and star-subtree models (`SimpleGraph.IsEdgePumpkinModel`, `SimpleGraph.starSubtreeModel`)**: direct `G.Subgraph` predicate with support equivalence to `IsVertexPumpkinModel`, connectedness and incident-edge existence for `1 ≤ r`, induced-subgraph pushforward/pullback, and the star-subtree construction attaching `v` to a marked subtree `T`.
4. **Nontrivial separation witnesses**: positive and negative witnesses on `Fin 2` and `Fin 3` separating `IsVertexPumpkinModel`, `IsEdgePumpkinModel`, and `HasPumpkinMinor`.

**Main declarations**

- `SimpleGraph.edgeInducedSubgraph`, `SimpleGraph.edgeInducedSubgraph_def`, `SimpleGraph.edgeInducedSubgraph_verts`, `SimpleGraph.edgeInducedSubgraph_adj`, `SimpleGraph.edgeInducedSubgraph_edgeSet`, `SimpleGraph.edgeInducedSubgraph_edgeSet_of_subset`, `SimpleGraph.edgeInducedSubgraph_mono`.
- `SimpleGraph.crossEdges`, `SimpleGraph.crossEdges_def`, `SimpleGraph.mem_crossEdges_iff`, `SimpleGraph.crossEdges_subset_edgeSet`, `SimpleGraph.crossEdges_comm`, `SimpleGraph.crossEdges_mono`, `SimpleGraph.mk_mem_crossEdges_iff_of_disjoint`.
- `SimpleGraph.IsVertexPumpkinModel`, `SimpleGraph.isVertexPumpkinModel_def`, `SimpleGraph.isVertexPumpkinModel_iff`, `SimpleGraph.isVertexPumpkinModel_iff_ncard`, `SimpleGraph.HasPumpkinMinor`, `SimpleGraph.hasPumpkinMinor_def`, `SimpleGraph.hasPumpkinMinor_iff`, `SimpleGraph.hasPumpkinMinor_one_iff_exists_adj`.
- `SimpleGraph.IsEdgePumpkinModel`, `SimpleGraph.isEdgePumpkinModel_def`, `SimpleGraph.isEdgePumpkinModel_iff`, `SimpleGraph.isEdgePumpkinModel_iff_ncard`, `SimpleGraph.IsVertexPumpkinModel.isEdgePumpkinModel_induce_union`, `SimpleGraph.IsEdgePumpkinModel.exists_isVertexPumpkinModel`, `SimpleGraph.hasPumpkinMinor_iff_exists_isEdgePumpkinModel`, `SimpleGraph.IsEdgePumpkinModel.exists_mem_edgeSet_incident`, `SimpleGraph.IsEdgePumpkinModel.map_induce`, `SimpleGraph.IsEdgePumpkinModel.comap_induce`.
- `SimpleGraph.starSubtreeModel`, `SimpleGraph.starSubtreeModel_def`, `SimpleGraph.starSubtreeModel_verts`, `SimpleGraph.starSubtreeModel_adj`, `SimpleGraph.isEdgePumpkinModel_starSubtreeModel`, `SimpleGraph.disjoint_edgeSet_starSubtreeModel`.
- `SimpleGraph.exists_nontrivial_isVertexPumpkinModel_and_not`, `SimpleGraph.exists_nontrivial_isEdgePumpkinModel_and_not`, `SimpleGraph.exists_nontrivial_hasPumpkinMinor_and_not`.

**Literature-linked results**

- *theorem, related* — Support equivalences between vertex and edge pumpkin models, contraction stability, and star-subtree realizations. (14 declarations; Reed & Wood 2011; Robertson, Seymour & Thomas 1994)
- *theorem, related* — Support equivalences between vertex and edge pumpkin models, contraction stability, and star-subtree realizations. (18 declarations; Reed & Wood 2011; Robertson, Seymour & Thomas 1994)
- *theorem, related* — Support equivalences between vertex and edge pumpkin models, contraction stability, and star-subtree realizations. (18 declarations; Reed & Wood 2011; Robertson, Seymour & Thomas 1994)
- *theorem, related* — Support equivalences between vertex and edge pumpkin models, contraction stability, and star-subtree realizations. (18 declarations; Reed & Wood 2011; Robertson, Seymour & Thomas 1994)
- *theorem, related* — Support equivalences between vertex and edge pumpkin models, contraction stability, and star-subtree realizations. (3 declarations; Reed & Wood 2011; Robertson, Seymour & Thomas 1994)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Reed & Wood 2011](https://doi.org/10.1016/j.ejc.2011.09.004), *Polynomial treewidth forces a large grid-like-minor*; [Robertson, Seymour & Thomas 1994](https://doi.org/10.1006/jctb.1994.1073), *Quickly Excluding a Planar Graph*


### Edge Pumpkin Packings, Hitting Sets, Duality, and Max-Degree Transfer

`PaperLib.Combinatorics.GraphMinor.PumpkinPacking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PumpkinPacking.lean) · 50 public theorems · 6 definitions · 590 lines

This module develops edge-disjoint packings and edge-hitting sets for subgraph models of the $r$-edge pumpkin multigraph $\theta_r$, weak edge duality, vertex-to-edge packing and cover transfer via `PaperLib.SimpleGraph.incidentEdges` and `SimpleGraph.maxDegree`, and the edge-Erdős–Pósa gap predicate on canonical `SimpleGraph` carriers (building on vertex packings and covers from `PaperLib.Combinatorics.GraphMinor.PumpkinVertexPacking`), all proved under standard Lean axioms:

1. **Isomorphism transfer of edge pumpkin models (`PaperLib.SimpleGraph.Iso.isEdgePumpkinModel_map_iff`)**: pushforward of `SimpleGraph.IsEdgePumpkinModel` along `G ≃g H`.
2. **Edge pumpkin packings (`PaperLib.SimpleGraph.IsEdgePumpkinPacking`, `PaperLib.SimpleGraph.pumpkinEdgePack`)**: pairwise edge-disjoint subgraph $\theta_r$-models, `BddAbove`/`Nonempty`-guarded supremum for `1 ≤ r`, vertex-to-edge packing bound `pumpkinVertexPack G r ≤ pumpkinEdgePack G r`, isomorphism invariance, and induced-subgraph monotonicity.
3. **Edge hitting sets and covers (`PaperLib.SimpleGraph.IsPumpkinEdgeHittingSet`, `PaperLib.SimpleGraph.pumpkinEdgeCover`)**: finite-set guarded infimum for `1 ≤ r`, weak edge duality `pumpkinEdgePack G r ≤ pumpkinEdgeCover G r`, and zero-pack iff zero-cover equivalence.
4. **Incident edges and max-degree cover transfer (`PaperLib.SimpleGraph.incidentEdges`, `PaperLib.SimpleGraph.pumpkinEdgeCover_le_maxDegree_mul_pumpkinVertexCover`)**: replacing each vertex in a hitting set by its incident edges gives `cover^e ≤ maxDegree * cover^v` for `1 ≤ r`.
5. **Edge-Erdős–Pósa gap (`PaperLib.SimpleGraph.IsEdgeErdosPosaGapForPumpkin`)**: universe-polymorphic application via `Finite.equivFin` and packing-or-covering dichotomy.

**Main declarations**

- `PaperLib.SimpleGraph.Iso.isEdgePumpkinModel_map_iff`.
- `PaperLib.SimpleGraph.IsEdgePumpkinPacking`, `PaperLib.SimpleGraph.isEdgePumpkinPacking_def`, `PaperLib.SimpleGraph.isEdgePumpkinPacking_iff`, `PaperLib.SimpleGraph.pumpkinEdgePack`, `PaperLib.SimpleGraph.pumpkinEdgePack_def`, `PaperLib.SimpleGraph.le_pumpkinEdgePack_iff`, `PaperLib.SimpleGraph.pumpkinVertexPack_le_pumpkinEdgePack`, `PaperLib.SimpleGraph.pumpkinEdgePack_induce_le`, `PaperLib.SimpleGraph.pumpkinEdgePack_induce_mono`.
- `PaperLib.SimpleGraph.IsPumpkinEdgeHittingSet`, `PaperLib.SimpleGraph.isPumpkinEdgeHittingSet_def`, `PaperLib.SimpleGraph.isPumpkinEdgeHittingSet_iff`, `PaperLib.SimpleGraph.isPumpkinEdgeHittingSet_edgeSet`, `PaperLib.SimpleGraph.pumpkinEdgeCover`, `PaperLib.SimpleGraph.pumpkinEdgeCover_def`, `PaperLib.SimpleGraph.pumpkinEdgePack_le_pumpkinEdgeCover`.
- `PaperLib.SimpleGraph.incidentEdges`, `PaperLib.SimpleGraph.incidentEdges_def`, `PaperLib.SimpleGraph.mem_incidentEdges_iff`, `PaperLib.SimpleGraph.incidentEdges_mono`, `PaperLib.SimpleGraph.incidentEdges_empty`, `PaperLib.SimpleGraph.incidentEdges_union`, `PaperLib.SimpleGraph.isPumpkinEdgeHittingSet_incidentEdges`, `PaperLib.SimpleGraph.ncard_incidentEdges_le_maxDegree_mul`, `PaperLib.SimpleGraph.pumpkinEdgeCover_le_maxDegree_mul_pumpkinVertexCover`.
- `PaperLib.SimpleGraph.IsEdgeErdosPosaGapForPumpkin`, `PaperLib.SimpleGraph.isEdgeErdosPosaGapForPumpkin_def`, `PaperLib.SimpleGraph.isEdgeErdosPosaGapForPumpkin_iff`, `PaperLib.SimpleGraph.IsEdgeErdosPosaGapForPumpkin.apply`, `PaperLib.SimpleGraph.IsEdgeErdosPosaGapForPumpkin.pack_or_cover`.

**Literature-linked results**

- *theorem, related* — Weak edge duality, packing monotonicity, and vertex-to-edge packing and cover transfer via maxDegree. (11 declarations; Reed & Wood 2011; Robertson, Seymour & Thomas 1994)
- *theorem, related* — Weak edge duality, packing monotonicity, and vertex-to-edge packing and cover transfer via maxDegree. (18 declarations; Reed & Wood 2011; Robertson, Seymour & Thomas 1994)
- *theorem, related* — Weak edge duality, packing monotonicity, and vertex-to-edge packing and cover transfer via maxDegree. (18 declarations; Reed & Wood 2011; Robertson, Seymour & Thomas 1994)
- *theorem, related* — Weak edge duality, packing monotonicity, and vertex-to-edge packing and cover transfer via maxDegree. (3 declarations; Reed & Wood 2011; Robertson, Seymour & Thomas 1994)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Reed & Wood 2011](https://doi.org/10.1016/j.ejc.2011.09.004), *Polynomial treewidth forces a large grid-like-minor*; [Robertson, Seymour & Thomas 1994](https://doi.org/10.1006/jctb.1994.1073), *Quickly Excluding a Planar Graph*


### Single-Pumpkin Treewidth Threshold (Reed–Wood Lemma 3.2)

`PaperLib.Combinatorics.GraphMinor.PumpkinTreewidth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PumpkinTreewidth.lean) · 7 public theorems · 2 definitions · 462 lines

This module proves the unconditional sharp single-pumpkin treewidth bound and Reed–Wood's Lemma 3.2 on finite simple graphs:

1. **Tree gluing across a bridge edge (`joinTreesAt`)**: attaching two finite trees along a single prescribed edge preserves `IsTree`, verified via `SimpleGraph.IsBridge`.
2. **Connected-frontier peeling**: for a finite simple graph `G` with `¬ G.HasPumpkinMinor r` (`1 ≤ r`), any connected core `C` and disjoint connected subgraph `W` have at most `r - 1` crossing edges, hence the frontier `N_C(W)` has cardinality at most `r - 1`. Peeling a pivot `w₀ ∈ W` adjacent to `C` (or arbitrary when the frontier is empty) yields a root bag `insert w₀ N_C(W)` of size at most `r` and strictly smaller connected components of `W \ {w₀}`, producing a tree decomposition of `G` of width at most `r - 1`.
3. **Treewidth threshold theorems**: `hasTreewidthLe_of_not_hasPumpkinMinor`, `treewidth_le_sub_one_of_not_hasPumpkinMinor`, `hasPumpkinMinor_of_le_treewidth`, `hasPumpkinMinor_of_two_mul_sub_one_le_treewidth`, and `treewidth_le_two_mul_sub_two_of_not_hasPumpkinMinor`, together with sharpness witnesses on `completeGraph (Fin 2)` and `completeGraph (Fin 3)`.

**Main declarations**

- `SimpleGraph.hasTreewidthLe_of_not_hasPumpkinMinor`: `¬ G.HasPumpkinMinor r → G.HasTreewidthLe (r - 1)` for `1 ≤ r`.
- `SimpleGraph.treewidth_le_sub_one_of_not_hasPumpkinMinor`: `¬ G.HasPumpkinMinor r → G.treewidth ≤ r - 1` for `1 ≤ r`.
- `SimpleGraph.hasPumpkinMinor_of_le_treewidth`: sharp threshold `r ≤ G.treewidth → G.HasPumpkinMinor r` for `1 ≤ r`.
- `SimpleGraph.hasPumpkinMinor_of_two_mul_sub_one_le_treewidth`: Reed–Wood Lemma 3.2 (`2 * r - 1 ≤ G.treewidth → G.HasPumpkinMinor r` for `1 ≤ r`).
- `SimpleGraph.treewidth_le_two_mul_sub_two_of_not_hasPumpkinMinor`: contrapositive bound `¬ G.HasPumpkinMinor r → G.treewidth ≤ 2 * r - 2` for `1 ≤ r`.

**Literature-linked results**

- *theorem, related* — Sharp single-pumpkin treewidth upper bound via bridge tree gluing and connected-frontier peeling, with K_2 and K_4 sharpness witnesses. (7 declarations; Reed & Wood 2011; Bollobás 1998; Robertson & Seymour 1986)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Reed & Wood 2011](https://doi.org/10.1016/j.ejc.2011.09.004), *Polynomial treewidth forces a large grid-like-minor*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Robertson & Seymour 1986](https://doi.org/10.1016/0196-6774(86)90023-4), *Graph minors. II. Algorithmic aspects of tree-width*


### Vertex Pumpkin Packings, Hitting Sets, Duality, and Separation Bounds

`PaperLib.Combinatorics.GraphMinor.PumpkinVertexPacking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/PumpkinVertexPacking.lean) · 49 public theorems · 5 definitions · 621 lines

This module develops vertex-disjoint packings and vertex-hitting sets for models of the $r$-edge pumpkin multigraph $\theta_r$, weak packing–covering duality, induced-subgraph packing monotonicity/additivity/insertion bounds, separation-triple cover subadditivity, and the vertex-Erdős–Pósa gap predicate on canonical `SimpleGraph` carriers:

1. **Connected-subset separation** (`SimpleGraph.Connected.subset_left_or_subset_right_of_no_edges`): a connected induced subgraph covered by two disjoint sets with no edges between them lies entirely in one side.
2. **Vertex pumpkin packings (`SimpleGraph.IsVertexPumpkinPacking`, `SimpleGraph.pumpkinVertexPack`)**: pairwise vertex-disjoint $\theta_r$-models, `BddAbove`/`Nonempty`-guarded supremum invariant, treewidth lower bound, isomorphism invariance, and induced-subgraph monotonicity, superadditivity, no-edge additivity (`1 ≤ r`), and single-vertex insertion bound.
3. **Vertex hitting sets and covers (`SimpleGraph.IsPumpkinVertexHittingSet`, `SimpleGraph.pumpkinVertexCover`)**: guarded infimum invariant, isomorphism invariance, weak vertex duality `pumpkinVertexPack ≤ pumpkinVertexCover`, and separation-triple subadditivity (`1 ≤ r`).
4. **Vertex-Erdős–Pósa gap (`SimpleGraph.IsVertexErdosPosaGapForPumpkin`)**: universe-polymorphic application via `Finite.equivFin` and packing-or-covering dichotomy.

**Main declarations**

- `SimpleGraph.Connected.subset_left_or_subset_right_of_no_edges`.
- `SimpleGraph.IsVertexPumpkinPacking`, `SimpleGraph.isVertexPumpkinPacking_def`, `SimpleGraph.isVertexPumpkinPacking_iff`, `SimpleGraph.pumpkinVertexPack`, `SimpleGraph.pumpkinVertexPack_def`, `SimpleGraph.le_pumpkinVertexPack_iff`, `SimpleGraph.one_le_pumpkinVertexPack_iff_hasPumpkinMinor`, `SimpleGraph.one_le_pumpkinVertexPack_of_le_treewidth`, `SimpleGraph.one_le_pumpkinVertexPack_of_two_mul_sub_one_le_treewidth`, `SimpleGraph.pumpkinVertexPack_induce_le`, `SimpleGraph.pumpkinVertexPack_induce_mono`, `SimpleGraph.pumpkinVertexPack_induce_add_le_union`, `SimpleGraph.pumpkinVertexPack_induce_union_eq_add_of_no_edges`, `SimpleGraph.pumpkinVertexPack_induce_insert_le`.
- `SimpleGraph.IsPumpkinVertexHittingSet`, `SimpleGraph.isPumpkinVertexHittingSet_def`, `SimpleGraph.isPumpkinVertexHittingSet_iff`, `SimpleGraph.isPumpkinVertexHittingSet_univ`, `SimpleGraph.pumpkinVertexCover`, `SimpleGraph.pumpkinVertexCover_def`, `SimpleGraph.pumpkinVertexPack_le_pumpkinVertexCover`, `SimpleGraph.pumpkinVertexCover_le_add_of_separation`.
- `SimpleGraph.IsVertexErdosPosaGapForPumpkin`, `SimpleGraph.isVertexErdosPosaGapForPumpkin_def`, `SimpleGraph.isVertexErdosPosaGapForPumpkin_iff`, `SimpleGraph.IsVertexErdosPosaGapForPumpkin.apply`, `SimpleGraph.IsVertexErdosPosaGapForPumpkin.pack_or_cover`.
- `SimpleGraph.exists_nontrivial_isVertexPumpkinPacking_and_not`, `SimpleGraph.exists_nontrivial_isPumpkinVertexHittingSet_and_not`.

**Literature-linked results**

- *theorem, related* — Connected-subset separation, weak vertex duality, induced-subgraph additivity, and separation-triple cover subadditivity. (8 declarations; Reed & Wood 2011; Chekuri & Chuzhoy 2016)
- *theorem, related* — Connected-subset separation, weak vertex duality, induced-subgraph additivity, and separation-triple cover subadditivity. (18 declarations; Reed & Wood 2011; Chekuri & Chuzhoy 2016)
- *theorem, related* — Connected-subset separation, weak vertex duality, induced-subgraph additivity, and separation-triple cover subadditivity. (18 declarations; Reed & Wood 2011; Chekuri & Chuzhoy 2016)
- *theorem, related* — Connected-subset separation, weak vertex duality, induced-subgraph additivity, and separation-triple cover subadditivity. (5 declarations; Reed & Wood 2011; Chekuri & Chuzhoy 2016)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Reed & Wood 2011](https://doi.org/10.1016/j.ejc.2011.09.004), *Polynomial treewidth forces a large grid-like-minor*; [Chekuri & Chuzhoy 2016](https://doi.org/10.1145/2820609), *Polynomial Bounds for the Grid-Minor Theorem*


### The Robertson–Seymour Graph Minor Well-Quasi-Ordering Theorem

`PaperLib.Combinatorics.GraphMinor.RobertsonSeymour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/RobertsonSeymour.lean) · 18 public theorems · 0 definitions · 403 lines

Flags: **1 megatheorem** (stated, not proved) · 15 results depend on megatheorems

This module formalizes the **Robertson–Seymour Graph Minor Theorem** (`megatheorem`) on the canonical skeleton space `Σ n : ℕ, SimpleGraph (Fin n)` together with unconditional base cases and sharpness witnesses under standard Lean axioms and its principal `@[megatheorem_corollary]` consequences:

1. **Base cases, concrete obstruction finiteness, and sharpness (under standard Lean axioms)**: `PaperLib.SimpleGraph.partiallyWellOrderedOn_pathGraph` (well-quasi-ordering of finite path graphs under `SimpleGraph.finMinorRel`), `PaperLib.SimpleGraph.finite_minorObstructionSet_isAcyclic`, and `PaperLib.SimpleGraph.not_exists_forbidden_minors_of_not_isMinorClosedPred` (demonstrating that minor-closedness is indispensable for forbidden-minor characterizations).
2. **Robertson–Seymour Graph Minor Theorem (`megatheorem`) and corollaries**: `PaperLib.SimpleGraph.wellQuasiOrdered_finMinorRel` together with `@[megatheorem_corollary]` consequences: `PaperLib.SimpleGraph.wellQuasiOrderedLE_finGraphIso` (exposed strictly as a `theorem`, never a global `instance`), universe-polymorphic sequence WQO (`PaperLib.SimpleGraph.exists_isMinor_of_seq`), infinite monotone subsequences (`PaperLib.SimpleGraph.exists_monotone_subseq_finMinorRel`), antichain finiteness (`PaperLib.SimpleGraph.finite_of_isAntichain_finMinorRel`, `PaperLib.SimpleGraph.finite_minimalObstructions_finGraphIso`), finite forbidden-minor bases (`PaperLib.SimpleGraph.finite_minorObstructionSet`, `PaperLib.SimpleGraph.exists_finset_minorObstructionSet`, `PaperLib.SimpleGraph.exists_finset_minimal_forbidden_minors`, `PaperLib.SimpleGraph.exists_finset_forbidden_minors_of_isMinorClosed`, `PaperLib.SimpleGraph.exists_finset_minimal_forbidden_minors_hasTreewidthLe`, `PaperLib.SimpleGraph.exists_finset_minimal_forbidden_minors_hasPathwidthLe`), descending chain stabilization (`PaperLib.SimpleGraph.exists_eq_of_antitone_isLowerSet_finGraphIso`, `PaperLib.SimpleGraph.exists_eq_of_antitone_isMinorClosed`, `PaperLib.SimpleGraph.exists_forall_ge_iff_of_antitone_isMinorClosedPred`), and countability of minor-closed classes (`PaperLib.SimpleGraph.countable_isMinorClosed`).

**Megatheorems (literature results taken as axioms)**

- `wellQuasiOrdered_finMinorRel` — Robertson–Seymour Graph Minor Well-Quasi-Ordering Theorem [Robertson & Seymour 2004; Lovász 2005]

**Main results**

- `PaperLib.SimpleGraph.partiallyWellOrderedOn_pathGraph`
- `PaperLib.SimpleGraph.finite_minorObstructionSet_isAcyclic`
- `PaperLib.SimpleGraph.not_exists_forbidden_minors_of_not_isMinorClosedPred`
- `PaperLib.SimpleGraph.wellQuasiOrdered_finMinorRel` (`megatheorem`)
- `PaperLib.SimpleGraph.wellQuasiOrderedLE_finGraphIso`
- `PaperLib.SimpleGraph.exists_isMinor_of_seq`
- `PaperLib.SimpleGraph.exists_monotone_subseq_finMinorRel`
- `PaperLib.SimpleGraph.finite_of_isAntichain_finMinorRel`
- `PaperLib.SimpleGraph.finite_minimalObstructions_finGraphIso`
- `PaperLib.SimpleGraph.finite_minorObstructionSet`
- `PaperLib.SimpleGraph.exists_finset_minorObstructionSet`
- `PaperLib.SimpleGraph.exists_finset_minimal_forbidden_minors`
- `PaperLib.SimpleGraph.exists_finset_forbidden_minors_of_isMinorClosed`
- `PaperLib.SimpleGraph.exists_finset_minimal_forbidden_minors_hasTreewidthLe`
- `PaperLib.SimpleGraph.exists_finset_minimal_forbidden_minors_hasPathwidthLe`
- `PaperLib.SimpleGraph.exists_eq_of_antitone_isLowerSet_finGraphIso`
- `PaperLib.SimpleGraph.exists_eq_of_antitone_isMinorClosed`
- `PaperLib.SimpleGraph.exists_forall_ge_iff_of_antitone_isMinorClosedPred`
- `PaperLib.SimpleGraph.countable_isMinorClosed`

**Literature-linked results**

- *theorem, exact match* — Formal statement of the Robertson–Seymour Graph Minor Theorem asserting well-quasi-ordering of finite simple graphs under the minor relation. (1 declaration; Robertson & Seymour 2004; Lovász 2005)
- *theorem, related* — Standard-axiom path well-quasi-ordering, acyclic minimal obstruction finiteness, and minor-closure counterexamples. (3 declarations; Robertson & Seymour 2004; Nash-Williams 1963)
- *theorem, close match* — Forbidden-minor finiteness, stabilization, and countability corollaries derived from the Robertson–Seymour Graph Minor Theorem. (15 declarations; Robertson & Seymour 2004; Bollobás 1998)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Robertson & Seymour 2004](https://doi.org/10.1016/j.jctb.2004.08.001), *Graph Minors. XX. Wagner's conjecture*; [Lovász 2005](https://doi.org/10.1090/s0273-0979-05-01088-8), *Graph minor theory*; [Nash-Williams 1963](https://doi.org/10.1017/s0305004100003844), *On well-quasi-ordering finite trees*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


### Vertex-Onto Contraction and Rooted Graph Minors

`PaperLib.Combinatorics.GraphMinor.RootedMinor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/RootedMinor.lean) · 38 public theorems · 8 definitions · 858 lines

This module develops explicit vertex-onto edge contraction and the theory of rooted graph minors on canonical `SimpleGraph` carriers across arbitrary universes under standard Lean axioms:

1. **Vertex-onto contraction (`SimpleGraph.contractVertexOnto`)**: Contracting vertex `v` onto `u` yields the simple graph on `{w : V // w ≠ v}` where distinct vertices `a, b` are adjacent iff `G.Adj a.1 b.1`, or `a.1 = u ∧ G.Adj v b.1`, or `b.1 = u ∧ G.Adj v a.1`. When `u ≠ v`, `SimpleGraph.contractVertexOnto G u v` is canonically isomorphic to `SimpleGraph.contractEdge G s(u, v)`, and when `G.Adj u v` it is a minor of `G`.
2. **Rooted minor models and rooted minors (`SimpleGraph.IsRootedMinorModel`, `SimpleGraph.IsRootedMinor`)**: Given root embeddings `rH : R ↪ W` and `rG : R ↪ V`, a rooted minor model is a connected branch-set minor model `B : W → Set V` satisfying `rG x ∈ B (rH x)` for all `x : R`. We establish disjointness-enforced unique root containment, reflexivity, transitivity, monotonicity in both arguments, graph isomorphism congruence, copy embeddings, and rooted vertex-onto contraction.
3. **Stepwise rooted minors (`SimpleGraph.IsRootedStepMinor`)**: The inductive relation generated by root-preserving copies and vertex-onto contractions avoiding the root set, together with its full equivalence to `SimpleGraph.IsRootedMinor` on finite graphs via rooted branch-excess induction.
4. **Subset-rooted minors and examples (`SimpleGraph.HasRootedMinor`)**: Specialization to a root subset `X : Set V`, plus positive and negative examples on `Fin 4` (including `K₂` rooted on opposite vertices of `cycleGraph 4`, failure of rooted `K₄` on `cycleGraph 4`, and a connected obstruction where `pathGraph 3` is an unrooted minor of `pathGraph 4` yet not a rooted minor under a transposed root embedding).

**Main declarations**

- `SimpleGraph.contractVertexOnto`, `SimpleGraph.contractVertexOntoIsoContractEdge`, `SimpleGraph.isMinor_contractVertexOnto`.
- `SimpleGraph.IsRootedMinorModel`, `SimpleGraph.IsRootedMinorModel.root_mem_iff`, `SimpleGraph.IsRootedMinorModel.refl`, `SimpleGraph.IsRootedMinorModel.comp`.
- `SimpleGraph.IsRootedMinor`, `SimpleGraph.IsRootedMinor.isMinor`, `SimpleGraph.IsRootedMinor.refl`, `SimpleGraph.IsRootedMinor.trans`, `SimpleGraph.isRootedMinor_of_copy`, `SimpleGraph.isRootedMinor_contractVertexOnto`.
- `SimpleGraph.IsRootedStepMinor`, `SimpleGraph.IsRootedStepMinor.isRootedMinor`, `SimpleGraph.isRootedMinor_iff_isRootedStepMinor`.
- `SimpleGraph.HasRootedMinor`, `SimpleGraph.HasRootedMinor.of_le_induce`, `SimpleGraph.hasRootedMinor_top_cycleGraph_four`, `SimpleGraph.not_hasRootedMinor_top_univ_cycleGraph_four`, `SimpleGraph.not_isRootedMinor_pathGraph_three_fin4`, `SimpleGraph.exists_hasRootedMinor_and_not_fin4`.

**Literature-linked results**

- *theorem, related* — Contraction-projection isomorphisms, minor monotonicity, and rooted-to-unrooted minor transfer theorems. (18 declarations; Robertson & Seymour 1995; Robertson, Seymour & Thomas 1994)
- *theorem, related* — Contraction-projection isomorphisms, minor monotonicity, and rooted-to-unrooted minor transfer theorems. (18 declarations; Robertson & Seymour 1995; Robertson, Seymour & Thomas 1994)
- *theorem, related* — Contraction-projection isomorphisms, minor monotonicity, and rooted-to-unrooted minor transfer theorems. (2 declarations; Robertson & Seymour 1995; Robertson, Seymour & Thomas 1994)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Robertson & Seymour 1995](https://doi.org/10.1006/jctb.1995.1006), *Graph Minors. XIII. The Disjoint Paths Problem*; [Robertson, Seymour & Thomas 1994](https://doi.org/10.1006/jctb.1994.1073), *Quickly Excluding a Planar Graph*


### Disjoint-Union and Partition Treewidth, 2/3-Balanced Separation Triples, and Isoperimetry

`PaperLib.Combinatorics.GraphMinor.SeparatorExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/SeparatorExpansion.lean) · 26 public theorems · 4 definitions · 958 lines

This module develops (under standard Lean axioms) treewidth bounds under disjoint sums and component-respecting vertex partitions, three-way $\frac{2}{3}$-balanced separation triples from treewidth, and vertex- and edge-isoperimetric upper bounds bridging `GraphMinor`, `Digraph.Isoperimetry`, and `ExpanderRouting`:

1. **Disjoint-union and partition treewidth bounds**:
- `SimpleGraph.IsTreeDecomposition.sum` and `SimpleGraph.IsTreeDecompositionOfWidthLe.sum` join tree decompositions of `G₁` and `G₂` via `SimpleGraph.attachTree` over arbitrary chosen roots, yielding `SimpleGraph.HasTreewidthLe.sum` and `SimpleGraph.treewidth_sum_le` (complementing `SimpleGraph.hasTreewidthLe_sum_iff` and `SimpleGraph.treewidth_sum` from `PaperLib.Combinatorics.GraphMinor.TTree`).
- `SimpleGraph.HasTreewidthLe.of_partition`, `SimpleGraph.treewidth_le_sup_of_partition`, and `SimpleGraph.treewidth_eq_sup_of_partition` recover treewidth bounds on `G` from a finite edge-respecting vertex partition `c : V → ι` (including empty `ι` or `V`).
2. **Three-way $\frac{2}{3}$-balanced separation triples**:
- `SimpleGraph.IsWeightedBalancedSeparator.exists_isSeparationTriple_two_thirds` and `SimpleGraph.exists_isSeparationTriple_two_thirds_le_treewidth_add_one` convert a $\frac{1}{2}$-weighted balanced vertex separator of size at most `G.treewidth + 1` into a separation triple `(A, X, B)` with `|A|, |B| ≤ 2|V|/3`.
3. **Vertex- and edge-isoperimetric bounds from treewidth and `ExpanderRouting` bridge**:
- `SimpleGraph.ncard_extBoundarySet_le_outCutArcCount`, `SimpleGraph.vertexIsoperimetric_le_edgeIsoperimetric`, `SimpleGraph.card_edgeBoundaryFinset_eq_outCutArcCount`, and `SimpleGraph.isEdgeExpander_iff_le_edgeIsoperimetric`.
- `SimpleGraph.IsWeightedBalancedSeparator.vertexIsoperimetric_le_four_mul_div`, `SimpleGraph.vertexIsoperimetric_le_four_mul_treewidth_add_one_div`, `SimpleGraph.edgeIsoperimetric_le_maxDegree_mul_four_treewidth_add_one_div`, `SimpleGraph.isoperimetric_treewidth_chain`, and the expander-treewidth lower bounds `SimpleGraph.IsEdgeExpander.le_maxDegree_mul_four_treewidth_add_one_div` and `SimpleGraph.IsEdgeExpander.card_mul_le_four_mul_maxDegree_mul_treewidth_add_one`.
4. **Concrete nontrivial witnesses**:
- Positive and negative witnesses on `Fin 2 ⊕ Fin 3`, `pathGraph 4`, `completeGraph (Fin 3)`, and `completeGraph (Fin 4)`, including sharpness of the $\frac{2}{3}$-separation bound against literal $|V|/3$ lower bounds.

**Main declarations**

- `SimpleGraph.IsTreeDecomposition.sum`, `SimpleGraph.IsTreeDecompositionOfWidthLe.sum`, `SimpleGraph.HasTreewidthLe.sum`, `SimpleGraph.treewidth_sum_le`
- `SimpleGraph.HasTreewidthLe.of_partition`, `SimpleGraph.treewidth_le_sup_of_partition`, `SimpleGraph.treewidth_eq_sup_of_partition`
- `SimpleGraph.IsWeightedBalancedSeparator.exists_isSeparationTriple_two_thirds`, `SimpleGraph.exists_isSeparationTriple_two_thirds_le_treewidth_add_one`
- `SimpleGraph.ncard_extBoundarySet_le_outCutArcCount`, `SimpleGraph.vertexIsoperimetric_le_edgeIsoperimetric`, `SimpleGraph.card_edgeBoundaryFinset_eq_outCutArcCount`, `SimpleGraph.isEdgeExpander_iff_le_edgeIsoperimetric`
- `SimpleGraph.IsWeightedBalancedSeparator.vertexIsoperimetric_le_four_mul_div`, `SimpleGraph.vertexIsoperimetric_le_four_mul_treewidth_add_one_div`, `SimpleGraph.edgeIsoperimetric_le_maxDegree_mul_four_treewidth_add_one_div`, `SimpleGraph.isoperimetric_treewidth_chain`, `SimpleGraph.IsEdgeExpander.le_maxDegree_mul_four_treewidth_add_one_div`, `SimpleGraph.IsEdgeExpander.card_mul_le_four_mul_maxDegree_mul_treewidth_add_one`
- Witnesses: `SimpleGraph.treewidth_sum_fin2_fin3_witness`, `SimpleGraph.exists_partition_treewidth_le_and_not_of_adj_crossing`, `SimpleGraph.pathGraph_four_isSeparationTriple_two_thirds`, `SimpleGraph.not_exists_isSeparationTriple_one_third_pathGraph_four`, `SimpleGraph.not_exists_isSeparationTriple_one_third_completeGraph_fin_three`, `SimpleGraph.completeGraph_fin4_isoperimetric_witness`, `SimpleGraph.pathGraph_four_isoperimetric_witness`

**Literature-linked results**

- *theorem, related* — Treewidth bounds for disjoint unions and component partitions, 2/3-balanced separation triples, and vertex-to-edge isoperimetric bounds. (18 declarations; Robertson & Seymour 1986; Dvořák & Norin 2018; Marx, O'Sullivan & Razgon 2013)
- *theorem, related* — Treewidth bounds for disjoint unions and component partitions, 2/3-balanced separation triples, and vertex-to-edge isoperimetric bounds. (8 declarations; Robertson & Seymour 1986; Dvořák & Norin 2018; Marx, O'Sullivan & Razgon 2013)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Robertson & Seymour 1986](https://doi.org/10.1016/0196-6774(86)90023-4), *Graph minors. II. Algorithmic aspects of tree-width*; [Dvořák & Norin 2018](https://doi.org/10.1016/j.jctb.2018.12.007), *Treewidth of graphs with balanced separations*; [Marx, O'Sullivan & Razgon 2013](https://doi.org/10.1145/2500119), *Finding small separators in linear time via treewidth reduction*


### Seymour's Conjecture on Biconnected Graphs of Large Pathwidth (Huynh–Joret–Micek–Wood)

`PaperLib.Combinatorics.GraphMinor.SeymourPathwidth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/SeymourPathwidth.lean) · 7 public theorems · 0 definitions · 247 lines

Flags: **1 megatheorem** (stated, not proved) · 3 results depend on megatheorems

This module formalizes the Huynh–Joret–Micek–Wood theorem resolving Seymour's conjecture on $2$-connected graphs of large pathwidth (`megatheorem`), together with base cases, sharpness of all three hypotheses under standard Lean axioms, and universe-polymorphic corollaries for `SimpleGraph.biconnectedPathwidth`:

1. **Base case and hypothesis sharpness under standard Lean axioms**:
- `pathwidth_le_one_of_isBiconnected_of_not_isMinor_completeGraph_fin3`: excluding $K_3$ on finite biconnected graphs forces pathwidth at most `1`.
- `not_exists_bound_pathwidth_dropping_isBiconnected`: `completeTernaryTree k` excludes $K_3$ (which is both an apex forest and outerplanar) yet has unbounded pathwidth when biconnectedness is omitted.
- `not_exists_bound_pathwidth_dropping_isOuterplanar`: `outerplanarDualTriangulation m` is biconnected and excludes the apex forest $K_{2,3}$ and non-outerplanar $K_4$, yet has unbounded pathwidth.
- `not_exists_bound_pathwidth_dropping_isApexForest`: `apexCompleteTernaryTree k` is biconnected and excludes non-apex-forest $K_4$ and outerplanar $K_3 \oplus K_3$, yet has unbounded pathwidth.
2. **Huynh–Joret–Micek–Wood Theorem (`megatheorem`) and corollaries**:
- `PaperLib.SimpleGraph.exists_pathwidth_bound_isBiconnected_fin` (`megatheorem`, Huynh–Joret–Micek–Wood 2020, *Combinatorica* **40**, 839–868, Theorem 1.3).
- `@[megatheorem_corollary]` consequences: `PaperLib.SimpleGraph.exists_pathwidth_bound_of_isBiconnected_of_not_isMinor`, `PaperLib.SimpleGraph.exists_biconnectedPathwidth_bound_of_not_isMinor`, and `PaperLib.SimpleGraph.exists_biconnectedPathwidth_bound_of_not_isMinor_omnivores`.

**Megatheorems (literature results taken as axioms)**

- `exists_pathwidth_bound_isBiconnected_fin` — Huynh–Joret–Micek–Wood Theorem (Seymour's Biconnected Pathwidth Conjecture) [Huynh, Joret, Micek & Wood 2020; Bienstock, Robertson, Seymour & Thomas 1991]

**Main declarations**

- `PaperLib.SimpleGraph.pathwidth_le_one_of_isBiconnected_of_not_isMinor_completeGraph_fin3`, `PaperLib.SimpleGraph.not_exists_bound_pathwidth_dropping_isBiconnected`, `PaperLib.SimpleGraph.not_exists_bound_pathwidth_dropping_isOuterplanar`, `PaperLib.SimpleGraph.not_exists_bound_pathwidth_dropping_isApexForest`.
- `PaperLib.SimpleGraph.exists_pathwidth_bound_isBiconnected_fin` (`megatheorem`).
- `PaperLib.SimpleGraph.exists_pathwidth_bound_of_isBiconnected_of_not_isMinor`, `PaperLib.SimpleGraph.exists_biconnectedPathwidth_bound_of_not_isMinor`, `PaperLib.SimpleGraph.exists_biconnectedPathwidth_bound_of_not_isMinor_omnivores`.

**Literature-linked results**

- *theorem, exact match* — Formal statement of the Huynh–Joret–Micek–Wood theorem resolving Seymour's conjecture on bounded pathwidth for biconnected graphs excluding an apex forest and an outerplanar graph. (1 declaration; Huynh, Joret, Micek & Wood 2020; Bienstock, Robertson, Seymour & Thomas 1991)
- *theorem, related* — Base pathwidth bound for K_3-minor-free biconnected graphs and sharpness witnesses showing necessity of biconnectivity, outerplanarity, and apex-forest hypotheses. (4 declarations; Huynh, Joret, Micek & Wood 2020; Bienstock, Robertson, Seymour & Thomas 1991)
- *theorem, close match* — Uniform biconnected pathwidth bound corollaries deduced from the Huynh–Joret–Micek–Wood theorem. (3 declarations; Huynh, Joret, Micek & Wood 2020; Bollobás 1998)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Huynh, Joret, Micek & Wood 2020](https://doi.org/10.1007/s00493-020-3941-3), *Seymour’s Conjecture on 2-Connected Graphs of Large Pathwidth*; [Bienstock, Robertson, Seymour & Thomas 1991](https://doi.org/10.1016/0095-8956(91)90068-u), *Quickly excluding a forest*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


### Seymour–Thomas Treewidth–Bramble Duality

`PaperLib.Combinatorics.GraphMinor.SeymourThomasDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/SeymourThomasDuality.lean) · 21 public theorems · 3 definitions · 991 lines

This module proves (under standard Lean axioms) the exact **Seymour–Thomas Theorem** characterizing treewidth via brambles on finite simple graphs, following the Menger-based inductive construction of Bellenbaum and Diestel (2002):

1. **Bramble-admissible tree decompositions (`SimpleGraph.IsBrambleAdmissible`)**: tree decompositions `(T, X)` in which every bag hitting every member of a bramble `ℬ` has cardinality at most `k`. Whenever every bramble in a finite graph `G` has order at most `k`, every bramble `ℬ` admits a finite `ℬ`-admissible tree decomposition of `G` (`SimpleGraph.IsBramble.exists_isBrambleAdmissible`), proved by reverse induction on `ℬ.ncard` using `SimpleGraph.exists_disjoint_paths_menger` to re-route hitting bags around a touching component.
2. **Seymour–Thomas Duality**: taking `ℬ = ∅` yields `SimpleGraph.hasTreewidthLe_of_forall_brambleOrder_le`, `SimpleGraph.hasTreewidthLe_iff_forall_brambleOrder_le`, `SimpleGraph.treewidth_le_iff_forall_brambleOrder_le`, `SimpleGraph.treewidth_add_one_eq_brambleNumber`, `SimpleGraph.treewidth_eq_brambleNumber_sub_one`, `SimpleGraph.exists_isBramble_brambleOrder_eq_treewidth_add_one`, `SimpleGraph.le_treewidth_iff_exists_isBramble`, and the bramble-number balanced separator theorem `SimpleGraph.exists_isWeightedBalancedSeparator_le_brambleNumber`.
3. **Classical Witnesses and Sharpness**: exact bramble numbers of complete graphs `completeGraph (Fin n)` (`n ≥ 1`), complete bipartite graphs `completeBipartiteGraph V W`, `K_{3,3}` (`tw(K_{3,3}) = 3`, `bn(K_{3,3}) = 4`), nontrivial finite forests (`bn(G) = 2`), characterization `G.brambleNumber = 1 ↔ G = ⊥`, and a nontrivial admissibility separation witness on `cycleGraph 4`.

**Main declarations**

- `SimpleGraph.IsBrambleAdmissible`, `SimpleGraph.isBrambleAdmissible_def`, `SimpleGraph.isBrambleAdmissible_iff`, `SimpleGraph.IsBrambleAdmissible.isTreeDecomposition`, `SimpleGraph.IsBrambleAdmissible.card_le_of_isBrambleCover`, `SimpleGraph.IsBramble.exists_isBrambleAdmissible`.
- `SimpleGraph.hasTreewidthLe_of_forall_brambleOrder_le`, `SimpleGraph.hasTreewidthLe_iff_forall_brambleOrder_le`, `SimpleGraph.treewidth_le_iff_forall_brambleOrder_le`, `SimpleGraph.treewidth_add_one_eq_brambleNumber`, `SimpleGraph.treewidth_eq_brambleNumber_sub_one`, `SimpleGraph.exists_isBramble_brambleOrder_eq_treewidth_add_one`, `SimpleGraph.le_treewidth_iff_exists_isBramble`, `SimpleGraph.exists_isWeightedBalancedSeparator_le_brambleNumber`.
- `SimpleGraph.brambleNumber_completeGraph_fin`, `SimpleGraph.brambleNumber_completeBipartiteGraph`, `SimpleGraph.brambleNumber_completeBipartiteGraph_fin`, `SimpleGraph.treewidth_completeBipartiteGraph_three_three`, `SimpleGraph.brambleNumber_completeBipartiteGraph_three_three`, `SimpleGraph.IsAcyclic.brambleNumber_eq_two`, `SimpleGraph.brambleNumber_eq_one_iff_eq_bot`, `SimpleGraph.exists_nontrivial_isBrambleAdmissible_and_not`.

**Literature-linked results**

- *theorem, related* — Proof of the Seymour-Thomas theorem equating treewidth + 1 to maximum bramble order via Bellenbaum-Diestel Menger induction. (2 declarations; Bellenbaum & Diestel 2002; Seymour & Thomas 1993)
- *theorem, related* — Proof of the Seymour-Thomas theorem equating treewidth + 1 to maximum bramble order via Bellenbaum-Diestel Menger induction. (18 declarations; Bellenbaum & Diestel 2002; Seymour & Thomas 1993)
- *theorem, related* — Proof of the Seymour-Thomas theorem equating treewidth + 1 to maximum bramble order via Bellenbaum-Diestel Menger induction. (1 declaration; Bellenbaum & Diestel 2002; Seymour & Thomas 1993)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bellenbaum & Diestel 2002](https://doi.org/10.1017/s0963548302005369), *Two Short Proofs Concerning Tree-Decompositions*; [Seymour & Thomas 1993](https://doi.org/10.1006/jctb.1993.1027), *Graph Searching and a Min-Max Theorem for Tree-Width*


### Depth-$r$ Brambles, $t$-Brambles, Tangles, and Touching-Set Distance Bounds

`PaperLib.Combinatorics.GraphMinor.ShallowMinor.Brambles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/ShallowMinor/Brambles.lean) · 78 public theorems · 6 definitions · 1,079 lines

This module develops bounded-depth (shallow) bramble invariants and touching-set metric bounds on `SimpleGraph`:

1. **Depth-`r` brambles (`PaperLib.SimpleGraph.IsShallowBramble`, `PaperLib.SimpleGraph.shallowBrambleNum`)**: brambles whose members each induce a subgraph of radius at most `r`, attainment, monotonicity, isomorphism invariance, and endpoints `shallowBrambleNum G ⊤ = brambleNumber G` and `shallowBrambleNum G 0 = G.cliqueNum`.
2. **Depth-`r` `t`-brambles (`PaperLib.SimpleGraph.IsShallowTBramble`, `PaperLib.SimpleGraph.shallowTBrambleNum`)**: depth-`r` brambles in which any `t` members intersect, arity antitonicity, and `shallowTBrambleNum G r 1 = shallowBrambleNum G r`.
3. **Depth-`r` tangles (`PaperLib.SimpleGraph.IsShallowTangle`, `PaperLib.SimpleGraph.shallowTangleNum`)**: depth-`r` brambles in which every triple either shares a vertex or meets a common edge of `G`, and `shallowTBrambleNum G r 3 ≤ shallowTangleNum G r` and `shallowTangleNum G r ≤ shallowBrambleNum G r`.
4. **Touching-set distance bounds**: uniform `3 * r + 1` and `4 * r + 1` bounds for touching radius-`≤ r` sets and unions of depth-`r` brambles.
5. **Concrete witnesses**: separations on `cycleGraph 4` and `completeGraph (Fin 3)`.

**Main definitions**

- `PaperLib.SimpleGraph.IsShallowBramble`, `PaperLib.SimpleGraph.shallowBrambleNum`.
- `PaperLib.SimpleGraph.IsShallowTBramble`, `PaperLib.SimpleGraph.shallowTBrambleNum`.
- `PaperLib.SimpleGraph.IsShallowTangle`, `PaperLib.SimpleGraph.shallowTangleNum`.

**Main results**

- `PaperLib.SimpleGraph.shallowBrambleNum_top_eq_brambleNumber`, `PaperLib.SimpleGraph.shallowBrambleNum_zero`.
- `PaperLib.SimpleGraph.shallowTBrambleNum_one_eq`, `PaperLib.SimpleGraph.shallowTBrambleNum_anti_arity`.
- `PaperLib.SimpleGraph.shallowTBrambleNum_three_le_shallowTangleNum`, `PaperLib.SimpleGraph.shallowTangleNum_le_shallowBrambleNum`.
- `PaperLib.SimpleGraph.edist_induce_le_three_mul_add_one_of_touches`, `PaperLib.SimpleGraph.edist_induce_compl_le_three_mul_add_one_of_touches`, `PaperLib.SimpleGraph.edist_induce_compl_le_four_mul_add_one_of_touches`, `PaperLib.SimpleGraph.radius_induce_sUnion_le_of_isShallowBramble`, `PaperLib.SimpleGraph.ediam_induce_sUnion_le_of_isShallowBramble`.

**Literature-linked results**

- *theorem, close match* — Radius monotonicity, endpoints at `r = 0` (clique number) and `r = ⊤` (classical bramble number), isomorphism invariance, and touching-set metric diameter bounds. (78 declarations; Nešetřil & Ossona de Mendez 2007; Robertson & Seymour 1991; Dvořák & Norin 2016)

**Sources**: [Nešetřil & Ossona de Mendez 2012](https://doi.org/10.1007/978-3-642-27875-4), *Sparsity*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Nešetřil & Ossona de Mendez 2007](https://doi.org/10.1016/j.ejc.2006.07.014), *Grad and classes with bounded expansion II. Algorithmic aspects*; [Robertson & Seymour 1991](https://doi.org/10.1016/0095-8956(91)90061-n), *Graph minors. X. Obstructions to tree-decomposition*; [Dvořák & Norin 2016](https://doi.org/10.1137/15m1017569), *Strongly Sublinear Separators and Polynomial Expansion*


### Shallow Graph Minors, Bounded/Polynomial Expansion, and Strong Coloring Numbers

`PaperLib.Combinatorics.GraphMinor.ShallowMinor.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/ShallowMinor/Defs.lean) · 110 public theorems · 11 definitions · 1,358 lines

Flags: 2 formalization caveats

This module develops bounded-depth (shallow) graph minors, bounded and polynomial expansion classes, and strong $r$-coloring numbers on `SimpleGraph`:

1. **Shallow minors and expansion (`PaperLib.SimpleGraph.IsShallowMinorModel`, `PaperLib.SimpleGraph.IsShallowMinor`, `PaperLib.SimpleGraph.HasShallowCliqueMinor`, `PaperLib.SimpleGraph.shallowCliqueNum`, `PaperLib.SimpleGraph.shallowEdgeDensity`, `PaperLib.SimpleGraph.shallowGridNum`, `PaperLib.SimpleGraph.HasBoundedExpansion`, `PaperLib.SimpleGraph.HasPolynomialExpansion`)**: branch-set minor models of induced radius at most `r`, monotonicity, isomorphism invariance, endpoints at `r = 0` and `r = ⊤`, and expansion classes.
2. **Strong $r$-coloring numbers (`PaperLib.SimpleGraph.strongReachable`, `PaperLib.SimpleGraph.orderStrongColoringNum`, `PaperLib.SimpleGraph.strongColoringNum`)**: walk/path equivalence, exact endpoints `r = 0` (`= 1`), `r = 1` (`= G.degeneracy + 1`), and `r = ⊤` (`= G.treewidth + 1`), and minimum-degree lower bound `G.minDegree + 1 ≤ strongColoringNum G r`.
3. **Concrete witnesses**: invariants and separation witnesses on `completeGraph (Fin n)`, `pathGraph 4`, `cycleGraph 4`, `Combinatorics.Grid.rectGridGraph 2 2`, forests, and `Set.univ`.

**Main definitions**

- `PaperLib.SimpleGraph.IsShallowMinorModel`, `PaperLib.SimpleGraph.IsShallowMinor`, `PaperLib.SimpleGraph.HasShallowCliqueMinor`, `PaperLib.SimpleGraph.shallowCliqueNum`, `PaperLib.SimpleGraph.shallowEdgeDensity`, `PaperLib.SimpleGraph.shallowGridNum`, `PaperLib.SimpleGraph.HasBoundedExpansion`, `PaperLib.SimpleGraph.HasPolynomialExpansion`.
- `PaperLib.SimpleGraph.strongReachable`, `PaperLib.SimpleGraph.orderStrongColoringNum`, `PaperLib.SimpleGraph.strongColoringNum`.

**Main results**

- `PaperLib.SimpleGraph.isShallowMinorModel_top_iff`, `PaperLib.SimpleGraph.isShallowMinor_top_iff`, `PaperLib.SimpleGraph.isShallowMinor_zero_iff_isContained`, `PaperLib.SimpleGraph.radius_induce_le_iff`, `PaperLib.SimpleGraph.HasPolynomialExpansion.hasBoundedExpansion`.
- `PaperLib.SimpleGraph.mem_strongReachable_iff_exists_walk`, `PaperLib.SimpleGraph.strongColoringNum_zero`, `PaperLib.SimpleGraph.strongColoringNum_one_eq_degeneracy_add_one`, `PaperLib.SimpleGraph.minDegree_add_one_le_strongColoringNum`, `PaperLib.SimpleGraph.strongColoringNum_top_eq_treewidth_add_one`.

**Literature-linked results**

- *theorem, exact match* — Depth monotonicity, transitivity Bounds, isomorphism invariance, polynomial-implies-bounded expansion, and strong `r`-reachability and strong `r`-coloring number characterizations. (110 declarations; Nešetřil & Ossona de Mendez 2007; Nešetřil & Ossona de Mendez 2008; Zhu 2008; Dvořák & Norin 2016)

**Sources**: [Nešetřil & Ossona de Mendez 2012](https://doi.org/10.1007/978-3-642-27875-4), *Sparsity*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Nešetřil & Ossona de Mendez 2007](https://doi.org/10.1016/j.ejc.2006.07.014), *Grad and classes with bounded expansion II. Algorithmic aspects*; [Nešetřil & Ossona de Mendez 2008](https://doi.org/10.1016/j.ejc.2007.11.019), *Grad and classes with bounded expansion III. Restricted graph homomorphism dualities*; [Zhu 2008](https://doi.org/10.1016/j.disc.2008.03.024), *Colouring graphs with bounded generalized colouring number*; [Dvořák & Norin 2016](https://doi.org/10.1137/15m1017569), *Strongly Sublinear Separators and Polynomial Expansion*


### Depth-$r$ $k$-Linked Sets and Well-Linked Sets

`PaperLib.Combinatorics.GraphMinor.ShallowMinor.Linkedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/ShallowMinor/Linkedness.lean) · 50 public theorems · 5 definitions · 830 lines

This module develops bounded-depth linkedness and well-linkedness invariants on `SimpleGraph`:

1. **Depth-`r` `k`-linked sets (`PaperLib.SimpleGraph.IsShallowLinkedSet`, `PaperLib.SimpleGraph.shallowLinkedness`)**: sets `S` where avoiding fewer than `k` vertices leaves a connected radius-`≤ r` subset capturing strictly more than half of `S`, together with the induced metric-ball equivalence for finite radii (`isShallowLinkedSet_nat_iff_metricBall`), monotonicity, and isomorphism invariance.
2. **Depth-`r` well-linked sets (`PaperLib.SimpleGraph.IsShallowWellLinked`, `PaperLib.SimpleGraph.shallowWellLinkedness`)**: sets `S` admitting length-`≤ r` paths in `G - Y` between equal-sized `A, B ⊆ S` whenever `Y.ncard < A.ncard`, walk/distance characterizations, and Menger's vertex-disjoint path equivalence at `r = ⊤` (`isShallowWellLinked_top_iff_disjoint_paths`).

**Main definitions**

- `PaperLib.SimpleGraph.IsShallowLinkedSet`, `PaperLib.SimpleGraph.shallowLinkedness`.
- `PaperLib.SimpleGraph.IsShallowWellLinked`, `PaperLib.SimpleGraph.shallowWellLinkedness`.

**Main results**

- `PaperLib.SimpleGraph.isShallowLinkedSet_nat_iff_metricBall`, `PaperLib.SimpleGraph.connected_and_radius_le_image_metricBall_induce`, `PaperLib.SimpleGraph.subset_image_metricBall_induce_of_radius_le`.
- `PaperLib.SimpleGraph.isShallowWellLinked_top_iff_disjoint_paths`, `PaperLib.SimpleGraph.isShallowWellLinked_nat_iff_edist`.

**Literature-linked results**

- *theorem, close match* — Induced metric-ball equivalence for finite radii, depth monotonicity, isomorphism invariance, and well-linkedness bridges to shallow separations and tangles. (50 declarations; Wulff-Nilsen 2011; Dvořák & Norin 2016; Robertson & Seymour 1991)

**Sources**: [Nešetřil & Ossona de Mendez 2012](https://doi.org/10.1007/978-3-642-27875-4), *Sparsity*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Wulff-Nilsen 2011](https://doi.org/10.1109/focs.2011.15), *Separator Theorems for Minor-Free and Shallow Minor-Free Graphs with Applications*; [Dvořák & Norin 2016](https://doi.org/10.1137/15m1017569), *Strongly Sublinear Separators and Polynomial Expansion*; [Robertson & Seymour 1991](https://doi.org/10.1016/0095-8956(91)90061-n), *Graph minors. X. Obstructions to tree-decomposition*


### Strongly One-Shallow Graph Minors and Center-Switching Lift to Odd Minors

`PaperLib.Combinatorics.GraphMinor.ShallowMinor.StronglyOneShallow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/ShallowMinor/StronglyOneShallow.lean) · 65 public theorems · 12 definitions · 728 lines

This module develops rooted star subgraphs and strongly `1`-shallow graph minors on top of `PaperLib.Combinatorics.GraphMinor.ShallowMinor.Defs` and `PaperLib.Combinatorics.SignedGraph.Minors`, together with their canonical center-switching lift to all-negative signed minors and odd clique minors:

1. **Shallow minor characterizations (`PaperLib.SimpleGraph.isShallowMinorModel_iff_exists_center`, `PaperLib.SimpleGraph.isShallowMinorModel_iff_exists_connected_subgraph`)**: equivalence of `PaperLib.SimpleGraph.IsShallowMinorModel H G r B` with central-vertex distance bounds and with connected spanning subgraphs `T ≤ G.induce (B x)` of radius at most `r`.
2. **Rooted stars and strongly `1`-shallow minors (`PaperLib.SimpleGraph.RootedStar`, `PaperLib.SimpleGraph.StronglyOneShallowBag`, `PaperLib.SimpleGraph.IsStronglyOneShallowMinorModel`, `PaperLib.SimpleGraph.IsStronglyOneShallowMinor`, `PaperLib.SimpleGraph.HasStronglyOneShallowCliqueMinor`)**: single-vertex bags and rooted star bags `(c, L)` with leaf-only inter-bag attachment sets, isomorphism invariance, downward clique-minor monotonicity, and finite-index builders.
3. **Center-switching lift to odd minors (`PaperLib.SimpleGraph.IsStronglyOneShallowMinor.isMinor_toAllNeg`, `PaperLib.SimpleGraph.IsStronglyOneShallowMinor.isOddMinor`, `PaperLib.SimpleGraph.HasStronglyOneShallowCliqueMinor.hasOddCliqueMinor`, `PaperLib.SimpleGraph.HasStronglyOneShallowCliqueMinor.le_oddHadwigerNumber`)**: switching `G.toAllNeg` on the union of designated star centers turns every strongly `1`-shallow minor model of `H` in `G` into a direct signed minor model of `H.toAllNeg` in `G.toAllNeg.switchSet U`, yielding `t ≤ G.oddHadwigerNumber` for strongly `1`-shallow `K_t`-minors on finite graphs.
4. **Singleton clique models and separation on `C_4`**: injective adjacency-preserving maps induce `0`-shallow and strongly `1`-shallow minor models via singleton bags (yielding `G.cliqueNum ≤ G.oddHadwigerNumber` on finite graphs), whereas `cycleGraph 4` contains `K_3` as a `1`-shallow minor yet admits no strongly `1`-shallow `K_3`-minor.

**Main definitions**

- `PaperLib.SimpleGraph.RootedStar`, `PaperLib.SimpleGraph.RootedStar.bagSet`, `PaperLib.SimpleGraph.RootedStar.map`.
- `PaperLib.SimpleGraph.StronglyOneShallowBag`, `PaperLib.SimpleGraph.StronglyOneShallowBag.ofFinsetStar`, `PaperLib.SimpleGraph.StronglyOneShallowBag.bagSet`, `PaperLib.SimpleGraph.StronglyOneShallowBag.attachSet`, `PaperLib.SimpleGraph.StronglyOneShallowBag.centerSet`, `PaperLib.SimpleGraph.StronglyOneShallowBag.map`.
- `PaperLib.SimpleGraph.IsStronglyOneShallowMinorModel`, `PaperLib.SimpleGraph.IsStronglyOneShallowMinor`, `PaperLib.SimpleGraph.HasStronglyOneShallowCliqueMinor`.

**Main results**

- `PaperLib.SimpleGraph.isShallowMinorModel_iff_exists_center`, `PaperLib.SimpleGraph.isShallowMinorModel_iff_exists_connected_subgraph`.
- `PaperLib.SimpleGraph.hasStronglyOneShallowCliqueMinor_of_fintype`, `PaperLib.SimpleGraph.hasStronglyOneShallowCliqueMinor_of_fintype_le`.
- `PaperLib.SimpleGraph.IsStronglyOneShallowMinorModel.isShallowMinorModel_one`, `PaperLib.SimpleGraph.IsStronglyOneShallowMinorModel.isMinorModel`, `PaperLib.SimpleGraph.IsStronglyOneShallowMinor.isShallowMinor_one`, `PaperLib.SimpleGraph.IsStronglyOneShallowMinor.isMinor`, `PaperLib.SimpleGraph.IsStronglyOneShallowMinorModel.isDirectMinorModel_toAllNeg_switchSet`, `PaperLib.SimpleGraph.IsStronglyOneShallowMinor.isMinor_toAllNeg`, `PaperLib.SimpleGraph.IsStronglyOneShallowMinor.isOddMinor`, `PaperLib.SimpleGraph.HasStronglyOneShallowCliqueMinor.hasOddCliqueMinor`, `PaperLib.SimpleGraph.HasStronglyOneShallowCliqueMinor.le_oddHadwigerNumber`.
- `PaperLib.SimpleGraph.IsStronglyOneShallowMinorModel.of_injective`, `PaperLib.SimpleGraph.IsStronglyOneShallowMinor.of_injective`, `PaperLib.SimpleGraph.IsShallowMinorModel.zero_of_injective`, `PaperLib.SimpleGraph.IsClique.hasStronglyOneShallowCliqueMinor`, `PaperLib.SimpleGraph.IsNClique.hasStronglyOneShallowCliqueMinor`, `PaperLib.SimpleGraph.hasStronglyOneShallowCliqueMinor_cliqueNum`, `PaperLib.SimpleGraph.cliqueNum_le_oddHadwigerNumber`, `PaperLib.SimpleGraph.isShallowMinor_one_completeGraph_three_cycleGraph_four`, `PaperLib.SimpleGraph.not_hasStronglyOneShallowCliqueMinor_three_cycleGraph_four`.

**Literature-linked results**

- *theorem, close match* — Central-vertex characterization of shallow minor models and canonical center-switching lift from strongly `1`-shallow minors to all-negative signed minors and odd clique minors. (65 declarations; Geelen, Gerards, Reed et al. 2009; Nešetřil & Ossona de Mendez 2007; Dvořák & Norin 2016)

**Sources**: [Nešetřil & Ossona de Mendez 2012](https://doi.org/10.1007/978-3-642-27875-4), *Sparsity*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Geelen, Gerards, Reed et al. 2009](https://doi.org/10.1016/j.jctb.2008.03.006), *On the odd-minor variant of Hadwiger's conjecture*; [Nešetřil & Ossona de Mendez 2007](https://doi.org/10.1016/j.ejc.2006.07.014), *Grad and classes with bounded expansion II. Algorithmic aspects*; [Dvořák & Norin 2016](https://doi.org/10.1137/15m1017569), *Strongly Sublinear Separators and Polynomial Expansion*


### Linear Decompositions of Societies and the Depth Bound

`PaperLib.Combinatorics.GraphMinor.SocietyLinearDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/SocietyLinearDecomp.lean) · 11 public theorems · 6 definitions · 436 lines

This module develops linear decompositions of graph societies and proves the sharp depth bound `S.depth ≤ 2 * k` for societies admitting a linear decomposition of adhesion at most `k`:

1. **Linear decompositions (`SimpleGraph.Society.LinearDecomposition`)**: linearizations of a society along `S.order`, induced vertex order `vertexAt`, `adhesionLe`, `widthLe`, and cut-induced graph separations (`isSeparation_cut`).
2. **Depth bound (`hasTransaction_le_two_mul`, `depth_le_two_mul`)**: any transaction in a society admitting a linear decomposition of adhesion at most `k` has order at most `2 * k`, and consequently `S.depth ≤ 2 * k` for finite `V`.
3. **Concrete $C_4$ witnesses**: $C_4$ with cyclic order `(0, 1, 2, 3)` (`cycleGraph4Society`) has no cross and admits an explicit linear decomposition (`cycleGraph4LinearDecomposition`) of adhesion at most `2`.

**Public declarations** (extracted from source; the module docstring lists none)

`LinearDecomposition`, `vertexAt`, `vertexAt_def`, `vertexAt_apply`, `vertexAt_mem_bag`, `adhesionLe`, `adhesionLe_iff`, `widthLe`, `widthLe_iff`, `isSeparation_cut`, `hasTransaction_le_two_mul`, `depth_le_two_mul`, `cycleGraph4Society`, `cycleGraph4Society_def`, `cycleGraph4Society_not_hasCross`, `cycleGraph4LinearDecomposition`, `cycleGraph4LinearDecomposition_adhesionLe_two`

**Literature-linked results**

- *theorem, related* — Cut-separation bounds, bounded transaction depth 2 * k for adhesion-k linear decompositions, and C_4 witnesses. (11 declarations; Robertson & Seymour 2003; Kawarabayashi, Thomas & Wollan 2018; Robertson & Seymour 1990)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Robertson & Seymour 2003](https://doi.org/10.1016/s0095-8956(03)00042-x), *Graph Minors. XVI. Excluding a non-planar graph*; [Kawarabayashi, Thomas & Wollan 2018](https://doi.org/10.1016/j.jctb.2017.09.006), *A new proof of the flat wall theorem*; [Robertson & Seymour 1990](https://doi.org/10.1016/0095-8956(90)90063-6), *Graph minors. IX. Disjoint crossed paths*


### Graph Bridges, Strip Societies, Nests, and Vortex Depth

`PaperLib.Combinatorics.GraphMinor.SocietyNest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/SocietyNest.lean) · 28 public theorems · 22 definitions · 594 lines

Flags: 2 formalization caveats

This module develops graph bridges, strip societies, nested grounded cycles, orthogonal linkages, and vortex depth on `SimpleGraph.Society`, `SimpleGraph.SigmaRendition`, and `SimpleGraph.CylindricalRendition`:

1. **Graph bridges and strip societies**: $H$-bridges (`SimpleGraph.IsGraphBridge`), isolated vertex subgraphs (`SimpleGraph.isolatedVertsSubgraph`), subgraph restrictions (`SimpleGraph.restrictSubgraphLe`), strip subgraphs (`SimpleGraph.Society.stripSubgraph`), strip societies (`SimpleGraph.Society.IsStripSociety`), and isolated, separating, flat, and even-faced transactions.
2. **Nests, cozy nests, orthogonal linkages, and vortex depth**: grounded nested cycles (`SimpleGraph.Nest`), even-faced cylindrical renditions (`SimpleGraph.CylindricalRendition.IsEvenFaced`), cycle paths (`SimpleGraph.IsCyclePath`), sticking-out predicates, cozy nests, orthogonal radial linkages and transactions, vortex societies, and vortex/rendition depth.
3. **Concrete witnesses**: positive and negative witnesses on small finite complete graphs for `SimpleGraph.IsGraphBridge` and `SimpleGraph.IsCyclePath`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsGraphBridge`, `isGraphBridge_iff`, `isolatedVertsSubgraph`, `isolatedVertsSubgraph_verts`, `isolatedVertsSubgraph_adj`, `restrictSubgraphLe`, `restrictSubgraphLe_verts`, `restrictSubgraphLe_adj`, `boundaryPathVerts`, `mem_boundaryPathVerts_iff`, `pathsSubgraph`, `pathsSubgraph_def`, `stripSubgraph`, `stripSubgraph_def`, `pathsSubgraph_le_stripSubgraph`, `IsStripSociety`, `isStripSociety_iff`, `IsIsolatedTransaction`, `isIsolatedTransaction_iff`, `IsSeparatingTransaction`, `isSeparatingTransaction_iff`, `IsFlatTransaction`, `isFlatTransaction_iff`, `IsEvenFacedTransaction`, `isEvenFacedTransaction_iff`, `Nest`, `CylindricalRendition.IsEvenFaced`, `CylindricalRendition.isEvenFaced_iff`, `IsCyclePath`, `isCyclePath_iff`, `Nest.SticksOutTowards`, `Nest.sticksOutTowards_iff`, `Nest.SticksOutAway`, `Nest.sticksOutAway_iff`, `Nest.IsCozy`, `Nest.isCozy_iff`, `IsOrthogonalRadialLinkage`, `isOrthogonalRadialLinkage_iff`, `Society.IsOrthogonalTransaction`, `Society.isOrthogonalTransaction_iff` …

**Literature-linked results**

- *theorem, related* — Orthogonal linkage invariants, strip-society structure, and vortex depth bounds on cylindrical renditions. (18 declarations; Robertson & Seymour 2003; Kawarabayashi, Thomas & Wollan 2018; Robertson & Seymour 1988)
- *theorem, related* — Orthogonal linkage invariants, strip-society structure, and vortex depth bounds on cylindrical renditions. (10 declarations; Robertson & Seymour 2003; Kawarabayashi, Thomas & Wollan 2018; Robertson & Seymour 1988)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Robertson & Seymour 2003](https://doi.org/10.1016/s0095-8956(03)00042-x), *Graph Minors. XVI. Excluding a non-planar graph*; [Kawarabayashi, Thomas & Wollan 2018](https://doi.org/10.1016/j.jctb.2017.09.006), *A new proof of the flat wall theorem*; [Robertson & Seymour 1988](https://doi.org/10.1016/0095-8956(88)90070-6), *Graph minors. VII. Disjoint paths on a surface*


### Graph Societies, Cyclic Orderings, Transactions, and Renditions

`PaperLib.Combinatorics.GraphMinor.SocietyTransaction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/SocietyTransaction.lean) · 56 public theorems · 27 definitions · 716 lines

This module develops the foundational theory of graph societies, crosses, segments, transactions, and cylindrical renditions on canonical `SimpleGraph` and `SigmaRendition` carriers:

1. **Cyclic orderings and segments (`SimpleGraph.CyclicOrder`)**: finite cyclic orderings on a vertex subset $V(\Omega) \subseteq V$, modular cyclic distance, 4-point and $m$-point cyclic orderings, segments, 4-segment partitions, and oriented segment traversals.
2. **Societies, crosses, transactions, and depth (`SimpleGraph.Society`)**: crosses, transactions, minimal end segments, monotone/planar/crosscap/handle transactions, exposed and unexposed transactions relative to a $\Sigma$-rendition, and society depth.
3. **Society renditions and cylindrical renditions (`SimpleGraph.SocietyRendition`, `SimpleGraph.CylindricalRendition`)**: society renditions along a boundary circle and cylindrical renditions on `Surface.unitClosedDisk` with breadth `1`.
4. **Concrete witnesses**: `SimpleGraph.finCyclicOrder` on `Fin n` and $K_4$ with cyclic order `(0, 1, 2, 3)` (`SimpleGraph.completeGraph4Society`), which has a cross, a transaction of order `2`, and exact depth `2`.

**Public declarations** (extracted from source; the module docstring lists none)

`CyclicOrder`, `vertexSet`, `vertexSet_def`, `mem_vertexSet_iff`, `cdist`, `cdist_def`, `cdist_lt`, `cdist_self`, `cdist_of_le`, `cdist_of_lt`, `cdist_eq_zero_iff`, `cdist_pos_iff`, `cdist_add_symm`, `cdist_sub_of_le`, `cdist_rev`, `OccursInOrder`, `occursInOrder_iff`, `OccursInOrder.four_le`, `OccursInOrder.rotate`, `AppearsInOrder`, `appearsInOrder_iff`, `IsSegment`, `isSegment_iff`, `isSegment_empty`, `isSegment_vertexSet`, `segment`, `segment_def`, `mem_segment_iff`, `vertex_mem_segment_iff`, `isSegment_segment`, `IsFourPart`, `isFourPart_iff`, `InSegmentOrder`, `inSegmentOrder_iff`, `TraversesSegment`, `traversesSegment_iff`, `Society`, `vertexSet`, `vertexSet_def`, `mem_vertexSet_iff` …

**Literature-linked results**

- *theorem, related* — Transaction cardinality bounds, cyclic-distance properties, and non-planar crossing obstructions in graph societies. (18 declarations; Robertson & Seymour 2003; Kawarabayashi, Thomas & Wollan 2018; Robertson & Seymour 1990)
- *theorem, related* — Transaction cardinality bounds, cyclic-distance properties, and non-planar crossing obstructions in graph societies. (18 declarations; Robertson & Seymour 2003; Kawarabayashi, Thomas & Wollan 2018; Robertson & Seymour 1990)
- *theorem, related* — Transaction cardinality bounds, cyclic-distance properties, and non-planar crossing obstructions in graph societies. (18 declarations; Robertson & Seymour 2003; Kawarabayashi, Thomas & Wollan 2018; Robertson & Seymour 1990)
- *theorem, related* — Transaction cardinality bounds, cyclic-distance properties, and non-planar crossing obstructions in graph societies. (2 declarations; Robertson & Seymour 2003; Kawarabayashi, Thomas & Wollan 2018; Robertson & Seymour 1990)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Robertson & Seymour 2003](https://doi.org/10.1016/s0095-8956(03)00042-x), *Graph Minors. XVI. Excluding a non-planar graph*; [Kawarabayashi, Thomas & Wollan 2018](https://doi.org/10.1016/j.jctb.2017.09.006), *A new proof of the flat wall theorem*; [Robertson & Seymour 1990](https://doi.org/10.1016/0095-8956(90)90063-6), *Graph minors. IX. Disjoint crossed paths*


### Incident Split Contractions and Cycle-Chord Minor Models

`PaperLib.Combinatorics.GraphMinor.SplitSlideEscape` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/SplitSlideEscape.lean) · 10 public theorems · 9 definitions · 1,169 lines

This module defines the vertex-sliding graph operation `splitSlide` obtained by contracting an incident split edge in `SimpleGraph.fourSplit`, proves the degree-4 terminal escape lemmas on cycle squares `cyclePowerGraph n 2` (`7 ≤ n`) and triangle-free cubic line graphs, and constructs the `K₃,₃` minor obstruction in `splitSlide H v₀ P Q x₀` from any alternating quadruple along a peripheral facial link cycle around `v₀`.

**Public declarations** (extracted from source; the module docstring lists none)

`splitSlide`, `isoContractEdge`, `fourSplitIncidentContractIso`, `cyclePowerFiveIsoK5`

**Sources**: [Martinov 1982](https://doi.org/10.1002/jgt.3190060310), *Uncontractable 4‐connected graphs*


### Elementary Subcubic Wall Graphs and Treewidth Wall Forcing

`PaperLib.Combinatorics.GraphMinor.SubcubicSubdivisionWall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/SubcubicSubdivisionWall.lean) · 28 public theorems · 3 definitions · 838 lines

Flags: 2 results depend on megatheorems

This module formalizes the canonical elementary wall graph $W_n$ of order $n$ on a finite subtype of $\mathrm{Fin}\,(n + 1) \times \mathrm{Fin}\,(2n + 2)$, establishes its subcubic degree bounds, connectedness, bidirectional minor relationships with rectangular grids, Chuzhoy–Tan treewidth forcing of a subdivision (topological minor) of $W_n$, and concrete witnesses on $W_2$:

1. **Elementary wall graph (`PaperLib.SimpleGraph.IsWallVertex`, `PaperLib.SimpleGraph.WallVertex`, `PaperLib.SimpleGraph.wallGraph`)**: obtained from the $(n+1) \times (2n+2)$ rectangular grid by deleting the top-right corner $(0, 2n+1)$ and bottom-left corner $(n, 0)$ and retaining vertical edges between rows $i$ and $i+1$ precisely in columns $j$ with $i + j$ even. It is empty for $n = 0$ (`PaperLib.SimpleGraph.isEmpty_wallVertex_zero`) and nonempty for $n \ge 1$ (`PaperLib.SimpleGraph.wallGraph_nonempty`).
2. **Degree bounds and connectedness**: every vertex of $W_n$ has degree at most $3$ for all $n \in \mathbb{N}$ (`PaperLib.SimpleGraph.wallGraph_degree_le_three`); for even $n \ge 2$, every vertex has degree in $\{2, 3\}$ (`PaperLib.SimpleGraph.two_le_wallGraph_degree_of_even`, `PaperLib.SimpleGraph.wallGraph_degree_bounds_of_even`); and for $n \ge 1$, $W_n$ is connected (`PaperLib.SimpleGraph.wallGraph_connected`).
3. **Grid minor relations**: $W_n$ embeds as a minor of `rectGridGraph (n + 1) (2 * n + 2)` (`PaperLib.SimpleGraph.wallGraph_isMinor_rectGridGraph`) and hence of `rectGridGraph (2 * n + 2) (2 * n + 2)` (`PaperLib.SimpleGraph.wallGraph_isMinor_square_rectGridGraph`) via `PaperLib.SimpleGraph.rectGridGraph_le_isMinor`. Conversely, for even $n \ge 2$, contracting horizontal pairs $\{2k, 2k+1\}$ yields `rectGridGraph (n + 1) (n + 1)` as a minor of $W_n$ (`PaperLib.SimpleGraph.isMinor_rectGridGraph_of_even_wallGraph`).
4. **Subcubic wall subdivision forcing**: combining subcubic minor-topological equivalence with the Chuzhoy–Tan Excluded Grid theorem (`@[megatheorem_corollary]`) shows that sufficiently large treewidth forces a topological minor (subdivision) of $W_n$ (`PaperLib.SimpleGraph.exists_treewidth_bound_isTopologicalMinor_wallGraph`, `PaperLib.SimpleGraph.exists_poly_treewidth_bound_isTopologicalMinor_wallGraph`), alongside standard-axiom conditional transfers (`PaperLib.SimpleGraph.isTopologicalMinor_wallGraph_of_isMinor_rectGridGraph`, `PaperLib.SimpleGraph.isTopologicalMinor_wallGraph_of_isExcludedGridBound`).
5. **Concrete witnesses on $W_2$ and acyclicity obstructions**: standard-axiom proofs for $W_2$ degree bounds, connectedness, $3 \times 3$ grid minor, $6$-cycle existence for $n \ge 2$ (`PaperLib.SimpleGraph.exists_isCycle_six_wallGraph`), and non-containment of $W_n$ as a topological minor of any acyclic graph (`PaperLib.SimpleGraph.not_isTopologicalMinor_wallGraph_of_isAcyclic`, `PaperLib.SimpleGraph.not_isTopologicalMinor_wallGraph_two_of_isAcyclic`).

**Main declarations**

- `PaperLib.SimpleGraph.IsWallVertex`, `PaperLib.SimpleGraph.isWallVertex_def`, `PaperLib.SimpleGraph.isWallVertex_iff`, `PaperLib.SimpleGraph.instDecidablePredIsWallVertex`, `PaperLib.SimpleGraph.WallVertex`, `PaperLib.SimpleGraph.instFintypeWallVertex`
- `PaperLib.SimpleGraph.wallGraph`, `PaperLib.SimpleGraph.wallGraph_def`, `PaperLib.SimpleGraph.wallGraph_adj`, `PaperLib.SimpleGraph.instDecidableRelWallGraphAdj`, `PaperLib.SimpleGraph.isEmpty_wallVertex_zero`, `PaperLib.SimpleGraph.wallGraph_nonempty`
- `PaperLib.SimpleGraph.wallGraph_degree_le_three`, `PaperLib.SimpleGraph.two_le_wallGraph_degree_of_even`, `PaperLib.SimpleGraph.wallGraph_degree_bounds_of_even`, `PaperLib.SimpleGraph.wallGraph_connected`
- `PaperLib.SimpleGraph.wallGraph_isMinor_rectGridGraph`, `PaperLib.SimpleGraph.rectGridGraph_le_isMinor`, `PaperLib.SimpleGraph.wallGraph_isMinor_square_rectGridGraph`, `PaperLib.SimpleGraph.isMinor_rectGridGraph_of_even_wallGraph`
- `PaperLib.SimpleGraph.isTopologicalMinor_wallGraph_of_isMinor_rectGridGraph`, `PaperLib.SimpleGraph.isTopologicalMinor_wallGraph_of_isExcludedGridBound`, `PaperLib.SimpleGraph.exists_treewidth_bound_isTopologicalMinor_wallGraph`, `PaperLib.SimpleGraph.exists_poly_treewidth_bound_isTopologicalMinor_wallGraph`
- `PaperLib.SimpleGraph.wallGraph_two_degree_le_three`, `PaperLib.SimpleGraph.two_le_wallGraph_two_degree`, `PaperLib.SimpleGraph.wallGraph_two_degree_bounds`, `PaperLib.SimpleGraph.wallGraph_two_connected`, `PaperLib.SimpleGraph.isMinor_rectGridGraph_three_wallGraph_two`, `PaperLib.SimpleGraph.exists_isCycle_six_wallGraph`, `PaperLib.SimpleGraph.not_isAcyclic_wallGraph`, `PaperLib.SimpleGraph.not_isAcyclic_wallGraph_two`, `PaperLib.SimpleGraph.not_isTopologicalMinor_wallGraph_of_isAcyclic`, `PaperLib.SimpleGraph.not_isTopologicalMinor_wallGraph_two_of_isAcyclic`

**Literature-linked results**

- *theorem, related* — Subcubic degree bounds, connectedness, bidirectional wall-minor equivalences, and W_2 sharpness witnesses. (4 declarations; Chuzhoy & Tan 2021; Robertson & Seymour 1986)
- *theorem, related* — Subcubic degree bounds, connectedness, bidirectional wall-minor equivalences, and W_2 sharpness witnesses. (18 declarations; Chuzhoy & Tan 2021; Robertson & Seymour 1986)
- *theorem, related* — Subcubic degree bounds, connectedness, bidirectional wall-minor equivalences, and W_2 sharpness witnesses. (4 declarations; Chuzhoy & Tan 2021; Robertson & Seymour 1986)
- *theorem, close match* — Wall topological-minor treewidth forcing corollaries via the polynomial excluded-grid theorem. (2 declarations; Chuzhoy & Tan 2021; Chekuri & Chuzhoy 2016)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Chuzhoy & Tan 2021](https://doi.org/10.1016/j.jctb.2020.09.010), *Towards tight(er) bounds for the Excluded Grid Theorem*; [Robertson & Seymour 1986](https://doi.org/10.1016/0095-8956(86)90030-4), *Graph minors. V. Excluding a planar graph*; [Chekuri & Chuzhoy 2016](https://doi.org/10.1145/2820609), *Polynomial Bounds for the Grid-Minor Theorem*


### Subdivisions and Topological Minor Basics

`PaperLib.Combinatorics.GraphMinor.Subdivision.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/Subdivision/Basic.lean) · 31 public theorems · 6 definitions · 847 lines

This module develops the foundational theory of elementary edge subdivisions, topological minor models (subdivision embeddings), and the topological minor relation on `SimpleGraph`, establishing their preorder structure, contraction recovery, minor domination, and open-neighborhood / degree monotonicity at branch vertices:

1. **Topological minor models, topological minors, and elementary edge subdivisions (`SimpleGraph.IsTopologicalMinorModel`, `SimpleGraph.IsTopologicalMinor`, `SimpleGraph.subdivideEdge`)**: realizations of a pattern graph `H` inside a host graph `G` via an injective branch-vertex map and pairwise internally vertex-disjoint simple paths (including canonical symmetrization of directed edge-path assignments via `SimpleGraph.IsTopologicalMinorModel.of_unsymmetrized`), together with the elementary edge subdivision `G.subdivideEdge e` on `V ⊕ Unit`.
2. **Preorder structure, subdivision contractions, and minor domination**: topological minor containment from subgraph copies (`SimpleGraph.Copy.isTopologicalMinor`, `SimpleGraph.IsContained.isTopologicalMinor`), reflexivity, isomorphism invariance on both sides, topological minor embedding into elementary edge subdivisions (`SimpleGraph.Adj.isTopologicalMinor_subdivideEdge`) and contraction-recovery isomorphism (`SimpleGraph.map_subdivideEdge_elim`, `SimpleGraph.subdivideEdgeQuotientIso`), full transitivity (`SimpleGraph.IsTopologicalMinor.trans`) by concatenating simple path realizations, implication to connected branch-set minors (`SimpleGraph.IsTopologicalMinorModel.isMinor`, `SimpleGraph.IsTopologicalMinor.isMinor`), and open-neighborhood / degree monotonicity at branch vertices (`SimpleGraph.IsTopologicalMinorModel.neighborSetEmbedding`, `SimpleGraph.IsTopologicalMinorModel.encard_neighborSet_le`, `SimpleGraph.IsTopologicalMinorModel.ncard_neighborSet_le`, `SimpleGraph.IsTopologicalMinorModel.degree_le`).

**Main declarations**

- `SimpleGraph.IsTopologicalMinorModel`, `SimpleGraph.IsTopologicalMinor`: topological minor models and the topological minor relation, together with `SimpleGraph.isTopologicalMinorModel_def`, `SimpleGraph.isTopologicalMinorModel_iff`, `SimpleGraph.IsTopologicalMinorModel.injective`, `SimpleGraph.IsTopologicalMinorModel.of_unsymmetrized`, `SimpleGraph.isTopologicalMinor_def`, and `SimpleGraph.isTopologicalMinor_iff`.
- `SimpleGraph.subdivideEdge`: elementary edge subdivision on `V ⊕ Unit`, together with `SimpleGraph.subdivideEdge_def`, `SimpleGraph.subdivideEdge_adj_inl_inl`, `SimpleGraph.subdivideEdge_adj_inl_inr`, `SimpleGraph.subdivideEdge_adj_inr_inl`, and `SimpleGraph.subdivideEdge_adj_inr_inr`.
- `SimpleGraph.Copy.isTopologicalMinorModel`, `SimpleGraph.Copy.isTopologicalMinor`, `SimpleGraph.IsContained.isTopologicalMinor`, `SimpleGraph.IsTopologicalMinor.refl`, `SimpleGraph.Iso.isTopologicalMinor_congr_left`, `SimpleGraph.Iso.isTopologicalMinor_congr_right`: subgraph containment, reflexivity, and isomorphism invariance.
- `SimpleGraph.Adj.isTopologicalMinorModel_subdivideEdge`, `SimpleGraph.Adj.isTopologicalMinor_subdivideEdge`, `SimpleGraph.map_subdivideEdge_elim`, `SimpleGraph.subdivideEdgeQuotientIso`, `SimpleGraph.subdivideEdgeQuotientIso_apply_mk`, `SimpleGraph.subdivideEdgeQuotientIso_symm_apply`: subdivision embeddings and contraction recovery.
- `SimpleGraph.IsTopologicalMinorModel.comp`, `SimpleGraph.IsTopologicalMinor.trans`: composition and transitivity of topological minors.
- `SimpleGraph.IsTopologicalMinorModel.isMinor`, `SimpleGraph.IsTopologicalMinor.isMinor`, `SimpleGraph.IsTopologicalMinorModel.neighborSetEmbedding`, `SimpleGraph.IsTopologicalMinorModel.neighborSetEmbedding_apply_coe`, `SimpleGraph.IsTopologicalMinorModel.encard_neighborSet_le`, `SimpleGraph.IsTopologicalMinorModel.ncard_neighborSet_le`, `SimpleGraph.IsTopologicalMinorModel.degree_le`, `SimpleGraph.not_isTopologicalMinor_completeGraph_fin2_bot_fin2`: minor domination, branch-vertex degree bounds, and negative witness.

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Kuratowski 1930](https://doi.org/10.4064/fm-15-1-271-283), *Sur le problème des courbes gauches en Topologie*; [Robertson & Seymour 1995](https://doi.org/10.1006/jctb.1995.1006), *Graph Minors. XIII. The Disjoint Paths Problem*; [Wagner 1937](https://doi.org/10.1007/bf01594196), *Über eine Eigenschaft der ebenen Komplexe*


### Edge Subdivisions, Bounded Induced Subdivisions, and Small-Order Bridges

`PaperLib.Combinatorics.GraphMinor.Subdivision.Bounded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/Subdivision/Bounded.lean) · 40 public theorems · 0 definitions · 819 lines

Develops elementary edge subdivisions, universal complete-graph bounds, exact small-order characterizations, and concrete separation witnesses on top of `PaperLib.Combinatorics.GraphMinor.Subdivision.Induced`:

1. **Elementary edge subdivisions (`SimpleGraph.subdivideEdge`)**: embedding `G` as an induced subdivision of `G.subdivideEdge s(u, v)` (`Adj.isInducedSubdivisionModelWith_subdivideEdge`, `Adj.isBoundedInducedSubdivision_subdivideEdge`, `Adj.isRelInducedSubdivision_subdivideEdge`), subdivision bound increment (`IsBoundedInducedSubdivision.subdivideEdge_add_one`), and preservation of `CliqueFree t` for `4 ≤ t` (`CliqueFree.subdivideEdge`).
2. **Exact bounds and universal `K_t` / `K₂` / `C₃` / `P₄` bridges**: exact characterizations at `⊥`, `q < 2`, `(1, 1)`, and self-relative `(H, H)`; universal finite-pattern containment in `K_t` for `2 ≤ p` (`IsBoundedInducedSubdivision.of_completeGraph_fin`, `IsBoundedInducedSubdivisionFree.completeGraph_fin_of_natCard_le`); `CliqueFree` bridges; exact induced-path and chordless-cycle equivalences for `K₂` and `C₃` (`cycleGraph n` for `n ≥ 3`, `IsAcyclic` exclusion, `pathGraph 4` bridges).
3. **Nontrivial witnesses**: positive and negative witnesses on `K₂`, `K₃`, `P₃`, `P₄`, `C₅`, `C₆`, `⊥` on `Fin 2` (sharpness of `2 ≤ p`), and `subdivideEdge` on `K₃`.

**Main declarations**

- `SimpleGraph.Adj.isInducedSubdivisionModelWith_subdivideEdge`, `SimpleGraph.Adj.isInducedSubdivision_subdivideEdge`, `SimpleGraph.Adj.isBoundedInducedSubdivision_subdivideEdge`, `SimpleGraph.Adj.isRelInducedSubdivision_subdivideEdge`, `SimpleGraph.IsInducedSubdivisionFree.of_subdivideEdge`, `SimpleGraph.IsBoundedInducedSubdivision.subdivideEdge_add_one`, `SimpleGraph.IsBoundedInducedSubdivisionFree.of_subdivideEdge_add_one`, `SimpleGraph.CliqueFree.subdivideEdge`: elementary edge-subdivision properties.
- `SimpleGraph.isInducedSubdivisionWith_bot_iff`, `SimpleGraph.IsBoundedInducedSubdivision.isIndContained_of_lt_two`, `SimpleGraph.isBoundedInducedSubdivision_one_iff_isIndContained`, `SimpleGraph.isRelInducedSubdivision_self_iff_isIndContained`, `SimpleGraph.IsBoundedInducedSubdivisionFree.of_lt_of_ne_bot`, `SimpleGraph.IsBoundedInducedSubdivisionFree.of_lt_one`, `SimpleGraph.IsBoundedInducedSubdivisionFree.of_completeGraph`, `SimpleGraph.IsBoundedInducedSubdivision.of_completeGraph_fin`, `SimpleGraph.IsBoundedInducedSubdivisionFree.completeGraph_fin_of_natCard_le`, `SimpleGraph.CliqueFree.isRelInducedSubdivisionFree_completeGraph`, `SimpleGraph.CliqueFree.isBoundedInducedSubdivisionFree_completeGraph`, `SimpleGraph.isBoundedInducedSubdivision_completeGraph_of_not_cliqueFree`, `SimpleGraph.CliqueFree.isBoundedInducedSubdivisionFree_subdivideEdge`: exact bounds, `CliqueFree` bridges, and `K_t` containment.
- `SimpleGraph.isBoundedInducedSubdivision_completeGraph_fin2_iff_exists_isPath`, `SimpleGraph.isInducedSubdivision_cycleGraph_three_iff_exists_isCycle`, `SimpleGraph.isBoundedInducedSubdivision_cycleGraph_three_iff_exists_isCycle`, `SimpleGraph.isBoundedInducedSubdivision_cycleGraph_three_nat_iff_exists_isCycle`, `SimpleGraph.cycleGraph_isInducedSubdivision_cycleGraph_three`, `SimpleGraph.IsAcyclic.isInducedSubdivisionFree_cycleGraph_three`, `SimpleGraph.IsAcyclic.isInducedSubdivisionFree_completeGraph_fin3`, `SimpleGraph.pathGraph_four_embedding_imp_isBoundedInducedSubdivision`, `SimpleGraph.pathGraph_four_embedding_imp_isBoundedInducedSubdivision_self`: `K₂`, `C₃`, `Cₙ`, acyclic, and `P₄` bridges.
- `SimpleGraph.isBoundedInducedSubdivision_completeGraph_fin2_pathGraph_four`, `SimpleGraph.isBoundedInducedSubdivisionFree_completeGraph_fin2_completeGraph_three`, `SimpleGraph.not_isBoundedInducedSubdivision_bot_fin2_completeGraph_fin2`, `SimpleGraph.isBoundedInducedSubdivision_cycleGraph_three_cycleGraph_six`, `SimpleGraph.isInducedSubdivision_cycleGraph_three_cycleGraph_six`, `SimpleGraph.isInducedSubdivisionFree_completeGraph_fin3_pathGraph_four`, `SimpleGraph.isRelInducedSubdivision_completeGraph_fin3_pathGraph_three_cycleGraph_five`, `SimpleGraph.isRelInducedSubdivisionFree_completeGraph_fin3_cycleGraph_five`, `SimpleGraph.isInducedSubdivisionFree_pathGraph_three_completeGraph_fin3`, `SimpleGraph.isInducedSubdivision_pathGraph_three_subdivideEdge_completeGraph_fin3`: separation and sharpness witnesses.

**Sources**: [Nešetřil & Ossona de Mendez 2012](https://doi.org/10.1007/978-3-642-27875-4), *Sparsity*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Kühn & Osthus 2004](https://doi.org/10.1007/s00493-004-0017-8), *Induced Subdivisions In K s,s -Free Graphs of Large Average Degree*; [Scott 1997](https://doi.org/10.1002/(sici)1097-0118(199704)24:4<297::aid-jgt2>3.0.co;2-j), *Induced trees in graphs of large chromatic number*


### Edge-Cut Even Subdivisions and Odd-Path Topological Minors

`PaperLib.Combinatorics.GraphMinor.Subdivision.EvenSubdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/Subdivision/EvenSubdivision.lean) · 61 public theorems · 10 definitions · 1,286 lines

This module develops parity-preserving edge-cut subdivisions and odd-path topological minors on `SimpleGraph`, together with their reductions to odd graph minors:

1. **Edge-cut sets (`SimpleGraph.edgeCutSet`, `SimpleGraph.IsEdgeCutSet`, `SimpleGraph.IsMinimalEdgeCutSet`)**: the coboundary edge set `{s(x, y) ∈ E(G) | x ∈ X, y ∉ X}` determined by a vertex subset `X : Set V`, edge-cut sets, and nonempty minimal edge-cut sets.
2. **Even edge-cut subdivisions (`SimpleGraph.evenlySubdivideSet`, `SimpleGraph.IsEvenCutSubdivision`)**: replacing every edge in `F : Set (Sym2 V)` by a length-2 path through a new subdivision vertex `Sum.inr e` on `V ⊕ F`, together with one-step cut subdivisions and the key theorem `SimpleGraph.isOddMinor_evenlySubdivideSet` showing `IsOddMinor G (G.evenlySubdivideSet (G.edgeCutSet X))` for any `X : Set V`.
3. **Odd-path topological minors (`SimpleGraph.IsOddPathTopologicalMinorModel`, `SimpleGraph.IsOddPathTopologicalMinor`)**: topological minor models whose branch paths all have odd length, complete preorder/isomorphism/monotone API (including transitivity), and the fundamental theorem `SimpleGraph.IsOddPathTopologicalMinor.isOddMinor`.
4. **Concrete witnesses**: `cycleGraph 3` is an odd-path topological minor of `cycleGraph 5`, not an odd-path topological minor of `cycleGraph 4` or `⊥`, and `(cycleGraph 3).edgeCutSet {0}` is a minimal edge-cut set whose subdivision contains `cycleGraph 3` as an odd minor.

**Main declarations**

- `SimpleGraph.edgeCutSet`, `SimpleGraph.edgeCutSet_def`, `SimpleGraph.mem_edgeCutSet_iff`, `SimpleGraph.sym2_mem_edgeCutSet_iff`, `SimpleGraph.edgeCutSet_subset_edgeSet`, `SimpleGraph.edgeCutSet_compl`, `SimpleGraph.edgeCutSet_empty`, `SimpleGraph.edgeCutSet_univ`, `SimpleGraph.IsEdgeCutSet`, `SimpleGraph.isEdgeCutSet_def`, `SimpleGraph.isEdgeCutSet_iff`, `SimpleGraph.isEdgeCutSet_edgeCutSet`, `SimpleGraph.IsEdgeCutSet.subset_edgeSet`, `SimpleGraph.IsMinimalEdgeCutSet`, `SimpleGraph.isMinimalEdgeCutSet_def`, `SimpleGraph.isMinimalEdgeCutSet_iff`, `SimpleGraph.IsMinimalEdgeCutSet.isEdgeCutSet`, `SimpleGraph.IsMinimalEdgeCutSet.nonempty`, `SimpleGraph.IsMinimalEdgeCutSet.minimal`.
- `SimpleGraph.evenlySubdivideSet`, `SimpleGraph.evenlySubdivideSet_def`, `SimpleGraph.evenlySubdivideSet_adj_iff`, `SimpleGraph.evenlySubdivideSet_adj_inl_inl`, `SimpleGraph.evenlySubdivideSet_adj_inl_inr`, `SimpleGraph.evenlySubdivideSet_adj_inr_inl`, `SimpleGraph.evenlySubdivideSet_adj_inr_inr`, `SimpleGraph.evenlySubdivideSetEmptyIso`, `SimpleGraph.evenlySubdivideSetEmptyIso_apply`, `SimpleGraph.evenlySubdivideSetEmptyIso_symm_apply`, `SimpleGraph.IsEvenCutSubdivision`, `SimpleGraph.isEvenCutSubdivision_def`, `SimpleGraph.isEvenCutSubdivision_iff`, `SimpleGraph.isEvenCutSubdivision_evenlySubdivideSet`, `SimpleGraph.IsMinimalEdgeCutSet.isEvenCutSubdivision`, `SimpleGraph.IsEvenCutSubdivision.refl`, `SimpleGraph.isOddMinor_evenlySubdivideSet`, `SimpleGraph.IsEdgeCutSet.isOddMinor_evenlySubdivideSet`, `SimpleGraph.IsMinimalEdgeCutSet.isOddMinor_evenlySubdivideSet`, `SimpleGraph.IsEvenCutSubdivision.isOddMinor`.
- `SimpleGraph.IsOddPathTopologicalMinorModel`, `SimpleGraph.isOddPathTopologicalMinorModel_def`, `SimpleGraph.isOddPathTopologicalMinorModel_iff`, `SimpleGraph.IsOddPathTopologicalMinorModel.injective`, `SimpleGraph.IsOddPathTopologicalMinorModel.isTopologicalMinorModel`, `SimpleGraph.IsOddPathTopologicalMinorModel.of_unsymmetrized`, `SimpleGraph.Copy.isOddPathTopologicalMinorModel`, `SimpleGraph.IsOddPathTopologicalMinor`, `SimpleGraph.isOddPathTopologicalMinor_def`, `SimpleGraph.isOddPathTopologicalMinor_iff`, `SimpleGraph.IsOddPathTopologicalMinor.refl`, `SimpleGraph.IsOddPathTopologicalMinor.isTopologicalMinor`, `SimpleGraph.IsTopologicalMinor.of_isOddPathTopologicalMinor`, `SimpleGraph.Copy.isOddPathTopologicalMinor`, `SimpleGraph.IsContained.isOddPathTopologicalMinor`, `SimpleGraph.IsOddPathTopologicalMinor.of_injective_of_adj`, `SimpleGraph.IsOddPathTopologicalMinor.of_le`, `SimpleGraph.IsOddPathTopologicalMinor.of_le_left`, `SimpleGraph.Iso.isOddPathTopologicalMinor_congr_left`, `SimpleGraph.Iso.isOddPathTopologicalMinor_congr_right`, `SimpleGraph.IsOddPathTopologicalMinorModel.comp`, `SimpleGraph.IsOddPathTopologicalMinor.trans`, `SimpleGraph.IsOddPathTopologicalMinorModel.isOddMinorModel`, `SimpleGraph.IsOddPathTopologicalMinor.isOddMinor`, `SimpleGraph.IsOddMinor.of_isOddPathTopologicalMinor`.
- `SimpleGraph.isOddPathTopologicalMinor_cycleGraph_three_five`, `SimpleGraph.not_isOddPathTopologicalMinor_cycleGraph_three_four`, `SimpleGraph.not_isOddPathTopologicalMinor_cycleGraph_three_bot`, `SimpleGraph.isMinimalEdgeCutSet_cycleGraph_three_singleton`, `SimpleGraph.isOddMinor_evenlySubdivideSet_cycleGraph_three`.

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Guenin 2001](https://doi.org/10.1006/jctb.2001.2051), *A Characterization of Weakly Bipartite Graphs*; [Geelen, Gerards, Reed et al. 2009](https://doi.org/10.1016/j.jctb.2008.03.006), *On the odd-minor variant of Hadwiger's conjecture*; [Catlin 1979](https://doi.org/10.1016/0095-8956(79)90062-5), *Hajós' graph-coloring conjecture: Variations and counterexamples*


### Induced Subdivisions, Bounded-Length, and Relative Induced Subdivisions

`PaperLib.Combinatorics.GraphMinor.Subdivision.Induced` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/Subdivision/Induced.lean) · 101 public theorems · 9 definitions · 1,069 lines

Develops induced, `(p, q)`-bounded, and `T`-relative induced subdivisions on `SimpleGraph`: models (`SimpleGraph.IsInducedSubdivisionModelWith`, `.of_unsymmetrized`), variants (`IsInducedSubdivisionWith`, `IsInducedSubdivision`, `IsBoundedInducedSubdivision`, `IsRelInducedSubdivision`, and `Free` counterparts), host transport (`↪g`, `induce`, `≃g`), pattern pullback (`Copy` at `2 ≤ p`, `↪g`, `⊴`, `≃g`, `IsEmpty`, `Subsingleton`), and walk-expansion transitivity (`.comp_with`, `.comp_with_nodup`, `.trans`).

**Main declarations**

- `SimpleGraph.IsInducedSubdivisionModelWith`, `.of_unsymmetrized`, `.of_embedding`, `.of_copy`, `.comp_with`, `.comp_with_nodup`, `.comp`.
- `SimpleGraph.IsInducedSubdivisionWith`, `SimpleGraph.IsInducedSubdivision`, `SimpleGraph.IsBoundedInducedSubdivision`, `SimpleGraph.IsRelInducedSubdivision`, and `Free` counterparts; `.of_copy`, `.of_isEmpty`, `.of_subsingleton`, `.trans`.

**Sources**: [Nešetřil & Ossona de Mendez 2012](https://doi.org/10.1007/978-3-642-27875-4), *Sparsity*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Scott 1997](https://doi.org/10.1002/(sici)1097-0118(199704)24:4<297::aid-jgt2>3.0.co;2-j), *Induced trees in graphs of large chromatic number*; [Kühn & Osthus 2004](https://doi.org/10.1007/s00493-004-0017-8), *Induced Subdivisions In K s,s -Free Graphs of Large Average Degree*


### Subcubic Minor-Topological Equivalence and the Petersen Separation

`PaperLib.Combinatorics.GraphMinor.Subdivision.Subcubic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/Subdivision/Subcubic.lean) · 11 public theorems · 1 definitions · 511 lines

This module establishes the equivalence between graph minors and topological minors for pattern graphs of maximum degree at most `3`, specializes this equivalence to $K_4$ and all cycle graphs $C_n$, and exhibits the sharpness of the degree bound at maximum degree `4` via the `3`-regular Petersen graph:

1. **Subcubic minor-topological equivalence**: whenever every vertex of a pattern graph `H` has finite open neighborhood of cardinality at most `3`, `H` is a minor of `G` if and only if `H` is a topological minor of `G` (`SimpleGraph.isMinor_iff_isTopologicalMinor_of_forall_ncard_neighborSet_le_three`, `SimpleGraph.isMinor_iff_isTopologicalMinor_of_forall_degree_le_three`), specialized to $K_4$ (`SimpleGraph.isMinor_completeGraph_fin4_iff_isTopologicalMinor`) and all cycle graphs $C_n$ (`SimpleGraph.isMinor_cycleGraph_iff_isTopologicalMinor`).
2. **Degree-`4` separation on the Petersen graph**: the `3`-regular Petersen graph (`SimpleGraph.petersenGraph`, `SimpleGraph.isRegularOfDegree_petersenGraph`) contains $K_5$ as a minor (`SimpleGraph.isMinor_completeGraph_fin5_petersenGraph`) but not as a topological minor (`SimpleGraph.not_isTopologicalMinor_completeGraph_fin5_petersenGraph`), contrasted with the positive topological minor self-embedding witnesses on $K_5$ (`SimpleGraph.isTopologicalMinorModel_id_completeGraph_fin5`, `SimpleGraph.isTopologicalMinor_completeGraph_fin5_self`).

**Main declarations**

- `SimpleGraph.isMinor_iff_isTopologicalMinor_of_forall_ncard_neighborSet_le_three`, `SimpleGraph.isMinor_iff_isTopologicalMinor_of_forall_degree_le_three`, `SimpleGraph.isMinor_completeGraph_fin4_iff_isTopologicalMinor`, `SimpleGraph.isMinor_cycleGraph_iff_isTopologicalMinor`: subcubic equivalence of minors and topological minors and specializations to $K_4$ and $C_n$.
- `SimpleGraph.petersenGraph`, `SimpleGraph.petersenGraph_def`, `SimpleGraph.petersenGraph_adj`, `SimpleGraph.isRegularOfDegree_petersenGraph`, `SimpleGraph.isMinor_completeGraph_fin5_petersenGraph`, `SimpleGraph.not_isTopologicalMinor_completeGraph_fin5_petersenGraph`, `SimpleGraph.isTopologicalMinorModel_id_completeGraph_fin5`, `SimpleGraph.isTopologicalMinor_completeGraph_fin5_self`: the Petersen graph, its degree-`4` separation between minors and topological minors, and positive separation witnesses on $K_5$.

**Sources**: [Holton & Sheehan 1993](https://doi.org/10.1017/cbo9780511662058), *The Petersen Graph*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Wagner 1937](https://doi.org/10.1007/bf01594196), *Über eine Eigenschaft der ebenen Komplexe*; [Dirac 1952](https://doi.org/10.1112/jlms/s1-27.1.85), *A Property of 4-Chromatic Graphs and some Remarks on Critical Graphs*; [Robertson & Seymour 2004](https://doi.org/10.1016/j.jctb.2004.08.001), *Graph Minors. XX. Wagner's conjecture*


### Subcubic Odd-Minor and Even-Subdivision Equivalence

`PaperLib.Combinatorics.GraphMinor.Subdivision.SubcubicOddMinor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphMinor/Subdivision/SubcubicOddMinor.lean) · 13 public theorems · 1 definitions · 1,299 lines

This module establishes the equivalence between odd minors and iterated even subdivisions for pattern graphs of maximum degree at most `3`, together with degree-preservation bounds and separation witnesses:

1. **Cut-walk parity and single-cut subdivision of odd minor models**: along any walk in the cut subgraph `G.cutSubgraph c`, walk length parity tracks whether the endpoints share the same color. Given an odd minor model `(B, c)` of a subcubic graph `H` in `G`, extracting internally disjoint stars inside each `G.cutSubgraph c`-connected branch set `B w` yields simple paths `P h` in `G` whose length is odd precisely when `c (center u) = c (center v)`. Subdividing the edge cut `F = H.edgeCutSet {w | c (center w) = true}` via `H.evenlySubdivideSet F` and splitting each even-length branch path at its first step produces an odd-path topological minor model of `H.evenlySubdivideSet F` in `G`.
2. **Subcubic odd-minor / even-subdivision equivalence**: whenever every vertex of `H` has finite open neighborhood of cardinality at most `3` (or `H` is locally finite of maximum degree at most `3`), `H` is an odd minor of `G` if and only if `G` is an iterated even subdivision of `H`.
3. **Degree upper-bound preservation and separation witnesses**: iterated even subdivisions preserve uniform open-neighborhood upper bounds `(∀ v, (G.neighborSet v).Finite ∧ (G.neighborSet v).ncard ≤ k)` backward from host to pattern, yielding positive and negative separation witnesses showing both that `K_{1,4}` cannot appear as an even subdivision of any subcubic graph and that the degree-`3` hypothesis on the pattern graph is sharp even for subcubic host graphs.

**Main declarations**

- `SimpleGraph.IsOddMinorModel.exists_evenCutSubdivision_oddPathTopologicalMinorModel_subcubic`: single-cut subdivision factorization of a subcubic odd minor model.
- `SimpleGraph.IsOddMinor.exists_evenCutSubdivision_oddPathTopologicalMinor_subcubic`: single-cut subdivision factorization of a subcubic odd minor.
- `SimpleGraph.IsOddMinor.isEvenSubdivision_of_forall_ncard_neighborSet_le_three`, `SimpleGraph.IsOddMinor.isEvenSubdivision_of_forall_degree_le_three`, `SimpleGraph.isOddMinor_iff_isEvenSubdivision_of_forall_ncard_neighborSet_le_three`, `SimpleGraph.isOddMinor_iff_isEvenSubdivision_of_forall_degree_le_three`: equivalence between odd minors and iterated even subdivisions for subcubic pattern graphs.
- `SimpleGraph.IsEvenSubdivision.forall_ncard_neighborSet_le`, `SimpleGraph.IsEvenSubdivision.forall_degree_le`, `SimpleGraph.not_isEvenSubdivision_completeBipartiteGraph_fin1_fin4_of_ncard_le_three`, `SimpleGraph.not_isEvenSubdivision_completeBipartiteGraph_fin1_fin4_of_degree_le_three`, `SimpleGraph.exists_isOddMinor_not_isEvenSubdivision_completeBipartiteGraph_fin1_fin4`, `SimpleGraph.isEvenSubdivision_cycleGraph_three_five_witness`, `SimpleGraph.not_isEvenSubdivision_completeBipartiteGraph_fin1_fin4_cycleGraph_three`: degree-bound preservation under iterated even subdivisions and concrete separation witnesses.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1979](https://doi.org/10.1007/978-1-4612-9967-7), *Graph Theory*; [Guenin 2001](https://doi.org/10.1006/jctb.2001.2051), *A Characterization of Weakly Bipartite Graphs*; [Geelen, Gerards, Reed et al. 2009](https://doi.org/10.1016/j.jctb.2008.03.006), *On the odd-minor variant of Hadwiger's conjecture*; [Catlin 1979](https://doi.org/10.1016/0095-8956(79)90062-5), *Hajós' graph-coloring conjecture: Variations and counterexamples*


