# Tree Set

Area `PaperLib.Combinatorics.TreeSet` of DeepMind's PaperLib: 7 modules, 540 public theorems, 92 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 237 | Cut Algebra, Tree Sets, and the Dicks–Dunwoody Vertex Space |
| `DunwoodyChain` | 42 | The Dicks–Dunwoody Canonical Tree-Set Chain |
| `DunwoodyGeneration` | 10 | Generation of Bounded Cut Subrings and Group-Invariant Tree Sets |
| `GraphCuts` | 137 | Multigraph Cuts, Boolean Rings, Rays, Ends, and Separation |
| `StructureTree` | 68 | Dicks–Dunwoody Structure Tree, Vertex Identification, and End Extension |
| `StructureTreeAction` | 6 | Isomorphism Transport and Group Equivariance of Structure Trees |
| `TightCuts` | 40 | Thin Cuts, Tight Cuts, Thomassen–Woess Finiteness, and Sharpness |

### Cut Algebra, Tree Sets, and the Dicks–Dunwoody Vertex Space

`PaperLib.Combinatorics.TreeSet.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TreeSet/Basic.lean) · 237 public theorems · 33 definitions · 1,449 lines

This module develops the foundational algebra of $\mathbb{Z}/2\mathbb{Z}$-valued cuts on an arbitrary vertex type $V$, the nesting and crossing relations on cuts (including the six-case dichotomy for non-constant nested cuts and Dunwoody's opposite-corner crossing-number reduction), abstract tree sets in the sense of Dicks and Dunwoody, the associated vertex space $V(E)$ of almost-principal nesting-respecting orientations, equivariance under bijections and group actions, and domain-authentic positive and negative witnesses.

**Main declarations**

- **Cut algebra and set correspondence**: `TreeSet.zmod_two_eq_zero_or_one`, `TreeSet.cutCompl`, `TreeSet.cutSupport`, `TreeSet.cutOfSet`, `TreeSet.cutEquivSet`, `TreeSet.IsConstantCut`, `TreeSet.isConstantCut_iff_forall_eq`.
- **Cut order, nesting, crossing, and almost equality**: `TreeSet.CutLe`, `TreeSet.CutLt`, `TreeSet.IsNested`, `TreeSet.Crosses`, `TreeSet.not_isNested_iff_crosses`, `TreeSet.not_crosses_iff_isNested`, `TreeSet.exists_unique_six_cases_of_isNested`, `TreeSet.not_crosses_inter_of_not_cross`, `TreeSet.crosses_of_crosses_inter_of_isNested`, `TreeSet.ncard_crosses_opposite_corners_lt`, `TreeSet.AlmostEq`, `TreeSet.almostEq_equivalence`, `TreeSet.almostEqSetoid`.
- **Tree sets, vertex space, and equivariance**: `TreeSet.IsTreeSet`, `TreeSet.IsUndirected`, `TreeSet.IsUndirectedTreeSet`, `TreeSet.IsOriented`, `TreeSet.symmClosure`, `TreeSet.IsTreeSet.symmClosure`, `TreeSet.principal`, `TreeSet.RespectsNesting`, `TreeSet.respectsNesting_iff_of_isUndirected`, `TreeSet.Vertex`, `TreeSet.principalVertex`, `TreeSet.mapCut`, `TreeSet.mapCutEquiv`, `TreeSet.IsTreeSet.image_mapCut`, `TreeSet.mapVertex`, `TreeSet.mapVertexEquiv`, `TreeSet.smulCut`, `TreeSet.IsTreeSet.image_smulCut`, `TreeSet.smulVertex`.
- **Domain-authentic witnesses**: `TreeSet.intRayCut`, `TreeSet.intRayTreeSet`, `TreeSet.isUndirectedTreeSet_intRayTreeSet`, `TreeSet.principalVertex_intRayTreeSet_injective`, `TreeSet.isUndirectedTreeSet_empty_fin3`, `TreeSet.fin4Cut01`, `TreeSet.fin4Cut12`, `TreeSet.crosses_fin4Cut01_fin4Cut12`, `TreeSet.optionNatRayCut`, `TreeSet.optionNatInfSepSet`, `TreeSet.not_isTreeSet_optionNatInfSepSet`.

**Literature-linked results**

- *theorem, close match* — Proves the six-case nested cut dichotomy, opposite-corner crossing reduction, isomorphism/group equivariance, and infinite-ray witnesses. (237 declarations; Diestel 2017; Dunwoody 1982; Dunwoody 1979; Stallings 1968)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Diestel 2017](https://doi.org/10.1007/s11083-017-9425-4), *Tree Sets*; [Dunwoody 1982](https://doi.org/10.1007/bf02579278), *Cutting up graphs*; [Dunwoody 1979](https://doi.org/10.1112/plms/s3-38.2.193), *Accessibility and Groups of Cohomological Dimension One*; [Stallings 1968](https://doi.org/10.2307/1970577), *On Torsion-Free Groups with Infinitely Many Ends*


### The Dicks–Dunwoody Canonical Tree-Set Chain

`PaperLib.Combinatorics.TreeSet.DunwoodyChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TreeSet/DunwoodyChain.lean) · 42 public theorems · 4 definitions · 545 lines

