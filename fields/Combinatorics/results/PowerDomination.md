# Power Domination

Area `PaperLib.Combinatorics.PowerDomination` of DeepMind's PaperLib: 11 modules, 467 public theorems, 70 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 89 | Graph Power Domination, Forcing Chains, and Isolating-Stem Subgraph Transfer |
| `CompleteMaryTree` | 77 | Complete $m$-ary Trees, Extended Complete $m$-ary Trees, and Subtree Decompositions |
| `Extremal` | 2 | Extremal Power Domination: The Zhao–Kang–Chang Theorem |
| `ExtremalBase` | 20 | Extremal Power Domination: Zhao–Kang–Chang Graphs and Cut Lifting |
| `ExtremalCut` | 3 | Extremal Power Domination: Single-Vertex Cut Reduction and Component Gluing |
| `Forts` | 83 | Power-Domination Forts, Twin Characterizations, and the Smith–Hicks Theorem |
| `MaxObservance` | 15 | Maximum Power-Domination Observance and Finite Bridges |
| `MinimalSets` | 37 | Minimal Power Dominating Sets, Upper Power Domination Number, and Decompositions |
| `PsdZeroForcing` | 72 | Positive Semidefinite Zero Forcing |
| `Reversal` | 51 | Minimal Zero Forcing, Polynomials, Forcing Reversals, and Neighbor Trading |
| `SpiderCover` | 18 | Low-Degree Propagation, Complete Bipartite Power Domination, and Spider Covers |

### Graph Power Domination, Forcing Chains, and Isolating-Stem Subgraph Transfer

`PaperLib.Combinatorics.PowerDomination.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PowerDomination/Basic.lean) · 89 public theorems · 12 definitions · 932 lines

Flags: 1 formalization caveat

Reusable foundations for graph power domination on canonical Mathlib `SimpleGraph` carriers, building directly on `SimpleGraph.setClosedNeighborSet` and the zero forcing process (`SimpleGraph.ZeroForces`, `SimpleGraph.zeroForcingStep`, `SimpleGraph.zeroForcingClosure`).

**Main declarations**

- **Power domination process & sets**: `SimpleGraph.powerDomStep`, `SimpleGraph.powerDomClosure`, `SimpleGraph.IsPowerDominatingSet`, `SimpleGraph.powerDomClosure_eq_iUnion`, `SimpleGraph.powerDomStep_mono`, `SimpleGraph.powerDomClosure_mono`, `SimpleGraph.IsPowerDominatingSet.mono`, `SimpleGraph.isPowerDominatingSet_empty_iff`, `SimpleGraph.IsDominatingSet.isPowerDominatingSet`, `SimpleGraph.IsZeroForcingSet.isPowerDominatingSet`, `SimpleGraph.powerDomStep_iterate_natCard_eq_powerDomClosure`, `SimpleGraph.zeroForcingStep_powerDomClosure`, and the stalled-set bound `SimpleGraph.powerDomClosure_subset_of_zeroForcingStep_eq`.
- **Power-forcing relations, chains, number, and counts**: `SimpleGraph.PowerForces`, `SimpleGraph.IsPowerForcingChain`, `SimpleGraph.powerDomNumber`, `SimpleGraph.exists_isPowerDominatingSet_ncard_eq`, `SimpleGraph.powerDomNumber_le_dominationNumber`, `SimpleGraph.powerDomNumber_le_zeroForcingNumber`, `SimpleGraph.one_le_powerDomNumber`, `SimpleGraph.powerDominatingFinsets`, `SimpleGraph.powerDominatingSetsOfCard`, `SimpleGraph.powerDomCount`.
- **Isomorphism invariance**: `SimpleGraph.Iso.powerDomStep`, `SimpleGraph.Iso.powerDomClosure`, `SimpleGraph.Iso.isPowerDominatingSet_image_iff`, `SimpleGraph.Iso.powerForces_iff`, `SimpleGraph.Iso.isPowerForcingChain_map_iff`, `SimpleGraph.Iso.powerDomNumber_eq`, `SimpleGraph.Iso.powerDomCount_eq`.
- **Isolating-stem subgraph transfer**: `SimpleGraph.preimage_powerDomStep_subset_insert`, `SimpleGraph.preimage_powerDomClosure_subset_insert`, `SimpleGraph.IsPowerDominatingSet.preimage_insert`, `SimpleGraph.exists_adj_mem_powerDomStep_of_notMem`, `SimpleGraph.mem_powerDomStep_of_adj_of_mem`, `SimpleGraph.image_powerDomStep_subset_of_isolatingStem`, `SimpleGraph.image_powerDomClosure_subset_of_isolatingStem`, `SimpleGraph.image_powerDomClosure_insert_subset_of_isolatingStem`.
- **Concrete witnesses**: `SimpleGraph.isPowerDominatingSet_pathGraph_three_singleton_zero`, `SimpleGraph.not_isDominatingSet_pathGraph_three_singleton_zero`, `SimpleGraph.not_isPowerDominatingSet_pathGraph_three_empty`, `SimpleGraph.powerForces_pathGraph_five_one_two`, `SimpleGraph.powerForces_pathGraph_five_three_two`, `SimpleGraph.isPowerForcingChain_pathGraph_four`, `SimpleGraph.powerDomNumber_pathGraph_three`, `SimpleGraph.powerDomCount_pathGraph_three_one`.

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Haynes, Hedetniemi, Hedetniemi & Henning 2002](https://doi.org/10.1137/s0895480100375831), *Domination in Graphs Applied to Electric Power Networks*; [Zhao, Kang & Chang 2006](https://doi.org/10.1016/j.disc.2006.03.037), *Power domination in graphs*


### Complete $m$-ary Trees, Extended Complete $m$-ary Trees, and Subtree Decompositions

`PaperLib.Combinatorics.PowerDomination.CompleteMaryTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PowerDomination/CompleteMaryTree.lean) · 77 public theorems · 17 definitions · 1,165 lines

