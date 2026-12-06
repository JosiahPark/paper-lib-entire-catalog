# Planar Extremal

Area `PaperLib.Combinatorics.PlanarExtremal` of DeepMind's PaperLib: 22 modules, 325 public theorems, 105 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CycleReduction` | 3 | Planar 5-Degeneracy Orderings and the Cox--Martin Cycle Reduction |
| `EdgeWeights` | 23 | Edge-Weighted Subgraph Copy Sums and Cycle Weight Optimization |
| `FaceBoundarySides` | 8 | Face Boundary Side Multiplicities and Double Counting in Planar Drawings |
| `FaceCircleBoundary` | 3 | Conformal Circle Boundary Decomposition for Bounded Planar Faces |
| `FaceLocalChart` | 6 | Topological Face Foundations and Unified Local Circle Charts for Planar Drawings |
| `GadgetExpansion` | 11 | Expanded Plane Graphs and Outer-Face Port Assignments for Gadget Substitution |
| `GadgetSubstitution` | 21 | Gadget Substitution into Plane Graphs of Degrees `2` and `3` |
| `GirthBound` | 6 | Euler Planar Girth Edge Bounds |
| `HalfEdgeCrosscut` | 5 | Half-Edge Crosscut Lifting and Exchange Lemmas for Planar Subgraphs |
| `HalfEdgePartition` | 17 | Oriented Half-Edges and Face Partition Relative to a Planar Subgraph |
| `IndependentTriangulation` | 16 | Independent-Set-Preserving Planar Triangulations and Minimum-Degree-4 Light Edges |
| `KPlaneDrawing` | 18 | $k$-Plane Simple Drawings and Maximum Planar Drawing Subgraphs |
| `MoonMoser` | 13 | Moon--Moser Iterated Triangulations and Partial Stellar Triangulations |
| `Outerplanar` | 30 | Outerplanar Graphs, Neighborhood Acyclicity, and Euler Edge Bounds |
| `OuterplanarMap` | 40 | Outerplanar Combinatorial Maps, Hamiltonicity, Triangulations, and Subcubic Structure |
| `PachTothBound` | 6 | Pach--Tóth Face Half-Edge Bound for $k$-Plane Drawings (`k ≤ 4`) |
| `PachTothCombinatorial` | 13 | Combinatorial Cyclic-Interleaving Pach–Tóth Half-Edge Bound |
| `PlanarCopyCount` | 12 | Planar Maximum Subgraph Copy Counts and Cycle Blowups |
| `PlanarTuran` | 18 | Planar Turán Numbers |
| `StellarTriangulation` | 28 | Combinatorial Plane Triangulations and One-Face Stellar Subdivision |
| `TreeOuterplanar` | 13 | Noncrossing Linear Orderings and Outerplanarity of Finite Forests and Trees |
| `WeightedSubdivision` | 15 | Weighted Edge Subdivisions of Simple Graphs and Planar Rotations |

### Planar 5-Degeneracy Orderings and the Cox--Martin Cycle Reduction

`PaperLib.Combinatorics.PlanarExtremal.CycleReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/CycleReduction.lean) · 3 public theorems · 6 definitions · 1,493 lines

Develops planar $5$-degeneracy orderings, $K_{3,3}$-freeness of topologically planar graphs, and a self-contained proof under standard Lean axioms of Cox--Martin's even-cycle reduction lemma: every $n$-vertex topologically planar simple graph contains at most $\beta(k)\,n^k + o(n^k)$ unlabelled copies of $C_{2k}$ for every $k \ge 3$.

**Main declarations**

- `SimpleGraph.IsTopologicallyPlanar.exists_outDegree_le_five_order`, `SimpleGraph.IsTopologicallyPlanar.completeBipartiteGraph_fin3_free`: planar $5$-degeneracy bijection and $K_{3,3}$-freeness.
- `SimpleGraph.coxMartin_cycle_reduction`: Cox--Martin's even-cycle reduction lemma on finite topologically planar simple graphs (`3 ≤ k`).

**Literature-linked results**

- *theorem, exact match* — Proves planar 5-degeneracy orientation bounds, K3,3-freeness of topologically planar graphs, and the Cox–Martin asymptotic reduction of planar C2k copy counts to edge-weighted cycle optimization. (3 declarations; Cox & Martin 2022; Alon & Shikhelman 2016)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Cox & Martin 2022](https://doi.org/10.37236/9603), *Generalized Planar Turán Numbers*; [Alon & Shikhelman 2016](https://doi.org/10.1016/j.jctb.2016.03.004), *Many T copies in H-free graphs*


### Edge-Weighted Subgraph Copy Sums and Cycle Weight Optimization

`PaperLib.Combinatorics.PlanarExtremal.EdgeWeights` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/EdgeWeights.lean) · 23 public theorems · 5 definitions · 638 lines

Flags: 1 formalization caveat

Develops normalized probability edge weights on finite simple graphs, edge-product sums `SimpleGraph.weightedCopySum` over isomorphic subgraph copies, and the extremal cycle functional `SimpleGraph.cycleWeightSup` ($\beta(k)$) together with normalization, universe-polymorphic scaling bounds, and the canonical $C_k$ lower bound $k^{-k} \le \beta(k)$.

**Main declarations**

- `SimpleGraph.totalEdgeWeight`, `SimpleGraph.IsProbabilityEdgeWeight`, `SimpleGraph.subgraphEdgeProd`, `SimpleGraph.weightedCopySum`, `SimpleGraph.cycleWeightSup`: edge-weighted subgraph copy sums and the cycle supremum $\beta(k)$, with `@[simp]` lemmas and universe-polymorphic scaling upper bounds.
- `SimpleGraph.weightedCopySum_cycleGraph_le_pow`, `SimpleGraph.weightedCopySum_cycleGraph_le_one`, `SimpleGraph.cycleWeightSup_nonneg`, `SimpleGraph.cycleWeightSup_le_one`, `SimpleGraph.le_cycleWeightSup`, `SimpleGraph.cycleWeightSup_le_of_forall`, `SimpleGraph.weightedCopySum_cycleGraph_le_cycleWeightSup`, `SimpleGraph.weightedCopySum_cycleGraph_le_cycleWeightSup_mul_pow`, `SimpleGraph.inv_pow_le_cycleWeightSup`: normalization bounds, scaling, and the canonical $C_k$ lower bound $k^{-k} \le \beta(k)$.

**Literature-linked results**

- *theorem, close match* — Proves normalization, scaling bounds, and uniform-cycle lower bounds for probability edge-weighted subgraph copy sums. (23 declarations; Cox & Martin 2022; Alon & Shikhelman 2016)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial Theory*; [Cox & Martin 2022](https://doi.org/10.37236/9603), *Generalized Planar Turán Numbers*; [Alon & Shikhelman 2016](https://doi.org/10.1016/j.jctb.2016.03.004), *Many T copies in H-free graphs*


### Face Boundary Side Multiplicities and Double Counting in Planar Drawings

`PaperLib.Combinatorics.PlanarExtremal.FaceBoundarySides` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/FaceBoundarySides.lean) · 8 public theorems · 2 definitions · 598 lines

This module defines edge-face boundary multiplicities (`SimpleGraph.edgeFaceMultiplicity`) and face boundary side counts (`SimpleGraph.faceBoundarySides`) for finite topological planar drawings in `ℂ`, and proves under standard Lean axioms:

- exact boundary-side double counting `∑ f, faceBoundarySides H ν γ f = 2 * |E(H)|`, handling non-bridge edges (multiplicity `1` on two distinct faces via Schoenflies cycle separation) and bridge edges (multiplicity `2` on a unique face);
- the lower bound `3 ≤ faceBoundarySides H ν γ f` whenever another face exists, whenever `f` is bounded in `ℂ`, or whenever `H` contains a non-bridge edge.

**Main declarations**

- `SimpleGraph.edgeFaceMultiplicity`, `SimpleGraph.edgeFaceMultiplicity_def`, `SimpleGraph.edgeFaceMultiplicity_of_not_isBridge`.
- `SimpleGraph.faceBoundarySides`, `SimpleGraph.faceBoundarySides_def`, `SimpleGraph.faceBoundarySides_eq_card_of_forall_not_isBridge`.
- `SimpleGraph.sum_faceBoundarySides_eq`, `SimpleGraph.three_le_faceBoundarySides_of_exists_ne`, `SimpleGraph.three_le_faceBoundarySides_of_isBounded`, `SimpleGraph.three_le_faceBoundarySides_of_not_isBridge`.

**Literature-linked results**

- *theorem, close match* — Proves bridge versus non-bridge boundary multiplicities, exact double counting of face boundary sides, and minimum three-side bounds for bounded faces. (8 declarations; Tutte 1963; Pach & Tóth 1997)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Ellis-Monaghan & Moffatt 2013](https://doi.org/10.1007/978-1-4614-6971-1), *Graphs on Surfaces*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Pach & Tóth 1997](https://doi.org/10.1007/bf01215922), *Graphs drawn with few crossings per edge*


### Conformal Circle Boundary Decomposition for Bounded Planar Faces

`PaperLib.Combinatorics.PlanarExtremal.FaceCircleBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/FaceCircleBoundary.lean) · 3 public theorems · 0 definitions · 1,254 lines

