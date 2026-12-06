# Grundy Domination

Area `PaperLib.Combinatorics.GrundyDomination` of DeepMind's PaperLib: 13 modules, 713 public theorems, 82 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 94 | Strong Graph Products, Grundy Domination, and Total Grundy Domination |
| `Bridges` | 51 | Cross-Product Equivalences and Zero Forcing Product Bounds for Grundy Domination |
| `ClawFreeCubic` | 9 | Zero Forcing in Claw-Free Cubic Graphs |
| `ClawFreeForcing` | 2 | Zero Forcing Upper Bounds for Claw-Free Cubic Graphs |
| `DiamondNecklaceForcing` | 5 | Zero Forcing and Independence Bounds for Diamond-Necklaces |
| `Forest` | 44 | Strong Product Grundy Multiplicativity for Caterpillars, Trees, and Forests |
| `Hypergraph` | 62 | Edge-Covering Hypergraphs, Grundy Covering Sequences, and Direct Products |
| `KForcing` | 90 | k-Forcing, Sequential k-Forcing Chains, and k-Forcing Number |
| `KGrundy` | 136 | k-Grundy Domination Parameters and Comparison Inequalities |
| `LGrundy` | 47 | L-Grundy Domination |
| `StarForcing` | 58 | Star Forcing, Bipartite Splits, and Induced Subgraph Bounds |
| `ZeroForcing` | 88 | Zero Forcing, Sequential Forcing Chains, and Z-Grundy Domination |
| `ZeroForcingComponents` | 27 | Connected-Component Decomposition and Minimal Zero Forcing Sets |

### Strong Graph Products, Grundy Domination, and Total Grundy Domination

