# Surface Embedding

Area `PaperLib.Combinatorics.SurfaceEmbedding` of DeepMind's PaperLib: 32 modules, 738 public theorems, 255 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlternatingGluing` | 2 | Double Four-Cycle Packings and Alternating Gluing for Box Products with Paths |
| `Basic` | 61 | Closed 2-Cell Surface Embeddings of Simple Graphs |
| `BridgeGluing` | 3 | Bridge Gluing Genus Bounds and Quadrilateral Embeddings from Degree-4 Faces |
| `CutComplex` | 11 | Combinatorial Capped Complex and Cut-and-Cap Euler Characteristic |
| `CutComponents` | 10 | Connected Components of Cut-and-Cap Surfaces and Shared-Face Cycle Bounds |
| `CutGraph` | 40 | Combinatorial Cut Graph and Boundary Circles Along Disjoint Simple Cycles |
| `CycleDoubleCover` | 35 | Cycle Double Covers, Cubic Embedding Equivalence, and Open Conjectures |
| `CyclicConnectivity` | 26 | Cyclic Edge Connectivity of Simple Graphs |
| `DualRibbonTree` | 25 | Dual Complementary Spanning Trees, Ribbon-Tree Contours, and Non-Crossing Ports |
| `DualRotationMap` | 13 | Dual Spherical Rotation Maps |
| `EmbeddingScheme` | 122 | Combinatorial Embedding Schemes, Local Changes, and Re-Embeddings |
| `Examples` | 5 | Concrete Witnesses for Simple-Graph Surface Embeddings |
| `FaceHypergraph` | 35 | Face Hypergraphs of Closed 2-Cell Embeddings and Planar Triangulations |
| `FacialDistance` | 28 | Facial Distance in Closed Surface Embeddings |
| `FacialDistanceGenus` | 5 | Strong-Embedding Genus Lower Bounds via Facial Distance |
| `FourCliqueBound` | 2 | Four-Clique Bound for $K_5$-Minor-Free and Wagner-Planar Graphs |
| `GraphConnection` | 24 | Group-Valued Graph Connections and Global Flatness on Genus-0 Surface Embeddings |
| `Homology` | 14 | $\mathbb{F}_2$ Homological Independence of Cycles and Genus Bounds |
| `Iso` | 46 | Graph-Isomorphism Transport for Surface Embeddings and Cycle Double Covers |
| `LinkSplitting` | 23 | Cycle Families, $\mathbb{F}_2$ Face Sums, and Vertex-Link Arc Splitting |
| `PetrieLaplacian` | 9 | $\mathbb{F}_2$ Graph Laplacian and Shank's Petrie–Laplacian Formula |
| `PlanarFacialDistance` | 16 | Planar Facial-Distance Menger Duality |
| `PlanarRotation` | 21 | Equivalence of Genus-Zero Surface Embeddings and Planar Rotation Systems |
| `PlanarTriangulationDual` | 55 | Oriented Planar Triangulations, Trivalent Dual Graphs, and Vertex-Link Cycles |
| `PlaneGraph` | 30 | Combinatorial Plane Graphs and Oriented Cycle Boundary Theory |
| `ProductGluing` | 33 | Orientable 4-Face Handle Gluing for Graph Rotation Systems |
| `SphereOrientability` | 2 | Sphere Orientability of Closed Polygonal Surface Models |
| `Subdivision` | 7 | Strong Polyhedrality of Genus-0 Embeddings of Subdivisions of 3-Connected Graphs |
| `SubgraphRestriction` | 13 | Subgraph Rotation Restriction and the Sector-Face Lemma |
| `SurfaceCutting` | 3 | Combinatorial Surface Cutting and Disc Capping Along Disjoint Simple Cycles |
| `SurfaceGenus` | 13 | Euler Bound, Orientable Parity, and Combinatorial Genus of Closed Surface Models |
| `TorusWitness` | 6 | Concrete Toroidal Embedding of $K_{3,3}$ |

### Double Four-Cycle Packings and Alternating Gluing for Box Products with Paths

`PaperLib.Combinatorics.SurfaceEmbedding.AlternatingGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/AlternatingGluing.lean) · 2 public theorems · 11 definitions · 851 lines

This module defines `SimpleGraph.DoubleFourCyclePacking`, packaging a connected finite simple graph `G` of minimum degree at least `2` with an all-degree-4 rotation system and two face-disjoint families of degree-4 faces each partitioning `V`, and proves:

- `SimpleGraph.DoubleFourCyclePacking.iso`: transport of packings along graph isomorphisms.
- `SimpleGraph.DoubleFourCyclePacking.admitsQuadrilateralEmbedding`: every graph admitting a `DoubleFourCyclePacking` admits a strong orientable quadrilateral surface embedding.
- `SimpleGraph.DoubleFourCyclePacking.boxProd_pathGraph_add_one`: for every `m : ℕ`, the box product `G □ SimpleGraph.pathGraph (m + 1)` also admits a `DoubleFourCyclePacking`, proved by alternating 4-face handle gluing across consecutive slices.

**Main declarations**

- `SimpleGraph.DoubleFourCyclePacking`
- `SimpleGraph.DoubleFourCyclePacking.iso`
- `SimpleGraph.DoubleFourCyclePacking.admitsQuadrilateralEmbedding`
- `SimpleGraph.DoubleFourCyclePacking.boxProd_pathGraph_add_one`

**Literature-linked results**

- *theorem, close match* — Existence of quadrilateral embeddings from double four-cycle packings and extension along path box products. (2 declarations; Ringel 1965; Bouchet 1978; Nguyen Huy Xuong 1979)

**Sources**: [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Ringel 1965](https://doi.org/10.1007/bf02993245), *Das Geschlecht des vollständigen paaren Graphen*; [Bouchet 1978](https://doi.org/10.1016/0095-8956(78)90073-4), *Orientable and nonorientable genus of the complete bipartite graph*; [Nguyen Huy Xuong 1979](https://doi.org/10.1016/0095-8956(79)90058-3), *How to determine the maximum genus of a graph*


### Closed 2-Cell Surface Embeddings of Simple Graphs

`PaperLib.Combinatorics.SurfaceEmbedding.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/Basic.lean) · 61 public theorems · 27 definitions · 988 lines

This module builds the theory of closed 2-cell surface embeddings of simple graphs (`SimpleGraph.SurfaceEmbedding`) on top of `TauCeti.SurfaceModel` and its combinatorial genus theory (`PaperLib.Combinatorics.SurfaceEmbedding.SurfaceGenus`):

1. **Closed 2-cell embeddings (`SimpleGraph.SurfaceEmbedding`)**: a bundled closed `TauCeti.SurfaceModel` whose one-skeleton is definitionally `G.toSerreGraph`, supporting universe-polymorphic face reindexing (`reindexFace`), face boundary vertices/edges, and closed face boundary walks (`faceWalk`).
2. **Strong, induced, nonseparating, and polyhedral embeddings**:
- `Φ.IsStrong`: every face has length `≥ 3` and injective boundary vertices, proved equivalent to `∀ f, (Φ.faceWalk f).IsCycle` (`isStrong_iff_forall_isCycle`).
- `Φ.IsInducedCycleFace`, `Φ.IsNonseparatingFace`, `Φ.IsPolyhedral`, `Φ.IsStrongPolyhedral`.
3. **Graph-level genus invariants (`ℕ∞`-valued)**: `HasOrientableEmbedding`, `HasNonorientableEmbedding`, `HasStrongEmbedding`, `HasOrientableStrongEmbedding` and their `ℕ∞` infima `orientableGenus`, `nonorientableGenus`, `strongGenus`, `orientableStrongGenus` (with `⊤` for non-existence and universe-independence via `reindexFace`).
4. **Handshake and girth--face-length bounds**: `sum_sides_eq_two_mul_edgeCard`, `mul_faceCard_le_two_mul_edgeCard`, and `egirth_le_sides_of_two_le_degree` (every face of a closed 2-cell embedding of a graph of minimum degree `≥ 2` has length at least `G.egirth`).

**Main declarations**

- `SimpleGraph.SurfaceEmbedding`, `SimpleGraph.SurfaceEmbedding.toSurfaceModel`, `SimpleGraph.SurfaceEmbedding.toSurfaceModel_isClosed`, `SimpleGraph.SurfaceEmbedding.reindexFace`.
- `SimpleGraph.SurfaceEmbedding.faceVertex`, `SimpleGraph.SurfaceEmbedding.faceVertices`, `SimpleGraph.SurfaceEmbedding.faceEdges`, `SimpleGraph.SurfaceEmbedding.faceWalk`.
- `SimpleGraph.SurfaceEmbedding.IsStrong`, `SimpleGraph.SurfaceEmbedding.isStrong_iff_forall_isCycle`, `SimpleGraph.SurfaceEmbedding.IsInducedCycleFace`, `SimpleGraph.SurfaceEmbedding.IsNonseparatingFace`, `SimpleGraph.SurfaceEmbedding.IsPolyhedral`, `SimpleGraph.SurfaceEmbedding.IsStrongPolyhedral`.
- `SimpleGraph.HasOrientableEmbedding`, `SimpleGraph.HasNonorientableEmbedding`, `SimpleGraph.HasStrongEmbedding`, `SimpleGraph.HasOrientableStrongEmbedding`, `SimpleGraph.orientableGenus`, `SimpleGraph.nonorientableGenus`, `SimpleGraph.strongGenus`, `SimpleGraph.orientableStrongGenus`.
- `SimpleGraph.SurfaceEmbedding.sum_sides_eq_two_mul_edgeCard`, `SimpleGraph.SurfaceEmbedding.mul_faceCard_le_two_mul_edgeCard`, `SimpleGraph.SurfaceEmbedding.egirth_le_sides_of_two_le_degree`.
- `SimpleGraph.toSerreGraph_connected_of_connected`, `SimpleGraph.SurfaceEmbedding.support_dropLast_eq_map_fst`.

**Literature-linked results**

- *theorem, close match* — Euler characteristic bounds, facial walk parity, strong-embedding invariants, and genus monotonicity properties. (61 declarations; Tutte 1963; Battle, Harary & Kodama 1962; Thomassen 1990; Miller 1987)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Battle, Harary & Kodama 1962](https://doi.org/10.1090/s0002-9904-1962-10847-7), *Additivity of the genus of a graph*; [Thomassen 1990](https://doi.org/10.1016/0095-8956(90)90115-g), *Embeddings of graphs with no short noncontractible cycles*; [Miller 1987](https://doi.org/10.1016/0095-8956(87)90028-1), *An additivity theorem for the genus of a graph*


### Bridge Gluing Genus Bounds and Quadrilateral Embeddings from Degree-4 Faces

`PaperLib.Combinatorics.SurfaceEmbedding.BridgeGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/BridgeGluing.lean) · 3 public theorems · 1 definitions · 704 lines

This module develops two surface-embedding building blocks for finite simple-graph rotation systems (`SimpleGraph.IsGraphRotation`, `SimpleGraph.rotationGenus`, `SimpleGraph.graphGenus`) and closed 2-cell quadrilateral surface embeddings (`SimpleGraph.AdmitsQuadrilateralEmbedding`):

1. **First-bridge genus invariance (`FirstBridgeGluing`)**:
- `SimpleGraph.graphGenus_sup_edge_eq_of_not_reachable`: adding a single bridge edge `edge x y` between unreachable vertices `x` and `y` leaves `graphGenus` unchanged.
- `SimpleGraph.graphGenus_sum_sup_bridges_le`: adding a nonempty finset `E` of cross-bridges to a disjoint sum `G₁ ⊕g G₂` gives genus at most `G₁.graphGenus + G₂.graphGenus + E.card - 1`.
2. **Quadrilateral surface embeddings from degree-4 rotation faces (`QuadFromDegreeFour`)**:
- `SimpleGraph.admitsQuadrilateralEmbedding_of_forall_faceDegree_eq_four`: any connected finite graph of minimum degree at least `2` with an all-degree-4 rotation system admits a strong orientable quadrilateral surface embedding.

**Main declarations**

- `SimpleGraph.graphGenus_sup_edge_eq_of_not_reachable`
- `SimpleGraph.graphGenus_sum_sup_bridges_le`
- `SimpleGraph.admitsQuadrilateralEmbedding_of_forall_faceDegree_eq_four`

**Literature-linked results**

- *theorem, close match* — Bridge-addition invariance of orientable graph genus and quadrilateral embedding construction from degree-4 faces. (3 declarations; Battle, Harary & Kodama 1962; Miller 1987; Nordhaus, Stewart & White 1971; Nguyen Huy Xuong 1979)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Battle, Harary & Kodama 1962](https://doi.org/10.1090/s0002-9904-1962-10847-7), *Additivity of the genus of a graph*; [Miller 1987](https://doi.org/10.1016/0095-8956(87)90028-1), *An additivity theorem for the genus of a graph*; [Nordhaus, Stewart & White 1971](https://doi.org/10.1016/0095-8956(71)90036-0), *On the maximum genus of a graph*; [Nguyen Huy Xuong 1979](https://doi.org/10.1016/0095-8956(79)90058-3), *How to determine the maximum genus of a graph*


### Combinatorial Capped Complex and Cut-and-Cap Euler Characteristic

`PaperLib.Combinatorics.SurfaceEmbedding.CutComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/CutComplex.lean) · 11 public theorems · 2 definitions · 744 lines

Building on `PaperLib.Combinatorics.SurfaceEmbedding.CutGraph`, this module attaches one new polygonal disc along each cyclic boundary component `q : K.BComp` of the cut one-skeleton `K.cutGraph` to form `CycleCut.capComplex : TauCeti.PolygonalComplex`, and proves:

1. **Two-sided edge incidence (`capComplex_sideCount_eq_two`)**: every geometric edge of `K.cutGraph` lies on two face sides in `K.capComplex`.
2. **Surface vertex links (`capComplex_hasSurfaceLink`)**: every vertex of `K.cutGraph` (both unsplit non-cycle vertices and split boundary vertices) has a closed circle link in `K.capComplex`.
3. **Euler characteristic shift (`capComplex_eulerChar`)**: `K.capComplex.eulerChar = Φ.eulerChar + Nat.card K.BComp`.

