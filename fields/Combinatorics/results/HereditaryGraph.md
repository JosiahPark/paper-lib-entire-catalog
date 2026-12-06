# Hereditary Graph

Area `PaperLib.Combinatorics.HereditaryGraph` of DeepMind's PaperLib: 29 modules, 1,302 public theorems, 304 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Age` | 47 | Graph Ages and Labeled Well-Quasi-Ordering of Graph Classes |
| `BipartiteBiModule` | 40 | Bipartite Complements, Bi-Modules, and Skew-Star Witness Infrastructure |
| `BipartitePart` | 146 | Bipartite Graphs with Distinguished Parts |
| `ChainStarPartition` | 127 | Chain Partition Number, Double-Star Partition Number, and Atminas's Characterizations |
| `ChiBounded` | 60 | $\chi$-Bounded Graph Classes, Stars, Star Forests, and Radius-Two Trees |
| `ChordalBipartiteSpeed` | 20 | Speed of Forest-Free Chordal Bipartite and Degenerate Graph Classes |
| `CliquePolynomial` | 22 | Clique-Polynomial Graph Parameters, Biclique Pathwidth, and Hereditary Sharpness |
| `Cochromatic` | 84 | Cochromatic Numbers, $p$-Split Graphs, and the Chudnovsky–Seymour Theorem |
| `EdgeApex` | 67 | Minimal Forbidden Induced Subgraphs and the Edge-Apex Operator |
| `GalvinRivalSands` | 5 | The Galvin–Rival–Sands Theorem on Bounded Path Numbers |
| `GyarfasSumner` | 61 | Forest Embeddings and the Multicolour Gyárfás–Sumner Conjecture |
| `ImplicitRepresentation` | 51 | Implicit Representations, Universal Chain Graphs, and Small Graph Classes |
| `MonogenicBipartiteSpeed` | 30 | Monogenic Bipartite Graph Classes and Labeled Speed Thresholds |
| `MulticolourSplit` | 73 | Bicoloured Subgraphs, Monochromatic Clique Covers, and the Multicolour $p$-Split Theorem |
| `NearOptimal` | 92 | Near-Optimal Colourability, Comparable Vertices, Linear Forests, and Paw-Free Graphs |
| `P5Kite` | 45 | The $(P_5, \mathrm{kite})$-Free Class, $\chi$-Binding Functions, and Tightness |
| `P5KiteReduction` | 7 | Brause–Geißer $\chi$-Binding Reduction for $(P_5, \mathrm{kite})$-Free Graphs |
| `Pattern` | 81 | Layered Grid Patterns and Pattern-Free Graph Classes |
| `PolynomialChiBounded` | 10 | Polynomial $\chi$-Boundedness and the Esperet–Gyárfás–Sumner Conjecture for Forests |
| `RadiusTwoTree` | 10 | Kierstead–Penrice Theorem: $\chi$-Boundedness of Radius-Two Trees |
| `SkewStarCycle` | 1 | Long Even Cycles in Skew-Star-Free Bipartite Graphs |
| `SkewStarPath` | 2 | Skew-Star-Free Bipartite Graphs with Long Induced Paths |
| `SkewStarShort` | 3 | Short-Path and Skew-Star Structural Decompositions of Bipartite Graphs |
| `SkewStarSpeed` | 3 | Symmetric Difference and Factorial Speed of Skew-Star-Free Bipartite Graphs |
| `Speed` | 79 | Hereditary Graph Classes, Labeled Speed, and Locally Bounded Coverings |
| `SubdividedStar` | 39 | Subdivided Stars, Path $\chi$-Boundedness, and Scott's Subdivided-Star Theorem |
| `SubdivisionColoring` | 62 | Greedy Independent-Set Peeling, Subpolynomial Chromatic Bounds, and Biclique Degeneracy |
| `TwoK2Coloring` | 7 | Colorability of $(2K_2, K_4)$-Free Graphs (Gaspers–Huang Theorem) |
| `WagonMatching` | 28 | Wagon's $\chi$-Boundedness Bound for Induced-Matching-Free Graphs |

### Graph Ages and Labeled Well-Quasi-Ordering of Graph Classes

`PaperLib.Combinatorics.HereditaryGraph.Age` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/Age.lean) · 47 public theorems · 8 definitions · 596 lines

Foundational infrastructure for ages of possibly infinite simple graphs and $L$-labeled / $k$-labeled well-quasi-ordering of graph classes:

1. **Graph ages**: `SimpleGraph.age` associates to any simple graph $G$ (on an arbitrary, possibly infinite vertex type $W$) the class $\mathrm{Age}(G)$ of all finite simple graphs admitting an induced subgraph embedding into $G$. We establish the finite-induced-subgraph isomorphism characterization, membership of finite induced subgraphs, isomorphism closure and hereditariness of $\mathrm{Age}(G)$, functoriality under host isomorphisms and induced embeddings, and the equivalence between induced-$F$-freeness of $\mathrm{Age}(G)$ and of $G$ for finite forbidden graphs $F$ (together with a counterexample when finiteness of $F$ is omitted).
2. **Finite $L$-labeled graphs and $k$-well-quasi-ordering**: `SimpleGraph.FinLabeledGraph` bundles finite graphs on `Fin card` belonging to a graph class $\mathcal{X}$ together with a vertex labeling into $L$, ordered by label-preserving induced subgraph embeddings. We define `SimpleGraph.GraphClass.IsInitLabeledWqo`, `SimpleGraph.GraphClass.IsKWqo`, and `SimpleGraph.GraphClass.IsTwoWqo`, prove downward monotonicity in the graph class and label alphabet, closure under binary class union, the characterization on sequences of graphs over arbitrary finite vertex types (for isomorphism-closed classes), anti-wqo sequence criteria, the Dickson-based positive benchmark for cliques and independent sets, and the negative benchmark on cycles and the class of all graphs.

**Main declarations**

- **Graph ages**: `SimpleGraph.age`, `SimpleGraph.age_def`, `SimpleGraph.age_apply`, `SimpleGraph.age_iff_nonempty_embedding`, `SimpleGraph.age_iff_exists_finite_induce_iso`, `SimpleGraph.induce_mem_age`, `SimpleGraph.induce_finset_mem_age`, `SimpleGraph.self_mem_age`, `SimpleGraph.isGraphClass_age`, `SimpleGraph.isHereditaryGraphClass_age`, `SimpleGraph.Iso.age_eq`, `SimpleGraph.Embedding.age_subset`, `SimpleGraph.IsIndContained.age_subset`, `SimpleGraph.age_compl_iff`, `SimpleGraph.age_isInducedSubgraphFree_iff`, `SimpleGraph.age_subset_freeGraphClass_iff`, `SimpleGraph.exists_infinite_not_age_isInducedSubgraphFree_iff`.
- **Finite $L$-labeled graphs**: `SimpleGraph.FinLabeledGraph`, `SimpleGraph.FinLabeledGraph.mkOfMem`, `SimpleGraph.FinLabeledGraph.graph_mem_class`, `SimpleGraph.FinLabeledGraph.instPreorder`, `SimpleGraph.FinLabeledGraph.le_def`, `SimpleGraph.FinLabeledGraph.le_iff`, `SimpleGraph.FinLabeledGraph.mapClass`, `SimpleGraph.FinLabeledGraph.mapLabel`.
- **$L$-labeled and $k$-labeled well-quasi-ordering**: `SimpleGraph.GraphClass.IsInitLabeledWqo`, `SimpleGraph.GraphClass.IsKWqo`, `SimpleGraph.GraphClass.IsTwoWqo`, `SimpleGraph.GraphClass.IsInitLabeledWqo.mono_class`, `SimpleGraph.GraphClass.IsInitLabeledWqo.of_embedding_label`, `SimpleGraph.GraphClass.IsInitLabeledWqo.congr_label`, `SimpleGraph.GraphClass.IsInitLabeledWqo.union`, `SimpleGraph.GraphClass.IsKWqo.mono_class`, `SimpleGraph.GraphClass.IsKWqo.mono_label`, `SimpleGraph.GraphClass.IsKWqo.union`, `SimpleGraph.GraphClass.IsTwoWqo.mono_class`, `SimpleGraph.GraphClass.IsTwoWqo.union`, `SimpleGraph.GraphClass.isInitLabeledWqo_iff_forall_seq`, `SimpleGraph.GraphClass.not_isInitLabeledWqo_of_seq`, `SimpleGraph.GraphClass.not_isTwoWqo_of_seq`.
- **Benchmarks**: `SimpleGraph.GraphClass.isInitLabeledWqo_cliqueOrIndepClass`, `SimpleGraph.GraphClass.isKWqo_cliqueOrIndepClass`, `SimpleGraph.GraphClass.isTwoWqo_cliqueOrIndepClass`, `SimpleGraph.isInducedSubgraphFree_cycleGraph_of_ne`, `SimpleGraph.GraphClass.not_isKWqo_one_of_forall_cycleGraph`, `SimpleGraph.GraphClass.not_isKWqo_one_univ`, `SimpleGraph.GraphClass.not_isTwoWqo_univ`.

**Literature-linked results**

- *theorem, close match* — Establishes basic properties of graph ages, monotonicity and label-pullback for labeled well-quasi-ordering, k-wqo of the clique-or-independent class, and cycle-family counterexamples showing failure of 1-wqo and 2-wqo on the universal class. (47 declarations; Ding 1992; Atminas & Lozin 2014; Kruskal 1960)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Ding 1992](https://doi.org/10.1002/jgt.3190160509), *Subgraphs and well-quasi-ordering*; [Atminas & Lozin 2014](https://doi.org/10.1007/s11083-014-9333-9), *Labelled Induced Subgraphs and Well-Quasi-Ordering*; [Kruskal 1960](https://doi.org/10.1090/s0002-9947-1960-0111704-1), *Well-Quasi-Ordering, The Tree Theorem, and Vazsonyi's Conjecture*


### Bipartite Complements, Bi-Modules, and Skew-Star Witness Infrastructure

`PaperLib.Combinatorics.HereditaryGraph.BipartiteBiModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/BipartiteBiModule.lean) · 40 public theorems · 4 definitions · 802 lines

Paper-independent structural toolkit for hereditary classes of bipartite simple graphs closed under bipartite complementation, developed for bounding hereditary neighborhood symmetric difference:

1. **Bipartite complement on a fixed bipartition (`SimpleGraph.bipartiteComplOn`)**: the simple graph on vertex type `V` obtained by flipping adjacencies between two sets `A, B : Set V` and removing all intra-part edges, together with involution, symmetry, induced-subgraph commutation, and invariance of same-side `SimpleGraph.symmDiffPair`.
2. **Same-side symmetric difference (`SimpleGraph.HasSameSideSymmDiffLE`) and bipartite bi-modules (`SimpleGraph.IsBipartiteBiModule`)**: a subset `U ⊆ V` whose `A ∩ U` and `B ∩ U` parts are uniformly complete or anticomplete to every opposite-side vertex outside `U`. Same-side symmetric difference lifts verbatim from `G.induce U` to `G`, subsuming disconnected graphs, co-disconnected graphs, and directed bi-join (`▷`) decompositions.
3. **Bipartite induced-subgraph witness constructors & self-bipartite-complementarity**: induced-skew-star predicate `SimpleGraph.HasSkewStar`, distinctness-free bipartite witness constructors for $S_{1,2,3}$, $P_7$, $P_6$, and $C_6$, proofs that `¬ G.HasSkewStar` and $P_7$-freeness are preserved by `bipartiteComplOn`, and the duality translating an induced $P_6$ in `G` to a disjoint induced $P_4 + P_2$ in `G.bipartiteComplOn A B`.

**Main declarations**

- `SimpleGraph.bipartiteComplOn`, `SimpleGraph.bipartiteComplOn_adj`, `SimpleGraph.isBipartiteWith_bipartiteComplOn`, `SimpleGraph.bipartiteComplOn_bipartiteComplOn`, `SimpleGraph.symmDiffPair_bipartiteComplOn_of_mem_left`, `SimpleGraph.symmDiffPair_bipartiteComplOn_of_mem_right`.
- `SimpleGraph.HasSameSideSymmDiffLE`, `SimpleGraph.IsBipartiteBiModule`, `SimpleGraph.HasSameSideSymmDiffLE.of_card_le_four`, `SimpleGraph.HasSameSideSymmDiffLE.of_isBipartiteBiModule`, `SimpleGraph.exists_proper_nontrivial_biModule_of_bijoin`.
- `SimpleGraph.HasSkewStar`, `SimpleGraph.hasSkewStar_of_bipartite_witness`, `SimpleGraph.not_hasSkewStar_bipartiteComplOn`, `SimpleGraph.not_isInducedSubgraphFree_pathSeven_of_bipartite_witness`, `SimpleGraph.not_isInducedSubgraphFree_pathSix_of_bipartite_witness`, `SimpleGraph.not_isInducedSubgraphFree_cycleSix_of_bipartite_witness`, `SimpleGraph.isInducedSubgraphFree_pathSeven_bipartiteComplOn`, `SimpleGraph.exists_p4PlusP2_bipartiteComplOn_of_pathSix`.

**Literature-linked results**

- *theorem, close match* — Proves involution and symmetric-difference invariance under bipartite complementation, structural properties of bipartite bi-modules, and self-bipartite-complementary obstructions for P_6, P_7, C_6, and skew-star-free bipartite graphs. (40 declarations; Lozin 2002; Korpelainen & Lozin 2011)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Lozin 2002](https://doi.org/10.1016/s0012-365x(01)00471-x), *Bipartite graphs without a skew star*; [Korpelainen & Lozin 2011](https://doi.org/10.1002/jgt.20528), *Bipartite induced subgraphs and well-quasi-ordering*


### Bipartite Graphs with Distinguished Parts

`PaperLib.Combinatorics.HereditaryGraph.BipartitePart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/BipartitePart.lean) · 146 public theorems · 50 definitions · 1,044 lines

Foundational Layer 3 library for bipartite graphs $G = (A, B, \mathcal{E})$ equipped with a distinguished top part $A$, bottom part $B$, and edge set $\mathcal{E} \subseteq A \times B$, together with part-preserving induced subgraph embeddings, canonical matching and oriented-star families, neighborhood-difference characterizations, and joined/co-joined vertex-subset pairs.

**Main declarations**

- `BipartiteGraph`: structure for bipartite graphs with distinguished parts, with `Adj`, `ofAdj`, `emptyGraph`, `completeGraph`, `compl`, `swap`, `induce`, `comap`, `betweenParts`, `toSimpleGraph`, `disjUnion`, `multiple`, `topNeighborSet`, and `botNeighborSet`.
- `BipartiteGraph.Embedding`, `BipartiteGraph.Iso`: part-preserving induced embeddings and isomorphisms, with functorial bridges `Embedding.toSimpleGraph` and `Iso.toSimpleGraph`.
- `BipartiteGraph.IsInducedSubgraph`, `BipartiteGraph.IsInducedSubgraphFree`: part-preserving induced subgraph containment and freeness, closed under complementation, part transposition, induced subgraphs, and isomorphisms.
- `BipartiteGraph.matching`, `BipartiteGraph.coMatching`, `BipartiteGraph.lambdaStar`, `BipartiteGraph.upsilonStar`, `BipartiteGraph.nLambda`, `BipartiteGraph.nUpsilon`: canonical matchings, co-matchings, and oriented stars, with swap isomorphisms, $n\Lambda_1 \cong n K_2$, $n\varUpsilon_1 \cong n K_2$, and monotonicity embeddings.
- `BipartiteGraph.isInducedSubgraphFree_nLambda_two_iff`, `BipartiteGraph.isInducedSubgraphFree_nUpsilon_two_iff`, `BipartiteGraph.isInducedSubgraphFree_nLambda_two_two_mul_sub_one_iff`, `BipartiteGraph.isInducedSubgraphFree_nUpsilon_two_two_mul_sub_one_iff`, `BipartiteGraph.isInducedSubgraphFree_matching_two_iff`: neighborhood-difference characterizations of $2\Lambda_s$-free, $2\varUpsilon_s$-free, and $2 K_2$-free (chain) bipartite graphs.
- `BipartiteGraph.IsJoined`, `BipartiteGraph.IsCojoined`: complete and anticomplete bipartite pairs with complement/swap dualities and non-vacuity witnesses on `matching 2`, `coMatching 2`, and `nLambda 2 2`.

