# Rainbow Connection

Area `PaperLib.Combinatorics.RainbowConnection` of DeepMind's PaperLib: 6 modules, 138 public theorems, 19 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 108 | Rainbow Connectivity Refinements, Bounds, and Strong Rainbow Connection |
| `DegreeRegularity` | 15 | Regular Pairs, Szemerédi Equipartitions, and Komlós–Simonovits Degree-Form Regularity |
| `Dirac` | 3 | Dirac Minimum-Degree Bound for Rainbow Connection |
| `Extremal` | 5 | Extremal Rainbow Connection Bounds: Matchings, Diameter, and Connectors |
| `ModifiedRegularity` | 4 | Modified Degree-Form Regularity Lemma Without Exceptional Set |
| `TreesCycles` | 3 | Rainbow Connection Numbers of Cycles and Tree Characterization |

### Rainbow Connectivity Refinements, Bounds, and Strong Rainbow Connection

`PaperLib.Combinatorics.RainbowConnection.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RainbowConnection/Basic.lean) · 108 public theorems · 10 definitions · 1,263 lines

Flags: 1 formalization caveat

This module develops foundational structural properties of rainbow connectivity and strong rainbow connectivity (rainbow diameter) on simple graphs, building on `PaperLib.Combinatorics.EdgeColoring.RainbowBounds` and `PaperLib.Combinatorics.SimpleGraph.GeodesicTransversal`:

1. **Geodesic walk extensions**: minimum-length walk characterization (`PaperLib.SimpleGraph.Walk.isGeodesic_iff_forall_le`), single-edge geodesics (`PaperLib.SimpleGraph.Walk.isGeodesic_toWalk`), length-$2$ common-neighbor geodesics (`PaperLib.SimpleGraph.Walk.IsGeodesic.eq_two_of_common_adj`), isomorphism equivalence (`PaperLib.SimpleGraph.Walk.isGeodesic_map_iff`), and `Walk.copy` transport (`PaperLib.SimpleGraph.Walk.isGeodesic_copy`).
2. **Pairwise and palette-restricted rainbow connectivity** (`PaperLib.SimpleGraph.RainbowConnectedPair`, `PaperLib.SimpleGraph.RainbowConnectedPairIn`) and **coloring refinements** (`PaperLib.SimpleGraph.EdgeLabeling.IsColorRefinement`), establishing that refining an edge coloring preserves rainbow walks, rainbow-connected vertex pairs, and rainbow-connected colorings.
3. **Diameter lower bound and order upper bound**: `G.ediam ≤ G.rainbowConnectionNumber`, and `G.rainbowConnectionNumber ≤ Fintype.card V - 1` for every finite connected graph `G` via one-vertex connected-subset extension (`PaperLib.SimpleGraph.isKRainbowConnected_induce_insert_of_adj`).
4. **Strongly rainbow-connected colorings** (`PaperLib.SimpleGraph.IsStrongRainbowConnectedColoring`, with alias `PaperLib.SimpleGraph.IsStrongRainbowColoring`): an edge labeling `c : G.EdgeLabeling α` is strongly rainbow-connected if every pair of distinct vertices is joined by a walk that is both geodesic and rainbow, yielding connectivity, injective-coloring sufficiency on preconnected graphs, complete-graph evaluations, injective color relabeling, and isomorphism invariance.
5. **Strong rainbow connection number / rainbow diameter** (`PaperLib.SimpleGraph.IsKStrongRainbowConnected`, `PaperLib.SimpleGraph.strongRainbowConnectionNumber`, with alias `PaperLib.SimpleGraph.rainbowDiameter`): `ℕ∞`-valued infimum $\mathrm{src}(G) = \mathrm{rd}(G) = \inf \{k \in \mathbb{N} \mid$ $G$ is $k$-strongly-rainbow-connected$\}$, establishing palette monotonicity, $\mathrm{rc}(G) \le \mathrm{src}(G)$, threshold equivalences, `0`/`1`/`⊤` characterizations, the finite edge-count bound $\mathrm{src}(G) \le |E(G)|$, and isomorphism invariance.
6. **Two-color and diameter-$2$ characterizations**: characterizes `G.IsKRainbowConnected 2` via opposite-colored $2$-paths between distinct non-adjacent vertex pairs, proves `PaperLib.SimpleGraph.IsKStrongRainbowConnected G 2 ↔ G.IsKRainbowConnected 2` and `G.rainbowConnectionNumber = 2 ↔ PaperLib.SimpleGraph.strongRainbowConnectionNumber G = 2`, and gives the $3$-color diameter-$2$ criterion (`PaperLib.SimpleGraph.isKStrongRainbowConnected_three_of_edist_le_two`).
7. **Exact witnesses and separations**: $\mathrm{src}(P_3) = 2$, $\mathrm{src}(C_5) = 3$, $\mathrm{src}(\bot) = \top$ on `Fin 2`, and `[Nontrivial]` separation witnesses including a rainbow non-geodesic walk on `cycleGraph 5`.

**Main definitions**

- `PaperLib.SimpleGraph.RainbowConnectedPair`, `PaperLib.SimpleGraph.RainbowConnectedPairIn`, `PaperLib.SimpleGraph.EdgeLabeling.IsColorRefinement`
- `PaperLib.SimpleGraph.IsStrongRainbowConnectedColoring`, `PaperLib.SimpleGraph.IsStrongRainbowColoring`
- `PaperLib.SimpleGraph.IsKStrongRainbowConnected`, `PaperLib.SimpleGraph.strongRainbowConnectionNumber`, `PaperLib.SimpleGraph.rainbowDiameter`

**Main results**

- `PaperLib.SimpleGraph.Walk.isGeodesic_iff_forall_le`, `PaperLib.SimpleGraph.Walk.isGeodesic_toWalk`, `PaperLib.SimpleGraph.Walk.IsGeodesic.eq_two_of_common_adj`, `PaperLib.SimpleGraph.Walk.isGeodesic_map_iff`, `PaperLib.SimpleGraph.Walk.isGeodesic_copy`
- `PaperLib.SimpleGraph.Walk.IsRainbow.of_isColorRefinement`, `PaperLib.SimpleGraph.IsRainbowConnectedColoring.of_isColorRefinement`
- `PaperLib.SimpleGraph.ediam_le_rainbowConnectionNumber`, `PaperLib.SimpleGraph.Connected.diam_le_toNat_rainbowConnectionNumber`, `PaperLib.SimpleGraph.isKRainbowConnected_induce_insert_of_adj`, `PaperLib.SimpleGraph.Connected.isKRainbowConnected_add_compl_ncard`, `PaperLib.SimpleGraph.Connected.isKRainbowConnected_card_sub_one`, `PaperLib.SimpleGraph.Connected.rainbowConnectionNumber_le_card_sub_one`
- `PaperLib.SimpleGraph.IsStrongRainbowConnectedColoring.isRainbowConnectedColoring`, `PaperLib.SimpleGraph.Preconnected.isStrongRainbowConnectedColoring_of_injective`, `PaperLib.SimpleGraph.Iso.isStrongRainbowConnectedColoring_pullback_iff`
- `PaperLib.SimpleGraph.rainbowConnectionNumber_le_strongRainbowConnectionNumber`, `PaperLib.SimpleGraph.rainbowConnectionNumber_le_rainbowDiameter`, `PaperLib.SimpleGraph.strongRainbowConnectionNumber_le_iff_isKStrongRainbowConnected`, `PaperLib.SimpleGraph.rainbowDiameter_le_iff_isKStrongRainbowConnected`, `PaperLib.SimpleGraph.Preconnected.strongRainbowConnectionNumber_le_ncard_edgeSet`, `PaperLib.SimpleGraph.Preconnected.rainbowDiameter_le_ncard_edgeSet`, `PaperLib.SimpleGraph.Iso.strongRainbowConnectionNumber_eq`, `PaperLib.SimpleGraph.strongRainbowConnectionNumber_eq_one_iff`
- `PaperLib.SimpleGraph.isKRainbowConnected_two_iff_forall_common_adj`, `PaperLib.SimpleGraph.isKStrongRainbowConnected_two_iff_isKRainbowConnected_two`, `PaperLib.SimpleGraph.strongRainbowConnectionNumber_eq_two_iff_rainbowConnectionNumber_eq_two`, `PaperLib.SimpleGraph.rainbowConnectionNumber_eq_two_iff_rainbowDiameter_eq_two`, `PaperLib.SimpleGraph.isKStrongRainbowConnected_three_of_edist_le_two`, `PaperLib.SimpleGraph.strongRainbowConnectionNumber_le_three_of_edist_le_two`
- `PaperLib.SimpleGraph.strongRainbowConnectionNumber_pathGraph_three`, `PaperLib.SimpleGraph.strongRainbowConnectionNumber_cycleGraph_five`, `PaperLib.SimpleGraph.strongRainbowConnectionNumber_bot_fin_two`, `PaperLib.SimpleGraph.exists_nontrivial_walk_isRainbow_not_isGeodesic`

**Literature-linked results**

- *theorem, close match* — Geodesic characterizations, preservation of rainbow connectivity under color refinements, bounds diam(G) &lt;= rc(G) &lt;= src(G) = rd(G) &lt;= |E(G)|, spanning-tree order upper bound, equality src(K_n) = 1, two-color non-adjacent characterizations including rc(G) = 2 &lt;-> src(G) = 2, and exact evaluations on P_3, C_5, and edgeless graphs. (108 declarations; Chartrand, Johns, McKeon & Zhang 2008; Caro, Lev, Roditty et al. 2008)

**Sources**: [Li & Sun 2012](https://doi.org/10.1007/978-1-4614-3119-0), *Rainbow Connections of Graphs*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Chartrand, Johns, McKeon & Zhang 2008](https://doi.org/10.21136/mb.2008.133947), *Rainbow connection in graphs*; [Caro, Lev, Roditty et al. 2008](https://doi.org/10.37236/781), *On Rainbow Connection*


### Regular Pairs, Szemerédi Equipartitions, and Komlós–Simonovits Degree-Form Regularity

`PaperLib.Combinatorics.RainbowConnection.DegreeRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RainbowConnection/DegreeRegularity.lean) · 15 public theorems · 2 definitions · 1,072 lines

