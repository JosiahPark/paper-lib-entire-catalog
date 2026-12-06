# Simple Graph — TileAssembly – TreeCycleIntersection

Area `PaperLib.Combinatorics.SimpleGraph` of DeepMind's PaperLib: 1,690 modules, 62,832 public theorems, 12,891 definitions. This file is part 21 of 23 (52 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `TileAssembly/Basic` | 120 | Tile-Based DNA Graph Self-Assembly |
| `TileAssembly/Isomorphism` | 63 | Pot Isomorphisms and Realization Invariance |
| `TileAssembly/Obstructions` | 34 | Structural Obstructions and Color-Balance Equations |
| `TimesHomotopy` | 53 | $\times$-Homotopy, Spider Pairs, Pleats, and Fundamental Groups of Simple Graphs |
| `ToeplitzCycle` | 1 | Two-Generator Toeplitz Graphs and Cycle Decompositions |
| `ToeplitzGraph` | 18 | Toeplitz Graphs, Symmetries, Directed Claws, and Modular Decompositions |
| `TokenGraph` | 24 | Token Graphs |
| `TokenGraph/Basic` | 71 | Token Graphs and Two-Token Graphs |
| `TokenJumping` | 58 | Independent Set Reconfiguration Under Token Jumping |
| `TokenSwapping/CompleteSplit` | 37 | Token Swapping on Complete Split Graphs |
| `TokenSwapping/Defs` | 43 | Token Swapping on Simple Graphs: Definitions and Basic Properties |
| `TokenSwapping/DistanceBound` | 6 | Distance Lower Bounds and Walk-Avoidance Bridges for Token Swapping |
| `TokenSwapping/MaxIndependentSet` | 20 | Maximum Independent Set Upper Bound for Token Swapping |
| `TopologicalTree/Basic` | 101 | Topological Trees, Rooted Leaves, Canonical Suppression, and Outdegree-1 Contraction |
| `TopologicalTree/LeafInduced` | 59 | Most Recent Common Ancestors, Leaf-Induced Subtrees, and Branch Decomposition |
| `ToricPromotion/Basic` | 86 | Toric Promotion on Simple Graphs: Foundational Theory |
| `ToricPromotion/TreeBridge` | 6 | Toric Promotion on Trees and Tree-Bridged Graphs |
| `TorusGraph` | 20 | Discrete Torus Graphs |
| `TotalEccentricity` | 24 | Total Eccentricity, Eccentric Connectivity, and Buckley's Line-Graph Wiener Formula |
| `TotalGraph/Basic` | 56 | Total Graphs of Semirings, Weinert--Golan Collapse, and Diameter-Two Resolving Bounds |
| `TotalGraph/Product` | 24 | Zero-Divisor Support Strata and Twin Structure on Direct-Product Semirings |
| `TotalKDomination` | 43 | Total `{k}`-Domination in Simple Graphs |
| `TotalListWeighting` | 39 | Total Weightings and Total-Weight List Choosability of Simple Graphs |
| `TotalMutualVisibility/Basic` | 83 | Total Mutual-Visibility Sets, Numbers, and Bypass Vertices |
| `TotalMutualVisibility/Corona` | 22 | Mutual Visibility and Independent Mutual Visibility in Corona Graphs |
| `TotalMutualVisibility/GeneralizedComplete` | 42 | Stars, Generalized Complete Graphs, and Constructive Join Realization |
| `TotalMutualVisibility/IndepVisibility` | 30 | Independent Mutual-Visibility Number, Small-Diameter Graphs, Cycles, and Trees |
| `TotalMutualVisibility/Product` | 22 | Total Mutual-Visibility in Cartesian Product Graphs |
| `TotalMutualVisibility/ThetaGraph` | 34 | Theta Graphs, Bypass Vertices, and Bypass Over-Visibility |
| `TotalMutualVisibility/VisibilityProduct` | 45 | Isometric Subgraph Visibility Monotonicity, Maximum Degree Bounds, and Cartesian Products |
| `Toughness` | 27 | 1-Toughness and the Hamiltonian Vertex-Cut Component Bound |
| `Toughness/Basic` | 51 | Graph Toughness, Cyclic Arcs, Connectivity, and Independence Bounds |
| `Toughness/ChvatalErdos` | 38 | Longest-Cycle Successors, the Chvátal–Erdős Theorem, and Toughness Witnesses |
| `Toughness/CyclePrefixCut` | 11 | Longest-Cycle Prefix Splicing and Toughness Cutset Bounds |
| `Toughness/MinCompAttachment` | 2 | Minimum-Component Attachment Analysis for Tough Graphs |
| `Toughness/MinDegreeHamiltonian` | 13 | Minimum-Degree Hamiltonicity Criteria for Tough Graphs |
| `TransitiveCycleBound` | 6 | Babai's $\sqrt{3n}$ Cycle-Length Lower Bound for Vertex-Transitive Graphs |
| `TransitiveOrientation` | 93 | Transitive Orientations, Comparability Graphs, and Gallai's Forcing Relation |
| `TreeAction` | 61 | Tree Automorphisms, Partial Orientations, Fixed-Edge-Free and Coherent Subtrees |
| `TreeBoundary` | 68 | Visual Boundary of Rooted Trees, Horospherical Index, and Uniform Boundary Measure |
| `TreeCenter` | 7 | Tree Centers, Eccentricity Profiles, and Dankelmann's Total Eccentricity Formula |
| `TreeCenterLayer` | 39 | Jordan's Tree Center Theorem and Diameter–Radius–Layer Structure |
| `TreeCentroid/Basic` | 55 | Nearest Weight Centers, Centroid Ancestors, Branches, and Distance Decomposition |
| `TreeCentroid/Defs` | 39 | Distance Weights, Weight Centers, and Liu's Two-Centroid Theorem |
| `TreeCentroid/Jordan` | 15 | Jordan's Unicentroid and Bicentroid Theorem for Finite Trees |
| `TreeContraction` | 30 | Tree Attached-Star and Edge-Set Contractions |
| `TreeCounting` | 19 | Rooted Subtree Counting and Expansion-Based Vertex Connectivity |
| `TreeCover/Defs` | 40 | Edge-Weighted Trees, Dominating Trees, and Metric Tree Covers |
| `TreeCover/SteinerRemoval` | 5 | Gupta's 8-Stretch Steiner Point Removal Theorem |
| `TreeCycleIntersection/Basic` | 72 | Spanning-Tree Fundamental Cycle Intersections, Fundamental Bonds, and the MSTCI Invariant |
| `TreeCycleIntersection/MuRegular` | 23 | $\mu$-Regular Universal-Vertex Graphs and the Dubinsky–Massri–Taubin Conjecture |
| `TreeCycleIntersection/StarOptimality` | 21 | Universal Vertices, Subtree Reparenting, and Star Spanning-Tree Optimality |

### Tile-Based DNA Graph Self-Assembly

`PaperLib.Combinatorics.SimpleGraph.TileAssembly.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TileAssembly/Basic.lean) · 120 public theorems · 21 definitions · 1,408 lines

Flags: 2 formalization caveats

This module develops tile-based DNA graph self-assembly on Mathlib multigraphs `Graph α β` and TauCeti orientations (`Graph.Orientation`), connectedness (`Graph.Connected`), and isomorphisms (`Graph.Iso`). Every orientation `o` and positive edge-coloring `lam` of a finite multigraph `G` induces vertex tiles `Orientation.inducedTile o lam x` (non-loops contribute `+lam e` at tail and `-lam e` at head; loops contribute both) and a pot `Orientation.inducedPot o lam`. Forgetting orientations yields `undirectedTile G` and `undirectedPot G` (Lemma `_lambda`). We prove isomorphism invariance, component restriction, realization scenarios `1`–`3` (`Pot.RealizesIn`) with universe-polymorphic transfer, guaranteed `3`-realizability (`exists_realizesIn_three`), and extremal invariants (`minTiles`, `minBondEdges`, `Pot.IsBiminimal`).

**Main definitions**

- `PaperLib.TileAssembly.Tile`, `PaperLib.TileAssembly.Pot`, `PaperLib.TileAssembly.absTile`, `PaperLib.TileAssembly.absPot`, `PaperLib.TileAssembly.Pot.bondColors`, `PaperLib.TileAssembly.Pot.signedColors`: tiles, pots, sign forgetting, bond colors, and signed colors.
- `PaperLib.TileAssembly.Orientation.outEdges`, `PaperLib.TileAssembly.Orientation.inEdges`, `PaperLib.TileAssembly.Orientation.inducedTile`, `PaperLib.TileAssembly.Orientation.inducedPot`, `PaperLib.TileAssembly.incEdges`, `PaperLib.TileAssembly.loopEdges`, `PaperLib.TileAssembly.undirectedTile`, `PaperLib.TileAssembly.undirectedPot`: oriented and undirected tiles and pots.
- `PaperLib.TileAssembly.Orientation.comapIso`: orientation pullback along `Graph.Iso`.
- `PaperLib.TileAssembly.HasRealization`, `PaperLib.TileAssembly.Pot.Realizes`, `PaperLib.TileAssembly.Pot.RealizesIn`: realization scenarios `1`–`3`.
- `PaperLib.TileAssembly.minTiles`, `PaperLib.TileAssembly.minBondEdges`, `PaperLib.TileAssembly.Pot.IsBiminimal`: minimum tile/bond invariants and biminimality.

**Main results**

- `PaperLib.TileAssembly.undirectedTile_eq_absTile_inducedTile`, `PaperLib.TileAssembly.undirectedPot_eq_absPot_inducedPot`: Lemma `_lambda` relating undirected and oriented realizations.
- `PaperLib.TileAssembly.Orientation.inducedTile_comapIso`, `PaperLib.TileAssembly.Orientation.inducedPot_comapIso`, `PaperLib.TileAssembly.Pot.Realizes.iso_iff`, `PaperLib.TileAssembly.Pot.RealizesIn.iso_iff`: multigraph-isomorphism invariance of tiles, pots, and realizations.
- `PaperLib.TileAssembly.Pot.Realizes.of_isConnectedComponent`: connected-component restriction.
- `PaperLib.TileAssembly.Pot.RealizesIn.forall_realizes_le`, `PaperLib.TileAssembly.exists_realizesIn_three`: universe-polymorphic scenario transfer and guaranteed `3`-realizability.
- `PaperLib.TileAssembly.exists_realizesIn_card_eq_minTiles`, `PaperLib.TileAssembly.exists_realizesIn_bondColors_card_eq_minBondEdges`, `PaperLib.TileAssembly.Pot.IsBiminimal.iso_iff`: attainment and isomorphism invariance of extremal invariants.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial Theory*; [Summers 2011](https://doi.org/10.1007/s00453-011-9522-5), *Reducing Tile Complexity for the Self-assembly of Scaled Shapes Through Temperature Programming*; [Meunier & Woods 2017](https://doi.org/10.1145/3055399.3055446), *The non-cooperative tile assembly model is not intrinsically universal or capable of bounded Turing machine simulation*; [Göös & Orponen 2011](https://doi.org/10.1007/978-3-642-18305-8_7), *Synthesizing Minimal Tile Sets for Patterned DNA Self-assembly*


### Pot Isomorphisms and Realization Invariance

`PaperLib.Combinatorics.SimpleGraph.TileAssembly.Isomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TileAssembly/Isomorphism.lean) · 63 public theorems · 13 definitions · 1,025 lines

This module develops pot isomorphisms (`PaperLib.TileAssembly.PotIso` and `PaperLib.TileAssembly.Pot.IsIso`), positive bond-color bijections (`PaperLib.TileAssembly.PotIso.posMap` and `PaperLib.TileAssembly.PotIso.posEquiv`), color-class orientation changes (`PaperLib.TileAssembly.Orientation.reorientColors` and `PaperLib.TileAssembly.Orientation.IsColorClassOrientation`), and realization invariance: pot isomorphisms preserve `PaperLib.TileAssembly.Pot.Realizes`, `PaperLib.TileAssembly.Pot.RealizesIn`, and `PaperLib.TileAssembly.Pot.IsBiminimal`, and any `i`-realization of `G` yields an `i`-realization with an isomorphic pot after relabeling bond colors, reversing selected color classes, and pulling back along a graph automorphism `ρ : G.Iso G`.

**Main definitions**

- `PaperLib.TileAssembly.mapTile`, `PaperLib.TileAssembly.mapPot`: pointwise action of `ℤ → ℤ` on tiles and pots.
- `PaperLib.TileAssembly.PotIso`, `PaperLib.TileAssembly.PotIso.extendFun`, `PaperLib.TileAssembly.PotIso.refl`, `PaperLib.TileAssembly.PotIso.symm`, `PaperLib.TileAssembly.PotIso.trans`, `PaperLib.TileAssembly.Pot.IsIso`: bundled sign-equivariant pot isomorphisms, integer extensions, and the equivalence relation on pots.
- `PaperLib.TileAssembly.PotIso.posMap`, `PaperLib.TileAssembly.PotIso.posEquiv`: positive color bijection `f^+ : Σ(P) ≃ Σ(P')`.
- `PaperLib.TileAssembly.Orientation.reorientColors`, `PaperLib.TileAssembly.Orientation.IsColorClassOrientation`, `PaperLib.TileAssembly.PotIso.orientFor`: uniform color-class edge reversals and the orientation `σ_{f, λ}`.

**Main results**

- `PaperLib.TileAssembly.PotIso.card_eq`, `PaperLib.TileAssembly.PotIso.card_bondColors_eq`, `PaperLib.TileAssembly.Pot.isIso_refl`, `PaperLib.TileAssembly.Pot.isIso_symm`, `PaperLib.TileAssembly.Pot.isIso_trans`: equivalence relation and preservation of tile and bond-color counts.
- `PaperLib.TileAssembly.PotIso.inducedTile_orientFor`, `PaperLib.TileAssembly.PotIso.inducedPot_orientFor`, `PaperLib.TileAssembly.PotIso.realizes_iff`, `PaperLib.TileAssembly.PotIso.realizesIn_iff`, `PaperLib.TileAssembly.PotIso.isBiminimal_iff`, `PaperLib.TileAssembly.Pot.IsIso.realizesIn_iff`, `PaperLib.TileAssembly.Pot.IsIso.isBiminimal_iff`: preservation of realizability, `i`-realizations, and biminimality under pot isomorphism.
- `PaperLib.TileAssembly.Orientation.realizesIn_relabel_reorient_comapIso`, `PaperLib.TileAssembly.Orientation.realizesIn_relabel_perm_reorient_comapIso`: simultaneous color relabeling, color-class orientation reversal, and graph-automorphism pullback preserves `i`-realizations up to pot isomorphism.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial Theory*; [Bonvicini & Ferrari 2019](https://doi.org/10.1016/j.dam.2019.09.004), *On the minimum number of bond-edge types and tile types: An approach by edge-colorings of graphs*; [Summers 2011](https://doi.org/10.1007/s00453-011-9522-5), *Reducing Tile Complexity for the Self-assembly of Scaled Shapes Through Temperature Programming*; [Ellis-Monaghan & Pangborn 2011](https://doi.org/10.1051/mmnp/20116606), *Using DNA Self-assembly Design Strategies to Motivate Graph Theory Concepts*


### Structural Obstructions and Color-Balance Equations

`PaperLib.Combinatorics.SimpleGraph.TileAssembly.Obstructions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TileAssembly/Obstructions.lean) · 34 public theorems · 4 definitions · 1,398 lines

This module develops structural obstructions and linear-algebraic constraints for tile-based DNA graph self-assembly:

1. **Loop and parallel-edge tile intersections**: pointwise tile negation `PaperLib.TileAssembly.Tile.neg`, multiset intersection bounds `2 ≤ (t.neg ∩ t).card` for loops and `2 ≤ (t₁.neg ∩ t₂).card` for parallel edges, and the simplicity criterion `PaperLib.TileAssembly.Pot.simple_of_realizes_of_card_inter_le_one`.
2. **Scenario `3` incident same-color orientation coherence**: on any finite connected loopless multigraph, any `3`-realization orients all incident edges of a fixed color either all outgoing from or all incoming to a vertex, making every tile sign-consistent (`Disjoint t.neg t`).
3. **Color-balance linear system**: tile multiplicities `PaperLib.TileAssembly.Orientation.tileCount`, vertex/degree counting identities, color-class edge-count identities, the color-balance matrix `PaperLib.TileAssembly.Pot.colorBalanceMatrix`, and the primitive `1`-D `ℚ`-kernel order lower bound and equality criterion.

**Main definitions**

- `PaperLib.TileAssembly.Tile.neg`: pointwise sign negation of a tile.
- `PaperLib.TileAssembly.Orientation.tileCount`: number of vertices of a finite multigraph receiving a given tile.
- `PaperLib.TileAssembly.Pot.colorBalanceMatrix`: integer color-balance matrix `A_P` of a pot.
- `PaperLib.TileAssembly.Pot.colorBalanceKernelNat`: set `K_ℕ^+(P)` of nonzero nonnegative integer vectors in the kernel of `A_P`.

**Main results**

- `PaperLib.TileAssembly.Orientation.two_le_card_inter_neg_of_isLoopAt`, `PaperLib.TileAssembly.Orientation.two_le_card_inter_neg_of_parallel`, `PaperLib.TileAssembly.Pot.loopless_of_realizes_of_card_inter_le_one`, `PaperLib.TileAssembly.Pot.simple_of_realizes_of_card_inter_le_one`: loop and parallel-edge obstructions and the simplicity criterion.
- `PaperLib.TileAssembly.Orientation.not_tail_and_head_of_realizesIn_three`, `PaperLib.TileAssembly.Orientation.tail_eq_tail_or_head_eq_head_of_realizesIn_three`, `PaperLib.TileAssembly.Orientation.disjoint_neg_inducedTile_of_realizesIn_three`, `PaperLib.TileAssembly.Orientation.neg_inter_inducedTile_eq_zero_of_realizesIn_three`: Scenario `3` same-color incident-edge orientation coherence and sign consistency.
- `PaperLib.TileAssembly.Orientation.sum_tileCount_eq_ncard`, `PaperLib.TileAssembly.Orientation.sum_card_mul_tileCount_eq_two_mul_ncard`, `PaperLib.TileAssembly.Orientation.sum_count_coe_mul_tileCount`, `PaperLib.TileAssembly.Orientation.sum_count_neg_coe_mul_tileCount`: vertex, degree, and color-class counting identities.
- `PaperLib.TileAssembly.Orientation.colorBalanceMatrix_mulVec_tileCount`, `PaperLib.TileAssembly.Orientation.colorBalanceMatrix_rat_mulVec_tileCount`, `PaperLib.TileAssembly.Pot.exists_mem_colorBalanceKernelNat_sum_eq_ncard`, `PaperLib.TileAssembly.Pot.tileCount_eq_nsmul_of_span_ker_eq`: color-balance linear system and primitive `1`-D `ℚ`-kernel order bound and equality criterion.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial Theory*; [Bonvicini & Ferrari 2019](https://doi.org/10.1016/j.dam.2019.09.004), *On the minimum number of bond-edge types and tile types: An approach by edge-colorings of graphs*; [Summers 2011](https://doi.org/10.1007/s00453-011-9522-5), *Reducing Tile Complexity for the Self-assembly of Scaled Shapes Through Temperature Programming*; [Ellis-Monaghan & Pangborn 2011](https://doi.org/10.1051/mmnp/20116606), *Using DNA Self-assembly Design Strategies to Motivate Graph Theory Concepts*


### $\times$-Homotopy, Spider Pairs, Pleats, and Fundamental Groups of Simple Graphs

`PaperLib.Combinatorics.SimpleGraph.TimesHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TimesHomotopy.lean) · 53 public theorems · 27 definitions · 1,370 lines

This module develops Chih–Scull $\times$-homotopy theory for simple graphs under standard Lean axioms on top of `Mathlib`'s `SimpleGraph` and `PaperLib`'s `SimpleGraph.RelFundamentalGroup`:

1. **Stiff (pleat) graphs**: `SimpleGraph.IsPleat` (no two distinct vertices satisfy $N(u) \subseteq N(v)$), isomorphism invariance, completeness of `⊤`, and the $4$-cycle witness.
2. **Spider pairs and graph $\times$-homotopy**: `SimpleGraph.Hom.IsSpiderPair`, `SimpleGraph.Hom.XHomotopicOneStep`, and `SimpleGraph.Hom.XHomotopic` via morphisms $G \times I_n \to H$ (proved equivalent to `Relation.ReflTransGen Hom.XHomotopicOneStep`).
3. **Walk $\times$-homotopy rel endpoints**: `SimpleGraph.Walk.Prunable`, `Walk.PruneStep`, `Walk.SpiderStep`, `Walk.XHomotopic`, `Walk.XHomotopicSameLengthRelEndpoints`, and the bridge `Walk.xHomotopic_iff_relHomotopic_fourCycleCell` showing that $\times$-homotopy rel endpoints coincides with combinatorial walk homotopy relative to closed walks of length $4$.
4. **$\times$-homotopy fundamental group and complete graphs**: `SimpleGraph.timesFundamentalGroup` (an abbreviation for `SimpleGraph.RelFundamentalGroup G fourCycleCell v₀`), functoriality, length-parity homomorphism, and exact computations $\Pi(K_n) \cong \{1\}$ for $n \le 2$, $\Pi(K_3) \cong \mathbb{Z}$, and $\Pi(K_n) \cong \mathbb{Z}/2\mathbb{Z}$ for $n \ge 4$.

**Main declarations**

- `SimpleGraph.IsPleat`, `SimpleGraph.isPleat_top`, `SimpleGraph.not_isPleat_cycleGraph_four`.
- `SimpleGraph.Hom.IsSpiderPair`, `SimpleGraph.Hom.XHomotopicOneStep`, `SimpleGraph.Hom.XHomotopic`, `SimpleGraph.Hom.xHomotopic_iff_reflTransGen`, `SimpleGraph.Hom.IsSpiderPair.xHomotopicOneStep`.
- `SimpleGraph.Walk.Prunable`, `SimpleGraph.Walk.PruneStep`, `SimpleGraph.Walk.SpiderStep`, `SimpleGraph.Walk.XHomotopic`, `SimpleGraph.Walk.XHomotopicSameLengthRelEndpoints`, `SimpleGraph.fourCycleCell`, `SimpleGraph.Walk.xHomotopic_iff_relHomotopic_fourCycleCell`.
- `SimpleGraph.timesFundamentalGroup`, `SimpleGraph.Hom.mapTimesFundamentalGroup`, `SimpleGraph.Iso.timesFundamentalGroupMulEquiv`, `SimpleGraph.timesFundamentalGroup.lengthParityHom`.
- `SimpleGraph.subsingleton_timesFundamentalGroup_top_of_le_two`, `SimpleGraph.timesFundamentalGroupTopThreeMulEquiv`, `SimpleGraph.timesFundamentalGroupTopGeFourMulEquiv`, `SimpleGraph.top_threeWalk_xHomotopic_of_ge_four`.

**Sources**: [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Dochtermann 2008](https://doi.org/10.1016/j.ejc.2008.04.009), *Hom complexes and homotopy theory in the category of graphs*; [Babson, Barcelo, de Longueville & Laubenbacher 2006](https://doi.org/10.1007/s10801-006-9100-0), *Homotopy theory of graphs*


### Two-Generator Toeplitz Graphs and Cycle Decompositions

`PaperLib.Combinatorics.SimpleGraph.ToeplitzCycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/ToeplitzCycle.lean) · 1 public theorems · 2 definitions · 294 lines

Cycle isomorphisms and disjoint-union cycle decompositions for two-generator Toeplitz graphs $T_{a + b}\langle a, b \rangle$ and induced-hole embeddings into $T_n\langle a, b \rangle$ for $n \ge a + b$ with $b \ne 2a$.

**Main declarations**

- `SimpleGraph.cycleGraphIsoToeplitzGraph`: isomorphism $C_{a + b} \simeq_g T_{a + b}\langle a, b \rangle$ for coprime $1 \le a < b$.
- `SimpleGraph.toeplitzGraphTwoGenSumIso`: decomposition of $T_{a + b}\langle a, b \rangle$ into $\gcd(a, b)$ vertex-disjoint copies of $C_{(a + b)/\gcd(a, b)}$.
- `SimpleGraph.cycleGraphEmbeddingToeplitzGraph`: induced cycle embedding $C_{(a + b)/\gcd(a, b)} \hookrightarrow_g T_n\langle a, b \rangle$ of length at least $4$ when $b \ne 2a$ and $a + b \le n$.

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [van Dal, Tijssen, Tuza et al. 1996](https://doi.org/10.1016/0012-365x(95)00111-9), *Hamiltonian properties of Toeplitz graphs*


### Toeplitz Graphs, Symmetries, Directed Claws, and Modular Decompositions

`PaperLib.Combinatorics.SimpleGraph.ToeplitzGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/ToeplitzGraph.lean) · 18 public theorems · 9 definitions · 572 lines

Foundational definitions and structural lemmas for finite and infinite Toeplitz graphs (`SimpleGraph.toeplitzGraph`, `SimpleGraph.infToeplitzGraph`, `SimpleGraph.toeplitzTupleGraph`), reversal and shift symmetries, four-vertex and directed claw characterizations, modular residue-class decompositions (`SimpleGraph.toeplitzGraphMulIso`), and difference-closed finite sets of positive integers (`SimpleGraph.exists_arith_of_diff_closed`).

**Main declarations**

