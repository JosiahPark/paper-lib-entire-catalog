# Nowhere Zero Flow

Area `PaperLib.Combinatorics.NowhereZeroFlow` of DeepMind's PaperLib: 12 modules, 443 public theorems, 113 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 84 | Multigraph Nowhere-Zero Flows and Directed Cycle Indicators |
| `CircularFlow` | 69 | Circular Nowhere-Zero Flows, Circular Flow Number, and Balanced Valuations |
| `EightFlow` | 34 | Jaeger's 8-Flow Theorem, Tait–Tutte Cubic 4-Flows, and Tutte's 4-Flow Conjecture |
| `FlowSpace` | 18 | Locally Zero-Sum Vertex Functions and Flow Space Cardinality |
| `GroupFlow` | 29 | Tutte's Flow-Counting Invariance and Group-Flow Theorem |
| `Jaeger` | 25 | Bridge Obstruction, Characteristic-`2` Flows, and Jaeger's `4`-Flow and `8`-Flow Theorems |
| `Lifting` | 14 | Integer Flow Lifting and Reconfiguration Transfer |
| `ModuloOrientation` | 44 | Modulo-$k$ Orientations, Nowhere-Zero $3$-Flows, and Configuration-Model Transfer |
| `Reconfiguration` | 48 | Flow Reconfiguration Graphs, Eulerian Orientations, and Sign-Flow Decomposition |
| `Reduction` | 42 | Reduction of Nowhere-Zero Flow Reconfiguration to Balanced Pairs |
| `SixFlow` | 6 | Seymour's 6-Flow Theorem |
| `UnitVectorFlow` | 30 | Unit Vector Flows and Canonical Open Flow Conjectures |

### Multigraph Nowhere-Zero Flows and Directed Cycle Indicators

`PaperLib.Combinatorics.NowhereZeroFlow.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NowhereZeroFlow/Basic.lean) · 84 public theorems · 14 definitions · 815 lines

Foundational theory of boundary operators, reorientation transport, nowhere-zero group flows, outward edge values, balanced incident pairs, and signed directed-cycle indicator flows on multigraphs (`Graph α β`), built directly on `Graph.Orientation`, `TauCeti.Assignment`, and `Graph.Walk`.

**Main declarations**

- `Graph.Orientation.boundary`, `Graph.Orientation.toAssignment`, `Graph.Orientation.boundary_eq_excessAt`, `Graph.Orientation.relSign`, `Graph.Orientation.transportFlow`, `Graph.Orientation.IsFlow`, `Graph.Orientation.IsNowhereZeroFlow`: boundary operator, bridge to `TauCeti.excessAt`, reorientation transport, and nowhere-zero group flows.
- `Graph.Orientation.outwardVal`, `Graph.Orientation.sum_outwardVal_eq_neg_boundary`, `Graph.Orientation.isFlow_iff_sum_outwardVal_inc_eq_zero`, `Graph.Orientation.IsBalancedPairAt`, `Graph.Orientation.HasBalancedPair`: outward edge values, the Kirchhoff equation, and balanced incident pairs.
- `Graph.DirectedCycle`, `Graph.DirectedCycle.reverse`, `Graph.DirectedCycle.ofIsLoopAt`, `Graph.Orientation.walkIndicator`, `Graph.DirectedCycle.indicator`, `Graph.DirectedCycle.isFlow_indicator`, `Graph.DirectedCycle.exists_ends_at_vertex`: directed cycles, loop cycles, signed walk and cycle indicator flows, and exact vertex incidence in loopless multigraphs.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Multigraph Nowhere-Zero Flows and Directed Cycle Indicators. (25 declarations; Tutte 1954; Tutte 1966; Jaeger, Linial, Payan & Tarsi 1992)
- *theorem, close match* — Theorems proved under standard Lean axioms in Multigraph Nowhere-Zero Flows and Directed Cycle Indicators. (25 declarations; Tutte 1954; Tutte 1966; Jaeger, Linial, Payan & Tarsi 1992)
- *theorem, close match* — Theorems proved under standard Lean axioms in Multigraph Nowhere-Zero Flows and Directed Cycle Indicators. (25 declarations; Tutte 1954; Tutte 1966; Jaeger, Linial, Payan & Tarsi 1992)
- *theorem, close match* — Theorems proved under standard Lean axioms in Multigraph Nowhere-Zero Flows and Directed Cycle Indicators. (9 declarations; Tutte 1954; Tutte 1966; Jaeger, Linial, Payan & Tarsi 1992)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-010-9), *A Contribution to the Theory of Chromatic Polynomials*; [Tutte 1966](https://doi.org/10.1016/s0021-9800(66)80004-2), *On the algebraic theory of graph colorings*; [Jaeger, Linial, Payan & Tarsi 1992](https://doi.org/10.1016/0095-8956(92)90016-q), *Group connectivity of graphs - A nonhomogeneous analogue of nowhere-zero flow properties*


### Circular Nowhere-Zero Flows, Circular Flow Number, and Balanced Valuations

`PaperLib.Combinatorics.NowhereZeroFlow.CircularFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NowhereZeroFlow/CircularFlow.lean) · 69 public theorems · 8 definitions · 1,457 lines

Flags: 2 formalization caveats

This module develops circular nowhere-zero $r$-flows (`Graph.Orientation.IsCircularFlow`, `Graph.HasCircularFlow`), the circular flow number $\phi(G)$ (`Graph.circularFlowNumber`), and balanced valuations (`Graph.IsBalancedValuation`, `Graph.IsOrientableBalancedValuation`, `Graph.phiCut`, `Graph.valuationFlowNumber`) on finite multigraphs (`Graph α β`).

**Main declarations**

