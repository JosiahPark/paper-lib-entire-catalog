# Weighted Matching

Area `PaperLib.Combinatorics.WeightedMatching` of DeepMind's PaperLib: 7 modules, 140 public theorems, 110 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 57 | Weighted Perfect Matchings: Core Definitions and Structural Identities |
| `CellStarSplitting` | 11 | Simultaneous Cell-Star Vertex Splitting for Perfect Matchings |
| `Reductions` | 4 | Weighted Perfect Matching Reductions: Cut-Bridge and Vertex Splitting |
| `ReflectiveFactorization` | 3 | Ciucu's Reflective Symmetry Factorization Lemma |
| `ReflectiveSymmetry` | 38 | Reflective Symmetry Decomposition and Upper-Half-Plane Embeddings |
| `Spider` | 24 | Spider Reductions for Weighted Perfect Matchings |
| `Tetracellular` | 3 | Tetracellular Decompositions and Power-of-Three Divisibility |

### Weighted Perfect Matchings: Core Definitions and Structural Identities

`PaperLib.Combinatorics.WeightedMatching.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedMatching/Basic.lean) · 57 public theorems · 21 definitions · 877 lines

This module develops edge-weighted perfect matchings and generating functions on finite vertex types over a commutative semiring `R`:

- `TauCeti.PerfectMatching.edgeFinset`: the finite set of unordered pairs `s(v, μ.val v)` of a perfect matching `μ`, with `mem_edgeFinset_iff`, `mk_mem_edgeFinset_iff`, `card_edgeFinset`, `not_isDiag_of_mem_edgeFinset`, `edgeFinset_injective`, and `TauCeti.PerfectMatching.sum`.
- `WeightedGraph.EdgeWeight`: symmetric, zero-diagonal `R`-valued edge weights on `V`, with `evalSym2`, `comap`, `sum`, `scale`, `scaleIncident`, `deleteEdge`, `restrictInl`, `restrictInr`, `restrictInlSubtype`, `restrictInrSubtype`, and `splitVertex`.
- `WeightedGraph.EdgeWeight.matchingWeight` and `WeightedGraph.EdgeWeight.matchingGenFun`: matching weights and the weighted perfect matching generating function `∑ μ : TauCeti.PerfectMatching V, ∏ e ∈ μ.edgeFinset, w.evalSym2 e`.
- Structural identities: isomorphism invariance (`matchingGenFun_congr`), disjoint union multiplicativity (`matchingGenFun_sum`), odd-cardinality and isolated-vertex vanishing (`matchingGenFun_eq_zero_of_odd`, `matchingGenFun_eq_zero_of_isolated`), uniform and vertex-incident scaling (`matchingGenFun_scale`, `matchingGenFun_scaleIncident`), and degree-two edge deletion (`matchingGenFun_deleteEdge_of_deg_le_two`).
- `SimpleGraph` bridge: `SimpleGraph.toEdgeWeight` and `SimpleGraph.matchingGenFun_toEdgeWeight_eq_perfectMatchingCount`.

**Public declarations** (extracted from source; the module docstring lists none)

`edgeFinset`, `edgeFinset_def`, `mem_edgeFinset_iff`, `mk_mem_edgeFinset_iff`, `self_mem_edgeFinset`, `not_isDiag_of_mem_edgeFinset`, `pairwiseDisjoint_edgeFinset`, `card_edgeFinset`, `edgeFinset_injective`, `sum`, `sum_val_inl`, `sum_val_inr`, `edgeFinset_sum`, `EdgeWeight`, `weight_symm`, `weight_diag`, `evalSym2`, `evalSym2_def`, `evalSym2_mk`, `evalSym2_diag`, `comap`, `comap_weight`, `comap_evalSym2`, `sum`, `sum_weight_inl_inl`, `sum_weight_inl_inr`, `sum_weight_inr_inl`, `sum_weight_inr_inr`, `sum_evalSym2_inl`, `sum_evalSym2_inr`, `scale`, `scale_weight`, `scale_evalSym2`, `scaleIncident`, `scaleIncident_weight`, `deleteEdge`, `deleteEdge_weight`, `deleteEdge_evalSym2`, `restrictInl`, `restrictInl_weight` …

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Fisher 1966](https://doi.org/10.1063/1.1704825), *On the Dimer Solution of Planar Ising Models*; [Ciucu 1997](https://doi.org/10.1006/jcta.1996.2725), *Enumeration of Perfect Matchings in Graphs with Reflective Symmetry*; [Propp 1999](https://doi.org/10.1017/9781009701587.008), *Enumeration of Matchings: Problems and Progress*


### Simultaneous Cell-Star Vertex Splitting for Perfect Matchings

`PaperLib.Combinatorics.WeightedMatching.CellStarSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedMatching/CellStarSplitting.lean) · 11 public theorems · 7 definitions · 546 lines

