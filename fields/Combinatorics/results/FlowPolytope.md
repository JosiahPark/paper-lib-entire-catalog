# Flow Polytope

Area `PaperLib.Combinatorics.FlowPolytope` of DeepMind's PaperLib: 8 modules, 317 public theorems, 127 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 53 | Ordered Directed Multigraphs and Integer Exit Flows |
| `PiecewisePoly` | 52 | Piecewise Polynomiality of Flow-Polytope Sums (Sturmfels's Theorem) |
| `Reduction` | 35 | Postnikov Reduction Trees and the Morales–Shi Flow Bijection |
| `SkewChains` | 23 | Ray-Tracing Boundary Chains for Skew Young Diagram Duals |
| `SkewFlowBridge` | 7 | Strongly Planar Duals and Order–Flow Equivalence for Skew Young Diagrams |
| `SkewPlanarDual` | 49 | Planar Hasse Dual Root-Walking Foundations for Skew Young Diagrams |
| `StronglyPlanar` | 33 | Strongly Planar Posets, Truncated Duals, and Order–Flow Polytope Equivalences |
| `Volume` | 65 | Real Flow Polytopes, Normalized Lattice Volume, and the Lidskii Volume Formula |

### Ordered Directed Multigraphs and Integer Exit Flows

`PaperLib.Combinatorics.FlowPolytope.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FlowPolytope/Basic.lean) · 53 public theorems · 17 definitions · 807 lines

Foundational theory of ordered directed multigraphs on `Fin m` whose edges are oriented strictly from smaller to larger vertices (`src e < dst e`), together with nonnegative integer flows admitting vertex exits to a common sink (`ExitFlow`, `IndegExitFlow`).

**Main declarations**

- **Ordered directed multigraphs**: `OrderedEdge`, `OrderedDigraph`, `OrderedDigraph.indeg`, `OrderedDigraph.outdeg`, `OrderedDigraph.edgeLengthSum`, `OrderedDigraph.edgeLengthSum_le`, `OrderedDigraph.IsTerminal`, `OrderedDigraph.reindex`, `completeOrderedDigraph`, `indeg_completeOrderedDigraph`, `outdeg_completeOrderedDigraph`.
- **Integer exit flows**: `IsExitFlow`, `ExitFlow`, `IndegExitFlow`, `ExitFlow.zero`, `ExitFlow.sum_exit_add_sum_cut_edge`, `ExitFlow.exit_le_sum_supply`, `ExitFlow.edge_le_sum_supply`, `ExitFlow.instFinite`, `ExitFlow.instFintype`, `ExitFlow.equivOfEdgeEquiv`.
- **Flow counts & terminal uniqueness**: `exitFlowCard`, `indegExitFlowCard`, `exitFlowCard_eq_of_edgeEquiv`, `indegExitFlowCard_eq_of_edgeEquiv`, `OrderedDigraph.IsTerminal.unique_indegExitFlow`, `OrderedDigraph.IsTerminal.indegExitFlowCard_eq_one`, `indegExitFlowCard_complete_one`.
- **Nontrivial witnesses**: `starDigraphThree`, `pathDigraphThree`, `isTerminal_starDigraphThree`, `not_isTerminal_pathDigraphThree`, `exists_nontrivial_indegExitFlow_pathDigraphThree`, `exists_isTerminal_orderedDigraph`, `exists_not_isTerminal_orderedDigraph`.

**Literature-linked results**

- *theorem, close match* — Proves prefix-sum flow conservation bounds, finiteness of nonnegativity-constrained exit flows, unique flow existence on terminal graphs, and exact flow counts on small digraphs. (53 declarations; Baldoni & Vergne 2008; Mészáros & Morales 2013; Sturmfels 1995)

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Baldoni & Vergne 2008](https://doi.org/10.1007/s00031-008-9019-8), *Kostant Partitions Functions and Flow Polytopes*; [Mészáros & Morales 2013](https://doi.org/10.1093/imrn/rnt212), *Flow Polytopes of Signed Graphs and the Kostant Partition Function*; [Sturmfels 1995](https://doi.org/10.1016/0097-3165(95)90067-5), *On vector partition functions*


### Piecewise Polynomiality of Flow-Polytope Sums (Sturmfels's Theorem)

`PaperLib.Combinatorics.FlowPolytope.PiecewisePoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FlowPolytope/PiecewisePoly.lean) · 52 public theorems · 23 definitions · 1,354 lines