- `Graph.Orientation.IsCircularFlow`, `Graph.HasCircularFlow`, `Graph.circularFlowNumber`: circular nowhere-zero $r$-flows, feasibility, and the infimum circular flow number.
- `Graph.Orientation.exists_isCircularFlow_of_abs_mem_Icc`, `Graph.HasCircularFlow.of_isIntKFlow`, `Graph.HasCircularFlow.exists_isIntKFlow_nat`, `Graph.HasCircularFlow.contractEdges`, `Graph.circularFlowNumber_contractEdges_le`, `Graph.Iso.hasCircularFlow_iff`, `Graph.Iso.circularFlowNumber_eq`, `Graph.IsBridge.not_hasCircularFlow`: orientation adjustment, integer flow extraction, contraction monotonicity, isomorphism invariance, and bridge obstruction.
- `Graph.vertexSum`, `Graph.IsBalancedValuation`, `Graph.IsOrientableBalancedValuation`, `Graph.phiCut`, `Graph.valuationFlowNumber`: vertex valuation sums, balanced and orientable balanced valuations, cut ratios $\phi(S, b)$, and $\phi(b) = \sup_{S \sqsubset G} \phi(S, b)$.
- `Graph.exists_hasCircularFlow_iff_exists_orientableBalancedValuation`, `Graph.exists_hasCircularFlow_iff_exists_orientableBalancedValuation_of_loopless`, `Graph.circularFlowNumber_eq_sInf_valuationFlowNumber`, `Graph.exists_valuationFlowNumber_eq_circularFlowNumber`, `Graph.hasCircularFlow_circularFlowNumber`, `Graph.exists_isNowhereZeroFlow_fin2_zmod2_of_circularFlowNumber_le_four`: balanced-valuation characterization, attainment of $\phi(G)$, and $(\mathbb{Z}/2\mathbb{Z})^2$ flow extraction when $\phi(G) \le 4$.
- `Graph.circularFlowNumber_banana_bool_fin_two`, `Graph.not_hasCircularFlow_banana_bool_fin_one`, `Graph.hasCircularFlow_k4_four_and_not_three`: non-vacuity and sharpness witnesses on $B_2$, $B_1$, and $K_4$.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Circular Nowhere-Zero Flows, Circular Flow Number, and Balanced Valuations. (25 declarations; Jaeger 1976; Thomassen 2011; Jaeger, Linial, Payan & Tarsi 1992)
- *theorem, close match* — Theorems proved under standard Lean axioms in Circular Nowhere-Zero Flows, Circular Flow Number, and Balanced Valuations. (25 declarations; Jaeger 1976; Thomassen 2011; Jaeger, Linial, Payan & Tarsi 1992)
- *theorem, close match* — Theorems proved under standard Lean axioms in Circular Nowhere-Zero Flows, Circular Flow Number, and Balanced Valuations. (19 declarations; Jaeger 1976; Thomassen 2011; Jaeger, Linial, Payan & Tarsi 1992)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Jaeger 1976](https://doi.org/10.1090/s0002-9939-1976-0427156-5), *Balanced valuations and flows in multigraphs*; [Thomassen 2011](https://doi.org/10.1016/j.jctb.2011.09.003), *The weak 3-flow conjecture and the weak circular flow conjecture*; [Jaeger, Linial, Payan & Tarsi 1992](https://doi.org/10.1016/0095-8956(92)90016-q), *Group connectivity of graphs - A nonhomogeneous analogue of nowhere-zero flow properties*


### Jaeger's 8-Flow Theorem, Tait–Tutte Cubic 4-Flows, and Tutte's 4-Flow Conjecture

`PaperLib.Combinatorics.NowhereZeroFlow.EightFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NowhereZeroFlow/EightFlow.lean) · 34 public theorems · 12 definitions · 793 lines

Flags: states conjecture(s)

This module proves **Jaeger's 8-Flow Theorem** (1979) in integer `8`-flow and `(Fin 3 → ZMod 2)` group-flow forms, provides `SimpleGraph` bridges for group-flow order invariance and nowhere-zero `6`- and `8`-flows, establishes the **Tait–Tutte equivalence** between proper `3`-edge-colorings and nowhere-zero `(ZMod 2 × ZMod 2)`-flows (and integer `4`-flows) on finite `3`-regular graphs, states **Tutte's 4-Flow Conjecture** (`SimpleGraph.TutteFourFlowConjecture`) together with its universe-polymorphic eliminator and `2`-edge-connected component reduction, and proves concrete positive (`K₄`) and sharpness (`SimpleGraph.petersenGraph`) witnesses under standard Lean axioms.

**Main declarations**

- `Graph.Orientation.exists_isIntKFlow_eight_of_forall_not_isBridge`, `Graph.exists_isIntKFlow_eight_of_forall_not_isBridge`, `Graph.Orientation.exists_isNowhereZeroFlow_fin_three_zmod2_of_forall_not_isBridge`, `Graph.exists_isNowhereZeroFlow_fin_three_zmod2_of_forall_not_isBridge`: **Jaeger's 8-Flow Theorem** on finite bridgeless multigraphs.
- `SimpleGraph.exists_isNowhereZeroFlow_iff_of_card_eq`, `SimpleGraph.exists_isNowhereZeroFlow_iff_exists_isIntKFlow`, `SimpleGraph.exists_isIntKFlow_six_of_forall_not_isBridge`, `SimpleGraph.exists_isIntKFlow_eight_of_forall_not_isBridge`, `SimpleGraph.exists_isNowhereZeroFlow_fin_three_zmod2_of_forall_not_isBridge`: `SimpleGraph` flow bridges (along with `IsEdgeConnected 2` specializations).
- `Graph.Orientation.nonempty_edgeColoring_fin3_iff_exists_isNowhereZeroFlow_klein`, `Graph.nonempty_edgeColoring_fin3_iff_exists_isIntKFlow_four`, `SimpleGraph.nonempty_lineGraph_coloring_fin3_iff_exists_isIntKFlow_four`, `SimpleGraph.nonempty_edgeColoring_fin3_iff_exists_isIntKFlow_four`: **Tait–Tutte theorem**.
- `SimpleGraph.TutteFourFlowConjecture`, `SimpleGraph.TutteFourFlowConjecture.exists_isIntKFlow_four`, `SimpleGraph.tutteFourFlowConjecture_iff_forall_isEdgeConnected_two`: **Tutte's 4-Flow Conjecture** and `2`-edge-connected component reduction.
- `SimpleGraph.exists_isIntKFlow_four_completeGraph_fin4`, `SimpleGraph.isEdgeConnected_three_petersenGraph`, `SimpleGraph.edgeConnectivity_petersenGraph`, `SimpleGraph.not_exists_isIntKFlow_four_petersenGraph`, `SimpleGraph.petersenGraph_tutteFourFlow_obstruction`: `K₄` and Petersen graph witnesses.

**Literature-linked results**

- *conjecture, exact match* — Tutte's 4-flow conjecture for bridgeless graphs without a Petersen graph minor. (1 declaration; Jaeger 1979; Tutte 1966)
- *theorem, close match* — Theorems proved under standard Lean axioms in Jaeger's 8-Flow Theorem, Tait–Tutte Cubic 4-Flows, and Tutte's 4-Flow Conjecture. (25 declarations; Jaeger 1979; Seymour 1981; Tutte 1954)
- *theorem, close match* — Theorems proved under standard Lean axioms in Jaeger's 8-Flow Theorem, Tait–Tutte Cubic 4-Flows, and Tutte's 4-Flow Conjecture. (9 declarations; Jaeger 1979; Seymour 1981; Tutte 1954)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Jaeger 1979](https://doi.org/10.1016/0095-8956(79)90057-1), *Flows and generalized coloring theorems in graphs*; [Tutte 1966](https://doi.org/10.1016/s0021-9800(66)80004-2), *On the algebraic theory of graph colorings*; [Seymour 1981](https://doi.org/10.1016/0095-8956(81)90058-7), *Nowhere-zero 6-flows*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-010-9), *A Contribution to the Theory of Chromatic Polynomials*


### Locally Zero-Sum Vertex Functions and Flow Space Cardinality

`PaperLib.Combinatorics.NowhereZeroFlow.FlowSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NowhereZeroFlow/FlowSpace.lean) · 18 public theorems · 4 definitions · 760 lines

