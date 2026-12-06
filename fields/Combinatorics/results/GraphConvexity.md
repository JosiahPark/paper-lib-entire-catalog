# Graph Convexity

Area `PaperLib.Combinatorics.GraphConvexity` of DeepMind's PaperLib: 13 modules, 746 public theorems, 119 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Accessibility` | 38 | Accessible Convex Geometries, Hull Extreme Points, and Anti-Exchange Without Empty-Set Closure |
| `Antimatroid` | 82 | Antimatroidal Quasi-Closures, Convex Geometries, and Affine Convex Hulls |
| `AvoidanceGame` | 45 | Impartial Avoidance Games on Convex Geometries and the Avoidance Nim-Spectrum |
| `Basic` | 59 | Abstract Convexity Spaces, Hull Operators, Extreme Points, and the Anti-Exchange Theorem |
| `ChordalPaths` | 45 | Induced Paths, Chordal Path-Interval Bridges, and Simplicial Endpoint Paths |
| `Complexity` | 36 | Complexity of Monophonic Hull Computation and Half-Space Separation |
| `Geodesic` | 137 | Geodesic Hulls, Local Convexity, Halfspaces, and Shadows |
| `Monophonic` | 76 | Monophonic Convexity, Simplicial Extreme Points, and the Farber–Jamison Theorem |
| `MonophonicParameters` | 44 | Monophonic Convexity Number, Monophonic Number, and Monophonic Hull Number |
| `MonophonicStructure` | 30 | Monophonic Structure: Iterative Hulls, Clique Separators, Frontiers, and Duchet's Theorem |
| `Separation` | 52 | Half-Space Separation, Convexity Shadows, Carathéodory Bounds, and Graph Frontiers |
| `TreeEdge` | 49 | Tree Edge Convexity, Deleted-Edge Components, and Extreme-Edge Characterization |
| `TreeVertex` | 53 | Tree Vertex Convexity, Deleted-Vertex Components, and Hull Extreme Points |

### Accessible Convex Geometries, Hull Extreme Points, and Anti-Exchange Without Empty-Set Closure

`PaperLib.Combinatorics.GraphConvexity.Accessibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphConvexity/Accessibility.lean) · 38 public theorems · 3 definitions · 544 lines

This module extends the abstract convexity framework of `PaperLib.Combinatorics.GraphConvexity.Basic` to *accessible convex geometries* (`Set.IsAccessibleConvexGeometry`) without assuming `∅ ∈ C`, following Edelman–Jamison (1985) and Ahrens–Gordon–McMahon (1999).

**Main declarations**

- `Set.IsAccessibleConvexGeometry`, `Set.isAccessibleConvexGeometry_def`, `Set.isAccessibleConvexGeometry_iff`, `Set.isAccessibleConvexGeometry_of_finite`: accessible convex geometry predicate, closure API, and finite binary-intersection characterization.
- `Set.hullExt`, `Set.hullExt_def`, `Set.mem_hullExt_iff`, `Set.hullExt_subset`, `Set.hullExt_empty`, `Set.hullExt_convexityHull_subset`, `Set.IsAccessibleConvexGeometry.mem_hullExt_iff_sdiff_mem`, `Set.IsAccessibleConvexGeometry.hullExt_eq_convexityExt`: hull-based extreme points and coincidence with deletion extreme points on convex sets.
- `Set.IsAccessibleConvexGeometry.exists_sdiff_singleton_mem`, `Set.IsAccessibleConvexGeometry.convexityHull_hullExt`, `Set.IsAccessibleConvexGeometry.convexityHull_hullExt_mem`, `Set.IsAccessibleConvexGeometry.hasAntiExchange`, `Set.isAccessibleConvexGeometry_iff_hasAntiExchange`, `Set.IsConvexGeometryFamily.isAccessibleConvexGeometry`, `Set.isAccessibleConvexGeometry_and_empty_iff_isConvexGeometryFamily`: Krein–Milman and Edelman–Jamison characterizations for finite accessible convex geometries.
- `Set.fin4NoEmptyConvexGeometry`: concrete `Fin 4` witness separating `Set.IsAccessibleConvexGeometry` from `Set.IsConvexGeometryFamily`.

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Edelman & Jamison 1985](https://doi.org/10.1007/bf00149365), *The theory of convex geometries*; [Ahrens, Gordon & McMahon 1999](https://doi.org/10.1007/pl00009469), *Convexity and the Beta Invariant*


### Antimatroidal Quasi-Closures, Convex Geometries, and Affine Convex Hulls

`PaperLib.Combinatorics.GraphConvexity.Antimatroid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphConvexity/Antimatroid.lean) · 82 public theorems · 15 definitions · 1,081 lines

This module develops combinatorial quasi-closure operators, grounded closure operators, and the antimatroidal (anti-exchange) axiom on power sets `Set E`, bridging them to order-theoretic `ClosureOperator (Set E)`, abstract convexity spaces and Minkowski–Krein–Milman convex geometries (`Set.IsConvexGeometryFamily`), poset closures, and real vector-space and affine-space convex combinations following Edelman–Jamison (1985) and Korte–Lovász–Schrader (1991). All results are established under standard Lean axioms.

**Main declarations**

- `Set.IsQuasiClosureOp`, `Set.IsClosureOp`, `ClosureOperator.isQuasiClosureOp`, `Set.IsQuasiClosureOp.toClosureOperator`, `Set.quasiClosureOpEquivClosureOperator`, `Set.closureOpEquivGroundedClosureOperator`: quasi-closures, grounded closures (`τ ∅ = ∅`), and canonical equivalences with `ClosureOperator (Set E)`.
- `Set.IsAntimatroidal`, `Set.IsQuasiClosureOp.isAntimatroidal_iff_mem_of_mem_insert`, `Set.quasiClosureEquivClosureCompl`, `Set.antimatroidalQuasiClosureEquivClosureCompl`: the anti-exchange axiom, symmetric insertion criterion, and ghost-element bijections.
- `Set.closedSets`, `Set.IsQuasiClosureOp.convexityHull_closedSets_eq`, `Set.IsQuasiClosureOp.isAntimatroidal_iff_hasAntiExchange_closedSets`, `Set.IsClosureOp.isConvexityFamily_closedSets`, `Set.IsClosureOp.isAntimatroidal_iff_isConvexGeometryFamily_closedSets`: closed-set hull recovery and the Edelman–Jamison equivalence with `Set.IsConvexGeometryFamily`.
- `Set.downsetClosure`, `Set.orderIntervalClosure`, `Set.isAntimatroidal_convexHull`, `AffineSpace.IsConvexCombination`, `AffineSpace.IsNontrivialConvexCombination`, `AffineSpace.convexHullSet`, `AffineSpace.isNontrivialConvexCombination_iff_erase`, `Set.pairClosureFin3`: poset, vector-space, and affine-space antimatroids, nontrivial convex combination characterization via deletion, and positive/negative benchmarks on `Fin 3`.

