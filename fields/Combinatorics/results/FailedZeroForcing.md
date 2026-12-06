# Failed Zero Forcing

Area `PaperLib.Combinatorics.FailedZeroForcing` of DeepMind's PaperLib: 7 modules, 347 public theorems, 44 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 76 | Failed Zero Forcing Sets, Stalled Sets, and Extremal Bounds |
| `Families` | 16 | Exact Failed Zero Forcing Numbers for Standard Graph Families |
| `Grid` | 7 | Failed Zero Forcing Numbers of Grid Graphs and Rook's Graphs |
| `KaryTree` | 46 | Rooted $m$-ary Trees, Full $m$-ary Trees, Complete $m$-ary Trees, and Twin-Leaf Modules |
| `Products` | 87 | Graph Products and Wheel Graphs |
| `Skew` | 64 | Skew Zero Forcing and Failed Skew Zero Forcing Numbers |
| `ZeroBlocking` | 51 | Zero Blocking Sets and the Zero Blocking Number |

### Failed Zero Forcing Sets, Stalled Sets, and Extremal Bounds

`PaperLib.Combinatorics.FailedZeroForcing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FailedZeroForcing/Basic.lean) · 76 public theorems · 7 definitions · 885 lines

Flags: 1 formalization caveat

Reusable Layer-3 foundations for failed zero forcing sets, stalled zero forcing sets, maximal and maximum failed zero forcing sets, minimum zero forcing sets, the failed zero forcing number $F(G)$, functorial forcing transfer and subgraph-to-supergraph two-uncolored-neighbor criteria, the Fetchie--Jacob--Saavedra extremal bounds and modular characterizations, and the Cartesian product lower bound.

**Main declarations**

- **Failed and stalled sets**: `SimpleGraph.IsFailedZeroForcingSet`, `SimpleGraph.IsFailedZeroForcingSet.anti`, `SimpleGraph.IsFailedZeroForcingSet.ne_univ`, `SimpleGraph.isFailedZeroForcingSet_empty`, `SimpleGraph.Iso.isFailedZeroForcingSet_image_iff`, `SimpleGraph.IsStalledZeroForcingSet`, `SimpleGraph.isStalledZeroForcingSet_iff_forall_not_zeroForces`, `SimpleGraph.isStalledZeroForcingSet_iff_two_uncolored_neighbors`, `SimpleGraph.isStalledZeroForcingSet_iff_zeroForcingClosure_eq`, `SimpleGraph.IsStalledZeroForcingSet.isFailedZeroForcingSet_of_ne_univ`, `SimpleGraph.isStalledZeroForcingSet_zeroForcingClosure`, `SimpleGraph.isStalledZeroForcingSet_compl_singleton_iff_isIsolated`, `SimpleGraph.isFailedZeroForcingSet_compl_singleton_iff_isIsolated`, `SimpleGraph.Iso.isStalledZeroForcingSet_image_iff`, `SimpleGraph.IsProperStalledZeroForcingSet`, `SimpleGraph.IsProperStalledZeroForcingSet.isFailedZeroForcingSet`, `SimpleGraph.not_isProperStalledZeroForcingSet_univ`.
- **Maximal, maximum, and minimum sets; failed zero forcing number**: `SimpleGraph.IsMaximalFailedZeroForcingSet`, `SimpleGraph.isMaximalFailedZeroForcingSet_iff_insert`, `SimpleGraph.IsMaximalFailedZeroForcingSet.isStalledZeroForcingSet`, `SimpleGraph.IsMaximalFailedZeroForcingSet.isProperStalledZeroForcingSet`, `SimpleGraph.Iso.isMaximalFailedZeroForcingSet_image_iff`, `SimpleGraph.failedZeroForcingNumber`, `SimpleGraph.bddAbove_failedZeroForcing_ncard`, `SimpleGraph.IsFailedZeroForcingSet.ncard_le_failedZeroForcingNumber`, `SimpleGraph.failedZeroForcingNumber_le_iff`, `SimpleGraph.exists_isFailedZeroForcingSet_ncard_eq`, `SimpleGraph.failedZeroForcingNumber_eq_zero_of_isEmpty`, `SimpleGraph.Iso.failedZeroForcingNumber_eq`, `SimpleGraph.IsMaximumFailedZeroForcingSet`, `SimpleGraph.isMaximumFailedZeroForcingSet_iff_ncard_eq`, `SimpleGraph.exists_isMaximumFailedZeroForcingSet`, `SimpleGraph.IsMaximumFailedZeroForcingSet.isMaximalFailedZeroForcingSet`, `SimpleGraph.IsMaximumFailedZeroForcingSet.isStalledZeroForcingSet`, `SimpleGraph.IsMaximumFailedZeroForcingSet.isProperStalledZeroForcingSet`, `SimpleGraph.IsMinimumZeroForcingSet`, `SimpleGraph.isMinimumZeroForcingSet_iff_ncard_eq`, `SimpleGraph.exists_isMinimumZeroForcingSet`.
- **General transfer and forcing criteria**: `SimpleGraph.isZeroForcingSet_insert_iff_of_zeroForces`, `SimpleGraph.isZeroForcingSet_of_zeroForcingStep_subset`, `SimpleGraph.isStalledZeroForcingSet_of_le_of_two_uncolored_neighbors`, `SimpleGraph.isFailedZeroForcingSet_of_le_of_two_uncolored_neighbors`, `SimpleGraph.ncard_le_failedZeroForcingNumber_of_le_of_two_uncolored_neighbors`.
- **Fetchie--Jacob--Saavedra bounds and characterizations**: `SimpleGraph.zeroForcingNumber_le_failedZeroForcingNumber_add_one`, `SimpleGraph.failedZeroForcingNumber_add_one_le_natCard`, `SimpleGraph.failedZeroForcingNumber_le_card_sub_one`, `SimpleGraph.failedZeroForcingNumber_eq_card_sub_one_iff`, `SimpleGraph.isStalledZeroForcingSet_compl_pair_iff_isModule`, `SimpleGraph.Connected.failedZeroForcingNumber_eq_card_sub_two_iff`, `SimpleGraph.failedZeroForcingNumber_bot`, `SimpleGraph.failedZeroForcingNumber_top`.
- **Cartesian product lower bound**: `SimpleGraph.IsStalledZeroForcingSet.prod_univ`, `SimpleGraph.IsFailedZeroForcingSet.prod_univ`, `SimpleGraph.mul_failedZeroForcingNumber_le_boxProd_left`, `SimpleGraph.mul_failedZeroForcingNumber_le_boxProd_right`, `SimpleGraph.max_mul_failedZeroForcingNumber_le_boxProd`.

**Literature-linked results**

- *theorem, close match* — Proves two-uncolored-neighbor characterizations of stalled sets, equivalence of maximal failed and proper stalled sets, extremal bounds and graph-module characterizations for F(G), and Cartesian product lower bounds. (76 declarations; Barioli, Barrett, Fallat et al. 2012; Gentner, Penso, Rautenbach & Souza 2016; Edholm, Hogben, Huynh et al. 2010)

**Sources**: [Hogben, Lin & Shader 2022](https://doi.org/10.1090/surv/270), *Inverse Problems and Zero Forcing for Graphs*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Barioli, Barrett, Fallat et al. 2012](https://doi.org/10.1002/jgt.21637), *Parameters Related to Tree-Width, Zero Forcing, and Maximum Nullity of a Graph*; [Gentner, Penso, Rautenbach & Souza 2016](https://doi.org/10.1016/j.dam.2016.06.004), *Extremal values and bounds for the zero forcing number*; [Edholm, Hogben, Huynh et al. 2010](https://doi.org/10.1016/j.laa.2010.10.015), *Vertex and edge spread of zero forcing number, maximum nullity, and minimum rank of a graph*


### Exact Failed Zero Forcing Numbers for Standard Graph Families

`PaperLib.Combinatorics.FailedZeroForcing.Families` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FailedZeroForcing/Families.lean) · 16 public theorems · 0 definitions · 936 lines

This module establishes exact closed-form evaluations of `SimpleGraph.failedZeroForcingNumber` ($F(G)$) across standard finite graph families:

1. **Path graphs $P_n$**: single-endpoint and adjacent-pair zero forcing sets, and $F(P_n) = \lfloor (n - 1) / 2 \rfloor$.
2. **Cycle graphs $C_n$ ($n \ge 3$)**: adjacent-pair zero forcing sets and $F(C_n) = \lfloor n / 2 \rfloor$.
3. **Complete bipartite graphs $K_{V, W}$**: $F(K_{V, W}) = |V| + |W| - 2$ whenever $|V|, |W| \ge 1$ and $|V| + |W| \ge 3$.
4. **Wheel graphs $W_{k+1}$ (`SimpleGraph.wheelGraph k`)**: $F(W_4) = 2$, $F(W_5) = 3$, and $F(W_{k+1}) = \lfloor 2k / 3 \rfloor$ for $k \ge 5$.
5. **Full $m$-ary trees and non-full separation**: $F(T) = |V(T)| - 2$ for every finite full $m$-ary tree with $m \ge 2$ and $|V(T)| \ge 2$, together with the non-full complete binary tree witness $F(\mathrm{completeKaryTree}\ 2\ 4) = 1 < 4 - 2$.
6. **Petersen graph**: $F(\mathrm{Pet}) = 6$, proved via the $4$-vertex complement witness and a girth-$5$ parity analysis of proper stalled sets.
7. **Complete strong and lexicographic products**: $F(K_V \boxtimes K_W) = |V| \cdot |W| - 2$ and $F(K_V[K_W]) = |V| \cdot |W| - 2$ whenever $|V| \cdot |W| \ge 2$.

**Main declarations**

- **Path graphs**: `SimpleGraph.isZeroForcingSet_pathGraph_singleton_zero`, `SimpleGraph.isZeroForcingSet_pathGraph_singleton_last`, `SimpleGraph.isZeroForcingSet_pathGraph_singleton_of_endpoint`, `SimpleGraph.isZeroForcingSet_pathGraph_pair_of_adj`, `SimpleGraph.failedZeroForcingNumber_pathGraph`.
- **Cycle graphs**: `SimpleGraph.isZeroForcingSet_cycleGraph_pair_of_adj`, `SimpleGraph.failedZeroForcingNumber_cycleGraph`.
- **Complete bipartite graphs**: `SimpleGraph.failedZeroForcingNumber_completeBipartiteGraph`.
- **Wheel graphs**: `SimpleGraph.failedZeroForcingNumber_wheelGraph_three`, `SimpleGraph.failedZeroForcingNumber_wheelGraph_four`, `SimpleGraph.failedZeroForcingNumber_wheelGraph_of_five_le`.
- **Full $m$-ary trees and separation witness**: `SimpleGraph.IsFullKaryTree.failedZeroForcingNumber_eq_card_sub_two`, `SimpleGraph.failedZeroForcingNumber_completeKaryTree_two_four`.
- **Petersen graph**: `SimpleGraph.failedZeroForcingNumber_petersenGraph`.
- **Complete strong and lexicographic products**: `SimpleGraph.failedZeroForcingNumber_top_strongProd`, `SimpleGraph.failedZeroForcingNumber_top_lexProd`.

**Literature-linked results**

- *theorem, close match* — Proves exact closed-form evaluations of failedZeroForcingNumber on paths, cycles, complete bipartite graphs, wheel graphs, full m-ary trees, the Petersen graph, and complete strong and lexicographic products. (16 declarations; Barioli, Barrett, Fallat et al. 2012; Gentner, Penso, Rautenbach & Souza 2016; Row 2011)

**Sources**: [Hogben, Lin & Shader 2022](https://doi.org/10.1090/surv/270), *Inverse Problems and Zero Forcing for Graphs*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Barioli, Barrett, Fallat et al. 2012](https://doi.org/10.1002/jgt.21637), *Parameters Related to Tree-Width, Zero Forcing, and Maximum Nullity of a Graph*; [Gentner, Penso, Rautenbach & Souza 2016](https://doi.org/10.1016/j.dam.2016.06.004), *Extremal values and bounds for the zero forcing number*; [Row 2011](https://doi.org/10.1016/j.laa.2011.05.012), *A technique for computing the zero forcing number of a graph with a cut-vertex*


### Failed Zero Forcing Numbers of Grid Graphs and Rook's Graphs

`PaperLib.Combinatorics.FailedZeroForcing.Grid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FailedZeroForcing/Grid.lean) · 7 public theorems · 3 definitions · 669 lines

