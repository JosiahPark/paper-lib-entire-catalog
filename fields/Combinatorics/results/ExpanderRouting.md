# Expander Routing

Area `PaperLib.Combinatorics.ExpanderRouting` of DeepMind's PaperLib: 10 modules, 200 public theorems, 61 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AllPairsRouting` | 26 | Unconditional Integral Expander Routing, Hypercube Expansion, and Sharpness Witnesses |
| `Basic` | 51 | Edge Expanders, Partial Matchings, and Anti-Diagonal Routing Decompositions |
| `CubicExpanders` | 6 | Existence of Cubic Edge Expanders via Cycle Plus Random Matching |
| `FlowRounding` | 10 | Soft-Max Multicommodity Flow Duality and Raghavan--Thompson Integral Rounding |
| `MetricEmbedding` | 43 | Matoušek's $\ell_1$ Poincaré Inequality and Bourgain's Metric-Distortion Cut-Metric Bounds |
| `PacketRouting` | 12 | Sparse-Demand Random-Walk Routing and Hop-Bounded Partial-Matching Routing |
| `ResidualEscape` | 1 | Residual Escape Flows and Short Vertex-Disjoint Hub Paths on Edge Expanders |
| `ShortPathMatching` | 4 | Hop-Bounded Partial-Matching Routing on Edge Expanders |
| `SubdivisionSeparator` | 21 | Subdivided Expanders: Metric Scaling and Dvorak's Balanced-Separation Bound |
| `UnbalancedExpander` | 26 | Unbalanced Bipartite Expanders and Sparse Non-Negative Recovery |

### Unconditional Integral Expander Routing, Hypercube Expansion, and Sharpness Witnesses

`PaperLib.Combinatorics.ExpanderRouting.AllPairsRouting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ExpanderRouting/AllPairsRouting.lean) · 26 public theorems · 6 definitions · 922 lines

This module combines Bourgain's cut-metric distortion inequalities with soft-max multicommodity flow duality and Raghavan--Thompson exponential-moment integral rounding to establish unconditional standard Lean axioms simple-path routing bounds on finite $\beta$-edge-expanders, together with explicit combinatorial benchmark witnesses on complete graphs $K_n$, $K_2$, and $d$-dimensional hypercubes $Q_d$, as well as a large-expansion sharpness counterexample showing that $\beta$ cannot exceed $O(1)$ in $O((\ln n)^2 / \beta)$ partial-matching congestion bounds without clamping to $\min(\beta, 1)$:

1. **Unconditional integral all-pairs and partial-matching routing**: proves `SimpleGraph.IsEdgeExpander.exists_allPairs_paths_edgeLoad_le` ($770 n \ln n / \beta$ integral edge congestion for all ordered pairs with trivial self-paths), `SimpleGraph.IsEdgeExpander.exists_partialMatching_multiPaths_edgeLoad_le` ($384 k \ln n / \beta + 2 \ln n$ total edge congestion for $k$ simple paths per matching pair), and its $k = \lceil \ln n \rceil$ specializations `SimpleGraph.IsEdgeExpander.exists_partialMatching_ceilLog_paths_edgeLoad_le` and `SimpleGraph.IsEdgeExpander.exists_partialMatching_ceilLog_paths_edgeLoad_le_of_le_one`.
2. **Direct BFU routing on $K_n$ and exact routing on $K_2$**: proves `SimpleGraph.exists_direct_bfu_paths_top` and `SimpleGraph.exists_direct_bfu_paths_top_real` ($1$-hop routing within natural or real participation $s \ge 0$ and the Broder--Frieze--Upfal congestion profile on complete graphs of order $n \ge 3$), `SimpleGraph.exists_exact_allPairs_paths_top_fin_two`, and `SimpleGraph.exists_exact_matching_paths_top_fin_two`.
3. **Hypercube $1$-edge-expansion, bit-fixing paths, and $Q_3$ uniform load $8$**: proves `SimpleGraph.hypercubeGraph_ne_top`, coordinate-slice $1$-edge-expansion `SimpleGraph.isEdgeExpander_hypercubeGraph_one`, canonical dimension-ordered bit-fixing simple paths `SimpleGraph.hypercubeBitFixingPath` of exact length `hammingDist u v` and exact uniform all-pairs edge congestion $2^n$ (`SimpleGraph.sum_allPairs_count_edges_hypercubeBitFixingPath`), and the $Q_3$ benchmark `SimpleGraph.hypercubeGraph_three_benchmark`.
4. **Large-expansion sharpness for partial-matching congestion**: proves `SimpleGraph.exists_nat_not_partialMatching_paths_edgeLoad_le_div_half_card`, showing that on $K_n$ ($\beta = n / 2$), no nonempty partial matching admits integral simple-path routing of total edge congestion at most $C (\ln n)^2 / (n / 2)$ for sufficiently large $n$.

**Main declarations**

- **Unconditional integral expander routing**: `SimpleGraph.IsEdgeExpander.exists_allPairs_paths_edgeLoad_le`, `SimpleGraph.IsEdgeExpander.exists_partialMatching_multiPaths_edgeLoad_le`, `SimpleGraph.IsEdgeExpander.exists_partialMatching_ceilLog_paths_edgeLoad_le`, `SimpleGraph.IsEdgeExpander.exists_partialMatching_ceilLog_paths_edgeLoad_le_of_le_one`.
- **Complete-graph BFU and $K_2$ witnesses**: `SimpleGraph.exists_direct_bfu_paths_top`, `SimpleGraph.exists_direct_bfu_paths_top_real`, `SimpleGraph.exists_exact_allPairs_paths_top_fin_two`, `SimpleGraph.exists_exact_matching_paths_top_fin_two`.
- **Hypercube expansion, bit-fixing routing, and $Q_3$ witness**: `SimpleGraph.hypercubeGraph_ne_top`, `SimpleGraph.isEdgeExpander_hypercubeGraph_one`, `SimpleGraph.hypercubeBitFixingVertex`, `SimpleGraph.hypercubeBitFixingVertex_def`, `SimpleGraph.hypercubeBitFixingVertex_apply`, `SimpleGraph.hypercubeBitFixingVertex_zero`, `SimpleGraph.hypercubeBitFixingVertex_self`, `SimpleGraph.hypercubeBitFixingVertex_succ_of_eq`, `SimpleGraph.adj_hypercubeBitFixingVertex_succ`, `SimpleGraph.hypercubeBitFixingWalkFrom`, `SimpleGraph.hypercubeBitFixingWalk`, `SimpleGraph.hypercubeBitFixingWalk_def`, `SimpleGraph.length_hypercubeBitFixingWalk`, `SimpleGraph.hypercubeBitFixingPath`, `SimpleGraph.hypercubeBitFixingPath_def`, `SimpleGraph.length_hypercubeBitFixingPath`, `SimpleGraph.length_hypercubeBitFixingPath_le`, `SimpleGraph.hypercubeBitFixingPath_self`, `SimpleGraph.mem_edges_hypercubeBitFixingPath_iff`, `SimpleGraph.sum_allPairs_count_edges_hypercubeBitFixingPath`, `SimpleGraph.hypercubeGraph_three_benchmark`.
- **Large-expansion sharpness counterexample**: `SimpleGraph.exists_nat_not_partialMatching_paths_edgeLoad_le_div_half_card`.

**Literature-linked results**

- *theorem, close match* — Unconditional integral simple-path routing bounds for all-pairs and partial-matching demands on edge expanders, hypercube edge expansion, and congestion sharpness. (26 declarations; Linial, London & Rabinovich 1995; Raghavan & Thompson 1987; Hoory, Linial & Wigderson 2006)

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Linial, London & Rabinovich 1995](https://doi.org/10.1007/bf01200757), *The geometry of graphs and some of its algorithmic applications*; [Raghavan & Thompson 1987](https://doi.org/10.1007/bf02579324), *Randomized rounding: A technique for provably good algorithms and algorithmic proofs*; [Hoory, Linial & Wigderson 2006](https://doi.org/10.1090/s0273-0979-06-01126-8), *Expander graphs and their applications*


### Edge Expanders, Partial Matchings, and Anti-Diagonal Routing Decompositions

`PaperLib.Combinatorics.ExpanderRouting.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ExpanderRouting/Basic.lean) · 51 public theorems · 6 definitions · 811 lines

