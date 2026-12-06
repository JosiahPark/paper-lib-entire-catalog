# Total Domination

Area `PaperLib.Combinatorics.TotalDomination` of DeepMind's PaperLib: 9 modules, 315 public theorems, 26 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 105 | Total Dominating Sets, Total Domination Number, and Coupon Colorings |
| `CircularComplete` | 13 | Circular Complete Graphs |
| `CockayneBounds` | 7 | Cockayne–Dawes–Hedetniemi Upper Bounds for Total Domination |
| `CyclePath` | 12 | Total Domination Numbers of Cycles and Paths |
| `Distance` | 43 | Total Distance $k$-Domination, $k$-Degree Sequences, and Tree Metric Bounds |
| `MakerBreaker` | 64 | Maker–Breaker Domination and Total Domination Games |
| `OpenPacking` | 7 | Rall's Theorem for Total Domination and Open Packing in Forests and Trees |
| `PerfectCode` | 34 | Total Perfect Codes and Efficient Open Dominating Sets in Simple Graphs |
| `WellTotallyDominated` | 30 | Well-Totally Dominated Graphs and Upper Total Domination |

### Total Dominating Sets, Total Domination Number, and Coupon Colorings

`PaperLib.Combinatorics.TotalDomination.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TotalDomination/Basic.lean) · 105 public theorems · 6 definitions · 1,414 lines

Flags: 2 formalization caveats

Reusable foundations under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) for total dominating sets (`PaperLib.SimpleGraph.IsTotalDominatingSet`), the total domination number $\gamma_t(G)$ (`PaperLib.SimpleGraph.totalDominationNumber`), general domination comparisons ($\gamma(G) \le \gamma_t(G) \le 2\gamma(G)$), disjoint-union and indexed-union additivity, exact evaluations on complete and star graphs, the local coupon property (`PaperLib.SimpleGraph.HasCouponProperty`), $k$-coupon colorings (`PaperLib.SimpleGraph.IsCouponColoring`, `PaperLib.SimpleGraph.HasCouponColoring`), the coupon coloring number $\chi_c(G)$ (`PaperLib.SimpleGraph.couponColoringNumber`), total-domination partition equivalences for $2$-coupon colorings, bipartite double cover invariance, and exact characterizations for cycle graphs and complete graphs on canonical `Mathlib` `SimpleGraph` carriers.

**Main definitions**

- `PaperLib.SimpleGraph.IsTotalDominatingSet`: predicate that every vertex has a neighbor in `S`.
- `PaperLib.SimpleGraph.totalDominationNumber`: minimum cardinality $\gamma_t(G)$ of a total dominating set of a finite graph `G` (defaulting to `0` when an isolated vertex exists).
- `PaperLib.SimpleGraph.HasCouponProperty`: local rainbow-neighborhood property at a vertex `v`.
- `PaperLib.SimpleGraph.IsCouponColoring`: vertex coloring in which every vertex has the coupon property.
- `PaperLib.SimpleGraph.HasCouponColoring`: existence of a `k`-coupon coloring on a nonempty graph.
- `PaperLib.SimpleGraph.couponColoringNumber`: coupon coloring number $\chi_c(G)$ as a supremum in `ℕ`.

**Main results**

- **Total dominating sets**: `PaperLib.SimpleGraph.isTotalDominatingSet_def`, `PaperLib.SimpleGraph.isTotalDominatingSet_iff`, `PaperLib.SimpleGraph.isTotalDominatingSet_empty_iff`, `PaperLib.SimpleGraph.isTotalDominatingSet_univ_iff`, `PaperLib.SimpleGraph.isTotalDominatingSet_iff_setNeighborSet_eq_univ`, `PaperLib.SimpleGraph.isTotalDominatingSet_coe_iff_finsetNeighborFinset_eq_univ`, `PaperLib.SimpleGraph.IsTotalDominatingSet.nonempty`, `PaperLib.SimpleGraph.IsTotalDominatingSet.hasNoIsolatedVertices`, `PaperLib.SimpleGraph.IsTotalDominatingSet.isDominatingSet`, `PaperLib.SimpleGraph.IsTotalDominatingSet.mono`, `PaperLib.SimpleGraph.IsTotalDominatingSet.of_le`, `PaperLib.SimpleGraph.Iso.isTotalDominatingSet_image_iff`, `PaperLib.SimpleGraph.decidableIsTotalDominatingSetCoe`, `PaperLib.SimpleGraph.exists_isTotalDominatingSet_nontrivial`, `PaperLib.SimpleGraph.exists_not_isTotalDominatingSet_nontrivial`.
- **Isolated-vertex-free helpers**: `PaperLib.SimpleGraph.HasNoIsolatedVertices.of_le`, `PaperLib.SimpleGraph.Iso.hasNoIsolatedVertices_iff`, `PaperLib.SimpleGraph.HasNoIsolatedVertices.top`, `PaperLib.SimpleGraph.HasNoIsolatedVertices.starGraph`, `PaperLib.SimpleGraph.HasNoIsolatedVertices.connected`, `PaperLib.SimpleGraph.HasNoIsolatedVertices.sum`, `PaperLib.SimpleGraph.HasNoIsolatedVertices.sigmaGraph`, `PaperLib.SimpleGraph.HasNoIsolatedVertices.toSimpleGraph`, `PaperLib.SimpleGraph.hasNoIsolatedVertices_iff_one_le_minDegree`, `PaperLib.SimpleGraph.HasNoIsolatedVertices.one_le_maxDegree`, `PaperLib.SimpleGraph.HasNoIsolatedVertices.nontrivial_of_nonempty`, `PaperLib.SimpleGraph.HasNoIsolatedVertices.nontrivial_connectedComponent`.
- **Total domination number, unions & families**: `PaperLib.SimpleGraph.totalDominationNumber_def`, `PaperLib.SimpleGraph.exists_isTotalDominatingSet_card_eq_totalDominationNumber`, `PaperLib.SimpleGraph.totalDominationNumber_le_of_isTotalDominatingSet`, `PaperLib.SimpleGraph.totalDominationNumber_le_card`, `PaperLib.SimpleGraph.two_le_totalDominationNumber_of_nonempty`, `PaperLib.SimpleGraph.dominationNumber_le_totalDominationNumber`, `PaperLib.SimpleGraph.totalDominationNumber_le_two_mul_dominationNumber`, `PaperLib.SimpleGraph.totalDominationNumber_of_isEmpty`, `PaperLib.SimpleGraph.Iso.totalDominationNumber_eq`, `PaperLib.SimpleGraph.totalDominationNumber_le_of_le`, `PaperLib.SimpleGraph.isTotalDominatingSet_sum_iff`, `PaperLib.SimpleGraph.isTotalDominatingSet_sum_disjSum_iff`, `PaperLib.SimpleGraph.totalDominationNumber_sum`, `PaperLib.SimpleGraph.isTotalDominatingSet_sigmaGraph_iff`, `PaperLib.SimpleGraph.totalDominationNumber_sigmaGraph`, `PaperLib.SimpleGraph.totalDominationNumber_top`, `PaperLib.SimpleGraph.totalDominationNumber_starGraph`, `PaperLib.SimpleGraph.totalDominationNumber_top_fin_two`, `PaperLib.SimpleGraph.totalDominationNumber_starGraph_fin_four`.
- **Coupon property & coupon colorings**: `PaperLib.SimpleGraph.hasCouponProperty_def`, `PaperLib.SimpleGraph.hasCouponProperty_iff`, `PaperLib.SimpleGraph.hasCouponProperty_iff_image_neighborSet`, `PaperLib.SimpleGraph.HasCouponProperty.mono`, `PaperLib.SimpleGraph.hasCouponProperty_congr_neighborSet`, `PaperLib.SimpleGraph.HasCouponProperty.comp_surjective`, `PaperLib.SimpleGraph.HasCouponProperty.card_le_degree`, `PaperLib.SimpleGraph.decidableHasCouponProperty`, `PaperLib.SimpleGraph.isCouponColoring_def`, `PaperLib.SimpleGraph.isCouponColoring_iff`, `PaperLib.SimpleGraph.isCouponColoring_iff_forall_isTotalDominatingSet`, `PaperLib.SimpleGraph.IsCouponColoring.mono`, `PaperLib.SimpleGraph.IsCouponColoring.comp_surjective`, `PaperLib.SimpleGraph.IsCouponColoring.hasNoIsolatedVertices`, `PaperLib.SimpleGraph.IsCouponColoring.card_le_degree`, `PaperLib.SimpleGraph.Iso.isCouponColoring_comp_symm_iff`, `PaperLib.SimpleGraph.decidableIsCouponColoring`.
- **Coupon-colorability & coupon coloring number**: `PaperLib.SimpleGraph.hasCouponColoring_def`, `PaperLib.SimpleGraph.hasCouponColoring_iff`, `PaperLib.SimpleGraph.HasCouponColoring.nonempty`, `PaperLib.SimpleGraph.not_hasCouponColoring_of_isEmpty`, `PaperLib.SimpleGraph.not_hasCouponColoring_zero`, `PaperLib.SimpleGraph.HasCouponColoring.hasNoIsolatedVertices`, `PaperLib.SimpleGraph.HasCouponColoring.mono_graph`, `PaperLib.SimpleGraph.HasCouponColoring.anti_colors`, `PaperLib.SimpleGraph.Iso.hasCouponColoring_iff`, `PaperLib.SimpleGraph.hasCouponColoring_one_iff`, `PaperLib.SimpleGraph.HasCouponColoring.le_degree`, `PaperLib.SimpleGraph.HasCouponColoring.le_minDegree`, `PaperLib.SimpleGraph.couponColoringNumber_def`, `PaperLib.SimpleGraph.bddAbove_hasCouponColoring_set`, `PaperLib.SimpleGraph.le_couponColoringNumber`, `PaperLib.SimpleGraph.couponColoringNumber_le_degree`, `PaperLib.SimpleGraph.couponColoringNumber_le_minDegree`, `PaperLib.SimpleGraph.couponColoringNumber_eq_zero_of_isEmpty`, `PaperLib.SimpleGraph.one_le_couponColoringNumber_iff`, `PaperLib.SimpleGraph.couponColoringNumber_eq_zero_iff`, `PaperLib.SimpleGraph.hasCouponColoring_of_le_couponColoringNumber`, `PaperLib.SimpleGraph.couponColoringNumber_mono`, `PaperLib.SimpleGraph.Iso.couponColoringNumber_eq`, `PaperLib.SimpleGraph.couponColoringNumber_bot`.
- **Two-coupon equivalences, double covers, cycles & complete graphs**: `PaperLib.SimpleGraph.hasCouponColoring_two_iff_exists_partition_isTotalDominatingSet`, `PaperLib.SimpleGraph.hasCouponColoring_two_iff_exists_disjoint_isTotalDominatingSet`, `PaperLib.SimpleGraph.hasCouponColoring_two_iff_partition_of_nonempty`, `PaperLib.SimpleGraph.hasCouponColoring_two_iff_disjoint_of_nonempty`, `PaperLib.SimpleGraph.IsCouponColoring.bipartiteDoubleCover`, `PaperLib.SimpleGraph.IsCouponColoring.of_bipartiteDoubleCover_inl`, `PaperLib.SimpleGraph.IsCouponColoring.of_bipartiteDoubleCover_inr`, `PaperLib.SimpleGraph.hasCouponColoring_bipartiteDoubleCover_iff`, `PaperLib.SimpleGraph.couponColoringNumber_bipartiteDoubleCover`, `PaperLib.SimpleGraph.hasCouponColoring_two_cycleGraph_iff`, `PaperLib.SimpleGraph.hasCouponColoring_two_cycleGraph_four`, `PaperLib.SimpleGraph.not_hasCouponColoring_two_cycleGraph_three`, `PaperLib.SimpleGraph.couponColoringNumber_cycleGraph`, `PaperLib.SimpleGraph.couponColoringNumber_cycleGraph_four`, `PaperLib.SimpleGraph.couponColoringNumber_cycleGraph_three`, `PaperLib.SimpleGraph.couponColoringNumber_top_of_card_le_one`, `PaperLib.SimpleGraph.couponColoringNumber_top`, `PaperLib.SimpleGraph.hasCouponColoring_two_top_of_four_le`, `PaperLib.SimpleGraph.not_hasCouponColoring_two_top_fin_three`, `PaperLib.SimpleGraph.couponColoringNumber_top_fin_three`, `PaperLib.SimpleGraph.hasCouponColoring_two_top_fin_four`.

**Literature-linked results**

- *theorem, close match* — Establishes bounds comparing total domination with domination, disjoint-union additivity, isomorphism invariance, and standard graph values. (45 declarations; Henning 2008; Thomassé & Yeo 2007; Laskar, Pfaff, Hedetniemi & Hedetniemi 1984; Henning 2000)
- *theorem, close match* — Minimum-degree upper bounds, equivalence between 2-coupon colorings and partitions into two total dominating sets, bipartite double cover invariance, and coupon coloring numbers of cycles and complete graphs. (60 declarations; Chen, Kim, Tait & Verstraete 2015; Henning 2008; Shi, Wei, Yue & Zhao 2015)

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Henning 2008](https://doi.org/10.1016/j.disc.2007.12.044), *A survey of selected recent results on total domination in graphs*; [Thomassé & Yeo 2007](https://doi.org/10.1007/s00493-007-2020-3), *Total domination of graphs and small transversals of hypergraphs*; [Chen, Kim, Tait & Verstraete 2015](https://doi.org/10.1016/j.dam.2015.04.026), *On coupon colorings of graphs*; [Laskar, Pfaff, Hedetniemi & Hedetniemi 1984](https://doi.org/10.1137/0605040), *On the Algorithmic Complexity of Total Domination*; [Henning 2000](https://doi.org/10.1002/1097-0118(200009)35:1<21::aid-jgt3>3.0.co;2-f), *Graphs with large total domination number*; [Shi, Wei, Yue & Zhao 2015](https://doi.org/10.1007/s10878-015-9942-2), *Coupon coloring of some special graphs*


### Circular Complete Graphs

`PaperLib.Combinatorics.TotalDomination.CircularComplete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TotalDomination/CircularComplete.lean) · 13 public theorems · 2 definitions · 242 lines