- **Definitions**: `SimpleGraph.toeplitzGraph`, `SimpleGraph.infToeplitzGraph`, `SimpleGraph.toeplitzTupleGraph`, `SimpleGraph.toeplitzGraphEmbeddingInf`.
- **Symmetries & induced embeddings**: `SimpleGraph.toeplitzGraphRevIso`, `SimpleGraph.toeplitzGraphShiftEmbedding`, `SimpleGraph.toeplitzGraphOffsetEmbedding`, `SimpleGraph.toeplitzTupleGraphPrefixEmbedding`.
- **Claw characterizations**: `SimpleGraph.isClawFree_iff_not_exists_claw`, `SimpleGraph.isClawFree_iff_isEmpty_completeBipartiteGraph_embedding`, `SimpleGraph.exists_claw_directed_of_not_isClawFree`.
- **Decompositions & arithmetic step sets**: `SimpleGraph.toeplitzGraphMulIso`, `SimpleGraph.exists_arith_of_diff_closed`.

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [van Dal, Tijssen, Tuza et al. 1996](https://doi.org/10.1016/0012-365x(95)00111-9), *Hamiltonian properties of Toeplitz graphs*


### Token Graphs

`PaperLib.Combinatorics.SimpleGraph.TokenGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TokenGraph.lean) · 24 public theorems · 10 definitions · 872 lines

This module develops the $k$-token graph `SimpleGraph.tokenGraph G k` of a simple graph `G` (Alavi--Behzad--Erdős--Lick 1991 for $k = 2$; Fabila-Monroy--Flores-Peñaloza--Huemer--Hurtado-- Urrutia--Wood 2012 in general), defined on the set `{s : Finset V // s.card = k}` of `k`-element subsets of `V`, where two `k`-subsets `s` and `t` are adjacent if and only if their symmetric difference `s.1 ∆ t.1` equals `{u, v}` for an edge `G.Adj u v`:

1. **Core definition and adjacency characterizations**: `SimpleGraph.tokenGraph`, `SimpleGraph.tokenGraph_def`, `SimpleGraph.tokenGraph_adj`, `SimpleGraph.instDecidableRelTokenGraphAdj`, `SimpleGraph.tokenGraph_adj_iff_exists_insert_erase`, `SimpleGraph.tokenGraph_adj_iff_card_inter_and_symmDiff`, and `SimpleGraph.card_symmDiff_eq_two_of_tokenGraph_adj`.
2. **Boundary cases and monotonicity**: edgelessness at `k = 0` (`SimpleGraph.tokenGraph_zero`), identification `SimpleGraph.tokenGraphOneIso` at `k = 1`, equality with the Johnson graph on complete graphs (`SimpleGraph.tokenGraph_top_eq_johnsonGraph`), monotonicity (`SimpleGraph.tokenGraph_mono`), and containment in `johnsonGraph` (`SimpleGraph.tokenGraph_le_johnsonGraph`).
3. **Functoriality and complement symmetry**: induced embeddings `SimpleGraph.tokenGraphMap`, isomorphisms `SimpleGraph.tokenGraphIso`, complement duality `SimpleGraph.tokenGraphComplIso`, and self-complementarity `SimpleGraph.tokenGraphComplIsoSelf` when `Fintype.card V = 2 * k`.
4. **Edge-count formula and concrete witnesses**: Fabila-Monroy et al.'s edge-count identity `SimpleGraph.card_edgeFinset_tokenGraph` (`#(tokenGraph G k).edgeFinset = (Fintype.card V - 2).choose (k - 1) * #G.edgeFinset` for `1 ≤ k`), together with concrete `[Nontrivial]` evaluations on `Fin 4`.

**Main declarations**

- `SimpleGraph.tokenGraph`, `SimpleGraph.tokenGraph_def`, `SimpleGraph.tokenGraph_adj`, `SimpleGraph.instDecidableRelTokenGraphAdj`, `SimpleGraph.tokenGraph_adj_iff_exists_insert_erase`, `SimpleGraph.tokenGraph_adj_iff_card_inter_and_symmDiff`, `SimpleGraph.card_symmDiff_eq_two_of_tokenGraph_adj`
- `SimpleGraph.tokenGraph_zero`, `SimpleGraph.tokenGraphOneIso`, `SimpleGraph.tokenGraphOneIso_apply`, `SimpleGraph.tokenGraphOneIso_symm_apply`, `SimpleGraph.tokenGraph_top_eq_johnsonGraph`, `SimpleGraph.tokenGraph_mono`, `SimpleGraph.tokenGraph_le_johnsonGraph`
- `SimpleGraph.tokenGraphMap`, `SimpleGraph.tokenGraphMap_apply_val`, `SimpleGraph.tokenGraphMap_id`, `SimpleGraph.tokenGraphMap_comp`, `SimpleGraph.tokenGraphIso`, `SimpleGraph.tokenGraphIso_apply_val`, `SimpleGraph.tokenGraphIso_symm_apply_val`, `SimpleGraph.tokenGraphIso_refl`, `SimpleGraph.tokenGraphIso_trans`, `SimpleGraph.tokenGraphComplIso`, `SimpleGraph.tokenGraphComplIso_apply_val`, `SimpleGraph.tokenGraphComplIso_symm_apply_val`, `SimpleGraph.tokenGraphComplIsoSelf`, `SimpleGraph.tokenGraphComplIsoSelf_apply_val`
- `SimpleGraph.card_edgeFinset_tokenGraph`, `SimpleGraph.card_edgeFinset_tokenGraph_cycleGraph_four_two`, `SimpleGraph.card_edgeFinset_tokenGraph_bot_fin_four_two`

**Sources**: [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Fabila-Monroy, Flores-Peñaloza, Huemer et al. 2011](https://doi.org/10.1007/s00373-011-1055-9), *Token Graphs*; [Alavi, Lick & Liu 2002](https://doi.org/10.1007/s003730200055), *Survey of Double Vertex Graphs*


### Token Graphs and Two-Token Graphs

`PaperLib.Combinatorics.SimpleGraph.TokenGraph.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TokenGraph/Basic.lean) · 71 public theorems · 14 definitions · 1,361 lines

Reusable theory of `k`-token graphs `G.kTokenGraph k` and two-token graphs `G.twoTokenGraph`: functorial symmetries, local neighborhood and codegree identities, marked edges and twins, connectivity and distance to edge stars, and the four-cycle codegree-two dichotomy.

**Main declarations**

- **Token graphs**: `SimpleGraph.kTokenGraph`, `SimpleGraph.kTokenGraph_def`, `SimpleGraph.kTokenGraph_adj`, `SimpleGraph.kTokenGraph_eq_tokenGraph`, `SimpleGraph.tokenGraph_adj_iff_exists_sdiff`, `SimpleGraph.tokenGraph_adj_iff_exists_insert_sdiff`, `SimpleGraph.Iso.tokenGraph`, `SimpleGraph.tokenGraphAutHom`, `SimpleGraph.kTokenGraphOneIso`, `SimpleGraph.tokenGraphComplIsoNatCard`.
- **Two-token graphs & pairs**: `SimpleGraph.twoTokenGraph`, `SimpleGraph.tokenPair`, `SimpleGraph.tokenPair_def`, `SimpleGraph.tokenPair_comm`, `SimpleGraph.mem_tokenPair_iff`, `SimpleGraph.coe_tokenPair`, `SimpleGraph.val_tokenPair`, `SimpleGraph.tokenPair_eq_iff`, `SimpleGraph.exists_tokenPair_eq`, `SimpleGraph.offDiagSym2EquivTokenTwo`, `SimpleGraph.tokenGraph_two_adj_tokenPair_left`, `SimpleGraph.tokenGraph_two_adj_tokenPair_right`, `SimpleGraph.not_twoTokenGraph_adj_of_disjoint`, `SimpleGraph.not_adj_tokenPair_of_disjoint`, `SimpleGraph.not_adj_tokenPair_of_ne`, `SimpleGraph.twoTokenGraph_adj_iff`, `SimpleGraph.Iso.twoToken`, `SimpleGraph.twoTokenAutHom`, `SimpleGraph.tokenGraph_two_apply_tokenPair`, `SimpleGraph.coe_twoToken_inter_eq_singleton`, `SimpleGraph.twoToken_injective_of_exists_ne`, `SimpleGraph.twoToken_injective`, `SimpleGraph.tokenEdgeSet`, `SimpleGraph.tokenEdgeEquiv`, `SimpleGraph.tokenEdgeStar`, `SimpleGraph.isTwin_iff_neighborSet_sdiff_eq`.
- **Identities, connectivity & four-cycles**: `SimpleGraph.neighborSet_twoTokenGraph_tokenPair`, `SimpleGraph.ncard_neighborSet_twoTokenGraph_of_adj`, `SimpleGraph.ncard_neighborSet_twoTokenGraph_of_not_adj`, `SimpleGraph.degree_twoTokenGraph_tokenPair`, `SimpleGraph.ncard_commonNeighbors_twoTokenGraph_tokenPair_shared`, `SimpleGraph.ncard_commonNeighbors_twoTokenGraph_tokenPair_disjoint`, `SimpleGraph.natCard_tokenTwo_eq_choose_two`, `SimpleGraph.natCard_edgeSet_twoTokenGraph`, `SimpleGraph.neighborSet_inter_tokenEdgeSet_tokenPair`, `SimpleGraph.isTwin_iff_neighborSet_subset_tokenEdgeSet`, `SimpleGraph.isTwin_iff_ne_and_neighborSet_subset_tokenEdgeSet`, `SimpleGraph.Connected.iInf_edist_tokenPair_tokenEdgeStar`, `SimpleGraph.Connected.twoTokenGraph`, `SimpleGraph.Connected.sInf_dist_tokenPair_tokenEdgeStar`, `SimpleGraph.twoTokenGraph_connected_iff`, `SimpleGraph.twoTokenGraph_fourCycle_dichotomy`, `SimpleGraph.nonempty_iso_twoTokenGraph_top_fin_three`, `SimpleGraph.natCard_edgeSet_twoTokenGraph_pathGraph_four`.

**Literature-linked results**

- *theorem, close match* — Establishes degree and codegree formulas, connectivity and distance bounds to edge stars, and four-cycle characterizations in two-token graphs. (71 declarations; Fabila-Monroy, Flores-Peñaloza, Huemer et al. 2011; Audenaert, Godsil, Royle & Rudolph 2006; Carballosa, Fabila-Monroy, Leaños & Rivera 2017)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Fabila-Monroy, Flores-Peñaloza, Huemer et al. 2011](https://doi.org/10.1007/s00373-011-1055-9), *Token Graphs*; [Audenaert, Godsil, Royle & Rudolph 2006](https://doi.org/10.1016/j.jctb.2006.04.002), *Symmetric squares of graphs*; [Carballosa, Fabila-Monroy, Leaños & Rivera 2017](https://doi.org/10.7151/dmgt.1959), *Regularity and planarity of token graphs*


### Independent Set Reconfiguration Under Token Jumping

`PaperLib.Combinatorics.SimpleGraph.TokenJumping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TokenJumping.lean) · 58 public theorems · 6 definitions · 1,003 lines

This module develops independent set reconfiguration under the token jumping (TJ) rule on simple graphs (`SimpleGraph V`). Two finite independent sets `I` and `J` are adjacent under a single token jump (`TokenJumpAdj`) when `J` is obtained from `I` by replacing one vertex `v ∈ I` with a vertex `w ∉ I`, formulated without decidable equality on `V`. We construct the token jumping reconfiguration graph `tokenJumpGraph`, establish isomorphism invariance `Iso.tokenJumpGraphIso`, develop reachability (`TokenJumpReachable`), subset-restricted reachability (`TokenJumpReachableWithin`), induced-subgraph transport, and chain characterizations (`IsTokenJumpSeq`). We then prove structural reconfiguration and independent-set bounds: reconfiguration inside a common independent set, 2-token reconfiguration in `C_4`-free subgraphs, and independent-set lower bounds from proper colorings, forests, single-vertex deletions yielding forests, and connected graphs of maximum degree at most `2`.

**Main definitions**

- `PaperLib.SimpleGraph.TokenJumpAdj`
- `PaperLib.SimpleGraph.tokenJumpGraph`
- `PaperLib.SimpleGraph.Iso.tokenJumpGraphIso`
- `PaperLib.SimpleGraph.TokenJumpReachable`
- `PaperLib.SimpleGraph.TokenJumpReachableWithin`
- `PaperLib.SimpleGraph.IsTokenJumpSeq`

**Main results**

- `PaperLib.SimpleGraph.tokenJumpAdj_iff_insert_erase`, `PaperLib.SimpleGraph.tokenJumpAdj_iff_sdiff_card_eq_one`, `PaperLib.SimpleGraph.TokenJumpAdj.symm`, `PaperLib.SimpleGraph.TokenJumpAdj.irrefl`, `PaperLib.SimpleGraph.TokenJumpAdj.card_eq`, `PaperLib.SimpleGraph.TokenJumpAdj.sdiff_card_eq_one`, `PaperLib.SimpleGraph.Iso.tokenJumpAdj_iff`, `PaperLib.SimpleGraph.tokenJumpAdj_induce_iff`
- `PaperLib.SimpleGraph.tokenJumpGraph_adj`, `PaperLib.SimpleGraph.Iso.tokenJumpGraphIso_refl`, `PaperLib.SimpleGraph.Iso.tokenJumpGraphIso_trans`
- `PaperLib.SimpleGraph.TokenJumpReachable.symm`, `PaperLib.SimpleGraph.TokenJumpReachable.card_eq`, `PaperLib.SimpleGraph.Iso.tokenJumpReachable_iff`, `PaperLib.SimpleGraph.tokenJumpReachable_iff_reachable_tokenJumpGraph`
- `PaperLib.SimpleGraph.TokenJumpReachableWithin.mono_set`, `PaperLib.SimpleGraph.tokenJumpReachable_induce_iff`, `PaperLib.SimpleGraph.tokenJumpReachableWithin_iff_induce`
- `PaperLib.SimpleGraph.IsTokenJumpSeq.reverse`, `PaperLib.SimpleGraph.IsTokenJumpSeq.append`, `PaperLib.SimpleGraph.tokenJumpReachable_iff_exists_isTokenJumpSeq`, `PaperLib.SimpleGraph.tokenJumpReachableWithin_iff_exists_isTokenJumpSeq`
- `PaperLib.SimpleGraph.tokenJumpReachableWithin_of_subset_isIndepSet`, `PaperLib.SimpleGraph.tokenJumpReachableWithin_of_card_two_of_no_fourCycle`
- `PaperLib.SimpleGraph.exists_isIndepSet_mul_card_ge_of_colorable`, `PaperLib.SimpleGraph.exists_isIndepSet_two_mul_card_ge_of_isAcyclic`, `PaperLib.SimpleGraph.exists_isIndepSet_two_mul_card_add_one_ge_of_isAcyclic_delete`, `PaperLib.SimpleGraph.exists_isAcyclic_delete_of_connected_ncard_le_two`, `PaperLib.SimpleGraph.exists_isIndepSet_two_mul_card_add_one_ge_of_connected_ncard_le_two`, `PaperLib.SimpleGraph.exists_isIndepSet_two_mul_card_add_one_ge_of_connected_of_degree_le_two`, `PaperLib.SimpleGraph.exists_isIndepSet_two_mul_card_add_one_ge_of_connected_of_maxDegree_le_two`

**Sources**: [Ito, Kamiński & Ono 2014](https://doi.org/10.1007/978-3-319-13075-0_17), *Fixed-Parameter Tractability of Token Jumping on Planar Graphs*


### Token Swapping on Complete Split Graphs

`PaperLib.Combinatorics.SimpleGraph.TokenSwapping.CompleteSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TokenSwapping/CompleteSplit.lean) · 37 public theorems · 4 definitions · 1,421 lines

This module develops the exact token swapping distance formula of Yasui, Abe, Yamanaka, and Hirayama (2015) on complete split graphs and its general independent-set lower bound under standard Lean axioms:

1. **Complete split graphs and completions (`PaperLib.SimpleGraph.IsCompleteSplit`, `PaperLib.SimpleGraph.completeSplitCompletion`)**: vertex partition into an independent set $I$ and a clique $K = V \setminus I$ joined completely to $I$, connectivity whenever $K$ is nonempty, and the complete split completion of any graph relative to an independent set $I$.
2. **Complete split swap potential (`PaperLib.SimpleGraph.nonFixedSubCycles`, `PaperLib.SimpleGraph.splitSwapPotential`)**: the potential \[ \Phi_I(\sigma) = |V| - c(\sigma) + 2|\mathcal{C}_I(\sigma)|, \] where $c(\sigma)$ is the orbit count of $\sigma$ and $\mathcal{C}_I(\sigma)$ is the finset of nontrivial cycles of $\sigma$ contained entirely in $I$.
3. **Cycle-update laws for left multiplication by a transposition**: merging two disjoint cycles decreases `TauCeti.orbitCount` by $1$, and splitting a cycle along two distinct points increases `TauCeti.orbitCount` by $1$, with explicit descriptions of `Equiv.Perm.permOrbit` and `Equiv.Perm.orbitsFinset`.
4. **Exact formula and general lower bound**:
- `PaperLib.SimpleGraph.IsCompleteSplit.splitSwapPotential_le_add_one_of_adj` and `PaperLib.SimpleGraph.IsCompleteSplit.splitSwapPotential_le_length`: single-swap step bound and sequence-length lower bound;
- `PaperLib.SimpleGraph.IsCompleteSplit.exists_adj_splitSwapPotential_eq`: existence of a potential-decreasing adjacent swap whenever $K \ne \emptyset$ and $\sigma \ne 1$;
- `PaperLib.SimpleGraph.IsCompleteSplit.tokenSwapDist_eq_splitSwapPotential`: exact equality $\mathrm{tokenSwapDist}_{H'}(\sigma) = \Phi_I(\sigma)$ on complete split graphs;
- `PaperLib.SimpleGraph.splitSwapPotential_le_length_of_isIndepSet`, `PaperLib.SimpleGraph.Connected.splitSwapPotential_le_tokenSwapDist`, and `PaperLib.SimpleGraph.tokenSwapDist_top_eq`: general independent-set lower bound and complete-graph specialization.

**Main definitions**

- `PaperLib.SimpleGraph.IsCompleteSplit`: predicate for a finite complete split graph with independent part $I$ and clique part $K$.
- `PaperLib.SimpleGraph.completeSplitCompletion`: complete split completion of a graph relative to a vertex subset $I$.
- `PaperLib.SimpleGraph.nonFixedSubCycles`: finset of nontrivial cycles of a permutation contained wholly in $I$.
- `PaperLib.SimpleGraph.splitSwapPotential`: complete split swap potential $|V| - c(\sigma) + 2|\mathcal{C}_I(\sigma)|$.

**Main results**

- `PaperLib.SimpleGraph.isCompleteSplit_def`, `PaperLib.SimpleGraph.isCompleteSplit_iff`, `PaperLib.SimpleGraph.IsCompleteSplit.connected`: complete split graph API and connectivity.
- `PaperLib.SimpleGraph.completeSplitCompletion_def`, `PaperLib.SimpleGraph.completeSplitCompletion_adj`, `PaperLib.SimpleGraph.IsIndepSet.completeSplitCompletion_adj`, `PaperLib.SimpleGraph.le_completeSplitCompletion`, `PaperLib.SimpleGraph.IsIndepSet.isCompleteSplit_completeSplitCompletion`, `PaperLib.SimpleGraph.IsIndepSet.connected_completeSplitCompletion`: complete split completion API.
- `PaperLib.SimpleGraph.nonFixedSubCycles_def`, `PaperLib.SimpleGraph.mem_nonFixedSubCycles`, `PaperLib.SimpleGraph.nonFixedSubCycles_one`, `PaperLib.SimpleGraph.nonFixedSubCycles_inv`, `PaperLib.SimpleGraph.splitSwapPotential_def`, `PaperLib.SimpleGraph.splitSwapPotential_one`, `PaperLib.SimpleGraph.splitSwapPotential_inv`: basic invariants of the split swap potential.
- `PaperLib.SimpleGraph.IsCompleteSplit.splitSwapPotential_swap_mul_le_add_one`, `PaperLib.SimpleGraph.IsCompleteSplit.splitSwapPotential_le_add_one_of_adj`, `PaperLib.SimpleGraph.IsCompleteSplit.splitSwapPotential_mul_swap_le_add_one`, `PaperLib.SimpleGraph.IsCompleteSplit.splitSwapPotential_le_length`, `PaperLib.SimpleGraph.IsCompleteSplit.splitSwapPotential_le_tokenSwapDist`, `PaperLib.SimpleGraph.IsCompleteSplit.exists_adj_splitSwapPotential_eq`, `PaperLib.SimpleGraph.IsCompleteSplit.tokenSwapDist_eq_splitSwapPotential`: exact token swapping theorem on complete split graphs.
- `PaperLib.SimpleGraph.splitSwapPotential_le_length_of_isIndepSet`, `PaperLib.SimpleGraph.splitSwapPotential_le_tokenSwapDist_of_exists`, `PaperLib.SimpleGraph.Connected.splitSwapPotential_le_tokenSwapDist`, `PaperLib.SimpleGraph.tokenSwapDist_top_eq`: independent-set lower bound and complete-graph formula.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Bonnet, Miltzow & Rzążewski 2017](https://doi.org/10.1007/s00453-017-0387-0), *Complexity of Token Swapping and Its Variants*; [Kawahara, Saitoh & Yoshinaka 2017](https://doi.org/10.1007/978-3-319-53925-6_35), *The Time Complexity of the Token Swapping Problem and Its Parallel Variants*; [Kawahara, Saitoh & Yoshinaka 2019](https://doi.org/10.7155/jgaa.00483), *The Time Complexity of Permutation Routing via Matching, Token Swapping and a Variant*


### Token Swapping on Simple Graphs: Definitions and Basic Properties

`PaperLib.Combinatorics.SimpleGraph.TokenSwapping.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TokenSwapping/Defs.lean) · 43 public theorems · 4 definitions · 546 lines

Flags: 1 formalization caveat

This module introduces the foundational definitions and basic algebraic properties of the token swapping problem on an undirected simple graph $H = (V, E(H))$ under standard Lean axioms:

1. **Adjacent transpositions (`PaperLib.SimpleGraph.IsAdjSwap`)**: permutations of the form $\mathrm{swap}(u, v)$ for adjacent vertices $\{u, v\} \in E(H)$, closed under inversion and having permutation sign $-1$.
2. **Swap sequences (`PaperLib.SimpleGraph.applySwapSeq`, `PaperLib.SimpleGraph.IsSwapSeq`)**: sequential application `S.reverse.prod` of a list of transpositions, reversal duality, subgraph monotonicity, and parity congruence with `Equiv.Perm.sign`.
3. **Reachability and token swapping distance (`PaperLib.SimpleGraph.tokenSwapDist`)**: generation of $\mathrm{Perm}(V)$ by adjacent swaps on finite connected graphs (`PaperLib.SimpleGraph.Connected.exists_isSwapSeq`), minimum swap sequence length `tokenSwapDist`, inversion invariance, subgraph anti-monotonicity, and concrete evaluations on the $3$-vertex path $P_3$ and triangle $K_3$.

**Main definitions**

- `PaperLib.SimpleGraph.IsAdjSwap`: adjacent-transposition predicate for a simple graph.
- `PaperLib.SimpleGraph.applySwapSeq`: sequential product `S.reverse.prod` of a list of swaps.
- `PaperLib.SimpleGraph.IsSwapSeq`: valid swap sequence realizing a permutation on a simple graph.
- `PaperLib.SimpleGraph.tokenSwapDist`: minimum length of a valid swap sequence realizing a permutation.

**Main results**

- `PaperLib.SimpleGraph.isAdjSwap_swap_iff`, `PaperLib.SimpleGraph.IsAdjSwap.inv`, `PaperLib.SimpleGraph.IsAdjSwap.sign`: basic API for adjacent transpositions.
- `PaperLib.SimpleGraph.applySwapSeq_reverse_of_forall_isAdjSwap`, `PaperLib.SimpleGraph.sign_applySwapSeq_of_forall_isAdjSwap`: reversal and sign formulas for swap sequences.
- `PaperLib.SimpleGraph.IsSwapSeq.reverse`, `PaperLib.SimpleGraph.IsSwapSeq.mono`, `PaperLib.SimpleGraph.IsSwapSeq.neg_one_pow_length`, `PaperLib.SimpleGraph.IsSwapSeq.length_mod_two_eq`: reversal duality, subgraph monotonicity, and parity law.
- `PaperLib.SimpleGraph.Connected.exists_isSwapSeq`, `PaperLib.SimpleGraph.Connected.exists_isSwapSeq_length_eq`, `PaperLib.SimpleGraph.Connected.tokenSwapDist_mono`, `PaperLib.SimpleGraph.tokenSwapDist_inv`, `PaperLib.SimpleGraph.tokenSwapDist_one`, `PaperLib.SimpleGraph.Connected.tokenSwapDist_eq_zero_iff`, `PaperLib.SimpleGraph.IsAdjSwap.tokenSwapDist_eq_one`: reachability and distance invariants.
- `PaperLib.SimpleGraph.tokenSwapDist_pathGraph_three_swap`, `PaperLib.SimpleGraph.tokenSwapDist_top_three_swap`, `PaperLib.SimpleGraph.tokenSwapDist_top_three_finRotate`: exact evaluations on $P_3$ and $K_3$.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Bonnet, Miltzow & Rzążewski 2017](https://doi.org/10.1007/s00453-017-0387-0), *Complexity of Token Swapping and Its Variants*; [Kawahara, Saitoh & Yoshinaka 2017](https://doi.org/10.1007/978-3-319-53925-6_35), *The Time Complexity of the Token Swapping Problem and Its Parallel Variants*


### Distance Lower Bounds and Walk-Avoidance Bridges for Token Swapping

`PaperLib.Combinatorics.SimpleGraph.TokenSwapping.DistanceBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TokenSwapping/DistanceBound.lean) · 6 public theorems · 0 definitions · 217 lines

This module develops classical metric lower bounds for the token swapping distance on a simple graph $H$ together with vertex-deletion walk/path distance equivalences under standard Lean axioms:

1. **Basic distance lower bound**:
- `PaperLib.SimpleGraph.sum_dist_le_two_mul_length`: every valid swap sequence $S$ realizing $\sigma$ satisfies $\sum_{v \in V} \mathrm{dist}_H(v, \sigma(v)) \le 2 |S|$.
- `PaperLib.SimpleGraph.Connected.ceil_half_sum_dist_le_tokenSwapDist`: on a finite connected graph $H$, $\lceil \frac{1}{2} \sum_{v \in V} \mathrm{dist}_H(v, \sigma(v)) \rceil \le \mathrm{tokenSwapDist}_H(\sigma)$.
2. **Vertex-deletion walk and path distance bridges**:
- `PaperLib.SimpleGraph.le_edist_induce_ne_iff_forall_walk`, `PaperLib.SimpleGraph.le_edist_induce_ne_iff_forall_path`, `PaperLib.SimpleGraph.Reachable.le_dist_induce_ne_iff_forall_walk`, `PaperLib.SimpleGraph.Reachable.le_dist_induce_ne_iff_forall_path`: equivalence between distance lower bounds in the vertex-deleted induced subgraph $H[V \setminus \{b\}]$ and walk/path avoidance lower bounds in $H$.

**Main results**

- `PaperLib.SimpleGraph.sum_dist_le_two_mul_length`, `PaperLib.SimpleGraph.Connected.ceil_half_sum_dist_le_tokenSwapDist`: basic distance lower bound.
- `PaperLib.SimpleGraph.le_edist_induce_ne_iff_forall_walk`, `PaperLib.SimpleGraph.le_edist_induce_ne_iff_forall_path`, `PaperLib.SimpleGraph.Reachable.le_dist_induce_ne_iff_forall_walk`, `PaperLib.SimpleGraph.Reachable.le_dist_induce_ne_iff_forall_path`: walk-avoidance / vertex-deletion distance bridge.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Bonnet, Miltzow & Rzążewski 2017](https://doi.org/10.1007/s00453-017-0387-0), *Complexity of Token Swapping and Its Variants*; [Kawahara, Saitoh & Yoshinaka 2017](https://doi.org/10.1007/978-3-319-53925-6_35), *The Time Complexity of the Token Swapping Problem and Its Parallel Variants*


### Maximum Independent Set Upper Bound for Token Swapping

`PaperLib.Combinatorics.SimpleGraph.TokenSwapping.MaxIndependentSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TokenSwapping/MaxIndependentSet.lean) · 20 public theorems · 2 definitions · 763 lines

This module develops the maximum independent set diameter bounds, walk-slide reduction, and inductive upper bound for the token swapping problem on finite connected graphs under standard Lean axioms:

1. **Maximum independent sets (`PaperLib.SimpleGraph.IsMaxIndepSet`)**: predicate asserting that `I` is an independent set of maximum cardinality in `H`, existence on every finite graph (`PaperLib.SimpleGraph.exists_isMaxIndepSet`), and nonemptiness on nonempty graphs.
2. **Independent-set diameter bounds**: on any finite connected graph `H` with maximum independent set `I`, every pair of vertices `u, v : V` satisfies
- `H.dist u v ≤ 2 * (Fintype.card V - I.card)` (valid for every independent set `I`), and
- `H.dist u v ≤ 2 * I.card - 1` (using maximality of `I` on alternating shortest-path layers).
3. **Walk-slide reduction and non-cut vertices**: sliding a token along a walk `p : H.Walk u v` in `p.length` adjacent swaps (`PaperLib.SimpleGraph.Walk.walkSlideSeq`), existence of a non-cut vertex on every finite connected graph with at least `2` vertices (`PaperLib.SimpleGraph.Connected.exists_noncut_vertex`), and vertex-deletion reduction for `tokenSwapDist`.
4. **Maximum independent set upper bound** (`PaperLib.SimpleGraph.Connected.tokenSwapDist_le_of_isMaxIndepSet`): for every finite connected graph `H` on $n = |V|$ vertices, maximum independent set $I \subseteq V$, and permutation $\sigma \in \mathrm{Perm}(V)$, \[ \mathrm{tokenSwapDist}_H(\sigma) \le (|V| - |I|)(2|I| - 1) \le \binom{|V|}{2} - \binom{2|I| - |V|}{2} \le \binom{|V|}{2}, \] together with the complete-graph specialization $\mathrm{tokenSwapDist}_{K_n}(\sigma) \le n - 1$ and sharpness witnesses on $P_3$, $K_3$, and the star graph $K_{1, 4}$.

**Main definitions**

- `PaperLib.SimpleGraph.IsMaxIndepSet`: predicate asserting that a finite vertex subset is an independent set of maximum cardinality.
- `PaperLib.SimpleGraph.Walk.walkSlideSeq`: sequence of adjacent transpositions sliding a token along a walk.

**Main results**

- `PaperLib.SimpleGraph.isMaxIndepSet_def`, `PaperLib.SimpleGraph.isMaxIndepSet_iff`, `PaperLib.SimpleGraph.exists_isMaxIndepSet`: maximum independent set API and existence.
- `PaperLib.SimpleGraph.IsIndepSet.dist_le_two_mul_card_compl`, `PaperLib.SimpleGraph.IsMaxIndepSet.dist_le_two_mul_card_sub_one`, `PaperLib.SimpleGraph.IsMaxIndepSet.dist_le_min`: shortest-path distance bounds via independent sets.
- `PaperLib.SimpleGraph.Connected.exists_noncut_vertex`, `PaperLib.SimpleGraph.Connected.tokenSwapDist_le_dist_add_induce_ne`: walk-slide and vertex-deletion reduction.
- `PaperLib.SimpleGraph.Connected.tokenSwapDist_le_of_isMaxIndepSet`, `PaperLib.SimpleGraph.Connected.tokenSwapDist_le_choose_sub_of_isMaxIndepSet`, `PaperLib.SimpleGraph.Connected.tokenSwapDist_le_choose`, `PaperLib.SimpleGraph.tokenSwapDist_top_le`: main upper bounds on `tokenSwapDist`.
- `PaperLib.SimpleGraph.isMaxIndepSet_pathGraph_three`, `PaperLib.SimpleGraph.isMaxIndepSet_top_three`: sharpness witnesses on $P_3$ and $K_3$.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Bonnet, Miltzow & Rzążewski 2017](https://doi.org/10.1007/s00453-017-0387-0), *Complexity of Token Swapping and Its Variants*; [Kawahara, Saitoh & Yoshinaka 2017](https://doi.org/10.1007/978-3-319-53925-6_35), *The Time Complexity of the Token Swapping Problem and Its Parallel Variants*


### Topological Trees, Rooted Leaves, Canonical Suppression, and Outdegree-1 Contraction

`PaperLib.Combinatorics.SimpleGraph.TopologicalTree.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TopologicalTree/Basic.lean) · 101 public theorems · 15 definitions · 1,457 lines

This module develops rooted leaves, topological (series-reduced / homeomorphically irreducible) rooted trees, unary-node suppression and tree invariants on Edmonds' canonical tree shapes `SimpleGraph.CanonTree`, and outdegree-`1` vertex suppression on finite rooted trees under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Rooted leaves**: `PaperLib.SimpleGraph.IsTree.rootedLeaves`, `PaperLib.SimpleGraph.IsTree.IsRootedLeaf`, `PaperLib.SimpleGraph.IsTree.rootedLeafFinset`, `SimpleGraph.RootedTreeIso` preservation, nonemptiness on finite trees, `PaperLib.SimpleGraph.IsTree.rootedLeaves_eq_singleton_root_iff`, and bridges to `SimpleGraph.IsLeaf` and `G.degree v = 1` when `2 ≤ Nat.card V`.
2. **Topological trees and rooted stars**: `PaperLib.SimpleGraph.IsTopologicalTree`, isomorphism invariance, full `m`-ary specialization for `m ≠ 1`, star-graph characterization for `Nat.card V ≠ 2`, and positive/negative witnesses (`pathGraph 1`, `starGraph (none : Option (Fin 3))`, `pathGraph 3`).
3. **`CanonTree` suppression and leaf count**: `PaperLib.SimpleGraph.CanonTree.IsTopological`, `PaperLib.SimpleGraph.CanonTree.suppress`, `PaperLib.SimpleGraph.CanonTree.leafCount`, and exact `SimpleGraph.canonLabel` bridges for leaf counts and topologicality on finite rooted trees.
4. **Outdegree-`1` suppression on finite rooted trees**: `PaperLib.SimpleGraph.IsTree.keptVerts`, `PaperLib.SimpleGraph.IsTree.collapseMap`, `PaperLib.SimpleGraph.IsTree.suppressedRoot`, `PaperLib.SimpleGraph.suppressedTree`, its tree and topological-tree proofs via `SimpleGraph.isAcyclic_of_forall_adj_le_eq`, commutation with `PaperLib.SimpleGraph.CanonTree.suppress`, rooted-leaf bijection via `Subtype.val`, identity isomorphism on topological trees, and `SimpleGraph.RootedTreeIso` invariance.

**Main definitions**

- `PaperLib.SimpleGraph.IsTree.rootedLeaves`, `PaperLib.SimpleGraph.IsTree.IsRootedLeaf`, `PaperLib.SimpleGraph.RootedTreeIso.rootedLeavesEquiv`, `PaperLib.SimpleGraph.IsTree.rootedLeafFinset`
- `PaperLib.SimpleGraph.IsTopologicalTree`
- `PaperLib.SimpleGraph.CanonTree.IsTopological`, `PaperLib.SimpleGraph.CanonTree.suppress`, `PaperLib.SimpleGraph.CanonTree.leafCount`
- `PaperLib.SimpleGraph.IsTree.keptVerts`, `PaperLib.SimpleGraph.IsTree.collapseMap`, `PaperLib.SimpleGraph.IsTree.suppressedRoot`, `PaperLib.SimpleGraph.suppressedTree`, `PaperLib.SimpleGraph.suppressedTreeChildrenEquiv`, `PaperLib.SimpleGraph.suppressedTreeRootedLeavesEquiv`, `PaperLib.SimpleGraph.IsTopologicalTree.suppressedTreeRootedTreeIso`

**Main results**

- `PaperLib.SimpleGraph.RootedTreeIso.isRootedLeaf_iff`, `PaperLib.SimpleGraph.RootedTreeIso.image_rootedLeaves`, `PaperLib.SimpleGraph.IsTree.nonempty_rootedLeaves`, `PaperLib.SimpleGraph.IsTree.rootedLeaves_eq_singleton_root_iff`, `PaperLib.SimpleGraph.IsTree.isRootedLeaf_iff_isLeaf_and_ne_root`
- `PaperLib.SimpleGraph.RootedTreeIso.isTopologicalTree_iff`, `PaperLib.SimpleGraph.IsRootedFullKaryTree.isTopologicalTree`, `PaperLib.SimpleGraph.isTopologicalTree_starGraph_iff`, `PaperLib.SimpleGraph.IsTree.isTopologicalTree_starGraph`
- `PaperLib.SimpleGraph.CanonTree.isCanon_suppress`, `PaperLib.SimpleGraph.CanonTree.isTopological_suppress`, `PaperLib.SimpleGraph.CanonTree.suppress_eq_self_of_isTopological`, `PaperLib.SimpleGraph.CanonTree.leafCount_pos`, `PaperLib.SimpleGraph.CanonTree.leafCount_suppress`, `PaperLib.SimpleGraph.canonLabel_leafCount_eq_ncard_rootedLeaves`, `PaperLib.SimpleGraph.isTopologicalTree_iff_isTopological_canonLabel`
- `PaperLib.SimpleGraph.isTree_suppressedTree`, `PaperLib.SimpleGraph.isTopologicalTree_suppressedTree`, `PaperLib.SimpleGraph.canonLabel_suppressedTree`, `PaperLib.SimpleGraph.IsTopologicalTree.nonempty_rootedTreeIso_suppressedTree`, `PaperLib.SimpleGraph.nonempty_rootedTreeIso_suppressedTree`

**Literature-linked results**

- *theorem, close match* — Proves isomorphism invariance of rooted leaves, topological reduction correctness, leaf-count preservation, and homeomorphically irreducible invariants. (101 declarations; Harary & Prins 1959; Otter 1948; Walsh 1982; Albertson, Berman, Hutchinson & Thomassen 1990)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Harary & Prins 1959](https://doi.org/10.1007/bf02559543), *The number of homeomorphically irreducible trees, and other species*; [Otter 1948](https://doi.org/10.2307/1969046), *The Number of Trees*; [Walsh 1982](https://doi.org/10.1016/0095-8956(82)90072-7), *Counting labelled three-connected and homeomorphically irreducible two-connected graphs*; [Albertson, Berman, Hutchinson & Thomassen 1990](https://doi.org/10.1002/jgt.3190140212), *Graphs with homeomorphically irreducible spanning trees*


### Most Recent Common Ancestors, Leaf-Induced Subtrees, and Branch Decomposition

`PaperLib.Combinatorics.SimpleGraph.TopologicalTree.LeafInduced` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TopologicalTree/LeafInduced.lean) · 59 public theorems · 10 definitions · 1,479 lines

This module develops most recent common ancestors (MRCAs) and subtree-hull characterizations on rooted trees, leaf-induced topological subtrees and their canonical isomorphism-type enumeration on finite rooted trees, the recursive branch decomposition theorem, the universal leaf-cardinality lower bound, and the exact star-graph evaluation (with a concrete strict-inequality witness), under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.SimpleGraph.IsTree.mrca`
- `PaperLib.SimpleGraph.IsTree.leafInducedSubtree`, `PaperLib.SimpleGraph.IsTree.leafInducedRoot`, `PaperLib.SimpleGraph.leafInducedSubtreeRootedLeavesEquiv`, `PaperLib.SimpleGraph.IsTree.leafInducedCanon`
- `PaperLib.SimpleGraph.IsTree.leafInducedIsoSetoid`, `PaperLib.SimpleGraph.IsTree.leafInducedCount`, `PaperLib.SimpleGraph.IsTree.leafInducedCanonFinset`, `PaperLib.SimpleGraph.IsTree.leafInducedQuotientEquivCanonFinset`
- `PaperLib.SimpleGraph.asymClawStar`

**Main results**

- `PaperLib.SimpleGraph.IsTree.isInduced_of_isSubtree`, `PaperLib.SimpleGraph.IsTree.existsUnique_mrca`, `PaperLib.SimpleGraph.IsTree.isAncestor_mrca_iff`, `PaperLib.SimpleGraph.IsTree.verts_subtreeHull_eq`, `PaperLib.SimpleGraph.IsTree.isChild_coe_subtreeHull_iff`, `PaperLib.SimpleGraph.IsTree.image_val_rootedLeaves_coe_subtreeHull`
- `PaperLib.SimpleGraph.isTree_leafInducedSubtree`, `PaperLib.SimpleGraph.isTopologicalTree_leafInducedSubtree`, `PaperLib.SimpleGraph.leafInducedCanon_eq_iff_nonempty_rootedTreeIso`, `PaperLib.SimpleGraph.leafCount_leafInducedCanon`, `PaperLib.SimpleGraph.IsTree.leafInducedCount_eq_card_leafInducedCanonFinset`, `PaperLib.SimpleGraph.RootedTreeIso.leafInducedCanonFinset_eq`, `PaperLib.SimpleGraph.RootedTreeIso.leafInducedCount_eq`
- `PaperLib.SimpleGraph.IsTree.leafInducedCanonFinset_eq_of_children_empty`, `PaperLib.SimpleGraph.IsTree.mem_leafInducedCanonFinset_iff_of_children_nonempty`, `PaperLib.SimpleGraph.IsTree.exists_mem_leafInducedCanonFinset_leafCount_eq`, `PaperLib.SimpleGraph.IsTree.ncard_rootedLeaves_le_leafInducedCount`, `PaperLib.SimpleGraph.leafInducedCount_starGraph_eq`, `PaperLib.SimpleGraph.ncard_rootedLeaves_lt_leafInducedCount_asymClawStar`

**Literature-linked results**

- *theorem, close match* — Proves uniqueness of MRCAs, topological preservation on leaf-induced subtrees, and recursive branch decomposition formulas. (59 declarations; Harary & Prins 1959; Otter 1948; Albertson, Berman, Hutchinson & Thomassen 1990)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Harary & Prins 1959](https://doi.org/10.1007/bf02559543), *The number of homeomorphically irreducible trees, and other species*; [Albertson, Berman, Hutchinson & Thomassen 1990](https://doi.org/10.1002/jgt.3190140212), *Graphs with homeomorphically irreducible spanning trees*; [Otter 1948](https://doi.org/10.2307/1969046), *The Number of Trees*


### Toric Promotion on Simple Graphs: Foundational Theory

`PaperLib.Combinatorics.SimpleGraph.ToricPromotion.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/ToricPromotion/Basic.lean) · 86 public theorems · 18 definitions · 1,008 lines

This module develops the foundational theory of Defant's **toric promotion** dynamical system on labelings of a finite simple graph `G : SimpleGraph V`.

**Main declarations**

- States, cyclic shift, swaps, and transport: `SimpleGraph.ToricState`, `SimpleGraph.ToricState.equivProd`, `SimpleGraph.card_toricState`, `SimpleGraph.ToricState.nextLabel`, `SimpleGraph.ToricState.prevLabel`, `SimpleGraph.ToricState.coin`, `SimpleGraph.ToricState.nextCoin`, `SimpleGraph.ToricState.advanceLabel`, `SimpleGraph.ToricState.swapVertices`, `SimpleGraph.ToricState.cyc`, `SimpleGraph.ToricState.cycEquiv`, `SimpleGraph.ToricState.mapEquiv`, `SimpleGraph.ToricState.MovesTo`.
- Promotion and orbits: `SimpleGraph.toricPromotion`, `SimpleGraph.toricPromotionEquiv`, `SimpleGraph.toricPromotion_bijective`, `SimpleGraph.toricOrbitLength`, `SimpleGraph.toricOrbitLength_cyc`, `SimpleGraph.Iso.toricOrbitLength_eq`, `SimpleGraph.toricOrbitLength_top`.
- Universal-cover displacement: `SimpleGraph.ToricState.stepDelta`, `SimpleGraph.stepDisp`, `SimpleGraph.cumDisp`, `SimpleGraph.cumDisp_mod_card_eq_labeling`, `SimpleGraph.cumDisp_anti_of_never_coin`, `SimpleGraph.div_sub_cumDisp_succ`, `SimpleGraph.div_sub_cumDisp_const_of_adj`, `SimpleGraph.div_sub_cumDisp_eq_swapCount`, `SimpleGraph.toricPromotion_sum_coin_inl`, `SimpleGraph.sum_inr_swapCount_eq_of_cyc`.
- Witnesses: `SimpleGraph.toricOrbitLength_top_fin_three`, `SimpleGraph.toricOrbitLength_pathGraph_three`, `SimpleGraph.toricOrbitLength_pathGraph_three_cyc`.

**Literature-linked results**

- *theorem, close match* — Establishes bijectivity, cyclic-shift orbit invariance, isomorphism equivariance, universal-cover swap-count identities, and complete- and path-graph orbit lengths. (86 declarations; Striker & Williams 2012; Stanley 2009)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial Theory*; [Striker & Williams 2012](https://doi.org/10.1016/j.ejc.2012.05.003), *Promotion and rowmotion*; [Stanley 2009](https://doi.org/10.37236/75), *Promotion and Evacuation*


### Toric Promotion on Trees and Tree-Bridged Graphs

`PaperLib.Combinatorics.SimpleGraph.ToricPromotion.TreeBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/ToricPromotion/TreeBridge.lean) · 6 public theorems · 3 definitions · 1,483 lines