This module constructs and proves the fundamental properties of the Dicks–Dunwoody canonical nested cut chain $E_1 \subseteq E_2 \subseteq \cdots$ and its union $E = \bigcup_{n \ge 1} E_n$ on a multigraph `Y : Graph α β`:

1. **Canonical definitions**: `TreeSet.thinCutsOfCapacity`, `TreeSet.IsOptimallyNested`, `TreeSet.dunwoodyChain`, and `TreeSet.dunwoodyUnion`, together with complement invariance, monotonicity, and tight-cut inclusions.
2. **Isomorphism transport**: `TreeSet.image_mapCut_thinCutsOfCapacity`, `TreeSet.isOptimallyNested_mapCut_iff`, `TreeSet.image_mapCut_dunwoodyChain`, and `TreeSet.image_mapCut_dunwoodyUnion` along any multigraph isomorphism `φ : Graph.Iso Y Y'`.
3. **Tree-set property**: opposite-corner separation, absence of crossing among optimally nested cuts (`TreeSet.not_crosses_of_isOptimallyNested`), and proofs that `TreeSet.dunwoodyChain Y n` is an undirected tree set for every connected multigraph `Y` and `n : ℕ` (`TreeSet.isUndirectedTreeSet_dunwoodyChain`), as is `TreeSet.dunwoodyUnion Y` whenever vertex separation is finite (`TreeSet.isUndirectedTreeSet_dunwoodyUnion`).

**Public declarations** (extracted from source; the module docstring lists none)

`thinCutsOfCapacity`, `IsOptimallyNested`, `dunwoodyChain`, `dunwoodyUnion`, `dunwoodyChain_mono`, `isUndirected_dunwoodyChain`, `isUndirected_dunwoodyUnion`, `dunwoodyChain_subset_thinCuts`, `image_mapCut_thinCutsOfCapacity`, `isOptimallyNested_mapCut_iff`, `image_mapCut_dunwoodyChain`, `image_mapCut_dunwoodyUnion`, `separates_opposite_corners_of_separates_both`, `not_crosses_of_isOptimallyNested`, `isNested_dunwoodyChain`, `isUndirectedTreeSet_dunwoodyChain`, `isNested_dunwoodyUnion`, `not_isConstantCut_dunwoodyUnion`, `isUndirectedTreeSet_dunwoodyUnion`, `isUndirectedTreeSet_dunwoodyUnion_of_finite`, `isUndirectedTreeSet_dunwoodyUnion_of_exists_dunwoodyChain_eq`

**Literature-linked results**

