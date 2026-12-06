# Digraph — Subdigraph – ZeroOneAdjacency

Area `PaperLib.Combinatorics.Digraph` of DeepMind's PaperLib: 325 modules, 16,944 public theorems, 3,313 definitions. This file is part 6 of 6 (47 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Subdigraph` | 48 | Subdigraph Pushforwards, Copy–Subgraph Correspondence, and Copy-Count Formulas |
| `SubdigraphCount` | 67 | Subdigraph Counts, Orbit–Stabilizer Identity, Converse Invariance, and Max-Degree Two |
| `Subdivision` | 62 | Directed Subdivisions, Congruence Subdivisions, and Orientation Bridges |
| `Subgraph` | 146 | Subgraphs of a Directed Graph |
| `SubgraphLattice` | 44 | Complete Lattice Structure and Isomorphism Transport for Subdigraphs |
| `SubsetTreeMinima` | 59 | Outgoing Restrictions, Subset-Tree Minima, and Rooted vs. Exiting Tree Families |
| `Substitution` | 64 | Generalized Digraph Substitution, Synchronous Neighbors, and Modules |
| `SwitchGraph` | 60 | Functional Digraphs, Switch Graphs, and Switching Flows |
| `Switching` | 40 | Joint Connectivity of Switching Digraph Sequences |
| `SymmetricConnectivity` | 23 | Symmetric Digraph Connectivity, $2$-Cycle Independence, and Rearrangement Bounds |
| `SzegedyWalk` | 35 | Direct Products of Digraphs, Coined Quantum Walks, and Szegedy's Walk |
| `TensorProduct` | 99 | Tensor Products and Indexed Walks of Directed Graphs |
| `TillsonHamiltonian` | 2 | Tillson's Hamiltonian Decomposition Theorem and the Six-Vertex Obstruction |
| `TimeExpanded` | 37 | Time-Expanded Digraphs and Temporal Walk Lifting |
| `Token` | 40 | Token Digraphs, Dualities, Johnson Bridges, and Strong Connectivity |
| `Tournament` | 52 | Tournaments: Transitivity, Kings, Hamiltonian Paths and Cycles, and Landau's Score Criterion |
| `TournamentColoring` | 104 | Cyclic Triangles, Complete Pairs, Tournament Chromatic Number, and Backedge Graphs |
| `TournamentConnectivity` | 19 | Tournament Connectivity, Multi-Vertex Extension, Avoiding Menger Packings, and Dominating Subsets |
| `TournamentDomination` | 35 | Tournament Domination, Fisher–Ryan Weights, Paradoxical Scaling, and Chromatic Continuity |
| `TournamentInversion` | 74 | Disjoint Joins, Subset Inversions, and the Inversion Number of Tournaments |
| `TournamentPath` | 14 | Tournament Degree Extrema, Strong-Component Linear Order, and Path-Reversal Symmetry |
| `TournamentRegularity` | 58 | Tournament Irregularity, Semidegree Extremality, and Moon's Embedding Theorem |
| `TournamentSemidegree` | 59 | Minimum-Semidegree Thresholds, Directed Cuts, and Rotational Tournaments |
| `TransferGenericRank` | 7 | Van der Woude's Transfer-Matrix Generic Rank Theorem on Digraphs |
| `TransferMatrixRank` | 34 | Digraph Transfer-Matrix Support, Vertex-Disjoint Path Capacity, and Upper Bound |
| `TransitiveReduction` | 59 | Transitive Reductions of Partial Orders and Directed Graphs |
| `TransitivityModulator` | 65 | Transitivity Modulators, Arc Modifications, and Bidirectional Cliques in Digraphs |
| `TriangleSupersaturation` | 42 | Cyclic Triangle Counting, Moon's Formula, and Fox–Sudakov Triangle Supersaturation |
| `Twin` | 62 | Neighborhood Equivalence and Twin-Free Digraphs |
| `TwoDipathColoring` | 94 | 2-Dipath Colorings, Directed Squares, and Weak-Component Locality |
| `Unilateral` | 51 | Unilateral Connectivity, Directed Walk Counting, and Adjacency-Matrix Criteria |
| `UpsetTournament` | 15 | Upset Tournaments and Moon's Strong Subtournament Deletion Lemma |
| `VertexPush` | 36 | Vertex Pushing and Vertex-Transitive Push Invariance on Digraphs |
| `WalkCounting` | 28 | Counting Directed Walks of Prescribed Length and Adjacency Matrix Powers |
| `WalkPairExtremal` | 56 | Walk-Pair-Free Digraphs and Extremal Blow-Up Families |
| `WeaklyQuasiTransitive/Chordal` | 17 | Chordality of Weakly Quasi-Transitive and Extended Semicomplete Digraphs |
| `WeaklyQuasiTransitive/Decomposition` | 16 | Modular Decomposition and Generative Characterization of Weakly Quasi-Transitive Digraphs |
| `WeaklyQuasiTransitive/Defs` | 42 | Weakly Quasi-Transitive and Extended Semicomplete Digraphs: Definitions and Basic Algebra |
| `WeaklySymmetric` | 42 | Weakly Symmetric Digraphs, Component Collapse, and Cut Partitions |
| `WeightedInForest` | 41 | Weighted Digraphs, Minimal k-Component Entering Forests, and Arc-Replacement Optimality |
| `WeightedLaplacian` | 92 | Weighted Digraphs, Out-Laplacians, Weight Balance, and Dirichlet Forms |
| `WeightedLaplacianSpectrum` | 20 | Spectral Properties of Symmetric Weighted Out-Laplacians |
| `WeightedPathDecomposition` | 36 | Weighted Path Decomposition of Nearly Balanced Finite Acyclic Digraphs |
| `WellFoundedDepth` | 78 | Well-Founded Predecessor Closures, Derivation Depth, and Layer-Prefix Caching |
| `WienerIndex` | 58 | Directed Wiener Index, Transitive Orientations, and Core Vertices of Trees |
| `ZModSubQuasigroup/Basic` | 73 | Modular Subtraction Quasigroups, Friendly Labellings, and Nonisolated Subdigraphs |
| `ZeroOneAdjacency` | 24 | Zero-One Adjacency Matrices and Digraph Correspondences |

### Subdigraph Pushforwards, Copy–Subgraph Correspondence, and Copy-Count Formulas

`PaperLib.Combinatorics.Digraph.Subdigraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/Subdigraph.lean) · 48 public theorems · 7 definitions · 743 lines

This module extends `Digraph.Subgraph` (`PaperLib/Combinatorics/Digraph/Subgraph.lean`) and `Digraph.subdigraphCount` / `Digraph.ismCount` (`PaperLib/Combinatorics/Digraph/SubdigraphCount.lean`) with:

1. **Subgraph pushforwards and top isomorphism**: `Digraph.Subgraph.topIso`, `Digraph.Subgraph.map`, functoriality (`map_id`, `map_comp`, `map_iso_top`, `map_toCopy_top`), and injectivity under injective homomorphisms (`map_injective_of_injective`).
2. **Copy–subgraph pushforward correspondence**: `Digraph.Copy.isoSubgraphMap`, `Digraph.Copy.toSubgraph_eq_map_top`, and `Digraph.Copy.range_toSubgraph`.
3. **Copy-count transport, bounds, monotonicity, and isolated vertices**: `Digraph.copyEquivOfIso`, freeness and containment characterizations (`ismCount_eq_zero_iff_isFree`, `ismCount_pos_iff_containsCopy`, `subdigraphCount_eq_zero_iff_isFree`), the upper bound `subdigraphCount_le_ismCount`, self-count `subdigraphCount_self`, monotonicity under copies, spanning inclusions, and induced restrictions (`ismCount_le_of_copy`, `subdigraphCount_le_of_copy`, `ismCount_le_of_le`, `subdigraphCount_le_of_le`, `ismCount_induce_le`, `subdigraphCount_induce_le`), and invariance under adjoining an isolated vertex (`copyAddIsoVertexEquiv`, `ismCount_addIsoVertex`, `subdigraphCount_addIsoVertex`).
4. **Exact automorphism and copy-count formulas**: exact formulas for `Digraph.singleArc`, directed cycles `Digraph.directedCycle`, and directed `k`-arc paths `Digraph.orientedPath k (fun _ ↦ true)` (`PaperLib/Combinatorics/Digraph/OrientedPathCycle.lean`), together with finite copy-count witnesses on `directedCycle 3`, `orientedPath 2 (fun _ ↦ true)`, `orientedPath 1 (fun _ ↦ true)`, and `⊥`.

**Main declarations**

- `Digraph.Subgraph.topIso`, `Digraph.Subgraph.topIso_apply`, `Digraph.Subgraph.topIso_symm_apply`, `Digraph.Subgraph.map`, `Digraph.Subgraph.map_def`, `Digraph.Subgraph.map_verts`, `Digraph.Subgraph.map_adj`, `Digraph.Subgraph.map_id`, `Digraph.Subgraph.map_comp`, `Digraph.Subgraph.map_iso_top`, `Digraph.Subgraph.map_toCopy_top`, `Digraph.Subgraph.map_injective_of_injective`
- `Digraph.Copy.isoSubgraphMap`, `Digraph.Copy.isoSubgraphMap_apply_coe`, `Digraph.Copy.toSubgraph_eq_map_top`, `Digraph.Copy.range_toSubgraph`
- `Digraph.copyEquivOfIso`, `Digraph.copyEquivOfIso_apply`, `Digraph.copyEquivOfIso_symm_apply`, `Digraph.ismCount_eq_zero_iff_isFree`, `Digraph.ismCount_pos_iff_containsCopy`, `Digraph.subdigraphCount_eq_zero_iff_isFree`, `Digraph.subdigraphCount_le_ismCount`, `Digraph.subdigraphCount_self`
- `Digraph.ismCount_le_of_copy`, `Digraph.subdigraphCount_le_of_copy`, `Digraph.ismCount_le_of_le`, `Digraph.subdigraphCount_le_of_le`, `Digraph.ismCount_induce_le`, `Digraph.subdigraphCount_induce_le`, `Digraph.copyAddIsoVertexEquiv`, `Digraph.ismCount_addIsoVertex`, `Digraph.subdigraphCount_addIsoVertex`
- `Digraph.autCount_singleArc`, `Digraph.ismCount_singleArc_eq_loopless_arcCount`, `Digraph.subdigraphCount_singleArc_eq_loopless_arcCount`, `Digraph.ismCount_singleArc_eq_arcCount`, `Digraph.subdigraphCount_singleArc_eq_arcCount`, `Digraph.autCount_directedCycle`, `Digraph.ismCount_directedCycle`, `Digraph.directedOrientedPath_adj`, `Digraph.autCount_orientedPath_true`, `Digraph.subdigraphCount_orientedPath_true`, `Digraph.orientedPathOneIsoSingleArc`, `Digraph.orientedPathOneIsoSingleArc_apply`, `Digraph.subdigraphCount_orientedPath_one_eq_loopless_arcCount`, `Digraph.subdigraphCount_orientedPath_one_eq_arcCount`
- Finite witnesses: `Digraph.subdigraphCount_directedCycle_three_self`, `Digraph.subdigraphCount_orientedPath_two_directedCycle_three`, `Digraph.subdigraphCount_orientedPath_one_directedCycle_three`, `Digraph.subdigraphCount_directedCycle_three_orientedPath_two`, `Digraph.subdigraphCount_orientedPath_two_self`, `Digraph.subdigraphCount_orientedPath_one_orientedPath_two`, `Digraph.subdigraphCount_orientedPath_bot`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for subdigraph pushforwards, copy-subgraph correspondence, and orbit-stabilizer copy-count formulas. (48 declarations; Havet & Thomassé 2000; Grünbaum 1971; Gallai 1967)

**Sources**: [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Bondy & Murty 2008](https://openalex.org/W2611093227), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Havet & Thomassé 2000](https://doi.org/10.1006/jctb.1999.1945), *Oriented Hamiltonian Paths in Tournaments: A Proof of Rosenfeld's Conjecture*; [Grünbaum 1971](https://doi.org/10.1016/0095-8956(71)90035-9), *Antidirected Hamiltonian paths in tournaments*; [Gallai 1967](https://doi.org/10.1007/bf02020961), *Transitiv orientierbare Graphen*


### Subdigraph Counts, Orbit–Stabilizer Identity, Converse Invariance, and Max-Degree Two

`PaperLib.Combinatorics.Digraph.SubdigraphCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/SubdigraphCount.lean) · 67 public theorems · 13 definitions · 1,311 lines

Flags: 4 formalization caveats

Foundational counting theory for unlabeled subdigraphs (`Digraph.Subgraph`) and labeled injective copies (`Digraph.Copy`) of directed graphs (`Digraph V`) in host digraphs and tournaments, converse invariance, closure operations, and the El Sahili–Ghazo Hanna theorem for maximum degree at most two:

1. **Morphism and subdigraph counts**: finiteness theorems `Digraph.finite_subgraph`, `Digraph.finite_iso`, and `Digraph.finite_copy`; counts `Digraph.autCount`, `Digraph.ismCount`, `Digraph.pinnedIsmCount`, `Digraph.subdigraphCount`; and the orbit–stabilizer identity `Digraph.subdigraphCount_mul_autCount_eq_ismCount`.
2. **Converse invariance and closure operations**: `Digraph.IsConverseInvariant`, arbitrary finite-type tournament transfer (`Digraph.IsConverseInvariant.subdigraphCount_eq`, `.ismCount_eq`), self-converse/empty/converse/isomorphism closure, disjoint-union decomposition (`Digraph.IsConverseInvariant.sum`), and the single-arc flip identity (`Digraph.IsConverseInvariant.reverseArc_of_eraseArc`).
3. **Vertex-transitive arc addition**: `Digraph.IsVertexTransitivePair`, automatic non-adjacency in oriented digraphs, swap isomorphism `Digraph.IsVertexTransitivePair.isoInsertArcSwap`, `Digraph.IsVertexTransitivePair.two_mul_ismCount_insertArc`, and `Digraph.IsConverseInvariant.insertArc`.
4. **El Sahili–Ghazo Hanna theorem and witnesses**: `Digraph.IsOrientationOf.isConverseInvariant_of_forall_degree_le_two`, `Digraph.IsOrientationOf.isConverseInvariant_of_maxDegree_le_two`, a non-self-converse positive witness on `Fin 4`, and the `4`-vertex out-star counterexample.

**Main declarations**

- `Digraph.finite_subgraph`, `Digraph.finite_iso`, `Digraph.finite_copy`, `Digraph.autCount`, `Digraph.ismCount`, `Digraph.pinnedIsmCount`, `Digraph.subdigraphCount`, `Digraph.subdigraphCount_mul_autCount_eq_ismCount`, `Digraph.subdigraphCount_eq_iff_ismCount_eq`, `Digraph.subdigraphCount_pos_iff_containsCopy`
- `Digraph.IsConverseInvariant`, `Digraph.IsConverseInvariant.finite`, `Digraph.IsConverseInvariant.isOriented`, `Digraph.isConverseInvariant_iff_forall_ismCount_eq`, `Digraph.IsConverseInvariant.subdigraphCount_eq`, `Digraph.IsConverseInvariant.ismCount_eq`, `Digraph.isConverseInvariant_reverse_iff`, `Digraph.Iso.isConverseInvariant_iff`, `Digraph.isConverseInvariant_of_nonempty_antiAut`, `Digraph.isConverseInvariant_bot`, `Digraph.IsConverseInvariant.sum`, `Digraph.IsConverseInvariant.disjointCopies`, `Digraph.IsConverseInvariant.reverseArc_of_eraseArc`
- `Digraph.IsVertexTransitivePair`, `Digraph.IsVertexTransitivePair.not_adj_of_isOriented`, `Digraph.IsVertexTransitivePair.isoInsertArcSwap`, `Digraph.IsVertexTransitivePair.two_mul_ismCount_insertArc`, `Digraph.IsConverseInvariant.insertArc`
- `Digraph.IsOrientationOf.isConverseInvariant_of_forall_degree_le_two`, `Digraph.IsOrientationOf.isConverseInvariant_of_maxDegree_le_two`, `Digraph.exists_fin_four_isConverseInvariant_and_isEmpty_antiAut`, `Digraph.not_isConverseInvariant_fin_four_outStar`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for labeled and unlabeled subdigraph counts in tournaments, orbit-stabilizer identities, converse invariance, and max-degree-two digraphs. (67 declarations; Havet & Thomassé 2000; Grünbaum 1971; Draganić, Dross, Fox et al. 2021)

**Sources**: [Moon 1968](https://openalex.org/W356477583), *Topics on Tournaments*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Havet & Thomassé 2000](https://doi.org/10.1006/jctb.1999.1945), *Oriented Hamiltonian Paths in Tournaments: A Proof of Rosenfeld's Conjecture*; [Grünbaum 1971](https://doi.org/10.1016/0095-8956(71)90035-9), *Antidirected Hamiltonian paths in tournaments*; [Draganić, Dross, Fox et al. 2021](https://doi.org/10.1017/s0963548321000067), *Powers of paths in tournaments*


### Directed Subdivisions, Congruence Subdivisions, and Orientation Bridges

`PaperLib.Combinatorics.Digraph.Subdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/Subdivision.lean) · 62 public theorems · 9 definitions · 948 lines

Directed subdivision models and congruence-constrained directed and undirected subdivisions for `Digraph V` and `SimpleGraph V`, on `TauCeti.ArrowWalk`, `Digraph.Copy`, `Digraph.IsOrientationOf`, `SimpleGraph.toDigraph`, and `SimpleGraph.IsTopologicalMinorModel`.

**Main declarations**

- `Digraph.IsSubdivisionModel`, `Digraph.ContainsSubdivision`, `.isLoopless`, `Digraph.IsCongruenceSubdivisionModel`, `Digraph.HasCongruenceSubdivision`, `Digraph.ContainsSubdivision.hasCongruenceSubdivision_one`, `Digraph.Copy.isSubdivisionModel`, `Digraph.IsSubdivisionModel.{refl,comp_copy,mono,of_le,induce_image,reverse,comp}`, `Digraph.ContainsSubdivision.trans`, `Digraph.Iso.containsSubdivision_iff_{left,right}`, `Digraph.IsCongruenceSubdivisionModel.insert_arc_of_induce`.
- `SimpleGraph.IsCongruenceTopologicalMinorModel`, `SimpleGraph.HasCongruenceTopologicalMinor`, `SimpleGraph.IsCongruenceTopologicalMinorModel.of_unsymmetrized`, `Digraph.IsOrientationOf.simpleGraph_isCongruenceTopologicalMinorModel`, `SimpleGraph.hasCongruenceTopologicalMinor_of_forall_isOrientationOf`.
- Witnesses: `Digraph.hasCongruenceSubdivision_directedCycle_two_three`, `Digraph.not_containsSubdivision_directedCycle_two_bot_fin3`, `SimpleGraph.hasCongruenceTopologicalMinor_completeGraph_fin2_fin3`, `SimpleGraph.not_hasCongruenceTopologicalMinor_completeGraph_fin2_bot_fin3`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for directed subdivision models, modular congruence-constrained subdivisions, and topological minor orientation bridges. (62 declarations; Thomassen 1985; Aboulker, Cohen, Havet et al. 2019)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Bondy & Murty 2008](https://openalex.org/W2611093227), *Graph Theory*; [Thomassen 1985](https://doi.org/10.1016/s0195-6698(85)80025-1), *Even Cycles in Directed Graphs*; [Aboulker, Cohen, Havet et al. 2019](https://doi.org/10.37236/6521), *Subdivisions in Digraphs of Large Out-Degree or Large Dichromatic Number*


### Subgraphs of a Directed Graph

`PaperLib.Combinatorics.Digraph.Subgraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/Subgraph.lean) · 146 public theorems · 20 definitions · 1,004 lines

Flags: 6 formalization caveats

Genuine vertex-and-arc subdigraphs `Digraph.Subgraph D` of a directed graph `D : Digraph V`, intrinsic neighborhood and semidegree invariants (`Set.ncard` and `sInf`-based, independent of `[Fintype]` and `[Decidable]` instances), bridges to `Digraph.Copy` and `Digraph.ContainsCopy`, and finite witnesses on `Fin 3`:

1. **Subdigraph structure, order, and arc reversal**: `Digraph.Subgraph` (bundled vertex set and arc relation closed under endpoints and contained in `D.Adj`), `PartialOrder (D.Subgraph)`, `BoundedOrder (D.Subgraph)` (`⊤`, `⊥`), and arc reversal `Subgraph.reverse`.
2. **Coercions, spanning/induced subdigraphs, and `toSubgraph`**: intrinsic digraph coercion `Subgraph.coe`, spanning digraph coercion `Subgraph.spanningCoe`, looplessness and asymmetry inheritance, `Subgraph.IsSpanning`, `Subgraph.IsInduced`, `Digraph.induceSubgraph`, `Subgraph.induce`, and `Digraph.toSubgraph`.
3. **Bridges with `Digraph.Copy` and `Digraph.ContainsCopy`**: `Subgraph.toCopy`, `Subgraph.containsCopy`, `Copy.toSubgraph`, and `Copy.isoToSubgraphCoe`.
4. **Intrinsic neighborhoods, vertex cardinality, and semidegrees**: `Subgraph.outNeighborSet`, `Subgraph.inNeighborSet`, `Subgraph.outDegree`, `Subgraph.inDegree`, `Subgraph.vertCard`, `Subgraph.minOutDegree`, `Subgraph.minInDegree`, and `Subgraph.minSemidegree`, together with ambient and cardinality bounds, nonempty-guarded nat/real minimum characterizations, `Subgraph.coe` / `Digraph.induceSubgraph` / `Digraph.toSubgraph` comparisons, and `Digraph.exists_subgraph_of_containsCopy`.
5. **Non-vacuity, inducedness, and sharpness witnesses on `Fin 3`**: spanning vs. non-spanning and induced vs. non-induced subdigraphs on `directedCycle 3`, copy extraction into `⊤`, and sharpness of looplessness for `minSemidegree < vertCard`.

**Main declarations**

- `Digraph.Subgraph`, `Digraph.Subgraph.instPartialOrderSubgraph`, `Digraph.Subgraph.instBoundedOrderSubgraph`, `Digraph.Subgraph.reverse`
- `Digraph.Subgraph.coe`, `Digraph.Subgraph.isLoopless`, `Digraph.Subgraph.isOriented`, `Digraph.Subgraph.IsSpanning`, `Digraph.Subgraph.IsInduced`, `Digraph.Subgraph.spanningCoe`, `Digraph.induceSubgraph`, `Digraph.Subgraph.induce`, `Digraph.toSubgraph`
- `Digraph.Subgraph.toCopy`, `Digraph.Subgraph.containsCopy`, `Digraph.Copy.toSubgraph`, `Digraph.Copy.isoToSubgraphCoe`
- `Digraph.Subgraph.outNeighborSet`, `Digraph.Subgraph.inNeighborSet`, `Digraph.Subgraph.outDegree`, `Digraph.Subgraph.inDegree`, `Digraph.Subgraph.vertCard`, `Digraph.Subgraph.minOutDegree`, `Digraph.Subgraph.minInDegree`, `Digraph.Subgraph.minSemidegree`, `Digraph.exists_subgraph_of_containsCopy`
- `Digraph.exists_fin_three_subgraph_spanning_induced_witnesses`, `Digraph.exists_fin_three_subgraph_copy_and_loopless_sharpness`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for vertex-and-arc subdigraphs, bounded partial order structure, intrinsic neighborhood and semidegree invariants, and copy embeddings. (146 declarations; Gallai 1967; Thomassen 1980)