Characterization of the image of the graph boundary operator `Graph.Orientation.boundary` via locally zero-sum vertex functions (`Graph.IsLocallyZeroSum`, following Jaeger, Linial, Payan, and Tarsi 1992, Proposition 2.1), together with the spanning-forest parameterization and exact cardinality `|A| ^ G.cyclomaticNumber` of the `A`-flow space and each nonempty boundary fibre.

**Main declarations**

- `Graph.IsLocallyZeroSum`, `Graph.isLocallyZeroSum_def`, `Graph.isLocallyZeroSum_zero`, `Graph.IsLocallyZeroSum.add`, `Graph.IsLocallyZeroSum.neg`, `Graph.IsLocallyZeroSum.sub`, `Graph.IsLocallyZeroSum.of_isSpanningSubgraph`, `Graph.IsSpanningForest.isLocallyZeroSum_iff`: locally zero-sum vertex functions on finite-vertex multigraphs and transfer along spanning subgraphs and spanning forests.
- `Graph.Orientation.isLocallyZeroSum_boundary`, `Graph.Orientation.exists_boundary_eq_of_isLocallyZeroSum`, `Graph.Orientation.exists_boundary_eq_iff`: exact characterization of boundary realizability for `o.boundary`.
- `Graph.Orientation.isFlowRestrictEquiv`, `Graph.Orientation.boundaryEqEquivIsFlow`, `Graph.Orientation.card_isFlow_eq`, `Graph.Orientation.card_boundary_eq`, `Graph.Orientation.card_boundary_eq_zero`: parameterization of `o.IsFlow` by co-forest edges and exact cardinalities of flow spaces and boundary fibres.
- `Graph.Orientation.card_isFlow_k4_zmod_three`, `Graph.Orientation.exists_boundary_eq_banana_nonzero`, `Graph.Orientation.not_exists_boundary_eq_disconnected`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Locally Zero-Sum Vertex Functions and Flow Space Cardinality. (18 declarations; Tutte 1954; Tutte 1966; Jaeger, Linial, Payan & Tarsi 1992)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-010-9), *A Contribution to the Theory of Chromatic Polynomials*; [Tutte 1966](https://doi.org/10.1016/s0021-9800(66)80004-2), *On the algebraic theory of graph colorings*; [Jaeger, Linial, Payan & Tarsi 1992](https://doi.org/10.1016/0095-8956(92)90016-q), *Group connectivity of graphs - A nonhomogeneous analogue of nowhere-zero flow properties*


### Tutte's Flow-Counting Invariance and Group-Flow Theorem

`PaperLib.Combinatorics.NowhereZeroFlow.GroupFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NowhereZeroFlow/GroupFlow.lean) · 29 public theorems · 14 definitions · 988 lines

This module formalizes Tutte's flow-counting polynomial invariance and Group-Flow Theorem for nowhere-zero abelian group flows and integer $k$-flows on finite-edge multigraphs (`Graph α β`). It defines `Graph.Orientation.flowCount` and `Graph.flowCount`, establishes orientation and multigraph isomorphism invariance, the empty-edge base case, bridge/coloop vanishing, loop deletion, and the non-loop deletion-contraction identity, deduces invariance across finite abelian groups of equal cardinality, and derives Tutte's Group-Flow Theorem via `Graph.Orientation.exists_intLift`.

**Main declarations**

- `Graph.Orientation.flowCount`, `Graph.Orientation.flowCount_def`, `Graph.Orientation.flowCount_eq_natCard`, `Graph.Orientation.flowCount_eq_of_orientation`, `Graph.Orientation.flowCount_pos_iff`, `Graph.Orientation.flowCount_eq_zero_iff`, `Graph.flowCount`, `Graph.flowCount_def`, `Graph.Orientation.flowCount_eq`, `Graph.Orientation.exists_isNowhereZeroFlow_iff_flowCount_pos`, `Graph.Iso.flowCount_eq`.
- `Graph.flowCount_eq_one_of_edgeSet_empty`, `Graph.flowCount_eq_zero_of_isBridge`, `Graph.flowCount_eq_zero_of_cycleMatroid_isColoop`.
- `Graph.instFiniteEdgeSetContractEdges`, `Graph.Orientation.contractEdges`, `Graph.Orientation.contractEdges_tail`, `Graph.Orientation.contractEdges_head`, `Graph.flowCount_deleteEdges_isLoopAt`, `Graph.flowCount_contractEdges_eq_add_deleteEdges`.
- `Graph.flowCount_eq_of_card_eq`, `Graph.Orientation.flowCount_eq_of_card_eq`, `Graph.Orientation.exists_isNowhereZeroFlow_iff_of_card_eq`, `Graph.exists_isNowhereZeroFlow_iff_of_card_eq`, `Graph.Orientation.exists_isNowhereZeroFlow_iff_exists_isIntKFlow`, `Graph.exists_isNowhereZeroFlow_iff_exists_isIntKFlow`.
- `Graph.flowCount_banana_bool_fin_one`, `Graph.flowCount_banana_bool_fin_two`, `Graph.flowCount_banana_bool_fin_two_klein_eq_zmod_four`, `Graph.flowCount_k4_zmod_two`, `Graph.flowCount_k4_zmod_three`, `Graph.flowCount_k4_klein_eq_zmod_four`, `Graph.exists_k4_fin_three_zmod_two_flow_iff_int_eight_flow`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Tutte's Flow-Counting Invariance and Group-Flow Theorem. (25 declarations; Tutte 1966; Jaeger, Linial, Payan & Tarsi 1992; Tutte 1954)
- *theorem, close match* — Theorems proved under standard Lean axioms in Tutte's Flow-Counting Invariance and Group-Flow Theorem. (4 declarations; Tutte 1966; Jaeger, Linial, Payan & Tarsi 1992; Tutte 1954)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Tutte 1966](https://doi.org/10.1016/s0021-9800(66)80004-2), *On the algebraic theory of graph colorings*; [Jaeger, Linial, Payan & Tarsi 1992](https://doi.org/10.1016/0095-8956(92)90016-q), *Group connectivity of graphs - A nonhomogeneous analogue of nowhere-zero flow properties*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-010-9), *A Contribution to the Theory of Chromatic Polynomials*


### Bridge Obstruction, Characteristic-`2` Flows, and Jaeger's `4`-Flow and `8`-Flow Theorems

`PaperLib.Combinatorics.NowhereZeroFlow.Jaeger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NowhereZeroFlow/Jaeger.lean) · 25 public theorems · 2 definitions · 1,417 lines