Reusable Layer-3 definition and structural API for circular complete graphs $K_{n, d}$ (`SimpleGraph.circularCompleteGraph n d`), whose vertex set is `Fin n` and where two distinct vertices `u` and `v` are adjacent iff $d \le |u - v| \le n - d$.

**Main declarations**

- `SimpleGraph.circularCompleteGraph`, `SimpleGraph.circularCompleteGraph_def`, `SimpleGraph.circularCompleteGraph_adj`, `SimpleGraph.circularCompleteGraph_adj_of_pos`, `SimpleGraph.circularCompleteGraph_adj_iff_mod`, `SimpleGraph.instDecidableRelCircularCompleteGraphAdj`: definition and adjacency API.
- `SimpleGraph.circularCompleteGraphShiftIso`, `SimpleGraph.circularCompleteGraphShiftIso_apply`, `SimpleGraph.circularCompleteGraphShiftIso_symm_apply`, `SimpleGraph.circularCompleteGraph_isVertexTransitive`: cyclic shift automorphisms and vertex-transitivity of $K_{n, d}$.
- `SimpleGraph.circularCompleteGraph_one_eq_top`: $K_{n, 1} = K_n$.
- `SimpleGraph.circularCompleteGraph_two_eq_compl_cycleGraph`: $K_{n, 2} = C_n^c$.
- `SimpleGraph.hasNoIsolatedVertices_circularCompleteGraph`: $K_{n, d}$ has no isolated vertices whenever $d \ge 1$ and $n \ge 2d$.
- `SimpleGraph.circularCompleteGraph_nine_three_adj_witness`, `SimpleGraph.not_circularCompleteGraph_nine_three_adj_witness`, `SimpleGraph.hasNoIsolatedVertices_circularCompleteGraph_six_two`: concrete positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Proves symmetry, adjacency characterizations, regularity, and shift-isomorphism properties of circular complete graphs. (13 declarations; Henning 2008; Henning & Yeo 2007)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Henning 2008](https://doi.org/10.1016/j.disc.2007.12.044), *A survey of selected recent results on total domination in graphs*; [Hoffman & Rodger 1992](https://doi.org/10.1002/jgt.3190160207), *The chromatic index of complete multipartite graphs*; [Henning & Yeo 2007](https://doi.org/10.2989/16073600709486210), *A Transition from Total Domination in Graphs to Transversals in Hypergraphs*


### Cockayne–Dawes–Hedetniemi Upper Bounds for Total Domination

`PaperLib.Combinatorics.TotalDomination.CockayneBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TotalDomination/CockayneBounds.lean) · 7 public theorems · 0 definitions · 472 lines

Reusable Layer-3 proofs of the classical upper bounds of Cockayne, Dawes, and Hedetniemi (1980) for the total domination number $\gamma_t(G)$ in terms of vertex count $n = |V(G)|$ and maximum degree $\Delta(G)$, together with the connected regular rigidity corollary and nontrivial sharpness and counterexample witnesses:

- $\gamma_t(G) \le n - \Delta(G) + 1$ for every finite graph $G$ with no isolated vertices;
- $\gamma_t(G) \le n - \Delta(G)$ for every connected graph $G$ with $\Delta(G) < n - 1$;
- if $G$ is connected, $k$-regular, and $\gamma_t(G) = n - k + 1$, then $G = \top$.

**Main declarations**

- `SimpleGraph.HasNoIsolatedVertices.totalDominationNumber_le_card_sub_maxDegree_add_one`: Cockayne–Dawes–Hedetniemi bound $\gamma_t(G) \le n - \Delta(G) + 1$ without isolated vertices.
- `SimpleGraph.Connected.totalDominationNumber_le_card_sub_maxDegree`: strengthened bound $\gamma_t(G) \le n - \Delta(G)$ for connected graphs with $\Delta(G) < n - 1$.
- `SimpleGraph.Connected.card_sub_one_le_maxDegree_of_totalDominationNumber_eq`: every connected isolate-free graph attaining $\gamma_t(G) = n - \Delta(G) + 1$ satisfies $\Delta(G) \ge n - 1$.
- `SimpleGraph.IsRegularOfDegree.eq_top_of_totalDominationNumber_eq`: connected regular rigidity characterization ($G = \top$).
- `SimpleGraph.starGraph_fin_four_attains_theorem_A`, `SimpleGraph.cycleGraph_five_attains_theorem_B`, `SimpleGraph.not_card_sub_one_le_maxDegree_of_disconnected`: sharpness and hypothesis-necessity witnesses.

**Literature-linked results**

- *theorem, close match* — Proves degree-dependent total domination upper bounds and characterizes rigidity in connected regular graphs. (7 declarations; Henning 2008; Henning 2000; Laskar, Pfaff, Hedetniemi & Hedetniemi 1984)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Balakrishnan & Ranganathan 2000](https://doi.org/10.1007/978-1-4419-8505-7), *A Textbook of Graph Theory*; [Henning 2008](https://doi.org/10.1016/j.disc.2007.12.044), *A survey of selected recent results on total domination in graphs*; [Henning 2000](https://doi.org/10.1002/1097-0118(200009)35:1<21::aid-jgt3>3.0.co;2-f), *Graphs with large total domination number*; [Laskar, Pfaff, Hedetniemi & Hedetniemi 1984](https://doi.org/10.1137/0605040), *On the Algorithmic Complexity of Total Domination*


### Total Domination Numbers of Cycles and Paths

`PaperLib.Combinatorics.TotalDomination.CyclePath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TotalDomination/CyclePath.lean) · 12 public theorems · 1 definitions · 332 lines