**Sources**: [Korte, Lovász & Schrader 1991](https://doi.org/10.1007/978-3-642-58191-5), *Greedoids*; [Edelman & Jamison 1985](https://doi.org/10.1007/bf00149365), *The theory of convex geometries*; [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*


### Impartial Avoidance Games on Convex Geometries and the Avoidance Nim-Spectrum

`PaperLib.Combinatorics.GraphConvexity.AvoidanceGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphConvexity/AvoidanceGame.lean) · 45 public theorems · 18 definitions · 769 lines

Flags: states conjecture(s)

This module develops impartial avoidance games on abstract convexity spaces and convex geometries, following Ernst–Sieben (2018), McCoy–Sieben (2021), and Shim (2025, Section 6). Given `C : Set (Set α)` and `W : Set α`, players start from `∅` and alternately insert `x ∉ P` keeping `¬ W ⊆ convexityHull C (insert x P)`; the first unable to move loses. We define `Set.avoidanceDigraph` and `Set.avoidanceNim`, prove hull invariance, equivalence transport, disjunctive-sum compatibility (`Digraph.cartSum`), and the XOR-`1` free-point augmentation law (`Set.avoidanceNim_optionFamily`), formalize `Set.AvoidanceNimSpectrumConjecture` with universe transfer to `Type 0`, and realize every `k ≤ 5` via finite poset downsets.

**Public declarations** (extracted from source; the module docstring lists none)

`avoidanceDigraph`, `avoidanceDigraph_def`, `avoidanceDigraph_adj`, `avoidanceDigraph_adj_of_insert`, `avoidanceDigraph_ssubset_of_adj`, `avoidanceDigraph_isSink_of_subset`, `wellFounded_flip_avoidanceDigraph`, `isOutLocallyFinite_avoidanceDigraph`, `avoidanceNim`, `avoidanceNim_def`, `avoidanceNim_eq_grundy`, `avoidanceNim_eq_zero_of_subset`, `avoidanceDigraph_eq_of_hull_subset_iff`, `avoidanceNim_eq_of_hull_subset_iff`, `avoidanceNim_eq_of_convexityHull_eq`, `avoidanceNim_convexityHull`, `convexityHull_image_equiv`, `IsConvexityFamily.image_equiv`, `IsConvexGeometryFamily.image_equiv`, `avoidanceDigraphIso`, `avoidanceDigraphIso_apply`, `avoidanceNim_congr_of_equiv`, `avoidanceDigraph_grundy_cartSum`, `avoidanceNim_cartSum`, `avoidanceDigraph_toPGame_equiv_nim`, `optionFamily`, `optionFamily_def`, `mem_optionFamily_iff`, `preimage_some_convexityHull_optionFamily`, `IsConvexityFamily.optionFamily`, `IsConvexGeometryFamily.optionFamily`, `avoidanceDigraph_optionFamily_grundy_of_mem`, `avoidanceDigraph_optionFamily_grundy_of_notMem`, `avoidanceNim_optionFamily`, `lowerSetFamily`, `lowerSetFamily_def`, `mem_lowerSetFamily_iff`, `mem_convexityHull_lowerSetFamily_iff`, `isConvexityFamily_lowerSetFamily`, `isConvexGeometryFamily_lowerSetFamily` …

**Literature-linked results**

- *conjecture, close match* — Open avoidance nim-spectrum conjecture asserting that every natural number k occurs as the Sprague-Grundy nimber of the hull-avoidance game on some finite convex geometry. (1 declaration; Ernst & Sieben 2017; Harary 1982)

**Sources**: [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Ernst & Sieben 2017](https://doi.org/10.1007/s00182-017-0602-x), *Impartial achievement and avoidance games for generating finite groups*; [Harary 1982](https://doi.org/10.1016/s0304-0208(08)73554-0), *Achievement and Avoidance Games for Graphs*; [Edelman & Jamison 1985](https://doi.org/10.1007/bf00149365), *The theory of convex geometries*


### Abstract Convexity Spaces, Hull Operators, Extreme Points, and the Anti-Exchange Theorem

`PaperLib.Combinatorics.GraphConvexity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphConvexity/Basic.lean) · 59 public theorems · 8 definitions · 729 lines

This module develops abstract convexity spaces on `Set α` following Edelman (1980), Jamison (1982), Farber–Jamison (1986), and van de Vel (1993), modeled directly as predicates and operators on `Set (Set α)` without wrapper structures.

**Main declarations**

- `Set.IsConvexityFamily`, `Set.isConvexityFamily_def`, `Set.isConvexityFamily_iff`, `Set.IsConvexityFamily.sInter_mem`, `Set.isConvexityFamily_iff_sInter`, `Set.isConvexityFamily_of_finite`: abstract convexity space axioms, arbitrary-intersection equivalence, and finite binary-intersection criterion.
- `Set.convexityHull`, `Set.IsConvexityFamily.closureOperator`, `Set.convexityExt`, `Set.convexityExt_convexityHull_subset`: convex hull operator, bundled `ClosureOperator (Set α)`, extreme-point set, and unconditional hull–extreme inclusion.
- `Set.IsConvexGeometryFamily`, `Set.IsConvexGeometryFamily.convexityExt_nonempty`, `Set.HasAntiExchange`, `Set.IsConvexGeometryFamily.hasAntiExchange`, `Set.isConvexGeometryFamily_iff_hasAntiExchange`: Minkowski–Krein–Milman convex geometries, extreme-point existence, the anti-exchange axiom, and the Edelman–Jamison theorem.
- `Set.chainConvexityFin3`, `Set.isConvexGeometryFamily_chainConvexityFin3`, `Set.nonAntiExchangeConvexityFin3`, `Set.isConvexityFamily_nonAntiExchangeConvexityFin3`, `Set.convexityExt_nonempty_of_mem_nonAntiExchangeConvexityFin3`, `Set.not_isConvexGeometryFamily_nonAntiExchangeConvexityFin3`, `Set.not_hasAntiExchange_nonAntiExchangeConvexityFin3`: concrete `Fin 3` witnesses separating convex geometries from convexity spaces with nonempty extreme points on all nonempty convex sets.

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Edelman & Jamison 1985](https://doi.org/10.1007/bf00149365), *The theory of convex geometries*; [Farber & Jamison 1986](https://doi.org/10.1137/0607049), *Convexity in Graphs and Hypergraphs*


### Induced Paths, Chordal Path-Interval Bridges, and Simplicial Endpoint Paths

`PaperLib.Combinatorics.GraphConvexity.ChordalPaths` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphConvexity/ChordalPaths.lean) · 45 public theorems · 6 definitions · 1,056 lines