`PaperLib.Combinatorics.GrundyDomination.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GrundyDomination/Basic.lean) · 94 public theorems · 18 definitions · 1,053 lines

Flags: 2 formalization caveats · states conjecture(s)

Reusable Layer-3 foundations for the strong product `G ⊠ H`, Grundy domination $\gamma_{\mathrm{gr}}(G)$ (closed neighborhood sequences), total Grundy domination $\gamma_{\mathrm{gr}}^t(G)$ (open neighborhood sequences), and the canonical open product conjectures on Mathlib `SimpleGraph` carriers.

**Main declarations**

- **Strong product**: `SimpleGraph.strongProd` (`⊠`), `strongProd_def`, `strongProd_adj`, `strongProd_adj_iff_three_cases`, `strongProd_eq_boxProd_sup_tensorProd`, `closedNeighborSet_strongProd`, `ncard_closedNeighborSet_strongProd`, `ncard_neighborSet_strongProd`, `Iso.strongProdComm`, `Iso.strongProdAssoc`, `Iso.strongProdCongr`, `Iso.strongProdSumDistrib`, `bot_strongProd_adj`, `strongProd_bot_adj`, `top_strongProd_top`.
- **Grundy domination**: `SimpleGraph.grundyFootprint`, `IsGrundySeq`, `grundyDominationNumber`, `grundyDominationNumber_bot`/`top`/`sum`/`pathGraph`/`eq_natCard_iff_eq_bot`, `grundyDominationNumber_mul_le_strongProd`, `grundyDominationNumber_top_strongProd`, `grundyDominationNumber_strongProd_top`, `grundyDominationNumber_bot_strongProd`, `grundyDominationNumber_strongProd_bot`, `grundyDominationNumber_sum_strongProd`.
- **Total Grundy domination**: `SimpleGraph.totalGrundyFootprint`, `IsTotalGrundySeq`, `totalGrundyDominationNumber`, `totalGrundyDominationNumber_bot`/`top`/`sum`, `nonIsolatedSet`, `totalGrundyDominationNumber_induce_nonIsolatedSet`, `nonIsolatedSet_tensorProd`, `Iso.induceNonIsolatedSetTensorProdIso`, `neighborSet_tensorProd`, `totalGrundyDominationNumber_mul_le_tensorProd`.
- **Open conjectures**: `SimpleGraph.GrundyStrongProductConjecture`, `grundyStrongProductConjecture_iff_le_mul`, `SimpleGraph.TotalGrundyDirectProductConjecture`, `totalGrundyDirectProductConjecture_iff_noIsolated`.

**Literature-linked results**

- *conjecture, exact match* — Formalizes the open Grundy domination strong product conjecture asserting multiplicativity of the Grundy domination number under strong products of finite simple graphs. (1 declaration; Brešar, Gologranc, Milanič et al. 2014; Brešar, Bujtás, Gologranc et al. 2017)
- *conjecture, exact match* — Formalizes the open total Grundy domination direct product conjecture asserting multiplicativity of the total Grundy domination number under tensor products of finite simple graphs. (1 declaration; Brešar, Henning & Rall 2016; Brešar, Bujtás, Gologranc et al. 2017)
- *theorem, close match* — Develops strong products of simple graphs, closed-neighborhood Grundy dominating sequences and numbers, open-neighborhood total Grundy dominating sequences and numbers, product supermultiplicativity, and equivalence reductions for the product conjectures. (94 declarations; Brešar, Gologranc, Milanič et al. 2014; Brešar, Henning & Rall 2016; Brešar, Bujtás, Gologranc et al. 2017)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Brešar, Gologranc, Milanič et al. 2014](https://doi.org/10.1016/j.disc.2014.07.016), *Dominating sequences in graphs*; [Brešar, Bujtás, Gologranc et al. 2017](https://doi.org/10.1016/j.disopt.2017.07.001), *Grundy dominating sequences and zero forcing sets*; [Brešar, Henning & Rall 2016](https://doi.org/10.1016/j.disc.2016.01.017), *Total dominating sequences in graphs*


### Cross-Product Equivalences and Zero Forcing Product Bounds for Grundy Domination

`PaperLib.Combinatorics.GrundyDomination.Bridges` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GrundyDomination/Bridges.lean) · 51 public theorems · 8 definitions · 1,088 lines

Reusable Layer-3 bridges connecting graph Grundy domination $\gamma_{\mathrm{gr}}$, total Grundy domination $\gamma_{\mathrm{gr}}^t$, hypergraph Grundy covering $\rho_{\mathrm{gr}}$, and zero forcing $Z$: closed/open neighborhood hypergraphs, co-bipartite doubles, hypergraph duality and Levi incidence graph (`Hypergraph.leviGraph`) product splits, the Brešar et al. (2017) five-way product conjecture equivalence, the bound $|V(G)| \le \gamma_{\mathrm{gr}}(G) + Z(G)$, and the Huang–Chang–Yeh (2010) strong-product zero forcing upper bound.

**Main declarations**

- **Neighborhood hypergraphs & co-bipartite double** (`SimpleGraph`): `closedNeighborhoodHypergraph`, `closedNeighborhoodHypergraphStrongProdIso`, `grundyCoveringNumber_closedNeighborhoodHypergraph`, `openNeighborhoodHypergraph`, `openNeighborhoodHypergraphTensorProdIso`, `grundyCoveringNumber_openNeighborhoodHypergraph`, `coBipartiteDouble`, `coBipartiteDouble_grundyDominationNumber_eq`, `totalGrundyDominationNumber_tensorProd_le_coBipartiteDouble_strongProd`.
- **Dual, Levi bridges & product equivalences** (`Hypergraph`): `dual`, `dual_finite_vertexSet`, `hasNonemptyEdges_dual`, `isEdgeCovering_dual`, `grundyCoveringNumber_dual`, `totalGrundyDominationNumber_leviGraph`, `totalGrundyDominationNumber_leviGraph_eq_two_mul`, `totalGrundyDominationNumber_leviGraph_tensorProd`, `product_grundy_multiplicativity_tfae`, `strongProd_grundy_imp_directProd_totalGrundy`, `directProd_totalGrundy_imp_hypergraphProd`, `hypergraphProd_imp_strongProd_grundy`, `strongProd_grundy_iff_directProd_totalGrundy`, `strongProd_grundy_iff_hypergraphProd`, `directProd_totalGrundy_iff_hypergraphProd`.
- **Zero forcing bounds** (`SimpleGraph`): `IsZGrundySeq.isGrundySeq`, `zGrundyDominationNumber_le_grundyDominationNumber`, `natCard_le_grundyDominationNumber_add_zeroForcingNumber`, `card_le_grundyDominationNumber_add_zeroForcingNumber`, `isZeroForcingSet_strongProd_union_prod`, `zeroForcingNumber_mul_le_natCard_mul_add`, `zeroForcingNumber_strongProd_add_mul_le`, `zeroForcingNumber_strongProd_le`, `intCast_zeroForcingNumber_strongProd_le`, `zGrundyDominationNumber_mul_le_strongProd`.

**Literature-linked results**

- *theorem, close match* — Establishes closed and open neighborhood hypergraphs, co-bipartite doubles, hypergraph duality and Levi-graph bridges, the multi-way equivalence between graph and hypergraph Grundy product multiplicativity, and strong-product zero forcing bounds. (51 declarations; Brešar, Bujtás, Gologranc et al. 2017; Brešar, Henning & Rall 2016; Huang, Chang & Yeh 2010)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Brešar, Bujtás, Gologranc et al. 2017](https://doi.org/10.1016/j.disopt.2017.07.001), *Grundy dominating sequences and zero forcing sets*; [Brešar, Henning & Rall 2016](https://doi.org/10.1016/j.disc.2016.01.017), *Total dominating sequences in graphs*; [Huang, Chang & Yeh 2010](https://doi.org/10.1016/j.laa.2010.01.001), *On minimum rank and zero forcing sets of a graph*


### Zero Forcing in Claw-Free Cubic Graphs

`PaperLib.Combinatorics.GrundyDomination.ClawFreeCubic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GrundyDomination/ClawFreeCubic.lean) · 9 public theorems · 1 definitions · 736 lines

Complete proofs under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) of the Davila–Henning (2020) and He–Li–Song–Ji (2024) upper bounds for the zero forcing number $Z(G)$ and independence number $\alpha(G)$ of finite connected claw-free cubic graphs, together with concrete base-case and hypothesis-sharpness evaluations and the derived bound $Z(G) \le \alpha(G) + 1$.

**Main declarations**

- **Concrete base-case and sharpness witnesses**: `SimpleGraph.zeroForcingNumber_completeGraph_fin_four`, `SimpleGraph.zeroForcingNumber_diamondNecklace_two`, `SimpleGraph.indepNum_diamondNecklace_two`, `SimpleGraph.zeroForcingNumber_boxProd_completeGraph_three_two`, `SimpleGraph.indepNum_boxProd_completeGraph_three_two`, `SimpleGraph.zeroForcingNumber_completeBipartiteGraph_three_three`.
- **Main zero forcing bounds**: `SimpleGraph.zeroForcingNumber_le_add_three_div_three_of_clawFree_cubic`, `SimpleGraph.zeroForcingNumber_le_indepNum_of_clawFree_cubic`, `SimpleGraph.zeroForcingNumber_le_indepNum_add_one_of_clawFree_cubic`.

**Literature-linked results**