This module develops the cut-boundary identity and bridge obstruction for group-valued flows, characteristic-`2` vertex, cut, and even-subgraph flow characterizations, fundamental-cycle `ZMod 2`-flows on spanning trees together with dyadic lifting to integer `2 ^ d`-flows, and proves **Jaeger's `4`-flow theorem** (every `4`-edge-connected finite multigraph admits a nowhere-zero `(Fin 2 → ZMod 2)`-flow and integer `4`-flow) and **Jaeger's `8`-flow theorem** (every finite bridgeless multigraph admits a nowhere-zero `(Fin 3 → ZMod 2)`-flow and integer `8`-flow), yielding the equivalence between bridgelessness and existence of nowhere-zero `8`-flows on finite multigraphs together with sharpness witnesses on `B_4`, `B_1`, and `K_4`.

**Main declarations**

- `Graph.Orientation.sum_boundary_filter_mem`, `Graph.IsBridge.flow_eq_zero`, `Graph.IsBridge.not_isNowhereZeroFlow`, `Graph.IsBridge.not_isIntKFlow`: cut-boundary sum identity and vanishing of every flow on a bridge.
- `Graph.Orientation.boundary_eq_sum_isNonloopAt_of_add_self_eq_zero`, `Graph.Orientation.boundary_eq_sum_inc_of_loopless_of_add_self_eq_zero`, `Graph.Orientation.isFlow_iff_forall_sum_inc_eq_zero_of_loopless`, `Graph.Orientation.isNowhereZeroFlow_iff_of_loopless`, `Graph.Orientation.isFlow_iff_forall_sum_edgeCut_eq_zero_of_add_self_eq_zero`, `Graph.Orientation.isFlow_zmod2_iff_isEven_restrict`: characteristic-`2` vertex, cut, and even-subgraph flow characterizations.
- `Graph.Orientation.exists_isFlow_zmod2_of_isSpanningTree`, `Graph.Orientation.exists_isFlow_int_sign_of_isFlow_zmod2`, `Graph.Orientation.exists_isIntKFlow_two_pow_of_isNowhereZeroFlow`, `Graph.Orientation.exists_isIntKFlow_four_of_isNowhereZeroFlow`, `Graph.Orientation.exists_isIntKFlow_eight_of_isNowhereZeroFlow`: spanning-tree fundamental-cycle `ZMod 2`-flows and dyadic lifting to integer `2 ^ d`-, `4`-, and `8`-flows.
- `Graph.Orientation.exists_isNowhereZeroFlow_fin2_zmod2`, `Graph.Orientation.exists_isIntKFlow_four`: Jaeger's `4`-flow theorem.
- `Graph.Orientation.exists_isNowhereZeroFlow_fin3_zmod2`, `Graph.Orientation.exists_isIntKFlow_eight`, `Graph.Orientation.exists_isNowhereZeroFlow_fin3_zmod2_iff_forall_not_isBridge`, `Graph.Orientation.exists_isIntKFlow_eight_iff_forall_not_isBridge`, `Graph.Orientation.tfae_jaeger_eight_flow`: Jaeger's `8`-flow theorem and the four-way bridgeless `8`-flow characterization.
- `Graph.exists_four_le_edgeCut_and_isIntKFlow_four_banana_four`, `Graph.not_exists_isIntKFlow_eight_banana_one`, `Graph.completeFour_bridgeless_not_isIntKFlow_three_and_isIntKFlow_four`: concrete non-vacuity and sharpness witnesses on `B_4`, `B_1`, and `K_4`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Bridge Obstruction, Characteristic-2 Flows, and Jaeger's 4-Flow and 8-Flow Theorems. (25 declarations; Jaeger 1979; Seymour 1981; Tutte 1954)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Jaeger 1979](https://doi.org/10.1016/0095-8956(79)90057-1), *Flows and generalized coloring theorems in graphs*; [Seymour 1981](https://doi.org/10.1016/0095-8956(81)90058-7), *Nowhere-zero 6-flows*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-010-9), *A Contribution to the Theory of Chromatic Polynomials*