standard Lean axioms, elementary proof of Sturmfels's flow-polytope piecewise polynomiality theorem with sharp degree bound `deg Q + b₁(G)` on arbitrary `G : OrderedDigraph m E`.

**Public declarations** (extracted from source; the module docstring lists none)

`OrderedDigraph.intNetFlow`, `OrderedDigraph.intNetFlow_def`, `OrderedDigraph.intNetFlow_zero`, `OrderedDigraph.intNetFlow_add`, `OrderedDigraph.intNetFlow_sub`, `OrderedDigraph.intNetFlow_neg`, `OrderedDigraph.sum_intNetFlow_eq_zero`, `OrderedDigraph.sum_prefix_intNetFlow`, `OrderedDigraph.netDegree`, `OrderedDigraph.netDegree_def`, `OrderedDigraph.intNetFlow_one`, `cutFunctional`, `cutFunctional_def`, `cutFunctional_empty`, `cutFunctional_singleton`, `cutFunctional_insert`, `SameCutSigns`, `sameCutSigns_def`, `sameCutSigns_iff`, `SameCutSigns.refl`, `SameCutSigns.symm`, `SameCutSigns.trans`, `NonnegFlow`, `NonnegFlow.edge_le_prefix_cut`, `NonnegFlow.edge_le_toNat_prefix_cut`, `PosFlow`, `posFlowEquivNonnegFlow`, `posFlowEquivNonnegFlow_apply_edge`, `posFlowEquivNonnegFlow_symm_apply_edge`, `weightedFlowSum`, `weightedFlowSum_def`, `weightedPosFlowSum`, `weightedPosFlowSum_def`, `weightedPosFlowSum_eq_weightedFlowSum`, `OrderedDigraph.incidenceMap`, `OrderedDigraph.incidenceMap_apply`, `OrderedDigraph.incidenceMap_intCast`, `OrderedDigraph.cycleRank`, `OrderedDigraph.cycleRank_def`, `OrderedDigraph.restrict` …

**Literature-linked results**