- *theorem, close match* — Proves upper bounds on the zero forcing number of finite connected claw-free cubic graphs in terms of order and independence number, together with exact evaluations on small cubic benchmark graphs. (9 declarations; Gentner & Rautenbach 2018; Gentner, Penso, Rautenbach & Souza 2016; Amos, Caro, Davila & Pepper 2015)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Gentner & Rautenbach 2018](https://doi.org/10.1016/j.dam.2017.11.015), *Some bounds on the zero forcing number of a graph*; [Gentner, Penso, Rautenbach & Souza 2016](https://doi.org/10.1016/j.dam.2016.06.004), *Extremal values and bounds for the zero forcing number*; [Amos, Caro, Davila & Pepper 2015](https://doi.org/10.1016/j.dam.2014.08.029), *Upper bounds on the k-forcing number of a graph*


### Zero Forcing Upper Bounds for Claw-Free Cubic Graphs

`PaperLib.Combinatorics.GrundyDomination.ClawFreeForcing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GrundyDomination/ClawFreeForcing.lean) · 2 public theorems · 0 definitions · 762 lines

Establishes upper bounds on the zero forcing number of connected claw-free $3$-regular graphs $G \not\cong K_4$ in terms of the number of triangle and diamond units of their canonical unit decomposition `G.triangleEdgeSubgraph.ConnectedComponent`.

**Main Results**

- `SimpleGraph.zeroForcingNumber_le_card_units_add_one_of_exists_triangleUnit`: if $G$ is a connected claw-free $3$-regular graph not isomorphic to $K_4$ that contains at least one triangle unit, then $Z(G) \le u(G) + 1$, where $u(G)$ is the number of units of $G$.
- `SimpleGraph.zeroForcingNumber_le_card_units_of_forall_isTriangleUnit`: if $G$ is a connected claw-free $3$-regular graph not isomorphic to $K_4$ whose units are all triangle units and $u(G) \ge 4$, then $Z(G) \le u(G)$.

**Literature-linked results**

- *theorem, close match* — Establishes upper bounds on the zero forcing number of connected claw-free cubic graphs distinct from the complete graph on four vertices in terms of triangle and diamond units. (2 declarations; Gentner & Rautenbach 2018; Amos, Caro, Davila & Pepper 2015)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Gentner & Rautenbach 2018](https://doi.org/10.1016/j.dam.2017.11.015), *Some bounds on the zero forcing number of a graph*; [Amos, Caro, Davila & Pepper 2015](https://doi.org/10.1016/j.dam.2014.08.029), *Upper bounds on the k-forcing number of a graph*


### Zero Forcing and Independence Bounds for Diamond-Necklaces

`PaperLib.Combinatorics.GrundyDomination.DiamondNecklaceForcing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GrundyDomination/DiamondNecklaceForcing.lean) · 5 public theorems · 0 definitions · 349 lines

This module establishes a propagation principle for the zero forcing closure and derives explicit upper bounds on the zero forcing number and lower bounds on the independence number of the diamond-necklace graph `SimpleGraph.diamondNecklace k`.

**Main Results**

- `SimpleGraph.mem_zeroForcingClosure_of_forall_adj_ne_mem`: single-step propagation inside the zero forcing closure of a finite graph.
- `SimpleGraph.zeroForcingNumber_diamondNecklace_le`: for `k ≥ 2`, `Z(diamondNecklace k) ≤ k + 2`.
- `SimpleGraph.le_indepNum_diamondNecklace`: for `k ≥ 2`, `k + ⌊k / 2⌋ ≤ α(diamondNecklace k)`.
- `SimpleGraph.three_mul_zeroForcingNumber_diamondNecklace_le`: for `k ≥ 3`, `3 * Z(diamondNecklace k) ≤ |V| + 3`.
- `SimpleGraph.zeroForcingNumber_le_indepNum_diamondNecklace`: for `k ≥ 4`, `Z(diamondNecklace k) ≤ α(diamondNecklace k)`.

**Literature-linked results**

- *theorem, close match* — Derives a single-step zero-forcing closure propagation principle and proves upper bounds on the zero forcing number and lower bounds on the independence number of diamond-necklace graphs. (5 declarations; Gentner & Rautenbach 2018; Gentner, Penso, Rautenbach & Souza 2016)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Gentner & Rautenbach 2018](https://doi.org/10.1016/j.dam.2017.11.015), *Some bounds on the zero forcing number of a graph*; [Gentner, Penso, Rautenbach & Souza 2016](https://doi.org/10.1016/j.dam.2016.06.004), *Extremal values and bounds for the zero forcing number*


### Strong Product Grundy Multiplicativity for Caterpillars, Trees, and Forests

`PaperLib.Combinatorics.GrundyDomination.Forest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GrundyDomination/Forest.lean) · 44 public theorems · 5 definitions · 1,125 lines

This module defines caterpillars and caterpillar forests, evaluates the Grundy domination number of star graphs, caterpillars, and the 7-vertex subdivided claw, proves the closed-neighborhood rectangle cover and slice bounds for strong products, and establishes the Bell–Driscoll–Krop–Wolff theorem on strong-product multiplicativity of the Grundy domination number for finite forests, trees, and caterpillars.

**Main declarations**

- **Caterpillars & subdivided claw**: `SimpleGraph.IsCaterpillarForest`, `SimpleGraph.IsCaterpillar` (with `_def`, `_iff`, `induce`, `Iso` invariance, `pathGraph`/`starGraph` instances, and nontrivial positive/negative witnesses), `SimpleGraph.subdividedClaw`, `isTree_subdividedClaw`, `not_isCaterpillarForest_subdividedClaw`, `not_isCaterpillar_subdividedClaw`.
- **Rectangle cover, slice, and peeling bounds**: `isGrundySeq_snd_of_rectangle`, `grundyDominationNumber_strongProd_le_of_rectangle`, `grundyDominationNumber_le_of_rectangle`, `grundyDominationNumber_subdividedClaw`, `isGrundySeq_snd_of_footprint_fst_eq`, `IsGrundySeq.isGrundySeq_snd_of_fst_eq`, `grundyDominationNumber_strongProd_le_induce_compl_singleton_add_of_isClique`, `grundyDominationNumber_strongProd_le_induce_compl_singleton_add_of_leaf`.
- **Bell–Driscoll–Krop–Wolff multiplicativity & evaluations**: `IsAcyclic.grundyDominationNumber_strongProd(_right)`, `IsTree.grundyDominationNumber_strongProd(_right)`, `IsCaterpillarForest.grundyDominationNumber_strongProd(_right)`, `IsCaterpillar.grundyDominationNumber`, `IsCaterpillar.grundyDominationNumber_strongProd(_right)`, `grundyDominationNumber_starGraph`, `grundyDominationNumber_pathGraph_strongProd`, `grundyDominationNumber_starGraph_strongProd`.

**Literature-linked results**

- *theorem, close match* — Defines caterpillars, caterpillar forests, and the subdivided claw, proves rectangle-cover and leaf-peeling bounds for strong products, and establishes strong-product multiplicativity of the Grundy domination number for finite forests, trees, and caterpillars. (44 declarations; Brešar, Gologranc, Milanič et al. 2014; Brešar, Bujtás, Gologranc et al. 2017)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Brešar, Gologranc, Milanič et al. 2014](https://doi.org/10.1016/j.disc.2014.07.016), *Dominating sequences in graphs*; [Brešar, Bujtás, Gologranc et al. 2017](https://doi.org/10.1016/j.disopt.2017.07.001), *Grundy dominating sequences and zero forcing sets*


### Edge-Covering Hypergraphs, Grundy Covering Sequences, and Direct Products

`PaperLib.Combinatorics.GrundyDomination.Hypergraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GrundyDomination/Hypergraph.lean) · 62 public theorems · 11 definitions · 742 lines