**Main declarations**

- `SimpleGraph.SurfaceEmbedding.CycleCut.capComplex`: the capped `TauCeti.PolygonalComplex`.
- `SimpleGraph.SurfaceEmbedding.CycleCut.capComplex_sideCount_eq_two`, `SimpleGraph.SurfaceEmbedding.CycleCut.capComplex_hasSurfaceLink`, `SimpleGraph.SurfaceEmbedding.CycleCut.capComplex_eulerChar`.

**Literature-linked results**

- *theorem, close match* — Surface-link axioms, closedness, and cut-and-cap Euler characteristic identities for capped complexes. (11 declarations; Thomassen 1990; Miller 1987; Vitray 1992)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Thomassen 1990](https://doi.org/10.1016/0095-8956(90)90115-g), *Embeddings of graphs with no short noncontractible cycles*; [Miller 1987](https://doi.org/10.1016/0095-8956(87)90028-1), *An additivity theorem for the genus of a graph*; [Vitray 1992](https://doi.org/10.1016/0095-8956(92)90063-4), *The 2 and 3 representative projective planar embeddings*


### Connected Components of Cut-and-Cap Surfaces and Shared-Face Cycle Bounds

`PaperLib.Combinatorics.SurfaceEmbedding.CutComponents` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/CutComponents.lean) · 10 public theorems · 7 definitions · 858 lines

This module extends the cycle-cutting infrastructure of `SurfaceCutting`/`Homology` to arbitrary (possibly separating) finite families of pairwise vertex-disjoint simple cycles in a closed 2-cell surface embedding `Φ : G.SurfaceEmbedding`:

1. **Sphere orientability & non-orientable genus lower bound** (lifted to `SurfaceEmbedding`):
- `isOrientable_of_eulerChar_eq_two`: `Φ.eulerChar = 2 → Φ.IsOrientable`.
- `one_le_genus_of_not_isOrientable`: `¬ Φ.IsOrientable → 1 ≤ Φ.genus`.
2. **Face-sum boundary characterization (`faceSumEdges_eq_empty_iff`)**: In any closed connected 2-cell surface embedding `Φ`, `Φ.faceSumEdges Ψ = ∅` if and only if `Ψ = ∅` or `Ψ = Set.univ`.
3. **Component decomposition of `CycleCut.capComplex`**: Without assuming homological independence, cutting along a finite family of pairwise vertex-disjoint simple cycles and capping each boundary circle produces a finite disjoint union of closed `TauCeti.SurfaceModel` components `K.compModel c` (`c : K.CutComp`). Summing `eulerChar ≤ 2` over components gives `Φ.eulerChar + Nat.card K.BComp ≤ 2 * Nat.card K.CutComp`.
4. **Shared-face nonseparating cycle bound (`card_le_two_sub_eulerChar_of_shared_face_nonseparating`)**: If every cycle `cyc i` shares an edge with a single face `F₀ : Φ.Face` and no singleton `{i}` is surface-separating in `Φ`, then `Fintype.card ι ≤ 2 - Φ.eulerChar`.

**Main declarations**

- `SimpleGraph.SurfaceEmbedding.isOrientable_of_eulerChar_eq_two`, `SimpleGraph.SurfaceEmbedding.one_le_genus_of_not_isOrientable`, `SimpleGraph.SurfaceEmbedding.isOrientable_of_genus_eq_zero`.
- `SimpleGraph.SurfaceEmbedding.faceSumEdges_eq_empty_iff`.
- `SimpleGraph.SurfaceEmbedding.CycleCut.CutComp`, `SimpleGraph.SurfaceEmbedding.CycleCut.compModel`, `SimpleGraph.SurfaceEmbedding.CycleCut.compModel_isClosed`, `SimpleGraph.SurfaceEmbedding.CycleCut.eulerChar_add_natCard_BComp_le_two_mul_natCard_CutComp`.
- `SimpleGraph.SurfaceEmbedding.card_le_two_sub_eulerChar_of_shared_face_nonseparating`.

**Literature-linked results**

- *theorem, close match* — Cut-component Euler characteristic bounds and genus reduction for arbitrary disjoint cycle families. (10 declarations; Thomassen 1990; Battle, Harary & Kodama 1962; Vitray 1992)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Thomassen 1990](https://doi.org/10.1016/0095-8956(90)90115-g), *Embeddings of graphs with no short noncontractible cycles*; [Battle, Harary & Kodama 1962](https://doi.org/10.1090/s0002-9904-1962-10847-7), *Additivity of the genus of a graph*; [Vitray 1992](https://doi.org/10.1016/0095-8956(92)90063-4), *The 2 and 3 representative projective planar embeddings*


### Combinatorial Cut Graph and Boundary Circles Along Disjoint Simple Cycles

`PaperLib.Combinatorics.SurfaceEmbedding.CutGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/CutGraph.lean) · 40 public theorems · 23 definitions · 806 lines

This module constructs the cut one-skeleton `SerreGraph` and boundary-component decomposition for a closed 2-cell surface embedding `Φ : G.SurfaceEmbedding` along a finite family of pairwise vertex-disjoint simple cycles `cyc : ∀ i, G.Walk (base i) (base i)`.

**Main declarations**

- `SimpleGraph.SurfaceEmbedding.CycleCut`: combinatorial cut data of `Φ` along pairwise vertex-disjoint simple cycles `cyc`.
- `SimpleGraph.SurfaceEmbedding.CycleCut.build`: constructs a `CycleCut` from any finite family of pairwise vertex-disjoint simple cycles.
- `SimpleGraph.SurfaceEmbedding.CycleCut.cutGraph`, `SimpleGraph.SurfaceEmbedding.CycleCut.bStep`, `SimpleGraph.SurfaceEmbedding.CycleCut.BComp`, `SimpleGraph.SurfaceEmbedding.CycleCut.existsUnique_capSide`.

**Literature-linked results**

- *theorem, close match* — Combinatorial bijection laws and boundary-component cardinality formulas for surface cutting along disjoint cycles. (40 declarations; Thomassen 1990; Miller 1987; Vitray 1992)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Thomassen 1990](https://doi.org/10.1016/0095-8956(90)90115-g), *Embeddings of graphs with no short noncontractible cycles*; [Miller 1987](https://doi.org/10.1016/0095-8956(87)90028-1), *An additivity theorem for the genus of a graph*; [Vitray 1992](https://doi.org/10.1016/0095-8956(92)90063-4), *The 2 and 3 representative projective planar embeddings*


### Cycle Double Covers, Cubic Embedding Equivalence, and Open Conjectures

`PaperLib.Combinatorics.SurfaceEmbedding.CycleDoubleCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/CycleDoubleCover.lean) · 35 public theorems · 9 definitions · 988 lines

Flags: states conjecture(s)

This module develops the theory of cycle double covers and orientable cycle double covers for simple graphs, their exact relation to strong closed 2-cell surface embeddings, and the canonical open conjectures in topological graph theory (formalized under standard Lean axioms as `Prop` predicates, never as axioms or megatheorems):

1. **Cycle double covers (`SimpleGraph.HasCycleDoubleCover`, `SimpleGraph.HasOrientableCycleDoubleCover`)**:
- `HasOrientableCycleDoubleCover.hasCycleDoubleCover`: every orientable cycle double cover yields an unoriented cycle double cover.
- `SurfaceEmbedding.IsStrong.hasCycleDoubleCover`: the facial cycles of any strong closed 2-cell surface embedding form a cycle double cover.
- `SurfaceEmbedding.IsStrong.hasOrientableCycleDoubleCover`: the consistently oriented facial cycles of any orientable strong closed 2-cell surface embedding form an orientable cycle double cover.
2. **Cubic equivalence**:
- `hasStrongEmbedding_of_hasCycleDoubleCover_of_cubic`: every finite connected cubic graph admitting a cycle double cover admits a strong closed 2-cell surface embedding (`∃ g, G.HasStrongEmbedding g`, equivalently `G.strongGenus < ⊤`).
- `hasOrientableStrongEmbedding_of_hasOrientableCycleDoubleCover_of_cubic`: the orientable analogue.
- `hasStrongEmbedding_iff_hasCycleDoubleCover_of_cubic` and `hasOrientableStrongEmbedding_iff_hasOrientableCycleDoubleCover_of_cubic`.
3. **Canonical open conjectures ((under standard Lean axioms) `Prop`)**:
- `CycleDoubleCoverConjecture` (Szekeres--Seymour): every finite bridgeless graph (`G.IsEdgeConnected 2`) has a cycle double cover.
- `OrientableCycleDoubleCoverConjecture` (Jaeger): every finite bridgeless graph has an orientable cycle double cover.
- `StrongEmbeddingConjecture` (Jaeger--Seymour): every finite 2-vertex-connected graph admits a strong closed 2-cell surface embedding (`G.strongGenus < ⊤`).
- `OrientableStrongEmbeddingConjecture` (Mohar): every finite 2-vertex-connected graph admits an orientable strong closed 2-cell surface embedding (`G.orientableStrongGenus < ⊤`).
- Under standard Lean axioms, conditional implications between the conjectures.
4. **Concrete positive and negative witnesses**:
- $K_4$ admits an orientable cycle double cover (hence also a cycle double cover).
- $K_2$ (a single bridge edge) admits no cycle double cover.

**Main declarations**

- `SimpleGraph.HasCycleDoubleCover`, `SimpleGraph.HasOrientableCycleDoubleCover`.
- `SimpleGraph.HasOrientableCycleDoubleCover.hasCycleDoubleCover`.
- `SimpleGraph.SurfaceEmbedding.IsStrong.hasCycleDoubleCover`, `SimpleGraph.SurfaceEmbedding.IsStrong.hasOrientableCycleDoubleCover`.
- `SimpleGraph.hasStrongEmbedding_of_hasCycleDoubleCover_of_cubic`, `SimpleGraph.hasOrientableStrongEmbedding_of_hasOrientableCycleDoubleCover_of_cubic`, `SimpleGraph.hasStrongEmbedding_iff_hasCycleDoubleCover_of_cubic`, `SimpleGraph.hasOrientableStrongEmbedding_iff_hasOrientableCycleDoubleCover_of_cubic`.
- `SimpleGraph.CycleDoubleCoverConjecture`, `SimpleGraph.OrientableCycleDoubleCoverConjecture`, `SimpleGraph.StrongEmbeddingConjecture`, `SimpleGraph.OrientableStrongEmbeddingConjecture`.
- `SimpleGraph.hasOrientableCycleDoubleCover_completeGraph_fin4`, `SimpleGraph.not_hasCycleDoubleCover_completeGraph_fin2`.
- `SimpleGraph.HasOrientableMinCDCGirthReduction`, `SimpleGraph.HasNonorientableMinCDCGirthReduction`, `SimpleGraph.hasOrientableMinCDCGirthReduction_of_cdc`, `SimpleGraph.hasNonorientableMinCDCGirthReduction_of_cdc`, `SimpleGraph.hasNonorientableMinCDCGirthReduction_zero`, `SimpleGraph.HasOrientableMinCDCGirthReduction.mono_left`, `SimpleGraph.HasNonorientableMinCDCGirthReduction.mono_left`.

**Literature-linked results**