Exact evaluation of the total domination number $\gamma_t(C_n)$ ($n \ge 3$) and $\gamma_t(P_n)$ ($n \ge 2$) on Mathlib's `SimpleGraph.cycleGraph` and `SimpleGraph.pathGraph`: $n / 2$ when $4 \mid n$, and $\lfloor n / 2 \rfloor + 1$ otherwise.

**Main declarations**

- `SimpleGraph.hasNoIsolatedVertices_cycleGraph`, `SimpleGraph.hasNoIsolatedVertices_pathGraph`: cycles and paths on at least two vertices have no isolated vertices.
- `SimpleGraph.totalDominationNumber_cycleGraph_le_pathGraph`: $\gamma_t(C_n) \le \gamma_t(P_n)$.
- `SimpleGraph.totalDominationNumber_pathGraph_le`: upper bound via explicit block construction.
- `SimpleGraph.le_totalDominationNumber_cycleGraph`: lower bound via double counting and a 1-regular handshaking parity obstruction when $n \equiv 2 \pmod 4$.
- `SimpleGraph.totalDominationNumber_cycleGraph`, `SimpleGraph.totalDominationNumber_pathGraph`: exact closed-form formulas for $\gamma_t(C_n)$ ($n \ge 3$) and $\gamma_t(P_n)$ ($n \ge 2$).
- `SimpleGraph.totalDominationNumber_cycleGraph_le`, `SimpleGraph.totalDominationNumber_cycleGraph_four_mul`, `SimpleGraph.totalDominationNumber_pathGraph_four_mul`, `SimpleGraph.totalDominationNumber_cycleGraph_four`, `SimpleGraph.totalDominationNumber_cycleGraph_five`: upper bound, $4m$-multiples, and concrete witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes gamma_t(C_n) and gamma_t(P_n) across residue classes modulo 4. (12 declarations; Henning 2008; Gravier 2002; Henning & Yeo 2007)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Henning 2008](https://doi.org/10.1016/j.disc.2007.12.044), *A survey of selected recent results on total domination in graphs*; [Gravier 2002](https://doi.org/10.1016/s0166-218x(01)00297-9), *Total domination number of grid graphs*; [Henning & Yeo 2007](https://doi.org/10.2989/16073600709486210), *A Transition from Total Domination in Graphs to Transversals in Hypergraphs*


### Total Distance $k$-Domination, $k$-Degree Sequences, and Tree Metric Bounds

`PaperLib.Combinatorics.TotalDomination.Distance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TotalDomination/Distance.lean) · 43 public theorems · 3 definitions · 706 lines

Flags: 1 formalization caveat

Reusable Layer-3 foundations for total distance $k$-domination (`SimpleGraph.IsTotalDistDominatingSet`) and the total distance $k$-domination number $\gamma_k^t(G)$ (`SimpleGraph.totalDistDomNum`), descending $k$-degree sequences (`SimpleGraph.sortedDistDegreeSeqDesc`) and prefix-sum bounds, supergraph antitonicity of eccentricity and radius, tree radius--diameter and path-$k$-neighborhood bounds, and concrete finite witnesses on canonical `Mathlib` `SimpleGraph` carriers.

**Main declarations**

- **Total distance $k$-domination**: `SimpleGraph.IsTotalDistDominatingSet`, `SimpleGraph.isTotalDistDominatingSet_def`, `SimpleGraph.isTotalDistDominatingSet_iff`, `SimpleGraph.isTotalDistDominatingSet_iff_one_le_edist`, `SimpleGraph.isTotalDistDominatingSet_one_iff`, `SimpleGraph.isTotalDistDominatingSet_zero_iff`, `SimpleGraph.isTotalDistDominatingSet_empty_iff`, `SimpleGraph.isTotalDistDominatingSet_univ_iff`, `SimpleGraph.HasNoIsolatedVertices.graphPower_of_one_le`, `SimpleGraph.IsTotalDistDominatingSet.hasNoIsolatedVertices_graphPower`, `SimpleGraph.IsTotalDistDominatingSet.mono`, `SimpleGraph.IsTotalDistDominatingSet.mono_k`, `SimpleGraph.IsTotalDistDominatingSet.of_le`, `SimpleGraph.Iso.isTotalDistDominatingSet_image_iff`, `SimpleGraph.totalDistDomNum`, `SimpleGraph.totalDistDomNum_def`, `SimpleGraph.totalDistDomNum_one`, `SimpleGraph.totalDistDomNum_zero`, `SimpleGraph.totalDistDomNum_of_isEmpty`, `SimpleGraph.exists_isTotalDistDominatingSet_card_eq_totalDistDomNum`, `SimpleGraph.totalDistDomNum_le_of_isTotalDistDominatingSet`, `SimpleGraph.totalDistDomNum_le_card`, `SimpleGraph.two_le_totalDistDomNum_of_nonempty`, `SimpleGraph.totalDistDomNum_anti_k`, `SimpleGraph.totalDistDomNum_le_of_le`, `SimpleGraph.Iso.totalDistDomNum_eq`, `SimpleGraph.totalDistDomNum_top`, `SimpleGraph.totalDistDomNum_starGraph`.
- **Descending $k$-degree sequence**: `SimpleGraph.sortedDistDegreeSeqDesc`, `SimpleGraph.sortedDistDegreeSeqDesc_def`, `SimpleGraph.sortedDistDegreeSeqDesc_eq_comp_sortDesc`, `SimpleGraph.antitone_sortedDistDegreeSeqDesc`, `SimpleGraph.sortedDistDegreeSeqDesc_zero_eq_maxDegree`, `SimpleGraph.sum_relDegree_le_sum_sortedDistDegreeSeqDesc`, `SimpleGraph.sum_relDegree_le_sum_filter_sortedDistDegreeSeqDesc`, `SimpleGraph.sum_relDegree_le_sum_fin_sortedDistDegreeSeqDesc`.
- **Metric antitonicity & tree bounds**: `SimpleGraph.eccent_anti`, `SimpleGraph.radius_anti`, `SimpleGraph.Connected.radius_toNat_anti`, `SimpleGraph.IsTree.two_mul_radius_toNat_le_diam_add_one`, `SimpleGraph.IsTree.card_distDom_support_le_two_mul`.
- **Concrete witnesses**: `SimpleGraph.isTotalDistDominatingSet_two_pathGraph_four`, `SimpleGraph.not_isTotalDistDominatingSet_two_pathGraph_four_empty`, `SimpleGraph.totalDistDomNum_pathGraph_four_two`, `SimpleGraph.sortedDistDegreeSeqDesc_pathGraph_four_two_zero`, `SimpleGraph.totalDistDomNum_starGraph_fin_four_two`.

**Literature-linked results**

- *theorem, close match* — Proves prefix-sum degree bounds, supergraph antitonicity, and upper bounds on total distance k-domination. (43 declarations; Hansberg, Meierling & Volkmann 2007; Henning 2008; Henning & Kazemi 2010)

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Hansberg, Meierling & Volkmann 2007](https://doi.org/10.37236/953), *Distance Domination and Distance Irredundance in Graphs*; [Henning 2008](https://doi.org/10.1016/j.disc.2007.12.044), *A survey of selected recent results on total domination in graphs*; [Henning & Kazemi 2010](https://doi.org/10.1016/j.dam.2010.01.009), *k-tuple total domination in graphs*


### Maker–Breaker Domination and Total Domination Games

`PaperLib.Combinatorics.TotalDomination.MakerBreaker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TotalDomination/MakerBreaker.lean) · 64 public theorems · 9 definitions · 861 lines