Flags: 1 formalization caveat · states conjecture(s)

Reusable Layer-3 foundations for edge-covering hypergraphs, Grundy edge-covering sequences and Grundy covering numbers, hypergraph direct products, supermultiplicativity, the active-core reduction to covering hypergraphs with nonempty edges, and the canonical open hypergraph Grundy product conjecture.

**Main declarations**

- **Edge-covering hypergraphs**: `Hypergraph.IsEdgeCovering`, `Hypergraph.isEdgeCovering_iff_forall_mem`, `Hypergraph.isEdgeCovering_bot`, `Hypergraph.Iso.finite_vertexSet_iff`, `Hypergraph.Iso.hasNonemptyEdges_iff`, `Hypergraph.Iso.isEdgeCovering_iff`, and `[Nontrivial]` witnesses on `Fin 2`.
- **Grundy edge sequences & covering number**: `Hypergraph.grundyEdgeFootprint`, `Hypergraph.IsGrundyEdgeSeq`, `Hypergraph.isGrundyEdgeSeq_iff_not_subset_iUnion`, `Hypergraph.isGrundyEdgeSeq_nil`, `Hypergraph.isGrundyEdgeSeq_singleton_iff`, `Hypergraph.isGrundyEdgeSeq_concat_iff`, `Hypergraph.IsGrundyEdgeSeq.nodup`, `Hypergraph.IsGrundyEdgeSeq.length_le_ncard`, `Hypergraph.grundyCoveringNumber`, `Hypergraph.bddAbove_grundyEdgeSeq_lengths`, `Hypergraph.IsGrundyEdgeSeq.length_le_grundyCoveringNumber`, `Hypergraph.grundyCoveringNumber_le_iff`, `Hypergraph.exists_isGrundyEdgeSeq_length_eq`, `Hypergraph.grundyCoveringNumber_le_order`, `Hypergraph.grundyCoveringNumber_bot`, `Hypergraph.Iso.grundyCoveringNumber_eq`, and `[Nontrivial]` witnesses on `Fin 2`.
- **Hypergraph direct product & supermultiplicativity**: `Hypergraph.prod`, `Hypergraph.prod_vertexSet`, `Hypergraph.prod_edgeSet`, `Hypergraph.mem_prod_edgeSet_iff`, `Hypergraph.prod_finite_vertexSet`, `Hypergraph.HasNonemptyEdges.prod`, `Hypergraph.IsEdgeCovering.prod`, `Hypergraph.prodCommIso`, `Hypergraph.prodCongrIso`, `Hypergraph.IsGrundyEdgeSeq.prod_flatMap`, `Hypergraph.grundyCoveringNumber_mul_le_prod`.
- **Active core reduction**: `Hypergraph.activeCore`, `Hypergraph.activeCore_vertexSet`, `Hypergraph.activeCore_edgeSet`, `Hypergraph.activeCore_finite_vertexSet`, `Hypergraph.hasNonemptyEdges_activeCore`, `Hypergraph.isEdgeCovering_activeCore`, `Hypergraph.isGrundyEdgeSeq_activeCore_iff`, `Hypergraph.grundyCoveringNumber_activeCore`, `Hypergraph.activeCore_prod`, `Hypergraph.grundyCoveringNumber_prod_eq_mul_of_activeCore`.
- **Open hypergraph Grundy product conjecture**: `Hypergraph.GrundyProductConjecture`, `Hypergraph.GrundyProductConjectureCovering`, `Hypergraph.GrundyProductConjecture.grundyCoveringNumber_prod`, `Hypergraph.GrundyProductConjectureCovering.grundyCoveringNumber_prod`, `Hypergraph.grundyProductConjecture_iff_covering`, `Hypergraph.grundyProductConjecture_iff_le_mul`.

**Literature-linked results**