Reusable combinatorics for canonical complete $m$-ary trees $T_{m,h}$ of uniform height $h$, their stem-extended trees $T^+_{m,h}$ obtained by attaching a degree-$1$ stem leaf $r'$ to the root $r$, isolating subtree graph embeddings $G_i$, and bijective subset decompositions for inductive counting.

**Main declarations**

- **Canonical complete $m$-ary tree $T_{m,h}$**: `SimpleGraph.CompleteMaryVert`, `SimpleGraph.instDecidableEqCompleteMaryVert`, `SimpleGraph.instFintypeCompleteMaryVert`, `SimpleGraph.completeMaryRoot`, `SimpleGraph.completeMaryChild`, `SimpleGraph.instInhabitedCompleteMaryVert`, `SimpleGraph.completeMaryZeroEquiv`, `SimpleGraph.completeMarySuccEquiv`, `SimpleGraph.card_completeMaryVert_zero`, `SimpleGraph.card_completeMaryVert_succ`, `SimpleGraph.card_completeMaryVert_eq_sum`, `SimpleGraph.mul_card_completeMaryVert`, `SimpleGraph.card_completeMaryVert_two`, `SimpleGraph.completeMaryAdj`, `SimpleGraph.completeMaryTree`, `SimpleGraph.instDecidableRelCompleteMaryTreeAdj`, `SimpleGraph.completeMaryTree_adj_root_child`, `SimpleGraph.completeMaryTree_adj_child_root`, `SimpleGraph.completeMaryTree_adj_child_child`, `SimpleGraph.completeMaryTree_adj_succ`, `SimpleGraph.completeMaryDepth`, `SimpleGraph.isTree_completeMaryTree`, `SimpleGraph.vertexLength_completeMaryRoot`, `SimpleGraph.neighborSet_completeMaryRoot_zero`, `SimpleGraph.neighborSet_completeMaryRoot_succ`, `SimpleGraph.isBalancedTree_completeMaryTree`, `SimpleGraph.nonempty_iso_balancedTree_completeMaryTree`.
- **Extended complete $m$-ary tree $T^+_{m,h}$**: `SimpleGraph.extCompleteMaryTree`, `SimpleGraph.instDecidableRelExtCompleteMaryTreeAdj`, `SimpleGraph.isTree_extCompleteMaryTree`, `SimpleGraph.extCompleteMaryTree_stem_unique_adj`, `SimpleGraph.extCompleteMaryTree_adj_none_some`, `SimpleGraph.extCompleteMaryTree_adj_some_none`, `SimpleGraph.extCompleteMaryTree_adj_some_some`, `SimpleGraph.neighborSet_extCompleteMaryTree_none`, `SimpleGraph.neighborSet_extCompleteMaryTree_root`, `SimpleGraph.degree_extCompleteMaryTree_none`.
- **Subtree embeddings $G_i$**: `SimpleGraph.extMarySubtreeMap`, `SimpleGraph.extMarySubtreeEmbed`, `SimpleGraph.marySubtreeEmbed`, `SimpleGraph.extMarySubtreeEmbed_isolated_stem`, `SimpleGraph.marySubtreeEmbed_isolated_stem`, `SimpleGraph.extCompleteMaryTree_stem_adj_unique`, `SimpleGraph.extMarySubtreeEmbed_inj_on_some`, `SimpleGraph.marySubtreeEmbed_inj_on_some`.
- **Subset decompositions and witnesses**: `SimpleGraph.finsetCompleteMarySuccEquiv`, `SimpleGraph.card_finsetCompleteMarySuccEquiv`, `SimpleGraph.finsetOptionSomeEquiv`, `SimpleGraph.card_finsetOptionSomeEquiv`, `SimpleGraph.finsetExtCompleteMaryNoStemSuccEquiv`, `SimpleGraph.card_finsetExtCompleteMaryNoStemSuccEquiv`, and concrete witnesses on `completeMaryTree 2 2` and `extCompleteMaryTree 2 1`.

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Haynes, Hedetniemi, Hedetniemi & Henning 2002](https://doi.org/10.1137/s0895480100375831), *Domination in Graphs Applied to Electric Power Networks*; [Dorfling & Henning 2005](https://doi.org/10.1016/j.dam.2005.08.006), *A note on power domination in grid graphs*


### Extremal Power Domination: The Zhao–Kang–Chang Theorem

`PaperLib.Combinatorics.PowerDomination.Extremal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PowerDomination/Extremal.lean) · 2 public theorems · 2 definitions · 1,040 lines

This module proves the sharp upper bound `3 * γ_P(G) ≤ |V(G)|` and the complete characterization of equality for finite connected simple graphs of order at least `3`, due to Zhao, Kang, and Chang (2006): equality holds if and only if `G` belongs to the Zhao–Kang–Chang family (`SimpleGraph.IsZKCGraph`) or is isomorphic to `K_{3,3}`.

**Main declarations**

- `SimpleGraph.three_mul_powerDomNumber_le_natCard`: for any finite connected graph `G` with `3 ≤ Nat.card V`, `3 * G.powerDomNumber ≤ Nat.card V`.
- `SimpleGraph.three_mul_powerDomNumber_eq_natCard_iff`: for any finite connected graph `G` with `3 ≤ Nat.card V`, `3 * G.powerDomNumber = Nat.card V` if and only if `G.IsZKCGraph` or `Nonempty (G ≃g completeBipartiteGraph (Fin 3) (Fin 3))`.

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Zhao, Kang & Chang 2006](https://doi.org/10.1016/j.disc.2006.03.037), *Power domination in graphs*; [Haynes, Hedetniemi, Hedetniemi & Henning 2002](https://doi.org/10.1137/s0895480100375831), *Domination in Graphs Applied to Electric Power Networks*


### Extremal Power Domination: Zhao–Kang–Chang Graphs and Cut Lifting

`PaperLib.Combinatorics.PowerDomination.ExtremalBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PowerDomination/ExtremalBase.lean) · 20 public theorems · 2 definitions · 1,393 lines

