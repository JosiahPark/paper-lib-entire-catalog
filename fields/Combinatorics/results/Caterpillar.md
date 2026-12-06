# Caterpillar

Area `PaperLib.Combinatorics.Caterpillar` of DeepMind's PaperLib: 7 modules, 200 public theorems, 31 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 115 | Caterpillars, Complete Caterpillars, Double Stars, and End-Stem Peeling |
| `Burning` | 9 | Caterpillar Ball Covering and Well-Burnability |
| `Classification` | 2 | Classification of Finite Caterpillars as Parameterized Caterpillars |
| `DominatingPath` | 6 | Small Trees and Dominating-Path Spanning Caterpillars |
| `DoubleBroom` | 12 | Structural, Tree, Independence, and Bipartition API for Double Brooms |
| `Parameterized` | 53 | Parameterized Caterpillars |
| `SpineLabeling` | 3 | Path-Cover Characterization and Spine Labelings of Caterpillars and Caterpillar Forests |

### Caterpillars, Complete Caterpillars, Double Stars, and End-Stem Peeling

`PaperLib.Combinatorics.Caterpillar.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Caterpillar/Basic.lean) · 115 public theorems · 16 definitions · 1,297 lines

Reusable Layer-3 theory of leaves, non-leaf (internal) vertices, support vertices, caterpillar spines, complete caterpillars, double stars, Frucht--Harary corona bridges, and end-stem peeling decompositions on canonical Mathlib `SimpleGraph` carriers, reusing `SimpleGraph.IsCaterpillar` / `SimpleGraph.IsCaterpillarForest` (`PaperLib.Combinatorics.GrundyDomination.Forest`) and `SimpleGraph.corona` (`PaperLib.Combinatorics.FailedZeroForcing.Products`).

**Main declarations**

- **Leaves & support vertices**: `IsLeaf`, `leafSet`, `leafFinset`, `IsNonLeaf`, `leafNeighbors`, `IsSupportVertex`, degree/cardinality laws, `Iso` invariance, disjoint leaf-partition sums, `Connected.isIndepSet_leafSet`, and nontrivial witnesses.
- **Spine characterization**: `Preconnected.induce_compl_leafSet`, `IsTree.isTree_induce_compl_leafSet`, `isCaterpillar_iff_isTree_and_nonempty_iso_pathGraph_compl_leafSet`.
- **Complete caterpillars**: `IsCompleteCaterpillar`, positive witnesses (`pathGraph 2`, `pathGraph 4`, `starGraph`, `(pathGraph m).corona ⊥`), negative witnesses (`pathGraph 1`, `pathGraph 5`, `subdividedClaw`).
- **Double stars**: `doubleStar`, `instDecidableRelDoubleStarAdj`, `doubleStarCommIso`, degree and leaf counts, `isTree_doubleStar`, `isCaterpillar_doubleStar`, `isCompleteCaterpillar_doubleStar`.
- **Corona bridges**: `coronaBotIsoCoronaComplTop`, `coronaBotUnitIsoCoronaTopFinOne`, `pathGraphOneCoronaBotIsoStarGraph`, `pathGraphOneCoronaBotFinOneIso`, `pathGraphTwoCoronaBotFinOneIso`, `pathGraphTwoCoronaBotIsoDoubleStar`, `IsAcyclic.corona_bot`, `IsTree.corona_bot`, `isTree_pathGraph_corona_bot`, `isLeaf_pathGraph_corona_bot_iff`, `isLeaf_pathGraph_corona_bot_iff_of_card`, `ncard_leafNeighbors_pathGraph_corona_bot_inl`, `ncard_leafSet_pathGraph_corona_bot`, `isCompleteCaterpillar_pathGraph_corona_bot`.
- **End-stem peeling**: `IsEndStemPair`, star/double-star base-case characterizations, `IsTree.exists_isEndStemPair`, and peeling preservation on `G.induce (insert v (G.leafNeighbors v))ᶜ` when `3 ≤ {w | G.IsNonLeaf w}.ncard`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Harary & Schwenk 1973](https://doi.org/10.1016/0012-365x(73)90067-8), *The number of caterpillars*; [Frucht & Harary 1970](https://doi.org/10.1007/bf01844162), *On the corona of two graphs*; [Harary & Schwenk 1971](https://doi.org/10.1112/s0025579300008494), *Trees with Hamiltonian square*


### Caterpillar Ball Covering and Well-Burnability

`PaperLib.Combinatorics.Caterpillar.Burning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Caterpillar/Burning.lean) · 9 public theorems · 3 definitions · 634 lines