Theory of pairing total dominating sets (`SimpleGraph.IsPairingTotalDominatingSet`) and the Maker–Breaker domination (MBD) and Maker–Breaker total domination (MBTD) games played on finite simple graphs `G : SimpleGraph V`, defining the Dominator-start and Staller-start move numbers $\gamma_{\mathrm{MB}}(G)$, $\gamma_{\mathrm{MB}}'(G)$, $\gamma_{\mathrm{MBT}}(G)$, $\gamma_{\mathrm{MBT}}'(G)$, and the game outcome $o(G) \in \{\mathcal{D}, \mathcal{S}, \mathcal{N}\}$.

**Main declarations**

- **Pairing total dominating sets**: `SimpleGraph.IsPairingTotalDominatingSet`, `SimpleGraph.isPairingTotalDominatingSet_iff`, `SimpleGraph.IsPairingTotalDominatingSet.two_mul_le_card`, `SimpleGraph.IsPairingTotalDominatingSet.totalDominationNumber_le`, `SimpleGraph.Iso.isPairingTotalDominatingSet_iff`, `SimpleGraph.isPairingTotalDominatingSet_cycleGraph_four`.
- **Winning families & total domination characterizations**: `SimpleGraph.dominatingFinsetFamily`, `SimpleGraph.totalDominatingFinsetFamily`, `SimpleGraph.mem_dominatingFinsetFamily`, `SimpleGraph.mem_totalDominatingFinsetFamily`, `SimpleGraph.isUpperSet_dominatingFinsetFamily`, `SimpleGraph.isUpperSet_totalDominatingFinsetFamily`, `SimpleGraph.le_totalDominationNumber_iff`.
- **MBD and MBTD invariants & outcome**: `SimpleGraph.mbdNumber`, `SimpleGraph.mbdSecondNumber`, `SimpleGraph.mbtdNumber`, `SimpleGraph.mbtdSecondNumber`, `SimpleGraph.GameOutcome`, `SimpleGraph.mbtdOutcome`, along with `_def`, `_le_iff`, `_eq_coe_iff`, `_eq_top_iff`, `_lt_top_iff`, `coe_le_*_iff`, and `mbtdOutcome_eq_*_iff` characterizations.
- **Fundamental inequalities, board bounds & pairing criteria**: `SimpleGraph.dominationNumber_le_mbdNumber`, `SimpleGraph.dominationNumber_le_mbdSecondNumber`, `SimpleGraph.totalDominationNumber_le_mbtdNumber`, `SimpleGraph.totalDominationNumber_le_mbtdSecondNumber`, `SimpleGraph.mbdNumber_le_mbtdNumber`, `SimpleGraph.mbdSecondNumber_le_mbtdSecondNumber`, `SimpleGraph.mbdNumber_le_mbdSecondNumber`, `SimpleGraph.mbtdNumber_le_mbtdSecondNumber`, `SimpleGraph.max_totalDominationNumber_mbdNumber_le_mbtdNumber`, `SimpleGraph.mbtdNumber_le_ceil_half`, `SimpleGraph.mbtdSecondNumber_le_floor_half`, `SimpleGraph.IsPairingTotalDominatingSet.mbtdSecondNumber_le`, `SimpleGraph.IsPairingTotalDominatingSet.mbtdNumber_le`, `SimpleGraph.mbtdNumber_eq_two_of_mbdNumber_eq_one`, `SimpleGraph.mbtdSecondNumber_eq_two_of_mbdSecondNumber_eq_one`.
- **Isomorphism invariance & witnesses**: `SimpleGraph.Iso.mbdNumber_eq`, `SimpleGraph.Iso.mbdSecondNumber_eq`, `SimpleGraph.Iso.mbtdNumber_eq`, `SimpleGraph.Iso.mbtdSecondNumber_eq`, `SimpleGraph.Iso.mbtdOutcome_eq`, `SimpleGraph.mbdNumber_cycleGraph_four`, `SimpleGraph.mbdSecondNumber_cycleGraph_four`, `SimpleGraph.mbtdNumber_cycleGraph_four`, `SimpleGraph.mbtdSecondNumber_cycleGraph_four`, `SimpleGraph.mbtdOutcome_cycleGraph_four`, `SimpleGraph.mbtdNumber_top_fin_three`, `SimpleGraph.mbtdSecondNumber_top_fin_three`, `SimpleGraph.mbtdOutcome_top_fin_three`, `SimpleGraph.mbtdOutcome_top_fin_two`.

