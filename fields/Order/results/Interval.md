# Interval

Area `PaperLib.Order.Interval` of DeepMind's PaperLib: 27 modules, 1,455 public theorems, 297 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Betweenness/Cyclic` | 15 | Strict Cycle Orders, CircularOrder Equivalence, and Modular Cycle Orders |
| `Betweenness/Defs` | 152 | Strict Ternary Betweenness Postulates, Segments, and Lines |
| `Betweenness/Linear` | 26 | Huntington's Linear-Order Representation Theorem for Strict Betweenness |
| `Betweenness/Quasimetric` | 51 | Quasimetric Betweenness, Menger's Postulates, and Graph Realizations |
| `Betweenness/Shepperd` | 29 | Shepperd's Pre-Betweenness Theorem and Finite Postulate-Independence Witnesses |
| `Biorder` | 91 | Biorders, Dual Complements, and Trace Preorders |
| `BiorderDensity` | 66 | Numerical Biorder Representations, Contour Continuity, and Countable Trace Density |
| `BiorderRepresentation` | 24 | Doignon--Ducamp--Falmagne--Nakamura Biorder Representation Theorem |
| `FerrersBiorderRepresentation` | 112 | Interval Orders, Ferrers Relations, and Fishburn Biorder Representations |
| `FishburnSemiorder` | 36 | Interval Orders, Semiorders, and Catalan Enumeration |
| `Intermediate` | 123 | Intermediate Elements, Extremal Layers, and Finite Bitmask Posets |
| `IntervalClosedSet` | 101 | Interval-Closed Sets, Generalized Toggles, and Rowmotion |
| `IntervalOrderIdeals` | 25 | Interval Orders, Finite Order Ideals, Frontiers, and Chain-Partition Bounds |
| `IntervalSemiorderDim` | 8 | Interval Order and Semiorder Dimension Bounds |
| `LinearInterval` | 20 | Linear Intervals in Partial Orders |
| `Merge` | 23 | Greedy Merging of Finite Closed-Interval Families |
| `Pi` | 20 | Coordinate Hyperplane Splits and Clamping Projections in Product Orders |
| `ProductChainRowmotion` | 26 | Products of Two Chains, Maximal-Minus-Minimal Statistics, and Rowmotion Conjectures |
| `ProjIcc` | 24 | Interval Projections: Composition, Nonexpansiveness, and Variational Inequalities |
| `QuotientBiorder` | 45 | Trace Quotients and Quotient Biorders |
| `RationalCut` | 172 | Constructive Rational Lowercuts, Uppercuts, and Interval Cuts |
| `RealGrid` | 20 | Uniform Real Grids and Finite Bounded Coverings |
| `Semiorder` | 67 | Interval Orders, Semiorders, and Scott–Suppes Representations |
| `ShellablePoset` | 53 | Thin Graded Posets, Order Complexes, Shellability, and Pseudomanifold Structure |
| `Subdivision` | 43 | Finite Subdivisions of Intervals |
| `TimestampOrder` | 42 | Interval, Extended, Abstract, and Endpoint-Pair Timestamp Orders |
| `Unordered` | 41 | Unordered Closed-Open Intervals and Boundary Decompositions |

### Strict Cycle Orders, CircularOrder Equivalence, and Modular Cycle Orders

`PaperLib.Order.Interval.Betweenness.Cyclic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/Betweenness/Cyclic.lean) · 15 public theorems · 4 definitions · 310 lines

This module develops the correspondence between Huntington's strict cycle orders (`Order.Betweenness.IsStrictCycleOrder`) and Mathlib's reflexive `CircularOrder` via Huntington–Novák total cyclic orders (`Order.Circular.IsTotalCyclicOrder`) on arbitrary universe-polymorphic carriers, together with the canonical modular cycle order `Order.Betweenness.zmodCycleOrder` on `ZMod p` and the classification of finite strict cycle orders up to ternary relation isomorphism `Order.Betweenness.RelIso`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Order.Betweenness.toReflCyclicRel`: reflexive completion $r(a, b, c) \vee a = b \vee b = c \vee c = a$ of a ternary relation $r$.
- `Order.Betweenness.IsStrictCycleOrder.toCircularOrder`: canonical `CircularOrder` structure on $V$ induced by a strict cycle order $r$, with non-strict relation `toReflCyclicRel r` and strict relation $r$.
- `Order.Betweenness.zmodCycleOrder`: canonical modular cycle order on `ZMod p` defined via positive natural step lengths $l, t, s > 0$ summing to $p$.

**Main results**

- `Order.Betweenness.sbtw_isStrictCycleOrder`: on any `CircularOrder`, strict cyclic betweenness `sbtw` satisfies `IsStrictCycleOrder`.
- `Order.Betweenness.IsStrictCycleOrder.isTotalCyclicOrder_toReflCyclicRel`: the reflexive completion `toReflCyclicRel r` of a strict cycle order satisfies `Order.Circular.IsTotalCyclicOrder`.
- `Order.Betweenness.IsStrictCycleOrder.toCircularOrder_btw_iff`, `Order.Betweenness.IsStrictCycleOrder.toCircularOrder_sbtw_iff`: characterizations of `btw` and `sbtw` in `IsStrictCycleOrder.toCircularOrder`.
- `Order.Betweenness.IsStrictCycleOrder.exists_fin_relIso`: every strict cycle order on a finite type $V$ is isomorphic via `RelIso` to `sbtw` on `Fin (Nat.card V)`.
- `Order.Betweenness.zmodCycleOrder_eq_sbtw`, `Order.Betweenness.isStrictCycleOrder_zmodCycleOrder`: for positive modulus `[NeZero p]`, `zmodCycleOrder p` coincides with `sbtw` on `ZMod p` and forms a strict cycle order.
- `Order.Betweenness.IsStrictCycleOrder.exists_relIso_zmodCycleOrder`: every strict cycle order on a finite nonempty type $V$ is isomorphic via `RelIso` to `zmodCycleOrder (Nat.card V)`.
- `Order.Betweenness.zmodCycleOrder_three_zero_one_two`, `Order.Betweenness.not_isSymmetricEnds_zmodCycleOrder_three`: positive and non-symmetry witnesses for `zmodCycleOrder 3`.

**Sources**: [Novák 1982](https://doi.org/10.21136/cmj.1982.101821), *Cyclically ordered sets*; [Huntington 1935](https://doi.org/10.1090/s0002-9947-1935-1501800-1), *Inter-Relations Among the Four Principal Types of Order*; [Huntington 1924](https://doi.org/10.1090/s0002-9947-1924-1501278-0), *A New Set of Postulates for Betweenness, with Proof of Complete Independence*


### Strict Ternary Betweenness Postulates, Segments, and Lines

`PaperLib.Order.Interval.Betweenness.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/Betweenness/Defs.lean) · 152 public theorems · 23 definitions · 776 lines

Axiomatic foundations of strict ternary betweenness relations, closed segments, and Chen--Chvátal lines on arbitrary types, including postulates **A**--**E**, **B'**, **1**, **2**, **3**, **2'**, **3'**, and **9**, the composite classes of Huntington--Kline betweennesses, pre-betweennesses, pseudometric betweennesses, and strict cycle orders, their invariance under ternary relation isomorphism, and basic derived transitivity and single-line properties.

**Main declarations**

- `Order.Betweenness.RelIso`: ternary relation isomorphism with `refl`, `symm`, and `trans`.
- `Order.Betweenness.IsSymmetricEnds`, `Order.Betweenness.IsTripleTotal`, `Order.Betweenness.IsRightAsymm`, `Order.Betweenness.IsLeftAsymm`, `Order.Betweenness.IsStrictTriple`, `Order.Betweenness.IsCyclicShift`, `Order.Betweenness.IsOuterTrans`, `Order.Betweenness.IsInnerRightTrans`, `Order.Betweenness.IsInnerMidTrans`, `Order.Betweenness.IsInnerLeftTrans`, `Order.Betweenness.IsInnerShiftTrans`, `Order.Betweenness.IsPointSplit`: postulates **A**--**E**, **1**, **2**, **3**, **2'**, **3'**, and **9**.
- `Order.Betweenness.IsBetweenness`, `Order.Betweenness.IsPreBetweenness`, `Order.Betweenness.IsPseudometricBetweenness`, `Order.Betweenness.IsStrictCycleOrder`: composite betweenness and strict cycle order classes, plus `closedSegment`, `line`, and `HasUniqueLine`.

**Sources**: [Huntington & Kline 1917](https://doi.org/10.1090/s0002-9947-1917-1501071-5), *Sets of Independent Postulates for Betweenness*; [Huntington 1924](https://doi.org/10.1090/s0002-9947-1924-1501278-0), *A New Set of Postulates for Betweenness, with Proof of Complete Independence*; [Chen & Chvátal 2007](https://doi.org/10.1016/j.dam.2007.05.036), *Problems related to a de Bruijn–Erdös theorem*; [Menger 1928](https://doi.org/10.1007/bf01448840), *Untersuchungen über allgemeine Metrik*


### Huntington's Linear-Order Representation Theorem for Strict Betweenness

`PaperLib.Order.Interval.Betweenness.Linear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/Betweenness/Linear.lean) · 26 public theorems · 9 definitions · 690 lines

Unoriented strict-order betweenness induced by a binary relation, Huntington--Kline and Huntington's representation theorem characterizing abstract betweenness relations on arbitrary types via strict linear orders (unique up to global orientation reversal), finite classification up to ternary relation isomorphism as `Fin (Nat.card V)`, and Huntington's four-point splitting characterizations via Postulate **9** for both betweenness relations and strict cycle orders.

**Main declarations**

- `Order.Betweenness.strictOrderBetweenness`, `Order.Betweenness.strictOrderBetweenness_flip`, `OrderIso.relIsoStrictOrderBetweenness`: unoriented strict-order betweenness induced by a binary relation, invariance under `flip`, and functorial transport along order isomorphisms.
- `Order.Betweenness.isBetweenness_strictOrderBetweenness`, `Order.Betweenness.IsBetweenness.exists_linearOrder_of_ne`, `Order.Betweenness.IsBetweenness.exists_linearOrder`, `Order.Betweenness.isBetweenness_iff_exists_linearOrder`: Huntington--Kline linear-order representation theorem on arbitrary types via basepoint-ray decomposition.
- `Order.Betweenness.strictOrderBetweenness_lt_eq_of_lt`, `Order.Betweenness.strictOrderBetweenness_le_eq_of_lt`, `Order.Betweenness.strictOrderBetweenness_lt_eq_or_eq_flip`, `Order.Betweenness.strictOrderBetweenness_le_eq_or_eq_flip`: uniqueness of the representing linear order given one oriented pair and global orientation dichotomy.
- `Order.Betweenness.IsBetweenness.exists_fin_relIso`, `Order.Betweenness.isBetweenness_iff_nonempty_fin_relIso`: classification of finite betweenness relations up to `RelIso` as `strictOrderBetweenness (· < ·)` on `Fin (Nat.card V)`.
- `Order.Betweenness.IsBetweenness.isPointSplit`, `Order.Betweenness.isBetweenness_iff_isPointSplit`, `Order.Betweenness.isStrictCycleOrder_iff_isPointSplit`: Huntington's Postulate **9** characterizations of betweenness relations and strict cycle orders.