This module develops coordinate, subwalk, embedding, metric, `pathGraph`, and simpliciality APIs for induced (chordless) paths (`SimpleGraph.Walk.IsInducedPath`) on canonical `SimpleGraph` carriers, establishes chordal path-interval and length-three bridge theorems on arbitrary chordal graphs, and proves the Dirac–Farber–Jamison simplicial induced-path theorem on finite chordal graphs:

1. **Induced (chordless) paths (`def:gc_induced_path`)**:
- Equivalence with `IsPath ∧ IsChordless`, two-edge and coordinate `getVert` characterizations, `take` / `drop` / `tail` / `dropLast` / `takeUntil` / `dropUntil` closure, `Embedding` and `induce` invariance, shortest-walk chordlessness (`Walk.isInducedPath_of_length_eq_dist` and `Reachable.exists_isInducedPath_length_eq_dist`), collapse of induced paths between adjacent endpoints, canonical `pathGraph` embedding bridges (`IsInducedPath.pathGraphEmbedding` and `Embedding.toInducedPath`), and non-simpliciality of internal vertices (`IsInducedPath.not_isSimplicial_of_mem_support`).
2. **Chordal path-interval and length-three bridge lemmas (`lem:gc_chordal_path_intervals`)**:
- Common-neighborhood clique lemma (`IsChordal.isClique_neighborSet_inter_of_not_adj`), convexity of off-path neighborhoods along induced paths (`IsChordal.adj_getVert_of_isInducedPath`), and the length-three induced-path bridge decomposition (`IsChordal.bridge_length_three_of_isInducedPath`) on arbitrary chordal simple graphs.
3. **Dirac–Farber–Jamison simplicial induced-path theorem (`thm:gc_dirac_simplicial_induced_path`)**:
- Every non-simplicial vertex of a finite chordal graph is an internal vertex of an induced path between two distinct, non-adjacent simplicial vertices (`IsChordal.exists_isInducedPath_between_isSimplicial_of_not_isSimplicial`), and hence every vertex lies on an induced path between two simplicial vertices (`IsChordal.exists_isInducedPath_between_isSimplicial`).

**Main declarations**

- `SimpleGraph.Walk.IsInducedPath.isChordless`, `SimpleGraph.Walk.isInducedPath_iff_isPath_and_isChordless`, `SimpleGraph.Walk.isInducedPath_cons_cons_nil_iff`, `SimpleGraph.Walk.IsInducedPath.adj_getVert_iff`, `SimpleGraph.Walk.isInducedPath_iff_getVert`
- `SimpleGraph.Walk.IsInducedPath.take`, `SimpleGraph.Walk.IsInducedPath.drop`, `SimpleGraph.Walk.IsInducedPath.tail`, `SimpleGraph.Walk.IsInducedPath.dropLast`, `SimpleGraph.Walk.IsInducedPath.takeUntil`, `SimpleGraph.Walk.IsInducedPath.dropUntil`
- `SimpleGraph.Walk.isInducedPath_map_embedding_iff`, `SimpleGraph.Walk.IsInducedPath.map_embedding`, `SimpleGraph.Walk.isInducedPath_induce_iff`, `SimpleGraph.Walk.IsInducedPath.induce`
- `SimpleGraph.Walk.isInducedPath_of_length_eq_dist`, `SimpleGraph.Reachable.exists_isInducedPath_length_eq_dist`, `SimpleGraph.Connected.exists_isInducedPath_length_eq_dist`, `SimpleGraph.Walk.IsInducedPath.eq_toWalk_of_adj`, `SimpleGraph.Walk.IsInducedPath.length_eq_one_of_adj`, `SimpleGraph.Walk.IsInducedPath.support_eq_of_adj`
- `SimpleGraph.Walk.IsInducedPath.pathGraphEmbedding`, `SimpleGraph.Walk.IsInducedPath.pathGraphEmbeddingOfLength`, `SimpleGraph.Embedding.toInducedPath`, `SimpleGraph.Walk.inducedPathEquivPathGraphEmbedding`, `SimpleGraph.Walk.IsInducedPath.not_isSimplicial_of_mem_support`
- `SimpleGraph.IsChordal.isClique_neighborSet_inter_of_not_adj`, `SimpleGraph.IsChordal.adj_getVert_of_isInducedPath`, `SimpleGraph.IsChordal.adj_getVert_one_of_isInducedPath_length_three`, `SimpleGraph.IsChordal.adj_getVert_two_of_isInducedPath_length_three`, `SimpleGraph.IsChordal.bridge_length_three_of_isInducedPath`
- `SimpleGraph.IsChordal.exists_isInducedPath_between_isSimplicial_of_not_isSimplicial`, `SimpleGraph.IsChordal.exists_isInducedPath_between_isSimplicial`

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Dirac 1961](https://doi.org/10.1007/bf02992776), *On rigid circuit graphs*; [Farber & Jamison 1986](https://doi.org/10.1137/0607049), *Convexity in Graphs and Hypergraphs*


### Complexity of Monophonic Hull Computation and Half-Space Separation

`PaperLib.Combinatorics.GraphConvexity.Complexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphConvexity/Complexity.lean) · 36 public theorems · 20 definitions · 1,153 lines

Flags: 1 formalization caveat

This module develops deterministic polynomial-time hull algorithms and $\mathrm{NP}$ half-space separation theory for monophonic graph convexity and encoded finite convexity spaces under standard Lean axioms:

1. **Generic $\mathrm{NP}$ half-space separation (`Computability.inNP_of_polyTimeHullConvexity`)**: for any finite-alphabet encoded convexity family whose convex hull membership is decidable in polynomial time, half-space separability of two encoded subsets belongs to `Computability.InNP`.
2. **Polynomial-time monophonic hull and graph separation (`SimpleGraph`)**:
- Canonical carriers `SimpleGraph.FinGraphSubset` and `SimpleGraph.FinGraphSepInstance` with injective encodings `SimpleGraph.encodeFinGraphSubset` and `SimpleGraph.encodeFinGraphSep`.
- Deterministic polynomial-time monophonic hull `SimpleGraph.monophonicHullList` and `SimpleGraph.monophonicHullFinGraph` built purely from `ArrayMachine` primitives via minimal-length external BFS paths (`SimpleGraph.reachList`, `SimpleGraph.hitsV`, `SimpleGraph.firstHit`, `SimpleGraph.hullStep`), proved exact via `SimpleGraph.Walk.isInducedPath_of_length_eq_dist` and the Dourado–Protti–Szwarcfiter clique-frontier theorem (`SimpleGraph.isMonophonicConvex_iff_forall_component_isClique_innerFrontier`).
- Membership of monophonic convexity recognition in `InP` (`SimpleGraph.inP_isMonophonicConvexFinGraphLanguage`) and monophonic half-space separability in `InNP` (`SimpleGraph.inNP_monophonicHalfSpaceSeparableLanguage`), with positive (`pathGraph 3`) and negative ($K_2 + \overline{K_3}$) witnesses.

**Main declarations**

- `Computability.inNP_of_polyTimeHullConvexity`
- `SimpleGraph.FinGraphSubset`, `SimpleGraph.encodeFinGraphSubset`, `SimpleGraph.FinGraphSepInstance`, `SimpleGraph.encodeFinGraphSep`
- `SimpleGraph.reachList`, `SimpleGraph.hitsV`, `SimpleGraph.firstHit`, `SimpleGraph.hullStep`, `SimpleGraph.monophonicHullList`, `SimpleGraph.monophonicHullFinGraph`, `SimpleGraph.computableInPolyTime_monophonicHullList`, `SimpleGraph.computableInPolyTime_monophonicHullFinGraph`
- `SimpleGraph.isMonophonicConvexFinGraphLanguage`, `SimpleGraph.inP_isMonophonicConvexFinGraphLanguage`, `SimpleGraph.monophonicHalfSpaceSeparableLanguage`, `SimpleGraph.inNP_monophonicHalfSpaceSeparableLanguage`, `SimpleGraph.pathGraphThreeSepWitness`, `SimpleGraph.k2JoinIndepThreeGraph`, `SimpleGraph.k2JoinIndepThreeSepWitness`

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Dourado, Protti & Szwarcfiter 2009](https://doi.org/10.1016/j.dam.2009.11.016), *Complexity results related to monophonic convexity*; [Duchet 1988](https://doi.org/10.1016/0095-8956(88)90039-1), *Convex sets in graphs, II. Minimal path convexity*; [Farber & Jamison 1986](https://doi.org/10.1137/0607049), *Convexity in Graphs and Hypergraphs*


### Geodesic Hulls, Local Convexity, Halfspaces, and Shadows

`PaperLib.Combinatorics.GraphConvexity.Geodesic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphConvexity/Geodesic.lean) · 137 public theorems · 11 definitions · 1,051 lines