Flags: 2 formalization caveats

This module develops the standard Lean axioms combinatorial foundations for edge-expander routing on canonical finite `SimpleGraph V` carriers:

1. **Edge expansion (`SimpleGraph.IsEdgeExpander`)**: defines $\beta$-edge-expansion via `SimpleGraph.edgeBoundaryFinset` ($|\partial_G S| \ge \beta |S|$ for all $S \subseteq V$ with $0 < |S|$ and $2 |S| \le |V|$), proves equivalence with the real half-volume condition $|S| \le |V| / 2$, monotonicity in $\beta$, graph-isomorphism invariance, the singleton boundary formula $|\partial_G \{v\}| = d_G(v)$, connectivity of $\beta$-edge-expanders with $\beta > 0$, degree and cardinality upper bounds $\beta \le \Delta(G) < |V|$ (and $\beta \le d$ for $d$-regular graphs), edge-set nonemptiness, and sharp base-case and counterexample witnesses on complete graphs, edgeless graphs, and $1$-regular graphs of order $|V| \ge 3$.
2. **Partial matchings and anti-diagonal decomposition**: defines `SimpleGraph.IsPartialMatching` for sets of ordered pairs $M \subseteq V \times V$ in which each vertex participates as an endpoint at most once, proves equivalence with pairwise endpoint disjointness of non-loop pairs, subset closure, empty and singleton constructors, the cardinality bound $2 |M| \le |V|$, and the $2n$-slice anti-diagonal partition `SimpleGraph.finAntiDiagMatching` (pairwise disjointness, exact off-diagonal `biUnion` partition identity, and `ℕ` / nonnegative `ℝ` sum-covering bounds).
3. **Endpoint participation and the Broder--Frieze--Upfal congestion profile**: defines `SimpleGraph.vertexPairParticipation` with its double-counting identity $\sum_{v \in V} \mathrm{part}(a, b, v) = 2 |\iota|$ and upper bounds $2 |\iota| \le |V| s$, establishes elementary natural-logarithm bounds (`SimpleGraph.half_le_log_two`, `SimpleGraph.one_lt_log_of_three_le`, `SimpleGraph.natCeil_log_two`), and defines both `SimpleGraph.bfuEdgeCongestionBound` (`s : ℕ`) and `SimpleGraph.bfuRealCongestionBound` (`s : ℝ`) together with strict positivity, $s + 1/2$ and $s$ lower bounds, `s`-monotonicity, and the all-pairs $4 n \ln n$ upper bound for $n \ge 3$.

**Main declarations**