**Sources**: [Huntington & Kline 1917](https://doi.org/10.1090/s0002-9947-1917-1501071-5), *Sets of Independent Postulates for Betweenness*; [Huntington 1924](https://doi.org/10.1090/s0002-9947-1924-1501278-0), *A New Set of Postulates for Betweenness, with Proof of Complete Independence*; [Huntington 1935](https://doi.org/10.1090/s0002-9947-1935-1501800-1), *Inter-Relations Among the Four Principal Types of Order*


### Quasimetric Betweenness, Menger's Postulates, and Graph Realizations

`PaperLib.Order.Interval.Betweenness.Quasimetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/Betweenness/Quasimetric.lean) · 51 public theorems · 8 definitions · 536 lines

Theory of Menger's strict ternary betweenness relation $\mathcal{B}_d$ induced by real-valued quasimetrics and symmetric metrics $d : V \to V \to \mathbb{R}$, together with shortest-path realizations on preconnected undirected simple graphs (`SimpleGraph`) and strongly connected directed graphs (`Digraph`), and explicit descriptions of the path-graph betweenness `(pathGraph n).metricBetweenness` and the $4$-cycle pre-betweenness `(cycleGraph 4).metricBetweenness`.

**Main declarations**

- `Order.Betweenness.IsQuasimetric`, `Order.Betweenness.IsSymmetricMetric`, `Order.Betweenness.isSymmetricMetric_dist`: real-valued quasimetric and symmetric metric predicates and `MetricSpace` realization.
- `Order.Betweenness.quasimetricBetweenness`, `Order.Betweenness.relIsoQuasimetricBetweenness`: Menger's strict quasimetric betweenness $\mathcal{B}_d$ and ternary relation isomorphism across isometric bijections.
- `Order.Betweenness.IsQuasimetric.isStrictTriple_quasimetricBetweenness`, `Order.Betweenness.IsQuasimetric.isRightAsymm_quasimetricBetweenness`, `Order.Betweenness.IsQuasimetric.isLeftAsymm_quasimetricBetweenness`, `Order.Betweenness.IsQuasimetric.isInnerRightTrans_quasimetricBetweenness`, `Order.Betweenness.IsQuasimetric.isInnerMidTrans_quasimetricBetweenness`, `Order.Betweenness.IsQuasimetric.isInnerLeftTrans_quasimetricBetweenness`, `Order.Betweenness.IsQuasimetric.isInnerShiftTrans_quasimetricBetweenness`, `Order.Betweenness.IsSymmetricMetric.isSymmetricEnds_quasimetricBetweenness`, `Order.Betweenness.IsSymmetricMetric.isPseudometricBetweenness_quasimetricBetweenness`: Menger's universal quasimetric and symmetric-metric betweenness postulates.
- `SimpleGraph.metricBetweenness`, `SimpleGraph.Iso.relIsoMetricBetweenness`, `SimpleGraph.Preconnected.isSymmetricMetric_dist`, `SimpleGraph.Preconnected.isPseudometricBetweenness`: undirected shortest-path metric betweenness.
- `Digraph.quasimetricBetweenness`, `Digraph.Iso.relIsoQuasimetricBetweenness`, `Digraph.IsStronglyConnected.isQuasimetric_dist`: directed shortest-path quasimetric betweenness and Menger postulate corollaries.
- `SimpleGraph.metricBetweenness_pathGraph_iff`, `SimpleGraph.isBetweenness_metricBetweenness_pathGraph`, `SimpleGraph.dist_cycleGraph_four`, `SimpleGraph.metricBetweenness_cycleGraph_four_iff_add_two`, `SimpleGraph.metricBetweenness_cycleGraph_four_iff`, `SimpleGraph.isPreBetweenness_metricBetweenness_cycleGraph_four`, `SimpleGraph.not_isOuterTrans_metricBetweenness_cycleGraph_four`, `SimpleGraph.not_isPointSplit_metricBetweenness_cycleGraph_four`: explicit realizations on $P_n$ and $C_4$.

**Sources**: [Menger 1928](https://doi.org/10.1007/bf01448840), *Untersuchungen über allgemeine Metrik*; [Chen & Chvátal 2007](https://doi.org/10.1016/j.dam.2007.05.036), *Problems related to a de Bruijn–Erdös theorem*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Shepperd's Pre-Betweenness Theorem and Finite Postulate-Independence Witnesses

`PaperLib.Order.Interval.Betweenness.Shepperd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/Betweenness/Shepperd.lean) · 29 public theorems · 5 definitions · 545 lines

Shepperd's theorem (1956) classifying pre-betweenness relations (**A**, **B**, **C**, **D**, **2**) on arbitrary types: every pre-betweenness is either a full Huntington--Kline betweenness (**A**, **B**, **C**, **D**, **1**, **2**) or else lives on a four-element carrier isomorphic via `RelIso` to the $4$-cycle shortest-path metric betweenness `(SimpleGraph.cycleGraph 4).metricBetweenness`. Consequently, on finite types $V$, pre-betweenness relations correspond up to isomorphism to `(SimpleGraph.pathGraph (Nat.card V)).metricBetweenness` or (when `Nat.card V = 4`) `(SimpleGraph.cycleGraph 4).metricBetweenness`, and every finite pre-betweenness is realized as `G.metricBetweenness` for a preconnected `SimpleGraph V` isomorphic to $P_n$ or $C_4$. We also construct finite postulate-independence witnesses on `Fin 4` and `Fin 3` separating inner-right transitivity **2**, four-point splitting **9**, endpoint symmetry **A**, cyclic shift **E**, and unique lines **B'**.

**Main definitions**

- `Order.Betweenness.nonInnerRightTransFin4`: eight-triple ternary relation on `Fin 4` satisfying **A**, **B**, **B'**, **C**, **C'**, **D**, and **1** while violating **2** (and **9**).
- `Order.Betweenness.singletonBetweennessFin3`: singleton ternary relation `{(0, 1, 2)}` on `Fin 3` satisfying **B**, **C**, **C'**, **D**, **1**, **2**, **3**, and **9** while violating **A**, **E**, and **B'**.

**Main results**

- `Order.Betweenness.IsPreBetweenness.isBetweenness_or_relIso_cycleGraph_four`, `Order.Betweenness.IsPreBetweenness.isBetweenness_of_natCard_ne_four`: Shepperd's dichotomy on arbitrary types and automatic promotion to `IsBetweenness` whenever `Nat.card V ≠ 4`.
- `Order.Betweenness.isPreBetweenness_iff_relIso_pathGraph_or_cycleGraph_four`, `Order.Betweenness.IsPreBetweenness.exists_simpleGraph_metricBetweenness_eq`: finite metric classification and realization of pre-betweenness relations by preconnected simple graphs.

**Sources**: [Shepperd 1956](https://doi.org/10.1112/jlms/s1-31.2.240), *Transitivities of Betweenness and Separation and the Definition of Betweenness and Separation Groups*; [Huntington & Kline 1917](https://doi.org/10.1090/s0002-9947-1917-1501071-5), *Sets of Independent Postulates for Betweenness*; [Huntington 1924](https://doi.org/10.1090/s0002-9947-1924-1501278-0), *A New Set of Postulates for Betweenness, with Proof of Complete Independence*


### Biorders, Dual Complements, and Trace Preorders

`PaperLib.Order.Interval.Biorder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/Biorder.lean) · 91 public theorems · 11 definitions · 607 lines

This module develops the foundational order-theoretic theory of biorders (Ferrers relations) between arbitrary types $A$ and $X$, their transposed and direct complements, strict and weak left and right traces, trace equivalences and induced `Setoid` structures, and the Doignon--Ducamp--Falmagne characterizations of the Ferrers biorder condition via totality of the weak traces. All results are proved under standard Lean axioms.

**Main declarations**

- `Order.IsBiorder`: the Ferrers biorder condition $\forall a, b \in A,\, \forall x, y \in X,\, r(a, x) \to r(b, y) \to r(a, y) \vee r(b, x)$, with converse duality (`Order.isBiorder_flip_iff`), pullbacks (`Order.IsBiorder.comap`, `Order.isBiorder_comap_iff`), and specializations to `<` and `≤` on linear orders (`Order.isBiorder_lt`, `Order.isBiorder_le`).
- `Order.biorderDualCompl`, `Order.biorderCompl`: transposed and direct complements $x \precsim a \leftrightarrow \neg r(a, x)$ and $a \succsim x \leftrightarrow \neg r(a, x)$, together with double-complement involutions and biorder invariance (`Order.isBiorder_biorderDualCompl_iff`, `Order.isBiorder_biorderCompl_iff`).
- `Order.leftTrace`, `Order.rightTrace`, `Order.weakLeftTrace`, `Order.weakRightTrace`, `Order.leftTraceEquiv`, `Order.rightTraceEquiv`: strict traces, weak traces, and trace equivalences on $A$ and $X$, together with `flip` dualities, contour-inclusion characterizations (`Order.weakLeftTrace_iff_forall`, `Order.weakRightTrace_iff_forall`), and two-sided compatibility of $r$ with weak traces and trace equivalences.
- `Order.leftTraceSetoid`, `Order.rightTraceSetoid`, `Order.isBiorder_iff_total_weakLeftTrace`, `Order.isBiorder_iff_total_weakRightTrace`, `Order.total_weakLeftTrace_iff_total_weakRightTrace`, `Order.isBiorder_iff_total_traces`: unconditional preorder and `Setoid` structures on traces, strict-weak-order properties under `Order.IsBiorder`, and the Doignon--Ducamp--Falmagne equivalence between the Ferrers condition and totality of the weak traces.

**Sources**: [Doignon, Ducamp & Falmagne 1984](https://doi.org/10.1016/0022-2496(84)90020-8), *On realizable biorders and the biorder dimension of a relation*; [Ducamp & Falmagne 1969](https://doi.org/10.1016/0022-2496(69)90012-1), *Composite measurement*; [Fishburn 1985](https://doi.org/10.1016/0012-365x(85)90042-1), *Interval graphs and interval orders*


### Numerical Biorder Representations, Contour Continuity, and Countable Trace Density

`PaperLib.Order.Interval.BiorderDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/BiorderDensity.lean) · 66 public theorems · 8 definitions · 563 lines