- *conjecture, exact match* — Cycle Double Cover Conjecture for bridgeless simple graphs. (1 declaration; Huck & Kochol 1995; Jamshy & Tarsi 1992; Fan 1992; Tarsi 1986)
- *conjecture, exact match* — Orientable Cycle Double Cover Conjecture for bridgeless simple graphs. (1 declaration; Huck & Kochol 1995; Jamshy & Tarsi 1992; Fan 1992; Tarsi 1986)
- *conjecture, exact match* — Strong Embedding Conjecture asserting every 2-connected graph has a closed 2-cell embedding with simple cycle faces. (1 declaration; Huck & Kochol 1995; Jamshy & Tarsi 1992; Fan 1992; Tarsi 1986)
- *conjecture, exact match* — Orientable Strong Embedding Conjecture for 2-connected simple graphs. (1 declaration; Huck & Kochol 1995; Jamshy & Tarsi 1992; Fan 1992; Tarsi 1986)
- *theorem, close match* — Equivalence between strong closed 2-cell surface embeddings and cycle double covers plus cubic reduction theorems. (35 declarations; Huck & Kochol 1995; Jamshy & Tarsi 1992; Fan 1992; Tarsi 1986)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Huck & Kochol 1995](https://doi.org/10.1006/jctb.1995.1029), *Five Cycle Double Covers of Some Cubic Graphs*; [Jamshy & Tarsi 1992](https://doi.org/10.1016/0095-8956(92)90018-s), *Short cycle covers and the cycle double cover conjecture*; [Fan 1992](https://doi.org/10.1016/0095-8956(92)90069-a), *Integer flows and cycle covers*; [Tarsi 1986](https://doi.org/10.1016/0095-8956(86)90054-7), *Semi-duality and the cycle double cover conjecture*


### Cyclic Edge Connectivity of Simple Graphs

`PaperLib.Combinatorics.SurfaceEmbedding.CyclicConnectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/CyclicConnectivity.lean) · 26 public theorems · 3 definitions · 690 lines

This module defines *cyclic $k$-edge connectivity* (`SimpleGraph.IsCyclicallyEdgeConnected`) for simple graphs and develops reusable edge-boundary, vertex-connectivity, acyclic-cut, and bipartite cubic cut-classification lemmas on `G.paEdgeBdy U` and `G.induce U`:

1. **Cyclic $k$-edge connectivity**: `SimpleGraph.HasCycleInComponent`, `SimpleGraph.IsCyclicallyEdgeConnected`, monotonicity, isomorphism invariance, and the base bound on graphs of order at most `5` (including $K_4$).
2. **Edge boundary and degree sum**: `SimpleGraph.paEdgeBdy_subset_edgeSet`, `SimpleGraph.sum_degree_eq_two_mul_ncard_induce_add_ncard_paEdgeBdy`, and `SimpleGraph.IsRegularOfDegree.mul_ncard_eq_two_mul_ncard_induce_add_ncard_paEdgeBdy`.
3. **Connectivity cut bounds**: `SimpleGraph.le_ncard_paEdgeBdy_of_isEdgeConnected`, `SimpleGraph.three_le_ncard_paEdgeBdy_of_isVertexConnected_three`, and connectedness of both sides of cuts of size at most `5` in 3-edge- and 3-vertex-connected finite graphs.
4. **Acyclic induced cuts and cubic cut classification**: `SimpleGraph.HasCycleInSet`, the forest edge bound `SimpleGraph.ncard_edgeSet_induce_add_one_le_of_not_hasCycleInSet`, the cubic acyclic 3-cut lemma, and the cubic acyclic 4-cut lemma.
5. **Cyclic connectivity and bipartite 3-cut monochromaticity**: `SimpleGraph.not_hasCycleInSet_or_compl_of_isCyclicallyEdgeConnected`, `SimpleGraph.exists_four_bond_of_cyclically_four_not_five`, and `SimpleGraph.exists_bool_eq_of_bipartite_cubic_paEdgeBdy_three`.

**Main declarations**

- `SimpleGraph.HasCycleInComponent`, `SimpleGraph.IsCyclicallyEdgeConnected`, `SimpleGraph.isCyclicallyEdgeConnected_def`, `SimpleGraph.isCyclicallyEdgeConnected_iff`, `SimpleGraph.IsCyclicallyEdgeConnected.mono`, `SimpleGraph.Iso.isCyclicallyEdgeConnected_iff`, `SimpleGraph.isCyclicallyEdgeConnected_completeGraph_fin4`.
- `SimpleGraph.paEdgeBdy_subset_edgeSet`, `SimpleGraph.sum_degree_eq_two_mul_ncard_induce_add_ncard_paEdgeBdy`, `SimpleGraph.IsRegularOfDegree.mul_ncard_eq_two_mul_ncard_induce_add_ncard_paEdgeBdy`.
- `SimpleGraph.le_ncard_paEdgeBdy_of_isEdgeConnected`, `SimpleGraph.three_le_ncard_paEdgeBdy_of_isVertexConnected_three`, `SimpleGraph.connected_induce_of_isEdgeConnected_three_of_ncard_paEdgeBdy_le_five`, `SimpleGraph.connected_induce_of_isVertexConnected_three_of_ncard_paEdgeBdy_le_five`.
- `SimpleGraph.HasCycleInSet`, `SimpleGraph.hasCycleInSet_def`, `SimpleGraph.hasCycleInSet_iff`, `SimpleGraph.not_hasCycleInSet_iff_isAcyclic`, `SimpleGraph.ncard_edgeSet_induce_add_one_le_of_not_hasCycleInSet`, `SimpleGraph.ncard_eq_one_of_cubic_of_not_hasCycleInSet_of_paEdgeBdy_le_three`, `SimpleGraph.ncard_eq_two_and_exists_adj_of_cubic_of_not_hasCycleInSet_of_paEdgeBdy_eq_four`.
- `SimpleGraph.not_hasCycleInSet_or_compl_of_isCyclicallyEdgeConnected`, `SimpleGraph.exists_four_bond_of_cyclically_four_not_five`.
- `SimpleGraph.exists_bool_eq_of_bipartite_cubic_paEdgeBdy_three`.

**Literature-linked results**

- *theorem, close match* — Monotonicity, minimum-order bounds, and cubic vertex-cut properties for cyclically edge-connected graphs. (26 declarations; Lou & Holton 1993; Tutte 1961)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Lou & Holton 1993](https://doi.org/10.1016/0012-365x(93)90229-m), *Lower bound of cyclic edge connectivity for n-extendability of regular graphs*; [Tutte 1961](https://doi.org/10.1016/s1385-7258(61)50045-5), *A theory of 3-connected graphs*


### Dual Complementary Spanning Trees, Ribbon-Tree Contours, and Non-Crossing Ports

`PaperLib.Combinatorics.SurfaceEmbedding.DualRibbonTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/DualRibbonTree.lean) · 25 public theorems · 7 definitions · 1,240 lines

For a strong, consistently oriented, simple-dual closed 2-cell surface embedding `Φ` of Euler characteristic `Φ.eulerChar = 2` and a spanning tree `T ≤ G`, this module develops the dual complementary spanning tree on `Φ.Face`, the cyclic face-rotation permutation on dual darts, the ribbon-tree boundary contour permutation, its single-cycle transitivity theorem, and the non-crossing chord pairing of external port darts crossing `T`:

1. **Dual complementary spanning tree**: `SurfaceEmbedding.dualComplSpanningTree` retains those dual edges whose corresponding primal edge lies outside `T.edgeSet`, and `SurfaceEmbedding.dualComplSpanningTree_isTree` proves that it is a spanning tree of `Φ.dualGraph` whenever `Φ.eulerChar = 2` and `T` is a spanning tree of `G`.
2. **Dual face-rotation permutation**: `SurfaceEmbedding.dualVertRotPerm` rotates each dual dart `e` around `e.fst` along `PolygonalComplex.nextCorner`, preserving `e.fst`, stepping through `Φ.side u` via `finRotate (Φ.sides u)`, and having minimal period `Φ.sides e.fst` (equal to `3` when `Φ.IsTriangulation`).
3. **Ribbon-tree contour permutation and single-cycle theorem**: `SurfaceEmbedding.dualTreeContourPerm` crosses dual tree edges (`∉ T.edgeSet`) and turns along `dualVertRotPerm`, while reflecting at external port darts (`∈ T.edgeSet`). Theorem `SurfaceEmbedding.dualTreeContourPerm_sameCycle` proves that `dualTreeContourPerm` acts as a single transitive cycle on `Φ.dualGraph.Dart`.
4. **Non-crossing external port pairing**: `SurfaceEmbedding.dualTreeContourEquiv` and `SurfaceEmbedding.dualTreeContourIdx` enumerate `Φ.dualGraph.Dart` by `Fin (Nat.card Φ.dualGraph.Dart)` along the single contour cycle from any base dart `e₀`, and `SurfaceEmbedding.dualTreeContourPerm_ports_noncrossing` proves that partner port pairs `{idx a, idx a.symm}` and `{idx b, idx b.symm}` for distinct primal tree edges never cross.
5. **Concrete `[Nontrivial]` witnesses on $K_4$**: `exists_k4_dualRibbonTree_witnesses` exhibits both the transitive `12`-cycle for a spanning star tree of $K_4$ and the failure of single-cycle transitivity when `T = ⊥` is non-spanning.

**Main declarations**

- `SimpleGraph.SurfaceEmbedding.dualComplSpanningTree`, `SimpleGraph.SurfaceEmbedding.dualComplSpanningTree_isTree`.
- `SimpleGraph.SurfaceEmbedding.dualVertRotPerm`, `SimpleGraph.SurfaceEmbedding.dualVertRotPerm_fst`, `SimpleGraph.SurfaceEmbedding.dualVertRotPerm_side`, `SimpleGraph.SurfaceEmbedding.dualVertRotPerm_minimalPeriod`, `SimpleGraph.SurfaceEmbedding.dualVertRotPerm_minimalPeriod_of_isTriangulation`.
- `SimpleGraph.SurfaceEmbedding.dualTreeContourPerm`, `SimpleGraph.SurfaceEmbedding.dualTreeContourPerm_apply_of_notMem`, `SimpleGraph.SurfaceEmbedding.dualTreeContourPerm_apply_of_mem`, `SimpleGraph.SurfaceEmbedding.dualTreeContourPerm_sameCycle`, `SimpleGraph.SurfaceEmbedding.dualTreeContourPerm_minimalPeriod`.
- `SimpleGraph.SurfaceEmbedding.dualTreeContourEquiv`, `SimpleGraph.SurfaceEmbedding.dualTreeContourIdx`, `SimpleGraph.SurfaceEmbedding.dualTreeContourPerm_ports_noncrossing`, `SimpleGraph.SurfaceEmbedding.dualTreeContourPerm_ports_lt_symm`.
- `SimpleGraph.exists_k4_dualRibbonTree_witnesses`.

**Literature-linked results**

- *theorem, close match* — Tree acyclicity, single-orbit contour cyclicity, and non-crossing port laws on planar duals. (25 declarations; Nguyen Huy Xuong 1979; Shank 1975; Richter 1991; Nordhaus, Stewart & White 1971)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Nguyen Huy Xuong 1979](https://doi.org/10.1016/0095-8956(79)90058-3), *How to determine the maximum genus of a graph*; [Shank 1975](https://doi.org/10.1007/bfb0069542), *The theory of left-right paths*; [Richter 1991](https://doi.org/10.1016/0012-365x(91)90119-m), *Spanning trees, Euler tours, medial graphs, left-right paths and cycle spaces*; [Nordhaus, Stewart & White 1971](https://doi.org/10.1016/0095-8956(71)90036-0), *On the maximum genus of a graph*


### Dual Spherical Rotation Maps

`PaperLib.Combinatorics.SurfaceEmbedding.DualRotationMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/DualRotationMap.lean) · 13 public theorems · 3 definitions · 257 lines

This module constructs the canonical dual rotation map on `SimpleGraph.dualGraph M` for any rotation map `M` with no dual loops and no parallel dual edges, proves sphericity equivalence, and specializes to finite 3-connected spherical maps:

1. **Dual dart bijection (`RotationMap.dualDartEquiv`)**: identifies `G.Dart` with `(dualGraph M).Dart` whenever `M` has no dual loops (`faceOf d ≠ faceOf d.symm`) and no parallel dual edges.
2. **Dual rotation map (`RotationMap.dualRotationMap`)**: defines the dual vertex rotation via conjugation of `M.facePerm` along `dualDartEquiv`, identifies its `facePerm` with the conjugate of `M.rot`, and proves `(M.dualRotationMap _ _).IsSpherical ↔ M.IsSpherical`.
3. **3-connected specialization (`IsSpherical.threeConnectedDualRotationMap`)**: proves that any finite 3-connected spherical rotation map has no dual loops or parallel dual edges and therefore admits a canonical spherical dual rotation map.

**Main declarations**

- `SimpleGraph.RotationMap.dualDartEquiv`, `SimpleGraph.RotationMap.dualDartEquiv_fst`, `SimpleGraph.RotationMap.dualDartEquiv_snd`, `SimpleGraph.RotationMap.dualDartEquiv_symm_dart`, `SimpleGraph.RotationMap.dualDartEquiv_symm_faceOf`, `SimpleGraph.RotationMap.dualDartEquiv_symm_faceOf_symm`, `SimpleGraph.RotationMap.dualDartEquiv_symm_symm_dart`, `SimpleGraph.RotationMap.dualDartEquiv_permCongr_paDartSymm`.
- `SimpleGraph.RotationMap.dualRotationMap`, `SimpleGraph.RotationMap.dualRotationMap_rot_def`, `SimpleGraph.RotationMap.dualRotationMap_facePerm_eq`, `SimpleGraph.RotationMap.isSpherical_dualRotationMap_iff`.
- `SimpleGraph.RotationMap.IsSpherical.faceOf_ne_faceOf_symm`, `SimpleGraph.RotationMap.IsSpherical.edge_eq_of_faceOf_eq`, `SimpleGraph.RotationMap.IsSpherical.threeConnectedDualRotationMap`, `SimpleGraph.RotationMap.IsSpherical.threeConnectedDualRotationMap_isSpherical`.

**Literature-linked results**

- *theorem, close match* — Dual permutation involutions, sphericity preservation, and Euler-characteristic duality. (13 declarations; Tutte 1963; Tutte 1961; Shank 1975)

**Sources**: [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Tutte 1961](https://doi.org/10.1016/s1385-7258(61)50045-5), *A theory of 3-connected graphs*; [Shank 1975](https://doi.org/10.1007/bfb0069542), *The theory of left-right paths*


### Combinatorial Embedding Schemes, Local Changes, and Re-Embeddings

`PaperLib.Combinatorics.SurfaceEmbedding.EmbeddingScheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/EmbeddingScheme.lean) · 122 public theorems · 47 definitions · 1,441 lines

This module develops combinatorial embedding schemes $(\rho, \lambda)$ for simple graphs on not necessarily orientable closed surfaces (Mohar--Thomassen, *Graphs on Surfaces*, Section 3.3):

1. **Embedding schemes (`SimpleGraph.EmbeddingScheme`)**: a `SimpleGraph.RotationMap G` paired with a symmetric signature `sig : G.Dart → Bool` (`true` = untwisted, `false` = twisted).
2. **Face traversal (`faceStep`, `revState`)**: the face-traversal permutation on `G.Dart × Bool` and reverse-traversal involution `revState` satisfying `revState * faceStep * revState = faceStep⁻¹` with no `revState`-fixed `faceStep`-orbit.
3. **Local changes and equivalence (`switchSet`, `localChange`, `Equiv`, `EquivClass`)**: switching at `S : Set V` conjugates `faceStep` and commutes with `revState`, preserving facial walks, strongness, Euler characteristic, and orientability; invariants lift to `EquivClass G`.
4. **Orientability and surface predicates**: `IsOrientable` (equivalent to every closed walk—and every simple cycle—having even `walkSign`), `eulerChar`, and `IsOnSphere`, `IsOnProjectivePlane`, `IsOnTorus`, `IsOnKleinBottle`.
5. **Strong schemes and cubic canonicalization**: `IsEdgeSimpleFace`, `IsStrong`, `isStrong_iff_forall_edgeSimple_of_cubic`, `reembed_reverse_equiv`, and `cubicReembedEquiv`.

**Main declarations**

