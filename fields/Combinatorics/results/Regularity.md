# Regularity

Area `PaperLib.Combinatorics.Regularity` of DeepMind's PaperLib: 21 modules, 411 public theorems, 73 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BipartiteDegreeRegularity` | 36 | Bipartite Degree-Form Two-Color Regularity Lemma and Reduced Graph |
| `BoxQuasirandom` | 21 | Box Regularity, Equitable Frieze–Kannan Weak Regularity, and Octahedral Quasirandomness |
| `CliqueRemoval` | 20 | General `q`-Clique Counting Lemma and `q`-Clique Removal Lemma |
| `ComponentLifting` | 10 | Monochromatic Component Unions, Slot Tagging, and Single-Component Cycle Lifting |
| `ConnectedMatchingCycle` | 1 | Cycle Embedding in Regular-Pair Connected Matchings |
| `CycleLifting` | 3 | Cycle Lifting from Monochromatic Two-Matchings via Regularity |
| `DegreeForm` | 3 | Two-Color Degree Form of Szemerédi's Regularity Lemma |
| `DegreeVersion` | 26 | `(ε, d)`-Regular Pairs, Slicing, and the Two-Colour Degree Version of Szemerédi's Regularity Lemma |
| `EnergyIncrement` | 44 | Weighted vs. Unweighted Partition Energy, Extremal Bounds, and Cut-Discrepancy Stability |
| `MulticolorReducedGraph` | 1 | Multicolor Regularity Reduced Graph for Complete Edge-Labeled Graphs |
| `MultipartiteDegree` | 23 | Slicing Lemma, Multipartite Degree-Form Regularity, Reduced Graphs, and the Key Lemma |
| `PartiteCounting` | 18 | Two-Sided Dense Multipartite Graph Counting Lemma for Unequal Vertex Classes |
| `PathEmbedding` | 5 | Almost-Spanning Paths in Balanced Dense Regular Pairs |
| `PathLifting` | 8 | Bipartite Alternating Paths, Reservoir Connectors, and Ring Gluing via Regularity |
| `ReducedGraph` | 37 | Regularity-Reduced Graphs, Complement Duality of Induced Counts, and Triangle Counting |
| `RegularPairPath` | 13 | Odd-Length Paths Between High-Degree Vertices in Regular Pairs |
| `SparseHypergraph` | 20 | Sparse Regularity Inheritance, Transference, and Separation Witnesses |
| `SuperRegular` | 32 | Super-Regular Pairs, Diestel Regularity Lemma, and Spanning Regular Bipartite Subgraphs |
| `SzemerediRemovalRoth` | 47 | Szemerédi Degree-Form Regularity, Hereditary Removal, and Roth–Behrend |
| `TwoColorEquipartition` | 12 | Two-Color Szemerédi Equipartition Regularity Below a Seed |
| `TwoColorSzemeredi` | 31 | Strongly Uniform Pairs, Path Embedding, Two-Color Regularity, and Almost-Complete Structure |

### Bipartite Degree-Form Two-Color Regularity Lemma and Reduced Graph

`PaperLib.Combinatorics.Regularity.BipartiteDegreeRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Regularity/BipartiteDegreeRegularity.lean) · 36 public theorems · 5 definitions · 1,461 lines

This module establishes the neighborhood degree bound in uniform pairs, the two-colored bipartite degree-form regularity lemma via `TauCeti.PairColorSystem`, and the two-colored `(ε, d)`-reduced bipartite graph API with minimum-degree transfer, base cases, and sharpness witnesses.

**Main declarations**

- `SimpleGraph.IsUniform.card_bad_neighbors_lt`, `SimpleGraph.IsUniform.card_bad_neighbors_lt_of_lt`, `SimpleGraph.IsUniform.card_bad_neighbors_le`, `SimpleGraph.IsUniform.card_bad_neighbors_le_of_nonempty`: neighborhood degree lower-bound exception counts in `ε`-uniform pairs.
- `SimpleGraph.bipartiteTwoColorPairColors`, `SimpleGraph.bipartiteTwoColorPairColors_def`, `SimpleGraph.isUniform_labelGraph_of_isRegularPair`: `PairColorSystem (Fin 3) α` encoding of a `2`-edge-colored graph and regularity-to-uniformity transfer.
- `SimpleGraph.bipartiteDegreeRegularityBound`, `SimpleGraph.bipartiteDegreeRegularityBound_def`, `SimpleGraph.exists_bipartite_twoColor_degree_regularity`: two-colored bipartite degree-form regularity lemma.
- `SimpleGraph.bipartiteReducedGraph`, `SimpleGraph.bipartiteReducedGraph_def`, `SimpleGraph.bipartiteReducedColoring`, `SimpleGraph.bipartiteReducedColoring_def`, `SimpleGraph.bipartiteReducedGraph_isBipartiteWith`, `SimpleGraph.bipartiteReducedGraph_adj_iff_interedges_nonempty`, `SimpleGraph.minDegree_bipartiteReducedGraph_ge`, `SimpleGraph.minDegree_bipartiteReducedGraph_gt_of_degree_sub_lt`: two-colored `(ε, d)`-reduced bipartite graph and minimum-degree transfer.

**Literature-linked results**

- *theorem, close match* — Proves atypical-degree vertex bounds in uniform pairs and establishes the two-colored bipartite degree-form regularity lemma with dense reduced-graph pairs. (36 declarations; Komlós, Shokoufandeh, Simonovits & Szemerédi 2002; Kühn & Osthus 2009; Łuczak, Rödl & Szemerédi 1998)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Komlós, Shokoufandeh, Simonovits & Szemerédi 2002](https://doi.org/10.1007/3-540-45878-6_3), *The Regularity Lemma and Its Applications in Graph Theory*; [Kühn & Osthus 2009](https://doi.org/10.1017/cbo9781107325975.007), *Embedding large subgraphs into dense graphs*; [Łuczak, Rödl & Szemerédi 1998](https://doi.org/10.1017/s0963548398003599), *Partitioning Two-Coloured Complete Graphs into Two Monochromatic Cycles*


### Box Regularity, Equitable Frieze–Kannan Weak Regularity, and Octahedral Quasirandomness

`PaperLib.Combinatorics.Regularity.BoxQuasirandom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Regularity/BoxQuasirandom.lean) · 21 public theorems · 1 definitions · 745 lines

This module unifies hypergraph box regularity, cut discrepancy, equitable Frieze–Kannan weak regularity, Gowers octahedral quasirandomness, and `r = 2` simple-graph regularity under standard Lean axioms:

1. **Box regularity vs. cut discrepancy (`UniformHypergraph`)**: cell-subset evaluation (`steppedBoxCount_of_subset`), deduction of box regularity from small cut discrepancy (`isBoxRegular_univ_of_cutDiscrepancy_top_le`, `isBoxRegular_of_cutDiscrepancy_le`, `irregularBoxes_eq_empty_of_cutDiscrepancy_le`), upper bounds on `cutDiscrepancy` from `irregularBoxes` (`cutDiscrepancy_le_sum_irregularBoxes`, `cutDiscrepancy_le_of_irregularBoxes`), the equitable Frieze–Kannan weak regularity lemma (`Combinatorics.Regularity.exists_equitable_frieze_kannan`), and octahedral control of `cutDiscrepancy ⊤` and `IsBoxRegular` (`IsOctahedralQuasirandom.cutDiscrepancy_top_le_of_density`, `.cutDiscrepancy_top_le`, `.isBoxRegular_univ_of_density`, `.isBoxRegular_univ`).
2. **Graph correspondence at uniformity `r = 2` (`SimpleGraph`)**: exact equivalence between `G.IsSparseRegular ε 1 A B` and `G.toUniformHypergraph.IsBoxRegular ε ![A, B]` (`isSparseRegular_one_iff_isBoxRegular_toUniformHypergraph`), irregular-pair domination (`card_irregularSparsePairs_one_le_card_irregularBoxes`), and strict diagonal separation on `Fin 4` (`exists_irregularSparsePairs_lt_irregularBoxes_fin4`).
3. **Non-degenerate `Fin 4` hypergraph witnesses (`Combinatorics.Regularity`)**: the single-edge `3`-uniform hypergraph `singleEdge3Fin4` separating box regularity on `univ` from octahedral quasirandomness and small `cutDiscrepancy ⊤` (`singleEdge3Fin4_boxDensity_univ`, `singleEdge3Fin4_isBoxRegular`, `singleEdge3Fin4_not_isOctahedralQuasirandom`, `le_cutDiscrepancy_singleEdge3Fin4_top`), together with `complete_fin4` and `empty_fin4` separation witnesses (`complete_fin4_cutDiscrepancy_bot_and_not_isBoxRegular`, `empty_fin4_isOctahedralQuasirandom_and_isBoxRegular`).

**Public declarations** (extracted from source; the module docstring lists none)