**Literature-linked results**

- *theorem, close match* — Establishes algebraic laws for part-preserving bipartite operations, induced-subgraph containment relations among matching and chain bipartite patterns, and join/cojoin characterizations. (146 declarations; Korpelainen & Lozin 2011; Lozin 2002)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Korpelainen & Lozin 2011](https://doi.org/10.1002/jgt.20528), *Bipartite induced subgraphs and well-quasi-ordering*; [Lozin 2002](https://doi.org/10.1016/s0012-365x(01)00471-x), *Bipartite graphs without a skew star*


### Chain Partition Number, Double-Star Partition Number, and Atminas's Characterizations

`PaperLib.Combinatorics.HereditaryGraph.ChainStarPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/ChainStarPartition.lean) · 127 public theorems · 37 definitions · 1,476 lines

Flags: 1 formalization caveat · states conjecture(s)

This module develops chain partitions, unbalanced double-star-free bipartite graphs, and double-star partitions of hereditary graph classes on canonical `SimpleGraph` and `BipartiteGraph` carriers, together with the open implicit-representation conjecture for bounded symmetric difference and Atminas's characterizations of hereditary classes of bounded chain partition number and bounded double-star partition number (Atminas, *Discrete Mathematics* 345 (2022), 113089, Theorems 1.1 and 1.2).

**Main definitions**

- **Bounded symmetric difference conjecture**: `SimpleGraph.BoundedSymmetricDiffImplicitConjecture`.
- **Unbalanced double-star-free bipartite graphs & chain/double-star partitions**: `BipartiteGraph.IsUnbalancedDoubleStarFree`, `SimpleGraph.HasChainPartitionLE`, `SimpleGraph.chainPartitionNumber`, `SimpleGraph.HasDoubleStarPartitionLE`.
- **Star-forest templates & minimal obstructions**: `SimpleGraph.starForestCenterClique`, `SimpleGraph.starForestLeafClique`, `SimpleGraph.starForestBipartiteComplCompl`, `SimpleGraph.AvoidsMinimalChainClasses`, `SimpleGraph.AvoidsMinimalDoubleStarClasses`.

**Main results**

- `SimpleGraph.boundedSymmetricDiffImplicitConjecture_iff_forall_graphClass`: equivalent form of the bounded symmetric difference implicit-representation conjecture.
- `SimpleGraph.isChainGraph_inducedBipartite_iff`, `SimpleGraph.isChainGraph_induce_union_iff`, `SimpleGraph.admitsImplicitRepresentation_of_hasChainPartitionLE`, `SimpleGraph.hasDoubleStarPartitionLE_one_iff`: chain and double-star partition API.
- `SimpleGraph.avoidsMinimalChainClasses_of_bipartite_matching_free_cycleSix_free`, `SimpleGraph.disjCliquesClass_iff_isInducedSubgraphFree_pathGraph_three`: minimal obstruction characterizations.
- `SimpleGraph.hasDoubleStarPartitionLE_two_two_starForest_one`, `SimpleGraph.not_exists_hasChainPartitionLE_of_not_avoidsMinimalChainClasses`, `SimpleGraph.not_exists_hasDoubleStarPartitionLE_of_not_avoidsMinimalDoubleStarClasses`, `SimpleGraph.exists_not_hereditary_avoidsMinimalChainClasses_unbounded`, `SimpleGraph.exists_chainPartition_of_avoidsMinimalChainClasses`, `SimpleGraph.exists_doubleStarPartition_of_avoidsMinimalDoubleStarClasses`, `SimpleGraph.exists_hasChainPartitionLE_iff_avoidsMinimalChainClasses`, `SimpleGraph.exists_hasDoubleStarPartitionLE_iff_avoidsMinimalDoubleStarClasses`, `SimpleGraph.admitsImplicitRepresentation_bipartite_matching_free_cycleSix_free`: necessity, sufficiency, and characterizations under standard Lean axioms.

**Literature-linked results**

- *conjecture, close match* — Formulates the open bounded-symmetric-difference implicit-representation conjecture asserting that every hereditary graph class with uniformly bounded minimum pairwise neighborhood symmetric difference admits an implicit representation. (1 declaration; Kannan, Naor & Rudich 1992; Arikati, Maheshwari & Zaroliagis 1997)
- *theorem, close match* — Proves exact characterizations of hereditary classes with bounded chain-partition or double-star-partition numbers via avoidance of minimal obstructing classes, together with implicit-representation consequences. (127 declarations; Balogh, Bollobás & Weinreich 2000; Kannan, Naor & Rudich 1992; Korpelainen & Lozin 2011)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Kannan, Naor & Rudich 1992](https://doi.org/10.1137/0405049), *Implicit Representation of Graphs*; [Arikati, Maheshwari & Zaroliagis 1997](https://doi.org/10.1016/s0166-218x(97)00007-3), *Efficient computation of implicit representations of sparse graphs*; [Balogh, Bollobás & Weinreich 2000](https://doi.org/10.1006/jctb.2000.1952), *The Speed of Hereditary Properties of Graphs*; [Korpelainen & Lozin 2011](https://doi.org/10.1016/j.disc.2011.04.023), *Two forbidden induced subgraphs and well-quasi-ordering*


### $\chi$-Bounded Graph Classes, Stars, Star Forests, and Radius-Two Trees

`PaperLib.Combinatorics.HereditaryGraph.ChiBounded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/ChiBounded.lean) · 60 public theorems · 11 definitions · 973 lines

Flags: 1 formalization caveat · states conjecture(s)

This module develops the foundations of $\chi$-bounded hereditary graph classes on canonical Mathlib `SimpleGraph` carriers: the $\chi$-boundedness predicates `SimpleGraph.IsChiBoundedForWith` and `SimpleGraph.IsChiBoundedFor`, the open Gyárfás–Sumner Conjecture `SimpleGraph.GyarfasSumnerConjecture`, colorability subadditivity and greedy degree coloring via graph degeneracy, stars $K_{1,k}$, star forests $n K_{1,k}$, universal radius-two trees $T_{d,k}$, the universal induced embedding of every finite tree of radius at most $2$ into $T_{|V|, |V|}$, unconditional $\chi$-boundedness of stars and star forests (Atminas / Gyárfás), and nontrivial positive and negative witnesses.

**Main declarations**

- `SimpleGraph.IsChiBoundedForWith`, `SimpleGraph.isChiBoundedForWith_def`, `SimpleGraph.IsChiBoundedFor`, `SimpleGraph.isChiBoundedFor_def`, `SimpleGraph.IsChiBoundedForWith.chromaticNumber_le`, `SimpleGraph.IsChiBoundedForWith.colorable`, `SimpleGraph.IsChiBoundedForWith.mono_right`, `SimpleGraph.IsChiBoundedForWith.mono_left`, `SimpleGraph.IsChiBoundedForWith.congr_left`, `SimpleGraph.IsChiBoundedFor.mono_left`, `SimpleGraph.IsChiBoundedFor.congr_left`, `SimpleGraph.IsChiBoundedForWith.of_forall_cliqueFree_colorable`, `SimpleGraph.IsChiBoundedFor.exists_monotone_chiBound`.
- `SimpleGraph.GyarfasSumnerConjecture`, `SimpleGraph.gyarfasSumnerConjecture_def`, `SimpleGraph.GyarfasSumnerConjecture.isChiBoundedFor`.
- `SimpleGraph.Colorable.induce`, `SimpleGraph.Colorable.induce_mono`, `SimpleGraph.colorable_induce_of_natCard_le`, `SimpleGraph.colorable_induce_of_subset_union`, `SimpleGraph.colorable_of_union_induce`, `SimpleGraph.colorable_induce_of_subset_biUnion`, `SimpleGraph.colorable_of_forall_natCard_neighborSet_lt`, `SimpleGraph.CliqueFree.induce_neighborSet`.
- `SimpleGraph.optionStarGraph`, `SimpleGraph.optionStarGraphIsoCompleteBipartite`, `SimpleGraph.starForest`, `SimpleGraph.starForestOneIsoOptionStarGraph`, `SimpleGraph.starForest_isIndContained_of_le`, `SimpleGraph.radiusTwoTree`, `SimpleGraph.starForest_isIndContained_radiusTwoTree`, `SimpleGraph.isTree_radiusTwoTree`, `SimpleGraph.radius_radiusTwoTree_le_two`, `SimpleGraph.radius_radiusTwoTree_eq_two`, `SimpleGraph.isIndContained_radiusTwoTree_of_isTree_of_radius_le_two`.
- `SimpleGraph.optionStarGraphChiBound`, `SimpleGraph.optionStarGraphChiBound_mono`, `SimpleGraph.colorable_of_optionStarGraph_free_of_cliqueFree`, `SimpleGraph.starForestChiBound`, `SimpleGraph.starForestChiBound_mono`, `SimpleGraph.colorable_of_starForest_free_of_cliqueFree`, `SimpleGraph.isChiBoundedForWith_optionStarGraph`, `SimpleGraph.isChiBoundedFor_optionStarGraph`, `SimpleGraph.isChiBoundedForWith_starForest`, `SimpleGraph.isChiBoundedFor_starForest`.
- `SimpleGraph.isChiBoundedForWith_top_fin_two`, `SimpleGraph.not_isChiBoundedForWith_top_fin_three_zero`, `SimpleGraph.radiusTwoTree_two_one_witness`.

**Literature-linked results**

- *conjecture, exact match* — States the open Gyárfás-Sumner conjecture asserting that every finite tree defines a χ-bounded class of induced-tree-free simple graphs. (1 declaration; Gyárfás 1987; Scott & Seymour 2020)
- *theorem, close match* — Proves closure properties of χ-boundedness under induced containment and disjoint union with K_1, explicit χ-bounds for stars and star forests via Ramsey bounds, and sharpness witnesses. (60 declarations; Gyárfás 1987; Gyárfás, Szemerédi & Tuza 1980; Scott & Seymour 2020)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Gyárfás 1987](https://doi.org/10.4064/am-19-3-4-413-441), *Problems from the world surrounding perfect graphs*; [Scott & Seymour 2020](https://doi.org/10.1002/jgt.22601), *A survey of χ-boundedness*; [Gyárfás, Szemerédi & Tuza 1980](https://doi.org/10.1016/0012-365x(80)90230-7), *Induced subtrees in graphs of large chromatic number*


### Speed of Forest-Free Chordal Bipartite and Degenerate Graph Classes

`PaperLib.Combinatorics.HereditaryGraph.ChordalBipartiteSpeed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/ChordalBipartiteSpeed.lean) · 20 public theorems · 7 definitions · 747 lines

Foundations for the labeled speed of growth of degenerate graph classes, acyclic graph classes, and forest-free chordal bipartite graph classes.

**Main declarations**

- **Hereditary & isomorphism closure** (standard Lean axioms): `SimpleGraph.isHereditaryGraphClass_isInducedSubgraphFree`, `SimpleGraph.isHereditaryGraphClass_chordalBipartite`, `SimpleGraph.isHereditaryGraphClass_chordalBipartite_isInducedSubgraphFree`, `SimpleGraph.isGraphClass_isDegenerate`, `SimpleGraph.isHereditaryGraphClass_isSubgraphDegenerate`, `SimpleGraph.isHereditaryGraphClass_acyclicClass`.
- **Degenerate & acyclic speed bounds** (standard Lean axioms): `SimpleGraph.hasAtMostFactorialSpeed_isDegenerate`, `SimpleGraph.hasAtMostFactorialSpeed_isSubgraphDegenerate`, `SimpleGraph.hasAtMostFactorialSpeed_acyclicClass`, `SimpleGraph.hasAtMostFactorialSpeed_cycleFourFreeChordalBipartite`.
- **Forest-free chordal bipartite speed theorem & corollaries** (standard Lean axioms): `SimpleGraph.hasAtMostFactorialSpeed_forestFreeChordalBipartite`, `SimpleGraph.hasAtMostFactorialSpeed_pathFreeChordalBipartite`, `SimpleGraph.hasAtMostFactorialSpeed_of_subset_forestFreeChordalBipartite`.
- **Sharpness counterexamples** (standard Lean axioms): `SimpleGraph.not_isAcyclic_cycleGraph_three`, `SimpleGraph.IsBipartite.isInducedSubgraphFree_cycleGraph_three`, `SimpleGraph.not_hasAtMostFactorialSpeed_bipartiteClass`, `SimpleGraph.not_hasAtMostFactorialSpeed_cycleThreeFreeBipartite`, `SimpleGraph.exists_nonAcyclic_not_hasAtMostFactorialSpeed_bipartiteFree`, `SimpleGraph.not_hasAtMostFactorialSpeed_pathFiveFreeClass`, `SimpleGraph.exists_acyclic_not_hasAtMostFactorialSpeed_free`.

**Sources**: [Lozin & Zamaraev 2015](https://doi.org/10.1002/jgt.21799), *Boundary properties of factorial classes of graphs*; [Spinrad 1995](https://doi.org/10.1137/s0895480191197210), *Nonredundant 1's in Gamma-free matrices*


### Clique-Polynomial Graph Parameters, Biclique Pathwidth, and Hereditary Sharpness

`PaperLib.Combinatorics.HereditaryGraph.CliquePolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/CliquePolynomial.lean) · 22 public theorems · 8 definitions · 524 lines

Flags: states conjecture(s)

This module develops the general framework of integer-valued graph parameters bounded by functions or real polynomials of the clique number on graph classes, formalizes clique-polynomial graph parameters and Hajebi's polynomial pathwidth hypothesis, computes the exact pathwidth of balanced complete bipartite graphs $K_{m,m}$, proves the linear clique-number upper bound on pathwidth for $P_3$-free graphs, and constructs an isomorphism-closed non-hereditary graph class on which pathwidth is exponentially bounded by the clique number yet admits no polynomial bound.

**Main declarations**