- `SimpleGraph.EmbeddingScheme`, `SimpleGraph.EmbeddingScheme.ofRotationMap`, `SimpleGraph.EmbeddingScheme.reembed`, `SimpleGraph.EmbeddingScheme.twistedEdges`, `SimpleGraph.EmbeddingScheme.reverse`, `SimpleGraph.EmbeddingScheme.mapIso`.
- `SimpleGraph.EmbeddingScheme.signedRot`, `SimpleGraph.EmbeddingScheme.faceStep`, `SimpleGraph.EmbeddingScheme.revState`, `SimpleGraph.EmbeddingScheme.faceStep_conj_revState`, `SimpleGraph.EmbeddingScheme.not_sameCycle_faceStep_revState`.
- `SimpleGraph.EmbeddingScheme.DirFace`, `SimpleGraph.EmbeddingScheme.FaceWalk`, `SimpleGraph.EmbeddingScheme.faceWalkOf`, `SimpleGraph.EmbeddingScheme.faceWalkLen`, `SimpleGraph.EmbeddingScheme.faceWalkVert`, `SimpleGraph.EmbeddingScheme.faceWalkEdge`, `SimpleGraph.EmbeddingScheme.two_mul_natCard_faceWalk`, `SimpleGraph.EmbeddingScheme.IsEdgeSimpleFace`, `SimpleGraph.EmbeddingScheme.IsStrong`, `SimpleGraph.EmbeddingScheme.isStrong_iff_forall_edgeSimple_of_cubic`.
- `SimpleGraph.EmbeddingScheme.switchRotPerm`, `SimpleGraph.EmbeddingScheme.switchSet`, `SimpleGraph.EmbeddingScheme.localChange`, `SimpleGraph.EmbeddingScheme.Equiv`, `SimpleGraph.EmbeddingScheme.equiv_iff_reflTransGen_localChange`, `SimpleGraph.EmbeddingScheme.EquivClass`, `SimpleGraph.EmbeddingScheme.EquivClass.IsStrong`, `SimpleGraph.EmbeddingScheme.EquivClass.IsOrientable`, `SimpleGraph.EmbeddingScheme.EquivClass.eulerChar`, `SimpleGraph.EmbeddingScheme.EquivClass.IsOnSphere`, `SimpleGraph.EmbeddingScheme.EquivClass.IsOnProjectivePlane`, `SimpleGraph.EmbeddingScheme.EquivClass.IsOnTorus`, `SimpleGraph.EmbeddingScheme.EquivClass.IsOnKleinBottle`.
- `SimpleGraph.EmbeddingScheme.IsOrientable`, `SimpleGraph.EmbeddingScheme.isOrientable_iff_forall_closed_walkSign`, `SimpleGraph.EmbeddingScheme.isOrientable_iff_forall_isCycle_walkSign`, `SimpleGraph.EmbeddingScheme.not_isOrientable_iff_exists_isCycle_walkSign_false`, `SimpleGraph.EmbeddingScheme.eulerChar`, `SimpleGraph.EmbeddingScheme.IsOnSphere`, `SimpleGraph.EmbeddingScheme.IsOnProjectivePlane`, `SimpleGraph.EmbeddingScheme.IsOnTorus`, `SimpleGraph.EmbeddingScheme.IsOnKleinBottle`, `SimpleGraph.EmbeddingScheme.reembed_reverse_equiv`, `SimpleGraph.EmbeddingScheme.rot_ne_rot_inv_of_cubic`, `SimpleGraph.EmbeddingScheme.rot_eq_or_eq_inv_at_of_cubic`, `SimpleGraph.EmbeddingScheme.reembed_equiv_iff_eq_of_cubic`, `SimpleGraph.EmbeddingScheme.exists_equiv_reembed_of_cubic`, `SimpleGraph.EmbeddingScheme.cubicReembedEquiv`.

**Literature-linked results**

- *theorem, close match* — Invariance under local switching, orientability walk-sign criteria, and cubic re-embedding bijections. (122 declarations; Huck & Kochol 1995; Tarsi 1986; Thomassen 1990; Bouchet 1978)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Huck & Kochol 1995](https://doi.org/10.1006/jctb.1995.1029), *Five Cycle Double Covers of Some Cubic Graphs*; [Tarsi 1986](https://doi.org/10.1016/0095-8956(86)90054-7), *Semi-duality and the cycle double cover conjecture*; [Thomassen 1990](https://doi.org/10.1016/0095-8956(90)90115-g), *Embeddings of graphs with no short noncontractible cycles*; [Bouchet 1978](https://doi.org/10.1016/0095-8956(78)90073-4), *Orientable and nonorientable genus of the complete bipartite graph*


### Concrete Witnesses for Simple-Graph Surface Embeddings

`PaperLib.Combinatorics.SurfaceEmbedding.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/Examples.lean) · 5 public theorems · 4 definitions · 240 lines

This module provides concrete `[Nontrivial]` closed 2-cell surface embedding witnesses on top of `PaperLib.Combinatorics.SurfaceEmbedding.Basic`, starting with the tetrahedral genus-0 orientable strong embedding of $K_4$.

**Main declarations**

- `SimpleGraph.completeGraphFin4SurfaceEmbedding`: tetrahedral closed 2-cell embedding of `(⊤ : SimpleGraph (Fin 4))` with 4 triangular faces.
- `SimpleGraph.isOrientable_completeGraphFin4SurfaceEmbedding`, `SimpleGraph.isStrong_completeGraphFin4SurfaceEmbedding`, `SimpleGraph.genus_completeGraphFin4SurfaceEmbedding`.
- `SimpleGraph.orientableGenus_completeGraph_fin4`, `SimpleGraph.strongGenus_completeGraph_fin4`.

**Literature-linked results**

- *theorem, close match* — Orientability, strongness, and exact genus-zero verification for completeGraphFin4SurfaceEmbedding. (5 declarations; Tutte 1963; Ringel 1965; Bouchet 1978)

**Sources**: [Ringel 1974](https://doi.org/10.1007/978-3-642-65759-7), *Map Color Theorem*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Ringel 1965](https://doi.org/10.1007/bf02993245), *Das Geschlecht des vollständigen paaren Graphen*; [Bouchet 1978](https://doi.org/10.1016/0095-8956(78)90073-4), *Orientable and nonorientable genus of the complete bipartite graph*


### Face Hypergraphs of Closed 2-Cell Embeddings and Planar Triangulations

`PaperLib.Combinatorics.SurfaceEmbedding.FaceHypergraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/FaceHypergraph.lean) · 35 public theorems · 4 definitions · 366 lines

Given a closed 2-cell surface embedding `Φ` of a simple graph `G` (`SimpleGraph.SurfaceEmbedding`), its *face hypergraph* `Φ.faceHypergraph` (Kündgen–Ramamurthi) is the simple hypergraph on the vertex type `V` whose hyperedges are the face boundary vertex sets `Φ.faceVertices f`. We also develop triangulations (`IsTriangulation'`), planar closed 2-cell embeddings (`IsPlanar`, proved equivalent to `Φ.eulerChar = 2`), and planar triangulations (`IsPlanarTriangulation`), together with `3`-uniformity and concrete witnesses on $K_4$ and $K_{3,3}$.

**Main declarations**

- `SimpleGraph.SurfaceEmbedding.faceHypergraph`: the face hypergraph of a closed 2-cell embedding.
- `SimpleGraph.SurfaceEmbedding.IsTriangulation'`: every face is a simple 3-cycle.
- `SimpleGraph.SurfaceEmbedding.IsPlanar`: orientable closed 2-cell embedding of genus `0` (equivalently `Φ.eulerChar = 2`).
- `SimpleGraph.SurfaceEmbedding.IsPlanarTriangulation`: planar closed 2-cell triangulation.
- `SimpleGraph.SurfaceEmbedding.IsTriangulation'.isUniform_faceHypergraph`: the face hypergraph of any triangulation is `3`-uniform.
- `SimpleGraph.exists_isPlanarTriangulation_fin4`, `SimpleGraph.exists_not_isPlanar_and_not_isTriangulation`: positive and negative witnesses on $K_4$ and $K_{3,3}$.

**Literature-linked results**

- *theorem, close match* — Order, face-count bounds, and 3-uniform edge properties of surface face hypergraphs. (35 declarations; Kündgen & Ramamurthi 2002; Tutte 1963)

**Sources**: [Bretto 2013](https://doi.org/10.1007/978-3-319-00080-0), *Hypergraph Theory*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Kündgen & Ramamurthi 2002](https://doi.org/10.1006/jctb.2001.2107), *Coloring Face-Hypergraphs of Graphs on Surfaces*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*


### Facial Distance in Closed Surface Embeddings

`PaperLib.Combinatorics.SurfaceEmbedding.FacialDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/FacialDistance.lean) · 28 public theorems · 3 definitions · 747 lines

Flags: 1 formalization caveat

This module defines face chains, facial distance, and facial layers in a closed 2-cell surface embedding `Φ : G.SurfaceEmbedding`, together with strong-embedding incidence and layer-face extraction lemmas used to prove strong-embedding genus lower bounds:

1. **Face chains and facial distance (`IsFaceChain`, `facialDist`, `facialLayer`)**: A face chain from `x` to `y` is a nonempty list of faces `L` with `x ∈ Φ.faceVertices (L.head _)`, `y ∈ Φ.faceVertices (L.getLast _)`, and consecutive faces sharing a vertex. For `x ≠ y`, `Φ.facialDist x y` is the minimum length `r ≥ 1` of a face chain from `x` to `y`, and `Φ.facialLayer x v` is `0` for `v = x` and `Φ.facialDist x v` otherwise. We establish symmetry, the triangle inequality, the `1`-Lipschitz property across faces and edges, and the dual lower-bound principle from any `1`-Lipschitz potential.
2. **Strong-embedding face incidence (`exists_unique_two_faces_of_mem_edgeSet_of_isStrong`, `faceEdges_ne_of_ne_of_two_le_facialDist`)**: In any strong embedding, every edge lies on exactly two distinct faces, and when two vertices lie at facial distance at least `2`, distinct faces have distinct edge sets.
3. **Layer-face extraction (`exists_layer_nonfacial_faces`)**: Given `G.Adj x y`, a strong embedding `Φ₀` of `G - xy` with `2 ≤ Φ₀.facialDist x y`, and a strong embedding `Ψ` of `G`, there exists a `Ψ`-face `F_Ψ` containing `s(x, y)` such that for every `j < Φ₀.facialDist x y`, some `Φ₀`-face `C` lies in layers `{j, j + 1}`, shares an edge with `F_Ψ`, and is not a facial cycle of `Ψ`.
4. **Concrete witness**: on the tetrahedral sphere embedding of $K_4$, distinct vertices have facial distance `1`.

**Main declarations**

- `SimpleGraph.SurfaceEmbedding.IsFaceChain`, `SimpleGraph.SurfaceEmbedding.facialDist`, `SimpleGraph.SurfaceEmbedding.facialLayer`.
- `SimpleGraph.SurfaceEmbedding.facialLayer_le_add_one_of_mem_faceVertices`, `SimpleGraph.SurfaceEmbedding.le_facialLayer_of_lipschitz`, `SimpleGraph.SurfaceEmbedding.le_facialDist_of_lipschitz`.
- `SimpleGraph.SurfaceEmbedding.exists_unique_two_faces_of_mem_edgeSet_of_isStrong`, `SimpleGraph.SurfaceEmbedding.faceEdges_ne_of_ne_of_two_le_facialDist`, `SimpleGraph.SurfaceEmbedding.exists_layer_nonfacial_faces`.
- `SimpleGraph.facialDist_completeGraphFin4`.

**Literature-linked results**

- *theorem, close match* — Triangle inequality, strong-embedding incidence, and layer-extraction lemmas for facial distance. (28 declarations; Thomassen 1990; Battle, Harary & Kodama 1962; Miller 1987)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Thomassen 1990](https://doi.org/10.1016/0095-8956(90)90115-g), *Embeddings of graphs with no short noncontractible cycles*; [Battle, Harary & Kodama 1962](https://doi.org/10.1090/s0002-9904-1962-10847-7), *Additivity of the genus of a graph*; [Miller 1987](https://doi.org/10.1016/0095-8956(87)90028-1), *An additivity theorem for the genus of a graph*


### Strong-Embedding Genus Lower Bounds via Facial Distance

`PaperLib.Combinatorics.SurfaceEmbedding.FacialDistanceGenus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/FacialDistanceGenus.lean) · 5 public theorems · 1 definitions · 810 lines

This module proves strong-embedding genus lower bounds from facial distance in a closed surface embedding `Φ₀` of `G - xy`:

1. **Strong-polyhedral genus bound (`genus_ge_div_three_of_isStrongPolyhedral`)**: If `G.Adj x y` and `Φ₀` is a strongly polyhedral embedding of `G - xy`, then every strong embedding `Ψ` of `G` (orientable or non-orientable) has `Φ₀.facialDist x y / 3 ≤ Ψ.genus`.
2. **Polyhedral non-orientable genus bound (`genus_ge_of_isPolyhedral_not_isOrientable`, `genus_ge_div_three_of_isPolyhedral_not_isOrientable`)**: If `Φ₀` is polyhedral, then every non-orientable strong embedding `Ψ` of `G` has `(Φ₀.facialDist x y + 1) / 2 ≤ Ψ.genus` (hence `Φ₀.facialDist x y / 3 ≤ Ψ.genus`).
3. **Polyhedral orientable genus bound (`genus_ge_of_isPolyhedral_isOrientable`)**: If `Φ₀` is polyhedral and `2 ≤ Φ₀.facialDist x y`, then every orientable strong embedding `Ψ` of `G` has `(Φ₀.facialDist x y + 3) / 4 ≤ Ψ.genus`.
4. **Small facial-distance polyhedral bound (`genus_ge_div_three_of_isPolyhedral_of_le_eleven`)**: If `Φ₀` is polyhedral and `Φ₀.facialDist x y ≤ 11`, then every strong embedding `Ψ` of `G` (orientable or non-orientable) satisfies `Φ₀.facialDist x y / 3 ≤ Ψ.genus`.

**Main declarations**

