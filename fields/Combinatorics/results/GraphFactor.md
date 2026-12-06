# Graph Factor

Area `PaperLib.Combinatorics.GraphFactor` of DeepMind's PaperLib: 34 modules, 1,006 public theorems, 170 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AmahashiBlowup` | 20 | Variable-Capacity Amahashi Blow-Up Graph and $(0, h)$-Parity Factor Theorem |
| `BipartiteFactor` | 12 | Bipartite Multigraph $(g, f)$-Factor and $f$-Factor Criteria |
| `BridgelessCubic` | 11 | Petersen's 1-Factor Theorem for Bridgeless Cubic Graphs |
| `CubicMatching` | 11 | Schönberger's 2-Edge Avoidance Theorem for Bridgeless Cubic Graphs |
| `FactorCriticality` | 16 | $k$-Factor-Critical and Fractional $k$-Factor-Critical Graphs |
| `FractionalFactor` | 33 | Fractional Graph Factors and $ID$-Factor-Critical Graphs |
| `FractionalMatching` | 20 | Fractional Perfect Matchings and the Isolated-Vertex Criterion |
| `FractionalMatching/Basic` | 81 | Fractional Matchings and Fractional Matching Numbers of Finite Simple Graphs |
| `FractionalMatching/Berge` | 46 | Half-Integrality of Fractional Matchings and the Fractional Berge–Tutte Formula |
| `KFactor` | 10 | $k$-Factors and Tutte's $k$-Factor Criterion |
| `KanoFactor` | 8 | Kano's Component-Regular `{k - 1, k}`-Factor Theorem on Odd-Regular Graphs |
| `KanoLeafBlock` | 14 | Bridgeless Leaf-Block Extraction and Kano's Pending-Bridge Factor Lemmas |
| `KanoMatsuda` | 6 | Kano–Matsuda Characterization of Partial Parity $(g, f)$-Factors |
| `KanoMatsudaBlowup` | 24 | Kano–Matsuda Blow-Up Graph for Partial Parity $(g, f)$-Factors |
| `KanoMatsumura` | 24 | Kano–Matsumura Characterization of the $k$-Strong Parity Property |
| `LovaszBarrier` | 4 | Barrier Decomposition and Lovász's Sufficiency Bridge on Multigraphs |
| `LovaszBlowup` | 9 | Symmetric Twin-Copy Blow-Up Graph and Gallai–Edmonds Barrier Reduction |
| `LovaszFactor` | 8 | Lovász's $(g, f)$-Factor Theorem, Tutte's $f$-Factor Theorem, and Witnesses |
| `LovaszGadget` | 22 | Lovász's Gadget Graph for Multigraph Parity `(g, f)`-Factors |
| `LovaszOddComponents` | 52 | Cross-Edge Counts, Deleted-Vertex Components, and $(g, f)$-Odd Components |
| `LovaszParityFactor` | 65 | Lovász's Parity $(g, f)$-Factor Theorem and Tutte's Multigraph $f$-Factor Theorem |
| `LovaszViolator` | 4 | Minimal Tutte Violator Reduction for Lovász's Gadget Graph |
| `Multigraph` | 82 | Multigraph $(g, f)$-Factors, Petersen's $2$-Factorability Theorem, and Cross-Set Edge Calculus |
| `OreEquivalences` | 11 | Six-Way Ore Equivalences for Bipartite Multigraph `f`-Factors |
| `OreFactor` | 24 | Ore's Bipartite $(f, f)$-Factor Theorem |
| `ParityFactor` | 108 | Parity Factors, Strong Parity Properties, and Deleted-Vertex Components |
| `PartialParityClamping` | 10 | Clamping Reduction for Partial Parity $(g, f)$-Factor Bounds |
| `PartialParityFactor` | 43 | Partial Parity $(g, f)$-Factors, Deficit Function $\delta_G(A, B)$, Necessity, and Duality |
| `Petersen` | 15 | Petersen's Two-Factorization Theorem and Almost-Regular Spanning Subgraphs |
| `PetersenTwoFactor` | 59 | Component-Regular Factors, Permutation Factors, and Petersen's 2-Factor Theorem |
| `SetFactor` | 48 | Multigraph Set-Factors, Spanning $f'$-Trees, and Hamiltonian Path Reduction |
| `SimpleBipartite` | 15 | Bipartite `(g, f)`-Factor Criteria on `SimpleGraph (X ⊕ Y)` |
| `TwoFactorDecomposition` | 24 | Petersen's 2-Factor Decomposition Theorem for Regular Multigraphs |
| `TwoMatching` | 67 | 2-Matchings, Contraction, Tutte–Berge Formula, and Generalized Cycles |

### Variable-Capacity Amahashi Blow-Up Graph and $(0, h)$-Parity Factor Theorem

`PaperLib.Combinatorics.GraphFactor.AmahashiBlowup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/AmahashiBlowup.lean) · 20 public theorems · 7 definitions · 986 lines

This module constructs the variable-capacity Amahashi blow-up graph $G^*_h$ associated to a simple graph $G$ on a vertex type $V$ and a capacity function $h : V \to \mathbb{N}$, establishes that every perfect matching of $G^*_h$ projects to a $(0, h)$-parity factor of $G$, reduces arbitrary Tutte violators of $G^*_h$ to fiber-saturated blow-up subsets $U_S$, bounds the odd-component count of $G^*_h - U_S$ by the $h$-odd component count of $G - S$, and deduces the Tutte-type characterization of $(0, h)$-parity factors on finite graphs.

**Main declarations**

- `SimpleGraph.HAmahashiVert`, `SimpleGraph.hAmahashiGraph`, `SimpleGraph.hAmahashiGraph_def`, `SimpleGraph.hAmahashiGraph_adj_inl_inl`, `SimpleGraph.hAmahashiGraph_adj_inl_inr`, `SimpleGraph.hAmahashiGraph_adj_inr_inl`, `SimpleGraph.hAmahashiGraph_adj_inr_inr`: vertex type and adjacency relation of the variable-capacity Amahashi blow-up graph $G^*_h$.
- `SimpleGraph.hAmahashiBlowupSet`, `SimpleGraph.hAmahashiBlowupSet_def`, `SimpleGraph.inl_mem_hAmahashiBlowupSet`, `SimpleGraph.inr_notMem_hAmahashiBlowupSet`, `SimpleGraph.ncard_hAmahashiBlowupSet`: fiber-saturated vertex blow-up set $U_S$ and its cardinality $\sum_{v \in S} h(v)$.
- `SimpleGraph.factorOfHAmahashiSubgraph`, `SimpleGraph.factorOfHAmahashiSubgraph_adj`, `SimpleGraph.factorOfHAmahashiSubgraph_le`: spanning subgraph of $G$ extracted from a subgraph of $G^*_h$ by retaining edges whose dart pairs are not matched to each other.
- `SimpleGraph.isZeroHParityFactor_factorOfHAmahashiSubgraph`: every perfect matching of $G^*_h$ induces a $(0, h)$-parity factor of $G$.
- `SimpleGraph.isTutteViolator_hAmahashiGraph_sdiff_inr`, `SimpleGraph.isTutteViolator_hAmahashiGraph_sdiff_inl`, `SimpleGraph.exists_isTutteViolator_hAmahashiBlowupSet`: single-vertex Tutte violator reduction to fiber-saturated blow-up sets $U_S$ with $h(v) > 0$ for all $v \notin S$.
- `SimpleGraph.oddComponentsCard_hAmahashiBlowupSet_le`: odd components of $G^*_h - U_S$ inject into $h$-odd components of $G - S$ whenever $h(v) > 0$ for all $v \notin S$.
- `SimpleGraph.hasZeroHParityFactor_of_forall_finset_oddHComponentsCard_le`: Tutte-type sufficiency criterion for the existence of a $(0, h)$-parity factor on a finite graph.
- Concrete `[Nontrivial]` positive and negative witnesses on `Fin 3`.

**Literature-linked results**

- *theorem, close match* — Proves that perfect matchings of the Amahashi blow-up graph project to (0, h)-parity factors, reduces Tutte violators to fiber-saturated subsets, and establishes the Tutte-type odd-component characterization of (0, h)-parity factors. (20 declarations; Amahashi 1985; Cui & Kano 1988; Tutte 1947; Lovász 1972)

**Sources**: [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Amahashi 1985](https://doi.org/10.1007/bf02582935), *On factors with all degrees odd*; [Cui & Kano 1988](https://doi.org/10.1002/jgt.3190120305), *Some results on odd factors of graphs*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-033-3), *A Short Proof of the Factor Theorem for Finite Graphs*; [Tutte 1947](https://doi.org/10.1112/jlms/s1-22.2.107), *The Factorization of Linear Graphs*; [Lovász 1972](https://doi.org/10.1007/bf01889919), *The factorization of graphs. II*


### Bipartite Multigraph $(g, f)$-Factor and $f$-Factor Criteria

`PaperLib.Combinatorics.GraphFactor.BipartiteFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/BipartiteFactor.lean) · 12 public theorems · 8 definitions · 974 lines

This module establishes the existence criteria for $(g, f)$-factors and $f$-factors on finite-edge bipartite multigraphs (`Graph α β` equipped with a displayed bipartition `G.IsBipartition X Y`, permitting parallel edges of arbitrary multiplicity):

1. the algebraic equivalence between the truncated cross-cut inequality `∑ x ∈ A, (g x - e_G({x}, Y \ B)) ≤ ∑ y ∈ B, f y` for all `A ⊆ X, B ⊆ Y` and the Cymer–Kano min-sum inequality `∑ x ∈ A, g x ≤ ∑ y ∈ Y, min (f y) (e_G({y}, A))` for all `A ⊆ X`;
2. the Cymer–Kano two-sided min-sum criterion (`Graph.IsBipartition.hasGFFactor_iff_cymer_kano`), proved via integer interval-excess feasibility (`TauCeti.ExcessIntervalFlow.nonempty_iff`) on the directed bipartite multiplicity network together with biadjacency spanning-subgraph realization;
3. the one-sided zero-lower-bound criterion (`Graph.IsBipartition.hasGFFactor_of_zero_right_iff` and `Graph.IsBipartition.hasGFFactor_of_zero_right_iff_sdiff`) when `g = 0` on `Y`;
4. the Folkman–Fulkerson and Heinrich–Hell–Kirkpatrick–Liu deleted-vertex criterion (`Graph.IsBipartition.hasGFFactor_iff_heinrich`, `Graph.IsBipartition.hasGFFactor_iff_heinrich_subset`, and the `[DecidableEq]`-free split form `Graph.IsBipartition.hasGFFactor_iff_heinrich_parts`);
5. Ore's bipartite $f$-factor theorem (`Graph.IsBipartition.hasFFactor_iff_ore`) together with non-degenerate `2 × 2` parallel-edge biadjacency multigraph benchmarks.

**Main declarations**

- `Graph.IsBipartition.forall_cut_le_iff_forall_sum_le_sum_min`, `Graph.IsBipartition.forall_cut_sdiff_le_iff_forall_sum_le_sum_min`: algebraic equivalence of the cross-cut inequality over `A ⊆ X, B ⊆ Y` and the min-sum inequality over `A ⊆ X`.
- `Graph.IsBipartition.hasGFFactor_of_zero_right_iff`, `Graph.IsBipartition.hasGFFactor_of_zero_right_iff_sdiff`: one-sided zero-lower-bound bipartite `(g, f)`-factor criterion when `g y = 0` for all `y ∈ Y`.
- `Graph.IsBipartition.hasGFFactor_iff_cymer_kano`: Cymer–Kano bipartite `(g, f)`-factor theorem.
- `Graph.IsBipartition.hasGFFactor_iff_heinrich`, `Graph.IsBipartition.hasGFFactor_iff_heinrich_subset`, `Graph.IsBipartition.hasGFFactor_iff_heinrich_parts`: Folkman–Fulkerson and Heinrich–Hell–Kirkpatrick–Liu deleted-vertex bipartite `(g, f)`-factor criteria.
- `Graph.IsBipartition.hasFFactor_iff_ore`: Ore's bipartite `f`-factor theorem.
- `Graph.hasGFFactor_ofBiadjMatrix_witness_fin2`, `Graph.not_hasGFFactor_ofBiadjMatrix_witness_fin2`, `Graph.not_hasFFactor_ofBiadjMatrix_unbalanced_fin2`: non-degenerate `2 × 2` parallel-edge biadjacency multigraph benchmarks (`edgeMultiplicity ≥ 2`).

**Literature-linked results**

- *theorem, close match* — Proves cut, min-sum, Heinrich-Hell-Kirkpatrick-Liu, and Ore existence criteria for (g, f)-factors and f-factors on finite-edge bipartite multigraphs via integer interval-excess flows, with sharpness witnesses. (12 declarations; Heinrich, Hell, Kirkpatrick & Liu 1990; Anstee 1990; Dulmage & Mendelsohn 1958; Plummer 2007)

**Sources**: [Asratian, Denley & Häggkvist 1998](https://doi.org/10.1017/cbo9780511984068), *Bipartite Graphs and their Applications*; [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Heinrich, Hell, Kirkpatrick & Liu 1990](https://doi.org/10.1016/0012-365x(90)90387-w), *A simple existence criterion for (g &lt; f)-factors*; [Anstee 1990](https://doi.org/10.1016/0166-218x(90)90126-w), *Simplified existence theorems for (g, f)-factors*; [Dulmage & Mendelsohn 1958](https://doi.org/10.4153/cjm-1958-052-0), *Coverings of Bipartite Graphs*; [Plummer 2007](https://doi.org/10.1016/j.disc.2005.11.059), *Graph factors and factorization: 1985-2003: A survey*


### Petersen's 1-Factor Theorem for Bridgeless Cubic Graphs

`PaperLib.Combinatorics.GraphFactor.BridgelessCubic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/BridgelessCubic.lean) · 11 public theorems · 2 definitions · 453 lines

This module proves Petersen's classical 1891 1-factor theorem: every finite bridgeless $3$-regular (cubic) simple graph admits a perfect matching (`1`-factor), and the complementary spanning subgraph obtained by deleting a `1`-factor is a `2`-factor.

**Main declarations**

- `SimpleGraph.exists_isPerfectMatching_of_isRegularOfDegree_three`: Petersen's 1891 1-factor theorem — every finite bridgeless `3`-regular simple graph admits a `Subgraph` perfect matching, proved via Tutte's theorem (`SimpleGraph.tutte`) and odd-component cut-edge parity.
- `SimpleGraph.exists_isOneFactor_of_isRegularOfDegree_three`: every finite bridgeless `3`-regular simple graph admits a `(1, 1)`-parity factor (`SimpleGraph.HasGFParityFactor`).
- `SimpleGraph.isGFParityFactor_two_deleteEdges_of_isOneFactor_of_isRegularOfDegree_three`, `SimpleGraph.exists_twoFactor_of_isOneFactor_of_isRegularOfDegree_three`, `SimpleGraph.exists_oneFactor_and_twoFactor_of_isRegularOfDegree_three`: deleting a `1`-factor from a `3`-regular simple graph leaves a `(2, 2)`-parity factor (`2`-factor) whose supremum with the `1`-factor recovers the ambient graph.
- `SimpleGraph.not_isBridge_top_fin_four`, `SimpleGraph.exists_isPerfectMatching_top_fin_four`, `SimpleGraph.hasGFParityFactor_one_top_fin_four`: concrete positive witnesses on `K₄`.
- `SimpleGraph.not_hasGFParityFactor_one_sylvesterCubicGraph`, `SimpleGraph.not_exists_isPerfectMatching_sylvesterCubicGraph`, `SimpleGraph.exists_isBridge_sylvesterCubicGraph`: concrete sharpness witnesses on Sylvester's `16`-vertex `3`-regular bridged graph `SimpleGraph.sylvesterCubicGraph`.

**Literature-linked results**

- *theorem, close match* — Proves Petersen's 1-factor theorem and complementary 2-factor decomposition for finite bridgeless 3-regular simple graphs via Tutte's condition, together with Sylvester's 16-vertex bridged cubic counterexample. (11 declarations; Petersen 1891; Tutte 1947; Bollobás, Saito & Wormald 1985)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Petersen 1891](https://doi.org/10.1007/bf02392606), *Die Theorie der regulären graphs*; [Tutte 1947](https://doi.org/10.1112/jlms/s1-22.2.107), *The Factorization of Linear Graphs*; [Bollobás, Saito & Wormald 1985](https://doi.org/10.1002/jgt.3190090107), *Regular factors of regular graphs*


### Schönberger's 2-Edge Avoidance Theorem for Bridgeless Cubic Graphs

`PaperLib.Combinatorics.GraphFactor.CubicMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/CubicMatching.lean) · 11 public theorems · 0 definitions · 551 lines