This module develops strict ($<$) and weak ($\le$) real-valued numerical representations of heterogeneous binary relations $r : A \to X \to \mathrm{Prop}$, one-sided and joint continuous biorder representability between topological spaces, Doignon--Ducamp--Falmagne strict density in the disjoint union $A \oplus X$, Nakamura joint density in $A \times X$, and construction of countable strictly dense subsets from countable trace quotients $A / {\sim^*}$ and $X / {\sim^{**}}$. All results are proved under standard Lean axioms.

**Main declarations**

- `Order.RepresentsBiorder`, `Order.IsBiorderRepresentable`, `Order.RepresentsBiorderLe`: strict ($u(a) < v(x)$) and weak ($u(a) \le v(x)$) numerical biorder representations, Ferrers soundness, weak and strict trace monotonicity, dual-complement duality, strictly monotone post-composition (`Order.RepresentsBiorder.comp_strictMono`, `Order.RepresentsBiorderLe.comp_strictMono`), and open unit-interval $(0, 1)$ rescaling.
- `Order.IsContRepresentableLeft`, `Order.IsContRepresentableRight`, `Order.IsContRepresentableBiorder`: left, right, and joint continuous biorder representability on topological spaces, contour-openness consequences (`Order.IsLeftContinuousRel`, `Order.IsRightContinuousRel`, `Order.IsBicontinuousRel`), and $(0, 1)$-valued rescaling.
- `Order.IsStrictlyDenseBiorder`, `Order.IsJointlyDenseBiorder`, `Order.IsJointlyDenseBiorder.isStrictlyDenseBiorder_union`: Doignon--Ducamp--Falmagne strict density in $A \oplus X$, Nakamura joint density in $A \times X$, subset monotonicity, and reduction from joint density to strict density.
- `Order.exists_countable_isStrictlyDenseBiorder_of_countable_leftQuotient`, `Order.exists_countable_isStrictlyDenseBiorder_of_countable_rightQuotient`: sufficiency of a countable left or right trace quotient for admitting a countable strictly dense subset.

**Sources**: [Doignon, Ducamp & Falmagne 1984](https://doi.org/10.1016/0022-2496(84)90020-8), *On realizable biorders and the biorder dimension of a relation*; [Nakamura 2002](https://doi.org/10.1006/jmps.2001.1377), *Real Interval Representations*; [Ducamp & Falmagne 1969](https://doi.org/10.1016/0022-2496(69)90012-1), *Composite measurement*


### Doignon--Ducamp--Falmagne--Nakamura Biorder Representation Theorem

`PaperLib.Order.Interval.BiorderRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/BiorderRepresentation.lean) · 24 public theorems · 0 definitions · 552 lines

This module proves the four-way equivalence (`List.TFAE`) characterizing real-valued numerical representability of a biorder $r : A \to X \to \mathrm{Prop}$ (with respect to $<$) via Nakamura countable joint density in $A \times X$, Doignon--Ducamp--Falmagne countable strict density in $A \oplus X$, and $(0, 1)$-valued representations simultaneously representing both weak trace preorders. From this equivalence we deduce automatic trace representation on quotient biorders, invariance of representability under passing to `Order.quotientBiorder r`, sufficient conditions from countable trace quotients or countable carriers, and concrete positive and negative representation witnesses on `Fin 3 × Fin 2`, $[0, 1]$, $\mathbb{R} \times_{\mathrm{lex}} \mathbb{R}$, and $(\mathbb{R}, \le)$. All results are proved under standard Lean axioms.

**Main declarations**

- `Order.RepresentsBiorder.representsTotalPreorder_weakLeftTrace_quotientBiorder`, `Order.RepresentsBiorder.representsTotalPreorder_weakRightTrace_quotientBiorder`: automatic utility representation of the linearized weak traces on `Order.LeftTraceQuotient r` and `Order.RightTraceQuotient r` by any strict biorder representation of `Order.quotientBiorder r`.
- `Order.RepresentsBiorder.exists_countable_isJointlyDenseBiorder`, `Order.IsBiorder.exists_representsBiorder_Ioo_traces_of_isBiorderRepresentable`, and `Order.IsBiorder.exists_representsBiorder_Ioo_traces_of_exists_countable_isStrictlyDenseBiorder` (Cantor-series construction of $(0, 1)$-valued trace-compatible biorder representations from countable strict density and Nakamura countable joint density from any biorder representation).
- `Order.IsBiorder.isBiorderRepresentable_iff_exists_countable_isStrictlyDenseBiorder`, `Order.IsBiorder.isBiorderRepresentable_iff_exists_countable_isJointlyDenseBiorder`, `Order.IsBiorder.tfae_isBiorderRepresentable`: the Doignon--Ducamp--Falmagne--Nakamura four-way characterization of biorder representability.
- `Order.IsBiorder.isBiorderRepresentable_quotientBiorder_iff`, `Order.IsBiorder.isBiorderRepresentable_of_countable_leftQuotient`, `Order.IsBiorder.isBiorderRepresentable_of_countable_rightQuotient`, `Order.IsBiorder.isBiorderRepresentable_of_countable_left`, `Order.IsBiorder.isBiorderRepresentable_of_countable_right`: equivalence of representability with the quotient biorder and countability corollaries.
- `Order.exists_representsBiorder_Ioo_traces_finThreeTwoBiorder`, `Order.exists_continuous_representsBiorder_Ioo_traces_lt_Icc`, `Order.isContRepresentableBiorder_lt_Icc`, `Order.not_isBiorderRepresentable_lt_lex_real`, `Order.representsBiorderLe_le_id`, `Order.not_isBiorderRepresentable_le_real`: concrete finite and continuous $(0, 1)$-valued witnesses and non-representable biorder witnesses.

**Sources**: [Doignon, Ducamp & Falmagne 1984](https://doi.org/10.1016/0022-2496(84)90020-8), *On realizable biorders and the biorder dimension of a relation*; [Nakamura 2002](https://doi.org/10.1006/jmps.2001.1377), *Real Interval Representations*; [Fishburn 1985](https://doi.org/10.1016/0012-365x(85)90042-1), *Interval graphs and interval orders*


### Interval Orders, Ferrers Relations, and Fishburn Biorder Representations

`PaperLib.Order.Interval.FerrersBiorderRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/FerrersBiorderRepresentation.lean) · 112 public theorems · 35 definitions · 1,268 lines

This module develops the relational and order-theoretic theory of Ferrers binary relations, biorder numerical representations, Fishburn interval orders, `(2 + 2)`-freeness, and strict nondegenerate real interval representations, entirely under standard Lean axioms.

**Main Definitions**

- `PaperLib.Order.SemiorderFerrersCompare.IsFerrersRelation`: a binary relation `r : α → β → Prop` satisfying the Ferrers (biorder) axiom `r a x → r b y → r a y ∨ r b x` (alias of `Order.IsBiorder`).
- `PaperLib.Order.SemiorderFerrersCompare.ferrersSuccSet`, `ferrersPredSet`, `ferrersSuccSets`, and `ferrersPredSets`: successor and predecessor sets and their families.
- `PaperLib.Order.SemiorderFerrersCompare.ferrersLeftLe`, `ferrersRightLe`, `ferrersLeftLt`, and `ferrersRightLt`: weak and strict trace orders, with trace quotients `FerrersLeftQuotient` and `FerrersRightQuotient`.
- `PaperLib.Order.SemiorderFerrersCompare.IsBiorderRealRep`: strict real numerical representation `∀ a x, r a x ↔ u a < v x` of a binary relation (alias of `Order.RepresentsBiorder`).
- `PaperLib.Order.SemiorderFerrersCompare.IsIntervalOrder` and `IsTwoPlusTwoFreeRel`: Fishburn interval orders and `(2 + 2)`-free binary relations.
- `PaperLib.Order.SemiorderFerrersCompare.IsStrictRealIntervalRep`: strict nondegenerate real interval representation `(∀ x, l x < r x) ∧ ∀ x y, lt x y ↔ r x < l y`.

**Main Results**

- `isFerrersRelation_iff_succSet_nested` and `isFerrersRelation_iff_predSet_nested`: characterizations of Ferrers relations via inclusion chains of successor and predecessor sets.
- `IsFerrersRelation.linearOrderLeftQuotient`, `IsFerrersRelation.linearOrderRightQuotient`, `IsFerrersRelation.linearOrderSuccSets`, and `IsFerrersRelation.linearOrderPredSets`: linear orders induced by a Ferrers relation on its trace quotients and set families.
- `exists_nat_biorderRep_of_finite`, `isFerrersRelation_iff_exists_biorderRealRep_of_finite`, and `isFerrersRelation_iff_exists_biorderRealRep_of_countable_left`: finite integer-rank and countable real biorder representation theorems.
- `isTwoPlusTwoFreeRel_iff_isEmpty_orderEmbedding` and `intervalOrder_iff_twoPlusTwoFree_ferrers`: exact equivalence between interval orders, irreflexive `(2 + 2)`-free relations, irreflexive Ferrers relations, and nested predecessor/successor sets.
- `card_ferrersPredSets_eq_card_ferrersSuccSets`: Fishburn's cardinality equality between the distinct strict predecessor sets and distinct strict successor sets of a finite interval order.
- `fishburn_finiteIntervalOrder_realIntervals` and `fishburn_countableIntervalOrder_realIntervals`: Fishburn's strict nondegenerate real interval representation theorems for finite and countable interval orders.

**Literature-linked results**

- *theorem, exact match* — Staircase nestedness of successor/predecessor families, totality of trace preorders, and numerical real biorder representation theorem for finite and countable Ferrers relations. (7 declarations; Doignon, Ducamp & Falmagne 1984)
- *theorem, exact match* — Fishburn's representation theorem characterizing finite and countable strict orders representable by strict nondegenerate real intervals as exactly the (2 + 2)-free orders. (8 declarations; Fishburn 1970; Fishburn 1973; Fishburn 1985)

