# Cubic Graph

Area `PaperLib.Combinatorics.CubicGraph` of DeepMind's PaperLib: 3 modules, 139 public theorems, 46 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CycleCover` | 60 | Cycle Covers, Parity Subgraphs, $H$-Colorings, and Perfect-Matching Covers of Cubic Multigraphs |
| `PetersenColoring` | 41 | The Petersen Multigraph, $H$-Coloring Cycle Pullbacks, and Cubic Graph Conjectures |
| `PetersenMatching` | 38 | Petersen's Perfect-Matching Theorem, Schönberger's Refinement, and End-Block `2`-Factors |

### Cycle Covers, Parity Subgraphs, $H$-Colorings, and Perfect-Matching Covers of Cubic Multigraphs

`PaperLib.Combinatorics.CubicGraph.CycleCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CubicGraph/CycleCover.lean) · 60 public theorems · 16 definitions · 1,165 lines

Flags: 2 formalization caveats

This module develops cycle subgraphs (`Graph.IsPositiveEvenSubgraph`), parity subgraphs (`Graph.IsParitySubgraph`), cycle covers (`Graph.IsCycleCover`), cycle cover length and edge depth (`Graph.cycleCoverLength`, `Graph.edgeDepth`, `Graph.cycleCoverDepth`), shortest and bounded-size shortest cycle cover lengths (`Graph.shortestCycleCoverLength`, `Graph.shortestKCycleCoverLength`), $k$-cycle double covers (`Graph.IsKCycleDoubleCover`, `Graph.HasKCycleDoubleCover`), covers by $k$ perfect matchings (`Graph.IsCoverableByPerfectMatchings`), and Jaeger--Steffen edge $H$-colorings (`Graph.IsHColoring`, `Graph.AdmitsHColoring`) on multigraphs. It proves the Hou--Lai--Zhang / Steffen equivalence between $5$-cycle double covers and $\{1, 2\}$-bounded covers by four parity subgraphs, together with Steffen's universal $\frac{4}{3} |E(G)|$ cycle-cover length lower bound, its equality characterization via depth-$2$ perfect matchings, and the equivalence between $4$-perfect-matching coverability and $\mathrm{scc}_4(G) = \frac{4}{3} |E(G)|$ on finite loopless cubic multigraphs.

**Main declarations**

- `Graph.IsPositiveEvenSubgraph`, `Graph.cycleSubgraphOfEdgeSet`: cycle subgraphs and canonical reconstruction from even edge-restricted subgraphs.
- `Graph.IsParitySubgraph`: spanning subgraphs whose complement in `E(G)` is even, characterized via mod-$2$ degree congruence and $\{1, 3\}$-valency on loopless cubic multigraphs.
- `Graph.IsCycleCover`, `Graph.cycleCoverLength`, `Graph.edgeDepth`, `Graph.cycleCoverDepth`, `Graph.shortestCycleCoverLength`, `Graph.shortestKCycleCoverLength`: cycle covers, total length, edge coverage multiplicity, depth, and shortest cycle cover invariants.
- `Graph.exists_isCycleCover_of_bridgeless`: every finite bridgeless multigraph admits a cycle cover.
- `Graph.IsKCycleDoubleCover`, `Graph.HasKCycleDoubleCover`, `Graph.IsCoverableByPerfectMatchings`: $k$-cycle double covers and coverability by $k$ perfect matchings.
- `Graph.IsHColoring`, `Graph.AdmitsHColoring`, `Graph.admitsHColoring_completeGraph_fin4_completeBipartite`: incidence-bijective edge colorings by a target multigraph $H$, preorder laws, and the explicit witness $K_4 \prec K_{3,3}$.
- `Graph.hasKCycleDoubleCover_five_iff_exists_paritySubgraph_cover`: Hou--Lai--Zhang / Steffen equivalence between $5$-cycle double covers and $\{1, 2\}$-covers by $4$ parity subgraphs.
- `Graph.four_mul_ncard_edgeSet_le_three_mul_cycleCoverLength`, `Graph.four_mul_ncard_edgeSet_eq_three_mul_cycleCoverLength_iff`, `Graph.isCoverableByPerfectMatchings_four_iff_shortestKCycleCoverLength`, `Graph.IsCoverableByPerfectMatchings.three_mul_shortestCycleCoverLength_eq`: Steffen's $\frac{4}{3}$ bound, equality characterization, and $4$-perfect-matching cover theorem.

**Literature-linked results**

- *theorem, close match* — Parity-subgraph characterizations of 5-cycle double covers, perfect-matching cover equivalences with shortest 3-cycle covers, and edge-cardinality lower bounds. (60 declarations; Zhang 1997; Jaeger 1985; Jamshy & Tarsi 1992; Seymour 1979)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Zhang 1997](https://openalex.org/W1563416066), *Integer Flows and Cycle Covers of Graphs*; [Jaeger 1985](https://doi.org/10.1016/s0304-0208(08)72993-1), *A Survey of the Cycle Double Cover Conjecture*; [Alon & Tarsi 1985](https://doi.org/10.1137/0606035), *Covering Multigraphs by Simple Circuits*; [Jamshy & Tarsi 1992](https://doi.org/10.1016/0095-8956(92)90018-s), *Short cycle covers and the cycle double cover conjecture*; [Seymour 1979](https://doi.org/10.1112/plms/s3-38.3.423), *On Multi-Colourings of Cubic Graphs, and Conjectures of Fulkerson and Tutte*


### The Petersen Multigraph, $H$-Coloring Cycle Pullbacks, and Cubic Graph Conjectures

`PaperLib.Combinatorics.CubicGraph.PetersenColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CubicGraph/PetersenColoring.lean) · 41 public theorems · 21 definitions · 1,445 lines