This module formalizes the simultaneous cell-star vertex splitting reduction for edge clique-partitions of finite simple graphs:

- `WeightedGraph.splitCellGraph`: given a finite simple graph `G` on `V` and a family `cells` of subsets of `V`, the unweighted simple graph on `{p : cells × V // p.2 ∈ p.1.1} ⊕ {p : cells × V // p.2 ∈ p.1.1} ⊕ V` in which each cell `T` induces a clique on its incidence copies `(T, v)`, each `(T, v)` is joined to its subdivision vertex `s_{T, v}`, and each `s_{T, v}` is joined to the center vertex `g_v`.
- `WeightedGraph.perfectMatchingCount_splitCellGraph`: when every `T ∈ cells` is a clique in `G` and every edge of `G` belongs to a unique `T ∈ cells`, `(splitCellGraph G cells).perfectMatchingCount = G.perfectMatchingCount`.
- `WeightedGraph.perfectMatchingCount_splitCellGraph_top_fin_four`: concrete evaluation witness on `K₄` partitioned into its `6` edges (`perfectMatchingCount = 3`).

**Public declarations** (extracted from source; the module docstring lists none)

`splitCellAdj`, `splitCellGraph`, `splitCellGraph_adj_inl_inl`, `splitCellGraph_adj_inl_sub`, `splitCellGraph_adj_sub_inl`, `splitCellGraph_adj_sub_center`, `splitCellGraph_adj_center_sub`, `not_splitCellGraph_adj_inl_center`, `not_splitCellGraph_adj_center_inl`, `not_splitCellGraph_adj_sub_sub`, `not_splitCellGraph_adj_center_center`, `perfectMatchingCount_splitCellGraph`, `perfectMatchingCount_splitCellGraph_top_fin_four`

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Ciucu 1997](https://doi.org/10.1006/jcta.1996.2725), *Enumeration of Perfect Matchings in Graphs with Reflective Symmetry*; [Propp 2003](https://doi.org/10.1016/s0304-3975(02)00815-0), *Generalized domino-shuffling*; [Fisher 1966](https://doi.org/10.1063/1.1704825), *On the Dimer Solution of Planar Ising Models*


### Weighted Perfect Matching Reductions: Cut-Bridge and Vertex Splitting

`PaperLib.Combinatorics.WeightedMatching.Reductions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedMatching/Reductions.lean) · 4 public theorems · 15 definitions · 994 lines

This module proves the cut-bridge and two-way vertex splitting reduction theorems for weighted perfect matching generating functions:

- **Cut-Bridge Lemma** (`WeightedGraph.EdgeWeight.matchingGenFun_cutBridge_of_even`, `WeightedGraph.EdgeWeight.matchingGenFun_cutBridge_of_odd`): factorization of `matchingGenFun` across a cut `A ⊕ B` bridged by a single active edge `(a₀, b₀)`.
- **2-Way Vertex Splitting Lemma** (`WeightedGraph.EdgeWeight.matchingGenFun_splitVertex`): invariance of `matchingGenFun` when splitting a vertex `v₀` along a Boolean partition `part : V → Bool` into a length-2 path `v_true - s - v_false`.
- **Concrete evaluation witness** (`WeightedGraph.matchingGenFun_toEdgeWeight_top_fin_four`).

**Public declarations** (extracted from source; the module docstring lists none)

`matchingGenFun_cutBridge_of_even`, `matchingGenFun_cutBridge_of_odd`, `matchingGenFun_splitVertex`, `matchingGenFun_toEdgeWeight_top_fin_four`

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Fisher 1966](https://doi.org/10.1063/1.1704825), *On the Dimer Solution of Planar Ising Models*; [Ciucu 1997](https://doi.org/10.1006/jcta.1996.2725), *Enumeration of Perfect Matchings in Graphs with Reflective Symmetry*; [Propp 1999](https://doi.org/10.1017/9781009701587.008), *Enumeration of Matchings: Problems and Progress*


### Ciucu's Reflective Symmetry Factorization Lemma

`PaperLib.Combinatorics.WeightedMatching.ReflectiveFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedMatching/ReflectiveFactorization.lean) · 3 public theorems · 18 definitions · 1,192 lines