`steppedBoxCount_of_subset`, `isBoxRegular_univ_of_cutDiscrepancy_top_le`, `isBoxRegular_of_cutDiscrepancy_le`, `irregularBoxes_eq_empty_of_cutDiscrepancy_le`, `cutDiscrepancy_le_sum_irregularBoxes`, `cutDiscrepancy_le_of_irregularBoxes`, `exists_equitable_frieze_kannan`, `IsOctahedralQuasirandom.cutDiscrepancy_top_le_of_density`, `IsOctahedralQuasirandom.cutDiscrepancy_top_le`, `IsOctahedralQuasirandom.isBoxRegular_univ_of_density`, `IsOctahedralQuasirandom.isBoxRegular_univ`, `isSparseRegular_one_iff_isBoxRegular_toUniformHypergraph`, `card_irregularSparsePairs_one_le_card_irregularBoxes`, `exists_irregularSparsePairs_lt_irregularBoxes_fin4`, `singleEdge3Fin4`, `singleEdge3Fin4_edges`, `singleEdge3Fin4_boxDensity_univ`, `singleEdge3Fin4_isBoxRegular`, `singleEdge3Fin4_not_isOctahedralQuasirandom`, `le_cutDiscrepancy_singleEdge3Fin4_top`, `complete_fin4_cutDiscrepancy_bot_and_not_isBoxRegular`, `empty_fin4_isOctahedralQuasirandom_and_isBoxRegular`

**Literature-linked results**

- *theorem, close match* — Proves the equitable Frieze-Kannan weak regularity partition lemma, relates cut discrepancy to box regularity, and separates hypergraph cut regularity from Gowers box quasirandomness. (21 declarations; Frieze & Kannan 1999; Gowers 2006; Gowers 2007)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Gowers 2006](https://doi.org/10.1017/s0963548305007236), *Quasirandomness, Counting and Regularity for 3-Uniform Hypergraphs*; [Gowers 2007](https://doi.org/10.4007/annals.2007.166.897), *Hypergraph regularity and the multidimensional Szemerédi theorem*; [Frieze & Kannan 1999](https://doi.org/10.1007/s004930050052), *Quick Approximation to Matrices and Applications*


### General `q`-Clique Counting Lemma and `q`-Clique Removal Lemma

`PaperLib.Combinatorics.Regularity.CliqueRemoval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Regularity/CliqueRemoval.lean) · 20 public theorems · 4 definitions · 785 lines

Flags: 2 formalization caveats

This module generalizes Mathlib's triangle counting and triangle removal lemmas (`SimpleGraph.triangle_counting` and `SimpleGraph.triangle_removal`) to arbitrary clique orders `q ≥ 2` via Szemerédi's regularity lemma.

**Main declarations**

- `SimpleGraph.edgeDensity_sub_le_of_isUniform`, `SimpleGraph.IsUniform.subset`: density stability and uniformity transfer to large subsets of an `ε`-uniform pair.
- `SimpleGraph.cliqueCountingEps`, `SimpleGraph.cliqueCountingEps_def`, `SimpleGraph.cliqueCountingEps_two`, `SimpleGraph.cliqueCountingEps_succ`, `SimpleGraph.cliqueCountingEps_pos`: recursive uniformity tolerance for `q`-clique counting.
- `SimpleGraph.cliqueCountingConst`, `SimpleGraph.cliqueCountingConst_def`, `SimpleGraph.cliqueCountingConst_two`, `SimpleGraph.cliqueCountingConst_succ`, `SimpleGraph.cliqueCountingConst_pos`: recursive density constant for `q`-clique counting.
- `SimpleGraph.clique_counting_tuples`, `SimpleGraph.clique_counting`: general `q`-clique counting lemma in tuple form and in `G.cliqueFinset q` form for all `2 ≤ q`.
- `SimpleGraph.regularityReduced_edges_card_lt`: strict `ε * |V|^2` edge-loss bound for `G.regularityReduced P ε' (ε / 4)` when `0 < ε' ≤ ε / 8`.
- `SimpleGraph.cliqueRemovalBound`, `SimpleGraph.cliqueRemovalBound_def`, `SimpleGraph.cliqueRemovalBound_pos`: explicit positive constant for `q`-clique removal.
- `SimpleGraph.clique_removal`, `SimpleGraph.exists_cliqueFree_subgraph_of_card_cliqueFinset_le`: general `q`-clique removal lemma and its `ε`–`δ` corollary for all `2 ≤ q`.
- `SimpleGraph.not_cliqueFree_top_fin_four`, `SimpleGraph.cliqueFree_bot_fin_four`, `SimpleGraph.cliqueRemovalBound_four_pos`: non-vacuity and positivity witnesses at `q = 4`.

**Literature-linked results**

- *theorem, close match* — Proves the multipartite q-clique counting lemma across pairwise dense uniform clusters and derives the general graph q-clique removal lemma. (20 declarations; Komlós, Shokoufandeh, Simonovits & Szemerédi 2002; Alon & Shapira 2008; Conlon, Fox & Zhao 2014)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Komlós, Shokoufandeh, Simonovits & Szemerédi 2002](https://doi.org/10.1007/3-540-45878-6_3), *The Regularity Lemma and Its Applications in Graph Theory*; [Alon & Shapira 2008](https://doi.org/10.1137/06064888x), *A Characterization of the (Natural) Graph Properties Testable with One-Sided Error*; [Conlon, Fox & Zhao 2014](https://doi.org/10.1016/j.aim.2013.12.004), *Extremal results in sparse pseudorandom graphs*


### Monochromatic Component Unions, Slot Tagging, and Single-Component Cycle Lifting

`PaperLib.Combinatorics.Regularity.ComponentLifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Regularity/ComponentLifting.lean) · 10 public theorems · 2 definitions · 1,209 lines

This module provides the structural bridge from monochromatic component unions in regularity-reduced graphs to single-component cycle extraction for two-colour cycle lifting:

1. **Monochromatic component unions and spanning-coe Tutte–Berge bridge**: `PaperLib.SimpleGraph.unionComponents` takes the subgraph of `R₁ ⊔ R₂` spanned by families `c₁ : ι₁ → R₁.ConnectedComponent` and `c₂ : ι₂ → R₂.ConnectedComponent`, together with membership and adjacency characterizations (`mem_unionComponents_verts_iff`, `unionComponents_adj_iff`) and `PaperLib.SimpleGraph.exists_twoMatching_spanningCoe_of_not_isContractingWith`.
2. **Slot tagging and balanced cluster splitting**: `PaperLib.Combinatorics.Regularity.tagSlots` assigns distinct duplicate-free half-cluster slots in `ι × Fin 2` to every oriented edge copy of a `2`-matching (`PaperLib.Combinatorics.Regularity.tagSlots_spec`), and `PaperLib.Combinatorics.Regularity.splitClusters` carves each cluster `Vfam x` into a disjoint reservoir `Res x` and two subclusters `M (x, 0), M (x, 1)` plus connector blocks `Sub x` of common size `m'`.
3. **Single-component cycle lifting**: `PaperLib.SimpleGraph.connectComponentStep` extracts alternating paths (`>= 2 * (m' - 4 * k)`) in all matched slot pairs assigned to a single monochromatic component `c`, closes `1`-edge components directly, and glues `s >= 2` segments around a cycle through `Res` via `SimpleGraph.exists_path_via_reservoirs` and `SimpleGraph.walk_append_ring`.

**Main declarations**

- `PaperLib.SimpleGraph.unionComponents`, `PaperLib.SimpleGraph.unionComponents_def`, `PaperLib.SimpleGraph.mem_unionComponents_verts_iff`, `PaperLib.SimpleGraph.unionComponents_adj_iff`: union subgraph of monochromatic components of `R₁` and `R₂` and its API.
- `PaperLib.SimpleGraph.exists_twoMatching_spanningCoe_of_not_isContractingWith`: Tutte–Berge lower bound for `2`-matchings on `H.spanningCoe`.
- `PaperLib.Combinatorics.Regularity.tagSlots`, `PaperLib.Combinatorics.Regularity.tagSlots_nil`, `PaperLib.Combinatorics.Regularity.tagSlots_cons`, `PaperLib.Combinatorics.Regularity.tagSlots_spec`: disjoint `ι × Fin 2` endpoint slot assignment for edge lists with vertex multiplicity at most `2`.
- `PaperLib.Combinatorics.Regularity.splitClusters`: balanced disjoint decomposition of clusters into reservoirs and paired subclusters.
- `PaperLib.SimpleGraph.connectComponentStep`: single-component generalized cycle extraction with arbitrary `(ε', d')`-regularity parameters and explicit reservoir usage budget `B`.

**Literature-linked results**