- *theorem, close match* — Proves nesting of optimally nested cuts, isomorphism transport, and undirected tree-set properties of dunwoodyChain and dunwoodyUnion. (42 declarations; Dunwoody 1982; Thomassen & Woess 1993; Diestel 2017)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Dunwoody 1982](https://doi.org/10.1007/bf02579278), *Cutting up graphs*; [Thomassen & Woess 1993](https://doi.org/10.1006/jctb.1993.1042), *Vertex-Transitive Graphs and Accessibility*; [Diestel 2017](https://doi.org/10.1007/s11083-017-9425-4), *Tree Sets*


### Generation of Bounded Cut Subrings and Group-Invariant Tree Sets

`PaperLib.Combinatorics.TreeSet.DunwoodyGeneration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TreeSet/DunwoodyGeneration.lean) · 10 public theorems · 1 definitions · 1,425 lines

This module establishes the bridge characterization at level $n = 1$, Dicks–Dunwoody generation of the bounded-capacity cut subring $\mathcal{B}_n(Y)$ by `TreeSet.dunwoodyChain Y n` and of the full cut Boolean ring $\mathcal{B}(Y)$ by `TreeSet.dunwoodyUnion Y`, and equivariance under group actions by multigraph automorphisms.

**Main declarations**

- **Bridge characterization and generation**: `TreeSet.not_crosses_of_cutCapacity_le_one`, `TreeSet.dunwoodyChain_one_eq_thinCutsOfCapacity_one`, `TreeSet.thinCutsOfCapacity_one_eq`, `TreeSet.dunwoodyChain_one_eq_bridgeCuts`, `TreeSet.generatesBoundedCuts_dunwoodyChain`, `TreeSet.generatesBooleanRing_dunwoodyUnion`.
- **Group-equivariant tree sets**: `TreeSet.image_smulCut_dunwoodyChain`, `TreeSet.image_smulCut_dunwoodyUnion`, `TreeSet.isUndirectedTreeSet_dunwoodyChain_smulCut`, `TreeSet.isUndirectedTreeSet_dunwoodyUnion_smulCut`.

**Literature-linked results**

- *theorem, close match* — Proves that dunwoodyChain n generates bounded-capacity cuts and dunwoodyUnion generates the Boolean cut ring equivariantly. (10 declarations; Dunwoody 1982; Thomassen & Woess 1993; Stallings 1968)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Dunwoody 1982](https://doi.org/10.1007/bf02579278), *Cutting up graphs*; [Thomassen & Woess 1993](https://doi.org/10.1006/jctb.1993.1042), *Vertex-Transitive Graphs and Accessibility*; [Stallings 1968](https://doi.org/10.2307/1970577), *On Torsion-Free Groups with Infinitely Many Ends*


### Multigraph Cuts, Boolean Rings, Rays, Ends, and Separation

`PaperLib.Combinatorics.TreeSet.GraphCuts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TreeSet/GraphCuts.lean) · 137 public theorems · 26 definitions · 1,124 lines

This module develops the cut algebra, bounded-capacity Boolean rings, rays, ends, and separation relation for multigraphs `Y : Graph α β` (allowing loops and parallel edges) on the $\mathbb{Z}/2\mathbb{Z}$-cut carrier `V(Y) → ZMod 2`:

1. **Coboundaries, capacities, and Boolean rings**: `TreeSet.vertexSupport`, `TreeSet.cutCoboundary`, `TreeSet.booleanRing`, `TreeSet.cutCapacity`, opposite-corner submodularity (`TreeSet.cutCapacity_mul_add_cutCapacity_cutCompl_mul_le`), `TreeSet.IsGraphCut`, `TreeSet.cutsOfCapacityLe`, `TreeSet.boundedBooleanRing`, `TreeSet.GeneratesBoundedCuts`, `TreeSet.GeneratesBooleanRing`, and the 4-vertex path witness `TreeSet.path4Graph` showing that `cutsOfCapacityLe Y 1` is not closed under addition.
2. **Rays, ends, and separation on `V(Y) ⊕ Omega Y`**: `TreeSet.IsGraphRay`, `TreeSet.GraphRay`, eventual stabilization along rays (`TreeSet.exists_eventually_const_of_mem_booleanRing`), `TreeSet.rayEval`, `TreeSet.GraphRayEquiv`, `TreeSet.Omega`, `TreeSet.endEval`, `TreeSet.extendedEval`, `TreeSet.Separates`, and finite vertex separation from finite edge-cutting (`TreeSet.finite_separating_of_finite_cutting_edge`).
3. **Multigraph isomorphism transport**: `TreeSet.mapCutRingEquiv`, `TreeSet.cutCoboundaryEquiv`, `TreeSet.mapGraphRay`, `TreeSet.mapOmega`, `TreeSet.mapOmegaEquiv`, and `@[simp]` equivariance of coboundaries, capacities, Boolean rings, ends, extended evaluations, and separation along `φ : Graph.Iso Y Y'`.