**Literature-linked results**

- *theorem, close match* — Proves pairing-set winning strategies, move-number monotonicity, and D/S/N outcome classifications for MBD and MBTD games. (64 declarations; Henning 2008; Henning, Kang, Shan & Yeo 2007; Henning & Marcon 2014; Thomassé & Yeo 2007)

**Sources**: [Lovász 1993](https://doi.org/10.1016/c2009-0-09109-0), *Combinatorial Problems and Exercises*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Henning 2008](https://doi.org/10.1016/j.disc.2007.12.044), *A survey of selected recent results on total domination in graphs*; [Henning, Kang, Shan & Yeo 2007](https://doi.org/10.1016/j.disc.2006.10.024), *On matching and total domination in graphs*; [Henning & Marcon 2014](https://doi.org/10.1016/j.disc.2014.01.021), *On matching and semitotal domination in graphs*; [Thomassé & Yeo 2007](https://doi.org/10.1007/s00493-007-2020-3), *Total domination of graphs and small transversals of hypergraphs*


### Rall's Theorem for Total Domination and Open Packing in Forests and Trees

`PaperLib.Combinatorics.TotalDomination.OpenPacking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TotalDomination/OpenPacking.lean) · 7 public theorems · 0 definitions · 396 lines

Formalization of Rall's theorem (2005) on equality between the total domination number $\gamma_t(T)$ and the open packing number $\rho_o(T)$ for every finite tree $T$ with $|V| \ge 2$, together with its full isolate-free acyclic (forest) generalization under standard Lean axioms.

**Main declarations**

- `SimpleGraph.exists_openPacking_hitting_card_eq_of_isAcyclic`: bipartite acyclic packing–hitting duality lemma for an acyclic graph `B` and bipartition class `A` with no isolated vertices in `A`.
- `SimpleGraph.IsAcyclic.totalDominationNumber_eq_openPackingNumber`: $\gamma_t(G) = \rho_o(G)$ for every finite acyclic graph `G` with no isolated vertices.
- `SimpleGraph.IsTree.totalDominationNumber_eq_openPackingNumber`: Rall's theorem $\gamma_t(T) = \rho_o(T)$ for every finite tree `T` with $|V| \ge 2$.
- `SimpleGraph.openPackingNumber_pathGraph`, `SimpleGraph.openPackingNumber_starGraph`: exact open packing numbers for finite paths ($n \ge 2$) and nontrivial stars.
- `SimpleGraph.totalDominationNumber_eq_openPackingNumber_pathGraph_four`, `SimpleGraph.totalDominationNumber_eq_openPackingNumber_starGraph_fin_four`, `SimpleGraph.openPackingNumber_lt_totalDominationNumber_cycleGraph_three`: concrete positive and non-acyclic separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Rall's duality equality between total domination and open packing on finite isolate-free trees and forests. (7 declarations; Rall 2005; Gao, Zhu, Shao et al. 2018; Henning 2008)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Rall 2005](https://doi.org/10.7151/dmgt.1257), *Total Domination in Categorical Products of Graphs*; [Gao, Zhu, Shao et al. 2018](https://doi.org/10.1007/s10910-018-0877-6), *Total domination and open packing in some chemical graphs*; [Henning 2008](https://doi.org/10.1016/j.disc.2007.12.044), *A survey of selected recent results on total domination in graphs*


### Total Perfect Codes and Efficient Open Dominating Sets in Simple Graphs

`PaperLib.Combinatorics.TotalDomination.PerfectCode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TotalDomination/PerfectCode.lean) · 34 public theorems · 2 definitions · 440 lines