This module proves Schönberger's (1934) $2$-edge avoidance strengthening of Petersen's (1891) $1$-factor theorem for finite bridgeless cubic simple graphs on canonical `Mathlib` `SimpleGraph` and `SimpleGraph.Subgraph.IsPerfectMatching` carriers via Tutte's $1$-factor theorem (`SimpleGraph.tutte`):

1. **Odd-regular parity**: every finite $d$-regular simple graph with $d$ odd has even vertex cardinality (`SimpleGraph.even_card_of_isRegularOfDegree_odd` and its decidability-free `Set.ncard` neighbor variant `SimpleGraph.even_card_of_forall_ncard_neighborSet_odd`).
2. **Schönberger's theorem (1934)**: every finite bridgeless $3$-regular simple graph admits a perfect matching avoiding any two prescribed vertex pairs `e₁, e₂ : Sym2 V` (`SimpleGraph.IsRegularOfDegree.exists_isPerfectMatching_deleteEdges_two` and `SimpleGraph.IsRegularOfDegree.exists_isPerfectMatching_avoiding_two`, together with decidability-free `Set.ncard` versions).
3. **Single-edge avoidance and Petersen's theorem (1891)**: every finite bridgeless $3$-regular simple graph admits a perfect matching avoiding any single prescribed vertex pair (`SimpleGraph.IsRegularOfDegree.exists_isPerfectMatching_avoiding_one`) and hence admits a perfect matching (`SimpleGraph.IsRegularOfDegree.exists_isPerfectMatching_of_bridgeless` and `SimpleGraph.exists_isPerfectMatching_of_bridgeless_of_ncard`).
4. **Positive and sharpness witnesses for two-edge avoidance**: the complete graph $K_4$ is bridgeless and $3$-regular and admits a perfect matching avoiding any two prescribed vertex pairs (`SimpleGraph.exists_isPerfectMatching_avoiding_two_top_fin_four`), while deleting the three edges incident to vertex `0` destroys all perfect matchings (`SimpleGraph.not_exists_isPerfectMatching_deleteEdges_three_top_fin_four`), demonstrating sharpness of the bound of two avoided edges in Schönberger's theorem.

**Main declarations**

- `SimpleGraph.even_card_of_isRegularOfDegree_odd`, `SimpleGraph.even_card_of_forall_ncard_neighborSet_odd`.
- `SimpleGraph.IsRegularOfDegree.exists_isPerfectMatching_deleteEdges_two`, `SimpleGraph.IsRegularOfDegree.exists_isPerfectMatching_avoiding_two`, `SimpleGraph.exists_isPerfectMatching_deleteEdges_two_of_ncard`, `SimpleGraph.exists_isPerfectMatching_avoiding_two_of_ncard`.
- `SimpleGraph.IsRegularOfDegree.exists_isPerfectMatching_avoiding_one`, `SimpleGraph.IsRegularOfDegree.exists_isPerfectMatching_of_bridgeless`, `SimpleGraph.exists_isPerfectMatching_of_bridgeless_of_ncard`.
- `SimpleGraph.exists_isPerfectMatching_avoiding_two_top_fin_four`, `SimpleGraph.not_exists_isPerfectMatching_deleteEdges_three_top_fin_four`.

**Literature-linked results**

- *theorem, close match* — Proves even vertex parity for odd-regular finite graphs and Schonberger's theorem that every finite bridgeless cubic simple graph admits a perfect matching avoiding any two prescribed edges, with sharpness for three deleted edges on K_4. (11 declarations; Petersen 1891; Tutte 1947; Bollobás, Saito & Wormald 1985; Plummer 2007)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Petersen 1891](https://doi.org/10.1007/bf02392606), *Die Theorie der regulären graphs*; [Tutte 1947](https://doi.org/10.1112/jlms/s1-22.2.107), *The Factorization of Linear Graphs*; [Bollobás, Saito & Wormald 1985](https://doi.org/10.1002/jgt.3190090107), *Regular factors of regular graphs*; [Plummer 2007](https://doi.org/10.1016/j.disc.2005.11.059), *Graph factors and factorization: 1985-2003: A survey*


### $k$-Factor-Critical and Fractional $k$-Factor-Critical Graphs

`PaperLib.Combinatorics.GraphFactor.FactorCriticality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/FactorCriticality.lean) · 16 public theorems · 6 definitions · 810 lines

This module develops $k$-factor-critical graphs (`SimpleGraph.IsKFactorCritical`) and fractional $k$-factor-critical graphs (`SimpleGraph.IsFractionalKFactorCritical`) on `SimpleGraph V`, proves their equivalence with `SimpleGraph.IsFactorCritical` at $k = 1$, establishes spanning-subgraph monotonicity and graph-isomorphism invariance, proves Favaron's odd-component characterization of $k$-factor-critical graphs via Tutte's theorem and Ma's isolated-vertex characterization of fractional $k$-factor-critical graphs via the Scheinerman–Ullman criterion, and constructs concrete `[Nontrivial]` witnesses separating the two notions.

**Main declarations**

- `SimpleGraph.IsKFactorCritical`, `SimpleGraph.isKFactorCritical_def`, `SimpleGraph.isKFactorCritical_iff`, `SimpleGraph.isKFactorCritical_one_iff_isFactorCritical`, `SimpleGraph.IsKFactorCritical.mono`, `SimpleGraph.Iso.isKFactorCritical_iff`: graphs $G$ of order $n > k$ such that $G - S$ admits a perfect matching for every $S \subseteq V$ of cardinality $k$.
- `SimpleGraph.IsFractionalKFactorCritical`, `SimpleGraph.isFractionalKFactorCritical_def`, `SimpleGraph.isFractionalKFactorCritical_iff`, `SimpleGraph.IsKFactorCritical.isFractionalKFactorCritical`, `SimpleGraph.IsFractionalKFactorCritical.mono`, `SimpleGraph.Iso.isFractionalKFactorCritical_iff`: graphs $G$ of order $n > k$ such that $G - S$ admits a fractional perfect matching for every $S \subseteq V$ of cardinality $k$.
- `SimpleGraph.Iso.oddComponents_ncard_eq`, `SimpleGraph.isKFactorCritical_iff_forall_oddComponents_le`: Favaron's characterization of $k$-factor-critical graphs ($k < n$): $n - k$ is even and $o(G - S) \le |S| - k$ for every $S \subseteq V$ with $|S| \ge k$.
- `SimpleGraph.isFractionalKFactorCritical_iff_forall_isolatedVertsCard_le`: Ma's characterization of fractional $k$-factor-critical graphs ($1 \le k \le n - 2$): $i(G - S) \le |S| - k$ for every $S \subseteq V$ with $|S| \ge k$.
- Concrete `[Nontrivial]` witnesses: `SimpleGraph.isKFactorCritical_top_fin_four`, `SimpleGraph.isFractionalKFactorCritical_join_one_two_triangles`, `SimpleGraph.not_isKFactorCritical_join_one_two_triangles`.

**Literature-linked results**

- *theorem, close match* — Establishes monotonicity, isomorphism invariance, Favaron's Tutte-type odd-component characterization of k-factor-critical graphs, the isolated-vertex characterization of fractional k-factor-critical graphs, and separating witnesses. (16 declarations; Favaron 1996; Tutte 1947; Pulleyblank 1987; Plummer 2007)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Favaron 1996](https://doi.org/10.7151/dmgt.1022), *On k-factor-critical graphs*; [Pulleyblank 1987](https://doi.org/10.1016/0166-218x(87)90053-9), *Fractional matchings and the Edmonds-Gallai theorem*; [Tutte 1947](https://doi.org/10.1112/jlms/s1-22.2.107), *The Factorization of Linear Graphs*; [Plummer 2007](https://doi.org/10.1016/j.disc.2005.11.059), *Graph factors and factorization: 1985-2003: A survey*


### Fractional Graph Factors and $ID$-Factor-Critical Graphs

`PaperLib.Combinatorics.GraphFactor.FractionalFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/FractionalFactor.lean) · 33 public theorems · 9 definitions · 1,195 lines

This module develops fractional $(g, f)$-factors, fractional $[a, b]$-factors, fractional $[a, b]$-deleted graphs, $ID$-factor-critical graphs, Anstee's fractional $(g, f)$-factor characterization, and Tutte's fractional $1$-factor theorem on simple graphs.

**Main declarations**

- `SimpleGraph.IsIDFactorCritical`, `SimpleGraph.isIDFactorCritical_def`, `SimpleGraph.isIDFactorCritical_iff`, `SimpleGraph.IsIDFactorCritical.mono`, `SimpleGraph.Iso.isIDFactorCritical_iff`, `SimpleGraph.IsIDFactorCritical.isFactorCritical_of_odd_card`, `SimpleGraph.isIDFactorCritical_iff_forall_indepSet_oddComponents_le`: $ID$-factor-critical graphs and their Tutte-type deleted-component characterization.
- `SimpleGraph.IsFractionalGFFactor`, `SimpleGraph.HasFractionalGFFactor`, `SimpleGraph.HasFractionalABFactor`, `SimpleGraph.IsFractionalABDeleted`: fractional $(g, f)$-factors, fractional $[a, b]$-factors, fractional $[a, b]$-deleted graphs, monotonicity, isomorphism invariance, and complete-graph sufficiency.
- `SimpleGraph.hasFractionalGFFactor_iff_forall_disjoint_finset`, `SimpleGraph.hasFractionalABFactor_iff_forall_disjoint_finset`, `SimpleGraph.hasFractionalABFactor_one_one_iff_forall_isolated_le`: Anstee's fractional $(g, f)$-factor theorem via linear programming duality and Tutte's fractional $1$-factor criterion.
- Concrete positive and negative witnesses on `Fin 3`, `Fin 4`, and `SimpleGraph.pathGraph`: `SimpleGraph.hasFractionalABFactor_top_fin_three`, `SimpleGraph.not_hasFractionalABFactor_one_pathGraph_three`, `SimpleGraph.isIDFactorCritical_top_fin_four`, `SimpleGraph.not_isIDFactorCritical_pathGraph_four`, `SimpleGraph.isFractionalABDeleted_one_one_top_fin_four`.

**Literature-linked results**

- *theorem, close match* — Proves the Tutte-type odd-component criterion for ID-factor-critical graphs, Anstee's disjoint-subset criterion for fractional (g, f)-factors and fractional [a, b]-factors, and the isolated-vertex criterion for fractional 1-factors. (33 declarations; Anstee 1990; Pulleyblank 1987; Bourjolly & Pulleyblank 1989; Plummer 2007)

**Sources**: [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Anstee 1990](https://doi.org/10.1016/0166-218x(90)90126-w), *Simplified existence theorems for (g, f)-factors*; [Favaron 1996](https://doi.org/10.7151/dmgt.1022), *On k-factor-critical graphs*; [Pulleyblank 1987](https://doi.org/10.1016/0166-218x(87)90053-9), *Fractional matchings and the Edmonds-Gallai theorem*; [Bourjolly & Pulleyblank 1989](https://doi.org/10.1016/0166-218x(92)90273-d), *König-Egerváry graphs, 2-bicritical graphs and fractional matchings*; [Plummer 2007](https://doi.org/10.1016/j.disc.2005.11.059), *Graph factors and factorization: 1985-2003: A survey*


### Fractional Perfect Matchings and the Isolated-Vertex Criterion

`PaperLib.Combinatorics.GraphFactor.FractionalMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/FractionalMatching.lean) · 20 public theorems · 6 definitions · 529 lines

Flags: 1 formalization caveat

This module develops fractional perfect matchings on finite simple graphs (`SimpleGraph.IsFractionalPerfectMatching` and `SimpleGraph.HasFractionalPerfectMatching`), isolated-vertex counts (`SimpleGraph.isolatedVerts` and `SimpleGraph.isolatedVertsCard`), bridges from integral perfect matchings, spanning-subgraph monotonicity, graph-isomorphism invariance, the Scheinerman–Ullman isolated-vertex characterization via Hall's marriage theorem on the bipartite double cover, and concrete `[Nontrivial]` witnesses on `Fin 3` and `Fin 4`.

**Main declarations**

- `SimpleGraph.IsFractionalPerfectMatching`, `SimpleGraph.isFractionalPerfectMatching_def`, `SimpleGraph.isFractionalPerfectMatching_iff`, `SimpleGraph.IsFractionalPerfectMatching.nonneg`, `SimpleGraph.IsFractionalPerfectMatching.le_one`, `SimpleGraph.IsFractionalPerfectMatching.sum_incident_eq_one`: edge weightings $h : E(G) \to [0, 1]$ summing to $1$ on the edges incident to every vertex.
- `SimpleGraph.HasFractionalPerfectMatching`, `SimpleGraph.hasFractionalPerfectMatching_def`, `SimpleGraph.hasFractionalPerfectMatching_iff`: existence of a fractional perfect matching on a finite simple graph.
- `SimpleGraph.isolatedVerts`, `SimpleGraph.isolatedVerts_def`, `SimpleGraph.mem_isolatedVerts_iff`, `SimpleGraph.isolatedVertsCard`, `SimpleGraph.isolatedVertsCard_def`, `SimpleGraph.isolatedVertsCard_eq_card_filter_degree_eq_zero`, `SimpleGraph.Iso.isolatedVertsCard_preimage`: isolated vertices and their cardinality, including deleted-vertex invariance under graph isomorphism.
- `SimpleGraph.HasFractionalPerfectMatching.of_isPerfectMatching`, `SimpleGraph.HasFractionalPerfectMatching.mono`, `SimpleGraph.Iso.hasFractionalPerfectMatching_iff`: integral-to-fractional bridge, spanning-subgraph monotonicity, and isomorphism invariance.
- `SimpleGraph.HasFractionalPerfectMatching.isolatedVertsCard_le`, `SimpleGraph.hasFractionalPerfectMatching_iff_forall_isolatedVertsCard_le`: Scheinerman–Ullman isolated-vertex criterion $G \text{ has a fractional perfect matching} \iff \forall S \subseteq V,\ i(G - S) \le |S|$.
- Concrete `[Nontrivial]` witnesses on `Fin 3` ($K_3$ admits a half-integral fractional perfect matching without an integral perfect matching) and `Fin 4` ($K_{1,3}$ fails the criterion).

**Literature-linked results**

- *theorem, close match* — Proves the isolated-vertex characterization of fractional perfect matchings via Hall's marriage theorem on the bipartite double cover, along with monotonicity, isomorphism invariance, and separating examples. (20 declarations; Pulleyblank 1987; Bourjolly & Pulleyblank 1989; Tutte 1947; Dulmage & Mendelsohn 1958)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Pulleyblank 1987](https://doi.org/10.1016/0166-218x(87)90053-9), *Fractional matchings and the Edmonds-Gallai theorem*; [Bourjolly & Pulleyblank 1989](https://doi.org/10.1016/0166-218x(92)90273-d), *König-Egerváry graphs, 2-bicritical graphs and fractional matchings*; [Tutte 1947](https://doi.org/10.1112/jlms/s1-22.2.107), *The Factorization of Linear Graphs*; [Dulmage & Mendelsohn 1958](https://doi.org/10.4153/cjm-1958-052-0), *Coverings of Bipartite Graphs*


### Fractional Matchings and Fractional Matching Numbers of Finite Simple Graphs

`PaperLib.Combinatorics.GraphFactor.FractionalMatching.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/FractionalMatching/Basic.lean) · 81 public theorems · 6 definitions · 1,134 lines

Flags: 2 formalization caveats