- `SimpleGraph.SurfaceEmbedding.genus_ge_div_three_of_isStrongPolyhedral`.
- `SimpleGraph.SurfaceEmbedding.genus_ge_of_isPolyhedral_not_isOrientable`, `SimpleGraph.SurfaceEmbedding.genus_ge_div_three_of_isPolyhedral_not_isOrientable`, `SimpleGraph.SurfaceEmbedding.genus_ge_of_isPolyhedral_isOrientable`, `SimpleGraph.SurfaceEmbedding.genus_ge_div_three_of_isPolyhedral_of_le_eleven`.

**Literature-linked results**

- *theorem, close match* — Linear genus lower bounds in facial distance for orientable and non-orientable polyhedral embeddings. (5 declarations; Thomassen 1990; Miller 1987; Battle, Harary & Kodama 1962)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Thomassen 1990](https://doi.org/10.1016/0095-8956(90)90115-g), *Embeddings of graphs with no short noncontractible cycles*; [Miller 1987](https://doi.org/10.1016/0095-8956(87)90028-1), *An additivity theorem for the genus of a graph*; [Battle, Harary & Kodama 1962](https://doi.org/10.1090/s0002-9904-1962-10847-7), *Additivity of the genus of a graph*


### Four-Clique Bound for $K_5$-Minor-Free and Wagner-Planar Graphs

`PaperLib.Combinatorics.SurfaceEmbedding.FourCliqueBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/FourCliqueBound.lean) · 2 public theorems · 0 definitions · 249 lines

This module proves that every finite $K_5$-minor-free simple graph on $n \ge 3$ vertices (and in particular every finite Wagner-planar simple graph on $n \ge 3$ vertices) contains at most $n - 3$ cliques of size $4$ (`card_fourClique_le_sub_three_of_isWagnerPlanar`).

**Main declarations**

- `SimpleGraph.card_fourClique_le_sub_three_of_not_isMinor_completeGraph_fin5`
- `SimpleGraph.card_fourClique_le_sub_three_of_isWagnerPlanar`

**Literature-linked results**

- *theorem, exact match* — Sharp n − 3 four-clique bound for K_5-minor-free and Wagner-planar graphs on n ≥ 3 vertices. (2 declarations; Wood 2007; Wagner 1937; Mader 1967)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Wood 2007](https://doi.org/10.1007/s00373-007-0738-8), *On the Maximum Number of Cliques in a Graph*; [Wagner 1937](https://doi.org/10.1007/bf01594196), *Über eine Eigenschaft der ebenen Komplexe*; [Mader 1967](https://doi.org/10.1007/bf01364272), *Homomorphieeigenschaften und mittlere Kantendichte von Graphen*


### Group-Valued Graph Connections and Global Flatness on Genus-0 Surface Embeddings

`PaperLib.Combinatorics.SurfaceEmbedding.GraphConnection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/GraphConnection.lean) · 24 public theorems · 5 definitions · 769 lines

This module develops group-valued graph connections (`IsGraphConnection`), walk holonomy (`walkHolonomy`), gauge transformations (`gaugeTransform`), flat connections (`IsFlatConnection`), tree gauge trivialization, unique covariant sections, and the global flatness theorem on genus-0 closed 2-cell surface embeddings:

1. **Graph connections and holonomy**: `IsGraphConnection`, `walkHolonomy`, `walkHolonomy_reverse`, `gaugeTransform`, `isGraphConnection_gaugeTransform`, `walkHolonomy_gaugeTransform`, `IsFlatConnection`, and `isFlatConnection_gaugeTransform_iff`.
2. **Covariant sections and tree gauge trivialization**: `existsUnique_covariant_section_of_isFlatConnection` (for `H`-valued sections), `existsUnique_covariant_action_section_of_isFlatConnection` (for any right `H`-action `[MulAction Hᵐᵒᵖ X]`), and `exists_gaugeTransform_eq_one_on_tree`.
3. **Global flatness on genus-0 surface embeddings**: `SurfaceEmbedding.isFlatConnection_of_forall_vertexLink_holonomy_eq_one` and `SurfaceEmbedding.IsOrientedPlanarTriangulation.isFlatConnection_of_four_le_card`: for any group `H`, an `H`-connection on `Φ.dualGraph` (`Φ.eulerChar = 2`) with trivial holonomy around every primal vertex link (`Φ.vertexLinkDualWalk`) is globally flat, proved combinatorially via primal/dual spanning-tree duality, tree gauge trivialization, and forest leaf peeling.
4. **Concrete examples on $K_4$**: positive and negative `ℤˣ`-connection witnesses on an explicit oriented planar triangulation of $K_4$.

**Main declarations**

- `SimpleGraph.IsGraphConnection`, `SimpleGraph.walkHolonomy`, `SimpleGraph.gaugeTransform`, `SimpleGraph.IsFlatConnection`.
- `SimpleGraph.existsUnique_covariant_section_of_isFlatConnection`, `SimpleGraph.existsUnique_covariant_action_section_of_isFlatConnection`, `SimpleGraph.exists_gaugeTransform_eq_one_on_tree`.
- `SimpleGraph.SurfaceEmbedding.isFlatConnection_of_forall_vertexLink_holonomy_eq_one`, `SimpleGraph.SurfaceEmbedding.IsOrientedPlanarTriangulation.isFlatConnection_of_four_le_card`.
- `SimpleGraph.exists_k4_orientedPlanarTriangulation_connection_witnesses`.

**Literature-linked results**

- *theorem, close match* — Homological triviality of flat connections on spherical genus-0 embeddings via gauge potentials. (24 declarations; Gross 1974; Škoviera 1986; Zaslavsky 2018)

**Sources**: [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Gross 1974](https://doi.org/10.1016/0012-365x(74)90006-5), *Voltage graphs*; [Škoviera 1986](https://doi.org/10.1016/0012-365x(86)90099-3), *A contribution to the theory of voltage graphs*; [Zaslavsky 2018](https://doi.org/10.37236/29), *A Mathematical Bibliography of Signed and Gain Graphs and Allied Areas*


### $\mathbb{F}_2$ Homological Independence of Cycles and Genus Bounds

`PaperLib.Combinatorics.SurfaceEmbedding.Homology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/Homology.lean) · 14 public theorems · 3 definitions · 924 lines

This module develops $\mathbb{F}_2$ surface homology for families of pairwise vertex-disjoint simple cycles in a closed 2-cell surface embedding `Φ : G.SurfaceEmbedding`:

1. **Facial cycles (`SurfaceEmbedding.IsFacialCycle`)**: a simple cycle `p` is facial in `Φ` if there exists a face `f : Φ.Face` with `Φ.sides f = p.length` and `Φ.faceEdges f = {e | e ∈ p.edges}` (proved equivalent for cycles to `∃ f, Function.Injective (Φ.faceVertex f) ∧ Φ.faceEdges f = {e | e ∈ p.edges}`).
2. **Strong-embedding face sum**: when `Φ.IsStrong`, `Φ.faceSumEdges Ψ` coincides with the set of edges belonging to an odd number of faces in `Ψ` (`faceSumEdges_eq_odd_faceEdges_of_isStrong`).
3. **Induced nonseparating cycle criterion**: if a finite family of pairwise vertex-disjoint simple cycles forms an induced and nonseparating subgraph of `G` (`SimpleGraph.IsInducedAndNonseparating`) and none of the cycles is facial in `Φ`, then the family is homologically independent in `Φ`.
4. **Genus bound (`card_le_genus_of_isHomologicallyIndependent`)**: any finite family of pairwise vertex-disjoint homologically independent simple cycles in `Φ` has cardinality at most `Φ.genus` (whether `Φ` is orientable or non-orientable).
5. **Concrete witnesses**: on the tetrahedral sphere embedding of $K_4$ (`genus = 0`), no nonempty family of disjoint cycles is homologically independent; on a strong toroidal embedding of $K_{3,3}$ (`genus = 1`), a non-facial induced nonseparating 4-cycle witnesses a homologically independent singleton attaining `1 ≤ 1`.

**Main declarations**

- `SimpleGraph.SurfaceEmbedding.IsFacialCycle`, `SimpleGraph.SurfaceEmbedding.isFacialCycle_iff_injective_and_faceEdges`.
- `SimpleGraph.SurfaceEmbedding.faceSumEdges_eq_odd_faceEdges_of_isStrong`.
- `SimpleGraph.IsInducedAndNonseparating`.
- `SimpleGraph.SurfaceEmbedding.isHomologicallyIndependent_of_induced_nonseparating`.
- `SimpleGraph.SurfaceEmbedding.card_le_genus_of_isHomologicallyIndependent`.
- `SimpleGraph.not_isHomologicallyIndependent_completeGraphFin4`, `SimpleGraph.isHomologicallyIndependent_k33FourCycle`.

**Literature-linked results**

- *theorem, close match* — F_2 linear independence of shared-face disjoint cycles and resulting genus lower bounds. (14 declarations; Thomassen 1990; Battle, Harary & Kodama 1962; Schrijver 1994)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Thomassen 1990](https://doi.org/10.1016/0095-8956(90)90115-g), *Embeddings of graphs with no short noncontractible cycles*; [Battle, Harary & Kodama 1962](https://doi.org/10.1090/s0002-9904-1962-10847-7), *Additivity of the genus of a graph*; [Schrijver 1994](https://doi.org/10.1006/jctb.1994.1046), *Classification of Minimal Graphs of Given Face-Width on the Torus*


### Graph-Isomorphism Transport for Surface Embeddings and Cycle Double Covers

`PaperLib.Combinatorics.SurfaceEmbedding.Iso` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/Iso.lean) · 46 public theorems · 5 definitions · 601 lines

This module develops universe-polymorphic transport along simple-graph isomorphisms `e : G ≃g H` for closed 2-cell surface embeddings, combinatorial genus invariants, cycle double covers, and edge connectivity, together with the connectedness bridge between `G` and its Serre graph `G.toSerreGraph`:

1. **Serre-graph connectedness bridge**: `connected_of_toSerreGraph_connected` and `SurfaceEmbedding.graph_connected` (complementing `toSerreGraph_connected_of_connected` from `Basic`).
2. **Dart, edge-deletion, and edge-connectivity transport**: `Iso.mapDart`, `Iso.deleteEdges`, `Iso.isEdgeConnected_iff_of_iso`, and `Iso.edgeConnectivity_eq_of_iso`.
3. **Pushforward of closed 2-cell surface embeddings (`Iso.mapSurfaceEmbedding`, `Iso.surfaceEmbeddingEquiv`)**: functoriality (`refl`, `trans`, `symm`), boundary evaluation lemmas (`Face`, `sides`, `side`, `faceVertex`, `faceVertices`, `faceEdges`), and invariance of `IsOrientable`, `eulerChar`, `genus`, `IsStrong`, `IsInducedCycleFace`, `IsNonseparatingFace`, `IsPolyhedral`, and `IsStrongPolyhedral`.
4. **Graph-level genus and cycle-double-cover invariance**: `Iso.hasOrientableEmbedding_iff`, `Iso.hasNonorientableEmbedding_iff`, `Iso.hasStrongEmbedding_iff`, `Iso.hasOrientableStrongEmbedding_iff`, `Iso.orientableGenus_eq`, `Iso.nonorientableGenus_eq`, `Iso.strongGenus_eq`, `Iso.orientableStrongGenus_eq`, `Iso.hasCycleDoubleCover_iff`, and `Iso.hasOrientableCycleDoubleCover_iff`.

**Main declarations**

- `SimpleGraph.connected_of_toSerreGraph_connected`, `SimpleGraph.SurfaceEmbedding.graph_connected`.
- `SimpleGraph.Iso.mapDart`, `SimpleGraph.Iso.deleteEdges`, `SimpleGraph.Iso.isEdgeConnected_iff_of_iso`, `SimpleGraph.Iso.edgeConnectivity_eq_of_iso`.
- `SimpleGraph.Iso.mapSurfaceEmbedding`, `SimpleGraph.Iso.surfaceEmbeddingEquiv`, `SimpleGraph.Iso.mapSurfaceEmbedding_isOrientable_iff`, `SimpleGraph.Iso.mapSurfaceEmbedding_eulerChar`, `SimpleGraph.Iso.mapSurfaceEmbedding_genus`, `SimpleGraph.Iso.mapSurfaceEmbedding_isStrong_iff`, `SimpleGraph.Iso.mapSurfaceEmbedding_isPolyhedral_iff`, `SimpleGraph.Iso.mapSurfaceEmbedding_isStrongPolyhedral_iff`.
- `SimpleGraph.Iso.hasOrientableEmbedding_iff`, `SimpleGraph.Iso.hasNonorientableEmbedding_iff`, `SimpleGraph.Iso.hasStrongEmbedding_iff`, `SimpleGraph.Iso.hasOrientableStrongEmbedding_iff`, `SimpleGraph.Iso.orientableGenus_eq`, `SimpleGraph.Iso.nonorientableGenus_eq`, `SimpleGraph.Iso.strongGenus_eq`, `SimpleGraph.Iso.orientableStrongGenus_eq`.
- `SimpleGraph.Iso.hasCycleDoubleCover_iff`, `SimpleGraph.Iso.hasOrientableCycleDoubleCover_iff`.

**Literature-linked results**

- *theorem, close match* — Invariance of Euler characteristic, genus, orientability, and cycle double covers under graph isomorphisms. (46 declarations; Tutte 1963; Thomassen 1990; Nguyen Huy Xuong 1979)

**Sources**: [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Thomassen 1990](https://doi.org/10.1016/0095-8956(90)90115-g), *Embeddings of graphs with no short noncontractible cycles*; [Nguyen Huy Xuong 1979](https://doi.org/10.1016/0095-8956(79)90058-3), *How to determine the maximum genus of a graph*


### Cycle Families, $\mathbb{F}_2$ Face Sums, and Vertex-Link Arc Splitting

`PaperLib.Combinatorics.SurfaceEmbedding.LinkSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/LinkSplitting.lean) · 23 public theorems · 6 definitions · 848 lines