This module proves the Hiller--Koster--Triesch ball-covering theorem for finite caterpillars and derives the Burning Number Conjecture for all finite caterpillars, star graphs, and double stars under standard Lean axioms:

1. **Caterpillar ball-cover theorem (`SimpleGraph.IsCaterpillar.exists_dist_le_of_card_le_sum`, `exists_iUnion_closedBallFinset_eq_univ_of_card_le_sum`, `exists_biUnion_closedBallFinset_eq_univ_of_card_le_sum`)**: for any finite caterpillar `T` on `W` and any nonempty finite set `R : Finset ℕ` of distinct radii satisfying `Fintype.card W ≤ ∑ x ∈ R, (2 * x + 1)`, there exist centers `c : ℕ → W` whose closed balls of radii `x ∈ R` cover `W`.
2. **Caterpillar burning bound and well-burnability (`SimpleGraph.IsCaterpillar.burningNumber_le_ceil_sqrt`, `SimpleGraph.IsCaterpillar.burningNumber_sub_one_sq_lt_card`, `SimpleGraph.IsCaterpillar.isWellBurnable`)**: every finite caterpillar satisfies `T.burningNumber ≤ ⌈Real.sqrt (Fintype.card W : ℝ)⌉₊`, equivalently `(T.burningNumber - 1) ^ 2 < Fintype.card W`, and is therefore well-burnable.
3. **Star, double-star, and sharpness witnesses (`SimpleGraph.isWellBurnable_starGraph`, `SimpleGraph.isWellBurnable_doubleStar`, `SimpleGraph.not_burningNumber_sq_le_card_pathGraph_two`)**: star graphs and double stars are well-burnable, and `pathGraph 2` witnesses that `T.burningNumber ^ 2 ≤ Fintype.card W` fails in general even for 2-vertex caterpillars (`4 > 2`).

**Main declarations**

- `SimpleGraph.IsCaterpillar.exists_dist_le_of_card_le_sum`
- `SimpleGraph.IsCaterpillar.exists_iUnion_closedBallFinset_eq_univ_of_card_le_sum`
- `SimpleGraph.IsCaterpillar.exists_biUnion_closedBallFinset_eq_univ_of_card_le_sum`
- `SimpleGraph.IsCaterpillar.burningNumber_le_ceil_sqrt`
- `SimpleGraph.IsCaterpillar.burningNumber_sub_one_sq_lt_card`
- `SimpleGraph.IsCaterpillar.isWellBurnable`
- `SimpleGraph.isWellBurnable_starGraph`
- `SimpleGraph.isWellBurnable_doubleStar`
- `SimpleGraph.not_burningNumber_sq_le_card_pathGraph_two`

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Liu, Hu & Hu 2020](https://doi.org/10.1016/j.dam.2020.03.062), *Burning number of caterpillars*; [Bessy, Bonato, Janssen et al. 2017](https://doi.org/10.1016/j.dam.2017.09.012), *Bounds on the burning number*; [Bonato, Janssen & Roshanbin 2015](https://doi.org/10.1080/15427951.2015.1103339), *How to Burn a Graph*


### Classification of Finite Caterpillars as Parameterized Caterpillars

`PaperLib.Combinatorics.Caterpillar.Classification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Caterpillar/Classification.lean) · 2 public theorems · 0 definitions · 221 lines

This module proves the representation theorem for finite caterpillars on arbitrary finite vertex types (`SimpleGraph.IsCaterpillar.exists_iso_caterpillarGraph` and `SimpleGraph.isCaterpillar_iff_exists_iso_caterpillarGraph`): a finite simple graph `G` is a caterpillar (`SimpleGraph.IsCaterpillar`) if and only if there exist `r ≥ 1` and a pendant-leaf profile `p : Fin r → ℕ` such that `G` is isomorphic to `SimpleGraph.caterpillarGraph p`.

**Main declarations**

- `SimpleGraph.IsCaterpillar.exists_iso_caterpillarGraph`: every finite caterpillar `G` is isomorphic to `caterpillarGraph p` for some `1 ≤ r` and `p : Fin r → ℕ`.
- `SimpleGraph.isCaterpillar_iff_exists_iso_caterpillarGraph`: iff characterization of finite caterpillars as graphs isomorphic to `caterpillarGraph p` (`1 ≤ r`).

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Harary & Schwenk 1973](https://doi.org/10.1016/0012-365x(73)90067-8), *The number of caterpillars*; [Harary & Schwenk 1971](https://doi.org/10.1112/s0025579300008494), *Trees with Hamiltonian square*


### Small Trees and Dominating-Path Spanning Caterpillars

`PaperLib.Combinatorics.Caterpillar.DominatingPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Caterpillar/DominatingPath.lean) · 6 public theorems · 0 definitions · 313 lines