This module proves Mihai Ciucu's Reflective Symmetry Factorization Lemma for weighted perfect matchings on planar graphs symmetric across a line containing `2 * w` vertices:

1. **Alternating Blue-Red Walk & Non-Crossing Axis Matching**:
- For any valid perfect matching `μ`, alternating blue/red steps starting from each symmetry-axis vertex `k : Fin (2 * w)` trace vertex-disjoint simple paths in `upperSupportGraph weight` whose axis endpoints form a non-crossing matching on `Fin (2 * w)` connecting even and odd axis positions.
2. **Path-Flipping Involution & Ciucu's Reduced Subgraph Theorems**:
- Flipping the sign `ε k₀` at `k₀ : Fin w` reflects vertices along the alternating path starting at `a_{k₀}`, giving a weight-preserving involution on valid matchings: `WeightedGraph.EdgeWeight.matchingGenFun_reducedSubgraph_eq`.
- Summing over all `2 ^ w` sign assignments yields `WeightedGraph.EdgeWeight.matchingGenFun_eq_two_pow_mul_reducedSubgraph`: `weight.matchingGenFun = 2 ^ w * (reducedEdgeWeight weight ε).matchingGenFun`.
- Non-vacuity benchmark `WeightedGraph.reflectiveSymm_cycle4_witness` on `C₄`.

**Public declarations** (extracted from source; the module docstring lists none)