This module introduces the extremal graph family of Zhao, Kang, and Chang (2006) for power domination, establishes its exact power domination number, and proves reusable zero-forcing and cut-decomposition lifting lemmas used in the proof of the sharp upper bound `3 * γ_P(G) ≤ |V(G)|`.

**Main declarations**

- `SimpleGraph.zkcGraph`: given a base graph `H` on `W` and a predicate `tri : W → Prop`, the graph on `W × Fin 3` attaching either a pendant cherry (`¬ tri w`) or a pendant triangle (`tri w`) at each base vertex `(w, 0)`.
- `SimpleGraph.zkcGraph_connected`: connectedness of `zkcGraph H tri` when `H` is connected.
- `SimpleGraph.powerDomNumber_zkcGraph`: `γ_P(zkcGraph H tri) = |W|` for finite `W`.
- `SimpleGraph.IsZKCGraph`: predicate that `G` is isomorphic to `zkcGraph (G.induce U) tri` for some connected induced subgraph `G.induce U`.
- `SimpleGraph.zeroForcingClosure_subset_of_zeroForcingStep_eq`, `SimpleGraph.mem_of_zeroForcingStep_eq`, `SimpleGraph.zeroForcingClosure_induce_subset`, `SimpleGraph.isZeroForcingSet_of_compl_subsingleton`,
- `SimpleGraph.isPowerDominatingSet_union_of_cut`, `SimpleGraph.mul_powerDomNumber_le_of_cut`, `SimpleGraph.three_mul_powerDomNumber_le_of_cut`, `SimpleGraph.exists_small_large_components`: cut-lifting and component decomposition lemmas.
- `SimpleGraph.three_mul_powerDomNumber_eq_natCard_of_isZKCGraph`, `SimpleGraph.three_mul_powerDomNumber_eq_natCard_of_iso_completeBipartiteGraph_three`, `SimpleGraph.three_mul_powerDomNumber_of_natCard_le_six`: extremal equality for the Zhao–Kang–Chang family and `K_{3,3}`, and the base case `3 ≤ |V(G)| ≤ 6`.

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Zhao, Kang & Chang 2006](https://doi.org/10.1016/j.disc.2006.03.037), *Power domination in graphs*; [Haynes, Hedetniemi, Hedetniemi & Henning 2002](https://doi.org/10.1137/s0895480100375831), *Domination in Graphs Applied to Electric Power Networks*


### Extremal Power Domination: Single-Vertex Cut Reduction and Component Gluing

`PaperLib.Combinatorics.PowerDomination.ExtremalCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PowerDomination/ExtremalCut.lean) · 3 public theorems · 0 definitions · 1,456 lines

This module proves the single-vertex cut reduction and Zhao–Kang–Chang component-gluing step for extremal power domination: if removing a vertex `v` from a finite connected graph `G` of order `n ≥ 7` leaves small components (of size at most `2`) whose union with `{v}` has cardinality at least `3`, and every large component satisfies the Zhao–Kang–Chang bound and equality classification, then `3 * γ_P(G) ≤ n`, with equality forcing `G` to be a Zhao–Kang–Chang graph.

**Main declarations**

- `SimpleGraph.exists_isDominatingSet_of_isZKCGraph_or_k33`: every finite Zhao–Kang–Chang graph or graph isomorphic to `K_{3,3}` admits a dominating set of cardinality `|V| / 3`.
- `SimpleGraph.exists_isPowerDominatingSet_mem_of_isZKCGraph_or_k33`: for every prescribed vertex `u₀`, every finite Zhao–Kang–Chang graph or graph isomorphic to `K_{3,3}` admits a power dominating set containing `u₀` of cardinality `|V| / 3`.
- `SimpleGraph.three_mul_powerDomNumber_of_single_vertex_cut`: inductive single-vertex cut bound and extremal gluing step for `3 * γ_P(G) ≤ |V(G)|`.

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Zhao, Kang & Chang 2006](https://doi.org/10.1016/j.disc.2006.03.037), *Power domination in graphs*; [Haynes, Hedetniemi, Hedetniemi & Henning 2002](https://doi.org/10.1137/s0895480100375831), *Domination in Graphs Applied to Electric Power Networks*


### Power-Domination Forts, Twin Characterizations, and the Smith–Hicks Theorem

`PaperLib.Combinatorics.PowerDomination.Forts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PowerDomination/Forts.lean) · 83 public theorems · 7 definitions · 748 lines