- `Polynomial.exists_nat_pow_ge_eval_of_two_le`: domination of any real polynomial $p(x)$ on integers $x \ge 2$ by a single monomial power $x^c$ with $c \ge 1$.
- `SimpleGraph.FiniteGraphParam`, `SimpleGraph.natGraphParam`, `SimpleGraph.IsGraphParameter`, `SimpleGraph.isGraphParameter_pathwidth`, `SimpleGraph.isGraphParameter_cliqueNum`: integer-valued finite graph parameters, coercion from natural invariants, and isomorphism invariance.
- `SimpleGraph.IsBoundedByCliqueNumOn`, `SimpleGraph.isBoundedByCliqueNumOn_iff_exists_monotone`, `SimpleGraph.isBoundedByCliqueNumOn_iff_exists_real_fn`, `SimpleGraph.IsPolyBoundedByCliqueNumOn`, `SimpleGraph.IsPolyBoundedByCliqueNumOn.isBoundedByCliqueNumOn`, `SimpleGraph.IsCliquePolynomial`, `SimpleGraph.isCliquePolynomial_cliqueNum`: functional and polynomial clique-number bounds on graph classes and clique-polynomial graph parameters.
- `SimpleGraph.HajebiPolynomialPathwidthHypothesis`: Hajebi's polynomial pathwidth hypothesis asserting that pathwidth is clique-polynomial on hereditary graph classes.
- `SimpleGraph.pathwidth_completeBipartiteGraph_self`: exact formula $\mathrm{pw}(K_{m,m}) = m$ for $m \ge 1$.
- `SimpleGraph.pathwidth_le_cliqueNum_of_isInducedSubgraphFree_pathGraph_three`: unconditional bound $\mathrm{pw}(G) \le \omega(G)$ for every finite $P_3$-free graph $G$.
- `SimpleGraph.exists_isGraphClass_not_isHereditary_pathwidth_not_polyBounded`: isomorphism-closed non-hereditary graph class witnessing that hereditariness cannot be omitted from polynomial pathwidth bounds.

**Literature-linked results**

- *conjecture, close match* — Formulates Hajebi's polynomial pathwidth hypothesis asserting that pathwidth is a clique-polynomial parameter across all hereditary graph classes. (1 declaration; Dallard, Milanič & Štorgel 2023; Bodlaender 1998)
- *theorem, close match* — Establishes isomorphism invariance of pathwidth and clique number, equivalence of polynomial boundedness formulations, linear pathwidth bounds on P_3-free graphs, and non-hereditary counterexamples separating functional and polynomial clique bounds. (22 declarations; Dallard, Milanič & Štorgel 2023; Bodlaender 1998)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Dallard, Milanič & Štorgel 2023](https://doi.org/10.1016/j.jctb.2023.10.006), *Treewidth versus clique number. II. Tree-independence number*; [Bodlaender 1998](https://doi.org/10.1016/s0304-3975(97)00228-4), *A partial k-arboretum of graphs with bounded treewidth*


### Cochromatic Numbers, $p$-Split Graphs, and the Chudnovsky–Seymour Theorem

`PaperLib.Combinatorics.HereditaryGraph.Cochromatic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/Cochromatic.lean) · 84 public theorems · 14 definitions · 1,036 lines

Flags: 1 formalization caveat

Reusable Layer-3 theory of disjoint unions of cliques $n K_l$, common-neighbor and common-non-neighbor induced subgraphs, cochromatic numbers $\zeta(G)$, $(a, b)$-split and $p$-split graphs, and the unconditional Chudnovsky–Seymour theorem: every finite $(n K_a, \overline{m K_b})$-free graph is $p$-split for a uniform constant $p = p(n, m, a, b)$.

**Main declarations**

- `SimpleGraph.disjCliques`, `SimpleGraph.disjCliquesOneIsoTop`, `SimpleGraph.disjCliquesRightOneIsoBot`, `SimpleGraph.disjCliquesEmbeddingOfLe`, `SimpleGraph.nonNeighborsSet`, `SimpleGraph.commonNeighborsSet`.
- `SimpleGraph.IsCliqueOrIndepSet`, `SimpleGraph.HasCochromaticNumberLE`, `SimpleGraph.hasCochromaticNumberLE_iff_exists_disjoint`, `SimpleGraph.cochromaticNumber`, `SimpleGraph.cochromaticNumber_le_coe_iff`, `SimpleGraph.cochromaticNumber_le_chromaticNumber`.
- `SimpleGraph.IsABSplit`, `SimpleGraph.IsPSplit`, `SimpleGraph.isABSplit_iff_exists_cover`, `SimpleGraph.isPSplit_of_iUnion_eq_univ`, `SimpleGraph.HasCochromaticNumberLE.isPSplit_add_one`, `SimpleGraph.IsPSplit.hasCochromaticNumberLE_of_forall_induce_colorable`.
- `SimpleGraph.exists_isPSplit_of_disjCliques_free`, `SimpleGraph.exists_isPSplit_of_disjCliques_free_symm`.

**Literature-linked results**

- *theorem, close match* — Establishes complement invariance and induced monotonicity of cochromatic numbers and generalized split partitions, forbidden induced subgraph characterizations of split classes, and small sharpness witnesses. (84 declarations; Erdős, Gimbel & Kratsch 1991; Gimbel, Kratsch & Stewart 1994; Maffray & Preissmann 1994)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Erdős, Gimbel & Kratsch 1991](https://doi.org/10.1002/jgt.3190150604), *Some extremal results in cochromatic and dichromatic theory*; [Gimbel, Kratsch & Stewart 1994](https://doi.org/10.1016/0166-218x(92)00121-2), *On cocolourings and cochromatic numbers of graphs*; [Eschen & Wang 2013](https://doi.org/10.1016/j.dam.2013.08.011), *Algorithms for unipolar and generalized split graphs*; [Maffray & Preissmann 1994](https://doi.org/10.1016/0166-218x(94)00022-0), *Linear recognition of pseudo-split graphs*


### Minimal Forbidden Induced Subgraphs and the Edge-Apex Operator

`PaperLib.Combinatorics.HereditaryGraph.EdgeApex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/EdgeApex.lean) · 67 public theorems · 17 definitions · 971 lines

Reusable theory of minimal forbidden induced subgraphs, finite simple graph isomorphism classes, finite forbidden induced subgraph characterizations, and the edge-apex graph class operator $\mathcal{X}^{\mathrm{epex}}$ on hereditary graph classes.

**Main declarations**

- `SimpleGraph.inducedEdges`, `mem_inducedEdges_iff`, `mk_mem_inducedEdges_iff`, `inducedEdges_inter`, `ncard_inducedEdges`, `induce_deleteEdges_singleton_of_notMem`, `induce_deleteEdges_singleton_of_mem`.
- `SimpleGraph.IsForbiddenInducedSubgraph`, `isForbiddenInducedSubgraph_tfae`, `IsForbiddenInducedSubgraph.not_subset_of_ne`, `IsForbiddenInducedSubgraph.ncard_inter_lt_of_ne`, `IsForbiddenInducedSubgraph.nonempty_iso_of_isIndContained`, `exists_isForbiddenInducedSubgraph_induce_of_not_mem`, `mem_iff_forall_isForbiddenInducedSubgraph_free`.
- `SimpleGraph.forbiddenInducedIsoClasses`, `IsGraphClass.mk_mem_forbiddenInducedIsoClasses_iff`, `IsGraphClass.toFinGraphIso_mem_forbiddenInducedIsoClasses_iff`, `SimpleGraph.HasFiniteForbiddenInducedSubgraphs`, `hasFiniteForbiddenInducedSubgraphs_tfae`, `SimpleGraph.forbiddenInducedVertexCounts`, `SimpleGraph.forbiddenInducedEdgeCounts`, `exists_isGreatest_forbiddenInducedVertexCounts`, `exists_isGreatest_forbiddenInducedEdgeCounts`.
- `SimpleGraph.EdgeApexClass`, `IsHereditaryGraphClass.edgeApexClass`, `eq_univ_of_edgeDisjoint_not_mem`, `natCard_le_of_isForbiddenInducedSubgraph_edgeApexClass`, `intCast_natCard_le_of_isForbiddenInducedSubgraph_edgeApexClass`, `natCard_le_of_isForbiddenInducedSubgraph_edgeApexClass_of_distinct_pair`, `natCard_le_of_isForbiddenInducedSubgraph_edgeApexClass_of_pair_eq`, `intCast_natCard_le_of_isForbiddenInducedSubgraph_edgeApexClass_of_pair_eq`, `hasFiniteForbiddenInducedSubgraphs_edgeApexClass`, `isForbiddenInducedSubgraph_edgeApexClass_two_kTwo`.

**Literature-linked results**

- *theorem, close match* — Proves that the edge-apex extension of any hereditary graph class defined by finitely many minimal forbidden induced subgraphs still has finitely many minimal forbidden induced subgraphs, with explicit vertex and edge bounds. (67 declarations; Robertson & Seymour 2004; Korpelainen & Lozin 2011)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Robertson & Seymour 2004](https://doi.org/10.1016/j.jctb.2004.08.001), *Graph Minors. XX. Wagner's conjecture*; [Korpelainen & Lozin 2011](https://doi.org/10.1016/j.disc.2011.04.023), *Two forbidden induced subgraphs and well-quasi-ordering*


### The Galvin–Rival–Sands Theorem on Bounded Path Numbers

`PaperLib.Combinatorics.HereditaryGraph.GalvinRivalSands` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/GalvinRivalSands.lean) · 5 public theorems · 4 definitions · 648 lines

This module proves the Galvin–Rival–Sands theorem (1982) on finite simple graphs under standard Lean axioms: forbidding an induced path `pathGraph r`, a clique of size `k`, and an induced balanced complete bipartite graph `completeBipartiteGraph (Fin t) (Fin t)` uniformly bounds the path number `G.pathNumber`, and hence every finite `(P_s, K_{t,t})`-free graph has `G.pathNumber` bounded by a function of its clique number `G.cliqueNum`. Sharpness witnesses show that omitting any one of the three forbidden configurations destroys the existence of a uniform path-number bound.

**Main declarations**

- `SimpleGraph.exists_pathNumber_le_of_pathGraph_completeGraph_biclique_free`: uniform upper bound on `G.pathNumber` for finite induced-`P_r`-free, `K_k`-free, induced-`K_{t,t}`-free graphs via `4`-uniform hypergraph Ramsey theory and two-color graph Ramsey theory.
- `SimpleGraph.galvin_rival_sands`: for every `s, t ≥ 1`, there exists `f : ℕ → ℕ` such that every finite induced-`P_s`-free and induced-`K_{t,t}`-free graph `G` satisfies `G.pathNumber ≤ f G.cliqueNum`.
- `SimpleGraph.not_exists_pathNumber_bound_without_pathGraph`, `SimpleGraph.not_exists_pathNumber_bound_without_clique`, `SimpleGraph.not_exists_pathNumber_bound_without_biclique`: sharpness witnesses via `pathGraph n`, `completeGraph (Fin n)`, and `completeBipartiteGraph (Fin n) (Fin n)`.

**Literature-linked results**

- *theorem, close match* — Proves the Galvin-Rival-Sands theorem bounding path order in graphs excluding an induced path, a clique, and an induced biclique, together with sharpness counterexamples when any of the three obstructions is omitted. (5 declarations; Gyárfás 1987; Kühn & Osthus 2004)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Gyárfás 1987](https://doi.org/10.4064/am-19-3-4-413-441), *Problems from the world surrounding perfect graphs*; [Kühn & Osthus 2004](https://doi.org/10.1007/s00493-004-0017-8), *Induced Subdivisions In K s,s -Free Graphs of Large Average Degree*


### Forest Embeddings and the Multicolour Gyárfás–Sumner Conjecture

`PaperLib.Combinatorics.HereditaryGraph.GyarfasSumner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/GyarfasSumner.lean) · 61 public theorems · 10 definitions · 860 lines

Flags: states conjecture(s)

This module extends the $\chi$-boundedness foundations of `PaperLib.Combinatorics.HereditaryGraph.ChiBounded` with forest-to-tree induced embeddings, forest and clique-bound reformulations of `SimpleGraph.GyarfasSumnerConjecture`, monochromatic induced-subgraph freeness for `SimpleGraph.EdgeLabeling`, and the canonical open multicolour Gyárfás–Sumner conjecture (`SimpleGraph.GyarfasSumnerMulticolourConjecture`).

**Main declarations**

- **Forest-to-tree induced embeddings**: `SimpleGraph.IsAcyclic.exists_isTree_option_isIndContained`, `SimpleGraph.IsAcyclic.exists_isTree_isIndContained`, `SimpleGraph.IsAcyclic.exists_isTree_isIndContained_two_le`, `SimpleGraph.exists_isTree_forall_isIndContained_of_isAcyclic`.
- **Forest equivalences for the Gyárfás–Sumner Conjecture**: `SimpleGraph.gyarfasSumnerConjecture_iff_isAcyclic`, `SimpleGraph.gyarfasSumnerConjecture_iff_forall_cliqueFree`, `SimpleGraph.GyarfasSumnerConjecture.isChiBoundedFor_of_isAcyclic`, `SimpleGraph.GyarfasSumnerConjecture.exists_chromaticNumber_le_of_isAcyclic`.
- **Monochromatic induced-subgraph freeness for edge labelings**: `SimpleGraph.EdgeLabeling.induce`, `SimpleGraph.EdgeLabeling.induce_def`, `SimpleGraph.EdgeLabeling.get_induce`, `SimpleGraph.EdgeLabeling.IsMonochromaticEmbedding`, `SimpleGraph.EdgeLabeling.isMonochromaticEmbedding_def`, `SimpleGraph.EdgeLabeling.HasMonochromaticIndCopy`, `SimpleGraph.EdgeLabeling.hasMonochromaticIndCopy_def`, `SimpleGraph.EdgeLabeling.IsMonochromaticIndFree`, `SimpleGraph.EdgeLabeling.isMonochromaticIndFree_def`, `SimpleGraph.EdgeLabeling.isMonochromaticIndFree_iff`, `SimpleGraph.EdgeLabeling.IsMonochromaticIndFree.mono_right`, `SimpleGraph.EdgeLabeling.IsMonochromaticIndFree.induce`, `SimpleGraph.EdgeLabeling.isMonochromaticIndFree_congr`.
- **Multicolour Gyárfás–Sumner Conjecture**: `SimpleGraph.GyarfasSumnerMulticolourConjectureAt`, `SimpleGraph.gyarfasSumnerMulticolourConjectureAt_def`, `SimpleGraph.gyarfasSumnerMulticolourConjectureAt_zero`, `SimpleGraph.gyarfasSumnerMulticolourConjectureAt_one_iff`, `SimpleGraph.GyarfasSumnerMulticolourConjectureAt.anti`, `SimpleGraph.gyarfasSumnerMulticolourConjectureAt_iff_isTree`, `SimpleGraph.GyarfasSumnerMulticolourConjectureAt.exists_chromaticNumber_le`, `SimpleGraph.GyarfasSumnerMulticolourConjectureAt.exists_chromaticNumber_le_of_card_le`, `SimpleGraph.GyarfasSumnerMulticolourConjectureAt.exists_chromaticNumber_le_of_forall_isAcyclic`, `SimpleGraph.GyarfasSumnerMulticolourConjecture`, `SimpleGraph.gyarfasSumnerMulticolourConjecture_def`, `SimpleGraph.GyarfasSumnerMulticolourConjecture.at`, `SimpleGraph.GyarfasSumnerMulticolourConjecture.gyarfasSumnerConjecture`, `SimpleGraph.GyarfasSumnerMulticolourConjecture.exists_chromaticNumber_le`.
- **Nontrivial positive and negative witnesses**: `SimpleGraph.cycleFourAlternatingLabeling`, `SimpleGraph.cycleFourAlternatingLabeling_isMonochromaticIndFree_pathGraph_three`, `SimpleGraph.not_const_isMonochromaticIndFree_cycleGraph_four_pathGraph_three`, `SimpleGraph.exists_top_fin_three_edgeLabeling_labelGraph_pathGraph_three_and_free`.

**Literature-linked results**

- *conjecture, close match* — Formulates the open multicolour Gyárfás-Sumner conjecture at a fixed palette size t, asserting bounded chromatic number for graphs whose edges are t-colored without monochromatic induced copies of prescribed trees. (1 declaration; Gyárfás 1987; Scott & Seymour 2020)
- *conjecture, close match* — Formulates the open multicolour Gyárfás-Sumner conjecture quantified over all finite edge-color counts t. (1 declaration; Gyárfás 1987; Scott & Seymour 2020)
- *theorem, close match* — Proves equivalence between tree-indexed and forest-indexed formulations of the Gyárfás-Sumner conjecture, reduction of single-color specialization from the multicolour conjecture, and finite edge-colored witness constructions. (61 declarations; Gyárfás 1987; Scott & Seymour 2020; Gyárfás, Szemerédi & Tuza 1980)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Gyárfás 1987](https://doi.org/10.4064/am-19-3-4-413-441), *Problems from the world surrounding perfect graphs*; [Scott & Seymour 2020](https://doi.org/10.1002/jgt.22601), *A survey of χ-boundedness*; [Gyárfás, Szemerédi & Tuza 1980](https://doi.org/10.1016/0012-365x(80)90230-7), *Induced subtrees in graphs of large chromatic number*


### Implicit Representations, Universal Chain Graphs, and Small Graph Classes

`PaperLib.Combinatorics.HereditaryGraph.ImplicitRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/ImplicitRepresentation.lean) · 51 public theorems · 10 definitions · 1,100 lines