Foundational theory of fractional matchings, fractional matching numbers, and fractional perfect matchings on finite simple graphs `G : SimpleGraph V`, proved under standard Lean axioms. Edge and incident weight sums are defined on canonical `Sym2 V → ℝ` weight functions via `(Set.toFinite ...).toFinset` (reusing `SimpleGraph.totalEdgeWeight` from `PaperLib.Combinatorics.PlanarExtremal.EdgeWeights`) so that public signatures require `[Fintype V]` without `[DecidableEq V]` or `[DecidableRel G.Adj]`. We establish the weighted handshaking identity, bridges to `SimpleGraph.fractionalMatchingPolytope`, `PaperLib.SimpleGraph.incidentWeightSum` (`PaperLib.Combinatorics.SimpleGraph.FractionalBMatching.Basic`), `SimpleGraph.IsFractionalPerfectMatching` (`PaperLib.Combinatorics.GraphFactor.FractionalMatching`), and integral subgraph matchings (`SimpleGraph.Subgraph.IsMatching`), compactness of `SimpleGraph.fractionalMatchingPolytope` and attainment of `PaperLib.SimpleGraph.fractionalMatchingNumber`, functoriality under graph containment, isomorphism, induced subgraphs, and disjoint unions, and exact evaluations on cycle, complete, complete bipartite, and star graphs.

**Main declarations**

- **Edge and incident weight sums**: `PaperLib.SimpleGraph.totalEdgeWeight_congr`, `PaperLib.SimpleGraph.totalEdgeWeight_nonneg_of_mem_edgeSet`, `PaperLib.SimpleGraph.incidentEdgeWeight`, `PaperLib.SimpleGraph.incidentEdgeWeight_eq_sum_neighborSet`, `PaperLib.SimpleGraph.sum_incidentEdgeWeight_eq_two_mul_totalEdgeWeight`, `PaperLib.SimpleGraph.incidentEdgeWeight_eq_incidentWeightSum`.
- **Fractional matchings and polytope bridge**: `PaperLib.SimpleGraph.IsFractionalMatching`, `PaperLib.SimpleGraph.IsFractionalMatching.two_mul_totalEdgeWeight_le_card`, `PaperLib.SimpleGraph.IsFractionalMatching.totalEdgeWeight_le_half_card`, `PaperLib.SimpleGraph.restrictPairWeight`, `PaperLib.SimpleGraph.restrictPairWeight_mem_fractionalMatchingPolytope_iff`, `PaperLib.SimpleGraph.mem_fractionalMatchingPolytope_iff_isFractionalMatching`, `PaperLib.SimpleGraph.nonempty_fractionalMatchingPolytope`, `PaperLib.SimpleGraph.isCompact_fractionalMatchingPolytope`.
- **Fractional matching number and fractional perfect matchings**: `PaperLib.SimpleGraph.fractionalMatchingNumber`, `PaperLib.SimpleGraph.exists_isFractionalMatching_totalEdgeWeight_eq`, `PaperLib.SimpleGraph.fractionalMatchingNumber_nonneg`, `PaperLib.SimpleGraph.fractionalMatchingNumber_le_half_card`, `PaperLib.SimpleGraph.fractionalMatchingNumber_eq_zero_iff`, `PaperLib.SimpleGraph.one_le_fractionalMatchingNumber_of_adj`, `PaperLib.SimpleGraph.one_le_fractionalMatchingNumber_of_ne_bot`, `PaperLib.SimpleGraph.IsFractionalPerfectMatching`, `PaperLib.SimpleGraph.IsFractionalPerfectMatching.fractionalMatchingNumber_eq`, `PaperLib.SimpleGraph.exists_isFractionalPerfectMatching_iff_fractionalMatchingNumber_eq`, `PaperLib.SimpleGraph.isFractionalPerfectMatching_iff_eq_fractionalMatchingNumber`, `PaperLib.SimpleGraph.isFractionalPerfectMatching_iff_forall_incidentEdgeWeight_eq_one`, `PaperLib.SimpleGraph.isFractionalPerfectMatching_iff_restrictEdgeWeight`.
- **Graph operations and integral matching bridge**: `PaperLib.SimpleGraph.Copy.exists_isFractionalMatching_eq`, `PaperLib.SimpleGraph.IsContained.fractionalMatchingNumber_le`, `PaperLib.SimpleGraph.fractionalMatchingNumber_mono`, `PaperLib.SimpleGraph.Iso.fractionalMatchingNumber_eq`, `PaperLib.SimpleGraph.exists_isFractionalMatching_of_induce`, `PaperLib.SimpleGraph.fractionalMatchingNumber_induce_le`, `PaperLib.SimpleGraph.fractionalMatchingNumber_sum`, `PaperLib.SimpleGraph.Subgraph.edgeIndicator`, `PaperLib.SimpleGraph.Subgraph.IsMatching.isFractionalMatching_edgeIndicator`, `PaperLib.SimpleGraph.Subgraph.IsMatching.card_edgeSet_le_fractionalMatchingNumber`, `PaperLib.SimpleGraph.Subgraph.IsMatching.two_mul_card_edgeSet_eq_card_verts`, `PaperLib.SimpleGraph.Subgraph.IsPerfectMatching.isFractionalPerfectMatching_edgeIndicator`, `PaperLib.SimpleGraph.Subgraph.IsPerfectMatching.fractionalMatchingNumber_eq`.
- **Exact evaluations and concrete witnesses**: `PaperLib.SimpleGraph.fractionalMatchingNumber_cycleGraph`, `PaperLib.SimpleGraph.fractionalMatchingNumber_top_of_two_le`, `PaperLib.SimpleGraph.fractionalMatchingNumber_top_of_card_le_one`, `PaperLib.SimpleGraph.fractionalMatchingNumber_completeBipartiteGraph`, `PaperLib.SimpleGraph.fractionalMatchingNumber_starGraph`, `PaperLib.SimpleGraph.isFractionalPerfectMatching_k3HalfMatching`, `PaperLib.SimpleGraph.not_isFractionalMatching_const_one_top_fin_three`, `PaperLib.SimpleGraph.exists_isFractionalMatching_not_isFractionalPerfectMatching_top_fin_three`, `PaperLib.SimpleGraph.not_exists_isFractionalPerfectMatching_bot_fin_two`.

**Literature-linked results**

- *theorem, close match* — Establishes the weighted handshaking identity, nonemptiness, compactness, and equivalence with the fractional matching polytope, compact attainment of the fractional matching number, fractional perfect matching characterizations, functoriality under subgraph containment, isomorphism, and disjoint unions, and evaluations on complete, bipartite, star, and cycle graphs. (81 declarations; Pulleyblank 1987; Bourjolly & Pulleyblank 1989; Nemhauser & Trotter 1975; Edmonds 1965)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Pulleyblank 1987](https://doi.org/10.1016/0166-218x(87)90053-9), *Fractional matchings and the Edmonds-Gallai theorem*; [Bourjolly & Pulleyblank 1989](https://doi.org/10.1016/0166-218x(92)90273-d), *König-Egerváry graphs, 2-bicritical graphs and fractional matchings*; [Nemhauser & Trotter 1975](https://doi.org/10.1007/bf01580444), *Vertex packings: Structural properties and algorithms*; [Edmonds 1965](https://doi.org/10.4153/cjm-1965-045-4), *Paths, Trees, and Flowers*


### Half-Integrality of Fractional Matchings and the Fractional Berge–Tutte Formula

`PaperLib.Combinatorics.GraphFactor.FractionalMatching.Berge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/FractionalMatching/Berge.lean) · 46 public theorems · 1 definitions · 990 lines

Half-integrality, bipartite double-cover duality, and the fractional Berge–Tutte theorem for finite simple graphs `G : SimpleGraph V`. All public definitions and theorems require at most `[Fintype V]` without `[DecidableEq V]` or `[DecidableRel G.Adj]`.

**Main declarations**

- **Isolated-vertex counting**: `SimpleGraph.Iso.isolatedVertsCard_eq`, `SimpleGraph.mem_isolatedFinset_iff`, `SimpleGraph.isolatedVertsCard_eq_isolatedCount`, `SimpleGraph.isolatedVertsCard_eq_card_isolatedFinset`, `SimpleGraph.isolatedVertsCard_le_card`, `SimpleGraph.isolatedVertsCard_top_of_two_le`, `SimpleGraph.isolatedVertsCard_top_of_card_le_one`, `SimpleGraph.isolatedVertsCard_ne_card_sub_one`, `SimpleGraph.isolatedVertsCard_induce_compl_eq_card`, `SimpleGraph.isolatedVertsCard_induce_compl_le`, `SimpleGraph.isolatedVertsCard_induce_compl_empty`.
- **Integral matchings, vertex-cover duality, and König's min-max theorem**: `SimpleGraph.Subgraph.IsMatching.card_edgeSet_le_matchingNumber`, `SimpleGraph.exists_isMatching_card_edgeSet_eq_matchingNumber`, `SimpleGraph.matchingNumber_le_iff_forall_isMatching`, `SimpleGraph.matchingNumber_le_fractionalMatchingNumber`, `SimpleGraph.IsFractionalMatching.totalEdgeWeight_le_card_of_isVertexCover`, `SimpleGraph.fractionalMatchingNumber_le_card_of_isVertexCover`, `SimpleGraph.IsBipartiteWith.matchingNumber_eq_card_sub_deficiency`, `SimpleGraph.IsBipartiteWith.fractionalMatchingNumber_eq_matchingNumber`, `SimpleGraph.IsBipartiteWith.vertexCoverNum_eq_matchingNumber`, `SimpleGraph.IsBipartite.fractionalMatchingNumber_eq_matchingNumber`, `SimpleGraph.IsBipartite.vertexCoverNum_eq_matchingNumber`.
- **Half-integrality, double-cover duality, and the fractional Berge–Tutte theorem**: `SimpleGraph.IsHalfIntegralFractionalMatching`, `SimpleGraph.isHalfIntegralFractionalMatching_iff`, `SimpleGraph.isHalfIntegralFractionalMatching_restrictPairWeight_iff`, `SimpleGraph.Subgraph.IsMatching.isHalfIntegralFractionalMatching_edgeIndicator`, `SimpleGraph.two_mul_totalEdgeWeight_le_card_sub_isolatedVertsCard_add_card`, `SimpleGraph.fractionalMatchingNumber_le_of_set`, `SimpleGraph.exists_isHalfIntegralFractionalMatching_totalEdgeWeight_eq`, `SimpleGraph.exists_isFractionalMatching_totalEdgeWeight_eq`, `SimpleGraph.exists_isPerfectFractionalMatching_iff_fractionalMatchingNumber_eq`, `SimpleGraph.exists_isPerfectFractionalMatching_iff_hasFractionalPerfectMatching`, `SimpleGraph.hasFractionalPerfectMatching_iff_fractionalMatchingNumber_eq`, `SimpleGraph.two_mul_fractionalMatchingNumber_eq_matchingNumber_bipartiteDoubleCover`, `SimpleGraph.vertexCoverNum_bipartiteDoubleCover_eq_matchingNumber`, `SimpleGraph.exists_nat_two_mul_fractionalMatchingNumber`, `SimpleGraph.exists_int_two_mul_fractionalMatchingNumber`, `SimpleGraph.exists_finset_two_mul_fractionalMatchingNumber_eq`, `SimpleGraph.fractionalMatchingNumber_eq_berge`, `SimpleGraph.exists_isPerfectFractionalMatching_iff_forall_isolatedVertsCard_le`.
- **Concrete benchmark witnesses**: `SimpleGraph.isolatedVertsCard_induce_compl_starGraph_fin_four_singleton`, `SimpleGraph.matchingNumber_lt_fractionalMatchingNumber_top_fin_three`, `SimpleGraph.exists_isPerfectFractionalMatching_not_isHalfIntegral_top_fin_four`.

**Literature-linked results**

- *theorem, close match* — Proves Konig's min-max identity for bipartite graphs, half-integral attainment of the fractional matching number via the bipartite double cover, and the fractional Berge-Tutte isolated-vertex formula. (46 declarations; Pulleyblank 1987; Bourjolly & Pulleyblank 1989; Nemhauser & Trotter 1975; Dulmage & Mendelsohn 1958)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Pulleyblank 1987](https://doi.org/10.1016/0166-218x(87)90053-9), *Fractional matchings and the Edmonds-Gallai theorem*; [Bourjolly & Pulleyblank 1989](https://doi.org/10.1016/0166-218x(92)90273-d), *König-Egerváry graphs, 2-bicritical graphs and fractional matchings*; [Nemhauser & Trotter 1975](https://doi.org/10.1007/bf01580444), *Vertex packings: Structural properties and algorithms*; [Dulmage & Mendelsohn 1958](https://doi.org/10.4153/cjm-1958-052-0), *Coverings of Bipartite Graphs*


### $k$-Factors and Tutte's $k$-Factor Criterion

`PaperLib.Combinatorics.GraphFactor.KFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/KFactor.lean) · 10 public theorems · 4 definitions · 1,446 lines

Flags: 1 formalization caveat

This module develops $k$-factor existence (`SimpleGraph.HasKFactor`) on simple graphs and proves Tutte's $k$-factor criterion via the Tutte dart blow-up graph.

**Main declarations**

- `SimpleGraph.HasKFactor`, `SimpleGraph.hasKFactor_def`, `SimpleGraph.hasKFactor_iff`, `SimpleGraph.HasKFactor.mono`, `SimpleGraph.Iso.hasKFactor_iff`, `SimpleGraph.even_card_mul_of_hasKFactor`: existence of $k$-factors, ambient-graph monotonicity, isomorphism invariance, and the parity constraint on $k|V|$.
- `SimpleGraph.oddKTutteCount`, `SimpleGraph.oddKTutteCount_def`, `SimpleGraph.exists_disjoint_finset_of_not_hasKFactor`: Tutte's $k$-factor criterion for $k \ge 1$ on finite graphs.
- Concrete positive and negative witnesses on `Fin 3` and `Fin 4`: `SimpleGraph.hasKFactor_one_top_fin_four`, `SimpleGraph.not_hasKFactor_one_top_fin_three`, `SimpleGraph.not_hasKFactor_one_star_fin_four`.

**Literature-linked results**

- *theorem, close match* — Proves monotonicity, isomorphism invariance, vertex-degree parity necessity, and Tutte's disjoint-subset criterion for k-factors via the dart blow-up reduction. (10 declarations; Tutte 1954; Tutte 1947; Lovász 1970; Plummer 2007)

**Sources**: [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-033-3), *A Short Proof of the Factor Theorem for Finite Graphs*; [Tutte 1947](https://doi.org/10.1112/jlms/s1-22.2.107), *The Factorization of Linear Graphs*; [Lovász 1970](https://doi.org/10.1016/s0021-9800(70)80033-3), *Subgraphs with prescribed valencies*; [Plummer 2007](https://doi.org/10.1016/j.disc.2005.11.059), *Graph factors and factorization: 1985-2003: A survey*


### Kano's Component-Regular `{k - 1, k}`-Factor Theorem on Odd-Regular Graphs

`PaperLib.Combinatorics.GraphFactor.KanoFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/KanoFactor.lean) · 8 public theorems · 2 definitions · 693 lines

This module proves Mikio Kano's component-regular `{k - 1, k}`-factor theorem (1986): every finite `(2 * r + 1)`-regular simple graph (`0 < r`) admits a component-regular `{k - 1, k}`-factor for every integer `k` satisfying `0 < k` and `3 * k ≤ 2 * (2 * r + 1)`.

**Main declarations**

- `SimpleGraph.exists_pendingBridge_subgraph_middle_band`: pending-bridge spanning-subgraph decomposition for finite graphs with `H.degree x + p x = R` in the middle band `R ≤ 3 * d ≤ 2 * R`.
- `SimpleGraph.exists_isComponentRegularFactor_kano_middle_band`: middle-band case of Kano's theorem (`R ≤ 3 * d ≤ 2 * R`).
- `SimpleGraph.exists_isComponentRegularFactor_kano`: Kano's full component-regular `{k - 1, k}`-factor theorem on finite `(2 * r + 1)`-regular graphs for `0 < r`, `0 < k`, and `3 * k ≤ 2 * (2 * r + 1)`.
- `SimpleGraph.exists_isComponentRegularFactor_two_three_of_isRegularOfDegree_odd`: specialization to component-regular `{2, 3}`-factors of `(2 * r + 1)`-regular graphs for `2 ≤ r`.
- `SimpleGraph.exists_isComponentRegularFactor_two_three_top_fin_six`, `SimpleGraph.exists_isComponentRegularFactor_two_three_top_fin_twelve`, `SimpleGraph.exists_isComponentRegularFactor_one_two_cubic_fin_sixteen`, `SimpleGraph.not_exists_isComponentRegularFactor_four_five_top_fin_four`: concrete examples on `K₆`, `K₁₂`, the `16`-vertex Petersen–Sylvester cubic graph with three bridges, and `K₄`.

**Literature-linked results**

- *theorem, close match* — Proves Kano's theorem that every finite (2r + 1)-regular simple graph with r >= 1 admits a component-regular {k - 1, k}-factor whenever 0 &lt; k and 3k &lt;= 2(2r + 1), combining pending-bridge leaf-block induction with Petersen 2-factor peeling. (8 declarations; Kano 1986; Bollobás, Saito & Wormald 1985; Tutte 1954; Plummer 2007)

**Sources**: [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Kano 1986](https://doi.org/10.1016/0095-8956(86)90025-0), *Factors of regular graphs*; [Bollobás, Saito & Wormald 1985](https://doi.org/10.1002/jgt.3190090107), *Regular factors of regular graphs*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-033-3), *A Short Proof of the Factor Theorem for Finite Graphs*; [Plummer 2007](https://doi.org/10.1016/j.disc.2005.11.059), *Graph factors and factorization: 1985-2003: A survey*


### Bridgeless Leaf-Block Extraction and Kano's Pending-Bridge Factor Lemmas

`PaperLib.Combinatorics.GraphFactor.KanoLeafBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/KanoLeafBlock.lean) · 14 public theorems · 1 definitions · 999 lines