This module develops geodesic convexity spaces, geodesic convex hulls, local geodesic convexity (2-convexity), geodesic halfspaces, osculating sets, Chepoi's shadow operator, and iterated shadow closure on `SimpleGraph V` carriers, reusing `PaperLib.SimpleGraph.IsConvexSet`, `PaperLib.SimpleGraph.geodesicInterval`, and `Set.IsConvexityFamily` / `Set.convexityHull`.

**Main declarations**

- **Geodesic convexity & hulls**: `SimpleGraph.isConvexSet_iff_geodesicInterval_subset`, `SimpleGraph.IsClique.isConvexSet`, `SimpleGraph.geodesicConvexity`, `SimpleGraph.isConvexityFamily_geodesicConvexity`, `SimpleGraph.geodesicHull`, `SimpleGraph.Iso.image_geodesicHull`, `SimpleGraph.geodesicConvexityClosureOperator`.
- **Local geodesic convexity**: `SimpleGraph.IsLocallyGeodesicConvex`, `SimpleGraph.isLocallyGeodesicConvex_iff_dist`, `SimpleGraph.isLocallyGeodesicConvex_iff_commonNeighbors`, `SimpleGraph.IsConvexSet.isLocallyGeodesicConvex`, `SimpleGraph.IsLocallyGeodesicConvex.inter`, `SimpleGraph.Iso.isLocallyGeodesicConvex_image_iff`.
- **Halfspaces, osculation & shadows**: `SimpleGraph.IsGeodesicHalfspace`, `SimpleGraph.HalfspaceSeparates`, `SimpleGraph.IsGeodesicHalfspace.separates_iff_geodesicHull`, `SimpleGraph.IsOsculating`, `SimpleGraph.geodesicShadow`, `SimpleGraph.IsShadowClosed`, `SimpleGraph.IsGeodesicHalfspace.separates_geodesicShadow_iff`.
- **Iterated shadow closure**: `SimpleGraph.geodesicShadowStep`, `SimpleGraph.geodesicShadowStep_iterate_stabilizes`, `SimpleGraph.geodesicShadowClosure`, `SimpleGraph.IsGeodesicHalfspace.separates_geodesicShadowClosure_iff`, `SimpleGraph.not_exists_halfspace_separates_of_not_disjoint_geodesicShadowClosure`.
- **Concrete witnesses**: halfspaces, osculation, shadow closure, local-vs-global convexity, and non-separability on `pathGraph 3`, `pathGraph 4`, `cycleGraph 4`, and `diamondGraph`.

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Farber & Jamison 1986](https://doi.org/10.1137/0607049), *Convexity in Graphs and Hypergraphs*; [Duchet 1988](https://doi.org/10.1016/0095-8956(88)90039-1), *Convex sets in graphs, II. Minimal path convexity*


### Monophonic Convexity, Simplicial Extreme Points, and the Farber–Jamison Theorem

`PaperLib.Combinatorics.GraphConvexity.Monophonic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphConvexity/Monophonic.lean) · 76 public theorems · 8 definitions · 925 lines

This module develops monophonic (induced-path) convexity on canonical `SimpleGraph V` carriers following Jamison (1982), Farber–Jamison (1986), Duchet (1988), and Pelayo (2013), connecting induced-path intervals in `PaperLib.Combinatorics.GraphConvexity.ChordalPaths` and abstract convexity spaces in `PaperLib.Combinatorics.GraphConvexity.Basic` to chordal graph structure:

1. **Monophonic intervals, one-step closure, convexity space, hulls, and extreme points (`def:gc_monophonic_convexity`, `prop:gc_monophonic_basic`)**:
- Monophonic interval `SimpleGraph.monophonicInterval G u v` of vertices lying on induced paths between `u` and `v`, with diagonal, symmetry, edge, reachability, and non-reachability laws.
- One-step monophonic interval operator `SimpleGraph.monophonicStep G W`, monophonically convex sets `SimpleGraph.IsMonophonicConvex G S`, and the convexity family `SimpleGraph.monophonicConvexity G`, forming an abstract convexity space on arbitrary (possibly infinite) vertex types (`SimpleGraph.isConvexityFamily_monophonicConvexity`).
- Monophonic convex hull `SimpleGraph.monophonicHull G W`, extreme-point operator `SimpleGraph.monophonicExt G S`, simplicial characterization of extreme points on monophonically convex sets (`SimpleGraph.IsMonophonicConvex.mem_monophonicExt_iff_isSimplicial`), specialization to `Set.univ` (`SimpleGraph.mem_monophonicExt_univ_iff_isSimplicial`), induced simpliciality of hull extreme points (`SimpleGraph.mem_monophonicExt_monophonicHull_isSimplicial`), and monophonic convex geometries (`SimpleGraph.IsMonophonicConvexGeometry`).
2. **Farber–Jamison monophonic convexity theorem (`thm:gc_farber_jamison_monophonic`)**:
- Unconditional chordality of monophonic convex geometries on arbitrary vertex types (`SimpleGraph.IsMonophonicConvexGeometry.isChordal`), via unconditional hull–extreme inclusion applied to induced cycle embeddings.
- Single-step extreme-point generation `G.monophonicStep (G.monophonicExt S) = S` on finite chordal graphs (`SimpleGraph.IsChordal.monophonicStep_monophonicExt_eq`), full equivalence between finite monophonic convex geometries and chordal graphs (`SimpleGraph.isMonophonicConvexGeometry_iff_isChordal`), and the anti-exchange equivalence (`SimpleGraph.hasAntiExchange_monophonicConvexity_iff_isChordal`).
3. **Benchmark graph witnesses (`prop:gc_monophonic_witnesses`)**:
- Four-cycle `cycleGraph 4` (reusing `SimpleGraph.not_isChordal_cycleGraph_four` from `PaperLib.Combinatorics.SimpleGraph.Chordal.Perfection`): empty extreme-point set on `Set.univ`, failure of `IsMonophonicConvexGeometry`, and explicit violation of anti-exchange on the convex edge `{0, 1}` with vertices `2` and `3`.
- Diamond graph `SimpleGraph.diamondGraph` (reusing `SimpleGraph.diamondGraph` and `SimpleGraph.isChordal_diamondGraph` from `PaperLib.Combinatorics.SimpleGraph.Chordal.Perfection`): monophonic convex geometry with `monophonicExt Set.univ = {0, 3}` and `monophonicStep {0, 3} = Set.univ`.
- Five-vertex gem graph `SimpleGraph.fiveVertexGem` (`P₄` with universal apex `4`): chordal and monophonic convex geometry with `monophonicExt Set.univ = {0, 3}`, `monophonicStep {0, 3} = Set.univ`, `dist 0 3 = 2`, and geodesic closure of `{0, 3, 4}` strictly inside `Set.univ` (`SimpleGraph.geodesic_closed_fiveVertexGem_zero_three_four`).

**Main declarations**

- `SimpleGraph.monophonicInterval`, `SimpleGraph.monophonicStep`, `SimpleGraph.IsMonophonicConvex`, `SimpleGraph.monophonicConvexity`, `SimpleGraph.isConvexityFamily_monophonicConvexity`
- `SimpleGraph.monophonicHull`, `SimpleGraph.monophonicExt`, `SimpleGraph.IsMonophonicConvex.mem_monophonicExt_iff_isSimplicial`, `SimpleGraph.mem_monophonicExt_univ_iff_isSimplicial`, `SimpleGraph.mem_monophonicExt_monophonicHull_isSimplicial`, `SimpleGraph.IsMonophonicConvexGeometry`
- `SimpleGraph.IsMonophonicConvexGeometry.isChordal`, `SimpleGraph.IsChordal.monophonicStep_monophonicExt_eq`, `SimpleGraph.IsChordal.isMonophonicConvexGeometry`, `SimpleGraph.isMonophonicConvexGeometry_iff_isChordal`, `SimpleGraph.hasAntiExchange_monophonicConvexity_iff_isChordal`
- `SimpleGraph.monophonicExt_cycleGraph_four_univ`, `SimpleGraph.not_isMonophonicConvexGeometry_cycleGraph_four`, `SimpleGraph.not_hasAntiExchange_monophonicConvexity_cycleGraph_four`, `SimpleGraph.isMonophonicConvexGeometry_diamondGraph`, `SimpleGraph.monophonicExt_diamondGraph_univ`, `SimpleGraph.monophonicStep_diamondGraph_zero_three`, `SimpleGraph.fiveVertexGem`, `SimpleGraph.isChordal_fiveVertexGem`, `SimpleGraph.isMonophonicConvexGeometry_fiveVertexGem`, `SimpleGraph.monophonicExt_fiveVertexGem_univ`, `SimpleGraph.monophonicStep_fiveVertexGem_zero_three`, `SimpleGraph.dist_fiveVertexGem_zero_three`, `SimpleGraph.geodesic_closed_fiveVertexGem_zero_three_four`

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Farber & Jamison 1986](https://doi.org/10.1137/0607049), *Convexity in Graphs and Hypergraphs*; [Duchet 1988](https://doi.org/10.1016/0095-8956(88)90039-1), *Convex sets in graphs, II. Minimal path convexity*; [Dirac 1961](https://doi.org/10.1007/bf02992776), *On rigid circuit graphs*


### Monophonic Convexity Number, Monophonic Number, and Monophonic Hull Number

`PaperLib.Combinatorics.GraphConvexity.MonophonicParameters` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphConvexity/MonophonicParameters.lean) · 44 public theorems · 6 definitions · 851 lines

Flags: 3 formalization caveats

This module develops the three foundational cardinality invariants associated with monophonic (induced-path) convexity on canonical `SimpleGraph V` carriers following Jamison (1982), Duchet (1988), Dourado, Protti, and Szwarcfiter (2010), and Pelayo (2013), building on `PaperLib.Combinatorics.GraphConvexity.Monophonic` and `PaperLib.Combinatorics.SimpleGraph.ComplementaryPrism`:

1. **Proper monophonically convex sets, monophonic sets, and monophonic hull sets (`def:mp_monophonic_parameters`)**: `SimpleGraph.IsProperMonophonicConvex`, `SimpleGraph.IsMonophonicSet`, `SimpleGraph.IsMonophonicHullSet`, definitional and `@[simp, grind =]` characterizations, empty/universal/simplicial-deletion witnesses, and the `ℕ`-valued invariants `SimpleGraph.monophonicConvexityNum`, `SimpleGraph.monophonicNum`, and `SimpleGraph.monophonicHullNum`.
2. **Attainment, isomorphism invariance, and clique/independence bounds (`prop:mp_basic_bounds`)**: finite attainment and extremal inequalities, graph-isomorphism invariance (`SimpleGraph.Iso.monophonicConvexityNum_eq`, `SimpleGraph.Iso.monophonicNum_eq`, `SimpleGraph.Iso.monophonicHullNum_eq`), the clique lower bound `SimpleGraph.cliqueNum_le_monophonicConvexityNum` (`G ≠ ⊤`), complementary-prism lower bounds `SimpleGraph.cliqueNum_le_monophonicConvexityNum_complementaryPrism` and `SimpleGraph.indepNum_le_monophonicConvexityNum_complementaryPrism`, the `P₃`-free independence lower bound `SimpleGraph.indepNum_le_monophonicConvexityNum_of_forall_not_adj_or_adj` (`G ≠ ⊥`), and the six-cycle sharpness witness `SimpleGraph.monophonicConvexityNum_lt_indepNum_cycleGraph_six` (`c_m(C₆) = 2 < 3 = α(C₆)`).
3. **Dourado–Protti–Szwarcfiter simplicial and hull bounds (`thm:mp_dourado_simplicial_and_hull_bounds`)**: `SimpleGraph.IsSimplicial.monophonicConvexityNum_eq`, `SimpleGraph.IsMonophonicHullSet.mem_of_isSimplicial`, `SimpleGraph.IsMonophonicSet.mem_of_isSimplicial`, `SimpleGraph.monophonicHullNum_le_monophonicNum`, `SimpleGraph.monophonicHullNum_le_monophonicConvexityNum_add_one`, `SimpleGraph.two_le_monophonicHullNum`, `SimpleGraph.two_le_monophonicNum`, and exact evaluations on `diamondGraph` and `cycleGraph 4`.

**Main declarations**

- `SimpleGraph.IsProperMonophonicConvex`, `SimpleGraph.IsMonophonicSet`, `SimpleGraph.IsMonophonicHullSet`, `SimpleGraph.IsMonophonicSet.isMonophonicHullSet`, `SimpleGraph.isMonophonicSet_univ`, `SimpleGraph.isMonophonicHullSet_univ`, `SimpleGraph.isProperMonophonicConvex_empty`, `SimpleGraph.IsProperMonophonicConvex.of_isSimplicial`
- `SimpleGraph.monophonicConvexityNum`, `SimpleGraph.monophonicNum`, `SimpleGraph.monophonicHullNum`
- `SimpleGraph.IsProperMonophonicConvex.card_le_monophonicConvexityNum`, `SimpleGraph.exists_finset_isProperMonophonicConvex_card_eq`, `SimpleGraph.monophonicConvexityNum_le_natCard_sub_one`, `SimpleGraph.IsMonophonicSet.monophonicNum_le_card`, `SimpleGraph.exists_finset_isMonophonicSet_card_eq`, `SimpleGraph.IsMonophonicHullSet.monophonicHullNum_le_card`, `SimpleGraph.exists_finset_isMonophonicHullSet_card_eq`
- `SimpleGraph.Iso.monophonicConvexityNum_eq`, `SimpleGraph.Iso.monophonicNum_eq`, `SimpleGraph.Iso.monophonicHullNum_eq`, `SimpleGraph.cliqueNum_le_monophonicConvexityNum`, `SimpleGraph.cliqueNum_le_monophonicConvexityNum_complementaryPrism`, `SimpleGraph.indepNum_le_monophonicConvexityNum_complementaryPrism`, `SimpleGraph.IsIndepSet.isMonophonicConvex_of_forall_not_adj_or_adj`, `SimpleGraph.indepNum_le_monophonicConvexityNum_of_forall_not_adj_or_adj`, `SimpleGraph.monophonicConvexityNum_cycleGraph_six`, `SimpleGraph.monophonicConvexityNum_lt_indepNum_cycleGraph_six`
- `SimpleGraph.IsSimplicial.monophonicConvexityNum_eq`, `SimpleGraph.IsMonophonicHullSet.mem_of_isSimplicial`, `SimpleGraph.IsMonophonicSet.mem_of_isSimplicial`, `SimpleGraph.monophonicHullNum_le_monophonicNum`, `SimpleGraph.monophonicHullNum_le_monophonicConvexityNum_add_one`, `SimpleGraph.two_le_monophonicHullNum`, `SimpleGraph.two_le_monophonicNum`, `SimpleGraph.monophonicConvexityNum_diamondGraph`, `SimpleGraph.monophonicNum_diamondGraph`, `SimpleGraph.monophonicHullNum_diamondGraph`, `SimpleGraph.monophonicConvexityNum_cycleGraph_four`, `SimpleGraph.monophonicNum_cycleGraph_four`, `SimpleGraph.monophonicHullNum_cycleGraph_four`

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Dourado, Protti & Szwarcfiter 2009](https://doi.org/10.1016/j.dam.2009.11.016), *Complexity results related to monophonic convexity*; [Duchet 1988](https://doi.org/10.1016/0095-8956(88)90039-1), *Convex sets in graphs, II. Minimal path convexity*; [Farber & Jamison 1986](https://doi.org/10.1137/0607049), *Convexity in Graphs and Hypergraphs*


### Monophonic Structure: Iterative Hulls, Clique Separators, Frontiers, and Duchet's Theorem

`PaperLib.Combinatorics.GraphConvexity.MonophonicStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphConvexity/MonophonicStructure.lean) · 30 public theorems · 0 definitions · 1,434 lines