Exact failed zero forcing formulas and sharp upper bounds for Cartesian products of path graphs $P_n \mathbin{\square} P_m$ and complete graphs $K_n \mathbin{\square} K_m$ (rook's graphs), building directly on `PaperLib.Combinatorics.FailedZeroForcing.Basic`.

**Main declarations**

- **Rectangular and square grid graphs**: `SimpleGraph.isStalledZeroForcingSet_pathGraph_boxProd_offDiagonal`, `SimpleGraph.failedZeroForcingNumber_pathGraph_boxProd_le`, `SimpleGraph.failedZeroForcingNumber_pathGraph_boxProd_self`.
- **Rook's graphs**: `SimpleGraph.isStalledZeroForcingSet_top_boxProd_top_compl_pair_prod`, `SimpleGraph.failedZeroForcingNumber_top_boxProd_top`, `SimpleGraph.failedZeroForcingNumber_completeGraph_boxProd`, `SimpleGraph.failedZeroForcingNumber_completeGraph_boxProd_comm`.

**Literature-linked results**

- *theorem, close match* — Proves off-diagonal stalled-set constructions and sharp bounds for failedZeroForcingNumber on rectangular and square grids P_n box P_m and exact values on rook graphs K_n box K_m. (7 declarations; Dorfling & Henning 2005; Haynes, Hedetniemi, Hedetniemi & Henning 2002; Barioli, Barrett, Fallat et al. 2012)

**Sources**: [Hogben, Lin & Shader 2022](https://doi.org/10.1090/surv/270), *Inverse Problems and Zero Forcing for Graphs*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Dorfling & Henning 2005](https://doi.org/10.1016/j.dam.2005.08.006), *A note on power domination in grid graphs*; [Haynes, Hedetniemi, Hedetniemi & Henning 2002](https://doi.org/10.1137/s0895480100375831), *Domination in Graphs Applied to Electric Power Networks*; [Barioli, Barrett, Fallat et al. 2012](https://doi.org/10.1002/jgt.21637), *Parameters Related to Tree-Width, Zero Forcing, and Maximum Nullity of a Graph*


### Rooted $m$-ary Trees, Full $m$-ary Trees, Complete $m$-ary Trees, and Twin-Leaf Modules

`PaperLib.Combinatorics.FailedZeroForcing.KaryTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FailedZeroForcing/KaryTree.lean) · 46 public theorems · 6 definitions · 607 lines

Flags: 1 formalization caveat

This module develops rooted $m$-ary trees, full $m$-ary trees, complete $m$-ary trees in breadth-first heap indexing, and the existence of twin-leaf $2$-element graph modules in finite full $m$-ary trees directly on top of `SimpleGraph.IsTree.children` (`PaperLib.Combinatorics.SimpleGraph.RootedTree`) and `SimpleGraph.IsModule` (`PaperLib.Combinatorics.StructuralDecomposition.Modular`).

**Main declarations**

- `SimpleGraph.IsRootedKaryTree`, `SimpleGraph.IsKaryTree`, `SimpleGraph.IsRootedFullKaryTree`, `SimpleGraph.IsFullKaryTree`, together with their `_def`, `_iff`, monotonicity, implication bridges, and graph-isomorphism invariance lemmas (`SimpleGraph.Iso.isRootedKaryTree_iff`, `SimpleGraph.Iso.isKaryTree_iff`, `SimpleGraph.Iso.isRootedFullKaryTree_iff`, `SimpleGraph.Iso.isFullKaryTree_iff`).
- `SimpleGraph.IsTree.isModule_pair_of_children_empty`, `SimpleGraph.IsRootedFullKaryTree.exists_isModule_ncard_two`, `SimpleGraph.IsFullKaryTree.exists_isModule_ncard_two`: every finite full $m$-ary tree with `2 ≤ m` and `2 ≤ Nat.card V` contains a $2$-element module consisting of sibling leaves.
- `SimpleGraph.completeKaryTree`, `SimpleGraph.completeKaryTree_adj`, `SimpleGraph.instDecidableRelCompleteKaryTreeAdj`, `SimpleGraph.isTree_completeKaryTree`, `SimpleGraph.isChild_completeKaryTree_iff`, `SimpleGraph.isRootedKaryTree_completeKaryTree`, `SimpleGraph.isKaryTree_completeKaryTree`: canonical breadth-first complete $m$-ary trees on `Fin n`.
- `SimpleGraph.completeKaryTreeTwoFourIsoPathGraphFour`, `SimpleGraph.isKaryTree_completeKaryTree_two_four`, `SimpleGraph.not_isFullKaryTree_completeKaryTree_two_four`, `SimpleGraph.isFullKaryTree_completeKaryTree_two_three`, `SimpleGraph.isFullKaryTree_bot_fin_one`, `SimpleGraph.not_isKaryTree_cycleGraph_three`: concrete isomorphism and `[Nontrivial]` positive, negative, and boundary witnesses.

**Literature-linked results**

- *theorem, close match* — Proves isomorphism invariance of m-ary tree predicates, existence of 2-element sibling-leaf modules in finite full m-ary trees (m >= 2), and tree/child properties of breadth-first completeKaryTree. (46 declarations; Row 2011; Barioli, Barrett, Fallat et al. 2012; Gentner, Penso, Rautenbach & Souza 2016)

**Sources**: [Hogben, Lin & Shader 2022](https://doi.org/10.1090/surv/270), *Inverse Problems and Zero Forcing for Graphs*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Row 2011](https://doi.org/10.1016/j.laa.2011.05.012), *A technique for computing the zero forcing number of a graph with a cut-vertex*; [Barioli, Barrett, Fallat et al. 2012](https://doi.org/10.1002/jgt.21637), *Parameters Related to Tree-Width, Zero Forcing, and Maximum Nullity of a Graph*; [Gentner, Penso, Rautenbach & Souza 2016](https://doi.org/10.1016/j.dam.2016.06.004), *Extremal values and bounds for the zero forcing number*


### Graph Products and Wheel Graphs

`PaperLib.Combinatorics.FailedZeroForcing.Products` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FailedZeroForcing/Products.lean) · 87 public theorems · 16 definitions · 868 lines

Reusable Layer-3 simple graph product and family constructions on canonical Mathlib `SimpleGraph` carriers: strong product bridges extending `PaperLib.Combinatorics.GrundyDomination.Basic`, the lexicographic product `SimpleGraph.lexProd`, the Frucht--Harary corona `SimpleGraph.corona`, and the wheel graph `SimpleGraph.wheelGraph`, together with adjacency characterizations, decidability instances, canonical embeddings and isomorphisms, isolation and connectivity criteria, complete-product identities, and graph-module classifications reusing `SimpleGraph.IsModule` from `PaperLib.Combinatorics.StructuralDecomposition.Modular`.

**Main declarations**

- **Strong product bridges**: `SimpleGraph.boxProd_le_strongProd`, `SimpleGraph.tensorProd_le_strongProd`, `SimpleGraph.isIsolated_strongProd_iff`, `SimpleGraph.Preconnected.strongProd`, `SimpleGraph.Connected.strongProd`, `SimpleGraph.completeGraph_strongProd_completeGraph`.
- **Lexicographic product**: `SimpleGraph.lexProd`, `SimpleGraph.lexProd_def`, `SimpleGraph.lexProd_adj`, `SimpleGraph.instDecidableRelLexProdAdj`, `SimpleGraph.neighborSet_lexProd`, `SimpleGraph.closedNeighborSet_lexProd`, `SimpleGraph.Embedding.lexProdFiber`, `SimpleGraph.Embedding.lexProdBase`, `SimpleGraph.Iso.lexProdCongr`, `SimpleGraph.Iso.lexProdAssoc`, `SimpleGraph.lexProdUniqueLeftIso`, `SimpleGraph.lexProdUniqueRightIso`, `SimpleGraph.strongProd_le_lexProd`, `SimpleGraph.boxProd_le_lexProd`, `SimpleGraph.isIsolated_lexProd_iff`, `SimpleGraph.Preconnected.lexProd`, `SimpleGraph.Connected.lexProd`, `SimpleGraph.Connected.lexProd_of_nontrivial`, `SimpleGraph.compl_lexProd`, `SimpleGraph.top_lexProd_top`, `SimpleGraph.completeGraph_lexProd_completeGraph`, `SimpleGraph.isModule_lexProd_fiber_of_isModule`, `SimpleGraph.isModule_lexProd_fiber_iff`, `SimpleGraph.isModule_lexProd_pair_same_fst_iff`, `SimpleGraph.isModule_lexProd_pair_ne_fst_iff`.
- **Frucht--Harary corona**: `SimpleGraph.corona`, `SimpleGraph.corona_def`, `SimpleGraph.corona_adj_inl_inl`, `SimpleGraph.corona_adj_inl_inr`, `SimpleGraph.corona_adj_inr_inl`, `SimpleGraph.corona_adj_inr_inr`, `SimpleGraph.instDecidableRelCoronaAdj`, `SimpleGraph.Embedding.coronaInl`, `SimpleGraph.Embedding.coronaFiber`, `SimpleGraph.Iso.coronaCongr`, `SimpleGraph.neighborSet_corona_inl`, `SimpleGraph.neighborSet_corona_inr`, `SimpleGraph.not_isIsolated_corona_of_nonempty`, `SimpleGraph.Preconnected.corona`, `SimpleGraph.Connected.corona`, `SimpleGraph.coronaLiftSet`, `SimpleGraph.coronaLiftSet_def`, `SimpleGraph.mem_coronaLiftSet_inl`, `SimpleGraph.mem_coronaLiftSet_inr`, `SimpleGraph.coronaLiftSet_eq`, `SimpleGraph.ncard_coronaLiftSet`, `SimpleGraph.isModule_corona_fiber_iff`, `SimpleGraph.isModule_corona_pair_inr_iff`, `SimpleGraph.exists_isModule_ncard_two_corona_iff`.
- **Wheel graphs**: `SimpleGraph.wheelGraph`, `SimpleGraph.wheelGraph_def`, `SimpleGraph.wheelGraph_adj_none_some`, `SimpleGraph.wheelGraph_adj_some_none`, `SimpleGraph.wheelGraph_adj_some_some`, `SimpleGraph.wheelGraph_adj_none_none`, `SimpleGraph.instDecidableRelWheelGraphAdj`, `SimpleGraph.Embedding.wheelGraphRim`, `SimpleGraph.connected_wheelGraph`, `SimpleGraph.not_isIsolated_wheelGraph`, `SimpleGraph.wheelGraph_eq_top_iff`, `SimpleGraph.wheelGraphThreeIsoTop`, `SimpleGraph.wheelGraphThreeIsoFinFour`, `SimpleGraph.isModule_wheelGraph_four_pair`.

**Literature-linked results**

- *theorem, close match* — Proves product inclusion hierarchies, isolation and connectivity criteria, complete-product identities, and 2-element graph-module classifications across strong products, lexicographic products, coronas, and wheels. (87 declarations; Frucht & Harary 1970; Sabidussi 1959; Edholm, Hogben, Huynh et al. 2010)

**Sources**: [Hogben, Lin & Shader 2022](https://doi.org/10.1090/surv/270), *Inverse Problems and Zero Forcing for Graphs*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Frucht & Harary 1970](https://doi.org/10.1007/bf01844162), *On the corona of two graphs*; [Sabidussi 1959](https://doi.org/10.1007/bf01162967), *Graph multiplication*; [Edholm, Hogben, Huynh et al. 2010](https://doi.org/10.1016/j.laa.2010.10.015), *Vertex and edge spread of zero forcing number, maximum nullity, and minimum rank of a graph*


### Skew Zero Forcing and Failed Skew Zero Forcing Numbers

`PaperLib.Combinatorics.FailedZeroForcing.Skew` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FailedZeroForcing/Skew.lean) · 64 public theorems · 9 definitions · 821 lines

Flags: 1 formalization caveat

Foundational theory of skew zero forcing, skew-stalled vertex sets, failed skew zero forcing sets, and the failed skew zero forcing number $F^{-}(G)$ on simple graphs, introduced by the IMA--ISU research group (2010) and Ansill--Jacob--Penzellna--Saavedra (2016).

**Main declarations**

- **Skew forcing step and closure**: `SimpleGraph.SkewZeroForces`, `SimpleGraph.skewZeroForcingStep`, `SimpleGraph.skewZeroForcingClosure`, `SimpleGraph.skewZeroForcingStep_iterate_natCard_eq_skewZeroForcingClosure`, `SimpleGraph.skewZeroForcingClosure_idem`.
- **Forcing, failed, and stalled sets**: `SimpleGraph.IsSkewZeroForcingSet`, `SimpleGraph.IsFailedSkewZeroForcingSet`, `SimpleGraph.IsStalledSkewZeroForcingSet`, `SimpleGraph.IsProperStalledSkewZeroForcingSet`, `SimpleGraph.isStalledSkewZeroForcingSet_iff_two_uncolored_neighbors`, `SimpleGraph.isStalledSkewZeroForcingSet_iff_skewZeroForcingClosure_eq`, `SimpleGraph.isStalledSkewZeroForcingSet_skewZeroForcingClosure`.
- **Failed skew zero forcing number**: `SimpleGraph.failedSkewZeroForcingNumber`, `SimpleGraph.IsMaximumFailedSkewZeroForcingSet`, `SimpleGraph.failedSkewZeroForcingNumber_eq_bot_iff`, `SimpleGraph.failedSkewZeroForcingNumber_eq_zero_iff`, `SimpleGraph.failedSkewZeroForcingNumber_eq_one_iff`, `SimpleGraph.coe_le_failedSkewZeroForcingNumber_iff`, `SimpleGraph.failedSkewZeroForcingNumber_le_coe_iff`, `SimpleGraph.Iso.failedSkewZeroForcingNumber_eq`.
- **Structural propagation and components**: `SimpleGraph.IsStalledSkewZeroForcingSet.mem_iff_of_degree_eq_two`, `SimpleGraph.IsStalledSkewZeroForcingSet.union_of_closed_adj`, `SimpleGraph.failedSkewZeroForcingNumber_bot_fin_one`, `SimpleGraph.failedSkewZeroForcingNumber_completeGraph_fin_two`.

**Literature-linked results**

- *theorem, close match* — Proves finite-step stabilization and idempotence of skewZeroForcingClosure, two-uncolored-neighbor stalled characterizations, isomorphism invariance, and extremal values of failedSkewZeroForcingNumber. (64 declarations; Barioli, Barrett, Fallat et al. 2012; Edholm, Hogben, Huynh et al. 2010; Gentner, Penso, Rautenbach & Souza 2016)

**Sources**: [Hogben, Lin & Shader 2022](https://doi.org/10.1090/surv/270), *Inverse Problems and Zero Forcing for Graphs*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Barioli, Barrett, Fallat et al. 2012](https://doi.org/10.1002/jgt.21637), *Parameters Related to Tree-Width, Zero Forcing, and Maximum Nullity of a Graph*; [Edholm, Hogben, Huynh et al. 2010](https://doi.org/10.1016/j.laa.2010.10.015), *Vertex and edge spread of zero forcing number, maximum nullity, and minimum rank of a graph*; [Gentner, Penso, Rautenbach & Souza 2016](https://doi.org/10.1016/j.dam.2016.06.004), *Extremal values and bounds for the zero forcing number*


### Zero Blocking Sets and the Zero Blocking Number

`PaperLib.Combinatorics.FailedZeroForcing.ZeroBlocking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FailedZeroForcing/ZeroBlocking.lean) · 51 public theorems · 3 definitions · 563 lines

Flags: 1 formalization caveat

Reusable foundations for zero blocking sets, blocking-set stalled criteria, the zero blocking number $B(G)$, exact duality $F(G) + B(G) = |V(G)|$ with the failed zero forcing number, minimum zero blocking sets, closed-form base values on empty and complete graphs, and concrete witnesses on $P_3$. All theorems are proved under standard Lean axioms.

**Main declarations**

- **Zero blocking sets**: `SimpleGraph.IsZeroBlockingSet`, `SimpleGraph.isZeroBlockingSet_def`, `SimpleGraph.isZeroBlockingSet_iff`, `SimpleGraph.isZeroBlockingSet_iff_not_isZeroForcingSet`, `SimpleGraph.isZeroBlockingSet_compl_iff`, `SimpleGraph.IsZeroBlockingSet.mono`, `SimpleGraph.IsZeroBlockingSet.nonempty`, `SimpleGraph.not_isZeroBlockingSet_empty`, `SimpleGraph.isZeroBlockingSet_univ`, `SimpleGraph.isZeroBlockingSet_univ_iff`, `SimpleGraph.Iso.isZeroBlockingSet_image_iff`, `SimpleGraph.isZeroBlockingSet_singleton_iff_isIsolated`.
- **Stalled and transfer criteria**: `SimpleGraph.isStalledZeroForcingSet_compl_iff`, `SimpleGraph.isStalledZeroForcingSet_compl_iff_forall_exists`, `SimpleGraph.isZeroBlockingSet_of_forall_exists_adj`, `SimpleGraph.isZeroBlockingSet_finset_of_forall_exists_adj`, `SimpleGraph.isStalledZeroForcingSet_compl_of_le`, `SimpleGraph.isZeroBlockingSet_of_le`, `SimpleGraph.isZeroBlockingSet_of_le_of_two_adj`.
- **Zero blocking number**: `SimpleGraph.zeroBlockingNumber`, `SimpleGraph.zeroBlockingNumber_def`, `SimpleGraph.zeroBlockingNumber_le_of_isZeroBlockingSet`, `SimpleGraph.zeroBlockingNumber_le_finset_card`, `SimpleGraph.exists_isZeroBlockingSet_ncard_eq`, `SimpleGraph.le_zeroBlockingNumber_iff`, `SimpleGraph.zeroBlockingNumber_eq_zero_of_isEmpty`, `SimpleGraph.zeroBlockingNumber_le_natCard`, `SimpleGraph.zeroBlockingNumber_le_card`, `SimpleGraph.one_le_zeroBlockingNumber`, `SimpleGraph.zeroBlockingNumber_eq_zero_iff`, `SimpleGraph.Iso.zeroBlockingNumber_eq`.
- **Exact duality $F(G) + B(G) = |V(G)|$**: `SimpleGraph.failedZeroForcingNumber_add_zeroBlockingNumber_eq_natCard`, `SimpleGraph.failedZeroForcingNumber_add_zeroBlockingNumber_eq_card`, `SimpleGraph.zeroBlockingNumber_eq_natCard_sub_failedZeroForcingNumber`, `SimpleGraph.zeroBlockingNumber_eq_card_sub_failedZeroForcingNumber`, `SimpleGraph.zeroForcingNumber_le_natCard_sub_zeroBlockingNumber_add_one`, `SimpleGraph.zeroForcingNumber_add_zeroBlockingNumber_le_natCard_add_one`.
- **Minimum zero blocking sets**: `SimpleGraph.IsMinimumZeroBlockingSet`, `SimpleGraph.isMinimumZeroBlockingSet_def`, `SimpleGraph.isMinimumZeroBlockingSet_iff`, `SimpleGraph.isMinimumZeroBlockingSet_iff_ncard_eq`, `SimpleGraph.exists_isMinimumZeroBlockingSet`, `SimpleGraph.isMinimumZeroBlockingSet_iff_isMaximumFailedZeroForcingSet_compl`, `SimpleGraph.IsMinimumZeroBlockingSet.isStalledZeroForcingSet_compl`, `SimpleGraph.IsMinimumZeroBlockingSet.forall_exists_adj`, `SimpleGraph.Iso.isMinimumZeroBlockingSet_image_iff`.
- **Base values and witnesses**: `SimpleGraph.zeroBlockingNumber_bot`, `SimpleGraph.zeroBlockingNumber_top`, `SimpleGraph.zeroBlockingNumber_top_of_card_eq_one`, `SimpleGraph.isZeroBlockingSet_pathGraph_three_endpoints`, `SimpleGraph.not_isZeroBlockingSet_pathGraph_three_center`, `SimpleGraph.zeroBlockingNumber_pathGraph_three`, `SimpleGraph.isMinimumZeroBlockingSet_pathGraph_three`, `SimpleGraph.not_isMinimumZeroBlockingSet_pathGraph_three`.

**Literature-linked results**

- *theorem, close match* — Proves complement characterization of zero blocking sets against zero forcing sets, stalled-complement criteria, exact duality F(G) + B(G) = |V(G)|, and closed-form values on empty, complete, and P3 graphs. (51 declarations; Gentner, Penso, Rautenbach & Souza 2016; Barioli, Barrett, Fallat et al. 2012; Edholm, Hogben, Huynh et al. 2010)

**Sources**: [Hogben, Lin & Shader 2022](https://doi.org/10.1090/surv/270), *Inverse Problems and Zero Forcing for Graphs*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Gentner, Penso, Rautenbach & Souza 2016](https://doi.org/10.1016/j.dam.2016.06.004), *Extremal values and bounds for the zero forcing number*; [Barioli, Barrett, Fallat et al. 2012](https://doi.org/10.1002/jgt.21637), *Parameters Related to Tree-Width, Zero Forcing, and Maximum Nullity of a Graph*; [Edholm, Hogben, Huynh et al. 2010](https://doi.org/10.1016/j.laa.2010.10.015), *Vertex and edge spread of zero forcing number, maximum nullity, and minimum rank of a graph*