- *theorem, exact match* — Proves the Euler-Poincaré identity b₁(G) + m = |E| + c(G) and Sturmfels's piecewise polynomiality theorem with sharp degree bound deg Q + b₁(G) for weighted flow sums. (52 declarations; Sturmfels 1995; Baldoni & Vergne 2008; Mészáros & Morales 2019)

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Sturmfels 1995](https://doi.org/10.1016/0097-3165(95)90067-5), *On vector partition functions*; [Baldoni & Vergne 2008](https://doi.org/10.1007/s00031-008-9019-8), *Kostant Partitions Functions and Flow Polytopes*; [Mészáros & Morales 2019](https://doi.org/10.1007/s00209-019-02283-z), *Volumes and Ehrhart polynomials of flow polytopes*


### Postnikov Reduction Trees and the Morales–Shi Flow Bijection

`PaperLib.Combinatorics.FlowPolytope.Reduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FlowPolytope/Reduction.lean) · 35 public theorems · 17 definitions · 921 lines

Formalizes the single-step reduction of an ordered directed multigraph (replacing a path `i → j → k` by `(i → j, i → k)` in the left child and `(i → k, j → k)` in the right child), Morales–Shi's bijection on indegree exit flows, complete reduction trees, and Postnikov's monomial reduction rule `x_{ij} x_{jk} ↦ x_{ij} x_{ik} + x_{ik} x_{jk}` on exponent vectors `OrderedEdge m →₀ ℕ`.

**Main declarations**

- **Graph reduction children**: `OrderedDigraph.leftChild`, `OrderedDigraph.rightChild`, `OrderedDigraph.edgeLengthSum_lt_leftChild`, `OrderedDigraph.edgeLengthSum_lt_rightChild`, `OrderedDigraph.indeg_leftChild`, `OrderedDigraph.indeg_rightChild`.
- **Morales–Shi bijection**: `reductionEquiv`, `indegExitFlowCard_eq_add_children`.
- **Complete graph reduction trees**: `ReductionTree`, `ReductionTree.leafCount`, `nonempty_reductionTree`, `ReductionTree.leafCount_eq_indegExitFlowCard`, `ReductionTree.leafCount_eq_of_eq`.
- **Postnikov monomial reduction**: `shortcutEdge`, `IsTerminalMonomial`, `leftReduceMonomial`, `rightReduceMonomial`, `MonomialReductionTree`, `MonomialReductionTree.leafCount`, `OrderedDigraph.ofMonomial`, `MonomialReductionTree.leafCount_eq_indegExitFlowCard`, `nonempty_monomialReductionTree`, `reductionLeafCount`, `reductionLeafCount_eq_leafCount`, `completeMonomial`, `monomial_completeMonomial_eq_prod_X`, `reductionLeafCount_completeMonomial`.

**Literature-linked results**

- *theorem, close match* — Proves strict edge-length termination, additive conservation of indegree exit-flow counts across reduction children, and equality between reduction-tree leaf counts and integer indegree exit flows. (35 declarations; Postnikov 2009; Mészáros & Morales 2013; Mészáros & Morales 2019)

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Postnikov 2009](https://doi.org/10.1093/imrn/rnn153), *Permutohedra, Associahedra, and Beyond*; [Mészáros & Morales 2013](https://doi.org/10.1093/imrn/rnt212), *Flow Polytopes of Signed Graphs and the Kostant Partition Function*; [Mészáros & Morales 2019](https://doi.org/10.1007/s00209-019-02283-z), *Volumes and Ehrhart polynomials of flow polytopes*


### Ray-Tracing Boundary Chains for Skew Young Diagram Duals

`PaperLib.Combinatorics.FlowPolytope.SkewChains` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FlowPolytope/SkewChains.lean) · 23 public theorems · 4 definitions · 1,283 lines

Defines the leftmost (`YoungDiagram.skewTraceOutFrom`) and rightmost (`YoungDiagram.skewTraceInFrom`) ray-tracing Hasse chains on `SkewCell inner outer`, proves their chain validity, nodup, and exact edge membership characterizations (`YoungDiagram.skewTraceOutFrom_mem_iff`, `YoungDiagram.skewTraceInFrom_mem_iff`).

**Main declarations**

- **Cover-edge constructors and chain utilities**: `YoungDiagram.covBy_bot_skewCell`, `YoungDiagram.covBy_skewCell_top`, `YoungDiagram.covBy_skewCell_down`, `YoungDiagram.covBy_skewCell_right`, `YoungDiagram.skewIsHasseChain_cons`, `YoungDiagram.skewIsHasseChain_mem_bot_ge`, `YoungDiagram.skewIsHasseChain_nodup`.
- **Ray-tracing chains and face boundaries**: `YoungDiagram.skewTraceOutFrom`, `YoungDiagram.skewTraceInFrom`, `YoungDiagram.skewLastMin`, `YoungDiagram.skewFaceInStart`, `YoungDiagram.skewTraceOutFrom_mem_iff`, `YoungDiagram.skewTraceInFrom_mem_iff`.

**Literature-linked results**

- *theorem, close match* — Proves Hasse-chain validity, nodup properties, termination, and exact cover-edge membership characterizations for ray-tracing boundary chains of skew Young diagrams. (23 declarations; Mészáros, Morales & Striker 2019; Stanley 1986)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Mészáros, Morales & Striker 2019](https://doi.org/10.1007/s00454-019-00073-2), *On Flow Polytopes, Order Polytopes, and Certain Faces of the Alternating Sign Matrix Polytope*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*


### Strongly Planar Duals and Order–Flow Equivalence for Skew Young Diagrams

`PaperLib.Combinatorics.FlowPolytope.SkewFlowBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FlowPolytope/SkewFlowBridge.lean) · 7 public theorems · 6 definitions · 1,260 lines

Completes the planar Hasse dual construction `YoungDiagram.skewPlanarHasseDual` for every skew Young diagram poset `YoungDiagram.SkewCell inner outer` (`inner ≤ outer`), proving `Order.IsStronglyPlanar (SkewCell inner outer)`, instantiating the Mészáros–Morales–Striker integral equivalence between `Order.orderPolytope (SkewCell inner outer)` and the unit-flow polytope of its truncated dual, and providing concrete nontrivial witnesses including the `4 × 5` skew shape `(4, 2, 2) / (3, 1)`.

**Main declarations**

- **Skew planar Hasse duals and integral equivalence**: `YoungDiagram.skewPlanarHasseDual`, `YoungDiagram.isStronglyPlanar_skewCell`, `YoungDiagram.isIntegralEquiv_skewCell_flow`, `YoungDiagram.integrallyEquivalent_skewCell_flow`.
- **Concrete witnesses**: `YoungDiagram.skewPlanarHasseDual_twoTwo_bot`, `YoungDiagram.skewPlanarHasseDual_fourTwoTwo_threeOne`.

**Literature-linked results**