`matchingGenFun_reducedSubgraph_eq`, `matchingGenFun_eq_two_pow_mul_reducedSubgraph`, `cycle4Weight`, `reflectiveSymm_cycle4_witness`

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Ciucu 1997](https://doi.org/10.1006/jcta.1996.2725), *Enumeration of Perfect Matchings in Graphs with Reflective Symmetry*; [Propp 1999](https://doi.org/10.1017/9781009701587.008), *Enumeration of Matchings: Problems and Progress*; [Fisher 1966](https://doi.org/10.1063/1.1704825), *On the Dimer Solution of Planar Ising Models*


### Reflective Symmetry Decomposition and Upper-Half-Plane Embeddings

`PaperLib.Combinatorics.WeightedMatching.ReflectiveSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedMatching/ReflectiveSymmetry.lean) · 38 public theorems · 8 definitions · 575 lines

This module develops the structural and planar-topological foundations for graphs with reflective symmetry across a line containing `2 * w` vertices:

1. **Symmetric Graph Decomposition & Reduced Subgraphs**:
- `WeightedGraph.reflectSymm`: the reflection involution on `V_pos ⊕ Fin (2 * w) ⊕ V_pos` swapping `Sum.inl v ↔ Sum.inr (Sum.inr v)` and fixing `Sum.inr (Sum.inl k)`.
- `WeightedGraph.IsReflectiveSymmetric`: invariance of `weight` under `reflectSymm`, vanishing along the symmetry axis `Fin (2 * w)`, and vanishing on non-perpendicular cross pairs `Sum.inl u` and `Sum.inr (Sum.inr v)` (`u ≠ v`).
- `WeightedGraph.reducedEdgeWeight`: for `ε : Fin w → Bool`, at each even axis vertex `a_k = Sum.inr (Sum.inl ⟨2 * k.1, _⟩)`, deletes edges to `Sum.inr (Sum.inr v)` when `ε k = true` and deletes edges to `Sum.inl v` when `ε k = false`, leaving all edges incident to odd axis vertices `b_k = Sum.inr (Sum.inl ⟨2 * k.1 + 1, _⟩)`, perpendicular cross-edges, and within each half unchanged.
2. **Upper-Half-Plane Planar Embedding & Non-Crossing Axis Paths**:
- `WeightedGraph.HasUpperHalfPlaneEmbedding`: planar realization of the upper half `V_pos ⊕ Fin (2 * w)` with axis vertices ordered monotonically along `ℝ × {0}`, off-axis vertices in `ℝ × (0, ∞)`, and active edges realized by continuous open-interior curves in `ℝ × (0, ∞)` disjoint from vertices and non-incident edge interiors.
- `WeightedGraph.noncrossing_axis_walks` and `WeightedGraph.noncrossing_axis_paths`: vertex-disjoint paths in `upperSupportGraph weight` with axis endpoints cannot cross.
- `WeightedGraph.hasUpperHalfPlaneEmbedding_of_segments`: straight-line-segment constructor for `HasUpperHalfPlaneEmbedding`.

**Public declarations** (extracted from source; the module docstring lists none)

`reflectSymm`, `reflectSymm_inl`, `reflectSymm_axis`, `reflectSymm_inr`, `reflectSymm_symm`, `reflectSymm_apply_apply`, `IsReflectiveSymmetric`, `isReflectiveSymmetric_iff`, `IsReflectiveSymmetric.cross_zero'`, `IsReflectiveSymmetric.weight_inr_axis`, `IsReflectiveSymmetric.weight_inr_inr`, `keepReducedEdge`, `keepReducedEdge_symm`, `keepReducedEdge_self`, `keepReducedEdge_even_inl`, `keepReducedEdge_even_inr`, `keepReducedEdge_odd_inl`, `keepReducedEdge_odd_inr`, `reducedEdgeWeight`, `reducedEdgeWeight_weight`, `reducedEdgeWeight_weight_inl_inl`, `reducedEdgeWeight_weight_inr_inr`, `reducedEdgeWeight_weight_inl_inr`, `reducedEdgeWeight_weight_inr_inl`, `reducedEdgeWeight_weight_axis_axis`, `reducedEdgeWeight_weight_even_inl`, `reducedEdgeWeight_weight_inl_even`, `reducedEdgeWeight_weight_even_inr`, `reducedEdgeWeight_weight_inr_even`, `reducedEdgeWeight_weight_odd_inl`, `reducedEdgeWeight_weight_inl_odd`, `reducedEdgeWeight_weight_odd_inr`, `reducedEdgeWeight_weight_inr_odd`, `upperEmbed`, `upperEmbed_inl`, `upperEmbed_inr`, `upperSupportGraph`, `upperSupportGraph_adj`, `HasUpperHalfPlaneEmbedding`, `not_mem_segment_of_orient2d_ne_zero` …

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Ciucu 1997](https://doi.org/10.1006/jcta.1996.2725), *Enumeration of Perfect Matchings in Graphs with Reflective Symmetry*; [Propp 1999](https://doi.org/10.1017/9781009701587.008), *Enumeration of Matchings: Problems and Progress*; [Propp 2003](https://doi.org/10.1016/s0304-3975(02)00815-0), *Generalized domino-shuffling*


### Spider Reductions for Weighted Perfect Matchings

`PaperLib.Combinatorics.WeightedMatching.Spider` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedMatching/Spider.lean) · 24 public theorems · 32 definitions · 1,357 lines

Flags: 1 formalization caveat

This module develops local spider replacements for weighted perfect matching generating functions:

- `WeightedGraph.EdgeWeight.oppFin4`, `WeightedGraph.EdgeWeight.tetraSpiderReplace`, `WeightedGraph.EdgeWeight.tetraWeight`, `WeightedGraph.EdgeWeight.tetrahedralSpider_matchingGenFun`, `WeightedGraph.EdgeWeight.tetrahedralSpider_matchingGenFun_inv`, `WeightedGraph.EdgeWeight.tetrahedralSpider_matchingGenFun_six`, and `WeightedGraph.EdgeWeight.tetrahedralSpider_matchingGenFun_six_inv`: the tetrahedral spider lemma, replacing a weighted `K_4` attached by unit-weight matching edges to four outer vertices with a reweighted `K_4` on the outer vertices.
- `WeightedGraph.EdgeWeight.triangleSpiderReplace`, `WeightedGraph.EdgeWeight.triangleSpider_matchingGenFun`, and `WeightedGraph.EdgeWeight.triangleSpider_matchingGenFun_inv`: the triangle-with-midpoint spider reduction, replacing a unit-weight triangle with central midpoint attached to three outer vertices by a triangle of weight `1 / 3` on the outer vertices.

**Public declarations** (extracted from source; the module docstring lists none)

`oppFin4`, `oppFin4_symm`, `oppFin4_self`, `oppFin4_fst_eq_snd_iff`, `tetraSpiderReplace`, `tetraSpiderReplace_weight_inl_inl`, `tetraSpiderReplace_weight_inl_inr`, `tetraSpiderReplace_weight_inr_inl`, `tetraSpiderReplace_weight_inr_inr`, `tetraWeight`, `tetraWeight_01`, `tetraWeight_23`, `tetraWeight_02`, `tetraWeight_13`, `tetraWeight_03`, `tetraWeight_12`, `tetraWeight_const`, `tetrahedralSpider_matchingGenFun`, `tetrahedralSpider_matchingGenFun_inv`, `tetrahedralSpider_matchingGenFun_six`, `tetrahedralSpider_matchingGenFun_six_inv`, `triangleSpiderReplace`, `triangleSpiderReplace_weight_inl_inl`, `triangleSpiderReplace_weight_inl_inr`, `triangleSpiderReplace_weight_inr_inl`, `triangleSpiderReplace_weight_inr_inr`, `triangleSpider_matchingGenFun`, `triangleSpider_matchingGenFun_inv`

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Propp 2003](https://doi.org/10.1016/s0304-3975(02)00815-0), *Generalized domino-shuffling*; [Ciucu 1997](https://doi.org/10.1006/jcta.1996.2725), *Enumeration of Perfect Matchings in Graphs with Reflective Symmetry*; [Propp 1999](https://doi.org/10.1017/9781009701587.008), *Enumeration of Matchings: Problems and Progress*


### Tetracellular Decompositions and Power-of-Three Divisibility

`PaperLib.Combinatorics.WeightedMatching.Tetracellular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedMatching/Tetracellular.lean) · 3 public theorems · 9 definitions · 588 lines

This module develops tetracellular edge decompositions of finite simple graphs into `4`-cliques and proves global power-of-three divisibility for their perfect matching counts via the tetrahedral spider reduction:

- `SimpleGraph.IsTetracellularDecomposition` and `SimpleGraph.isTetracellularDecomposition_def`: edge-disjoint decomposition of a simple graph `G` into `4`-clique cells `cells : Finset (Finset V)`.
- `SimpleGraph.pow_three_dvd_perfectMatchingCount_of_tetracellular`: if `cells` is a tetracellular decomposition of a finite simple graph `G` on `V` with `2 * #cells ≤ Fintype.card V`, then `3 ^ ((Fintype.card V - 2 * #cells) / 2) ∣ G.perfectMatchingCount`.
- `SimpleGraph.pow_three_dvd_perfectMatchingCount_top_fin_four`: concrete evaluation witness on `K₄` (`3 ∣ (⊤ : SimpleGraph (Fin 4)).perfectMatchingCount`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsTetracellularDecomposition`, `isTetracellularDecomposition_def`, `pow_three_dvd_perfectMatchingCount_of_tetracellular`, `pow_three_dvd_perfectMatchingCount_top_fin_four`

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Ciucu 1997](https://doi.org/10.1006/jcta.1996.2725), *Enumeration of Perfect Matchings in Graphs with Reflective Symmetry*; [Propp 2003](https://doi.org/10.1016/s0304-3975(02)00815-0), *Generalized domino-shuffling*; [Propp 1999](https://doi.org/10.1017/9781009701587.008), *Enumeration of Matchings: Problems and Progress*