- *conjecture, exact match* — Formalizes the open hypergraph Grundy product conjecture asserting multiplicativity of the Grundy covering number under direct products of finite-vertex hypergraphs. (1 declaration; Brešar, Bujtás, Gologranc et al. 2017; Brešar, Gologranc, Milanič et al. 2014)
- *conjecture, exact match* — Formalizes the open edge-covering formulation of the hypergraph Grundy product conjecture for finite-vertex hypergraphs with nonempty edges and no isolated vertices. (1 declaration; Brešar, Bujtás, Gologranc et al. 2017; Brešar, Henning & Rall 2016)
- *theorem, close match* — Develops edge-covering hypergraphs, Grundy edge-covering sequences and covering numbers, hypergraph direct products, supermultiplicativity, and the active-core reduction. (62 declarations; Brešar, Bujtás, Gologranc et al. 2017; Brešar, Gologranc, Milanič et al. 2014)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Brešar, Bujtás, Gologranc et al. 2017](https://doi.org/10.1016/j.disopt.2017.07.001), *Grundy dominating sequences and zero forcing sets*; [Brešar, Gologranc, Milanič et al. 2014](https://doi.org/10.1016/j.disc.2014.07.016), *Dominating sequences in graphs*; [Brešar, Henning & Rall 2016](https://doi.org/10.1016/j.disc.2016.01.017), *Total dominating sequences in graphs*


### k-Forcing, Sequential k-Forcing Chains, and k-Forcing Number

`PaperLib.Combinatorics.GrundyDomination.KForcing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GrundyDomination/KForcing.lean) · 90 public theorems · 7 definitions · 887 lines

Flags: 1 formalization caveat

Reusable foundations for the graph $k$-forcing process, synchronous $k$-forcing closure, sequential $k$-forcing chains, the $k$-forcing number $Z_k(G)$, and closed-form evaluations on edgeless, complete, path, and star graphs.

**Main declarations**

- **k-forcing process**: `SimpleGraph.KForces`, `SimpleGraph.kForces_def`, `SimpleGraph.kForces_iff`, `SimpleGraph.kForces_zero`, `SimpleGraph.kForces_one_iff`, `SimpleGraph.KForces.mono_k`, `SimpleGraph.Iso.kForces_iff`, `SimpleGraph.kForcingStep`, `SimpleGraph.kForcingClosure`, `SimpleGraph.kForcingClosure_le_of_kForcingStep_eq`, `SimpleGraph.kForcingStep_iterate_natCard_eq_kForcingClosure`, `SimpleGraph.kForcingStep_kForcingClosure`, `SimpleGraph.kForcingClosure_idem`, `SimpleGraph.Iso.image_kForcingClosure`, and nontrivial witnesses on `pathGraph 3`.
- **k-forcing sets & k-forcing number**: `SimpleGraph.IsKForcingSet`, `SimpleGraph.isKForcingSet_zero_iff`, `SimpleGraph.isKForcingSet_one_iff`, `SimpleGraph.isKForcingSet_empty_iff`, `SimpleGraph.IsKForcingSet.inter_nonempty_of_forall_adj`, `SimpleGraph.kForcingNumber`, `SimpleGraph.exists_isKForcingSet_ncard_eq`, `SimpleGraph.le_kForcingNumber_iff`, `SimpleGraph.kForcingNumber_zero`, `SimpleGraph.kForcingNumber_one`, `SimpleGraph.kForcingNumber_antitone_k`, `SimpleGraph.kForcingNumber_le_zeroForcingNumber`, `SimpleGraph.kForcingNumber_eq_zero_iff`, `SimpleGraph.Iso.kForcingNumber_eq`, and witnesses on `⊤ : SimpleGraph (Fin 3)` and `pathGraph 3`.
- **Exact evaluations**: `SimpleGraph.kForcingNumber_bot`, `SimpleGraph.kForcingNumber_top_of_nonempty`, `SimpleGraph.kForcingNumber_top`, `SimpleGraph.kForcingNumber_top_of_le`, `SimpleGraph.kForcingNumber_pathGraph`, `SimpleGraph.kForcingNumber_starGraph`, `SimpleGraph.kForcingNumber_starGraph_of_le`.
- **Sequential k-forcing chains**: `SimpleGraph.kForcingPrefix`, `SimpleGraph.IsKForcingSeq`, `SimpleGraph.IsKForcingSeq.kForces`, `SimpleGraph.IsKForcingSeq.disjoint_targets`, `SimpleGraph.IsKForcingSeq.pairwise_disjoint_batches`, `SimpleGraph.IsKForcingSeq.nodup_flatMap_snd`, `SimpleGraph.IsKForcingSeq.not_adj_of_lt`, `SimpleGraph.IsKForcingSeq.subset_kForcingClosure`, `SimpleGraph.isKForcingSet_of_isKForcingSeq`, and `SimpleGraph.exists_isKForcingSeq_of_isKForcingSet`.

**Literature-linked results**

- *theorem, close match* — Develops the k-forcing step and closure operators, k-forcing sets and numbers, sequential k-forcing chains, monotonicity in k, and exact evaluations on edgeless, complete, path, and star graphs. (90 declarations; Amos, Caro, Davila & Pepper 2015; Caro & Pepper 2015; Huang, Chang & Yeh 2010)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Amos, Caro, Davila & Pepper 2015](https://doi.org/10.1016/j.dam.2014.08.029), *Upper bounds on the k-forcing number of a graph*; [Caro & Pepper 2015](https://doi.org/10.20429/tag.2015.020202), *Dynamic approach to k-forcing*; [Huang, Chang & Yeh 2010](https://doi.org/10.1016/j.laa.2010.01.001), *On minimum rank and zero forcing sets of a graph*


### k-Grundy Domination Parameters and Comparison Inequalities

`PaperLib.Combinatorics.GrundyDomination.KGrundy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GrundyDomination/KGrundy.lean) · 136 public theorems · 15 definitions · 995 lines