### Integer Flow Lifting and Reconfiguration Transfer

`PaperLib.Combinatorics.NowhereZeroFlow.Lifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NowhereZeroFlow/Lifting.lean) · 14 public theorems · 2 definitions · 660 lines

Rounding of $[0, 1]$-valued assignments with integral boundary, integer lifts of nowhere-zero $\mathbb{Z}_k$-flows, Tutte's lifting theorem, connectedness of lift fibres in $\mathcal{F}(G, k)$, lifting of cycle steps of value $1$ and $2$, and transfer of $\{ \pm 1, \pm 2 \}$-reconfiguration of $\mathbb{Z}_k$-flows to integer $k$-flow-connectedness on finite multigraphs (`Graph α β`).

**Main declarations**

- `Graph.Orientation.exists_zeroOne_rounding`: $\{0, 1\}$-rounding of $[0, 1]$-valued edge assignments preserving integral vertex boundaries and boundary values $\{0, 1\}$.
- `Graph.Orientation.IsIntLift`, `Graph.Orientation.isIntLift_def`, `Graph.Orientation.isIntLift_transportFlow_iff`, `Graph.Orientation.IsIntLift.isIntKFlow`, `Graph.Orientation.IsIntLift.mod_eq`, `Graph.Orientation.isNowhereZeroFlow_cast_zmod`: integer lifts of nowhere-zero `ZMod k`-flows and residue reduction of integer `k`-flows.
- `Graph.Orientation.exists_intLift`: Tutte's lifting theorem for nowhere-zero `ZMod k`-flows.
- `Graph.Orientation.intLift_reachable_of_same_mod`: connectedness of the fibre of integer lifts of a fixed `ZMod k`-flow inside `o.intFlowGraph k`.
- `Graph.Orientation.isIntLift_add_indicator_of_step_one`, `Graph.Orientation.exists_intLift_step_two`: lifting of single-cycle steps of values `1` and `2`.
- `Graph.Orientation.isKFlowConnected_of_isTJoined_pm_one_two`, `Graph.isKFlowConnected_of_isTJoined_pm_one_two`: transfer from `{1, -1, 2, -2}`-joinedness of `ZMod k`-flows to integer `k`-flow-connectedness.
- `Graph.exists_isIntLift_banana_bool_fin_two_three`, `Graph.exists_not_isIntLift_banana_bool_fin_two_three`: positive and negative non-vacuity witnesses for `Graph.Orientation.IsIntLift`.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Integer Flow Lifting and Reconfiguration Transfer. (14 declarations; Bouchet 1983; Jaeger, Linial, Payan & Tarsi 1992; Kochol 2002)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Bouchet 1983](https://doi.org/10.1016/0095-8956(83)90041-2), *Nowhere-zero integral flows on a bidirected graph*; [Jaeger, Linial, Payan & Tarsi 1992](https://doi.org/10.1016/0095-8956(92)90016-q), *Group connectivity of graphs - A nonhomogeneous analogue of nowhere-zero flow properties*; [Kochol 2002](https://doi.org/10.1006/eujc.2001.0563), *Superposition and Constructions of Graphs Without Nowhere-zero k-flows*


### Modulo-$k$ Orientations, Nowhere-Zero $3$-Flows, and Configuration-Model Transfer

`PaperLib.Combinatorics.NowhereZeroFlow.ModuloOrientation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NowhereZeroFlow/ModuloOrientation.lean) · 44 public theorems · 15 definitions · 1,294 lines

Flags: states conjecture(s)

This module develops the theory of modulo-$k$ orientations of finite simple graphs, their equivalence with nowhere-zero $3$-flows, the canonical open-conjecture predicates of Tutte and Jaeger, the half-edge orientation equivalence on simple Bollobás pairings, and the Bollobás–Wormald configuration-model-to-simple-graph asymptotic transfer theorem:

1. **Modulo-$k$ orientations of finite simple graphs**: `SimpleGraph.IsModuloOrientation`, `SimpleGraph.HasModuloOrientation`, reversal and isomorphism invariance, the vertex degree identity `SimpleGraph.inDegree_add_outDegree_eq_degree`, the in-degree characterization on `(4 * p + 1)`-regular graphs (`SimpleGraph.isModuloOrientation_iff_inDegree_eq_of_isRegularOfDegree`, specialized to `5`-regular and `9`-regular graphs), and the balance/evenness theorem (`SimpleGraph.card_inDegree_eq_card_outDegree_of_isModuloOrientation`).
2. **Nowhere-zero flows on simple graphs and Tutte/Jaeger predicates**: `SimpleGraph.HasNowhereZeroFlow`, `SimpleGraph.HasNowhereZeroIntKFlow`, the three-way equivalence between nowhere-zero integer `3`-flows, nowhere-zero `ZMod 3`-flows, and modulo-`3` orientations (`SimpleGraph.hasNowhereZeroFlow_zmod_three_iff_hasModuloOrientation_three`, `SimpleGraph.hasNowhereZeroIntKFlow_three_iff_hasModuloOrientation_three`), and the canonical conjecture predicates `SimpleGraph.TutteThreeFlowConjecture`, `SimpleGraph.TutteThreeFlowConjectureRegular`, and `SimpleGraph.JaegerModuloOrientationConjecture`.
3. **Half-edge orientations of pairings and exact bijection on simple pairings**: `SimpleGraph.IsPairingOrientation`, `SimpleGraph.pairingInDegree`, `SimpleGraph.IsModuloPairingOrientation`, the exact equivalence `SimpleGraph.pairingOrientationEquivDigraphOrientation` on simple pairings preserving vertex in-degrees, and the modulo-orientation transfer `SimpleGraph.exists_isModuloPairingOrientation_iff_hasModuloOrientation`.
4. **Configuration-model-to-simple-graph transfer**: the general Bollobás–Wormald transfer theorem `SimpleGraph.tendsto_uniformPrescribedDegreeMeasure_of_configPairingMeasure`, its automatic specialization to constant `d`-regular graphs `SimpleGraph.tendsto_uniformRegularMeasure_of_configPairingMeasure` using the McKay–Wormald simplicity lower bound, and conditional transfer onto asymptotically almost sure events such as `k`-edge-connectivity (`SimpleGraph.tendsto_cond_measure_real_of_tendsto_one`).
5. **Non-vacuity witnesses**: `K_{9, 9}` on `Bool × Fin 9` is `9`-regular, `9`-edge-connected (hence `8`-edge-connected), and admits an explicit modulo-`5` orientation; `K_2` on `Fin 2` admits no modulo-`3` orientation.

**Main declarations**

- `SimpleGraph.IsModuloOrientation`, `SimpleGraph.HasModuloOrientation`, `SimpleGraph.isModuloOrientation_iff_zmod`, `SimpleGraph.IsModuloOrientation.reverse`, `SimpleGraph.Iso.hasModuloOrientation_iff`, `SimpleGraph.inDegree_add_outDegree_eq_degree`, `SimpleGraph.isModuloOrientation_iff_inDegree_eq_of_isRegularOfDegree`, `SimpleGraph.isModuloOrientation_three_iff_inDegree_one_or_four`, `SimpleGraph.isModuloOrientation_five_iff_inDegree_two_or_seven`, `SimpleGraph.card_inDegree_eq_card_outDegree_of_isModuloOrientation`.
- `SimpleGraph.HasNowhereZeroFlow`, `SimpleGraph.HasNowhereZeroIntKFlow`, `SimpleGraph.hasNowhereZeroFlow_zmod_three_iff_hasModuloOrientation_three`, `SimpleGraph.hasNowhereZeroIntKFlow_three_iff_hasModuloOrientation_three`, `SimpleGraph.TutteThreeFlowConjecture`, `SimpleGraph.TutteThreeFlowConjectureRegular`, `SimpleGraph.JaegerModuloOrientationConjecture`.
- `SimpleGraph.IsPairingOrientation`, `SimpleGraph.pairingInDegree`, `SimpleGraph.IsModuloPairingOrientation`, `SimpleGraph.pairingOrientationEquivDigraphOrientation`, `SimpleGraph.exists_isModuloPairingOrientation_iff_hasModuloOrientation`.
- `SimpleGraph.tendsto_uniformPrescribedDegreeMeasure_of_configPairingMeasure`, `SimpleGraph.tendsto_uniformRegularMeasure_of_configPairingMeasure`, `SimpleGraph.tendsto_cond_measure_real_of_tendsto_one`.
- `SimpleGraph.exists_nineRegular_eightEdgeConnected_hasModuloOrientation_five`, `SimpleGraph.not_hasModuloOrientation_three_top_fin_two`.

**Literature-linked results**