- *theorem, close match* — Proves two-matching existence under non-contracting neighborhood conditions together with even cluster splitting and component-connection steps in reduced graphs. (10 declarations; Łuczak, Rödl & Szemerédi 1998; Allen 2008; Kühn & Osthus 2009)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Łuczak, Rödl & Szemerédi 1998](https://doi.org/10.1017/s0963548398003599), *Partitioning Two-Coloured Complete Graphs into Two Monochromatic Cycles*; [Allen 2008](https://doi.org/10.1017/s0963548308009164), *Covering Two-Edge-Coloured Complete Graphs with Two Disjoint Monochromatic Cycles*; [Kühn & Osthus 2009](https://doi.org/10.1017/cbo9781107325975.007), *Embedding large subgraphs into dense graphs*


### Cycle Embedding in Regular-Pair Connected Matchings

`PaperLib.Combinatorics.Regularity.ConnectedMatchingCycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Regularity/ConnectedMatchingCycle.lean) · 1 public theorems · 1 definitions · 1,065 lines

This module implements the blow-up cycle-embedding step for multicolor cycle Ramsey numbers: given a connected matching `((a i, b i))_{i < t}` of `(3 / 2 * ε')`-uniform pairs of density at least `1 / c` linked by bounded-length walks `W i` in a reduced graph `R_H`, every feasible cycle length `L` having the same parity as `t + ∑ i, (W i).length` embeds as `cycleGraph L ⊑ H`.

**Main declarations**

- `SimpleGraph.exists_cycleGraph_of_connectedMatching_regularPair`: embeds `cycleGraph L` into `H` for every `L` satisfying `L % 2 = (t + ∑ i, (W i).length) % 2`, `3 * t + ∑ i, (W i).length ≤ L`, and `L ≤ t + ∑ i, (W i).length + 2 * t * ⌊(1 - 15 * c * ε') * (s - 6 * K ^ 2)⌋`, whenever `s ≥ max (m₀ + 6 * K ^ 2 + 1) (24 * c * K ^ 2)`.

**Literature-linked results**

- *theorem, close match* — Proves the connected-matching cycle embedding lemma lifting a matching inside a connected reduced-graph component of regular pairs to a long cycle in the host graph. (1 declaration; Łuczak, Rödl & Szemerédi 1998; Allen 2008; Kühn & Osthus 2009)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Łuczak, Rödl & Szemerédi 1998](https://doi.org/10.1017/s0963548398003599), *Partitioning Two-Coloured Complete Graphs into Two Monochromatic Cycles*; [Allen 2008](https://doi.org/10.1017/s0963548308009164), *Covering Two-Edge-Coloured Complete Graphs with Two Disjoint Monochromatic Cycles*; [Kühn & Osthus 2009](https://doi.org/10.1017/cbo9781107325975.007), *Embedding large subgraphs into dense graphs*


### Cycle Lifting from Monochromatic Two-Matchings via Regularity

`PaperLib.Combinatorics.Regularity.CycleLifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Regularity/CycleLifting.lean) · 3 public theorems · 1 definitions · 801 lines

This module establishes the two-colour cycle-lifting theorems for balanced `(ε, d)`-regular reduced partitions (`PaperLib.SimpleGraph.exists_pairwiseDisjoint_cycles_of_twoMatching`, `PaperLib.SimpleGraph.exists_cycleLifting_twoColor_le`, and `PaperLib.SimpleGraph.exists_cycleLifting_twoColor`), together with a concrete finite witness on `Fin 6`.

**Main declarations**

- `PaperLib.SimpleGraph.exists_pairwiseDisjoint_cycles_of_twoMatching`: explicit-bound cycle lifting from a two-colour balanced regular `Rᵢ`-partition and `2`-matching.
- `PaperLib.SimpleGraph.exists_cycleLifting_twoColor_le`: uniform-in-`r ≤ r₁` hierarchy-quantified cycle-lifting lemma (`1/n ≪ 1/r₁ ≪ ε ≪ d ≪ η ≪ β`).
- `PaperLib.SimpleGraph.exists_cycleLifting_twoColor`: hierarchy-quantified cycle-lifting lemma (`1/n ≪ 1/r ≪ ε ≪ d ≪ η ≪ β`).

**Literature-linked results**

- *theorem, close match* — Proves pairwise vertex-disjoint cycle lifting from reduced-graph two-matchings and monochromatic cycle-lifting bounds in two-edge-colored dense graphs. (3 declarations; Łuczak, Rödl & Szemerédi 1998; Allen 2008; Komlós, Shokoufandeh, Simonovits & Szemerédi 2002)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Łuczak, Rödl & Szemerédi 1998](https://doi.org/10.1017/s0963548398003599), *Partitioning Two-Coloured Complete Graphs into Two Monochromatic Cycles*; [Allen 2008](https://doi.org/10.1017/s0963548308009164), *Covering Two-Edge-Coloured Complete Graphs with Two Disjoint Monochromatic Cycles*; [Komlós, Shokoufandeh, Simonovits & Szemerédi 2002](https://doi.org/10.1007/3-540-45878-6_3), *The Regularity Lemma and Its Applications in Graph Theory*


### Two-Color Degree Form of Szemerédi's Regularity Lemma

`PaperLib.Combinatorics.Regularity.DegreeForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Regularity/DegreeForm.lean) · 3 public theorems · 0 definitions · 1,247 lines

This module proves the two-color degree form of Szemerédi's regularity lemma refining a prescribed partition `W` of a finite graph `G = G₁ ⊔ G₂` (Komlós–Simonovits 1996; Kühn–Osthus 2009).

**Main declarations**

- `SimpleGraph.szemeredi_regularity_twoColor_degreeForm`: general two-color degree form refining a prescribed partition `W` with per-vertex degree loss at most `(2 * d + ε) * |V|`.
- `SimpleGraph.szemeredi_regularity_twoColor_degreeForm_top`: complete-graph specialization (`G = ⊤`, `0 < d ≤ 1 / 2`) with sharper per-vertex degree loss at most `(d + ε) * |V|`.
- `SimpleGraph.card_highDeg_witness_fin4`: concrete uniformity and density witness on `SimpleGraph (Fin 4)`.

**Literature-linked results**

- *theorem, close match* — Proves the two-color degree form of Szemeredi's regularity lemma for complementary spanning subgraphs and complete two-edge-colorings. (3 declarations; Komlós, Shokoufandeh, Simonovits & Szemerédi 2002; Kühn & Osthus 2009; Łuczak, Rödl & Szemerédi 1998)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Komlós, Shokoufandeh, Simonovits & Szemerédi 2002](https://doi.org/10.1007/3-540-45878-6_3), *The Regularity Lemma and Its Applications in Graph Theory*; [Kühn & Osthus 2009](https://doi.org/10.1017/cbo9781107325975.007), *Embedding large subgraphs into dense graphs*; [Łuczak, Rödl & Szemerédi 1998](https://doi.org/10.1017/s0963548398003599), *Partitioning Two-Coloured Complete Graphs into Two Monochromatic Cycles*


### `(ε, d)`-Regular Pairs, Slicing, and the Two-Colour Degree Version of Szemerédi's Regularity Lemma

`PaperLib.Combinatorics.Regularity.DegreeVersion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Regularity/DegreeVersion.lean) · 26 public theorems · 10 definitions · 1,380 lines

This module develops `(ε, d)`-regular pairs, the slicing lemma for subsets of uniform and regular pairs, degree-approximating subgraphs, balanced `(ε, d)`-regular reduced partitions, the two-colour Szemerédi equipartition lemma, and the two-colour degree version of Szemerédi's regularity lemma.

**Main declarations**

- `SimpleGraph.IsRegularPair`, `SimpleGraph.isRegularPair_def`, `SimpleGraph.isRegularPair_iff`, `SimpleGraph.IsRegularPair.symm`, `SimpleGraph.isRegularPair_comm`, `SimpleGraph.IsRegularPair.mono`: `(ε, d)`-regular pairs and their calculus.
- `SimpleGraph.IsUniform.abs_edgeDensity_sub_lt_of_card_le`, `SimpleGraph.IsUniform.subset_of_card_le`, `SimpleGraph.IsRegularPair.abs_edgeDensity_sub_lt_of_card_le`, `SimpleGraph.IsRegularPair.subset_of_card_le`: slicing lemmas.
- `SimpleGraph.IsApproxSubgraph`, `SimpleGraph.IsReducedPartition`, `SimpleGraph.IsBalancedRegularReduced`, `SimpleGraph.card_part_bounds`: approximate subgraphs, balanced `(ε, d)`-regular `R`-partitions, and cluster size bounds.
- `SimpleGraph.exists_equipartition_isUniform_two`: two-colour Szemerédi equipartition lemma.
- `SimpleGraph.exists_twoColor_degree_regularity`: two-colour degree version of Szemerédi's regularity lemma.

**Literature-linked results**

- *theorem, close match* — Establishes subset inheritance for dense regular pairs and proves edge-pruning reductions from equitable Szemeredi partitions to pure degree-form reduced partitions. (27 declarations; Komlós, Shokoufandeh, Simonovits & Szemerédi 2002; Kühn & Osthus 2009)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Komlós, Shokoufandeh, Simonovits & Szemerédi 2002](https://doi.org/10.1007/3-540-45878-6_3), *The Regularity Lemma and Its Applications in Graph Theory*; [Kühn & Osthus 2009](https://doi.org/10.1017/cbo9781107325975.007), *Embedding large subgraphs into dense graphs*


### Weighted vs. Unweighted Partition Energy, Extremal Bounds, and Cut-Discrepancy Stability

`PaperLib.Combinatorics.Regularity.EnergyIncrement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Regularity/EnergyIncrement.lean) · 44 public theorems · 2 definitions · 529 lines