**Sources**: [Trotter 2001](https://doi.org/10.56021/9780801844256), *Combinatorics and Partially Ordered Sets*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Doignon, Ducamp & Falmagne 1984](https://doi.org/10.1016/0022-2496(84)90020-8), *On realizable biorders and the biorder dimension of a relation*; [Fishburn 1970](https://doi.org/10.1016/0022-2496(70)90062-3), *Intransitive indifference with unequal indifference intervals*; [Fishburn 1985](https://doi.org/10.1016/0012-365x(85)90042-1), *Interval graphs and interval orders*; [Fishburn 1973](https://doi.org/10.1016/0022-2496(73)90007-2), *Interval representations for interval orders and semiorders*


### Interval Orders, Semiorders, and Catalan Enumeration

`PaperLib.Order.Interval.FishburnSemiorder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/FishburnSemiorder.lean) · 36 public theorems · 35 definitions · 1,347 lines

This module develops Fishburn's interval-order representation theorem for countable posets, the Scott--Suppes unit-interval representation theorem for finite semiorders via Bellman--Ford potentials, and the Catalan enumeration of unlabeled finite semiorders.

**Main declarations**

- `PaperLib.Order.GreeneBollobasFishburn.IsRealIntervalRep`, `PaperLib.Order.GreeneBollobasFishburn.IsIntervalOrder`: real closed-interval representations `[l x, r x]` with `x < y ↔ r x < l y`.
- `PaperLib.Order.GreeneBollobasFishburn.IsTwoPlusTwoFree`, `PaperLib.Order.GreeneBollobasFishburn.TwoPlusTwoPoset`: `(2 + 2)`-free posets, induced `2 + 2` avoidance, and linear ordering of strict down-sets.
- `PaperLib.Order.GreeneBollobasFishburn.fishburn_intervalOrder_iff_twoPlusTwoFree`, `PaperLib.Order.GreeneBollobasFishburn.fishburn_tfae`: Fishburn's theorem for countable posets.
- `PaperLib.Order.GreeneBollobasFishburn.IsThreePlusOneFree`, `PaperLib.Order.GreeneBollobasFishburn.ThreePlusOnePoset`, `PaperLib.Order.GreeneBollobasFishburn.IsSemiorder`: `(3 + 1)`-free posets, semiorders, and bridge to `Order.IsSemiorder`.
- `PaperLib.Order.GreeneBollobasFishburn.IsUnitIntervalRep`, `PaperLib.Order.GreeneBollobasFishburn.scottSuppes_semiorder_unitInterval_iff`: Scott--Suppes theorem for finite semiorders.
- `PaperLib.Order.GreeneBollobasFishburn.SemiorderCode`, `PaperLib.Order.GreeneBollobasFishburn.FinSemiorder`, `PaperLib.Order.GreeneBollobasFishburn.SemiorderClass`, `PaperLib.Order.GreeneBollobasFishburn.semiorderClassEquivCode`, `PaperLib.Order.GreeneBollobasFishburn.card_semiorderClass_eq_catalan`: Catalan enumeration `C_n`.

**Literature-linked results**

- *theorem, exact match* — Fishburn's four-way equivalence for countable posets: closed real-interval representability, interval-order axiom, absence of 2 + 2 embeddings, and linearity of strict down-sets. (4 declarations; Fishburn 1970; Fishburn 1973; Fishburn 1985)
- *theorem, exact match* — Scott–Suppes theorem characterizing finite posets representable by unit-length real intervals as the (2 + 2)-free and (3 + 1)-free semiorders. (3 declarations; Scott & Suppes 1958; Rabinovitch 1977)
- *theorem, exact match* — Enumeration of unlabeled semiorders on n elements by the n-th Catalan number C_n. (3 declarations; Dean & Keller 1968; Stanley 2015)

**Sources**: [Trotter 2001](https://doi.org/10.56021/9780801844256), *Combinatorics and Partially Ordered Sets*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Scott & Suppes 1958](https://doi.org/10.2307/2964389), *Foundational aspects of theories of measurement*; [Fishburn 1970](https://doi.org/10.1016/0022-2496(70)90062-3), *Intransitive indifference with unequal indifference intervals*; [Dean & Keller 1968](https://doi.org/10.4153/cjm-1968-055-7), *Natural Partial Orders*; [Fishburn 1973](https://doi.org/10.1016/0022-2496(73)90007-2), *Interval representations for interval orders and semiorders*; [Fishburn 1985](https://doi.org/10.1016/0012-365x(85)90042-1), *Interval graphs and interval orders*; [Rabinovitch 1977](https://doi.org/10.1016/0022-2496(77)90030-x), *The Scott-Suppes theorem on semiorders*


### Intermediate Elements, Extremal Layers, and Finite Bitmask Posets

`PaperLib.Order.Interval.Intermediate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/Intermediate.lean) · 123 public theorems · 40 definitions · 1,162 lines

For a partial order `α` and endpoints `a, b : α`, this module develops proper, maximal, and minimal intermediate elements (`a < x < b`), covering and `IsCoatom`/`IsAtom` bridges (`Set.Icc`, `BoundedOrder`, `Subgroup G`), `OrderIso` and interval anti-isomorphism equivalences (`Nat.card` invariance), an obstruction to least upper bounds from two distinct minimal upper bounds, and the decidable finite poset/lattice constructor `Order.BitPoset` on `Fin n`.

**Main declarations**

- Predicates & sets: `Order.IsProperIntermediate`, `Order.IsMaximalIntermediate`, `Order.IsMinimalIntermediate`, `Order.properIntermediateSet`, `Order.maximalIntermediateSet`, `Order.minimalIntermediateSet`, with `_def`, `_iff`, `mem_*`, `Set.Ioo`, and `CovBy` APIs.
- Duality & atom/coatom bridges: `Order.isMaximalIntermediate_toDual_iff`, `Order.isMinimalIntermediate_toDual_iff`, `Order.isMaximalIntermediate_of_dual`, `Order.isMinimalIntermediate_of_dual`, `Order.isMaximalIntermediate_top_iff_isCoatom`, `Order.isMinimalIntermediate_bot_iff_isAtom`, `Order.isMaximalIntermediate_bot_top_iff_isCoatom`, `Order.isMinimalIntermediate_bot_top_iff_isAtom`, `Order.isMaximalIntermediate_iff_isCoatom_Icc`, `Order.isMinimalIntermediate_iff_isAtom_Icc`, `Order.subgroup_isMaximalIntermediate_top_iff`.
- Isomorphism & anti-isomorphism transport: `Order.properIntermediateEquiv`, `Order.maximalIntermediateEquiv`, `Order.minimalIntermediateEquiv`, `Order.maximalIntermediateEquivMinimalOfDualIso`, `Order.minimalIntermediateEquivMaximalOfDualIso`, `Order.properIntermediateEquivOfDualIsoIcc`, `Order.maximalIntermediateEquivMinimal`, `Order.minimalIntermediateEquivMaximal`, `Order.natCard_maximalIntermediateSet_eq_minimal`, `Order.natCard_minimalIntermediateSet_eq_maximal`.
- Non-lattice obstruction: `Order.incomparable_of_two_minimal_ub`, `Order.not_exists_isLUB_of_two_minimal_ub`, `Order.not_exists_isLUB_of_minimal_ub_not_le`, `Order.ne_toPartialOrder_of_two_minimal_ub`, `Order.not_exists_isGLB_of_two_maximal_lb`.
- Finite bitmask posets: `Order.BitPoset`, `Order.BitPoset.relOfMask`, `Order.BitPoset.equivFin`, `Order.BitPoset.partialOrder`, `Order.BitPoset.boundedOrder`, `Order.BitPoset.lattice`, `Order.BitPoset.decidableLE`, `Order.BitPoset.covers`, `Order.BitPoset.maximalIntermediateFinset`, `Order.BitPoset.minimalIntermediateFinset`, `Order.BitPoset.natCard_maximalIntermediateSet_eq_card_filter`, `Order.BitPoset.natCard_minimalIntermediateSet_eq_card_filter`, `Order.BitPoset.fintypeCard_maximalIntermediateSet_eq_card_filter`, `Order.BitPoset.fintypeCard_minimalIntermediateSet_eq_card_filter`.
- `[Nontrivial]` witnesses on `Set (Fin 2)`, `Fin 3`, `Fin 4`, `Bool`, `BitPoset.diamondRel`, and `BitPoset.crownRel`.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Interval-Closed Sets, Generalized Toggles, and Rowmotion

`PaperLib.Order.Interval.IntervalClosedSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/IntervalClosedSet.lean) · 101 public theorems · 19 definitions · 1,216 lines

This module develops the order-theoretic foundations of interval-closed (order-convex) subsets of a partially ordered set, generalized toggles on arbitrary families of subsets (Striker 2018), toggle-defined rowmotion on finite posets, the global characterization of interval-closed set rowmotion (Elder–Lafrenière–McNicholas–Striker–Welch 2024, Theorem 2.20), and the signed cardinality statistic on finite `ℕ`-graded posets (Stanley 2011).

**Main declarations**

- **Poset subset operators (`Order`)**: `Order.incomparableSet`, `Order.incomparableIn`, `Order.minElements`, `Order.ceiling`, with antichain, finiteness, and isomorphism APIs.
- **Generalized toggles (`Order`)**: `Order.toggle`, `Order.toggle_involutive`, `Order.togglePerm`.
- **Interval-closed sets (`Order.IntervalClosedSet`)**: `Order.IntervalClosedSet`, its `SetLike`, `SemilatticeInf`, `OrderBot`, `OrderTop`, and `Fintype` instances, `Order.IntervalClosedSet.map`, `Order.IntervalClosedSet.ofLowerSet`, `Order.IntervalClosedSet.ofUpperSet`, and `Order.IntervalClosedSet.singleton`.
- **ICS toggles and rowmotion (`Order.IntervalClosedSet`)**: `Order.IntervalClosedSet.toggle`, `Order.IntervalClosedSet.toggle_comm_of_incomparable`, `Order.IntervalClosedSet.rowmotionAlong`, `Order.IntervalClosedSet.elmswGlobalRow`, `Order.IntervalClosedSet.coe_rowmotionAlong_eq_elmswGlobalRow`, `Order.IntervalClosedSet.rowmotionAlong_eq_of_isLinearExtension`, `Order.IntervalClosedSet.rowmotion`, `Order.IntervalClosedSet.rowmotion_eq_rowmotionAlong`, `Order.IntervalClosedSet.coe_rowmotion_eq_elmswGlobalRow`, `Order.IntervalClosedSet.rowmotion_bot`, `Order.IntervalClosedSet.rowmotion_top`, and `Order.IntervalClosedSet.rowmotion_conj_map`.
- **Signed cardinality (`Order`)**: `Order.signedCardElem`, `Order.signedCard`, `Order.signedCardRat`.
- **Concrete evaluations**: `Order.IntervalClosedSet.rowmotion_fin_two_bot`, `Order.IntervalClosedSet.rowmotion_fin_two_top`, `Order.IntervalClosedSet.rowmotion_fin_two_singleton_zero`, `Order.IntervalClosedSet.rowmotion_fin_two_singleton_one`, and `Order.IntervalClosedSet.card_intervalClosedSet_fin_two`.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Striker & Williams 2012](https://doi.org/10.1016/j.ejc.2012.05.003), *Promotion and rowmotion*; [Striker 2018](https://doi.org/10.23638/dmtcs-20-1-17), *Rowmotion and generalized toggle groups*; [Elder, Lafrenière, McNicholas et al. 2024](https://doi.org/10.4310/joc.240906223550), *Toggling, rowmotion, and homomesy on interval-closed sets*


### Interval Orders, Finite Order Ideals, Frontiers, and Chain-Partition Bounds

`PaperLib.Order.Interval.IntervalOrderIdeals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/IntervalOrderIdeals.lean) · 25 public theorems · 7 definitions · 570 lines