Flags: states conjecture(s)

This module constructs the multigraph Petersen graph (`Graph.petersenGraph`), determines its structural, perfect-matching, hypohamiltonian $5$-cycle double cover, and shortest cycle cover invariants ($\mathrm{scc}(P) = 21$), develops incidence bijections and pullbacks of cycle subgraphs, perfect matchings, and $k$-cycle double covers along Jaeger--Steffen edge $H$-colorings (`Graph.IsHColoring.pullbackCycleSubgraph`), proves the $\frac{3}{5}|E(G)|$ cycle lower bound inside a $5$-cycle double cover for Petersen-colorable cubic multigraphs, and states six classical open conjectures on bridgeless and cubic multigraphs with universe-polymorphic eliminators and Jaeger's implication from the Petersen Coloring Conjecture to the Berge--Fulkerson Conjecture.

**Main declarations**

- `Graph.petersenGraph`, `Graph.petersenGraph_simple`, `Graph.ncard_vertexSet_petersenGraph`, `Graph.ncard_edgeSet_petersenGraph`, `Graph.isRegularOfDegree_petersenGraph`, `Graph.isEdgeConnected_petersenGraph`, `Graph.not_isBridge_petersenGraph`, `Graph.exists_six_perfectMatchings_petersenGraph`, `Graph.not_isCoverableByPerfectMatchings_four_petersenGraph`, `Graph.exists_isKCycleDoubleCover_five_petersenGraph_avoiding`, `Graph.shortestCycleCoverLength_petersenGraph`: structural and covering invariants of $P$.
- `Graph.IsHColoring.exists_vertexMap`, `Graph.IsHColoring.bijOn_inc_of_isRegularOfDegree`, `Graph.IsHColoring.preimage_isPerfectMatching`, `Graph.IsHColoring.pullbackCycleSubgraph`, `Graph.IsHColoring.isPositiveEvenSubgraph_pullbackCycleSubgraph`, `Graph.IsHColoring.vertexSet_pullbackCycleSubgraph`, `Graph.IsHColoring.ncard_edgeSet_pullbackCycleSubgraph`, `Graph.IsHColoring.pullback_isKCycleDoubleCover`, `Graph.AdmitsHColoring.exists_isKCycleDoubleCover_five_three_fifths_of_petersenGraph`: local incidence bijections, cycle/$k$-CDC pullbacks, and the $\frac{3}{5}|E(G)|$ cycle bound.
- `Graph.PetersenColoringConjecture`, `Graph.BergeFulkersonConjecture`, `Graph.FiveCycleDoubleCoverConjecture`, `Graph.ShortestCycleCoverConjecture`, `Graph.ZhangDepthTwoCycleCoverConjecture`, `Graph.ClawFreeFourMatchingCoverConjecture`, `Graph.PetersenColoringConjecture.bergeFulkersonConjecture`: canonical open conjectures, universe-polymorphic eliminators, and Jaeger's implication.