**Sources**: [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bondy & Murty 2008](https://openalex.org/W2611093227), *Graph Theory*; [Gallai 1967](https://doi.org/10.1007/bf02020961), *Transitiv orientierbare Graphen*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90061-1), *Hamiltonian-connected tournaments*


### Complete Lattice Structure and Isomorphism Transport for Subdigraphs

`PaperLib.Combinatorics.Digraph.SubgraphLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/SubgraphLattice.lean) · 44 public theorems · 6 definitions · 518 lines

Complete lattice structure on vertex-and-arc subdigraphs `D.Subgraph` of a directed graph `D : Digraph V` extending the existing partial order and bounded order, copy inclusions across subdigraph order and top element, induced subdigraph functoriality, covariant transport along digraph isomorphisms, and strongly connected component equivalences:

1. **Complete lattice on `D.Subgraph`**: binary and arbitrary suprema and infima (`Max`, `Min`, `SupSet`, `InfSet`, and `CompleteLattice (D.Subgraph)`) reusing `Subgraph.instPartialOrderSubgraph` and `Subgraph.instBoundedOrderSubgraph` definitionally, together with `@[simp]` vertex and adjacency characterizations.
2. **Copy embeddings across subdigraph order and `⊤`**: `Subgraph.copyOfLE`, `Subgraph.topInvCopy`, and functoriality with `Subgraph.toCopy`.
3. **Induced subdigraph monotonicity and composition**: `Digraph.induceSubgraph_mono`, `Digraph.induceSubgraph_univ`, `Subgraph.le_induceSubgraph_verts`, and `Digraph.induce_induceSubgraph`.
4. **Isomorphism transport on subdigraphs and SCCs**: covariant image `Subgraph.mapIso`, preservation of `⊤`, induced subdigraphs, and suprema, intrinsic isomorphism `Subgraph.coeIsoMapIso`, component bijection `Iso.sccEquiv`, carrier bijection `Iso.sccCarrierEquiv`, and component cardinality invariance `Iso.card_scc_finset_eq`.
5. **Concrete witness on `Fin 3`**: `Digraph.exists_fin_three_subgraph_lattice_witnesses` on `directedCycle 3`.

**Public declarations** (extracted from source; the module docstring lists none)

`le_def`, `verts_sup`, `adj_sup`, `verts_inf`, `adj_inf`, `verts_sSup`, `adj_sSup`, `verts_iSup`, `adj_iSup`, `verts_sInf`, `adj_sInf`, `verts_iInf`, `adj_iInf`, `adj_sInf_of_nonempty`, `adj_iInf_of_nonempty`, `copyOfLE`, `copyOfLE_apply`, `toCopy_comp_copyOfLE`, `topInvCopy`, `topInvCopy_apply`, `toCopy_comp_topInvCopy`, `topInvCopy_comp_toCopy`, `induceSubgraph_mono`, `induceSubgraph_univ`, `induceSubgraph_empty`, `Subgraph.le_induceSubgraph_verts`, `induce_induceSubgraph`, `mapIso`, `verts_mapIso`, `adj_mapIso`, `mapIso_symm_mapIso`, `mapIso_mapIso_symm`, `mapIso_top`, `mapIso_bot`, `mapIso_eq_top_iff`, `mapIso_induceSubgraph`, `mapIso_iSup`, `mapIso_sup`, `mapIso_inf`, `mapIso_mono` …

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for complete lattice structure on subdigraphs, induced subdigraph functoriality, and covariant transport along digraph isomorphisms. (44 declarations; Gallai 1967; Dilworth 1950)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Berge 1973](https://doi.org/10.1016/s0924-6509(09)x7013-3), *Graphs and Hypergraphs*; [Gallai 1967](https://doi.org/10.1007/bf02020961), *Transitiv orientierbare Graphen*; [Dilworth 1950](https://doi.org/10.2307/1969503), *A Decomposition Theorem for Partially Ordered Sets*


### Outgoing Restrictions, Subset-Tree Minima, and Rooted vs. Exiting Tree Families

`PaperLib.Combinatorics.Digraph.SubsetTreeMinima` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/SubsetTreeMinima.lean) · 59 public theorems · 13 definitions · 1,298 lines

This module develops outgoing restrictions of subdigraphs together with the families of vertex-subset entering trees (`WeightedDigraph.rootedTreesAt`, `WeightedDigraph.rootedTrees`, `WeightedDigraph.outTrees`) and their minimum weights and minimizing tree sets in a weighted directed graph `WeightedDigraph V`:

1. **Outgoing restrictions (`Digraph.Subgraph.outRestrict`)**:
- `Digraph.Subgraph.outRestrict H S`: subgraph containing all arcs of `H` outgoing from `S` together with `S ∩ H.verts` and the entry heads of those arcs.
- Coincidence with `H.induce S` if and only if no arc of `H` leaves `S`, equality characterization for spanning subdigraphs, and compatibility with `Digraph.arcReplace`.
2. **Strict entering trees on subdigraphs (`Digraph.Subgraph.IsStrictInTree`)**:
- `Digraph.Subgraph.IsStrictInTree T`: existence of a root vertex `r ∈ T.verts` at which `T.coe` is a strict rooted in-tree, equivalent to `T.verts.Nonempty ∧ T.coe.IsInForest ∧ T.coe.IsInTree`.
- Spanning coercion (`T.spanningCoe.IsInForest`), root-set characterization, and component span.
3. **Subset tree families and minimum weights**:
- `WeightedDigraph.rootedTreesAt W D q` (`\mathcal{T}^{\bullet q}_D`) and `WeightedDigraph.rootedTrees W D` (`\mathcal{T}^\bullet_D`), together with minimum weights `WeightedDigraph.minRootedTreeWeightAt` (`\lambda^{\bullet q}_D`) and `WeightedDigraph.minRootedTreeWeight` (`\lambda^\bullet_D`) and minimizing sets `WeightedDigraph.minRootedTreesAt`, `WeightedDigraph.minRootedTrees`.
- `WeightedDigraph.outTrees W D` (`\mathcal{T}^\circ_D`): entering trees with root outside `D` whose restriction to `D` belongs to `WeightedDigraph.rootedTrees W D`, with minimum weight `WeightedDigraph.minOutTreeWeight` (`\lambda^\circ_D`) and minimizing set `WeightedDigraph.minOutTrees`.
- Weight-decomposition formula `WeightedDigraph.minOutTreeWeight_eq_iInf` and component tree optimality `WeightedDigraph.minRootedTreeWeight_eq_of_mem_minKInForests`.

**Main declarations**

- `Digraph.Subgraph.outRestrict`, `Digraph.Subgraph.IsStrictInTree`
- `WeightedDigraph.rootedTreesAt`, `WeightedDigraph.rootedTrees`, `WeightedDigraph.outTrees`
- `WeightedDigraph.minRootedTreeWeightAt`, `WeightedDigraph.minRootedTreeWeight`, `WeightedDigraph.minOutTreeWeight`
- `WeightedDigraph.minRootedTreesAt`, `WeightedDigraph.minRootedTrees`, `WeightedDigraph.minOutTrees`
- `WeightedDigraph.minRootedTreeWeight_eq_of_mem_minKInForests`, `WeightedDigraph.minOutTreeWeight_eq_iInf`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for outgoing subdigraph restrictions, vertex-subset rooted and exiting entering-tree families, and minimum tree weights in weighted digraphs. (59 declarations; Chebotarev & Agaev 2002; Edmonds 1967; Chaiken 1982)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Chebotarev & Agaev 2002](https://doi.org/10.1016/s0024-3795(02)00388-9), *Forest matrices around the Laplacian matrix*; [Edmonds 1967](https://doi.org/10.6028/jres.071b.032), *Optimum branchings*; [Chaiken 1982](https://doi.org/10.1137/0603033), *A Combinatorial Proof of the All Minors Matrix Tree Theorem*


### Generalized Digraph Substitution, Synchronous Neighbors, and Modules

`PaperLib.Combinatorics.Digraph.Substitution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/Substitution.lean) · 64 public theorems · 12 definitions · 764 lines

This module develops generalized digraph substitution `D.subst H` ($D[H_i]$), synchronous external neighbor compatibility (`Digraph.AreSyncNeighbors`), and digraph modular contraction (`Digraph.IsNontrivialModule`, building on canonical `Digraph.IsModule` from `PaperLib.Combinatorics.Digraph.Modular`) on arbitrary (possibly looped, empty, or infinite) vertex types, building on `PaperLib.Combinatorics.Digraph.Connectivity` and `PaperLib.Combinatorics.Digraph.Modular`:

1. **Generalized digraph substitution (`D[H_i]`)**: `Digraph.subst` on `Σ i : I, V i` with definitional/`simp` adjacency, looplessness, converse, symmetry, orientation, inclusive simple-graph and symmetric-core laws, `Iso.subst`, fiber/section embeddings, and strong connectivity (`subst_isStronglyConnected`, `IsStronglyConnected.of_subst`).
2. **Synchronous neighbors and modules**: `Digraph.AreSyncNeighbors`, synchronous-neighbor characterization of `Digraph.IsModule` (`Digraph.IsModule.syncNeighbors_or_not_adj`, `Digraph.isModule_iff_syncNeighbors`), `Digraph.IsNontrivialModule`, fiber modularity (`Digraph.IsModule.subst_fiber`), the **module-contraction substitution theorem** (`Digraph.moduleFiber`, `Digraph.moduleContractIso`, `Digraph.exists_iso_subst_moduleFiber`, strict finite cardinality reduction), and `Fin 3`/`Fin 4` witnesses.

**Main declarations**

- `Digraph.subst`, `Digraph.subst_adj`, `Digraph.subst_adj_same`, `Digraph.subst_adj_of_ne`, `Digraph.subst_isLoopless`, `Digraph.subst_reverse`, `Digraph.subst_isSymmetric`, `Digraph.isSymmetric_subst_iff`, `Digraph.subst_isOriented`, `Digraph.isOriented_subst_iff`, `Digraph.subst_toSimpleGraphInclusive`, `Digraph.subst_inf_reverse`, `Digraph.Iso.subst`, `Digraph.fiberEmbedding`, `Digraph.sectionEmbedding`, `Digraph.IsLoopless.sectionEmbedding`, `Digraph.subst_isStronglyConnected`, `Digraph.IsStronglyConnected.of_subst`, `Digraph.isStronglyConnected_subst_iff`
- `Digraph.AreSyncNeighbors`, `Digraph.areSyncNeighbors_iff_adj`, `Digraph.AreSyncNeighbors.symm`, `Digraph.AreSyncNeighbors.trans`, `Digraph.AreSyncNeighbors.adj_left`, `Digraph.AreSyncNeighbors.adj_right`, `Digraph.AreSyncNeighbors.adj_in_iff`, `Digraph.AreSyncNeighbors.adj_out_iff`, `Digraph.areSyncNeighbors_reverse_iff`, `Digraph.AreSyncNeighbors.reverse`, `Digraph.Iso.areSyncNeighbors_iff`, `Digraph.areSyncNeighbors_induce_iff`, `Digraph.AreSyncNeighbors.induce`
- `Digraph.IsModule.syncNeighbors_or_not_adj`, `Digraph.isModule_iff_syncNeighbors`, `Digraph.IsModule.adj_in_iff`, `Digraph.IsModule.adj_out_iff`, `Digraph.IsModule.reverse`, `Digraph.Iso.isModule_iff`, `Digraph.IsNontrivialModule`, `Digraph.IsNontrivialModule.nonempty`, `Digraph.isNontrivialModule_reverse_iff`, `Digraph.Iso.isNontrivialModule_iff`, `Digraph.IsModule.subst_fiber`, `Digraph.moduleFiber`, `Digraph.moduleContractIso`, `Digraph.exists_iso_subst_moduleFiber`, `Digraph.card_quotient_lt_of_isNontrivialModule`, `Digraph.card_moduleFiber_lt_of_isNontrivialModule`
- `Digraph.modFinThree`, `Digraph.nonModFinThree`, `Digraph.modFinFour`, `Digraph.exists_fin_three_isNontrivialModule_and_not`, `Digraph.exists_fin_four_isStronglyConnected_isNontrivialModule`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for generalized digraph substitution, synchronous external neighbors, digraph modules, and modular contraction isomorphisms. (64 declarations; Gallai 1967; McConnell & de Montgolfier 2004; Ehrenfeucht & Rozenberg 1990)

**Sources**: [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Courcelle & Engelfriet 2012](https://doi.org/10.1017/cbo9780511977619), *Graph Structure and Monadic Second-Order Logic*; [Berge 1973](https://doi.org/10.1016/s0924-6509(09)x7013-3), *Graphs and Hypergraphs*; [Gallai 1967](https://doi.org/10.1007/bf02020961), *Transitiv orientierbare Graphen*; [McConnell & de Montgolfier 2004](https://doi.org/10.1016/j.dam.2004.02.017), *Linear-time modular decomposition of directed graphs*; [Ehrenfeucht & Rozenberg 1990](https://doi.org/10.1016/0304-3975(90)90129-6), *Theory of 2-structures, part I: Clans, basic subclasses, and morphisms*


### Functional Digraphs, Switch Graphs, and Switching Flows

`PaperLib.Combinatorics.Digraph.SwitchGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/SwitchGraph.lean) · 60 public theorems · 38 definitions · 1,491 lines

This module develops the combinatorial theory of finite out-degree-at-most-one (*functional*) directed graphs and applies it to the **switch graphs** and **switching flows** of Dohrau, Gärtner, Kohler, Matoušek, and Welzl (2017) and Gärtner, Hansen, Hubáček, Král, Mosaad, and Slívová (2018), proved completely under standard Lean axioms.

**Main definitions**

- `PaperLib.FuncDigraph.Step`, `PaperLib.FuncDigraph.iter`, `PaperLib.FuncDigraph.OnCycle`, `PaperLib.FuncDigraph.IsAcyclic`, `PaperLib.FuncDigraph.IsSimpleCycle`, `PaperLib.FuncDigraph.HasUniqueCycleThrough`, `PaperLib.FuncDigraph.IsLueValid`: edge relation, iterated walks, cycles, acyclicity, and the at-most-one-cycle-through-`d` condition on any out-degree-`≤ 1` graph `next : V → Option V`.
- `PaperLib.SwitchGraph`: a switch graph `(s0, s1)` on a vertex type `V`.
- `PaperLib.SwitchGraph.step`, `PaperLib.SwitchGraph.run`, `PaperLib.SwitchGraph.TerminatesAt`, `PaperLib.SwitchGraph.Terminates`, `PaperLib.SwitchGraph.terminationTime`, `PaperLib.SwitchGraph.Hits`, `PaperLib.SwitchGraph.deadEnds`: deterministic switching dynamics.
- `PaperLib.SwitchGraph.IsSwitchingFlow`, `PaperLib.SwitchGraph.runProfile`, `PaperLib.SwitchGraph.IsRunLike`, `PaperLib.SwitchGraph.lueNext`, `PaperLib.SwitchGraph.lueEdges`: switching flows, run profiles, and last-used-edge graphs.
- `PaperLib.SwitchGraph.witnessPoly`: the linear polynomial `2 X` bounding binary lengths of switching-flow witnesses.

**Main results**

- `PaperLib.FuncDigraph.isLueValid_update_some`, `PaperLib.FuncDigraph.isLueValid_update_pred`, `PaperLib.FuncDigraph.existsUnique_cycle_pred`, `PaperLib.FuncDigraph.hasUniqueCycleThrough_iff_simpleCycle`: cycle-update and unique-predecessor laws for out-degree-`≤ 1` digraphs.
- `PaperLib.SwitchGraph.runProfile_isSwitchingFlow`: every run profile is a switching flow.
- `PaperLib.SwitchGraph.existsUnique_runProfile_eq_iff`: Gärtner et al. last-used-edge characterization of run-like switching flows.
- `PaperLib.SwitchGraph.lastUsedEdge_spec`: Gärtner et al. unique last-used-edge recovery for non-empty run profiles.
- `PaperLib.SwitchGraph.terminatesAt_iff_exists_bounded_runLike`, `PaperLib.SwitchGraph.not_terminates_iff_exists_overflow_runLike`: Dohrau–Gärtner polynomially bit-bounded run-like switching-flow characterizations of termination and non-termination.

**Sources**: [Dohrau, Gärtner, Kohler et al. 2017](https://doi.org/10.1007/978-3-319-44479-6_14), *ARRIVAL: A Zero-Player Graph Game in NP ∩ coNP*; [Gärtner, Hansen, Hubáček et al. 2018](https://doi.org/10.3929/ethz-b-000279747), *ARRIVAL: Next Stop in CLS*


### Joint Connectivity of Switching Digraph Sequences

`PaperLib.Combinatorics.Digraph.Switching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/Switching.lean) · 40 public theorems · 6 definitions · 477 lines

This module develops joint connectivity theory for discrete-time switching digraph sequences `G : ℕ → Digraph V` on arbitrary vertex types, building on `PaperLib.Combinatorics.Digraph.Connectivity`. All results are proved unconditionally under standard Lean axioms:

1. **Interval and tail joint digraphs**: `PaperLib.Digraph.jointInterval G k₁ k₂` (the union of arcs appearing in the time window `[k₁, k₂)`) and `PaperLib.Digraph.jointFrom G k₀` (the union of arcs appearing from time `k₀` onward), with monotonicity, `iSup` comparisons (`jointInterval_le_iSup`, `jointFrom_le_iSup`), constant-sequence simplification, converse commutation, bijection equivariance (`Digraph.mapEquiv`), and localized symmetry preservation.
2. **Uniform and infinite joint connectivity**: `PaperLib.Digraph.IsUniformlyJointlyStronglyConnected`, `PaperLib.Digraph.IsUniformlyJointlyQuasiStronglyConnected`, and `PaperLib.Digraph.IsInfinitelyJointlyConnected`, with constant-sequence characterizations, `Digraph.mapEquiv` and `Digraph.reverse` invariances, and hierarchy implications (`IsUniformlyJointlyStronglyConnected` implies `IsUniformlyJointlyQuasiStronglyConnected` on nonempty `V`, and implies `IsInfinitelyJointlyConnected` when every snapshot is symmetric).
3. **Time-indexed cut-crossing theorems and `[Nontrivial]` witnesses**: `PaperLib.Digraph.exists_time_adj_of_isStronglyConnected_jointInterval`, `PaperLib.Digraph.exists_time_adj_of_preconnected_jointFrom`, `PaperLib.Digraph.exists_time_adj_of_isSymmetric_of_preconnected_jointFrom`, and `PaperLib.Digraph.IsInfinitelyJointlyConnected.exists_time_adj` over arbitrary `Set V` cuts without finiteness or decidability hypotheses; plus `[Nontrivial]` positive/negative witnesses on `Fin 3`, strict separation between uniform joint quasi-strong and strong connectivity via `Digraph.outStarFinThree`, and the non-constant 3-periodic sequence `PaperLib.Digraph.cycleStepFinThree` which is uniformly jointly strongly connected with window `3` despite every single snapshot failing weak preconnectivity.

**Main declarations**

- `PaperLib.Digraph.jointInterval`, `PaperLib.Digraph.jointFrom`, `PaperLib.Digraph.jointInterval_le_iSup`, `PaperLib.Digraph.jointFrom_le_iSup`
- `PaperLib.Digraph.IsUniformlyJointlyStronglyConnected`, `PaperLib.Digraph.IsUniformlyJointlyQuasiStronglyConnected`, `PaperLib.Digraph.IsInfinitelyJointlyConnected`
- `PaperLib.Digraph.IsUniformlyJointlyStronglyConnected.isUniformlyJointlyQuasiStronglyConnected`, `PaperLib.Digraph.IsUniformlyJointlyStronglyConnected.isInfinitelyJointlyConnected_of_isSymmetric`
- `PaperLib.Digraph.exists_time_adj_of_isStronglyConnected_jointInterval`, `PaperLib.Digraph.exists_time_adj_of_preconnected_jointFrom`, `PaperLib.Digraph.exists_time_adj_of_isSymmetric_of_preconnected_jointFrom`, `PaperLib.Digraph.IsInfinitelyJointlyConnected.exists_time_adj`
- `PaperLib.Digraph.cycleStepFinThree`, `PaperLib.Digraph.isUniformlyJointlyStronglyConnected_cycleStepFinThree`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for interval and tail joint digraphs and joint strong-connectivity theory for discrete-time switching digraph sequences. (40 declarations; Cao, Morse & Anderson 2008; Li, Wen, Duan & Ren 2014)

**Sources**: [Harary, Norman & Cartwright 1965](https://openalex.org/W2065482951), *Structural Models: An Introduction to the Theory of Directed Graphs*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Cao, Morse & Anderson 2008](https://doi.org/10.1137/060657005), *Reaching a Consensus in a Dynamically Changing Environment: A Graphical Approach*; [Li, Wen, Duan & Ren 2014](https://doi.org/10.1109/tac.2014.2350391), *Designing Fully Distributed Consensus Protocols for Linear Multi-Agent Systems With Directed Graphs*


### Symmetric Digraph Connectivity, $2$-Cycle Independence, and Rearrangement Bounds

`PaperLib.Combinatorics.Digraph.SymmetricConnectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/SymmetricConnectivity.lean) · 23 public theorems · 1 definitions · 347 lines

This module develops $2$-cycle independence (`Digraph.alphaTwo`), vertex-list bridges for avoiding reachability (`TauCeti.ReachableAvoiding`) and $k$-vertex-strong connectivity (`TauCeti.IsVertexStrong`), bidirectional bridges between symmetric digraphs (`G.toDigraph` and `D.toSimpleGraphStrict`) and simple graphs for vertex connectivity, Hamiltonian cycles, and fixed-endpoint Hamiltonian paths, an antitone rearrangement inequality on `Fin m`, and concrete witnesses on `Fin 4`.

**Main declarations**

- **2-cycle independence (`Digraph.alphaTwo`)**: `Digraph.alphaTwo`, `Digraph.alphaTwo_def`, `Digraph.alphaTwo_toDigraph`, `Digraph.alphaTwo_induce`, `Digraph.alphaTwo_induce_le`, `Digraph.indepNum_le_alphaTwo`, `Digraph.alphaTwo_mono_anti`, `Digraph.Iso.alphaTwo_eq`, `Digraph.alphaTwo_pos`, `Digraph.toSimpleGraphStrict_eq_top_of_alphaTwo_le_one`.
- **Directed path / avoiding-reachability bridges**: `Digraph.exists_isDirectedPathFromTo_of_reachableAvoiding`, `Digraph.reachableAvoiding_of_exists_isDirectedPathFromTo`, `Digraph.isVertexStrong_iff_directedPath`.
- **Simple-graph and symmetric-digraph connectivity & Hamiltonicity bridges**: `SimpleGraph.isVertexStrong_toDigraph_iff`, `SimpleGraph.vertexStrongConnectivity_toDigraph`, `SimpleGraph.IsHamiltonian.hasDirectedHamiltonCycle_toDigraph`, `SimpleGraph.Walk.IsHamiltonian.exists_directedPathFromTo_toDigraph`, `Digraph.eq_toDigraph_toSimpleGraphStrict`, `Digraph.vertexStrongConnectivity_eq_toSimpleGraphStrict`.
- **Rearrangement inequality & concrete witnesses**: `Digraph.sum_mul_comp_le_of_antitone`, `Digraph.alphaTwo_fin4_top`, `Digraph.alphaTwo_fin4_bot`, `Digraph.vertexStrongConnectivity_fin4_top`, `Digraph.vertexStrongConnectivity_fin4_bot`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for symmetric digraph k-vertex-strong connectivity, 2-cycle independence number, and avoiding-reachability bridges. (23 declarations; Chvátal & Erdös 1972; Thomassen 1980)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Bondy & Murty 2008](https://openalex.org/W2611093227), *Graph Theory*; [Chvátal & Erdös 1972](https://doi.org/10.1016/0012-365x(72)90079-9), *A note on Hamiltonian circuits*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90061-1), *Hamiltonian-connected tournaments*


### Direct Products of Digraphs, Coined Quantum Walks, and Szegedy's Walk

`PaperLib.Combinatorics.Digraph.SzegedyWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/SzegedyWalk.lean) · 35 public theorems · 15 definitions · 684 lines

This module develops foundational graph-product and discrete-time quantum-walk structures on directed graphs (`Digraph V`) inside `namespace PaperLib.Digraph`, with all results proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Direct product of digraphs (`PaperLib.Digraph.prod`)**: the categorical/tensor product `prod D₁ D₂ : Digraph (V₁ × V₂)` with adjacency `D₁.Adj u₁ v₁ ∧ D₂.Adj u₂ v₂`, symmetry preservation (`PaperLib.Digraph.IsSymmetric.prod`), complete digraph product law `prod (⊤ : Digraph V₁) (⊤ : Digraph V₂) = ⊤`, and finite outdegree and arc-count multiplicativity (`PaperLib.Digraph.outDegree_prod`, `PaperLib.Digraph.arcCount_prod`).
2. **Arc Hilbert space and vertex occupation probabilities**: directed arcs `PaperLib.Digraph.Arc D` with endpoints `Arc.origin` and `Arc.terminus`, arc reversal `PaperLib.Digraph.IsSymmetric.revArc`, terminal arc sets `PaperLib.Digraph.terminalArcs`, and vertex measurement probabilities `PaperLib.Digraph.vertexProb` on `EuclideanSpace ℂ (Arc D)` summing to `‖Ψ‖ ^ 2`.
3. **Coined quantum walks and marked-vertex spatial search**: the coin-shift time-evolution operator `PaperLib.Digraph.coinShiftOp`, preservation of inner products and norms under local coin unitarity (`PaperLib.Digraph.inner_coinShiftOp_eq`, `PaperLib.Digraph.norm_coinShiftOp_eq`), the phase-flip spatial search oracle `PaperLib.Digraph.phaseOracle`, and the marked-vertex detection probability `PaperLib.Digraph.markedSearchProb`.
4. **Szegedy's quantum walk**: Markov transition kernels `PaperLib.Digraph.IsMarkovTransition`, detailed-balance reversible distributions `PaperLib.Digraph.IsReversibleDist`, probability flow `PaperLib.Digraph.szegedyFlow`, normalized flow-weighted initial state `PaperLib.Digraph.szegedyInitState` (`PaperLib.Digraph.norm_szegedyInitState`), Householder-reflection Szegedy coins `PaperLib.Digraph.szegedyCoin` (`PaperLib.Digraph.szegedyCoin_orthonormal`), and the unitary Szegedy walk operator `PaperLib.Digraph.szegedyWalkOp` (`PaperLib.Digraph.norm_szegedyWalkOp_eq`).

**Main definitions**

- `PaperLib.Digraph.prod`: direct (tensor) product of two directed graphs.
- `PaperLib.Digraph.Arc`, `PaperLib.Digraph.Arc.equivSubtype`: structure of directed arcs `(origin, terminus)` of a digraph `D` and its equivalence with `{a : V × V // D.Adj a.1 a.2}`.
- `PaperLib.Digraph.IsSymmetric.revArc`: arc reversal involution on a symmetric digraph.
- `PaperLib.Digraph.terminalArcs`: set of arcs terminating at a given vertex.
- `PaperLib.Digraph.vertexProb`: vertex occupation probability on `EuclideanSpace ℂ (Arc D)`.
- `PaperLib.Digraph.coinShiftOp`: coined discrete-time quantum walk evolution operator.
- `PaperLib.Digraph.phaseOracle`, `PaperLib.Digraph.markedSearchProb`: phase-flip spatial search oracle and marked-vertex detection probability.
- `PaperLib.Digraph.IsMarkovTransition`, `PaperLib.Digraph.IsReversibleDist`: Markov transition kernels supported on `D` and detailed-balance reversible distributions.
- `PaperLib.Digraph.szegedyFlow`, `PaperLib.Digraph.szegedyInitState`, `PaperLib.Digraph.szegedyCoin`, `PaperLib.Digraph.szegedyWalkOp`: Szegedy probability flow, initial state, Householder coin coefficients, and walk operator.

**Main results**

- `PaperLib.Digraph.IsSymmetric.prod`, `PaperLib.Digraph.prod_top_top`, `PaperLib.Digraph.outDegree_prod`, `PaperLib.Digraph.arcCount_prod`: symmetry, completeness, outdegree, and arc-count identities for direct products of digraphs.
- `PaperLib.Digraph.sum_vertexProb_eq_norm_sq`, `PaperLib.Digraph.sum_vertexProb_eq_one`: Parseval conservation of vertex occupation probabilities.
- `PaperLib.Digraph.inner_coinShiftOp_eq`, `PaperLib.Digraph.norm_coinShiftOp_eq`: unitarity (inner-product and norm preservation) of coined walk operators from local coin column orthonormality.
- `PaperLib.Digraph.inner_phaseOracle_eq`, `PaperLib.Digraph.norm_phaseOracle_eq`: unitarity of the phase-flip spatial search oracle.
- `PaperLib.Digraph.szegedyFlow_nonneg`, `PaperLib.Digraph.sum_szegedyFlow_eq_one`, `PaperLib.Digraph.norm_szegedyInitState`: normalization of Szegedy's flow and initial state.
- `PaperLib.Digraph.szegedyCoin_orthonormal`, `PaperLib.Digraph.inner_szegedyWalkOp_eq`, `PaperLib.Digraph.norm_szegedyWalkOp_eq`: Householder column orthonormality of Szegedy's coin and unitarity of Szegedy's walk operator.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for direct products of digraphs, coined discrete-time quantum walks on arc Hilbert spaces, phase-flip spatial search, and Szegedy's walk. (35 declarations; Magniez, Nayak, Roland & Santha 2011; Shenvi, Kempe & Whaley 2003; McAndrew 1963)