Flags: states conjecture(s)

Foundations for implicit graph representations, locally bounded covering criteria for implicit representations, the universal chain graph $Z_n$, two-sided factorial speed, and small graph classes under standard Lean axioms.

**Main declarations**

- **Graph-complement classes & implicit representations**: `SimpleGraph.GraphClass.graphCompl`, `SimpleGraph.IsGraphClass.graphCompl`, `SimpleGraph.IsHereditaryGraphClass.graphCompl`, `SimpleGraph.AdmitsImplicitRepresentation`, `SimpleGraph.admitsImplicitRepresentation_iff_exists_injective_irrefl`, `SimpleGraph.admitsImplicitRepresentation_iff_exists_finite_type_code`, `SimpleGraph.admitsImplicitRepresentation_of_finite_type_code`, `SimpleGraph.AdmitsImplicitRepresentation.hasAtMostFactorialSpeed`, `SimpleGraph.AdmitsImplicitRepresentation.mono`, `SimpleGraph.AdmitsImplicitRepresentation.union`, `SimpleGraph.AdmitsImplicitRepresentation.graphCompl`, `SimpleGraph.admitsImplicitRepresentation_graphCompl_iff`, `SimpleGraph.admitsImplicitRepresentation_cliqueOrIndepClass`, `SimpleGraph.not_admitsImplicitRepresentation_univ`.
- **Locally bounded covering & connected-component criteria**: `SimpleGraph.admitsImplicitRepresentation_of_locallyBoundedCovering`, `SimpleGraph.admitsImplicitRepresentation_of_partition_covering`, `SimpleGraph.admitsImplicitRepresentation_of_connectedComponents`, `SimpleGraph.IsHereditaryGraphClass.admitsImplicitRepresentation_iff_connected`.
- **Universal chain graph $Z_n$ & chain-graph implicit representation**: `SimpleGraph.universalChainGraph`, `SimpleGraph.universalChainGraphSwapIso`, `SimpleGraph.isChainGraph_universalChainGraph`, `SimpleGraph.IsChainGraph.nonempty_embedding_universalChainGraph`, `SimpleGraph.admitsImplicitRepresentation_chainGraphClass`.
- **Two-sided factorial speed & small graph classes**: `SimpleGraph.HasAtLeastFactorialSpeed`, `SimpleGraph.IsFactorialGraphClass`, `SimpleGraph.hasAtLeastFactorialSpeed_chainGraphClass`, `SimpleGraph.isFactorialGraphClass_chainGraphClass`, `SimpleGraph.not_hasAtLeastFactorialSpeed_cliqueOrIndepClass`, `SimpleGraph.IsSmallGraphClass`, `SimpleGraph.IsSmallGraphClass.hasAtMostFactorialSpeed`, `SimpleGraph.isSmallGraphClass_cliqueOrIndepClass`, `SimpleGraph.not_isSmallGraphClass_univ`, `SimpleGraph.HypercubeSubgraphSmallConjecture`, `SimpleGraph.isHereditaryGraphClass_hypercubeSubgraphClass`, `SimpleGraph.HypercubeSubgraphSmallConjecture.hasAtMostFactorialSpeed`.

**Literature-linked results**

- *conjecture, close match* — States the open conjecture that the hereditary class of induced subgraphs of hypercubes is a small graph class of growth at most n! c^n. (1 declaration; Kannan, Naor & Rudich 1992; Bonnet, Kim, Thomassé & Watrigant 2020)
- *theorem, close match* — Proves that every hereditary class admitting an implicit representation has at most factorial speed, establishes closure properties of factorial and small classes, and shows that smallness of hypercube induced subgraphs implies at most factorial speed. (51 declarations; Kannan, Naor & Rudich 1992; Balogh, Bollobás & Weinreich 2000; Scheinerman & Zito 1994)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Kannan, Naor & Rudich 1992](https://doi.org/10.1137/0405049), *Implicit Representation of Graphs*; [Bonnet, Kim, Thomassé & Watrigant 2020](https://doi.org/10.1109/focs46700.2020.00062), *Twin-width I: Tractable FO Model Checking*; [Balogh, Bollobás & Weinreich 2000](https://doi.org/10.1006/jctb.2000.1952), *The Speed of Hereditary Properties of Graphs*; [Scheinerman & Zito 1994](https://doi.org/10.1006/jctb.1994.1027), *On the Size of Hereditary Classes of Graphs*


### Monogenic Bipartite Graph Classes and Labeled Speed Thresholds

`PaperLib.Combinatorics.HereditaryGraph.MonogenicBipartiteSpeed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/MonogenicBipartiteSpeed.lean) · 30 public theorems · 11 definitions · 1,148 lines

Foundations for the labeled speed of monogenic hereditary classes of bipartite graphs $\mathcal{B} \cap \mathrm{Free}(H)$ obtained by forbidding a single graph $H$ as an induced subgraph within the class of bipartite graphs:

1. **Three-arm subdivided stars (`SimpleGraph.subdividedThreeStar`)**: the tree $S_{i,j,k}$ on `Option (Fin i ⊕ Fin j ⊕ Fin k)` obtained by attaching three induced paths of vertex sizes `i`, `j`, and `k` at their initial vertices to a central vertex `none`, together with decidable adjacency, `@[simp]` adjacency characterizations, induced monotonicity embeddings, and proofs that every $S_{i,j,k}$ is a tree, acyclic, and bipartite under standard Lean axioms.
2. **Maximal factorial monogenic bipartite classes**: unconditional proofs under standard Lean axioms of the Lozin–Allen theorem that $S_{1,2,3}$-free bipartite graphs have at most factorial speed (`SimpleGraph.hasAtMostFactorialSpeed_skewStarFreeBipartite`), the Lozin–Zamaraev theorem that $P_7$-free bipartite graphs have at most factorial speed (`SimpleGraph.hasAtMostFactorialSpeed_p7FreeBipartite`), and their induced-subgraph monotonicity corollaries (`SimpleGraph.hasAtMostFactorialSpeed_of_bipartite_isIndContained_skewStar` and `SimpleGraph.hasAtMostFactorialSpeed_of_bipartite_isIndContained_pathSeven`).
3. **High-girth dense bipartite graphs & superfactorial lower bounds (standard Lean axioms)**: probabilistic alteration on balanced bipartite edge sets producing finite balanced bipartite graphs of arbitrarily large extended girth and superlinear edge density (`SimpleGraph.exists_bipartite_egirth_ge_and_card_edgeFinset_ge`), together with superfactorial lower bounds for `{G | G.IsBipartite ∧ G.IsInducedSubgraphFree H}` whenever `H` has a cycle (`SimpleGraph.not_hasAtMostFactorialSpeed_bipartiteFree_of_not_isAcyclic`) or every bipartition of `H` has a cycle in its bipartite complement (`SimpleGraph.not_hasAtMostFactorialSpeed_bipartiteFree_of_forall_bipartiteCompl_not_isAcyclic` ).
4. **Unconditional base cases & hypothesis sharpness (standard Lean axioms)**: unconditional proofs that $P_4$-free bipartite graphs (`SimpleGraph.hasAtMostFactorialSpeed_p4FreeBipartite`) and $2K_2$-free bipartite graphs (`SimpleGraph.hasAtMostFactorialSpeed_twoK2FreeBipartite`) have at most factorial speed, paired with co-bipartite superfactorial lower bounds showing that dropping `G.IsBipartite` from either $S_{1,2,3}$-freeness or $P_7$-freeness fails (`SimpleGraph.not_hasAtMostFactorialSpeed_skewStarFree`, `SimpleGraph.not_hasAtMostFactorialSpeed_p7Free`).

**Main declarations**

- `SimpleGraph.subdividedThreeStar`, `SimpleGraph.subdividedThreeStar_def`, `SimpleGraph.instDecidableRelSubdividedThreeStarAdj`, `SimpleGraph.pathGraphEmbeddingOfLe`, `SimpleGraph.subdividedThreeStarEmbeddingOfLe`, `SimpleGraph.isTree_subdividedThreeStar`, `SimpleGraph.isAcyclic_subdividedThreeStar`, `SimpleGraph.isBipartite_subdividedThreeStar`.
- `SimpleGraph.hasAtMostFactorialSpeed_skewStarFreeBipartite`, `SimpleGraph.hasAtMostFactorialSpeed_p7FreeBipartite`, `SimpleGraph.hasAtMostFactorialSpeed_of_bipartite_isIndContained_skewStar`, `SimpleGraph.hasAtMostFactorialSpeed_of_bipartite_isIndContained_pathSeven`.
- `SimpleGraph.exists_bipartite_egirth_ge_and_card_edgeFinset_ge`, `SimpleGraph.not_hasAtMostFactorialSpeed_bipartiteFree_of_not_isAcyclic`, `SimpleGraph.not_hasAtMostFactorialSpeed_bipartiteFree_of_forall_bipartiteCompl_not_isAcyclic`, `SimpleGraph.not_hasAtMostFactorialSpeed_c4FreeBipartite`.
- `SimpleGraph.hasAtMostFactorialSpeed_p4FreeBipartite`, `SimpleGraph.hasAtMostFactorialSpeed_twoK2FreeBipartite`, `SimpleGraph.not_hasAtMostFactorialSpeed_skewStarFree`, `SimpleGraph.not_hasAtMostFactorialSpeed_p7Free`.

**Literature-linked results**

- *theorem, close match* — Proves unconditionally under standard Lean axioms the Lozin-Zamaraev (Eur. J. Comb. 65 (2017), 143-153, Theorem 1) theorem that P_7-free bipartite graphs have at most factorial speed. (1 declaration; Lozin & Zamaraev 2015; Balogh, Bollobás & Weinreich 2000)
- *theorem, close match* — Proves from the P_7-free bipartite speed theorem that H-free bipartite graphs have at most factorial speed whenever H is an induced subgraph of P_7. (1 declaration; Lozin & Zamaraev 2015; Balogh, Bollobás & Weinreich 2000)
- *theorem, close match* — Proves factorial speed for skew-star-free, P_4-free, and 2K_2-free bipartite classes and superfactorial lower bounds via high-girth dense bipartite graphs when H or its bipartite complement contains a cycle. (28 declarations; Lozin 2002; Balogh, Bollobás & Weinreich 2000; Scheinerman & Zito 1994)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Lozin 2002](https://doi.org/10.1016/s0012-365x(01)00471-x), *Bipartite graphs without a skew star*; [Balogh, Bollobás & Weinreich 2000](https://doi.org/10.1006/jctb.2000.1952), *The Speed of Hereditary Properties of Graphs*; [Lozin & Zamaraev 2015](https://doi.org/10.1002/jgt.21799), *Boundary properties of factorial classes of graphs*; [Scheinerman & Zito 1994](https://doi.org/10.1006/jctb.1994.1027), *On the Size of Hereditary Classes of Graphs*


### Bicoloured Subgraphs, Monochromatic Clique Covers, and the Multicolour $p$-Split Theorem

`PaperLib.Combinatorics.HereditaryGraph.MulticolourSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/MulticolourSplit.lean) · 73 public theorems · 8 definitions · 1,270 lines

Flags: 1 formalization caveat

This module develops reusable theory of bicoloured induced subgraphs in edge-labeled complete graphs, monochromatic cliques and clique covers, complete-multipartite reductions to disjoint unions of cliques $n K_l$, multicolour Ramsey and bipartite Ramsey extraction, and the multicolour Chudnovsky–Scott–Seymour $p$-split theorem (arising from Chudnovsky–Scott–Seymour, *Excluding pairs of graphs*, JCTB 2014).

**Main declarations**

- **Bicoloured induced copies in edge-labeled complete graphs**: `SimpleGraph.EdgeLabeling.induceTop`, `SimpleGraph.EdgeLabeling.IsBicolouredEmbedding`, `SimpleGraph.EdgeLabeling.HasBicolouredIndCopy`, `SimpleGraph.EdgeLabeling.IsBicolouredIndFree`, `SimpleGraph.EdgeLabeling.toComplLabelGraph`, `SimpleGraph.EdgeLabeling.hasBicolouredIndCopy_iff_hasMonochromaticIndCopy_toComplLabelGraph`, `SimpleGraph.EdgeLabeling.isBicolouredIndFree_iff_not_hasMonochromaticIndCopy_toComplLabelGraph`.
- **Monochromatic cliques and covers**: `SimpleGraph.EdgeLabeling.IsMonochromaticClique`, `SimpleGraph.EdgeLabeling.HasMonochromaticCliqueCoverLE`, `SimpleGraph.EdgeLabeling.maxMonochromaticCliqueNum`, `SimpleGraph.EdgeLabeling.HasMonochromaticCliqueCoverLE.of_colorable_compl_labelGraph`, `SimpleGraph.EdgeLabeling.HasMonochromaticCliqueCoverLE.natCard_le_mul_maxMonochromaticCliqueNum`, `SimpleGraph.EdgeLabeling.hasMonochromaticCliqueCoverLE_fin_two_iff_hasCochromaticNumberLE`.
- **Complete multipartite graphs and `disjCliques`**: `SimpleGraph.IsCompleteMultipartite.compl_isIndContained_disjCliques`, `SimpleGraph.EdgeLabeling.IsBicolouredIndFree.disjCliques_of_isCompleteMultipartite`.
- **Multicolour Ramsey, bipartite Ramsey, and `disjCliques` reduction**: `SimpleGraph.exists_multicolour_ramsey_clique`, `SimpleGraph.exists_bipartite_ramsey_rect`, `SimpleGraph.exists_disjCliques_free_labelGraph_of_bicoloured_free`.
- **Multicolour Chudnovsky–Scott–Seymour $p$-split theorem**: `SimpleGraph.exists_multicolour_split_of_bicoloured_disjCliques_free`, `SimpleGraph.hasMonochromaticCliqueCoverLE_of_multicolour_split`.
- **Nontrivial positive and negative witnesses**: `SimpleGraph.isBicolouredIndFree_cycleGraph_four_disjCliques_two_two`, `SimpleGraph.not_isBicolouredIndFree_cycleGraph_four_disjCliques_two_two_swap`, `SimpleGraph.hasMonochromaticCliqueCoverLE_two_pathGraph_three`, `SimpleGraph.not_hasMonochromaticCliqueCoverLE_one_pathGraph_three`, `SimpleGraph.maxMonochromaticCliqueNum_toTopEdgeLabeling_pathGraph_three`.