This module establishes the Carathéodory conformal boundary uniformization and cyclic edge-arc decomposition for any bounded face `f` of a finite connected topological planar drawing `(H, ν, γ)` in `ℂ`, proved under standard Lean axioms:

1. `SimpleGraph.edgeFaceMultiplicity_of_isBridge`: a bridge edge meeting the frontier of a face `f` has boundary multiplicity `2` on `f`.
2. `SimpleGraph.IsPlanarDrawing.ncard_sphere_fiber_of_mem_edgeInterior`: for any conformal disc map `g` onto a face `f` extending continuously to `closedBall 0 1`, every interior point of an edge `e` on `frontier (faceSet D f)` has exact boundary fiber cardinality `edgeFaceMultiplicity γ f e` (`1` for non-bridges, `2` for bridges).
3. `SimpleGraph.IsPlanarDrawing.exists_faceCircleBoundary`: for any bounded face `f` of a finite connected planar drawing `(H, ν, γ)`, the unit circle `sphere 0 1` decomposes into `s = faceBoundarySides H ν γ f` strictly increasing corner angles `θ : Fin s → ℝ` in `[0, 2π)` mapping to vertices `range ν`, separated by `s` open counterclockwise edge-arcs mapped bijectively onto the boundary edge interiors `edgeInterior γ (sideEdge j)`.

**Public declarations** (extracted from source; the module docstring lists none)

`edgeFaceMultiplicity_of_isBridge`, `IsPlanarDrawing.ncard_sphere_fiber_of_mem_edgeInterior`, `IsPlanarDrawing.exists_faceCircleBoundary`

**Literature-linked results**

- *theorem, close match* — Proves Carathéodory conformal unit-circle boundary fiber multiplicities and cyclic edge-arc decompositions for bounded faces of connected topological planar drawings. (3 declarations; Tutte 1963; Pach & Tóth 1997)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Pach & Tóth 1997](https://doi.org/10.1007/bf01215922), *Graphs drawn with few crossings per edge*


### Topological Face Foundations and Unified Local Circle Charts for Planar Drawings

`PaperLib.Combinatorics.PlanarExtremal.FaceLocalChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/FaceLocalChart.lean) · 6 public theorems · 1 definitions · 1,019 lines

Foundational topological properties of faces in finite topological planar drawings `(H, ν, γ)` in `ℂ`, proved under standard Lean axioms:

1. `SimpleGraph.isConnected_planarDrawingSet`: connectedness of the drawing trace.
2. `SimpleGraph.isSimplyConnected_faceSet`: simple connectedness of bounded faces.
3. `SimpleGraph.IsPlanarDrawing.exists_local_circle_chart_of_mem_edgeInterior`: unified local Schoenflies circle-arc chart around any edge interior point (bridge or non-bridge).
4. `SimpleGraph.IsPlanarDrawing.edgeInterior_subset_frontier_of_inter_nonempty`, `SimpleGraph.IsPlanarDrawing.locallyConnectedSpace_frontier_faceSet`, and `SimpleGraph.IsPlanarDrawing.exists_local_face_sides_of_mem_edgeInterior`: frontier completeness, local connectedness of face frontiers, and one- and two-sided preconnected approach.

**Public declarations** (extracted from source; the module docstring lists none)

`isConnected_planarDrawingSet`, `isSimplyConnected_faceSet`, `IsPlanarDrawing.exists_local_circle_chart_of_mem_edgeInterior`, `IsPlanarDrawing.edgeInterior_subset_frontier_of_inter_nonempty`, `IsPlanarDrawing.locallyConnectedSpace_frontier_faceSet`, `IsPlanarDrawing.exists_local_face_sides_of_mem_edgeInterior`

**Literature-linked results**

- *theorem, close match* — Proves drawing connectedness, simple connectedness of bounded faces, local Schoenflies circle charts at edge interiors, and local connectedness of face frontiers. (6 declarations; Tutte 1963; Borodin 2013)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Ellis-Monaghan & Moffatt 2013](https://doi.org/10.1007/978-1-4614-6971-1), *Graphs on Surfaces*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Borodin 2013](https://doi.org/10.1016/j.disc.2012.11.011), *Colorings of plane graphs: A survey*


### Expanded Plane Graphs and Outer-Face Port Assignments for Gadget Substitution

`PaperLib.Combinatorics.PlanarExtremal.GadgetExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/GadgetExpansion.lean) · 11 public theorems · 8 definitions · 1,305 lines

Defines outer-face port assignments `SimpleGraph.OuterFacePorts` on families of plane gadgets compatible with a base `SimpleGraph.PlanarRotation`, constructs them automatically from triangular faces on `{2, 3}`-degree base graphs (`SimpleGraph.OuterFacePorts.ofTriangularFace`), builds the expanded graph `SimpleGraph.gadgetExpGraph` on `Σ v, W v` with connector edges between paired ports, equips it with an explicit genus-zero `SimpleGraph.PlanarRotation` (`SimpleGraph.gadgetExpPlanarRotation`), and proves connectivity and map-planarity (`SimpleGraph.connected_gadgetExpGraph`, `SimpleGraph.isMapPlanar_gadgetExpGraph`).

**Main declarations**

- `SimpleGraph.OuterFacePorts`, `SimpleGraph.OuterFacePorts.port_fst_ne_of_ne`, `SimpleGraph.OuterFacePorts.port_inj`, `SimpleGraph.OuterFacePorts.ofTriangularFace`: outer-face port assignments on plane gadgets and automatic construction from a triangular face when all base vertices have degree `2` or `3`.
- `SimpleGraph.gadgetExpGraph`, `SimpleGraph.gadgetExpGraph_adj`, `SimpleGraph.gadgetExpGraph_adj_mk_same`, `SimpleGraph.gadgetExpGraph_adj_port`: disjoint-union-plus-connectors expanded graph on `Σ v, W v`.
- `SimpleGraph.gadgetExpDartEquiv`, `SimpleGraph.gadgetExpPlanarRotation`, `SimpleGraph.connected_gadgetExpGraph`, `SimpleGraph.isMapPlanar_gadgetExpGraph`: dart decomposition, explicit genus-zero planar rotation system, connectivity, and map-planarity of `SimpleGraph.gadgetExpGraph`.