This module proves Seekamp's tree-bridge return lemma, the Adams--Defant--Striker tree-edge return lemma, and Defant's tree theorem for toric promotion on finite trees:

1. **Tree-bridge return (`SimpleGraph.toricPromotion_bridgeJoin_tree_return`)**: on a bridge join `bridgeJoin S T s₀ p₀` where `T` is a finite tree of order `m` and `S` has order `ν` (`N = ν + m`), if the coin moves from `.inl s₀` to `.inr p₀` at time `t`, then it returns across the bridge from `.inr p₀` to `.inl s₀` for the first time at `t + m * (N - 1)`, stays in `Sum.inr` throughout `[t + 1, t + m * (N - 1)]`, visits every ordered pair `(.inr w, y)` (`w : V_T`, `y ≠ .inr w`) uniquely during `[t + 1, t + m * (N - 1)]`, and arrives at time `t + m * (N - 1) + 1` at `ToricState.cyc^[ν]` (equivalently inverse `cyc^[m]`, recorded in `SimpleGraph.toricPromotion_bridgeJoin_tree_return_cyc_card`) of the swapped-and-advanced state.
2. **Tree-edge return (`SimpleGraph.IsTree.toricPromotion_edge_return`)**: for any edge `u ~ v` of a finite tree `T` of order `m`, when the coin moves from `u` to `v` at time `t`, it first crosses back `v → u` at `t + η * (m - 1)` where `η = (T.edgeSide v u).card`, stays on `T.edgeSide v u`, visits every pair `(a, b)` with `a ∈ T.edgeSide v u` and `a ≠ b` uniquely, and finishes one step later at `ToricState.cyc^[(T.edgeSide u v).card]` of the swapped-and- advanced state (and its `cyc^[η]` companion `IsTree.toricPromotion_edge_return_cyc_card`).
3. **Defant's tree theorem (`SimpleGraph.IsTree.toricOrbitLength_eq`)**: on any finite tree `T`, every toric state has minimal period `1` when `Fintype.card V = 1` and `Fintype.card V * (Fintype.card V - 1)` when `2 ≤ Fintype.card V` (`SimpleGraph.IsTree.toricOrbitLength_eq_of_two_le`).

**Main declarations**

- `SimpleGraph.toricPromotion_bridgeJoin_tree_return`
- `SimpleGraph.toricPromotion_bridgeJoin_tree_return_cyc_card`
- `SimpleGraph.IsTree.toricPromotion_edge_return`
- `SimpleGraph.IsTree.toricPromotion_edge_return_cyc_card`
- `SimpleGraph.IsTree.toricOrbitLength_eq`
- `SimpleGraph.IsTree.toricOrbitLength_eq_of_two_le`

**Literature-linked results**

- *theorem, exact match* — Proves Defant's theorem that every orbit of toric promotion on an n-vertex tree has length n * (n - 1), via bridge-cutting equivariance with cyclic rotation. (6 declarations; Defant 2022; Striker & Williams 2012)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Defant 2022](https://doi.org/10.1090/proc/16079), *Toric promotion*; [Striker & Williams 2012](https://doi.org/10.1016/j.ejc.2012.05.003), *Promotion and rowmotion*


### Discrete Torus Graphs

`PaperLib.Combinatorics.SimpleGraph.TorusGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TorusGraph.lean) · 20 public theorems · 4 definitions · 298 lines

This module defines the $d$-dimensional discrete torus graph $T_{d, L} = C_L^{\square d}$ on the product vertex set `Fin d → Fin L` and establishes its fundamental structural properties under standard Lean axioms:

1. **Definition and adjacency**: `SimpleGraph.torusGraph d L`, with unfolding and unique-coordinate characterizations, decidable adjacency, local finiteness, and vertex count `Fintype.card (Fin d → Fin L) = L ^ d`.
2. **Product decompositions**: canonical graph isomorphisms `SimpleGraph.torusGraphOneIsoCycleGraph` ($T_{1, L} \simeq C_L$) and `SimpleGraph.torusGraphSuccIsoBoxProd` ($T_{d + 1, L} \simeq T_{d, L} \square C_L$).
3. **Regularity and connectedness**: exact vertex degree $2d$ and $2d$-regularity for $L \ge 3$, preconnectedness for all $d, L$, and connectedness for all $L \ge 1$.
4. **Vertex-transitivity**: explicit translation automorphisms `SimpleGraph.torusGraphTranslationIso` yielding `SimpleGraph.isVertexTransitive_torusGraph`, together with a concrete witness on $T_{2, 4}$.

**Main declarations**

- `SimpleGraph.torusGraph`, `SimpleGraph.torusGraph_def`, `SimpleGraph.torusGraph_adj`, `SimpleGraph.torusGraph_adj_iff_existsUnique`, `SimpleGraph.card_torusGraph_vertex`.
- `SimpleGraph.torusGraphOneIsoCycleGraph`, `SimpleGraph.torusGraphSuccIsoBoxProd`.
- `SimpleGraph.degree_torusGraph`, `SimpleGraph.isRegularOfDegree_torusGraph`.
- `SimpleGraph.preconnected_torusGraph`, `SimpleGraph.connected_torusGraph`.
- `SimpleGraph.torusGraphTranslationIso`, `SimpleGraph.isVertexTransitive_torusGraph`.
- `SimpleGraph.torusGraph_two_four_witness`.

**Sources**: [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Brešar, Klavžar & Rall 2007](https://doi.org/10.1016/j.dam.2007.06.008), *On the packing chromatic number of Cartesian products, hexagonal lattice, and trees*


### Total Eccentricity, Eccentric Connectivity, and Buckley's Line-Graph Wiener Formula

`PaperLib.Combinatorics.SimpleGraph.TotalEccentricity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TotalEccentricity.lean) · 24 public theorems · 5 definitions · 998 lines

Flags: states conjecture(s)

This module develops two classical distance-based graph invariants on finite simple graphs:

1. **Total eccentricity (`SimpleGraph.totalEccentricity`)**: the sum $\varepsilon(G) = \sum_{v \in V} \varepsilon_G(v)$ of finite vertex eccentricities, together with isomorphism invariance, exact evaluations on subsingleton, empty, complete, star, path, cycle, and complete bipartite graphs, and self-centered identities.
2. **Eccentric connectivity (`SimpleGraph.eccentricConnectivity`)**: the degree-weighted eccentricity sum $\xi^c(G) = \sum_{v \in V} \deg_G(v)\,\varepsilon_G(v)$, with isomorphism invariance and closed forms on empty, complete, and regular self-centered graphs.
3. **Line-graph distances and Buckley's theorem (`SimpleGraph.Connected.dist_lineGraph_eq`, `SimpleGraph.IsTree.wienerIndex_eq_wienerIndex_lineGraph_add_choose`)**: exact shortest-path distance between distinct edges in the line graph $L(G)$ of any connected simple graph $G$, and Buckley's identity $W(T) = W(L(T)) + \binom{|V(T)|}{2}$ for every finite tree $T$.
4. **Canonical open conjectures (`SimpleGraph.EdgeContractionDiffConjecture`, `SimpleGraph.PathMaxWienerSubTotalEccentricityConjecture`)**: formal `Prop` definitions for the edge-contraction monotonicity conjecture and the path-maximality conjecture for $W(G) - \varepsilon(G)$.

**Main declarations**

- `SimpleGraph.totalEccentricity`, `SimpleGraph.totalEccentricity_def`, `SimpleGraph.totalEccentricity_eq_zero_of_subsingleton`, `SimpleGraph.totalEccentricity_bot`, `SimpleGraph.totalEccentricity_top`, `SimpleGraph.Iso.totalEccentricity_eq`, `SimpleGraph.Connected.totalEccentricity_pos`, `SimpleGraph.IsSelfCentered.totalEccentricity_eq`, `SimpleGraph.totalEccentricity_starGraph`, `SimpleGraph.totalEccentricity_pathGraph`, `SimpleGraph.totalEccentricity_cycleGraph`, `SimpleGraph.totalEccentricity_completeBipartiteGraph`.
- `SimpleGraph.eccentricConnectivity`, `SimpleGraph.eccentricConnectivity_def`, `SimpleGraph.eccentricConnectivity_eq_zero_of_subsingleton`, `SimpleGraph.eccentricConnectivity_bot`, `SimpleGraph.eccentricConnectivity_top`, `SimpleGraph.Iso.eccentricConnectivity_eq`, `SimpleGraph.IsSelfCentered.eccentricConnectivity_eq_two_mul_card_edgeFinset_mul`, `SimpleGraph.eccentricConnectivity_cycleGraph`.
- `SimpleGraph.Connected.dist_lineGraph_eq`, `SimpleGraph.IsTree.wienerIndex_eq_wienerIndex_lineGraph_add_choose`.
- `SimpleGraph.EdgeContractionDiffConjecture`, `SimpleGraph.edgeContractionDiffConjecture_def`, `SimpleGraph.edgeContractionDiffConjecture_iff`, `SimpleGraph.PathMaxWienerSubTotalEccentricityConjecture`, `SimpleGraph.pathMaxWienerSubTotalEccentricityConjecture_def`, `SimpleGraph.pathMaxWienerSubTotalEccentricityConjecture_iff`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for total eccentricity, eccentric connectivity index, Buckley's line-graph Wiener formula, and open conjectures on W(G) - eps(G). (24 declarations; Sharma, Goswami & Madan 1997; Morgan, Mukwembi & Swart 2010; Fathalikhani, Faramarzi & Yousefi-Azari 2014; Wiener 1947)
- *conjecture, exact match* — Edge-contraction monotonicity conjecture for the difference W(G) - eps(G) between Wiener index and total eccentricity. (1 declaration; Dankelmann, Morgan, Mukwembi & Swart 2014; Fathalikhani, Faramarzi & Yousefi-Azari 2014; Wiener 1947)
- *conjecture, exact match* — Path-maximality conjecture bounding W(G) - eps(G) for connected graphs of radius at least 4. (1 declaration; Dankelmann, Morgan, Mukwembi & Swart 2014; Das, Jeon & Trinajstić 2014; Zhang, Li & Xu 2018)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Balakrishnan & Ranganathan 2000](https://doi.org/10.1007/978-1-4419-8505-7), *A Textbook of Graph Theory*; [Sharma, Goswami & Madan 1997](https://doi.org/10.1021/ci960049h), *Eccentric Connectivity Index: A Novel Highly Discriminating Topological Descriptor for Structure-Property and Structure-Activity Studies*; [Morgan, Mukwembi & Swart 2010](https://doi.org/10.1016/j.disc.2009.12.013), *On the eccentric connectivity index of a graph*; [Fathalikhani, Faramarzi & Yousefi-Azari 2014](https://doi.org/10.1016/j.endm.2013.11.025), *Total Eccentricity of some Graph Operations*; [Wiener 1947](https://doi.org/10.1021/ja01193a005), *Structural Determination of Paraffin Boiling Points*; [Dankelmann, Morgan, Mukwembi & Swart 2014](https://doi.org/10.2989/16073606.2013.779963), *On the eccentric connectivity index and Wiener index of a graph*; [Das, Jeon & Trinajstić 2014](https://doi.org/10.1016/j.dam.2014.02.022), *Comparison between the Wiener index and the Zagreb indices and the eccentric connectivity index for trees*; [Zhang, Li & Xu 2018](https://doi.org/10.1016/j.dam.2018.07.013), *Extremal graphs of given parameters with respect to the eccentricity distance sum and the eccentric connectivity index*


### Total Graphs of Semirings, Weinert--Golan Collapse, and Diameter-Two Resolving Bounds

`PaperLib.Combinatorics.SimpleGraph.TotalGraph.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TotalGraph/Basic.lean) · 56 public theorems · 7 definitions · 852 lines

This module develops reusable algebraic and graph-theoretic foundations for two-sided zero-divisors in monoids with zero and semirings, the Weinert--Golan collapse of finite zero-sum-free division semirings, the total graph and zero-divisor total subgraph of a semiring, and twin canonicalization and relative diameter-two resolving bounds on simple graphs:

1. **Two-sided zero-divisors (`PaperLib.Semiring.zeroDivisors`)**: two-sided zero-divisor locus on any `MonoidWithZero`, complementation with `nonZeroDivisors`, agreement with `Ring.zeroDivisors` in the commutative case, behavior on `0`, `1`, units, subsingletons, and `NoZeroDivisors` carriers, binary and indexed product characterizations (`PaperLib.Semiring.mem_zeroDivisors_prod_iff`, `PaperLib.Semiring.mem_zeroDivisors_pi_iff`), invariance under multiplicative equivalences, and downward additive closure in zero-sum-free semirings.
2. **Weinert--Golan collapse (`PaperLib.DivisionSemiring`, `PaperLib.BoolSemifield`)**: every finite zero-sum-free division semiring collapses to `{0, 1}` with `1 + 1 = 1` and `Nat.card K = 2`, yielding the canonical semiring isomorphism `PaperLib.BoolSemifield.ringEquivOfFiniteDivisionSemiring` (and `PaperLib.BoolSemifield.ringEquivOfNatCardEqTwo` for any size-`2` zero-sum-free semiring).
3. **Semiring total graphs (`PaperLib.SimpleGraph.semiringTotalGraph`, `PaperLib.SimpleGraph.zeroDivisorTotalGraph`)**: the total graph $\Gamma(S)$ on `S` and its induced subgraph $\Gamma_1(S)$ on `PaperLib.Semiring.zeroDivisors S`, functoriality along `RingEquiv`, disconnectedness of $\Gamma(S)$ for nontrivial zero-sum-free semirings, and connectedness with diameter at most `2` for $\Gamma_1(S)$ over every nontrivial semiring.
4. **Twin canonicalization and diameter-two resolving bounds**: twin-pair membership disjunction, simultaneous cardinality-preserving canonicalization of finite metric generators across pairwise disjoint pairwise-twin families, the relative diameter-`2` resolving bound $|X| \le 2^{|W \setminus T'|} + |W \setminus T'|$, and sharpness witnesses on `ZMod 6`, `ℚ≥0`, and `ZMod 3`.

**Main definitions**

- `PaperLib.Semiring.zeroDivisors`: set of two-sided zero-divisors of a `MonoidWithZero`.
- `PaperLib.BoolSemifield.ringEquivOfNatCardEqTwo`, `PaperLib.BoolSemifield.ringEquivOfFiniteDivisionSemiring`: canonical semiring isomorphisms to `BoolSemifield`.
- `PaperLib.SimpleGraph.semiringTotalGraph`, `PaperLib.SimpleGraph.zeroDivisorTotalGraph`: the total graph $\Gamma(S)$ and zero-divisor total subgraph $\Gamma_1(S)$ of a semiring.
- `PaperLib.RingEquiv.semiringTotalGraphIso`, `PaperLib.RingEquiv.zeroDivisorTotalGraphIso`: graph isomorphisms induced by semiring isomorphisms.

**Main results**

- `PaperLib.Semiring.zeroDivisors_eq_compl_nonZeroDivisors`, `PaperLib.Semiring.zeroDivisors_eq_ringZeroDivisors`, `PaperLib.Semiring.mem_zeroDivisors_prod_iff`, `PaperLib.Semiring.mem_zeroDivisors_pi_iff`, `PaperLib.Semiring.mem_zeroDivisors_of_add_mem_left`, `PaperLib.Semiring.add_mem_zeroDivisors_iff`.
- `PaperLib.DivisionSemiring.eq_zero_or_eq_one_of_finite_of_isZeroSumFree`, `PaperLib.DivisionSemiring.one_add_one_of_finite_of_isZeroSumFree`, `PaperLib.DivisionSemiring.natCard_eq_two_of_finite_of_isZeroSumFree`.
- `PaperLib.SimpleGraph.not_connected_semiringTotalGraph_of_isZeroSumFree`, `PaperLib.SimpleGraph.connected_zeroDivisorTotalGraph`, `PaperLib.SimpleGraph.ediam_zeroDivisorTotalGraph_le_two`, `PaperLib.SimpleGraph.diam_zeroDivisorTotalGraph_le_two`.
- `PaperLib.SimpleGraph.IsMetricGenerator.mem_or_mem_of_isTwin`, `PaperLib.SimpleGraph.IsMetricGenerator.exists_superset_finset_card_eq_of_pairwise_isTwin`, `PaperLib.SimpleGraph.ncard_le_two_pow_add_of_ediam_le_two`.

**Literature-linked results**

- *theorem, close match* — Proves Weinert-Golan finiteness/collapse, isomorphism transport, and twin-resolving diameter-two bounds on semiring total graphs. (56 declarations; Anderson & Livingston 1999; Akbari, Kiani, Mohammadi & Moradi 2009; Cáceres, Hernando, Mora et al. 2007; Ebrahimi Atani 2008)

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Hebisch & Weinert 1998](https://doi.org/10.1142/3903), *Semirings*; [Anderson & Livingston 1999](https://doi.org/10.1006/jabr.1998.7840), *The Zero-Divisor Graph of a Commutative Ring*; [Beck 1988](https://doi.org/10.1016/0021-8693(88)90202-5), *Coloring of commutative rings*; [Akbari, Kiani, Mohammadi & Moradi 2009](https://doi.org/10.1016/j.jpaa.2009.03.013), *The total graph and regular graph of a commutative ring*; [Ebrahimi Atani 2009](https://doi.org/10.3336/gm.44.1.07), *An ideal based zero-divisor graph of a commutative semiring*; [Cáceres, Hernando, Mora et al. 2007](https://doi.org/10.1137/050641867), *On the Metric Dimension of Cartesian Products of Graphs*; [Ebrahimi Atani 2008](https://doi.org/10.3336/gm.43.2.06), *The zero-divisor graph with respect to ideals of a commutative semiring*


### Zero-Divisor Support Strata and Twin Structure on Direct-Product Semirings

`PaperLib.Combinatorics.SimpleGraph.TotalGraph.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TotalGraph/Product.lean) · 24 public theorems · 4 definitions · 752 lines

This module develops coordinate zero-divisor supports, support strata, product cardinality identities, total-graph adjacency, the sharp twin characterization on direct products of zero-sum-free semirings with additively closed zero-divisors, and canonical dependent product flattening semiring equivalences:

1. **Zero-divisor coordinate support and strata (`PaperLib.Semiring.zeroDivisorSupport`, `PaperLib.Semiring.zeroDivisorStratum`)**: support set $\{i \in \iota \mid x_i \in Z(S_i)\}$ of a tuple $x \in \prod_i S_i$, nonemptiness characterization of product zero-divisors, support strata $M_X = \{a \in Z(\prod_i S_i) \mid \mathrm{supp}_Z(a) = X\}$, pairwise disjointness, covering of `Set.univ` over nonempty subsets $X \subseteq \iota$, nonemptiness when factors are nontrivial, and finite product cardinality formulas (`ncard_zeroDivisors_compl_pi`, `ncard_zeroDivisors_pi_add_prod_compl`, `ncard_zeroDivisorStratum`, `sum_ncard_zeroDivisorStratum_eq`, `two_pow_le_ncard_zeroDivisors_pi_add_one`).
2. **Product zero-divisor total graph and twin characterization**: coordinatewise adjacency criterion `PaperLib.SimpleGraph.zeroDivisorTotalGraph_pi_adj_iff`, unconditional true-twin and twin sufficiency for equal zero-divisor support (`pairwise_isTwin_zeroDivisorStratum`), the sharp bidirectional characterization `PaperLib.SimpleGraph.isTwin_zeroDivisorTotalGraph_pi_iff` outside the $2 \times 2$ Boolean product exception $\mathbb{B} \times \mathbb{B}$, a concrete witness showing that $(0, 1)$ and $(1, 0)$ are false twins in $\Gamma_1(\mathbb{B} \times \mathbb{B})$, and canonical dependent flattening equivalences `PaperLib.RingEquiv.piSumProd` and `PaperLib.RingEquiv.optionPiProd`.

**Main definitions**

- `PaperLib.Semiring.zeroDivisorSupport`, `PaperLib.Semiring.zeroDivisorStratum`: coordinate zero-divisor support and support strata in a direct product of monoids with zero.
- `PaperLib.RingEquiv.piSumProd`, `PaperLib.RingEquiv.optionPiProd`: canonical dependent product flattening semiring equivalences.

**Main results**

- `PaperLib.Semiring.nonempty_zeroDivisorSupport_iff`, `PaperLib.Semiring.pairwiseDisjoint_zeroDivisorStratum`, `PaperLib.Semiring.iUnion_nonempty_zeroDivisorStratum_eq_univ`, `PaperLib.Semiring.nonempty_zeroDivisorStratum_of_nonempty`.
- `PaperLib.Semiring.ncard_zeroDivisors_compl_pi`, `PaperLib.Semiring.ncard_zeroDivisors_pi_add_prod_compl`, `PaperLib.Semiring.ncard_zeroDivisorStratum`, `PaperLib.Semiring.sum_ncard_zeroDivisorStratum_eq`, `PaperLib.Semiring.two_pow_le_ncard_zeroDivisors_pi_add_one`.
- `PaperLib.SimpleGraph.zeroDivisorTotalGraph_pi_adj_iff`, `PaperLib.SimpleGraph.isTrueTwin_zeroDivisorTotalGraph_pi_of_zeroDivisorSupport_eq`, `PaperLib.SimpleGraph.isTwin_zeroDivisorTotalGraph_pi_of_iff_mem_zeroDivisors`, `PaperLib.SimpleGraph.pairwise_isTwin_zeroDivisorStratum`, `PaperLib.SimpleGraph.isTwin_zeroDivisorTotalGraph_pi_iff`, `PaperLib.SimpleGraph.isFalseTwin_zeroDivisorTotalGraph_fin_two_boolSemifield`.

**Literature-linked results**

- *theorem, close match* — Proves disjoint-strata cardinality counts and characterizes true/false twins in direct-product semiring total graphs. (24 declarations; Akbari, Kiani, Mohammadi & Moradi 2009; Cáceres, Hernando, Mora et al. 2007; Ebrahimi Atani 2009)

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9241-3), *Power Algebras over Semirings*; [Głazek 2002](https://doi.org/10.1007/978-94-015-9964-1), *A Guide to the Literature on Semirings and their Applications in Mathematics and Information Sciences*; [Anderson & Livingston 1999](https://doi.org/10.1006/jabr.1998.7840), *The Zero-Divisor Graph of a Commutative Ring*; [Ebrahimi Atani 2008](https://doi.org/10.3336/gm.43.2.06), *The zero-divisor graph with respect to ideals of a commutative semiring*; [Akbari, Kiani, Mohammadi & Moradi 2009](https://doi.org/10.1016/j.jpaa.2009.03.013), *The total graph and regular graph of a commutative ring*; [Cáceres, Hernando, Mora et al. 2007](https://doi.org/10.1137/050641867), *On the Metric Dimension of Cartesian Products of Graphs*; [Ebrahimi Atani 2009](https://doi.org/10.3336/gm.44.1.07), *An ideal based zero-divisor graph of a commutative semiring*


### Total `{k}`-Domination in Simple Graphs

`PaperLib.Combinatorics.SimpleGraph.TotalKDomination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TotalKDomination.lean) · 43 public theorems · 4 definitions · 685 lines

Flags: 1 formalization caveat

Reusable foundations for total `{k}`-dominating functions (`SimpleGraph.IsTotalKDominatingFn`) and the total `{k}`-domination number $\gamma_t^{\{k\}}(G)$ (`SimpleGraph.totalKDominationNumber`) on canonical `Mathlib` `SimpleGraph` carriers: equivalence with classical total domination at `k = 1`, isomorphism invariance, binary disjoint-union additivity, primal-dual sandwich bounds $k \rho_o(G) \le \gamma_t^{\{k\}}(G) \le k \gamma_t(G)$ between the open packing number and the total domination number, exact `{0, k}`-valuedness whenever $\rho_o(G) = \gamma_t(G)$ (in particular when `V` admits an open-neighborhood partition / total perfect code), and exact closed formulas on complete graphs, star graphs, and path graphs.

**Main declarations**

- **Open-neighborhood sums & total `{k}`-dominating functions**: `SimpleGraph.openNeighborSum`, `SimpleGraph.openNeighborSum_def`, `SimpleGraph.openNeighborSum_eq_sum_neighborFinset`, `SimpleGraph.openNeighborSum_zero`, `SimpleGraph.openNeighborSum_add`, `SimpleGraph.openNeighborSum_mul_left`, `SimpleGraph.openNeighborSum_mono`, `SimpleGraph.Iso.openNeighborSum_comp`, `SimpleGraph.IsTotalKDominatingFn`, `SimpleGraph.isTotalKDominatingFn_def`, `SimpleGraph.isTotalKDominatingFn_iff`, `SimpleGraph.IsTotalKDominatingFn.le`, `SimpleGraph.IsTotalKDominatingFn.le_openNeighborSum`, `SimpleGraph.IsTotalKDominatingFn.hasNoIsolatedVertices`, `SimpleGraph.isTotalKDominatingFn_zero_iff`, `SimpleGraph.isTotalKDominatingFn_const`, `SimpleGraph.IsTotalDominatingSet.isTotalKDominatingFn_indicator`, `SimpleGraph.IsTotalKDominatingFn.isTotalDominatingSet_of_eq_zero_or_eq`, `SimpleGraph.isTotalKDominatingFn_one_iff`, `SimpleGraph.Iso.isTotalKDominatingFn_comp_iff`.
- **Total `{k}`-domination number**: `SimpleGraph.totalKDominationNumber`, `SimpleGraph.totalKDominationNumber_def`, `SimpleGraph.exists_isTotalKDominatingFn_sum_eq_totalKDominationNumber`, `SimpleGraph.totalKDominationNumber_le_of_isTotalKDominatingFn`, `SimpleGraph.totalKDominationNumber_zero`, `SimpleGraph.totalKDominationNumber_one`, `SimpleGraph.totalKDominationNumber_of_isEmpty`, `SimpleGraph.Iso.totalKDominationNumber_eq`, `SimpleGraph.totalKDominationNumber_sum`.
- **Open-packing duality, `{0, k}`-reduction, and open-neighborhood partitions**: `SimpleGraph.totalKDominationNumber_le_mul_totalDominationNumber`, `SimpleGraph.IsOpenPacking.mul_card_le_sum_of_isTotalKDominatingFn`, `SimpleGraph.mul_openPackingNumber_le_totalKDominationNumber`, `SimpleGraph.exists_zero_or_eq_isTotalKDominatingFn_of_openPackingNumber_eq`, `SimpleGraph.totalKDominationNumber_eq_mul_of_openPackingNumber_eq`, `SimpleGraph.totalKDominationNumber_eq_mul_of_isTotalPerfectCode`, `SimpleGraph.totalKDominationNumber_eq_mul_of_partition_neighborSet`.
- **Exact families (complete graphs, stars, and paths)**: `SimpleGraph.mul_le_card_sub_one_mul_totalKDominationNumber_top`, `SimpleGraph.totalKDominationNumber_top_fin_two`, `SimpleGraph.totalKDominationNumber_starGraph`, `SimpleGraph.pathOpenPacking`, `SimpleGraph.isOpenPacking_pathOpenPacking`, `SimpleGraph.card_pathOpenPacking`, `SimpleGraph.openPackingNumber_pathGraph`, `SimpleGraph.exists_zero_or_eq_isTotalKDominatingFn_pathGraph`, `SimpleGraph.totalKDominationNumber_pathGraph`, `SimpleGraph.totalKDominationNumber_pathGraph_six_two`, `SimpleGraph.totalKDominationNumber_cycleGraph_three_two`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for total {k}-dominating functions, total {k}-domination numbers, and open-packing dual bounds in simple graphs. (43 declarations; Henning 2008; Bermudo, Hernández-Gómez & Sigarreta 2017; Laskar, Pfaff, Hedetniemi & Hedetniemi 1984; Thomassé & Yeo 2007)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Balakrishnan & Ranganathan 2000](https://doi.org/10.1007/978-1-4419-8505-7), *A Textbook of Graph Theory*; [Henning 2008](https://doi.org/10.1016/j.disc.2007.12.044), *A survey of selected recent results on total domination in graphs*; [Bermudo, Hernández-Gómez & Sigarreta 2017](https://doi.org/10.7151/dmgt.2016), *On the total k-domination in graphs*; [Laskar, Pfaff, Hedetniemi & Hedetniemi 1984](https://doi.org/10.1137/0605040), *On the Algorithmic Complexity of Total Domination*; [Thomassé & Yeo 2007](https://doi.org/10.1007/s00493-007-2020-3), *Total domination of graphs and small transversals of hypergraphs*


### Total Weightings and Total-Weight List Choosability of Simple Graphs

`PaperLib.Combinatorics.SimpleGraph.TotalListWeighting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TotalListWeighting.lean) · 39 public theorems · 11 definitions · 552 lines