**Literature-linked results**

- *theorem, close match* — Establishes basic functoriality of bicoloured embeddings, equivalence with split and cochromatic decompositions in two colors, and Ramsey-type bounds on monochromatic clique covers. (73 declarations; Erdős, Gimbel & Kratsch 1991; Maffray & Preissmann 1994; Chudnovsky, Robertson, Seymour & Thomas 2006)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Erdős, Gimbel & Kratsch 1991](https://doi.org/10.1002/jgt.3190150604), *Some extremal results in cochromatic and dichromatic theory*; [Eschen & Wang 2013](https://doi.org/10.1016/j.dam.2013.08.011), *Algorithms for unipolar and generalized split graphs*; [Maffray & Preissmann 1994](https://doi.org/10.1016/0166-218x(94)00022-0), *Linear recognition of pseudo-split graphs*; [Chudnovsky, Robertson, Seymour & Thomas 2006](https://doi.org/10.4007/annals.2006.164.51), *The strong perfect graph theorem*


### Near-Optimal Colourability, Comparable Vertices, Linear Forests, and Paw-Free Graphs

`PaperLib.Combinatorics.HereditaryGraph.NearOptimal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/NearOptimal.lean) · 92 public theorems · 13 definitions · 1,435 lines

Reusable infrastructure for near-optimal colourability of hereditary graph classes, the Lovász $\vartheta$-function ceiling reduction, comparable-vertex deletion, linear forests, Wagon's $\binom{\omega + 1}{2}$ bound on $2K_2$-free graphs, and Olariu's characterization of paw-free graphs on canonical Mathlib `SimpleGraph` carriers.

**Main declarations**

- `SimpleGraph.IsChiBoundedClassWith`, `SimpleGraph.IsChiBoundedClass`, `SimpleGraph.IsNearOptimalColorableWith`, `SimpleGraph.IsNearOptimalColorable`, `SimpleGraph.IsNearOptimalColorableForWith`, `SimpleGraph.IsNearOptimalColorableFor`, `SimpleGraph.FreePairGraphClass`, `SimpleGraph.isNearOptimalColorable_iff_exists_forall_cliqueNum_ge`, `SimpleGraph.isChiBoundedFor_iff_forall_completeGraph_isNearOptimalColorable`, `SimpleGraph.gyarfasSumnerConjecture_iff_forall_isAcyclic`.
- `SimpleGraph.chromaticNumber_eq_natCeil_lovaszTheta_compl_of_max_bound`, `SimpleGraph.cliqueNum_le_of_lovaszTheta_compl_le`, `SimpleGraph.IsPerfect.lovaszTheta_compl_eq_chromaticNumber`, `SimpleGraph.IsPerfect.lovaszTheta_compl_eq_cliqueNum`.
- `SimpleGraph.AreComparable`, `SimpleGraph.not_adj_of_neighborSet_subset`, `SimpleGraph.chromaticNumber_induce_compl_singleton_of_neighborSet_subset`, `SimpleGraph.cliqueNum_induce_compl_singleton_of_neighborSet_subset`, `SimpleGraph.exists_induce_no_comparable_chromaticNumber_cliqueNum`.
- `SimpleGraph.IsLinearForest`, `SimpleGraph.isLinearForest_iff_isAcyclic_and_isClawFree`, `SimpleGraph.isLinearForest_iff_forall_connectedComponent_iso_pathGraph`, `SimpleGraph.tfae_isLinearForest`, `SimpleGraph.exists_cycleGraph_embedding_of_not_isAcyclic`.
- `SimpleGraph.colorable_choose_add_one_two_of_twoK2Graph_free`, `SimpleGraph.chromaticNumber_le_choose_cliqueNum_add_one_of_twoK2Graph_free`, `SimpleGraph.isChiBoundedForWith_twoK2Graph`, `SimpleGraph.isChiBoundedFor_twoK2Graph`.
- `SimpleGraph.IsCompleteMultipartite.isPerfect`, `SimpleGraph.pawGraphIsoJoinSumPathGraph`, `SimpleGraph.Connected.isInducedSubgraphFree_pawGraph_iff`, `SimpleGraph.isInducedSubgraphFree_pawGraph_iff_forall_connectedComponent`, `SimpleGraph.isNearOptimalColorable_pawGraph_iff_cliqueThree`.

**Literature-linked results**

- *theorem, close match* — Proves closure properties of near-optimal colorability under join and disjoint union, optimal coloring of P_4-free and paw-free classes via Olariu's structural characterization, and forbidden-pair criteria. (92 declarations; Schiermeyer & Randerath 2019; Chudnovsky, Robertson, Seymour & Thomas 2006; Gyárfás 1987)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Schiermeyer & Randerath 2019](https://doi.org/10.1007/s00373-018-1999-0), *Polynomial χ-Binding Functions and Forbidden Induced Subgraphs: A Survey*; [Chudnovsky, Robertson, Seymour & Thomas 2006](https://doi.org/10.4007/annals.2006.164.51), *The strong perfect graph theorem*; [Gyárfás 1987](https://doi.org/10.4064/am-19-3-4-413-441), *Problems from the world surrounding perfect graphs*


### The $(P_5, \mathrm{kite})$-Free Class, $\chi$-Binding Functions, and Tightness

`PaperLib.Combinatorics.HereditaryGraph.P5Kite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/P5Kite.lean) · 45 public theorems · 13 definitions · 921 lines

Flags: states conjecture(s)

This module defines the $P_4$-apex **kite graph** `SimpleGraph.kiteGraphP4`, the disjoint union `SimpleGraph.c5PlusK1Graph` ($C_5 + K_1$), the class-level $\chi$-binding predicates `SimpleGraph.IsChiBoundedClassWith`, `SimpleGraph.IsChiBindingFunction`, and `SimpleGraph.IsChiBoundedClass` on `SimpleGraph.GraphClass`, the `(P_5, kite)`-free and reduced `(2K_2, K_3 + K_1, C_5 + K_1)`-free hereditary graph classes, and the open conjecture `SimpleGraph.P5KiteChiBoundConjecture` ($\chi(G) \le \lfloor 3\omega(G)/2 \rfloor$). It also verifies canonical embeddings, hereditary closure, and unconditional tightness on $\overline{n C_5}$ and $\overline{n C_5} \vee K_1$.

**Main declarations**

- `SimpleGraph.kiteGraphP4`, `SimpleGraph.kiteGraphP4_adj`, `SimpleGraph.kiteGraphP4Embedding`, `SimpleGraph.pathGraphFourEmbeddingKiteGraphP4`, `SimpleGraph.diamondGraphEmbeddingKiteGraphP4`, `SimpleGraph.kiteGraphP4_free_iff`
- `SimpleGraph.c5PlusK1Graph`, `SimpleGraph.c5PlusK1Graph_def`, `SimpleGraph.c5PlusK1GraphEmbedding`
- `SimpleGraph.IsChiBindingFunction`, `SimpleGraph.isChiBindingFunction_def`, `SimpleGraph.HasChiBindingFunction`, `SimpleGraph.hasChiBindingFunction_def`, `SimpleGraph.p5KiteGraphClass`, `SimpleGraph.reducedP5KiteGraphClass`, `SimpleGraph.isHereditaryGraphClass_p5KiteGraphClass`, `SimpleGraph.isHereditaryGraphClass_reducedP5KiteGraphClass`, `SimpleGraph.isInducedSubgraphFree_twoK2_and_k3PlusP1_imp_p5Kite`
- `SimpleGraph.P5KiteChiBoundConjecture`, `SimpleGraph.p5KiteChiBoundConjecture_def`, `SimpleGraph.p5KiteChiBoundConjecture_iff`
- `SimpleGraph.sumCycleFive`, `SimpleGraph.complSumCycleFive`, `SimpleGraph.p5KiteGraphClass_complSumCycleFive`, `SimpleGraph.cliqueNum_complSumCycleFive`, `SimpleGraph.chromaticNumber_complSumCycleFive`, `SimpleGraph.p5KiteGraphClass_complSumCycleFiveJoinUnit`, `SimpleGraph.cliqueNum_complSumCycleFiveJoinUnit`, `SimpleGraph.chromaticNumber_complSumCycleFiveJoinUnit`

**Literature-linked results**

- *conjecture, close match* — Formulates the open (P_5, kite)-free χ-bound conjecture asserting that every finite (P_5, kite)-free graph has chromatic number at most floor(3 omega(G) / 2). (1 declaration; Schiermeyer & Randerath 2019; Brause, Randerath, Schiermeyer & Vumar 2018)
- *theorem, close match* — Establishes containment between the reduced class and the (P_5, kite)-free class, embedding properties of P_4 and diamond into the kite, and exact clique and chromatic numbers on C_5-complement sharpness witnesses. (45 declarations; Schiermeyer & Randerath 2019; Brause, Randerath, Schiermeyer & Vumar 2018)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Schiermeyer & Randerath 2019](https://doi.org/10.1007/s00373-018-1999-0), *Polynomial χ-Binding Functions and Forbidden Induced Subgraphs: A Survey*; [Brause, Randerath, Schiermeyer & Vumar 2018](https://doi.org/10.1016/j.dam.2018.09.030), *On the chromatic number of 2K2-free graphs*


### Brause–Geißer $\chi$-Binding Reduction for $(P_5, \mathrm{kite})$-Free Graphs

`PaperLib.Combinatorics.HereditaryGraph.P5KiteReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/P5KiteReduction.lean) · 7 public theorems · 0 definitions · 1,004 lines

This module develops base cases, sharpness witnesses, and the complete constructive proof (under standard Lean axioms) of the **Brause–Geißer $\chi$-binding reduction theorem** (2021) on Mathlib `SimpleGraph` carriers:

1. **Base cases and sharpness witnesses**:
- `PaperLib.SimpleGraph.colorable_one_of_cliqueFree_two`: every finite `(P_5, kite, K_2)`-free graph is `1`-colorable.
- `PaperLib.SimpleGraph.p5KiteGraphClass_twoK2Graph`: `twoK2Graph` belongs to `p5KiteGraphClass` while lying strictly outside `reducedP5KiteGraphClass`, showing that `(P_5, kite)`-freeness is strictly broader than `(2K_2, K_3 + K_1, C_5 + K_1)`-freeness.
- `PaperLib.SimpleGraph.not_isChiBindingFunction_reducedP5Kite_id`: `(cycleGraph 5)` is `(2K_2, K_3 + K_1, C_5 + K_1)`-free with `ω = 2 < 3 = χ`, refuting the identity function `id` as a $\chi$-binding function on either class.
2. **Brause–Geißer $\chi$-binding reduction theorem and corollaries**:
- `PaperLib.SimpleGraph.isChiBindingFunction_p5Kite_of_reducedP5Kite`: every $\chi$-binding function `f` for the class `reducedP5KiteGraphClass` of `(2K_2, K_3 + K_1, C_5 + K_1)`-free graphs is also a $\chi$-binding function for the class `p5KiteGraphClass` of `(P_5, kite)`-free graphs (Brause–Geißer, *On graphs without an induced path on 5 vertices and without an induced dart or kite*, Extended Abstracts of EUROCOMB 2021, *Trends in Mathematics* 14 (2021), 311–317).
- `PaperLib.SimpleGraph.colorable_of_p5KiteGraphClass_of_chiBindingFunction` and `PaperLib.SimpleGraph.chromaticNumber_le_of_p5KiteGraphClass_of_chiBindingFunction`: direct universe-polymorphic elimination for finite `(P_5, kite)`-free graphs.

**Main declarations**

- `PaperLib.SimpleGraph.colorable_one_of_cliqueFree_two`
- `PaperLib.SimpleGraph.p5KiteGraphClass_twoK2Graph`
- `PaperLib.SimpleGraph.not_reducedP5KiteGraphClass_twoK2Graph`
- `PaperLib.SimpleGraph.not_isChiBindingFunction_reducedP5Kite_id`
- `PaperLib.SimpleGraph.isChiBindingFunction_p5Kite_of_reducedP5Kite`
- `PaperLib.SimpleGraph.colorable_of_p5KiteGraphClass_of_chiBindingFunction`, `PaperLib.SimpleGraph.chromaticNumber_le_of_p5KiteGraphClass_of_chiBindingFunction`

**Literature-linked results**

- *theorem, close match* — Proves the Brause-Geißer reduction theorem that every χ-binding function for (2K_2, K_3 + K_1, C_5 + K_1)-free graphs is also a χ-binding function for (P_5, kite)-free graphs. (1 declaration; Brause, Randerath, Schiermeyer & Vumar 2018; Schiermeyer & Randerath 2019)
- *theorem, close match* — Deduces chromatic-number and k-colorability bounds on (P_5, kite)-free graphs from any χ-binding function on the reduced class via the Brause-Geißer reduction theorem. (2 declarations; Brause, Randerath, Schiermeyer & Vumar 2018; Schiermeyer & Randerath 2019)
- *theorem, close match* — Proves base 1-colorability of K_2-free graphs, separation of the (P_5, kite)-free and reduced classes by 2K_2, and failure of the identity function as a χ-binding function on the reduced class. (4 declarations; Brause, Randerath, Schiermeyer & Vumar 2018; Schiermeyer & Randerath 2019)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Brause, Randerath, Schiermeyer & Vumar 2018](https://doi.org/10.1016/j.dam.2018.09.030), *On the chromatic number of 2K2-free graphs*; [Schiermeyer & Randerath 2019](https://doi.org/10.1007/s00373-018-1999-0), *Polynomial χ-Binding Functions and Forbidden Induced Subgraphs: A Survey*


### Layered Grid Patterns and Pattern-Free Graph Classes

`PaperLib.Combinatorics.HereditaryGraph.Pattern` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/Pattern.lean) · 81 public theorems · 16 definitions · 888 lines

Reusable foundations for Duron–Mählmann–Toruńczyk layered `(m, r)`-patterns on `Fin m × Fin r` and `(m, r)`-pattern-free simple graphs and hereditary graph classes: vertical layers `patternLayer`, horizontal rows `patternRow`, half-graph and consecutive-layer pattern relations (`IsHalfGraphRel`, `IsPatternLayerRel`), `(m, r)`-patterns (`IsPattern`), pattern-freeness on graphs and graph classes (`IsPatternFreeAt`, `IsPatternFree`, `GraphClass.IsPatternFreeAt`, `GraphClass.IsPatternFree`), complement duality, sub-pattern pullbacks along row order embeddings and contiguous layer slices, graph-age pattern-freeness reduction, consecutive-layer non-degeneracy, half-graph row-slice nesting and neighborhood-difference bounds, and canonical matching-pattern and homogeneous-class benchmarks.

**Main declarations**

- **Layers, rows & pattern relations**: `SimpleGraph.patternLayer`, `SimpleGraph.patternRow`, `SimpleGraph.patternAdjBetween`, `SimpleGraph.IsHalfGraphRel`, `SimpleGraph.IsPatternLayerRel`, `SimpleGraph.isPatternLayerRel_iff_six`, `SimpleGraph.natAbs_sub_gt_one_iff`.
- **`(m, r)`-patterns & pattern-freeness**: `SimpleGraph.IsPattern`, `SimpleGraph.IsPatternFreeAt`, `SimpleGraph.IsPatternFree`, `SimpleGraph.GraphClass.IsPatternFreeAt`, `SimpleGraph.GraphClass.IsPatternFree`.
- **Closure, sub-pattern restriction & age reduction**: `SimpleGraph.IsHalfGraphRel.not`, `SimpleGraph.IsPatternLayerRel.not`, `SimpleGraph.IsPattern.compl`, `SimpleGraph.isPattern_compl_iff`, `SimpleGraph.isPatternFreeAt_compl_iff`, `SimpleGraph.isPatternFree_compl_iff`, `SimpleGraph.subpattern`, `SimpleGraph.subpatternEmbedding`, `SimpleGraph.IsPattern.subpattern`, `SimpleGraph.subpatternRows`, `SimpleGraph.subpatternRowsEmbedding`, `SimpleGraph.IsPattern.subpatternRows`, `SimpleGraph.IsPatternFreeAt.mono`, `SimpleGraph.IsPatternFreeAt.of_embedding`, `SimpleGraph.IsPatternFreeAt.induce`, `SimpleGraph.Iso.isPatternFreeAt_iff`, `SimpleGraph.isHereditaryGraphClass_isPatternFreeAt`, `SimpleGraph.age_isPatternFreeAt_iff`, `SimpleGraph.age_isPatternFree_iff`.
- **Consecutive-layer non-degeneracy & half-graph nesting**: `SimpleGraph.IsPatternLayerRel.exists_true_and_exists_false`, `SimpleGraph.IsPattern.not_isCompleteBetween_of_succ`, `SimpleGraph.IsPattern.not_isAntiCompleteBetween_of_succ`, `SimpleGraph.IsPatternLayerRel.isHalfGraphRel_of_subset`, `SimpleGraph.IsPattern.isHalfGraphRel_of_neighborSet_subset`, `SimpleGraph.rowSlice`, `SimpleGraph.IsHalfGraphRel.rowSlice_injective`, `SimpleGraph.IsHalfGraphRel.rowSlice_subset_total`, `SimpleGraph.IsHalfGraphRel.exists_rowSlice_sdiff_card_ge`, `SimpleGraph.IsHalfGraphRel.exists_rowSlice_sdiff_card_ge_of_le`, `SimpleGraph.IsHalfGraphRel.exists_neighborSet_inter_patternLayer_sdiff_natCard_ge`.
- **Benchmarks**: `SimpleGraph.matchingPattern`, `SimpleGraph.isPattern_matchingPattern`, `SimpleGraph.isPatternFreeAt_top_two_two`, `SimpleGraph.isPatternFreeAt_bot_two_two`, `SimpleGraph.isPatternFreeAt_cliqueOrIndepClass`, `SimpleGraph.isPatternFree_cliqueOrIndepClass`, `SimpleGraph.not_isPatternFree_univ`, `SimpleGraph.not_isPatternFreeAt_top_fin_two_one_two`, `SimpleGraph.not_isPatternFreeAt_top_fin_two_two_one`.

**Literature-linked results**

- *theorem, close match* — Establishes functoriality of subpattern and row-slice induced embeddings, complementation and hereditary closure of pattern-free classes, and separation witnesses on cliques, edgeless graphs, and universal classes. (81 declarations; Malliaris & Shelah 2013; Bonnet, Kim, Thomassé & Watrigant 2020)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Malliaris & Shelah 2013](https://doi.org/10.1090/s0002-9947-2013-05820-5), *Regularity lemmas for stable graphs*; [Bonnet, Kim, Thomassé & Watrigant 2020](https://doi.org/10.1109/focs46700.2020.00062), *Twin-width I: Tractable FO Model Checking*


### Polynomial $\chi$-Boundedness and the Esperet–Gyárfás–Sumner Conjecture for Forests

`PaperLib.Combinatorics.HereditaryGraph.PolynomialChiBounded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/PolynomialChiBounded.lean) · 10 public theorems · 4 definitions · 298 lines