Flags: 1 formalization caveat · states conjecture(s)

Foundational simple-graph theory for forts, fort entrances and closures, minimal forts, the Smith–Hicks fort-cover characterization of power dominating sets, the minimum fort number $\underline{f}(G)$, twin characterizations of $\underline{f}(G) \ge 2$ and $\underline{f}(G) \ge 3$, the marginal-observance lower bound at $\gamma_P(G)$, the open marginal-observance conjecture for $\underline{f}(G) \ge 4$, and concrete graph-family evaluations.

**Main declarations**

- **Forts, entrances, closures & minimum fort number**: `SimpleGraph.IsFort`, `SimpleGraph.isFort_iff_ncard_ne_one`, `SimpleGraph.fortEntrance`, `SimpleGraph.fortClosure`, `SimpleGraph.IsMinimalFort`, `SimpleGraph.minFortNumber`, and `SimpleGraph.Iso` invariance.
- **Smith–Hicks fort cover & marginal observability**: `SimpleGraph.IsFort.compl_powerDomClosure`, `SimpleGraph.IsPowerDominatingSet.inter_fortClosure_nonempty`, `SimpleGraph.isPowerDominatingSet_iff_forall_isFort_inter_fortClosure`, `SimpleGraph.isPowerDominatingSet_iff_forall_isMinimalFort_inter_fortClosure`, `SimpleGraph.minFortNumber_le_marginalObs_powerDomNumber`.
- **Twins & minimum fort number ≥ 3**: `SimpleGraph.AreTwinVertices`, `SimpleGraph.minFortNumber_eq_one_iff_exists_isIsolated`, `SimpleGraph.two_le_minFortNumber_iff_forall_not_isIsolated`, `SimpleGraph.isFort_pair_iff_areTwinVertices`, `SimpleGraph.three_le_minFortNumber_iff`, `SimpleGraph.exists_areTwinVertices_of_minFortNumber_eq_two`.
- **Open conjecture & witnesses**: `SimpleGraph.LargeMinFortMarginalObsConjecture` (plus universe-polymorphic equivalences) and witnesses on `pathGraph 2`, `starGraph`, `cycleGraph 5`.

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Haynes, Hedetniemi, Hedetniemi & Henning 2002](https://doi.org/10.1137/s0895480100375831), *Domination in Graphs Applied to Electric Power Networks*; [Fast & Hicks 2018](https://doi.org/10.1016/j.dam.2018.05.002), *Effects of vertex degrees on the zero-forcing number and propagation time of a graph*; [Zhao, Kang & Chang 2006](https://doi.org/10.1016/j.disc.2006.03.037), *Power domination in graphs*


### Maximum Power-Domination Observance and Finite Bridges

`PaperLib.Combinatorics.PowerDomination.MaxObservance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PowerDomination/MaxObservance.lean) · 15 public theorems · 1 definitions · 272 lines

Flags: 1 formalization caveat

Reusable extensions of `PaperLib.Combinatorics.PowerDomination.Basic` providing finite power-domination decidability, stalled closed-neighborhood characterization, finset attainment of $\gamma_P(G)$, and maximum observability $\mathrm{maxobs}(G; k)$ under fixed-size sensor budgets.

**Main declarations**

- **Finite & stalled-closure bridges**: `SimpleGraph.powerDomClosure_of_zeroForcingStep_eq`, `SimpleGraph.isPowerDominatingSet_coe_iff_iterate`, `SimpleGraph.PowerDomination.instDecidableIsPowerDominatingSetCoe`, `SimpleGraph.exists_isPowerDominatingSet_finset_card_eq`, `SimpleGraph.powerDomNumber_le_card_of_isPowerDominatingSet`.
- **Maximum observance**: `SimpleGraph.powerDomMaxObs`, `SimpleGraph.powerDomMaxObs_def`, `SimpleGraph.powerDomMaxObs_zero`, `SimpleGraph.powerDomMaxObs_le_natCard`, `SimpleGraph.ncard_powerDomClosure_le_powerDomMaxObs`, `SimpleGraph.exists_finset_card_eq_powerDomMaxObs`, `SimpleGraph.powerDomMaxObs_mono`, `SimpleGraph.powerDomMaxObs_eq_natCard_of_powerDomNumber_le`, `SimpleGraph.powerDomMaxObs_lt_natCard_of_lt_powerDomNumber`, `SimpleGraph.powerDomMaxObs_lt_succ`, `SimpleGraph.powerDomMaxObs_strictMono`, `SimpleGraph.Iso.powerDomMaxObs_eq`.

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Haynes, Hedetniemi, Hedetniemi & Henning 2002](https://doi.org/10.1137/s0895480100375831), *Domination in Graphs Applied to Electric Power Networks*; [Fast & Hicks 2018](https://doi.org/10.1016/j.dam.2018.05.002), *Effects of vertex degrees on the zero-forcing number and propagation time of a graph*


### Minimal Power Dominating Sets, Upper Power Domination Number, and Decompositions

`PaperLib.Combinatorics.PowerDomination.MinimalSets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PowerDomination/MinimalSets.lean) · 37 public theorems · 3 definitions · 536 lines