This module develops the non-strict `ε`-regular pair API (`|d(A', B') - d(A, B)| ≤ ε`), derives the indexed equipartition formulation of Szemerédi's Regularity Lemma, and proves a general two-parameter Komlós–Simonovits degree-form Regularity Lemma together with its canonical single-parameter specialization:

1. **Non-strict `ε`-regular pairs (`SimpleGraph.IsRegularPair`)**: symmetry, parameter monotonicity, bridge from Mathlib's strict `SimpleGraph.IsUniform`, empty-interedge regularity, rectangle discrepancy `|#(G.interedges A' B') - d(A, B) #A' #B'| ≤ ε #A #B`, and hereditary regularity on large subclusters `V_a ⊆ U_a, V_b ⊆ U_b`.
2. **Indexed Szemerédi Regularity Lemma (`SimpleGraph.exists_regular_equipartition`)**: for every `ε > 0` and `K ≥ 1`, sufficiently large finite graphs admit an equipartition `P : Fin k → Finset V` (`K ≤ k ≤ N`) with at most `ε * k.choose 2` irregular unordered pairs.
3. **Two-parameter and canonical Komlós–Simonovits Degree-Form Regularity Lemma (`SimpleGraph.exists_two_param_degree_regular_partition`, `SimpleGraph.exists_degree_form_regular_partition`)**: produces an exceptional set `V₀` (`#V₀ ≤ μ * n`), equal-sized independent parts `P 1, ..., P k` (`#(P i) = ℓ`), and a spanning subgraph `G' ≤ G` in which all pairs `(P i, P j)` are `μ`-regular with density `0` or `≥ d₀` and every vertex `v ∈ V` satisfies `(G.degree v : ℝ) - γ * n < G'.degree v`.