This module develops structural theorems for monophonic (induced-path) convexity on canonical `SimpleGraph` carriers:

1. **Iterative monophonic hull and induced-subgraph transport**: `SimpleGraph.monophonicHull_eq_iUnion_iterate_monophonicStep`, `SimpleGraph.mem_monophonicHull_iff_exists_iterate`, induced-subgraph hull equivalence for monophonically convex sets (`SimpleGraph.IsMonophonicConvex.monophonicHull_induce_eq`), and finite-subgraph realization (`SimpleGraph.exists_finset_mem_monophonicHull_induce`).
2. **Connectedness of convex sets and Gonzalez et al. separator convexity**: `SimpleGraph.IsMonophonicConvex.connected_induce` (in a connected graph, every nonempty monophonically convex set induces a connected subgraph) and `SimpleGraph.IsClique.isMonophonicConvex_union_of_isAntiCompleteBetween` (for any clique `K` and union of components `X` of `G - K`, `X ∪ K` is monophonically convex).
3. **Dourado–Protti–Szwarcfiter clique-frontier characterization**: `SimpleGraph.isMonophonicConvex_iff_forall_component_isClique_innerFrontier` (a set `C` is monophonically convex iff for every connected component `S` of `G - C`, the inner frontier `G.innerFrontier C S` is a clique).
4. **Duchet's Carathéodory theorem**: `SimpleGraph.hasCaratheodoryBound_monophonicConvexity_two` (on arbitrary, possibly infinite or disconnected graphs, `G.monophonicConvexity` has Carathéodory bound `2`) and `SimpleGraph.Connected.caratheodoryNumber_monophonicConvexity` (on any connected graph `G`, the Carathéodory number of `G.monophonicConvexity` is `1` if `G` is a clique and `2` otherwise).