Order-theoretic infrastructure for strict interval orders and finite order ideals (downward-closed subsets) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Strict intervals and interval orders (`PaperLib.IntervalOrder`)**: `PaperLib.IntervalOrder.StrictInterval`, `PaperLib.IntervalOrder.precedes`, and Fishburn's `(2 + 2)`-free interval-order property `PaperLib.IntervalOrder.isIntervalOrder_precedes`.
2. **Finite order ideals, maximal-element frontiers, and covering edges**: `PaperLib.IntervalOrder.IsFinsetIdeal`, `PaperLib.IntervalOrder.idealsFinset`, `PaperLib.IntervalOrder.frontierOf`, `PaperLib.IntervalOrder.idealEdges`, and the injectivity of the frontier map `PaperLib.IntervalOrder.ideal_eq_of_frontierOf_eq`.
3. **Parameterized ideal and covering-edge bounds for chain-partitioned interval orders**: when a finite set `S` of `n` intervals is partitioned by a map `chain : α → P` into `k` chains of pairwise non-overlapping intervals (`PaperLib.IntervalOrder.IsChainDisjoint`), the number of order ideals of `S` is at most `1 + n * 2 ^ (k - 1)` (`PaperLib.IntervalOrder.card_idealsFinset_le`) and the number of covering edges is at most `n * k * 2 ^ (k - 1)` (`PaperLib.IntervalOrder.card_idealEdges_le`).

**Main definitions**

- `PaperLib.IntervalOrder.StrictInterval`: closed interval `[lo, hi]` with `lo < hi`.
- `PaperLib.IntervalOrder.precedes`: strict precedence `(iv x).hi < (iv y).lo`.
- `PaperLib.IntervalOrder.IsFinsetIdeal`: downward-closed subset of a finite poset carrier `S`.
- `PaperLib.IntervalOrder.idealsFinset`: finset of all order ideals of `(S, r)`.
- `PaperLib.IntervalOrder.frontierOf`: maximal elements of a finite set under `r`.
- `PaperLib.IntervalOrder.idealEdges`: covering transitions `(I₁, x, I₂)` with `I₂ = I₁ ∪ {x}`.
- `PaperLib.IntervalOrder.IsChainDisjoint`: intervals with equal chain label are strictly ordered.

**Main results**

- `PaperLib.IntervalOrder.isIntervalOrder_precedes`: `precedes iv` satisfies `Relation.IsIntervalOrder`.
- `PaperLib.IntervalOrder.ideal_eq_of_frontierOf_eq` and `PaperLib.IntervalOrder.card_frontiers_eq_card_ideals`: ideals of a finite strict partial order are uniquely determined by their frontiers.
- `PaperLib.IntervalOrder.card_frontierOf_le_chains`: every frontier of a chain-disjoint interval set has cardinality at most `k`.
- `PaperLib.IntervalOrder.card_idealsFinset_le`: `|Ideals(S)| ≤ 1 + n * 2 ^ (k - 1)`.
- `PaperLib.IntervalOrder.card_idealEdges_le`: `|Edges(S)| ≤ n * k * 2 ^ (k - 1)`.

**Sources**: Fishburn 1985, *Interval Orders and Interval Graphs: A Study of Partially Ordered Sets*


### Interval Order and Semiorder Dimension Bounds

`PaperLib.Order.Interval.IntervalSemiorderDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/IntervalSemiorderDim.lean) · 8 public theorems · 3 definitions · 1,283 lines

Defines the universal interval order `Order.UniversalIntervalOrder m` (`I_m`) and proves the Bogart–Rabinovitch–Trotter interval-order dimension bound, Rabinovitch's semiorder `dim ≤ 3` theorem, and the finite Scott–Suppes representation theorem.

**Main declarations**

- `Order.UniversalIntervalOrder`, `Order.UniversalIntervalOrder.le_def`, `Order.UniversalIntervalOrder.lt_iff`: discrete closed-interval poset `I_m`.
- `Order.posetDim_le_universalIntervalOrder_of_isTwoPlusTwoFree`, `Order.bogartRabinovitchTrotter_intervalOrder_dim_le`, `Order.posetDim_le_of_isIntervalOrder_magnitude_le`: universal interval-order reduction and Sperner bound `posetDim α ≤ k + 2` whenever `magnitude α ≤ k.choose (k / 2)`.
- `Order.rabinovitch_semiorder_dim_le_three`, `Order.exists_scottSuppesRep_of_finite_isSemiorder`, `Order.exists_universalIntervalOrder_dim_witness`: Rabinovitch's bound, finite Scott–Suppes representation, and concrete `I_2` witness.

**Sources**: [Fishburn 1985](https://doi.org/10.1016/0012-365x(85)90042-1), *Interval graphs and interval orders*; [Bogart, Rabinovich & Trotter 1976](https://doi.org/10.1016/0097-3165(76)90004-2), *A bound on the dimension of interval orders*; [Rabinovitch 1978](https://doi.org/10.1016/0097-3165(78)90030-4), *The dimension of semiorders*; [Scott & Suppes 1958](https://doi.org/10.2307/2964389), *Foundational aspects of theories of measurement*


### Linear Intervals in Partial Orders

`PaperLib.Order.Interval.LinearInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/LinearInterval.lean) · 20 public theorems · 3 definitions · 418 lines

This module develops the general order-theoretic theory of linear intervals `[a, b]` of finite length `ℓ` (`Order.IsLinearInterval`) in a partial order `α`, i.e., intervals `Set.Icc a b` that are nonempty (`a ≤ b`), totally ordered (`IsChain (· ≤ ·) (Set.Icc a b)`), and of cardinality `ℓ + 1`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Order.IsLinearInterval`: predicate stating that `[a, b]` is a chain of cardinality `ℓ + 1`.
- `Order.instDecidableIsLinearInterval`: computable decidability in locally finite partial orders with decidable `(· ≤ ·)`.
- `Order.linearIntervalsFinset`: finset of pairs `(a, b)` in a finite partial order forming a linear interval of length `ℓ`.
- `OrderIso.linearIntervalsEquiv`: equivalence on linear intervals of length `ℓ` induced by an order isomorphism `α ≃o β`.

**Main results**

- `Order.isLinearInterval_zero_iff`, `Order.isLinearInterval_one_iff`, `Order.isLinearInterval_two_iff`: characterizations of linear intervals of length `0` (`a = b`), `1` (`a ⋖ b`), and `2` (`a ⋖ c ⋖ b` with unique intermediate element `c`).
- `Order.exists_covBy_and_isLinearInterval_of_isLinearInterval_succ`, `Order.isLinearInterval_of_covBy_of_isLinearInterval`, `Order.isLinearInterval_succ_iff`: unique predecessor-cover decomposition and inductive characterization for successor lengths `ℓ + 1`.
- `Order.isLinearInterval_iff_finset`, `Order.mem_linearIntervalsFinset`, `Order.card_linearIntervalsFinset`: `Finset.Icc` characterization and finite enumeration counts.
- `OrderIso.isLinearInterval_iff`, `OrderIso.natCard_linearIntervals_eq`, `OrderIso.card_linearIntervals_eq`: invariance of linear intervals and their cardinalities under order isomorphisms.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Greedy Merging of Finite Closed-Interval Families

`PaperLib.Order.Interval.Merge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/Merge.lean) · 23 public theorems · 5 definitions · 509 lines

Closed-interval descriptors `Order.ClosedInterval α` over a preorder or linear order, greedy coalescing `Order.mergeIntervals` after sorting by lower endpoint via `List.mergeSort`, strict chain separation and pairwise disjointness of merged intervals, exact union preservation, hitting-set cardinality bounds, and convex interval splitting in linearly ordered fields.

**Main definitions**

- `Order.ClosedInterval`: closed-interval endpoint descriptor `(lo, hi)` over `α`.
- `Order.ClosedInterval.toSet`, `Order.ClosedInterval.IsNonempty`: underlying `Set.Icc` set and nonemptiness predicate `I.lo ≤ I.hi`.
- `Order.mergeSortedAux`, `Order.mergeIntervals`: greedy sweep-line merging of finite lists of closed intervals sorted by nondecreasing lower endpoint.

**Main results**

- `Order.ClosedInterval.nonempty_toSet_iff`, `Order.ClosedInterval.disjoint_of_hi_lt_lo`: nonemptiness equivalence and strict-separation disjointness for closed-interval descriptors.
- `Order.isNonempty_of_mem_mergeIntervals`, `Order.chain_hi_lt_lo_mergeIntervals`, `Order.getElem_hi_lt_lo_mergeIntervals`, `Order.pairwise_disjoint_mergeIntervals`, `Order.length_mergeIntervals_le`: nonemptiness preservation, strict separation chain, pairwise disjointness, and cardinality reduction under greedy merging.
- `Order.mem_mergeIntervals_iff_mem_input`, `Order.biUnion_toSet_mergeIntervals`, `Order.exists_subset_of_mem_mergeIntervals`, `Order.length_mergeIntervals_le_of_hittingSet`: exact union preservation, input-interval containment, and hitting-set cardinality bound.
- `Order.exists_mem_Icc_sum_eq`, `Order.exists_uniform_subset_sum_eq`: convex interval splitting and uniform subset realization in linearly ordered fields.