- **Edge expansion**: `SimpleGraph.IsEdgeExpander`, `SimpleGraph.isEdgeExpander_def`, `SimpleGraph.isEdgeExpander_iff`, `SimpleGraph.isEdgeExpander_iff_real_div`, `SimpleGraph.IsEdgeExpander.mono`, `SimpleGraph.Iso.card_edgeBoundaryFinset_map`, `SimpleGraph.Iso.isEdgeExpander`, `SimpleGraph.Iso.isEdgeExpander_iff`, `SimpleGraph.card_edgeBoundaryFinset_singleton`, `SimpleGraph.IsEdgeExpander.connected`, `SimpleGraph.IsEdgeExpander.le_maxDegree`, `SimpleGraph.IsEdgeExpander.lt_card`, `SimpleGraph.IsEdgeExpander.le_of_isRegularOfDegree`, `SimpleGraph.IsEdgeExpander.card_edgeFinset_pos`, `SimpleGraph.isEdgeExpander_top`, `SimpleGraph.isEdgeExpander_top_one`, `SimpleGraph.not_isEdgeExpander_bot`, `SimpleGraph.not_isEdgeExpander_of_isRegularOfDegree_one`.
- **Partial matchings and anti-diagonal slices**: `SimpleGraph.IsPartialMatching`, `SimpleGraph.isPartialMatching_def`, `SimpleGraph.isPartialMatching_iff`, `SimpleGraph.isPartialMatching_iff_pairwise_disjoint`, `SimpleGraph.IsPartialMatching.subset`, `SimpleGraph.isPartialMatching_empty`, `SimpleGraph.isPartialMatching_singleton`, `SimpleGraph.IsPartialMatching.two_mul_card_le`, `SimpleGraph.finAntiDiagMatching`, `SimpleGraph.finAntiDiagMatching_def`, `SimpleGraph.mem_finAntiDiagMatching`, `SimpleGraph.isPartialMatching_finAntiDiagMatching`, `SimpleGraph.mem_finAntiDiagMatching_of_ne`, `SimpleGraph.disjoint_finAntiDiagMatching`, `SimpleGraph.biUnion_finAntiDiagMatching_eq_offDiag`, `SimpleGraph.sum_offDiag_finAntiDiagMatching_nat_le`, `SimpleGraph.sum_offDiag_finAntiDiagMatching_real_le`.
- **Endpoint participation and BFU profile**: `SimpleGraph.vertexPairParticipation`, `SimpleGraph.vertexPairParticipation_def`, `SimpleGraph.sum_vertexPairParticipation`, `SimpleGraph.two_mul_card_le_card_mul_of_vertexPairParticipation_le`, `SimpleGraph.two_mul_card_le_card_mul_of_vertexPairParticipation_le_real`, `SimpleGraph.bfuEdgeCongestionBound`, `SimpleGraph.bfuEdgeCongestionBound_def`, `SimpleGraph.bfuRealCongestionBound`, `SimpleGraph.bfuRealCongestionBound_def`, `SimpleGraph.bfuRealCongestionBound_natCast`, `SimpleGraph.bfuRealCongestionBound_eq_add_zero`, `SimpleGraph.bfuRealCongestionBound_mono_right`, `SimpleGraph.half_le_log_two`, `SimpleGraph.one_lt_log_of_three_le`, `SimpleGraph.natCeil_log_two`, `SimpleGraph.bfuEdgeCongestionBound_ge_add_half`, `SimpleGraph.bfuEdgeCongestionBound_pos`, `SimpleGraph.bfuEdgeCongestionBound_ge_s`, `SimpleGraph.bfuRealCongestionBound_ge_add_half`, `SimpleGraph.bfuRealCongestionBound_ge_s`, `SimpleGraph.bfuRealCongestionBound_pos`, `SimpleGraph.bfuEdgeCongestionBound_allPairs_le`.

**Literature-linked results**

- *theorem, close match* — Connectivity and degree bounds for edge expanders, anti-diagonal partition into partial matchings, and double-counting bounds for endpoint participation. (51 declarations; Hoory, Linial & Wigderson 2006; Broder, Frieze & Upfal 1999)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing*; [Hoory, Linial & Wigderson 2006](https://doi.org/10.1090/s0273-0979-06-01126-8), *Expander graphs and their applications*; [Broder, Frieze & Upfal 1999](https://doi.org/10.1002/(sici)1098-2418(1999010)14:1<87::aid-rsa5>3.0.co;2-o), *Static and Dynamic Path Selection on Expander Graphs: A Random Walk Approach*


### Existence of Cubic Edge Expanders via Cycle Plus Random Matching

`PaperLib.Combinatorics.ExpanderRouting.CubicExpanders` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ExpanderRouting/CubicExpanders.lean) · 6 public theorems · 13 definitions · 1,459 lines

This module proves Bollobás's 1988 existence theorem for cubic edge expanders unconditionally under standard Lean axioms: for all sufficiently large even `n`, there exists a `3`-regular simple graph on `n` vertices that is a `(3 / 20)`-edge-expander.

**Main declarations**

- `SimpleGraph.exists_cubic_three_twentieths_edgeExpander`: existence of a `3`-regular `(3 / 20)`-edge-expander on `Fin n` for all sufficiently large even `n`.
- `SimpleGraph.exists_cubic_three_twentieths_edgeExpander_card`: universe-polymorphic existence for every finite vertex type `V` of sufficiently large even cardinality.
- `SimpleGraph.top_fin_four_isRegularOfDegree_three_and_isEdgeExpander`: the complete graph `⊤ : SimpleGraph (Fin 4)` is `3`-regular and a `(3 / 20)`-edge-expander.
- `SimpleGraph.not_isRegularOfDegree_three_cycleGraph_four`: `cycleGraph 4` is not `3`-regular.
- `SimpleGraph.not_isRegularOfDegree_three_of_odd`: no graph on an odd number of vertices is `3`-regular.
- `SimpleGraph.not_isEdgeExpander_three_twentieths_cycleGraph`: `cycleGraph n` is not a `(3 / 20)`-edge-expander for any `n ≥ 28`.

**Literature-linked results**

- *theorem, close match* — Bollobás's existence theorem for cubic edge expanders on all sufficiently large even vertex counts via superposition of a cycle and a random matching. (6 declarations; Bollobás 1988; Hoory, Linial & Wigderson 2006)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bollobás 1988](https://doi.org/10.1016/s0195-6698(88)80014-3), *The Isoperimetric Number of Random Regular Graphs*; [Hoory, Linial & Wigderson 2006](https://doi.org/10.1090/s0273-0979-06-01126-8), *Expander graphs and their applications*


### Soft-Max Multicommodity Flow Duality and Raghavan--Thompson Integral Rounding