Reusable foundations for total perfect codes (also called efficient open dominating sets) on canonical Mathlib `SimpleGraph` carriers: open-neighborhood partition characterizations, total domination and isomorphism covariance on arbitrary (possibly infinite) graphs, extreme-graph characterizations on `⊥` and `⊤`, finite parity via the induced $1$-regular handshaking argument, minimum total-domination optimality $\gamma_t(G) = |C|$, the regular open-sphere-packing identity $|C| k = |V|$, and concrete positive and negative cycle and complete-graph benchmarks.

**Main declarations**

- **Definition and projections**: `SimpleGraph.IsTotalPerfectCode`, `SimpleGraph.isTotalPerfectCode_def`, `SimpleGraph.isTotalPerfectCode_iff`, `SimpleGraph.IsTotalPerfectCode.existsUnique_adj`, `SimpleGraph.IsTotalPerfectCode.isTotalDominatingSet`, `SimpleGraph.IsTotalPerfectCode.hasNoIsolatedVertices`.
- **Open-neighborhood characterizations and invariance**: `SimpleGraph.isTotalPerfectCode_iff_existsUnique_neighborSet`, `SimpleGraph.IsTotalPerfectCode.existsUnique_neighborSet`, `SimpleGraph.isTotalPerfectCode_iff_pairwiseDisjoint_neighborSet`, `SimpleGraph.IsTotalPerfectCode.pairwiseDisjoint_neighborSet`, `SimpleGraph.IsTotalPerfectCode.iUnion_neighborSet`, `SimpleGraph.IsTotalPerfectCode.setNeighborSet_eq_univ`, `SimpleGraph.IsTotalPerfectCode.sigmaNeighborSetEquiv`, `SimpleGraph.IsTotalPerfectCode.sigmaNeighborSetEquiv_apply`, `SimpleGraph.Iso.isTotalPerfectCode_image_iff`, `SimpleGraph.Iso.isTotalPerfectCode_preimage_iff`, `SimpleGraph.isTotalPerfectCode_empty_iff`, `SimpleGraph.not_isTotalPerfectCode_bot`, `SimpleGraph.isTotalPerfectCode_bot_iff`, `SimpleGraph.isTotalPerfectCode_top_pair`, `SimpleGraph.isTotalPerfectCode_top_univ`, `SimpleGraph.isTotalPerfectCode_top_iff`, `SimpleGraph.isTotalPerfectCode_top_iff_card`.
- **Finite structural bounds and regularity**: `SimpleGraph.IsTotalPerfectCode.even_natCard`, `SimpleGraph.IsTotalPerfectCode.even_card`, `SimpleGraph.IsTotalPerfectCode.natCard_le_of_isTotalDominatingSet`, `SimpleGraph.IsTotalPerfectCode.totalDominationNumber_eq`, `SimpleGraph.IsTotalPerfectCode.card_eq_totalDominationNumber`, `SimpleGraph.IsTotalPerfectCode.natCard_mul_eq_of_isRegularOfDegree`, `SimpleGraph.IsTotalPerfectCode.natCard_mul_eq_card_of_isRegularOfDegree`.
- **Cycle and complete-graph benchmarks**: `SimpleGraph.isTotalPerfectCode_cycleGraph_four_pair`, `SimpleGraph.not_isTotalPerfectCode_cycleGraph_of_not_four_dvd`, `SimpleGraph.not_isTotalPerfectCode_cycleGraph_three`, `SimpleGraph.not_isTotalPerfectCode_cycleGraph_six`, `SimpleGraph.not_isTotalPerfectCode_top_odd`, `SimpleGraph.not_isTotalPerfectCode_top_fin_three`.