**Literature-linked results**

- *theorem, close match* — Proves port injectivity, expanded-graph connectivity, and genus-zero map planarity for port-connected plane gadget expansions. (11 declarations; Dowden 2016; Tutte 1963)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Ellis-Monaghan & Moffatt 2013](https://doi.org/10.1007/978-1-4614-6971-1), *Graphs on Surfaces*; [Dowden 2016](https://doi.org/10.1002/jgt.21991), *Extremal C4-Free/C5-Free Planar Graphs*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*


### Gadget Substitution into Plane Graphs of Degrees `2` and `3`

`PaperLib.Combinatorics.PlanarExtremal.GadgetSubstitution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/GadgetSubstitution.lean) · 21 public theorems · 5 definitions · 978 lines

Formalizes **heterogeneous and uniform gadget substitution** (`SimpleGraph.gadgetSubstitute`) into a finite plane graph whose vertices have degree `2` or `3`: starting from the expanded plane graph `SimpleGraph.gadgetExpGraph` and outer-face port data `SimpleGraph.OuterFacePorts` from `PaperLib.Combinatorics.PlanarExtremal.GadgetExpansion`, paired port vertices of adjacent gadgets are identified via `SimpleGraph.gadgetSubSetoid` to form `SimpleGraph.GadgetSubVert` and `SimpleGraph.gadgetSubstitute`.

**Main declarations**

- `SimpleGraph.gadgetSubSetoid`, `SimpleGraph.GadgetSubVert`, `SimpleGraph.gadgetSubstitute`, `SimpleGraph.gadgetSubstitute_eq_quotientGraph`, `SimpleGraph.isConnectedSetoid_gadgetSubSetoid`, `SimpleGraph.isMinor_gadgetSubstitute_gadgetExpGraph`: port-identification quotient construction and minor realization.
- `SimpleGraph.isMapPlanar_gadgetSubstitute`, `SimpleGraph.isWagnerPlanar_gadgetSubstitute`, `SimpleGraph.isTopologicallyPlanar_gadgetSubstitute`: planarity transfer to map, Wagner, and topological planarity.
- `SimpleGraph.card_gadgetSubVert_add_edgeSet`, `SimpleGraph.ncard_edgeSet_gadgetSubstitute`, `SimpleGraph.ncard_edgeSet_gadgetSubstitute_uniform`, `SimpleGraph.ncard_edgeSet_gadgetSubstitute_uniform_add`, `SimpleGraph.card_gadgetSubVert_uniform_real`, `SimpleGraph.card_gadgetSubVert_uniform_real_sub`: exact heterogeneous and uniform vertex and edge count formulas.
- `SimpleGraph.not_hasCycleOfLength_gadgetSubstitute`, `SimpleGraph.cycleGraph_free_gadgetSubstitute`, `SimpleGraph.exists_gadgetSubstitute_heterogeneous`, `SimpleGraph.exists_gadgetSubstitute_uniform`: cycle-length exclusion and end-to-end heterogeneous/uniform planar gadget-substitution theorems.

**Literature-linked results**

- *theorem, close match* — Proves minor/quotient preservation of map, Wagner, and topological planarity together with vertex/edge formulas and forbidden-cycle preservation under gadget substitution. (21 declarations; Dowden 2016; Ghosh, Győri, Martin et al. 2022; Tutte 1963)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Dowden 2016](https://doi.org/10.1002/jgt.21991), *Extremal C4-Free/C5-Free Planar Graphs*; [Ghosh, Győri, Martin et al. 2022](https://doi.org/10.1137/21m140657x), *Planar Turán Number of the 6-Cycle*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*


### Euler Planar Girth Edge Bounds

`PaperLib.Combinatorics.PlanarExtremal.GirthBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/GirthBound.lean) · 6 public theorems · 0 definitions · 486 lines

Develops the general Euler planar girth edge bound $(g - 2) |E(G)| \le g (|V(G)| - 2)$ for all $g \ge 3$ on finite topologically planar simple graphs, in cycle-length lower bound, girth equality, real-division, and extended-girth (`egirth`) formulations, together with sharp attainment and junk-value witnesses.

**Main declarations**

- `SimpleGraph.IsTopologicallyPlanar.mul_ncard_edgeSet_le_of_forall_isCycle_length`, `SimpleGraph.IsTopologicallyPlanar.mul_ncard_edgeSet_le_of_girth_eq`, `SimpleGraph.IsTopologicallyPlanar.ncard_edgeSet_le_div_of_girth_eq`, `SimpleGraph.IsTopologicallyPlanar.mul_ncard_edgeSet_le_of_le_egirth`: sharp Euler planar edge bounds for arbitrary girth lower bounds $g \ge 3$.
- `SimpleGraph.girth_bound_eq_cycleGraph`, `SimpleGraph.girth_eq_zero_and_not_mul_ncard_edgeSet_le_completeGraph_fin2`: positive attainment witness on `cycleGraph g` and sharpness/junk-value witness on $K_2$.

**Literature-linked results**

- *theorem, close match* — Proves the sharp Euler planar girth edge bound (g - 2)|E| &lt;= g(|V| - 2) across cycle-length, girth, and extended-girth formulations together with cycle-graph attainment witnesses. (6 declarations; Dowden 2016; Tutte 1963)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Dowden 2016](https://doi.org/10.1002/jgt.21991), *Extremal C4-Free/C5-Free Planar Graphs*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*


### Half-Edge Crosscut Lifting and Exchange Lemmas for Planar Subgraphs

`PaperLib.Combinatorics.PlanarExtremal.HalfEdgeCrosscut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/HalfEdgeCrosscut.lean) · 5 public theorems · 0 definitions · 973 lines

This module provides the topological crosscut lifting and combinatorial-topological exchange machinery connecting half-edges of `G \ H` inside a bounded face `f` of a connected maximum planar drawing subgraph `H ≤ G` to cyclic-interleaving data on the conformal boundary circle of `f`.

**Main declarations**

- `SimpleGraph.firstCrossingParam_mem_edgeInterior`: the first crossing of an edge of `G \ H` with a maximum planar drawing subgraph `H` lies in the open interior of some edge of `H`.
- `SimpleGraph.disjoint_openHalfEdgeArc_symm`: the two opposite open half-edge arcs of any edge in `G \ H` are disjoint.
- `SimpleGraph.IsKPlaneDrawing.card_crossing_edges_le`: any finite set of edges crossing a given edge in a $k$-plane drawing has cardinality at most `k`.
- `SimpleGraph.IsMaxPlanarDrawingSubgraph.exists_other_H_crossing_of_two_incident`: if two incident edges of `G \ H` share a vertex `u`, at least one of them crosses some edge of `H` other than a prescribed edge `eH ∈ H.edgeSet`.
- `SimpleGraph.exists_halfEdgeCrosscuts_of_faceCircleBoundary`: lifts all half-edges in a bounded face `f` to conformal disc crosscuts, producing corner and side assignments on `Fin s` satisfying non-incidence, corner vertex correspondence, side hitting, and cyclic-interleaving intersection.

**Literature-linked results**

- *theorem, close match* — Proves interior crossing localization, disjointness of opposite half-edge arcs, and conformal crosscut lifting into cyclic boundary interleavings relative to maximum planar drawing subgraphs. (5 declarations; Pach & Tóth 1997; Fabrici & Madaras 2007)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Pach & Agarwal 1995](https://doi.org/10.1002/9781118033203), *Combinatorial Geometry*; [Pach & Tóth 1997](https://doi.org/10.1007/bf01215922), *Graphs drawn with few crossings per edge*; [Fabrici & Madaras 2007](https://doi.org/10.1016/j.disc.2005.11.056), *The structure of 1-planar graphs*


### Oriented Half-Edges and Face Partition Relative to a Planar Subgraph

`PaperLib.Combinatorics.PlanarExtremal.HalfEdgePartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/HalfEdgePartition.lean) · 17 public theorems · 5 definitions · 452 lines