`PaperLib.Combinatorics.ExpanderRouting.FlowRounding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ExpanderRouting/FlowRounding.lean) · 10 public theorems · 3 definitions · 619 lines

Flags: 1 formalization caveat

This module develops fractional simple-path multicommodity flows, smooth soft-max potential minimization, and exponential-moment randomized integral rounding on canonical finite `SimpleGraph V` carriers:

1. **Fractional simple-path multicommodity flows**: defines `SimpleGraph.fractionalEdgeLoad` and `SimpleGraph.IsUnitPathFlow` for arbitrary finite commodity families `(src i, dst i)` (`i : ι`) routed over simple paths `G.Path (src i) (dst i)`, together with the walk-edge weight accounting identity `(p.edges.map w).sum = ∑ e ∈ G.edgeFinset, w e * (p.edges.count e : ℝ)`.
2. **Soft-max minimax flow duality**: defines `SimpleGraph.softMaxFlowPotential` (`Φ(F) = ∑ e ∈ G.edgeFinset, exp ((log (2 * #G.edgeFinset) / γ) * fractionalEdgeLoad F e)`), proves `SimpleGraph.fractionalEdgeLoad_le_two_mul_of_isMinOn_softMaxFlowPotential` showing that when `0 < #G.edgeFinset` **every** global minimizer of `softMaxFlowPotential G γ` over `{F | IsUnitPathFlow F}` satisfies `fractionalEdgeLoad Fstar e ≤ 2 * γ` on all `e ∈ G.edgeFinset`, and deduces `SimpleGraph.exists_isUnitPathFlow_fractionalEdgeLoad_le` for all finite graphs (including `G.edgeFinset = ∅`) without external linear-programming machinery.
3. **Raghavan--Thompson exponential-moment integral rounding**: proves `SimpleGraph.exists_paths_edgeLoad_le_of_isUnitPathFlow` via independent product-measure rounding and the `exp(X_e)` moment generating function on `{0, 1}` simple-path edge indicators, yielding deterministic simple paths of maximum edge load at most `2 * B + 2 * log |V|`, and combines both stages in `SimpleGraph.exists_paths_edgeLoad_le_of_dual_weight_bound` to obtain integral simple paths of maximum edge load at most `4 * γ + 2 * log |V|`.

**Main declarations**

- **Fractional simple-path flows and walk-edge accounting**: `SimpleGraph.fractionalEdgeLoad`, `SimpleGraph.fractionalEdgeLoad_def`, `SimpleGraph.fractionalEdgeLoad_nonneg`, `SimpleGraph.IsUnitPathFlow`, `SimpleGraph.isUnitPathFlow_def`, `SimpleGraph.isUnitPathFlow_iff`, `SimpleGraph.sum_map_edges_eq_sum_edgeFinset_count`.
- **Soft-max minimax multicommodity flow**: `SimpleGraph.softMaxFlowPotential`, `SimpleGraph.softMaxFlowPotential_def`, `SimpleGraph.fractionalEdgeLoad_le_two_mul_of_isMinOn_softMaxFlowPotential`, `SimpleGraph.exists_isUnitPathFlow_fractionalEdgeLoad_le`.
- **Raghavan--Thompson exponential-moment integral rounding**: `SimpleGraph.exists_paths_edgeLoad_le_of_isUnitPathFlow`, `SimpleGraph.exists_paths_edgeLoad_le_of_dual_weight_bound`.

**Literature-linked results**

- *theorem, close match* — Soft-max minimax existence of low-congestion unit path flows and Raghavan-Thompson exponential-moment randomized rounding to integral simple paths. (10 declarations; Plotkin, Shmoys & Tardos 1995; Raghavan & Thompson 1987)

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing*; [Dubhashi & Panconesi 2009](https://doi.org/10.1017/cbo9780511581274), *Concentration of Measure for the Analysis of Randomized Algorithms*; [Plotkin, Shmoys & Tardos 1995](https://doi.org/10.1287/moor.20.2.257), *Fast Approximation Algorithms for Fractional Packing and Covering Problems*; [Raghavan & Thompson 1987](https://doi.org/10.1007/bf02579324), *Randomized rounding: A technique for provably good algorithms and algorithmic proofs*


### Matoušek's $\ell_1$ Poincaré Inequality and Bourgain's Metric-Distortion Cut-Metric Bounds

`PaperLib.Combinatorics.ExpanderRouting.MetricEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ExpanderRouting/MetricEmbedding.lean) · 43 public theorems · 8 definitions · 926 lines

Flags: 2 formalization caveats

This module develops the metric-embedding and cut-metric bridge from $\beta$-edge-expansion to multicommodity shortest-path bounds on canonical finite `PseudoMetricSpace` and `SimpleGraph V` carriers:

1. **Product Bernoulli subset sampling and Bourgain's dyadic distortion bound**: `Metric.bernSubsetProb`, `Metric.bernSubsetExpect`, coordinate factorization, disjoint hitting-avoidance probability, and Bourgain's finite-pseudometric distortion bound $\frac{1}{24} d(u, v) \le \sum_{t=0}^{\lfloor \log_2 |V| \rfloor} \mathbb{E}_{S \sim \mathrm{Bern}(2^{-(t+1)})}[|d(u, S) - d(v, S)|]$.
2. **Discrete coarea and Matoušek's $\ell_1$ Poincaré inequality**: `SimpleGraph.edgeAbsDiff` and `SimpleGraph.prefixFinset`, the discrete coarea identity, explicit-median and existential $\ell_1$ Poincaré inequalities on $\beta$-edge-expanders, and the partial-matching $\ell_1$ bound $\sum_{(u, v) \in M} |g(u) - g(v)| \le \frac{1}{\beta} \sum_{e \in E} |g(x) - g(y)|$.
3. **Weighted shortest simple-path pseudometric and expander cut-metric inequalities**: `SimpleGraph.weightedPathDist`, `SimpleGraph.weightedSubsetDist`, attainment, pseudometric axioms, `PseudoMetricSpace` packaging, $1$-Lipschitzness of subset distances, and the partial-matching ($\frac{96 \ln |V|}{\beta}$) and all-pairs ($\frac{192 |V| \ln |V|}{\beta}$) expander cut-metric inequalities.

**Main declarations**

- **Bernoulli subset sampling and Bourgain distortion**: `Metric.bernSubsetProb`, `Metric.bernSubsetProb_def`, `Metric.bernSubsetProb_eq_prod`, `Metric.bernSubsetProb_nonneg`, `Metric.sum_bernSubsetProb_eq_one`, `Metric.sum_bernSubsetProb_disjoint`, `Metric.sum_bernSubsetProb_inter_nonempty_disjoint`, `Metric.bernSubsetExpect`, `Metric.bernSubsetExpect_def`, `Metric.bernSubsetExpect_nonneg`, `Metric.bernSubsetExpect_mono`, `Metric.bernSubsetExpect_const`, `Metric.bernSubsetExpect_sum`, `Metric.one_div_twentyFour_mul_dist_le_sum_bernSubsetExpect`.
- **Discrete coarea and $\ell_1$ Poincaré**: `SimpleGraph.edgeAbsDiff`, `SimpleGraph.edgeAbsDiff_def`, `SimpleGraph.edgeAbsDiff_mk`, `SimpleGraph.edgeAbsDiff_nonneg`, `SimpleGraph.prefixFinset`, `SimpleGraph.prefixFinset_def`, `SimpleGraph.mem_prefixFinset`, `SimpleGraph.card_prefixFinset`, `SimpleGraph.sum_edgeAbsDiff_eq_sum_edgeBoundaryFinset`, `SimpleGraph.IsEdgeExpander.median_l1_poincare`, `SimpleGraph.IsEdgeExpander.exists_median_l1_poincare`, `SimpleGraph.IsEdgeExpander.sum_partialMatching_abs_sub_le`.
- **Weighted shortest simple-path pseudometric**: `SimpleGraph.weightedPathDist`, `SimpleGraph.weightedPathDist_def`, `SimpleGraph.Path.sum_map_edges_eq_sum_toFinset`, `SimpleGraph.weightedPathDist_le_sum_map_edges`, `SimpleGraph.Reachable.exists_path_weightedPathDist_eq`, `SimpleGraph.Connected.exists_path_weightedPathDist_eq`, `SimpleGraph.weightedPathDist_nonneg`, `SimpleGraph.weightedPathDist_self`, `SimpleGraph.weightedPathDist_comm`, `SimpleGraph.Connected.weightedPathDist_triangle`, `SimpleGraph.weightedPathDist_le_of_adj`, `SimpleGraph.Connected.weightedPseudoMetricSpace`, `SimpleGraph.Connected.weightedPseudoMetricSpace_dist`, `SimpleGraph.weightedSubsetDist`, `SimpleGraph.weightedSubsetDist_def`, `SimpleGraph.weightedSubsetDist_empty`, `SimpleGraph.weightedSubsetDist_eq_inf'`, `SimpleGraph.weightedSubsetDist_nonneg`, `SimpleGraph.weightedSubsetDist_le_of_mem`, `SimpleGraph.Connected.weightedSubsetDist_eq_infDist`, `SimpleGraph.abs_weightedSubsetDist_sub_le_weightedPathDist`, `SimpleGraph.abs_weightedSubsetDist_sub_le_of_adj`.
- **Expander cut-metric inequalities**: `SimpleGraph.IsEdgeExpander.sum_partialMatching_weightedPathDist_le`, `SimpleGraph.IsEdgeExpander.sum_allPairs_weightedPathDist_le`.

**Literature-linked results**

- *theorem, exact match* — Bourgain's dyadic subset-distance distortion inequality, Matoušek's l1 Poincaré inequality on edge expanders, and multicommodity expander cut-metric bounds. (43 declarations; Bourgain 1985; Matoušek 1997; Linial, London & Rabinovich 1995)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Dubhashi & Panconesi 2009](https://doi.org/10.1017/cbo9780511581274), *Concentration of Measure for the Analysis of Randomized Algorithms*; [Bourgain 1985](https://doi.org/10.1007/bf02776078), *On Lipschitz embedding of finite metric spaces in Hilbert space*; [Matoušek 1997](https://doi.org/10.1007/bf02773799), *On embedding expanders into l p spaces*; [Linial, London & Rabinovich 1995](https://doi.org/10.1007/bf01200757), *The geometry of graphs and some of its algorithmic applications*


### Sparse-Demand Random-Walk Routing and Hop-Bounded Partial-Matching Routing

`PaperLib.Combinatorics.ExpanderRouting.PacketRouting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ExpanderRouting/PacketRouting.lean) · 12 public theorems · 0 definitions · 587 lines

This module proves the Broder--Frieze--Upfal sparse-demand random-walk routing theorem and its congestion-profile inequalities and corollaries, and proves Chuzhoy--Leighton--Rao hop-bounded partial-matching routing unconditionally from standard Lean axioms on `SimpleGraph V`:

1. **Broder--Frieze--Upfal sparse-demand random-walk routing (under standard Lean axioms)**: proves `SimpleGraph.broder_frieze_upfal_sparse_routing` (routing `K ≥ 1` demand pairs of vertex participation at most `s` on `d`-regular `β`-edge-expanders on `n ≥ 3` vertices along simple paths of hop length `O_{d,β}(log n)` and congestion governed by `SimpleGraph.bfuEdgeCongestionBound`, via `PaperLib.Combinatorics.SpectralGraph.ExpanderRouting.RandomWalkRouting`), proves the quasi-monotonicity bounds `SimpleGraph.bfuEdgeCongestionBound_le_two_mul_of_le` and `SimpleGraph.bfuRealCongestionBound_le_two_mul_of_le` along with the sublinear (`O(1)`) and near-linear (`O(log log n)`) congestion-profile bounds `SimpleGraph.bfuEdgeCongestionBound_sublinear_le_two` and `SimpleGraph.bfuEdgeCongestionBound_nearLinear_le`, and derives the unconditional consequences `SimpleGraph.broder_frieze_upfal_sparse_routing_real`, `SimpleGraph.broder_frieze_upfal_routing_of_le_alpha`, `SimpleGraph.broder_frieze_upfal_routing_of_le_alpha_real`, `SimpleGraph.broder_frieze_upfal_sublinear_matching_routing`, and `SimpleGraph.broder_frieze_upfal_nearLinear_matching_routing`.
2. **Chuzhoy--Leighton--Rao hop-bounded partial-matching routing (under standard Lean axioms)**: proves `SimpleGraph.chuzhoy_short_path_matching_routing` (routing `⌈log n⌉₊` simple paths per pair of any partial matching `M` on general-degree `β`-edge-expanders with `0 < β ≤ 1` on `n ≥ 2` vertices with hop length `O(Δ log n / β)` and total congestion `O((log n)^2 / β)` via `PaperLib.Combinatorics.ExpanderRouting.ShortPathMatching`), and derives `SimpleGraph.chuzhoy_short_path_matching_routing_min_one` extending the bound to arbitrary `0 < β` by clamping the expansion denominator to `min β 1`.

**Main declarations**

- **BFU congestion-profile bounds (under standard Lean axioms)**: `SimpleGraph.bfuEdgeCongestionBound_le_two_mul_of_le`, `SimpleGraph.bfuRealCongestionBound_le_two_mul_of_le`, `SimpleGraph.bfuEdgeCongestionBound_sublinear_le_two`, `SimpleGraph.bfuEdgeCongestionBound_nearLinear_le`.
- **Broder--Frieze--Upfal sparse-demand routing and corollaries (under standard Lean axioms)**: `SimpleGraph.broder_frieze_upfal_sparse_routing`, `SimpleGraph.broder_frieze_upfal_sparse_routing_real`, `SimpleGraph.broder_frieze_upfal_routing_of_le_alpha`, `SimpleGraph.broder_frieze_upfal_routing_of_le_alpha_real`, `SimpleGraph.broder_frieze_upfal_sublinear_matching_routing`, `SimpleGraph.broder_frieze_upfal_nearLinear_matching_routing`.
- **Chuzhoy--Leighton--Rao hop-bounded matching routing (under standard Lean axioms)**: `SimpleGraph.chuzhoy_short_path_matching_routing`, `SimpleGraph.chuzhoy_short_path_matching_routing_min_one`.

**Literature-linked results**

- *theorem, exact match* — Unconditional proof of the Broder-Frieze-Upfal logarithmic-hop sparse-demand random-walk routing theorem on regular edge expanders under standard Lean axioms. (1 declaration; Broder, Frieze & Upfal 1999; Broder, Frieze & Upfal 1994)
- *theorem, close match* — Congestion-profile monotonicity bounds, sublinear and near-linear matching corollaries of Broder-Frieze-Upfal routing, and unconditional hop-bounded partial-matching routing. (11 declarations; Broder, Frieze & Upfal 1999; Broder, Frieze & Upfal 1994; Kleinberg & Rubinfeld 2002)

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Broder, Frieze & Upfal 1999](https://doi.org/10.1002/(sici)1098-2418(1999010)14:1<87::aid-rsa5>3.0.co;2-o), *Static and Dynamic Path Selection on Expander Graphs: A Random Walk Approach*; [Broder, Frieze & Upfal 1994](https://doi.org/10.1137/s0097539792232021), *Existence and Construction of Edge-Disjoint Paths on Expander Graphs*; [Kleinberg & Rubinfeld 2002](https://doi.org/10.1109/sfcs.1996.548467), *Short paths in expander graphs*


### Residual Escape Flows and Short Vertex-Disjoint Hub Paths on Edge Expanders

`PaperLib.Combinatorics.ExpanderRouting.ResidualEscape` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ExpanderRouting/ResidualEscape.lean) · 1 public theorems · 10 definitions · 1,377 lines

This module proves the deterministic **Short-Path Residual Escape Lemma** (`SimpleGraph.IsEdgeExpander.exists_short_escape_paths`) on general-degree finite `β`-edge-expanders (`0 < β`, `2 ≤ Fintype.card V`) from standard Lean axioms:

- For any vertex subset `B₀ : Finset V` satisfying `4 * #B₀ ≤ Fintype.card V`, forward residual breadth-first balls around any unsaturated source in an integral flow of arc capacity `c₀ = ⌈4 / β⌉₊` expand by a factor of at least `1 + β / (4 * G.maxDegree)` per step while their cardinality is at most `Fintype.card V / 2`, exceeding `Fintype.card V / 2` within `R = ⌈16 * G.maxDegree * log |V| / β⌉₊` hops and therefore intersecting any target set in `B₀ᶜ` of size `< #B₀`'s complement.
- Minimizing total flow weight `∑ x, ∑ y, f x y` among integral escape flows of capacity `⌈4 / β⌉₊` eliminates antiparallel arcs and directed positive-flow cycles, decomposing the minimum-weight flow into `#B₀` simple paths `E : ∀ b : B₀, G.Path b.1 (hub b)` to distinct hubs `hub b ∉ B₀` with hop length at most `⌈16 * G.maxDegree * log |V| / β⌉₊` and undirected edge congestion at most `⌈4 / β⌉₊`.

**Main declarations**

- **Residual escape routing**: `SimpleGraph.IsEdgeExpander.exists_short_escape_paths`.

**Literature-linked results**

- *theorem, close match* — Deterministic short-path residual escape lemma routing small source subsets to distinct external hubs with logarithmic hop length and bounded edge congestion. (1 declaration; Kleinberg & Rubinfeld 2002; Broder, Frieze & Upfal 1994; Hoory, Linial & Wigderson 2006)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Kleinberg & Rubinfeld 2002](https://doi.org/10.1109/sfcs.1996.548467), *Short paths in expander graphs*; [Broder, Frieze & Upfal 1994](https://doi.org/10.1137/s0097539792232021), *Existence and Construction of Edge-Disjoint Paths on Expander Graphs*; [Hoory, Linial & Wigderson 2006](https://doi.org/10.1090/s0273-0979-06-01126-8), *Expander graphs and their applications*


### Hop-Bounded Partial-Matching Routing on Edge Expanders

`PaperLib.Combinatorics.ExpanderRouting.ShortPathMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ExpanderRouting/ShortPathMatching.lean) · 4 public theorems · 0 definitions · 773 lines

This module proves hop-bounded partial-matching routing on general-degree finite `β`-edge-expanders (`0 < β ≤ 1`, `2 ≤ Fintype.card V`) from standard Lean axioms:

1. **Support-preserving Raghavan--Thompson integral rounding**: refines exponential-moment product-measure rounding so that every selected integral path lies strictly inside the positive support of the unit fractional flow (`SimpleGraph.exists_paths_mem_support_edgeLoad_le`), preserving any path-level property such as hop-length upper bounds alongside the integral congestion bound `2 * B + 2 * log |V|`.
2. **Good-hub extraction via all-pairs congestion**: combines the unconditional all-pairs simple paths of `SimpleGraph.IsEdgeExpander.exists_allPairs_paths_edgeLoad_le` with Markov's inequality to isolate an exceptional set `B₀` of size `4 * #B₀ ≤ |V|` such that every pair of good hubs `h₁, h₂ ∉ B₀` shares strictly more than `|V| / 2` intermediate vertices within hop distance `24640 * G.maxDegree * log |V| / β` (`SimpleGraph.IsEdgeExpander.exists_good_hub_finset`).
3. **Hop-bounded fractional and integral partial-matching routing**: splices the short escape paths of `SimpleGraph.IsEdgeExpander.exists_short_escape_paths` with good-hub intermediate routing and loop erasure to construct a unit fractional path flow supported on simple paths of hop length at most `49316 * G.maxDegree * log |V| / β` with fractional edge load at most `6170 * log |V| / β` (`SimpleGraph.IsEdgeExpander.exists_hopBounded_partialMatching_unitFlow`), and rounds `⌈log |V|⌉₊` independent copies via `SimpleGraph.exists_paths_mem_support_edgeLoad_le` to obtain integral simple paths with hop length at most `49316 * G.maxDegree * log |V| / β` and total edge congestion at most `37024 * (log |V|) ^ 2 / β` (`SimpleGraph.IsEdgeExpander.exists_short_partialMatching_ceilLog_paths`).

**Main declarations**

- **Support-preserving integral rounding**: `SimpleGraph.exists_paths_mem_support_edgeLoad_le`.
- **Good-hub extraction and hop-bounded partial-matching routing**: `SimpleGraph.IsEdgeExpander.exists_good_hub_finset`, `SimpleGraph.IsEdgeExpander.exists_hopBounded_partialMatching_unitFlow`, `SimpleGraph.IsEdgeExpander.exists_short_partialMatching_ceilLog_paths`.

**Literature-linked results**

- *theorem, close match* — Support-preserving Raghavan-Thompson integral rounding, good-hub extraction, and logarithmic-hop fractional and integral partial-matching routing on edge expanders. (4 declarations; Kleinberg & Rubinfeld 2002; Raghavan & Thompson 1987; Linial, London & Rabinovich 1995)

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing*; [Dubhashi & Panconesi 2009](https://doi.org/10.1017/cbo9780511581274), *Concentration of Measure for the Analysis of Randomized Algorithms*; [Kleinberg & Rubinfeld 2002](https://doi.org/10.1109/sfcs.1996.548467), *Short paths in expander graphs*; [Raghavan & Thompson 1987](https://doi.org/10.1007/bf02579324), *Randomized rounding: A technique for provably good algorithms and algorithmic proofs*; [Linial, London & Rabinovich 1995](https://doi.org/10.1007/bf01200757), *The geometry of graphs and some of its algorithmic applications*


### Subdivided Expanders: Metric Scaling and Dvorak's Balanced-Separation Bound

`PaperLib.Combinatorics.ExpanderRouting.SubdivisionSeparator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ExpanderRouting/SubdivisionSeparator.lean) · 21 public theorems · 7 definitions · 1,252 lines

This module develops finite edge-finset subdivisions `SimpleGraph.subdivideEdgeFinsetGraph` and uniform `k`-subdivisions `SimpleGraph.uniformSubdivision` on top of `SimpleGraph.chainGraph`, establishing their exact vertex counts, degree preservation on branch vertices, shortest-walk metric scaling, and Dvorak's (2016) lower bound on `(2 / 3)`-balanced separations of subdivisions of cubic edge-expanders under standard Lean axioms:

1. **Finite edge-finset and uniform subdivisions**: defines `SimpleGraph.subdivideSrc`, `SimpleGraph.subdivideDst`, `SimpleGraph.subdivideEdgeFinsetGraph`, and `SimpleGraph.uniformSubdivision`, verifies `IsSimpleSubdivision`, and proves exact vertex-count and degree identities (including `2 |V(G')| = 2 |V(G)| + 3 |V(G)| (k - 1)` when `G` is cubic).
2. **Walk splitting and metric scaling**: proves `SimpleGraph.walk_inr_eq_of_mem_support`, exact branch-vertex distance scaling `d_{G'}(u, v) = k d_G(u, v)` (`SimpleGraph.edist_uniformSubdivision_inl_inl`, `SimpleGraph.dist_uniformSubdivision_inl_inl_of_reachable`), and nearest-branch distance bounds (`SimpleGraph.exists_endpoint_edist_le_half_inr`, `SimpleGraph.exists_branch_walk_length_le_half`).
3. **Dvorak's separation theorem (`SimpleGraph.IsEdgeExpander.balancedSeparation_subdivision_le`)**: proves that if `G'` is obtained from a cubic `α`-edge-expander `G` (`α > 0`) by subdividing each edge at most `m` times (`1 ≤ len e ≤ m + 1`), then every `(2 / 3)`-balanced separation `(A, B)` of `G'` satisfies `|A ∩ B| ≥ |V(G')| / (3 (1 + 3m / 2) (6 / α + 2))`, together with its specialization `SimpleGraph.IsEdgeExpander.balancedSeparation_uniformSubdivision_le` and concrete `K₄` / `K₂` witnesses.

**Main declarations**

- `SimpleGraph.subdivideSrc`, `SimpleGraph.subdivideDst`, `SimpleGraph.s_subdivideSrc_subdivideDst`, `SimpleGraph.subdivideSrc_adj_subdivideDst`, `SimpleGraph.subdivideSrc_ne_subdivideDst`, `SimpleGraph.isSimpleSubdivision_subdivideEdgeFinset`.
- `SimpleGraph.subdivideEdgeFinsetGraph`, `SimpleGraph.subdivideEdgeFinsetGraph_def`, `SimpleGraph.instDecidableRelSubdivideEdgeFinsetGraph`, `SimpleGraph.uniformSubdivision`, `SimpleGraph.uniformSubdivision_def`, `SimpleGraph.instDecidableRelUniformSubdivision`.
- `SimpleGraph.card_subdivideEdgeFinsetGraph`, `SimpleGraph.card_uniformSubdivision`, `SimpleGraph.two_mul_card_edgeFinset_of_isRegularOfDegree`, `SimpleGraph.card_uniformSubdivision_of_isRegularOfDegree_three`, `SimpleGraph.degree_subdivideEdgeFinsetGraph_inr`, `SimpleGraph.degree_subdivideEdgeFinsetGraph_inl`.
- `SimpleGraph.walk_inr_eq_of_mem_support`, `SimpleGraph.edist_uniformSubdivision_inl_inl`, `SimpleGraph.dist_uniformSubdivision_inl_inl_of_reachable`, `SimpleGraph.exists_endpoint_edist_le_half_inr`, `SimpleGraph.exists_branch_walk_length_le_half`.
- `SimpleGraph.IsEdgeExpander.balancedSeparation_subdivision_le`, `SimpleGraph.IsEdgeExpander.balancedSeparation_uniformSubdivision_le`, `SimpleGraph.uniformSubdivision_top_fin_four_witness`, `SimpleGraph.not_isBalancedSeparation_uniformSubdivision_top_fin_two_empty`.

**Literature-linked results**

- *theorem, close match* — Branch-vertex degree preservation, shortest-walk metric scaling, and Dvořák's lower bound on balanced separations of bounded subdivisions of cubic edge expanders. (21 declarations; Dvořák & Norin 2016; Hoory, Linial & Wigderson 2006)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Dvořák & Norin 2016](https://doi.org/10.1137/15m1017569), *Strongly Sublinear Separators and Polynomial Expansion*; [Hoory, Linial & Wigderson 2006](https://doi.org/10.1090/s0273-0979-06-01126-8), *Expander graphs and their applications*


### Unbalanced Bipartite Expanders and Sparse Non-Negative Recovery

`PaperLib.Combinatorics.ExpanderRouting.UnbalancedExpander` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ExpanderRouting/UnbalancedExpander.lean) · 26 public theorems · 8 definitions · 571 lines

This module defines $(\alpha, \delta)$-unbalanced bipartite expanders on finite bipartite graphs `BipartiteGraph A B` and establishes deterministic unique non-negative recovery for sparse vectors in the nullspace of matrices whose support bipartite graph is an unbalanced expander.

**Main declarations**

- `BipartiteGraph.topNeighborsFinset`, `BipartiteGraph.topDegree`: neighborhood and top degree of a top-part vertex in a finite bipartite graph.
- `BipartiteGraph.topNeighborSetFinset`, `BipartiteGraph.cutEdgeCount`: bottom neighborhood and incident cut-edge count of a subset of the top part.
- `BipartiteGraph.IsUnbalancedExpander`: $(\alpha, \delta)$-unbalanced bipartite expander predicate with top degrees bounded in `[dₗ, dᵤ]`.
- `BipartiteGraph.ofMatrixSupport`: the support bipartite graph on `n` and `m` induced by an `m × n` matrix.
- `BipartiteGraph.unique_nonneg_of_nullspace_negSupport_gt`: unique non-negative recovery when every nonzero nullspace vector has at least `k + 1` strictly negative coordinates.
- `BipartiteGraph.unique_nonneg_of_isUnbalancedExpander`: unique non-negative recovery for `k`-sparse non-negative vectors under $(\alpha, \delta)$-unbalanced expansion with `2 * (dₗ / dᵤ) * δ > √5 - 1` and `⌈(1 + (dₗ / dᵤ) * δ) * k⌉₊ ≤ α * |n|`.

**Literature-linked results**

- *theorem, close match* — Unique nonnegative sparse recovery from nullspace negative-support lower bounds and deterministic sparse nonnegative recovery for unbalanced expander measurement matrices. (26 declarations; Berinde, Gilbert, Indyk et al. 2008; Jafarpour, Xu, Hassibi & Calderbank 2009; Guruswami, Umans & Vadhan 2009)

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Berinde, Gilbert, Indyk et al. 2008](https://doi.org/10.1109/allerton.2008.4797639), *Combining geometry and combinatorics: A unified approach to sparse signal recovery*; [Guruswami, Umans & Vadhan 2009](https://doi.org/10.1145/1538902.1538904), *Unbalanced expanders and randomness extractors from Parvaresh-Vardy codes*; [Jafarpour, Xu, Hassibi & Calderbank 2009](https://doi.org/10.1109/tit.2009.2025528), *Efficient and Robust Compressed Sensing Using Optimized Expander Graphs*