Flags: 4 formalization caveats

Reusable foundations for the four $k$-Grundy domination parameters on simple graphs: $k$-Grundy domination $\gamma_{\mathrm{gr}}^k(G)$, $k$-$L$-Grundy domination $\gamma_{\mathrm{gr}}^{L, k}(G)$, $k$-$Z$-Grundy domination $\gamma_{\mathrm{gr}}^{Z, k}(G)$, and total $k$-Grundy domination $\gamma_{\mathrm{gr}}^{t, k}(G)$, together with their $k = 0$ and $k = 1$ specializations, isomorphism invariance, monotonicity in $k$, and unconditional comparison chains.

**Main declarations**

- **Footprints & sequences**: `SimpleGraph.kGrundyFootprint`, `SimpleGraph.kLGrundyFootprint`, `SimpleGraph.kZGrundyFootprint`, `SimpleGraph.kTGrundyFootprint`, `SimpleGraph.IsKGrundySeq`, `SimpleGraph.IsKLGrundySeq`, `SimpleGraph.IsKZGrundySeq`, `SimpleGraph.IsKTGrundySeq`, `k = 1` equivalences, isomorphism invariance, and nontrivial witnesses on `pathGraph 3` and `⊤ : SimpleGraph (Fin 3)`.
- **Domination numbers & comparisons**: `SimpleGraph.kGrundyDominationNumber`, `SimpleGraph.kLGrundyDominationNumber`, `SimpleGraph.kZGrundyDominationNumber`, `SimpleGraph.kTGrundyDominationNumber`, `k = 1` bridges to `grundyDominationNumber`, `zGrundyDominationNumber`, and `totalGrundyDominationNumber`, monotonicity in $k$, and unconditional comparison inequalities.

**Literature-linked results**

- *theorem, close match* — Defines the four k-Grundy footprints, dominating sequence predicates, and domination numbers on simple graphs, establishing unit-parameter bridges, isomorphism invariance, monotonicity in k, and comparison chains. (136 declarations; Lin 2018; Brešar, Bujtás, Gologranc et al. 2017; Caro & Pepper 2015)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Lin 2018](https://doi.org/10.1016/j.laa.2018.11.003), *Zero forcing number, Grundy domination number, and their variants*; [Brešar, Bujtás, Gologranc et al. 2017](https://doi.org/10.1016/j.disopt.2017.07.001), *Grundy dominating sequences and zero forcing sets*; [Caro & Pepper 2015](https://doi.org/10.20429/tag.2015.020202), *Dynamic approach to k-forcing*


### L-Grundy Domination

`PaperLib.Combinatorics.GrundyDomination.LGrundy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GrundyDomination/LGrundy.lean) · 47 public theorems · 3 definitions · 706 lines

Flags: 1 formalization caveat

Reusable foundations for L-Grundy dominating sequences (sequences of pairwise distinct vertices whose closed neighborhoods each contribute at least one vertex outside the open neighborhoods of earlier terms) and the L-Grundy domination number $\gamma_{\mathrm{gr}}^L(G)$ on Mathlib `SimpleGraph` carriers.

**Main declarations**

- **L-Grundy footprints and sequences**: `SimpleGraph.lGrundyFootprint`, `SimpleGraph.mem_lGrundyFootprint_iff`, `SimpleGraph.lGrundyFootprint_subset_closedNeighborSet`, `SimpleGraph.lGrundyFootprint_eq_sdiff_setNeighborSet_take`, `SimpleGraph.eq_getElem_of_lt_of_mem_lGrundyFootprint`, `SimpleGraph.IsLGrundySeq`, `SimpleGraph.isLGrundySeq_concat_iff`, `SimpleGraph.IsLGrundySeq.sublist`, `SimpleGraph.IsGrundySeq.isLGrundySeq`, `SimpleGraph.IsTotalGrundySeq.isLGrundySeq`, `SimpleGraph.Iso.isLGrundySeq_map_iff`, `SimpleGraph.exists_isLGrundySeq_nontrivial`, `SimpleGraph.exists_not_isLGrundySeq_nontrivial`.
- **L-Grundy domination number**: `SimpleGraph.lGrundyDominationNumber`, `SimpleGraph.exists_isLGrundySeq_length_eq`, `SimpleGraph.IsLGrundySeq.isDominatingSet_of_length_eq`, `SimpleGraph.grundyDominationNumber_le_lGrundyDominationNumber`, `SimpleGraph.totalGrundyDominationNumber_le_lGrundyDominationNumber`, `SimpleGraph.lGrundyDominationNumber_induce_le`, `SimpleGraph.Iso.lGrundyDominationNumber_eq`, `SimpleGraph.lGrundyDominationNumber_bot`, `SimpleGraph.lGrundyDominationNumber_top`, `SimpleGraph.lGrundyDominationNumber_sum`.
- **Full-order graphs and forests**: `SimpleGraph.exists_ncard_neighborSet_le_one_of_lGrundyDominationNumber_eq_natCard`, `SimpleGraph.exists_degree_le_one_of_lGrundyDominationNumber_eq_card`, `SimpleGraph.IsAcyclic.lGrundyDominationNumber_eq_natCard`, `SimpleGraph.IsTree.lGrundyDominationNumber_eq_natCard`, `SimpleGraph.lGrundyDominationNumber_pathGraph`, `SimpleGraph.lGrundyDominationNumber_starGraph`.

**Literature-linked results**

- *theorem, close match* — Develops L-Grundy footprints, L-Grundy dominating sequences, and the L-Grundy domination number, proving comparisons with Grundy and total Grundy domination and full-order characterizations on finite forests and trees. (47 declarations; Lin 2018; Brešar, Bujtás, Gologranc et al. 2017; Brešar, Henning & Rall 2016)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Lin 2018](https://doi.org/10.1016/j.laa.2018.11.003), *Zero forcing number, Grundy domination number, and their variants*; [Brešar, Bujtás, Gologranc et al. 2017](https://doi.org/10.1016/j.disopt.2017.07.001), *Grundy dominating sequences and zero forcing sets*; [Brešar, Henning & Rall 2016](https://doi.org/10.1016/j.disc.2016.01.017), *Total dominating sequences in graphs*


### Star Forcing, Bipartite Splits, and Induced Subgraph Bounds

`PaperLib.Combinatorics.GrundyDomination.StarForcing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GrundyDomination/StarForcing.lean) · 58 public theorems · 3 definitions · 873 lines