**Main declarations**

- **Coboundaries and Boolean rings**: `TreeSet.vertexSupport`, `TreeSet.cutCoboundary`, `TreeSet.mem_cutCoboundary_iff`, `TreeSet.booleanRing`, `TreeSet.cutCapacity`, `TreeSet.cutCapacity_mul_add_cutCapacity_cutCompl_mul_le`, `TreeSet.IsGraphCut`, `TreeSet.cutsOfCapacityLe`, `TreeSet.boundedBooleanRing`, `TreeSet.GeneratesBoundedCuts`, `TreeSet.GeneratesBooleanRing`, `TreeSet.path4Graph`, `TreeSet.add_notMem_cutsOfCapacityLe_path4Graph`.
- **Rays, ends, and separation**: `TreeSet.IsGraphRay`, `TreeSet.GraphRay`, `TreeSet.exists_eventually_const_of_mem_booleanRing`, `TreeSet.rayEval`, `TreeSet.GraphRayEquiv`, `TreeSet.graphRaySetoid`, `TreeSet.Omega`, `TreeSet.endEval`, `TreeSet.extendedEval`, `TreeSet.Separates`, `TreeSet.finite_separating_of_finite_cutting_edge`.
- **Isomorphism transport**: `TreeSet.mapCutRingEquiv`, `TreeSet.cutCoboundary_mapCut`, `TreeSet.cutCapacity_mapCut`, `TreeSet.map_booleanRing`, `TreeSet.map_boundedBooleanRing`, `TreeSet.mapOmega`, `TreeSet.mapOmegaEquiv`, `TreeSet.extendedEval_mapCut`, `TreeSet.separates_mapCut_iff`.

**Literature-linked results**