Flags: 2 formalization caveats

This module defines oriented half-edges of `G \ H` (`SimpleGraph.halfEdgeSet`), guarded nearest crossing parameters (`SimpleGraph.firstCrossingParam`), open half-edge arcs (`SimpleGraph.openHalfEdgeArc`), and face-localized half-edge sets (`SimpleGraph.halfEdgeSetInFace`) for topological drawings in `ℂ`.

**Main declarations**

- `SimpleGraph.halfEdgeSet`, `SimpleGraph.halfEdgeSet_def`, `SimpleGraph.mem_halfEdgeSet_iff`, `SimpleGraph.ncard_halfEdgeSet`.
- `SimpleGraph.firstCrossingParam`, `SimpleGraph.firstCrossingParam_def`, `SimpleGraph.firstCrossingParam_mem_Ioc`, `SimpleGraph.firstCrossingParam_mem_Ioo_of_isMaxPlanarDrawingSubgraph`, `SimpleGraph.firstCrossingParam_le_one`.
- `SimpleGraph.openHalfEdgeArc`, `SimpleGraph.openHalfEdgeArc_def`, `SimpleGraph.openHalfEdgeArc_subset_image_Ioo`, `SimpleGraph.openHalfEdgeArc_subset_range`, `SimpleGraph.isConnected_openHalfEdgeArc`, `SimpleGraph.openHalfEdgeArc_subset_compl_planarDrawingSet`.
- `SimpleGraph.halfEdgeSetInFace`, `SimpleGraph.halfEdgeSetInFace_def`, `SimpleGraph.mem_halfEdgeSetInFace_iff`, `SimpleGraph.halfEdgeSetInFace_subset_halfEdgeSet`, `SimpleGraph.existsUnique_mem_halfEdgeSetInFace`, `SimpleGraph.sum_ncard_halfEdgeSetInFace_eq`.

**Literature-linked results**

- *theorem, close match* — Proves exact total half-edge counts, interior parameter bounds, connectedness of open half-edge arcs, and unique facial partition of half-edges. (17 declarations; Pach & Tóth 1997; Fabrici & Madaras 2007)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Pach & Tóth 1997](https://doi.org/10.1007/bf01215922), *Graphs drawn with few crossings per edge*; [Fabrici & Madaras 2007](https://doi.org/10.1016/j.disc.2005.11.056), *The structure of 1-planar graphs*


### Independent-Set-Preserving Planar Triangulations and Minimum-Degree-4 Light Edges

`PaperLib.Combinatorics.PlanarExtremal.IndependentTriangulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/IndependentTriangulation.lean) · 16 public theorems · 8 definitions · 1,377 lines

Develops vertex dart-degrees and triangulated finite combinatorial maps on canonical `SimpleGraph.CombMap` carriers, converts finite connected topologically planar simple graphs into planar combinatorial maps, proves that every such graph on at least three vertices with an independent set `I` extends to a triangulated planar combinatorial map preserving the independence of `I` (permitting parallel edges and self-loops on vertices outside `I`), and applies integer discharging (following the classical method of Wernicke 1904, Franklin 1922, and Lebesgue 1940) to prove the planar minimum-degree-4 light-edge theorem: every finite nonempty topologically planar simple graph of minimum degree at least `4` contains an edge whose endpoints both have degree at most `7`.

**Main declarations**

- `SimpleGraph.CombMap.dartDeg`, `SimpleGraph.CombMap.dartDeg_def`, `SimpleGraph.CombMap.dartDeg_apply`, `SimpleGraph.CombMap.sum_dartDeg_eq_card`, `SimpleGraph.CombMap.sum_dartDeg_eq_two_mul_numEdges`: vertex dart-degrees in a combinatorial map and the dart handshaking identity.
- `SimpleGraph.CombMap.IsTriangulated`, `SimpleGraph.CombMap.isTriangulated_def`, `SimpleGraph.CombMap.isTriangulated_iff`, `SimpleGraph.CombMap.IsTriangulated.φ_cubed_eq`, `SimpleGraph.CombMap.IsTriangulated.three_mul_numFaces_eq_two_mul_numEdges`, `SimpleGraph.CombMap.IsTriangulated.numEdges_add_six_eq_three_mul_card_vert`: combinatorial map triangulations and Euler's `3n - 6` edge count.
- `SimpleGraph.exists_planar_combMap_of_isTopologicallyPlanar`: construction of a planar combinatorial map on `H.Dart` realizing a finite connected topologically planar simple graph `H`.
- `SimpleGraph.exists_triangulated_planar_combMap_preserving_indepSet`: independent-preserving planar multigraph triangulation on `CombMap V (Fin k)`.
- `SimpleGraph.IsTopologicallyPlanar.exists_adj_degree_le_seven_of_minDegree_four`: every finite nonempty topologically planar simple graph with minimum degree at least `4` contains an adjacent pair `(u, v)` with `H.degree u ≤ 7` and `H.degree v ≤ 7`.
- `SimpleGraph.exists_triangulated_planar_combMap_cycleGraph_four`, `SimpleGraph.isTopologicallyPlanar_octahedronGraph`, `SimpleGraph.exists_adj_degree_le_seven_octahedronGraph`, `SimpleGraph.not_exists_adj_degree_le_seven_completeGraph_fin9`: positive triangulation, planar `4`-regular octahedron attainment, and non-planar sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves independent-set-preserving triangulation extension for planar maps and the classical discharging theorem guaranteeing an edge of bounded endpoint degrees in minimum-degree-4 planar graphs. (16 declarations; Borodin 2013; Tutte 1963)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Borodin 2013](https://doi.org/10.1016/j.disc.2012.11.011), *Colorings of plane graphs: A survey*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*


### $k$-Plane Simple Drawings and Maximum Planar Drawing Subgraphs

`PaperLib.Combinatorics.PlanarExtremal.KPlaneDrawing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/KPlaneDrawing.lean) · 18 public theorems · 2 definitions · 390 lines

This module defines $k$-plane simple topological drawings (`SimpleGraph.IsKPlaneDrawing`) and maximum-edge planar drawing subgraphs (`SimpleGraph.IsMaxPlanarDrawingSubgraph`) on canonical `SimpleGraph` carriers drawn in `ℂ`, and develops their foundational API under standard Lean axioms:

- planarity equivalence at `k = 0`, monotonicity in `k` and under spanning subgraphs, and degree characterization in terms of crossing edge pairs;
- existence of maximum planar drawing subgraphs for every good topological drawing of a finite graph, equality when the ambient drawing is already planar, crossing witnesses for edges outside the maximal planar subgraph, and automatic containment of every uncrossed spanning subgraph.

**Main declarations**