Flags: states conjecture(s)

This module extends `PaperLib.Combinatorics.HereditaryGraph.ChiBounded` with polynomial $\chi$-boundedness (`SimpleGraph.IsPolyChiBoundedFor`), the open Polynomial Gyárfás–Sumner / Esperet Conjecture for forests (`SimpleGraph.EsperetForestConjecture`), and the embedding of every forest as an induced subgraph of a tree (`SimpleGraph.isIndContained_tree_of_isAcyclic`), establishing the equivalence between the tree and forest formulations of the Gyárfás–Sumner Conjecture.

**Main declarations**

- `SimpleGraph.IsPolyChiBoundedFor`, `SimpleGraph.isPolyChiBoundedFor_def`, `SimpleGraph.IsPolyChiBoundedFor.isChiBoundedFor`, `SimpleGraph.IsPolyChiBoundedFor.mono_left`, `SimpleGraph.IsPolyChiBoundedFor.congr_left`.
- `SimpleGraph.EsperetForestConjecture`, `SimpleGraph.esperetForestConjecture_def`, `SimpleGraph.EsperetForestConjecture.isPolyChiBoundedFor`, `SimpleGraph.EsperetForestConjecture.gyarfasSumnerConjecture`.
- `SimpleGraph.isIndContained_tree_of_isAcyclic`, `SimpleGraph.gyarfasSumnerConjecture_iff_forest`.
- `SimpleGraph.isPolyChiBoundedFor_top_fin_two`: $K_2$ is polynomially $\chi$-bounded.

**Literature-linked results**

- *conjecture, close match* — States Esperet's open polynomial Gyárfás-Sumner conjecture asserting that every finite forest defines a polynomially χ-bounded hereditary graph class. (1 declaration; Scott & Seymour 2020; Gyárfás 1987)
- *theorem, close match* — Proves that polynomial χ-boundedness implies χ-boundedness, induced-subgraph monotonicity, equivalence of tree and forest formulations of the Gyárfás-Sumner conjecture, and Esperet's conjecture implying Gyárfás-Sumner. (10 declarations; Scott & Seymour 2020; Gyárfás 1987)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Scott & Seymour 2020](https://doi.org/10.1002/jgt.22601), *A survey of χ-boundedness*; [Gyárfás 1987](https://doi.org/10.4064/am-19-3-4-413-441), *Problems from the world surrounding perfect graphs*; [Schiermeyer & Randerath 2019](https://doi.org/10.1007/s00373-018-1999-0), *Polynomial χ-Binding Functions and Forbidden Induced Subgraphs: A Survey*


### Kierstead–Penrice Theorem: $\chi$-Boundedness of Radius-Two Trees

`PaperLib.Combinatorics.HereditaryGraph.RadiusTwoTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/RadiusTwoTree.lean) · 10 public theorems · 0 definitions · 305 lines

This module proves the **Kierstead–Penrice theorem** (1994) for universal and general radius-two trees, together with radius-one base cases and sharpness counterexamples:

1. **Base cases and sharpness**:
- Every finite tree of radius at most $1$ embeds as an induced subgraph into `SimpleGraph.optionStarGraph (Nat.card W)` and is therefore $\chi$-bounded (`SimpleGraph.isIndContained_optionStarGraph_of_isTree_of_radius_le_one`, `SimpleGraph.isChiBoundedFor_of_isTree_of_radius_le_one`).
- Using the Mycielski construction from `PaperLib.Combinatorics.SimpleGraph.Mycielski.Coloring`, dropping acyclicity (`T.IsTree`) breaks the theorem even at radius $1$: `SimpleGraph.radius_top_fin_three_le_two` yet `SimpleGraph.not_isChiBoundedFor_top_fin_three`.
- For $T_{2,1} \cong P_5$, `cycleGraph 5` is induced-$T_{2,1}$-free and triangle-free yet not $2$-colorable, refuting the identity binding function (`SimpleGraph.isInducedSubgraphFree_radiusTwoTree_two_one_cycleGraph_five`, `SimpleGraph.not_isChiBoundedForWith_radiusTwoTree_two_one_id`).
2. **Kierstead–Penrice theorem and corollaries**:
- `SimpleGraph.isChiBoundedFor_radiusTwoTree`: every universal radius-two tree $T_{d, k}$ defines a $\chi$-bounded hereditary class (proved by induction on complete equipartite subgraph exclusion via `RadiusTwoBiclique` and `RadiusTwoTemplate`).
- `SimpleGraph.isChiBoundedFor_of_isTree_of_radius_le_two`: every finite tree of radius at most $2$ defines a $\chi$-bounded hereditary class (via the universal embedding in `PaperLib.Combinatorics.HereditaryGraph.ChiBounded`).
- `SimpleGraph.exists_monotone_chiBound_radiusTwoTree`, `SimpleGraph.exists_monotone_chiBound_of_isTree_of_radius_le_two`: monotone $\chi$-binding functions for universal and general radius-two trees.

**Main results**

- `SimpleGraph.isIndContained_optionStarGraph_of_isTree_of_radius_le_one`, `SimpleGraph.isChiBoundedFor_of_isTree_of_radius_le_one`
- `SimpleGraph.radius_top_fin_three_le_two`, `SimpleGraph.not_isChiBoundedFor_top_fin_three`
- `SimpleGraph.isInducedSubgraphFree_radiusTwoTree_two_one_cycleGraph_five`, `SimpleGraph.not_isChiBoundedForWith_radiusTwoTree_two_one_id`
- `SimpleGraph.isChiBoundedFor_radiusTwoTree`
- `SimpleGraph.isChiBoundedFor_of_isTree_of_radius_le_two`, `SimpleGraph.exists_monotone_chiBound_radiusTwoTree`, `SimpleGraph.exists_monotone_chiBound_of_isTree_of_radius_le_two`

**Literature-linked results**

- *theorem, exact match* — Proves the Kierstead-Penrice theorem that every tree of radius at most two defines a χ-bounded hereditary class with a monotone χ-binding function, along with non-χ-boundedness of K_3 and non-perfectness witnesses. (10 declarations; Kierstead & Penrice 1994; Scott & Seymour 2020)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Kierstead & Penrice 1994](https://doi.org/10.1002/jgt.3190180203), *Radius two trees specify χ-bounded classes*; [Scott & Seymour 2020](https://doi.org/10.1002/jgt.22601), *A survey of χ-boundedness*


### Long Even Cycles in Skew-Star-Free Bipartite Graphs

`PaperLib.Combinatorics.HereditaryGraph.SkewStarCycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/SkewStarCycle.lean) · 1 public theorems · 4 definitions · 732 lines

In a finite bipartite graph `(G, A, B)` containing no induced copy of the skew star $S_{1,2,3}$, any induced even cycle $C_{2k}$ of length at least $8$ ($k \ge 4$) forces two distinct vertices on the same side of the bipartition to have neighborhood symmetric difference at most $2$.

**Main declarations**

- `SimpleGraph.hasSameSideSymmDiffLE_two_of_skewStarFree_of_evenCycle_ge_eight`

**Literature-linked results**

- *theorem, close match* — Proves that any finite bipartite skew-star-free graph containing an induced even cycle of length at least 8 has two distinct same-side vertices with neighborhood symmetric difference at most 2. (1 declaration; Lozin 2002; Balogh, Bollobás & Weinreich 2000)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Lozin 2002](https://doi.org/10.1016/s0012-365x(01)00471-x), *Bipartite graphs without a skew star*; [Balogh, Bollobás & Weinreich 2000](https://doi.org/10.1006/jctb.2000.1952), *The Speed of Hereditary Properties of Graphs*


### Skew-Star-Free Bipartite Graphs with Long Induced Paths

`PaperLib.Combinatorics.HereditaryGraph.SkewStarPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/SkewStarPath.lean) · 2 public theorems · 3 definitions · 1,420 lines

Structural neighborhood-symmetric-difference bounds for finite bipartite graphs avoiding the skew star $S_{1,2,3}$ and long even induced cycles $C_{2k}$ ($k \ge 4$) that contain an induced path on at least $7$ vertices:

1. **Longest induced path of length `m ≥ 8`**: For a maximum-length induced path $P_m$ ($m \ge 8$) in a finite $(S_{1,2,3}, \{C_{2k} : k \ge 4\})$-free bipartite graph $(G, A, B)$, every vertex is either anticomplete to $P_m$, complete to the opposite-side vertices of $P_m$, or a path-twin of a vertex of $P_m$. Replacing vertices of $P_m$ by path-twins shows that either $V_1$ or $V_5$ contains false twins, or $\mathrm{symmDiffPair}(v_2, v_4) \le 2$.
2. **Induced path $P_7$**: When neither $G$ nor its bipartite complement contains $P_8$, and $G$ avoids $S_{1,2,3}$ and $C_{2k}$ ($k \ge 4$), the same attachment dichotomy holds for $P_7$ (using $P_8$-freeness of `G.bipartiteComplOn A B` to rule out $3$-vertex attachments missing an interior even vertex), again yielding two same-side vertices with symmetric difference at most $2$.

**Main declarations**

- `SimpleGraph.hasSameSideSymmDiffLE_two_of_skewStarFree_of_path_ge_eight`
- `SimpleGraph.hasSameSideSymmDiffLE_two_of_skewStarFree_of_pathSeven`

**Literature-linked results**

- *theorem, close match* — Proves that any finite bipartite skew-star-free graph containing an induced path P_7 or P_k (k >= 8) admits two distinct same-side vertices with neighborhood symmetric difference at most 2. (2 declarations; Lozin 2002; Balogh, Bollobás & Weinreich 2000)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Lozin 2002](https://doi.org/10.1016/s0012-365x(01)00471-x), *Bipartite graphs without a skew star*; [Balogh, Bollobás & Weinreich 2000](https://doi.org/10.1006/jctb.2000.1952), *The Speed of Hereditary Properties of Graphs*


### Short-Path and Skew-Star Structural Decompositions of Bipartite Graphs

`PaperLib.Combinatorics.HereditaryGraph.SkewStarShort` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/SkewStarShort.lean) · 3 public theorems · 0 definitions · 886 lines

Paper-independent structural theorems for hereditary classes of finite bipartite simple graphs forbidding short paths, cycles, or the skew star $S_{1,2,3}$, proved under standard Lean axioms:

1. **$(P_6, C_6)$-free connected co-connected bipartite graphs** (`SimpleGraph.exists_biModule_of_p6Free_c6Free`): every connected, co-connected $(P_6, C_6)$-free bipartite graph on at least $5$ vertices admits a proper nontrivial bipartite bi-module constructed from a minimal connected dominating biclique via a directed bi-join.
2. **$P_6$-free bipartite graphs containing $C_6$** (`SimpleGraph.hasSameSideSymmDiffLE_two_of_p6Free_of_c6`): every finite $P_6$-free bipartite graph containing an induced $C_6$ satisfies `SimpleGraph.HasSameSideSymmDiffLE A B 2`, via classification of vertex attachments to the $C_6$ co-matching.
3. **$(P_7, S_{1,2,3})$-free bipartite graphs containing $P_4 + P_2$** (`SimpleGraph.exists_biModule_of_p7Free_skewStarFree_of_p4PlusP2`): every finite $(P_7, S_{1,2,3})$-free bipartite graph containing a disjoint induced $P_4 + P_2$ admits a proper nontrivial bipartite bi-module obtained by extending the $P_4$ and $P_2$ to a maximal anticomplete pair of connected subgraphs.

**Main declarations**

- `SimpleGraph.exists_biModule_of_p6Free_c6Free`
- `SimpleGraph.hasSameSideSymmDiffLE_two_of_p6Free_of_c6`
- `SimpleGraph.exists_biModule_of_p7Free_skewStarFree_of_p4PlusP2`

**Literature-linked results**

- *theorem, close match* — Establishes nontrivial bipartite bi-modules and bounded same-side neighborhood symmetric difference in (P_6, C_6)-free and P_7-free skew-star-free bipartite graphs. (3 declarations; Lozin 2002; Korpelainen & Lozin 2011)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Lozin 2002](https://doi.org/10.1016/s0012-365x(01)00471-x), *Bipartite graphs without a skew star*; [Korpelainen & Lozin 2011](https://doi.org/10.1002/jgt.20528), *Bipartite induced subgraphs and well-quasi-ordering*


### Symmetric Difference and Factorial Speed of Skew-Star-Free Bipartite Graphs

`PaperLib.Combinatorics.HereditaryGraph.SkewStarSpeed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/SkewStarSpeed.lean) · 3 public theorems · 0 definitions · 266 lines