**Literature-linked results**

- *conjecture, exact match* — Jaeger's Petersen coloring conjecture asserting that every finite bridgeless loopless cubic multigraph admits a normal edge-coloring by the Petersen graph. (1 declaration; Jaeger 1985; Zhang 1997)
- *conjecture, exact match* — Berge-Fulkerson conjecture asserting that every finite bridgeless loopless cubic multigraph admits six perfect matchings covering each edge twice. (1 declaration; Fulkerson 1971; Seymour 1979)
- *conjecture, exact match* — 5-cycle double cover conjecture asserting that every finite bridgeless loopless multigraph has a family of five even subgraphs covering every edge twice. (1 declaration; Jaeger 1985; Huck & Kochol 1995; Zhang 1997)
- *conjecture, exact match* — Shortest cycle cover conjecture bounding the shortest cycle cover length of any finite bridgeless loopless multigraph by (7/5)|E(G)| (i.e. 5 * scc(G) &lt;= 7|E(G)|). (1 declaration; Alon & Tarsi 1985; Jamshy & Tarsi 1992; Zhang 1997)
- *conjecture, exact match* — Zhang's depth-two shortest cycle cover conjecture for finite 3-edge-connected loopless multigraphs. (1 declaration; Zhang 1997)
- *conjecture, exact match* — Conjecture that every finite claw-free bridgeless loopless cubic multigraph can be covered by four perfect matchings. (1 declaration; Hakobyan & Mkrtchyan 2019; Esperet & Mazzuoccolo 2013)
- *theorem, close match* — Petersen-graph matching and cycle-cover invariants, pullback of cycle covers along H-colorings, and implication from Jaeger's Petersen coloring conjecture to the Berge-Fulkerson conjecture. (41 declarations; Jaeger 1985; Zhang 1997; Fulkerson 1971; Alon & Tarsi 1985)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Jaeger 1985](https://doi.org/10.1016/s0304-0208(08)72993-1), *A Survey of the Cycle Double Cover Conjecture*; [Zhang 1997](https://openalex.org/W1563416066), *Integer Flows and Cycle Covers of Graphs*; [Fulkerson 1971](https://doi.org/10.1007/bf01584085), *Blocking and anti-blocking pairs of polyhedra*; [Seymour 1979](https://doi.org/10.1112/plms/s3-38.3.423), *On Multi-Colourings of Cubic Graphs, and Conjectures of Fulkerson and Tutte*; [Huck & Kochol 1995](https://doi.org/10.1006/jctb.1995.1029), *Five Cycle Double Covers of Some Cubic Graphs*; [Alon & Tarsi 1985](https://doi.org/10.1137/0606035), *Covering Multigraphs by Simple Circuits*; [Jamshy & Tarsi 1992](https://doi.org/10.1016/0095-8956(92)90018-s), *Short cycle covers and the cycle double cover conjecture*; [Hakobyan & Mkrtchyan 2019](https://doi.org/10.26493/1855-3974.1758.410), *S12 and P12-colorings of cubic graphs*; [Esperet & Mazzuoccolo 2013](https://doi.org/10.1002/jgt.21778), *On Cubic Bridgeless Graphs Whose Edge-Set Cannot be Covered by Four Perfect Matchings*