**Main declarations**

- `SimpleGraph.IsRegularPair`, `SimpleGraph.IsRegularPair.symm`, `SimpleGraph.IsRegularPair.mono`, `SimpleGraph.IsUniform.isRegularPair`, `SimpleGraph.isRegularPair_of_interedges_empty`, `SimpleGraph.IsRegularPair.abs_card_interedges_sub_le`, `SimpleGraph.IsRegularPair.subcluster_isRegularPair`, `SimpleGraph.IsUniform.subcluster_isRegularPair`, `SimpleGraph.card_interedges_eq_sum_neighborFinset_inter`.
- `SimpleGraph.exists_regular_equipartition`.
- `SimpleGraph.ksCleanedSubgraph`, `SimpleGraph.ks_clean_card_bounds`, `SimpleGraph.ks_cleaned_partition_spec`.
- `SimpleGraph.exists_two_param_degree_regular_partition`.
- `SimpleGraph.exists_degree_form_regular_partition`.

**Literature-linked results**

- *theorem, close match* — Subcluster inheritance and edge-discrepancy bounds for regular pairs, indexed Szemerédi regular equipartitions, and the two-parameter and single-parameter Komlós-Simonovits degree-form Regularity Lemma. (15 declarations; Alon, Duke, Lefmann et al. 1994; Komlós, Sárközy & Szemerédi 1997; Krivelevich & Yuster 2009)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Alon, Duke, Lefmann et al. 1994](https://doi.org/10.1006/jagm.1994.1005), *The Algorithmic Aspects of the Regularity Lemma*; [Komlós, Sárközy & Szemerédi 1997](https://doi.org/10.1007/bf01196135), *Blow-up Lemma*; [Krivelevich & Yuster 2009](https://doi.org/10.1002/jgt.20418), *The rainbow connection of a graph is (at most) reciprocal to its minimum degree*


### Dirac Minimum-Degree Bound for Rainbow Connection

`PaperLib.Combinatorics.RainbowConnection.Dirac` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RainbowConnection/Dirac.lean) · 3 public theorems · 2 definitions · 659 lines