Foundational theory of total weightings (assigning weights simultaneously to vertices and edges), total weighted degrees, neighbor-sum-distinguishing (vertex-coloring) total weightings, list restrictions to induced subgraphs, componentwise gluing, and total-weight `(a, b)`-choosability on finite simple graphs, proved in Lean under standard Lean axioms.

**Main declarations**

- **Total weightings & weighted degrees**: `SimpleGraph.TotalWeighting`, `SimpleGraph.TotalWeighting.ofEdgeLabeling`, `SimpleGraph.TotalWeighting.pullback`, `SimpleGraph.TotalWeighting.glueComponents`, `SimpleGraph.TotalWeighting.weightedDegree`, `SimpleGraph.Iso.totalWeightedDegree_pullback`.
- **Vertex-coloring & list-membership predicates**: `SimpleGraph.TotalWeighting.IsVertexColoring`, `SimpleGraph.TotalWeighting.isVertexColoring_bot`, `SimpleGraph.TotalWeighting.isVertexColoring_ofEdgeLabeling_iff`, `SimpleGraph.Iso.totalIsVertexColoring_pullback_iff`, `SimpleGraph.TotalWeighting.IsFromLists`, `SimpleGraph.TotalWeighting.IsFromLists.mono`, `SimpleGraph.Iso.totalIsFromLists_pullback_iff`, `SimpleGraph.TotalWeighting.glueComponents_isFromLists`.
- **Finite total list weightings & `(a, b)`-choosability**: `SimpleGraph.HasTotalListWeighting`, `SimpleGraph.HasTotalListWeighting.mono`, `SimpleGraph.hasTotalListWeighting_bot`, `SimpleGraph.Iso.hasTotalListWeighting_iff`, `SimpleGraph.HasTotalListWeighting.of_hasVertexColoringWeighting`, `SimpleGraph.hasTotalListWeighting_iff_forall_connectedComponent`, `SimpleGraph.IsTotalListChoosable`, `SimpleGraph.IsTotalListChoosable.mono`, `SimpleGraph.Iso.isTotalListChoosable_iff`, `SimpleGraph.IsTotalListChoosable.of_injective_addMonoidHom`, `SimpleGraph.IsTotalListChoosable.nat_of_real`.
- **Induced list restriction & isolated-edge non-isomorphism**: `SimpleGraph.restrictVertexLists`, `SimpleGraph.restrictEdgeLists`, `SimpleGraph.HasNoIsolatedEdge.not_nonempty_iso_top_fin_two`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for total weightings, neighbor-sum-distinguishing vertex-coloring weightings, and total-weight list choosability. (39 declarations; Wong & Zhu 2010; Przybyło & Woźniak 2011; Flandrin, Marczyk, Przybyło et al. 2012; Ding, Wang & Yan 2014)

**Sources**: [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Wong & Zhu 2010](https://doi.org/10.1002/jgt.20500), *Total weight choosability of graphs*; [Przybyło & Woźniak 2011](https://doi.org/10.37236/599), *Total Weight Choosability of Graphs*; [Flandrin, Marczyk, Przybyło et al. 2012](https://doi.org/10.1007/s00373-012-1191-x), *Neighbor Sum Distinguishing Index*; [Ding, Wang & Yan 2014](https://doi.org/10.1007/s11425-014-4796-0), *Neighbor sum distinguishing total colorings via the Combinatorial Nullstellensatz*


### Total Mutual-Visibility Sets, Numbers, and Bypass Vertices

`PaperLib.Combinatorics.SimpleGraph.TotalMutualVisibility.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TotalMutualVisibility/Basic.lean) · 83 public theorems · 10 definitions · 1,434 lines

Flags: 2 formalization caveats

This module develops total mutual-visibility sets, the total and independent total mutual-visibility numbers $\mu_{\mathrm{t}}(G)$ and $\mu_{\mathrm{it}}(G)$, bypass vertices and the bypass number $\mathrm{bp}(G)$, the exact characterization of graphs with $\mu_{\mathrm{t}}(G) = 0$, standard graph evaluations, and bypass over-visibility, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Total mutual-visibility sets (`PaperLib.SimpleGraph.IsTotalMutualVisibilitySet`)**: monotonicity under subsets, relationship to mutual-visibility sets and preconnectedness, characterizations on `∅`, `⊤`, and `Set.univ`, universal-vertex complements, leaf sets, non-cut vertices of block graphs, isomorphism invariance, and geodesic convexity transfer.
2. **Total and independent total mutual-visibility numbers (`PaperLib.SimpleGraph.totalMutualVisibilityNumber`, `PaperLib.SimpleGraph.indepTotalMutualVisibilityNumber`)**: finite attainment, bounds against `Nat.card V`, `PaperLib.SimpleGraph.mutualVisibilityNumber`, and `indepNum`, isomorphism invariance, convex-cover criterion for $\mu_{\mathrm{t}}(G) = 0$, and $(\mu, \mu_{\mathrm{t}})$ formulas for block graphs, trees, and graphs with a universal vertex.
3. **Bypass vertices and the $\mu_{\mathrm{t}}(G) = 0$ characterization (`PaperLib.SimpleGraph.IsBypassVertex`, `PaperLib.SimpleGraph.bypassVerts`, `PaperLib.SimpleGraph.bypassNumber`)**: equivalences with absence of convex $P_3$s (`pathGraph 3 ↪g G`), decidability, isomorphism invariance, the bound $\mu_{\mathrm{t}}(G) \le \mathrm{bp}(G)$, singleton total mutual-visibility characterization, equivalence $\mu_{\mathrm{t}}(G) = 0 \iff \mathrm{bp}(G) = 0$, minimum-degree lower bound $2 \le \delta(G)$, and the girth $\ge 5$ characterization.
4. **Standard evaluations, bypass over-visibility (`PaperLib.SimpleGraph.IsBypassOverVisible`), and concrete witnesses**: exact formulas for complete graphs `⊤`, complete bipartite graphs `completeBipartiteGraph`, and cycles `cycleGraph n` ($n = 4$ and $n \ge 5$); the definition and API of `PaperLib.SimpleGraph.IsBypassOverVisible`; and concrete non-vacuity and sharpness witnesses on $C_4$, $K_{3,3}$, and a $6$-vertex theta graph.

**Main declarations**

- All declarations below live in `namespace PaperLib.SimpleGraph`:
- **Total mutual-visibility sets**: `PaperLib.SimpleGraph.IsTotalMutualVisibilitySet`, `PaperLib.SimpleGraph.isTotalMutualVisibilitySet_def`, `PaperLib.SimpleGraph.isTotalMutualVisibilitySet_iff`, `PaperLib.SimpleGraph.IsTotalMutualVisibilitySet.subset`, `PaperLib.SimpleGraph.IsTotalMutualVisibilitySet.isMutualVisibilitySet`, `PaperLib.SimpleGraph.IsTotalMutualVisibilitySet.preconnected`, `PaperLib.SimpleGraph.isTotalMutualVisibilitySet_empty_iff_preconnected`, `PaperLib.SimpleGraph.Connected.isTotalMutualVisibilitySet_empty`, `PaperLib.SimpleGraph.isTotalMutualVisibilitySet_top`, `PaperLib.SimpleGraph.isTotalMutualVisibilitySet_univ_iff`, `PaperLib.SimpleGraph.IsUniversal.isTotalMutualVisibilitySet_sdiff_singleton`, `PaperLib.SimpleGraph.Connected.isTotalMutualVisibilitySet_leafSet`, `PaperLib.SimpleGraph.IsBlockGraph.isTotalMutualVisibilitySet_nonCutVerts`, `PaperLib.SimpleGraph.Iso.isTotalMutualVisibilitySet_image_iff`, `PaperLib.SimpleGraph.Iso.isTotalMutualVisibilitySet_preimage_iff`, `PaperLib.SimpleGraph.IsConvexSet.isTotalMutualVisibilitySet_induce`, `PaperLib.SimpleGraph.Subgraph.IsConvex.isTotalMutualVisibilitySet_coe`.
- **Total & independent total mutual-visibility numbers**: `PaperLib.SimpleGraph.totalMutualVisibilityNumber`, `PaperLib.SimpleGraph.totalMutualVisibilityNumber_def`, `PaperLib.SimpleGraph.IsTotalMutualVisibilitySet.card_le_totalMutualVisibilityNumber`, `PaperLib.SimpleGraph.IsTotalMutualVisibilitySet.ncard_le_totalMutualVisibilityNumber`, `PaperLib.SimpleGraph.Connected.exists_isTotalMutualVisibilitySet_ncard_eq`, `PaperLib.SimpleGraph.totalMutualVisibilityNumber_le_card`, `PaperLib.SimpleGraph.totalMutualVisibilityNumber_le_mutualVisibilityNumber`, `PaperLib.SimpleGraph.Iso.totalMutualVisibilityNumber_eq`, `PaperLib.SimpleGraph.indepTotalMutualVisibilityNumber`, `PaperLib.SimpleGraph.indepTotalMutualVisibilityNumber_def`, `PaperLib.SimpleGraph.card_le_indepTotalMutualVisibilityNumber`, `PaperLib.SimpleGraph.ncard_le_indepTotalMutualVisibilityNumber`, `PaperLib.SimpleGraph.Connected.exists_isIndepSet_isTotalMutualVisibilitySet_ncard_eq`, `PaperLib.SimpleGraph.indepTotalMutualVisibilityNumber_le_totalMutualVisibilityNumber`, `PaperLib.SimpleGraph.indepTotalMutualVisibilityNumber_le_indepNum`, `PaperLib.SimpleGraph.Iso.indepTotalMutualVisibilityNumber_eq`, `Connected.one_le_indepTotalMutualVisibilityNumber_iff_one_le_totalMutualVisibilityNumber`, `PaperLib.SimpleGraph.Connected.totalMutualVisibilityNumber_eq_zero_iff`, `PaperLib.SimpleGraph.totalMutualVisibilityNumber_eq_zero_of_convex_cover`, `PaperLib.SimpleGraph.IsBlockGraph.totalMutualVisibilityNumber_eq_mutualVisibilityNumber`, `PaperLib.SimpleGraph.IsTree.totalMutualVisibilityNumber_eq_mutualVisibilityNumber`, `PaperLib.SimpleGraph.IsTree.totalMutualVisibilityNumber_eq_ncard_leafSet`, `PaperLib.SimpleGraph.IsTree.indepTotalMutualVisibilityNumber_eq_totalMutualVisibilityNumber`, `PaperLib.SimpleGraph.IsUniversal.totalMutualVisibilityNumber_eq_mutualVisibilityNumber`, `PaperLib.SimpleGraph.IsUniversal.totalMutualVisibilityNumber_eq_card_sub_one_of_ne_top`.
- **Bypass vertices & $\mu_{\mathrm{t}} = 0$**: `PaperLib.SimpleGraph.IsBypassVertex`, `PaperLib.SimpleGraph.isBypassVertex_def`, `PaperLib.SimpleGraph.isBypassVertex_iff`, `PaperLib.SimpleGraph.instDecidablePredIsBypassVertex`, `PaperLib.SimpleGraph.isBypassVertex_iff_not_exists_convex_p3`, `PaperLib.SimpleGraph.isBypassVertex_iff_not_exists_pathGraph_three_convex`, `PaperLib.SimpleGraph.Iso.isBypassVertex_iff`, `PaperLib.SimpleGraph.bypassVerts`, `PaperLib.SimpleGraph.bypassVerts_def`, `PaperLib.SimpleGraph.mem_bypassVerts_iff`, `PaperLib.SimpleGraph.bypassNumber`, `PaperLib.SimpleGraph.bypassNumber_def`, `PaperLib.SimpleGraph.Iso.bypassVerts_image`, `PaperLib.SimpleGraph.Iso.bypassNumber_eq`, `PaperLib.SimpleGraph.bypassNumber_le_card`, `PaperLib.SimpleGraph.IsTotalMutualVisibilitySet.not_mem_of_not_isBypassVertex`, `PaperLib.SimpleGraph.IsTotalMutualVisibilitySet.subset_bypassVerts`, `PaperLib.SimpleGraph.totalMutualVisibilityNumber_le_bypassNumber`, `PaperLib.SimpleGraph.Connected.isTotalMutualVisibilitySet_singleton_iff_isBypassVertex`, `PaperLib.SimpleGraph.Connected.totalMutualVisibilityNumber_eq_zero_iff_bypassNumber_eq_zero`, `PaperLib.SimpleGraph.Connected.two_le_minDegree_of_totalMutualVisibilityNumber_eq_zero`, `Connected.totalMutualVisibilityNumber_eq_zero_iff_two_le_minDegree_of_five_le_egirth`, `Connected.totalMutualVisibilityNumber_eq_zero_iff_two_le_minDegree_of_five_le_girth`.
- **Standard evaluations, bypass over-visibility & witnesses**: `PaperLib.SimpleGraph.totalMutualVisibilityNumber_top`, `PaperLib.SimpleGraph.indepTotalMutualVisibilityNumber_top`, `PaperLib.SimpleGraph.bypassVerts_top`, `PaperLib.SimpleGraph.bypassNumber_top`, `PaperLib.SimpleGraph.bypassVerts_completeBipartiteGraph`, `PaperLib.SimpleGraph.bypassNumber_completeBipartiteGraph`, `PaperLib.SimpleGraph.totalMutualVisibilityNumber_completeBipartiteGraph`, `PaperLib.SimpleGraph.totalMutualVisibilityNumber_completeBipartiteGraph_fin`, `PaperLib.SimpleGraph.bypassVerts_cycleGraph_of_five_le`, `PaperLib.SimpleGraph.bypassNumber_cycleGraph_of_five_le`, `PaperLib.SimpleGraph.totalMutualVisibilityNumber_cycleGraph_of_five_le`, `PaperLib.SimpleGraph.bypassVerts_cycleGraph_four`, `PaperLib.SimpleGraph.bypassNumber_cycleGraph_four`, `PaperLib.SimpleGraph.totalMutualVisibilityNumber_cycleGraph_four`, `PaperLib.SimpleGraph.indepTotalMutualVisibilityNumber_cycleGraph_four`, `PaperLib.SimpleGraph.IsBypassOverVisible`, `PaperLib.SimpleGraph.isBypassOverVisible_def`, `PaperLib.SimpleGraph.isBypassOverVisible_iff`, `PaperLib.SimpleGraph.IsBypassOverVisible.connected`, `PaperLib.SimpleGraph.IsBypassOverVisible.exists_mem_sdiff`, `PaperLib.SimpleGraph.IsBypassOverVisible.indepTotalMutualVisibilityNumber_eq`, `PaperLib.SimpleGraph.Iso.isBypassOverVisible_iff`, `PaperLib.SimpleGraph.not_isTotalMutualVisibilitySet_cycleGraph_four_zero_two`, `PaperLib.SimpleGraph.totalMutualVisibilityNumber_lt_bypassNumber_k33`, `PaperLib.SimpleGraph.not_isBypassOverVisible_cycleGraph_four`, `PaperLib.SimpleGraph.exists_isBypassOverVisible_fin_six`.

**Literature-linked results**

- *theorem, close match* — Proves bypass-vertex criteria, mu_t = 0 characterizations, girth >= 5 criteria, and evaluations on complete, complete bipartite, and cycle graphs. (83 declarations; Di Stefano 2021; Cicerone, Di Stefano, Drožđek et al. 2023; Kuziak & Rodríguez-Velázquez 2023)

**Sources**: [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Di Stefano 2021](https://doi.org/10.1016/j.amc.2021.126850), *Mutual visibility in graphs*; [Cicerone, Di Stefano, Drožđek et al. 2023](https://doi.org/10.1016/j.tcs.2023.114096), *Variety of mutual-visibility problems in graphs*; [Kuziak & Rodríguez-Velázquez 2023](https://doi.org/10.1007/s40840-023-01590-3), *Total Mutual-Visibility in Graphs with Emphasis on Lexicographic and Cartesian Products*


### Mutual Visibility and Independent Mutual Visibility in Corona Graphs

`PaperLib.Combinatorics.SimpleGraph.TotalMutualVisibility.Corona` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TotalMutualVisibility/Corona.lean) · 22 public theorems · 0 definitions · 571 lines

This module develops shortest-path finite distance identities, cut-vertex separation, and exact formulas for the mutual-visibility number $\mu(G \circ H)$ and independent mutual-visibility number $\mu_{\mathrm{i}}(G \circ H)$ in Frucht--Harary corona graphs `SimpleGraph.corona G H`, proved under standard Lean axioms:

1. **Corona finite distance identities**: building on the extended corona distance formulas from `PaperLib.Combinatorics.SimpleGraph.EquidistantDimension`, establishes `ℕ`-valued distances in `G.corona H` between base vertices (`dist_corona_inl_inl`), reachable base and fiber vertices (`dist_corona_inr_inl`, `dist_corona_inl_inr`), and reachable fiber vertices in distinct fibers (`dist_corona_inr_inr_of_ne`).
2. **Fiber mutual-visibility and cut-vertex separation**:
- In any connected graph `G`, the full fiber union `Set.range Sum.inr` is a mutual-visibility set of `G.corona H` (`PaperLib.SimpleGraph.isMutualVisibilitySet_corona_range_inr`).
- Any mutual-visibility set of `G.corona H` containing a base vertex `.inl v` and at least one vertex outside `{v}` (in the base projection) must be disjoint from the fiber `{v} × W` (`PaperLib.SimpleGraph.IsMutualVisibilitySet.not_mem_corona_inr_of_mem_inl`).
3. **Exact corona mutual-visibility and independent mutual-visibility formulas**:
- For finite `[Nontrivial V]` and `[Nonempty W]`, `mutualVisibilityNumber (G.corona H) ≤ Nat.card V * Nat.card W` (`PaperLib.SimpleGraph.mutualVisibilityNumber_corona_le`), with equality whenever `G` is connected (`PaperLib.SimpleGraph.Connected.mutualVisibilityNumber_corona`). Both `[Nonempty W]` and `[Nontrivial V]` are essential: for `W = Empty`, `G.corona H ≃g G`; for `|V| = 1`, `(pathGraph 1).corona (⊤ : SimpleGraph (Fin 2)) = ⊤` has $\mu = 3 > 1 \cdot 2$ and `(pathGraph 1).corona (⊥ : SimpleGraph (Fin 1)) ≃g K_2` has $\mu = 2 > 1 \cdot 1$.
- For `H = (⊥ : SimpleGraph W)` (and specifically `H = (⊥ : SimpleGraph (Fin k))` with `1 ≤ k`), `Set.range Sum.inr` is independent, giving `indepMutualVisibilityNumber (G.corona (⊥ : SimpleGraph (Fin k))) = k * Nat.card V` and equality with `mutualVisibilityNumber (G.corona (⊥ : SimpleGraph (Fin k)))`.
4. **Concrete non-vacuity and sharpness witnesses**: exact evaluations on `(pathGraph 3).corona (⊥ : SimpleGraph (Fin 2))`, `(cycleGraph 4).corona (pathGraph 3)`, and `(cycleGraph 4).corona (⊥ : SimpleGraph (Fin 2))`, plus sharpness witnesses showing that `[Nontrivial V]`, `[Nonempty W]`, and `G.Connected` cannot be omitted from the corona formula.

**Main declarations**

- **Corona finite metric identities**: `PaperLib.SimpleGraph.dist_corona_inl_inl`, `PaperLib.SimpleGraph.dist_corona_inr_inl`, `PaperLib.SimpleGraph.dist_corona_inl_inr`, `PaperLib.SimpleGraph.dist_corona_inr_inr_of_ne`.
- **Visibility & cut-vertex separation**: `PaperLib.SimpleGraph.isMutualVisibilitySet_corona_range_inr`, `PaperLib.SimpleGraph.IsMutualVisibilitySet.not_mem_corona_inr_of_mem_inl`, `PaperLib.SimpleGraph.isIndepSet_corona_bot_range_inr`.
- **Exact formulas**: `PaperLib.SimpleGraph.mutualVisibilityNumber_corona_le`, `PaperLib.SimpleGraph.Connected.mutualVisibilityNumber_corona`, `PaperLib.SimpleGraph.Connected.indepMutualVisibilityNumber_corona_bot_of_nonempty`, `PaperLib.SimpleGraph.Connected.indepMutualVisibilityNumber_corona_bot`, `PaperLib.SimpleGraph.Connected.indepMutualVisibilityNumber_eq_mutualVisibilityNumber_corona_bot`, `PaperLib.SimpleGraph.Iso.mutualVisibilityNumber_corona_eq`, `PaperLib.SimpleGraph.Iso.indepMutualVisibilityNumber_corona_eq`.
- **Concrete witnesses**: `PaperLib.SimpleGraph.mutualVisibilityNumber_corona_pathGraph_three_bot_two`, `PaperLib.SimpleGraph.indepMutualVisibilityNumber_corona_pathGraph_three_bot_two`, `PaperLib.SimpleGraph.mutualVisibilityNumber_corona_cycleGraph_four_pathGraph_three`, `PaperLib.SimpleGraph.indepMutualVisibilityNumber_corona_cycleGraph_four_bot_two`, `PaperLib.SimpleGraph.mutualVisibilityNumber_corona_pathGraph_one_top_two_ne`, `PaperLib.SimpleGraph.mutualVisibilityNumber_corona_pathGraph_one_bot_one_ne`, `PaperLib.SimpleGraph.mutualVisibilityNumber_corona_pathGraph_two_empty_ne`, `PaperLib.SimpleGraph.mutualVisibilityNumber_corona_bot_two_bot_two_ne`.

**Literature-linked results**

- *theorem, close match* — Proves corona distance identities and exact mutual-visibility and independent mutual-visibility formulas for G corona H. (22 declarations; Frucht & Harary 1970; Di Stefano 2021; Cicerone, Di Stefano, Drožđek et al. 2023)

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Gross & Yellen 2005](https://doi.org/10.1201/9781420057140), *Graph Theory and Its Applications*; [Frucht & Harary 1970](https://doi.org/10.1007/bf01844162), *On the corona of two graphs*; [Di Stefano 2021](https://doi.org/10.1016/j.amc.2021.126850), *Mutual visibility in graphs*; [Cicerone, Di Stefano, Drožđek et al. 2023](https://doi.org/10.1016/j.tcs.2023.114096), *Variety of mutual-visibility problems in graphs*


### Stars, Generalized Complete Graphs, and Constructive Join Realization

`PaperLib.Combinatorics.SimpleGraph.TotalMutualVisibility.GeneralizedComplete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TotalMutualVisibility/GeneralizedComplete.lean) · 42 public theorems · 4 definitions · 679 lines

This module develops star graphs, generalized complete graphs, and non-trivial generalized complete graphs on canonical `SimpleGraph` carriers over arbitrary vertex types, together with their constructive realization via `SimpleGraph.join` under standard Lean axioms:

1. **Star graphs (`PaperLib.SimpleGraph.IsStarGraph`)**: Characterization `∃ r : V, G = starGraph r`, isomorphism invariance, equivalence with `G ≃g starGraph r`, and `IsStarGraph.isTree`.
2. **Generalized complete graphs (`PaperLib.SimpleGraph.IsGeneralizedCompleteGraph`) and non-trivial generalized complete graphs (`PaperLib.SimpleGraph.IsNontrivialGeneralizedCompleteGraph`)**: Universal vertex `u` with transitive adjacency on `{u}ᶜ` (and at least one non-`u` vertex, resp. two non-adjacent non-`u` vertices), isomorphism invariance, connectedness, `G ≠ ⊤`, `3 ≤ Nat.card V`, uniqueness of `u` (`existsUnique_isUniversal`), star/triangle dichotomy (`isStarGraph_iff_forall_not_adj`, `not_isStarGraph_iff_exists_clique_fin3`, `isTree_iff_isStarGraph`), and non-triviality of stars on at least `3` vertices.
3. **Constructive join realization (`PaperLib.SimpleGraph.generalizedCompleteGraph`)**: `(⊤ : SimpleGraph Unit).join (sigmaDisjointCliques sizes)` (using canonical `SimpleGraph.sigmaDisjointCliques` from `PaperLib.Combinatorics.SimpleGraph.DisjointCliques`) and exact finite-graph classifications (`isGeneralizedCompleteGraph_iff_exists_iso_generalizedCompleteGraph`, `isNontrivialGeneralizedCompleteGraph_iff_exists_iso_generalizedCompleteGraph`).
4. **Concrete witnesses**: Positive witnesses on `starGraph (0 : Fin 3)` and `generalizedCompleteGraph ![2, 1]` (non-star), and a negative witness on `(⊤ : SimpleGraph (Fin 4)) \ edge 2 3` (universal vertices `0`, `1` yet non-transitive).

**Main declarations**

- All declarations below live in `namespace PaperLib.SimpleGraph`:
- `PaperLib.SimpleGraph.IsStarGraph`, `PaperLib.SimpleGraph.isStarGraph_def`, `PaperLib.SimpleGraph.isStarGraph_iff`, `PaperLib.SimpleGraph.isStarGraph_starGraph`, `PaperLib.SimpleGraph.Iso.isStarGraph_iff`, `PaperLib.SimpleGraph.isStarGraph_iff_exists_iso_starGraph`, `PaperLib.SimpleGraph.IsStarGraph.isTree`, `PaperLib.SimpleGraph.IsStarGraph.connected`
- `PaperLib.SimpleGraph.IsGeneralizedCompleteGraph`, `PaperLib.SimpleGraph.isGeneralizedCompleteGraph_def`, `PaperLib.SimpleGraph.isGeneralizedCompleteGraph_iff`, `PaperLib.SimpleGraph.IsNontrivialGeneralizedCompleteGraph`, `PaperLib.SimpleGraph.isNontrivialGeneralizedCompleteGraph_def`, `PaperLib.SimpleGraph.isNontrivialGeneralizedCompleteGraph_iff`, `PaperLib.SimpleGraph.Iso.isGeneralizedCompleteGraph_iff`, `PaperLib.SimpleGraph.Iso.isNontrivialGeneralizedCompleteGraph_iff`, `PaperLib.SimpleGraph.IsNontrivialGeneralizedCompleteGraph.isGeneralizedCompleteGraph`, `PaperLib.SimpleGraph.IsNontrivialGeneralizedCompleteGraph.ne_top`, `PaperLib.SimpleGraph.IsGeneralizedCompleteGraph.connected`, `PaperLib.SimpleGraph.IsNontrivialGeneralizedCompleteGraph.connected`, `PaperLib.SimpleGraph.IsNontrivialGeneralizedCompleteGraph.three_le_ncard`, `PaperLib.SimpleGraph.IsNontrivialGeneralizedCompleteGraph.three_le_ncard_univ`, `PaperLib.SimpleGraph.IsNontrivialGeneralizedCompleteGraph.existsUnique_isUniversal`, `PaperLib.SimpleGraph.IsNontrivialGeneralizedCompleteGraph.isStarGraph_iff_forall_not_adj`, `IsNontrivialGeneralizedCompleteGraph.not_isStarGraph_iff_exists_clique_fin3`, `PaperLib.SimpleGraph.IsNontrivialGeneralizedCompleteGraph.isTree_iff_isStarGraph`, `PaperLib.SimpleGraph.IsStarGraph.isNontrivialGeneralizedCompleteGraph_of_exists_ne`, `PaperLib.SimpleGraph.IsStarGraph.isNontrivialGeneralizedCompleteGraph_of_three_le_ncard`
- `PaperLib.SimpleGraph.generalizedCompleteGraph`, `PaperLib.SimpleGraph.generalizedCompleteGraph_def`, `PaperLib.SimpleGraph.generalizedCompleteGraph_adj_inl_inl`, `PaperLib.SimpleGraph.generalizedCompleteGraph_adj_inl_inr`, `PaperLib.SimpleGraph.generalizedCompleteGraph_adj_inr_inl`, `PaperLib.SimpleGraph.generalizedCompleteGraph_adj_inr_inr`, `PaperLib.SimpleGraph.generalizedCompleteGraph_adj`, `PaperLib.SimpleGraph.instDecidableRelGeneralizedCompleteGraphAdj`, `PaperLib.SimpleGraph.isUniversal_generalizedCompleteGraph_inl`, `PaperLib.SimpleGraph.isGeneralizedCompleteGraph_generalizedCompleteGraph`, `PaperLib.SimpleGraph.isNontrivialGeneralizedCompleteGraph_generalizedCompleteGraph`, `PaperLib.SimpleGraph.isGeneralizedCompleteGraph_iff_exists_iso_generalizedCompleteGraph`, `isNontrivialGeneralizedCompleteGraph_iff_exists_iso_generalizedCompleteGraph`
- `PaperLib.SimpleGraph.isNontrivialGeneralizedCompleteGraph_starGraph_fin3`, `PaperLib.SimpleGraph.isNontrivialGeneralizedCompleteGraph_two_one`, `PaperLib.SimpleGraph.not_isStarGraph_generalizedCompleteGraph_two_one`, `PaperLib.SimpleGraph.isUniversal_top_sdiff_edge_zero`, `PaperLib.SimpleGraph.isUniversal_top_sdiff_edge_one`, `PaperLib.SimpleGraph.not_isGeneralizedCompleteGraph_top_sdiff_edge`

**Literature-linked results**