### Petersen's Perfect-Matching Theorem, Schönberger's Refinement, and End-Block `2`-Factors

`PaperLib.Combinatorics.CubicGraph.PetersenMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CubicGraph/PetersenMatching.lean) · 38 public theorems · 9 definitions · 1,381 lines

This module develops Tutte's perfect-matching criterion on loopless multigraphs, proves the Schönberger--Petersen edge-deletion and bounded-bridge perfect-matching theorems on finite cubic loopless multigraphs, develops complement duality between perfect matchings and multigraph `2`-factors (`Graph.IsTwoFactor` from `PaperLib.Combinatorics.GraphFactor.TwoFactorDecomposition`), introduces end-blocks (`Graph.IsEndBlock`), proves that every end-block of a finite cubic loopless multigraph admits a `2`-factor via the bridgeless `(2, 3)`-degree doubling reduction, and constructs Sylvester's 10-vertex 3-bridge cubic multigraph (`Graph.sylvesterTenGraph`) certifying sharpness of the two-bridge bound.

**Main declarations**

- `Graph.IsRegularOfDegree.finite_edgeSet`, `Graph.IsRegularOfDegree.mul_ncard_vertexSet_eq_two_mul_ncard_edgeSet`: edge finiteness and the regular handshaking identity `k * V(G).ncard = 2 * E(G).ncard` (hence even vertex count for odd `k`).
- `Graph.exists_isPerfectMatching_iff_toSimpleGraph`, `Graph.exists_isPerfectMatching_iff_forall_not_isTutteViolator`: multigraph transfer of perfect matchings to `G.toSimpleGraph` and the multigraph Tutte criterion.
- `Graph.exists_isPerfectMatching_deleteEdges_pair`, `Graph.exists_isPerfectMatching_of_ncard_bridgeSet_le_two`, `Graph.exists_isPerfectMatching_of_bridgeless`: Schönberger's two-edge-deletion refinement and Petersen's perfect-matching theorem for cubic loopless multigraphs with at most two bridges.
- `Graph.isTwoFactor_iff_isKFactor`, `Graph.IsTwoFactor.isEven`, `Graph.IsPerfectMatching.isTwoFactor_deleteEdges`, `Graph.IsTwoFactor.isPerfectMatching_sdiff`: multigraph `2`-factor API (linked to `Graph.IsKFactor 2`) and cubic complement duality.
- `Graph.odd_ncard_vertexSet_of_deg_two_three`, `Graph.exists_isTwoFactor_of_bridgeless_deg_two_three`: odd vertex count and `2`-factor existence for finite bridgeless loopless multigraphs with one vertex of degree `2` and all remaining vertices of degree `3`.
- `Graph.IsEndBlock`, `Graph.IsEndBlock.exists_isTwoFactor`: end-blocks of multigraphs, their cutless and single-bridge structural characterizations on cubic loopless multigraphs, and existence of induced end-block `2`-factors.
- `Graph.sylvesterTenGraph`, `Graph.not_exists_isPerfectMatching_sylvesterTenGraph`: the 10-vertex 3-bridge cubic multigraph without a perfect matching.

**Literature-linked results**

- *theorem, exact match* — Tutte criterion reduction for loopless multigraphs, Petersen-Schonberger perfect-matching theorems for cubic multigraphs with at most two bridges, and Sylvester's 3-bridge counterexample. (38 declarations; Petersen 1891; Zhang 1997)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Petersen 1891](https://doi.org/10.1007/bf02392606), *Die Theorie der regulären graphs*; [Zhang 1997](https://openalex.org/W1563416066), *Integer Flows and Cycle Covers of Graphs*