- *conjecture, exact match* — Tutte's 3-flow conjecture asserting every 4-edge-connected graph admits a nowhere-zero 3-flow. (1 declaration; Thomassen 2011; Jaeger, Linial, Payan & Tarsi 1992; Jaeger 1979)
- *conjecture, exact match* — Regularity formulation of Tutte's 3-flow conjecture for 5-regular 4-edge-connected graphs. (1 declaration; Thomassen 2011; Jaeger, Linial, Payan & Tarsi 1992; Jaeger 1979)
- *conjecture, exact match* — Jaeger's circular flow and modulo-k orientation conjecture on high-edge-connectivity graphs. (1 declaration; Thomassen 2011; Jaeger, Linial, Payan & Tarsi 1992; Jaeger 1979)
- *theorem, close match* — Supporting lemmas for Modulo-k Orientations, Nowhere-Zero 3-Flows, and Configuration-Model Transfer. (10 declarations; Thomassen 2011; Jaeger, Linial, Payan & Tarsi 1992; Jaeger 1979)
- *theorem, close match* — Theorems proved under standard Lean axioms in Modulo-k Orientations, Nowhere-Zero 3-Flows, and Configuration-Model Transfer. (25 declarations; Thomassen 2011; Jaeger, Linial, Payan & Tarsi 1992; Jaeger 1979)
- *theorem, close match* — Theorems proved under standard Lean axioms in Modulo-k Orientations, Nowhere-Zero 3-Flows, and Configuration-Model Transfer. (9 declarations; Thomassen 2011; Jaeger, Linial, Payan & Tarsi 1992; Jaeger 1979)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Thomassen 2011](https://doi.org/10.1016/j.jctb.2011.09.003), *The weak 3-flow conjecture and the weak circular flow conjecture*; [Jaeger, Linial, Payan & Tarsi 1992](https://doi.org/10.1016/0095-8956(92)90016-q), *Group connectivity of graphs - A nonhomogeneous analogue of nowhere-zero flow properties*; [Jaeger 1979](https://doi.org/10.1016/0095-8956(79)90057-1), *Flows and generalized coloring theorems in graphs*


### Flow Reconfiguration Graphs, Eulerian Orientations, and Sign-Flow Decomposition

`PaperLib.Combinatorics.NowhereZeroFlow.Reconfiguration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NowhereZeroFlow/Reconfiguration.lean) · 48 public theorems · 17 definitions · 983 lines

Reconfiguration theory for nowhere-zero group flows and integer $k$-flows on finite multigraphs (`Graph α β`), including cycle-addition steps, multi-cycle steps, $T$-joinedness, flow reconfiguration graphs $\mathcal{F}(G, A)$ and $\mathcal{F}(G, k)$, isomorphism invariance, Eulerian orientations of even multigraphs, edge-disjoint directed-cycle decomposition of balanced $\{-1, 0, 1\}$-flows, and concrete witnesses on banana multigraphs.

**Main declarations**

- `Graph.Orientation.IsFlowStep`, `Graph.Orientation.IsTStep`, `Graph.Orientation.IsTJoined`, `Graph.Orientation.IsFlowMultiStep`, `Graph.Orientation.IsFlowMultiStep.isTJoined`: single and multi-cycle reconfiguration steps and $T$-joinedness.
- `Graph.Orientation.flowGraph`, `Graph.Orientation.flowGraphIso`, `Graph.Orientation.IsFlowConnected`, `Graph.IsFlowConnected`, `Graph.Orientation.IsIntKFlow`, `Graph.Orientation.intFlowGraph`, `Graph.Orientation.intFlowGraphIso`, `Graph.Orientation.IsKFlowConnected`, `Graph.IsKFlowConnected`: reconfiguration graphs $\mathcal{F}(G, A)$ and $\mathcal{F}(G, k)$ and orientation independence.
- `Graph.Iso.mapOrientation`, `Graph.Iso.mapDirectedCycle`, `Graph.Iso.isFlowConnected_iff`, `Graph.Iso.isKFlowConnected_iff`: multigraph isomorphism invariance.
- `Graph.Orientation.IsEulerian`, `Graph.Orientation.isEulerian_iff_indegree_eq_outdegree`, `Graph.IsEven.exists_eulerian_orientation`, `Graph.Orientation.exists_cycle_decomposition_of_isFlow_sign`: Eulerian orientations and edge-disjoint cycle decomposition of $\{-1, 0, 1\}$-flows.
- `Graph.isFlowConnected_banana_bool_fin_two_zmod_two`, `Graph.not_exists_isNowhereZeroFlow_banana_bool_fin_one_zmod_two`, `Graph.not_isFlowConnected_banana_bool_fin_six_zmod_three`, `Graph.not_isKFlowConnected_banana_bool_fin_six_three`: positive and negative banana witnesses.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Flow Reconfiguration Graphs, Eulerian Orientations, and Sign-Flow Decomposition. (25 declarations; Bouchet 1983; Jaeger, Linial, Payan & Tarsi 1992; Kochol 2002)
- *theorem, related* — Theorems proved under standard Lean axioms in Flow Reconfiguration Graphs, Eulerian Orientations, and Sign-Flow Decomposition. (23 declarations; Bouchet 1983; Jaeger, Linial, Payan & Tarsi 1992; Kochol 2002)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Bouchet 1983](https://doi.org/10.1016/0095-8956(83)90041-2), *Nowhere-zero integral flows on a bidirected graph*; [Jaeger, Linial, Payan & Tarsi 1992](https://doi.org/10.1016/0095-8956(92)90016-q), *Group connectivity of graphs - A nonhomogeneous analogue of nowhere-zero flow properties*; [Kochol 2002](https://doi.org/10.1006/eujc.2001.0563), *Superposition and Constructions of Graphs Without Nowhere-zero k-flows*


### Reduction of Nowhere-Zero Flow Reconfiguration to Balanced Pairs

`PaperLib.Combinatorics.NowhereZeroFlow.Reduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NowhereZeroFlow/Reduction.lean) · 42 public theorems · 12 definitions · 1,431 lines

General reduction machinery for nowhere-zero group flow reconfiguration on finite even multigraphs (`Graph α β`), covering symmetric step-set conditions `(T1)` and `(T2)`, loop deletion, splitting off two incident edges at a vertex (and lifting flows and multi-cycle steps), constant flows on Eulerian orientations, and the inductive reduction to the `(LOCAL)` balanced-pair criterion.

**Main declarations**