This module develops the orthogonal decomposition of size-weighted graph partition energy into off-diagonal and diagonal components, exact-equipartition comparison with Mathlib's unweighted off-diagonal Szemerédi index `Finpartition.energy`, global sandwich and Popoviciu energy-gap bounds between the indiscrete partition `⊤` and the singleton partition `⊥`, additivity and global conservation of stepped edge predictions, refinement stability of Frieze–Kannan cut discrepancy under bounded energy increments, and sharpness witnesses on `SimpleGraph (Fin 2)`.

**Main declarations**

- `SimpleGraph.offDiagWeightedEnergy`: off-diagonal size-weighted partition energy `∑ (A, B) ∈ P.parts.offDiag, (|A||B| / |V|²) · d_G(A, B)²`.
- `SimpleGraph.diagWeightedEnergy`: diagonal size-weighted partition energy `∑ A ∈ P.parts, (|A|² / |V|²) · d_G(A, A)²`.
- `SimpleGraph.weightedEnergy_eq_offDiagWeightedEnergy_add_diagWeightedEnergy`: orthogonal split of size-weighted partition energy into off-diagonal and diagonal components.
- `SimpleGraph.diagWeightedEnergy_le_of_card_le`: diagonal energy bound `m / |V|` when all parts have size at most `m`.
- `SimpleGraph.offDiagWeightedEnergy_eq_energy_of_card_mul_eq`, `SimpleGraph.weightedEnergy_sub_energy_eq_diagWeightedEnergy_of_card_mul_eq`, `SimpleGraph.weightedEnergy_sub_energy_le_inv_card_parts_of_card_mul_eq`: exact-equipartition identities and `1 / |P|` bound comparing `SimpleGraph.weightedEnergy` with `Finpartition.energy`.
- `SimpleGraph.weightedEnergy_top`, `SimpleGraph.weightedEnergy_bot`, `SimpleGraph.edgeDensity_univ_sq_le_weightedEnergy`, `SimpleGraph.weightedEnergy_le_edgeDensity_univ`, `SimpleGraph.weightedEnergy_bot_sub_weightedEnergy_top_le_quarter`, `SimpleGraph.weightedEnergy_sub_le_quarter`: extremal evaluations, global sandwich bounds, and Popoviciu `1 / 4` energy-gap bounds.
- `SimpleGraph.steppedCount_union_left`, `SimpleGraph.steppedCount_union_right`, `SimpleGraph.steppedCount_univ_univ`: disjoint-union additivity and global edge conservation for stepped edge counts.
- `SimpleGraph.abs_card_interedges_sub_steppedCount_le_of_refines`, `SimpleGraph.cutDiscrepancy_le_add_of_refines`, `SimpleGraph.cutDiscrepancy_refinement_le_add`, `SimpleGraph.abs_cutDiscrepancy_sub_le_of_refines`, `SimpleGraph.abs_card_interedges_sub_edgeDensity_univ_le_cutDiscrepancy_top`: refinement stability and top-partition rectangle bound for `SimpleGraph.cutDiscrepancy`.
- `SimpleGraph.edgeDensity_univ_top_fin2`, `SimpleGraph.weightedEnergy_top_fin2`, `SimpleGraph.weightedEnergy_bot_fin2`, `SimpleGraph.weightedEnergy_bot_sub_top_fin2`, `SimpleGraph.half_le_cutDiscrepancy_top_fin2`, `SimpleGraph.cutDiscrepancy_bot_lt_cutDiscrepancy_top_fin2`: concrete sharpness witnesses on the complete graph on `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Proves Cauchy-Schwarz monotonicity under partition refinement, variance energy-increment lower bounds on irregular pairs, and Frieze-Kannan cut-norm increment steps. (44 declarations; Frieze & Kannan 1999; Komlós, Shokoufandeh, Simonovits & Szemerédi 2002; Gowers 2001)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Frieze & Kannan 1999](https://doi.org/10.1007/s004930050052), *Quick Approximation to Matrices and Applications*; [Komlós, Shokoufandeh, Simonovits & Szemerédi 2002](https://doi.org/10.1007/3-540-45878-6_3), *The Regularity Lemma and Its Applications in Graph Theory*; [Gowers 2001](https://doi.org/10.1007/s00039-001-0332-9), *A new proof of Szemerédi's theorem*


### Multicolor Regularity Reduced Graph for Complete Edge-Labeled Graphs

`PaperLib.Combinatorics.Regularity.MulticolorReducedGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Regularity/MulticolorReducedGraph.lean) · 1 public theorems · 1 definitions · 300 lines

This module packages the seeded multicolor Szemerédi regularity lemma from `TauCeti.Combinatorics.Hypergraph.PairColor.SeededRegularization` into an equitable partition and an edge-labeled reduced graph `R` on `Fin K` whose edges correspond to `ε'`-regular pairs carrying majority color density at least `1 / c`.

**Main declarations**

- `SimpleGraph.exists_pairColor_regular_reducedGraph`: every complete `c`-edge-labeled graph on `N ≥ equitablePairColorRegularityBound ε' k₀ * max 3 m₀` vertices admits an equitable partition into `K` parts (`k₀ ≤ K ≤ equitablePairColorRegularityBound ε' k₀`) of sizes `s` or `s + 1` (`3 ≤ s`, `m₀ ≤ s`, `K * s ≤ Fintype.card V ≤ K * (s + 1)`) and a `c`-edge-labeled reduced graph `R` on `Fin K` with `Rᶜ.edgeFinset.card ≤ ε' * K ^ 2` such that every `col`-colored edge of `R` corresponds to a `(3 / 2 * ε')`-uniform pair of density at least `1 / c` in `C.labelGraph col`.

**Literature-linked results**