Flags: 1 formalization caveat

This module develops two structural ingredients for Kano's component-regular `{k - 1, k}`-factor theorem on odd-regular graphs:

1. **Minimal bridgeless leaf-block extraction** (`SimpleGraph.exists_bridgeless_leafBlock_of_isBridge`): every finite connected simple graph containing a bridge admits a nonempty proper vertex subset `B` whose induced subgraph `H.induce B` is connected and bridgeless and is joined to `Bᶜ` by a unique cross-edge.
2. **Middle-band pending-bridge `(g, f)`-factor and `2m`-factor lemmas** on finite connected bridgeless simple graphs `B` with `Odd R`, `Odd d`, `3 ≤ d`, and `R ≤ 3 * d ≤ 2 * R` (`SimpleGraph.hasGFFactor_pendingBridge_closed`, `SimpleGraph.hasGFFactor_pendingBridge_leaf_unused_pos`, `SimpleGraph.exists_isKFactor_pendingBridge_leaf_zero`, `SimpleGraph.hasGFFactor_pendingBridge_leaf_used`).

**Main declarations**

- `SimpleGraph.orderedEdgeCount_eq_one_iff`, `SimpleGraph.one_le_orderedEdgeCount_compl_of_connected`, `SimpleGraph.isBridge_of_orderedEdgeCount_compl_eq_one`, `SimpleGraph.two_le_orderedEdgeCount_compl_of_bridgeless`: cross-edge cut bounds for connected and bridgeless graphs.
- `SimpleGraph.exists_bridgeless_leafBlock_of_isBridge`, `SimpleGraph.ncard_neighborSet_induce_of_unique_cross_edge`: minimal bridgeless leaf-block extraction and induced neighborhood-cardinality splitting across a unique boundary bridge.
- `SimpleGraph.pendingBridgeUsedCap`, `SimpleGraph.hasGFFactor_pendingBridge_closed`, `SimpleGraph.hasGFFactor_pendingBridge_leaf_unused_pos`, `SimpleGraph.exists_isKFactor_pendingBridge_leaf_zero`, `SimpleGraph.hasGFFactor_pendingBridge_leaf_used`: Lovász and Tutte existence lemmas for closed blocks and leaf blocks with unused or used boundary bridges.

**Literature-linked results**

- *theorem, close match* — Proves minimal bridgeless leaf-block extraction in finite connected graphs with a bridge together with Kano's middle-band pending-bridge (g, f)-factor and even factor existence lemmas. (14 declarations; Kano 1986; Bollobás, Saito & Wormald 1985; Lovász 1970; Tutte 1954)

**Sources**: [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Kano 1986](https://doi.org/10.1016/0095-8956(86)90025-0), *Factors of regular graphs*; [Bollobás, Saito & Wormald 1985](https://doi.org/10.1002/jgt.3190090107), *Regular factors of regular graphs*; [Lovász 1970](https://doi.org/10.1016/s0021-9800(70)80033-3), *Subgraphs with prescribed valencies*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-033-3), *A Short Proof of the Factor Theorem for Finite Graphs*


### Kano–Matsuda Characterization of Partial Parity $(g, f)$-Factors

`PaperLib.Combinatorics.GraphFactor.KanoMatsuda` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/KanoMatsuda.lean) · 6 public theorems · 8 definitions · 1,295 lines

This module completes the proof of the Kano–Matsuda partial parity $(g, f)$-factor theorem. Given a finite simple graph $G = (V, E)$, a parity-constrained subset $W \subseteq V$, and integer degree bounds $g, f : V \to \mathbb{Z}$ with $g \le f$ on $V$ and $g \equiv f \pmod{2}$ on $W$, it proves that every optimal Tutte violator of the Kano–Matsuda blow-up graph $G^*$ yields disjoint subsets $A, B \subseteq V$ with $\delta_G(A, B) < 0$. Combining Tutte's $1$-factor theorem with the blow-up projection (`PaperLib.Combinatorics.GraphFactor.KanoMatsudaBlowup`), the clamping reduction (`PaperLib.Combinatorics.GraphFactor.PartialParityClamping`), and the necessity theorem (`PaperLib.Combinatorics.GraphFactor.PartialParityFactor`) establishes the full Kano–Matsuda equivalence under standard Lean axioms.

**Main declarations**

- `SimpleGraph.exists_partialParityDelta_lt_zero_of_forall_not_isPerfectMatching`: reduction from nonexistence of a perfect matching in $G^*$ to $\delta_G(A, B) < 0$.
- `SimpleGraph.hasPartialParityFactor_of_clamped_forall_partialParityDelta_nonneg`: Kano–Matsuda sufficiency criterion for clamped natural bounds $0 \le g \le f \le d_G$.
- `SimpleGraph.hasPartialParityFactor_iff_forall_partialParityDelta_nonneg`: full Kano–Matsuda characterization of partial parity $(g, f)$-factors for integer bounds $g \le f$ with $g \equiv f \pmod{2}$ on $W$.
- Concrete positive and negative witnesses on `Fin 3`.

**Literature-linked results**

- *theorem, close match* — Establishes the Kano-Matsuda necessary and sufficient deficit condition for partial parity (g, f)-factors on finite simple graphs by combining optimal Tutte-violator extraction on the blow-up graph with degree-bound clamping. (6 declarations; Lovász 1972; Cui & Kano 1988; Amahashi 1985; Plummer 2007)

**Sources**: [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Lovász 1972](https://doi.org/10.1007/bf01889919), *The factorization of graphs. II*; [Cui & Kano 1988](https://doi.org/10.1002/jgt.3190120305), *Some results on odd factors of graphs*; [Amahashi 1985](https://doi.org/10.1007/bf02582935), *On factors with all degrees odd*; [Plummer 2007](https://doi.org/10.1016/j.disc.2005.11.059), *Graph factors and factorization: 1985-2003: A survey*


### Kano–Matsuda Blow-Up Graph for Partial Parity $(g, f)$-Factors

`PaperLib.Combinatorics.GraphFactor.KanoMatsudaBlowup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/KanoMatsudaBlowup.lean) · 24 public theorems · 4 definitions · 456 lines

This module constructs the Kano–Matsuda blow-up graph $G^*$ associated to a locally finite simple graph $G$ on a vertex type $V$, a parity-constrained subset $W \subseteq V$, and natural degree bounds $g, f : V \to \mathbb{N}$. It proves that $|V(G^*)|$ is even when $g \le f \le d_G$ and the parity-adjustment vertex is included iff $\sum_v g(v)$ is odd, and that every perfect matching of $G^*$ projects to a partial parity $(g, f)$-factor of $G$ with respect to $W$.

**Main declarations**

- `SimpleGraph.KMBlowupVert`, `SimpleGraph.kmBlowupVertEquiv`: vertex type of $G^*$ and its explicit sum decomposition.
- `SimpleGraph.kmBlowupGraph`, `SimpleGraph.kmBlowupGraph_def`, `SimpleGraph.kmBlowupGraph_adj_*`: adjacency relation and `@[simp]` API of $G^*$.
- `SimpleGraph.even_card_kmBlowupVert`: parity condition ensuring $|V(G^*)|$ is even.
- `SimpleGraph.factorOfKMBlowupSubgraph`, `SimpleGraph.factorOfKMBlowupSubgraph_def`, `SimpleGraph.factorOfKMBlowupSubgraph_adj`, `SimpleGraph.factorOfKMBlowupSubgraph_le`, `SimpleGraph.isPartialParityFactor_factorOfKMBlowupSubgraph`: extraction of a partial parity $(g, f)$-factor from a perfect matching of $G^*$.
- Concrete cardinality and perfect-matching examples on `Fin 2` and `Fin 3`.

**Literature-linked results**

- *theorem, close match* — Proves adjacency characterizations, even vertex-count parity of the blow-up graph, and projection of every perfect matching of G* to a partial parity (g, f)-factor. (24 declarations; Tutte 1954; Lovász 1972; Cui & Kano 1988; Amahashi 1985)

**Sources**: [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-033-3), *A Short Proof of the Factor Theorem for Finite Graphs*; [Lovász 1972](https://doi.org/10.1007/bf01889919), *The factorization of graphs. II*; [Cui & Kano 1988](https://doi.org/10.1002/jgt.3190120305), *Some results on odd factors of graphs*; [Amahashi 1985](https://doi.org/10.1007/bf02582935), *On factors with all degrees odd*


### Kano–Matsumura Characterization of the $k$-Strong Parity Property

`PaperLib.Combinatorics.GraphFactor.KanoMatsumura` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/KanoMatsumura.lean) · 24 public theorems · 2 definitions · 894 lines

Flags: 1 formalization caveat

This module establishes the Kano–Matsumura characterization of finite graphs with the $k$-strong parity property via deleted-vertex component counts and vertex degrees.

**Main declarations**

- `SimpleGraph.HasKStrongParityProperty.componentsCard_add_mul_card_le`, `SimpleGraph.HasKStrongParityProperty.componentsCard_add_mul_le`, `SimpleGraph.HasKStrongParityProperty.componentsCard_le_sum_degree_sub_mul_card_add_one`, `SimpleGraph.HasKStrongParityProperty.componentsCard_le_sum_degree_sub_mul_add_one`: necessity of the Kano–Matsumura inequality for any `k : ℕ` and any finite graph `G`.
- `SimpleGraph.le_degree_of_forall_componentsCard_le`, `SimpleGraph.kStrongParityCap`, `SimpleGraph.isKStrongParitySubgraph_sdiff_of_isZeroHParityFactor`, `SimpleGraph.even_sum_kStrongParityCap`, `SimpleGraph.oddHComponentsCard_modEq_sum`, `SimpleGraph.oddHComponentsCard_kStrongParityCap_le_sum`: minimum-degree consequence, complementary capacity $h(w) = d_G(w) - k + \mathbf{1}_{w \in X}$, parity congruence between $h$-odd components and $\sum_{v \in S} h(v)$, and reduction to $(0, h)$-parity factors.
- `SimpleGraph.hasKStrongParityProperty_of_forall_finset_componentsCard_add_mul_le`, `SimpleGraph.hasKStrongParityProperty_iff_forall_finset_componentsCard_add_mul_le`, `SimpleGraph.hasKStrongParityProperty_iff_forall_finset_componentsCard_le`, `SimpleGraph.hasKStrongParityProperty_iff_forall_componentsCard_le`: the Kano–Matsumura characterization of `SimpleGraph.HasKStrongParityProperty`.
- `SimpleGraph.exists_nonempty_finset_componentsCard_add_mul_ge_of_not_hasKStrongParityProperty`, `SimpleGraph.exists_nonempty_finset_componentsCard_ge_of_not_hasKStrongParityProperty`, `SimpleGraph.exists_nonempty_finset_componentsCard_ge_sub_mul_of_not_hasKStrongParityProperty`, `SimpleGraph.exists_nonempty_finset_componentsCard_ge_mul_of_not_hasKStrongParityProperty`: nonempty violating-subset extraction for connected graphs without the $k$-strong parity property.
- Concrete `[Nontrivial]` positive and negative witnesses on `Fin 6` and `Fin 4`.

**Literature-linked results**

- *theorem, close match* — Proves the deleted-vertex component-count characterization of the k-strong parity property for even k >= 2 via complementary reduction to the Amahashi (0, h)-parity factor criterion. (24 declarations; Cui & Kano 1988; Amahashi 1985; Lovász 1972; Plummer 2007)

**Sources**: [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Cui & Kano 1988](https://doi.org/10.1002/jgt.3190120305), *Some results on odd factors of graphs*; [Amahashi 1985](https://doi.org/10.1007/bf02582935), *On factors with all degrees odd*; [Lovász 1972](https://doi.org/10.1007/bf01889919), *The factorization of graphs. II*; [Plummer 2007](https://doi.org/10.1016/j.disc.2005.11.059), *Graph factors and factorization: 1985-2003: A survey*


### Barrier Decomposition and Lovász's Sufficiency Bridge on Multigraphs

`PaperLib.Combinatorics.GraphFactor.LovaszBarrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/LovaszBarrier.lean) · 4 public theorems · 4 definitions · 1,472 lines

This module completes the Tutte-gadget reduction for Lovász's parity `(g, f)`-factor theorem on finite multigraphs (allowing loops and parallel edges) under standard Lean axioms. Starting from a reduced Tutte violator `U` of `Graph.lovaszGadgetGraph G o g f` (from `LovaszViolator`), we construct disjoint vertex subsets `S, T : Finset V(G)` and classify every connected component of `lovaszGadgetGraph G o g f - U` into:

- singleton independent-fiber components over `T` (contributing `∑ v ∈ T, g v` odd components),
- even-order clique components over `T` of size `f v - g v ≡ 0 [MOD 2]`,
- singleton `(S, T)` cross-dart components (contributing `G.betweenEdgeCount S' T'` odd components),
- size-`2` opposite-dart components inside `S`, and
- residual `W`-components in `1`-to-`1` correspondence with connected components `C` of `G - (S ∪ T)`, whose vertex parity matches `∑_{v ∈ C} f v + e_G(V(C), T) [MOD 2]`.

**Main declarations**

- `Graph.exists_lovaszViolator_of_isTutteViolator`: extracts disjoint `S, T : Finset V(G)` with negative Lovász margin from any Tutte violator of `Graph.lovaszGadgetGraph G o g f` whenever `g ≤ f` and `g ≡ f [MOD 2]`.
- `Graph.exists_isSpanningSubgraph_degree_bounds_of_lovasz`: constructs a spanning subgraph `F ≤s G` satisfying `g v ≤ F.degree v.1 ≤ f v` and `F.degree v.1 ≡ f v [MOD 2]` from Lovász's non-negative margin condition on every finite multigraph `G` with `g ≤ f` and `g ≡ f [MOD 2]`.
- `Graph.banana_satisfiesLovaszGFCondition_iff`, `Graph.hasGFParityFactor_of_lovasz_banana`: concrete parallel-edge `Graph.banana` sufficiency and threshold witnesses.

**Literature-linked results**

- *theorem, close match* — Completes the barrier component classification on Lovasz's gadget graph to extract a Lovasz (S, T)-violator from any reduced Tutte violator, establishing sufficiency for multigraph parity (g, f)-factors. (4 declarations; Lovász 1972; Lovász 1970; Tutte 1954; Edmonds 1965)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Lovász 1972](https://doi.org/10.1007/bf01889919), *The factorization of graphs. II*; [Lovász 1970](https://doi.org/10.1016/s0021-9800(70)80033-3), *Subgraphs with prescribed valencies*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-033-3), *A Short Proof of the Factor Theorem for Finite Graphs*; [Edmonds 1965](https://doi.org/10.4153/cjm-1965-045-4), *Paths, Trees, and Flowers*