Flags: 1 formalization caveat

Reusable extensions of graph power domination (`PaperLib.Combinatorics.PowerDomination.Basic`) on canonical Mathlib `SimpleGraph` carriers: complement-singleton criteria, disjoint-union and connected-component decompositions for domination and power domination, inclusion-minimal and minimum power dominating sets, the upper power domination number $\overline{\gamma_P}(G)$, closed-form evaluations on edgeless, complete, path, and star graphs, and vertex inclusion in minimal dominating sets.

**Main declarations**

- **Complement-singleton criteria**: `SimpleGraph.isDominatingSet_compl_singleton_of_not_isIsolated`, `SimpleGraph.isPowerDominatingSet_compl_singleton_of_not_isIsolated`.
- **Disjoint unions & connected components**: `SimpleGraph.preimage_sigmaMk_setClosedNeighborSet`, `SimpleGraph.isPowerDominatingSet_sigmaGraph_iff`, `SimpleGraph.isPowerDominatingSet_connectedComponents_iff`, `SimpleGraph.isDominatingSet_connectedComponents_iff`, `SimpleGraph.isPowerDominatingSet_sum_iff`, `SimpleGraph.powerDomNumber_sum`.
- **Minimal & minimum power dominating sets and $\overline{\gamma_P}(G)$**: `SimpleGraph.IsMinimalPowerDominatingSet`, `SimpleGraph.isMinimalPowerDominatingSet_def`, `SimpleGraph.isMinimalPowerDominatingSet_iff`, `SimpleGraph.isMinimalPowerDominatingSet_iff_diff_singleton`, `SimpleGraph.Iso.isMinimalPowerDominatingSet_image_iff`, `SimpleGraph.IsMinimumPowerDominatingSet`, `SimpleGraph.isMinimumPowerDominatingSet_def`, `SimpleGraph.isMinimumPowerDominatingSet_iff`, `SimpleGraph.isMinimumPowerDominatingSet_iff_ncard_eq`, `SimpleGraph.exists_isMinimumPowerDominatingSet`, `SimpleGraph.Iso.isMinimumPowerDominatingSet_image_iff`, `SimpleGraph.IsMinimumPowerDominatingSet.isMinimalPowerDominatingSet`, `SimpleGraph.IsPowerDominatingSet.exists_subset_isMinimalPowerDominatingSet`, `SimpleGraph.upperPowerDomNumber`, `SimpleGraph.upperPowerDomNumber_def`, `SimpleGraph.bddAbove_minimalPowerDominating_ncard`, `SimpleGraph.IsMinimalPowerDominatingSet.ncard_le_upperPowerDomNumber`, `SimpleGraph.exists_isMinimalPowerDominatingSet_ncard_eq`, `SimpleGraph.upperPowerDomNumber_le_iff`, `SimpleGraph.powerDomNumber_le_upperPowerDomNumber`, `SimpleGraph.upperPowerDomNumber_le_natCard`, `SimpleGraph.Iso.upperPowerDomNumber_eq`.
- **Standard evaluations, witnesses & minimal dominating vertex inclusion**: `SimpleGraph.isPowerDominatingSet_bot_iff`, `SimpleGraph.powerDomNumber_bot`, `SimpleGraph.upperPowerDomNumber_bot`, `SimpleGraph.isPowerDominatingSet_top_iff`, `SimpleGraph.powerDomNumber_top`, `SimpleGraph.upperPowerDomNumber_top`, `SimpleGraph.powerDomNumber_pathGraph`, `SimpleGraph.isPowerDominatingSet_starGraph_center`, `SimpleGraph.powerDomNumber_starGraph`, `SimpleGraph.not_isPowerDominatingSet_starGraph_three_leaf`, `SimpleGraph.exists_isMinimalDominatingSet_mem`.

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Haynes, Hedetniemi, Hedetniemi & Henning 2002](https://doi.org/10.1137/s0895480100375831), *Domination in Graphs Applied to Electric Power Networks*; [Dorfling & Henning 2005](https://doi.org/10.1016/j.dam.2005.08.006), *A note on power domination in grid graphs*


### Positive Semidefinite Zero Forcing

`PaperLib.Combinatorics.PowerDomination.PsdZeroForcing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PowerDomination/PsdZeroForcing.lean) · 72 public theorems · 13 definitions · 982 lines

Flags: 2 formalization caveats

Foundations for the positive semidefinite (PSD) zero forcing process on simple graphs: the componentwise PSD color-change rule, synchronous step operator and PSD forcing closure, monotonicity and finite stabilization, comparison with standard zero forcing (with strict separation on the claw $K_{1,3}$), disjoint-union and connected-component decompositions, minimal and minimum PSD zero forcing sets, the PSD zero forcing numbers $Z_+(G)$ and $\overline{Z_+}(G)$, and the Ekstrand et al. theorem that every vertex of a finite graph belongs to at least one minimum PSD zero forcing set.

**Main declarations**

- **PSD color-change rule, step, closure, and forcing sets**: `SimpleGraph.PsdZeroForces`, `SimpleGraph.psdZeroForces_iff`, `SimpleGraph.ZeroForces.psdZeroForces`, `SimpleGraph.Iso.psdZeroForces_iff`, `SimpleGraph.psdZeroForcingStep`, `SimpleGraph.psdZeroForcingStep_mono`, `SimpleGraph.zeroForcingStep_subset_psdZeroForcingStep`, `SimpleGraph.psdZeroForcingClosure`, `SimpleGraph.psdZeroForcingClosure_mono`, `SimpleGraph.zeroForcingClosure_subset_psdZeroForcingClosure`, `SimpleGraph.psdZeroForcingStep_iterate_natCard_eq_psdZeroForcingClosure`, `SimpleGraph.psdZeroForcingStep_psdZeroForcingClosure`, `SimpleGraph.psdZeroForcingClosure_idem`, `SimpleGraph.IsPsdZeroForcingSet`, `SimpleGraph.IsZeroForcingSet.isPsdZeroForcingSet`, `SimpleGraph.isPsdZeroForcingSet_compl_singleton_of_not_isIsolated`, `SimpleGraph.isPsdZeroForcingSet_insert_iff_of_psdZeroForces`, `SimpleGraph.isPsdZeroForcingSet_starGraph_center`, `SimpleGraph.not_isZeroForcingSet_starGraph_three_center`.
- **Disjoint unions and connected components**: `SimpleGraph.preimage_sigmaMk_psdZeroForcingStep`, `SimpleGraph.preimage_sigmaMk_psdZeroForcingClosure`, `SimpleGraph.isPsdZeroForcingSet_sigmaGraph_iff`, `SimpleGraph.isPsdZeroForcingSet_connectedComponents_iff`, `SimpleGraph.isPsdZeroForcingSet_sum_iff`.
- **Minimal and minimum PSD zero forcing sets and parameters**: `SimpleGraph.IsMinimalPsdZeroForcingSet`, `SimpleGraph.IsMinimumPsdZeroForcingSet`, `SimpleGraph.psdZeroForcingNumber`, `SimpleGraph.upperPsdZeroForcingNumber`, `SimpleGraph.exists_isPsdZeroForcingSet_ncard_eq`, `SimpleGraph.exists_isMinimumPsdZeroForcingSet`, `SimpleGraph.IsMinimumPsdZeroForcingSet.isMinimalPsdZeroForcingSet`, `SimpleGraph.IsPsdZeroForcingSet.exists_subset_isMinimalPsdZeroForcingSet`, `SimpleGraph.psdZeroForcingNumber_le_zeroForcingNumber`, `SimpleGraph.psdZeroForcingNumber_le_upperPsdZeroForcingNumber`, `SimpleGraph.one_le_psdZeroForcingNumber`, `SimpleGraph.Iso.psdZeroForcingNumber_eq`, `SimpleGraph.psdZeroForcingNumber_sum`.
- **Vertex inclusion in minimum PSD zero forcing sets (Ekstrand et al. 2013)**: `SimpleGraph.exists_isMinimumPsdZeroForcingSet_mem`, `SimpleGraph.exists_isMinimalPsdZeroForcingSet_mem`.

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Ekstrand, Erickson, Hall et al. 2013](https://doi.org/10.1016/j.laa.2013.05.020), *Positive semidefinite zero forcing*; [Fallat, Meagher & Yang 2015](https://doi.org/10.1016/j.laa.2015.03.011), *On the complexity of the positive semidefinite zero forcing number*; [Haynes, Hedetniemi, Hedetniemi & Henning 2002](https://doi.org/10.1137/s0895480100375831), *Domination in Graphs Applied to Electric Power Networks*


### Minimal Zero Forcing, Polynomials, Forcing Reversals, and Neighbor Trading

`PaperLib.Combinatorics.PowerDomination.Reversal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PowerDomination/Reversal.lean) · 51 public theorems · 9 definitions · 867 lines