**Sources**: [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Magniez, Nayak, Roland & Santha 2011](https://doi.org/10.1137/090745854), *Search via Quantum Walk*; [Shenvi, Kempe & Whaley 2003](https://doi.org/10.1103/physreva.67.052307), *Quantum random-walk search algorithm*; [McAndrew 1963](https://doi.org/10.1090/s0002-9939-1963-0151951-4), *On the Product of Directed Graphs*


### Tensor Products and Indexed Walks of Directed Graphs

`PaperLib.Combinatorics.Digraph.TensorProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/TensorProduct.lean) · 99 public theorems · 25 definitions · 1,016 lines

This module develops the binary tensor (direct / Kronecker) product `Digraph.tensorProd` and fixed- length indexed directed walks `Digraph.FinWalk` for directed graphs (`Digraph V`, permitting self-loops unless excluded explicitly) on arbitrary and finite vertex types:

1. **Binary tensor products of directed graphs (`Digraph.tensorProd`)**: adjacency `(D.tensorProd E).Adj p q ↔ D.Adj p.1 q.1 ∧ E.Adj p.2 q.2`, decidability, lattice and converse interactions, inheritance of looplessness, asymmetry (`Digraph.IsOriented`), and symmetry, neighborhood/degree/arc-count product formulas, adjacency-matrix Kronecker entries, coordinate projection homomorphisms (`Digraph.tensorProdFst`, `Digraph.tensorProdSnd`), bifunctoriality (`Digraph.Hom.tensorProdMap`, `Digraph.Iso.tensorProdMap`), commutativity (`Digraph.tensorProdCommIso`), and associativity (`Digraph.tensorProdAssocIso`).
2. **Indexed fixed-length walks (`Digraph.FinWalk`)**: explicit vertex-indexed walks `w : Fin (m + 1) → V` with consecutive adjacency `w i.castSucc` to `w i.succ`, endpoints `FinWalk.head` and `FinWalk.last`, truncation `FinWalk.init` and extension `FinWalk.snoc`, classical `Fintype (D.FinWalk m)` depending solely on `[Fintype V]`, canonical equivalence `Digraph.finWalkEndpointsEquivArrowWalk` with length-`m` `TauCeti.ArrowWalk`s, adjacency-matrix power counting `Digraph.adjMatrix_pow_apply_eq_card_finWalk` and trace identities, and homomorphism/isomorphism transport (`Digraph.Hom.mapFinWalk`, `Digraph.Iso.mapFinWalkEquiv`, `Digraph.Iso.mapFinWalkEndpointsEquiv`).
3. **Tensor-product walk bijections and directed-cycle witnesses**: explicit product equivalences `Digraph.tensorProdFinWalkEquiv`, `Digraph.tensorProdFinWalkEndpointsEquiv`, and `Digraph.tensorProdArrowWalkLengthEquiv`, exact walk-count multiplicativity (`Digraph.card_finWalk_tensorProd`, `Digraph.card_finWalk_tensorProd_endpoints`), entrywise and trace multiplicativity for matrix powers (`Digraph.adjMatrix_tensorProd_pow_apply`, `Digraph.trace_adjMatrix_tensorProd_pow`), and finite witnesses on `Digraph.directedCycleTwo` (`Fin 2`), `Digraph.finThreeCycle` (`Fin 3`), and their tensor products separating periods and reachability.

**Main declarations**

- `Digraph.tensorProd`, `Digraph.tensorProd_def`, `Digraph.tensorProd_adj`, `Digraph.instDecidableRelTensorProdAdj`, `Digraph.outDegree_tensorProd`, `Digraph.inDegree_tensorProd`, `Digraph.arcCount_tensorProd`, `Digraph.adjMatrix_tensorProd_apply`
- `Digraph.tensorProdFst`, `Digraph.tensorProdSnd`, `Digraph.Hom.tensorProdMap`, `Digraph.Iso.tensorProdMap`, `Digraph.tensorProdCommIso`, `Digraph.tensorProdAssocIso`
- `Digraph.FinWalk`, `Digraph.FinWalk.ext`, `Digraph.FinWalk.mk_apply`, `Digraph.FinWalk.adj`, `Digraph.FinWalk.head`, `Digraph.FinWalk.last`, `Digraph.FinWalk.const`, `Digraph.FinWalk.head_const`, `Digraph.FinWalk.last_const`, `Digraph.FinWalk.init`, `Digraph.FinWalk.snoc`, `Digraph.FinWalk.snoc_head`, `Digraph.instFintypeFinWalk`
- `Digraph.arrowWalkCast`, `Digraph.FinWalk.toArrowWalk`, `Digraph.FinWalk.ofArrowWalk`, `Digraph.finWalkEndpointsEquivArrowWalk`, `Digraph.adjMatrix_pow_apply_eq_card_finWalk`, `Digraph.adjMatrix_pow_apply_nat_eq_card_finWalk`, `Digraph.trace_adjMatrix_pow_eq_sum_card_closedFinWalk`, `Digraph.card_finWalk_eq_sum_endpoints`
- `Digraph.Hom.mapFinWalk`, `Digraph.Hom.toArrowWalk_mapFinWalk`, `Digraph.Iso.mapFinWalkEquiv`, `Digraph.Iso.mapFinWalkEndpointsEquiv`, `Digraph.Iso.card_finWalk_eq`, `Digraph.Iso.card_finWalk_endpoints_eq`
- `Digraph.tensorProdFinWalkEquiv`, `Digraph.tensorProdFinWalkEndpointsEquiv`, `Digraph.tensorProdArrowWalkLengthEquiv`, `Digraph.card_finWalk_tensorProd`, `Digraph.card_finWalk_tensorProd_endpoints`, `Digraph.adjMatrix_tensorProd_pow_apply`, `Digraph.trace_adjMatrix_tensorProd_pow`
- `Digraph.card_finWalk_directedCycleTwo`, `Digraph.card_finWalk_finThreeCycle`, `Digraph.card_finWalk_directedCycleTwo_tensorProd_finThreeCycle`, `Digraph.card_finWalk_endpoints_directedCycleTwo_tensorProd_finThreeCycle`, `Digraph.adjMatrix_pow_directedCycleTwo_tensorProd_finThreeCycle`, `Digraph.isEmpty_finWalk_directedCycleTwo_sq_zero_to_one`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for binary tensor (Kronecker) products of digraphs, fixed-length indexed walks, and Kronecker adjacency-matrix walk identities. (99 declarations; Weichsel 1962; McAndrew 1963)

**Sources**: [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Weichsel 1962](https://doi.org/10.1090/s0002-9939-1962-0133816-6), *The Kronecker Product of Graphs*; [McAndrew 1963](https://doi.org/10.1090/s0002-9939-1963-0151951-4), *On the Product of Directed Graphs*


### Tillson's Hamiltonian Decomposition Theorem and the Six-Vertex Obstruction

`PaperLib.Combinatorics.Digraph.TillsonHamiltonian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/TillsonHamiltonian.lean) · 2 public theorems · 15 definitions · 1,098 lines

This module proves Tillson's Hamiltonian cycle decomposition theorem for even-order bidirected complete digraphs of order at least eight together with the complementary six-vertex obstruction:

1. **Tillson's Hamiltonian decomposition theorem (`Digraph.tillson_even_hamiltonian_directedCycleFactorization`)**: for every `t ≥ 4` and every finite vertex type `V` of cardinality `2 * t`, the bidirected complete digraph `((⊤ : SimpleGraph V).toDigraph)` ($K_{2t}^*$) admits a uniform spanning directed `(2 * t)`-cycle factorization. The proof combines explicit finite decompositions for orders `8`, `10`, and `12`, a path-doubling lift paired with the matching-deleted complete bipartite decomposition of `BipartiteBandHamiltonian`, odd half-splitting by vertex deletion from order `2 * (s + 1)` under strong induction, and even half-splitting via cyclic translates of a Walecki Hamiltonian terrace path on `Fin (2 * s)`.
2. **Tillson's six-vertex obstruction (`Digraph.not_hasDirectedCycleFactorization_six_fin6`)**: the six-vertex bidirected complete digraph `((⊤ : SimpleGraph (Fin 6)).toDigraph)` ($K_6^*$) admits no directed `6`-cycle factorization, witnessing necessity of `(m, k) ≠ (6, 1)` in the even-cycle directed Oberwolfach theorem.

**Main declarations**

- `Digraph.tillson_even_hamiltonian_directedCycleFactorization`
- `Digraph.not_hasDirectedCycleFactorization_six_fin6`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for Tillson's Hamiltonian directed cycle decomposition theorem for even-order complete bidirected digraphs and the six-vertex obstruction. (2 declarations; Tillson 1980; Bermond & Faber 1976)