This module provides the foundational definitions and vertex-link splitting machinery for $\mathbb{F}_2$ surface homology and combinatorial cutting along pairwise vertex-disjoint simple cycles in a closed 2-cell surface embedding `Φ : G.SurfaceEmbedding`:

1. **Cycle families**: `SimpleGraph.cycleFamilyEdges`, `SimpleGraph.cycleFamilyVertices`, and `SimpleGraph.exists_unique_cycle_germs` (every vertex on a simple cycle `p` has two distinct incident cycle darts, one forward in `p.darts` and one whose reverse lies in `p.darts`).
2. **$\mathbb{F}_2$ face sums**: `SurfaceEmbedding.faceSumEdges`, `SurfaceEmbedding.natCard_corners_edge_eq_two`, `SurfaceEmbedding.mem_faceSumEdges_iff_exists_corners`, `SurfaceEmbedding.faceSumEdges_compl`, `SurfaceEmbedding.IsSurfaceSeparating`, and `SurfaceEmbedding.IsHomologicallyIndependent`.
3. **Vertex-link arc splitting**: `TauCeti.SurfaceModel.existsUnique_linkPartner` and `TauCeti.SurfaceModel.exists_link_arc_split` (two distinct germs at a vertex of a closed `SurfaceModel` split its circle link into two edge-disjoint corner arcs indexed by `Bool`).

**Main declarations**

- `SimpleGraph.cycleFamilyEdges`, `SimpleGraph.cycleFamilyVertices`, `SimpleGraph.exists_unique_cycle_germs`.
- `SimpleGraph.SurfaceEmbedding.faceSumEdges`, `SimpleGraph.SurfaceEmbedding.natCard_corners_edge_eq_two`, `SimpleGraph.SurfaceEmbedding.mem_faceSumEdges_iff_exists_corners`, `SimpleGraph.SurfaceEmbedding.faceSumEdges_compl`.
- `SimpleGraph.SurfaceEmbedding.IsSurfaceSeparating`, `SimpleGraph.SurfaceEmbedding.IsHomologicallyIndependent`.
- `TauCeti.SurfaceModel.existsUnique_linkPartner`, `TauCeti.SurfaceModel.exists_link_arc_split`.

**Literature-linked results**

- *theorem, close match* — Cycle-edge partition lemmas and vertex-link arc parity identities for F_2 homology. (23 declarations; Thomassen 1990; Miller 1987; Richter 1991)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Thomassen 1990](https://doi.org/10.1016/0095-8956(90)90115-g), *Embeddings of graphs with no short noncontractible cycles*; [Miller 1987](https://doi.org/10.1016/0095-8956(87)90028-1), *An additivity theorem for the genus of a graph*; [Richter 1991](https://doi.org/10.1016/0012-365x(91)90119-m), *Spanning trees, Euler tours, medial graphs, left-right paths and cycle spaces*


### $\mathbb{F}_2$ Graph Laplacian and Shank's Petrie–Laplacian Formula

`PaperLib.Combinatorics.SurfaceEmbedding.PetrieLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/PetrieLaplacian.lean) · 9 public theorems · 6 definitions · 695 lines

This module develops the $\mathbb{F}_2$ vertex-to-edge coboundary operator, the $\mathbb{F}_2$ graph Laplacian, Petrie-walk steps on spherical rotation maps, and Shank's Petrie–Laplacian theorem:

1. **Coboundary and $\mathbb{F}_2$ Laplacian (`coboundaryMap`, `laplacianZMod2`)**: defines `coboundaryMap H : (W → ZMod 2) →ₗ[ZMod 2] (H.edgeSet → ZMod 2)` and its composition `laplacianZMod2 H := (vertexBoundaryMap H).comp (coboundaryMap H)`, evaluates it vertexwise (`laplacianZMod2_apply`), and proves isomorphism invariance of its rank (`Iso.finrank_range_laplacianZMod2`).
2. **Shank's Petrie–Laplacian Formula (`RotationMap.petrieStep`, `orbitCount_petrieStep_add_two_mul_finrank_laplacianZMod2`)**: for any finite simple graph `H` without isolated vertices equipped with a spherical rotation map `ρ`, proves `orbitCount ρ.petrieStep + 2 * finrank (range (laplacianZMod2 H)) = 2 * Fintype.card W`.

**Main declarations**

- `SimpleGraph.coboundaryMap`, `SimpleGraph.coboundaryMap_def`, `SimpleGraph.coboundaryMap_apply_pair`, `SimpleGraph.coboundaryMap_apply_dart`.
- `SimpleGraph.laplacianZMod2`, `SimpleGraph.laplacianZMod2_def`, `SimpleGraph.laplacianZMod2_apply`, `SimpleGraph.Iso.finrank_range_laplacianZMod2`.
- `SimpleGraph.RotationMap.petrieStep`, `SimpleGraph.RotationMap.petrieStep_def`, `SimpleGraph.RotationMap.petrieStep_apply`, `SimpleGraph.orbitCount_petrieStep_add_two_mul_finrank_laplacianZMod2`.

**Literature-linked results**

- *theorem, exact match* — Proof of Shank's formula relating Petrie-walk orbit counts and F_2 Laplacian rank on spherical maps. (9 declarations; Shank 1975; Richter 1991)

**Sources**: [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Shank 1975](https://doi.org/10.1007/bfb0069542), *The theory of left-right paths*; [Richter 1991](https://doi.org/10.1016/0012-365x(91)90119-m), *Spanning trees, Euler tours, medial graphs, left-right paths and cycle spaces*


### Planar Facial-Distance Menger Duality

`PaperLib.Combinatorics.SurfaceEmbedding.PlanarFacialDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/PlanarFacialDistance.lean) · 16 public theorems · 3 definitions · 948 lines

This module proves the genus-zero surface-separation property and planar facial-distance Menger duality:

1. **Genus-zero surface separation (`isSurfaceSeparating_singleton_of_genus_zero`, `exists_faceSumEdges_eq_of_isCycle_of_genus_zero`)**: In any closed 2-cell surface embedding `Φ` of genus `0`, every simple cycle `Q` is surface-separating (`∃ Ψ : Set Φ.Face, Φ.faceSumEdges Ψ = {e | e ∈ Q.edges}`).
2. **$\mathbb{F}_2$ linearity (`faceSumEdges_symmDiff`)**: `Φ.faceSumEdges (Ψ₁ ∆ Ψ₂) = Φ.faceSumEdges Ψ₁ ∆ Φ.faceSumEdges Ψ₂`, implying that the $\mathbb{F}_2$ edge boundary of any set of faces has even degree at every vertex of `G`, and every nonempty Eulerian edge set in a finite graph contains a simple cycle.
3. **Separating cycles and planar Menger duality (`IsSeparatingCycle`, `HasDisjointSeparatingCycles`, `succ_le_facialDist_of_separating_cycles`, `exists_separating_cycles_of_genus_zero`, `facialDist_eq_succ_max_separating_cycles`)**: For a planar (`Φ.genus = 0`) closed embedding `Φ`, distinct vertices `x ≠ y`, and an exterior face `f_ext` with `y ∈ Φ.faceVertices f_ext`, `Φ.facialDist x y = r + 1` where `r` is the maximum number of pairwise vertex-disjoint simple cycles in `G - x - y` separating `x` in their interior from `y` on `f_ext` in their exterior.
4. **Concrete witness**: on the tetrahedral sphere embedding of $K_4$, distinct vertices share a face and admit `0` disjoint separating cycles (`facialDist = 0 + 1 = 1`).

**Main declarations**

- `SimpleGraph.SurfaceEmbedding.isSurfaceSeparating_singleton_of_genus_zero`, `SimpleGraph.SurfaceEmbedding.exists_faceSumEdges_eq_of_isCycle_of_genus_zero`, `SimpleGraph.SurfaceEmbedding.faceSumEdges_symmDiff`.
- `SimpleGraph.SurfaceEmbedding.IsSeparatingCycle`, `SimpleGraph.SurfaceEmbedding.HasDisjointSeparatingCycles`.
- `SimpleGraph.SurfaceEmbedding.succ_le_facialDist_of_separating_cycles`, `SimpleGraph.SurfaceEmbedding.exists_separating_cycles_of_genus_zero`, `SimpleGraph.SurfaceEmbedding.facialDist_eq_succ_max_separating_cycles`.
- `SimpleGraph.witness_planar_facialDist_completeGraphFin4`.

**Literature-linked results**

- *theorem, close match* — Genus-zero surface-separation theorem and planar facial-distance Menger max-min duality. (16 declarations; Thomassen 1990; Tutte 1963; Tutte 1961)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Thomassen 1990](https://doi.org/10.1016/0095-8956(90)90115-g), *Embeddings of graphs with no short noncontractible cycles*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Tutte 1961](https://doi.org/10.1016/s1385-7258(61)50045-5), *A theory of 3-connected graphs*


### Equivalence of Genus-Zero Surface Embeddings and Planar Rotation Systems

`PaperLib.Combinatorics.SurfaceEmbedding.PlanarRotation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/PlanarRotation.lean) · 21 public theorems · 10 definitions · 1,388 lines

This module establishes the bidirectional bridge between genus-`0` closed 2-cell surface embeddings (`SimpleGraph.SurfaceEmbedding`) and combinatorial planar rotation systems (`SimpleGraph.PlanarRotation`):

1. **Genus-zero orientability and Euler characteristic**:
- `TauCeti.SurfaceModel.isOrientable_of_genus_zero` and `TauCeti.SurfaceModel.eulerChar_eq_two_of_genus_zero`: every closed polygonal surface model of genus `0` is orientable and has Euler characteristic `2`.
- `SimpleGraph.SurfaceEmbedding.isOrientable_of_genus_zero` and `SimpleGraph.SurfaceEmbedding.eulerChar_eq_two_of_genus_zero`.
2. **From genus-`0` surface embeddings to planar rotation systems**:
- `SimpleGraph.SurfaceEmbedding.toPlanarRotation`: constructs a `G.PlanarRotation` from any genus-`0` embedding `Φ : G.SurfaceEmbedding` via `orientedSide σ` and `facePerm * edgePerm`.
- `SimpleGraph.SurfaceEmbedding.toPlanarRotationFaceEquiv`: canonical bijection from `Φ.Face` to the `facePerm`-orbits of `Φ.toPlanarRotation hg`.
- `SimpleGraph.SurfaceEmbedding.faceVertices_eq_of_sides_eq_three`: when `Φ.sides f = 3`, `Φ.faceVertices f = {d.fst, d.snd, ((Φ.toPlanarRotation hg).facePerm d).fst}` for any dart `d` in the corresponding orbit.
- `SimpleGraph.SurfaceEmbedding.isTriangularRotation_toPlanarRotation`, `SimpleGraph.SurfaceEmbedding.isStrong_of_forall_sides_eq_three`, `SimpleGraph.SurfaceEmbedding.isWagnerPlanar_of_genus_zero`, and `SimpleGraph.SurfaceEmbedding.isTopologicallyPlanar_of_genus_zero`.
3. **From planar rotation systems to genus-`0` orientable surface embeddings**:
- `SimpleGraph.PlanarRotation.toSurfaceEmbedding`: constructs an orientable genus-`0` `G.SurfaceEmbedding` with face type `Quotient (Equiv.Perm.SameCycle.setoid P.facePerm)`.
- `SimpleGraph.PlanarRotation.isOrientable_toSurfaceEmbedding`, `SimpleGraph.PlanarRotation.genus_toSurfaceEmbedding`, `SimpleGraph.PlanarRotation.sides_toSurfaceEmbedding_eq_three`, and `SimpleGraph.PlanarRotation.faceVertices_toSurfaceEmbedding_eq`.
- Concrete `[Nontrivial]` witness on `completeGraphFin4SurfaceEmbedding`.

**Main declarations**

- `TauCeti.SurfaceModel.isOrientable_of_genus_zero`, `TauCeti.SurfaceModel.eulerChar_eq_two_of_genus_zero`.
- `SimpleGraph.SurfaceEmbedding.isOrientable_of_genus_zero`, `SimpleGraph.SurfaceEmbedding.eulerChar_eq_two_of_genus_zero`.
- `SimpleGraph.SurfaceEmbedding.toPlanarRotation`, `SimpleGraph.SurfaceEmbedding.toPlanarRotationFaceEquiv`, `SimpleGraph.SurfaceEmbedding.faceVertices_eq_of_sides_eq_three`, `SimpleGraph.SurfaceEmbedding.isTriangularRotation_toPlanarRotation`, `SimpleGraph.SurfaceEmbedding.isStrong_of_forall_sides_eq_three`, `SimpleGraph.SurfaceEmbedding.isWagnerPlanar_of_genus_zero`, `SimpleGraph.SurfaceEmbedding.isTopologicallyPlanar_of_genus_zero`.
- `SimpleGraph.PlanarRotation.toSurfaceEmbedding`, `SimpleGraph.PlanarRotation.isOrientable_toSurfaceEmbedding`, `SimpleGraph.PlanarRotation.genus_toSurfaceEmbedding`, `SimpleGraph.PlanarRotation.sides_toSurfaceEmbedding_eq_three`, `SimpleGraph.PlanarRotation.faceVertices_toSurfaceEmbedding_eq`, `SimpleGraph.isTriangularRotation_toPlanarRotation_completeGraphFin4`.

**Literature-linked results**

- *theorem, close match* — Orientability, Euler-characteristic 2, and triangular-face conservation across planar rotation conversions. (21 declarations; Tutte 1963; Tutte 1961; Nguyen Huy Xuong 1979)

**Sources**: [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Tutte 1961](https://doi.org/10.1016/s1385-7258(61)50045-5), *A theory of 3-connected graphs*; [Nguyen Huy Xuong 1979](https://doi.org/10.1016/0095-8956(79)90058-3), *How to determine the maximum genus of a graph*


### Oriented Planar Triangulations, Trivalent Dual Graphs, and Vertex-Link Cycles

`PaperLib.Combinatorics.SurfaceEmbedding.PlanarTriangulationDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/PlanarTriangulationDual.lean) · 55 public theorems · 16 definitions · 856 lines