**Literature-linked results**

- *theorem, close match* — Establishes neighborhood-partition criteria, isomorphism covariance, regular degree divisibility, and concrete witnesses. (34 declarations; Dejter & Serra 2003; Deng, Sun, Liu & Wang 2017; Henning & Kazemi 2010)

**Sources**: [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Dejter & Serra 2003](https://doi.org/10.1016/s0166-218x(02)00573-5), *Efficient dominating sets in Cayley graphs*; [Henning 2008](https://doi.org/10.1016/j.disc.2007.12.044), *A survey of selected recent results on total domination in graphs*; [Deng, Sun, Liu & Wang 2017](https://doi.org/10.1016/j.disc.2017.02.014), *Efficient dominating sets in circulant graphs*; [Henning & Kazemi 2010](https://doi.org/10.1016/j.dam.2010.01.009), *k-tuple total domination in graphs*


### Well-Totally Dominated Graphs and Upper Total Domination

`PaperLib.Combinatorics.TotalDomination.WellTotallyDominated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TotalDomination/WellTotallyDominated.lean) · 30 public theorems · 3 definitions · 722 lines

Flags: 1 formalization caveat

Reusable foundations for inclusion-minimal total dominating sets (`SimpleGraph.IsMinimalTotalDominatingSet`), the upper total domination number $\Gamma_t(G)$ (`SimpleGraph.upperTotalDominationNumber`), and well-totally dominated (WTD) graphs (`SimpleGraph.IsWellTotallyDominated`) on canonical Mathlib `SimpleGraph` carriers.

**Main declarations**

- **Minimal total dominating sets**: `SimpleGraph.IsMinimalTotalDominatingSet`, `SimpleGraph.isMinimalTotalDominatingSet_def`, `SimpleGraph.isMinimalTotalDominatingSet_iff_not_sdiff`, `SimpleGraph.isMinimalTotalDominatingSet_iff_minimal`, `SimpleGraph.IsTotalDominatingSet.exists_isMinimalTotalDominatingSet_subset`, `SimpleGraph.HasNoIsolatedVertices.exists_isMinimalTotalDominatingSet`, `SimpleGraph.Iso.isMinimalTotalDominatingSet_image_iff`, `SimpleGraph.isMinimalTotalDominatingSet_sum_iff`, `SimpleGraph.isMinimalTotalDominatingSet_sigmaGraph_iff`.
- **Upper total domination number**: `SimpleGraph.upperTotalDominationNumber`, `SimpleGraph.upperTotalDominationNumber_def`, `SimpleGraph.exists_isMinimalTotalDominatingSet_card_eq_upperTotalDominationNumber`, `SimpleGraph.card_le_upperTotalDominationNumber`, `SimpleGraph.totalDominationNumber_le_upperTotalDominationNumber`, `SimpleGraph.upperTotalDominationNumber_le_card`, `SimpleGraph.Iso.upperTotalDominationNumber_eq`.
- **Well-totally dominated graphs**: `SimpleGraph.IsWellTotallyDominated`, `SimpleGraph.isWellTotallyDominated_def`, `SimpleGraph.isWellTotallyDominated_iff_ncard`, `SimpleGraph.isWellTotallyDominated_iff_finset`, `SimpleGraph.isWellTotallyDominated_iff_totalDominationNumber_eq_upperTotalDominationNumber`, `SimpleGraph.Iso.isWellTotallyDominated_iff`, `SimpleGraph.isWellTotallyDominated_of_not_hasNoIsolatedVertices`, `SimpleGraph.HasNoIsolatedVertices.isWellTotallyDominated_sum_iff`, `SimpleGraph.isWellTotallyDominated_sigmaGraph_iff_of_hasNoIsolatedVertices`, `SimpleGraph.isWellTotallyDominated_top`, `SimpleGraph.isWellTotallyDominated_starGraph`, `SimpleGraph.isWellTotallyDominated_pathGraph_four`, `SimpleGraph.not_isWellTotallyDominated_pathGraph_five`.

**Literature-linked results**

- *theorem, close match* — Proves bounds between lower and upper total domination numbers and structural properties of well-totally dominated graphs. (30 declarations; Henning 2008; Klostermeyer & Mynhardt 2008; Henning 2004; Qiao, Kang, Cardei & Du 2003)

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Henning 2008](https://doi.org/10.1016/j.disc.2007.12.044), *A survey of selected recent results on total domination in graphs*; [Favaron & Henning 2004](https://doi.org/10.1007/s00373-004-0577-9), *Paired-Domination in Claw-Free Cubic Graphs*; [Qiao, Kang, Cardei & Du 2003](https://doi.org/10.1023/a:1021338214295), *Paired-domination of Trees*; [Klostermeyer & Mynhardt 2008](https://doi.org/10.7151/dmgt.1405), *Secure domination and secure total domination in graphs*; [Henning 2004](https://doi.org/10.1016/j.disc.2004.09.005), *Restricted total domination in graphs*