**Main declarations**

- `SimpleGraph.monophonicHull_eq_iUnion_iterate_monophonicStep`
- `SimpleGraph.IsMonophonicConvex.monophonicHull_induce_eq`
- `SimpleGraph.IsMonophonicConvex.connected_induce`
- `SimpleGraph.IsClique.isMonophonicConvex_union_of_isAntiCompleteBetween`
- `SimpleGraph.IsMonophonicConvex.isClique_innerFrontier_of_connected`
- `SimpleGraph.isMonophonicConvex_iff_forall_component_isClique_innerFrontier`
- `SimpleGraph.isMonophonicConvex_compl_of_isClique_innerFrontier`
- `SimpleGraph.Adj.isMonophonicConvex_monophonicHull_pair_union`
- `SimpleGraph.monophonicHull_insert_of_isClique`
- `SimpleGraph.mem_monophonicHull_triple_iff`
- `SimpleGraph.hasCaratheodoryBound_monophonicConvexity_two`
- `SimpleGraph.Connected.isCaratheodoryNumber_monophonicConvexity`
- `SimpleGraph.Connected.caratheodoryNumber_monophonicConvexity`
- `SimpleGraph.Connected.caratheodoryNumber_monophonicConvexity_of_isClique`
- `SimpleGraph.Connected.caratheodoryNumber_monophonicConvexity_of_not_isClique`

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Duchet 1988](https://doi.org/10.1016/0095-8956(88)90039-1), *Convex sets in graphs, II. Minimal path convexity*; [Farber & Jamison 1986](https://doi.org/10.1137/0607049), *Convexity in Graphs and Hypergraphs*


### Half-Space Separation, Convexity Shadows, Carathéodory Bounds, and Graph Frontiers

`PaperLib.Combinatorics.GraphConvexity.Separation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphConvexity/Separation.lean) · 52 public theorems · 10 definitions · 436 lines

Flags: 1 formalization caveat

This module extends `PaperLib.Combinatorics.GraphConvexity` with half-space separation, Chepoi's convexity shadow operator, Carathéodory bounds and numbers on abstract convexity spaces, inner graph frontiers (`SimpleGraph.innerFrontier`), and their specializations to monophonic graph convexity:

1. **Half-spaces and separation**: `Set.IsHalfSpace C H` (`H ∈ C ∧ Hᶜ ∈ C`), `Set.AreHalfSpaceSeparable C A B` (`∃ H, Set.IsHalfSpace C H ∧ A ⊆ H ∧ B ⊆ Hᶜ`), symmetry, antitonicity, disjointness, and invariance under `Set.convexityHull`.
2. **Convexity shadows**: `Set.convexityShadow C A B`, defined as `{v | (Set.convexityHull C (insert v B) ∩ A).Nonempty}`, containment `A ⊆ Set.convexityShadow C A B`, overlap collapse (`(A ∩ B).Nonempty → Set.convexityShadow C A B = Set.univ`), and separation preservation (`Set.convexityShadow_subset_of_halfSpace`, `Set.areHalfSpaceSeparable_convexityShadow_left_iff`).
3. **Carathéodory bounds and number**: `Set.HasCaratheodoryBound C d`, `Set.IsCaratheodoryNumber C d`, `Set.caratheodoryNumber C`, defined as `sInf {d | Set.HasCaratheodoryBound C d}`, monotonicity, `Finset` characterization, and attainment lemmas.
4. **Inner frontiers and monophonic separation**: `SimpleGraph.innerFrontier G A B`, defined as `A ∩ G.setClosedNeighborSet B`, disjointness simplification `A ∩ G.externalNeighborSet B`, complement identity `G.innerFrontier Aᶜ A = G.externalNeighborSet A`, `SimpleGraph.IsMonophonicHalfSpace`, `SimpleGraph.AreMonophonicHalfSpaceSeparable`, and `SimpleGraph.monophonicShadow`.

**Main declarations**

- `Set.IsHalfSpace`, `Set.AreHalfSpaceSeparable`, `Set.areHalfSpaceSeparable_convexityHull_iff`
- `Set.convexityShadow`, `Set.subset_convexityShadow`, `Set.convexityShadow_eq_univ_of_inter_nonempty`, `Set.convexityShadow_subset_of_halfSpace`, `Set.areHalfSpaceSeparable_convexityShadow_left_iff`
- `Set.HasCaratheodoryBound`, `Set.IsCaratheodoryNumber`, `Set.caratheodoryNumber`
- `SimpleGraph.innerFrontier`, `SimpleGraph.innerFrontier_eq_inter_externalNeighborSet`, `SimpleGraph.innerFrontier_compl_self`
- `SimpleGraph.IsMonophonicHalfSpace`, `SimpleGraph.AreMonophonicHalfSpaceSeparable`, `SimpleGraph.monophonicShadow`, `SimpleGraph.areMonophonicHalfSpaceSeparable_monophonicHull_iff`

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Farber & Jamison 1986](https://doi.org/10.1137/0607049), *Convexity in Graphs and Hypergraphs*; [Duchet 1988](https://doi.org/10.1016/0095-8956(88)90039-1), *Convex sets in graphs, II. Minimal path convexity*


### Tree Edge Convexity, Deleted-Edge Components, and Extreme-Edge Characterization

`PaperLib.Combinatorics.GraphConvexity.TreeEdge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphConvexity/TreeEdge.lean) · 49 public theorems · 10 definitions · 659 lines