This module develops the combinatorial duality theory of oriented planar triangulations on `SimpleGraph.SurfaceEmbedding`, their trivalent simple dual graphs, and primal vertex-link dual cycles:

1. **Oriented triangulations and edge-partner duality**: `SurfaceEmbedding.IsTriangulation`, `SurfaceEmbedding.IsConsistentOrientation`, `SurfaceEmbedding.IsOrientedPlanarTriangulation`, `cornerDartEquiv`, `cornerOfDart`, `faceOfDart`, `faceOfDart_ne_faceOfDart_symm`.
2. **Simple trivalent dual graphs**: `SurfaceEmbedding.dualGraph`, `SurfaceEmbedding.IsSimpleDual`, automatic dual simplicity for triangulations on at least `4` vertices (`isSimpleDual_of_four_le_card`), reversal-equivariant `dualDartEquiv`, trivalence (`dualGraph_degree_eq_three`), and connectivity (`dualGraph_connected`).
3. **Vertex-link rotation and dual cycles**: `vertexRotPerm`, `linkLen`, `three_le_linkLen`, `vertexLinkDart`, `vertexLinkFaces`, and the closed dual walk `vertexLinkDualWalk` around every primal vertex.
4. **Concrete `[Nontrivial]` triangulation witnesses**: `completeGraphFin4SurfaceEmbedding` ($K_4$) and negative witness `k33TorusEmbedding` ($K_{3,3}$).

**Main declarations**

- `SimpleGraph.SurfaceEmbedding.IsTriangulation`, `SimpleGraph.SurfaceEmbedding.IsConsistentOrientation`, `SimpleGraph.SurfaceEmbedding.IsOrientedPlanarTriangulation`.
- `SimpleGraph.SurfaceEmbedding.cornerDartEquiv`, `SimpleGraph.SurfaceEmbedding.cornerOfDart`, `SimpleGraph.SurfaceEmbedding.faceOfDart`, `SimpleGraph.SurfaceEmbedding.faceOfDart_ne_faceOfDart_symm`.
- `SimpleGraph.SurfaceEmbedding.dualGraph`, `SimpleGraph.SurfaceEmbedding.IsSimpleDual`, `SimpleGraph.SurfaceEmbedding.isSimpleDual_of_four_le_card`, `SimpleGraph.SurfaceEmbedding.dualDartEquiv`, `SimpleGraph.SurfaceEmbedding.dualGraph_degree_eq_three`, `SimpleGraph.SurfaceEmbedding.dualGraph_connected`.
- `SimpleGraph.SurfaceEmbedding.vertexRotPerm`, `SimpleGraph.SurfaceEmbedding.linkLen`, `SimpleGraph.SurfaceEmbedding.three_le_linkLen`, `SimpleGraph.SurfaceEmbedding.vertexLinkDart`, `SimpleGraph.SurfaceEmbedding.vertexLinkFaces`, `SimpleGraph.SurfaceEmbedding.vertexLinkDualWalk`.

**Literature-linked results**

- *theorem, close match* — Trivalent dual-graph regularity and vertex-link cycle decomposition for oriented planar triangulations. (55 declarations; Tutte 1963; Shank 1975; Richter 1991)

**Sources**: [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Shank 1975](https://doi.org/10.1007/bfb0069542), *The theory of left-right paths*; [Richter 1991](https://doi.org/10.1016/0012-365x(91)90119-m), *Spanning trees, Euler tours, medial graphs, left-right paths and cycle spaces*


### Combinatorial Plane Graphs and Oriented Cycle Boundary Theory

`PaperLib.Combinatorics.SurfaceEmbedding.PlaneGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/PlaneGraph.lean) · 30 public theorems · 13 definitions · 1,454 lines

This module develops the reusable theory of combinatorial **plane graphs** (`SimpleGraph.PlaneGraph`) on top of closed genus-0 `SimpleGraph.SurfaceEmbedding` models:

1. **Plane graphs (`SimpleGraph.PlaneGraph`)**: a closed 2-cell surface embedding of genus `0` equipped with a distinguished outer face `outerFace` and a consistent plane orientation in which `toSurfaceModel.outgoing` is bijective (`cornerOfDart`, `faceOfDart`).
2. **2-Connectedness implies strongness (`isStrong_of_isVertexConnected_two`)**: via the combinatorial Euler orbit-count bound (`Equiv.Perm.orbitCount_add_orbitCount_add_orbitCount_mul_le`), every plane graph of a 2-vertex-connected simple graph is strong (every face walk is a simple cycle) and opposite darts of every edge lie on distinct faces (`faceOfDart_symm_ne`).
3. **Inner faces, edge/dart partitions, and cyclomatic number**: `InnerFace`, `natCard_innerFace_eq_cyclomaticNumber` (`|InnerFace| = ν(G)`), and the shared inner-face edge and dart sets `sharedInnerEdges` and `sharedInnerDarts` partitioning both `G.edgeSet` (over unordered pairs `s(p, q)`) and `(P.innerFaceWalk p).darts`.
4. **Inner-face cycle decomposition and oriented boundary theorem**: `existsUnique_innerFaceSet_of_isCycle` (every simple cycle uniquely bounds a subset of inner faces mod 2) and `regionBoundaryDarts_eq_darts_or_reverse` (the oriented dart boundary of that face region equals either `Q.darts` or `Q.reverse.darts`).
5. **Concrete witness**: `SimpleGraph.completeGraphFin4PlaneGraph` on `K₄` with `3` inner faces.

**Main declarations**

- `SimpleGraph.PlaneGraph`, `SimpleGraph.PlaneGraph.isOrientable`, `SimpleGraph.PlaneGraph.eulerChar_eq_two`.
- `SimpleGraph.PlaneGraph.cornerOfDart`, `SimpleGraph.PlaneGraph.outgoing_cornerOfDart`, `SimpleGraph.PlaneGraph.cornerOfDart_mk`, `SimpleGraph.PlaneGraph.faceOfDart`, `SimpleGraph.PlaneGraph.faceOfDart_def`, `SimpleGraph.PlaneGraph.faceOfDart_side`, `SimpleGraph.PlaneGraph.mem_darts_faceWalk_iff`, `SimpleGraph.PlaneGraph.mem_faceEdges_iff_faceOfDart`.
- `SimpleGraph.PlaneGraph.isStrong_of_isVertexConnected_two`, `SimpleGraph.PlaneGraph.isCycle_faceWalk`, `SimpleGraph.PlaneGraph.nodup_darts_faceWalk`, `SimpleGraph.PlaneGraph.faceOfDart_symm_ne`.
- `SimpleGraph.PlaneGraph.InnerFace`, `SimpleGraph.PlaneGraph.innerFaceWalk`, `SimpleGraph.PlaneGraph.isCycle_innerFaceWalk`, `SimpleGraph.PlaneGraph.nonempty_innerFace_of_isVertexConnected_two`, `SimpleGraph.PlaneGraph.natCard_innerFace_eq_cyclomaticNumber`.
- `SimpleGraph.PlaneGraph.sharedInnerEdges`, `SimpleGraph.PlaneGraph.sharedInnerDarts`, `SimpleGraph.PlaneGraph.mem_sharedInnerDarts_iff_faceOfDart`, `SimpleGraph.PlaneGraph.symm_mem_sharedInnerDarts_iff`, `SimpleGraph.PlaneGraph.sharedInnerEdges_comm`, `SimpleGraph.PlaneGraph.image_edge_sharedInnerDarts`, `SimpleGraph.PlaneGraph.injOn_edge_sharedInnerDarts`, `SimpleGraph.PlaneGraph.iUnion_sharedInnerDarts_eq_darts`, `SimpleGraph.PlaneGraph.pairwise_disjoint_sharedInnerDarts_right`, `SimpleGraph.PlaneGraph.exists_sharedInnerEdges_of_mem_edgeSet`, `SimpleGraph.PlaneGraph.sym2_eq_of_mem_sharedInnerEdges`.
- `SimpleGraph.PlaneGraph.existsUnique_innerFaceSet_of_isCycle`, `SimpleGraph.PlaneGraph.regionBoundaryDarts`, `SimpleGraph.PlaneGraph.regionBoundaryDarts_def`, `SimpleGraph.PlaneGraph.mem_regionBoundaryDarts_iff`, `SimpleGraph.PlaneGraph.regionBoundaryDarts_eq_darts_or_reverse`.
- `SimpleGraph.completeGraphFin4PlaneGraph`, `SimpleGraph.natCard_innerFace_completeGraphFin4PlaneGraph`, `SimpleGraph.isStrong_completeGraphFin4PlaneGraph`.

**Literature-linked results**

- *theorem, close match* — Plane-graph Euler identities, Jordan boundary walk parity, and K_4 concrete witness verification. (30 declarations; Tutte 1963; Tutte 1961)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Tutte 1961](https://doi.org/10.1016/s1385-7258(61)50045-5), *A theory of 3-connected graphs*


### Orientable 4-Face Handle Gluing for Graph Rotation Systems

`PaperLib.Combinatorics.SurfaceEmbedding.ProductGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/ProductGluing.lean) · 33 public theorems · 12 definitions · 1,393 lines

This module defines the orientable 4-face handle gluing of two finite simple graphs `(G₁, ρ₁)` and `(G₂, ρ₂)` along a finite family `ι` of pairs of degree-4 faces:

- `SimpleGraph.faceGluedGraph` adds cross-edges joining corresponding vertices `(u t k, v t k)` for `t : ι` and `k : Fin 4` across `V₁ ⊕ V₂`, preserving connectedness when `G₁`, `G₂` are connected and `ι` is nonempty (`SimpleGraph.faceGluedGraph_connected`).
- `SimpleGraph.faceGluedRotation` splices the `4 * |ι|` bridge edges into `ρ₁` and `ρ₂` in opposite cyclic orientations around the glued 4-faces, producing a valid graph rotation system (`SimpleGraph.isGraphRotation_faceGluedRotation`).
- `SimpleGraph.faceGluedRotationFaceEquiv` identifies the resulting faces with the unglued faces of `G₁`, the unglued faces of `G₂`, and `4 * |ι|` new degree-4 tube faces, preserving the degrees of all unglued faces and raising the rotation genus by `|ι| - 1` (`SimpleGraph.rotationGenus_faceGluedRotation`, `SimpleGraph.graphGenus_faceGluedGraph_le`).

**Main declarations**

- `SimpleGraph.faceGluedGraph`, `SimpleGraph.faceGluedGraph_def`, `SimpleGraph.faceGluedGraph_adj`, `SimpleGraph.faceGluedGraph_adj_inl_inl`, `SimpleGraph.faceGluedGraph_adj_inr_inr`, `SimpleGraph.faceGluedGraph_adj_inl_inr`, `SimpleGraph.faceGluedGraph_adj_inr_inl`, `SimpleGraph.faceGluedGraph_connected`.
- `SimpleGraph.faceGluedDartInl`, `SimpleGraph.faceGluedDartInr`, `SimpleGraph.faceGluedBridgeInl`, `SimpleGraph.faceGluedBridgeInr`, `SimpleGraph.faceGluedRotation`, `SimpleGraph.isGraphRotation_faceGluedRotation`.
- `SimpleGraph.faceGluedRotationFaceEquiv`, `SimpleGraph.faceGluedRotationFaceEquiv_inl`, `SimpleGraph.faceGluedRotationFaceEquiv_inr`, `SimpleGraph.faceGluedRotationFaceEquiv_tube`, `SimpleGraph.rotationFacePerm_faceGluedRotation_inl_pow`, `SimpleGraph.rotationFacePerm_faceGluedRotation_inr_pow`, `SimpleGraph.rotationFacePerm_faceGluedRotation_tube_pows`, `SimpleGraph.rotationFaceDegree_faceGluedRotation_inl`, `SimpleGraph.rotationFaceDegree_faceGluedRotation_inr`, `SimpleGraph.rotationFaceDegree_faceGluedRotation_tube`, `SimpleGraph.card_rotationFace_faceGluedRotation`, `SimpleGraph.rotationGenus_faceGluedRotation`, `SimpleGraph.rotationFaceDegree_faceGluedRotation_eq_four`, `SimpleGraph.graphGenus_faceGluedGraph_le`.

**Literature-linked results**

- *theorem, close match* — Face-degree preservation and orientable handle-gluing genus bounds for 4-face joined graphs. (33 declarations; Battle, Harary & Kodama 1962; Miller 1987; Ringel 1965)

**Sources**: [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Battle, Harary & Kodama 1962](https://doi.org/10.1090/s0002-9904-1962-10847-7), *Additivity of the genus of a graph*; [Miller 1987](https://doi.org/10.1016/0095-8956(87)90028-1), *An additivity theorem for the genus of a graph*; [Ringel 1965](https://doi.org/10.1007/bf02993245), *Das Geschlecht des vollständigen paaren Graphen*


### Sphere Orientability of Closed Polygonal Surface Models

`PaperLib.Combinatorics.SurfaceEmbedding.SphereOrientability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/SphereOrientability.lean) · 2 public theorems · 3 definitions · 940 lines

This module proves that every closed polygonal surface model of Euler characteristic `2` is orientable, and consequently that every closed non-orientable surface model has genus at least `1`:

1. **Sphere orientability (`TauCeti.SurfaceModel.isOrientable_of_eulerChar_eq_two`)**: if `S : TauCeti.SurfaceModel` is closed and `S.eulerChar = 2`, then `S.IsOrientable`, proved combinatorially by pairing a spanning tree `F` of `S.graph` with a dual spanning tree `DT` on `S.Face` over the complementary geometric edges, transporting a face orientation along `DT`, and ruling out any inconsistent tree edge via leaf counting on `F`.
2. **Positive non-orientable genus (`TauCeti.SurfaceModel.one_le_genus_of_not_isOrientable`)**: every closed non-orientable surface model has genus at least `1`.

**Main declarations**

- `TauCeti.SurfaceModel.isOrientable_of_eulerChar_eq_two`, `TauCeti.SurfaceModel.one_le_genus_of_not_isOrientable`.

**Literature-linked results**

- *theorem, close match* — Proof that closed polygonal surfaces with χ = 2 are orientable and non-orientable ones have genus ≥ 1. (2 declarations; Battle, Harary & Kodama 1962; Thomassen 1990; Nordhaus, Stewart & White 1971)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Battle, Harary & Kodama 1962](https://doi.org/10.1090/s0002-9904-1962-10847-7), *Additivity of the genus of a graph*; [Thomassen 1990](https://doi.org/10.1016/0095-8956(90)90115-g), *Embeddings of graphs with no short noncontractible cycles*; [Nordhaus, Stewart & White 1971](https://doi.org/10.1016/0095-8956(71)90036-0), *On the maximum genus of a graph*


### Strong Polyhedrality of Genus-0 Embeddings of Subdivisions of 3-Connected Graphs

`PaperLib.Combinatorics.SurfaceEmbedding.Subdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/Subdivision.lean) · 7 public theorems · 7 definitions · 1,034 lines