- *theorem, close match* — Proves existence of an equitable multicolor regular partition admitting a dense majority-colored reduced graph. (1 declaration; Komlós, Shokoufandeh, Simonovits & Szemerédi 2002; Alon & Shapira 2008)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Komlós, Shokoufandeh, Simonovits & Szemerédi 2002](https://doi.org/10.1007/3-540-45878-6_3), *The Regularity Lemma and Its Applications in Graph Theory*; [Alon & Shapira 2008](https://doi.org/10.1137/06064888x), *A Characterization of the (Natural) Graph Properties Testable with One-Sided Error*


### Slicing Lemma, Multipartite Degree-Form Regularity, Reduced Graphs, and the Key Lemma

`PaperLib.Combinatorics.Regularity.MultipartiteDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Regularity/MultipartiteDegree.lean) · 23 public theorems · 7 definitions · 1,483 lines

Four core tools of the dense graph regularity method on canonical `Mathlib`/`TauCeti`/`PaperLib` simple-graph carriers:

1. **Slicing Lemma & degree-exception bounds**: subsets `A' ⊆ A`, `B' ⊆ B` of relative size `≥ α ≥ ε` in an `ε`-uniform pair preserve density up to `< ε` and are `max (ε / α) (2 * ε)`- uniform; fewer than `ε * |A|` vertices of `A` deviate below `(d - ε)|B|` or above `(d + ε)|B|`.
2. **Multipartite degree-form regularity lemma**: every sufficiently large nearly balanced `t`-partite graph (`t ≥ 2`) admits `G' ≤ G` and partitions of each `W_i` into `W0_i` (`|W0_i| ≤ ε n / t`) and `ℓ ∈ [ℓ₀, L₀]` equal-size clusters `C_{i, j}` (`m > 0`), losing `≤ (d + ε) n` degree per vertex with every cluster pair `(ε, d)`-regular or edgeless.
3. **Multipartite reduced graph & minimum-degree inheritance**: `multipartiteReducedGraph` on `Fin t × Fin ℓ` is `t`-partite when `d > 0` and inherits `minDegree ≥ (k - 2 ε - d) (t * ℓ)`.
4. **Komlós–Simonovits Key Lemma & ordered-graph corollaries**: lower bounds `(ε₀ * q) ^ h` on injective partite embeddings, `(ε₀ * q) ^ h / h!` on vertex-image sets, and `(ε₀ * q) ^ h / h!` on `h`-element vertex sets spanning `SimpleGraph.OrderedCopy`s across strictly ordered blocks.

**Main declarations**

- `SimpleGraph.abs_edgeDensity_sub_lt_of_isUniform`, `SimpleGraph.IsUniform.slicing`, `SimpleGraph.card_filter_card_filter_adj_le_lt_of_isUniform`, `SimpleGraph.card_filter_card_filter_adj_lt_lt_of_isUniform`, `SimpleGraph.card_filter_card_filter_adj_ge_lt_of_isUniform`, `SimpleGraph.card_filter_degree_le_lt_of_isUniform`, `SimpleGraph.card_filter_degree_lt_lt_of_isUniform`, `SimpleGraph.card_filter_degree_ge_lt_of_isUniform`, `SimpleGraph.card_filter_degree_gt_lt_of_isUniform`.
- `SimpleGraph.multipartite_regularity_degree_form`, `SimpleGraph.multipartiteReducedGraph`, `SimpleGraph.multipartiteReducedGraph_adj_iff`, `SimpleGraph.multipartiteReducedGraph_ne_fst_of_adj`, `SimpleGraph.degree_multipartiteReducedGraph_ge`, `SimpleGraph.minDegree_multipartiteReducedGraph_ge`.
- `SimpleGraph.partiteEmbeddings`, `SimpleGraph.partiteEmbeddings_def`, `SimpleGraph.mem_partiteEmbeddings`, `SimpleGraph.card_partiteEmbeddings_ge_of_isUniform`, `SimpleGraph.card_image_sets_ge_of_key_lemma`, `SimpleGraph.card_orderedCopy_sets_ge_of_key_lemma`, `SimpleGraph.card_completePartite_orderedSets_ge_of_isUniform`.
- `SimpleGraph.slicing_completeBipartite_two_two_witness`, `SimpleGraph.key_lemma_k4_edge_witness`, `SimpleGraph.multipartiteReducedGraph_completeBipartite_two_two_witness`.

**Literature-linked results**

- *theorem, close match* — Proves slicing and atypical-degree bounds in uniform pairs together with the multipartite degree-form regularity lemma. (23 declarations; Komlós, Shokoufandeh, Simonovits & Szemerédi 2002; Kühn & Osthus 2009; Gowers 2007)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Komlós, Shokoufandeh, Simonovits & Szemerédi 2002](https://doi.org/10.1007/3-540-45878-6_3), *The Regularity Lemma and Its Applications in Graph Theory*; [Kühn & Osthus 2009](https://doi.org/10.1017/cbo9781107325975.007), *Embedding large subgraphs into dense graphs*; [Gowers 2007](https://doi.org/10.4007/annals.2007.166.897), *Hypergraph regularity and the multidimensional Szemerédi theorem*


### Two-Sided Dense Multipartite Graph Counting Lemma for Unequal Vertex Classes

`PaperLib.Combinatorics.Regularity.PartiteCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Regularity/PartiteCounting.lean) · 18 public theorems · 10 definitions · 801 lines

Given a finite pattern simple graph `H` on `U`, a host simple graph `G` on `V`, and a family of vertex classes `P : U → Finset V` (not required to have equal sizes or to be pairwise disjoint), a canonical multipartite copy of `H` in `(G, P)` is a map `x : U → V` with `x u ∈ P u` for every `u : U` that carries every edge of `H` to an edge of `G`.

**Main declarations**

- `SimpleGraph.pairEdgeDensity`, `SimpleGraph.pairEdgeDensity_def`, `SimpleGraph.pairEdgeDensity_mk`, `SimpleGraph.pairEdgeDensity_nonneg`, `SimpleGraph.pairEdgeDensity_le_one`: edge density of `(P u, P w)` lifted to unordered pairs `e : Sym2 U`.
- `SimpleGraph.partiteCopies`, `SimpleGraph.partiteCopies_def`, `SimpleGraph.mem_partiteCopies`, `SimpleGraph.partiteCopyCount`, `SimpleGraph.partiteCopyCount_def`, `SimpleGraph.partiteCopyCount_bot_left`, `SimpleGraph.partiteCopyCount_top_right_of_pairwiseDisjoint`, `SimpleGraph.partiteCopyCount_le_prod_card`, `SimpleGraph.partiteCopyCount_mono_right`, `SimpleGraph.partiteCopyCount_anti_left`, `SimpleGraph.partiteCopyCount_eq_zero_of_empty`: canonical multipartite copies of `H` in `(G, P)` and their basic structural calculus.
- `SimpleGraph.abs_partiteCopyCount_sub_le_of_isUniform`, `SimpleGraph.abs_partiteCopyCount_sub_le_of_isSparseRegular_one`, `SimpleGraph.exists_eps_abs_partiteCopyCount_sub_le`: the two-sided unequal-part dense graph counting lemma under strict `SimpleGraph.IsUniform` and non-strict `(ε, 1)`-regularity, together with its uniform `∀ δ > 0, ∃ ε > 0` form.
- `SimpleGraph.partiteCopyCount_top_fin3_unequal_witness`, `SimpleGraph.exists_irregular_density_half_zero_triangles`: nontrivial positive and negative witnesses illustrating exact unequal-part counting on `K_6` and failure of counting without regularity on a pairwise-density-`1 / 2` triangle-free tripartite graph.

**Literature-linked results**

- *theorem, close match* — Proves the general partite graph counting lemma bounding homomorphic pattern copy counts from two-sided edge-density regularity. (18 declarations; Komlós, Shokoufandeh, Simonovits & Szemerédi 2002; Rödl & Ruciński 1999; Conlon, Fox & Zhao 2014)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Komlós, Shokoufandeh, Simonovits & Szemerédi 2002](https://doi.org/10.1007/3-540-45878-6_3), *The Regularity Lemma and Its Applications in Graph Theory*; [Rödl & Ruciński 1999](https://doi.org/10.1007/s004930050063), *Perfect Matchings in epsilon-Regular Graphs and the Blow-Up Lemma*; [Conlon, Fox & Zhao 2014](https://doi.org/10.1016/j.aim.2013.12.004), *Extremal results in sparse pseudorandom graphs*


### Almost-Spanning Paths in Balanced Dense Regular Pairs

`PaperLib.Combinatorics.Regularity.PathEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Regularity/PathEmbedding.lean) · 5 public theorems · 0 definitions · 683 lines

In Szemerédi's regularity method, a balanced `ε`-regular pair `(A, B)` of sufficient density contains a path covering almost all vertices of `A ∪ B` with both endpoints in `A` (Haxell 1997). This module formalizes the greedy path-extension proof of this embedding lemma for finite balanced regular pairs, both under the non-strict `≤ ε` regularity convention and under Mathlib's strict `SimpleGraph.IsUniform`, together with finite positive and sharpness witnesses demonstrating the necessity of the balanced-size condition `#A = #B` and the minimum-size threshold relative to `1 / ε`.

**Main declarations**

- `SimpleGraph.exists_isPath_almost_spanning_of_edgeDensity_le`: every balanced pair `(A, B)` with `#A = #B`, `0 < ε < 1 / 4`, `2 * √ε + ε ≤ d ≤ G.edgeDensity A B`, `1 ≤ ε * #A`, and `1 / 2 ≤ (√ε - 2 * ε) * #A` that is `ε`-regular (`≤ ε`) contains a path `p : G.Walk u v` with `u, v ∈ A`, `V(p) ⊆ A ∪ B`, and at most `2 * √ε * #A` vertices of `A ∪ B` uncovered.
- `SimpleGraph.IsUniform.exists_isPath_almost_spanning`: specialization to Mathlib's `SimpleGraph.IsUniform`.
- `SimpleGraph.exists_isPath_almost_spanning_witness_k20_20`: positive witness on $K_{20,20}$ at `ε = 1 / 16`.
- `SimpleGraph.not_exists_isPath_almost_spanning_k100_1`: sharpness witness on $K_{100,1}$ showing the balancedness hypothesis `#A = #B` cannot be omitted.
- `SimpleGraph.not_exists_isPath_almost_spanning_k4_4`: sharpness witness on $K_{4,4}$ at `ε = 1 / 100` showing the minimum-size threshold cannot be omitted.

**Literature-linked results**