This module develops the edge convexity of a graph `T : SimpleGraph V` on `↥T.edgeSet`, connecting trees to `Set.IsAccessibleConvexGeometry`, `Set.IsConvexGeometryFamily`, `Set.HasAntiExchange`, and `Set.hullExt` from `PaperLib.Combinatorics.GraphConvexity.Accessibility`.

**Public declarations** (extracted from source; the module docstring lists none)

`edgeIncVerts`, `edgeIncVerts_def`, `mem_edgeIncVerts_iff`, `edgeIncVerts_empty`, `edgeIncVerts_mono`, `edgeInducedGraph`, `edgeInducedGraph_def`, `edgeInducedGraph_adj`, `treeEdgeConvexity`, `treeEdgeConvexity_def`, `mem_treeEdgeConvexity_iff`, `empty_mem_treeEdgeConvexity`, `singleton_mem_treeEdgeConvexity`, `Connected.univ_mem_treeEdgeConvexity`, `IsTree.edges_subset_of_mem_treeEdgeConvexity`, `IsTree.inter_mem_treeEdgeConvexity`, `IsTree.sInter_mem_treeEdgeConvexity`, `sUnion_chain_mem_treeEdgeConvexity`, `IsTree.exists_insert_mem_treeEdgeConvexity`, `IsTree.isConvexityFamily_treeEdgeConvexity`, `IsTree.isAccessibleConvexGeometry_treeEdgeConvexity`, `IsTree.isConvexGeometryFamily_treeEdgeConvexity`, `IsTree.hasAntiExchange_treeEdgeConvexity`, `treeEdgeComponent`, `treeEdgeComponent_def`, `mem_treeEdgeComponent_iff`, `notMem_treeEdgeComponent_self`, `treeDeletedEdgesComponents`, `treeDeletedEdgesComponents_def`, `mem_treeDeletedEdgesComponents_iff`, `disjoint_of_mem_treeDeletedEdgesComponents`, `pairwise_disjoint_treeDeletedEdgesComponents`, `sUnion_treeDeletedEdgesComponents`, `mem_treeEdgeConvexity_of_mem_treeDeletedEdgesComponents`, `existsUnique_mem_treeDeletedEdgesComponents_of_notMem`, `subset_mem_treeDeletedEdgesComponents_of_mem_treeEdgeConvexity`, `mem_treeDeletedEdgesComponents_singleton_iff`, `existsUnique_treeEdgeComponent_of_ne`, `treeEdgeComponent_mem_treeEdgeConvexity`, `subset_treeEdgeComponent_of_mem_treeEdgeConvexity` …