**Sources**: [Fishburn 1985](https://doi.org/10.1016/0012-365x(85)90042-1), *Interval graphs and interval orders*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Coordinate Hyperplane Splits and Clamping Projections in Product Orders

`PaperLib.Order.Interval.Pi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/Pi.lean) · 20 public theorems · 1 definitions · 298 lines

Coordinate hyperplane cuts and degenerate slice faces of Cartesian boxes `Set.Icc` in product orders, together with the coordinatewise clamping projection `Set.projIccPi` onto a nonempty product box `[a, b]`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Set.projIccPi`: coordinatewise clamping projection from `∀ i, π i` onto `Set.Icc a b`.

**Main results**

- **Coordinate hyperplane cuts and box covers**: `Set.Icc_update_left_eq_inter`, `Set.Icc_update_right_eq_inter`, `Set.Icc_update_left_subset`, `Set.Icc_update_right_subset`, `Set.Icc_update_right_inter_update_left`, `Set.disjoint_Icc_inter_lt_update_left`, `Set.Icc_update_left_right_eq_slice`, `Set.Icc_update_right_union_update_left`, `Set.Icc_inter_lt_union_update_left`.
- **Product-box clamping properties**: `Set.projIccPi_def`, `Set.coe_projIccPi_apply`, `Set.projIccPi_left`, `Set.projIccPi_right`, `Set.projIccPi_of_mem`, `Set.projIccPi_val`, `Set.projIccPi_surjective`, `Set.monotone_projIccPi`, `Set.projIccPi_comp_coe_projIccPi`, `Set.coe_projIccPi_update`.
- **Non-vacuity witness**: `Set.projIccPi_fin_two_int_nonvacuous` on `Fin 2 → ℤ`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Products of Two Chains, Maximal-Minus-Minimal Statistics, and Rowmotion Conjectures

`PaperLib.Order.Interval.ProductChainRowmotion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/ProductChainRowmotion.lean) · 26 public theorems · 9 definitions · 486 lines

This module develops paper-independent order-theoretic and dynamical combinatorics API for products of two finite chains `Fin m × Fin n`, maximal elements and the maximal-minus-minimal element statistic on finite posets, and canonical `Prop` formulations of open conjectures on interval-closed set rowmotion on products of two chains (Elder–Lafrenière–McNicholas–Striker–Welch 2024). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Order.prodChainGradeOrder`: the coordinate-sum `ℕ`-grading `(i, j) ↦ i.val + j.val` on `Fin m × Fin n`.
- `Order.maximalElems`: the set of maximal elements of a subset `s ⊆ P` in a preordered set.
- `Order.maxMinusMin`, `Order.maxMinusMinRat`: the integer- and rational-valued maximal-minus-minimal statistic `#(max s) - #(min s)` on finite preordered sets.
- `Order.IntervalClosedSet.SignedCardHomomesyConjecture`: open `0`-homomesy conjecture for signed cardinality under interval-closed set rowmotion on `Fin m × Fin n` (`m ∈ {2, 3}`, `m + n - 1` even).
- `Order.IntervalClosedSet.MaxMinusMinHomomesyConjecture`: open `0`-homomesy conjecture for `Order.maxMinusMinRat` under interval-closed set rowmotion on `Fin m × Fin n`.
- `Order.IntervalClosedSet.typicalOrbitFraction`, `Order.IntervalClosedSet.TypicalOrbitSizeConjecture`: the fraction of interval-closed sets of `Fin m × Fin n` in rowmotion orbits of size `m + n + 1` and the conjecture that it tends to `1` as `n → ∞`.

**Main results**

- `Order.prodChainGradeOrder_def`, `Order.prodChainGradeOrder_grade`: definitional and pointwise evaluation of the coordinate-sum grading.
- `Order.maximalElems_subset`, `Order.maximalElems_empty`, `Order.maximalElems_singleton`, `Order.exists_mem_maximalElems_ge`, `Order.image_maximalElems`, `Order.isAntichain_maximalElems`: basic properties, finitary existence, order-isomorphism equivariance, and antichain property of maximal elements.
- `Order.maxMinusMin_empty`, `Order.maxMinusMin_singleton`, `Order.maxMinusMin_univ_of_boundedOrder`, `Order.maxMinusMin_image`, `Order.maxMinusMinRat_empty`, `Order.maxMinusMinRat_singleton`: vanishing and equivariance identities for the maximal-minus-minimal statistic.
- `Order.IntervalClosedSet.typicalOrbitFraction_nonneg`, `Order.IntervalClosedSet.typicalOrbitFraction_le_one`: unit-interval bounds for the typical orbit fraction.
- `Order.IntervalClosedSet.maxMinusMin_isMesic_fin_one_prod_fin_one`, `Order.IntervalClosedSet.signedCard_isMesic_fin_two_prod_fin_one`: concrete base-case homomesy verifications on `Fin 1 × Fin 1` and `Fin 2 × Fin 1`.

**Sources**: [Propp & Roby 2015](https://doi.org/10.37236/3579), *Homomesy in Products of Two Chains*; [Elder, Lafrenière, McNicholas et al. 2024](https://doi.org/10.4310/joc.240906223550), *Toggling, rowmotion, and homomesy on interval-closed sets*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Interval Projections: Composition, Nonexpansiveness, and Variational Inequalities

`PaperLib.Order.Interval.ProjIcc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/ProjIcc.lean) · 24 public theorems · 0 definitions · 368 lines

Algebraic composition laws, open-interval interior invariance, piecewise and order-theoretic characterizations, ordered-group contraction and optimality bounds, and ordered-ring variational inequality and tangent-cone characterizations for the clamping retraction `Set.projIcc`.

**Main declarations**

- `Set.max_min_eq_min_max_of_le`: `max a (min b x) = min b (max a x)` when `a ≤ b`.
- `Set.coe_projIcc_eq_min_max`: `(Set.projIcc a b h x : α) = min b (max a x)`.
- `Set.coe_projIci_projIic`: `(Set.projIci a (Set.projIic b x) : α) = Set.projIcc a b h x`.
- `Set.coe_projIic_projIci`: `(Set.projIic b (Set.projIci a x) : α) = Set.projIcc a b h x`.
- `Set.projIcc_comp_coe_projIcc`: clamping to `[a₁, b₁]` and then to a nested `[a₂, b₂]` equals clamping directly to `[a₂, b₂]`.
- `Set.projIcc_comp_projIcc`: function-level nested composition of `Set.projIcc`.
- `Set.IccExtend_comp_coe_IccExtend`: nested composition law for `Set.IccExtend`.
- `Set.coe_projIcc_mem_Ioo_iff`: `(Set.projIcc a b h x : α) ∈ Set.Ioo a b ↔ x ∈ Set.Ioo a b`.
- `Set.coe_projIcc_eq_self_of_mem_Ioo`: `(Set.projIcc a b h x : α) = x` when the projection lies in `Set.Ioo a b`.
- `Set.lt_of_projIcc_lt`: strict inequality reflection `Set.projIcc a b h x < Set.projIcc a b h y → x < y`.
- `Set.coe_projIcc_eq_iff`: order-theoretic characterization of `(Set.projIcc a b h z : α) = p`.
- `Set.coe_projIcc_eq_if`: piecewise conditional form of `(Set.projIcc a b h z : α)`.
- `Set.coe_projIcc_sub_nonneg_of_le`: nonnegativity of projection increments for `x ≤ y`.
- `Set.coe_projIcc_sub_le_sub_of_le`: upper bound `(Set.projIcc a b h y : G) - Set.projIcc a b h x ≤ y - x` for `x ≤ y`.
- `Set.abs_coe_projIcc_sub_le`: `1`-Lipschitz nonexpansiveness of `Set.projIcc` in ordered groups.
- `Set.abs_coe_projIcc_sub_coe_projIcc_le_max`: endpoint variation bound for `Set.projIcc`.
- `Set.abs_sub_eq_abs_sub_projIcc_add`: additive distance decomposition through `Set.projIcc`.
- `Set.abs_sub_coe_projIcc_le`: nearest-point optimality of `Set.projIcc` on `Set.Icc a b`.
- `Set.sub_mul_sub_nonpos_of_mem_Icc`: variational inequality for `Set.projIcc` on `Set.Icc a b`.
- `Set.coe_projIcc_eq_iff_forall_mul_sub_nonpos`: variational inequality characterization of `Set.projIcc` in `(z - p) * (y - p) ≤ 0` form.
- `Set.coe_projIcc_eq_iff_forall_nonneg_mul_sub`: variational inequality characterization of `Set.projIcc` in `0 ≤ (p - z) * (y - p)` form.
- `Set.coe_projIcc_eq_iff_tangentCone`: feasible-direction (tangent-cone) characterization of `Set.projIcc` in strictly linearly ordered rings.
- `Set.projIcc_int_nonvacuous`: concrete non-vacuity and non-tautology witness on `ℤ`.
- `Set.projIcc_vi_int_nonvacuous`: concrete `ℤ` witness of interior fixation, strict endpoint variational inequality, and failure at exterior or non-projected points.

**Sources**: [Kinderlehrer & Stampacchia 2000](https://doi.org/10.1137/1.9780898719451), *An Introduction to Variational Inequalities and Their Applications*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Trace Quotients and Quotient Biorders

`PaperLib.Order.Interval.QuotientBiorder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/QuotientBiorder.lean) · 45 public theorems · 6 definitions · 379 lines

This module constructs the left and right trace quotients $A / {\sim^*}$ and $X / {\sim^{**}}$ of an arbitrary heterogeneous binary relation $r : A \to X \to \mathrm{Prop}$ along with the induced quotient relation $\widehat{r}$, proves preservation of the Ferrers biorder condition and all strict and weak traces on equivalence classes, establishes antisymmetry and linearization of the quotient weak traces, and provides concrete finite biorder and non-biorder separation witnesses. All results are proved under standard Lean axioms.

**Main declarations**

- `Order.LeftTraceQuotient`, `Order.RightTraceQuotient`, `Order.LeftTraceQuotient.lift`, `Order.RightTraceQuotient.lift`: trace quotient carriers $A / {\sim^*}$ and $X / {\sim^{**}}$ together with quotient-equality characterizations (`Order.leftTraceQuotient_mk_eq_mk`, `Order.rightTraceQuotient_mk_eq_mk`) and direct function-lifting eliminators.
- `Order.quotientBiorder`: the lifted relation $\widehat{r}$ on `Order.LeftTraceQuotient r` and `Order.RightTraceQuotient r`, preserving the biorder condition (`Order.isBiorder_quotientBiorder_iff`, `Order.IsBiorder.quotientBiorder`), complements, and all strict and weak traces (`Order.leftTrace_quotientBiorder_mk`, `Order.rightTrace_quotientBiorder_mk`, `Order.weakLeftTrace_quotientBiorder_mk`, `Order.weakRightTrace_quotientBiorder_mk`).
- `Order.weakLeftTrace_quotientBiorder_antisymm`, `Order.weakRightTrace_quotientBiorder_antisymm`, `Order.IsBiorder.isLinearOrder_weakLeftTrace_quotientBiorder`, `Order.IsBiorder.isLinearOrder_weakRightTrace_quotientBiorder`, `Order.IsBiorder.isStrictTotalOrder_leftTrace_quotientBiorder`, `Order.IsBiorder.isStrictTotalOrder_rightTrace_quotientBiorder`: unconditional partial-order structure of weak traces on trace quotients and linearization when $r$ is a biorder.
- `Order.isBiorder_eq_iff_subsingleton`, `Order.not_isBiorder_eq_finTwo`, `Order.finThreeTwoBiorder`, `Order.isBiorder_finThreeTwoBiorder`, `Order.exists_ne_and_leftTraceEquiv_finThreeTwoBiorder`: trace characterizations of equality, concrete finite non-biorder witnesses on `Fin 2`, and a concrete biorder from `Fin 3` to `Fin 2` with non-singleton left-trace classes and nontrivial strict traces.

**Sources**: [Doignon, Ducamp & Falmagne 1984](https://doi.org/10.1016/0022-2496(84)90020-8), *On realizable biorders and the biorder dimension of a relation*; [Ducamp & Falmagne 1969](https://doi.org/10.1016/0022-2496(69)90012-1), *Composite measurement*


### Constructive Rational Lowercuts, Uppercuts, and Interval Cuts

`PaperLib.Order.Interval.RationalCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/RationalCut.lean) · 172 public theorems · 30 definitions · 1,058 lines

Constructive order-theoretic foundations for rational lowercuts (`Order.RationalLowercut`), rational uppercuts (`Order.RationalUppercut`), their order-reversal duality (`Order.RationalLowercut.negEquiv`), and separated rational interval cuts (`Order.RationalCut`).

**Main definitions**

- `Order.RationalLowercut`: upwards-open lower subsets of `ℚ`, equipped with `SetLike`, `toLowerSet`, `closure`, `IsLowerReal`, `ofRat`, and `empty`.
- `Order.RationalUppercut`: downwards-open upper subsets of `ℚ`, equipped with `SetLike`, `toUpperSet`, `closure`, `IsUpperReal`, `ofRat`, and `empty`.
- `Order.RationalLowercut.negEquiv`: constructive order-reversing bijection `RationalLowercut ≃ RationalUppercut` sending `L` to `{q | -q ∈ L}`.
- `Order.RationalCut`: pairs `(L, U)` of a rational lowercut and uppercut with `∀ a ∈ L, ∀ b ∈ U, a < b`, equipped with rational comparison predicates (`ltRat`, `leRat`, `ratLt`, `ratLe`), constructors (`ofRat`, `interval`, `empty`), negation (`neg`), and locatedness (`IsLocated`).

**Main results**

- `Order.RationalLowercut.mem_iff_exists_lt_mem_closure`, `Order.RationalLowercut.closure_injective`: recovery of upwards-open lowercuts from their deductive closures, together with the dual results for `Order.RationalUppercut`.
- `Order.RationalLowercut.mem_closure_negEquiv_iff`, `Order.RationalLowercut.isUpperReal_negEquiv_iff`: closure and inhabitedness transport under order-reversal duality.
- `Order.RationalCut.not_ratLt_of_leRat`, `Order.RationalCut.le_of_leRat_of_ratLe`, `Order.RationalCut.lt_of_ltRat_of_ratLe`, `Order.RationalCut.lt_of_leRat_of_ratLt`: incompatibility and separation-transitivity laws for rational interval cut comparisons.
- `Order.RationalCut.neg_neg`, `Order.RationalCut.isLocated_ofRat`, `Order.RationalCut.exists_proper_interval_cut`: involutive negation, locatedness of rational point cuts, and existence of bounded non-located proper interval cuts.

**Sources**: [Richman 1998](https://doi.org/10.1016/s0019-3577(98)80037-2), *Generalized real numbers in constructive mathematics*; [Shulman 2022](https://doi.org/10.1017/bsl.2022.28), *Affine logic for constructive mathematics*


### Uniform Real Grids and Finite Bounded Coverings

`PaperLib.Order.Interval.RealGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/RealGrid.lean) · 20 public theorems · 2 definitions · 245 lines

Geometric properties of the uniform half-open real grid cells `Real.gridCell ε k = [k * ε, (k + 1) * ε)` from `TauCeti.Order.Interval.Set.RealGrid` (nonemptiness, integer shift invariance, positive dilation, and cell oscillation bounds), together with the active grid index set `PaperLib.Real.gridIndices ε S` and grid cover `PaperLib.Real.gridCover ε S` of an arbitrary real subset `S ⊆ ℝ`, proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Real.gridIndices`: active integer indices `k : ℤ` whose grid cell `Real.gridCell ε k` intersects `S`.
- `PaperLib.Real.gridCover`: union of the active grid cells `Real.gridCell ε k` meeting `S`.

**Main results**

- `PaperLib.Real.gridCell_nonempty`, `PaperLib.Real.gridCell_eq_empty`, `PaperLib.Real.left_mem_gridCell`: nonemptiness, emptiness, and left-endpoint membership for `Real.gridCell`.
- `PaperLib.Real.add_intCast_mul_mem_gridCell`, `PaperLib.Real.mul_mem_gridCell_iff`, `PaperLib.Real.image_mul_gridCell`: integer-shift and positive-dilation symmetries of `Real.gridCell`.
- `PaperLib.Real.abs_sub_lt_of_mem_gridCell`, `PaperLib.Real.abs_sub_le_of_mem_gridCell_of_mem_gridCell`: cell oscillation bounds.
- `PaperLib.Real.gridIndices_def`, `PaperLib.Real.mem_gridIndices`, `PaperLib.Real.gridCover_def`, `PaperLib.Real.mem_gridCover`: definitional and membership APIs.
- `PaperLib.Real.gridIndices_eq_empty_of_nonpos`, `PaperLib.Real.gridCover_eq_empty_of_nonpos`: vanishing at nonpositive step width `ε ≤ 0`.
- `PaperLib.Real.floor_div_mem_gridIndices`, `PaperLib.Real.subset_gridCover`, `PaperLib.Real.gridIndices_nonempty_iff`, `PaperLib.Real.exists_mem_and_abs_sub_lt_of_mem_gridCover`: enclosure and Hausdorff proximity at scale `ε > 0`.
- `PaperLib.Real.gridIndices_subset_Icc_floor`, `PaperLib.Real.finite_gridIndices`: floor-interval enclosure and finiteness of active grid indices for bounded subsets `S ⊆ ℝ`.

**Sources**: Rudin 1987, *Real and Complex Analysis*; [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*


### Interval Orders, Semiorders, and Scott–Suppes Representations

`PaperLib.Order.Interval.Semiorder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/Semiorder.lean) · 67 public theorems · 9 definitions · 630 lines