Reusable foundations for the star (skew zero) forcing process on simple graphs, sequential forcing chains spanning the zero forcing closure, bipartite decomposition bounds under minimum degree at least two, and chronological induced-subgraph forcing bounds.

**Main declarations**

- **Star forcing process**: `SimpleGraph.StarForces`, `SimpleGraph.starForces_iff_neighborSet_sdiff_eq_singleton`, `SimpleGraph.StarForces.of_zeroForces`, `SimpleGraph.starForcingStep`, `SimpleGraph.starForcingStep_empty_of_two_le_degree`, `SimpleGraph.starClosure`, `SimpleGraph.zeroForcingClosure_subset_starClosure`, `SimpleGraph.starForcingStep_iterate_natCard_eq_starClosure`, `SimpleGraph.starForcingStep_starClosure`, `SimpleGraph.starClosure_idem`, `SimpleGraph.starForcingStep_eq_self_iff_starClosure_eq`, and `SimpleGraph.Iso` invariance.
- **Closure-spanning forcing chains**: `SimpleGraph.exists_isForcingSeq_zeroForcingClosure`.
- **Bipartite split bounds**: `SimpleGraph.starClosure_subset_of_bipartite`, `SimpleGraph.starClosure_eq_starClosure_inter_union_bipartite`, `SimpleGraph.zeroForcingClosure_subset_starClosure_union_bipartite`, and bridges via `SimpleGraph.Coloring Bool` and vertex bipartitions.
- **Induced-subgraph forcing bounds**: `SimpleGraph.zeroForcingClosure_inter_induce_subset`, `SimpleGraph.zeroForcingClosure_inter_subset_induce`, `SimpleGraph.zeroForcingClosure_inter_subset_induce_of_adj`, and `SimpleGraph.isZeroForcingSet_induce_of_isForcingSeq`.
- **Finite witnesses**: concrete evaluations on `pathGraph 3` and `cycleGraph 4`.

**Literature-linked results**