- *theorem, close match* — Establishes universal-vertex uniqueness, star/triangle dichotomies, and classification of generalized complete graphs up to isomorphism. (42 declarations; Harary 1963; Isaak 2004; Cicerone, Di Stefano, Drožđek et al. 2023)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Harary 1963](https://doi.org/10.4153/cmb-1963-001-x), *A Characterization of Block-Graphs*; [Howorka 1977](https://doi.org/10.1093/qmath/28.4.417), *A characterization of distance-hereditary graphs*; [Isaak 2004](https://doi.org/10.1007/s00373-004-0564-1), *Sum List Coloring Block Graphs*; [Cicerone, Di Stefano, Drožđek et al. 2023](https://doi.org/10.1016/j.tcs.2023.114096), *Variety of mutual-visibility problems in graphs*


### Independent Mutual-Visibility Number, Small-Diameter Graphs, Cycles, and Trees

`PaperLib.Combinatorics.SimpleGraph.TotalMutualVisibility.IndepVisibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TotalMutualVisibility/IndepVisibility.lean) · 30 public theorems · 4 definitions · 966 lines

Flags: 1 formalization caveat

This module develops the independent mutual-visibility number $\mu_{\mathrm{i}}(G)$ of a simple graph, its exact coincidence with the independence number $\alpha(G)$ on graphs of diameter at most $3$, exact evaluations for cycles $C_k$ and trees, and non-vacuity and sharpness witnesses:

1. **Independent mutual-visibility number (`PaperLib.SimpleGraph.indepMutualVisibilityNumber`)**: maximum cardinality of a finite independent mutual-visibility set of `G` (totalized to `0` if unbounded), attainment on finite graphs, upper bounds against `PaperLib.SimpleGraph.mutualVisibilityNumber`, `indepNum`, and `Nat.card V`, isomorphism invariance, and exact evaluations on `⊤` and `⊥`.
2. **Small-diameter characterization ($\mathrm{diam}(G) \le 3$)**: every independent set in a graph with `G.ediam ≤ 3` is a mutual-visibility set (`PaperLib.SimpleGraph.IsIndepSet.isMutualVisibilitySet_of_ediam_le_three`), yielding `indepMutualVisibilityNumber G = G.indepNum` whenever `G.ediam ≤ 3` (or `G.Connected` and `G.diam ≤ 3`).
3. **Cycles $C_k$ and trees**: exact evaluation `mutualVisibilityNumber (cycleGraph k) = 3` for all `3 ≤ k`, `indepMutualVisibilityNumber (cycleGraph k) = 3` for all `6 ≤ k`, and the tree formula `indepMutualVisibilityNumber G = G.leafSet.ncard = mutualVisibilityNumber G` for finite trees with at least `3` vertices.
4. **Concrete non-vacuity and sharpness witnesses**:
- `pathGraph 5` (diameter `4`): `indepMutualVisibilityNumber = 2 < 3 = indepNum`;
- `cycleGraph 6`: `indepMutualVisibilityNumber = 3`;
- `cycleGraph 5`: `indepMutualVisibilityNumber = 2 < 3 = mutualVisibilityNumber`;
- `pathGraph 2` ($2$-vertex tree): `indepMutualVisibilityNumber = 1 < 2 = mutualVisibilityNumber`;
- `(⊥ : SimpleGraph (Fin 2))`: `diam = 0 ≤ 3` yet `indepMutualVisibilityNumber = 1 < 2 = indepNum`.

**Main declarations**

- **Definition & basic API**: `PaperLib.SimpleGraph.indepMutualVisibilityNumber`, `PaperLib.SimpleGraph.indepMutualVisibilityNumber_def`, `PaperLib.SimpleGraph.card_le_indepMutualVisibilityNumber`, `PaperLib.SimpleGraph.ncard_le_indepMutualVisibilityNumber`, `PaperLib.SimpleGraph.exists_isIndepSet_isMutualVisibilitySet_ncard_eq`, `PaperLib.SimpleGraph.indepMutualVisibilityNumber_le_mutualVisibilityNumber`, `PaperLib.SimpleGraph.indepMutualVisibilityNumber_le_indepNum`, `PaperLib.SimpleGraph.indepMutualVisibilityNumber_le_min`, `PaperLib.SimpleGraph.indepMutualVisibilityNumber_le_card`, `PaperLib.SimpleGraph.indepMutualVisibilityNumber_of_isEmpty`, `PaperLib.SimpleGraph.one_le_indepMutualVisibilityNumber`, `PaperLib.SimpleGraph.Iso.indepMutualVisibilityNumber_eq`, `PaperLib.SimpleGraph.indepMutualVisibilityNumber_top`, `PaperLib.SimpleGraph.indepMutualVisibilityNumber_bot`.
- **Small-diameter characterization**: `PaperLib.SimpleGraph.IsIndepSet.isMutualVisibilitySet_of_ediam_le_three`, `PaperLib.SimpleGraph.indepMutualVisibilityNumber_eq_indepNum_of_ediam_le_three`, `PaperLib.SimpleGraph.IsIndepSet.isMutualVisibilitySet_of_diam_le_three`, `PaperLib.SimpleGraph.indepMutualVisibilityNumber_eq_indepNum_of_diam_le_three`.
- **Cycles & trees**: `PaperLib.SimpleGraph.mutualVisibilityNumber_cycleGraph`, `PaperLib.SimpleGraph.indepMutualVisibilityNumber_cycleGraph_of_six_le`, `PaperLib.SimpleGraph.IsTree.indepMutualVisibilityNumber_eq_ncard_leafSet`, `PaperLib.SimpleGraph.IsTree.indepMutualVisibilityNumber_eq_mutualVisibilityNumber`.
- **Concrete witnesses**: `PaperLib.SimpleGraph.indepMutualVisibilityNumber_pathGraph_five`, `PaperLib.SimpleGraph.indepNum_pathGraph_five`, `PaperLib.SimpleGraph.indepMutualVisibilityNumber_lt_indepNum_pathGraph_five`, `PaperLib.SimpleGraph.indepMutualVisibilityNumber_cycleGraph_six`, `PaperLib.SimpleGraph.indepMutualVisibilityNumber_cycleGraph_five`, `PaperLib.SimpleGraph.indepMutualVisibilityNumber_lt_mutualVisibilityNumber_cycleGraph_five`, `PaperLib.SimpleGraph.indepMutualVisibilityNumber_pathGraph_two`, `PaperLib.SimpleGraph.indepMutualVisibilityNumber_pathGraph_two_lt`, `PaperLib.SimpleGraph.indepMutualVisibilityNumber_lt_indepNum_bot_fin_two`.

**Literature-linked results**

- *theorem, close match* — Proves diameter &lt;= 3 equality with independence number and exact mu_i evaluations for paths, cycles, and trees. (30 declarations; Cicerone, Di Stefano, Drožđek et al. 2023; Di Stefano 2021; Kuziak & Rodríguez-Velázquez 2023)

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Cicerone, Di Stefano, Drožđek et al. 2023](https://doi.org/10.1016/j.tcs.2023.114096), *Variety of mutual-visibility problems in graphs*; [Di Stefano 2021](https://doi.org/10.1016/j.amc.2021.126850), *Mutual visibility in graphs*; [Kuziak & Rodríguez-Velázquez 2023](https://doi.org/10.1007/s40840-023-01590-3), *Total Mutual-Visibility in Graphs with Emphasis on Lexicographic and Cartesian Products*


### Total Mutual-Visibility in Cartesian Product Graphs

`PaperLib.Combinatorics.SimpleGraph.TotalMutualVisibility.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TotalMutualVisibility/Product.lean) · 22 public theorems · 5 definitions · 1,406 lines

This module develops total mutual-visibility numbers and bypass vertices in Cartesian (box) product graphs $G \mathbin{\square} H$ and indexed Cartesian products `SimpleGraph.piBoxProd`, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Non-bypass propagation and $\mu_{\mathrm{t}} = 0$ characterizations**: propagation of non-bypass vertices from either factor (`PaperLib.SimpleGraph.not_isBypassVertex_boxProd_left`, `PaperLib.SimpleGraph.not_isBypassVertex_boxProd_right`), and exact characterization of $\mu_{\mathrm{t}}(G \mathbin{\square} H) = 0$ and $\mu_{\mathrm{t}}(\square_i G_i) = 0$ (`PaperLib.SimpleGraph.Connected.totalMutualVisibilityNumber_boxProd_eq_zero_iff`, `PaperLib.SimpleGraph.totalMutualVisibilityNumber_piBoxProd_eq_zero_iff`).
2. **General Cartesian product bounds, $\mu_{\mathrm{t}} = 1$, trees, and complete products**: lower bound via independent total mutual-visibility sets (`Connected.indepTotalMutualVisibilityNumber_mul_totalMutualVisibilityNumber_le_boxProd`), layer upper bounds (`PaperLib.SimpleGraph.totalMutualVisibilityNumber_boxProd_le_mul_card_right`, `PaperLib.SimpleGraph.totalMutualVisibilityNumber_boxProd_le_mul_card_left`), combined two-sided bounds (`PaperLib.SimpleGraph.Connected.totalMutualVisibilityNumber_boxProd_bounds`), factor characterization for $\mu_{\mathrm{t}}(G \mathbin{\square} H) = 1$ (`PaperLib.SimpleGraph.Connected.totalMutualVisibilityNumber_boxProd_eq_one_imp`), bypass-vertex and product formulas for trees (`PaperLib.SimpleGraph.IsTree.bypassVerts_eq_leafSet`, `PaperLib.SimpleGraph.IsTree.totalMutualVisibilityNumber_boxProd`, `PaperLib.SimpleGraph.IsTree.totalMutualVisibilityNumber_boxProd_top`), and complete-graph products (`PaperLib.SimpleGraph.totalMutualVisibilityNumber_top_boxProd_top`).
3. **Generalized complete graphs in Cartesian products**: exact bypass set and $\mu_{\mathrm{t}}$-number for non-trivial generalized complete graphs (`PaperLib.SimpleGraph.IsNontrivialGeneralizedCompleteGraph.bypassVerts_eq_compl_singleton`, `PaperLib.SimpleGraph.IsNontrivialGeneralizedCompleteGraph.totalMutualVisibilityNumber_eq`), upper bound (`IsNontrivialGeneralizedCompleteGraph.totalMutualVisibilityNumber_boxProd_le`), and exact equality characterization by star factors (`IsNontrivialGeneralizedCompleteGraph.totalMutualVisibilityNumber_boxProd_eq_iff`).
4. **Bypass over-visible supermultiplicativity**: strict supermultiplicativity $\mu_{\mathrm{t}}(G) \mu_{\mathrm{t}}(H) < \mu_{\mathrm{t}}(G \mathbin{\square} H)$ when both factors are bypass over-visible (`PaperLib.SimpleGraph.IsBypassOverVisible.lt_totalMutualVisibilityNumber_boxProd`).
5. **Concrete witnesses**: exact evaluation on `pathGraph 3 □ cycleGraph 4`, equality on `starGraph (0 : Fin 3) □ generalizedCompleteGraph ![2, 1]`, strict inequality on `generalizedCompleteGraph ![2, 1] □ generalizedCompleteGraph ![2, 1]`, and a $6$-vertex bypass over-visible product witness.

**Main declarations**

- All declarations below live in `namespace PaperLib.SimpleGraph`:
- **Non-bypass propagation & $\mu_{\mathrm{t}} = 0$**: `PaperLib.SimpleGraph.not_isBypassVertex_boxProd_left`, `PaperLib.SimpleGraph.not_isBypassVertex_boxProd_right`, `PaperLib.SimpleGraph.Connected.totalMutualVisibilityNumber_boxProd_eq_zero_iff`, `PaperLib.SimpleGraph.totalMutualVisibilityNumber_piBoxProd_eq_zero_iff`.
- **Bounds, $\mu_{\mathrm{t}} = 1$, trees & complete products**: `Connected.indepTotalMutualVisibilityNumber_mul_totalMutualVisibilityNumber_le_boxProd`, `PaperLib.SimpleGraph.totalMutualVisibilityNumber_boxProd_le_mul_card_right`, `PaperLib.SimpleGraph.totalMutualVisibilityNumber_boxProd_le_mul_card_left`, `PaperLib.SimpleGraph.Connected.totalMutualVisibilityNumber_boxProd_bounds`, `PaperLib.SimpleGraph.Connected.totalMutualVisibilityNumber_boxProd_eq_one_imp`, `PaperLib.SimpleGraph.IsTree.bypassVerts_eq_leafSet`, `PaperLib.SimpleGraph.IsTree.totalMutualVisibilityNumber_boxProd`, `PaperLib.SimpleGraph.IsTree.totalMutualVisibilityNumber_boxProd_top`, `PaperLib.SimpleGraph.totalMutualVisibilityNumber_top_boxProd_top`.
- **Generalized complete graphs**: `PaperLib.SimpleGraph.IsNontrivialGeneralizedCompleteGraph.bypassVerts_eq_compl_singleton`, `PaperLib.SimpleGraph.IsNontrivialGeneralizedCompleteGraph.totalMutualVisibilityNumber_eq`, `IsNontrivialGeneralizedCompleteGraph.totalMutualVisibilityNumber_boxProd_le`, `IsNontrivialGeneralizedCompleteGraph.totalMutualVisibilityNumber_boxProd_eq_iff`.
- **Bypass over-visible supermultiplicativity**: `PaperLib.SimpleGraph.IsBypassOverVisible.lt_totalMutualVisibilityNumber_boxProd`.
- **Concrete witnesses**: `PaperLib.SimpleGraph.totalMutualVisibilityNumber_boxProd_pathGraph_three_cycleGraph_four`, `PaperLib.SimpleGraph.totalMutualVisibilityNumber_boxProd_star_three_generalized_two_one`, `PaperLib.SimpleGraph.strict_lt_totalMutualVisibilityNumber_boxProd_generalized_two_one`, `PaperLib.SimpleGraph.exists_strict_lt_totalMutualVisibilityNumber_boxProd_fin_six`.

**Literature-linked results**

- *theorem, close match* — Proves Cartesian product non-bypass propagation, tree/complete product mu_t formulas, and bypass over-visible supermultiplicativity. (22 declarations; Cicerone, Di Stefano & Klavžar 2022; Kuziak & Rodríguez-Velázquez 2023; Cicerone, Di Stefano, Drožđek et al. 2023)

**Sources**: [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Cicerone, Di Stefano & Klavžar 2022](https://doi.org/10.1016/j.amc.2022.127619), *On the mutual visibility in Cartesian products and triangle-free graphs*; [Kuziak & Rodríguez-Velázquez 2023](https://doi.org/10.1007/s40840-023-01590-3), *Total Mutual-Visibility in Graphs with Emphasis on Lexicographic and Cartesian Products*; [Cicerone, Di Stefano, Drožđek et al. 2023](https://doi.org/10.1016/j.tcs.2023.114096), *Variety of mutual-visibility problems in graphs*


### Theta Graphs, Bypass Vertices, and Bypass Over-Visibility

`PaperLib.Combinatorics.SimpleGraph.TotalMutualVisibility.ThetaGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TotalMutualVisibility/ThetaGraph.lean) · 34 public theorems · 2 definitions · 1,004 lines

This module develops the theta-graph carrier `PaperLib.SimpleGraph.thetaGraph`, the admissibility predicate `PaperLib.SimpleGraph.IsThetaParams`, the exact bypass-vertex and $\mu_{\mathrm{t}} = 0$ classification for theta graphs, and the infinite bypass over-visible theta family $\Theta_i$, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Theta graph carrier and admissibility** (`PaperLib.SimpleGraph.thetaGraph`, `PaperLib.SimpleGraph.IsThetaParams`): Realization of $\Theta(p_0, \ldots, p_{k-1})$ as a subdivided multigraph `SimpleGraph.chainGraph` on `Fin 2` branch vertices and `Fin k` chains, adjacency API, decidable adjacency, admissibility equivalence `PaperLib.SimpleGraph.isThetaParams_iff_of_two_le`, `IsSimpleSubdivision`, connectedness, and exact branch/internal degrees.
2. **Exact bypass-vertex and $\mu_{\mathrm{t}} = 0$ classification**: Non-bypass criteria for internal vertices (`4 ≤ p e`, `3 ≤ p e` with `2 ≤ p 0`, unique length-`2` arm) and branch vertices, positive bypass criteria when `p 0 = 1` with `p e ∈ {2, 3}` or when two arms have length `2`, and the full characterization `PaperLib.SimpleGraph.IsThetaParams.totalMutualVisibilityNumber_eq_zero_iff`: $\mu_{\mathrm{t}}(\Theta(p_0, \ldots, p_{k-1})) = 0$ iff $(p_0 = 1 \land p_1 \ge 4)$, $(p_0 = 2 \land p_1 \ge 3)$, or $p_0 \ge 3$.
3. **Bypass over-visible theta family $\Theta_i$ (`2 ≤ i < k`)**: When the first `i` arms have length `2` and the remaining `k - i` arms have length at least `3`, the bypass set consists precisely of the `i` internal vertices of the length-`2` arms, is independent, fails to be a total mutual-visibility set, becomes a total mutual-visibility set upon removing any single vertex, and witnesses `PaperLib.SimpleGraph.IsBypassOverVisible` with $\mu_{\mathrm{t}}(\Theta_i) = i - 1 < i = \mathrm{bp}(\Theta_i)$.
4. **Concrete witnesses**: $\mu_{\mathrm{t}}(\Theta(1, 4)) = 0$ (and non-over-visibility) and $\mu_{\mathrm{t}}(\Theta(2, 2, 4)) = 1$ with bypass over-visibility.

**Main declarations**

- `PaperLib.SimpleGraph.thetaGraph`, `PaperLib.SimpleGraph.thetaGraph_def`, `PaperLib.SimpleGraph.thetaGraph_adj_inl_inl`, `PaperLib.SimpleGraph.thetaGraph_adj_inl_inr`, `PaperLib.SimpleGraph.thetaGraph_adj_inr_inl`, `PaperLib.SimpleGraph.thetaGraph_adj_inr_inr`, `PaperLib.SimpleGraph.instDecidableRelThetaGraphAdj`, `PaperLib.SimpleGraph.IsThetaParams`, `PaperLib.SimpleGraph.isThetaParams_def`, `PaperLib.SimpleGraph.isThetaParams_iff`, `PaperLib.SimpleGraph.isThetaParams_iff_of_two_le`, `PaperLib.SimpleGraph.IsThetaParams.isSimpleSubdivision`, `PaperLib.SimpleGraph.IsThetaParams.connected`, `PaperLib.SimpleGraph.IsThetaParams.degree_branch`, `PaperLib.SimpleGraph.IsThetaParams.degree_internal`
- `PaperLib.SimpleGraph.not_isBypassVertex_thetaGraph_inr_of_four_le`, `PaperLib.SimpleGraph.not_isBypassVertex_thetaGraph_inr_of_three_le`, `PaperLib.SimpleGraph.not_isBypassVertex_thetaGraph_inr_of_two_unique`, `PaperLib.SimpleGraph.isBypassVertex_thetaGraph_inr_of_one_two`, `PaperLib.SimpleGraph.isBypassVertex_thetaGraph_inr_of_one_three`, `PaperLib.SimpleGraph.isBypassVertex_thetaGraph_inr_of_two_two`, `PaperLib.SimpleGraph.not_isBypassVertex_thetaGraph_inl_of_one_four`, `PaperLib.SimpleGraph.not_isBypassVertex_thetaGraph_inl_of_two_le_three_le`, `PaperLib.SimpleGraph.bypassVerts_thetaGraph_eq_empty_of_zero_regime`, `PaperLib.SimpleGraph.IsThetaParams.totalMutualVisibilityNumber_eq_zero_iff`
- `PaperLib.SimpleGraph.bypassVerts_thetaGraph_of_prefix_two`, `PaperLib.SimpleGraph.bypassNumber_thetaGraph_of_prefix_two`, `PaperLib.SimpleGraph.isIndepSet_bypassVerts_thetaGraph_of_prefix_two`, `PaperLib.SimpleGraph.isTotalMutualVisibilitySet_bypassVerts_sdiff_singleton_of_prefix_two`, `PaperLib.SimpleGraph.ncard_bypassVerts_sdiff_singleton_of_prefix_two`, `PaperLib.SimpleGraph.not_isTotalMutualVisibilitySet_bypassVerts_of_prefix_two`, `PaperLib.SimpleGraph.totalMutualVisibilityNumber_thetaGraph_of_prefix_two`, `PaperLib.SimpleGraph.isBypassOverVisible_thetaGraph_of_prefix_two`
- `PaperLib.SimpleGraph.totalMutualVisibilityNumber_thetaGraph_one_four_eq_zero`, `PaperLib.SimpleGraph.not_isBypassOverVisible_thetaGraph_one_four`, `PaperLib.SimpleGraph.totalMutualVisibilityNumber_thetaGraph_two_two_four_eq_one`, `PaperLib.SimpleGraph.isBypassOverVisible_thetaGraph_two_two_four`

**Literature-linked results**

- *theorem, close match* — Classifies bypass vertices and mu_t = 0 parameters on theta graphs and establishes bypass over-visibility on Theta_i. (34 declarations; Cicerone, Di Stefano, Drožđek et al. 2023; Kuziak & Rodríguez-Velázquez 2023)

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Balakrishnan & Ranganathan 2000](https://doi.org/10.1007/978-1-4419-8505-7), *A Textbook of Graph Theory*; [Cicerone, Di Stefano, Drožđek et al. 2023](https://doi.org/10.1016/j.tcs.2023.114096), *Variety of mutual-visibility problems in graphs*; [Di Stefano 2021](https://doi.org/10.1016/j.amc.2021.126850), *Mutual visibility in graphs*; [Kuziak & Rodríguez-Velázquez 2023](https://doi.org/10.1007/s40840-023-01590-3), *Total Mutual-Visibility in Graphs with Emphasis on Lexicographic and Cartesian Products*


### Isometric Subgraph Visibility Monotonicity, Maximum Degree Bounds, and Cartesian Products

`PaperLib.Combinatorics.SimpleGraph.TotalMutualVisibility.VisibilityProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TotalMutualVisibility/VisibilityProduct.lean) · 45 public theorems · 2 definitions · 882 lines

This module develops distance-preserving (isometric) subgraph monotonicity for the mutual-visibility number $\mu(G)$, the maximum-degree lower bound $\Delta(G) \le \mu(G)$, and Cartesian product bounds and exact formulas for $\mu(G \mathbin{\square} H)$ on arbitrary (possibly infinite, unless finiteness is stated) simple graphs:

1. **Distance-preserving (isometric) subgraphs and monotonicity of $\mu$**:
- Stating isometricity directly on `SimpleGraph.edist` and `SimpleGraph.dist` (avoiding the upstream `SimpleGraph.wheelGraph` symbol conflict between `FailedZeroForcing.Products` and `VertexSpan.Metric` via `PartialCube.Wiener`), establishes one-sided distance domination (`Subgraph.edist_coe_eq_iff_le`, `edist_induce_eq_iff_le`), finite-distance preservation and equivalence on connected graphs (`Subgraph.dist_coe_of_edist_eq`, `Subgraph.edist_coe_eq_of_dist_eq`, `dist_induce_of_edist_eq`), inducedness, and connectivity inheritance (`Subgraph.isInduced_of_edist_eq`, `Subgraph.connected_of_edist_eq`, `connected_induce_of_edist_eq`).
- One-way transfer of mutual visibility and mutual-visibility sets from a distance-preserving subgraph or induced subset to the ambient graph (`Subgraph.isMutualVisible_of_coe_of_edist_eq`, `Subgraph.isMutualVisibilitySet_image_of_edist_eq`, `isMutualVisible_of_induce_of_edist_eq`, `isMutualVisibilitySet_image_of_edist_induce_eq`), yielding monotonicity `Subgraph.mutualVisibilityNumber_le_of_edist_eq`, `Subgraph.mutualVisibilityNumber_le_of_dist_eq`, and `mutualVisibilityNumber_induce_le_of_edist_eq` on finite graphs.
- Mutual-visibility restriction to convex subsets (`IsConvexSet.isMutualVisibilitySet_induce`) and convex subgraphs (`Subgraph.IsConvex.isMutualVisibilitySet_coe`).
2. **Maximum-degree lower bound**:
- Every vertex neighborhood `G.neighborSet v` is a mutual-visibility set (`PaperLib.SimpleGraph.isMutualVisibilitySet_neighborSet`), yielding `PaperLib.SimpleGraph.degree_le_mutualVisibilityNumber` and `PaperLib.SimpleGraph.maxDegree_le_mutualVisibilityNumber`.
3. **Complete graphs and Cartesian product visibility bounds**:
- Exact evaluation `mutualVisibilityNumber (⊤ : SimpleGraph V) = Nat.card V` (`PaperLib.SimpleGraph.mutualVisibilityNumber_top`).
- Layer-convexity upper bounds `PaperLib.SimpleGraph.mutualVisibilityNumber_boxProd_le_mul_card_right`, `PaperLib.SimpleGraph.mutualVisibilityNumber_boxProd_le_mul_card_left`, and `PaperLib.SimpleGraph.mutualVisibilityNumber_boxProd_le_min` (for all finite graphs, without connectivity assumptions).
- Product of a mutual-visibility set and an independent mutual-visibility set (`PaperLib.SimpleGraph.isMutualVisibilitySet_boxProd_of_isIndepSet`), general lower and two-sided bounds (`PaperLib.SimpleGraph.indepMutualVisibilityNumber_mul_mutualVisibilityNumber_le_boxProd`, `PaperLib.SimpleGraph.mutualVisibilityNumber_mul_indepMutualVisibilityNumber_le_boxProd`, `PaperLib.SimpleGraph.max_mul_indepMutualVisibilityNumber_le_boxProd`, `PaperLib.SimpleGraph.mutualVisibilityNumber_boxProd_bounds`), the prism product formula `PaperLib.SimpleGraph.mutualVisibilityNumber_top_boxProd` (for all `k : ℕ` when `mutualVisibilityNumber G = indepMutualVisibilityNumber G`), and the tree Cartesian product lower bound `PaperLib.SimpleGraph.IsTree.mul_mutualVisibilityNumber_le_boxProd`.
4. **Concrete non-vacuity and sharpness witnesses**:
- Isometric non-convex subgraph witness on `cycleGraph 4` and a non-isometric spanning path subgraph inside `completeGraph (Fin 3)`.
- Sharpness of $\Delta(G) \le \mu(G)$ on `starGraph (0 : Fin 4)` and strict inequality on `cycleGraph 4`.
- Tree-product lower bound witness on `pathGraph 3 □ pathGraph 3`, two-sided bound witness on `(⊤ : SimpleGraph (Fin 2)) □ cycleGraph 5`, and exact prism formulas on `(⊤ : SimpleGraph (Fin k)) □ pathGraph 3` and `(⊤ : SimpleGraph (Fin k)) □ cycleGraph m`.

**Main declarations**

- **Isometric subgraphs & subsets**: `PaperLib.SimpleGraph.Subgraph.edist_coe_eq_iff_le`, `PaperLib.SimpleGraph.Subgraph.dist_coe_of_edist_eq`, `PaperLib.SimpleGraph.Subgraph.edist_coe_eq_of_dist_eq`, `PaperLib.SimpleGraph.Subgraph.connected_of_edist_eq`, `PaperLib.SimpleGraph.Subgraph.isInduced_of_edist_eq`, `PaperLib.SimpleGraph.Subgraph.edist_top_coe`, `PaperLib.SimpleGraph.Subgraph.isMutualVisible_of_coe_of_edist_eq`, `PaperLib.SimpleGraph.Subgraph.isMutualVisibilitySet_image_of_edist_eq`, `PaperLib.SimpleGraph.Subgraph.mutualVisibilityNumber_le_of_edist_eq`, `PaperLib.SimpleGraph.Subgraph.mutualVisibilityNumber_le_of_dist_eq`, `PaperLib.SimpleGraph.edist_induce_eq_iff_le`, `PaperLib.SimpleGraph.dist_induce_of_edist_eq`, `PaperLib.SimpleGraph.connected_induce_of_edist_eq`, `PaperLib.SimpleGraph.Subgraph.edist_induce_verts_of_edist_eq`, `PaperLib.SimpleGraph.isMutualVisible_of_induce_of_edist_eq`, `PaperLib.SimpleGraph.isMutualVisibilitySet_image_of_edist_induce_eq`, `PaperLib.SimpleGraph.mutualVisibilityNumber_induce_le_of_edist_eq`, `PaperLib.SimpleGraph.IsConvexSet.isMutualVisibilitySet_induce`, `PaperLib.SimpleGraph.Subgraph.IsConvex.isMutualVisibilitySet_coe`.
- **Maximum degree bound**: `PaperLib.SimpleGraph.isMutualVisibilitySet_neighborSet`, `PaperLib.SimpleGraph.degree_le_mutualVisibilityNumber`, `PaperLib.SimpleGraph.maxDegree_le_mutualVisibilityNumber`.
- **Complete & Cartesian product bounds**: `PaperLib.SimpleGraph.mutualVisibilityNumber_top`, `PaperLib.SimpleGraph.mutualVisibilityNumber_boxProd_le_mul_card_right`, `PaperLib.SimpleGraph.mutualVisibilityNumber_boxProd_le_mul_card_left`, `PaperLib.SimpleGraph.mutualVisibilityNumber_boxProd_le_min`, `PaperLib.SimpleGraph.isMutualVisibilitySet_boxProd_of_isIndepSet`, `PaperLib.SimpleGraph.indepMutualVisibilityNumber_mul_mutualVisibilityNumber_le_boxProd`, `PaperLib.SimpleGraph.mutualVisibilityNumber_mul_indepMutualVisibilityNumber_le_boxProd`, `PaperLib.SimpleGraph.max_mul_indepMutualVisibilityNumber_le_boxProd`, `PaperLib.SimpleGraph.mutualVisibilityNumber_boxProd_bounds`, `PaperLib.SimpleGraph.mutualVisibilityNumber_top_boxProd`, `PaperLib.SimpleGraph.IsTree.mul_mutualVisibilityNumber_le_boxProd`.
- **Concrete witnesses**: `PaperLib.SimpleGraph.edist_induce_cycleGraph_four_zero_one_two`, `PaperLib.SimpleGraph.edist_top_induce_cycleGraph_four_zero_one_two`, `PaperLib.SimpleGraph.not_edist_eq_pathGraph_three_toSubgraph_top`, `PaperLib.SimpleGraph.maxDegree_starGraph_four_eq_mutualVisibilityNumber`, `PaperLib.SimpleGraph.mutualVisibilityNumber_cycleGraph_four`, `PaperLib.SimpleGraph.maxDegree_lt_mutualVisibilityNumber_cycleGraph_four`, `PaperLib.SimpleGraph.four_le_mutualVisibilityNumber_pathGraph_three_boxProd_self`, `PaperLib.SimpleGraph.mutualVisibilityNumber_top_boxProd_pathGraph_three`, `PaperLib.SimpleGraph.mutualVisibilityNumber_top_two_boxProd_pathGraph_three`, `PaperLib.SimpleGraph.mutualVisibilityNumber_top_boxProd_cycleGraph`, `PaperLib.SimpleGraph.mutualVisibilityNumber_top_four_boxProd_cycleGraph_six`, `PaperLib.SimpleGraph.mutualVisibilityNumber_bounds_top_two_boxProd_cycleGraph_five`.

**Literature-linked results**

- *theorem, close match* — Proves distance-preserving subgraph monotonicity for mu(G), Delta(G) &lt;= mu(G), and Cartesian product mutual-visibility formulas. (45 declarations; Di Stefano 2021; Cicerone, Di Stefano & Klavžar 2022; Cicerone, Di Stefano, Drožđek et al. 2023)

**Sources**: [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Di Stefano 2021](https://doi.org/10.1016/j.amc.2021.126850), *Mutual visibility in graphs*; [Cicerone, Di Stefano & Klavžar 2022](https://doi.org/10.1016/j.amc.2022.127619), *On the mutual visibility in Cartesian products and triangle-free graphs*; [Cicerone, Di Stefano, Drožđek et al. 2023](https://doi.org/10.1016/j.tcs.2023.114096), *Variety of mutual-visibility problems in graphs*


### 1-Toughness and the Hamiltonian Vertex-Cut Component Bound

`PaperLib.Combinatorics.SimpleGraph.Toughness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/Toughness.lean) · 27 public theorems · 1 definitions · 595 lines

This module develops the theory of 1-tough simple graphs (`PaperLib.SimpleGraph.IsOneTough`), Chvátal's necessary condition for Hamiltonicity asserting that deleting any nonempty proper vertex cut `S` leaves at most `|S|` connected components (`c(G - S) ≤ |S|`), component-count lower bounds from anti-complete independent subsets, minimum-degree and connectivity consequences, and concrete witnesses on canonical `SimpleGraph` carriers under standard Lean axioms.

**Main definitions**

- `PaperLib.SimpleGraph.IsOneTough`: a simple graph `G` on `V` is 1-tough if `V` is finite and every nonempty proper vertex cut `S` leaves at most `S.ncard` connected components in `G.induce Sᶜ`.

**Main results**

- `PaperLib.SimpleGraph.isOneTough_def`, `PaperLib.SimpleGraph.isOneTough_iff`, `PaperLib.SimpleGraph.IsOneTough.card_connectedComponent_induce_compl_le`, `PaperLib.SimpleGraph.IsOneTough.finite`, `PaperLib.SimpleGraph.IsOneTough.of_subsingleton`, `PaperLib.SimpleGraph.IsOneTough.of_iso`, `PaperLib.SimpleGraph.Iso.isOneTough_iff`, `PaperLib.SimpleGraph.IsOneTough.mono`, `PaperLib.SimpleGraph.isOneTough_top`: foundational invariance, monotonicity, finiteness, and complete-graph laws for 1-toughness.
- `PaperLib.SimpleGraph.Walk.IsHamiltonianCycle.card_connectedComponent_induce_compl_le_ncard`, `PaperLib.SimpleGraph.IsHamiltonian.card_connectedComponent_induce_compl_le_ncard`, `PaperLib.SimpleGraph.IsHamiltonian.isOneTough`, `PaperLib.SimpleGraph.not_isHamiltonian_of_ncard_lt_card_connectedComponent`, `PaperLib.SimpleGraph.not_exists_isHamiltonianCycle_of_ncard_lt_card_connectedComponent`, `PaperLib.SimpleGraph.isOneTough_cycleGraph`: the Hamiltonian vertex-cut component bound `c(G - S) ≤ |S|`, non-Hamiltonicity obstructions, and 1-toughness of all cycle graphs.
- `PaperLib.SimpleGraph.IsIndepSet.ncard_le_card_connectedComponent_induce`, `PaperLib.SimpleGraph.IsIndepSet.ncard_add_one_le_card_connectedComponent_induce`, `PaperLib.SimpleGraph.IsIndepSet.not_isOneTough_of_compl`, `PaperLib.SimpleGraph.IsIndepSet.not_isOneTough_of_compl_ssubset`, `PaperLib.SimpleGraph.IsOneTough.connected_of_three_le_natCard`, `PaperLib.SimpleGraph.not_isOneTough_bot_of_three_le_natCard`, `PaperLib.SimpleGraph.IsOneTough.two_le_ncard_neighborSet`, `PaperLib.SimpleGraph.IsOneTough.two_le_degree`: component-count lower bounds from anti-complete independent subsets, connectivity, and the minimum-degree-`2` bound for 1-tough graphs on at least three vertices.
- `PaperLib.SimpleGraph.not_isOneTough_k23Graph`, `PaperLib.SimpleGraph.isOneTough_chvatalFiveGraph`, `PaperLib.SimpleGraph.isOneTough_pathGraph_iff`, `PaperLib.SimpleGraph.not_isOneTough_pathGraph_three`: concrete `[Nontrivial]` witnesses and the complete 1-toughness classification of path graphs.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for 1-tough simple graphs and Chvatal's necessary vertex-cut component bound for Hamiltonicity. (27 declarations; Chvátal 1973; Tutte 1947)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Chvátal 1973](https://doi.org/10.1016/0012-365x(73)90138-6), *Tough graphs and Hamiltonian circuits*; [Tutte 1947](https://doi.org/10.1112/jlms/s1-22.2.107), *The Factorization of Linear Graphs*


### Graph Toughness, Cyclic Arcs, Connectivity, and Independence Bounds

`PaperLib.Combinatorics.SimpleGraph.Toughness.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/Toughness/Basic.lean) · 51 public theorems · 7 definitions · 705 lines