This module combines the structural decomposition theorems for $S_{1,2,3}$-free bipartite graphs (`SkewStarCycle`, `SkewStarPath`, and `SkewStarShort`) with strong induction on vertex cardinality via bipartite bi-modules (`BipartiteBiModule`) to establish that every skew-star-free bipartite graph has hereditary neighborhood symmetric difference at most `2`, and therefore that the class of skew-star-free bipartite graphs has at most factorial speed of growth (Lozin, *Discrete Mathematics* 257 (2002), 83–100; Allen, *Journal of Graph Theory* 60 (2009), 219–241).

**Main declarations**

- `SimpleGraph.hasSameSideSymmDiffLE_two_of_skewStarFree`: every finite skew-star-free bipartite graph `(G, A, B)` with `A ∪ B = Set.univ` and at least `2` vertices on one side has two distinct vertices on the same side with neighborhood symmetric difference at most `2`.
- `SimpleGraph.hasSymmDiffLE_two_of_isBipartite_skewStarFree`: every skew-star-free bipartite graph satisfies `G.HasSymmDiffLE 2`.
- `SimpleGraph.hasAtMostFactorialSpeed_skewStarFree`: the hereditary class of skew-star-free bipartite graphs has at most factorial speed of growth.

**Literature-linked results**

- *theorem, exact match* — Proves Lozin's theorem that every finite bipartite skew-star-free graph has minimum same-side symmetric difference at most 2 and hence the hereditary class of skew-star-free bipartite graphs has at most factorial speed. (3 declarations; Lozin 2002; Balogh, Bollobás & Weinreich 2000)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Lozin 2002](https://doi.org/10.1016/s0012-365x(01)00471-x), *Bipartite graphs without a skew star*; [Balogh, Bollobás & Weinreich 2000](https://doi.org/10.1006/jctb.2000.1952), *The Speed of Hereditary Properties of Graphs*


### Hereditary Graph Classes, Labeled Speed, and Locally Bounded Coverings

`PaperLib.Combinatorics.HereditaryGraph.Speed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/Speed.lean) · 79 public theorems · 28 definitions · 1,063 lines

Reusable Layer-3 foundations for hereditary graph classes, the labeled speed of growth $|\mathcal{X}_n|$ on vertex set `Fin n`, the factorial layer of growth $\log |\mathcal{X}_n| = O(n \log n)$, locally bounded graph coverings, induced bipartite subgraphs $G[A, B]$, and the unconditional Lozin–Mayhill–Zamaraev locally bounded covering theorem for at-most-factorial speed.

**Main declarations**

- **Graph classes & hereditary classes**: `SimpleGraph.GraphClass`, `GraphClass.Subset`, `GraphClass.union`, `GraphClass.inter`, `GraphClass.compl`, `GraphClass.cliqueOrIndepClass`, `SimpleGraph.IsGraphClass`, `SimpleGraph.IsHereditaryGraphClass`, `SimpleGraph.FreeGraphClass`, `isHereditaryGraphClass_freeGraphClass`, `isHereditaryGraphClass_iff_exists_freeGraphClass`, `IsHereditaryGraphClass.of_embedding`, `IsGraphClass.of_iso_iff`, `IsGraphClass.union`, `IsHereditaryGraphClass.inter`.
- **Labeled speed & factorial layer**: `SimpleGraph.labeledGraphsInClass`, `SimpleGraph.classSpeed`, `SimpleGraph.HasAtMostFactorialSpeed`, `hasAtMostFactorialSpeed_iff_exists_real_log_bound_of_two_le`, `hasAtMostFactorialSpeed_iff_exists_nat_pow_bound`, `hasAtMostFactorialSpeed_iff_exists_two_nat_pow_bound`, `hasAtMostFactorialSpeed_of_injective_encoding`, `HasAtMostFactorialSpeed.mono`, `HasAtMostFactorialSpeed.union`, `classSpeed_cliqueOrIndepClass_le_two`, `hasAtMostFactorialSpeed_cliqueOrIndepClass`.
- **Coverings & induced bipartite subgraphs**: `SimpleGraph.IsGraphCovering`, `SimpleGraph.IsVertexBoundedFamily`, `isVertexBoundedFamily_iff_of_finite`, `SimpleGraph.IsLocallyBoundedCovering`, `SimpleGraph.inducedBipartite`, `inducedBipartite_adj`, `SimpleGraph.inducedBipartiteCommIso`, `SimpleGraph.PartitionCoverIdx`, `SimpleGraph.partitionCoverSets`, `SimpleGraph.partitionCoverGraphs`, `isLocallyBoundedCovering_partitionCovering`.
- **Lozin–Mayhill–Zamaraev theorem & corollaries**: `hasAtMostFactorialSpeed_of_locallyBoundedCovering`, `hasAtMostFactorialSpeed_of_partition_covering`, `hasAtMostFactorialSpeed_of_partition_covering_ne`.
- **Witnesses**: `isHereditaryGraphClass_cliqueOrIndepClass`, `exists_not_isGraphClass`, `exists_not_isHereditaryGraphClass`, `not_hasAtMostFactorialSpeed_univ`, `isLocallyBoundedCovering_self`, `isLocallyBoundedCovering_top_fin_two`, `not_isLocallyBoundedCovering_top_fin_two_two_univ_one`.

**Literature-linked results**

- *theorem, close match* — Establishes lattice and closure properties of hereditary classes and proves that locally bounded and bounded-part bipartite/induced coverings preserve at-most-factorial speed. (79 declarations; Balogh, Bollobás & Weinreich 2000; Scheinerman & Zito 1994)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Balogh, Bollobás & Weinreich 2000](https://doi.org/10.1006/jctb.2000.1952), *The Speed of Hereditary Properties of Graphs*; [Scheinerman & Zito 1994](https://doi.org/10.1006/jctb.1994.1027), *On the Size of Hereditary Classes of Graphs*; [Hedetniemi 1973](https://doi.org/10.1016/s0095-8956(73)80009-7), *Hereditary properties of graphs*


### Subdivided Stars, Path $\chi$-Boundedness, and Scott's Subdivided-Star Theorem

`PaperLib.Combinatorics.HereditaryGraph.SubdividedStar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/SubdividedStar.lean) · 39 public theorems · 9 definitions · 991 lines

This module develops subdivided stars $S(\ell_1, \dots, \ell_d)$, Gyárfás's $\chi$-boundedness theorem for path graphs $P_k$, Erdős's non-$\chi$-boundedness theorem for non-acyclic graphs and cycles $C_n$ ($n \ge 3$), and the theorem of Scott (1997) and Chudnovsky–Scott–Seymour (2019) that every subdivided star defines a $\chi$-bounded hereditary graph class:

1. **Subdivided stars**:
- `SimpleGraph.subdividedStar`: subdivided star $S(\ell_1, \dots, \ell_d)$ on `Option (Σ i : Fin d, Fin (legs i))` with center `none` and `d` path legs, together with `SimpleGraph.uniformSubdividedStar` ($S_{d, \ell}$) and decidable adjacency.
- `SimpleGraph.connected_subdividedStar`, `SimpleGraph.isAcyclic_subdividedStar`, `SimpleGraph.isTree_subdividedStar`, `SimpleGraph.subdividedStar_isIndContained_of_le`, `SimpleGraph.uniformSubdividedStar_isIndContained_of_le`, `SimpleGraph.subdividedStarOnesIsoOptionStarGraph`, `SimpleGraph.subdividedStarOneIsoPathGraph`: tree structure, monotonicity under leg count and leg lengths, and canonical isomorphisms to `optionStarGraph d` and `pathGraph (l + 1)`.
2. **Gyárfás's path $\chi$-boundedness theorem**:
- `SimpleGraph.pathGraphChiBound`, `SimpleGraph.pathGraphChiBound_mono`, `SimpleGraph.colorable_of_pathGraph_free_of_cliqueFree`, `SimpleGraph.isChiBoundedForWith_pathGraph`, `SimpleGraph.isChiBoundedFor_pathGraph`: $\chi$-boundedness of `pathGraph k` for every `k : ℕ` via connected root-path induction.
3. **Erdős's non-$\chi$-boundedness obstruction**:
- `SimpleGraph.not_isChiBoundedFor_of_not_isAcyclic`, `SimpleGraph.not_isChiBoundedFor_cycleGraph`: every non-acyclic graph (and in particular every `cycleGraph n` with `3 ≤ n`) fails to be $\chi$-bounded.
4. **Subdivided-star $\chi$-boundedness**:
- `SimpleGraph.isChiBoundedFor_subdividedStar`, proved via the radius-$r$ ball chromatic bound (`PaperLib.Combinatorics.SimpleGraph.HereditaryGraph.SubdividedStarBall`) and the nested-leveling Ramsey theorem (`PaperLib.Combinatorics.SimpleGraph.HereditaryGraph.SubdividedStarLeveling`), together with `SimpleGraph.isChiBoundedFor_uniformSubdividedStar`, `SimpleGraph.isChiBoundedFor_of_isIndContained_subdividedStar`, `SimpleGraph.isChiBoundedFor_of_isIndContained_uniformSubdividedStar`, and `SimpleGraph.exists_colorable_of_subdividedStar_free_of_cliqueFree`.
5. **Examples and specializations**:
- `SimpleGraph.isTree_uniformSubdividedStar_three_two`, `SimpleGraph.isChiBoundedForWith_pathGraph_three_id`, `SimpleGraph.not_isChiBoundedFor_cycleGraph_three`, `SimpleGraph.not_isContained_cycleGraph_three_uniformSubdividedStar`.

**Main definitions**

- `SimpleGraph.subdividedStar`, `SimpleGraph.uniformSubdividedStar`, `SimpleGraph.instDecidableRelAdjSubdividedStar`, `SimpleGraph.subdividedStarOnesIsoOptionStarGraph`, `SimpleGraph.subdividedStarOneIsoPathGraph`
- `SimpleGraph.pathGraphChiBound`

**Main results**

- `SimpleGraph.connected_subdividedStar`, `SimpleGraph.isAcyclic_subdividedStar`, `SimpleGraph.isTree_subdividedStar`, `SimpleGraph.subdividedStar_isIndContained_of_le`, `SimpleGraph.uniformSubdividedStar_isIndContained_of_le`, `SimpleGraph.subdividedStar_isIndContained_uniform`
- `SimpleGraph.pathGraphChiBound_mono`, `SimpleGraph.colorable_of_pathGraph_free_of_cliqueFree`, `SimpleGraph.isChiBoundedForWith_pathGraph`, `SimpleGraph.isChiBoundedFor_pathGraph`
- `SimpleGraph.not_isChiBoundedFor_of_not_isAcyclic`, `SimpleGraph.not_isChiBoundedFor_cycleGraph`
- `SimpleGraph.isChiBoundedFor_subdividedStar`, `SimpleGraph.isChiBoundedFor_uniformSubdividedStar`, `SimpleGraph.isChiBoundedFor_of_isIndContained_subdividedStar`, `SimpleGraph.isChiBoundedFor_of_isIndContained_uniformSubdividedStar`, `SimpleGraph.exists_colorable_of_subdividedStar_free_of_cliqueFree`

**Literature-linked results**

- *theorem, close match* — Proves unconditionally under standard Lean axioms that every subdivided star defines a χ-bounded hereditary class of induced-subgraph-free graphs. (1 declaration; Scott 1997; Scott & Seymour 2020)
- *theorem, close match* — Derives χ-boundedness for uniform subdivided stars, induced subgraphs of subdivided stars, and clique-free subdivided-star-free colorability under standard Lean axioms. (4 declarations; Scott 1997; Scott & Seymour 2020)
- *theorem, close match* — Proves Gyárfás's broom-lemma χ-bound for P_k-free graphs, non-χ-boundedness of non-acyclic graphs and cycles via high-girth chromatic constructions, and structural properties of subdivided stars. (34 declarations; Gyárfás 1987; Gyárfás, Szemerédi & Tuza 1980; Scott 1997)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Scott 1997](https://doi.org/10.1002/(sici)1097-0118(199704)24:4<297::aid-jgt2>3.0.co;2-j), *Induced trees in graphs of large chromatic number*; [Scott & Seymour 2020](https://doi.org/10.1002/jgt.22601), *A survey of χ-boundedness*; [Gyárfás 1987](https://doi.org/10.4064/am-19-3-4-413-441), *Problems from the world surrounding perfect graphs*; [Gyárfás, Szemerédi & Tuza 1980](https://doi.org/10.1016/0012-365x(80)90230-7), *Induced subtrees in graphs of large chromatic number*


### Greedy Independent-Set Peeling, Subpolynomial Chromatic Bounds, and Biclique Degeneracy