This module develops isolated points of binary relations over Mathlib's `IncompRel`, interval orders (built on `Order.IsBiorder`), semiorders, additive threshold relations in linearly ordered commutative monoids, sequential regularity of strict relations, regular semiorders, and real-valued Scott–Suppes representations, together with concrete separation witnesses distinguishing interval orders from semiorders, regular semiorders from transitive preorders, and general semiorders from regular Scott–Suppes representable semiorders.

**Main declarations**

- `Order.IsRelIsolated`, `Order.isolatedPoints`: isolated points of a binary relation $R$ with respect to Mathlib's symmetric incomparability relation `IncompRel`.
- `Order.IsIntervalOrderRel`: reflexive binary relations satisfying the Ferrers biorder condition `Order.IsBiorder`, with totality, strict-order structure of `Order.StrictPart`, characterization of strict-weak-order strict parts via transitivity of $R$, converse and `InvImage` closure, and construction from ordered interval endpoints $l(x) \le r(x)$.
- `Order.IsSemiorder`, `Order.thresholdRel`: interval orders satisfying semitransitivity, closed under `flip`, `InvImage`, and total preorders (`Order.IsPreferenceRel`), and realized by additive threshold relations $u(x) \le u(y) + \delta$ ($\delta \ge 0$).
- `Order.IsSeqRegularStrict`, `Order.IsRegularSemiorder`, `Order.IsScottSuppesRep`: sequential regularity of strict relations, regular semiorders, and unit-threshold Scott–Suppes representations $R(x, y) \iff u(x) \le u(y) + 1$ into $\mathbb{R}$.
- `Order.exists_isIntervalOrderRel_not_isSemiorder_fin4`, `Order.exists_isRegularSemiorder_not_isTrans_int`, `Order.exists_isSemiorder_not_isRegularSemiorder`: concrete separation witnesses on `Fin 4`, `ℤ`, and `Option ℕ`.

**Sources**: [Luce 1956](https://doi.org/10.2307/1905751), *Semiorders and a Theory of Utility Discrimination*; [Scott & Suppes 1958](https://doi.org/10.2307/2964389), *Foundational aspects of theories of measurement*; [Fishburn 1985](https://doi.org/10.1016/0012-365x(85)90042-1), *Interval graphs and interval orders*; [Fishburn 1973](https://doi.org/10.1016/0022-2496(73)90007-2), *Interval representations for interval orders and semiorders*


### Thin Graded Posets, Order Complexes, Shellability, and Pseudomanifold Structure

`PaperLib.Order.Interval.ShellablePoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/ShellablePoset.lean) · 53 public theorems · 7 definitions · 1,466 lines

Combinatorial theory of thin `ℕ`-graded posets (`Order.IsThinPoset`), their order complexes (`TauCeti.AbstractSimplicialComplex.orderComplex`), shellability transport, graded purity and maximal chains, and the diamond-property pseudomanifold theorem (the combinatorial core of Björner's theorem on thin shellable posets).

**Main declarations**

- **Simplicial transport**: `PreAbstractSimplicialComplex.IsShellingOrder.image`, `PreAbstractSimplicialComplex.isShellable_map_iff`, `PreAbstractSimplicialComplex.IsShellable.isPseudomanifold_of_isWeakPseudomanifold`, `AbstractSimplicialComplex.IsShellable.isPseudomanifold_of_isWeakPseudomanifold`.
- **Thin posets & gradings**: `Order.exists_covBy_covBy_iff_le_grade_add_two`, `Order.isThinPoset_iff_covBy_exists_pair`, `Order.isThinPoset_iff_covBy_natCard_eq_two`, `Order.gradeOrderOrdConnected`, `Order.gradeOrderDualOfLe`, `Order.gradeOrderDual`, `Order.gradeOrderProd`, `Order.IsThinPoset.{ordConnected,Icc,Ioo,Ioi,prod}`, `Order.OrderIso.isThinPoset_iff`, `Order.isThinPoset_dual_iff_of_le`, `Order.isThinPoset_dual_iff`, `Order.isThinPoset_prod_iff`, `Order.isThinPoset_finset`.
- **Order complexes, links, & purity**: `Order.OrderIso.{map_orderComplex,isShellable_orderComplex_iff}`, `Order.map_toDual_orderComplex`, `Order.isShellable_orderComplex_dual_iff`, `Order.mem_map_orderComplex_subtype_iff`, `Order.link_orderComplex_Ici_eq_map_Ioi`, `Order.link_orderComplex_bot_top_eq_map_Ioo`, `Order.injOn_grade_of_isChain`, `Order.card_le_grade_sub_add_one_of_isChain`, `Order.exists_extension_chain_Icc`, `Order.isPure_orderComplex_{of_boundedOrder,Icc,Ioo,Ioi,of_finite}`, `Order.maximal_mem_orderComplex_{iff_card,iff_card_of_finite,Ioo_iff_card}`.
- **Pseudomanifolds & witnesses**: `Order.IsThinPoset.encard_incidentFacets_orderComplex_{of_mem,of_notMem,Ioo}`, `Order.IsThinPoset.isWeakPseudomanifold_orderComplex{,_Icc,_Ioi}`, `Order.IsThinPoset.isClosedWeakPseudomanifold_orderComplex_Ioo`, `Order.IsThinPoset.isPseudomanifold_orderComplex_{Ioo_,}of_isShellable`, `Order.isShellable_orderComplex_finset_fin_two`, `Order.isShellable_orderComplex_Ioo_finset_fin_three`, `Order.not_isThinPoset_threeDiamond`, `Order.not_isWeakPseudomanifold_orderComplex_threeDiamond`, `Order.not_isShellable_orderComplex_bool_sum`.

**Sources**: [Wachs 2007](https://doi.org/10.1090/pcms/013/09), *Poset topology: Tools and applications*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Björner 1980](https://doi.org/10.1090/s0002-9947-1980-0570784-2), *Shellable and Cohen-Macaulay Partially Ordered Sets*; [Björner 1984](https://doi.org/10.1016/s0195-6698(84)80012-8), *Posets, Regular CW Complexes and Bruhat Order*


### Finite Subdivisions of Intervals

`PaperLib.Order.Interval.Subdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/Subdivision.lean) · 43 public theorems · 4 definitions · 663 lines