This module proves the unconditional Dirac minimum-degree bound for rainbow connectivity: every finite simple graph `G` on `n` vertices whose minimum degree is at least `n / 2` satisfies `G.rainbowConnectionNumber ≤ 3` (and is connected whenever `V` is nonempty).

**Main results**

- `PaperLib.SimpleGraph.connected_of_half_card_le_degree`: nonempty finite graphs with `|V| ≤ 2 * δ(G)` are connected.
- `PaperLib.SimpleGraph.rainbowConnectionNumber_le_three_of_half_card_le_degree`: unconditional `rc(G) ≤ 3` under `∀ v, Fintype.card V ≤ 2 * G.degree v`.
- `PaperLib.SimpleGraph.rainbowConnectionNumber_le_three_of_half_card_le_degree_real`: real-threshold corollary under `∀ v, (Fintype.card V : ℝ) / 2 ≤ (G.degree v : ℝ)`.

**Literature-linked results**

- *theorem, close match* — Connectivity and unconditional upper bound of 3 on the rainbow connection number of finite graphs whose minimum degree is at least half the vertex count. (3 declarations; Caro, Lev, Roditty et al. 2008; Krivelevich & Yuster 2009; Chandran, Das, Rajendraprasad & Varma 2011)

**Sources**: [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Caro, Lev, Roditty et al. 2008](https://doi.org/10.37236/781), *On Rainbow Connection*; [Krivelevich & Yuster 2009](https://doi.org/10.1002/jgt.20418), *The rainbow connection of a graph is (at most) reciprocal to its minimum degree*; [Chandran, Das, Rajendraprasad & Varma 2011](https://doi.org/10.1002/jgt.20643), *Rainbow connection number and connected dominating sets*


### Extremal Rainbow Connection Bounds: Matchings, Diameter, and Connectors

`PaperLib.Combinatorics.RainbowConnection.Extremal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RainbowConnection/Extremal.lean) · 5 public theorems · 0 definitions · 478 lines

This module establishes reusable extremal bounds for rainbow connectivity on finite simple graphs:

1. **Greedy bipartite matching density bound**: every bipartite edge set `H.interedges A B` contains a matching `M ⊆ H.interedges A B` satisfying `(#(H.interedges A B) : ℝ) ≤ (#M : ℝ) * (#A + #B)`, hence `γ * #A * #B / (#A + #B) ≤ #M` whenever `#(H.interedges A B) ≥ γ * #A * #B`.
2. **Minimum-degree diameter bound**: every finite connected graph `G` on `n` vertices with minimum degree at least `ε * n` (`0 < ε`) satisfies `(G.diam : ℝ) < 3 / ε`.
3. **Partition `(a, b)`-rainbow connector bound**: if `V` is covered by `k ≥ 1` nonempty parts each internally both `a`-rainbow (`{0, 1, 2, 3}`) and `b`-rainbow (`{4, 5, 6, 7}`) connected under an `8`-edge-coloring of a connected graph `G`, recoloring a connector edge set of size at most `(k - 1) * G.diam` with fresh colors yields `G.rainbowConnectionNumber ≤ (k - 1) * G.diam + 8`.

**Main results**

- `PaperLib.SimpleGraph.exists_bipartite_matching_mul_le`, `PaperLib.SimpleGraph.exists_bipartite_matching_div_le`
- `PaperLib.SimpleGraph.Connected.diam_lt_three_div_of_minDegree`
- `PaperLib.SimpleGraph.exists_connector_refinement_of_ab_rainbow`, `PaperLib.SimpleGraph.rainbowConnectionNumber_le_of_partition_ab_rainbow`

**Literature-linked results**

- *theorem, close match* — Greedy bipartite matching density lower bound, inverse-minimum-degree diameter bound, and the two-palette partition connector upper bound on the rainbow connection number. (5 declarations; Krivelevich & Yuster 2009; Caro, Lev, Roditty et al. 2008; Chandran, Das, Rajendraprasad & Varma 2011)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Krivelevich & Yuster 2009](https://doi.org/10.1002/jgt.20418), *The rainbow connection of a graph is (at most) reciprocal to its minimum degree*; [Caro, Lev, Roditty et al. 2008](https://doi.org/10.37236/781), *On Rainbow Connection*; [Chandran, Das, Rajendraprasad & Varma 2011](https://doi.org/10.1002/jgt.20643), *Rainbow connection number and connected dominating sets*


### Modified Degree-Form Regularity Lemma Without Exceptional Set

`PaperLib.Combinatorics.RainbowConnection.ModifiedRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RainbowConnection/ModifiedRegularity.lean) · 4 public theorems · 2 definitions · 748 lines

This module proves the modified degree-form Regularity Lemma for finite graphs of linear minimum degree (`∀ v, ε * n ≤ G.degree v`): by invoking the two-parameter Komlós–Simonovits degree-form Regularity Lemma (`SimpleGraph.exists_two_param_degree_regular_partition`) with a refined regularity/remainder parameter `μ ≪ min(ε, 1/10) ^ 8` and redistributing the exceptional set `V₀` via fiberwise round-robin across dense partner clusters `g(f(v))`, one obtains an exceptional-free partition `P'' : Fin k → Finset V` and spanning subgraph `G'' ≤ G` satisfying:

1. `K ≤ k ≤ N`,
2. `(1 - ε) * (n / k) ≤ #(P'' i) ≤ (1 + ε ^ 3) * (n / k)` for every `i : Fin k`,
3. every `P'' i` is independent in `G''`,
4. every pair `(P'' i, P'' j)` is `(ε ^ 3)`-regular in `G''` with density either `0` or at least `ε / 16`,
5. every vertex `v ∈ P'' i` has at least `(ε / 2) * #(P'' j)` neighbors in `G''` inside some other cluster `P'' j` (`j ≠ i`).

**Main declarations**

- `SimpleGraph.modPartnerSet`, `SimpleGraph.modCleanedSubgraph`, `SimpleGraph.modPartnerSet_and_dense_cluster`, `SimpleGraph.modified_regular_of_redistribution`.
- `SimpleGraph.exists_modified_degree_regular_partition`: modified degree-form Regularity Lemma eliminating the exceptional set under minimum degree `≥ ε * n`.

**Literature-linked results**

- *theorem, exact match* — Krivelevich-Yuster modified degree-form Regularity Lemma eliminating the exceptional vertex set in graphs of linear minimum degree. (4 declarations; Krivelevich & Yuster 2009; Komlós, Sárközy & Szemerédi 1997)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Spencer 1994](https://doi.org/10.1137/1.9781611970074), *Ten Lectures on the Probabilistic Method*; [Krivelevich & Yuster 2009](https://doi.org/10.1002/jgt.20418), *The rainbow connection of a graph is (at most) reciprocal to its minimum degree*; [Komlós, Sárközy & Szemerédi 1997](https://doi.org/10.1007/bf01196135), *Blow-up Lemma*


### Rainbow Connection Numbers of Cycles and Tree Characterization

`PaperLib.Combinatorics.RainbowConnection.TreesCycles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RainbowConnection/TreesCycles.lean) · 3 public theorems · 3 definitions · 664 lines

This module computes the exact rainbow connection number of every cycle graph `cycleGraph k` (`1` for `k = 3`, and `⌈k / 2⌉ = (k + 1) / 2` for `k ≥ 4`) and proves the extremal characterization that a finite connected simple graph `G` on `n` vertices satisfies `rc(G) = n - 1` if and only if `G` is a tree (`G.IsTree`).

**Main results**

- `PaperLib.SimpleGraph.rainbowConnectionNumber_cycleGraph_three`: `(cycleGraph 3).rainbowConnectionNumber = 1`.
- `PaperLib.SimpleGraph.rainbowConnectionNumber_cycleGraph`: for `4 ≤ k`, `(cycleGraph k).rainbowConnectionNumber = ((k + 1) / 2 : ℕ)`.
- `PaperLib.SimpleGraph.Connected.rainbowConnectionNumber_eq_card_sub_one_iff_isTree`: for finite connected `G`, `G.rainbowConnectionNumber = (Fintype.card V - 1 : ℕ) ↔ G.IsTree`.

**Literature-linked results**

- *theorem, exact match* — Exact evaluation of the rainbow connection number on all cycle graphs and characterization of trees as the connected graphs achieving order minus one. (3 declarations; Chartrand, Johns, McKeon & Zhang 2008; Schiermeyer 2009)

**Sources**: [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chartrand, Johns, McKeon & Zhang 2008](https://doi.org/10.21136/mb.2008.133947), *Rainbow connection in graphs*; [Schiermeyer 2009](https://doi.org/10.1007/978-3-642-10217-2_42), *Rainbow Connection in Graphs with Minimum Degree Three*