- `SimpleGraph.IsKPlaneDrawing`, `SimpleGraph.isKPlaneDrawing_def`, `SimpleGraph.isKPlaneDrawing_iff`, `SimpleGraph.IsKPlaneDrawing.isSimpleDrawing`, `SimpleGraph.IsKPlaneDrawing.isGoodDrawing`, `SimpleGraph.IsKPlaneDrawing.subsingleton_inter_image_Ioo`, `SimpleGraph.IsKPlaneDrawing.mono_k`, `SimpleGraph.IsKPlaneDrawing.mono`, `SimpleGraph.IsPlanarDrawing.isKPlaneDrawing`, `SimpleGraph.isKPlaneDrawing_zero_iff_isPlanarDrawing`, `SimpleGraph.IsKPlaneDrawing.of_pairWise_atMostOne_crossing`.
- `SimpleGraph.IsMaxPlanarDrawingSubgraph`, `SimpleGraph.isMaxPlanarDrawingSubgraph_def`, `SimpleGraph.isMaxPlanarDrawingSubgraph_iff`, `SimpleGraph.IsMaxPlanarDrawingSubgraph.le`, `SimpleGraph.IsMaxPlanarDrawingSubgraph.isPlanarDrawing`, `SimpleGraph.exists_isMaxPlanarDrawingSubgraph`, `SimpleGraph.IsMaxPlanarDrawingSubgraph.eq_of_isPlanarDrawing`, `SimpleGraph.IsMaxPlanarDrawingSubgraph.exists_edgePairCrosses_of_mem_sdiff`, `SimpleGraph.le_of_isMaxPlanarDrawingSubgraph_of_uncrossed`.

**Literature-linked results**

- *theorem, close match* — Proves monotonicity, k = 0 planarity equivalence, existence of maximum planar drawing subgraphs, and uncrossed-subgraph containment. (18 declarations; Pach & Tóth 1997; Fabrici & Madaras 2007)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Pach & Agarwal 1995](https://doi.org/10.1002/9781118033203), *Combinatorial Geometry*; [Pach & Tóth 1997](https://doi.org/10.1007/bf01215922), *Graphs drawn with few crossings per edge*; [Fabrici & Madaras 2007](https://doi.org/10.1016/j.disc.2005.11.056), *The structure of 1-planar graphs*


### Moon--Moser Iterated Triangulations and Partial Stellar Triangulations

`PaperLib.Combinatorics.PlanarExtremal.MoonMoser` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/MoonMoser.lean) · 13 public theorems · 3 definitions · 1,254 lines

Develops cycle-length upper bounds under independent sets with clique neighborhoods and under one-face stellar subdivision, multi-face stellar subdivision of triangular planar rotations, partial stellar triangulations realizing prescribed non-Hamiltonian circumference caps, and the Moon--Moser (1963) iterated triangulation family attaining circumference $c(G) < \frac{7}{2} |V(G)|^{\log_3 2}$ together with its dual $\Omega(\ell^{\log_2 3})$ order lower bound for $3$-vertex-connected plane triangulations avoiding cycles of length at least $\ell$.

**Main declarations**

- Independent-set and stellar-subdivision cycle-length bounds: `SimpleGraph.HasCycleOfLength.le_two_mul_ncard_compl_of_isIndepSet`, `SimpleGraph.circumference_le_two_mul_ncard_compl_of_isIndepSet`, `SimpleGraph.HasCycleOfLength.le_four_or_exists_induce_compl`, `SimpleGraph.HasCycleOfLength.le_two_mul_of_isIndepSet_clique_neighbor`, `SimpleGraph.circumference_le_two_mul_of_isIndepSet_clique_neighbor`, `SimpleGraph.HasCycleOfLength.stellarSubdivide_le_add_one`, `SimpleGraph.circumference_stellarSubdivide_le_add_one`.
- Multi-face stellar subdivision: `SimpleGraph.PlanarRotation.exists_dartList_pairwise_not_sameCycle`, `SimpleGraph.PlanarRotation.IsTriangularRotation.exists_multiStellarSubdivide`.
- Partial stellar triangulations: `SimpleGraph.exists_partial_stellar_triangulation_even`, `SimpleGraph.exists_partial_stellar_triangulation_odd`.
- Moon--Moser triangulations and dual order lower bound: `SimpleGraph.exists_moonMoser_triangulation`, `SimpleGraph.exists_triangulation_order_ge_rpow_no_long_cycle`.

**Literature-linked results**

- *theorem, exact match* — Proves independent-set and stellar-subdivision circumference bounds and constructs the Moon–Moser iterated plane triangulations achieving sublinear circumference. (13 declarations; Moon & Moser 1963; Tutte 1963)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Moon & Moser 1963](https://doi.org/10.2140/pjm.1963.13.629), *Simple paths on polyhedra*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*


### Outerplanar Graphs, Neighborhood Acyclicity, and Euler Edge Bounds

`PaperLib.Combinatorics.PlanarExtremal.Outerplanar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/Outerplanar.lean) · 30 public theorems · 3 definitions · 837 lines

This module defines outerplanarity on canonical `SimpleGraph` carriers via the Chartrand--Harary apex-join characterization (`G` is outerplanar iff `(⊤ : SimpleGraph Unit).join G` admits a topological planar drawing in `ℂ`), establishes planarity, hereditary permanence, and Euler's `2|V| - 3` edge bound, proves that open neighborhoods in planar graphs are outerplanar while open neighborhoods in outerplanar graphs are acyclic forests (`|E(G[N(v)])| + 1 ≤ deg_G(v)`), derives $K_4$-freeness (`cliqueNum ≤ 3`) and $K_{2,3}$-freeness, and constructs explicit outerplanar models for all cycles $C_n$ and paths $P_n$ together with concrete sharpness witnesses.

**Main declarations**

- `SimpleGraph.IsOuterplanar`, `SimpleGraph.isOuterplanar_def`, `SimpleGraph.isOuterplanar_iff`: outerplanarity via topological planarity of the apex join `(⊤ : SimpleGraph Unit).join G`.
- `SimpleGraph.IsOuterplanar.isTopologicallyPlanar`, `SimpleGraph.IsOuterplanar.mono`, `SimpleGraph.Copy.isOuterplanar`, `SimpleGraph.IsContained.isOuterplanar`, `SimpleGraph.IsOuterplanar.induce`, `SimpleGraph.Iso.isOuterplanar_iff`, `SimpleGraph.isOuterplanar_bot`, `SimpleGraph.isOuterplanar_of_card_le_three`: topological planarity, hereditary permanence, isomorphism invariance, countable edgeless graphs, and graphs on at most `3` vertices.
- `SimpleGraph.IsOuterplanar.ncard_edgeSet_add_three_le`, `SimpleGraph.IsOuterplanar.card_edgeFinset_add_three_le`: Euler's outerplanar edge bound `|E(G)| + 3 ≤ 2|V|` for finite outerplanar graphs with `2 ≤ |V|`.
- `SimpleGraph.IsTopologicallyPlanar.isOuterplanar_induce_neighborSet`, `SimpleGraph.IsTopologicallyPlanar.card_edgeFinset_induce_neighborSet_add_three_le`: every open neighborhood induced subgraph `G.induce (G.neighborSet v)` in a topologically planar graph is outerplanar, hence has at most `2 * G.degree v - 3` edges when `2 ≤ G.degree v`.
- `SimpleGraph.IsOuterplanar.isAcyclic_induce_neighborSet`, `SimpleGraph.IsOuterplanar.ncard_edgeSet_induce_neighborSet_le`, `SimpleGraph.IsOuterplanar.card_edgeFinset_induce_neighborSet_le`: every open neighborhood induced subgraph `G.induce (G.neighborSet v)` in an outerplanar graph is acyclic, yielding `(G.induce (G.neighborSet v)).edgeFinset.card + 1 ≤ G.degree v` when `1 ≤ G.degree v`.
- `SimpleGraph.IsOuterplanar.cliqueFree_four`, `SimpleGraph.IsOuterplanar.cliqueNum_le_three`, `SimpleGraph.IsOuterplanar.free_completeBipartiteGraph_fin2_fin3`: forbidden configurations $K_4$ and $K_{2,3}$ and the clique number bound `G.cliqueNum ≤ 3`.
- `SimpleGraph.isOuterplanar_cycleGraph`, `SimpleGraph.isOuterplanar_pathGraph`, `SimpleGraph.isOuterplanar_completeGraph_fin_iff`, `SimpleGraph.isOuterplanar_cycleGraph_four`, `SimpleGraph.isOuterplanar_pathGraph_three`, `SimpleGraph.isOuterplanar_completeGraph_fin_one`, `SimpleGraph.isOuterplanar_completeGraph_fin_three`, `SimpleGraph.not_isOuterplanar_completeGraph_fin4`, `SimpleGraph.not_isOuterplanar_completeBipartiteGraph_fin2_fin3`, `SimpleGraph.not_ncard_edgeSet_add_three_le_completeGraph_fin_one`: outerplanarity of all cycles $C_n$ and paths $P_n$, complete classification of $K_n$, and concrete positive and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves hereditary closure, Euler's 2|V| - 3 edge bound, K4- and K2,3-freeness, neighborhood forest structure, and outerplanarity of cycles and paths. (30 declarations; Sysło 1979; Borodin 2013)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Sysło 1979](https://doi.org/10.1016/0012-365x(79)90060-8), *Characterizations of outerplanar graphs*; [Borodin 2013](https://doi.org/10.1016/j.disc.2012.11.011), *Colorings of plane graphs: A survey*


### Outerplanar Combinatorial Maps, Hamiltonicity, Triangulations, and Subcubic Structure

`PaperLib.Combinatorics.PlanarExtremal.OuterplanarMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/OuterplanarMap.lean) · 40 public theorems · 7 definitions · 1,371 lines