- *theorem, close match* — Formalizes star (skew zero) forcing moves and closures, closure-spanning forcing chains, bipartite decomposition bounds under minimum degree at least two, and induced-subgraph forcing bounds. (58 declarations; Gentner & Rautenbach 2018; Gentner, Penso, Rautenbach & Souza 2016; Lin 2018)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Gentner & Rautenbach 2018](https://doi.org/10.1016/j.dam.2017.11.015), *Some bounds on the zero forcing number of a graph*; [Gentner, Penso, Rautenbach & Souza 2016](https://doi.org/10.1016/j.dam.2016.06.004), *Extremal values and bounds for the zero forcing number*; [Lin 2018](https://doi.org/10.1016/j.laa.2018.11.003), *Zero forcing number, Grundy domination number, and their variants*


### Zero Forcing, Sequential Forcing Chains, and Z-Grundy Domination

`PaperLib.Combinatorics.GrundyDomination.ZeroForcing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GrundyDomination/ZeroForcing.lean) · 88 public theorems · 10 definitions · 840 lines

Flags: 2 formalization caveats

Reusable Layer-3 foundations for the graph zero forcing process, sequential forcing chains, Z-Grundy dominating sequences, the exact duality $\gamma_{\mathrm{gr}}^Z(G) + Z(G) = |V(G)|$, and closed-form evaluations on empty, complete, path, and star graphs.

**Main declarations**

- **Zero forcing process**: `SimpleGraph.ZeroForces`, `SimpleGraph.zeroForces_iff_neighborSet_sdiff_eq_singleton`, `SimpleGraph.zeroForcingStep`, `SimpleGraph.zeroForcingClosure`, `SimpleGraph.zeroForcingStep_iterate_natCard_eq_zeroForcingClosure`, `SimpleGraph.zeroForcingStep_zeroForcingClosure`, `SimpleGraph.zeroForcingClosure_idem`, `SimpleGraph.IsZeroForcingSet`, `SimpleGraph.isZeroForcingSet_empty_iff`, and `SimpleGraph.Iso` invariance lemmas.
- **Forcing chains & zero forcing number**: `SimpleGraph.forcingPrefix`, `SimpleGraph.IsForcingSeq`, `SimpleGraph.IsForcingSeq.subset_zeroForcingClosure`, `SimpleGraph.isZeroForcingSet_of_isForcingSeq`, `SimpleGraph.exists_isForcingSeq_of_isZeroForcingSet`, `SimpleGraph.zeroForcingNumber`, `SimpleGraph.exists_isZeroForcingSet_ncard_eq`, `SimpleGraph.le_zeroForcingNumber_iff`, `SimpleGraph.zeroForcingNumber_eq_zero_iff`, `SimpleGraph.Iso.zeroForcingNumber_eq`.
- **Z-Grundy domination & duality**: `SimpleGraph.zGrundyFootprint`, `SimpleGraph.IsZGrundySeq`, `SimpleGraph.isZGrundySeq_cons_iff`, `SimpleGraph.IsZGrundySeq.nodup`, `SimpleGraph.zGrundyDominationNumber`, `SimpleGraph.exists_isZGrundySeq_length_eq`, `SimpleGraph.IsForcingSeq.isZGrundySeq_map_fst`, `SimpleGraph.IsZGrundySeq.exists_isZeroForcingSet_ncard_add_length`, `SimpleGraph.zGrundyDominationNumber_add_zeroForcingNumber_eq_natCard`, `SimpleGraph.zGrundyDominationNumber_add_zeroForcingNumber_eq_card`.
- **Exact evaluations**: `SimpleGraph.zGrundyDominationNumber_bot`, `SimpleGraph.zeroForcingNumber_bot`, `SimpleGraph.zGrundyDominationNumber_top`, `SimpleGraph.zeroForcingNumber_top`, `SimpleGraph.zeroForcingNumber_pathGraph`, `SimpleGraph.zGrundyDominationNumber_pathGraph`, `SimpleGraph.zGrundyDominationNumber_starGraph`, `SimpleGraph.zeroForcingNumber_starGraph`.

**Literature-linked results**

- *theorem, close match* — Develops the graph zero forcing process, sequential forcing chains, Z-Grundy dominating sequences, the exact complementary duality between the Z-Grundy domination number and the zero forcing number, and closed-form evaluations on standard graph families. (88 declarations; Huang, Chang & Yeh 2010; Brešar, Bujtás, Gologranc et al. 2017; Lin 2018)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Huang, Chang & Yeh 2010](https://doi.org/10.1016/j.laa.2010.01.001), *On minimum rank and zero forcing sets of a graph*; [Brešar, Bujtás, Gologranc et al. 2017](https://doi.org/10.1016/j.disopt.2017.07.001), *Grundy dominating sequences and zero forcing sets*; [Lin 2018](https://doi.org/10.1016/j.laa.2018.11.003), *Zero forcing number, Grundy domination number, and their variants*


### Connected-Component Decomposition and Minimal Zero Forcing Sets

`PaperLib.Combinatorics.GrundyDomination.ZeroForcingComponents` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GrundyDomination/ZeroForcingComponents.lean) · 27 public theorems · 1 definitions · 636 lines

Reusable foundations for decomposing the graph zero forcing process across adjacency-closed vertex subsets, disjoint unions, and connected components, together with the Amos--Caro--Davila--Pepper uncolored-neighbor theorem for inclusion-minimal and minimum zero forcing sets.

**Main declarations**

- **Adjacency-closed subsets & connected components**: `SimpleGraph.zeroForces_induce_iff_of_closed`, `SimpleGraph.zeroForcingStep_inter_of_closed`, `SimpleGraph.zeroForcingClosure_inter_of_closed`, `SimpleGraph.zeroForcingStep_inter_connectedComponent_supp`, `SimpleGraph.zeroForcingClosure_inter_connectedComponent_supp`, `SimpleGraph.isZeroForcingSet_iff_forall_connectedComponent`.
- **Disjoint-union and connected-component additivity**: `SimpleGraph.zeroForcingStep_sum_preimage_inl`, `SimpleGraph.zeroForcingStep_sum_preimage_inr`, `SimpleGraph.isZeroForcingSet_sum_iff`, `SimpleGraph.zeroForcingNumber_sum`, `SimpleGraph.zeroForcingNumber_eq_sum_connectedComponent`, `SimpleGraph.zeroForcingNumber_eq_finsum_connectedComponent`, `SimpleGraph.zeroForcingNumber_induce_biUnion_connectedComponent`.
- **Inclusion-minimal zero forcing sets & uncolored-neighbor theorem**: `SimpleGraph.IsMinimalZeroForcingSet`, `SimpleGraph.isMinimalZeroForcingSet_def`, `SimpleGraph.isMinimalZeroForcingSet_iff`, `SimpleGraph.isMinimalZeroForcingSet_iff_sdiff_singleton`, `SimpleGraph.IsMinimalZeroForcingSet.of_ncard_eq_zeroForcingNumber`, `SimpleGraph.Iso.isMinimalZeroForcingSet_image_iff`, `SimpleGraph.exists_adj_notMem_of_isMinimalZeroForcingSet`, `SimpleGraph.exists_adj_notMem_of_ncard_eq_zeroForcingNumber`, `SimpleGraph.exists_adj_notMem_of_minDegree_pos`.
- **Concrete `[Nontrivial]` witnesses & sharpness**: `SimpleGraph.zeroForcingNumber_pathGraph_two_sum_pathGraph_two`, `SimpleGraph.isMinimalZeroForcingSet_pathGraph_three`, `SimpleGraph.not_isMinimalZeroForcingSet_pathGraph_three`, `SimpleGraph.witness_adj_notMem_pathGraph_three`, `SimpleGraph.sharpness_not_mem_pathGraph_two`, `SimpleGraph.sharpness_isolated_bot_fin_two`.

**Literature-linked results**

- *theorem, close match* — Proves zero-forcing decomposition across adjacency-closed vertex subsets, disjoint unions, and connected components, together with the uncolored-neighbor theorem for inclusion-minimal and minimum zero forcing sets. (27 declarations; Amos, Caro, Davila & Pepper 2015; Gentner, Penso, Rautenbach & Souza 2016)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Amos, Caro, Davila & Pepper 2015](https://doi.org/10.1016/j.dam.2014.08.029), *Upper bounds on the k-forcing number of a graph*; [Gentner, Penso, Rautenbach & Souza 2016](https://doi.org/10.1016/j.dam.2016.06.004), *Extremal values and bounds for the zero forcing number*