Reusable theory of small-tree caterpillar classification, seven-vertex sharpness, and dominating-path spanning caterpillars on canonical Mathlib `SimpleGraph` carriers, proved under standard Lean axioms:

1. **Small trees (`≤ 6` vertices) and sharpness at `7`**: every finite tree on at most `6` vertices is a caterpillar (`SimpleGraph.IsTree.isCaterpillar_of_natCard_le_six`, `SimpleGraph.IsTree.isCaterpillar_of_card_le_six`), whereas no non-caterpillar tree admits a spanning caterpillar subgraph (`SimpleGraph.IsTree.not_exists_isCaterpillar_le_of_not_isCaterpillar`), witnessed sharply at `7` vertices by the subdivided claw (`SimpleGraph.not_exists_isCaterpillar_le_subdividedClaw`).
2. **Dominating paths and spanning caterpillars**: on an arbitrary (not necessarily finite) vertex type `V`, any simple path `p` whose support dominates `G` extends by pendant-leaf attachment to a spanning caterpillar subgraph `T ≤ G` (`SimpleGraph.Walk.IsPath.exists_isCaterpillar_le`, `SimpleGraph.Walk.IsPath.exists_isSpanning_isCaterpillar`).

**Main declarations**

- `SimpleGraph.IsTree.isCaterpillar_of_natCard_le_six`: every finite tree with `Nat.card V ≤ 6` is a caterpillar.
- `SimpleGraph.IsTree.isCaterpillar_of_card_le_six`: every finite tree with `Fintype.card V ≤ 6` is a caterpillar.
- `SimpleGraph.IsTree.not_exists_isCaterpillar_le_of_not_isCaterpillar`: a non-caterpillar tree admits no spanning caterpillar subgraph `T ≤ G`.
- `SimpleGraph.not_exists_isCaterpillar_le_subdividedClaw`: the `7`-vertex subdivided claw admits no spanning caterpillar subgraph.
- `SimpleGraph.Walk.IsPath.exists_isCaterpillar_le`: any dominating simple path in `G` extends to a spanning caterpillar `T ≤ G` on arbitrary (not necessarily finite) vertex types.
- `SimpleGraph.Walk.IsPath.exists_isSpanning_isCaterpillar`: `SimpleGraph.Subgraph` formulation producing `H : G.Subgraph` with `H.IsSpanning` and `H.coe.IsCaterpillar`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Harary & Schwenk 1971](https://doi.org/10.1112/s0025579300008494), *Trees with Hamiltonian square*; [Harary & Schwenk 1973](https://doi.org/10.1016/0012-365x(73)90067-8), *The number of caterpillars*


### Structural, Tree, Independence, and Bipartition API for Double Brooms

`PaperLib.Combinatorics.Caterpillar.DoubleBroom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Caterpillar/DoubleBroom.lean) · 12 public theorems · 7 definitions · 642 lines

Reusable edge-count, tree, independence-number, and extremal bipartition theory for the canonical **double broom** `SimpleGraph.doubleBroom k a b` (`PaperLib.Combinatorics.ExtremalGraphTheory.DistanceExtremal`) on `Fin (k - 1) ⊕ Fin a ⊕ Fin b`: a central path on `k - 1` vertices (`0 — 1 — … — (k - 2)`) with `a` left pendant leaves attached to `0` and `b` right pendant leaves attached to `k - 2` (`2 ≤ k`).

**Main declarations**

- **Adjacency projections & decidability**: `SimpleGraph.doubleBroom_adj_inl_inl`, `SimpleGraph.doubleBroom_adj_inl_inr_inl`, `SimpleGraph.doubleBroom_adj_inr_inl_inl`, `SimpleGraph.doubleBroom_adj_inl_inr_inr`, `SimpleGraph.doubleBroom_adj_inr_inr_inl`, `SimpleGraph.not_doubleBroom_adj_inr_inr`, `SimpleGraph.instDecidableRelDoubleBroomAdj`.
- **Edge count & tree property (`2 ≤ k`)**: `SimpleGraph.ncard_edgeSet_doubleBroom`, `SimpleGraph.card_edgeFinset_doubleBroom`, `SimpleGraph.isTree_doubleBroom`.
- **Independence number & bipartition witness (`2 ≤ k`)**: `SimpleGraph.indepNum_doubleBroom`, `SimpleGraph.doubleBroom_bipartite_witness`, `SimpleGraph.card_edgeFinset_doubleBroom_8_5_3`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Harary & Schwenk 1973](https://doi.org/10.1016/0012-365x(73)90067-8), *The number of caterpillars*; [Bonato, Janssen & Roshanbin 2015](https://doi.org/10.1080/15427951.2015.1103339), *How to Burn a Graph*


### Parameterized Caterpillars

`PaperLib.Combinatorics.Caterpillar.Parameterized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Caterpillar/Parameterized.lean) · 53 public theorems · 4 definitions · 664 lines