- *theorem, close match* — Proves submodularity, stabilization along graph rays, finite vertex separation, and multigraph isomorphism transport. (137 declarations; Halin 1964; Jung 1969; Dunwoody 1982; Thomassen & Woess 1993)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Halin 1964](https://doi.org/10.1007/bf01362670), *Über unendliche Wege in Graphen*; [Jung 1969](https://doi.org/10.1002/mana.19690410102), *Wurzelbäume und unendliche Wege in Graphen*; [Dunwoody 1982](https://doi.org/10.1007/bf02579278), *Cutting up graphs*; [Thomassen & Woess 1993](https://doi.org/10.1006/jctb.1993.1042), *Vertex-Transitive Graphs and Accessibility*


### Dicks–Dunwoody Structure Tree, Vertex Identification, and End Extension

`PaperLib.Combinatorics.TreeSet.StructureTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TreeSet/StructureTree.lean) · 68 public theorems · 15 definitions · 1,487 lines

This module constructs the canonical Dicks–Dunwoody structure tree $T(E)$ attached to a tree set $E \subseteq (\mathbb{Z}/2\mathbb{Z})^V$, identifies its vertex set with the abstract vertex space $V(\overline{E})$ when $E$ is oriented, constructs the structure map $\nu \colon V \to V(T(E))$ and its extension $\nu \colon V(Y) \oplus \Omega Y \to V(\overline{E}) \oplus \Omega T(E)$ to graph ends, and proves naturality under bijections and group actions.

**Main declarations**

- **Structure tree**: `TreeSet.structureSrc`, `TreeSet.structureTgt`, `TreeSet.structureTreeVertexSet`, `TreeSet.structureTree`, `TreeSet.structureTree_isLink_unique`, `TreeSet.IsTreeSet.isForest_structureTree`, `TreeSet.IsTreeSet.isTree_structureTree`.
- **Vertex bijection**: `TreeSet.extendOrientation`, `TreeSet.restrictOrientation`, `TreeSet.structureTreeVertexEquiv`, `TreeSet.structureTreeVertexEquiv_structureSrc`, `TreeSet.structureTreeVertexEquiv_structureTgt`.
- **Structure map & ends**: `TreeSet.structureMap`, `TreeSet.structureTreeMap`, `TreeSet.endOrientation`, `TreeSet.respectsNesting_endOrientation`, `TreeSet.extendedStructureMap`.

**Literature-linked results**

- *theorem, close match* — Proves forest/tree connectedness of T(E), the vertex-space bijection, and compatibility with end orientations. (68 declarations; Dunwoody 1982; Thomassen & Woess 1993; Halin 1964; Stallings 1968)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Dunwoody 1982](https://doi.org/10.1007/bf02579278), *Cutting up graphs*; [Dunwoody 1979](https://doi.org/10.1112/plms/s3-38.2.193), *Accessibility and Groups of Cohomological Dimension One*; [Diestel 2017](https://doi.org/10.1007/s11083-017-9425-4), *Tree Sets*; [Thomassen & Woess 1993](https://doi.org/10.1006/jctb.1993.1042), *Vertex-Transitive Graphs and Accessibility*; [Halin 1964](https://doi.org/10.1007/bf01362670), *Über unendliche Wege in Graphen*; [Stallings 1968](https://doi.org/10.2307/1970577), *On Torsion-Free Groups with Infinitely Many Ends*


### Isomorphism Transport and Group Equivariance of Structure Trees

`PaperLib.Combinatorics.TreeSet.StructureTreeAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TreeSet/StructureTreeAction.lean) · 6 public theorems · 5 definitions · 309 lines

This module proves functoriality of the Dicks–Dunwoody structure tree $T(E)$ under vertex bijections $\varphi \colon V \simeq V'$ and group actions $\Gamma \curvearrowright V$ leaving $E$ invariant, together with equivariance of the structure map $\nu \colon V \to V(T(E))$.

**Main declarations**

- **Bijection transport**: `TreeSet.mapCutSetEquiv`, `TreeSet.mapStructureFunEquiv`, `TreeSet.mapStructureFunEquiv_structureSrc`, `TreeSet.mapStructureFunEquiv_structureTgt`, `TreeSet.structureTreeIso`, `TreeSet.IsOriented.image_mapCut`, `TreeSet.structureTreeIso_vertexEquiv_structureTreeMap`.
- **Group action & equivariance**: `TreeSet.smulStructureTreeVertex`, `TreeSet.smulStructureTreeVertex_apply`, `TreeSet.smulStructureTreeVertex_one`, `TreeSet.smulStructureTreeVertex_mul`, `TreeSet.structureTreeAut`, `TreeSet.smulStructureTreeVertex_structureTreeMap`.

**Literature-linked results**