Develops the combinatorial genus-zero map theory of outerplanar simple graphs, bridging `SimpleGraph.IsOuterplanar` to combinatorial planar maps (`SimpleGraph.PlanarMap`), Hamiltonian cycles, Fiorini's degree-configuration lemma for subcubic $2$-vertex-connected outerplanar graphs, and intrinsic edge-count and common-neighbor characterizations of outerplanar triangulations, internal edges, and outerplanar internal triangles.

**Main declarations**

- `PaperLib.SimpleGraph.PlanarMap.IsOuterplanarFace`, `PaperLib.SimpleGraph.PlanarMap.ofIso_isOuterplanarFace_iff`, `PaperLib.SimpleGraph.IsOuterplanar.isWagnerPlanar_join`, `PaperLib.SimpleGraph.IsOuterplanar.exists_planarMap_isOuterplanarFace`
- `PaperLib.SimpleGraph.PlanarMap.not_sameFace_symm`, `PaperLib.SimpleGraph.PlanarMap.IsOuterplanarFace.exists_hamiltonian_enum`, `PaperLib.SimpleGraph.PlanarMap.IsOuterplanarFace.not_adj_of_chord_between`, `PaperLib.SimpleGraph.PlanarMap.IsOuterplanarFace.not_adj_crossing`, `PaperLib.SimpleGraph.PlanarMap.IsOuterplanarFace.cycleGraph_natCard_isContained`, `PaperLib.SimpleGraph.IsOuterplanar.cycleGraph_natCard_isContained_of_isVertexConnected_two`, `PaperLib.SimpleGraph.IsOuterplanar.exists_isHamiltonianCycle_of_isVertexConnected_two`, `PaperLib.SimpleGraph.IsOuterplanar.isHamiltonian_of_isVertexConnected_two`, `PaperLib.SimpleGraph.IsOuterplanar.exists_adj_degree_two_or_triangle_of_maxDegree_eq_three`
- `PaperLib.SimpleGraph.PlanarMap.IsBoundedTriangleMap`, `PaperLib.SimpleGraph.PlanarMap.IsInternalEdge`, `PaperLib.SimpleGraph.PlanarMap.IsOuterplanarInternalTriangle`, `PaperLib.SimpleGraph.IsOuterplanarTriangulation`, `PaperLib.SimpleGraph.IsOuterplanarInternalTriangle`, `PaperLib.SimpleGraph.HasOuterplanarInternalTriangle`, `PaperLib.SimpleGraph.IsOuterplanar.isVertexConnected_two_of_ncard_edgeSet`, `PaperLib.SimpleGraph.PlanarMap.IsOuterplanarFace.isBoundedTriangleMap_iff_ncard_edgeSet`, `PaperLib.SimpleGraph.isOuterplanarTriangulation_iff_ncard_edgeSet`, `PaperLib.SimpleGraph.isOuterplanarTriangulation_iff_card_edgeFinset`, `PaperLib.SimpleGraph.PlanarMap.IsBoundedTriangleMap.isInternalEdge_iff_ncard_commonNeighbors`, `PaperLib.SimpleGraph.IsOuterplanarTriangulation.isOuterplanarInternalTriangle_iff`, `PaperLib.SimpleGraph.IsOuterplanarTriangulation.six_le_card_of_hasOuterplanarInternalTriangle`
- `PaperLib.SimpleGraph.isOuterplanarTriangulation_completeGraph_fin_three`, `PaperLib.SimpleGraph.not_hasOuterplanarInternalTriangle_completeGraph_fin_three`, `PaperLib.SimpleGraph.isVertexConnected_two_cycleGraph_of_three_le`, `PaperLib.SimpleGraph.not_isOuterplanarTriangulation_cycleGraph_four`

**Literature-linked results**

- *theorem, close match* — Proves combinatorial map characterizations of outerplanar graphs, Hamiltonian boundary cycles, subcubic degree-configuration properties, and triangulation edge counts. (40 declarations; Sysło 1979; Felsner 2004; Tutte 1963)

**Sources**: [Ellis-Monaghan & Moffatt 2013](https://doi.org/10.1007/978-1-4614-6971-1), *Graphs on Surfaces*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Sysło 1979](https://doi.org/10.1016/0012-365x(79)90060-8), *Characterizations of outerplanar graphs*; [Felsner 2004](https://doi.org/10.37236/1768), *Lattice Structures from Planar Graphs*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*


### Pach--Tóth Face Half-Edge Bound for $k$-Plane Drawings (`k ≤ 4`)

`PaperLib.Combinatorics.PlanarExtremal.PachTothBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/PachTothBound.lean) · 6 public theorems · 1 definitions · 877 lines

This module proves the Pach--Tóth (1997, *Combinatorica* **17**, no. 3, 427--439, Lemma 2.2) face half-edge bound `SimpleGraph.pach_toth_face_halfEdge_le` for `k ≤ 4` on bounded faces of connected maximum planar drawing subgraphs under standard Lean axioms, together with aggregated face-sum and global edge-density consequences.

**Main declarations**

- `SimpleGraph.halfEdgeSetInFace_eq_empty_of_isKPlaneDrawing_zero`, `SimpleGraph.ncard_halfEdgeSetInFace_eq_zero_of_isKPlaneDrawing_zero`, `SimpleGraph.not_forall_halfEdgeSetInFace_le_without_maximal`.
- `SimpleGraph.pach_toth_face_halfEdge_le`, `SimpleGraph.sum_ncard_halfEdgeSetInFace_le_of_bounded`, `SimpleGraph.two_mul_edge_diff_add_le_of_outer_face_empty`.

**Literature-linked results**

- *theorem, exact match* — Proves the Pach–Tóth bounded-face half-edge inequality for k-plane drawings (k &lt;= 4), global edge-density bounds, and non-maximal subgraph sharpness counterexamples. (6 declarations; Pach & Tóth 1997; Fabrici & Madaras 2007)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Pach & Agarwal 1995](https://doi.org/10.1002/9781118033203), *Combinatorial Geometry*; [Pach & Tóth 1997](https://doi.org/10.1007/bf01215922), *Graphs drawn with few crossings per edge*; [Fabrici & Madaras 2007](https://doi.org/10.1016/j.disc.2005.11.056), *The structure of 1-planar graphs*


### Combinatorial Cyclic-Interleaving Pach–Tóth Half-Edge Bound

`PaperLib.Combinatorics.PlanarExtremal.PachTothCombinatorial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/PachTothCombinatorial.lean) · 13 public theorems · 5 definitions · 600 lines