Reusable Layer-3 construction and structural API for **parameterized caterpillars** $\mathrm{Cat}(p_0, \dots, p_{r-1})$ on canonical Mathlib `SimpleGraph` carriers: a spine path `pathGraph r` on `Fin r` with `p i` pendant leaves attached to each spine vertex `i : Fin r`. This unifies stars (`r = 1`), double stars (`r = 2`), uniform path coronas `P_r ∘ K̄_n` (`p` constant), and arbitrary finite caterpillars with prescribed leaf counts along the spine.

**Main declarations**

- **Construction & adjacency API**: `SimpleGraph.caterpillarGraph`, `SimpleGraph.caterpillarGraph_def`, `SimpleGraph.caterpillarGraph_adj_inl_inl`, `SimpleGraph.caterpillarGraph_adj_inl_inr`, `SimpleGraph.caterpillarGraph_adj_inr_inl`, `SimpleGraph.caterpillarGraph_adj_inr_inr`, `SimpleGraph.instDecidableRelCaterpillarGraphAdj`.
- **Degrees, leaves, and non-leaves**: `SimpleGraph.isLeaf_caterpillarGraph_inr`, `SimpleGraph.degree_caterpillarGraph_inr`, `SimpleGraph.degree_caterpillarGraph_inl`, `SimpleGraph.degree_caterpillarGraph_inl_of_eq_one`, `SimpleGraph.degree_caterpillarGraph_inl_of_endpoint`, `SimpleGraph.degree_caterpillarGraph_inl_of_interior`, `SimpleGraph.isLeaf_caterpillarGraph_inl_iff`, `SimpleGraph.isNonLeaf_caterpillarGraph_inl_iff`, `SimpleGraph.isNonLeaf_caterpillarGraph_inl`.
- **Connectivity, acyclicity, and caterpillar structure**: `SimpleGraph.connected_caterpillarGraph`, `SimpleGraph.isAcyclic_caterpillarGraph`, `SimpleGraph.isTree_caterpillarGraph`, `SimpleGraph.isCaterpillarForest_caterpillarGraph`, `SimpleGraph.isCaterpillar_caterpillarGraph`, `SimpleGraph.isCompleteCaterpillar_caterpillarGraph`.
- **Cardinalities, leaf/non-leaf counts, and spine degree sum**: `SimpleGraph.card_caterpillarGraph_vertex`, `SimpleGraph.card_edgeFinset_caterpillarGraph`, `SimpleGraph.ncard_edgeSet_caterpillarGraph`, `SimpleGraph.leafSet_caterpillarGraph`, `SimpleGraph.setOf_isNonLeaf_caterpillarGraph`, `SimpleGraph.leafNeighbors_caterpillarGraph_inl`, `SimpleGraph.ncard_leafNeighbors_caterpillarGraph_inl`, `SimpleGraph.ncard_leafSet_caterpillarGraph`, `SimpleGraph.ncard_isNonLeaf_caterpillarGraph`, `SimpleGraph.sum_degree_inl_caterpillarGraph`.
- **Bridges to stars, double stars, and coronas**: `SimpleGraph.caterpillarGraphOneIsoStarGraph`, `SimpleGraph.caterpillarGraphTwoIsoDoubleStar`, `SimpleGraph.caterpillarGraphConstIsoCoronaBot`.
- **Nontrivial positive, negative, and sharpness witnesses**: `SimpleGraph.exists_caterpillarGraph_adj_nontrivial`, `SimpleGraph.exists_not_caterpillarGraph_adj_nontrivial`, `SimpleGraph.isCompleteCaterpillar_caterpillarGraph_one_one`, `SimpleGraph.not_isCompleteCaterpillar_caterpillarGraph_one_zero`, `SimpleGraph.not_isCompleteCaterpillar_caterpillarGraph_one_zero_one`, `SimpleGraph.isLeaf_caterpillarGraph_one_one_inl`, `SimpleGraph.isLeaf_caterpillarGraph_zero_one_inl`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Harary & Schwenk 1973](https://doi.org/10.1016/0012-365x(73)90067-8), *The number of caterpillars*; [Frucht & Harary 1970](https://doi.org/10.1007/bf01844162), *On the corona of two graphs*


### Path-Cover Characterization and Spine Labelings of Caterpillars and Caterpillar Forests

`PaperLib.Combinatorics.Caterpillar.SpineLabeling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Caterpillar/SpineLabeling.lean) · 3 public theorems · 1 definitions · 453 lines

This module establishes the classical path-cover characterization of finite caterpillars and constructs canonical spine-and-leaf indexings for finite caterpillars and caterpillar forests:

1. **Path-cover characterization**:
- `SimpleGraph.isCaterpillar_iff_isTree_and_exists_path_edge_cover`: a finite simple graph is a caterpillar if and only if it is a tree admitting a path containing at least one endpoint of every edge.
2. **Spine-and-leaf indexings**:
- `SimpleGraph.IsCaterpillar.exists_spine_labeling`: every finite caterpillar admits a positive-length spine indexing (`1 ≤ m`, `0 ≤ idx v < m`) and Boolean leaf tag with injective spine indices and exact spine/leaf adjacency matching `G`.
- `SimpleGraph.IsCaterpillarForest.exists_spine_labeling`: every finite caterpillar forest admits a global spine-and-leaf indexing (`1 ≤ idx v` for all `v`) with injective spine indices and exact adjacency matching `G` across all components.

**Main declarations**

- `SimpleGraph.isCaterpillar_iff_isTree_and_exists_path_edge_cover`
- `SimpleGraph.IsCaterpillar.exists_spine_labeling`
- `SimpleGraph.IsCaterpillarForest.exists_spine_labeling`

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Harary & Schwenk 1971](https://doi.org/10.1112/s0025579300008494), *Trees with Hamiltonian square*; [Harary & Schwenk 1973](https://doi.org/10.1016/0012-365x(73)90067-8), *The number of caterpillars*