- *theorem, exact match* — Proves strong planarity of every skew Young diagram poset and instantiates the Mészáros-Morales-Striker integral equivalence between its order polytope and the unit-flow polytope of its truncated planar dual. (7 declarations; Mészáros, Morales & Striker 2019; Stanley 1986)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Mészáros, Morales & Striker 2019](https://doi.org/10.1007/s00454-019-00073-2), *On Flow Polytopes, Order Polytopes, and Certain Faces of the Alternating Sign Matrix Polytope*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*


### Planar Hasse Dual Root-Walking Foundations for Skew Young Diagrams

`PaperLib.Combinatorics.FlowPolytope.SkewPlanarDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FlowPolytope/SkewPlanarDual.lean) · 49 public theorems · 17 definitions · 1,334 lines

Flags: 3 formalization caveats

Constructs, under standard Lean axioms, the upward planar embedding `PaperLib.YoungDiagram.skewPos`, the cover-edge classification `PaperLib.YoungDiagram.skewCell_covBy_iff`, the canonical interior face representatives `PaperLib.YoungDiagram.skewFaceCells`, the root-walking maps `PaperLib.YoungDiagram.skewSrcRoot` and `PaperLib.YoungDiagram.skewDstRoot`, and the strictly order-increasing dual graph endpoints `PaperLib.YoungDiagram.skewEdgeSrc` and `PaperLib.YoungDiagram.skewEdgeDst` for every skew Young diagram poset `PaperLib.YoungDiagram.SkewCell inner outer`.

**Main declarations**

- **Skew cell cover classification and planar coordinates**: `PaperLib.YoungDiagram.skewPos`, `PaperLib.YoungDiagram.skewPos_strictMono_y`, `PaperLib.YoungDiagram.skewPos_injective`, `PaperLib.YoungDiagram.skewCell_covBy_iff`.
- **Minimal cells, face representatives, and root-walking maps**: `PaperLib.YoungDiagram.SkewFaceKey`, `PaperLib.YoungDiagram.skewFaceKey`, `PaperLib.YoungDiagram.skewMinCells`, `PaperLib.YoungDiagram.skewFirstMin`, `PaperLib.YoungDiagram.skewFaceCells`, `PaperLib.YoungDiagram.skewNextMin`, `PaperLib.YoungDiagram.skewPrevMin`, `PaperLib.YoungDiagram.skewSrcRoot`, `PaperLib.YoungDiagram.skewDstRoot`, `PaperLib.YoungDiagram.skewSrcRoot_eq_dstRoot_of_corner`.
- **Dual graph face indices and edge orientation**: `PaperLib.YoungDiagram.skewFaceKeyIso`, `PaperLib.YoungDiagram.skewFaceCellOfIdx`, `PaperLib.YoungDiagram.skewIdxOfFaceCell`, `PaperLib.YoungDiagram.skewEdgeSrc`, `PaperLib.YoungDiagram.skewEdgeDst`, `PaperLib.YoungDiagram.skewEdgeSrc_lt_dst`.

**Literature-linked results**

- *theorem, close match* — Proves exact cover-edge classifications on SkewCell inner outer, linear ordering of minimal cells, well-founded root-walking invariants, and strict vertex-order growth of dual edges. (49 declarations; Mészáros, Morales & Striker 2019; Stanley 1986)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Mészáros, Morales & Striker 2019](https://doi.org/10.1007/s00454-019-00073-2), *On Flow Polytopes, Order Polytopes, and Certain Faces of the Alternating Sign Matrix Polytope*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*


### Strongly Planar Posets, Truncated Duals, and Order–Flow Polytope Equivalences

`PaperLib.Combinatorics.FlowPolytope.StronglyPlanar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FlowPolytope/StronglyPlanar.lean) · 33 public theorems · 14 definitions · 1,365 lines

Foundational theory of strongly planar posets, their Hasse-diagram truncated duals, and the Mészáros–Morales–Striker integral equivalence between the order polytope of a strongly planar poset and the unit-flow polytope of its truncated dual, together with its concrete instantiation on every skew Young diagram poset `YoungDiagram.SkewCell inner outer`.

**Main declarations**