Purely combinatorial half-edge counting bound for non-incident corner–side pairs on an `s`-gon (`3 ≤ s`) with cyclic interleaving constraints for `k ≤ 4`. Main declarations: `SimpleGraph.CyclicInterleaves`, dihedral invariance (`cyclicInterleaves_rotate`, `cyclicInterleaves_reflect`), strict alternation (`CyclicInterleaves.exists_strict_order`), triangle interleaving (`cyclicInterleaves_three_of_noninc`), the main bound `SimpleGraph.card_le_pachToth_of_cyclicInterleaves` (`H.card ≤ k * (s - 2) + s - 3`), and sharpness witnesses (`exists_card_eq_pachToth_three`, `exists_card_gt_pachToth_five`).

**Public declarations** (extracted from source; the module docstring lists none)

`CyclicInterleaves`, `cyclicInterleaves_def`, `cyclicInterleaves_iff`, `cyclicInterleaves_iff_strict_order`, `CyclicInterleaves.exists_strict_order`, `CyclicInterleaves.symm`, `cyclicInterleaves_comm`, `CyclicInterleaves.irrefl`, `cyclicInterleaves_rotate`, `cyclicInterleaves_reflect`, `cyclicInterleaves_three_of_noninc`, `card_le_pachToth_of_cyclicInterleaves`, `exists_card_eq_pachToth_three`, `exists_card_gt_pachToth_five`

**Literature-linked results**

- *theorem, exact match* — Proves dihedral invariance, strict cyclic alternation, the combinatorial Pach–Tóth k(s - 2) + s - 3 upper bound for k &lt;= 4, and sharpness witnesses. (13 declarations; Pach & Tóth 1997)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial Theory*; [Pach & Tóth 1997](https://doi.org/10.1007/bf01215922), *Graphs drawn with few crossings per edge*


### Planar Maximum Subgraph Copy Counts and Cycle Blowups

`PaperLib.Combinatorics.PlanarExtremal.PlanarCopyCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/PlanarCopyCount.lean) · 12 public theorems · 4 definitions · 744 lines

Flags: 1 formalization caveat

Defines the maximum number of unlabelled copies of a pattern graph `H` in an `n`-vertex topologically planar simple graph (`SimpleGraph.planarMaxCopyCount`), develops its basic API (extremal attainment, monotonicity, isomorphism invariance), and constructs the planar even-cycle blowup family `SimpleGraph.cycleBlowup` with an explicit straight-line planar embedding and copy-count lower bound `((n - k) / k) ^ k ≤ planarMaxCopyCount n (cycleGraph (2 * k))`.

**Main declarations**

- `SimpleGraph.planarMaxCopyCount`, `SimpleGraph.planarMaxCopyCount_def`: maximum number of unlabelled copies of `H` in an `n`-vertex topologically planar simple graph.
- `SimpleGraph.IsTopologicallyPlanar.copyCount_le_planarMaxCopyCount`, `SimpleGraph.exists_isTopologicallyPlanar_copyCount_eq_planarMaxCopyCount`, `SimpleGraph.planarMaxCopyCount_le_iff`, `SimpleGraph.le_planarMaxCopyCount_of_exists`, `SimpleGraph.planarMaxCopyCount_congr`, `SimpleGraph.planarMaxCopyCount_bot`: API for planar maximum copy counts.
- `SimpleGraph.cycleBlowup`, `SimpleGraph.cycleBlowup_adj_iff`, `SimpleGraph.isTopologicallyPlanar_cycleBlowup`, `SimpleGraph.pow_le_copyCount_cycleBlowup`, `SimpleGraph.div_pow_le_planarMaxCopyCount_cycleGraph`: even-cycle blowup graph, straight-line topological planarity, and copy-count lower bound.

**Literature-linked results**

- *theorem, close match* — Proves extremal attainment, isomorphism invariance, straight-line planarity of cycle blowups, and asymptotic polynomial lower bounds for planar C2k copy counts. (12 declarations; Alon & Shikhelman 2016; Cox & Martin 2022)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Alon & Shikhelman 2016](https://doi.org/10.1016/j.jctb.2016.03.004), *Many T copies in H-free graphs*; [Cox & Martin 2022](https://doi.org/10.37236/9603), *Generalized Planar Turán Numbers*


### Planar Turán Numbers

`PaperLib.Combinatorics.PlanarExtremal.PlanarTuran` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/PlanarTuran.lean) · 18 public theorems · 2 definitions · 297 lines

Flags: 1 formalization caveat

Defines the planar Turán number `SimpleGraph.planarExtremalNumber` and the planar extremality predicate `SimpleGraph.IsPlanarExtremal` on canonical `SimpleGraph` carriers, develops their order, congruence, monotonicity, and existence properties alongside bridges to `SimpleGraph.extremalNumber`, Euler's planar edge bound, and `SimpleGraph.HasCycleOfLength`, and proves the exact triangle-free planar Turán formula $\mathrm{ex}_{\mathcal{P}}(n, C_3) = 2n - 4$ for all $n \ge 4$.

**Main declarations**

- `SimpleGraph.planarExtremalNumber`, `SimpleGraph.planarExtremalNumber_def`: maximum number of edges in an $H$-free topologically planar simple graph on `n` vertices.
- `SimpleGraph.IsPlanarExtremal`, `SimpleGraph.isPlanarExtremal_def`, `SimpleGraph.isPlanarExtremal_iff`: edge-maximality predicate among $H$-free topologically planar simple graphs on a fixed vertex type, together with `[Nontrivial]` positive and negative witnesses (`SimpleGraph.exists_nontrivial_isPlanarExtremal`, `SimpleGraph.exists_nontrivial_not_isPlanarExtremal`).
- `SimpleGraph.IsTopologicallyPlanar.ncard_edgeSet_le_planarExtremalNumber`, `SimpleGraph.card_edgeFinset_le_planarExtremalNumber`, `SimpleGraph.exists_isPlanarExtremal`, `SimpleGraph.planarExtremalNumber_le_iff`, `SimpleGraph.le_planarExtremalNumber_of_exists`, `SimpleGraph.lt_planarExtremalNumber_of_exists_real`: upper/lower bound and extremal attainment interface across arbitrary universes.
- `SimpleGraph.planarExtremalNumber_le_extremalNumber`, `SimpleGraph.planarExtremalNumber_le_three_mul_sub_six`, `SimpleGraph.planarExtremalNumber_congr`, `SimpleGraph.planarExtremalNumber_mono`: comparison with classical Turán numbers and Euler's $3n - 6$ bound, isomorphism invariance, and subgraph monotonicity.
- `SimpleGraph.cycleGraph_free_iff_not_hasCycleOfLength`, `SimpleGraph.cycleGraph_three_free_iff_cliqueFree_three`, `SimpleGraph.planarExtremalNumber_cycleGraph_three`: cycle-freeness bridges and the exact formula `planarExtremalNumber n (cycleGraph 3) = 2 * n - 4` for `4 ≤ n`.

**Literature-linked results**

- *theorem, close match* — Proves existence, monotonicity, Euler 3n - 6 bounds, and the exact triangle-free planar Turán formula ex_P(n, C3) = 2n - 4 for n >= 4. (18 declarations; Dowden 2016; Alon & Shikhelman 2016; Ghosh, Győri, Martin et al. 2022)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Dowden 2016](https://doi.org/10.1002/jgt.21991), *Extremal C4-Free/C5-Free Planar Graphs*; [Alon & Shikhelman 2016](https://doi.org/10.1016/j.jctb.2016.03.004), *Many T copies in H-free graphs*; [Ghosh, Győri, Martin et al. 2022](https://doi.org/10.1137/21m140657x), *Planar Turán Number of the 6-Cycle*


### Combinatorial Plane Triangulations and One-Face Stellar Subdivision

`PaperLib.Combinatorics.PlanarExtremal.StellarTriangulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/StellarTriangulation.lean) · 28 public theorems · 20 definitions · 1,455 lines