### Symmetric Twin-Copy Blow-Up Graph and Gallai–Edmonds Barrier Reduction

`PaperLib.Combinatorics.GraphFactor.LovaszBlowup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/LovaszBlowup.lean) · 9 public theorems · 7 definitions · 1,355 lines

This module constructs the symmetric twin-copy blow-up graph (`SimpleGraph.LovaszBlowupVert`, `SimpleGraph.lovaszBlowupGraph`), proves that a perfect matching in $G^*$ projects to a $(g, f)$-factor of $G$, reduces arbitrary Tutte violators of $G^*$ via the Gallai–Edmonds decomposition to $(S, T)$-barrier blow-up sets (`SimpleGraph.lovaszBlowupSet`), and bounds the odd-component count of $G^* - U_{S, T}$ by Lovász's expression.

**Main declarations**

- `SimpleGraph.LovaszBlowupVert`, `SimpleGraph.lovaszBlowupGraph`, `SimpleGraph.lovaszBlowupGraph_def`, `SimpleGraph.lovaszBlowupGraph_adj_inl_inl`, `SimpleGraph.lovaszBlowupGraph_adj_inl_inr`, `SimpleGraph.lovaszBlowupGraph_adj_inr_inl`, `SimpleGraph.lovaszBlowupGraph_adj_inr_inr`: vertex type and adjacency of the symmetric twin-copy blow-up graph $G^*$ associated to `G` and `(g, f)`.
- `SimpleGraph.lovaszBlowupSet`, `SimpleGraph.ncard_lovaszBlowupSet`, `SimpleGraph.hasGFFactor_of_maxMatchedOn_lovaszBlowupGraph_eq`, `SimpleGraph.exists_disjoint_isTutteViolator_lovaszBlowupSet`, `SimpleGraph.oddComponents_lovaszBlowupSet_le`: matching-to-factor projection, Gallai–Edmonds barrier reduction, and odd-component region bound.

**Literature-linked results**

- *theorem, close match* — Proves that fiber-saturating matchings in the twin-copy blow-up graph project to (g, f)-factors and uses Gallai-Edmonds barrier structure to reduce Tutte violators to disjoint (S, T)-barrier sets. (9 declarations; Lovász 1970; Lovász 1972; Tutte 1954; Edmonds 1965)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Lovász 1970](https://doi.org/10.1016/s0021-9800(70)80033-3), *Subgraphs with prescribed valencies*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-033-3), *A Short Proof of the Factor Theorem for Finite Graphs*; [Lovász 1972](https://doi.org/10.1007/bf01889919), *The factorization of graphs. II*; [Edmonds 1965](https://doi.org/10.4153/cjm-1965-045-4), *Paths, Trees, and Flowers*


### Lovász's $(g, f)$-Factor Theorem, Tutte's $f$-Factor Theorem, and Witnesses

`PaperLib.Combinatorics.GraphFactor.LovaszFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/LovaszFactor.lean) · 8 public theorems · 0 definitions · 310 lines

This module assembles the necessity criterion (`PaperLib.Combinatorics.GraphFactor.LovaszOddComponents`) and the symmetric twin-copy blow-up reduction (`PaperLib.Combinatorics.GraphFactor.LovaszBlowup`) to prove Lovász's general $(g, f)$-factor characterization theorem in both bounded-capacity and truncated-capacity forms (`SimpleGraph.hasGFFactor_iff_lovasz`, `SimpleGraph.hasGFFactor_iff_forall_set_lovasz`, `SimpleGraph.hasGFFactor_iff_lovasz_min`, `SimpleGraph.hasGFFactor_iff_forall_set_lovasz_min`), specializes to Tutte's $f$-factor and $k$-factor theorems (`SimpleGraph.hasFFactor_iff_tutte`, `SimpleGraph.exists_isKFactor_iff_tutte`), and provides nontrivial positive and negative witnesses on `Fin 3`.

**Main declarations**

- `SimpleGraph.hasGFFactor_iff_lovasz`, `SimpleGraph.hasGFFactor_iff_forall_set_lovasz`: Lovász's $(g, f)$-factor theorem under $g(v) \le f(v) \le d_G(v)$ in `Finset` and `Set` forms.
- `SimpleGraph.hasGFFactor_iff_lovasz_min`, `SimpleGraph.hasGFFactor_iff_forall_set_lovasz_min`: Lovász's general $(g, f)$-factor theorem without assuming $f(v) \le d_G(v)$, using $\min(f(v), d_G(v))$.
- `SimpleGraph.hasFFactor_iff_tutte`, `SimpleGraph.exists_isKFactor_iff_tutte`: Tutte's $f$-factor and $k$-factor characterizations.
- `SimpleGraph.hasGFFactor_top_fin_three_witness`, `SimpleGraph.not_hasGFFactor_path_fin_three_witness`: concrete `[Nontrivial]` positive and negative witnesses on `Fin 3`.

**Literature-linked results**

- *theorem, close match* — Establishes Lovasz's necessary and sufficient criterion for simple-graph (g, f)-factors in both bounded-capacity and truncated-capacity forms, deduces Tutte's f-factor and k-factor theorems, and provides sharpness witnesses. (8 declarations; Lovász 1970; Lovász 1972; Tutte 1954; Heinrich, Hell, Kirkpatrick & Liu 1990)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Lovász 1970](https://doi.org/10.1016/s0021-9800(70)80033-3), *Subgraphs with prescribed valencies*; [Lovász 1972](https://doi.org/10.1007/bf01889919), *The factorization of graphs. II*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-033-3), *A Short Proof of the Factor Theorem for Finite Graphs*; [Heinrich, Hell, Kirkpatrick & Liu 1990](https://doi.org/10.1016/0012-365x(90)90387-w), *A simple existence criterion for (g &lt; f)-factors*


### Lovász's Gadget Graph for Multigraph Parity `(g, f)`-Factors

`PaperLib.Combinatorics.GraphFactor.LovaszGadget` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/LovaszGadget.lean) · 22 public theorems · 7 definitions · 635 lines

This module constructs Lovász's reduction gadget graph `Graph.lovaszGadgetGraph` associated to a multigraph `G : Graph α β`, an orientation `o : G.Orientation`, and vertex capacity functions `g, f : V(G) → ℕ` (generalizing Tutte's `f`-factor reduction to parity `(g, f)`-factors on finite multigraphs with loops and parallel edges), defines the extracted spanning subgraph `Graph.factorOfLovaszGadgetSubgraph`, proves that every perfect matching of `Graph.lovaszGadgetGraph` projects to a spanning subgraph satisfying `g v ≤ F.degree v.1 ≤ f v` and `F.degree v.1 ≡ f v [MOD 2]`, and provides concrete loop-bearing multigraph witnesses on `Graph.bouquet`.

**Main declarations**

- `Graph.LovaszGadgetVert`, `Graph.lovaszGadgetDartVert`, `Graph.lovaszGadgetDartSymm`, `Graph.lovaszGadgetGraph`: vertex type `(Σ v : V(G), Fin (g v) ⊕ Fin (f v - g v)) ⊕ (E(G) × Bool)` and simple graph structure replacing each vertex `v : V(G)` by `g v` independent vertices, a `(f v - g v)`-clique, and `G.degree v.1` dart vertices paired across edges.
- `Graph.lovaszGadgetFiber`, `Graph.lovaszGadgetDarts`: canonical fiber `A_v` and dart set `H_v` at each vertex `v : V(G)`.
- `Graph.factorOfLovaszGadgetSubgraph`: spanning subgraph of `G` retaining edges whose two darts are not matched to each other in a subgraph `M` of `Graph.lovaszGadgetGraph`.
- `Graph.ncard_lovaszGadgetDartVert_eq_degree_restrict`, `Graph.degree_factorOfLovaszGadgetSubgraph_bounds_and_modEq`: exact dart-count formula for restricted multigraph degrees and perfect-matching-to-factor projection theorem.
- `Graph.exists_isPerfectMatching_lovaszGadgetGraph_bouquet`, `Graph.isTutteViolator_bouquet_lovaszGadgetGraph`: concrete positive and negative witnesses on a single-loop bouquet.

**Literature-linked results**

- *theorem, close match* — Proves fiber and dart degree identities and shows that every perfect matching of Lovasz's gadget graph projects to a spanning multigraph factor satisfying both degree bounds and mod-2 parity constraints. (22 declarations; Lovász 1972; Lovász 1970; Tutte 1954; Tutte 1947)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Lovász 1972](https://doi.org/10.1007/bf01889919), *The factorization of graphs. II*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-033-3), *A Short Proof of the Factor Theorem for Finite Graphs*; [Lovász 1970](https://doi.org/10.1016/s0021-9800(70)80033-3), *Subgraphs with prescribed valencies*; [Tutte 1947](https://doi.org/10.1112/jlms/s1-22.2.107), *The Factorization of Linear Graphs*


### Cross-Edge Counts, Deleted-Vertex Components, and $(g, f)$-Odd Components

`PaperLib.Combinatorics.GraphFactor.LovaszOddComponents` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/LovaszOddComponents.lean) · 52 public theorems · 6 definitions · 622 lines

Flags: 2 formalization caveats

This module develops ordered cross-edge counts (`SimpleGraph.orderedEdgeCount`), ambient vertex sets and `Finset`s of connected components of $G - U$ (`SimpleGraph.deletedCompVerts`, `SimpleGraph.deletedCompFinset`), internal handshaking parity congruences, cross-edge degree bounds, and Lovász's $(g, f)$-odd components (`SimpleGraph.IsLovaszOddComponent`, `SimpleGraph.lovaszOddComponents`, `SimpleGraph.lovaszOddComponentsCard`), together with the necessity direction of Lovász's $(g, f)$-factor theorem.

**Main declarations**

- `SimpleGraph.orderedEdgeCount`, `SimpleGraph.orderedEdgeCount_def`, `SimpleGraph.orderedEdgeCount_comm`, `SimpleGraph.orderedEdgeCount_empty_left`, `SimpleGraph.orderedEdgeCount_empty_right`, `SimpleGraph.orderedEdgeCount_union_left`, `SimpleGraph.orderedEdgeCount_union_right`, `SimpleGraph.orderedEdgeCount_biUnion_left`, `SimpleGraph.orderedEdgeCount_eq_sum_ncard_neighborSet_inter`, `SimpleGraph.orderedEdgeCount_eq_sum_card_neighborFinset_inter`, `SimpleGraph.orderedEdgeCount_add_orderedEdgeCount_sdiff`, `SimpleGraph.even_orderedEdgeCount_self`: ordered adjacent-pair cross-edge counts between vertex sets, with symmetry, disjoint additivity, neighborhood-sum expansions, complement-subgraph splitting, and diagonal evenness.
- `SimpleGraph.deletedCompVerts`, `SimpleGraph.deletedCompFinset`, `SimpleGraph.sum_degree_deletedCompFinset_eq`, `SimpleGraph.sum_degree_deletedCompFinset_eq_of_disjoint`, `SimpleGraph.sum_degree_deletedCompFinset_modEq_two`, `SimpleGraph.sum_degree_deletedCompFinset_modEq_two_of_disjoint`, `SimpleGraph.orderedEdgeCount_add_sum_deletedCompVerts_left_le_sum_degree`, `SimpleGraph.orderedEdgeCount_add_sum_deletedCompVerts_right_le_sum_degree`: ambient vertex projections, pairwise disjointness, internal handshaking parity identities, and cross-edge degree bounds for connected components of $G - U$ and $G - (S \cup T)$.
- `SimpleGraph.IsLovaszOddComponent`, `SimpleGraph.lovaszOddComponents`, `SimpleGraph.lovaszOddComponentsCard`, `SimpleGraph.lovaszOddComponentsCard_self_empty_eq_oddHComponentsCard`: $(g, f)$-odd components of $G - (S \cup T)$, their count $q_{G, g, f}(S, T)$, and their reduction to `SimpleGraph.oddHComponentsCard` when $g = f$ and $T = \emptyset$.
- `SimpleGraph.isGFFactor_min_degree_iff`, `SimpleGraph.hasGFFactor_min_degree_iff`, `SimpleGraph.HasGFFactor.le_degree`, `SimpleGraph.HasGFFactor.lovaszOddComponentsCard_add_orderedEdgeCount_le`: truncation to $\min(f(v), d_G(v))$ and necessity of Lovász's $(g, f)$-factor condition.

**Literature-linked results**

- *theorem, close match* — Establishes cross-edge partition identities, handshaking parity congruences on deleted components, and the necessity direction of Lovasz's (g, f)-factor criterion. (53 declarations; Lovász 1970; Lovász 1972; Heinrich, Hell, Kirkpatrick & Liu 1990; Anstee 1990)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Lovász 1970](https://doi.org/10.1016/s0021-9800(70)80033-3), *Subgraphs with prescribed valencies*; [Lovász 1972](https://doi.org/10.1007/bf01889919), *The factorization of graphs. II*; [Heinrich, Hell, Kirkpatrick & Liu 1990](https://doi.org/10.1016/0012-365x(90)90387-w), *A simple existence criterion for (g &lt; f)-factors*; [Anstee 1990](https://doi.org/10.1016/0166-218x(90)90126-w), *Simplified existence theorems for (g, f)-factors*


### Lovász's Parity $(g, f)$-Factor Theorem and Tutte's Multigraph $f$-Factor Theorem

`PaperLib.Combinatorics.GraphFactor.LovaszParityFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/LovaszParityFactor.lean) · 65 public theorems · 8 definitions · 1,330 lines

Flags: 2 formalization caveats

This module develops parity-constrained $(g, f)$-factors (`Graph.IsGFParityFactor`, `Graph.HasGFParityFactor`) on Mathlib's multigraph carrier `Graph α β` (allowing loops and parallel edges), defines Lovász's deleted-vertex component capacity sum (`Graph.compCapSum`), odd-component set and count (`Graph.lovaszOddCompSet`, `Graph.lovaszOddCompCount`), integer margin (`Graph.lovaszMargin`), and global barrier condition (`Graph.SatisfiesLovaszGFCondition`), and proves necessity (`Graph.HasGFParityFactor.satisfiesLovaszGFCondition`), sufficiency (`Graph.hasGFParityFactor_of_lovasz`), Lovász's (1972) parity $(g, f)$-factor theorem (`Graph.hasGFParityFactor_iff_lovasz`), Tutte's (1952) multigraph $f$-factor theorem (`Graph.hasFFactor_iff_tutte`), even-capacity relaxation bounds, base cases, and hypothesis-sharpness counterexamples via Tutte's $1$-factor theorem on Lovász's gadget graph (`PaperLib.Combinatorics.GraphFactor.LovaszBarrier`).

**Main declarations**

- `Graph.IsGFParityFactor`, `Graph.HasGFParityFactor`: parity-constrained $(g, f)$-factor predicates on `Graph α β`, finite-edge `Graph.degree` characterization, isomorphism invariance (`Graph.Iso.isGFParityFactor_restrict_image_iff`, `Graph.Iso.hasGFParityFactor_iff`), exact collapse at $g = f$ (`Graph.isGFParityFactor_self_iff`, `Graph.hasGFParityFactor_self_iff`), and bridges to `SimpleGraph.IsGFParityFactor` / `SimpleGraph.HasGFParityFactor` (`Graph.isGFParityFactor_ofSimpleGraph_iff`, `Graph.hasGFParityFactor_ofSimpleGraph_iff`).
- `Graph.compCapSum`, `Graph.lovaszOddCompSet`, `Graph.lovaszOddCompCount`, `Graph.lovaszMargin`, `Graph.SatisfiesLovaszGFCondition`: Lovász's odd-component count $q(S, T)$ and integer margin $\gamma(S, T)$ for disjoint vertex subsets $S, T \subseteq V(G)$, together with component-count and cross-edge bounds when $f$ is even outside $S \cup T$ (`Graph.lovaszOddCompCount_le_componentCount`, `Graph.lovaszOddCompCount_empty_right_of_even`, `Graph.lovaszOddCompCount_le_betweenEdgeCount_of_even`, `Graph.lovaszOddCompCount_le_sum_betweenEdgeCount_of_even`, `Graph.lovaszOddCompCount_le_sum_degree_of_even`, `Graph.betweenEdgeCount_add_lovaszOddCompCount_le_sum_degree_of_even`).
- `Graph.HasGFParityFactor.satisfiesLovaszGFCondition`: necessity of Lovász's barrier inequality for any finite multigraph admitting a $(g, f)$-parity factor.
- `Graph.hasGFParityFactor_of_lovasz`, `Graph.hasGFParityFactor_iff_lovasz`: Lovász's (1972) parity $(g, f)$-factor characterization on finite multigraphs under $g \le f$ and $g \equiv f \pmod{2}$.
- `Graph.hasFFactor_iff_tutte`, `Graph.hasFFactor_of_tutte`: Tutte's (1952) multigraph $f$-factor characterization.
- `Graph.hasGFParityFactor_zero_of_even`, `Graph.hasFFactor_self`, `Graph.sharpness_lovasz_parity_complete_fin3`, `Graph.sharpness_lovasz_bounds_bouquet`, `Graph.not_hasFFactor_one_complete_fin3`: base cases and sharpness witnesses showing that neither $g \equiv f \pmod{2}$ nor $g \le f$ can be omitted.

**Literature-linked results**

- *theorem, close match* — Proves necessity, sufficiency, and full equivalence for Lovasz's multigraph parity (g, f)-factor theorem, deduces Tutte's multigraph f-factor theorem and even-capacity relaxations, and constructs sharpness counterexamples. (65 declarations; Lovász 1972; Lovász 1970; Tutte 1954; Plummer 2007)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Lovász 1972](https://doi.org/10.1007/bf01889919), *The factorization of graphs. II*; [Lovász 1970](https://doi.org/10.1016/s0021-9800(70)80033-3), *Subgraphs with prescribed valencies*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-033-3), *A Short Proof of the Factor Theorem for Finite Graphs*; [Plummer 2007](https://doi.org/10.1016/j.disc.2005.11.059), *Graph factors and factorization: 1985-2003: A survey*


### Minimal Tutte Violator Reduction for Lovász's Gadget Graph

`PaperLib.Combinatorics.GraphFactor.LovaszViolator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/LovaszViolator.lean) · 4 public theorems · 0 definitions · 657 lines