Monotone and strictly monotone finite node families `s : Fin (N + 1) → α` subdividing a closed interval `[a, b]`, together with cell disjointness, half-open and closed cell covering identities, subdivision refinement along monotone index maps, telescoping finite sums, and canonical strict subdivisions separating finite breakpoint sets.

**Main declarations**

- `Order.IsIntervalSubdivision`, `Order.isIntervalSubdivision_def`, `Order.isIntervalSubdivision_iff`
- `Order.IsStrictIntervalSubdivision`, `Order.isStrictIntervalSubdivision_def`, `Order.isStrictIntervalSubdivision_iff`
- `Order.IsStrictIntervalSubdivision.isIntervalSubdivision`, `Order.IsStrictIntervalSubdivision.strictMono`, `Order.IsIntervalSubdivision.monotone`, `Order.IsIntervalSubdivision.apply_zero`, `Order.IsIntervalSubdivision.apply_last`, `Order.IsIntervalSubdivision.le`, `Order.IsIntervalSubdivision.mem_Icc`, `Order.IsIntervalSubdivision.apply_castSucc_le_succ`, `Order.IsStrictIntervalSubdivision.eq_of_zero`, `Order.IsStrictIntervalSubdivision.lt_of_pos`, `Order.IsStrictIntervalSubdivision.apply_castSucc_lt_succ`, `Order.IsIntervalSubdivision.pos_of_lt`, `Order.isIntervalSubdivision_two_iff`, `Order.isStrictIntervalSubdivision_two_iff`
- `Order.exists_isIntervalSubdivision_int`, `Order.exists_not_isIntervalSubdivision_int`, `Order.exists_isStrictIntervalSubdivision_int`, `Order.exists_isIntervalSubdivision_not_strict_int`
- `Order.pairwiseDisjoint_Ioo_castSucc_succ`, `Order.pairwiseDisjoint_Ioc_castSucc_succ`, `Order.pairwiseDisjoint_Ico_castSucc_succ`
- `Order.IsIntervalSubdivision.iUnion_Ioc_castSucc_succ`, `Order.IsIntervalSubdivision.insert_iUnion_Ioc_castSucc_succ`, `Order.IsIntervalSubdivision.iUnion_Ico_castSucc_succ`, `Order.IsIntervalSubdivision.iUnion_Ico_castSucc_succ_union_singleton`, `Order.IsIntervalSubdivision.iUnion_Icc_castSucc_succ`, `Order.IsIntervalSubdivision.existsUnique_mem_Ioc`, `Order.IsIntervalSubdivision.existsUnique_mem_Ico`
- `Order.IsIntervalSubdivision.comp`, `Order.IsStrictIntervalSubdivision.comp`, `Order.Icc_subset_Icc_of_refine`, `Order.Ioc_subset_Ioc_of_refine`, `Order.Ico_subset_Ico_of_refine`, `Order.biUnion_Ioc_castSucc_succ_of_le`, `Order.biUnion_Ico_castSucc_succ_of_le`
- `Order.sum_sub_apply_succ_castSucc`, `Order.sum_sub_apply_of_endpoints`, `Order.sum_filter_sub_apply_of_le`
- `Order.exists_strictIntervalSubdivision_disjoint_finset`

**Sources**: Rudin 1987, *Real and Complex Analysis*; [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Interval, Extended, Abstract, and Endpoint-Pair Timestamp Orders

`PaperLib.Order.Interval.TimestampOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/TimestampOrder.lean) · 42 public theorems · 13 definitions · 510 lines

Order-theoretic constructions for timestamped events and intervals over an arbitrary preorder or linear order:

1. **Strict-order partial order construction** (`Order.partialOrderOfStrictOrder`): turns any irreflexive, transitive strict relation `r` into a `PartialOrder` whose weak order is reflexive closure `x = y ∨ r x y` and whose strict order is `r`.
2. **Closed-interval timestamps** (`Order.IntervalTimestamp`): ordered pairs `[lo, hi]` with `lo ≤ hi`, equipped with the interval strict order `a.hi < b.lo`, its reflexive closure, the resulting `PartialOrder`, decidable equality, the Fishburn `2 + 2`-free interval-order property, incomparability of overlapping intervals, and singleton embedding.
3. **Doubly extended timestamps** (`Order.ExtendedStamp`): `WithBot (WithTop α)` adjoining bottom and top sentinels around finite stamps via `Order.ExtendedStamp.finite`, preserving and reflecting order.
4. **Abstract ID-tagged timestamps** (`Order.AbstractTimestamp`): pairs `(id, stamp)` ordered strictly by `stamp`, with decidable equality, strict-order structure, and induced partial order.
5. **Endpoint-pair interval orders** (`Order.endpointPrecedes`, `Order.endpointPrecedesEq`, `Order.endpointPartialOrder`): precedence on events with total start times and partial (`Option`) end times, proving irreflexivity, transitivity, asymmetry, the interval-order property without requiring non-negative durations, and the induced partial order.

**Main declarations**

- `Order.partialOrderOfStrictOrder`, `Order.partialOrderOfStrictOrder_le_iff`, `Order.partialOrderOfStrictOrder_lt_iff`
- `Order.IntervalTimestamp`, `Order.IntervalTimestamp.lt`, `Order.IntervalTimestamp.leRel`, `Order.instPartialOrderIntervalTimestamp`, `Order.IntervalTimestamp.interval_order`, `Order.IntervalTimestamp.not_lt_of_overlap`, `Order.IntervalTimestamp.singleton_lt_iff`, `Order.instDecidableEqIntervalTimestamp`
- `Order.ExtendedStamp`, `Order.ExtendedStamp.finite`, `Order.ExtendedStamp.bot_lt_finite`, `Order.ExtendedStamp.finite_lt_top`, `Order.ExtendedStamp.bot_lt_top`, `Order.ExtendedStamp.finite_lt_finite_iff`, `Order.ExtendedStamp.finite_le_finite_iff`, `Order.ExtendedStamp.finite_injective`
- `Order.AbstractTimestamp`, `Order.instDecidableEqAbstractTimestamp`, `Order.AbstractTimestamp.lt`, `Order.AbstractTimestamp.leRel`, `Order.AbstractTimestamp.isStrictOrder_lt`, `Order.AbstractTimestamp.partialOrder`
- `Order.endpointPrecedes`, `Order.endpointPrecedesEq`, `Order.endpointPrecedes_irrefl`, `Order.endpointPrecedes_trans`, `Order.endpointPrecedes_asymm`, `Order.endpointPrecedes_interval_order`, `Order.endpointPartialOrder`

**Sources**: [Fishburn 1985](https://doi.org/10.1016/0012-365x(85)90042-1), *Interval graphs and interval orders*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Fishburn 1973](https://doi.org/10.1016/0022-2496(73)90007-2), *Interval representations for interval orders and semiorders*


### Unordered Closed-Open Intervals and Boundary Decompositions

`PaperLib.Order.Interval.Unordered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/Unordered.lean) · 41 public theorems · 1 definitions · 339 lines

In a linear order `α`, we define the unordered closed-open interval `PaperLib.Set.uIco a b := Set.Ico (min a b) (max a b)`, complementing Mathlib's unordered closed interval `Set.uIcc`, unordered open-closed interval `Set.uIoc`, and unordered open interval `Set.uIoo`.

**Main definitions**

- `PaperLib.Set.uIco`: unordered closed-open interval `Set.Ico (min a b) (max a b)` in a linear order.

**Main results**

- `PaperLib.Set.Ico_min_max`, `PaperLib.Set.uIco_of_le`, `PaperLib.Set.uIco_of_ge`, `PaperLib.Set.uIco_of_lt`, `PaperLib.Set.uIco_of_gt`, `PaperLib.Set.uIco_comm`, `PaperLib.Set.uIco_self`, `PaperLib.Set.uIco_eq_union`, `PaperLib.Set.mem_uIco`, `PaperLib.Set.notMem_uIco`, `PaperLib.Set.left_mem_uIco`, `PaperLib.Set.right_mem_uIco`, `PaperLib.Set.nonempty_uIco`, `PaperLib.Set.Ico_subset_uIco`, `PaperLib.Set.Ico_subset_uIco'`, `PaperLib.Set.forall_uIco_iff`: orientation reductions, symmetry, membership, nonemptiness, inclusions, and universal quantification over `PaperLib.Set.uIco`.
- `PaperLib.Set.uIco_toDual`, `PaperLib.Set.uIco_ofDual`, `PaperLib.Set.uIoc_toDual`, `PaperLib.Set.uIoc_ofDual`: order-duality identities exchanging `PaperLib.Set.uIco` and `Set.uIoc`.
- `PaperLib.Set.uIoo_subset_uIco`, `PaperLib.Set.uIoo_subset_uIoc`, `PaperLib.Set.uIco_subset_uIcc`, `PaperLib.Set.uIco_inter_uIoc`, `PaperLib.Set.uIco_union_uIoc`, `PaperLib.Set.uIcc_sdiff_uIoo`, `PaperLib.Set.uIco_sdiff_uIoo`, `PaperLib.Set.uIoc_sdiff_uIoo`, `PaperLib.Set.uIcc_sdiff_pair`: inclusions, intersection/union decompositions, and boundary set-difference identities among `Set.uIcc`, `PaperLib.Set.uIco`, `Set.uIoc`, and `Set.uIoo`.
- `PaperLib.Set.ordConnected_uIoo`, `PaperLib.Set.ordConnected_uIco`, `PaperLib.Set.OrdConnected.uIco_subset`, `PaperLib.Set.OrdConnected.uIoo_subset`, `PaperLib.Set.image_subtype_val_uIco`, `PaperLib.Set.uIco_union_uIco`, `PaperLib.Set.disjoint_uIoo_of_mem_uIcc`, `PaperLib.Set.uIoo_union_uIoo_subset`, `PaperLib.Set.disjoint_uIco_of_mem_uIcc`, `PaperLib.Set.disjoint_uIoc_of_mem_uIcc`: order-connectedness, subtype images, union, and disjointness at intermediate points.
- `PaperLib.Set.uIco_injective_left`, `PaperLib.Set.uIco_injective_right`: injectivity of `PaperLib.Set.uIco` in either endpoint.

**Sources**: [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*