- `Graph.IsStepSetSymmetric`, `Graph.IsStepSetConnected`, `Graph.HasDoubleInStepSet`: symmetry, connectivity `(T1)`, and doubling `(T2)` conditions on a step-value set `T : Set A`, together with universal-nonzero proofs and concrete positive/negative witnesses on `ZMod 3` and `ZMod 4`.
- `Graph.Orientation.restrictDeleteEdges`, `Graph.isTJoined_of_deleteLoop`, `Graph.isFlowConnected_of_deleteLoop`: loop-deletion reduction for `T`-joinedness and flow-connectedness.
- `Graph.splitOff`, `Graph.splitOffOrientation`, `Graph.splitOffLift`, `Graph.splitOffLiftEquiv`, `Graph.splitOffLift_bijective`, `Graph.splitOffLift_isFlowMultiStep`, `Graph.splitOffLift_isTJoined`: splitting off two edges at a vertex, bijection onto flows with a balanced pair, and lifting of multi-cycle steps and `T`-joinedness.
- `Graph.Orientation.constFlow`, `Graph.Orientation.constFlow_eq_or_isFlowMultiStep`, `Graph.exists_eulerian_constFlow_isBalancedPairAt`: constant flows on Eulerian orientations, multi-step connectivity between Eulerian constant flows, and existence in a balanced-pair class.
- `Graph.forall_isTJoined_of_local_balancedPair`: inductive reduction of global `T`-joinedness on a loop-deletion- and split-off-closed class of finite even multigraphs to `(LOCAL)`.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Reduction of Nowhere-Zero Flow Reconfiguration to Balanced Pairs. (25 declarations; Bouchet 1983; Jaeger, Linial, Payan & Tarsi 1992; Kochol 2002)
- *theorem, related* — Theorems proved under standard Lean axioms in Reduction of Nowhere-Zero Flow Reconfiguration to Balanced Pairs. (17 declarations; Bouchet 1983; Jaeger, Linial, Payan & Tarsi 1992; Kochol 2002)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Bouchet 1983](https://doi.org/10.1016/0095-8956(83)90041-2), *Nowhere-zero integral flows on a bidirected graph*; [Jaeger, Linial, Payan & Tarsi 1992](https://doi.org/10.1016/0095-8956(92)90016-q), *Group connectivity of graphs - A nonhomogeneous analogue of nowhere-zero flow properties*; [Kochol 2002](https://doi.org/10.1006/eujc.2001.0563), *Superposition and Constructions of Graphs Without Nowhere-zero k-flows*


### Seymour's 6-Flow Theorem

`PaperLib.Combinatorics.NowhereZeroFlow.SixFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NowhereZeroFlow/SixFlow.lean) · 6 public theorems · 5 definitions · 1,441 lines

This module proves **Seymour's 6-Flow Theorem** (1981) completely under standard Lean axioms over `Graph α β`: every finite bridgeless multigraph admits a nowhere-zero `(ZMod 2 × ZMod 3)`-flow and hence, via the Chinese Remainder Theorem (`ZMod 2 × ZMod 3 ≃+ ZMod 6`) and Tutte's lifting theorem (`Graph.Orientation.exists_intLift`), a nowhere-zero integer `6`-flow.

**Main declarations**

- `Graph.Orientation.isIntKFlow_mono`: monotonicity of `IsIntKFlow` in the threshold `k`.
- `Graph.Orientation.exists_isNowhereZeroFlow_zmod2_prod_zmod3_of_forall_not_isBridge`: every finite bridgeless multigraph admits a nowhere-zero `(ZMod 2 × ZMod 3)`-flow under any orientation.
- `Graph.Orientation.exists_isIntKFlow_six_of_forall_not_isBridge`, `Graph.exists_isIntKFlow_six_of_forall_not_isBridge`: **Seymour's 6-Flow Theorem** in orientation-indexed and orientation-existential forms.
- `Graph.exists_isIntKFlow_six_banana_bool_fin_three`, `Graph.not_exists_isIntKFlow_six_banana_bool_fin_one`: positive bridgeless and negative bridge-obstruction non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Theorems proved under standard Lean axioms in Seymour's 6-Flow Theorem. (6 declarations; Seymour 1981; Jaeger 1979; Tutte 1954)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Seymour 1981](https://doi.org/10.1016/0095-8956(81)90058-7), *Nowhere-zero 6-flows*; [Jaeger 1979](https://doi.org/10.1016/0095-8956(79)90057-1), *Flows and generalized coloring theorems in graphs*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-010-9), *A Contribution to the Theory of Chromatic Polynomials*


### Unit Vector Flows and Canonical Open Flow Conjectures

`PaperLib.Combinatorics.NowhereZeroFlow.UnitVectorFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/NowhereZeroFlow/UnitVectorFlow.lean) · 30 public theorems · 8 definitions · 485 lines

Flags: states conjecture(s)

Theory of $d$-dimensional Euclidean unit vector flows on finite multigraphs (`Graph α β`) and canonical `Prop` formulations of Jain's Unit Vector Flow Conjecture and Tutte's 5-Flow Conjecture, proved under standard Lean axioms.

**Main declarations**

- `Graph.Orientation.not_exists_isNowhereZeroFlow_of_isBridge`, `Graph.not_exists_isNowhereZeroFlow_of_isBridge`, `Graph.Iso.isBridge_iff`: general bridge obstruction and isomorphism invariance of bridges.
- `Graph.Orientation.IsUnitVectorFlow`, `Graph.Orientation.exists_isUnitVectorFlow_iff_sphere`, `Graph.Iso.exists_isUnitVectorFlow_iff`, `Graph.Iso.exists_isIntKFlow_iff`: unit vector flows, sphere-flow equivalence, and `Graph.Iso` invariance.
- `Graph.not_exists_isUnitVectorFlow_of_isBridge`, `Graph.not_exists_isUnitVectorFlow_of_zero_dim`, `Graph.IsEven.exists_isUnitVectorFlow`, `Graph.exists_isUnitVectorFlow_banana_two`, `Graph.not_exists_isUnitVectorFlow_banana_one`.
- `Graph.JainUnitVectorFlowConjecture`, `Graph.TutteFiveFlowConjecture`, `Graph.TutteCubicFiveFlowConjecture`, universe-polymorphic elimination, `_iff_univ` equivalences, and `Graph.TutteFiveFlowConjecture.tutteCubicFiveFlowConjecture`.

**Literature-linked results**

- *conjecture, close match* — Jain's conjecture on 3-dimensional Euclidean unit vector flows on bridgeless multigraphs. (1 declaration; Tutte 1954; Seymour 1981; Tutte 1966)
- *conjecture, exact match* — Tutte's 5-flow conjecture asserting every bridgeless multigraph admits a nowhere-zero 5-flow. (1 declaration; Tutte 1954; Seymour 1981; Tutte 1966)
- *conjecture, exact match* — Cubic reduction of Tutte's 5-flow conjecture on bridgeless cubic multigraphs. (1 declaration; Tutte 1954; Seymour 1981; Tutte 1966)
- *theorem, related* — Theorems proved under standard Lean axioms in Unit Vector Flows and Canonical Open Flow Conjectures. (25 declarations; Tutte 1954; Seymour 1981; Tutte 1966)
- *theorem, related* — Theorems proved under standard Lean axioms in Unit Vector Flows and Canonical Open Flow Conjectures. (5 declarations; Tutte 1954; Seymour 1981; Tutte 1966)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-010-9), *A Contribution to the Theory of Chromatic Polynomials*; [Seymour 1981](https://doi.org/10.1016/0095-8956(81)90058-7), *Nowhere-zero 6-flows*; [Tutte 1966](https://doi.org/10.1016/s0021-9800(66)80004-2), *On the algebraic theory of graph colorings*