This module bridges closed 2-cell surface embeddings (`SimpleGraph.SurfaceEmbedding`) with combinatorial spherical rotation maps (`SimpleGraph.RotationMap`, `RotationMap.IsSpherical`) and proves that every genus-`0` closed 2-cell embedding of a finite subdivision of a `3`-connected simple graph (`SimpleGraph.IsSubdivThreeConn`) is strongly polyhedral:

1. **Subdivision closure (`SimpleGraph.IsSubdivThreeConn.subdivideEdge`)**: subdividing any edge of a graph satisfying `IsSubdivThreeConn` preserves `IsSubdivThreeConn`, linking the inductive definition in `PlanarAccessSubdiv` directly to elementary edge subdivisions `subdivideEdge`.
2. **Orientable surface embedding to rotation map (`SimpleGraph.SurfaceEmbedding.toRotationMap`)**: any orientable closed 2-cell embedding `Φ : G.SurfaceEmbedding` yields a combinatorial rotation map `Φ.toRotationMap ho : RotationMap G` whose face quotient is canonically equivalent to `Φ.Face` with identical face vertex sets and face edge sets, and which is spherical whenever `Φ.genus = 0` and `G` has no isolated vertices.
3. **Strong polyhedrality of spherical maps on `IsSubdivThreeConn` graphs**: by induction on `G.IsSubdivThreeConn` (base case from Tutte's peripheral-cycle and 2-vertex-split theorems in `PlanarAccessMap`/`PlanarAccessPeriph`, inductive step via degree-2 suppression `suppressVertexMap`), every face of a spherical rotation map on `G` is an induced nonseparating simple cycle, and for any two distinct faces `f₁ ≠ f₂`, the induced subgraph on `V(f₁) \ V(f₂)` is connected.
4. **Lifted `SurfaceEmbedding` theorems & concrete witness**: `isStrongPolyhedral_of_isSubdivThreeConn_of_genus_zero`, `isStrongPolyhedral_of_isVertexConnected_three_of_genus_zero`, and the concrete $K_4$ witness `isStrongPolyhedral_completeGraphFin4SurfaceEmbedding`.

**Main declarations**

- `SimpleGraph.IsSubdivThreeConn.subdivideEdge`.
- `SimpleGraph.SurfaceEmbedding.toRotationMap`, `SimpleGraph.SurfaceEmbedding.toRotationMap_isSpherical`, `SimpleGraph.SurfaceEmbedding.toRotationMapFaceEquiv`, `SimpleGraph.SurfaceEmbedding.inFace_toRotationMapFaceEquiv_iff`, `SimpleGraph.SurfaceEmbedding.edgeInFace_toRotationMapFaceEquiv_iff`.
- `SimpleGraph.SurfaceEmbedding.isStrongPolyhedral_of_isSubdivThreeConn_of_genus_zero`, `SimpleGraph.SurfaceEmbedding.isStrongPolyhedral_of_isVertexConnected_three_of_genus_zero`, `SimpleGraph.isStrongPolyhedral_completeGraphFin4SurfaceEmbedding`.

**Literature-linked results**

- *theorem, close match* — Tutte-style strong polyhedrality for genus-0 embeddings of 3-connected graphs and their subdivisions. (7 declarations; Tutte 1961; Tutte 1963; Thomassen 1990)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Tutte 1961](https://doi.org/10.1016/s1385-7258(61)50045-5), *A theory of 3-connected graphs*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Thomassen 1990](https://doi.org/10.1016/0095-8956(90)90115-g), *Embeddings of graphs with no short noncontractible cycles*


### Subgraph Rotation Restriction and the Sector-Face Lemma

`PaperLib.Combinatorics.SurfaceEmbedding.SubgraphRestriction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/SubgraphRestriction.lean) · 13 public theorems · 4 definitions · 604 lines

This module defines the first-return restriction of a combinatorial rotation map `N : RotationMap K` to a subgraph `H : K.Subgraph` without isolated vertices, proves that sphericity is inherited by the restricted map, and establishes the sector-face lemma for chord darts of `H` in `K`:

1. **Dart inclusion (`subDartIncl`, `subDartEquiv`)**: embeds `H.coe.Dart` into `K.Dart`.
2. **First-return subgraph rotation (`nextSubDart`, `RotationMap.restrictSubgraph`)**: defines `N.restrictSubgraph H hni : RotationMap H.coe` by taking the first `H`-dart encountered along positive iterates of `N.rot`.
3. **Sphericity inheritance (`RotationMap.IsSpherical.restrictSubgraph`)**: deletes all edges of `K.edgeSet \ H.edgeSet` inductively, preserving sphericity at every step.
4. **Sector-Face Lemma (`restrictSubgraph_sectorFace_eq`)**: if `K` is connected with spherical rotation `N` and `H` is connected without isolated vertices, then for any chord dart `d : K.Dart` with both endpoints in `H.verts`, the first `H`-darts reached from `d` and `d.symm` under `N.rot` lie on the same face of `N.restrictSubgraph H hni`.

**Main declarations**

- `SimpleGraph.subDartIncl`, `SimpleGraph.subDartIncl_injective`, `SimpleGraph.subDartEquiv`.
- `SimpleGraph.exists_iterate_rot_mem_subgraph`, `SimpleGraph.nextSubDart`, `SimpleGraph.nextSubDart_spec`, `SimpleGraph.nextSubDart_eq_of_minimal`, `SimpleGraph.nextSubDart_reverse_cancel`.
- `SimpleGraph.RotationMap.restrictSubgraph`, `SimpleGraph.RotationMap.restrictSubgraph_rot_eq_nextSubDart`, `SimpleGraph.RotationMap.restrictSubgraph_rot_spec`, `SimpleGraph.RotationMap.IsSpherical.restrictSubgraph`.
- `SimpleGraph.restrictSubgraph_sectorFace_eq`.

**Literature-linked results**

- *theorem, close match* — Sector-face correspondence and sphericity preservation under subgraph restriction of rotation maps. (13 declarations; Tutte 1961; Tutte 1963; Nguyen Huy Xuong 1979)

**Sources**: [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Tutte 1961](https://doi.org/10.1016/s1385-7258(61)50045-5), *A theory of 3-connected graphs*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Nguyen Huy Xuong 1979](https://doi.org/10.1016/0095-8956(79)90058-3), *How to determine the maximum genus of a graph*


### Combinatorial Surface Cutting and Disc Capping Along Disjoint Simple Cycles

`PaperLib.Combinatorics.SurfaceEmbedding.SurfaceCutting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/SurfaceCutting.lean) · 3 public theorems · 0 definitions · 989 lines

This module completes the combinatorial surface-cutting and disc-capping theorem for a closed 2-cell surface embedding `Φ : G.SurfaceEmbedding` and a finite family of pairwise vertex-disjoint homologically independent simple cycles `cyc : ∀ i, G.Walk (base i) (base i)`.

**Main declarations**

- `SimpleGraph.SurfaceEmbedding.CycleCut.cutGraph_connected`.
- `SimpleGraph.SurfaceEmbedding.CycleCut.card_le_natCard_BComp`, `SimpleGraph.SurfaceEmbedding.CycleCut.two_mul_card_eq_natCard_BComp`.
- `SimpleGraph.SurfaceEmbedding.exists_capped_model_of_isHomologicallyIndependent`.

**Literature-linked results**

- *theorem, close match* — Cut-graph connectivity, boundary-circle count, and existence of lower-genus disc-capped models. (3 declarations; Thomassen 1990; Miller 1987; Vitray 1992)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Thomassen 1990](https://doi.org/10.1016/0095-8956(90)90115-g), *Embeddings of graphs with no short noncontractible cycles*; [Miller 1987](https://doi.org/10.1016/0095-8956(87)90028-1), *An additivity theorem for the genus of a graph*; [Vitray 1992](https://doi.org/10.1016/0095-8956(92)90063-4), *The 2 and 3 representative projective planar embeddings*


### Euler Bound, Orientable Parity, and Combinatorial Genus of Closed Surface Models

`PaperLib.Combinatorics.SurfaceEmbedding.SurfaceGenus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/SurfaceGenus.lean) · 13 public theorems · 5 definitions · 955 lines

Flags: 1 formalization caveat

This module proves the global combinatorial Euler bound and orientable parity theorem for closed polygonal surface models (`TauCeti.SurfaceModel`) and defines their combinatorial genus:

1. **Euler bound (`eulerChar_le_two`)**: every closed polygonal surface model `S` satisfies `S.eulerChar ≤ 2`, proved combinatorially by pairing a spanning tree `F` of `S.graph` with a dual spanning tree on the complementary geometric edges (a disconnected dual complement would yield a nonempty acyclic edge cut `B ⊆ F` of even degree at every vertex, contradicting the existence of a leaf).
2. **Orientable parity (`IsOrientable.even_eulerChar`)**: every closed orientable polygonal surface model `S` satisfies `Even S.eulerChar`, proved via the corner permutations `edgePerm` (`|GeomEdge|` orbits), `facePerm` (`|Face|` orbits), and `edgePerm * facePerm` (`|V|` orbits) using `Equiv.Perm.sign_eq_neg_one_pow_card_sub_orbitCount`.
3. **Combinatorial genus (`genus`)**: `S.genus` equals `(2 - χ(S)) / 2` in the orientable case and `2 - χ(S)` in the nonorientable case, recovering `χ = 2 - 2g` and `χ = 2 - g` without truncation artifacts, evaluated on `sphere`, `torus`, and `projectivePlane`.

**Main declarations**

- `TauCeti.SurfaceModel.isClosed_iff_forall_sideCount_eq_two`
- `TauCeti.SurfaceModel.eulerChar_le_two`
- `TauCeti.SurfaceModel.IsOrientable.even_eulerChar`
- `TauCeti.SurfaceModel.genus`, `TauCeti.SurfaceModel.genus_def`
- `TauCeti.SurfaceModel.two_mul_genus_of_isOrientable`, `TauCeti.SurfaceModel.genus_of_not_isOrientable`, `TauCeti.SurfaceModel.eulerChar_eq_two_sub_two_mul_genus`, `TauCeti.SurfaceModel.eulerChar_eq_two_sub_genus`
- `TauCeti.SurfaceModel.genus_sphere`, `TauCeti.SurfaceModel.genus_torus`, `TauCeti.SurfaceModel.genus_projectivePlane`

**Literature-linked results**

- *theorem, close match* — Closedness criteria, even Euler characteristic under orientability, and combinatorial genus formulas. (13 declarations; Battle, Harary & Kodama 1962; Nordhaus, Stewart & White 1971; Thomassen 1990)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Bonnington & Little 1995](https://doi.org/10.1007/978-1-4612-2540-9), *The Foundations of Topological Graph Theory*; [Battle, Harary & Kodama 1962](https://doi.org/10.1090/s0002-9904-1962-10847-7), *Additivity of the genus of a graph*; [Nordhaus, Stewart & White 1971](https://doi.org/10.1016/0095-8956(71)90036-0), *On the maximum genus of a graph*; [Thomassen 1990](https://doi.org/10.1016/0095-8956(90)90115-g), *Embeddings of graphs with no short noncontractible cycles*


### Concrete Toroidal Embedding of $K_{3,3}$

`PaperLib.Combinatorics.SurfaceEmbedding.TorusWitness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SurfaceEmbedding/TorusWitness.lean) · 6 public theorems · 5 definitions · 275 lines

This module constructs a concrete orientable strong closed 2-cell embedding of the complete bipartite graph $K_{3,3}$ (`SimpleGraph.k33Graph`, on `Fin 6` with bipartition `{0, 2, 4}` and `{1, 3, 5}`) in the torus (`genus = 1`, `eulerChar = 0`) with three hexagonal faces.

**Main declarations**

- `SimpleGraph.k33Graph`: the complete bipartite graph $K_{3,3}$ on `Fin 6`.
- `SimpleGraph.k33TorusEmbedding`: orientable strong closed 2-cell embedding of `k33Graph` with 3 hexagonal faces and `genus = 1`.
- `SimpleGraph.isOrientable_k33TorusEmbedding`, `SimpleGraph.isStrong_k33TorusEmbedding`, `SimpleGraph.eulerChar_k33TorusEmbedding`, `SimpleGraph.genus_k33TorusEmbedding`.

**Literature-linked results**

- *theorem, close match* — Orientability, strongness, Euler characteristic 0, and genus-1 verification for k33TorusEmbedding. (6 declarations; Ringel 1965; Bouchet 1978; Schrijver 1994)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Ringel 1974](https://doi.org/10.1007/978-3-642-65759-7), *Map Color Theorem*; [Ringel 1965](https://doi.org/10.1007/bf02993245), *Das Geschlecht des vollständigen paaren Graphen*; [Bouchet 1978](https://doi.org/10.1016/0095-8956(78)90073-4), *Orientable and nonorientable genus of the complete bipartite graph*; [Schrijver 1994](https://doi.org/10.1006/jctb.1994.1046), *Classification of Minimal Graphs of Given Face-Width on the Torus*