- *theorem, close match* — Proves existence of almost-spanning simple paths inside dense uniform bipartite pairs together with finite sharpness counterexamples. (5 declarations; Łuczak, Rödl & Szemerédi 1998; Komlós, Shokoufandeh, Simonovits & Szemerédi 2002; Kühn & Osthus 2009)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Łuczak, Rödl & Szemerédi 1998](https://doi.org/10.1017/s0963548398003599), *Partitioning Two-Coloured Complete Graphs into Two Monochromatic Cycles*; [Komlós, Shokoufandeh, Simonovits & Szemerédi 2002](https://doi.org/10.1007/3-540-45878-6_3), *The Regularity Lemma and Its Applications in Graph Theory*; [Kühn & Osthus 2009](https://doi.org/10.1017/cbo9781107325975.007), *Embedding large subgraphs into dense graphs*


### Bipartite Alternating Paths, Reservoir Connectors, and Ring Gluing via Regularity

`PaperLib.Combinatorics.Regularity.PathLifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Regularity/PathLifting.lean) · 8 public theorems · 4 definitions · 1,060 lines

This module develops the path-building primitives used to lift connected matchings and `2`-matchings in regularity-reduced graphs into long paths and cycles in host graphs:

1. **List slicing and ring gluing**: converting duplicate-free `G.Adj`-chains to simple `G.Walk` paths, closing closed walks of length at least `3` with duplicate-free tails into simple cycles, and concatenating pairwise disjoint path segments and connecting bridges around a ring.
2. **DFS bipartite alternating long-path lemma**: inside any balanced disjoint `(ε, d)`-regular pair `(A, B)` with `ε < d`, `ε * #A ≤ k ≤ #A`, an alternating depth-first search produces a simple alternating path from `A` to `B` of even length `2 * l` with `l ≥ #A - 2 * k`.
3. **Non-decaying reservoir path connector**: along any sequence `W : Fin (t + 1) → Finset V` of pairwise disjoint equal-size clusters with consecutive `(ε, d)`-regular pairs (`ε < d`), endpoint subsets of size `≥ ε * m'` connect via a simple path passing one vertex through each intermediate reservoir `S i` of size `≥ 2 * ε * m'`, with zero decay in `t`.

**Main declarations**

- `SimpleGraph.isCycle_of_three_le_length_of_nodup_tail_support`: cycle criterion via length `≥ 3` and duplicate-free tail support.
- `SimpleGraph.walk_of_list_slice`: simple path extraction from any sub-interval of a duplicate-free `G.Adj`-chain.
- `SimpleGraph.walk_append_ring`: gluing pairwise disjoint paths and connecting bridges into a single simple cycle.
- `SimpleGraph.exists_bipartite_path_of_isRegularPair`: DFS bipartite alternating long-path lemma.
- `SimpleGraph.exists_path_via_reservoirs`: non-decaying reservoir path connector.
- `SimpleGraph.witness_bipartite_path_fin6`, `SimpleGraph.witness_reservoir_path_fin6`: concrete finite witnesses on `Fin 6`.

**Literature-linked results**

- *theorem, close match* — Proves reservoir path-routing lemmas across chains of dense regular pairs and cyclic splicing into simple cycles. (8 declarations; Łuczak, Rödl & Szemerédi 1998; Kühn & Osthus 2009; Allen 2008)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Łuczak, Rödl & Szemerédi 1998](https://doi.org/10.1017/s0963548398003599), *Partitioning Two-Coloured Complete Graphs into Two Monochromatic Cycles*; [Kühn & Osthus 2009](https://doi.org/10.1017/cbo9781107325975.007), *Embedding large subgraphs into dense graphs*; [Allen 2008](https://doi.org/10.1017/s0963548308009164), *Covering Two-Edge-Coloured Complete Graphs with Two Disjoint Monochromatic Cycles*


### Regularity-Reduced Graphs, Complement Duality of Induced Counts, and Triangle Counting

`PaperLib.Combinatorics.Regularity.ReducedGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Regularity/ReducedGraph.lean) · 37 public theorems · 0 definitions · 599 lines

Given a simple graph `G` on `α`, a finite vertex subset `A : Finset α`, a finite partition `P : Finpartition A`, and parameters `ε δ : 𝕜`, Mathlib's regularity-reduced graph `G.regularityReduced P ε δ` retains those edges of `G` whose endpoints belong to distinct parts `U ≠ V` of `P` such that `(U, V)` is `ε`-uniform in `G` and `δ ≤ G.edgeDensity U V`.

**Main declarations**

- `SimpleGraph.regularityReduced_bot_graph`, `SimpleGraph.not_regularityReduced_adj_of_mem_part`, `SimpleGraph.isIndepSet_regularityReduced_of_mem_parts`, `SimpleGraph.interedges_regularityReduced_self_eq_empty`, `SimpleGraph.edgeDensity_regularityReduced_self`, `SimpleGraph.regularityReduced_adj_iff_of_isUniform`, `SimpleGraph.interedges_regularityReduced_eq_of_isUniform`, `SimpleGraph.edgeDensity_regularityReduced_eq_of_isUniform`, `SimpleGraph.interedges_regularityReduced_eq_empty_of_or`, `SimpleGraph.edgeDensity_regularityReduced_eq_zero_of_or`: structural API for `SimpleGraph.regularityReduced`.
- `SimpleGraph.card_unreduced_edges_lt`, `SimpleGraph.card_unreduced_edges_le`, `SimpleGraph.card_interedges_le_regularityReduced_add`: quantitative `2 * ε * #A ^ 2` edge-loss bounds for `G.regularityReduced P (ε / 8) (ε / 4)`.
- `SimpleGraph.sub_le_card_induced_top_fin_three`, `SimpleGraph.sub_le_card_triangles_piFinset`, `SimpleGraph.exists_triangle_of_isUniform_of_lt`: `(δ ^ 3 - 3 * ε) * ∏ i, #(A i)` triangle count lower bound and transversal triangle existence in pairwise `ε`-uniform `δ`-dense triples.
- `SimpleGraph.inducedGraphCount3_compl`, `SimpleGraph.inducedGraphCount3_congr`, `SimpleGraph.coarseInducedGraphEstimate_compl`, `SimpleGraph.abs_steppedInducedGraphCount3_compl_sub_le`: complement duality and isomorphism invariance for induced counts and their partition predictions.
- `SimpleGraph.inducedGraphCount3_top_left`, `SimpleGraph.inducedGraphCount3_bot_left`, `SimpleGraph.inducedGraphCount3_top_top`, `SimpleGraph.inducedGraphCount3_bot_bot`, `SimpleGraph.inducedGraphCount3_top_bot`, `SimpleGraph.inducedGraphCount3_bot_top`, `SimpleGraph.StrongRegular.abs_six_mul_card_cliqueFinset_three_sub_coarseInducedGraphEstimate_le`: clique specializations, extremal host evaluations, and strong-regularity triangle counting.

**Literature-linked results**

- *theorem, close match* — Establishes inter-cluster edge-density preservation, edge-deletion bounds, and clique-free reduced-graph properties for pure regularity reductions. (37 declarations; Komlós, Shokoufandeh, Simonovits & Szemerédi 2002; Kühn & Osthus 2009; Alon & Shapira 2008)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Komlós, Shokoufandeh, Simonovits & Szemerédi 2002](https://doi.org/10.1007/3-540-45878-6_3), *The Regularity Lemma and Its Applications in Graph Theory*; [Kühn & Osthus 2009](https://doi.org/10.1017/cbo9781107325975.007), *Embedding large subgraphs into dense graphs*; [Alon & Shapira 2008](https://doi.org/10.1137/06064888x), *A Characterization of the (Natural) Graph Properties Testable with One-Sided Error*


### Odd-Length Paths Between High-Degree Vertices in Regular Pairs

`PaperLib.Combinatorics.Regularity.RegularPairPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Regularity/RegularPairPath.lean) · 13 public theorems · 2 definitions · 1,420 lines

Self-contained proof of Benevides–Łuczak–Scott–Skokan–White (2012, Lemma 2.2) for `ε`-uniform bipartite pairs, together with a bipartite DFS long-path lemma, complete-bipartite base cases, and a sharpness counterexample for unmatched part-size degree scaling.

**Main declarations**

- `SimpleGraph.exists_between_isPath_of_forall_edge_asymm`, `SimpleGraph.exists_bipartite_isPath_of_forall_edge`, `SimpleGraph.exists_bipartite_isPath_length_two_mul_add_one_asymm`, `SimpleGraph.exists_bipartite_isPath_length_two_mul_add_one`: bipartite DFS long-path lemmas.
- `SimpleGraph.forall_adj_of_edgeDensity_eq_one`, `SimpleGraph.forall_adj_of_isUniform_of_mul_lt_one`, `SimpleGraph.exists_walk_isPath_length_two_mul_add_one_of_forall_adj`, `SimpleGraph.exists_walk_isPath_length_two_mul_add_one_of_edgeDensity_eq_one`, `SimpleGraph.isUniform_completeBipartite_witness`: complete-bipartite base cases and witness.
- `SimpleGraph.IsUniform.exists_walk_isPath_length_two_mul_add_one_of_le`, `SimpleGraph.IsUniform.exists_walk_isPath_length_two_mul_add_one`: BLSSW Lemma 2.2.
- `SimpleGraph.exists_isUniform_not_nonempty_walk_of_le_card`, `SimpleGraph.not_exists_walk_isPath_of_le_card_of_deg_m`: sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Proves prescribed-endpoint odd-length path embedding lemmas between good vertices in dense regular pairs together with threshold sharpness witnesses. (13 declarations; Łuczak, Rödl & Szemerédi 1998; Kühn & Osthus 2009; Rödl & Ruciński 1999)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Łuczak, Rödl & Szemerédi 1998](https://doi.org/10.1017/s0963548398003599), *Partitioning Two-Coloured Complete Graphs into Two Monochromatic Cycles*; [Kühn & Osthus 2009](https://doi.org/10.1017/cbo9781107325975.007), *Embedding large subgraphs into dense graphs*; [Rödl & Ruciński 1999](https://doi.org/10.1007/s004930050063), *Perfect Matchings in epsilon-Regular Graphs and the Blow-Up Lemma*


### Sparse Regularity Inheritance, Transference, and Separation Witnesses

`PaperLib.Combinatorics.Regularity.SparseHypergraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Regularity/SparseHypergraph.lean) · 20 public theorems · 1 definitions · 1,440 lines

This module develops structural inheritance and transference theorems for sparse graph regularity together with non-degenerate finite separation witnesses in `namespace PaperLib.SimpleGraph`:

1. **Sparse regularity slicing and upper-uniformity inheritance**: dense-subset density transfer (`abs_sparseDensity_sub_le_of_isSparseRegular`, `sparseDensity_sub_le_of_isSparseRegular`), the slicing lemma (`IsSparseRegular.subset`), subgraph/parameter monotonicity and induced upper-uniformity (`IsUpperUniform.mono`, `IsUpperUniform.mono_graph`, `IsUpperUniform.induce`), partwise internal edge bounds (`card_edgeFinset_filter_subset_le_of_isUpperUniform`), and sparse regularity edge-cleaning (`sparse_regularity_edge_cleaning`).
2. **Sparse triangle counting, sparse triangle removal, relative Mantel transference, and sparse witnesses**: deterministic subgraph triangle lower bounds from `IsKlrGoodOutcome` (`card_cliqueFinset_three_ge_of_isKlrGoodOutcome`), canonical `Ω(p^3 n^3)` probabilistic KŁR subgraph triangle counting (`probabilistic_klr_triangle_count`), sparse triangle removal in upper-uniform KŁR host graphs (`sparse_triangle_removal`), balanced supersaturation of `triangleHypergraph` (`isBalancedSupersaturated_triangleHypergraph`), relative Mantel transference (`relativeMantelProb`, `relativeMantelProb_def`, `relativeMantelProb_eq_largeIsStrongIndepProb`, `relativeMantelProb_nonneg`, `relativeMantelProb_le`, `tendsto_relativeMantelProb`), and non-degenerate finite witnesses separating `IsSparseRegular` from `IsUpperUniform` and demonstrating subgraph inheritance and its non-reversal (`exists_isSparseRegular_not_isUpperUniform`, `exists_isUpperUniform_not_isSparseRegular`, `exists_subgraph_isUpperUniform_not_reverse`).

**Public declarations** (extracted from source; the module docstring lists none)

`abs_sparseDensity_sub_le_of_isSparseRegular`, `sparseDensity_sub_le_of_isSparseRegular`, `IsSparseRegular.subset`, `IsUpperUniform.mono`, `IsUpperUniform.mono_graph`, `IsUpperUniform.induce`, `card_edgeFinset_filter_subset_le_of_isUpperUniform`, `sparse_regularity_edge_cleaning`, `card_cliqueFinset_three_ge_of_isKlrGoodOutcome`, `probabilistic_klr_triangle_count`, `sparse_triangle_removal`, `isBalancedSupersaturated_triangleHypergraph`, `relativeMantelProb`, `relativeMantelProb_eq_largeIsStrongIndepProb`, `relativeMantelProb_nonneg`, `relativeMantelProb_le`, `tendsto_relativeMantelProb`, `exists_isSparseRegular_not_isUpperUniform`, `exists_isUpperUniform_not_isSparseRegular`, `exists_subgraph_isUpperUniform_not_reverse`

**Literature-linked results**

- *theorem, close match* — Proves sparse regularity inheritance, upper-uniform edge cleaning, canonical probabilistic KLR triangle counting, sparse triangle removal, and balanced triangle supersaturation. (20 declarations; Conlon, Fox & Zhao 2014; Conlon & Gowers 2016)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Conlon, Fox & Zhao 2014](https://doi.org/10.1016/j.aim.2013.12.004), *Extremal results in sparse pseudorandom graphs*; [Conlon & Gowers 2016](https://doi.org/10.4007/annals.2016.184.2.2), *Combinatorial theorems in sparse random sets*


### Super-Regular Pairs, Diestel Regularity Lemma, and Spanning Regular Bipartite Subgraphs

`PaperLib.Combinatorics.Regularity.SuperRegular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Regularity/SuperRegular.lean) · 32 public theorems · 9 definitions · 1,466 lines

This module develops the balanced non-strict `ε`-super-regularity framework around Diestel's regularity lemma, the extraction of super-regular subpairs, and the Alon–Rödl–Ruciński `k`-regular bipartite spanning subgraph theorem together with its interval edge-colorability consequence:

1. **Balanced `(ε)`-super-regular pairs (`SimpleGraph.IsSuperRegularPair`)**: disjoint equal-sized vertex finsets `(X, Y)` that are `(ε, 1)`-regular (`SimpleGraph.IsSparseRegular G ε 1 X Y`) and satisfy the two-sided relative minimum-degree lower bound `(d_G(X, Y) - ε) * |X| ≤ |N_G(v) ∩ Y|` (and symmetrically for `Y` into `X`). We ship `isSuperRegularPair_def`, `isSuperRegularPair_iff`, symmetry, monotonicity in `ε`, nonnegativity of `ε`, and concrete positive/negative/sharpness witnesses on `Fin 4` and `Fin 8`.
2. **Diestel regularity lemma with garbage set `V₀`**: `SimpleGraph.DiestelRegularPartition` (indexed `parts : Fin k → Finset V` form matching Diestel's formulation) and `SimpleGraph.DiestelRegularFinsetPartition` (unindexed `Finset (Finset V)` form), together with `SimpleGraph.exists_diestelRegularPartition`, derived directly from Mathlib's `szemeredi_regularity` by trimming equipartition parts to uniform size `ℓ = |V| / k` and collecting leftovers into `V₀`.
3. **Lemma `super` (`SimpleGraph.exists_isSuperRegularPair_of_isSparseRegular`)**: every disjoint equal-sized `(ε, 1)`-regular pair `(X, Y)` of edge density `d_G(X, Y) > 4 * ε` (`0 < ε`) contains a balanced `(3 * ε)`-super-regular subpair `(X', Y')` of size `> (1 - ε) * |X|` and edge density at least `d_G(X, Y) - ε`.
4. **Lemma `ARR` (`SimpleGraph.exists_kRegular_spanning_subgraph_of_isSuperRegularPair`) and interval edge colorability (`SimpleGraph.isIntervalColorable_of_isRegular_bipartite`)**: via the 4-layer bipartite flow network (`PaperLib.Combinatorics.GaleRyser.BipartiteFlow`) and the integral max-flow/min-cut theorem (`TauCeti.Flow.exists_val_eq_arrowSum`), every `ε`-super-regular pair `(X, Y)` with `0 < ε` and `2 * ε < d_G(X, Y)` contains a bipartite spanning `k`-regular subgraph `H ≤ G` with `k = ⌈(d_G(X, Y) - 2 * ε) * |X|⌉`. Combining `IsBipartite.chromaticNumber_lineGraph_eq_maxDegree` and `IsRegularOfDegree.isIntervalColorable_iff_chromaticNumber_lineGraph_eq_maxDegree` yields `H.IsIntervalColorable`.

**Main declarations**

- `SimpleGraph.IsSuperRegularPair`, `SimpleGraph.isSuperRegularPair_def`, `SimpleGraph.isSuperRegularPair_iff`, `SimpleGraph.IsSuperRegularPair.symm`, `SimpleGraph.isSuperRegularPair_comm`, `SimpleGraph.IsSuperRegularPair.mono_eps`, `SimpleGraph.IsSuperRegularPair.nonneg`.
- `SimpleGraph.diestelIrregularPairs`, `SimpleGraph.finsetIrregularPairs`, `SimpleGraph.DiestelRegularPartition`, `SimpleGraph.diestelRegularPartition_def`, `SimpleGraph.diestelRegularPartition_iff`, `SimpleGraph.DiestelRegularPartition.mono_eps`, `SimpleGraph.DiestelRegularFinsetPartition`, `SimpleGraph.DiestelRegularPartition.toFinsetPartition`, `SimpleGraph.exists_diestelRegularPartition_partition`, `SimpleGraph.exists_diestelRegularPartition`.
- `SimpleGraph.exists_isSuperRegularPair_of_isSparseRegular`.
- `SimpleGraph.exists_kRegular_spanning_subgraph_of_isSuperRegularPair`, `SimpleGraph.isIntervalColorable_of_isRegular_bipartite`, `SimpleGraph.exists_intervalColorable_kRegular_spanning_subgraph_of_isSuperRegularPair`.
- Concrete positive, negative, and sharpness witnesses on `Fin 4` and `Fin 8`.

**Literature-linked results**

- *theorem, close match* — Establishes minimum-degree and subset-slicing properties of super-regular pairs, spanning subgraph blow-up consequences, and equivalence of Diestel and Szemeredi regularity formulations. (32 declarations; Rödl & Ruciński 1999; Komlós, Shokoufandeh, Simonovits & Szemerédi 2002; Kühn & Osthus 2009)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Rödl & Ruciński 1999](https://doi.org/10.1007/s004930050063), *Perfect Matchings in epsilon-Regular Graphs and the Blow-Up Lemma*; [Komlós, Shokoufandeh, Simonovits & Szemerédi 2002](https://doi.org/10.1007/3-540-45878-6_3), *The Regularity Lemma and Its Applications in Graph Theory*; [Kühn & Osthus 2009](https://doi.org/10.1017/cbo9781107325975.007), *Embedding large subgraphs into dense graphs*


### Szemerédi Degree-Form Regularity, Hereditary Removal, and Roth–Behrend

`PaperLib.Combinatorics.Regularity.SzemerediRemovalRoth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Regularity/SzemerediRemovalRoth.lean) · 47 public theorems · 8 definitions · 1,287 lines

This module unifies three components of graph regularity and removal in `namespace SimpleGraph` (with an elementary arithmetic-progression wrapper in `namespace Nat`) under standard Lean axioms; the partite-to-homomorphism density and induced counting bridges reside in `PaperLib.Combinatorics.Regularity.HomDensityCounting`:

1. **Single-graph Szemerédi degree-form regularity and `regularityReduced` corollaries**: specializations of `SimpleGraph.szemeredi_regularity_twoColor_degreeForm` and `_top` to a single graph `G`, indiscrete-seed degree form, edge-loss and clique-preservation bounds, and the `Fin n` deleted-edges triangle removal corollary `SimpleGraph.exists_triangleFree_deleteEdges_of_triangleCount_le`.
2. **`SimpleGraph`-native hereditary removal and Ruzsa–Szemerédi `(6, 3)`**: the `IsInGraphProp` / `IsHereditaryGraphProp` / `graphEditDistance` / `nonMemberInducedSubsets` API, equivalence with `TauCeti.UniformHypergraph.IsHereditaryClass 2`, Alon–Shapira hereditary removal, single induced removal, and Ruzsa–Szemerédi `(6, 3)`.
3. **Roth's `3`-AP theorem, Behrend superpolynomial gap, and witnesses**: Roth's `3`-AP theorem from triangle removal (including `Nat.roth_three_term_ap`), the Roth–Behrend sandwich, the `SimpleGraph` lift of Behrend's superpolynomial barrier, and hereditary/non-hereditary witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`szemeredi_regularity_degreeForm`, `szemeredi_regularity_degreeForm_of_le_half`, `szemeredi_regularity_degreeForm_univ`, `card_sdiff_regularityReduced_le`, `card_edgeFinset_le_regularityReduced_add`, `exists_uniform_dense_parts_of_not_cliqueFree_regularityReduced`, `cliqueFree_regularityReduced_of_card_cliqueFinset_lt`, `exists_triangleFree_deleteEdges_of_triangleCount_le`, `IsInGraphProp`, `IsInGraphProp.of_iso`, `isInGraphProp_iff_of_iso`, `IsHereditaryGraphProp`, `IsHereditaryGraphProp.iso`, `IsHereditaryGraphProp.inGraphProp_iff_forall`, `IsHereditaryGraphProp.inGraphProp_induce`, `IsHereditaryGraphProp.of_isIndContained`, `isHereditaryGraphProp_indFree`, `isHereditaryGraphProp_cliqueFree`, `isHereditaryGraphProp_bipartite`, `graphEditDistance`, `nonMemberInducedSubsets`, `isHereditaryGraphProp_iff_uniformHypergraph`, `hereditary_graph_removal`, `induced_subgraph_removal_single`, `ruzsa_szemeredi_six_three_graph`, `edgeDisjointTriangles_card_cliqueFinset_le`, `locallyLinear_card_edgeFinset_le`, `ruzsaSzemerediNumberNat_le_mul_sq`, `ruzsaSzemerediNumberNat_isLittleO_sq`, `roth_threeAP_of_triangle_removal`, `rothNumberNat_le_mul_of_triangle_removal`, `roth_behrend_asymptotic_sandwich`, `behrend_no_poly_triangle_removal`, `completeBipartiteGraph_cliqueFree_three`, `not_cliqueFree_top_fin_three`, `not_isHereditaryGraphProp_isRegularOfDegree`, `not_hereditary_graph_removal_without_hereditary`, `roth_three_term_ap`

**Literature-linked results**

- *theorem, close match* — Proves the triangle removal lemma, deduces Roth's theorem on three-term progressions alongside Behrend's lower-bound construction, and establishes Alon-Shapira one-sided testability of hereditary graph properties. (47 declarations; Roth 1953; Behrend 1946; Alon & Shapira 2008; Komlós, Shokoufandeh, Simonovits & Szemerédi 2002)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Alon & Shapira 2008](https://doi.org/10.1137/06064888x), *A Characterization of the (Natural) Graph Properties Testable with One-Sided Error*; [Komlós, Shokoufandeh, Simonovits & Szemerédi 2002](https://doi.org/10.1007/3-540-45878-6_3), *The Regularity Lemma and Its Applications in Graph Theory*; [Roth 1953](https://doi.org/10.1112/jlms/s1-28.1.104), *On Certain Sets of Integers*; [Behrend 1946](https://doi.org/10.1073/pnas.32.12.331), *On Sets of Integers Which Contain No Three Terms in Arithmetical Progression*


### Two-Color Szemerédi Equipartition Regularity Below a Seed

`PaperLib.Combinatorics.Regularity.TwoColorEquipartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Regularity/TwoColorEquipartition.lean) · 12 public theorems · 3 definitions · 435 lines

This module defines the quantitative regularity constants (`SzemerediRegularity.twoColorDegEps`, `SzemerediRegularity.twoColorStartSize`, `SzemerediRegularity.twoColorDegBound`) and proves the two-color Szemerédi regularity lemma below an arbitrary initial equipartition `P₁` (`SimpleGraph.exists_twoColor_isUniform_equipartition_le`).

**Main declarations**

- `SzemerediRegularity.twoColorDegEps`: internal regularity tolerance `min ε (1 / 2) ^ 2 / 16384`.
- `SzemerediRegularity.twoColorStartSize`: initial equipartition size relative to `ε`, `m₀`, `ℓ`.
- `SzemerediRegularity.twoColorDegBound`: quantitative vertex-count threshold `M(ε, m₀, ℓ)`.
- `SimpleGraph.exists_twoColor_isUniform_equipartition_le`: two-color energy-increment regularity lemma below a starting equipartition `P₁`.
- `SimpleGraph.twoColorDegBound_witness_pos`: positivity sanity witness for the regularity constants.

**Literature-linked results**

- *theorem, close match* — Proves positivity bounds on two-color regularity parameters and establishes simultaneous uniform equipartitions for pairs of graphs. (12 declarations; Komlós, Shokoufandeh, Simonovits & Szemerédi 2002; Łuczak, Rödl & Szemerédi 1998)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Komlós, Shokoufandeh, Simonovits & Szemerédi 2002](https://doi.org/10.1007/3-540-45878-6_3), *The Regularity Lemma and Its Applications in Graph Theory*; [Łuczak, Rödl & Szemerédi 1998](https://doi.org/10.1017/s0963548398003599), *Partitioning Two-Coloured Complete Graphs into Two Monochromatic Cycles*


### Strongly Uniform Pairs, Path Embedding, Two-Color Regularity, and Almost-Complete Structure

`PaperLib.Combinatorics.Regularity.TwoColorSzemeredi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Regularity/TwoColorSzemeredi.lean) · 31 public theorems · 2 definitions · 1,481 lines

This module formalizes Szemerédi regularity and dense extremal-graph lemmas for two-color monochromatic path and cycle embedding: strongly uniform pairs (`SimpleGraph.IsStronglyUniform`), strongly uniform extraction and odd-path embedding (`exists_isStronglyUniform_subset`, `exists_walk_isPath_of_isStronglyUniform`), simultaneous two-color Szemerédi regularity (`twoColorRegularityBound`, `szemeredi_regularity_two_color`), almost-complete degree concentration and induced structure (`almostComplete_minDegree_subset`, `IsHamiltonian.exists_isPerfectMatching`, `exists_clique_three_and_hamiltonian_of_almostComplete`), and witnesses (`K_2`, `K_11 - e`).

**Main declarations**

- `SimpleGraph.IsStronglyUniform` (with `_def`, `_iff`, `.disjoint`, `.isUniform`, `.pos`, `.card_neighborFinset_inter_left`, `.card_neighborFinset_inter_right`, `.symm`, `_comm`, `.mono`, `not_isStronglyUniform_zero`, `isStronglyUniform_empty_left`, `isStronglyUniform_empty_right`).
- `SimpleGraph.exists_isStronglyUniform_subset`, `exists_walk_isPath_of_isStronglyUniform`.
- `SimpleGraph.twoColorRegularityBound`, `twoColorRegularityBound_def`, `le_twoColorRegularityBound`, `twoColorRegularityBound_pos`, `szemeredi_regularity_two_color_le_bound`, `szemeredi_regularity_two_color`.
- `SimpleGraph.card_compl_edgeFinset`, `almostComplete_minDegree_subset`, `almostComplete_minDegree_subset_choose`, `IsHamiltonian.exists_isPerfectMatching`, `exists_clique_three_and_hamiltonian_of_almostComplete`.
- `SimpleGraph.isStronglyUniform_completeBipartite`, `not_isStronglyUniform_with_isolated`, `exists_walk_isPath_completeBipartite_witness`, `almostComplete_small_s_counterexample_fin2`, `almostComplete_fin11_minus_edge_witness`.

**Literature-linked results**

- *theorem, close match* — Proves symmetry, monotonicity, and subset stability of strongly uniform pairs together with simultaneous two-color Szemeredi regularity. (31 declarations; Komlós, Shokoufandeh, Simonovits & Szemerédi 2002; Łuczak, Rödl & Szemerédi 1998; Kühn & Osthus 2009)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Komlós, Shokoufandeh, Simonovits & Szemerédi 2002](https://doi.org/10.1007/3-540-45878-6_3), *The Regularity Lemma and Its Applications in Graph Theory*; [Łuczak, Rödl & Szemerédi 1998](https://doi.org/10.1017/s0963548398003599), *Partitioning Two-Coloured Complete Graphs into Two Monochromatic Cycles*; [Kühn & Osthus 2009](https://doi.org/10.1017/cbo9781107325975.007), *Embedding large subgraphs into dense graphs*