This module establishes the general `SimpleGraph` Tutte-violator vertex-removal lemma when a deleted vertex touches at most two components, and applies it to extract a cleanly partitioned (reduced) Tutte violator of `Graph.lovaszGadgetGraph` whenever a Tutte violator exists.

**Main declarations**

- `SimpleGraph.isTutteViolator_sdiff_singleton_of_ncard_neighborComponents_le_two`: removing a vertex `u ∈ U` whose neighbors in `H - U` meet at most `2` components preserves `SimpleGraph.IsTutteViolator`.
- `SimpleGraph.isTutteViolator_sdiff_singleton_of_neighborComponents_subset`: `Finset`-bounded form for at most `2` neighboring components of `u` in `H - U`.
- `SimpleGraph.isTutteViolator_sdiff_singleton_of_no_adj`: removing an isolated-from-survivors vertex `u ∈ U` preserves `SimpleGraph.IsTutteViolator`.
- `Graph.exists_reduced_lovaszGadget_tutteViolator`: if `Graph.lovaszGadgetGraph G o g f` admits any Tutte violator, then it admits a Tutte violator `U` such that at every vertex `v : V(G)`, either `lovaszGadgetFiber g f v ⊆ U` (disjoint from darts), `lovaszGadgetDarts o g f v ⊆ U` (disjoint from fiber), or `U` is disjoint from both fiber and darts.

**Literature-linked results**

- *theorem, close match* — Proves Tutte-violator preservation under deleting vertices adjacent to at most two surviving components and extracts a fiber-partitioned reduced Tutte violator on Lovasz's multigraph gadget graph. (4 declarations; Lovász 1972; Tutte 1947; Tutte 1954)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Lovász 1972](https://doi.org/10.1007/bf01889919), *The factorization of graphs. II*; [Tutte 1947](https://doi.org/10.1112/jlms/s1-22.2.107), *The Factorization of Linear Graphs*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-033-3), *A Short Proof of the Factor Theorem for Finite Graphs*


### Multigraph $(g, f)$-Factors, Petersen's $2$-Factorability Theorem, and Cross-Set Edge Calculus

`PaperLib.Combinatorics.GraphFactor.Multigraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/Multigraph.lean) · 82 public theorems · 12 definitions · 1,408 lines

Flags: 1 formalization caveat

This module develops degree-bounded spanning subgraphs directly on Mathlib's multigraph carrier `Graph α β`: $(g, f)$-factors (`Graph.IsGFFactor`, `Graph.HasGFFactor`), $f$-factors (`Graph.IsFFactor`, `Graph.HasFFactor`), $k$-factors (`Graph.IsKFactor`), and $(m, k)$-factorability (`Graph.IsKFactorable`), proves Petersen's $2$-factorability theorem decomposing every finite $(2k)$-regular multigraph (loops and parallel edges permitted) into $k$ pairwise edge-disjoint $2$-factors via Hakimi's balanced-orientation theorem and König's bipartite perfect-matching decomposition, and establishes cross-set edge sets (`Graph.betweenEdgeSet`) and edge counts (`Graph.betweenEdgeCount`) together with their `Finset` sum decompositions and bipartite vertex-deletion degree identities.

**Main declarations**

- `Graph.IsGFFactor`, `Graph.HasGFFactor`, `Graph.IsFFactor`, `Graph.HasFFactor`, `Graph.IsKFactor`, `Graph.IsKFactorable`: guarded `ℕ∞`-degree spanning factor predicates on `Graph α β`, finite-edge `Graph.degree` and loopless `Graph.incidenceCount` characterizations, edge-restriction normal form (`Graph.hasGFFactor_iff_exists_restrict`), capacity and spanning-supergraph monotonicity (`Graph.IsGFFactor.of_isSpanningSubgraph`, `Graph.HasGFFactor.of_isSpanningSubgraph`), multigraph isomorphism invariance (`Graph.Iso.isGFFactor_restrict_image_iff`, `Graph.Iso.isFFactor_restrict_image_iff`, `Graph.Iso.isKFactor_restrict_image_iff`, `Graph.Iso.hasGFFactor_iff`, `Graph.Iso.hasFFactor_iff`, `Graph.Iso.exists_isKFactor_iff`, `Graph.Iso.isKFactorable_iff`), and bridges to `SimpleGraph.HasGFFactor` (`SimpleGraph.hasGFFactor_iff_ofSimpleGraph`, `SimpleGraph.hasGFFactor_iff_ofSimpleGraph_of_locallyFinite`).
- `Graph.isKFactorable_two_of_degree_eq_two_mul`, `Graph.isKFactorable_two_iff_degree_eq_two_mul`, `Graph.exists_isKFactor_two_of_degree_eq_two_mul`: Petersen's $2$-factorability theorem for finite $(2k)$-regular multigraphs, its degree characterization, $2$-factor existence for $k \ge 1$, and concrete benchmarks (`Graph.loopedBananaFour`, `Graph.isKFactorable_loopedBananaFour`, `Graph.exists_hamiltonian_five_cycle_two_factorization_complete_fin5`, `Graph.exists_isKFactor_banana_bool_three`) alongside $3$-regular negative witnesses.
- `Graph.betweenEdgeSet`, `Graph.betweenEdgeCount`: the set and `Set.ncard` count of edges joining a vertex in `S` to a vertex in `T`, with symmetry, monotonicity, singleton-sum and disjoint double-sum multiplicity expansions (`Graph.betweenEdgeCount_singleton_left_eq_sum_edgeMultiplicity`, `Graph.betweenEdgeCount_eq_sum_left`, `Graph.betweenEdgeCount_eq_sum_sum_edgeMultiplicity`), and bipartite subgraph, vertex-deletion, and handshaking degree formulas (`Graph.IsBipartition.degree_of_le_left_eq_betweenEdgeCount`, `Graph.IsBipartition.degree_of_le_left_eq_add_betweenEdgeCount`, `Graph.IsBipartition.degree_deleteVerts_left_eq_betweenEdgeCount`, `Graph.IsBipartition.sum_degree_of_le_left_eq_ncard_edgeSet`, `Graph.IsBipartition.sum_degree_of_le_right_eq_ncard_edgeSet`, `Graph.IsBipartition.sum_degree_of_le_left_eq_sum_degree_right`).

**Literature-linked results**

- *theorem, close match* — Proves Petersen's 2-factorability theorem for finite even-regular multigraphs (permitting loops and parallel edges) via Hakimi's balanced-orientation theorem and Konig's regular bipartite 1-factorization, alongside cross-edge calculus. (82 declarations; Petersen 1891; Hakimi 1965; Lovász 1970; Dulmage & Mendelsohn 1958)

**Sources**: [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Petersen 1891](https://doi.org/10.1007/bf02392606), *Die Theorie der regulären graphs*; [Lovász 1970](https://doi.org/10.1016/s0021-9800(70)80033-3), *Subgraphs with prescribed valencies*; [Hakimi 1965](https://doi.org/10.1016/0016-0032(65)90340-6), *On the degrees of the vertices of a directed graph*; [Dulmage & Mendelsohn 1958](https://doi.org/10.4153/cjm-1958-052-0), *Coverings of Bipartite Graphs*


### Six-Way Ore Equivalences for Bipartite Multigraph `f`-Factors

`PaperLib.Combinatorics.GraphFactor.OreEquivalences` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/OreEquivalences.lean) · 11 public theorems · 0 definitions · 301 lines

This module builds on the canonical bipartite `(g, f)`-factor and Ore theorem in `PaperLib.Combinatorics.GraphFactor.BipartiteFactor` (`Graph.HasFFactor`, `Graph.betweenEdgeCount`, `Graph.IsBipartition.hasFFactor_iff_ore`) to derive all six classical balanced formulations of Ore's `f`-factor criterion for finite-edge bipartite multigraphs:

1. left cut form: `∑ x ∈ A, f x ≤ ∑ y ∈ B, f y + e_G(A, Y \ B)`;
2. right cut form: `∑ y ∈ B, f y ≤ ∑ x ∈ A, f x + e_G(X \ A, B)`;
3. left `min` form: `∑ x ∈ A, f x ≤ ∑ y ∈ Y, min (f y) (e_G({y}, A))`;
4. right `min` form: `∑ y ∈ B, f y ≤ ∑ x ∈ X, min (f x) (e_G({x}, B))`;
5. left truncated-difference form: `∑ y ∈ Y, (f y - e_G({y}, X \ A)) ≤ ∑ x ∈ A, f x`;
6. right truncated-difference form: `∑ x ∈ X, (f x - e_G({x}, Y \ B)) ≤ ∑ y ∈ B, f y`.

**Main declarations**

- `Graph.sum_min_add_sum_sub_betweenEdgeCount_eq`: additive decomposition of `∑ y ∈ Y, f y` into the `min` sum and truncated-difference sum against `Graph.betweenEdgeCount`.
- `Graph.IsBipartition.isLeast_sum_add_betweenEdgeCount_sdiff`, `Graph.IsBipartition.forall_subset_le_sum_add_betweenEdgeCount_iff`: variational attainment (`IsLeast`) and lower-bound equivalence between cut sums and `min` sums.
- `Graph.forall_cut_left_iff_forall_cut_right`, `Graph.forall_subset_le_sum_min_iff_forall_subset_sum_sub_le`: balanced pure-sum duality across the two bipartition sides and between `min` and truncated-difference forms.
- `Graph.IsBipartition.hasFFactor_iff_ore_cut_left`, `Graph.IsBipartition.hasFFactor_iff_ore_cut_right`, `Graph.IsBipartition.hasFFactor_iff_ore_min_right`, `Graph.IsBipartition.hasFFactor_iff_ore_sub_left`, `Graph.IsBipartition.hasFFactor_iff_ore_sub_right`, `Graph.IsBipartition.tfae_hasFFactor_ore`: all six balanced Ore characterizations and unified `List.TFAE` on `Graph.HasFFactor`.

**Literature-linked results**

- *theorem, close match* — Establishes the six-way TFAE equivalence between left/right cut, left/right min-sum, and left/right truncated-difference forms of Ore's f-factor criterion on finite-edge balanced bipartite multigraphs. (13 declarations; Heinrich, Hell, Kirkpatrick & Liu 1990; Anstee 1990; Dulmage & Mendelsohn 1958)

**Sources**: [Asratian, Denley & Häggkvist 1998](https://doi.org/10.1017/cbo9780511984068), *Bipartite Graphs and their Applications*; [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Heinrich, Hell, Kirkpatrick & Liu 1990](https://doi.org/10.1016/0012-365x(90)90387-w), *A simple existence criterion for (g &lt; f)-factors*; [Anstee 1990](https://doi.org/10.1016/0166-218x(90)90126-w), *Simplified existence theorems for (g, f)-factors*; [Dulmage & Mendelsohn 1958](https://doi.org/10.4153/cjm-1958-052-0), *Coverings of Bipartite Graphs*


### Ore's Bipartite $(f, f)$-Factor Theorem

`PaperLib.Combinatorics.GraphFactor.OreFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/OreFactor.lean) · 24 public theorems · 2 definitions · 851 lines

This module proves Ore's characterization of $(f, f)$-factors (spanning subgraphs with prescribed exact vertex degrees $f : V \to \mathbb{N}$) in finite bipartite simple graphs via Hoffman's circulation theorem (`TauCeti.ExcessFlow.exists_mem_of_forall_cut_zero`).

**Main declarations**

- `SimpleGraph.isGFFactor_self_iff`, `SimpleGraph.isGFFactor_self_iff_degree`, `SimpleGraph.hasGFFactor_self_iff`, `SimpleGraph.hasGFFactor_const_iff_exists_isKFactor`: degree and $k$-factor characterizations of $(f, f)$-factors.
- `SimpleGraph.HasGFFactor.sum_eq_of_isBipartiteWith`, `SimpleGraph.HasGFFactor.forall_interedges_of_isBipartiteWith`, `SimpleGraph.HasGFFactor.forall_interedges_sdiff_of_isBipartiteWith`: necessity of the balanced part-sum identity and both forms of Ore's cut condition.
- `SimpleGraph.hasGFFactor_of_forall_interedges_of_isBipartiteWith`, `SimpleGraph.hasGFFactor_of_forall_interedges_sdiff_of_isBipartiteWith`, `SimpleGraph.hasGFFactor_iff_forall_interedges_of_isBipartiteWith`, `SimpleGraph.hasGFFactor_iff_forall_interedges_sdiff_of_isBipartiteWith`, `SimpleGraph.hasGFFactor_iff_sum_eq_and_forall_interedges_of_isBipartiteWith`, `SimpleGraph.hasGFFactor_iff_sum_eq_and_forall_interedges_sdiff_of_isBipartiteWith`: Ore's bipartite $(f, f)$-factor theorem in both total-sum and subtraction-free `Y \ T` forms.
- `SimpleGraph.exists_subgraph_degree_eq_of_isBipartiteWith`, `SimpleGraph.exists_subgraph_degree_eq_of_forall_interedges_sdiff_of_isBipartiteWith`, `SimpleGraph.exists_kFactor_of_forall_interedges_of_isBipartiteWith`, `SimpleGraph.exists_kFactor_iff_forall_interedges_of_isBipartiteWith`, `SimpleGraph.exists_kFactor_iff_forall_interedges_sdiff_of_isBipartiteWith`: explicit `SimpleGraph.degree` and constant-$k$ factor corollaries.
- Concrete `[Nontrivial]` positive and sharpness witnesses on `completeBipartiteGraph (Fin 2) (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Proves Ore's necessary and sufficient cross-edge criterion for exact (f, f)-factors and k-factors in finite bipartite simple graphs via unit-capacity circulation flows. (24 declarations; Heinrich, Hell, Kirkpatrick & Liu 1990; Anstee 1990; Dulmage & Mendelsohn 1958; Kirkpatrick & Hell 1983)

**Sources**: [Asratian, Denley & Häggkvist 1998](https://doi.org/10.1017/cbo9780511984068), *Bipartite Graphs and their Applications*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Heinrich, Hell, Kirkpatrick & Liu 1990](https://doi.org/10.1016/0012-365x(90)90387-w), *A simple existence criterion for (g &lt; f)-factors*; [Anstee 1990](https://doi.org/10.1016/0166-218x(90)90126-w), *Simplified existence theorems for (g, f)-factors*; [Dulmage & Mendelsohn 1958](https://doi.org/10.4153/cjm-1958-052-0), *Coverings of Bipartite Graphs*; [Kirkpatrick & Hell 1983](https://doi.org/10.1137/0212040), *On the Complexity of General Graph Factor Problems*


### Parity Factors, Strong Parity Properties, and Deleted-Vertex Components

`PaperLib.Combinatorics.GraphFactor.ParityFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/ParityFactor.lean) · 108 public theorems · 15 definitions · 893 lines