Flags: 1 formalization caveat

Reusable foundations for inclusion-minimal zero forcing sets, the upper zero forcing number $\overline{Z}(G)$, disjoint-union and connected-component decompositions of zero forcing, zero forcing counts and the zero forcing polynomial $Z(G; x)$, nonforcing vertex deletion and re-insertion, sequential forcing-chain reversal, first-step neighbor trading, and the Barioli et al. theorem that no vertex of an isolate-free finite graph belongs to every minimum zero forcing set.

**Main declarations**

- **Minimal zero forcing sets & upper zero forcing number**: `SimpleGraph.IsMinimumZeroForcingSet.isMinimalZeroForcingSet`, `SimpleGraph.IsZeroForcingSet.exists_subset_isMinimalZeroForcingSet`, `SimpleGraph.upperZeroForcingNumber`, `SimpleGraph.bddAbove_minimalZeroForcing_ncard`, `SimpleGraph.IsMinimalZeroForcingSet.ncard_le_upperZeroForcingNumber`, `SimpleGraph.upperZeroForcingNumber_le_iff`, `SimpleGraph.exists_isMinimalZeroForcingSet_ncard_eq`, `SimpleGraph.zeroForcingNumber_le_upperZeroForcingNumber`, `SimpleGraph.upperZeroForcingNumber_le_natCard`, `SimpleGraph.Iso.upperZeroForcingNumber_eq`, `SimpleGraph.upperZeroForcingNumber_bot`, `SimpleGraph.isMinimalZeroForcingSet_top_iff`, `SimpleGraph.upperZeroForcingNumber_top`.
- **Disjoint unions & connected components**: `SimpleGraph.preimage_sigmaMk_zeroForcingStep`, `SimpleGraph.preimage_sigmaMk_zeroForcingClosure`, `SimpleGraph.isZeroForcingSet_sigmaGraph_iff`, `SimpleGraph.isZeroForcingSet_connectedComponents_iff`.
- **Zero forcing finsets, counts & polynomial**: `SimpleGraph.zeroForcingFinsets`, `SimpleGraph.mem_zeroForcingFinsets`, `SimpleGraph.zeroForcingSetsOfCard`, `SimpleGraph.mem_zeroForcingSetsOfCard`, `SimpleGraph.zeroForcingCount`, `SimpleGraph.zeroForcingCount_eq_zero_of_lt_zeroForcingNumber`, `SimpleGraph.zeroForcingCount_eq_zero_of_card_lt`, `SimpleGraph.zeroForcingCount_card_univ`, `SimpleGraph.zeroForcingPolynomial`, `SimpleGraph.zeroForcingPolynomial_eq_sum_range`, `SimpleGraph.zeroForcingPolynomial_eq_sum_zeroForcingFinsets`, `SimpleGraph.coeff_zeroForcingPolynomial`, `SimpleGraph.Iso.zeroForcingCount_eq`, `SimpleGraph.Iso.zeroForcingPolynomial_eq`, `SimpleGraph.zeroForcingPolynomial_sum`.
- **Nonforcing vertex deletion**: `SimpleGraph.isZeroForcingSet_insert_image_of_deleteVertex`, `SimpleGraph.IsForcingSeq.isZeroForcingSet_deleteVertex_of_notMem_map_fst`.
- **Forcing reversal, neighbor trading & minimum zero forcing avoidance**: `SimpleGraph.forcingReversalSet`, `SimpleGraph.forcingReversalSeq`, `SimpleGraph.IsForcingSeq.isForcingSeq_forcingReversal`, `SimpleGraph.forcingReversalSet_union_map_snd`, `SimpleGraph.IsForcingSeq.isZeroForcingSet_forcingReversalSet`, `SimpleGraph.IsForcingSeq.ncard_forcingReversalSet_eq`, `SimpleGraph.IsForcingSeq.isMinimumZeroForcingSet_forcingReversalSet`, `SimpleGraph.IsForcingSeq.mem_of_adj_fst_head_ne`, `SimpleGraph.IsForcingSeq.neighbor_trade`, `SimpleGraph.IsForcingSeq.neighbor_trade_union_map_snd_eq`, `SimpleGraph.neighbor_trade_union_map_snd_eq_univ`, `SimpleGraph.IsForcingSeq.isZeroForcingSet_neighbor_trade`, `SimpleGraph.IsForcingSeq.ncard_neighbor_trade_eq`, `SimpleGraph.IsForcingSeq.isMinimumZeroForcingSet_neighbor_trade`, `SimpleGraph.exists_isMinimumZeroForcingSet_notMem`, `SimpleGraph.exists_ne_isMinimumZeroForcingSet`.

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Fallat & Hogben 2007](https://doi.org/10.1016/j.laa.2007.05.036), *The minimum rank of symmetric matrices described by a graph: A survey*; [Fast & Hicks 2018](https://doi.org/10.1016/j.dam.2018.05.002), *Effects of vertex degrees on the zero-forcing number and propagation time of a graph*; [Haynes, Hedetniemi, Hedetniemi & Henning 2002](https://doi.org/10.1137/s0895480100375831), *Domination in Graphs Applied to Electric Power Networks*


### Low-Degree Propagation, Complete Bipartite Power Domination, and Spider Covers

`PaperLib.Combinatorics.PowerDomination.SpiderCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PowerDomination/SpiderCover.lean) · 18 public theorems · 4 definitions · 991 lines

Flags: 1 formalization caveat

This module extends `PaperLib.Combinatorics.PowerDomination.Basic` with propagation along paths of degree at most `2`, exact power domination characterizations for complete bipartite graphs, spider covers and the spider number of a simple graph, and the theorem of Haynes, Hedetniemi, Hedetniemi, and Henning (2002, Theorem 12) equating the power domination number and the spider number on every finite tree.

**Main declarations**

- `SimpleGraph.exists_isPowerDominatingSet_finset_card_eq`, `SimpleGraph.powerDomNumber_le_card_of_isPowerDominatingSet`: finite `Finset` realizations for `SimpleGraph.powerDomNumber`.
- `SimpleGraph.closedNeighborSet_subset_of_walk_deg_le_two`, `SimpleGraph.isPowerDominatingSet_singleton_of_deg_le_two`, `SimpleGraph.powerDomNumber_eq_one_of_deg_le_two`, `SimpleGraph.powerDomNumber_starGraph`: propagation along low-degree paths and `γ_P = 1` on connected graphs of maximum degree at most `2` and on star graphs.
- `SimpleGraph.isPowerDominatingSet_completeBipartiteGraph_iff`, `SimpleGraph.powerDomNumber_completeBipartiteGraph`: power dominating sets and `γ_P(K_{n,m}) = 2` for `n, m ≥ 3`.
- `SimpleGraph.IsSpider`, `SimpleGraph.IsSpiderCover`, `SimpleGraph.spiderNumber`, `SimpleGraph.isSpiderCover_singletons`, `SimpleGraph.exists_isSpiderCover_ncard_eq`: spiders, spider covers, and the spider number `sp(G)`.
- `SimpleGraph.IsTree.powerDomNumber_eq_spiderNumber`: for every finite tree `T`, `T.powerDomNumber = T.spiderNumber`.

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Haynes, Hedetniemi, Hedetniemi & Henning 2002](https://doi.org/10.1137/s0895480100375831), *Domination in Graphs Applied to Electric Power Networks*; [Zhao, Kang & Chang 2006](https://doi.org/10.1016/j.disc.2006.03.037), *Power domination in graphs*