- *theorem, close match* — Proves isomorphism naturality and equivariance of the structure map under vertex-set group actions. (22 declarations; Dunwoody 1979; Thomassen & Woess 1993; Stallings 1968)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Dunwoody 1979](https://doi.org/10.1112/plms/s3-38.2.193), *Accessibility and Groups of Cohomological Dimension One*; [Thomassen & Woess 1993](https://doi.org/10.1006/jctb.1993.1042), *Vertex-Transitive Graphs and Accessibility*; [Stallings 1968](https://doi.org/10.2307/1970577), *On Torsion-Free Groups with Infinitely Many Ends*


### Thin Cuts, Tight Cuts, Thomassen–Woess Finiteness, and Sharpness

`PaperLib.Combinatorics.TreeSet.TightCuts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TreeSet/TightCuts.lean) · 40 public theorems · 8 definitions · 814 lines

This module develops the theory of thin and tight cuts on multigraphs `Y : Graph α β` over the cut algebra and end space from `PaperLib.Combinatorics.TreeSet.GraphCuts`:

1. **Thin and tight cuts**: `TreeSet.IsThinFor`, `TreeSet.IsThinCut`, `TreeSet.IsTightCut`, bond characterization (`TreeSet.Connected.isTightCut_iff_isBond`), and Dunwoody's theorem that every thin cut in a connected multigraph is tight (`TreeSet.IsThinCut.isTightCut`).
2. **Thomassen–Woess / Dunwoody bounded-capacity finiteness**: finiteness of tight cuts of capacity `≤ k` separating two reachable vertices (`TreeSet.finite_tightCuts_separating_vertices_le`), cutting a fixed edge (`TreeSet.finite_tightCuts_cutting_edge_le`), or crossing a finite-capacity cut (`TreeSet.finite_tightCuts_crossing_le`), together with the crossing number `TreeSet.crossingCount`, its opposite-corner drop (`TreeSet.crossingCount_opposite_corners_lt`), and its finiteness guard (`TreeSet.finite_crosses_of_subset_tightCuts_le`).
3. **Isomorphism transport**: `@[simp]` equivariance of `TreeSet.IsThinFor`, `TreeSet.IsThinCut`, `TreeSet.IsTightCut`, and `TreeSet.crossingCount` along `φ : Graph.Iso Y Y'`.
4. **Unbounded-capacity sharpness on the locally finite ladder**: the connected degree-`3` ladder multigraph `TreeSet.ladderGraph` on `ℤ × Bool`, its family `TreeSet.ladderSegmentCut` of tight cuts, and proofs that infinitely many tight cuts cut a single fixed edge (`TreeSet.infinite_tightCuts_cutting_edge_ladderGraph`) and cross the finite-capacity cut `TreeSet.ladderHalfCut` (`TreeSet.infinite_tightCuts_crossing_ladderHalfCut`).

**Main declarations**

- **Thin and tight cuts**: `TreeSet.IsThinFor`, `TreeSet.IsThinCut`, `TreeSet.IsTightCut`, `TreeSet.Connected.isTightCut_iff_isBond`, `TreeSet.IsThinCut.isTightCut`.
- **Bounded-capacity finiteness and crossing counts**: `TreeSet.finite_tightCuts_separating_vertices_le`, `TreeSet.finite_tightCuts_cutting_edge_le`, `TreeSet.finite_tightCuts_crossing_le`, `TreeSet.crossingCount`, `TreeSet.crossingCount_opposite_corners_lt`, `TreeSet.finite_crosses_of_subset_tightCuts_le`.
- **Isomorphism transport**: `TreeSet.crossingCount_mapCut`, `TreeSet.isThinFor_mapCut_iff`, `TreeSet.isThinCut_mapCut_iff`, `TreeSet.isTightCut_mapCut_iff`.
- **Ladder counterexample**: `TreeSet.ladderSimpleGraph`, `TreeSet.ladderGraph`, `TreeSet.connected_ladderGraph`, `TreeSet.finite_inc_ladderGraph`, `TreeSet.ladderSegmentCut`, `TreeSet.isTightCut_ladderSegmentCut`, `TreeSet.ladderHalfCut`, `TreeSet.ladderHalfCut_mem_booleanRing`, `TreeSet.infinite_tightCuts_cutting_edge_ladderGraph`, `TreeSet.infinite_tightCuts_crossing_ladderHalfCut`.

**Literature-linked results**

- *theorem, close match* — Proves that thin cuts are tight bonds, establishes bounded-capacity finiteness via crossing reductions, and constructs unbounded ladder witnesses. (40 declarations; Thomassen & Woess 1993; Dunwoody 1982; Halin 1964)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Thomassen & Woess 1993](https://doi.org/10.1006/jctb.1993.1042), *Vertex-Transitive Graphs and Accessibility*; [Dunwoody 1982](https://doi.org/10.1007/bf02579278), *Cutting up graphs*; [Halin 1964](https://doi.org/10.1007/bf01362670), *Über unendliche Wege in Graphen*