Flags: 2 formalization caveats

This module develops graph parity factors on `SimpleGraph V`: $(g, f)$-factors, $(g, f)$-parity factors, $(0, h)$-parity factors, the strong parity property, the $k$-strong parity property, and deleted-vertex component counts including $h$-odd components.

**Main declarations**

- `SimpleGraph.IsGFFactor`, `SimpleGraph.HasGFFactor`, `SimpleGraph.IsGFParityFactor`, `SimpleGraph.HasGFParityFactor`, `SimpleGraph.IsZeroHParityFactor`, `SimpleGraph.HasZeroHParityFactor`: degree-bounded and parity-constrained spanning subgraphs, with `degree` characterizations under `SimpleGraph.LocallyFinite`, monotonicity, isomorphism invariance (`SimpleGraph.Iso.hasGFFactor_iff`, `SimpleGraph.Iso.hasGFParityFactor_iff`, `SimpleGraph.Iso.hasZeroHParityFactor_iff`), and bridges to `1`-factors and perfect matchings (`SimpleGraph.hasGFParityFactor_const_one_one_iff_exists_isOneFactor`, `SimpleGraph.hasGFParityFactor_const_one_one_iff_exists_isPerfectMatching`).
- `SimpleGraph.IsStrongParitySubgraph`, `SimpleGraph.HasStrongParityProperty`, `SimpleGraph.IsKStrongParitySubgraph`, `SimpleGraph.HasKStrongParityProperty`: strong parity and $k$-strong parity subgraphs and properties, arithmetic characterization (`SimpleGraph.le_and_modEq_zero_iff_exists_add_two_mul`, `SimpleGraph.isKStrongParitySubgraph_iff_exists_add_two_mul`), equivalence at `k = 2` (`SimpleGraph.isStrongParitySubgraph_iff_isKStrongParitySubgraph_two`, `SimpleGraph.hasStrongParityProperty_iff_hasKStrongParityProperty_two`), `Finset` characterizations under `Finite V`, monotonicity, isomorphism invariance, and minimum-degree lower bounds (`SimpleGraph.HasKStrongParityProperty.le_ncard_neighborSet`, `SimpleGraph.HasKStrongParityProperty.le_degree`, `SimpleGraph.HasKStrongParityProperty.le_minDegree`).
- `SimpleGraph.componentsCard`, `SimpleGraph.induceComplIsoDeleteVertsTop`, `SimpleGraph.componentsCard_eq_natCard_deleteVerts`, `SimpleGraph.card_add_componentsCard_le`, `SimpleGraph.Iso.componentsCard_preimage`: component counts after vertex deletion.
- `SimpleGraph.compHSum`, `SimpleGraph.oddHComponents`, `SimpleGraph.oddHComponentsCard`, `SimpleGraph.oddHComponentsCard_le_componentsCard`: vertex-weight sums and $h$-odd components of deleted-vertex subgraphs on finite vertex types.
- Concrete `[Nontrivial]` positive and negative witnesses on `Fin 2` and `Fin 4`.

**Literature-linked results**

- *theorem, close match* — Establishes degree characterizations, monotonicity, isomorphism invariance, complement duality, and bridges to 1-factors and perfect matchings across parity and strong-parity factor classes. (108 declarations; Lovász 1972; Amahashi 1985; Cui & Kano 1988; Plummer 2007)

**Sources**: [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Lovász 1972](https://doi.org/10.1007/bf01889919), *The factorization of graphs. II*; [Amahashi 1985](https://doi.org/10.1007/bf02582935), *On factors with all degrees odd*; [Cui & Kano 1988](https://doi.org/10.1002/jgt.3190120305), *Some results on odd factors of graphs*; [Plummer 2007](https://doi.org/10.1016/j.disc.2005.11.059), *Graph factors and factorization: 1985-2003: A survey*


### Clamping Reduction for Partial Parity $(g, f)$-Factor Bounds

`PaperLib.Combinatorics.GraphFactor.PartialParityClamping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/PartialParityClamping.lean) · 10 public theorems · 2 definitions · 1,262 lines

This module proves that whenever a finite simple graph $G$ satisfies the Kano–Matsuda deficit condition $\delta_G(A, B) \ge 0$ for all disjoint vertex subsets $A, B \subseteq V$ (with $g(v) \le f(v)$ everywhere and $g(v) \equiv f(v) \pmod{2}$ on $W$), the integer degree bounds $(g, f)$ can be clamped to nonnegative natural bounds $(g', f')$ satisfying $0 \le g'(v) \le f'(v) \le d_G(v)$ and $g'(v) \equiv f'(v) \pmod{2}$ on $W$ such that $\delta_G^{(g', f')}(A, B) \ge 0$ continues to hold for all disjoint $A, B \subseteq V$ and every partial parity $(g', f')$-factor of $G$ is already a partial parity $(g, f)$-factor of $G$.

**Main declarations**

- `SimpleGraph.partialParityStepLower`: single-vertex lower-bound increment $g(u) \mapsto g(u) + 2$ (if $u \in W$) or $g(u) + 1$ (if $u \notin W$).
- `SimpleGraph.partialParityDelta_stepLower_nonneg`: preserving $\delta_G(A, B) \ge 0$ across a single negative-lower-bound increment at $u$ with $g(u) < 0$.
- `SimpleGraph.exists_nonneg_lower_of_forall_partialParityDelta_nonneg`: inductive lower clamping producing $0 \le g_1(v) \le f(v)$ while preserving all deficits and reflecting factors.
- `SimpleGraph.exists_clamped_of_forall_partialParityDelta_nonneg`: combined lower-and-upper clamping via complement duality producing $g', f' : V \to \mathbb{N}$ with $g'(v) \le f'(v) \le d_G(v)$, preserved deficits, and factor reflection.
- `SimpleGraph.hasPartialParityFactor_clamped_top_fin_two`, `SimpleGraph.not_hasPartialParityFactor_clamped_bot_fin_two`: `[Nontrivial]` witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Proves invariance of nonnegativity of the partial-parity deficit under single-step lower-bound increments and inductive clamping of integer bounds (g, f) to natural bounds 0 &lt;= g' &lt;= f' &lt;= deg_G. (10 declarations; Lovász 1972; Cui & Kano 1988; Heinrich, Hell, Kirkpatrick & Liu 1990; Plummer 2007)

**Sources**: [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Lovász 1972](https://doi.org/10.1007/bf01889919), *The factorization of graphs. II*; [Cui & Kano 1988](https://doi.org/10.1002/jgt.3190120305), *Some results on odd factors of graphs*; [Heinrich, Hell, Kirkpatrick & Liu 1990](https://doi.org/10.1016/0012-365x(90)90387-w), *A simple existence criterion for (g &lt; f)-factors*; [Plummer 2007](https://doi.org/10.1016/j.disc.2005.11.059), *Graph factors and factorization: 1985-2003: A survey*


### Partial Parity $(g, f)$-Factors, Deficit Function $\delta_G(A, B)$, Necessity, and Duality

`PaperLib.Combinatorics.GraphFactor.PartialParityFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/PartialParityFactor.lean) · 43 public theorems · 9 definitions · 959 lines

Flags: 1 formalization caveat

This module develops partial parity $(g, f)$-factors of simple graphs with respect to a vertex subset `W : Set V`, the Kano–Matsuda deficit function `SimpleGraph.partialParityDelta`, complement duality `(g, f) ↦ (d_G - f, d_G - g)`, and necessity of the deficit condition `δ_G(A, B) ≥ 0` for all disjoint vertex subsets `A` and `B`.

**Main declarations**

- `SimpleGraph.IsPartialParityFactor`, `SimpleGraph.HasPartialParityFactor`: spanning subgraphs `F ≤ G` satisfying `g v ≤ d_F(v) ≤ f v` everywhere and `d_F(v) ≡ g v ≡ f v [ZMOD 2]` on `W`, together with monotonicity, isomorphism invariance, bridges to `SimpleGraph.IsGFParityFactor` and `SimpleGraph.IsGFFactor`, and complement duality `SimpleGraph.IsPartialParityFactor.sdiff` and `SimpleGraph.hasPartialParityFactor_sdiff_iff`.
- `SimpleGraph.crossEdgeCount`, `SimpleGraph.partialParityCompWeight`, `SimpleGraph.IsPartialParityOddComponent`, `SimpleGraph.partialParityOddComponents`, `SimpleGraph.partialParityOddComponentsCard`, `SimpleGraph.partialParityDelta`: finite-graph cross-edge counts, $(W, g, f)$-odd components of $G - (A \cup B)$, and the deficit $\delta_G(A, B)$.
- `SimpleGraph.partialParityDelta_dual`: complement duality swapping `(A, B)` under `(g, f) ↦ (d_G - f, d_G - g)`.
- `SimpleGraph.HasPartialParityFactor.partialParityDelta_nonneg`: necessity of $\delta_G(A, B) \ge 0$ for all disjoint $A, B \subseteq V$.
- `SimpleGraph.hasPartialParityFactor_top_fin_two`, `SimpleGraph.not_hasPartialParityFactor_bot_fin_two`: `[Nontrivial]` positive and negative witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Establishes monotonicity, isomorphism invariance, specialization to W = univ and W = empty, complement duality (g, f) -> (deg_G - f, deg_G - g), and necessity of delta_G(A, B) >= 0. (43 declarations; Lovász 1972; Cui & Kano 1988; Amahashi 1985; Plummer 2007)

**Sources**: [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Lovász 1972](https://doi.org/10.1007/bf01889919), *The factorization of graphs. II*; [Cui & Kano 1988](https://doi.org/10.1002/jgt.3190120305), *Some results on odd factors of graphs*; [Amahashi 1985](https://doi.org/10.1007/bf02582935), *On factors with all degrees odd*; [Plummer 2007](https://doi.org/10.1016/j.disc.2005.11.059), *Graph factors and factorization: 1985-2003: A survey*


### Petersen's Two-Factorization Theorem and Almost-Regular Spanning Subgraphs

`PaperLib.Combinatorics.GraphFactor.Petersen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/Petersen.lean) · 15 public theorems · 7 definitions · 988 lines

This module proves Petersen's $2$-factor and $2$-factorization theorems for finite even-regular simple graphs, derives even-$k$ factor extraction in finite even-regular simple graphs, and proves that every finite $d$-regular simple graph (including odd $d$) admits a spanning subgraph whose degrees all lie in $\{k - 1, k\}$ for every even integer $k \le d$.

**Main declarations**

- `SimpleGraph.isKFactorable_two_of_forall_ncard_neighborSet`, `SimpleGraph.isKFactorable_two_of_isRegularOfDegree`: every finite $(2r)$-regular simple graph is `(2, r)`-factorable.
- `SimpleGraph.exists_isKFactor_two_of_isRegularOfDegree`: every finite $(2r)$-regular simple graph with $1 \le r$ admits a $2$-factor.
- `SimpleGraph.exists_isKFactor_of_even_of_isRegularOfDegree`: every finite $d$-regular simple graph with $d$ even admits a $k$-factor for every even $k \le d$.
- `SimpleGraph.hasGFFactor_sub_one_of_even_of_forall_ncard_neighborSet`, `SimpleGraph.hasGFFactor_sub_one_of_even_of_isRegularOfDegree`, `SimpleGraph.exists_spanning_subgraph_ncard_neighborSet_sub_one_le`, `SimpleGraph.exists_spanning_subgraph_degree_sub_one_le`: every finite $d$-regular simple graph admits a spanning subgraph with all vertex degrees in $\{k - 1, k\}$ for every even $k \le d$.
- `SimpleGraph.isKFactorable_two_top_fin_five`, `SimpleGraph.hasGFFactor_one_two_top_fin_four`, `SimpleGraph.sylvesterCubicGraph`, `SimpleGraph.isRegularOfDegree_sylvesterCubicGraph`, `SimpleGraph.not_exists_isKFactor_two_sylvesterCubicGraph`, `SimpleGraph.hasGFFactor_one_two_sylvesterCubicGraph`: concrete positive and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Petersen's 2-factor and 2-factorization theorems for finite even-regular simple graphs, even-k factor extraction, and existence of {k - 1, k}-factors for even k &lt;= d in arbitrary d-regular finite simple graphs. (15 declarations; Petersen 1891; Hakimi 1965; Kano 1986; Alon, Friedland & Kalai 1984)

**Sources**: [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Petersen 1891](https://doi.org/10.1007/bf02392606), *Die Theorie der regulären graphs*; [Hakimi 1965](https://doi.org/10.1016/0016-0032(65)90340-6), *On the degrees of the vertices of a directed graph*; [Kano 1986](https://doi.org/10.1016/0095-8956(86)90025-0), *Factors of regular graphs*; [Alon, Friedland & Kalai 1984](https://doi.org/10.1016/0095-8956(84)90047-9), *Regular subgraphs of almost regular graphs*


### Component-Regular Factors, Permutation Factors, and Petersen's 2-Factor Theorem

`PaperLib.Combinatorics.GraphFactor.PetersenTwoFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/PetersenTwoFactor.lean) · 59 public theorems · 4 definitions · 880 lines

This module develops component regularity on simple graphs (`SimpleGraph V`), component-regular `[a, b]`-factors, spanning `{1, 2}`- and `2`-factors generated by fixed-point-free permutations, component-regular `{1, 2}`-factors in finite regular graphs of positive degree, and Petersen's theorems on `2`-factors, `2`-factorizations, and even-degree factors of finite even-regular graphs.

**Main declarations**

- `SimpleGraph.IsComponentRegularNcard`, `SimpleGraph.isComponentRegularNcard_of_adj`, `SimpleGraph.isComponentRegularNcard_iff_forall_adj`, `SimpleGraph.isComponentRegularNcard_iff_degree`, `SimpleGraph.IsKFactor.ncard_neighborSet`, `SimpleGraph.IsKFactor.isComponentRegularNcard`, `SimpleGraph.Iso.isComponentRegularNcard_iff`, `SimpleGraph.isComponentRegularNcard_iff_forall_connectedComponent`, `SimpleGraph.ncard_neighborSet_induce_connectedComponent_supp`, `SimpleGraph.isRegularOfDegree_induce_connectedComponent_supp_iff`
- `SimpleGraph.partitionUnion`, `SimpleGraph.partitionUnion_adj`, `SimpleGraph.partitionUnion_le_iff`, `SimpleGraph.ncard_neighborSet_partitionUnion_of_mem`, `SimpleGraph.ncard_neighborSet_partitionUnion_of_mem_compl`, `SimpleGraph.IsComponentRegularNcard.partitionUnion`
- `SimpleGraph.IsComponentRegularFactor`, `SimpleGraph.isComponentRegularFactor_iff_degree`, `SimpleGraph.IsKFactor.isComponentRegularFactor`, `SimpleGraph.isComponentRegularFactor_partitionUnion`, `SimpleGraph.Iso.isComponentRegularFactor_iff`, `SimpleGraph.Iso.exists_isComponentRegularFactor_iff`
- `SimpleGraph.permFactorGraph`, `SimpleGraph.neighborSet_permFactorGraph`, `SimpleGraph.ncard_neighborSet_permFactorGraph_of_apply_apply_eq`, `SimpleGraph.ncard_neighborSet_permFactorGraph_of_apply_apply_ne`, `SimpleGraph.isComponentRegularNcard_permFactorGraph`, `SimpleGraph.isComponentRegularFactor_permFactorGraph`, `SimpleGraph.isKFactor_two_permFactorGraph`
- `SimpleGraph.exists_isComponentRegularFactor_one_two_of_isRegularOfDegree`
- `SimpleGraph.exists_isKFactor_two_of_isRegularOfDegree_two_mul`, `SimpleGraph.isKFactorable_two_of_isRegularOfDegree_two_mul`, `SimpleGraph.exists_isKFactor_two_mul_of_isRegularOfDegree_two_mul`