Flags: 2 formalization caveats · states conjecture(s)

This module develops Chvátal's graph toughness predicate `SimpleGraph.IsTough` and numerical toughness `SimpleGraph.toughness` on finite `SimpleGraph` carriers under standard Lean axioms, states `SimpleGraph.ChvatalToughnessConjecture`, builds reusable modular cycle-arc and cyclic successor APIs (`SimpleGraph.Walk.IsCycle.arc`, `SimpleGraph.Walk.cycleSucc`), proves necessity of `1`-toughness for Hamiltonian graphs, and establishes Chvátal's sharp vertex-connectivity lower bound `⌈2 * t⌉₊ ≤ G.vertexConnectivity` together with the independent-set order bound `(t + 1) * |I| ≤ |V|`.

**Main declarations**

- `SimpleGraph.IsTough`, `SimpleGraph.toughness`: the `t`-toughness predicate and `EReal`-valued toughness supremum on finite simple graphs, with monotonicity, complete-graph and connectedness characterizations, cut-ratio attainment, and isomorphism invariance.
- `SimpleGraph.ChvatalToughnessConjecture`: Chvátal's conjecture (1973) asserting a universal toughness threshold implying Hamiltonicity on at least three vertices.
- `SimpleGraph.Walk.IsCycle.arc`, `SimpleGraph.Walk.cycleSucc`: modular forward arcs along a cycle and the cyclic successor permutation on `V`.
- `SimpleGraph.Walk.IsHamiltonianCycle.isTough_one`, `SimpleGraph.IsHamiltonian.isTough_one`: necessity of `1`-toughness for Hamiltonian graphs.
- `SimpleGraph.IsTough.isVertexConnected_ceil_two_mul`, `SimpleGraph.IsTough.ceil_two_mul_le_vertexConnectivity`, `SimpleGraph.IsTough.isVertexConnected_two_mul`, `SimpleGraph.IsTough.mul_ncard_le_natCard_of_isIndepSet`, `SimpleGraph.IsTough.mul_card_le_card_of_isIndepSet`, `SimpleGraph.IsTough.mul_indepNum_le_natCard`: sharp vertex-connectivity and independent-set cardinality bounds for `t`-tough graphs.

**Literature-linked results**

- *conjecture, exact match* — Formalizes Chvatal's toughness conjecture asserting the existence of a finite toughness threshold t0 such that every t0-tough finite graph on at least three vertices is Hamiltonian. (1 declaration; Chvátal 1973; Bauer, Broersma & Veldman 2000)
- *theorem, close match* — Proves necessity of 1-toughness for Hamiltonian graphs together with Chvatal's vertex-connectivity lower bound and independent-set cardinality bound for t-tough graphs. (51 declarations; Chvátal 1973; Bauer, Broersma & Schmeichel 2006)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Chvátal 1973](https://doi.org/10.1016/0012-365x(73)90138-6), *Tough graphs and Hamiltonian circuits*; [Bauer, Broersma & Schmeichel 2006](https://doi.org/10.1007/s00373-006-0649-0), *Toughness in Graphs – A Survey*; [Bauer, Broersma & Veldman 2000](https://doi.org/10.1016/s0166-218x(99)00141-9), *Not every 2-tough graph is Hamiltonian*


### Longest-Cycle Successors, the Chvátal–Erdős Theorem, and Toughness Witnesses

`PaperLib.Combinatorics.SimpleGraph.Toughness.ChvatalErdos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/Toughness/ChvatalErdos.lean) · 38 public theorems · 4 definitions · 920 lines

This module develops the longest-cycle attachment successor infrastructure on `SimpleGraph.Walk`, proves the Chvátal–Erdős Hamiltonicity theorem (1972) in both numerical (`α(G) ≤ κ(G)`) and `IndepSetFree` forms under standard Lean axioms, and evaluates exact toughness and connectivity on canonical separating witnesses (`cycleGraph`, unbalanced complete bipartite graphs `K_{m, m + 1}`, `pathGraph 3`, and Chvátal's seven-vertex `1`-tough non-Hamiltonian graph).

**Main declarations**

- `SimpleGraph.exists_isCycle_forall_isCycle_length_le`, `SimpleGraph.Walk.cycleAttachSet`, `SimpleGraph.Walk.componentVerts`, `SimpleGraph.Walk.IsCycle.cycleSucc_notMem_cycleAttachSet`, `SimpleGraph.Walk.IsCycle.isIndepSet_image_cycleSucc_cycleAttachSet`, `SimpleGraph.Walk.IsCycle.isIndepSet_insert_image_cycleSucc_cycleAttachSet`, `SimpleGraph.Walk.not_reachable_induce_compl_cycleAttachSet_componentVerts`: longest-cycle attachment successor independence and separation.
- `SimpleGraph.isHamiltonian_of_indepNum_le_vertexConnectivity`, `SimpleGraph.isHamiltonian_of_isVertexConnected_of_indepSetFree`: the Chvátal–Erdős theorem (1972).
- `SimpleGraph.isTough_one_cycleGraph`, `SimpleGraph.toughness_cycleGraph`, `SimpleGraph.isVertexConnected_completeBipartiteGraph_succ`, `SimpleGraph.isTough_div_completeBipartiteGraph_succ`, `SimpleGraph.toughness_completeBipartiteGraph_succ`, `SimpleGraph.not_isTough_one_completeBipartiteGraph_succ`, `SimpleGraph.not_isHamiltonian_completeBipartiteGraph_succ`, `SimpleGraph.isTough_half_pathGraph_three`, `SimpleGraph.toughness_pathGraph_three`, `SimpleGraph.not_isVertexConnected_two_pathGraph_three`, `SimpleGraph.chvatalSevenGraph`, `SimpleGraph.isTough_one_chvatalSevenGraph`, `SimpleGraph.toughness_chvatalSevenGraph`, `SimpleGraph.not_isHamiltonian_chvatalSevenGraph`: exact toughness evaluations and separating witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves the Chvatal-Erdos theorem that graphs whose vertex connectivity is at least their independence number are Hamiltonian, and shows Chvatal's seven-vertex graph is (3/2)-tough and non-Hamiltonian. (38 declarations; Chvátal & Erdös 1972; Chvátal 1973)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Chvátal & Erdös 1972](https://doi.org/10.1016/0012-365x(72)90079-9), *A note on Hamiltonian circuits*; [Chvátal 1973](https://doi.org/10.1016/0012-365x(73)90138-6), *Tough graphs and Hamiltonian circuits*


### Longest-Cycle Prefix Splicing and Toughness Cutset Bounds

`PaperLib.Combinatorics.SimpleGraph.Toughness.CyclePrefixCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/Toughness/CyclePrefixCut.lean) · 11 public theorems · 1 definitions · 1,314 lines

This module develops longest-cycle external-path gap and prefix cross-edge/cross-path splicing lemmas on `SimpleGraph.Walk.IsCycle`, the extremal minimum-component-order longest cycle predicate `SimpleGraph.IsMinCompLongestCycle`, a cyclic run-exit lemma on cycle subsets, and two toughness cutset lower bounds for prefix families and two-step subfamilies of attachment vertices, all proved under standard Lean axioms.

**Main declarations**

- `SimpleGraph.Walk.IsCycle.length_ge_of_extPath`, `SimpleGraph.Walk.IsCycle.splice_crossEdge`, `SimpleGraph.Walk.IsCycle.add_ge_of_adj_prefix`, `SimpleGraph.Walk.IsCycle.splice_crossPath`, `SimpleGraph.Walk.IsCycle.exists_next_notMem_of_ssubset`: external-path gap, cross-edge and cross-path splicing, and cyclic run-exit lemmas on cycles.
- `SimpleGraph.IsMinCompLongestCycle`, `SimpleGraph.isMinCompLongestCycle_def`, `SimpleGraph.isMinCompLongestCycle_iff`, `SimpleGraph.exists_isMinCompLongestCycle`: extremal longest cycles minimizing the order of a component of `G - V(c)`.
- `SimpleGraph.card_ge_of_isTough_of_pairwise_no_adj`, `SimpleGraph.card_ge_of_isTough_of_prefixFamily`, `SimpleGraph.card_ge_of_isTough_of_twoStepSubfamily`: toughness cutset lower bounds for pairwise non-adjacent families, attachment prefix families, and two-step attachment subfamilies.

**Literature-linked results**

- *theorem, close match* — Establishes disconnecting and component-multiplicity bounds for cycle-prefix cuts relative to maximum cycle length in tough graphs. (11 declarations; Bauer, Broersma, van den Heuvel & Veldman 1995; Chvátal 1973)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bauer, Broersma, van den Heuvel & Veldman 1995](https://doi.org/10.1016/0012-365x(93)e0204-h), *Long cycles in graphs with prescribed toughness and minimum degree*; [Bauer, Broersma & Schmeichel 2006](https://doi.org/10.1007/s00373-006-0649-0), *Toughness in Graphs – A Survey*; [Chvátal 1973](https://doi.org/10.1016/0012-365x(73)90138-6), *Tough graphs and Hamiltonian circuits*


### Minimum-Component Attachment Analysis for Tough Graphs

`PaperLib.Combinatorics.SimpleGraph.Toughness.MinCompAttachment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/Toughness/MinCompAttachment.lean) · 2 public theorems · 0 definitions · 1,330 lines

This module proves the `1 ≤ t` regime of the Bauer–Broersma–van den Heuvel–Veldman minimum-degree Hamiltonicity theorem unconditionally under standard Lean axioms. Given a non-Hamiltonian `t`-tough graph (`1 ≤ t`) on `n ≥ 3` vertices with `n < (t + 1) * (G.minDegree + 1)`, we choose a longest cycle `c` and a connected component `K` of `G - V(c)` of minimum cardinality, and analyze the block-cut structure of `G[V(K)]` together with the attachment set `X = c.cycleAttachSet (V(K))`:

1. **Unified prefix-family contradiction** (`SimpleGraph.false_of_isMinCompLongestCycle_of_goodPartition`): any decomposition of a subset of `X` into shared attachments `X_sh` and pairwise disjoint nonempty attachment blocks `A i` satisfying the external-path lower bound `δ + 1 - q' ≤ Q.length + 1` (where `q' = |X_sh| + |ι| ∈ [2t, δ - 1]`) contradicts `n < (t + 1) * (δ + 1)` via `SimpleGraph.card_ge_of_isTough_of_prefixFamily`.
2. **Cut-vertex-free minimum components**: when `|V(K)| = 2`, every attachment joins both vertices of `K`; when `|V(K)| ≥ 3` and `G[V(K)]` is `2`-vertex-connected, Dirac's exceptional-vertex `(u, v)`-path theorem (`SimpleGraph.IsVertexConnected.exists_isPath_length_ge_of_exceptional`) yields the required external paths across private attachments.
3. **End-block decomposition**: when `G[V(K)]` has a cut-vertex, an end-block `B` of `G[V(K)]` either has size `2` (contradicting `SimpleGraph.card_ge_of_isTough_of_twoStepSubfamily`) or has size `≥ 3` (where `G[B]` is `2`-vertex-connected and the partition of `X` into multi-neighbor, private, and exterior attachments again feeds the unified prefix-family contradiction).

**Main declarations**

- `SimpleGraph.false_of_isMinCompLongestCycle_of_goodPartition`: unified prefix-family contradiction from a shared attachment set and pairwise disjoint attachment blocks.
- `SimpleGraph.isHamiltonian_of_one_le_isTough_of_div_sub_one_lt_minDegree`: every `t`-tough graph (`1 ≤ t`) on `3 ≤ Fintype.card V` vertices with `(Fintype.card V : ℝ) / (t + 1) - 1 < (G.minDegree : ℝ)` is Hamiltonian.

**Literature-linked results**

- *theorem, close match* — Proves attachment-cardinality and minimum-degree inequalities for minimum-order components outside a maximum cycle. (2 declarations; Bauer, Broersma, van den Heuvel & Veldman 1995; Bauer, Broersma & Schmeichel 2006)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bauer, Broersma, van den Heuvel & Veldman 1995](https://doi.org/10.1016/0012-365x(93)e0204-h), *Long cycles in graphs with prescribed toughness and minimum degree*; [Bauer, Broersma & Schmeichel 2006](https://doi.org/10.1007/s00373-006-0649-0), *Toughness in Graphs – A Survey*


### Minimum-Degree Hamiltonicity Criteria for Tough Graphs

`PaperLib.Combinatorics.SimpleGraph.Toughness.MinDegreeHamiltonian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/Toughness/MinDegreeHamiltonian.lean) · 13 public theorems · 0 definitions · 448 lines

This module develops the interaction between graph toughness `SimpleGraph.IsTough` and minimum degree `SimpleGraph.minDegree` in sufficient conditions for Hamiltonicity:

1. **Structural properties and base cases**: any `t`-tough graph (`t > 0`) satisfying `|V| / (t + 1) - 1 < G.minDegree` is automatically `1`-tough (and `2`-vertex-connected when `3 ≤ |V|`); the Hamiltonicity conclusion holds directly when `0 < t ≤ 1` and `|V|` is even (via Dirac's theorem), as well as for all `t > 0` when `3 ≤ |V| ≤ 4`.
2. **Hypothesis-sharpness counterexamples**: `K_{m, m + 1}` (`m ≥ 1`) attains exact equality `|V| / (t + 1) - 1 = G.minDegree` at `t = m / (m + 1) > 0` without being Hamiltonian (and for `m ≥ 2` violates Hamiltonicity at `t = 1` when `IsTough 1` is omitted), `chvatalSevenGraph` shows integer degree sharpness at `t = 1`, and `K₂` (`⊤` on `Fin 2`) shows sharpness of `3 ≤ |V|` for all `t > 0`.
3. **Bauer–Broersma–van den Heuvel–Veldman theorem (1995)** and its contrapositive minimum-degree and vertex-count bounds, proved via longest-cycle minimum-component analysis, block-cut end-block decomposition, Dirac's `(u, v)`-path theorem with exceptional vertices, and toughness prefix-cutset lower bounds.

**Main declarations**

- `SimpleGraph.isTough_one_of_isTough_of_div_sub_one_lt_minDegree`, `SimpleGraph.isVertexConnected_two_of_isTough_of_div_sub_one_lt_minDegree`: automatic `1`-toughness and `2`-connectivity under `|V| / (t + 1) - 1 < G.minDegree`.
- `SimpleGraph.isHamiltonian_of_div_sub_one_lt_minDegree_of_le_one_of_even`, `SimpleGraph.isHamiltonian_of_isTough_of_div_sub_one_lt_minDegree_of_card_le_four`: even-order (`0 < t ≤ 1`) and small-order (`3 ≤ |V| ≤ 4`) base cases.
- `SimpleGraph.minDegree_completeBipartiteGraph_succ`, `SimpleGraph.div_sub_one_eq_minDegree_completeBipartiteGraph_succ`, `SimpleGraph.div_two_sub_one_lt_minDegree_completeBipartiteGraph_succ`, `SimpleGraph.minDegree_chvatalSevenGraph`, `SimpleGraph.not_isHamiltonian_top_fin_two`: sharpness witnesses across all hypotheses.
- `SimpleGraph.isHamiltonian_of_isTough_of_div_sub_one_lt_minDegree`: the Bauer–Broersma–van den Heuvel–Veldman minimum-degree Hamiltonicity theorem (1995).
- `SimpleGraph.minDegree_le_div_sub_one_of_isTough_of_not_isHamiltonian`, `SimpleGraph.mul_minDegree_add_one_le_card_of_isTough_of_not_isHamiltonian`, `SimpleGraph.isHamiltonian_of_isTough_nat_of_card_lt_mul_minDegree_add_one`: contrapositive degree/order bounds and natural-number toughness specialization.

**Literature-linked results**

- *theorem, exact match* — Proves the Bauer-Broersma-van den Heuvel-Veldman minimum-degree theorem for Hamiltonicity of t-tough graphs when deg(v) > n / (t + 1) - 1. (13 declarations; Bauer, Broersma, van den Heuvel & Veldman 1995; Bauer, Broersma & Schmeichel 2006; Chvátal 1973)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bauer, Broersma, van den Heuvel & Veldman 1995](https://doi.org/10.1016/0012-365x(93)e0204-h), *Long cycles in graphs with prescribed toughness and minimum degree*; [Bauer, Broersma & Schmeichel 2006](https://doi.org/10.1007/s00373-006-0649-0), *Toughness in Graphs – A Survey*; [Chvátal 1973](https://doi.org/10.1016/0012-365x(73)90138-6), *Tough graphs and Hamiltonian circuits*


### Babai's $\sqrt{3n}$ Cycle-Length Lower Bound for Vertex-Transitive Graphs

`PaperLib.Combinatorics.SimpleGraph.TransitiveCycleBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TransitiveCycleBound.lean) · 6 public theorems · 0 definitions · 895 lines

This module proves Babai's (1979) cycle-length lower bound $\ell \ge \sqrt{3n}$ for finite connected vertex-transitive simple graphs on $n \ge 3$ vertices:

1. `SimpleGraph.card_mul_le_sq_card_of_forall_smul_inter`: transitive translate-intersection inequality $c \cdot |V| \le |S|^2$.
2. `SimpleGraph.two_le_card_inter_of_max_isCycle` and `SimpleGraph.three_le_card_inter_of_max_isCycle`: any two maximum-length cycles in a $2$-vertex-connected (resp. $3$-vertex-connected) finite graph share at least $2$ (resp. $3$) vertices.
3. `SimpleGraph.IsVertexTransitive.exists_isCycle_three_mul_card_le_sq_length`: every finite connected vertex-transitive simple graph on $n \ge 3$ vertices contains a simple cycle $C$ with $3n \le C.\mathrm{length}^2$.

**Public declarations** (extracted from source; the module docstring lists none)

`card_mul_le_sq_card_of_forall_smul_inter`, `two_le_card_inter_of_max_isCycle`, `three_le_card_inter_of_max_isCycle`, `IsVertexTransitive.exists_isCycle_three_mul_card_le_sq_length`, `completeGraph_fin_two_acyclic_boundary`, `completeGraph_fin_three_babai_tight`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Babai's sqrt(3n) cycle-length lower bound for finite connected vertex-transitive simple graphs. (6 declarations; Babai 1979; Sabidussi 1964; Watkins 1970)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Babai 1979](https://doi.org/10.1002/jgt.3190030314), *Long cycles in vertex-transitive graphs*; [Sabidussi 1964](https://doi.org/10.1007/bf01304186), *Vertex-transitive graphs*; [Watkins 1970](https://doi.org/10.1016/s0021-9800(70)80005-9), *Connectivity of transitive graphs*


### Transitive Orientations, Comparability Graphs, and Gallai's Forcing Relation

`PaperLib.Combinatorics.SimpleGraph.TransitiveOrientation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TransitiveOrientation.lean) · 93 public theorems · 16 definitions · 1,004 lines

This module develops transitive orientations of simple graphs, the comparability-graph equivalence with partial orders, Gallai's $P_3$-forcing relation on edges, and propagation of transitive edge orientations along edge classes on arbitrary (possibly infinite) vertex types:

1. **Transitive digraphs and transitive orientations (`Digraph.IsTransitive`, `Digraph.IsTransitiveOrientationOf`)**: transitivity of directed adjacency, preservation under arc reversal and induced subgraphs, automatic directed acyclicity of transitive oriented digraphs, edge agreement `Digraph.AgreesOnEdge` between orientations of a simple graph, and the fundamental $P_3$-forcing implication: in any transitive orientation of `G`, an induced path `a ~ b ~ c` with `¬ G.Adj a c` forces `D.Adj a b ↔ D.Adj c b`.
2. **Bundled transitive orientations and comparability graphs (`SimpleGraph.TransitiveOrientation`, `SimpleGraph.IsComparabilityGraph`, `Order.comparabilityGraph`)**: the bundled structure `G.TransitiveOrientation` with `equivSubtype`, `toAcyclicOrientation`, arc-reversal involution `reverse` and `reverseEquiv`, uniqueness on the edgeless graph `⊥`, strict distinction `ρ.reverse ≠ ρ` whenever `G ≠ ⊥`, and canonical equivalence with partial orders via `Order.comparabilityGraph` and `SimpleGraph.TransitiveOrientation.toPartialOrder`.
3. **Gallai's forcing relation and edge classes (`SimpleGraph.ForcingAdj`, `SimpleGraph.SameEdgeClass`, `SimpleGraph.EdgeClass`)**: the $P_3$-forcing relation `G.ForcingAdj e f` on `G.edgeSet`, its equivalence closure `G.SameEdgeClass`, quotient `G.EdgeClass`, agreement propagation along forcing paths, and the cardinality bound `Nat.card G.TransitiveOrientation ≤ 2` (and exact count `2` when `G ≠ ⊥` and a transitive orientation exists) whenever all edges lie in a single edge class.
4. **Witnesses**: positive and negative benchmark witnesses on `⊤ : SimpleGraph (Fin 3)`, `pathGraph 4`, and `cycleGraph 5`.

**Main declarations**

- `Digraph.IsTransitive`, `Digraph.isTransitive_def`, `Digraph.isTransitive_iff`, `Digraph.IsTransitive.isAcyclic_of_isOriented`, `Digraph.IsTransitiveOrientationOf`, `Digraph.isTransitiveOrientationOf_def`, `Digraph.isTransitiveOrientationOf_iff`, `Digraph.AgreesOnEdge`, `Digraph.IsTransitiveOrientationOf.adj_iff_of_p3`
- `SimpleGraph.TransitiveOrientation`, `SimpleGraph.TransitiveOrientation.equivSubtype`, `SimpleGraph.TransitiveOrientation.toAcyclicOrientation`, `SimpleGraph.TransitiveOrientation.reverse`, `SimpleGraph.TransitiveOrientation.reverseEquiv`, `SimpleGraph.TransitiveOrientation.reverse_ne_self_of_ne_bot`, `SimpleGraph.TransitiveOrientation.toPartialOrder`, `SimpleGraph.IsComparabilityGraph`, `Order.comparabilityGraph`, `Order.comparabilityGraphTransitiveOrientation`
- `SimpleGraph.ForcingAdj`, `SimpleGraph.SameEdgeClass`, `SimpleGraph.EdgeClass`, `Digraph.IsTransitiveOrientationOf.agreesOnEdge_iff_of_sameEdgeClass`, `SimpleGraph.TransitiveOrientation.eq_or_eq_reverse_of_forall_sameEdgeClass`, `SimpleGraph.card_transitiveOrientation_le_two_of_forall_sameEdgeClass`, `SimpleGraph.card_transitiveOrientation_eq_two_of_forall_sameEdgeClass`
- `SimpleGraph.isComparabilityGraph_pathGraph_four`, `SimpleGraph.card_transitiveOrientation_pathGraph_four`, `SimpleGraph.not_isComparabilityGraph_cycleGraph_five`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for transitive orientations, comparability graphs, partial-order equivalence, and Gallai's P3-forcing relation. (93 declarations; Gilmore & Hoffman 1964; Jung 1978)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Balakrishnan & Ranganathan 2000](https://doi.org/10.1007/978-1-4419-8505-7), *A Textbook of Graph Theory*; [Gilmore & Hoffman 1964](https://doi.org/10.4153/cjm-1964-055-5), *A Characterization of Comparability Graphs and of Interval Graphs*; [Jung 1978](https://doi.org/10.1016/0095-8956(78)90013-8), *On a class of posets and the corresponding comparability graphs*


### Tree Automorphisms, Partial Orientations, Fixed-Edge-Free and Coherent Subtrees

`PaperLib.Combinatorics.SimpleGraph.TreeAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TreeAction.lean) · 61 public theorems · 11 definitions · 895 lines

General graph-theoretic theory for automorphisms of trees, partial orientations and directed walks in acyclic graphs, maximal fixed-edge-free components around a fixed vertex, coherent and incoherent fixed-vertex decompositions relative to the canonical rootward orientation, and non-nesting of finite-order permutations, with concrete `[Nontrivial]` witnesses on `pathGraph 3`, `starGraph (0 : Fin 3)`, and `Equiv.Perm ℤ`.

**Main declarations**

- **Tree automorphisms**: `IsTree.isTree_induce_of_mem_uniquePath`, `IsTree.fix_endpoints_of_fix_edge`, `IsTree.uniquePath_map_iso`, `IsTree.walk_fixed_of_endpoints_fixed`, `IsTree.fixedSet_connected`, `IsTree.isTree_induce_fixedSet`, `IsTree.unique_fixed_vertex_of_no_fixed_edge`
- **Partial orientations**: `IsPartialOrientation`, `Walk.IsDirected`, `IsAcyclic.isPath_of_isDirected`, `IsAcyclic.exists_sink_of_totalOrientation`, `IsTree.exists_sink_of_totalOrientation`, `IsPartialOrientation.mem_support_of_isDirected`, `IsPartialOrientation.not_exists_isDirected_walk_of_mem_of_notMem`
- **Fixed-edge-free & coherent subtrees**: `fixedEdgeFreeComponent`, `IsTree.mem_fixedEdgeFreeComponent_iff_uniquePath`, `IsTree.isTree_induce_fixedEdgeFreeComponent`, `image_fixedEdgeFreeComponent`, `IsTree.unique_fixed_in_fixedEdgeFreeComponent`, `IsTree.no_fixed_edge_in_fixedEdgeFreeComponent`, `IsTree.boundary_of_fixedEdgeFreeComponent`, `IsTree.subset_fixedEdgeFreeComponent_of_no_fixed_edge`, `rootDir`, `IsCoherentFixedVertex`, `IsIncoherentFixedVertex`, `IsTotallyCoherent`, `maximalCoherentSet`, `IsProperlyIncoherent`, `isTotallyCoherent_of_no_fixed_edge`, `IsTree.isTotallyCoherent_iff_maximalCoherentSet_eq_univ`, `image_maximalCoherentSet`, `Connected.maximalCoherentSet_eq_empty_of_not_isCoherent`, `isProperlyIncoherent_iff_of_maximalCoherentSet_eq_empty`, `IsTree.isTree_induce_maximalCoherentSet`, `IsTree.subset_maximalCoherentSet_of_isSubtree`, `IsTree.boundary_of_maximalCoherentSet`
- **Permutations & witnesses**: `Equiv.Perm.image_eq_of_image_subset_of_pow_eq_one`, `Equiv.Perm.not_image_ssubset_of_pow_eq_one`, `pathGraphThreeReflect`, `pathGraphThreeReflect_unique_fixed`, `starGraphThreeSwap`, `starGraphThreeSwap_unique_fixed`, `pathGraphThree_maximalCoherentSet_univ`, `pathGraphThree_properlyIncoherent_partial`, `starGraphThree_not_properlyIncoherent`, `perm_int_non_nesting_and_zero_sharpness`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for tree automorphisms, partial orientations, fixed-edge-free components, and coherent fixed-vertex decompositions. (61 declarations; Stallings 1983; Sabidussi 1964)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Stallings 1983](https://doi.org/10.1007/bf02095993), *Topology of finite graphs*; [Sabidussi 1964](https://doi.org/10.1007/bf01304186), *Vertex-transitive graphs*


### Visual Boundary of Rooted Trees, Horospherical Index, and Uniform Boundary Measure

`PaperLib.Combinatorics.SimpleGraph.TreeBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TreeBoundary.lean) · 68 public theorems · 21 definitions · 1,316 lines

This module develops the topological, geometric, and measure-theoretic theory of the visual boundary of a rooted tree `(G, o)` on an arbitrary vertex set `V`:

1. **Geodesic rays (`SimpleGraph.IsTree.GeodesicRay`)**: infinite simple paths starting at `o`, with constructor `ofIsChild` from rooted child chains, exact vertex-length and parent-step identities, and ancestor characterization along a ray.
2. **Profinite boundary topology, compactness, Borel structure, and cylinder sectors (`SimpleGraph.IsTree.boundarySector`, `MeasureTheory.Measure.ext_of_boundarySector`, `MeasureTheory.VectorMeasure.ext_of_boundarySector`)**: the subspace topology induced from `ℕ → V` with discrete `V`, Hausdorffness, total disconnectedness, first countability, Tychonoff compactness and second countability when `G` is locally finite, clopen cylinder sectors, topological basis and `π`-system generation of the Borel `σ`-algebra, and extensionality of finite Borel measures and vector measures on boundary sectors.
3. **Confluent vertex and horospherical index (`SimpleGraph.IsTree.confluenceDepth`, `SimpleGraph.IsTree.confluenceVertex`, `SimpleGraph.IsTree.horIndex`)**: the deepest vertex common to the root geodesic of `x` and a ray `ξ`, the horospherical index `2 * confluenceDepth - vertexLength`, parent-jump identities, the unique increasing neighbor property, and local constancy, continuity, and measurability on the boundary.
4. **Homogeneous trees of degree `q + 1` (`SimpleGraph.IsTree.sphereFinset`, `SimpleGraph.IsTree.cantorHomeomorph`, `SimpleGraph.IsTree.not_countable_geodesicRay`, `SimpleGraph.IsTree.boundaryUniformMeasure`)**: exact child and sphere cardinalities, Cantor-product homeomorphism `GeodesicRay hG o ≃ₜ Fin (q + 1) × (ℕ → Fin q)`, uncountability for `2 ≤ q`, construction and uniqueness of the uniform boundary probability measure via `Measure.infinitePi`, and separability of complex `L^p` spaces for `1 ≤ p < ∞`.
5. **Concrete witnesses on `SimpleGraph.hasse ℤ`**: `2`-regularity, explicit bijection `GeodesicRay ≃ Bool` and cardinality `2`, exact horospherical indices `x` and `-x`, and sector mass `2⁻¹`.

**Main declarations**