- **Hasse cover edges and planar Hasse duals**: `Order.HasseEdge`, `Order.toBounded`, `Order.IsHasseChain`, `Order.PlanarHasseDual`, `Order.IsStronglyPlanar`.
- **Order-to-flow affine correspondence**: `Order.PlanarHasseDual.extend`, `Order.PlanarHasseDual.extendLin`, `Order.PlanarHasseDual.toFlowMap`, `Order.PlanarHasseDual.exists_prefix_weights_all`, `Order.PlanarHasseDual.ofFlowMap`, `Order.PlanarHasseDual.orderPolytope_bijection_flowPolytope`, `Order.PlanarHasseDual.lattice_affineSpan_bijection`, `Order.PlanarHasseDual.isIntegralEquiv_orderPolytope_flowPolytope`, `Order.PlanarHasseDual.integrallyEquivalent_orderPolytope_flowPolytope`.
- **Concrete witness**: `Order.finTwoPlanarHasseDual`, `Order.isStronglyPlanar_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Proves the Mészáros-Morales-Striker theorem establishing an integral affine isomorphism between the Stanley order polytope of a strongly planar poset and the unit-flow polytope of its truncated dual. (33 declarations; Mészáros, Morales & Striker 2019; Stanley 1986)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Trotter 2001](https://doi.org/10.56021/9780801844256), *Combinatorics and Partially Ordered Sets*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Mészáros, Morales & Striker 2019](https://doi.org/10.1007/s00454-019-00073-2), *On Flow Polytopes, Order Polytopes, and Certain Faces of the Alternating Sign Matrix Polytope*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*


### Real Flow Polytopes, Normalized Lattice Volume, and the Lidskii Volume Formula

`PaperLib.Combinatorics.FlowPolytope.Volume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FlowPolytope/Volume.lean) · 65 public theorems · 29 definitions · 1,478 lines

Real nonnegative flow polytopes on acyclic ordered directed multigraphs, their intrinsic normalized lattice volume via the integer-flow lattice, and a proof under standard Lean axioms of the Postnikov--Stanley / Baldoni--Vergne (Lidskii) volume formula equating the normalized volume of an augmented unit-source flow polytope to the number of nonnegative integer Kostant flows with indegree-shifted net flow.

**Main declarations**

- `FlowPolytope.realNetFlow`, `FlowPolytope.realFlowPolytope`, `FlowPolytope.flowKerSubspace`, `FlowPolytope.intFlowLattice`, `FlowPolytope.unitNetFlow`, `FlowPolytope.CRYEdge`, `FlowPolytope.cryPolytope`.
- `FlowPolytope.augSrc`, `FlowPolytope.augDst`, `FlowPolytope.augmentedFlowPolytope`, `FlowPolytope.projectedFlowPolytope`, `FlowPolytope.flowKerEquiv`, `FlowPolytope.intFlowHaarMeasure`, `FlowPolytope.addHaar_eq_of_intBasis`, `FlowPolytope.normalizedFlowVolume`, `FlowPolytope.cryNormalizedVolume`.
- `FlowPolytope.volume_projectedFlowPolytope_eq_add_children`, `FlowPolytope.volume_projectedFlowPolytope_eq_zero_of_indeg_zero_outdeg_pos`, `FlowPolytope.volume_projectedFlowPolytope_terminal`.
- `FlowPolytope.inDeg`, `FlowPolytope.KostantFlow`, `FlowPolytope.kostantFlowEquiv`, `FlowPolytope.factorial_mul_volume_projectedFlowPolytope_eq_card_kostantFlow`, `FlowPolytope.normalizedFlowVolume_eq_card_kostantFlow`, `FlowPolytope.cryNormalizedVolume_eq_card_kostantFlow`.
- Concrete witnesses: `FlowPolytope.cryNormalizedVolume_one`, `FlowPolytope.cryNormalizedVolume_two`, `FlowPolytope.realFlowPolytope_nonempty_witness`, `FlowPolytope.not_mem_realFlowPolytope_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves projection invariance of normalized lattice volume, unimodular simplex volume normalizations, Kostant flow reduction identities, and the Baldoni-Vergne-Lidskii volume formula. (65 declarations; Baldoni & Vergne 2008; Postnikov 2009; Mészáros & Morales 2013; Mészáros & Morales 2019)

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Baldoni & Vergne 2008](https://doi.org/10.1007/s00031-008-9019-8), *Kostant Partitions Functions and Flow Polytopes*; [Postnikov 2009](https://doi.org/10.1093/imrn/rnn153), *Permutohedra, Associahedra, and Beyond*; [Mészáros & Morales 2013](https://doi.org/10.1093/imrn/rnt212), *Flow Polytopes of Signed Graphs and the Kostant Partition Function*; [Mészáros & Morales 2019](https://doi.org/10.1007/s00209-019-02283-z), *Volumes and Ehrhart polynomials of flow polytopes*