Develops combinatorial plane triangulations (`SimpleGraph.PlanarRotation.IsTriangularRotation`), Euler's edge and face counts (`3n - 6` edges and `2n - 4` triangular faces), topological planarity, triangular-face dart extraction, base-case triangulations (`K_3`, `K_4`, and non-triangular `C_4`), one-face stellar subdivision (`SimpleGraph.stellarSubdivide`, `SimpleGraph.PlanarRotation.stellarSubdivide`), and constructive existence of connected $3$-vertex-connected plane triangulations of every order $n \ge 4$.

**Main declarations**

- `SimpleGraph.PlanarRotation.IsTriangularRotation`, `SimpleGraph.PlanarRotation.IsTriangularRotation.ncard_edgeSet_add_six`, `SimpleGraph.PlanarRotation.IsTriangularRotation.orbitCount_facePerm_add_four`, `SimpleGraph.PlanarRotation.IsTriangularRotation.isTopologicallyPlanar`, `SimpleGraph.PlanarRotation.IsTriangularRotation.exists_triangular_face_dart`.
- `SimpleGraph.stellarSubdivide`, `SimpleGraph.PlanarRotation.stellarSubdivide`, `SimpleGraph.exists_triangulation_planarRotation`.

**Literature-linked results**

- *theorem, close match* — Proves Euler's 3n - 6 edge and 2n - 4 face identities for triangular rotations, preservation of triangular planarity under stellar subdivision, and existence of 3-connected plane triangulations. (28 declarations; Moon & Moser 1963; Tutte 1963)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Moon & Moser 1963](https://doi.org/10.2140/pjm.1963.13.629), *Simple paths on polyhedra*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*


### Noncrossing Linear Orderings and Outerplanarity of Finite Forests and Trees

`PaperLib.Combinatorics.PlanarExtremal.TreeOuterplanar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/TreeOuterplanar.lean) · 13 public theorems · 4 definitions · 524 lines

This module introduces **noncrossing linear orderings** (`SimpleGraph.IsNoncrossingOrdering`) of simple graphs, proves that every simple graph admitting a noncrossing real linear ordering is outerplanar (`SimpleGraph.IsNoncrossingOrdering.isOuterplanar`) via a convex-cone apex drawing with lower parabolic arcs, constructs a noncrossing ordering for every finite acyclic simple graph (`SimpleGraph.IsAcyclic.exists_isNoncrossingOrdering`) by inductive leaf peeling, and concludes that every finite forest and every finite tree is outerplanar (`SimpleGraph.isOuterplanar_of_isAcyclic_of_finite`, `SimpleGraph.IsTree.isOuterplanar`).

**Main declarations**

- `SimpleGraph.IsNoncrossingOrdering`, `SimpleGraph.isNoncrossingOrdering_def`, `SimpleGraph.isNoncrossingOrdering_iff`, `SimpleGraph.IsNoncrossingOrdering.injective`, `SimpleGraph.IsNoncrossingOrdering.noncrossing`, `SimpleGraph.IsNoncrossingOrdering.mono`, `SimpleGraph.IsNoncrossingOrdering.comp_strictMono`: noncrossing linear orderings on arbitrary linearly ordered codomains and their basic API.
- `SimpleGraph.IsNoncrossingOrdering.isOuterplanar`: any simple graph admitting a noncrossing real ordering is outerplanar.
- `SimpleGraph.IsAcyclic.exists_isNoncrossingOrdering`: every finite acyclic simple graph admits a noncrossing real linear ordering.
- `SimpleGraph.isOuterplanar_of_isAcyclic_of_finite`, `SimpleGraph.IsTree.isOuterplanar`: every finite forest (acyclic simple graph) and every finite tree is outerplanar.
- `SimpleGraph.isNoncrossingOrdering_pathGraph`, `SimpleGraph.isOuterplanar_starGraph`, `SimpleGraph.not_exists_isNoncrossingOrdering_completeGraph_fin4`: concrete positive and negative sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves that noncrossing linear orderings imply outerplanarity and constructs noncrossing orderings for all finite acyclic graphs, forests, and trees. (13 declarations; Sysło 1979; Felsner 2004)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Sysło 1979](https://doi.org/10.1016/0012-365x(79)90060-8), *Characterizations of outerplanar graphs*; [Felsner 2004](https://doi.org/10.37236/1768), *Lattice Structures from Planar Graphs*


### Weighted Edge Subdivisions of Simple Graphs and Planar Rotations

`PaperLib.Combinatorics.PlanarExtremal.WeightedSubdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarExtremal/WeightedSubdivision.lean) · 15 public theorems · 14 definitions · 1,306 lines

Constructs the canonical weighted edge subdivision `SimpleGraph.weightedSubdivide` of a simple graph `G : SimpleGraph V` with edge weights `w : Sym2 V → ℕ`, replacing each edge `e` by a path of length `w e` (introducing `w e - 1` internal degree-`2` vertices). Proves exact vertex and edge counts, degree preservation at original vertices, connectivity preservation, canonical lifting of genus-zero `PlanarRotation` systems (and hence topological planarity), and exact cycle-length and girth correspondence with weighted cycles in `G`.

**Main declarations**

- `SimpleGraph.WeightedSubdivideVert`, `SimpleGraph.WeightedSubdivideAdj`, `SimpleGraph.weightedSubdivide`, `SimpleGraph.weightedSubdivide_def`, `SimpleGraph.weightedSubdivide_adj`, `SimpleGraph.weightedSubdivide_adj_inl_inl`, `SimpleGraph.weightedSubdivide_adj_inl_inr`, `SimpleGraph.weightedSubdivide_adj_inr_inl`, `SimpleGraph.weightedSubdivide_adj_inr_inr`: canonical carrier and adjacency API.
- `SimpleGraph.card_weightedSubdivideVert`, `SimpleGraph.ncard_edgeSet_weightedSubdivide`, `SimpleGraph.degree_weightedSubdivide_inl`, `SimpleGraph.degree_weightedSubdivide_inr`, `SimpleGraph.Connected.weightedSubdivide`: order, size, degree, and connectivity invariants.
- `SimpleGraph.PlanarRotation.weightedSubdivide`, `SimpleGraph.PlanarRotation.isTopologicallyPlanar_weightedSubdivide`: canonical planar rotation lift and topological planarity preservation.
- `SimpleGraph.HasCycleOfLength.weightedSubdivide_of_cycle`, `SimpleGraph.exists_cycle_length_eq_sum_weights_of_weightedSubdivide`, `SimpleGraph.girth_weightedSubdivide_eq`: exact bijection between cycle lengths of `G.weightedSubdivide w` and `w`-weighted cycle lengths in `G`, yielding exact girth determination.

**Literature-linked results**

- *theorem, close match* — Proves exact vertex and edge counts, degree preservation, connectivity transfer, topological planarity lifting, and weighted-cycle girth correspondence. (15 declarations; Dowden 2016; Tutte 1963)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Dowden 2016](https://doi.org/10.1002/jgt.21991), *Extremal C4-Free/C5-Free Planar Graphs*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*