- `SimpleGraph.IsTree.GeodesicRay`, `SimpleGraph.IsTree.GeodesicRay.ofIsChild`, `SimpleGraph.IsTree.GeodesicRay.isChild_succ`, `SimpleGraph.IsTree.GeodesicRay.vertexLength_apply`, `SimpleGraph.IsTree.GeodesicRay.treeParent_succ`, `SimpleGraph.IsTree.GeodesicRay.isAncestor_apply_iff`
- `SimpleGraph.IsTree.GeodesicRay.instTopologicalSpace`, `SimpleGraph.IsTree.GeodesicRay.instCompactSpace`, `SimpleGraph.IsTree.GeodesicRay.instSecondCountableTopology`, `SimpleGraph.IsTree.GeodesicRay.instMeasurableSpace`, `SimpleGraph.IsTree.GeodesicRay.instBorelSpace`, `SimpleGraph.IsTree.boundarySector`, `SimpleGraph.IsTree.isClopen_boundarySector`, `SimpleGraph.IsTree.boundarySector_eq_biUnion_children`, `SimpleGraph.IsTree.pairwiseDisjoint_boundarySector_children`, `SimpleGraph.IsTree.boundarySector_nonempty_of_hasNoTerminalVertices`, `SimpleGraph.IsTree.borel_eq_generateFrom_boundarySector`, `MeasureTheory.Measure.ext_of_boundarySector`, `MeasureTheory.VectorMeasure.ext_of_boundarySector`
- `SimpleGraph.IsTree.confluenceDepth`, `SimpleGraph.IsTree.confluenceVertex`, `SimpleGraph.IsTree.horIndex`, `SimpleGraph.IsTree.horIndex_eq_sub_dist`, `SimpleGraph.IsTree.horIndex_eq_vertexLength_iff`, `SimpleGraph.IsTree.horIndex_of_mem_boundarySector`, `SimpleGraph.IsTree.horIndex_treeParent_of_mem_boundarySector`, `SimpleGraph.IsTree.horIndex_eq_treeParent_sub_one_of_notMem_boundarySector`, `SimpleGraph.IsTree.existsUnique_adj_horIndex_add_one`, `SimpleGraph.IsTree.horIndex_adj_eq_sub_one_of_ne`, `SimpleGraph.IsTree.horIndex_eq_of_eq_on_le`, `SimpleGraph.IsTree.continuous_horIndex`, `SimpleGraph.IsTree.measurable_horIndex`
- `SimpleGraph.IsTree.sphereFinset`, `SimpleGraph.IsTree.card_childrenFinset_root`, `SimpleGraph.IsTree.card_childrenFinset_ne_root`, `SimpleGraph.IsTree.card_sphereFinset`, `SimpleGraph.IsTree.cantorHomeomorph`, `SimpleGraph.IsTree.nonempty_homeomorph_cantor`, `SimpleGraph.IsTree.not_countable_geodesicRay`, `SimpleGraph.IsTree.boundaryUniformMeasure`, `SimpleGraph.IsTree.instIsProbabilityMeasureBoundaryUniformMeasure`, `SimpleGraph.IsTree.boundaryUniformMeasure_boundarySector`, `SimpleGraph.IsTree.boundaryUniformMeasure_unique`, `SimpleGraph.IsTree.separableSpace_Lp_boundaryUniformMeasure`
- `SimpleGraph.isRegularOfDegree_hasse_int`, `SimpleGraph.hasseIntPosGeodesicRay`, `SimpleGraph.hasseIntNegGeodesicRay`, `SimpleGraph.hasseIntGeodesicRayEquivBool`, `SimpleGraph.natCard_geodesicRay_hasse_int`, `SimpleGraph.horIndex_hasseIntPosGeodesicRay`, `SimpleGraph.horIndex_hasseIntNegGeodesicRay`, `SimpleGraph.boundaryUniformMeasure_hasse_int_sector`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for visual boundary of rooted trees, geodesic rays, confluence depth, horospherical index, and uniform boundary measure. (68 declarations; Stallings 1983; Dovgoshey & Küçükaslan 2022)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Stallings 1983](https://doi.org/10.1007/bf02095993), *Topology of finite graphs*; [Dovgoshey & Küçükaslan 2022](https://doi.org/10.1007/s00026-022-00581-8), *Labeled Trees Generating Complete, Compact, and Discrete Ultrametric Spaces*


### Tree Centers, Eccentricity Profiles, and Dankelmann's Total Eccentricity Formula

`PaperLib.Combinatorics.SimpleGraph.TreeCenter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TreeCenter.lean) · 7 public theorems · 0 definitions · 395 lines

This module establishes the classical Jordan center dichotomy for finite trees and Dankelmann's exact transmission identities for total eccentricity:

1. **Jordan center dichotomy (`SimpleGraph.IsTree.exists_center_singleton_or_adj_pair`)**: the center `T.center` of every finite tree `T` consists either of a single vertex `{p}` or of two adjacent vertices `{p, q}` with `T.Adj p q`.
2. **Eccentricity profile from the center**: `SimpleGraph.IsTree.toNat_eccent_eq_toNat_radius_add_sInf`, `SimpleGraph.IsTree.toNat_eccent_eq_of_center_eq_singleton`, and `SimpleGraph.IsTree.toNat_eccent_eq_of_center_eq_pair` express `(T.eccent v).toNat` as `(T.radius).toNat` plus the shortest distance from `v` to `T.center`.
3. **Dankelmann's transmission formulas**: `SimpleGraph.IsTree.totalEccentricity_eq_transmission_center` and `SimpleGraph.IsTree.two_mul_totalEccentricity_eq_transmission_center` express `T.totalEccentricity` in terms of `T.radius` and the transmissions of the center vertex or vertices.

**Main declarations**

- `SimpleGraph.IsTree.dist_le_one_of_mem_center`
- `SimpleGraph.IsTree.exists_center_singleton_or_adj_pair`
- `SimpleGraph.IsTree.toNat_eccent_eq_toNat_radius_add_sInf`
- `SimpleGraph.IsTree.toNat_eccent_eq_of_center_eq_singleton`
- `SimpleGraph.IsTree.toNat_eccent_eq_of_center_eq_pair`
- `SimpleGraph.IsTree.totalEccentricity_eq_transmission_center`
- `SimpleGraph.IsTree.two_mul_totalEccentricity_eq_transmission_center`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Jordan center dichotomy for finite trees, eccentricity profiles, and transmission identities for total eccentricity. (7 declarations; Dobrynin, Entringer & Gutman 2001; Morgan, Mukwembi & Swart 2011; Das, Jeon & Trinajstić 2014)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Dobrynin, Entringer & Gutman 2001](https://doi.org/10.1023/a:1010767517079), *Wiener Index of Trees: Theory and Applications*; [Morgan, Mukwembi & Swart 2011](https://doi.org/10.1016/j.dam.2011.09.010), *A lower bound on the eccentric connectivity index of a graph*; [Das, Jeon & Trinajstić 2014](https://doi.org/10.1016/j.dam.2014.02.022), *Comparison between the Wiener index and the Zagreb indices and the eccentric connectivity index for trees*


### Jordan's Tree Center Theorem and Diameter–Radius–Layer Structure

`PaperLib.Combinatorics.SimpleGraph.TreeCenterLayer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TreeCenterLayer.lean) · 39 public theorems · 0 definitions · 890 lines

This module develops Jordan's classical center theorem and the exact diameter–radius–eccentricity and layer structure of finite trees (`SimpleGraph.IsTree`) on `Mathlib`'s `SimpleGraph.center`, `SimpleGraph.radius`, `SimpleGraph.eccent`, and `SimpleGraph.diam`:

1. **Bridge-branch distance characterizations**: for any edge `T.Adj c₁ c₂` in an arbitrary tree `T`, `T.bridgeReachSet c₁ c₂` and `T.bridgeReachSet c₂ c₁` partition `V` and satisfy `v ∈ T.bridgeReachSet c₁ c₂ → T.dist v c₂ = T.dist v c₁ + 1` and `T.dist v c₁ < T.dist v c₂ ↔ v ∈ T.bridgeReachSet c₁ c₂`.
2. **Pendant endpoints of diametral paths**: in any finite tree of positive diameter, both endpoints of every diametral pair `T.dist a b = T.diam` are pendant vertices (`T.IsPendant`).
3. **Even diameter (`T.diam = 2 * k`)**: `T.radius = k`, `T.center` is a unique singleton `{c}`, every vertex `v` satisfies `T.eccent v = ↑(k + T.dist c v)` and `T.dist c v ≤ k`, when `0 < k` there exist two distinct pendant vertices at distance `k` from `c`, and every distance layer `1 ≤ i ≤ k` around `c` contains at least `2` vertices.
4. **Odd diameter (`T.diam = 2 * k + 1`)**: `T.radius = ↑(k + 1)`, `T.center` consists of two adjacent vertices `{c₁, c₂}`, every vertex `v` satisfies `T.eccent v = ↑(k + 1 + min (T.dist v c₁) (T.dist v c₂))` and `min (T.dist v c₁) (T.dist v c₂) ≤ k`, each bridge branch `T.bridgeReachSet c₁ c₂` contains a pendant vertex at distance `k` from `c₁`, and every layer `i ≤ k` around `{c₁, c₂}` contains at least `2` vertices.
5. **Unified Jordan Tree Center Theorem and concrete witnesses**: every finite tree has either a singleton center (`T.center = {c}`, iff `Even T.diam`) or an adjacent pair center (`T.center = {c₁, c₂}` with `T.Adj c₁ c₂`, iff `Odd T.diam`), satisfying `T.diam = 2 * T.radius.toNat ∨ T.diam + 1 = 2 * T.radius.toNat`, verified positively on `pathGraph 1`, `pathGraph 3`, and `pathGraph 4`, and sharpened negatively on `pathGraph 1` (positivity of `T.diam` for pendant endpoints) and `cycleGraph 4` (acyclicity in Jordan's theorem).

**Main declarations**

- `SimpleGraph.IsTree.dist_right_eq_dist_left_add_one_of_mem_bridgeReachSet`, `SimpleGraph.IsTree.dist_lt_iff_mem_bridgeReachSet`, `SimpleGraph.IsTree.disjoint_bridgeReachSet_of_adj`, `SimpleGraph.IsTree.bridgeReachSet_union_swap`
- `SimpleGraph.IsTree.isPendant_of_dist_eq_diam_left`, `SimpleGraph.IsTree.isPendant_of_dist_eq_diam_right`, `SimpleGraph.IsTree.exists_pair_ne_isPendant`
- `SimpleGraph.IsTree.radius_eq_of_diam_eq_two_mul`, `SimpleGraph.IsTree.toNat_radius_eq_of_diam_eq_two_mul`, `SimpleGraph.IsTree.existsUnique_mem_center_of_diam_eq_two_mul`, `SimpleGraph.IsTree.center_eq_singleton_of_diam_eq_two_mul`, `SimpleGraph.IsTree.eccent_eq_add_dist_of_mem_center_of_diam_eq_two_mul`, `SimpleGraph.IsTree.toNat_eccent_eq_add_dist_of_mem_center_of_diam_eq_two_mul`, `SimpleGraph.IsTree.dist_le_of_mem_center_of_diam_eq_two_mul`, `SimpleGraph.IsTree.exists_pair_ne_isPendant_dist_eq_of_diam_eq_two_mul`, `SimpleGraph.IsTree.two_le_ncard_dist_eq_of_diam_eq_two_mul`, `SimpleGraph.IsTree.two_le_card_filter_dist_eq_of_diam_eq_two_mul`
- `SimpleGraph.IsTree.radius_eq_of_diam_eq_two_mul_add_one`, `SimpleGraph.IsTree.toNat_radius_eq_of_diam_eq_two_mul_add_one`, `SimpleGraph.IsTree.exists_adj_center_eq_pair_of_diam_eq_two_mul_add_one`, `SimpleGraph.IsTree.adj_of_mem_center_ne_of_diam_eq_two_mul_add_one`, `SimpleGraph.IsTree.center_eq_pair_of_mem_center_ne_of_diam_eq_two_mul_add_one`, `SimpleGraph.IsTree.eccent_eq_add_min_dist_of_diam_eq_two_mul_add_one`, `SimpleGraph.IsTree.toNat_eccent_eq_add_min_dist_of_diam_eq_two_mul_add_one`, `SimpleGraph.IsTree.min_dist_le_of_diam_eq_two_mul_add_one`, `SimpleGraph.IsTree.exists_isPendant_mem_bridgeReachSet_dist_eq_of_diam_eq_two_mul_add_one`, `SimpleGraph.IsTree.two_le_ncard_min_dist_eq_of_diam_eq_two_mul_add_one`, `SimpleGraph.IsTree.two_le_card_filter_min_dist_eq_of_diam_eq_two_mul_add_one`
- `SimpleGraph.IsTree.center_eq_singleton_or_pair_adj`, `SimpleGraph.IsTree.ncard_center_eq_one_iff_even_diam`, `SimpleGraph.IsTree.ncard_center_eq_two_iff_odd_diam`, `SimpleGraph.IsTree.diam_eq_two_mul_toNat_radius_or_sub_one`
- `SimpleGraph.pathGraph_one_diam_radius_center`, `SimpleGraph.pathGraph_three_diam_radius_center`, `SimpleGraph.pathGraph_three_pendant_and_layer_witness`, `SimpleGraph.pathGraph_four_diam_radius_center`, `SimpleGraph.pathGraph_four_bridge_and_pendant_witness`, `SimpleGraph.not_isPendant_pathGraph_one_zero`, `SimpleGraph.center_cycleGraph_four_ncard`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Jordan's tree center theorem and diameter-radius-eccentricity layer decompositions of finite trees. (39 declarations; Dobrynin, Entringer & Gutman 2001; Kelly 1957)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Dobrynin, Entringer & Gutman 2001](https://doi.org/10.1023/a:1010767517079), *Wiener Index of Trees: Theory and Applications*; [Kelly 1957](https://doi.org/10.2140/pjm.1957.7.961), *A congruence theorem for trees*


### Nearest Weight Centers, Centroid Ancestors, Branches, and Distance Decomposition

`PaperLib.Combinatorics.SimpleGraph.TreeCentroid.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TreeCentroid/Basic.lean) · 55 public theorems · 10 definitions · 1,051 lines

This module builds the canonical centroid-rooted structure and distance decomposition on finite trees `hT : T.IsTree`, extending `PaperLib.Combinatorics.SimpleGraph.TreeCentroid.Defs`:

1. **Canonical nearest weight center (`PaperLib.SimpleGraph.IsTree.nearestWeightCenter`)**: proves that every vertex `u` of a finite tree admits a unique weight center realizing `centroidDist T u`, and provides `_mem`, `dist_nearestWeightCenter_eq_centroidDist`, `_eq_iff`, `_eq_self_of_mem`, `dist_lt_of_nearestWeightCenter_ne`, and bridge-reachability / singleton identification lemmas.
2. **Centroid ancestors (`PaperLib.SimpleGraph.IsTree.IsCentroidAncestor`)**: defines `IsTree.IsCentroidAncestor hT t u` as `t ∈ (hT.uniquePath (IsTree.nearestWeightCenter hT u) u).support`, proves reflexivity, root property, transitivity, antisymmetry, and the metric characterization `IsTree.IsCentroidAncestor hT t u ↔ IsTree.nearestWeightCenter hT t = IsTree.nearestWeightCenter hT u ∧ centroidDist T t + T.dist t u = centroidDist T u`.
3. **Common ancestor level, weight-center-edge crossing, and branches**: defines `PaperLib.SimpleGraph.IsTree.commonAncestorLevel`, `PaperLib.SimpleGraph.IsTree.crossesWeightCenterEdge`, `PaperLib.SimpleGraph.IsTree.IsBranchRoot`, `PaperLib.SimpleGraph.IsTree.branchSet`, `PaperLib.SimpleGraph.IsTree.InSameBranch`, `PaperLib.SimpleGraph.IsTree.InDifferentBranches`, `PaperLib.SimpleGraph.IsTree.InOppositeBranches`, and `PaperLib.SimpleGraph.IsTree.InOppositeSides`.
4. **Exact branch characterizations and distance decomposition**: establishes `PaperLib.SimpleGraph.IsTree.commonAncestorLevel_eq_zero_iff_not_inSameBranch`, `PaperLib.SimpleGraph.IsTree.commonAncestorLevel_eq_zero_iff_of_not_mem_weightCenterSet`, `PaperLib.SimpleGraph.IsTree.crossesWeightCenterEdge_eq_one_iff_inOppositeSides`, `PaperLib.SimpleGraph.IsTree.crossesWeightCenterEdge_eq_one_iff_of_not_mem_weightCenterSet`, and the exact tree distance decomposition identity `T.dist u v + 2 * IsTree.commonAncestorLevel hT u v = centroidDist T u + centroidDist T v + IsTree.crossesWeightCenterEdge hT u v` (together with its integer subtraction form).
5. **Concrete witnesses**: verifies the 1-center decomposition on `pathGraph 3`, the 2-center opposite-branch decomposition on `pathGraph 4`, and the non-tree counterexample `cycleGraph 3` whose weight-center set is all of `Set.univ` (cardinality `3 > 2`).

**Main declarations**

- `PaperLib.SimpleGraph.IsTree.existsUnique_mem_weightCenterSet_dist_eq_centroidDist`, `PaperLib.SimpleGraph.IsTree.nearestWeightCenter`, `PaperLib.SimpleGraph.IsTree.nearestWeightCenter_mem`, `PaperLib.SimpleGraph.IsTree.dist_nearestWeightCenter_eq_centroidDist`, `PaperLib.SimpleGraph.IsTree.nearestWeightCenter_eq_iff`, `PaperLib.SimpleGraph.IsTree.nearestWeightCenter_eq_self_of_mem`, `PaperLib.SimpleGraph.IsTree.dist_lt_of_nearestWeightCenter_ne`, `PaperLib.SimpleGraph.IsTree.nearestWeightCenter_eq_of_mem_bridgeReachSet`, `PaperLib.SimpleGraph.IsTree.mem_bridgeReachSet_of_nearestWeightCenter_eq`, `PaperLib.SimpleGraph.IsTree.nearestWeightCenter_eq_of_weightCenterSet_eq_singleton`, `PaperLib.SimpleGraph.IsTree.nearestWeightCenter_eq_of_mem_bridgeReachSet_adj`
- `PaperLib.SimpleGraph.IsTree.IsCentroidAncestor`, `PaperLib.SimpleGraph.IsTree.isCentroidAncestor_def`, `PaperLib.SimpleGraph.IsTree.isCentroidAncestor_iff`, `PaperLib.SimpleGraph.IsTree.isCentroidAncestor_refl`, `PaperLib.SimpleGraph.IsTree.isCentroidAncestor_nearestWeightCenter`, `PaperLib.SimpleGraph.IsTree.IsCentroidAncestor.nearestWeightCenter_eq`, `PaperLib.SimpleGraph.IsTree.isCentroidAncestor_trans`, `PaperLib.SimpleGraph.IsTree.isCentroidAncestor_antisymm`, `PaperLib.SimpleGraph.IsTree.centroidDist_add_dist_eq_of_isCentroidAncestor`, `PaperLib.SimpleGraph.IsTree.isCentroidAncestor_iff_nearestWeightCenter_eq_and_dist_add`, `PaperLib.SimpleGraph.IsTree.isCentroidAncestor_iff_centroidDist_add`, `PaperLib.SimpleGraph.IsTree.commonAncestorLevel`, `PaperLib.SimpleGraph.IsTree.commonAncestorLevel_def`, `PaperLib.SimpleGraph.IsTree.commonAncestorLevel_comm`, `PaperLib.SimpleGraph.IsTree.commonAncestorLevel_self`, `PaperLib.SimpleGraph.IsTree.commonAncestorLevel_le_left`, `PaperLib.SimpleGraph.IsTree.commonAncestorLevel_le_right`, `PaperLib.SimpleGraph.IsTree.commonAncestorLevel_eq_zero_of_nearest_ne`, `PaperLib.SimpleGraph.IsTree.crossesWeightCenterEdge`, `PaperLib.SimpleGraph.IsTree.crossesWeightCenterEdge_def`, `PaperLib.SimpleGraph.IsTree.crossesWeightCenterEdge_comm`, `PaperLib.SimpleGraph.IsTree.crossesWeightCenterEdge_le_one`, `PaperLib.SimpleGraph.IsTree.crossesWeightCenterEdge_eq_zero_of_ncard_eq_one`
- `PaperLib.SimpleGraph.IsTree.IsBranchRoot`, `PaperLib.SimpleGraph.IsTree.isBranchRoot_def`, `PaperLib.SimpleGraph.IsTree.branchSet`, `PaperLib.SimpleGraph.IsTree.branchSet_def`, `PaperLib.SimpleGraph.IsTree.InSameBranch`, `PaperLib.SimpleGraph.IsTree.inSameBranch_def`, `PaperLib.SimpleGraph.IsTree.InDifferentBranches`, `PaperLib.SimpleGraph.IsTree.inDifferentBranches_def`, `PaperLib.SimpleGraph.IsTree.InOppositeBranches`, `PaperLib.SimpleGraph.IsTree.inOppositeBranches_def`, `PaperLib.SimpleGraph.IsTree.InOppositeSides`, `PaperLib.SimpleGraph.IsTree.inOppositeSides_def`, `PaperLib.SimpleGraph.IsTree.commonAncestorLevel_eq_zero_iff_not_inSameBranch`, `PaperLib.SimpleGraph.IsTree.commonAncestorLevel_eq_zero_iff_of_not_mem_weightCenterSet`, `PaperLib.SimpleGraph.IsTree.crossesWeightCenterEdge_eq_one_iff_inOppositeSides`, `PaperLib.SimpleGraph.IsTree.crossesWeightCenterEdge_eq_one_iff_of_not_mem_weightCenterSet`, `PaperLib.SimpleGraph.IsTree.dist_add_two_mul_commonAncestorLevel`, `PaperLib.SimpleGraph.IsTree.int_cast_dist_eq_centroidDist_add_sub`
- `PaperLib.SimpleGraph.pathGraph_three_weightCenterSet`, `PaperLib.SimpleGraph.pathGraph_four_weightCenterSet`, `PaperLib.SimpleGraph.cycleGraph_three_not_isTree`, `PaperLib.SimpleGraph.cycleGraph_three_weightCenterSet`, `PaperLib.SimpleGraph.cycleGraph_three_ncard_weightCenterSet`

**Literature-linked results**

- *theorem, close match* — Proves metric ancestor characterizations, branch disjointness, and the exact centroid tree-distance decomposition identity. (55 declarations; Jordan 1869; Kang & Ault 1975; Mitchell 1978)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Jordan 1869](https://doi.org/10.1515/crll.1869.70.185), *Sur les assemblages de lignes.*; [Kang & Ault 1975](https://doi.org/10.1016/0020-0190(75)90055-1), *Some properties of a centroid of a free tree*; [Mitchell 1978](https://doi.org/10.1016/0012-365x(78)90098-5), *Another characterization of the centroid of a tree*


### Distance Weights, Weight Centers, and Liu's Two-Centroid Theorem

`PaperLib.Combinatorics.SimpleGraph.TreeCentroid.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TreeCentroid/Defs.lean) · 39 public theorems · 6 definitions · 693 lines

Flags: 2 formalization caveats

This module develops the foundational theory of distance-sum vertex weights and weight centers (centroids) on finite simple graphs `G : SimpleGraph V`, together with Liu's two-centroid theorem and structural recognition criteria on finite trees `hT : T.IsTree`:

1. **Distance weights and weight centers**: defines `PaperLib.SimpleGraph.distWeight G v` as `∑ u : V, G.dist v u`, the minimum graph weight `PaperLib.SimpleGraph.graphWeight G` as `sInf (Set.range (distWeight G))`, the weight-center set `PaperLib.SimpleGraph.weightCenterSet G` and finset `PaperLib.SimpleGraph.weightCenterFinset G`, the distance to the nearest weight center `PaperLib.SimpleGraph.centroidDist G u`, and the total centroid distance `PaperLib.SimpleGraph.totalCentroidDist G`, together with complete `_def`, `@[simp, grind =]`, and graph-isomorphism (`Iso`) invariance APIs.
2. **Liu's edge-weight identity, strict convexity, and two-centroid theorem**: for a finite tree `hT : T.IsTree`, proves the exact edge-crossing balance formula `distWeight T v + (T.edgeSide v u).card = distWeight T u + (T.edgeSide u v).card`, strict midpoint convexity `2 * distWeight T y < distWeight T x + distWeight T z` along 2-edge paths, strict interior path convexity `PaperLib.SimpleGraph.IsTree.distWeight_lt_max_of_mem_uniquePath`, adjacency of distinct weight centers, the cardinality bound `(weightCenterSet T).ncard ≤ 2` and dichotomy `(weightCenterSet T).ncard = 1 ∨ (weightCenterSet T).ncard = 2`, the exact 2-centroid equivalence `PaperLib.SimpleGraph.IsTree.ncard_weightCenterSet_eq_two_iff`, and the one-center / two-center recognition criteria `PaperLib.SimpleGraph.IsTree.weightCenterSet_eq_singleton_of_forall_adj_lt` and `PaperLib.SimpleGraph.IsTree.weightCenterSet_eq_pair_of_adj_card_eq`.

**Main declarations**

- `PaperLib.SimpleGraph.distWeight`, `PaperLib.SimpleGraph.distWeight_def`, `PaperLib.SimpleGraph.Iso.distWeight_eq`, `PaperLib.SimpleGraph.distWeight_top`, `PaperLib.SimpleGraph.distWeight_eq_zero_of_subsingleton`
- `PaperLib.SimpleGraph.graphWeight`, `PaperLib.SimpleGraph.graphWeight_def`, `PaperLib.SimpleGraph.graphWeight_le_distWeight`, `PaperLib.SimpleGraph.exists_distWeight_eq_graphWeight`, `PaperLib.SimpleGraph.Iso.graphWeight_eq`
- `PaperLib.SimpleGraph.weightCenterSet`, `PaperLib.SimpleGraph.weightCenterSet_def`, `PaperLib.SimpleGraph.mem_weightCenterSet_iff`, `PaperLib.SimpleGraph.nonempty_weightCenterSet`, `PaperLib.SimpleGraph.graphWeight_lt_distWeight_of_notMem`, `PaperLib.SimpleGraph.Iso.mem_weightCenterSet_iff`, `PaperLib.SimpleGraph.Iso.image_weightCenterSet`, `PaperLib.SimpleGraph.weightCenterFinset`, `PaperLib.SimpleGraph.weightCenterFinset_def`, `PaperLib.SimpleGraph.coe_weightCenterFinset`, `PaperLib.SimpleGraph.mem_weightCenterFinset_iff`, `PaperLib.SimpleGraph.weightCenterFinset_nonempty`, `PaperLib.SimpleGraph.card_weightCenterFinset_eq_ncard`, `PaperLib.SimpleGraph.weightCenterSet_top`
- `PaperLib.SimpleGraph.centroidDist`, `PaperLib.SimpleGraph.centroidDist_def`, `PaperLib.SimpleGraph.centroidDist_le_dist`, `PaperLib.SimpleGraph.exists_mem_weightCenterSet_dist_eq_centroidDist`, `PaperLib.SimpleGraph.centroidDist_eq_zero_of_mem`, `PaperLib.SimpleGraph.Connected.centroidDist_eq_zero_iff`, `PaperLib.SimpleGraph.Iso.centroidDist_eq`, `PaperLib.SimpleGraph.totalCentroidDist`, `PaperLib.SimpleGraph.totalCentroidDist_def`, `PaperLib.SimpleGraph.Iso.totalCentroidDist_eq`
- `PaperLib.SimpleGraph.IsTree.distWeight_add_card_edgeSide`, `PaperLib.SimpleGraph.IsTree.two_mul_distWeight_lt_of_adj_of_adj`, `PaperLib.SimpleGraph.IsTree.distWeight_lt_max_of_mem_uniquePath`, `PaperLib.SimpleGraph.IsTree.adj_of_mem_weightCenterSet`, `PaperLib.SimpleGraph.IsTree.ncard_weightCenterSet_le_two`, `PaperLib.SimpleGraph.IsTree.ncard_weightCenterSet_eq_one_or_two`, `PaperLib.SimpleGraph.IsTree.weightCenterSet_eq_singleton_of_forall_adj_lt`, `PaperLib.SimpleGraph.IsTree.weightCenterSet_eq_singleton_iff_forall_adj_lt`, `PaperLib.SimpleGraph.IsTree.weightCenterSet_eq_pair_of_adj_card_eq`, `PaperLib.SimpleGraph.IsTree.ncard_weightCenterSet_eq_two_iff`, `PaperLib.SimpleGraph.IsTree.exists_eq_singleton_or_pair_weightCenterSet`

**Literature-linked results**

- *theorem, close match* — Proves edge-weight balance, strict path convexity, isomorphism invariance, and the weight-center cardinality &lt;= 2 dichotomy. (39 declarations; Jordan 1869; Kang & Ault 1975; Mitchell 1978)

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Jordan 1869](https://doi.org/10.1515/crll.1869.70.185), *Sur les assemblages de lignes.*; [Kang & Ault 1975](https://doi.org/10.1016/0020-0190(75)90055-1), *Some properties of a centroid of a free tree*; [Wiener 1947](https://doi.org/10.1021/ja01193a005), *Structural Determination of Paraffin Boiling Points*; [Mitchell 1978](https://doi.org/10.1016/0012-365x(78)90098-5), *Another characterization of the centroid of a tree*


### Jordan's Unicentroid and Bicentroid Theorem for Finite Trees

`PaperLib.Combinatorics.SimpleGraph.TreeCentroid.Jordan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TreeCentroid/Jordan.lean) · 15 public theorems · 2 definitions · 434 lines

This module formalizes Camille Jordan's classical 1869 centroid dichotomy for finite trees on top of `PaperLib.Combinatorics.SimpleGraph.TreeCentroid.Defs` and `PaperLib.Combinatorics.SimpleGraph.TreeSplitting`, together with its equivalence to Liu's weight-center characterization (`PaperLib.SimpleGraph.weightCenterSet`).

**Main definitions and results**

- `PaperLib.SimpleGraph.IsTree.IsUnicentroid`: a vertex `v` in a finite tree `T` is a unicentroid if every branch at `v` has cardinality at most `(Fintype.card V - 1) / 2`.
- `PaperLib.SimpleGraph.IsTree.IsBicentroid`: an edge `e ∈ T.edgeSet` is a bicentroid if removing `e` splits `T` into two components each of cardinality `Fintype.card V / 2`.
- `PaperLib.SimpleGraph.IsTree.even_card_of_isBicentroid`: existence of a bicentroid forces `Fintype.card V` to be even.
- `PaperLib.SimpleGraph.IsTree.unicentroid_unique` and `PaperLib.SimpleGraph.IsTree.bicentroid_unique`: uniqueness of the unicentroid and of the bicentroid.
- `PaperLib.SimpleGraph.IsTree.not_isUnicentroid_of_isBicentroid`: mutual exclusivity of unicentroids and bicentroids.
- `PaperLib.SimpleGraph.IsTree.exists_isUnicentroid_or_exists_isBicentroid`: **Jordan's Theorem (1869)** — every finite tree has either a unique unicentroid or a unique bicentroid.
- `PaperLib.SimpleGraph.Iso.isUnicentroid_iff` and `PaperLib.SimpleGraph.Iso.isBicentroid_iff`: invariance under graph isomorphism.
- `PaperLib.SimpleGraph.IsTree.isUnicentroid_iff_weightCenterSet_eq_singleton`, `PaperLib.SimpleGraph.IsTree.isBicentroid_iff_weightCenterSet_eq_pair`, and `PaperLib.SimpleGraph.IsTree.exists_isBicentroid_iff_ncard_weightCenterSet_eq_two`: equivalence between Jordan's centroid dichotomy and `PaperLib.SimpleGraph.weightCenterSet T`.
- `PaperLib.SimpleGraph.pathGraph_three_isUnicentroid` and `PaperLib.SimpleGraph.pathGraph_four_isBicentroid`: concrete path-graph witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Jordan's unicentroid/bicentroid uniqueness and existence theorem and its equivalence with minimum-weight center sets. (15 declarations; Jordan 1869; Kang & Ault 1975; Mitchell 1978)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial Theory*; [Jordan 1869](https://doi.org/10.1515/crll.1869.70.185), *Sur les assemblages de lignes.*; [Mitchell 1978](https://doi.org/10.1016/0012-365x(78)90098-5), *Another characterization of the centroid of a tree*; [Kang & Ault 1975](https://doi.org/10.1016/0020-0190(75)90055-1), *Some properties of a centroid of a free tree*


### Tree Attached-Star and Edge-Set Contractions

`PaperLib.Combinatorics.SimpleGraph.TreeContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TreeContraction.lean) · 30 public theorems · 6 definitions · 877 lines

This module develops two complementary contraction operations on trees in `SimpleGraph V`, extending `PaperLib.Combinatorics.SimpleGraph.TreeGluing` and `PaperLib.Combinatorics.SimpleGraph.TreeSplitting`:

1. **Internal-node subtree and attached-star decomposition**: in any finite tree `T` with at least one internal node, `T.internalNodes` induces a tree (`SimpleGraph.IsTree.isTree_induce_internalNodes`). When `2 ≤ T.internalNodes.card`, `T` admits an internal edge `v ~ w` such that every neighbor of `v` other than `w` is a leaf (`SimpleGraph.IsTree.exists_attachedStar_of_two_le_card_internalNodes`).
2. **Attached-star contraction (`SimpleGraph.contractStar`)**: deleting the attached leaves `T.starLeaves v w := (T.neighborFinset v).erase w` yields an induced subtree `T.contractStar v w` (`SimpleGraph.IsTree.isTree_contractStar`) in which `v` becomes a leaf (`SimpleGraph.IsTree.degree_contractStar_center`), every other surviving vertex preserves its degree (`SimpleGraph.IsTree.degree_contractStar_of_ne`), both internal-node and edge counts strictly decrease when `v ∈ T.internalNodes` (`SimpleGraph.IsTree.card_internalNodes_contractStar_lt`, `SimpleGraph.IsTree.card_edgeFinset_contractStar_lt`), and unique-path edge lists satisfy exact restriction, crossing, and local-path formulas (`SimpleGraph.IsTree.uniquePath_contractStar_edges`, `SimpleGraph.IsTree.uniquePath_crossing_edges`, `SimpleGraph.IsTree.uniquePath_local_edges`).
3. **Edge-set complement contraction quotient (`SimpleGraph.contractCompl`)**: for any edge subset `E₀ : Finset (Sym2 V)`, contracting all edges of `T` outside `E₀` forms the quotient graph `T.contractCompl E₀` on the connected components of `T.deleteEdges (E₀ : Set (Sym2 V))`. When `T` is a tree and `E₀ ⊆ T.edgeFinset`, `T.contractCompl E₀` is a tree on `E₀.card + 1` vertices (`SimpleGraph.IsTree.isTree_contractCompl`, `SimpleGraph.IsTree.card_contractCompl`) with a canonical edge bijection `(T.contractCompl E₀).edgeFinset ≃ E₀` (`SimpleGraph.IsTree.contractComplEdgeEquiv`) and exact unique-path edge-membership equivalence (`SimpleGraph.IsTree.mem_uniquePath_edges_contractCompl_iff`).
4. **Concrete witnesses**: attached-star contraction on `SimpleGraph.quartetTree` (`SimpleGraph.witness_contractStar_quartetTree`) and middle-edge contraction on `pathGraph 4` (`SimpleGraph.witness_contractCompl_pathGraph`).

**Main declarations**

- `SimpleGraph.IsTree.isTree_induce_internalNodes`, `SimpleGraph.IsTree.exists_attachedStar_of_two_le_card_internalNodes`
- `SimpleGraph.starLeaves`, `SimpleGraph.starLeaves_def`, `SimpleGraph.mem_starLeaves_iff`, `SimpleGraph.contractStarVerts`, `SimpleGraph.contractStarVerts_def`, `SimpleGraph.mem_contractStarVerts_iff`, `SimpleGraph.self_mem_contractStarVerts`, `SimpleGraph.target_mem_contractStarVerts`, `SimpleGraph.contractStar`, `SimpleGraph.contractStar_def`, `SimpleGraph.contractStar_adj`, `SimpleGraph.IsTree.isTree_contractStar`, `SimpleGraph.IsTree.degree_contractStar_center`, `SimpleGraph.IsTree.degree_contractStar_of_ne`, `SimpleGraph.IsTree.card_internalNodes_contractStar_lt`, `SimpleGraph.IsTree.card_edgeFinset_contractStar_lt`, `SimpleGraph.IsTree.uniquePath_contractStar_edges`, `SimpleGraph.IsTree.uniquePath_crossing_edges`, `SimpleGraph.IsTree.uniquePath_local_edges`
- `SimpleGraph.contractCompl`, `SimpleGraph.contractCompl_def`, `SimpleGraph.contractCompl_adj`, `SimpleGraph.IsTree.isTree_contractCompl`, `SimpleGraph.IsTree.card_contractCompl`, `SimpleGraph.IsTree.contractComplEdgeEquiv`, `SimpleGraph.IsTree.uniquePath_contractCompl_edges`, `SimpleGraph.IsTree.mem_uniquePath_edges_contractCompl_iff`
- `SimpleGraph.witness_contractStar_quartetTree`, `SimpleGraph.witness_contractCompl_pathGraph`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for internal-node subtree, attached-star, and edge-set contractions on finite trees. (30 declarations; Dobrynin, Entringer & Gutman 2001; Mahmoud & Smythe 1991)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Dobrynin, Entringer & Gutman 2001](https://doi.org/10.1023/a:1010767517079), *Wiener Index of Trees: Theory and Applications*; [Mahmoud & Smythe 1991](https://doi.org/10.1214/aoap/1177005874), *On the Distribution of Leaves in Rooted Subtrees of Recursive Trees*


### Rooted Subtree Counting and Expansion-Based Vertex Connectivity

`PaperLib.Combinatorics.SimpleGraph.TreeCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TreeCounting.lean) · 19 public theorems · 9 definitions · 974 lines

This module develops two combinatorial tools used in percolation and random-graph connectivity:

1. **Rooted subtree enumeration** (Beveridge–Frieze–McDiarmid, 1998): for any simple graph `G`, vertex `v`, and order `m : ℕ`, `SimpleGraph.rootedSubtrees G v m` is the set of tree subgraphs `T : G.Subgraph` containing `v` with `T.verts.ncard = m`. Over finite graphs of maximum degree at most `d`, a canonical BFS/lexicographic exploration encodes each rooted tree of order `m ≥ 1` injectively into `(m - 1)`-element subsets of `Fin m × Fin d`, yielding `SimpleGraph.ncard_rootedSubtrees_le_choose` (`≤ (d * m).choose (m - 1)`) and the exponential bound `SimpleGraph.ncard_rootedSubtrees_le_exp_mul_pow` (`≤ (Real.exp 1 * d) ^ (m - 1)`).
2. **Vertex-connectivity gluing and edge-expansion criteria**:
- `SimpleGraph.isVertexConnected_of_induce_subset`: if `G.induce C₀` is `k`-vertex-connected and every vertex outside `C₀` has at least `k` neighbors in `C₀`, then `G` is `k`-vertex-connected;
- `SimpleGraph.isVertexConnected_of_edgeBoundary_expansion`: a finite `d`-regular graph satisfying a global edge-expansion lower bound `c * |U|` for `2 * |U| ≤ |V|` and a local near-regular expansion lower bound `(1 - ε) * d * |U|` for `|U| ≤ L` (with `0 ≤ ε < 1/2`, `3 * k ≤ d`, `k * d < c * L`, and `2 * k < |V|`) is `k`-vertex-connected.
3. **Concrete `[Nontrivial]` witnesses**: exact rooted-subtree evaluation on `⊤ : SimpleGraph (Fin 3)`, positive and negative `2`-connectivity gluing witnesses on `Fin 4`, and a full joint-hypothesis witness for the expansion criterion on `⊤ : SimpleGraph (Fin 7)`.

**Main declarations**

- `SimpleGraph.rootedSubtrees`, `SimpleGraph.rootedSubtrees_def`, `SimpleGraph.mem_rootedSubtrees`, `SimpleGraph.finite_rootedSubtrees`, `SimpleGraph.rootedSubtrees_zero`, `SimpleGraph.ncard_rootedSubtrees_zero`, `SimpleGraph.rootedSubtrees_one`, `SimpleGraph.ncard_rootedSubtrees_one`
- `SimpleGraph.ncard_rootedSubtrees_le_choose`, `SimpleGraph.ncard_rootedSubtrees_le_exp_mul_pow`
- `SimpleGraph.isVertexConnected_of_induce_subset`, `SimpleGraph.isVertexConnected_of_edgeBoundary_expansion`
- `SimpleGraph.rootedSubtrees_top_fin_three`, `SimpleGraph.ncard_rootedSubtrees_top_fin_three`, `SimpleGraph.ncard_rootedSubtrees_top_fin_three_le_exp`, `SimpleGraph.k3PlusDegTwoGraph`, `SimpleGraph.isVertexConnected_k3PlusDegTwoGraph_two`, `SimpleGraph.k3PlusDegOneGraph`, `SimpleGraph.not_isVertexConnected_k3PlusDegOneGraph_two`, `SimpleGraph.isVertexConnected_top_fin_seven_via_expansion`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Beveridge-Frieze-McDiarmid rooted subtree enumeration and expansion-based vertex connectivity bounds. (19 declarations; Beveridge, Frieze & McDiarmid 1998; Mahmoud & Smythe 1991)

**Sources**: [Bollobás 2001](https://doi.org/10.1017/cbo9780511814068), *Random Graphs*; [Frieze & Karoński 2015](https://doi.org/10.1017/cbo9781316339831), *Introduction to Random Graphs*; [Beveridge, Frieze & McDiarmid 1998](https://doi.org/10.1007/pl00009825), *Random Minimum Length Spanning Trees in Regular Graphs*; [Mahmoud & Smythe 1991](https://doi.org/10.1214/aoap/1177005874), *On the Distribution of Leaves in Rooted Subtrees of Recursive Trees*


### Edge-Weighted Trees, Dominating Trees, and Metric Tree Covers

`PaperLib.Combinatorics.SimpleGraph.TreeCover.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TreeCover/Defs.lean) · 40 public theorems · 9 definitions · 502 lines

This module introduces finite-weight (nonnegative symmetric) edge-weighted trees on arbitrary vertex types, their intrinsic tree walk metrics and unique geodesic paths, dominating trees, $(\alpha, k)$-tree covers, Ramsey $(\alpha, k)$-tree covers, star weighted trees, and basic monotonicity, nondegeneracy, and finite-metric existence results under standard Lean axioms.

**Main definitions**

- `PaperLib.SimpleGraph.WeightedTree`: nonnegative symmetric edge-weighted trees on a vertex type `V`.
- `PaperLib.SimpleGraph.WeightedTree.dist`, `PaperLib.SimpleGraph.WeightedTree.path`: intrinsic weighted tree distance and unique simple paths.
- `PaperLib.SimpleGraph.WeightedTree.comapEquiv`: pullback of a weighted tree along a vertex bijection.
- `PaperLib.SimpleGraph.WeightedTree.Dominates`, `PaperLib.SimpleGraph.starWeightedTree`, `PaperLib.SimpleGraph.unitStarWeightedTree`: dominating weighted trees and star tree constructions.
- `PaperLib.Metric.IsTreeCover`, `PaperLib.Metric.IsRamseyTreeCover`: metric tree covers and Ramsey tree covers.

**Main results**

- `PaperLib.SimpleGraph.WeightedTree.ext`, `PaperLib.SimpleGraph.WeightedTree.dist_eq_path_weight`, `PaperLib.SimpleGraph.WeightedTree.dist_self`, `PaperLib.SimpleGraph.WeightedTree.dist_nonneg`, `PaperLib.SimpleGraph.WeightedTree.dist_symm`, `PaperLib.SimpleGraph.WeightedTree.dist_triangle`, `PaperLib.SimpleGraph.WeightedTree.dist_adj_eq`, `PaperLib.SimpleGraph.WeightedTree.dist_eq_add_of_mem_path`, `PaperLib.SimpleGraph.WeightedTree.comapEquiv_dist`: pseudometric axioms, path-splitting additivity, and bijection invariance.
- `PaperLib.SimpleGraph.dominates_starWeightedTree`, `PaperLib.SimpleGraph.starWeightedTree_dist_of_ne`, `PaperLib.SimpleGraph.unitStarWeightedTree_dist_of_ne_center`: star tree domination and distance formulas.
- `PaperLib.Metric.IsRamseyTreeCover.isTreeCover`, `PaperLib.Metric.IsTreeCover.mono`, `PaperLib.Metric.IsRamseyTreeCover.mono`, `PaperLib.Metric.IsTreeCover.one_le_of_nontrivial`, `PaperLib.Metric.exists_isRamseyTreeCover_of_finite`: tree cover parameter bounds and finite-metric existence.

**Literature-linked results**

- *theorem, close match* — Proves pseudometric axioms, path additivity, cover monotonicity, star-tree domination, and finite-metric existence. (40 declarations; Bartal 1998; Mendel & Naor 2007; Krauthgamer, Lee, Mendel & Naor 2005)

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bartal 1998](https://doi.org/10.1145/276698.276725), *On approximating arbitrary metrices by tree metrics*; [Mendel & Naor 2007](https://doi.org/10.4171/jems/79), *Ramsey partitions and proximity data structures*; [Krauthgamer, Lee, Mendel & Naor 2005](https://doi.org/10.1007/s00039-005-0527-6), *Measured descent: a new embedding method for finite metrics*


### Gupta's 8-Stretch Steiner Point Removal Theorem

`PaperLib.Combinatorics.SimpleGraph.TreeCover.SteinerRemoval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TreeCover/SteinerRemoval.lean) · 5 public theorems · 12 definitions · 1,181 lines

This module proves Gupta's $8$-stretch Steiner point removal theorem for finite nonnegative edge-weighted trees, derives Steiner-to-Steiner-free transfer corollaries for $(\alpha, k)$-tree covers and Ramsey $(\alpha, k)$-tree covers, and establishes the three-leaf unit star $K_{1,3}$ lower bound showing that no universal stretch factor strictly below $2$ is possible, under standard Lean axioms.

**Main results**

- `PaperLib.SimpleGraph.WeightedTree.exists_steinerPointRemoval_le_eight`: every finite weighted tree `T` on `V` and injective terminal map `ι : X → V` (`X` nonempty) admit a weighted tree `T'` on `X` satisfying `T.dist (ι x) (ι y) ≤ T'.dist x y ≤ 8 * T.dist (ι x) (ι y)` for all `x, y : X`.
- `PaperLib.SimpleGraph.WeightedTree.exists_steiner_star_no_stretch_lt_two`, `PaperLib.SimpleGraph.WeightedTree.not_forall_lt_two_steiner_star`: sharpness lower bound on the four-vertex unit star `K_{1,3}`, ruling out universal stretch `< 2`.
- `PaperLib.Metric.exists_isTreeCover_of_steiner`, `PaperLib.Metric.exists_isRamseyTreeCover_of_steiner`: transfer of Steiner tree covers and Steiner Ramsey tree covers to Steiner-free covers on `X` with factor `8 * α`.

**Literature-linked results**

- *theorem, close match* — Proves the 8-stretch Steiner point removal theorem on finite weighted trees, Steiner-free cover transfer, and the &lt; 2 star lower bound. (5 declarations; Chen, Du, Hu et al. 2000; Măndoiu & Zelikovsky 2000; Mendel & Naor 2007; Bartal 1998)

**Sources**: [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Bachem & Kern 1992](https://doi.org/10.1007/978-3-642-58152-6), *Linear Programming Duality*; [Chen, Du, Hu et al. 2000](https://doi.org/10.1023/a:1008384012064), *Approximations for Steiner Trees with Minimum Number of Steiner Points*; [Măndoiu & Zelikovsky 2000](https://doi.org/10.1016/s0020-0190(00)00095-8), *A note on the MST heuristic for bounded edge-length Steiner trees with minimum number of Steiner points*; [Mendel & Naor 2007](https://doi.org/10.4171/jems/79), *Ramsey partitions and proximity data structures*; [Bartal 1998](https://doi.org/10.1145/276698.276725), *On approximating arbitrary metrices by tree metrics*


### Spanning-Tree Fundamental Cycle Intersections, Fundamental Bonds, and the MSTCI Invariant

`PaperLib.Combinatorics.SimpleGraph.TreeCycleIntersection.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TreeCycleIntersection/Basic.lean) · 72 public theorems · 8 definitions · 1,075 lines

Flags: 1 formalization caveat

This module develops the foundational theory of pairwise fundamental-cycle intersections relative to a spanning tree `T ≤ G`, the spanning-tree cycle-intersection count `treeCycleIntersections G T`, the minimum spanning-tree cycle-intersection number `mstciNumber G`, subgraph monotonicity, and cut–cycle duality for fundamental bonds and non-redundant bond partitions:

- **Pairwise cycle intersection and the MSTCI invariant**: defines `PaperLib.SimpleGraph.CyclesIntersect`, `PaperLib.SimpleGraph.IntersectingChordPair`, `PaperLib.SimpleGraph.treeCycleIntersections`, `PaperLib.SimpleGraph.IsMSTCISolution`, and `PaperLib.SimpleGraph.mstciNumber` on arbitrary vertex types without finiteness or decidability binders, proves finite `powersetCard 2` and `offDiag` formulas, attainment on connected graphs, graph-isomorphism invariance, and comparison under chord-set injections (`PaperLib.SimpleGraph.treeCycleIntersections_le_of_injOn`).
- **Subgraph monotonicity**: proves that restricting a tree `T` to `T.induce G'.verts ⊓ G'.coe` on a subgraph `G' : G.Subgraph` (or `T ⊓ G'` on a spanning subgraph `G' ≤ G`) cannot increase `treeCycleIntersections` whenever the restricted subgraph remains a tree, yielding `mstciNumber G'.coe ≤ mstciNumber G` for MSTCI solutions `T` of `G`.
- **Fundamental bonds and non-redundant bond families**: defines `PaperLib.SimpleGraph.treeBond` and `PaperLib.SimpleGraph.treeBondFinset`, proves bond–fundamental-path and `edgeSide` crossing duality, pairwise cycle intersection of distinct chords in `treeBond G T e \ {e}`, membership of every co-tree chord in at least two distinct tree bonds, the bond overestimation inequality, existence of `PaperLib.SimpleGraph.IsNonRedundantBondFamily`, and the non-redundant bond underestimation inequality together with the cyclomatic-number sum identity.
- **Concrete benchmark witnesses**: establishes `mstciNumber (⊤ : SimpleGraph (Fin 3)) = 0`, `mstciNumber pawGraph = 0`, and `mstciNumber (⊤ : SimpleGraph (Fin 4)) = 3`.

**Main definitions**

- `PaperLib.SimpleGraph.CyclesIntersect`, `PaperLib.SimpleGraph.IntersectingChordPair`, `PaperLib.SimpleGraph.treeCycleIntersections`, `PaperLib.SimpleGraph.IsMSTCISolution`, `PaperLib.SimpleGraph.mstciNumber`, `PaperLib.SimpleGraph.treeBond`, `PaperLib.SimpleGraph.treeBondFinset`, `PaperLib.SimpleGraph.IsNonRedundantBondFamily`

**Main results**

- `PaperLib.SimpleGraph.IsTree.mem_uniquePath_out_edges_iff`, `PaperLib.SimpleGraph.IsTree.cyclesIntersect_iff`, `PaperLib.SimpleGraph.IsTree.cyclesIntersect_mk_iff`, `PaperLib.SimpleGraph.two_mul_treeCycleIntersections_eq_card_offDiag`, `PaperLib.SimpleGraph.treeCycleIntersections_eq_card_powersetCard`, `PaperLib.SimpleGraph.treeCycleIntersections_le_of_injOn`
- `PaperLib.SimpleGraph.Connected.exists_isMSTCISolution`, `PaperLib.SimpleGraph.IsMSTCISolution.treeCycleIntersections_eq_mstciNumber`, `PaperLib.SimpleGraph.Connected.isMSTCISolution_iff`, `PaperLib.SimpleGraph.Iso.treeCycleIntersections_eq`, `PaperLib.SimpleGraph.Iso.isMSTCISolution_iff`, `PaperLib.SimpleGraph.Iso.mstciNumber_eq`, `PaperLib.SimpleGraph.Subgraph.treeCycleIntersections_induce_inf_le`, `PaperLib.SimpleGraph.Subgraph.mstciNumber_le_of_isMSTCISolution`, `PaperLib.SimpleGraph.treeCycleIntersections_inf_le`, `PaperLib.SimpleGraph.mstciNumber_le_of_isMSTCISolution_of_isTree_inf`, `PaperLib.SimpleGraph.mstciNumber_le_of_le_of_isMSTCISolution`
- `PaperLib.SimpleGraph.self_mem_treeBond`, `PaperLib.SimpleGraph.treeBond_inter_edgeSet_eq_singleton`, `PaperLib.SimpleGraph.treeBond_injOn`, `PaperLib.SimpleGraph.mem_treeBond_diff_singleton_iff`, `PaperLib.SimpleGraph.mem_treeBond_iff_crosses_edgeSide`, `PaperLib.SimpleGraph.cyclesIntersect_of_mem_treeBond_diff`, `PaperLib.SimpleGraph.exists_two_treeBonds_of_mem_coTree`, `PaperLib.SimpleGraph.two_le_ncard_treeBonds_containing`, `PaperLib.SimpleGraph.treeCycleIntersections_le_sum_choose_treeBondFinset`, `PaperLib.SimpleGraph.exists_isNonRedundantBondFamily`, `PaperLib.SimpleGraph.sum_choose_le_treeCycleIntersections_of_isNonRedundantBondFamily`, `PaperLib.SimpleGraph.sum_choose_le_mstciNumber_of_isNonRedundantBondFamily`, `PaperLib.SimpleGraph.sum_ncard_sub_one_eq_cyclomaticNumber_of_isNonRedundantBondFamily`
- `PaperLib.SimpleGraph.mstciNumber_top_fin_three`, `PaperLib.SimpleGraph.mstciNumber_pawGraph`, `PaperLib.SimpleGraph.treeCycleIntersections_top_fin_four`, `PaperLib.SimpleGraph.mstciNumber_top_fin_four`, `PaperLib.SimpleGraph.three_le_mstciNumber_top_fin_four`

**Literature-linked results**

- *theorem, close match* — Proves subgraph monotonicity for mstciNumber, fundamental bond/cycle crossing duality, and upper/lower bond inequalities. (72 declarations; Deo, Prabhu & Krishnamoorthy 1982; Sysło 1979; Vismara 1997; Hartvigsen & Mardon 1994)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Recski 1989](https://doi.org/10.1007/978-3-662-22143-3), *Matroid Theory and its Applications in Electric Network Theory and in Statics*; [Deo, Prabhu & Krishnamoorthy 1982](https://doi.org/10.1145/355984.355988), *Algorithms for Generating Fundamental Cycles in a Graph*; [Sysło 1979](https://doi.org/10.1002/net.3230090203), *On cycle bases of a graph*; [Gotlieb & Corneil 1967](https://doi.org/10.1145/363848.363861), *Algorithms for finding a fundamental set of cycles for an undirected linear graph*; [Vismara 1997](https://doi.org/10.37236/1294), *Union of all the Minimum Cycle Bases of a Graph*; [Hartvigsen & Mardon 1994](https://doi.org/10.1137/s0895480190177042), *The All-Pairs Min Cut Problem and the Minimum Cycle Basis Problem on Planar Graphs*; [Leydold & Stadler 1998](https://doi.org/10.37236/1354), *Minimal Cycle Bases of Outerplanar Graphs*


### $\mu$-Regular Universal-Vertex Graphs and the Dubinsky–Massri–Taubin Conjecture

`PaperLib.Combinatorics.SimpleGraph.TreeCycleIntersection.MuRegular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TreeCycleIntersection/MuRegular.lean) · 23 public theorems · 7 definitions · 860 lines

Flags: 2 formalization caveats · states conjecture(s)

This module develops degree-balanced universal-vertex graphs ($\mu$-regular graphs), their vertex-count characterization and closed intersection-number formula, existence and strict optimality among universal-vertex graphs via local degree-balancing edge switches, the canonical open Dubinsky–Massri–Taubin $\mu$-regularity conjecture, its conditional tight $\bar{l}_{n,m}$ lower bound across all connected graphs, and concrete $5$-vertex benchmark witnesses:

- **Arithmetic bar bound and $\mu$-regular graphs**: defines `PaperLib.SimpleGraph.muQuotient`, `PaperLib.SimpleGraph.muRemainder`, `PaperLib.SimpleGraph.mstciBarBoundNat`, and `PaperLib.SimpleGraph.IsMuRegular` (with zero decidability or edge-finiteness binders), proves independence of the universal-vertex witness (`PaperLib.SimpleGraph.IsMuRegular.forall_of_isUniversal`), equivalence with exact vertex counts of degrees `q + 1` and `q + 2` (`PaperLib.SimpleGraph.isMuRegular_iff_card_degree_eq`), and the closed formula `mstciNumber G = mstciBarBoundNat (Fintype.card V) G.cyclomaticNumber` (`PaperLib.SimpleGraph.IsMuRegular.mstciNumber_eq`).
- **Existence and strict optimality**: proves existence of `m`-edge $\mu$-regular graphs on any finite vertex type of cardinality `n ≥ 2` for all `n - 1 ≤ m ≤ n.choose 2` (`PaperLib.SimpleGraph.exists_isMuRegular_on`, `PaperLib.SimpleGraph.exists_isMuRegular`), and proves via an explicit degree-balancing edge switch that every $\mu$-regular graph strictly beats every non-$\mu$-regular universal-vertex graph of the same order and size (`PaperLib.SimpleGraph.mstciNumber_lt_of_isMuRegular_of_not_isMuRegular`).
- **Open $\mu$-regularity conjecture and conditional lower bound**: defines `PaperLib.SimpleGraph.MSTCIMuRegularConjecture`, proves its universe-polymorphic transport across arbitrary finite vertex types (`PaperLib.SimpleGraph.MSTCIMuRegularConjecture.mstciNumber_le`), and deduces the conditional tight lower bound `mstciBarBoundNat (Fintype.card V) H.cyclomaticNumber ≤ mstciNumber H` (`PaperLib.SimpleGraph.MSTCIMuRegularConjecture.mstciBarBoundNat_le_mstciNumber`).
- **Concrete `Fin 5` benchmark witnesses**: constructs on `Fin 5` (`m = 6`, `μ = 2`) the $\mu$-regular bowtie/windmill graph `PaperLib.SimpleGraph.muRegularFin5Graph` (`mstciNumber = 0`) and the non-$\mu$-regular universal-vertex graph `PaperLib.SimpleGraph.nonMuRegularFin5Graph` (`mstciNumber = 1 > 0`).

**Main definitions**

- `PaperLib.SimpleGraph.muQuotient`, `PaperLib.SimpleGraph.muRemainder`, `PaperLib.SimpleGraph.mstciBarBoundNat`, `PaperLib.SimpleGraph.IsMuRegular`, `PaperLib.SimpleGraph.MSTCIMuRegularConjecture`, `PaperLib.SimpleGraph.muRegularFin5Graph`, `PaperLib.SimpleGraph.nonMuRegularFin5Graph`

**Main results**

- `PaperLib.SimpleGraph.muQuotient_def`, `PaperLib.SimpleGraph.muRemainder_def`, `PaperLib.SimpleGraph.mstciBarBoundNat_def`, `PaperLib.SimpleGraph.mstciBarBoundNat_eq_weighted_sum`
- `PaperLib.SimpleGraph.isMuRegular_def`, `PaperLib.SimpleGraph.isMuRegular_iff`, `PaperLib.SimpleGraph.isMuRegular_iff_degree`, `PaperLib.SimpleGraph.Iso.isMuRegular_iff`, `PaperLib.SimpleGraph.IsMuRegular.forall_of_isUniversal`, `PaperLib.SimpleGraph.isMuRegular_iff_card_degree_eq`, `PaperLib.SimpleGraph.IsMuRegular.mstciNumber_eq`, `PaperLib.SimpleGraph.IsMuRegular.mstciNumber_eq_of_card`
- `PaperLib.SimpleGraph.exists_isMuRegular_on`, `PaperLib.SimpleGraph.exists_isMuRegular`, `PaperLib.SimpleGraph.mstciNumber_lt_of_isMuRegular_of_not_isMuRegular`
- `PaperLib.SimpleGraph.mstciMuRegularConjecture_def`, `PaperLib.SimpleGraph.mstciMuRegularConjecture_iff`, `PaperLib.SimpleGraph.MSTCIMuRegularConjecture.mstciNumber_le`, `PaperLib.SimpleGraph.MSTCIMuRegularConjecture.mstciBarBoundNat_le_mstciNumber`
- `PaperLib.SimpleGraph.isMuRegular_muRegularFin5Graph`, `PaperLib.SimpleGraph.mstciNumber_muRegularFin5Graph`, `PaperLib.SimpleGraph.not_isMuRegular_nonMuRegularFin5Graph`, `PaperLib.SimpleGraph.mstciNumber_nonMuRegularFin5Graph`

**Literature-linked results**

- *conjecture, close match* — Formalizes the open Dubinsky-Massri-Taubin mu-regularity conjecture that mu-regular universal-vertex graphs minimize mstciNumber among connected graphs of fixed order and size. (1 declaration; Dubinsky, Massri & Taubin 2021; Sysło 1979)
- *theorem, close match* — Proves closed mstciNumber formulas, existence, edge-switch optimality of mu-regular graphs, and conditional bar-bound lower bounds. (23 declarations; Dubinsky, Massri & Taubin 2021; Chen & Chao 2022; Deo, Prabhu & Krishnamoorthy 1982)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Dubinsky, Massri & Taubin 2021](https://doi.org/10.1016/j.dam.2021.01.031), *Minimum Spanning Tree Cycle Intersection problem*; [Sysło 1979](https://doi.org/10.1002/net.3230090203), *On cycle bases of a graph*; [Chen & Chao 2022](https://doi.org/10.1016/j.dam.2022.06.030), *Proof of a Conjecture About Minimum Spanning Tree Cycle Intersection*; [Deo, Prabhu & Krishnamoorthy 1982](https://doi.org/10.1145/355984.355988), *Algorithms for Generating Fundamental Cycles in a Graph*


### Universal Vertices, Subtree Reparenting, and Star Spanning-Tree Optimality

`PaperLib.Combinatorics.SimpleGraph.TreeCycleIntersection.StarOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SimpleGraph/TreeCycleIntersection/StarOptimality.lean) · 21 public theorems · 4 definitions · 1,386 lines

This module develops universal vertices, centered star spanning trees, the Dubinsky–Massri–Taubin degree-binomial formula for star spanning trees, the general subtree-reparenting inequality via an explicit eight-case chord and tree-edge comparison, and the Chen–Chao star optimality theorem:

- **Universal vertices and star spanning trees**: builds on Mathlib's `SimpleGraph.IsUniversal` and `SimpleGraph.starGraph`, characterizes `SimpleGraph.IsStar` via `SimpleGraph.starGraph`, proves `PaperLib.SimpleGraph.IsTree.eq_starGraph_of_isUniversal`, and establishes the Dubinsky–Massri–Taubin star cycle-intersection formula `treeCycleIntersections G (starGraph r) = ∑ w ∈ Finset.univ.erase r, (G.degree w - 1).choose 2`.
- **Subtree reparenting and Chen–Chao star optimality**: defines `PaperLib.SimpleGraph.reparentTree`, establishes its degree formulas, spanning-subgraph preservation, and tree preservation, proves the subtree-reparenting inequality `treeCycleIntersections G (reparentTree T r u) ≤ treeCycleIntersections G T`, and deduces by strong induction on the non-root non-neighbor count that every star spanning tree minimizes `PaperLib.SimpleGraph.treeCycleIntersections` among all spanning trees of `G` and yields the closed formula for `PaperLib.SimpleGraph.mstciNumber`.

**Main definitions**

- `PaperLib.SimpleGraph.reparentTree`

**Main results**

- `PaperLib.SimpleGraph.starGraph_isStar`, `PaperLib.SimpleGraph.IsStar.exists_eq_starGraph`, `PaperLib.SimpleGraph.isStar_iff_exists_eq_starGraph`, `PaperLib.SimpleGraph.IsTree.eq_starGraph_of_isUniversal`
- `PaperLib.SimpleGraph.treeCycleIntersections_starGraph`, `PaperLib.SimpleGraph.treeCycleIntersections_starGraph_eq_finsum_ncard`, `PaperLib.SimpleGraph.treeCycleIntersections_starGraph_eq_sum_ncard`, `PaperLib.SimpleGraph.treeCycleIntersections_of_isStar`
- `PaperLib.SimpleGraph.reparentTree_def`, `PaperLib.SimpleGraph.reparentTree_adj`, `PaperLib.SimpleGraph.reparentTree_le`, `PaperLib.SimpleGraph.degree_reparentTree_center`, `PaperLib.SimpleGraph.degree_reparentTree_target`, `PaperLib.SimpleGraph.degree_reparentTree_of_ne`, `PaperLib.SimpleGraph.reparentTree_isTree`, `PaperLib.SimpleGraph.treeCycleIntersections_reparentTree_le`
- `PaperLib.SimpleGraph.treeCycleIntersections_starGraph_le`, `PaperLib.SimpleGraph.treeCycleIntersections_le_of_isStar`, `PaperLib.SimpleGraph.isMSTCISolution_of_isStar`, `PaperLib.SimpleGraph.IsUniversal.isMSTCISolution_starGraph`, `PaperLib.SimpleGraph.IsUniversal.mstciNumber_eq_sum_choose`

**Literature-linked results**

- *theorem, close match* — Proves the star cycle-intersection formula, subtree reparenting monotonicity, and the Chen-Chao star spanning-tree optimality theorem. (21 declarations; Chen & Chao 2022; Dubinsky, Massri & Taubin 2021; Deo, Prabhu & Krishnamoorthy 1982)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Chen & Chao 2022](https://doi.org/10.1016/j.dam.2022.06.030), *Proof of a Conjecture About Minimum Spanning Tree Cycle Intersection*; [Dubinsky, Massri & Taubin 2021](https://doi.org/10.1016/j.dam.2021.01.031), *Minimum Spanning Tree Cycle Intersection problem*; [Deo, Prabhu & Krishnamoorthy 1982](https://doi.org/10.1145/355984.355988), *Algorithms for Generating Fundamental Cycles in a Graph*