`PaperLib.Combinatorics.HereditaryGraph.SubdivisionColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/SubdivisionColoring.lean) · 62 public theorems · 6 definitions · 824 lines

Flags: 1 formalization caveat · states conjecture(s)

Foundational results connecting independent-set lower bounds, subpolynomial chromatic bounds, biclique-bounded degeneracy, and the open Du–McCarty Conjecture for `SimpleGraph`:

1. **Greedy independent-set peeling ($\alpha \to \chi$)**:
- `SimpleGraph.colorable_induce_of_forall_indepNum_div_le`, `SimpleGraph.colorable_of_forall_indepNum_div_le`: if every induced subgraph on $m \ge 2$ vertices has independence number at least $m / C$ ($C > 0$), then the graph is $(\lfloor C \log |V| \rfloor + 2)$-colorable.
- `SimpleGraph.colorable_of_forall_polylog_indepNum`, `SimpleGraph.chromaticNumber_toNat_le_of_forall_polylog_indepNum`: polylogarithmic independence-number bounds $\alpha(G[T]) \ge |T| / (c (\log_2 |T|)^e)$ yield $O_c((\log_2 |V|)^{e + 1})$ chromatic bounds.
2. **Subpolynomial chromatic classes**:
- `SimpleGraph.HasSubpolyChromatic`, `SimpleGraph.HasSubpolyTriangleFreeChromatic` and APIs (`_def`, `_iff`, `_iff_toNat_le`, `.colorable`, `.chromaticNumber_le`, `.mono`).
- `SimpleGraph.hasSubpolyChromatic_of_polylog_indepNum`, `SimpleGraph.hasSubpolyTriangleFreeChromatic_of_polylog_indepNum`: unconditional polylog-independence to subpolynomial-chromatic transfer via `isLittleO_log_rpow_rpow_atTop`.
3. **Biclique number, degeneracy-boundedness, and the Du–McCarty Conjecture**:
- `SimpleGraph.bicliqueNum`: largest $t \in \mathbb{N}$ such that $K_{t, t} \sqsubseteq G$, with full containment, monotonicity, isomorphism, empty/edgeless/complete graph APIs.
- `SimpleGraph.HasDegeneracyBoundWith`, `SimpleGraph.HasDegeneracyBound`: hereditary degeneracy bounded as a function of $\tau(G)$.
- `SimpleGraph.DuMcCartyConjecture`: canonical pure-`Prop` statement asserting that every degeneracy-bounded hereditary graph class has subpolynomial triangle-free chromatic number.
4. **Nontrivial positive and negative witnesses**:
- `SimpleGraph.bicliqueNum_top_fin_four`, `SimpleGraph.bicliqueNum_bot_fin_two`, `SimpleGraph.hasSubpolyChromatic_botClass`, `SimpleGraph.hasSubpolyTriangleFreeChromatic_botClass`, `SimpleGraph.not_hasSubpolyChromatic_univ`, `SimpleGraph.hasDegeneracyBoundWith_isAcyclic`, `SimpleGraph.hasDegeneracyBound_isAcyclic`, `SimpleGraph.not_hasDegeneracyBoundWith_zero_univ`.

**Public declarations** (extracted from source; the module docstring lists none)

`colorable_induce_of_forall_indepNum_div_le`, `colorable_of_forall_indepNum_div_le`, `colorable_of_forall_polylog_indepNum`, `chromaticNumber_toNat_le_of_forall_polylog_indepNum`, `HasSubpolyChromatic`, `hasSubpolyChromatic_iff_toNat_le`, `hasSubpolyChromatic_iff_forall_fin`, `HasSubpolyChromatic.colorable_of_iso`, `HasSubpolyChromatic.chromaticNumber_le`, `HasSubpolyChromatic.chromaticNumber_toNat_le`, `HasSubpolyChromatic.chromaticNumber_toNat_le_of_iso`, `HasSubpolyTriangleFreeChromatic`, `hasSubpolyTriangleFreeChromatic_iff_toNat_le`, `hasSubpolyTriangleFreeChromatic_iff_forall_fin`, `HasSubpolyTriangleFreeChromatic.colorable_of_iso`, `HasSubpolyTriangleFreeChromatic.chromaticNumber_le`, `HasSubpolyTriangleFreeChromatic.chromaticNumber_toNat_le`, `hasSubpolyChromatic_of_polylog_indepNum`, `hasSubpolyTriangleFreeChromatic_of_polylog_indepNum`, `bicliqueNum`, `isContained_completeBipartiteGraph_bicliqueNum`, `two_mul_bicliqueNum_le_natCard`, `completeBipartiteGraph_isContained_iff_le_bicliqueNum`, `Iso.bicliqueNum_eq`, `bicliqueNum_of_isEmpty`, `bicliqueNum_bot`, `bicliqueNum_top_of_finite`, `HasDegeneracyBoundWith`, `hasDegeneracyBoundWith_iff_forall_fin`, `HasDegeneracyBound`, `hasDegeneracyBound_iff_forall_fin`, `DuMcCartyConjecture`, `duMcCartyConjecture_iff`, `DuMcCartyConjecture.colorable`, `DuMcCartyConjecture.chromaticNumber_le`, `DuMcCartyConjecture.chromaticNumber_toNat_le`, `bicliqueNum_top_fin_four`, `bicliqueNum_bot_fin_two`, `hasSubpolyChromatic_botClass`, `hasSubpolyTriangleFreeChromatic_botClass` …

**Literature-linked results**

- *conjecture, close match* — Formulates the open Du-McCarty conjecture asserting that every hereditary graph class with degeneracy bounded by a function of maximum biclique size has subpolynomial triangle-free chromatic number. (1 declaration; Scott & Seymour 2020; Kühn & Osthus 2004)
- *theorem, close match* — Proves greedy coloring reductions from polylogarithmic independence-number lower bounds to subpolynomial chromatic bounds, degeneracy properties of acyclic classes, and consequences of the Du-McCarty conjecture. (62 declarations; Kühn & Osthus 2004; Scott & Seymour 2020)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Scott & Seymour 2020](https://doi.org/10.1002/jgt.22601), *A survey of χ-boundedness*; [Kühn & Osthus 2004](https://doi.org/10.1007/s00493-004-0017-8), *Induced Subdivisions In K s,s -Free Graphs of Large Average Degree*


### Colorability of $(2K_2, K_4)$-Free Graphs (Gaspers–Huang Theorem)

`PaperLib.Combinatorics.HereditaryGraph.TwoK2Coloring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/TwoK2Coloring.lean) · 7 public theorems · 6 definitions · 861 lines

Flags: 3 results depend on megatheorems

This module develops base cases and sharpness witnesses (under standard Lean axioms) together with a full proof of the **Gaspers–Huang theorem** (2019) on Mathlib `SimpleGraph` carriers as a `@[megatheorem_corollary]` of the Strong Perfect Graph Theorem (`SimpleGraph.IsBerge.isPerfect_of_finite`):

1. **Base cases and sharpness witnesses (under standard Lean axioms)**:
- `SimpleGraph.colorable_three_of_twoK2Graph_free_of_cliqueFree_three`: every `(2K_2, K_3)`-free graph is `3`-colorable (proved directly via `(2K_2, K_3, C_5)`-free bipartiteness in the absence of `C_5` and non-neighbor bipartiteness around a `C_5`, strictly under standard Lean axioms).
- `SimpleGraph.not_colorable_three_compl_cycleGraph_seven`: `(cycleGraph 7)ᶜ` is `(2K_2, K_4)`-free yet not `3`-colorable, proving tightness of `4` under standard Lean axioms.
- `SimpleGraph.not_colorable_four_top_fin_five`: `⊤ : SimpleGraph (Fin 5)` is `2K_2`-free yet not `4`-colorable, proving sharpness of the `CliqueFree 4` hypothesis.
- `SimpleGraph.not_colorable_four_mycielski_cycleGraph_five`: applying two Mycielski iterations to `cycleGraph 5` yields a finite `K_3`-free (hence `K_4`-free) graph that is not `4`-colorable, proving sharpness of the `2K_2`-freeness hypothesis.
2. **Gaspers–Huang theorem and corollaries (`@[megatheorem_corollary]`, from SPGT)**:
- `SimpleGraph.colorable_four_of_twoK2Graph_free_of_cliqueFree_four`: every finite `(2K_2, K_4)`-free simple graph is `4`-colorable (Gaspers–Huang, *SIAM J. Discrete Math.* **33**(2) (2019), 1095–1120). Proved by combining:
- Case 1a (`C_5`-free, `C_7ᶜ`-free): Berge graph, hence `3`-colorable by SPGT;
- Case 1b (`C_5`-free containing `C_7ᶜ`): explicit `4`-coloring of the `C_7ᶜ` blow-up;
- Case 2a (containing `W_5`): `TwoK2Coloring.Wheel`;
- Cases 2b–2d (containing `C_5`, `W_5`-free): `TwoK2Coloring.Cycle`.
- `SimpleGraph.chromaticNumber_le_four_of_twoK2Graph_free_of_cliqueFree_four`, `SimpleGraph.colorable_four_of_twoK2Graph_free_of_cliqueNum_le_three`.

**Main declarations**

- `SimpleGraph.colorable_three_of_twoK2Graph_free_of_cliqueFree_three`
- `SimpleGraph.not_colorable_three_compl_cycleGraph_seven`
- `SimpleGraph.not_colorable_four_top_fin_five`
- `SimpleGraph.not_colorable_four_mycielski_cycleGraph_five`
- `SimpleGraph.colorable_four_of_twoK2Graph_free_of_cliqueFree_four`
- `SimpleGraph.chromaticNumber_le_four_of_twoK2Graph_free_of_cliqueFree_four`, `SimpleGraph.colorable_four_of_twoK2Graph_free_of_cliqueNum_le_three`

**Literature-linked results**

- *theorem, close match* — Proves the Gaspers-Huang theorem that every finite (2K_2, K_4)-free simple graph is 4-colorable from the Strong Perfect Graph Theorem and constructive C_7^c, W_5, and C_5 decompositions. (1 declaration; Brause, Randerath, Schiermeyer & Vumar 2018; Wagon 1980; Chudnovsky, Robertson, Seymour & Thomas 2006)
- *theorem, close match* — Deduces chromatic number at most 4 and 4-colorability under clique number at most 3 for finite 2K_2-free graphs from the Gaspers-Huang theorem. (2 declarations; Brause, Randerath, Schiermeyer & Vumar 2018; Wagon 1980)
- *theorem, close match* — Proves 3-colorability of (2K_2, K_3)-free graphs and sharpness witnesses via complement C_7, K_5, and the Mycielskian of C_5. (4 declarations; Wagon 1980; Brause, Randerath, Schiermeyer & Vumar 2018; Chung, Gyárfás, Tuza & Trotter 1990)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Brause, Randerath, Schiermeyer & Vumar 2018](https://doi.org/10.1016/j.dam.2018.09.030), *On the chromatic number of 2K2-free graphs*; [Wagon 1980](https://doi.org/10.1016/0095-8956(80)90093-3), *A bound on the chromatic number of graphs without certain induced subgraphs*; [Chudnovsky, Robertson, Seymour & Thomas 2006](https://doi.org/10.4007/annals.2006.164.51), *The strong perfect graph theorem*; [Chung, Gyárfás, Tuza & Trotter 1990](https://doi.org/10.1016/0012-365x(90)90144-7), *The maximum number of edges in 2K2-free graphs of bounded degree*


### Wagon's $\chi$-Boundedness Bound for Induced-Matching-Free Graphs

`PaperLib.Combinatorics.HereditaryGraph.WagonMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HereditaryGraph/WagonMatching.lean) · 28 public theorems · 3 definitions · 849 lines

This module formalizes Wagon's (1980) polynomial $\chi$-boundedness bound for graphs without an induced matching of size `t` (equivalently, induced-$(t K_2)$-free or induced-`starForest t 1`-free graphs) on canonical Mathlib `SimpleGraph` carriers:

1. **Wagon's recursive binding function** (`SimpleGraph.wagonChiBound`): defines $w(0, \omega) = 0$, $w(1, \omega) = \min(\omega, 1)$, $w(t + 2, 0) = 0$, and $w(t + 2, \omega + 1) = (\omega + 1) + \binom{\omega + 1}{2} w(t + 1, \omega + 1)$, together with monotonicity in both arguments and the polynomial upper bound $w(t, \omega) \le \omega^{2t - 2}$ for all $t \ge 1$ and $\omega \ge 1$.
2. **Exact induced-matching equivalence** (`starForest t 1` vs. `t`-edge induced matchings): proves on arbitrary vertex types `V : Type*` that `G.IsInducedSubgraphFree (starForest t 1)` holds if and only if `G` admits no `Finset` (or `Set`) induced matching of cardinality `t`.
3. **Wagon's coloring theorem** (`SimpleGraph.colorable_wagonChiBound_of_cliqueFree`): proves by induction on `t` that every finite `starForest t 1`-free and `K_{ω + 1}`-free graph is `wagonChiBound t ω`-colorable, yielding both `(starForest t 1).IsChiBoundedForWith (wagonChiBound t)` and the polynomial $\chi$-binding theorem `(starForest t 1).IsChiBoundedForWith (fun ω ↦ ω ^ (2 * t - 2))` for `1 ≤ t`, alongside direct induced-matching-free colorability and chromatic-number bounds.
4. **Concrete witnesses and sharpness**: exhibits `pathGraph 4` as a nontrivial `starForest 2 1`-free witness, `pathGraph 5` as a `starForest 2 1` non-free witness, `cycleGraph 5` achieving exact tightness `χ(C₅) = 3 = wagonChiBound 2 2` at `ω = 2`, and `t = 1` / `t = 0` boundary witnesses.

**Main declarations**

- `SimpleGraph.wagonChiBound`, `SimpleGraph.wagonChiBound_zero_left`, `SimpleGraph.wagonChiBound_one_left`, `SimpleGraph.wagonChiBound_zero_right`, `SimpleGraph.wagonChiBound_succ_succ`, `SimpleGraph.wagonChiBound_one_succ`, `SimpleGraph.wagonChiBound_mono_right`, `SimpleGraph.wagonChiBound_mono_left`, `SimpleGraph.wagonChiBound_le_pow`.
- `SimpleGraph.nonempty_starForest_one_embedding_iff_exists_finset_isInducedMatching`, `SimpleGraph.isInducedSubgraphFree_starForest_one_iff_not_exists_finset_isInducedMatching`, `SimpleGraph.nonempty_starForest_one_embedding_iff_exists_set_isInducedMatching`, `SimpleGraph.isInducedSubgraphFree_starForest_one_iff_not_exists_set_isInducedMatching`.
- `SimpleGraph.colorable_wagonChiBound_of_cliqueFree`, `SimpleGraph.isChiBoundedForWith_starForest_one_wagonChiBound`, `SimpleGraph.colorable_wagonChiBound_of_not_exists_isInducedMatching`, `SimpleGraph.colorable_pow_of_not_exists_isInducedMatching`, `SimpleGraph.colorable_pow_of_not_exists_isInducedMatching_of_nonempty`, `SimpleGraph.chromaticNumber_le_pow_of_not_exists_isInducedMatching`, `SimpleGraph.chromaticNumber_le_pow_of_not_exists_isInducedMatching_of_nonempty`, `SimpleGraph.isChiBoundedForWith_starForest_one_pow`.
- `SimpleGraph.isInducedSubgraphFree_starForest_two_pathGraph_four`, `SimpleGraph.not_isInducedSubgraphFree_starForest_two_pathGraph_five`, `SimpleGraph.isInducedSubgraphFree_starForest_two_cycleGraph_five`, `SimpleGraph.wagonChiBound_two_two`, `SimpleGraph.chromaticNumber_cycleGraph_five_eq_wagonChiBound_two_two`, `SimpleGraph.isInducedSubgraphFree_starForest_one_bot_fin_two`, `SimpleGraph.not_isInducedSubgraphFree_starForest_one_top_fin_two`, `SimpleGraph.not_isInducedSubgraphFree_starForest_zero`.

**Literature-linked results**

- *theorem, exact match* — Proves Wagon's theorem bounding the chromatic number of pK_2-free graphs by a polynomial of degree 2p - 2 in the clique number, including tightness on C_5 for 2K_2-free triangle-free graphs. (28 declarations; Wagon 1980; Chung, Gyárfás, Tuza & Trotter 1990)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Wagon 1980](https://doi.org/10.1016/0095-8956(80)90093-3), *A bound on the chromatic number of graphs without certain induced subgraphs*; [Schiermeyer & Randerath 2019](https://doi.org/10.1007/s00373-018-1999-0), *Polynomial χ-Binding Functions and Forbidden Induced Subgraphs: A Survey*; [Chung, Gyárfás, Tuza & Trotter 1990](https://doi.org/10.1016/0012-365x(90)90144-7), *The maximum number of edges in 2K2-free graphs of bounded degree*