**Literature-linked results**

- *theorem, close match* — Establishes component-regularity characterizations, permutation-factor degree bounds, existence of component-regular {1, 2}-factors in positive-degree regular graphs, and Petersen's 2-factor and even-factor theorems. (59 declarations; Petersen 1891; Kano 1986; Bollobás, Saito & Wormald 1985; Dulmage & Mendelsohn 1958)

**Sources**: [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Petersen 1891](https://doi.org/10.1007/bf02392606), *Die Theorie der regulären graphs*; [Kano 1986](https://doi.org/10.1016/0095-8956(86)90025-0), *Factors of regular graphs*; [Bollobás, Saito & Wormald 1985](https://doi.org/10.1002/jgt.3190090107), *Regular factors of regular graphs*; [Dulmage & Mendelsohn 1958](https://doi.org/10.4153/cjm-1958-052-0), *Coverings of Bipartite Graphs*


### Multigraph Set-Factors, Spanning $f'$-Trees, and Hamiltonian Path Reduction

`PaperLib.Combinatorics.GraphFactor.SetFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/SetFactor.lean) · 48 public theorems · 5 definitions · 434 lines

This module develops degree-set factors ($A$-factors for $A \subseteq \mathbb{Z}$), degree-bounded spanning trees (spanning $f'$-trees for $f' : V(G) \to \mathbb{N}$), and the reduction from multigraph Hamiltonian paths to spanning $2$-trees directly on Mathlib's multigraph carrier `Graph α β`.

**Main declarations**

- `Graph.IsSetFactor`, `Graph.HasSetFactor`, `Graph.isSetFactor_iff_degree`, `Graph.isGFFactor_iff_isSetFactor_Icc`: multigraph $A$-factors for $A : \mathrm{Set}\,\mathbb{Z}$, their finite-edge `Graph.degree` characterization, monotonicity, and equivalence between constant $(a, b)$-factors and `[a, b]`-factors.
- `Graph.IsSpanningFTree`, `Graph.HasSpanningFTree`, `Graph.isSpanningFTree_iff_degree`, `Graph.IsSpanningFTree.isGFFactor`, `Graph.IsSpanningFTree.mono_bound`, `Graph.IsSpanningFTree.of_isSpanningSubgraph`: spanning trees bounded above in valency by `f' : V(G) → ℕ`.
- `Graph.HasHamiltonianPath`, `Graph.Walk.IsHamiltonianPath.isSpanningTree_restrict`, `Graph.Walk.IsHamiltonianPath.degree_restrict_le_two`, `Graph.Walk.IsHamiltonianPath.isSpanningFTree_two`, `Graph.HasHamiltonianPath.hasSpanningFTree_two`: existence of Hamiltonian paths in multigraphs and the spanning $2$-tree traced by the edges of a Hamiltonian path.

**Literature-linked results**

- *theorem, close match* — Proves equivalence between constant (a, b)-factors and [a, b]-set-factors, properties of degree-bounded spanning trees, and the characterization of multigraph Hamiltonian paths as spanning 2-trees. (48 declarations; Lovász 1970; Kirkpatrick & Hell 1983; Nash-Williams 1961; Plummer 2007)

**Sources**: [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Lovász 1970](https://doi.org/10.1016/s0021-9800(70)80033-3), *Subgraphs with prescribed valencies*; [Kirkpatrick & Hell 1983](https://doi.org/10.1137/0212040), *On the Complexity of General Graph Factor Problems*; [Murota 2006](https://doi.org/10.1137/040618710), *M-Convex Functions on Jump Systems: A General Framework for Minsquare Graph Factor Problem*; [Nash-Williams 1961](https://doi.org/10.1112/jlms/s1-36.1.445), *Edge-Disjoint Spanning Trees of Finite Graphs*; [Plummer 2007](https://doi.org/10.1016/j.disc.2005.11.059), *Graph factors and factorization: 1985-2003: A survey*


### Bipartite `(g, f)`-Factor Criteria on `SimpleGraph (X ⊕ Y)`

`PaperLib.Combinatorics.GraphFactor.SimpleBipartite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/SimpleBipartite.lean) · 15 public theorems · 5 definitions · 505 lines

This module specializes the multigraph Cymer–Kano and Heinrich–Hell–Kirkpatrick–Liu bipartite `(g, f)`-factor criteria (`PaperLib.Combinatorics.GraphFactor.BipartiteFactor`) to simple bipartite graphs on a disjoint sum of finite vertex parts `X ⊕ Y`:

1. the relation-induced bipartite simple-graph constructor `SimpleGraph.ofBipartiteRel` together with its adjacency, decidability, and `completeBipartiteGraph` characterizations;
2. the full-side and neighborhood-filtered Cymer–Kano `(g, f)`-factor characterizations (`SimpleGraph.hasGFFactor_sum_iff_cymerKano` and `SimpleGraph.hasGFFactor_sum_iff_cymerKano_neighbor`) on `SimpleGraph (X ⊕ Y)`;
3. the Heinrich–Hell–Kirkpatrick–Liu deleted-subgraph `(g, f)`-factor characterizations in full-vertex (`SimpleGraph.hasGFFactor_sum_iff_heinrich`), split-parts (`SimpleGraph.hasGFFactor_sum_iff_heinrich_parts`), and surviving-complement (`SimpleGraph.hasGFFactor_sum_iff_heinrich_compl`) forms;
4. sharpness of the hypothesis `∀ v, g v ≤ f v` (`SimpleGraph.completeBipartite_bool_cymerKano_heinrich_not_hasGFFactor`) together with existence and non-existence examples on `SimpleGraph (X ⊕ Y)` (`SimpleGraph.hasGFFactor_completeBipartiteGraph_of_nontrivial` and `SimpleGraph.exists_bipartite_not_hasGFFactor_of_nontrivial`).

**Main declarations**

- `SimpleGraph.ofBipartiteRel`, `SimpleGraph.ofBipartiteRel_def`, `SimpleGraph.ofBipartiteRel_adj_inl_inr`, `SimpleGraph.ofBipartiteRel_adj_inr_inl`, `SimpleGraph.not_ofBipartiteRel_adj_inl_inl`, `SimpleGraph.not_ofBipartiteRel_adj_inr_inr`, `SimpleGraph.ofBipartiteRel_bipartite`, `SimpleGraph.instDecidableRelOfBipartiteRel`, `SimpleGraph.ofBipartiteRel_true`: bipartite simple-graph constructor on `X ⊕ Y`.
- `SimpleGraph.hasGFFactor_sum_iff_cymerKano`, `SimpleGraph.hasGFFactor_sum_iff_cymerKano_neighbor`: Cymer–Kano bipartite `(g, f)`-factor criteria on `SimpleGraph (X ⊕ Y)`.
- `SimpleGraph.hasGFFactor_sum_iff_heinrich`, `SimpleGraph.hasGFFactor_sum_iff_heinrich_parts`, `SimpleGraph.hasGFFactor_sum_iff_heinrich_compl`: Heinrich–Hell–Kirkpatrick–Liu deleted-subgraph `(g, f)`-factor criteria on `SimpleGraph (X ⊕ Y)`.
- `SimpleGraph.completeBipartite_bool_cymerKano_heinrich_not_hasGFFactor`, `SimpleGraph.hasGFFactor_completeBipartiteGraph_of_nontrivial`, `SimpleGraph.exists_bipartite_not_hasGFFactor_of_nontrivial`: sharpness of `g ≤ f` and existence/non-existence examples on `SimpleGraph (X ⊕ Y)`.

**Literature-linked results**

- *theorem, close match* — Specializes the min-sum and Heinrich-Hell-Kirkpatrick-Liu deleted-subgraph (g, f)-factor characterizations to finite bipartite simple graphs on X + Y. (15 declarations; Heinrich, Hell, Kirkpatrick & Liu 1990; Anstee 1990; Dulmage & Mendelsohn 1958; Plummer 2007)

**Sources**: [Asratian, Denley & Häggkvist 1998](https://doi.org/10.1017/cbo9780511984068), *Bipartite Graphs and their Applications*; [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Heinrich, Hell, Kirkpatrick & Liu 1990](https://doi.org/10.1016/0012-365x(90)90387-w), *A simple existence criterion for (g &lt; f)-factors*; [Dulmage & Mendelsohn 1958](https://doi.org/10.4153/cjm-1958-052-0), *Coverings of Bipartite Graphs*; [Anstee 1990](https://doi.org/10.1016/0166-218x(90)90126-w), *Simplified existence theorems for (g, f)-factors*; [Plummer 2007](https://doi.org/10.1016/j.disc.2005.11.059), *Graph factors and factorization: 1985-2003: A survey*


### Petersen's 2-Factor Decomposition Theorem for Regular Multigraphs

`PaperLib.Combinatorics.GraphFactor.TwoFactorDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/TwoFactorDecomposition.lean) · 24 public theorems · 5 definitions · 578 lines

This module formalizes $2$-factors (`Graph.IsTwoFactor`) and $2$-factorizations (`Graph.IsTwoFactorization`) for multigraphs `G : Graph α β`, union and restriction degree identities for edge-disjoint $2$-factor families, and Petersen's 1891 $2$-factor decomposition theorem (`Graph.exists_isTwoFactorization_of_isRegularOfDegree_two_mul`): every finite loopless $(2d)$-regular multigraph decomposes into $d$ edge-disjoint $2$-factors, proved under standard Lean axioms via Hakimi's prescribed-indegree orientation theorem and Kőnig's bipartite perfect matching decomposition.

**Main declarations**

- `Graph.IsTwoFactor`, `Graph.isTwoFactor_def`, `Graph.isTwoFactor_iff`: spanning $2$-regular subgraphs of a multigraph, with projection lemmas (`Graph.IsTwoFactor.isSpanningSubgraph`, `Graph.IsTwoFactor.le`, `Graph.IsTwoFactor.vertexSet_eq`, `Graph.IsTwoFactor.edgeSet_subset`, `Graph.IsTwoFactor.isRegularOfDegree`, `Graph.IsTwoFactor.loopless`).
- `Graph.IsTwoFactorization`, `Graph.isTwoFactorization_def`, `Graph.isTwoFactorization_iff`: edge-disjoint families of $2$-factors whose edge sets partition `E(G)`, with projection and restriction API (`Graph.IsTwoFactorization.edgeSet_restrict_biUnion`, `Graph.IsTwoFactorization.isRegularOfDegree_restrict_biUnion`, `Graph.isRegularOfDegree_two_mul_of_isTwoFactorization`).
- `Graph.exists_isTwoFactorization_of_isRegularOfDegree_two_mul`: Petersen's 1891 theorem for finite loopless $(2d)$-regular multigraphs.
- Base-case and sharpness witnesses: `Graph.exists_isTwoFactorization_zero`, `Graph.exists_isTwoFactorization_banana_two_edges`, `Graph.exists_isTwoFactorization_banana_four_edges`, `Graph.exists_isTwoFactorization_ofSimpleGraph_top_fin_three`, and `Graph.not_exists_isTwoFactorization_ofSimpleGraph_top_fin_four`.

**Literature-linked results**

- *theorem, close match* — Proves degree additivity over edge-disjoint 2-factor families and Petersen's theorem decomposing every finite loopless (2d)-regular multigraph into d edge-disjoint 2-factors. (24 declarations; Petersen 1891; Hakimi 1965; Dulmage & Mendelsohn 1958; Plummer 2007)

**Sources**: [Akiyama & Kano 2011](https://doi.org/10.1007/978-3-642-21919-1), *Factors and Factorizations of Graphs*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Petersen 1891](https://doi.org/10.1007/bf02392606), *Die Theorie der regulären graphs*; [Hakimi 1965](https://doi.org/10.1016/0016-0032(65)90340-6), *On the degrees of the vertices of a directed graph*; [Dulmage & Mendelsohn 1958](https://doi.org/10.4153/cjm-1958-052-0), *Coverings of Bipartite Graphs*; [Plummer 2007](https://doi.org/10.1016/j.disc.2005.11.059), *Graph factors and factorization: 1985-2003: A survey*


### 2-Matchings, Contraction, Tutte–Berge Formula, and Generalized Cycles

`PaperLib.Combinatorics.GraphFactor.TwoMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphFactor/TwoMatching.lean) · 67 public theorems · 6 definitions · 874 lines

This module develops fractional-capacity-$2$ integer matchings (**2-matchings**) on finite simple graphs `G : SimpleGraph V`, vertex-set **contraction** of independent sets, the **Tutte–Berge formula for 2-matchings**, edge-copy list realization, and **generalized cycles**.

**Main declarations**

- `SimpleGraph.IsTwoMatching`, `SimpleGraph.twoMatchingSize`, `SimpleGraph.two_mul_twoMatchingSize_eq_sum`, `SimpleGraph.IsTwoMatching.twoMatchingSize_le_card`: edge-weight functions `w : Sym2 V → ℕ` supported on `G.edgeSet` with `w e ≤ 2` and incident vertex sum `≤ 2`, their total weight `∑ e ∈ G.edgeFinset, w e`, and the degree-sum identity.
- `SimpleGraph.contraction`, `SimpleGraph.IsContractingWith`, `SimpleGraph.IsContracting`: contraction $|S| - |N_G(S)|$ (built on `SimpleGraph.externalNeighbors`) and $c$-contracting / contracting independent sets with monotonicity and subset/difference APIs.
- `SimpleGraph.twoMatchingSize_le_card_sub_contraction`, `SimpleGraph.exists_twoMatching_tutte_berge`, `SimpleGraph.exists_twoMatching_of_not_isContractingWith`, `SimpleGraph.exists_twoMatching_card_of_not_isContracting`: weak duality, the Tutte–Berge minimax theorem for 2-matchings proved unconditionally via the deficiency form of Hall's theorem (`Finset.exists_partialInjective_card_add_card_eq_card_add_card_biUnion`), and characterizations when no $c$-contracting (or contracting) independent set exists.
- `SimpleGraph.IsTwoMatching.exists_edgeCopyList`: realization of any 2-matching as a list of oriented graph edges with total length `G.twoMatchingSize w` and at most `2` incidences per vertex.
- `SimpleGraph.IsGeneralizedCycle`, `SimpleGraph.IsGeneralizedCycle.mono`, `SimpleGraph.IsGeneralizedCycle.subset_component`, `SimpleGraph.IsGeneralizedCycle.card_inter_indepSet_le`, `SimpleGraph.IsGeneralizedCycle.card_inter_indepSet_le_of_two_le_card`: empty sets, singletons, adjacent vertex pairs, and vertex sets of simple cycles, together with component containment and independence intersection bounds.
- Concrete nontrivial witnesses on `Fin 3` and `Fin 4` ($K_3$, $C_4$, and $K_{1,3}$).

**Literature-linked results**

- *theorem, close match* — Establishes submodularity and structural properties of contracting independent sets, the Tutte-Berge minimax formula for maximum 2-matching size, and decomposition of 2-matchings into generalized cycles. (67 declarations; Nemhauser & Trotter 1975; Pulleyblank 1987; Bourjolly & Pulleyblank 1989; Tutte 1954)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Nemhauser & Trotter 1975](https://doi.org/10.1007/bf01580444), *Vertex packings: Structural properties and algorithms*; [Pulleyblank 1987](https://doi.org/10.1016/0166-218x(87)90053-9), *Fractional matchings and the Edmonds-Gallai theorem*; [Bourjolly & Pulleyblank 1989](https://doi.org/10.1016/0166-218x(92)90273-d), *König-Egerváry graphs, 2-bicritical graphs and fractional matchings*; [Tutte 1954](https://doi.org/10.4153/cjm-1954-033-3), *A Short Proof of the Factor Theorem for Finite Graphs*