**Sources**: [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Berge 1973](https://doi.org/10.1016/s0924-6509(09)x7013-3), *Graphs and Hypergraphs*; [Bondy & Murty 2008](https://openalex.org/W2611093227), *Graph Theory*; [Tillson 1980](https://doi.org/10.1016/0095-8956(80)90044-1), *A Hamiltonian decomposition of K2m*, 2m >= 8*; [Bermond & Faber 1976](https://doi.org/10.1016/0095-8956(76)90055-1), *Decomposition of the complete directed graph into k-circuits*


### Time-Expanded Digraphs and Temporal Walk Lifting

`PaperLib.Combinatorics.Digraph.TimeExpanded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/TimeExpanded.lean) · 37 public theorems · 9 definitions · 447 lines

This module formalizes the classical Ford–Fulkerson time-expansion of a directed graph `D : Digraph V` equipped with nonnegative integer transit times `τ : V → V → ℕ`:

1. **Timed vertex horizons and time-expanded digraphs (`Digraph.timedNodeSet`, `Digraph.timedNodeFinset`, `Digraph.timeExpandedMovement`, `Digraph.holdoverDigraph`, `Digraph.timeExpanded`, `Digraph.infiniteTimeExpanded`)**: replicates `V` across discrete times `0, …, T` (or all of `ℕ`), adding movement arcs `((u, t), (v, t + τ u v))` and unit holdover arcs `((v, t), (v, t + 1))`.
2. **Structural properties (`Digraph.timeExpandedMovement_inf_holdoverDigraph`, `Digraph.IsLoopless.timeExpanded`, `Digraph.isAcyclic_infiniteTimeExpanded`, `Digraph.isAcyclic_timeExpanded`)**: monotonicity in the base digraph and horizon `T`, disjointness of movement and holdover arcs on loopless base digraphs, looplessness inheritance, and acyclicity under strictly positive transit times under standard Lean axioms.
3. **Temporal walk projection and lifting (`Digraph.walkDuration`, `Digraph.exists_base_walk_of_infiniteTimeExpanded_walk`, `Digraph.exists_base_walk_of_timeExpanded_walk`, `Digraph.exists_timeExpanded_walk_of_base_walk`)**: equivalence between feasible arrival horizons in `D.timeExpanded τ T` and transit durations of directed walks in `D`.

**Main declarations**

- `Digraph.timedNodeSet`, `Digraph.timedNodeFinset`, `Digraph.card_timedNodeFinset`
- `Digraph.timeExpandedMovement`, `Digraph.infiniteTimeExpandedMovement`, `Digraph.holdoverDigraph`, `Digraph.infiniteHoldoverDigraph`, `Digraph.timeExpanded`, `Digraph.infiniteTimeExpanded`
- `Digraph.infiniteTimeExpandedMovement_inf_infiniteHoldoverDigraph`, `Digraph.timeExpandedMovement_inf_holdoverDigraph`, `Digraph.IsLoopless.infiniteTimeExpanded`, `Digraph.IsLoopless.timeExpanded`, `Digraph.isAcyclic_infiniteTimeExpanded`, `Digraph.isAcyclic_timeExpanded`
- `Digraph.walkDuration`, `Digraph.exists_base_walk_of_infiniteTimeExpanded_walk`, `Digraph.exists_base_walk_of_timeExpanded_walk`, `Digraph.exists_timeExpanded_walk_of_base_walk`, `Digraph.exists_fin_three_timeExpanded_witness`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for Ford-Fulkerson finite and infinite time-expanded digraphs, holdover and movement arcs, and temporal walk lifting. (37 declarations; Gale 1959; Aronson 1989; Hoppe & Tardos 2000)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [West 2004](https://openalex.org/W415832010), *Introduction to Graph Theory*; [Gale 1959](https://doi.org/10.1307/mmj/1028998140), *Transient flows in networks.*; [Aronson 1989](https://doi.org/10.1007/bf02216922), *A survey of dynamic network flows*; [Hoppe & Tardos 2000](https://doi.org/10.1287/moor.25.1.36.15211), *The Quickest Transshipment Problem*


### Token Digraphs, Dualities, Johnson Bridges, and Strong Connectivity

`PaperLib.Combinatorics.Digraph.Token` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/Token.lean) · 40 public theorems · 5 definitions · 883 lines

This module develops the theory of `k`-token digraphs `Digraph.tokenDigraph D k` on `{S : Finset V // S.card = k}`, following Fernandes, Lintzmayer, Peña, Santos, Trujillo-Negrete, and Zamora (*Discrete Mathematics* 349 (2026), Paper No. 114951):

1. **Decidable-free core definitions and finite-set characterizations**: `Digraph.tokenDigraph` defined on arbitrary universe-polymorphic vertex types `V` without `[DecidableEq V]`, together with decidable adjacency instances and `insert`-`erase` / `sdiff`-`union` characterizations when `[DecidableEq V]` is present.
2. **Boolean algebra, dualities, and functoriality**: looplessness, invariance under loopless truncation (`D.loopless.tokenDigraph k = D.tokenDigraph k`), collapses at `⊥`, `k = 0`, `k = Fintype.card V`, and `Fintype.card V < k`, monotonicity, commutation with global converse `Digraph.reverse`, symmetry and asymmetry transfer (with exact equivalence `(D.tokenDigraph k).IsSymmetric ↔ D.IsSymmetric` for `1 ≤ k < Fintype.card V`), functorial lifts of `Digraph.Embedding` and `Digraph.Iso`, the singleton isomorphism `Digraph.tokenDigraphOneIso : (D.tokenDigraph 1).Iso D.loopless`, and the complement duality `Digraph.tokenDigraphComplIso : (D.tokenDigraph k).Iso (D.reverse.tokenDigraph (Fintype.card V - k))` without `[DecidableEq V]`.
3. **Johnson-graph bridges**: exact identification of `(⊤ : Digraph V).tokenDigraph k` with `(SimpleGraph.johnsonGraph V k).toDigraph` and of its inclusive underlying simple graph with `SimpleGraph.johnsonGraph V k`.
4. **Strong connectivity of token digraphs (Fernandes et al. 2026)**: single-token exchange along duplicate-free directed paths across arbitrary spectator sets (`Digraph.reflTransGen_tokenDigraph_insert_of_nodup_isChain`), unconditional forward lifting `Digraph.IsStronglyConnected.tokenDigraph` over arbitrary `V` and `k`, converse reflection `Digraph.isStronglyConnected_of_tokenDigraph` via out-closed reachability cuts for finite `V` and `1 ≤ k < Fintype.card V`, and the exact equivalence `Digraph.isStronglyConnected_tokenDigraph_iff`.

**Main declarations**

- `Digraph.tokenDigraph`, `Digraph.instDecidableRelTokenDigraphAdj`, `Digraph.tokenDigraph_adj_iff_insert_erase`, `Digraph.tokenDigraph_adj_iff_sdiff_union`
- `Digraph.isLoopless_tokenDigraph`, `Digraph.tokenDigraph_loopless`, `Digraph.tokenDigraph_bot`, `Digraph.tokenDigraph_zero`, `Digraph.tokenDigraph_card`, `Digraph.tokenDigraph_mono`, `Digraph.reverse_tokenDigraph`, `Digraph.IsSymmetric.tokenDigraph`, `Digraph.isSymmetric_tokenDigraph_iff`, `Digraph.IsOriented.tokenDigraph`
- `Digraph.Embedding.tokenDigraph`, `Digraph.Iso.tokenDigraph`, `Digraph.tokenDigraphOneIso`, `Digraph.tokenDigraphComplIso`
- `Digraph.tokenDigraph_top`, `Digraph.toSimpleGraphInclusive_tokenDigraph_top`
- `Digraph.reflTransGen_tokenDigraph_insert_of_nodup_isChain`, `Digraph.IsStronglyConnected.tokenDigraph`, `Digraph.isStronglyConnected_of_tokenDigraph`, `Digraph.isStronglyConnected_tokenDigraph_iff`
- `Digraph.isStronglyConnected_tokenDigraph_bot_fin_two_zero`, `Digraph.isStronglyConnected_tokenDigraph_bot_fin_two_two`, `Digraph.isStronglyConnected_tokenDigraph_directedCycle_fin_three_two`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for k-token digraphs, complement-converse duality, symmetric Johnson graph bridges, and strong connectivity. (40 declarations; Fabila-Monroy, Flores-Peñaloza, Huemer et al. 2011; Audenaert, Godsil, Royle & Rudolph 2006)

**Sources**: [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Fabila-Monroy, Flores-Peñaloza, Huemer et al. 2011](https://doi.org/10.1007/s00373-011-1055-9), *Token Graphs*; [Audenaert, Godsil, Royle & Rudolph 2006](https://doi.org/10.1016/j.jctb.2006.04.002), *Symmetric squares of graphs*


### Tournaments: Transitivity, Kings, Hamiltonian Paths and Cycles, and Landau's Score Criterion

`PaperLib.Combinatorics.Digraph.Tournament` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/Tournament.lean) · 52 public theorems · 6 definitions · 924 lines

This module develops the structural and extremal theory of tournaments (`Digraph.IsTournament`, defined as digraph orientations of the complete simple graph `⊤ : SimpleGraph V`) on arbitrary and finite vertex types, building on `PaperLib.Combinatorics.Digraph.Basic` and `TauCeti`'s arrow-walk (`Digraph.AdjHom`, `TauCeti.ArrowWalk`) and quiver acyclicity (`TauCeti.Quiver.IsAcyclic`) APIs:

1. **Tournaments, finite degree balances, and transitive linear orders**: `Digraph.IsTournament` with loopless dichotomy and Boolean converse-splitting characterizations; closure under `Digraph.reverse`, `Digraph.induce`, and `Digraph.Iso`; finite degree identities `d⁺(v) + d⁻(v) = |V| - 1` and `|A(D)| = (|V|).choose 2`; equivalence between transitivity of `D.Adj` and acyclicity on arbitrary vertex types; and the canonical equivalence `Digraph.transitiveTournamentEquivLinearOrder` between transitive tournaments on `V` and `LinearOrder V` via `Digraph.ofLinearOrder` and `Digraph.IsTournament.toLinearOrder`.
2. **Kings and Maurer's king theorem**: two-step reachability dominance (`Digraph.IsKing`); Maurer's theorems that maximum-outdegree vertices in finite tournaments are kings (`IsTournament.isKing_of_forall_outDegree_le`), every finite nonempty tournament has a king (`IsTournament.exists_isKing`), an indegree-zero vertex is the unique king (`IsTournament.isKing_of_inDegree_eq_zero`, `IsTournament.eq_of_isKing_of_inDegree_eq_zero`), kings lift from induced in-neighborhoods (`IsTournament.isKing_of_isKing_induce_inNeighborSet`), positive indegree everywhere forces at least three distinct kings (`IsTournament.exists_three_isKing_of_forall_inDegree_pos`), and no finite tournament has exactly two kings (`IsTournament.ncard_isKing_ne_two`).
3. **Rédei's Hamiltonian path theorem and the Moon–Camion theorem**: spanning Hamiltonian chains (`IsTournament.exists_hamiltonian_chain`) and simple directed Hamiltonian paths (`IsTournament.exists_hamiltonian_path`); vertex-pancyclicity of strongly connected tournaments on at least `3` vertices (`IsTournament.exists_isCycle_of_isStronglyConnected`); and the three-way Moon–Camion equivalence (`IsTournament.tfae_isStronglyConnected`).
4. **Landau's tournament score theorem and nontrivial witnesses**: subset-sum characterization of realizable tournament outdegrees (`Digraph.exists_isTournament_outDegree_eq_iff`), monotone prefix-sum characterization on `Fin n` (`Digraph.exists_isTournament_fin_outDegree_eq_iff_of_monotone`), and nontrivial witnesses on `Fin 2` and `Fin 3` (`Digraph.cycTournamentFinThree`).

**Main declarations**

- `Digraph.IsTournament`, `Digraph.ofLinearOrder`, `Digraph.IsTournament.toLinearOrder`, `Digraph.transitiveTournamentEquivLinearOrder`
- `Digraph.IsKing`, `Digraph.IsTournament.isKing_of_forall_outDegree_le`, `Digraph.IsTournament.exists_isKing`, `Digraph.IsTournament.exists_three_isKing_of_forall_inDegree_pos`, `Digraph.IsTournament.ncard_isKing_ne_two`
- `Digraph.IsTournament.exists_hamiltonian_chain`, `Digraph.IsTournament.exists_hamiltonian_path`, `Digraph.IsTournament.exists_isCycle_of_isStronglyConnected`, `Digraph.IsTournament.isStronglyConnected_iff_forall_exists_isCycle`, `Digraph.IsTournament.isStronglyConnected_iff_exists_hamiltonian_cycle`, `Digraph.IsTournament.tfae_isStronglyConnected`
- `Digraph.exists_isTournament_outDegree_eq_iff`, `Digraph.exists_isTournament_fin_outDegree_eq_iff_of_monotone`, `Digraph.cycTournamentFinThree`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for tournaments, transitive linear orders, kings, Redei-Camion Hamiltonian paths and cycles, and Landau's score criterion. (52 declarations; Landau 1953; Maurer 1980; Thomassen 1980; Moon 1966)

**Sources**: [Moon 1968](https://openalex.org/W356477583), *Topics on Tournaments*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Bondy & Murty 2008](https://openalex.org/W2611093227), *Graph Theory*; [Landau 1953](https://doi.org/10.1007/bf02476378), *On dominance relations and the structure of animal societies: III The condition for a score structure*; [Maurer 1980](https://doi.org/10.1080/0025570x.1980.11976831), *The King Chicken Theorems*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90061-1), *Hamiltonian-connected tournaments*; [Moon 1966](https://doi.org/10.4153/cmb-1966-038-7), *On Subtournaments of a Tournament*


### Cyclic Triangles, Complete Pairs, Tournament Chromatic Number, and Backedge Graphs

`PaperLib.Combinatorics.Digraph.TournamentColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/TournamentColoring.lean) · 104 public theorems · 8 definitions · 1,017 lines

Flags: 1 formalization caveat

This module develops cyclic triangles, complete vertex pairs, acyclic and tournament colorings, extended (`ℕ∞`) and finite (`ℕ`) chromatic numbers of digraphs and tournaments, and the backedge graph–tournament correspondence on arbitrary and finite vertex types, building on `PaperLib.Combinatorics.Digraph.Acyclic` and `PaperLib.Combinatorics.Digraph.Tournament`:

1. **Cyclic triangles, complete pairs, and 4-way tournament transitivity equivalence**: `Digraph.IsCyclicTriangle` (`ncard = 3`, finiteness, `induce`, `Iso`, `reverse` invariance); `Digraph.IsTournament.tfae_isTrans` equating transitivity, `∃ l, D = ofLinearOrder l`, `D.IsAcyclic`, and absence of cyclic triangles; and `Digraph.IsCompletePair` with tournament simplification, monotonicity, converse swap, `induce` lift, and common out- and in-neighborhood characterizations.
2. **Acyclic colorings and chromatic numbers**: `Digraph.IsAcyclicColoring`, `Digraph.AcyclicColorable`, `Digraph.echromaticNumber : ℕ∞`, and `Digraph.chromaticNumber : ℕ`; threshold, finiteness, `induce`, `reverse`, and `Iso` APIs; the transitive-partition formula `Digraph.IsTournament.chromaticNumber_eq_sInf_partition`; and exact values on `IsEmpty V` (`0`), nonempty transitive tournaments (`1`), and `Digraph.cycTournamentFinThree` (`2`).
3. **Backedge tournaments, backedge graphs, and chromatic–clique bounds**: mutual inverses `SimpleGraph.backedgeTournament G l` and `Digraph.backedgeGraph D l`; transitivity of independent sets and non-independence of cyclic triangles; `D.echromaticNumber ≤ G.chromaticNumber`, `G.Colorable (m * k)` when `D.AcyclicColorable k` and `G.CliqueFree (m + 1)`, `G.chromaticNumber ≤ (G.cliqueNum : ℕ∞) * D.echromaticNumber`, and for triangle-free `G`, `G.chromaticNumber ≤ 2 * D.echromaticNumber` and `(G.chromaticNumber.toNat : ℝ) / 2 ≤ (D.chromaticNumber : ℝ)`.

**Main declarations**

- `Digraph.IsCyclicTriangle`, `Digraph.IsCyclicTriangle.ncard_eq_three`, `Digraph.isCyclicTriangle_induce_iff`, `Digraph.IsTournament.tfae_isTrans`, `Digraph.IsCompletePair`, `Digraph.IsTournament.isCompletePair_iff`, `Digraph.IsTournament.isCompletePair_iff_subset_biInter_outNeighborSet`, `Digraph.IsTournament.isCompletePair_swap_iff_subset_biInter_inNeighborSet`
- `Digraph.IsAcyclicColoring`, `Digraph.AcyclicColorable`, `Digraph.echromaticNumber`, `Digraph.chromaticNumber`, `Digraph.IsTournament.chromaticNumber_eq_sInf_partition`, `Digraph.echromaticNumber_cycTournamentFinThree`, `Digraph.chromaticNumber_cycTournamentFinThree`
- `SimpleGraph.backedgeTournament`, `Digraph.backedgeGraph`, `SimpleGraph.backedgeGraph_backedgeTournament`, `Digraph.IsTournament.backedgeTournament_backedgeGraph`, `SimpleGraph.IsIndepSet.isTrans_induce_backedgeTournament`, `SimpleGraph.exists_adj_of_isCyclicTriangle_backedgeTournament`, `Digraph.IsTournament.echromaticNumber_le_chromaticNumber_backedgeGraph`, `Digraph.IsTournament.colorable_backedgeGraph_of_acyclicColorable_of_cliqueFree`, `Digraph.IsTournament.chromaticNumber_backedgeGraph_le_cliqueNum_mul`, `Digraph.IsTournament.chromaticNumber_toNat_div_two_le_chromaticNumber`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for cyclic triangles, acyclic dichromatic colorings of digraphs and tournaments, and backedge graph correspondences. (104 declarations; Neumann-Lara 1982; Berger, Choromanski, Chudnovsky et al. 2012)

**Sources**: [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Moon 1968](https://openalex.org/W356477583), *Topics on Tournaments*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Neumann-Lara 1982](https://doi.org/10.1016/0095-8956(82)90046-6), *The dichromatic number of a digraph*; [Berger, Choromanski, Chudnovsky et al. 2012](https://doi.org/10.1016/j.jctb.2012.08.003), *Tournaments and colouring*


### Tournament Connectivity, Multi-Vertex Extension, Avoiding Menger Packings, and Dominating Subsets

`PaperLib.Combinatorics.Digraph.TournamentConnectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/TournamentConnectivity.lean) · 19 public theorems · 0 definitions · 851 lines

This module develops vertex-strong connectivity, connectivity-preserving multi-vertex extension, avoiding set-to-set Menger path extraction, and greedy transitive dominating subsets on digraphs and tournaments (`Digraph V`, `Digraph.IsTournament`), building on `PaperLib.Combinatorics.Digraph.Tournament`, `TauCeti.Combinatorics.Digraph.Connectivity`, and `TauCeti`'s network connectivity and Menger APIs:

1. **Symmetries, semidegree lower bounds, and vertex deletion**: converse invariance (`Digraph.isVertexStrong_reverse_iff`) and isomorphism invariance (`Digraph.Iso.isVertexStrong_iff`) of `TauCeti.IsVertexStrong D.AdjHom k` on arbitrary vertex types; vertex-cardinality (`Digraph.IsVertexStrong.lt_card`) and loopless outdegree/indegree lower bounds (`Digraph.IsVertexStrong.le_outDegree`, `Digraph.IsVertexStrong.le_inDegree`, and tournament specializations); and vertex deletion on induced complements (`Digraph.IsVertexStrong.induce_compl`, `Digraph.IsVertexStrong.induce_compl_of_add_le`) via `TauCeti.IsVertexStrong.inducedHom_compl`.
2. **Connectivity-preserving multi-vertex extension**: extending a `k`-vertex-strong induced subdigraph `D.induce U` by a finite vertex set `Y` in which every new vertex `y ∈ Y \ U` has at least `k` out-neighbors and at least `k` in-neighbors in `U` (`Digraph.IsVertexStrong.induce_union`, and its `[Finite V]` specialization `Digraph.IsVertexStrong.induce_union_of_card_le`).
3. **Avoiding set-to-set Menger packings and minimum-total-vertex linkages**: extracting `m` pairwise vertex-disjoint directed paths from `A \ F` to `B \ F` avoiding a forbidden set `F` inside a `k`-vertex-strong finite digraph with `#F + m ≤ k` (`Digraph.exists_disjoint_paths_avoiding_of_isVertexStrong`), and upgrading to a family minimizing total visited vertex count over all avoiding disjoint walk families (`Digraph.exists_minimal_disjoint_paths_avoiding_of_isVertexStrong`).
4. **Maximum-degree density and greedy transitive dominating subsets in tournaments**: the averaging bound giving a vertex in any finite nonempty subset `U` losing to at most `|U| / 2` vertices of `U` (`Digraph.IsTournament.exists_mem_not_adj_le`, `Digraph.IsTournament.exists_mem_not_adj_rev_le`), and the greedy inductive construction of transitive subtournaments of size at most `r` with prescribed unique sink or unique source that halve the undominated pool in `U` at each step (`Digraph.IsTournament.exists_transitive_sink_subset`, `Digraph.IsTournament.exists_transitive_source_subset`).
5. **Nontrivial sharpness witnesses**: explicit witnesses on `Fin 3` (`cycTournamentFinThree` is `1`-vertex-strong but not `2`-vertex-strong) and `Fin 4` (adjoining a source or sink to `cycTournamentFinThree` fails `1`-vertex-strongness despite meeting the one-sided degree bound).

**Main declarations**

- `Digraph.isVertexStrong_reverse_iff`, `Digraph.Iso.isVertexStrong_iff`
- `Digraph.IsVertexStrong.lt_card`, `Digraph.IsVertexStrong.le_outDegree`, `Digraph.IsVertexStrong.le_inDegree`, `Digraph.IsTournament.le_outDegree_of_isVertexStrong`, `Digraph.IsTournament.le_inDegree_of_isVertexStrong`
- `Digraph.IsVertexStrong.induce_compl`, `Digraph.IsVertexStrong.induce_compl_of_add_le`
- `Digraph.IsVertexStrong.induce_union`, `Digraph.IsVertexStrong.induce_union_of_card_le`
- `Digraph.exists_disjoint_paths_avoiding_of_isVertexStrong`, `Digraph.exists_minimal_disjoint_paths_avoiding_of_isVertexStrong`
- `Digraph.IsTournament.exists_mem_not_adj_le`, `Digraph.IsTournament.exists_mem_not_adj_rev_le`, `Digraph.IsTournament.exists_transitive_sink_subset`, `Digraph.IsTournament.exists_transitive_source_subset`
- `Digraph.exists_fin_three_isVertexStrong_one_not_two`, `Digraph.exists_fin_four_one_sided_extension_not_isVertexStrong`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for k-vertex-strong tournament connectivity, multi-vertex extension, avoiding Menger path extraction, and greedy transitive dominating sets. (19 declarations; Thomassen 1980; Fisher & Ryan 1995; Moon 1966)

**Sources**: [Moon 1968](https://openalex.org/W356477583), *Topics on Tournaments*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90061-1), *Hamiltonian-connected tournaments*; [Fisher & Ryan 1995](https://doi.org/10.1002/jgt.3190190208), *Tournament games and positive tournaments*; [Moon 1966](https://doi.org/10.4153/cmb-1966-038-7), *On Subtournaments of a Tournament*


### Tournament Domination, Fisher–Ryan Weights, Paradoxical Scaling, and Chromatic Continuity

`PaperLib.Combinatorics.Digraph.TournamentDomination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/TournamentDomination.lean) · 35 public theorems · 1 definitions · 931 lines

Closed out-neighborhood properties, game-theoretic fractional domination, greedy logarithmic dominating sets, quantitative logarithmic paradoxical tournaments, and chromatic continuity under arc reversal and vertex partitions for tournaments (`Digraph.IsTournament`):

1. **Closed out-neighborhoods and tournament degree averaging**: isomorphism transport, finite loopless cardinality, tournament neighborhood partitions, and finite degree averaging for `Digraph.closedOutNeighborhood` and `Digraph.closedInNeighborhood`.
2. **Fisher–Ryan tournament game and dominating probability distributions**: `Digraph.tournamentGameMatrix`, skew-symmetry and diagonal vanishing on oriented digraphs, and the **Fisher–Ryan theorem (1995)** via von Neumann's minimax saddle-point theorem.
3. **Greedy logarithmic dominating sets**: `IsTournament.exists_dominating_finset_card_le_ceil_logb_two`.
4. **Quantitative logarithmic Erdős paradoxical tournaments**: `exists_paradoxical_floor_half_log`.
5. **Chromatic continuity and partitions**: `IsTournament.chromaticNumber_reverseArc_le_add_one`, `IsTournament.chromaticNumber_le_add_of_union`, `IsTournament.chromaticNumber_induce_insert_le_add_one`, `IsTournament.exists_partition_chromaticNumber_ge`, and `SimpleGraph.exists_le_chromaticNumber_backedgeTournament_eq`.
6. **Concrete `[Nontrivial]` witnesses on `Fin 3`**: positive and negative witnesses on `Digraph.cycTournamentFinThree` and `Digraph.ofLinearOrder`.

**Main declarations**

- `Digraph.Iso.closedOutNeighborhood_apply`, `Digraph.Iso.closedInNeighborhood_apply`, `Digraph.IsLoopless.ncard_closedOutNeighborhood`, `Digraph.IsTournament.exists_two_mul_outDegree_ge_pred`, `Digraph.IsTournament.exists_two_mul_ncard_closedOutNeighborhood_ge`
- `Digraph.tournamentGameMatrix`, `Digraph.IsOriented.tournamentGameMatrix_skew`, `Digraph.IsOriented.matrixBilinearPayoff_tournamentGameMatrix_self`, `Digraph.IsTournament.exists_simplex_closedInNeighborhood_ge_half`, `Digraph.IsTournament.exists_prob_closedInNeighborhood_ge_half`, `Digraph.IsTournament.exists_simplex_closedOutNeighborhood_ge_half`, `Digraph.IsTournament.exists_prob_closedOutNeighborhood_ge_half`
- `Digraph.IsTournament.exists_dominating_finset_card_le_ceil_logb_two`, `Digraph.exists_paradoxical_floor_half_log`
- `Digraph.IsTournament.chromaticNumber_reverseArc_le_add_one`, `Digraph.IsTournament.chromaticNumber_le_add_of_union`, `Digraph.IsTournament.chromaticNumber_induce_insert_le_add_one`, `Digraph.IsTournament.exists_partition_chromaticNumber_ge`, `SimpleGraph.exists_le_chromaticNumber_backedgeTournament_eq`
- `Digraph.exists_fin_three_fisher_ryan_witness`, `Digraph.exists_fin_three_greedy_domination_witness`, `Digraph.exists_fin_three_chromatic_continuity_witness`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for Fisher-Ryan tournament game weights, fractional and logarithmic domination, paradoxical tournaments, and dichromatic continuity. (35 declarations; Fisher & Ryan 1995; Neumann-Lara 1982; Berger, Choromanski, Chudnovsky et al. 2012)

**Sources**: [Moon 1968](https://openalex.org/W356477583), *Topics on Tournaments*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors, and Combinatorial Probability*; [Fisher & Ryan 1995](https://doi.org/10.1002/jgt.3190190208), *Tournament games and positive tournaments*; [Neumann-Lara 1982](https://doi.org/10.1016/0095-8956(82)90046-6), *The dichromatic number of a digraph*; [Berger, Choromanski, Chudnovsky et al. 2012](https://doi.org/10.1016/j.jctb.2012.08.003), *Tournaments and colouring*


### Disjoint Joins, Subset Inversions, and the Inversion Number of Tournaments

`PaperLib.Combinatorics.Digraph.TournamentInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/TournamentInversion.lean) · 74 public theorems · 12 definitions · 899 lines

Flags: 1 formalization caveat

This module develops the theory of disjoint joins (dijoins), subset inversions, $\mathbb{F}_2$ vector encodings, and the inversion number of digraphs and tournaments on arbitrary and finite vertex types, building on `PaperLib.Combinatorics.Digraph.Tournament`:

1. **Disjoint join (dijoin)**: `Digraph.dijoin D₁ D₂` on `V ⊕ W`, placing all arcs from `V` to `W` and none from `W` to `V`; complete adjacency API (`dijoin_adj_inl_inl`, `dijoin_adj_inr_inr`, `dijoin_adj_inl_inr`, `dijoin_adj_inr_inl`), tournament and transitivity equivalences (`dijoin_isTournament_iff`, `dijoin_isTrans_iff`), induced-summand isomorphisms (`dijoinInduceInlIso`, `dijoinInduceInrIso`), and converse reversal (`dijoinReverseIso`).
2. **Subset inversion, iterated inversion, and $\mathbb{F}_2$ vector encoding**: single-subset inversion `Digraph.invertSet D X` reversing all arcs with both endpoints in `X`, its involution and commutativity laws (`invertSet_invertSet`, `invertSet_comm`), tournament and induced-subdigraph compatibility, and isomorphism equivariance (`Iso.invertSet`); iterated inversion `Digraph.invertList D L := L.foldl Digraph.invertSet D` with self-cancellation (`invertList_invertList_self`) and the 3-inversion reversal of a dijoin (`invertListDijoinThreeIso`); and binary vector encoding `Digraph.invertVec D v` via `dotProduct (v x) (v y) = 1` over `ZMod 2`, with bidirectional correspondence (`invertList_ofFn_eq_invertVec`, `invertVec_eq_invertList_ofFn`).
3. **Inversion number and finite tournament bounds**: the `k`-invertibility predicate `Digraph.IsInvertibleIn D k` (existence of `≤ k` subset inversions yielding a transitive digraph) and the inversion number `Digraph.invNum D := sInf {k | D.IsInvertibleIn k}`, exact characterizations by length-`k` lists, $\mathbb{F}_2^k$ vector assignments, and linear-order vector realizations; the finite tournament upper bound `IsTournament.isInvertibleIn_card_sub_one` (`inv(T) ≤ |V| - 1`) and resulting `invNum` API (`invNum_le_iff`, `invNum_le_card_sub_one`, `invNum_lt_card`, `invNum_eq_zero_iff`, `invNum_induce_le`, `Iso.invNum_eq`); the trivial dijoin bounds `max D₁.invNum D₂.invNum ≤ (D₁.dijoin D₂).invNum ≤ D₁.invNum + D₂.invNum`; and `[Nontrivial]` witnesses showing `invNum = 0` for linear-order tournaments and `invNum = 1` for `Digraph.cycTournamentFinThree`.

**Main declarations**

- `Digraph.dijoin`, `Digraph.dijoin_isTournament_iff`, `Digraph.dijoin_isTrans_iff`, `Digraph.dijoinInduceInlIso`, `Digraph.dijoinInduceInrIso`, `Digraph.dijoinReverseIso`
- `Digraph.invertSet`, `Digraph.invertSet_invertSet`, `Digraph.invertSet_comm`, `Digraph.invertSet_isTournament_iff`, `Digraph.Iso.invertSet`
- `Digraph.invertList`, `Digraph.invertList_invertList_self`, `Digraph.invertListDijoinThreeIso`
- `Digraph.invertVec`, `Digraph.invertList_ofFn_eq_invertVec`, `Digraph.invertVec_eq_invertList_ofFn`
- `Digraph.IsInvertibleIn`, `Digraph.invNum`, `Digraph.isInvertibleIn_iff_exists_invertVec`, `Digraph.IsTournament.isInvertibleIn_iff_exists_linearOrder_invertVec`
- `Digraph.IsTournament.isInvertibleIn_card_sub_one`, `Digraph.IsTournament.invNum_le_iff`, `Digraph.IsTournament.invNum_le_card_sub_one`, `Digraph.IsTournament.invNum_lt_card`, `Digraph.IsTournament.invNum_eq_zero_iff`, `Digraph.IsTournament.max_invNum_le_invNum_dijoin`, `Digraph.IsTournament.invNum_dijoin_le_add`
- `Digraph.invNum_ofLinearOrder`, `Digraph.invNum_cycTournamentFinThree`, `Digraph.exists_fin_three_invNum_zero_and_one`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for disjoint joins (dijoins), subset arc inversions, F2 inner-product encodings, and the inversion number of digraphs and tournaments. (74 declarations; Lucchesi & Younger 1978; Gallai 1967; Neumann-Lara 1982)

**Sources**: [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Moon 1968](https://openalex.org/W356477583), *Topics on Tournaments*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Lucchesi & Younger 1978](https://doi.org/10.1112/jlms/s2-17.3.369), *A Minimax Theorem for Directed Graphs*; [Gallai 1967](https://doi.org/10.1007/bf02020961), *Transitiv orientierbare Graphen*; [Neumann-Lara 1982](https://doi.org/10.1016/0095-8956(82)90046-6), *The dichromatic number of a digraph*


### Tournament Degree Extrema, Strong-Component Linear Order, and Path-Reversal Symmetry

`PaperLib.Combinatorics.Digraph.TournamentPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/TournamentPath.lean) · 14 public theorems · 3 definitions · 763 lines

Structural and enumerative theory of oriented paths in finite tournaments (`Digraph.IsTournament`), building on `PaperLib.Combinatorics.Digraph.{Tournament, Components, Isoperimetry, Extremal, Eulerian, OrientedPathCycle, DirectedPathCycle}`:

1. **Tournament degree extrema and strong-component linear order**: attainment of `minInDegree` and `minOutDegree` (complementing `exists_outDegree_eq_maxOutDegree` and `exists_inDegree_eq_maxInDegree` from `Extremal`); extremal complementarity identities `δ⁻(D) + Δ⁺(D) = |V| - 1` and `δ⁺(D) + Δ⁻(D) = |V| - 1` together with `δ⁻(D) ≤ Δ⁺(D)` and `δ⁺(D) ≤ Δ⁻(D)`; totality of the condensation reachability order on `D.SCC` and forward completeness `C₁ < C₂ → D.Adj u v`; and directed paths spanning any initial segment `{v | D.toSCC v ≤ C}` and ending at any prescribed vertex `x ∈ C.carrier` (both in `IsDirectedPath` and `Copy` form).
2. **El Sahili–Ghazo Hanna path-reversal symmetry**: for any finite tournament `D` and oriented path `orientedPath k dirs`, exact equality of copy counts `Nat.card ((orientedPath k dirs).Copy D) = Nat.card ((orientedPath k dirs).Copy D.reverse)`, proved via the `{-1, +1}`-sign polynomial expansion and odd-interval reversal involution, yielding `(orientedPath k dirs).ContainsCopy D.reverse ↔ ...` and the general `IsOrientedPath` converse invariance `P.ContainsCopy D.reverse ↔ P.ContainsCopy D`.

**Main declarations**

- `Digraph.exists_inDegree_eq_minInDegree`, `Digraph.exists_outDegree_eq_minOutDegree`, `Digraph.IsTournament.minInDegree_add_maxOutDegree`, `Digraph.IsTournament.minOutDegree_add_maxInDegree`, `Digraph.IsTournament.minInDegree_le_maxOutDegree`, `Digraph.IsTournament.minOutDegree_le_maxInDegree`
- `Digraph.IsTournament.adj_of_toSCC_lt`, `Digraph.IsTournament.scc_le_total`, `Digraph.IsTournament.exists_hamiltonian_directedPath_getLast_of_isStronglyConnected`, `Digraph.IsTournament.exists_directedPath_initial_sccs`, `Digraph.IsTournament.exists_copy_directedPath_initial_sccs`
- `Digraph.IsTournament.natCard_copy_orientedPath_eq_reverse`, `Digraph.IsTournament.containsCopy_orientedPath_reverse_iff`, `Digraph.IsTournament.containsCopy_isOrientedPath_reverse_iff`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for tournament degree extrema, linear order on strong components, and oriented-path reversal symmetry in finite tournaments. (14 declarations; Grünbaum 1971; Havet & Thomassé 2000; Thomassen 1980)

**Sources**: [Moon 1968](https://openalex.org/W356477583), *Topics on Tournaments*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Bondy & Murty 2008](https://openalex.org/W2611093227), *Graph Theory*; [Grünbaum 1971](https://doi.org/10.1016/0095-8956(71)90035-9), *Antidirected Hamiltonian paths in tournaments*; [Havet & Thomassé 2000](https://doi.org/10.1006/jctb.1999.1945), *Oriented Hamiltonian Paths in Tournaments: A Proof of Rosenfeld's Conjecture*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90061-1), *Hamiltonian-connected tournaments*


### Tournament Irregularity, Semidegree Extremality, and Moon's Embedding Theorem

`PaperLib.Combinatorics.Digraph.TournamentRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/TournamentRegularity.lean) · 58 public theorems · 6 definitions · 1,185 lines

Flags: 1 formalization caveat

This module develops global irregularity, regular and almost regular tournaments, extremal semidegree criteria, cyclic triangles on every regular tournament arc, and a constructive proof of Moon's regular super-tournament embedding theorem via Hakimi's graph-orientation criterion:

1. **Irregularity, regularity, and almost regularity** (`Digraph.irregularity`, `Digraph.IsRegularTournament`, `Digraph.IsAlmostRegularTournament`): supremum characterization, empty and `⊥` values, converse reversal duality, isomorphism invariance, two-sided semidegree bounds `|2 d⁺(v) - (p - 1)| = |2 d⁻(v) - (p - 1)| ≤ i(T)`, parity `Odd (card V + D.irregularity)`, and order parity consequences for regular (`2n + 1`) and almost regular (`2n ≥ 2`) tournaments.
2. **Extremal semidegree dichotomies**: distinct balanced witnesses for `p ≥ 2`, constant `(2n + 1, n)` degrees for regular tournaments, distinct strict witnesses `2 d ≤ p - 2` and `2 d ≥ p` for non-regular tournaments, exact `n`/`(n - 1)` half-split for almost regular tournaments, two-sided strict `< p + 1` bounds forcing almost regularity alongside a one-sided separation witness on `Fin 4`, and universal `< p` upper bounds forcing regularity.
3. **Regular cyclic triangles** (`Digraph.IsRegularTournament.exists_three_cycle_arc`): every directed arc `(u, v)` of a regular tournament extends to a directed `3`-cycle `u → v → w`.
4. **Moon's regular super-tournament theorem** (`Digraph.IsTournament.exists_regular_super_tournament_on_sum`, `Digraph.IsTournament.exists_regular_super_tournament`): embedding any finite nonempty tournament `H` of order `p` with `i(H) ≤ m` and `Odd (p + m)` as an induced subtournament of a regular tournament on `V ⊕ Fin m` via Hakimi's criterion.
5. **Canonical regular, almost regular, and parity-obstruction witnesses** on `Fin 2`, `Fin 3`, and `Fin 4`.

**Main declarations**

- `Digraph.irregularity`, `Digraph.IsRegularTournament`, `Digraph.IsAlmostRegularTournament`
- `Digraph.IsTournament.odd_card_add_irregularity`, `Digraph.IsTournament.irregularity_le_iff_two_mul_outDegree`, `Digraph.IsTournament.irregularity_le_iff_two_mul_inDegree`
- `Digraph.IsTournament.exists_two_mul_inDegree_le_and_ge`, `Digraph.IsTournament.exists_two_mul_outDegree_le_and_ge`, `Digraph.IsRegularTournament.exists_card_eq_two_mul_add_one`, `Digraph.IsTournament.exists_two_mul_inDegree_strict_of_not_regular`, `Digraph.IsTournament.exists_two_mul_outDegree_strict_of_not_regular`, `Digraph.IsAlmostRegularTournament.exists_card_eq_two_mul_and_degree_count`, `Digraph.IsTournament.isAlmostRegularTournament_of_forall_two_mul_lt_card_add_one`, `Digraph.IsTournament.isRegularTournament_of_forall_two_mul_inDegree_lt`, `Digraph.IsTournament.isRegularTournament_of_forall_two_mul_outDegree_lt`
- `Digraph.IsRegularTournament.exists_three_cycle_arc`
- `Digraph.IsTournament.exists_regular_super_tournament_on_sum`, `Digraph.IsTournament.exists_regular_super_tournament`
- `Digraph.isRegularTournament_cycTournamentFinThree`, `Digraph.almostRegularFinFour`, `Digraph.isAlmostRegularTournament_almostRegularFinFour`, `Digraph.finFourSourceOverCycThree`, `Digraph.not_exists_regular_tournament_fin_two`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for tournament irregularity, regular and almost-regular tournaments, cyclic-triangle arc coverage, and Moon's regular embedding theorem via Hakimi's criterion. (58 declarations; Hakimi 1965; Kendall & Smith 1940; Moon 1966)

**Sources**: [Moon 1968](https://openalex.org/W356477583), *Topics on Tournaments*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [West 2004](https://openalex.org/W415832010), *Introduction to Graph Theory*; [Hakimi 1965](https://doi.org/10.1016/0016-0032(65)90340-6), *On the degrees of the vertices of a directed graph*; [Kendall & Smith 1940](https://doi.org/10.1093/biomet/31.3-4.324), *On the method of paired comparisons*; [Moon 1966](https://doi.org/10.4153/cmb-1966-038-7), *On Subtournaments of a Tournament*


### Minimum-Semidegree Thresholds, Directed Cuts, and Rotational Tournaments

`PaperLib.Combinatorics.Digraph.TournamentSemidegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/TournamentSemidegree.lean) · 59 public theorems · 3 definitions · 930 lines

This module develops finiteness-free Hamiltonicity (`Digraph.IsHamiltonian`), directed cuts (`Digraph.IsDirectedCut`), tournament subset degree-sum identities, the sharp minimum-semidegree threshold `⌊(|V| + 2) / 4⌋` (and linear `(3 / 10) * |V|` bound) for strong connectivity and Hamiltonicity of finite tournaments, and regular rotational tournaments (`Digraph.rotationalTournament`) together with their disjoint-join sharpness witnesses:

1. **Universe-polymorphic Hamiltonicity and Moon–Camion equivalence**: `Digraph.IsHamiltonian` defined without `[Fintype V]` or `[DecidableEq V]` via a spanning `Digraph.IsDirectedCycle`, bridged on `[Fintype V]` to `Digraph.HasDirectedHamiltonCycle` (`isHamiltonian_iff_hasDirectedHamiltonCycle`), with monotonicity, isomorphism and converse invariance (`Iso.isHamiltonian_iff`, `isHamiltonian_reverse_iff`), strong connectivity (`IsHamiltonian.isStronglyConnected`), small-order obstructions, and the Moon–Camion equivalence `IsTournament.isHamiltonian_iff_isStronglyConnected` for `3 ≤ Fintype.card V`.
2. **Directed cuts and tournament subset degree-sum identities**: `Digraph.IsDirectedCut` without `[DecidableEq V]` or `[Fintype V]`, converse symmetry, exact characterization `not_isStronglyConnected_iff_exists_isDirectedCut` on finite vertex types, and tournament arc-count and outdegree/indegree sum identities over single subsets, two-part partitions, three-part partitions, and directed cuts.
3. **Minimum-semidegree thresholds for tournaments**: strong connectivity (`IsTournament.isStronglyConnected_of_div_four_le_minSemidegree`) and Hamiltonicity (`IsTournament.isHamiltonian_of_div_four_le_minSemidegree` for `2 ≤ Fintype.card V`) under `(Fintype.card V + 2) / 4 ≤ D.minSemidegree`, plus the `[Nonempty V]`-guarded linear criteria `IsTournament.isStronglyConnected_of_three_div_ten_le_minSemidegree` and `IsTournament.isHamiltonian_of_three_div_ten_le_minSemidegree` under `(3 / 10 : ℝ) * Fintype.card V ≤ D.minSemidegree`.
4. **Regular rotational tournaments and sharpness of `⌊(|V| + 2) / 4⌋`**: `Digraph.rotationalTournament k` on `Fin (2 * k + 1)` with uniform outdegree, indegree, and minimum semidegree `k`, strong connectivity for all `k`, Hamiltonicity for `1 ≤ k`, degree and non-strong-connectivity laws for `Digraph.dijoin`, and the extremal `4 * k + 2`-vertex tournaments `(rotationalTournament k).dijoin (rotationalTournament k)` with `minSemidegree = k = ((4 * k + 2) + 2) / 4 - 1` that are neither strongly connected nor Hamiltonian.

**Main declarations**

- `Digraph.IsHamiltonian`, `Digraph.isHamiltonian_iff_hasDirectedHamiltonCycle`, `Digraph.Iso.isHamiltonian_iff`, `Digraph.isHamiltonian_reverse_iff`, `Digraph.IsHamiltonian.isStronglyConnected`, `Digraph.not_isHamiltonian_of_isEmpty`, `Digraph.IsLoopless.not_isHamiltonian_of_subsingleton`, `Digraph.IsOriented.not_isHamiltonian_of_card_le_two`, `Digraph.IsTournament.not_isHamiltonian_of_card_le_two`, `Digraph.IsTournament.isHamiltonian_iff_isStronglyConnected`
- `Digraph.IsDirectedCut`, `Digraph.isDirectedCut_iff`, `Digraph.isDirectedCut_reverse_iff`, `Digraph.not_isStronglyConnected_iff_exists_isDirectedCut`, `Digraph.IsTournament.arcCountBetween_self_eq_choose_two`, `Digraph.IsTournament.sum_outDegree_eq_choose_two_add_arcCountBetween`, `Digraph.IsTournament.sum_inDegree_eq_choose_two_add_arcCountBetween`, `Digraph.IsTournament.sum_inDegree_eq_choose_two_add_arcCountBetween_three`, `Digraph.IsTournament.sum_outDegree_eq_choose_two_add_arcCountBetween_three`, `Digraph.IsTournament.sum_outDegree_eq_choose_two_of_isDirectedCut`, `Digraph.IsTournament.sum_inDegree_eq_choose_two_of_isDirectedCut`
- `Digraph.IsTournament.isStronglyConnected_of_div_four_le_minSemidegree`, `Digraph.IsTournament.isHamiltonian_of_div_four_le_minSemidegree`, `Digraph.IsTournament.isStronglyConnected_of_three_div_ten_le_minSemidegree`, `Digraph.IsTournament.isHamiltonian_of_three_div_ten_le_minSemidegree`
- `Digraph.rotationalTournament`, `Digraph.isTournament_rotationalTournament`, `Digraph.outDegree_rotationalTournament`, `Digraph.inDegree_rotationalTournament`, `Digraph.minSemidegree_rotationalTournament`, `Digraph.isHamiltonian_rotationalTournament`, `Digraph.dijoin_rotationalTournament_sharpness`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for finiteness-free Hamiltonicity, directed cuts, sharp minimum-semidegree thresholds in tournaments, and rotational tournaments. (59 declarations; Thomassen 1980; Jackson 1981; Moon 1966)

**Sources**: [Moon 1968](https://openalex.org/W356477583), *Topics on Tournaments*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Bondy & Murty 2008](https://openalex.org/W2611093227), *Graph Theory*; [Thomassen 1980](https://doi.org/10.1016/0095-8956(80)90061-1), *Hamiltonian-connected tournaments*; [Jackson 1981](https://doi.org/10.1002/jgt.3190050204), *Long paths and cycles in oriented graphs*; [Moon 1966](https://doi.org/10.4153/cmb-1966-038-7), *On Subtournaments of a Tournament*


### Van der Woude's Transfer-Matrix Generic Rank Theorem on Digraphs

`PaperLib.Combinatorics.Digraph.TransferGenericRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/TransferGenericRank.lean) · 7 public theorems · 1 definitions · 743 lines

This module establishes the achievability and generic-rank half of **Van der Woude's transfer-matrix rank theorem** for transfer resolvents `((1 - G)⁻¹)_{I, J}` of digraph-supported matrices:

1. **Nilpotent disjoint-path achievability witness**: over every field `K`, there exists a `D`-supported matrix `G` (supported on the arcs of a maximum vertex-disjoint `J`–`I` path family) with `(1 - G).det = 1` attaining exact rank `D.maxVertexDisjointPaths J I` (`Digraph.exists_supported_nilpotent_rank_inv_one_sub_eq`).
2. **Symbolic and polynomial generic rank theorems**: the rational function field generic rank theorem `Digraph.rank_inv_one_sub_symbolicAdjMatrix_eq` over `FractionRing (MvPolynomial {e : V × V // D.Adj e.1 e.2} K)`, and the nonvanishing polynomial generic rank theorem `Digraph.exists_poly_ne_zero_rank_inv_one_sub_eq` (together with its embedding variant `Digraph.exists_poly_ne_zero_rank_inv_one_sub_embedding_eq`), holding over *every* field `K` (including finite fields).
3. **Concrete `Fin 4` witnesses**: a cyclic bottleneck witness (`D.Adj 0 1 ∧ D.Adj 1 0`, rank `1 < 2`), an accidental-cancellation witness (`D.IsMatrixSupported G` with `rank < 2`), and an off-support sharpness witness (`¬ D.IsMatrixSupported G` with `rank > 1`).

**Main results**

- `Digraph.exists_supported_nilpotent_rank_inv_one_sub_eq`
- `Digraph.rank_inv_one_sub_symbolicAdjMatrix_eq`
- `Digraph.exists_poly_ne_zero_rank_inv_one_sub_eq`, `Digraph.exists_poly_ne_zero_rank_inv_one_sub_embedding_eq`
- `Digraph.exists_fin_four_cyclic_rank_inv_one_sub_eq_maxVertexDisjointPaths`, `Digraph.exists_fin_four_supported_rank_lt_maxVertexDisjointPaths`, `Digraph.exists_fin_four_unsupported_rank_gt_maxVertexDisjointPaths`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for achievability and generic rank in van der Woude's transfer-matrix rank theorem for digraph-supported matrices. (7 declarations; van der Woude 1991)

**Sources**: [Murota 2009](https://doi.org/10.1007/978-3-642-03994-2), *Matrices and Matroids for Systems Analysis*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [van der Woude 1991](https://doi.org/10.1007/bf02551379), *A graph-theoretic characterization for the rank of the transfer matrix of a structured system*


### Digraph Transfer-Matrix Support, Vertex-Disjoint Path Capacity, and Upper Bound

`PaperLib.Combinatorics.Digraph.TransferMatrixRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/TransferMatrixRank.lean) · 34 public theorems · 4 definitions · 419 lines

This module develops the foundational graph-theoretic and linear-algebraic machinery for transfer resolvents `((1 - G)⁻¹)_{I, J}` of digraph-supported matrices:

1. **Matrix support and symbolic adjacency**: `Digraph.IsMatrixSupported` (`G i j = 0` whenever `¬ D.Adj j i`, so `G i j` carries the weight of arc `j → i`), `Digraph.arcWeightMatrix`, and `Digraph.symbolicAdjMatrix` over `MvPolynomial {e : V × V // D.Adj e.1 e.2} K`.
2. **Vertex-disjoint path capacity and Menger duality**: `Digraph.maxVertexDisjointPaths` with full `sSup`/cardinal/separator APIs via `TauCeti`'s set-to-set Menger theorem (`TauCeti.exists_paths_setSeparator_card_eq`).
3. **Van der Woude's unconditional upper bound**: for every field `K`, finite digraph `D : Digraph V`, and `D`-supported matrix `G` with `IsUnit (1 - G).det`, `(((1 - G)⁻¹)_{I, J}).rank ≤ D.maxVertexDisjointPaths J I` (`Digraph.rank_inv_one_sub_submatrix_le` and `Digraph.rank_inv_one_sub_submatrix_embedding_le`), proved via Fiedler–Markham nullity (`Matrix.rank_inv_submatrix_le_of_partition_eq_zero`) on the reachability-from-`J`-avoiding-`X` partition around a minimum `J`–`I` separator `X`.

**Main declarations**

- `Digraph.IsMatrixSupported`, `Digraph.arcWeightMatrix`, `Digraph.symbolicAdjMatrix`
- `Digraph.maxVertexDisjointPaths`, `Digraph.exists_vertexDisjointPaths_eq`, `Digraph.le_maxVertexDisjointPaths_iff`, `Digraph.exists_separator_card_eq_maxVertexDisjointPaths`
- `Digraph.rank_inv_one_sub_submatrix_le`, `Digraph.rank_inv_one_sub_submatrix_embedding_le`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for digraph-supported transfer resolvents, vertex-disjoint path capacity, and separator rank upper bounds. (34 declarations; van der Woude 1991)

**Sources**: [Murota 2009](https://doi.org/10.1007/978-3-642-03994-2), *Matrices and Matroids for Systems Analysis*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [van der Woude 1991](https://doi.org/10.1007/bf02551379), *A graph-theoretic characterization for the rank of the transfer matrix of a structured system*


### Transitive Reductions of Partial Orders and Directed Graphs

`PaperLib.Combinatorics.Digraph.TransitiveReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/TransitiveReduction.lean) · 59 public theorems · 11 definitions · 1,148 lines

This module develops the order-theoretic and digraph-theoretic theory of transitive reductions on arbitrary, interval-finite, countable, and finite carriers, together with computable finite approximations and stabilization on monotone exhaustions:

1. **Transitive reductions on partial orders (`Order.IsTransitiveReduction`)**: characterization `Order.isTransitiveReduction_iff_covBy_and_transGen` showing that any transitive reduction of `(· < ·)` equals the cover relation `(· ⋖ ·)`; existence and uniqueness `Order.existsUnique_isTransitiveReduction_of_isIntervalFinite` on interval-finite partial orders (`Order.IsIntervalFinite`); nonexistence `Order.not_exists_isTransitiveReduction_of_denselyOrdered` on nontrivial densely ordered partial orders; and existence of maximal cover chains `Order.exists_maximal_covBy_chain_of_isIntervalFinite`.
2. **Digraph reachability and transitive reductions (`Digraph.IsDigraphTransitiveReduction`)**: reflexive-transitive reachability `Digraph.Reachable` and positive-length reachability `Digraph.StrictReach`; subdigraph transitive reductions `Digraph.IsDigraphTransitiveReduction`, converse invariance `Digraph.isDigraphTransitiveReduction_reverse`, uniqueness of the cover digraph `Digraph.isDigraphTransitiveReduction_lt_covBy_of_isIntervalFinite`, and the edge-removability characterization `Digraph.reachable_deleteEdge_iff_exists_between` for `Digraph.deleteEdge`.
3. **Bounded walk lengths, minimal edges, and countable topological sorting**: uniform walk-length bounds `Digraph.IsBoundedWalkLength`, acyclicity and maximal walks `Digraph.exists_maximal_arrowWalk_of_boundedWalkLength`, unique transitive reductions via non-bypassable arcs `Digraph.minimalEdges`, pointwise stabilization on monotone exhaustions `Digraph.adj_minimalEdges_iff_eventually_of_iSup`, and rational topological labelings `Digraph.exists_rat_labeling_of_isAcyclic` on countable acyclic digraphs.
4. **Computable finite reduction and stabilization**: Boolean bounded-step reachability `Digraph.reachBool`, the computable candidate subdigraph `Digraph.finiteCandidateReduction` coinciding with `Digraph.minimalEdges`, finiteness reflection `Digraph.arcSet_finite_of_isDigraphTransitiveReduction_of_arcSet_finite`, and finite-stage stabilization `Digraph.stabilization_of_iSup_of_finite_transitiveReduction` and `Digraph.stabilization_finiteCandidateReduction_of_exhaustion`.

**Main declarations**

- `Order.IsTransitiveReduction`, `Order.IsIntervalFinite`, `Order.isTransitiveReduction_iff_covBy_and_transGen`, `Order.transGen_covBy_eq_lt_of_isIntervalFinite`, `Order.existsUnique_isTransitiveReduction_of_isIntervalFinite`, `Order.not_exists_isTransitiveReduction_of_denselyOrdered`, `Order.exists_maximal_covBy_chain_of_isIntervalFinite`
- `Digraph.Reachable`, `Digraph.StrictReach`, `Digraph.IsDigraphTransitiveReduction`, `Digraph.isDigraphTransitiveReduction_reverse`, `Digraph.isDigraphTransitiveReduction_lt_covBy_of_isIntervalFinite`
- `Digraph.deleteEdge`, `Digraph.reachable_deleteEdge_iff_exists_between`
- `Digraph.IsBoundedWalkLength`, `Digraph.isAcyclic_of_isBoundedWalkLength`, `Digraph.exists_maximal_arrowWalk_of_boundedWalkLength`
- `Digraph.minimalEdges`, `Digraph.minimalEdges_isDigraphTransitiveReduction_of_boundedWalkLength`, `Digraph.existsUnique_isDigraphTransitiveReduction_of_boundedWalkLength`
- `Digraph.reachable_iSup_iff_exists`, `Digraph.existsUnique_isDigraphTransitiveReduction_of_iSup_of_boundedWalkLength`, `Digraph.adj_minimalEdges_iff_eventually_of_iSup`
- `Digraph.exists_rat_labeling_of_isAcyclic`
- `Digraph.reachBool`, `Digraph.reachBool_card_iff_reachable`, `Digraph.finiteCandidateReduction`, `Digraph.finiteCandidateReduction_eq_minimalEdges`, `Digraph.finiteCandidateReduction_isDigraphTransitiveReduction`, `Digraph.arcSet_finite_of_isDigraphTransitiveReduction_of_arcSet_finite`, `Digraph.stabilization_of_iSup_of_finite_transitiveReduction`, `Digraph.stabilization_finiteCandidateReduction_of_exhaustion`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for transitive reductions of partial orders and directed graphs on interval-finite, countable, and finite carriers. (59 declarations; Dilworth 1950; Mirsky 1971; Stanley 1974)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Berge 1973](https://doi.org/10.1016/s0924-6509(09)x7013-3), *Graphs and Hypergraphs*; [Dilworth 1950](https://doi.org/10.2307/1969503), *A Decomposition Theorem for Partially Ordered Sets*; [Mirsky 1971](https://doi.org/10.1080/00029890.1971.11992886), *A Dual of Dilworth's Decomposition Theorem*; [Stanley 1974](https://doi.org/10.1090/s0002-9939-1974-0351928-7), *Enumeration of Posets Generated by Disjoint Unions and Ordinal Sums*


### Transitivity Modulators, Arc Modifications, and Bidirectional Cliques in Digraphs

`PaperLib.Combinatorics.Digraph.TransitivityModulator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/TransitivityModulator.lean) · 65 public theorems · 18 definitions · 784 lines

Under standard Lean axioms, this module develops the structural theory of transitive directed graphs (`Digraph V`), bidirectional cliques, strongly connected components, vertex-deletion transitivity modulators, and arc-modification sets towards transitivity:

1. **Transitivity and induced subdigraphs**: `PaperLib.Digraph.IsTransitive` is hereditary under passing to induced subdigraphs `PaperLib.Digraph.induce` and vertex deletions `PaperLib.Digraph.deleteVerts`.
2. **Bidirectional cliques and strongly connected components**: on any transitive digraph, bidirectional cliques coincide with mutually reachable vertex sets (`PaperLib.Digraph.isBidirectionalClique_iff_isMutuallyReachable`), so strongly connected components coincide with inclusion-maximal bidirectional cliques (`PaperLib.Digraph.isSCC_iff_maximal_isBidirectionalClique`).
3. **Transitivity modulators and arc-modification sets**: `PaperLib.Digraph.IsTransitivityModulator`, `PaperLib.Digraph.modifyArcs`, `PaperLib.Digraph.IsArcModificationSet`, `PaperLib.Digraph.IsArcAdditionSet`, and `PaperLib.Digraph.IsInherentTransitivityModulator`, together with the unique minimum arc-addition set `PaperLib.Digraph.transClosureMissingArcs` and the finite distance inequalities `PaperLib.Digraph.transitivityVertexDeletionDist_le_two_mul_arcModDist` and `PaperLib.Digraph.transitivityArcModDist_le_arcAddDist`.
4. **Twin and cluster structure outside an inherent transitivity modulator**: in any induced subgraph of `G.toSimpleGraphStrict`, adjacent vertices outside an inherent modulator `B` are true twins (`PaperLib.Digraph.trueTwins_of_isInherentTransitivityModulator`), every vertex in `B` has neighbors in at most one white connected component (`PaperLib.Digraph.adj_of_common_neighbor_of_isInherentTransitivityModulator`), and under pure arc-additions every vertex outside `B` is universal in its connected component (`PaperLib.Digraph.adj_of_reachable_of_isArcAdditionSet`).

**Main definitions**

- `PaperLib.Digraph.induce`, `PaperLib.Digraph.deleteVerts`: induced subdigraph and vertex deletion.
- `PaperLib.Digraph.IsTransitive`: transitivity of the arc relation of a `Digraph`.
- `PaperLib.Digraph.IsBidirectionalClique`, `PaperLib.Digraph.Reaches`, `PaperLib.Digraph.IsMutuallyReachable`, `PaperLib.Digraph.IsSCC`: bidirectional cliques, directed reachability, and strongly connected components.
- `PaperLib.Digraph.IsTransitivityModulator`, `PaperLib.Digraph.modifyArcs`, `PaperLib.Digraph.IsArcModificationSet`, `PaperLib.Digraph.IsArcAdditionSet`, `PaperLib.Digraph.IsInherentTransitivityModulator`, `PaperLib.Digraph.arcEndpoints`, `PaperLib.Digraph.transClosureMissingArcs`: modulator and arc-editing predicates and canonical transitive-closure completion.
- `PaperLib.Digraph.transitivityVertexDeletionDist`, `PaperLib.Digraph.transitivityArcModDist`, `PaperLib.Digraph.transitivityArcAddDist`: minimum vertex-deletion, arc-modification, and arc-addition distances to transitivity on finite digraphs.

**Main results**

- `PaperLib.Digraph.IsTransitive.induce`, `PaperLib.Digraph.IsTransitive.deleteVerts`, `PaperLib.Digraph.IsTransitive.deleteSingleton`: transitivity is closed under vertex deletion.
- `PaperLib.Digraph.isBidirectionalClique_iff_isMutuallyReachable`, `PaperLib.Digraph.isSCC_iff_maximal_isBidirectionalClique`: characterization of bidirectional cliques and strongly connected components in transitive digraphs.
- `PaperLib.Digraph.isArcAdditionSet_transClosureMissingArcs`, `PaperLib.Digraph.transClosureMissingArcs_subset_of_isArcAdditionSet`: optimality of the transitive-closure arc-addition set.
- `PaperLib.Digraph.transitivityVertexDeletionDist_le_two_mul_arcModDist`, `PaperLib.Digraph.transitivityArcModDist_le_arcAddDist`: distance inequalities.
- `PaperLib.Digraph.trueTwins_of_isInherentTransitivityModulator`, `PaperLib.Digraph.adj_of_common_neighbor_of_isInherentTransitivityModulator`, `PaperLib.Digraph.adj_of_reachable_of_isArcAdditionSet`: twin, cluster, and universality theorems.

**Sources**: [Weller, Komusiewicz, Niedermeier & Uhlmann 2011](https://doi.org/10.1016/j.jcss.2011.07.001), *On making directed graphs transitive*; [Tarjan 1972](https://doi.org/10.1137/0201010), *Depth-First Search and Linear Graph Algorithms*


### Cyclic Triangle Counting, Moon's Formula, and Fox–Sudakov Triangle Supersaturation

`PaperLib.Combinatorics.Digraph.TriangleSupersaturation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/TriangleSupersaturation.lean) · 42 public theorems · 3 definitions · 923 lines

This module develops quantitative cyclic-triangle counting in directed graphs and tournaments, Moon's classical outdegree formula, and Fox–Sudakov's (2008) quadratic feedback-arc supersaturation bound:

1. **Cyclic triangle counting**: `Digraph.cyclicTriangleFinset`, `Digraph.cyclicTriangleCount`, and `Digraph.orderedCyclicTriangleFinset`, with `Set.ncard` agreement, `⊥`/converse/`Iso`/ `mapEquiv` invariance, tournament transitivity/acyclicity equivalence, and the `3`-to-`1` oriented identity `(D.orderedCyclicTriangleFinset).card = 3 * D.cyclicTriangleCount`.
2. **Moon's cyclic triangle formula**: for any finite tournament `T` on `V`, `T.cyclicTriangleCount + ∑ v : V, (T.outDegree v).choose 2 = (Fintype.card V).choose 3` (`Digraph.IsTournament.cyclicTriangleCount_eq`), and its quadratic score-deviation identity `2 * T.cyclicTriangleCount = ∑ i, (a_i^2 - s_i^2)` for `a_i = |V| - 1 - i`.
3. **Abel/Karamata majorization, span bound, and Fox–Sudakov Lemma 1.3**: ordering vertices by non-increasing outdegree, identifying prefix deficits `∑_{i < k} (a_i - s_i)` with cut backward-arc counts `back(k)`, applying discrete Abel summation to bound `∑_{(i,j) ∈ B} (j - i) ≤ 2 * T.cyclicTriangleCount`, proving the combinatorial span bound `B.card ^ 2 ≤ 4 * N * ∑_{(i,j) ∈ B} (j - i)`, and deducing Fox–Sudakov's tournament triangle supersaturation and removal bounds.
4. **Non-vacuity witnesses on `Fin 3`**: exact values on `Digraph.cycTournamentFinThree` (`1, 1`) and `Digraph.ofLinearOrder (inferInstance : LinearOrder (Fin 3))` (`0, 0`).

**Main declarations**

- `Digraph.cyclicTriangleFinset`, `Digraph.cyclicTriangleCount`, `Digraph.orderedCyclicTriangleFinset`, `Digraph.IsOriented.card_orderedCyclicTriangleFinset_eq`, `Digraph.IsTournament.cyclicTriangleCount_eq_zero_iff_isTrans`
- `Digraph.IsTournament.cyclicTriangleCount_add_sum_outDegree_choose_two`, `Digraph.IsTournament.cyclicTriangleCount_eq`, `Digraph.IsTournament.two_mul_cyclicTriangleCount_eq_sum_sq_sub`
- `Digraph.exists_equiv_fin_antitone_outDegree`, `Digraph.abel_summation_prefix_diff`, `Digraph.IsTournament.prefix_sum_sub_outDegree_eq_card_backward`, `Digraph.IsTournament.sum_span_backwardArc_le_two_mul_cyclicTriangleCount`, `Digraph.card_sq_le_four_mul_sum_sub`, `Digraph.IsTournament.feedbackArcNumber_sq_le_eight_mul_card_mul_cyclicTriangleCount`, `Digraph.IsTournament.card_cyclicTriangles_ge_of_feedbackArcNumber_gt`, `Digraph.IsTournament.feedbackArcNumber_le_of_cyclicTriangleCount_lt`
- `Digraph.cyclicTriangleCount_cycTournamentFinThree`, `Digraph.feedbackArcNumber_cycTournamentFinThree`, `Digraph.exists_fin_three_triangle_supersaturation_witnesses`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for cyclic triangle counting, Kendall-Babington Smith and Moon's outdegree formula, and Fox-Sudakov quadratic feedback-arc supersaturation. (42 declarations; Kendall & Smith 1940; Fox & Sudakov 2008; Razborov 2008)

**Sources**: [Moon 1968](https://openalex.org/W356477583), *Topics on Tournaments*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Kendall & Smith 1940](https://doi.org/10.1093/biomet/31.3-4.324), *On the method of paired comparisons*; [Fox & Sudakov 2008](https://doi.org/10.1016/j.jcta.2008.04.003), *Unavoidable patterns*; [Razborov 2008](https://doi.org/10.1017/s0963548308009085), *On the Minimal Density of Triangles in Graphs*


### Neighborhood Equivalence and Twin-Free Digraphs

`PaperLib.Combinatorics.Digraph.Twin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/Twin.lean) · 62 public theorems · 7 definitions · 442 lines

This module develops out-neighborhood and in-neighborhood equivalence relations, their induced vertex equivalence classes, twin-free digraphs, and digraph isomorphism transport on arbitrary (possibly looped, empty, or infinite) vertex types `V`.

**Main declarations**

- `Digraph.SameOutNeighbor`, `Digraph.SameInNeighbor`, `Digraph.SameNeighbor`, `Digraph.equivalence_sameOutNeighbor`, `Digraph.equivalence_sameInNeighbor`, `Digraph.equivalence_sameNeighbor`
- `Digraph.outEquivClass`, `Digraph.inEquivClass`, `Digraph.outEquivClass_eq_iff`, `Digraph.inEquivClass_eq_iff`, `Digraph.disjoint_or_eq_outEquivClass`, `Digraph.disjoint_or_eq_inEquivClass`
- `Digraph.IsTwinFree`, `Digraph.isTwinFree_iff_sameNeighbor_eq`, `Digraph.isTwinFree_iff_inter_eq_singleton`, `Digraph.isTwinFree_reverse_iff`
- `Digraph.Iso.image_outNeighborSet`, `Digraph.Iso.image_inNeighborSet`, `Digraph.Iso.sameOutNeighbor_iff`, `Digraph.Iso.sameInNeighbor_iff`, `Digraph.Iso.sameNeighbor_iff`, `Digraph.Iso.image_outEquivClass`, `Digraph.Iso.image_inEquivClass`, `Digraph.Iso.isTwinFree_iff`, `Digraph.Iso.toPermHom`, `Digraph.Iso.injective_toPermHom`
- `Digraph.exists_fin_two_isTwinFree`, `Digraph.exists_fin_two_not_isTwinFree`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for out-neighborhood and in-neighborhood twin equivalence relations, twin classes, and twin-free digraphs. (62 declarations; Sumner 1973; Gallai 1967; McConnell & de Montgolfier 2004)

**Sources**: [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Bondy & Murty 2008](https://openalex.org/W2611093227), *Graph Theory*; [Sumner 1973](https://doi.org/10.1016/0012-365x(73)90109-x), *Point determination in graphs*; [Gallai 1967](https://doi.org/10.1007/bf02020961), *Transitiv orientierbare Graphen*; [McConnell & de Montgolfier 2004](https://doi.org/10.1016/j.dam.2004.02.017), *Linear-time modular decomposition of directed graphs*


### 2-Dipath Colorings, Directed Squares, and Weak-Component Locality

`PaperLib.Combinatorics.Digraph.TwoDipathColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/TwoDipathColoring.lean) · 94 public theorems · 8 definitions · 786 lines

Flags: 1 formalization caveat · states conjecture(s)

This module develops $2$-dipath vertex colorings and $2$-dipath chromatic numbers for directed graphs (`Digraph V`) on arbitrary and finite vertex types, building on `PaperLib.Combinatorics.Digraph.OrientedColoring`:

1. **$2$-dipath colorings and the directed square**: `Digraph.IsTwoDipathColoring`, `Digraph.twoDipathGraph`, `Digraph.TwoDipathColorable`, `Digraph.twoDipathEchromaticNumber`, and `Digraph.twoDipathChromaticNumber`, together with proper-coloring equivalence on `D.twoDipathGraph` for oriented digraphs (`Digraph.IsOriented.isTwoDipathColoring_iff_twoDipathGraph`, `Digraph.IsOriented.twoDipathColorable_iff_colorable_twoDipathGraph`), homomorphism pullback, monotonicity, converse invariance, and disjoint-union factorization (`Digraph.twoDipathColorable_sum_iff`).
2. **Comparison $\chi_2 \le \chi_o$ and weak-component locality**: `Digraph.IsOrientedColoring.isTwoDipathColoring`, `Digraph.twoDipathEchromaticNumber_le_orientedEchromaticNumber`, `Digraph.IsOriented.twoDipathChromaticNumber_le_orientedChromaticNumber`, and the weakly-connected-component characterizations `Digraph.twoDipathColorable_iff_forall_wcc`, `Digraph.twoDipathEchromaticNumber_eq_iSup_wcc`, and `Digraph.IsOriented.twoDipathChromaticNumber_eq_sup_wcc`.
3. **Concrete `[Nontrivial]` witnesses and component-locality separation**: `Digraph.twoDipathChromaticNumber_cycTournamentFinThree`, `Digraph.dipathFinFour`, `Digraph.twoDipathNotOrientedExample` ($T_3 \sqcup P_4$), and `Digraph.separation_twoDipathNotOrientedExample`, witnessing $\chi_2 = 3 < 4 = \chi_o$ and strict failure of weak-component locality for $\chi_o$.
4. **Open quadratic lower-bound conjecture on bounded-degeneracy classes**: `Digraph.BoundedDegeneracyOrientedLowerBoundConjecture` (Clow and Stacho, 2026).

**Main declarations**

- `Digraph.IsTwoDipathColoring`, `Digraph.twoDipathGraph`, `Digraph.TwoDipathColorable`, `Digraph.twoDipathEchromaticNumber`, `Digraph.twoDipathChromaticNumber`
- `Digraph.IsOrientedColoring.isTwoDipathColoring`, `Digraph.OrientedColorable.twoDipathColorable`, `Digraph.twoDipathEchromaticNumber_le_orientedEchromaticNumber`, `Digraph.IsOriented.twoDipathChromaticNumber_eq_sup_wcc`
- `Digraph.twoDipathChromaticNumber_cycTournamentFinThree`, `Digraph.dipathFinFour`, `Digraph.chromaticNumbers_dipathFinFour`, `Digraph.twoDipathNotOrientedExample`, `Digraph.separation_twoDipathNotOrientedExample`, `Digraph.exists_fin_two_twoDipathColoring_boundary_witnesses`
- `Digraph.BoundedDegeneracyOrientedLowerBoundConjecture`

**Literature-linked results**

- *conjecture, close match* — Formulates the open bounded-degeneracy quadratic lower-bound conjecture (`Digraph.BoundedDegeneracyOrientedLowerBoundConjecture`) relating the oriented chromatic number and the square of the two-dipath chromatic number on bounded-degeneracy oriented digraphs. (1 declaration; Sopena 1997; Kostochka, Sopena & Zhu 1997)
- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for 2-dipath vertex colorings, directed squares, weak-component locality, and oriented chromatic bounds. (94 declarations; Sopena 1997; Kostochka, Sopena & Zhu 1997)

**Sources**: [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [West 2004](https://openalex.org/W415832010), *Introduction to Graph Theory*; [Sopena 1997](https://doi.org/10.1002/(sici)1097-0118(199707)25:3<191::aid-jgt3>3.0.co;2-g), *The chromatic number of oriented graphs*; [Kostochka, Sopena & Zhu 1997](https://doi.org/10.1002/(sici)1097-0118(199704)24:4<331::aid-jgt5>3.0.co;2-p), *Acyclic and oriented chromatic numbers of graphs*


### Unilateral Connectivity, Directed Walk Counting, and Adjacency-Matrix Criteria

`PaperLib.Combinatorics.Digraph.Unilateral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/Unilateral.lean) · 51 public theorems · 4 definitions · 761 lines

This module develops unilateral connectivity (`Digraph.IsUnilateral`), simple directed-path characterizations, finite root existence, acyclic Hamilton-path duality, fixed-length directed walk enumeration, and adjacency-matrix power criteria for directed graphs (`Digraph V`, permitting self-loops unless excluded explicitly):

1. **Unilateral connectivity, simple directed paths, and connectivity hierarchy**: `Digraph.IsUnilateral` (pairwise one-way reachability along `Relation.ReflTransGen D.Adj`), loop-elimination equivalence `Digraph.reflTransGen_iff_exists_isDirectedPathFromTo` and `Digraph.isUnilateral_iff_exists_isDirectedPathFromTo`, closure under spanning superdigraphs, converse (`Digraph.isUnilateral_reverse_iff`), and digraph isomorphisms (`Digraph.Iso.isUnilateral_iff`, `Digraph.isUnilateral_mapEquiv_iff`), implications from strong connectivity, tournaments, and directed Hamilton paths, implications to `toSimpleGraphInclusive.Preconnected` / `Connected` and finite nonempty quasi-strong connectivity (`Digraph.IsUnilateral.isQuasiStronglyConnected`), and the finite nonempty acyclic equivalence `Digraph.IsAcyclic.isUnilateral_iff_hasDirectedHamiltonPath`.
2. **Fixed-length walk lists, adjacency-matrix powers, and finite unilaterality criteria**: the classical `Finset` of `t`-step vertex walk lists `Digraph.finsetWalkLists` and its canonical equivalence `Digraph.arrowWalkLengthEquiv` with length-`t` `TauCeti.ArrowWalk`s; the semiring walk-counting power identity `Digraph.adjMatrix_pow_apply_eq_card_walkLists` and positivity criterion `Digraph.adjMatrix_pow_nat_pos_iff`; the truncated power-sum characterizations `Digraph.reflTransGen_iff_sum_adjMatrix_pow_pos_of_ne`, `Digraph.isUnilateral_iff_sum_adjMatrix_pow_pos`, and `Digraph.isUnilateral_fin_iff_sum_adjMatrix_pow_pos`; and the strict upper-triangular specializations `Digraph.adjMatrix_pow_apply_eq_zero_of_le`, `Digraph.isUnilateral_iff_sum_adjMatrix_pow_pos_of_lt`, and `Digraph.isUnilateral_fin_iff_sum_adjMatrix_pow_pos_of_lt`.
3. **Three-vertex separation witnesses**: `Digraph.directedPathFinThree` (`0 → 1 → 2`, acyclic with a directed Hamilton path and unilateral, yet not strongly connected), `Digraph.outStarFinThree` (quasi-strongly connected and weakly connected, yet not unilateral), and `Digraph.outStarFinThree.reverse` (weakly connected, yet not quasi-strongly connected), establishing strictness of the four-level finite connectivity hierarchy (`Digraph.strict_connectivity_hierarchy_finThree`).

**Main declarations**

- `Digraph.IsUnilateral`, `Digraph.isUnilateral_iff`, `Digraph.isUnilateral_iff_forall_reflTransGen`
- `Digraph.reflTransGen_iff_exists_isDirectedPathFromTo`, `Digraph.isUnilateral_iff_exists_isDirectedPathFromTo`
- `Digraph.IsStronglyConnected.isUnilateral`, `Digraph.IsUnilateral.mono`, `Digraph.isUnilateral_reverse_iff`, `Digraph.Iso.isUnilateral_iff`, `Digraph.isUnilateral_mapEquiv_iff`, `Digraph.IsUnilateral.preconnected`, `Digraph.IsUnilateral.connected`, `Digraph.IsTournament.isUnilateral`, `Digraph.HasDirectedHamiltonPath.isUnilateral`, `Digraph.IsUnilateral.isQuasiStronglyConnected`, `Digraph.IsAcyclic.isUnilateral_iff_hasDirectedHamiltonPath`
- `Digraph.finsetWalkLists`, `Digraph.mem_finsetWalkLists_iff`, `Digraph.arrowWalkLengthEquiv`, `Digraph.adjMatrix_pow_apply_eq_card_walkLists`, `Digraph.adjMatrix_pow_nat_pos_iff`, `Digraph.reflTransGen_iff_sum_adjMatrix_pow_pos_of_ne`, `Digraph.isUnilateral_iff_sum_adjMatrix_pow_pos`, `Digraph.isUnilateral_fin_iff_sum_adjMatrix_pow_pos`, `Digraph.adjMatrix_pow_apply_eq_zero_of_le`, `Digraph.isUnilateral_iff_sum_adjMatrix_pow_pos_of_lt`, `Digraph.isUnilateral_fin_iff_sum_adjMatrix_pow_pos_of_lt`
- `Digraph.directedPathFinThree`, `Digraph.isUnilateral_directedPathFinThree`, `Digraph.not_isStronglyConnected_directedPathFinThree`, `Digraph.not_isUnilateral_outStarFinThree`, `Digraph.strict_connectivity_hierarchy_finThree`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for unilateral connectivity, simple directed-path characterizations, acyclic Hamilton-path duality, and adjacency-matrix power criteria. (51 declarations; Brualdi 2009; Landau 1953)

**Sources**: [Harary, Norman & Cartwright 1965](https://openalex.org/W2065482951), *Structural Models: An Introduction to the Theory of Directed Graphs*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Brualdi 2009](https://doi.org/10.1016/j.laa.2009.02.033), *Spectra of digraphs*; [Landau 1953](https://doi.org/10.1007/bf02476378), *On dominance relations and the structure of animal societies: III The condition for a score structure*


### Upset Tournaments and Moon's Strong Subtournament Deletion Lemma

`PaperLib.Combinatorics.Digraph.UpsetTournament` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/UpsetTournament.lean) · 15 public theorems · 2 definitions · 640 lines

This module formalizes path reversal (`Digraph.reversePath`), upset tournaments (`Digraph.IsUpsetTournament`), their converse and isomorphism invariance, their score sequence `(1, 1, 2, ..., n - 2, n - 2)`, their cyclic-triangle count `|V| - 2`, strong connectivity, proper-subset outdegree sum lower bounds, Moon's strong subtournament vertex-deletion lemma, and a finite non-vacuity witness on `Fin 3`.

**Public declarations** (extracted from source; the module docstring lists none)

`reversePath`, `reversePath_def`, `IsTournament.reversePath`, `IsTournament.reversePath_adj_iff_of_isDirectedPath`, `IsUpsetTournament`, `isUpsetTournament_def`, `IsUpsetTournament.isTournament`, `IsUpsetTournament.three_le_card`, `isUpsetTournament_reverse_iff`, `Iso.isUpsetTournament_iff`, `IsUpsetTournament.outDegree_score_seq`, `IsUpsetTournament.sortedOutDegreeSeq`, `IsUpsetTournament.cyclicTriangleCount_eq`, `IsUpsetTournament.isStronglyConnected`, `IsUpsetTournament.sum_outDegree_ge`, `IsTournament.exists_vertex_delete_isStronglyConnected`, `exists_fin_three_isUpsetTournament_witness`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for upset tournaments, characteristic score sequences, cyclic-triangle counts, and Moon's strong subtournament vertex-deletion lemma. (15 declarations; Poet & Shader 1998; Moon 1966; Landau 1953)

**Sources**: [Moon 1968](https://openalex.org/W356477583), *Topics on Tournaments*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Poet & Shader 1998](https://doi.org/10.37236/1362), *Short Score Certificates for Upset Tournaments*; [Moon 1966](https://doi.org/10.4153/cmb-1966-038-7), *On Subtournaments of a Tournament*; [Landau 1953](https://doi.org/10.1007/bf02476378), *On dominance relations and the structure of animal societies: III The condition for a score structure*


### Vertex Pushing and Vertex-Transitive Push Invariance on Digraphs

`PaperLib.Combinatorics.Digraph.VertexPush` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/VertexPush.lean) · 36 public theorems · 3 definitions · 330 lines

Flags: 1 formalization caveat

This module develops the local vertex-pushing operation `Digraph.pushVertex` (reversing every arc incident with a chosen vertex `v`) and its basepoint-selected counterpart `Digraph.pushed` on arbitrary and finite vertex types, building on `PaperLib.Combinatorics.Digraph.Boundary` and `PaperLib.Combinatorics.HypergraphRegularity.AbsorbingHamiltonicity`:

1. **Local vertex pushing (`Digraph.pushVertex`)**: decidable adjacency, endpoint evaluation lemmas, involutive and injective algebra (`pushVertex_pushVertex`, `pushVertex_involutive`, `pushVertex_injective`), commutation with global converse `Digraph.reverse`, preservation and reflection of `toSimpleGraphInclusive`, `IsLoopless`, `IsOriented`, and `IsOrientationOf`, induced subdigraph invariance away from `v` (`induce_pushVertex_of_notMem`), and isomorphism functoriality (`Iso.pushVertex`).
2. **Vertex-transitive push independence and degree calculus (`Digraph.pushed`)**: isomorphism of `D.pushVertex u` and `D.pushVertex v` on vertex-transitive digraphs, unconditional out- and in-neighborhood swaps at `v` (`outNeighborSet_pushVertex_self`, `inNeighborSet_pushVertex_self`), unconditional finite degree swaps (`outDegree_pushVertex_self`, `inDegree_pushVertex_self`) and total arc-count invariance (`arcCount_pushVertex`), plus `IsVertexTransitive.pushed_iso_pushVertex` and `IsVertexTransitive.hasDirectedHamiltonCycle_pushed_iff`.
3. **Concrete positive and negative witnesses on `Fin 3`**: `directedCycle_three_pushVertex_witness` shows that `directedCycle 3` is vertex-transitive, oriented, and Hamiltonian, whereas pushing at `0` (or taking `pushed`) preserves orientation and arc count `3` while giving vertex `1` indegree `0` and destroying directed Hamiltonicity.

**Main declarations**

- `Digraph.pushVertex`, `Digraph.pushVertex_def`, `Digraph.pushVertex_adj`, `Digraph.instDecidableRelPushVertexAdj`, `Digraph.pushVertex_pushVertex`, `Digraph.pushVertex_involutive`, `Digraph.pushVertex_injective`, `Digraph.reverse_pushVertex`, `Digraph.toSimpleGraphInclusive_pushVertex`, `Digraph.isLoopless_pushVertex_iff`, `Digraph.isOriented_pushVertex_iff`, `Digraph.isOrientationOf_pushVertex_iff`, `Digraph.induce_pushVertex_of_notMem`, `Digraph.Iso.pushVertex`, `Digraph.IsVertexTransitive.pushVertex_iso`
- `Digraph.outNeighborSet_pushVertex_self`, `Digraph.inNeighborSet_pushVertex_self`, `Digraph.outDegree_pushVertex_self`, `Digraph.inDegree_pushVertex_self`, `Digraph.arcCount_pushVertex`
- `Digraph.pushed`, `Digraph.pushed_def`, `Digraph.pushed_eq_pushVertex`, `Digraph.pushed_eq_self_of_isEmpty`, `Digraph.isLoopless_pushed_iff`, `Digraph.isOriented_pushed_iff`, `Digraph.arcCount_pushed`, `Digraph.IsVertexTransitive.pushed_iso_pushVertex`, `Digraph.IsVertexTransitive.hasDirectedHamiltonCycle_pushed_iff`
- `Digraph.directedCycle_three_pushVertex_witness`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for local vertex-pushing arc reversals and push invariance on vertex-transitive digraphs. (36 declarations; Pretzel 1986; Fisher & Ryan 1995)

**Sources**: [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Moon 1968](https://openalex.org/W356477583), *Topics on Tournaments*; [Pretzel 1986](https://doi.org/10.1007/bf00390104), *On reorienting graphs by pushing down maximal vertices*; [Fisher & Ryan 1995](https://doi.org/10.1002/jgt.3190190208), *Tournament games and positive tournaments*


### Counting Directed Walks of Prescribed Length and Adjacency Matrix Powers

`PaperLib.Combinatorics.Digraph.WalkCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/WalkCounting.lean) · 28 public theorems · 4 definitions · 538 lines

This module develops combinatorial walk counting for directed graphs (`Digraph V`, permitting self-loops unless excluded explicitly) on finite vertex types, bridging `TauCeti.ArrowWalk D.AdjHom` with powers of the directed adjacency matrix `D.adjMatrix R`:

1. **Finite sets of length-$k$ directed walks**: recursive construction of `Digraph.finsetWalkLength` via right-step extension (`ArrowWalk.cons`), membership characterization `Digraph.mem_finsetWalkLength_iff`, `Fintype` instances on fixed-length `ArrowWalk` subtypes, base-case/step cardinality formulas, and support criteria.
2. **Adjacency matrix power--walk identity**: matrix entry identity `(D.adjMatrix R ^ k) u v = (Fintype.card {p : TauCeti.ArrowWalk D.AdjHom u v // p.length = k} :` `R)` over any semiring `R` (`Digraph.adjMatrix_pow_apply_eq_card_walk`), trace formulas for closed walks, nonvanishing/uniqueness equivalences over `CharZero` semirings (`Digraph.adjMatrix_pow_apply_ne_zero_iff_exists_arrowWalk`, `Digraph.adjMatrix_pow_apply_eq_one_iff_existsUnique_arrowWalk`), and $\mathbb{N}$-cast transfer.
3. **Isomorphism transport**: `Digraph.Iso.reindex_adjMatrix`, `Digraph.Iso.reindex_adjMatrix_pow`, walk equivalences `Digraph.Iso.mapArrowWalkEquiv` and `Digraph.Iso.mapArrowWalkLengthEquiv`, and walk-count preservation.
4. **Finite witnesses on three vertices**: directed $3$-cycle (`Digraph.finThreeCycle`) and empty-digraph witnesses verifying positive, zero, and unique walk counts cleanly.

**Main declarations**

- `Digraph.finsetWalkLength`, `Digraph.mem_finsetWalkLength_iff`, `Digraph.coe_finsetWalkLength`, `Digraph.fintypeSubtypeArrowWalkLength`, `Digraph.card_subtype_arrowWalk_length_eq`
- `Digraph.adjMatrix_pow_apply_eq_card_finsetWalkLength`, `Digraph.adjMatrix_pow_apply_eq_card_walk`, `Digraph.adjMatrix_pow_apply_nat_eq_card`, `Digraph.natCast_adjMatrix_pow`, `Digraph.trace_adjMatrix_pow_eq_sum_card_closedWalks`, `Digraph.adjMatrix_pow_apply_ne_zero_iff_exists_arrowWalk`, `Digraph.adjMatrix_pow_apply_eq_one_iff_existsUnique_arrowWalk`
- `Digraph.Iso.reindex_adjMatrix`, `Digraph.Iso.reindex_adjMatrix_pow`, `Digraph.Iso.mapArrowWalkEquiv`, `Digraph.Iso.mapArrowWalkLengthEquiv`, `Digraph.Iso.card_finsetWalkLength_eq`
- `Digraph.finThreeCycle`, `Digraph.adjMatrix_pow_three_finThreeCycle_self`, `Digraph.adjMatrix_pow_two_finThreeCycle_self`, `Digraph.finsetWalkLength_bot`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for combinatorial enumeration of prescribed-length directed walks and powers of the directed adjacency matrix. (28 declarations; Brualdi 2009)

**Sources**: [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Cvetković, Doob & Sachs 1995](https://openalex.org/W1589331344), *Spectra of Graphs: Theory and Application*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Brualdi 2009](https://doi.org/10.1016/j.laa.2009.02.033), *Spectra of digraphs*


### Walk-Pair-Free Digraphs and Extremal Blow-Up Families

`PaperLib.Combinatorics.Digraph.WalkPairExtremal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/WalkPairExtremal.lean) · 56 public theorems · 15 definitions · 1,446 lines

This module develops general graph-theoretic and extremal foundations for directed graphs (`_root_.Digraph V`, permitting self-loops unless excluded explicitly) avoiding pairs of distinct walks of fixed length sharing both endpoints, arbitrary-length terminal-walk uniqueness, Turán-type extremal sizes and sets, and bipartite and transitive tripartite blow-up constructions. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Walk-pair-free digraphs (`PaperLib.Digraph.IsWalkPairFree`, `PaperLib.Digraph.IsWalkPairDigraph`)**: the property `IsWalkPairFree D k` that `D` has at most one directed walk of length `k` between any two vertices, base cases (`k = 0` and `⊥`), heredity under `Digraph.Copy`, spanning subdigraph inclusion, induced subdigraphs, and `Digraph.Iso`, and equivalence with avoiding every finite digraph in `IsWalkPairDigraph k` (`PaperLib.Digraph.isWalkPairFree_iff_forall_isFree`).
2. **Unique terminal walks (`PaperLib.Digraph.HasUniqueTerminalWalk`)**: uniqueness of directed walks of arbitrary length `k : ℕ` sharing a terminal vertex, base cases, `IsWalkPairFree` consequence, heredity under `Digraph.Copy`, spanning subdigraphs, induced subdigraphs, and `Digraph.Iso`, characterizations at lengths `1` and `2`, and inheritance of `HasUniqueTerminalWalk (D.induce (D.outNeighborSet v₀)) k` from `IsWalkPairFree D (k + 1)`.
3. **Extremal function and extremal family (`PaperLib.Digraph.extremalWalkFreeSize`, `PaperLib.Digraph.extremalWalkFreeSet`)**: maximum arc count over `Fin n` and extremal set over arbitrary finite vertex types `V`, with existence, pairwise domination (`PaperLib.Digraph.mem_extremalWalkFreeSet_iff_forall_le`), `Digraph.IsExtremal` bridge, and isomorphism invariance.
4. **Directed blow-ups and extremal blow-up-plus-arc families (`PaperLib.Digraph.bipartiteBlowup`, `PaperLib.Digraph.transitiveTripartiteBlowup`, `PaperLib.Digraph.IsBipartiteBlowupPlusSourceArc`, `PaperLib.Digraph.balancedBipartiteBlowupPlusSourceArcSet`, `PaperLib.Digraph.balancedTripartiteBlowupPlusMiddleArcSet`)**: arc counts, looplessness, canonical `Digraph.Iso` bridges to `Digraph.directedPathFin` and `Digraph.transitiveTournament`, length-`2` terminal-walk uniqueness and exact arc counts for bipartite blow-ups with one source-part arc, and `IsWalkPairFree · 3`, exact arc counts, extremal lower bound `n ^ 2 / 3 + 1 ≤ extremalWalkFreeSize n 3`, and the sharp loopless existence threshold `4 ≤ Fintype.card V` for balanced transitive tripartite blow-ups with one middle-part arc.

**Main definitions**

- `PaperLib.Digraph.IsWalkPairFree`, `PaperLib.Digraph.IsWalkPairDigraph`
- `PaperLib.Digraph.HasUniqueTerminalWalk`
- `PaperLib.Digraph.extremalWalkFreeSize`, `PaperLib.Digraph.extremalWalkFreeSet`
- `PaperLib.Digraph.bipartiteBlowup`, `PaperLib.Digraph.bipartiteBlowupIsoBlowUp`, `PaperLib.Digraph.transitiveTripartiteBlowup`, `PaperLib.Digraph.transitiveTripartiteBlowupIsoBlowUp`
- `PaperLib.Digraph.IsBipartiteBlowupPlusSourceArc`, `PaperLib.Digraph.balancedBipartiteBlowupPlusSourceArcSet`, `PaperLib.Digraph.balancedTripartiteBlowupPlusMiddleArcSet`

**Main results**

- `PaperLib.Digraph.arcCount_eq_partition_add`, `PaperLib.Digraph.arcCount_induce_eq_arcCountBetween`
- `PaperLib.Digraph.isWalkPairFree_iff`, `PaperLib.Digraph.isWalkPairFree_zero`, `PaperLib.Digraph.isWalkPairFree_bot`, `PaperLib.Digraph.IsWalkPairFree.of_copy`, `PaperLib.Digraph.IsWalkPairFree.anti`, `PaperLib.Digraph.IsWalkPairFree.induce`, `PaperLib.Digraph.Iso.isWalkPairFree_iff`, `PaperLib.Digraph.isWalkPairDigraph_iff`, `PaperLib.Digraph.isWalkPairFree_iff_forall_isFree`
- `PaperLib.Digraph.hasUniqueTerminalWalk_iff`, `PaperLib.Digraph.hasUniqueTerminalWalk_zero`, `PaperLib.Digraph.hasUniqueTerminalWalk_bot`, `PaperLib.Digraph.HasUniqueTerminalWalk.isWalkPairFree`, `PaperLib.Digraph.HasUniqueTerminalWalk.of_copy`, `PaperLib.Digraph.HasUniqueTerminalWalk.anti`, `PaperLib.Digraph.HasUniqueTerminalWalk.induce`, `PaperLib.Digraph.Iso.hasUniqueTerminalWalk_iff`, `PaperLib.Digraph.hasUniqueTerminalWalk_one_iff`, `PaperLib.Digraph.hasUniqueTerminalWalk_two_iff_triple`, `PaperLib.Digraph.IsWalkPairFree.induce_outNeighborSet_hasUniqueTerminalWalk`
- `PaperLib.Digraph.arcCount_le_extremalWalkFreeSize`, `PaperLib.Digraph.le_extremalWalkFreeSize_of_exists`, `PaperLib.Digraph.exists_isWalkPairFree_arcCount_eq_extremalWalkFreeSize`, `PaperLib.Digraph.extremalWalkFreeSize_le_iff`, `PaperLib.Digraph.mem_extremalWalkFreeSet_iff`, `PaperLib.Digraph.mem_extremalWalkFreeSet_iff_forall_le`, `PaperLib.Digraph.mem_extremalWalkFreeSet_iff_isExtremal`, `PaperLib.Digraph.Iso.mem_extremalWalkFreeSet_iff`, `PaperLib.Digraph.exists_mem_extremalWalkFreeSet`
- `PaperLib.Digraph.bipartiteBlowup_adj`, `PaperLib.Digraph.arcCount_bipartiteBlowup`, `PaperLib.Digraph.isLoopless_bipartiteBlowup_of_disjoint`, `PaperLib.Digraph.transitiveTripartiteBlowup_adj`, `PaperLib.Digraph.arcCount_transitiveTripartiteBlowup`, `PaperLib.Digraph.isLoopless_transitiveTripartiteBlowup`
- `PaperLib.Digraph.isBipartiteBlowupPlusSourceArc_iff`, `PaperLib.Digraph.isBipartiteBlowupPlusSourceArc_iff_union`, `PaperLib.Digraph.IsBipartiteBlowupPlusSourceArc.arcCount_eq`, `PaperLib.Digraph.IsBipartiteBlowupPlusSourceArc.hasUniqueTerminalWalk_two`, `PaperLib.Digraph.Iso.isBipartiteBlowupPlusSourceArc_transport`, `PaperLib.Digraph.mem_balancedBipartiteBlowupPlusSourceArcSet_iff`, `PaperLib.Digraph.mem_balancedBipartiteBlowupPlusSourceArcSet_iff_exists_iso`, `PaperLib.Digraph.Iso.mem_balancedBipartiteBlowupPlusSourceArcSet_iff`, `PaperLib.Digraph.hasUniqueTerminalWalk_two_of_mem_balancedBipartiteBlowupPlusSourceArcSet`, `PaperLib.Digraph.arcCount_of_mem_balancedBipartiteBlowupPlusSourceArcSet`, `PaperLib.Digraph.exists_isLoopless_mem_balancedBipartiteBlowupPlusSourceArcSet_iff`
- `PaperLib.Digraph.mem_balancedTripartiteBlowupPlusMiddleArcSet_iff`, `PaperLib.Digraph.mem_balancedTripartiteBlowupPlusMiddleArcSet_iff_union`, `PaperLib.Digraph.Iso.mem_balancedTripartiteBlowupPlusMiddleArcSet_iff`, `PaperLib.Digraph.IsWalkPairFree.of_mem_balancedTripartiteBlowupPlusMiddleArcSet`, `PaperLib.Digraph.arcCount_of_mem_balancedTripartiteBlowupPlusMiddleArcSet`, `PaperLib.Digraph.le_extremalWalkFreeSize_three`, `PaperLib.Digraph.exists_isLoopless_mem_balancedTripartiteBlowupPlusMiddleArcSet`, `PaperLib.Digraph.exists_isLoopless_mem_balancedTripartiteBlowupPlusMiddleArcSet_iff`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for walk-pair-free digraphs with unique fixed-length walks and extremal bipartite and transitive tripartite blow-up constructions. (56 declarations; Knuth 1970; Shen 2000)

**Sources**: [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Knuth 1970](https://doi.org/10.1016/s0021-9800(70)80032-1), *Notes on central groupoids*; [Shen 2000](https://doi.org/10.1016/s0012-365x(99)00323-4), *On the girth of digraphs*


### Chordality of Weakly Quasi-Transitive and Extended Semicomplete Digraphs

`PaperLib.Combinatorics.Digraph.WeaklyQuasiTransitive.Chordal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/WeaklyQuasiTransitive/Chordal.lean) · 17 public theorems · 0 definitions · 652 lines

This module establishes the forbidden-subdigraph characterization of chordal finite loopless weakly quasi-transitive digraphs (`Digraph.IsWeaklyQuasiTransitive`), together with its specializations to quasi-transitive and extended semicomplete digraphs and the recovery of Golumbic's characterization of chordal graphs:

1. **Substitution di-simpliciality and chordal-substitution obstruction**: `Digraph.IsDiSimplicial.subst_of_forall_symm_complete` proves that if `j` is di-simplicial in `D`, `x` is di-simplicial in `H j`, and every neighbor `i ≠ j` joined to `j` by a symmetric arc in `D` has complete fiber `H i` (modulo loops), then `⟨j, x⟩` is di-simplicial in `D.subst H`; `Digraph.IsDiSimplicial.subst_of_forall_subsingleton` and `Digraph.IsDiSimplicial.subst_of_isOriented` are immediate corollaries. Conversely, `Digraph.symmPart_isDiSimplicial_of_subst_isChordal_symmPart` shows that if `(D.subst H).symmPart` is chordal and `H i` has two vertices not joined by a symmetric arc, then `i` is di-simplicial in `D.symmPart`.
2. **Single-fiber avoidance**: `Digraph.IsWeaklyQuasiTransitive.exists_isDiSimplicial_not_symmPart_adj` shows that in any finite nonempty loopless weakly quasi-transitive chordal digraph `D`, every vertex `s₀` that is di-simplicial in `D.symmPart` admits a di-simplicial vertex `v` of `D` not joined to `s₀` by a symmetric arc.
3. **Chordality characterizations**: `Digraph.IsWeaklyQuasiTransitive.exists_isDiSimplicial` and `Digraph.IsWeaklyQuasiTransitive.isChordal_iff` prove that a finite loopless weakly quasi-transitive digraph `D` is chordal if and only if `D.symmPart` is chordal and `D` is free of the four Meister–Telle forbidden semicomplete subdigraphs. Specializing yields `Digraph.IsQuasiTransitive.isChordal_iff` and `Digraph.IsExtendedSemicomplete.isChordal_iff`.
4. **Symmetric digraphs and Golumbic's theorem**: `Digraph.not_isSymmetric_forbiddenSemA`, `Digraph.not_isSymmetric_forbiddenSemB`, `Digraph.not_isSymmetric_forbiddenSemC`, and `Digraph.not_isSymmetric_cycTournamentFinThree` verify non-symmetry of the four forbidden subdigraphs, and `Digraph.simpleGraph_isChordal_iff_no_induced_cycle_four_le_of_wqt` recovers Golumbic's induced-cycle characterization of chordal simple graphs from the weakly quasi-transitive characterization.
5. **Finite sharpness and separation witnesses**: `Digraph.isChordal_wqtStrictFinFive`, `Digraph.subst_diSimplicial_sharpness_witnesses`, and `Digraph.exists_wqt_chordal_and_non_chordal_witnesses`.

**Main declarations**

- `Digraph.IsDiSimplicial.subst_of_forall_symm_complete`, `Digraph.IsDiSimplicial.subst_of_forall_subsingleton`, `Digraph.IsDiSimplicial.subst_of_isOriented`, `Digraph.symmPart_isDiSimplicial_of_subst_isChordal_symmPart`
- `Digraph.IsWeaklyQuasiTransitive.exists_isDiSimplicial_not_symmPart_adj`
- `Digraph.IsWeaklyQuasiTransitive.exists_isDiSimplicial`, `Digraph.IsWeaklyQuasiTransitive.isChordal_iff`, `Digraph.IsQuasiTransitive.isChordal_iff`, `Digraph.IsExtendedSemicomplete.isChordal_iff`
- `Digraph.not_isSymmetric_forbiddenSemA`, `Digraph.not_isSymmetric_forbiddenSemB`, `Digraph.not_isSymmetric_forbiddenSemC`, `Digraph.not_isSymmetric_cycTournamentFinThree`, `Digraph.simpleGraph_isChordal_iff_no_induced_cycle_four_le_of_wqt`
- `Digraph.isChordal_wqtStrictFinFive`, `Digraph.subst_diSimplicial_sharpness_witnesses`, `Digraph.exists_wqt_chordal_and_non_chordal_witnesses`

**Literature-linked results**

- *theorem, exact match* — Substitution di-simpliciality, single-fiber avoidance, Huang-Ye forbidden-subdigraph characterization of chordal weakly quasi-transitive, quasi-transitive, and extended semicomplete digraphs, and recovery of chordal graph characterization. (17 declarations; Huang & Ye 2021; Bang-Jensen & Huang 1995; Dirac 1961)

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Huang & Ye 2021](https://doi.org/10.1016/j.disc.2021.112362), *Chordality of locally semicomplete and weakly quasi-transitive digraphs*; [Bang-Jensen & Huang 1995](https://doi.org/10.1002/jgt.3190200205), *Quasi-transitive digraphs*; [Dirac 1961](https://doi.org/10.1007/bf02992776), *On rigid circuit graphs*


### Modular Decomposition and Generative Characterization of Weakly Quasi-Transitive Digraphs

`PaperLib.Combinatorics.Digraph.WeaklyQuasiTransitive.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/WeaklyQuasiTransitive/Decomposition.lean) · 16 public theorems · 11 definitions · 1,097 lines

This module establishes the modular decomposition and inductive generative characterization of finite weakly quasi-transitive digraphs (`Digraph.IsWeaklyQuasiTransitive`):

1. **Generative class (`Digraph.WeaklyQuasiTransitiveGen`, $\mathcal{W}$)**: the smallest class of digraphs (on arbitrary vertex types) containing all transitive oriented graphs, all semicomplete digraphs, and all symmetric digraphs, and closed under unconditional generalized digraph substitution `D.subst H` and digraph isomorphism `D.Iso E`; unconditional soundness (`WeaklyQuasiTransitiveGen.isWeaklyQuasiTransitive`), inclusion of `QuasiTransitiveGen` and extended semicomplete digraphs, arc-reversal and isomorphism closure, and empty/complete/subsingleton base cases.
2. **Nontrivial module theorem (`IsWeaklyQuasiTransitive.exists_isNontrivialModule`)**: every weakly quasi-transitive digraph (on an arbitrary, possibly infinite, vertex type) that is neither quasi-transitive nor symmetric (without requiring looplessness) admits a nontrivial module `S : Set V`, constructed across four regimes (`M₁` complement component inside the symmetric neighborhood, `M₂` and `M₄` oriented-path components of `D.asymPart.toSimpleGraphInclusive`, and `M₃` inductive closure).
3. **Finite characterization (`weaklyQuasiTransitiveGen_iff_isWeaklyQuasiTransitive`)**: on finite vertex types, a digraph belongs to `WeaklyQuasiTransitiveGen` if and only if it is weakly quasi-transitive, proved via `moduleContractIso` and strong vertex-count induction, together with concrete finite separation witnesses (`wqtStrictFinFive`, `cycleGraph 5`, and `directedCycle 4`).

**Main declarations**

- `Digraph.WeaklyQuasiTransitiveGen`
- `Digraph.WeaklyQuasiTransitiveGen.isWeaklyQuasiTransitive`, `Digraph.QuasiTransitiveGen.weaklyQuasiTransitiveGen`, `Digraph.WeaklyQuasiTransitiveGen.reverse`, `Digraph.weaklyQuasiTransitiveGen_reverse_iff`, `Digraph.Iso.weaklyQuasiTransitiveGen_iff`
- `Digraph.IsTransitiveOriented.weaklyQuasiTransitiveGen`, `Digraph.IsSemicomplete.weaklyQuasiTransitiveGen`, `Digraph.IsSymmetric.weaklyQuasiTransitiveGen`, `Digraph.IsExtendedSemicomplete.weaklyQuasiTransitiveGen`, `Digraph.weaklyQuasiTransitiveGen_bot`, `Digraph.weaklyQuasiTransitiveGen_top`, `Digraph.weaklyQuasiTransitiveGen_of_subsingleton`
- `Digraph.IsWeaklyQuasiTransitive.exists_isNontrivialModule`
- `Digraph.IsWeaklyQuasiTransitive.weaklyQuasiTransitiveGen`, `Digraph.weaklyQuasiTransitiveGen_iff_isWeaklyQuasiTransitive`, `Digraph.exists_wqt_decomposition_witnesses`

**Literature-linked results**

- *theorem, exact match* — Nontrivial module existence for non-symmetric non-quasi-transitive weakly quasi-transitive digraphs and coincidence of `WeaklyQuasiTransitiveGen` with finite weakly quasi-transitive digraphs. (16 declarations; Huang & Ye 2021; Bang-Jensen & Huang 1995; Galeana-Sánchez & Hernández-Cruz 2018)

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Huang & Ye 2021](https://doi.org/10.1016/j.disc.2021.112362), *Chordality of locally semicomplete and weakly quasi-transitive digraphs*; [Galeana-Sánchez & Hernández-Cruz 2018](https://doi.org/10.1007/978-3-319-71840-8_8), *Quasi-Transitive Digraphs and Their Extensions*; [Bang-Jensen & Huang 1995](https://doi.org/10.1002/jgt.3190200205), *Quasi-transitive digraphs*


### Weakly Quasi-Transitive and Extended Semicomplete Digraphs: Definitions and Basic Algebra

`PaperLib.Combinatorics.Digraph.WeaklyQuasiTransitive.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/WeaklyQuasiTransitive/Defs.lean) · 42 public theorems · 4 definitions · 654 lines

This module introduces *asynchronous neighbors* (`Digraph.AreAsyncNeighbors`), *weakly quasi-transitive digraphs* (`Digraph.IsWeaklyQuasiTransitive`), and *extended semicomplete digraphs* (`Digraph.IsExtendedSemicomplete`), establishing their basic closure laws and inclusion hierarchy relative to quasi-transitive, transitive oriented, semicomplete, and symmetric digraphs:

1. **Asynchronous neighbors (`Digraph.AreAsyncNeighbors`)**: pairs of neighbors of `v` in `D.toSimpleGraphInclusive` that are not `Digraph.AreSyncNeighbors` of `v`; symmetry, distinctness of endpoints, converse invariance, isomorphism and induced subdigraph functoriality, and explicit adjacency characterization.
2. **Weakly quasi-transitive digraphs (`Digraph.IsWeaklyQuasiTransitive`)**: digraphs in which every pair of asynchronous neighbors of any vertex is adjacent in `D.toSimpleGraphInclusive`; `Decidable` instance, closure under converse, embeddings, induced subdigraphs, isomorphisms, loopless truncation, and unconditional generalized substitution `D.subst H` (without single-vertex restrictions at symmetric arcs).
3. **Extended semicomplete digraphs (`Digraph.IsExtendedSemicomplete`)**: digraphs isomorphic to a substitution `S.subst (fun _ ↦ ⊥)` of independent sets into a semicomplete digraph `S`; universe-polymorphic substitution constructor, non-adjacency equivalence characterization, `Decidable` instance, converse/induced/isomorphism closure, and inclusion into `IsWeaklyQuasiTransitive`.
4. **Containment hierarchy and basic separations**: inclusion of `IsQuasiTransitive`, `IsTransitiveOriented`, `IsSemicomplete`, `IsSymmetric`, and `IsExtendedSemicomplete` inside `IsWeaklyQuasiTransitive`, together with finite separation witnesses showing non-quasi-transitive symmetric and extended semicomplete digraphs.

**Main declarations**

- `Digraph.AreAsyncNeighbors`, `Digraph.areAsyncNeighbors_iff`, `Digraph.AreAsyncNeighbors.symm`, `Digraph.AreAsyncNeighbors.ne`, `Digraph.Iso.areAsyncNeighbors_iff`
- `Digraph.IsWeaklyQuasiTransitive`, `Digraph.isWeaklyQuasiTransitive_iff`, `Digraph.IsWeaklyQuasiTransitive.reverse`, `Digraph.IsWeaklyQuasiTransitive.induce`, `Digraph.Iso.isWeaklyQuasiTransitive_iff`, `Digraph.IsWeaklyQuasiTransitive.loopless`, `Digraph.subst_isWeaklyQuasiTransitive`, `Digraph.isWeaklyQuasiTransitive_subst_iff`
- `Digraph.IsExtendedSemicomplete`, `Digraph.isExtendedSemicomplete_of_iso_subst`, `Digraph.isExtendedSemicomplete_iff_isLoopless_and_nonAdj`, `Digraph.IsExtendedSemicomplete.isLoopless`, `Digraph.IsExtendedSemicomplete.reverse`, `Digraph.IsExtendedSemicomplete.induce`, `Digraph.Iso.isExtendedSemicomplete_iff`, `Digraph.IsSemicomplete.isExtendedSemicomplete`
- `Digraph.IsQuasiTransitive.isWeaklyQuasiTransitive`, `Digraph.IsTransitiveOriented.isWeaklyQuasiTransitive`, `Digraph.IsSemicomplete.isWeaklyQuasiTransitive`, `Digraph.IsSymmetric.isWeaklyQuasiTransitive`, `Digraph.IsExtendedSemicomplete.isWeaklyQuasiTransitive`

**Literature-linked results**

- *theorem, close match* — Converse, induced-subdigraph, and unrestricted substitution closure of weakly quasi-transitive digraphs, independent-set substitution characterization of extended semicomplete digraphs, and containment hierarchy. (42 declarations; Bang-Jensen & Huang 1995; Hernández-Cruz & Galeana-Sánchez 2012; Bang-Jensen, Guo, Gutin & Volkmann 1997; Gallai 1967)

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Bang-Jensen & Huang 1995](https://doi.org/10.1002/jgt.3190200205), *Quasi-transitive digraphs*; [Hernández-Cruz & Galeana-Sánchez 2012](https://doi.org/10.1016/j.disc.2012.05.005), *k-kernels in k-transitive and k-quasi-transitive digraphs*; [Bang-Jensen, Guo, Gutin & Volkmann 1997](https://doi.org/10.1016/s0012-365x(96)00219-1), *A classification of locally semicomplete digraphs*; [Gallai 1967](https://doi.org/10.1007/bf02020961), *Transitiv orientierbare Graphen*


### Weakly Symmetric Digraphs, Component Collapse, and Cut Partitions

`PaperLib.Combinatorics.Digraph.WeaklySymmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/WeaklySymmetric.lean) · 42 public theorems · 3 definitions · 472 lines

This module develops the theory of weakly symmetric directed graphs (`Digraph.IsWeaklySymmetric`) on arbitrary (possibly empty or infinite) vertex types, permitting self-loops:

1. **Definition and walk/simple-path characterizations**: `Digraph.IsWeaklySymmetric` (`∀ ⦃u v : V⦄, D.Adj v u → Relation.ReflTransGen D.Adj u v`), unfolding and `@[simp, grind =]` APIs (`Digraph.isWeaklySymmetric_def`, `Digraph.isWeaklySymmetric_iff`), and equivalences with positive-length transitive reachability (`Digraph.isWeaklySymmetric_iff_transGen`), `TauCeti.ArrowWalk` nonemptiness (`Digraph.isWeaklySymmetric_iff_nonempty_arrowWalk`), simple directed paths (`Digraph.isWeaklySymmetric_iff_exists_isDirectedPathFromTo`), and nonempty vertex-list chains (`Digraph.isWeaklySymmetric_iff_exists_vertexList`).
2. **Structural properties, converse, and isomorphism invariance**: implications from `Digraph.IsSymmetric` and `Digraph.IsStronglyConnected`, verification on `⊥`, `⊤`, `Digraph.diagDigraph`, and `[Subsingleton V]` types, converse invariance (`Digraph.isWeaklySymmetric_reverse_iff`), and transport along digraph isomorphisms and vertex bijections (`Digraph.Iso.isWeaklySymmetric_iff`, `Digraph.isWeaklySymmetric_mapEquiv_iff`).
3. **Component collapse, WCC transport, and cut partitions**: collapse of weakly connected components onto strongly connected components (`Digraph.isWeaklySymmetric_iff_forall_toWCC_eq_toSCC`), strong connectivity from weak symmetry and preconnectivity (`Digraph.IsWeaklySymmetric.isStronglyConnected_of_preconnected`), sink-component and essential-vertex characterizations (`Digraph.IsWeaklySymmetric.isSink_toSCC`, `Digraph.IsWeaklySymmetric.isEssential`, `Digraph.isWeaklySymmetric_iff_forall_isEssential`), strong connectivity of induced subdigraphs on weak components (`Digraph.isWeaklySymmetric_induce_wcc`), isomorphism transport of weak components (`Digraph.Iso.wccEquiv`, `Digraph.Iso.carrier_wccEquiv`), and the two-part cut-crossing characterization of preconnectivity (`Digraph.preconnected_iff_forall_partition`).
4. **Small-order collapse and nontrivial witnesses on `Fin 3`**: equivalence of weak symmetry and symmetry on at most `2` vertices (`Digraph.isWeaklySymmetric_iff_isSymmetric_of_card_le_two`), weak symmetry and non-symmetry of `Digraph.cycleFinThree`, failure of weak symmetry on `Digraph.outStarFinThree`, and the 3-vertex separation witness `Digraph.exists_fin_three_isWeaklySymmetric_and_not_isSymmetric`.

**Main declarations**

- `Digraph.IsWeaklySymmetric`, `Digraph.isWeaklySymmetric_def`, `Digraph.isWeaklySymmetric_iff`, `Digraph.IsWeaklySymmetric.reflTransGen`, `Digraph.isWeaklySymmetric_iff_transGen`, `Digraph.IsWeaklySymmetric.transGen`, `Digraph.isWeaklySymmetric_iff_nonempty_arrowWalk`, `Digraph.isWeaklySymmetric_iff_exists_isDirectedPathFromTo`, `Digraph.reflTransGen_iff_exists_vertexList`, `Digraph.isWeaklySymmetric_iff_exists_vertexList`
- `Digraph.IsSymmetric.isWeaklySymmetric`, `Digraph.IsStronglyConnected.isWeaklySymmetric`, `Digraph.isWeaklySymmetric_bot`, `Digraph.isWeaklySymmetric_top`, `Digraph.isWeaklySymmetric_diagDigraph`, `Digraph.isWeaklySymmetric_of_subsingleton`, `Digraph.isWeaklySymmetric_reverse_iff`, `Digraph.IsWeaklySymmetric.reverse`, `Digraph.Iso.isWeaklySymmetric_iff`, `Digraph.isWeaklySymmetric_mapEquiv_iff`
- `Digraph.isWeaklySymmetric_iff_forall_toWCC_eq_toSCC`, `Digraph.IsWeaklySymmetric.isStronglyConnected_of_preconnected`, `Digraph.isStronglyConnected_iff_isWeaklySymmetric_and_preconnected`, `Digraph.IsWeaklySymmetric.isSink_toSCC`, `Digraph.IsWeaklySymmetric.isSink_scc`, `Digraph.IsWeaklySymmetric.isEssential`, `Digraph.isWeaklySymmetric_iff_forall_isEssential`, `Digraph.isWeaklySymmetric_iff_forall_isSink`, `Digraph.isWeaklySymmetric_induce_wcc`, `Digraph.IsWeaklySymmetric.isStronglyConnected_induce_wcc`
- `Digraph.Iso.toSimpleGraphInclusive`, `Digraph.Iso.toSimpleGraphInclusive_apply`, `Digraph.Iso.toSimpleGraphInclusive_symm_apply`, `Digraph.Iso.toWCC_eq_iff`, `Digraph.Iso.wccEquiv`, `Digraph.Iso.wccEquiv_toWCC`, `Digraph.Iso.wccEquiv_symm_toWCC`, `Digraph.Iso.carrier_wccEquiv`
- `Digraph.preconnected_iff_forall_partition`, `Digraph.IsWeaklySymmetric.isStronglyConnected_iff_forall_partition`
- `Digraph.isWeaklySymmetric_iff_isSymmetric_of_card_le_two`, `Digraph.isWeaklySymmetric_cycleFinThree`, `Digraph.not_isSymmetric_cycleFinThree`, `Digraph.not_isWeaklySymmetric_outStarFinThree`, `Digraph.exists_fin_three_isWeaklySymmetric_and_not_isSymmetric`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for weakly symmetric digraphs, coincidence of strong and weak components, and cut-empty partition characterizations. (42 declarations; Lucchesi & Younger 1978; Gallai 1967)

**Sources**: [Harary, Norman & Cartwright 1965](https://openalex.org/W2065482951), *Structural Models: An Introduction to the Theory of Directed Graphs*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Berge 1973](https://doi.org/10.1016/s0924-6509(09)x7013-3), *Graphs and Hypergraphs*; [Lucchesi & Younger 1978](https://doi.org/10.1112/jlms/s2-17.3.369), *A Minimax Theorem for Directed Graphs*; [Gallai 1967](https://doi.org/10.1007/bf02020961), *Transitiv orientierbare Graphen*


### Weighted Digraphs, Minimal k-Component Entering Forests, and Arc-Replacement Optimality

`PaperLib.Combinatorics.Digraph.WeightedInForest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/WeightedInForest.lean) · 41 public theorems · 7 definitions · 546 lines

This module develops weighted digraphs (`WeightedDigraph V`), spanning `k`-component entering forests (`Digraph.kInForests`), extended-real minimum forest weights `φ^k` (`WeightedDigraph.minForestWeight`), minimal forests (`WeightedDigraph.minKInForests`), restricted weights (`WeightedDigraph.setWeight`), and dual weight/root conservation laws for arc replacement:

1. **Restricted and total weights**:
- `WeightedDigraph.setWeight W G S`: total weight of arcs of `G` outgoing from `S : Set V`.
- `WeightedDigraph.totalWeight W G`: total weight `WeightedDigraph.setWeight W G Set.univ`.
- Partition additivity (`WeightedDigraph.setWeight_add_sdiff`), arc-replacement invariance on inside/outside subsets, and dual weight conservation `WeightedDigraph.totalWeight_arcReplace_add`.
2. **Spanning `k`-component entering forests and minimum weights**:
- `Digraph.kInForests G k`: spanning entering forests in `G` with `k` roots (`F^k`).
- `WeightedDigraph.minForestWeight W k : EReal`: minimum weight `φ^k` of `F^k`, equal to `⊤` (`∞`) when `F^k = ∅` (in particular, `φ^0 = ∞`).
- `WeightedDigraph.minKInForests W k`: family `\tilde{F}^k` of minimum-weight `k`-component entering forests, with nonemptiness whenever `F^k` is nonempty.
3. **Dual optimality under arc replacement**:
- `WeightedDigraph.arcReplace_mem_minKInForests_of_eq`: dual optimality when both forests have the same number of roots in `D`.
- `WeightedDigraph.arcReplace_mem_minKInForests_of_add`: dual optimality when the root count in `D` shifts by `n - m`.
4. **Boundary algebras `k = 1` and `k = |V|`**:
- Trivial bottom algebra for `k = 1` (`Set.univ` is the unique atom when `\tilde{F}^1` is nonempty) and discrete top Boolean algebra for `k = |V|` (every singleton is an atom when `F^{|V|}` is nonempty).

**Public declarations** (extracted from source; the module docstring lists none)

`kInForests`, `WeightedDigraph`, `setWeight`, `totalWeight`, `totalWeight_arcReplace_add`, `kInForestWeightFinset`, `minForestWeight`, `minKInForests`, `minForestWeight_le_of_mem`, `mem_minKInForests_of_le`, `exists_mem_minKInForests_of_nonempty`, `exists_nearest_mem_minKInForests`, `arcReplace_mem_minKInForests_of_eq`, `arcReplace_mem_minKInForests_of_add`, `forestAtoms_one`, `forestAtom_singleton_of_card`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for weighted digraphs, spanning k-component entering forests, minimum forest weights, and arc-replacement optimality. (41 declarations; Chebotarev & Agaev 2002; Chaiken 1982; Edmonds 1967)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Chebotarev & Agaev 2002](https://doi.org/10.1016/s0024-3795(02)00388-9), *Forest matrices around the Laplacian matrix*; [Chaiken 1982](https://doi.org/10.1137/0603033), *A Combinatorial Proof of the All Minors Matrix Tree Theorem*; [Edmonds 1967](https://doi.org/10.6028/jres.071b.032), *Optimum branchings*


### Weighted Digraphs, Out-Laplacians, Weight Balance, and Dirichlet Forms

`PaperLib.Combinatorics.Digraph.WeightedLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/WeightedLaplacian.lean) · 92 public theorems · 12 definitions · 854 lines

Combinatorial and spectral theory of weighted directed graphs modeled directly on square matrices `A : Matrix V V R` (and `Matrix V V ℝ`), reusing `PaperLib.Combinatorics.Digraph.Basic`, `TauCeti.Combinatorics.Digraph.ArrowWalk`, `TauCeti.LinearAlgebra.Matrix.Connected`, and `PaperLib.LinearAlgebra.Matrix.DiagDominant`:

1. Support digraphs, weighted degrees, balance, out-Laplacians, symmetry, reindexing, and cuts.
2. Three-way weight-balance equivalence `Matrix.isWeightBalanced_tfae` (via diagonal dominance).
3. Scalar and inner-product-space Dirichlet identities and `outWeight` energy bounds.
4. Kernel rigidity under strong connectivity (`Matrix.eq_smul_of_mulVec_eq_zero`) and `Fin 3`/`Fin 2` witnesses.

**Main declarations**

- `Matrix.supportDigraph`, `Matrix.IsNonnegWeightMatrix`, `Matrix.outWeight`, `Matrix.inWeight`, `Matrix.IsWeightBalanced`, `Matrix.IsStronglyConnected`, `Matrix.outLaplacian`, `Matrix.symOutLaplacian`
- `Matrix.isStronglyConnected_iff_digraph_isStronglyConnected`, `Matrix.isStronglyConnected_iff_no_cut`, `Matrix.isWeightBalanced_iff_vecMul_one_outLaplacian`, `Matrix.isWeightBalanced_iff_forall_cut_sum_eq`
- `Matrix.isWeightBalanced_of_posSemidef_symOutLaplacian`, `Matrix.isWeightBalanced_tfae`
- `Matrix.sum_inner_dirichlet_eq`, `Matrix.dotProduct_outLaplacian_mulVec_eq_dirichlet`, `Matrix.dotProduct_symOutLaplacian_mulVec_eq_dirichlet`, `Matrix.sum_mul_norm_sub_sq_le_of_isWeightBalanced`, `Matrix.dotProduct_outLaplacian_mulVec_le_two_mul_outWeight`
- `Matrix.eq_const_of_outLaplacian_mulVec_eq_zero`, `Matrix.outLaplacian_mulVec_eq_zero_iff_forall_eq`, `Matrix.symOutLaplacian_mulVec_eq_zero_iff_forall_eq`, `Matrix.dotProduct_outLaplacian_mulVec_eq_zero_iff_forall_eq`, `Matrix.directedCycle3`, `Matrix.undirectedCycle3`, `Matrix.unbalancedCycle3`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for weighted digraph out-Laplacians, weight-balanced matrices, positive semidefinite Dirichlet forms, and kernel characterizations. (92 declarations; Wu 2005; Caughman & Veerman 2006; Mirzaev & Gunawardena 2013; Zelazo & Burger 2014)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Berman & Plemmons 1979](https://doi.org/10.1016/c2013-0-10361-3), *Nonnegative Matrices in the Mathematical Sciences*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Wu 2005](https://doi.org/10.1080/03081080500054810), *Algebraic connectivity of directed graphs*; [Caughman & Veerman 2006](https://doi.org/10.37236/1065), *Kernels of Directed Graph Laplacians*; [Mirzaev & Gunawardena 2013](https://doi.org/10.1007/s11538-013-9884-8), *Laplacian Dynamics on General Graphs*; [Zelazo & Burger 2014](https://doi.org/10.1109/cdc.2014.7039834), *On the definiteness of the weighted Laplacian and its connection to effective resistance*; [Li, Wen, Duan & Ren 2014](https://doi.org/10.1109/tac.2014.2350391), *Designing Fully Distributed Consensus Protocols for Linear Multi-Agent Systems With Directed Graphs*


### Spectral Properties of Symmetric Weighted Out-Laplacians

`PaperLib.Combinatorics.Digraph.WeightedLaplacianSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/WeightedLaplacianSpectrum.lean) · 20 public theorems · 0 definitions · 581 lines

Spectral characterization of the out-Laplacian `A.outLaplacian` and negated Laplacian `-A.outLaplacian` for symmetric nonnegative strongly connected weight matrices `A : Matrix V V ℝ`, combining `WeightedLaplacian` and `ConsensusProjection`. All public declarations live in `namespace PaperLib.Matrix`, and all results are proved unconditionally under standard Lean axioms.

**Main results**

- `IsSymm.isHermitian_outLaplacian`, `IsSymm.isHermitian_neg_outLaplacian`, `IsSymm.posSemidef_outLaplacian`: Hermitianity and positive semidefiniteness of `A.outLaplacian` for symmetric nonnegative weight matrices `A`.
- `IsSymm.secondSmallestEigenvalue_outLaplacian_pos`, `IsSymm.outLaplacian_eigenvalues₀_last_eq_zero`, `IsSymm.outLaplacian_eigenvalues₀_pos_of_lt`: spectral ordering of `A.outLaplacian` with `λ_{|V|-1} = 0` and strictly positive remaining eigenvalues under strong connectivity.
- `IsSymm.neg_outLaplacian_eigenvalues₀_zero_eq_zero`, `IsSymm.neg_outLaplacian_eigenvalues₀_neg_of_pos`, `IsSymm.neg_outLaplacian_eigenvalues_nonpos`, `zero_isRoot_charpoly_neg_outLaplacian`, `IsSymm.not_X_sq_dvd_charpoly_neg_outLaplacian`, `IsSymm.vecMul_one_neg_outLaplacian`, `neg_outLaplacian_mulVec_one`: spectral ordering of `-A.outLaplacian`, left/right constant annihilation, and simplicity of the zero root of `(-A.outLaplacian).charpoly`.
- `IsSymm.outLaplacian_rayleigh_sandwich_of_sum_eq_zero`, `IsSymm.neg_outLaplacian_rayleigh_upper_of_sum_eq_zero`, `IsSymm.kronIdMap_outLaplacian_rayleigh_sandwich_of_sum_eq_zero`, `IsSymm.kronIdMap_outLaplacian_rayleigh_lower`, `IsSymm.norm_kronIdMap_outLaplacian_le`: zero-sum and consensus-projected Rayleigh bounds on `V → ℝ` and `PiLp 2 fun _ : V ↦ E`, plus the Kronecker operator-norm bound.
- `disconnected_symm_three_secondSmallestEigenvalue_eq_zero`, `not_isHermitian_directedCycle3_outLaplacian`: sharpness counterexamples on `Fin 3` showing necessity of strong connectivity and symmetry.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for spectral ordering, simple zero eigenvalue, and algebraic connectivity of symmetric strongly connected weighted out-Laplacians. (20 declarations; Fiedler 1973; Wu 2005; Caughman & Veerman 2006; Mirzaev & Gunawardena 2013)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Cvetković, Doob & Sachs 1995](https://openalex.org/W1589331344), *Spectra of Graphs: Theory and Application*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Fiedler 1973](https://doi.org/10.21136/cmj.1973.101168), *Algebraic connectivity of graphs*; [Wu 2005](https://doi.org/10.1080/03081080500054810), *Algebraic connectivity of directed graphs*; [Caughman & Veerman 2006](https://doi.org/10.37236/1065), *Kernels of Directed Graph Laplacians*; [Mirzaev & Gunawardena 2013](https://doi.org/10.1007/s11538-013-9884-8), *Laplacian Dynamics on General Graphs*


### Weighted Path Decomposition of Nearly Balanced Finite Acyclic Digraphs

`PaperLib.Combinatorics.Digraph.WeightedPathDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/WeightedPathDecomposition.lean) · 36 public theorems · 12 definitions · 1,421 lines

This module establishes the finite weighted acyclic digraph path-decomposition theorem (used in combinatorial optimal-transport and flow-decomposition arguments):

**Main declarations**

- `Digraph.supportDigraph`: the digraph of positive-weight arcs `0 < w u v`.
- `Digraph.WeightedPath`: a weighted simple directed path of length `≥ 1` on `V` (`head`, `tail`, `weight`, `vertices`, `arcs`).
- `Digraph.exists_weightedPath_decomposition`: exact weighted path decomposition of any finite nonnegative weight matrix with acyclic positive support, with exact endpoint imbalance equality `∑_{s_k = v} μ_k = max (out(v) - in(v)) 0` and `∑_{f_k = v} μ_k = max (in(v) - out(v)) 0`.
- `Digraph.exists_weightedPath_decomposition_of_nearlyBalanced`: nearly-balanced decomposition corollary with `≤ ε v`, `≤ (1 / 2) * ∑ v, ε v`, and start/end exclusivity.
- `Digraph.exists_weightedPath_decomposition_strict`: strict `<` upgrade when `[Nonempty V]` and `|∑ u, w u v - ∑ u, w v u| < ε v` for all `v`, preserving start/end exclusivity.
- `Digraph.exists_acyclic_cycle_peeling`: cycle-canceling lemma decomposing any nonnegative finite weight matrix into a finite list of weighted directed cycles plus an acyclic nonnegative residual with identical net balances.
- `Digraph.exists_nontrivial_weightedPath_decomposition_witness`: `[Nontrivial]` concrete witness on `Fin 2` demonstrating tightness (`=`) of the endpoint and half-sum bounds, plus a `Fin 3` DAG witness.
- `Digraph.exists_nontrivial_weightedPath_negative_witness`: `[Nontrivial]` negative witnesses on `Fin 2` for invalid `IsPathIn` and cyclic cycle peeling with nonempty peeled cycles.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for weighted directed path and cycle decompositions of nearly balanced finite acyclic edge-weight flows. (36 declarations; Gale 1959; Aronson 1989; Hoppe & Tardos 2000)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Berman & Plemmons 1979](https://doi.org/10.1016/c2013-0-10361-3), *Nonnegative Matrices in the Mathematical Sciences*; [Gale 1959](https://doi.org/10.1307/mmj/1028998140), *Transient flows in networks.*; [Aronson 1989](https://doi.org/10.1007/bf02216922), *A survey of dynamic network flows*; [Hoppe & Tardos 2000](https://doi.org/10.1287/moor.25.1.36.15211), *The Quickest Transshipment Problem*


### Well-Founded Predecessor Closures, Derivation Depth, and Layer-Prefix Caching

`PaperLib.Combinatorics.Digraph.WellFoundedDepth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/WellFoundedDepth.lean) · 78 public theorems · 9 definitions · 716 lines

Finite backward predecessor closures (`Digraph.predClosure`, `Digraph.truncPredClosure`), induced derivation digraphs (`Digraph.predDigraph`, `Digraph.baseRelDigraph`, `Digraph.truncSubdigraph`), derivation depth (`Digraph.derivationDepth`), acyclicity via `Digraph.IsDepthFunction`, base-monotonicity, reconstruction bounds, depth strata (`Digraph.depthStratum`), layer-prefix caching (`Digraph.layerPrefixCache`), and `Fin 4` diamond witnesses (`Digraph.diamondPred4`) for `{α : Type u}` with `WellFounded fun v u : α ↦ v ∈ pred u`.

**Main declarations**

- `Digraph.predClosure`, `Digraph.truncPredClosure`, `Digraph.predClosure_minimal`, `Digraph.truncPredClosure_union_leaves`, `Digraph.predDigraph`, `Digraph.baseRelDigraph`, `Digraph.truncSubdigraph`, `Digraph.derivationDepth`, `Digraph.isAcyclic_baseRelDigraph`, `Digraph.derivationDepth_antitone_base`, `Digraph.derivationDepth_le_add_sup_diff`, `Digraph.depthStratum`, `Digraph.layerPrefixCache`, `Digraph.derivationDepth_union_layerPrefixCache`, `Digraph.diamondPred4`, `Digraph.derivationDepth_diamondPred4_layerPrefixCache_one`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for well-founded backward predecessor closures, base-truncated derivation depth, and layer-prefix caching on acyclic digraphs. (81 declarations; Mirsky 1971; Dilworth 1950)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial Theory*; [Mirsky 1971](https://doi.org/10.1080/00029890.1971.11992886), *A Dual of Dilworth's Decomposition Theorem*; [Dilworth 1950](https://doi.org/10.2307/1969503), *A Decomposition Theorem for Partially Ordered Sets*


### Directed Wiener Index, Transitive Orientations, and Core Vertices of Trees

`PaperLib.Combinatorics.Digraph.WienerIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/WienerIndex.lean) · 58 public theorems · 12 definitions · 1,461 lines

Flags: 2 formalization caveats

This module develops the directed Wiener index `Digraph.wienerIndex`, vertex transmission `Digraph.transmission`, minimum Wiener index and transitivity characterizations, core vertices, zig-zag tree orientations, and the Henning--Oellermann core-vertex theorem for orientations of finite trees:

1. **Directed transmission and Wiener index (`Digraph.transmission`, `Digraph.wienerIndex`)**: vertex out-transmission `D.transmission u = ∑ v : V, D.dist u v` and total directed Wiener index `D.wienerIndex = ∑ u : V, ∑ v : V, D.dist u v` (unreachable pairs contributing `0`), with converse invariance `D.reverse.wienerIndex = D.wienerIndex`, isomorphism invariance, and closed forms on `⊥`, subsingletons, and `⊤`.
2. **Distance and reachability in loopless digraphs and tree orientations**: unit-distance characterization `D.dist u v = 1 ↔ D.Adj u v` and lower bounds `1 ≤ D.dist u v` and `2 ≤ D.dist u v` under `Digraph.IsLoopless`; acyclicity of orientations of acyclic graphs or trees; mutual exclusivity `D.dist u v = 0 ∨ D.dist v u = 0`; and geodesic agreement `D.dist u v = T.dist u v` when `ReflTransGen D.Adj u v` in a tree orientation.
3. **Minimum directed Wiener index and transitivity**: sharp arc-count lower bound `D.arcCount ≤ D.wienerIndex` for loopless digraphs; equality characterizations `D.wienerIndex = D.arcCount` on loopless digraphs and oriented digraphs (`D.IsTransitive`); and comparability characterization `(∃ D : Digraph V, D.IsOrientationOf G ∧ D.wienerIndex = #G.edgeFinset) ↔ G.IsComparabilityGraph`.
4. **Core vertices, zig-zag tree orientations, and Henning--Oellermann (2004)**: core vertices `Digraph.HasCoreVertex`, walk direction changes `Digraph.dirChanges`, zig-zag tree orientations `Digraph.IsZigZag`, `D.HasCoreVertex ↔ ¬ D.IsZigZag T` for finite nonempty trees, reachable pair count `Digraph.reachPairCount`, and the Henning--Oellermann theorem showing that `reachPairCount`-maximizing tree orientations avoid zig-zags and have a core vertex.
5. **Concrete witnesses on `Fin 4` and `Fin 2`**: positive and negative witnesses on `pathGraph 4` (`Fin 4`) for `IsZigZag`, `HasCoreVertex`, and `wienerIndex = arcCount`, plus a symmetric `Fin 2` witness for sharpness of `D.IsOriented`.

**Main declarations**

- `Digraph.transmission`, `Digraph.transmission_def`, `Digraph.wienerIndex`, `Digraph.wienerIndex_def`, `Digraph.wienerIndex_eq_sum_transmission`, `Digraph.wienerIndex_reverse`, `Digraph.Iso.wienerIndex_eq`, `Digraph.wienerIndex_bot`, `Digraph.wienerIndex_eq_zero_of_subsingleton`, `Digraph.wienerIndex_top`
- `Digraph.IsLoopless.dist_eq_one_iff`, `Digraph.one_le_dist_of_reflTransGen_of_ne`, `Digraph.IsLoopless.two_le_dist_of_reflTransGen_of_ne_of_not_adj`, `Digraph.dist_eq_zero_of_not_reflTransGen`, `Digraph.IsOrientationOf.isAcyclic_of_isTree`, `Digraph.IsOrientationOf.dist_eq_zero_or_dist_eq_zero_of_isTree`, `Digraph.IsOrientationOf.dist_eq_dist_of_reflTransGen`
- `Digraph.IsLoopless.arcCount_le_wienerIndex`, `Digraph.IsLoopless.wienerIndex_eq_arcCount_iff`, `Digraph.IsOriented.wienerIndex_eq_arcCount_iff_isTransitive`, `Digraph.IsOrientationOf.card_edgeFinset_le_wienerIndex`, `Digraph.IsOrientationOf.wienerIndex_eq_card_edgeFinset_iff`, `SimpleGraph.exists_orientation_wienerIndex_eq_card_edgeFinset_iff`
- `Digraph.HasCoreVertex`, `Digraph.hasCoreVertex_def`, `Digraph.hasCoreVertex_iff`, `Digraph.hasCoreVertex_reverse_iff`, `Digraph.Iso.hasCoreVertex_iff`, `Digraph.dirChanges`, `Digraph.IsZigZag`, `Digraph.isZigZag_reverse_iff`, `Digraph.IsOrientationOf.hasCoreVertex_iff_not_isZigZag`, `Digraph.reachPairCount`, `Digraph.reachPairCount_reverse`, `Digraph.Iso.reachPairCount_eq`, `Digraph.reachPairCount_eq_card_filter`, `Digraph.IsOrientationOf.not_isZigZag_of_max_reachPairCount`, `Digraph.IsOrientationOf.hasCoreVertex_of_max_reachPairCount`
- `Digraph.zigZagPathFinFour`, `Digraph.monotonePathFinFour`, `Digraph.pathGraph_four_orientation_witnesses`, `Digraph.exists_fin_two_isLoopless_wienerIndex_eq_arcCount_not_isTransitive`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for directed Wiener index, vertex transmission, transitive orientation extremality, zig-zag tree orientations, and core vertices of trees. (58 declarations; Plesník 1984; Knor, Škrekovski & Tepeh 2016; Wiener 1947; Dobrynin, Entringer & Gutman 2001)

**Sources**: [Bang-Jensen & Gutin 2018](https://doi.org/10.1007/978-3-319-71840-8), *Classes of Directed Graphs*; [Bondy & Murty 2008](https://openalex.org/W2611093227), *Graph Theory*; [West 2004](https://openalex.org/W415832010), *Introduction to Graph Theory*; [Plesník 1984](https://doi.org/10.1002/jgt.3190080102), *On the sum of all distances in a graph or digraph*; [Knor, Škrekovski & Tepeh 2016](https://doi.org/10.1016/j.dam.2016.04.015), *Orientations of graphs with maximum Wiener index*; [Wiener 1947](https://doi.org/10.1021/ja01193a005), *Structural Determination of Paraffin Boiling Points*; [Dobrynin, Entringer & Gutman 2001](https://doi.org/10.1023/a:1010767517079), *Wiener Index of Trees: Theory and Applications*


### Modular Subtraction Quasigroups, Friendly Labellings, and Nonisolated Subdigraphs

`PaperLib.Combinatorics.Digraph.ZModSubQuasigroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/ZModSubQuasigroup/Basic.lean) · 73 public theorems · 15 definitions · 816 lines

General algebraic and combinatorial infrastructure covering three foundations under standard Lean axioms:

1. **Finite quasigroups and modular subtraction quasigroups**: every binary operation on a two-element finite type with surjective left and right translations is commutative (`PaperLib.Quasigroup.comm_of_card_eq_two_of_surj`, `PaperLib.Quasigroup.comm_of_card_eq_two`); the modular subtraction quasigroup `PaperLib.Quasigroup.ZModSubQuasigroup k` (`a * b = b - a` on `ZMod k`) is noncommutative if and only if `3 ≤ k` and satisfies `a * b = b * a ↔ a = b` if and only if `Odd k` (witnessed at `k = 3` and separated at `(0, 2)` for `k = 4`).
2. **Friendly labellings and binary complementation**: label multiplicity `PaperLib.Function.labelCount`, balanced/friendly labellings `PaperLib.Function.IsFriendly`, binary complementation `PaperLib.Function.complFin2`, equivalence invariance, integer-difference characterizations, and `Fin 2` cardinality bounds.
3. **Nonisolated subdigraphs, support-graph transport, and orientation lifting**: bridges to canonical `Digraph.nonIsolatedSet` / `Digraph.IsIsolatedVertex`, induced `PaperLib.Digraph.nonIsolatedSubdigraph`, `PaperLib.Digraph.HasNoIsolatedVertices`, canonical support-graph isomorphisms and finite-edge invariance on Mathlib's `G.induce G.support`, `PaperLib.Digraph.liftFromNonIsolated`, isomorphism and reversal transport, orientation preservation, and arc/edge count invariance.

**Main definitions**

- `PaperLib.Quasigroup.ZModSubQuasigroup`, `PaperLib.Quasigroup.ZModSubQuasigroup.equivZMod`, `PaperLib.Quasigroup.ZModSubQuasigroup.instQuasigroup`: modular subtraction quasigroup on `ZMod k` with `a * b = b - a`.
- `PaperLib.Function.labelCount`, `PaperLib.Function.IsFriendly`, `PaperLib.Function.complFin2`: fiber label counts, friendly (balanced) labellings, and binary complementation.
- `PaperLib.Digraph.nonIsolatedSubdigraph`, `PaperLib.Digraph.HasNoIsolatedVertices`, `PaperLib.Digraph.liftFromNonIsolated`: induced nonisolated subdigraph, nonisolation predicate, and orientation lifting from `G.support`.

**Main results**

- `PaperLib.Quasigroup.comm_of_card_eq_two_of_surj`, `PaperLib.Quasigroup.comm_of_card_eq_two`: commutativity of every two-element finite quasigroup.
- `PaperLib.Quasigroup.ZModSubQuasigroup.mul_comm_iff`, `PaperLib.Quasigroup.ZModSubQuasigroup.not_comm_iff`, `PaperLib.Quasigroup.ZModSubQuasigroup.mul_comm_iff_eq_iff`, `PaperLib.Quasigroup.ZModSubQuasigroup.mul_comm_iff_eq_three`, `PaperLib.Quasigroup.ZModSubQuasigroup.zero_ne_two_four`, `PaperLib.Quasigroup.ZModSubQuasigroup.mul_comm_zero_two_four`, `PaperLib.Quasigroup.ZModSubQuasigroup.exists_ne_mul_comm_four`: exact commutativity and diagonal-commutativity criteria for `ZModSubQuasigroup k`.
- `PaperLib.Function.sum_labelCount_eq_card`, `PaperLib.Function.isFriendly_iff_int`, `PaperLib.Function.isFriendly_fin2_iff`, `PaperLib.Function.isFriendly_fin2_iff_card_div_two_le_and_le`, `PaperLib.Function.isFriendly_complFin2_iff`: fiber sum identity, integer-difference and binary characterizations, and invariance under binary complementation.
- `PaperLib.Digraph.mem_nonIsolatedSet_iff_exists_adj`, `PaperLib.Digraph.HasNoIsolatedVertices.isoNonIsolatedSubdigraph`, `PaperLib.Digraph.Iso.nonIsolatedSubdigraph`, `PaperLib.Digraph.arcCount_nonIsolatedSubdigraph`, `PaperLib.Digraph.isOrientationOf_liftFromNonIsolated`: nonisolated vertex characterization, isomorphism transport, arc-count invariance, and orientation lifting.
- `PaperLib.SimpleGraph.hasNoIsolatedVertices_iff_support_eq_univ`, `PaperLib.SimpleGraph.HasNoIsolatedVertices.isoInduceSupport`, `PaperLib.SimpleGraph.Iso.induceSupport`, `PaperLib.SimpleGraph.card_edgeFinset_induce_support_of_fintype_edgeSet`: support characterization, support-graph isomorphism transport, and edge-count invariance on `G.induce G.support`.

**Sources**: [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*; [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors, and Combinatorial Probability*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Zero-One Adjacency Matrices and Digraph Correspondences

`PaperLib.Combinatorics.Digraph.ZeroOneAdjacency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Digraph/ZeroOneAdjacency.lean) · 24 public theorems · 5 definitions · 427 lines

This module develops the canonical correspondence between directed graphs (`Digraph V`, permitting self-loops) and square `{0, 1}`-valued matrices (`Matrix.IsZeroOne`) over arbitrary and characteristic-zero unital semirings, together with `1`-entry counting and walk-pair matrix-power equivalences. All public declarations live in `namespace PaperLib` (`PaperLib.Digraph.*` and `PaperLib.Matrix.*`) and are proved unconditionally under standard Lean axioms:

1. **Matrix-to-digraph realization (`Matrix.toDigraph`) and equivalence**: extending `Matrix.toDigraph` (which associates to `A : Matrix V V R` the digraph `⟨fun u v ↦ A u v = 1⟩`) with inverse laws `PaperLib.Matrix.adjMatrix_toDigraph_eq` and `PaperLib.Matrix.toDigraph_adjMatrix_eq`, the equivalence `PaperLib.Matrix.digraphEquivZeroOneMatrix` over any `R` with `0 ≠ 1`, agreement with `Matrix.supportDigraph` for `{0, 1}`-matrices over `ℕ`, zero/transpose/map compatibility, and the `{0, 1}` property of `D.adjMatrix R`.
2. **Entry counting (`PaperLib.Matrix.unitEntryCount`)**: counting `1`-entries via `Set.ncard` and decidable `Finset.filter`, upper bound `PaperLib.Matrix.unitEntryCount_le_mul`, zero/transpose invariance, exact equality with `arcCount` (`PaperLib.Matrix.arcCount_toDigraph_eq_unitEntryCount`, `PaperLib.Matrix.unitEntryCount_adjMatrix`), `(0, 1)`-map preservation, and sum formulas over any `AddCommMonoidWithOne` and over `ℕ`.
3. **Adjacency-matrix power walk-uniqueness bridge**: proving over any `Semiring R` with `CharZero R` that `(D.adjMatrix R ^ k).IsZeroOne` holds if and only if between any two vertices `u, v : V` there is at most one directed walk of length `k` (`PaperLib.Digraph.isZeroOne_adjMatrix_pow_iff_forall_unique`), and identically `(A ^ k).IsZeroOne` for a `{0, 1}`-matrix `A` (`PaperLib.Matrix.isZeroOne_pow_iff_forall_unique`), together with concrete `Fin 2` non-vacuity and `ZMod 2` characteristic-zero sharpness witnesses.

**Main definitions**

- `PaperLib.Matrix.digraphEquivZeroOneMatrix`: canonical equivalence between `Digraph V` and square `{0, 1}`-matrices over any type `R` with `0 ≠ 1`.
- `PaperLib.Matrix.unitEntryCount`: number of `1`-entries of a matrix on finite index types.

**Main results**

- `PaperLib.Digraph.isZeroOne_adjMatrix`, `PaperLib.Matrix.IsZeroOne.map_zeroOne`: `{0, 1}` property of adjacency matrices and preservation under `(0, 1)`-maps.
- `PaperLib.Matrix.toDigraph_zero`, `PaperLib.Matrix.toDigraph_transpose`, `PaperLib.Matrix.IsZeroOne.toDigraph_map`, `PaperLib.Matrix.toDigraph_eq_supportDigraph`, `PaperLib.Matrix.adjMatrix_toDigraph_eq`, `PaperLib.Matrix.toDigraph_adjMatrix_eq`: algebraic and inverse identities for `Matrix.toDigraph`.
- `PaperLib.Matrix.unitEntryCount_def`, `PaperLib.Matrix.unitEntryCount_eq_card_filter`, `PaperLib.Matrix.unitEntryCount_le_mul`, `PaperLib.Matrix.unitEntryCount_zero`, `PaperLib.Matrix.unitEntryCount_transpose`, `PaperLib.Matrix.arcCount_toDigraph_eq_unitEntryCount`, `PaperLib.Matrix.unitEntryCount_adjMatrix`, `PaperLib.Matrix.IsZeroOne.unitEntryCount_map`, `PaperLib.Matrix.IsZeroOne.unitEntryCount_eq_sum`, `PaperLib.Matrix.IsZeroOne.unitEntryCount_eq_sum_nat`: cardinality, invariance, arc-count, and sum identities for `PaperLib.Matrix.unitEntryCount`.
- `PaperLib.Digraph.isZeroOne_adjMatrix_pow_iff_forall_unique`, `PaperLib.Matrix.isZeroOne_pow_iff_forall_unique`: walk-uniqueness characterization of `{0, 1}` powers over characteristic-zero semirings.
- `PaperLib.Matrix.exists_isZeroOne_sq_isZeroOne_and_not_sq_isZeroOne`, `PaperLib.Matrix.exists_isZeroOne_sq_isZeroOne_zmod_two_not_forall_unique`: `Fin 2` non-vacuity and `ZMod 2` characteristic-zero sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for the bijection between directed graphs and square zero-one adjacency matrices, 1-entry counting, and matrix-power walk-pair identities. (24 declarations; Brualdi 2009; Knuth 1970)

**Sources**: [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Brualdi 2009](https://doi.org/10.1016/j.laa.2009.02.033), *Spectra of digraphs*; [Knuth 1970](https://doi.org/10.1016/s0021-9800(70)80032-1), *Notes on central groupoids*