**Sources**: [Korte, Lovász & Schrader 1991](https://doi.org/10.1007/978-3-642-58191-5), *Greedoids*; [Edelman & Jamison 1985](https://doi.org/10.1007/bf00149365), *The theory of convex geometries*; [Ahrens, Gordon & McMahon 1999](https://doi.org/10.1007/pl00009469), *Convexity and the Beta Invariant*


### Tree Vertex Convexity, Deleted-Vertex Components, and Hull Extreme Points

`PaperLib.Combinatorics.GraphConvexity.TreeVertex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphConvexity/TreeVertex.lean) · 53 public theorems · 4 definitions · 705 lines

This module develops *vertex convexity* (connected-induced-subgraph convexity) on `SimpleGraph V` and proves its convex-geometry properties on trees (`SimpleGraph.IsTree`), connecting `Mathlib.Combinatorics.SimpleGraph.Acyclic` with `PaperLib.Combinatorics.GraphConvexity.Accessibility`:

1. **Tree vertex convexity**: `SimpleGraph.treeVertexConvexity`, membership characterization, subsingleton/empty/singleton/ `Set.univ` membership, chain unions, unique-path convexity, nonempty intersections, single-step accessibility, `Set.IsConvexityFamily` and `Set.IsAccessibleConvexGeometry` on trees, and `Set.IsConvexGeometryFamily` and `Set.HasAntiExchange` on finite trees.
2. **Deleted-vertex components**: `SimpleGraph.treeVertexComponent`, convexity and pairwise disjointness of deleted-vertex components `Subtype.val '' c.supp` in `G.induce ({w}ᶜ : Set V)`, component containment for convex sets avoiding `w`, and `IsTree.deleteVertexComponentEquivNeighbor`.
3. **Hull extreme points**: component, pairwise, and neighbor characterizations of `Set.hullExt T.treeVertexConvexity W`, leaf membership, coincidence with `Set.convexityExt`, finite Minkowski–Krein–Milman reconstruction, and `IsTree.hullExt_treeVertexConvexity_nontrivial`.
4. **Concrete example on `pathGraph 4`**: verification on `pathGraph 4` of convex-geometry axioms, `hullExt Set.univ = {0, 3}`, `convexityHull {0, 3} = Set.univ`, and `hullExt {0, 2, 3} = {0, 3}`.

**Public declarations** (extracted from source; the module docstring lists none)

`treeVertexConvexity`, `treeVertexConvexity_def`, `mem_treeVertexConvexity_iff`, `subsingleton_mem_treeVertexConvexity`, `empty_mem_treeVertexConvexity`, `singleton_mem_treeVertexConvexity`, `Connected.univ_mem_treeVertexConvexity`, `sUnion_chain_mem_treeVertexConvexity`, `IsAcyclic.support_subset_of_mem_treeVertexConvexity`, `IsTree.support_subset_of_mem_treeVertexConvexity`, `IsTree.mem_treeVertexConvexity_iff_path_support`, `IsAcyclic.sInter_nonempty_mem_treeVertexConvexity`, `IsTree.inter_mem_treeVertexConvexity`, `Connected.exists_insert_mem_treeVertexConvexity`, `IsTree.exists_insert_mem_treeVertexConvexity`, `IsTree.isConvexityFamily_treeVertexConvexity`, `IsTree.isAccessibleConvexGeometry_treeVertexConvexity`, `IsTree.isConvexGeometryFamily_treeVertexConvexity`, `IsTree.hasAntiExchange_treeVertexConvexity`, `treeVertexComponent`, `treeVertexComponent_def`, `mem_treeVertexComponent_iff`, `treeVertexComponent_self`, `treeVertexComponent_comm`, `image_val_supp_eq_treeVertexComponent`, `image_val_supp_mem_treeVertexConvexity`, `treeVertexComponent_mem_treeVertexConvexity`, `notMem_image_val_supp`, `pairwise_disjoint_image_val_supp`, `eq_empty_or_subset_image_val_supp_of_notMem`, `IsTree.deleteVertexComponentEquivNeighbor`, `IsTree.deleteVertexComponentEquivNeighbor_apply`, `IsTree.mem_image_val_supp_deleteVertexComponentEquivNeighbor_symm`, `IsTree.image_val_supp_eq_treeVertexComponent_symm`, `IsTree.deleteVertexComponentEquivNeighbor_symm_eq_iff`, `mem_hullExt_treeVertexConvexity_iff`, `mem_hullExt_treeVertexConvexity_iff_pairwise`, `mem_hullExt_treeVertexConvexity_iff_forall_mem_treeVertexComponent`, `IsTree.mem_hullExt_treeVertexConvexity_iff_exists_adj`, `IsTree.mem_hullExt_treeVertexConvexity_iff_existsUnique_adj` …

**Sources**: [Korte, Lovász & Schrader 1991](https://doi.org/10.1007/978-3-642-58191-5), *Greedoids*; [Edelman & Jamison 1985](https://doi.org/10.1007/bf00149365), *The theory of convex geometries*; [Farber & Jamison 1986](https://doi.org/10.1137/0607049), *Convexity in Graphs and Hypergraphs*


