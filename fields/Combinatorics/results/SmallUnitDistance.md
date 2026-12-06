# Small Unit Distance

Area `PaperLib.Combinatorics.SmallUnitDistance` of DeepMind's PaperLib: 7 modules, 395 public theorems, 80 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 71 | Ambient Unit-Distance Graphs, Realizability, and Extremal Edge Counts |
| `ChromaticOrder` | 58 | Minimum Order and Size of $k$-Chromatic Unit-Distance Graphs |
| `DenseColoring` | 51 | Everywhere-Dense Unit-Distance Colorings and Typical Minkowski Norms |
| `Matchstick` | 60 | Matchstick Graphs, Penny Graphs, and Harborth's Conjecture |
| `MoserSpindle` | 52 | Moser's Spindle and the Hadwiger–Nelson Chromatic Lower Bound |
| `PlanarObstruction` | 48 | Planar Forbidden Subgraphs, 3D Realizations, and Reiman's $K_{2,t}$-Free Bound |
| `SmallOrder` | 55 | Small-Order Combinatorial Bounds and Exact Planar Unit-Distance Counts ($n \le 7$) |

### Ambient Unit-Distance Graphs, Realizability, and Extremal Edge Counts

`PaperLib.Combinatorics.SmallUnitDistance.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SmallUnitDistance/Basic.lean) · 71 public theorems · 24 definitions · 1,014 lines

Flags: 1 formalization caveat

This module develops the foundational metric, functorial, product, chromatic, and extremal theory of unit-distance graph embeddings and finite point-set unit-distance counts on general metric spaces, normed additive commutative groups, and Euclidean spaces (`EuclideanSpace ℝ (Fin m)`):

1. **Ambient unit-distance graphs and weak/strict realizability**: `SimpleGraph.unitDistGraph`, `SimpleGraph.StrictUnitDistEmbedding`, `SimpleGraph.IsUnitDistRealizable`, and `SimpleGraph.IsStrictUnitDistRealizable`, extending `SimpleGraph.UnitDistEmbedding`.
2. **Copy/embedding correspondences, functoriality, products, and chromatic monotonicity**: `SimpleGraph.UnitDistEmbedding.equivCopy`, `SimpleGraph.StrictUnitDistEmbedding.equivEmbedding`, `SimpleGraph.isUnitDistRealizable_iff_isContained`, metric isometry pushforwards (`Isometry.unitDistGraphEmbedding`, `SimpleGraph.UnitDistEmbedding.mapIsometry`, `SimpleGraph.StrictUnitDistEmbedding.mapIsometry`), orthogonal `L²` Cartesian box products (`SimpleGraph.UnitDistEmbedding.boxProd`), normed-space prism translations (`SimpleGraph.UnitDistEmbedding.prism`), and chromatic monotonicity (`SimpleGraph.UnitDistEmbedding.chromaticNumber_le`, `SimpleGraph.IsUnitDistRealizable.chromaticNumber_le`).
3. **Finite point-set unit-distance counts and extremal unit-distance functions**: `SimpleGraph.unitDistCount`, `SimpleGraph.maxUnitDistances`, `SimpleGraph.euclideanMaxUnitDistances`, and `SimpleGraph.planarMaxUnitDistances`.
4. **Double counting, subgraph/point-set equivalence, monotonicity, and 1D exact formulas**: `SimpleGraph.two_mul_unitDistCount_eq_sum`, `SimpleGraph.maxUnitDistances_le_iff`, `SimpleGraph.exists_finset_card_eq_unitDistCount_eq`, `SimpleGraph.euclideanZeroPad`, `SimpleGraph.euclideanMaxUnitDistances_mono_dim`, `SimpleGraph.maxUnitDistances_mono`, `SimpleGraph.maxUnitDistances_real_of_pos`, `SimpleGraph.euclideanMaxUnitDistances_one_of_pos`, `SimpleGraph.chromaticNumber_unitDistGraph_real`, and one-dimensional separation witnesses.

**Main declarations**

- `SimpleGraph.unitDistGraph`, `SimpleGraph.StrictUnitDistEmbedding`, `SimpleGraph.IsUnitDistRealizable`, `SimpleGraph.IsStrictUnitDistRealizable`
- `SimpleGraph.UnitDistEmbedding.equivCopy`, `SimpleGraph.StrictUnitDistEmbedding.equivEmbedding`, `SimpleGraph.isUnitDistRealizable_iff_isContained`
- `Isometry.unitDistGraphEmbedding`, `SimpleGraph.UnitDistEmbedding.mapIsometry`, `SimpleGraph.StrictUnitDistEmbedding.mapIsometry`, `IsometryEquiv.isUnitDistRealizable_iff`, `IsometryEquiv.isStrictUnitDistRealizable_iff`, `SimpleGraph.UnitDistEmbedding.boxProd`, `SimpleGraph.UnitDistEmbedding.prism`, `SimpleGraph.UnitDistEmbedding.chromaticNumber_le`, `SimpleGraph.IsUnitDistRealizable.chromaticNumber_le`
- `SimpleGraph.unitDistCount`, `SimpleGraph.maxUnitDistances`, `SimpleGraph.euclideanMaxUnitDistances`, `SimpleGraph.planarMaxUnitDistances`
- `SimpleGraph.two_mul_unitDistCount_eq_sum`, `SimpleGraph.unitDistCount_le_choose_two`, `SimpleGraph.natCard_edgeSet_le_maxUnitDistances`, `SimpleGraph.card_edgeFinset_le_maxUnitDistances`, `SimpleGraph.maxUnitDistances_le_of_forall`, `SimpleGraph.maxUnitDistances_le_iff`, `SimpleGraph.exists_finset_card_eq_unitDistCount_eq`, `SimpleGraph.exists_strictUnitDistRealizable_natCard_edgeSet_eq`
- `IsometryEquiv.maxUnitDistances_eq`, `SimpleGraph.euclideanZeroPad`, `SimpleGraph.euclideanMaxUnitDistances_mono_dim`, `SimpleGraph.maxUnitDistances_le_succ_of_exists_finset`, `SimpleGraph.maxUnitDistances_mono`
- `SimpleGraph.unitDistCount_real_le`, `SimpleGraph.maxUnitDistances_real_of_pos`, `SimpleGraph.euclideanMaxUnitDistances_one_of_pos`, `SimpleGraph.chromaticNumber_unitDistGraph_real`, `SimpleGraph.exists_isStrictUnitDistRealizable_and_not_isUnitDistRealizable_real`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Unit-distance embeddings in normed and Euclidean spaces and extremal edge counts u_m(n). (71 declarations; Erdős 1946; Spencer, Szemerédi & Trotter 1984; Swanepoel 2008)

**Sources**: [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Erdős 1946](https://doi.org/10.2307/2305092), *On Sets of Distances of n Points*; [Spencer, Szemerédi & Trotter 1984](https://openalex.org/W170892534), *Unit distances in the Euclidean plane*; [Swanepoel 2008](https://doi.org/10.1007/s00454-008-9082-x), *Unit Distances and Diameters in Euclidean Spaces*


### Minimum Order and Size of $k$-Chromatic Unit-Distance Graphs

`PaperLib.Combinatorics.SmallUnitDistance.ChromaticOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SmallUnitDistance/ChromaticOrder.lean) · 58 public theorems · 2 definitions · 1,364 lines

Flags: 2 formalization caveats

This module introduces the extremal order and size functions $v_k(E)$ (`SimpleGraph.minChromaticUnitDistOrder`) and $e_k(E)$ (`SimpleGraph.minChromaticUnitDistSize`) for $k$-chromatic finite unit-distance graphs in a metric space `E`, establishes their structural, interpolation, monotonicity, isometric, and non-critical edge-deletion properties, proves that every $\{K_4, W_5\}$-free graph on at most `6` vertices (and every planar unit-distance graph on at most `6` vertices or at most `10` edges) is `3`-colorable, and determines the exact planar values $v_k(\mathbb{R}^2) = 0, 1, 2, 3, 7$ and $e_k(\mathbb{R}^2) = 0, 0, 1, 3, 11$ for $0 \le k \le 4$.

**Main declarations**

- `SimpleGraph.minChromaticUnitDistOrder`, `SimpleGraph.minChromaticUnitDistSize`
- `SimpleGraph.le_minChromaticUnitDistOrder_iff`, `SimpleGraph.le_minChromaticUnitDistSize_iff`, `SimpleGraph.minChromaticUnitDistOrder_le_natCard`, `SimpleGraph.minChromaticUnitDistSize_le_ncard_edgeSet`
- `exists_fin_isUnitDistRealizable_chromaticNumber_eq_of_minChromaticUnitDistOrder_eq_coe`, `exists_fin_isUnitDistRealizable_chromaticNumber_eq_of_minChromaticUnitDistSize_eq_coe`, `SimpleGraph.exists_minChromaticUnitDistSize_eq_coe_and_le_maxUnitDistances`
- `SimpleGraph.exists_induce_chromaticNumber_eq`, `SimpleGraph.minChromaticUnitDistOrder_le_natCard_of_not_colorable`, `SimpleGraph.minChromaticUnitDistSize_le_ncard_edgeSet_of_not_colorable`, `SimpleGraph.minChromaticUnitDistOrder_mono`, `SimpleGraph.minChromaticUnitDistSize_mono`
- `SimpleGraph.minChromaticUnitDistOrder_le_of_isometry`, `SimpleGraph.minChromaticUnitDistSize_le_of_isometry`, `IsometryEquiv.minChromaticUnitDistOrder_eq`, `IsometryEquiv.minChromaticUnitDistSize_eq`, `SimpleGraph.chromaticNumber_eq_of_le_of_not_colorable`, `SimpleGraph.IsUnitDistRealizable.minChromaticUnitDistSize_le_of_le_of_not_colorable`
- `SimpleGraph.colorable_three_of_card_le_six_of_k4_w5_free`, `SimpleGraph.colorable_three_of_ncard_edgeSet_le_ten_of_k4_w5_free`, `SimpleGraph.IsUnitDistRealizable.colorable_three_of_card_le_six`, `SimpleGraph.IsUnitDistRealizable.colorable_three_of_ncard_edgeSet_le_ten`
- `SimpleGraph.minChromaticUnitDistOrder_plane_zero`, `SimpleGraph.minChromaticUnitDistOrder_plane_one`, `SimpleGraph.minChromaticUnitDistOrder_plane_two`, `SimpleGraph.minChromaticUnitDistOrder_plane_three`, `SimpleGraph.minChromaticUnitDistOrder_plane_four`, `SimpleGraph.minChromaticUnitDistSize_plane_zero`, `SimpleGraph.minChromaticUnitDistSize_plane_one`, `SimpleGraph.minChromaticUnitDistSize_plane_two`, `SimpleGraph.minChromaticUnitDistSize_plane_three`, `SimpleGraph.minChromaticUnitDistSize_plane_four`, `SimpleGraph.minChromaticUnitDistOrder_of_rank_eq_two`, `SimpleGraph.minChromaticUnitDistSize_of_rank_eq_two`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Minimum order and edge size of k-chromatic unit-distance graphs. (58 declarations; Exoo & Ismailescu 2020; Erdős 1946; Swanepoel 2008)

**Sources**: [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Exoo & Ismailescu 2020](https://doi.org/10.1007/s00454-019-00058-1), *The Chromatic Number of the Plane is At Least 5: A New Proof*; [Erdős 1946](https://doi.org/10.2307/2305092), *On Sets of Distances of n Points*; [Swanepoel 2008](https://doi.org/10.1007/s00454-008-9082-x), *Unit Distances and Diameters in Euclidean Spaces*


### Everywhere-Dense Unit-Distance Colorings and Typical Minkowski Norms

`PaperLib.Combinatorics.SmallUnitDistance.DenseColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SmallUnitDistance/DenseColoring.lean) · 51 public theorems · 13 definitions · 944 lines

Flags: 1 formalization caveat · states conjecture(s)

This module develops the theory of everywhere-dense proper colorings of ambient unit-distance graphs on metric spaces and finite-dimensional Minkowski normed spaces:

1. **Ambient metric-space dense unit-distance coloring API**: `SimpleGraph.IsProperUnitColoring`, `SimpleGraph.IsEverywhereDenseColoring`, and `SimpleGraph.denseUnitChromaticNumber` ($\chi_{\mathrm{ed}}(E) \in \mathbb{N} \cup \{\infty\}$), together with coloring bridges to `SimpleGraph.unitDistGraph`, isometric and homeomorphic invariance, coordinatewise product density, the unconditional lower bound $\chi(\mathcal{U}(E)) \le \chi_{\mathrm{ed}}(E)$, and exact values on empty and subsingleton metric spaces.
2. **Separable cover-to-partition principle**: in any separable metric space whose nonempty open subsets are infinite, every finite cover by dense unit-distance-free sets refines to an everywhere-dense proper unit-distance coloring (`SimpleGraph.exists_proper_everywhereDense_coloring_of_dense_cover`, `SimpleGraph.denseUnitChromaticNumber_le_of_dense_cover`).
3. **Constructive everywhere-dense $2$-coloring of $\mathbb{R}$**: twisting the floor-parity coloring across $\mathbb{Q}$ and $\mathbb{R} \setminus \mathbb{Q}$ gives an explicit proper everywhere-dense $2$-coloring `SimpleGraph.realDenseTwoColoring` and proves `SimpleGraph.denseUnitChromaticNumber_real` ($\chi_{\mathrm{ed}}(\mathbb{R}) = 2$).
4. **Space of Minkowski norms on $\mathbb{R}^n$ and typical-norm conjecture**: `SimpleGraph.MinkowskiNorm` equipped with the uniform supremum metric on the closed $\ell_\infty$ unit ball, the associated normed vector space `SimpleGraph.MinkowskiSpace`, the $\ell_\infty$ witness `SimpleGraph.supMinkowskiNorm`, the canonical Baire-category open-conjecture predicates `SimpleGraph.TypicalNormDenseChromaticConjectureAt` and `SimpleGraph.TypicalNormDenseChromaticConjecture`, and unconditional proofs of the base cases $n = 0$ and $n = 1$ (`SimpleGraph.typicalNormDenseChromaticConjectureAt_zero`, `SimpleGraph.typicalNormDenseChromaticConjectureAt_one`).

**Main declarations**

- `SimpleGraph.IsProperUnitColoring`, `SimpleGraph.IsEverywhereDenseColoring`, `SimpleGraph.denseUnitChromaticNumber`
- `SimpleGraph.IsProperUnitColoring.toColoring`, `SimpleGraph.Coloring.isProperUnitColoring`, `Isometry.isProperUnitColoring_comp`, `SimpleGraph.IsProperUnitColoring.comp_equiv`, `Homeomorph.isEverywhereDenseColoring_comp_iff`, `SimpleGraph.IsEverywhereDenseColoring.comp_equiv`, `SimpleGraph.IsEverywhereDenseColoring.pi`
- `SimpleGraph.denseUnitChromaticNumber_le_of_coloring`, `SimpleGraph.le_denseUnitChromaticNumber_iff`, `IsometryEquiv.denseUnitChromaticNumber_eq`, `SimpleGraph.chromaticNumber_unitDistGraph_le_denseUnitChromaticNumber`, `SimpleGraph.denseUnitChromaticNumber_of_isEmpty`, `SimpleGraph.denseUnitChromaticNumber_of_subsingleton`
- `SimpleGraph.exists_proper_everywhereDense_coloring_of_dense_cover`, `SimpleGraph.denseUnitChromaticNumber_le_of_dense_cover`
- `SimpleGraph.realDenseTwoColoring`, `SimpleGraph.isProperUnitColoring_realDenseTwoColoring`, `SimpleGraph.isEverywhereDenseColoring_realDenseTwoColoring`, `SimpleGraph.denseUnitChromaticNumber_real`
- `SimpleGraph.MinkowskiNorm`, `SimpleGraph.MinkowskiSpace`, `SimpleGraph.supMinkowskiNorm`, `SimpleGraph.supMinkowskiSpaceIsometryEquiv`, `SimpleGraph.minkowskiSpaceOneIsometryEquiv`
- `SimpleGraph.TypicalNormDenseChromaticConjectureAt`, `SimpleGraph.TypicalNormDenseChromaticConjecture`, `SimpleGraph.typicalNormDenseChromaticConjectureAt_zero`, `SimpleGraph.typicalNormDenseChromaticConjectureAt_one`

**Literature-linked results**

- *conjecture, related* — Open conjecture extending typical-norm distance results to residual Minkowski dense and ordinary chromatic numbers equaling 2^n in fixed dimension n. (1 declaration; Alon, Bucić & Sauermann 2025; Chilakamarri 1991)
- *conjecture, related* — Open all-dimension conjecture that residual Minkowski norms satisfy both dense and ordinary unit-distance chromatic number 2^n. (1 declaration; Alon, Bucić & Sauermann 2025; Chilakamarri 1991)
- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Everywhere-dense proper unit-distance colorings and Minkowski norm chromatic numbers. (51 declarations; Alon, Bucić & Sauermann 2025; Chilakamarri 1991; Exoo & Ismailescu 2020)

**Sources**: [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon, Bucić & Sauermann 2025](https://doi.org/10.1007/s00039-025-00698-x), *Unit and Distinct Distances in Typical Norms*; [Chilakamarri 1991](https://doi.org/10.1007/bf00181411), *Unit-distance graphs in Minkowski metric spaces*; [Exoo & Ismailescu 2020](https://doi.org/10.1007/s00454-019-00058-1), *The Chromatic Number of the Plane is At Least 5: A New Proof*


### Matchstick Graphs, Penny Graphs, and Harborth's Conjecture

`PaperLib.Combinatorics.SmallUnitDistance.Matchstick` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SmallUnitDistance/Matchstick.lean) · 60 public theorems · 11 definitions · 646 lines

Flags: 1 formalization caveat · states conjecture(s)

This module formalizes planar straight-line unit-distance drawings (matchstick graphs) and unit-disk contact graphs (penny graphs) in `ℂ`, proves the packing theorem showing that every unit-disk packing automatically yields a planar matchstick drawing, realizes induced subgraphs of the triangular lattice as penny graphs, defines `SimpleGraph.maxMatchstickEdges`, evaluates it for `n ≤ 3` alongside $K_4$ and $K_{3,3}$ obstructions, and states Harborth's (1986) conjecture.

**Main declarations**

- `SimpleGraph.IsMatchstickDrawing`, `SimpleGraph.isMatchstickDrawing_iff_segment`, `SimpleGraph.IsMatchstickGraph`, `SimpleGraph.IsMatchstickDrawing.map_affineIsometry`, `SimpleGraph.IsMatchstickDrawing.comp_isometryEquiv`
- `SimpleGraph.IsPennyDrawing`, `SimpleGraph.isPennyDrawing_iff_packing`, `SimpleGraph.IsPennyGraph`, `SimpleGraph.triangularLatticeGraph_induce_isPennyGraph`
- `SimpleGraph.maxMatchstickEdges`, `SimpleGraph.maxMatchstickEdges_le_planarMaxUnitDistances`, `SimpleGraph.maxMatchstickEdges_zero`, `SimpleGraph.maxMatchstickEdges_one`, `SimpleGraph.maxMatchstickEdges_two`, `SimpleGraph.maxMatchstickEdges_three`, `SimpleGraph.not_isMatchstickGraph_completeGraph_fin4`, `SimpleGraph.not_isMatchstickGraph_completeBipartiteGraph_three_three`
- `SimpleGraph.HarborthMatchstickConjecture`, `SimpleGraph.harborthMatchstickConjecture_iff_floor`

**Literature-linked results**

- *conjecture, close match* — Open Harborth conjecture positing that maximum planar n-vertex matchstick edges equal 3n - ceil(sqrt(12n - 3)). (1 declaration; Harborth 1994)
- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Planar matchstick drawings, penny graphs, and extremal matchstick edge bounds. (60 declarations; Harborth 1994; Marchan, Ordaz, Ramos & Schmid 2013; Spencer, Szemerédi & Trotter 1984)

**Sources**: [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Harborth 1994](https://doi.org/10.1090/spec/011/29), *Match Sticks in the Plane*; [Marchan, Ordaz, Ramos & Schmid 2013](https://doi.org/10.1007/s00013-013-0590-4), *Some exact values of the Harborth constant and its plus-minus weighted analogue*; [Spencer, Szemerédi & Trotter 1984](https://openalex.org/W170892534), *Unit distances in the Euclidean plane*


### Moser's Spindle and the Hadwiger–Nelson Chromatic Lower Bound

`PaperLib.Combinatorics.SmallUnitDistance.MoserSpindle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SmallUnitDistance/MoserSpindle.lean) · 52 public theorems · 8 definitions · 903 lines

This module formalizes Moser's 7-vertex, 11-edge spindle graph (`SimpleGraph.moserSpindle`), establishes its combinatorial invariants and explicit strict planar unit-distance realization, and deduces the Moser–Hadwiger–Nelson chromatic lower bound `4 ≤ χ(unitDistGraph E)` for every real inner product space of cardinal dimension at least `2` (covering all Euclidean spaces `EuclideanSpace ℝ (Fin m)` with `m ≥ 2` as well as all infinite-dimensional real inner product spaces):

1. **Moser's spindle (`SimpleGraph.moserSpindle`)**: the simple graph on `Fin 7` formed by two shared-apex unit diamonds `{0, 1, 2, 3}` and `{0, 4, 5, 6}` joined by the bridge edge `{3, 6}`, equipped with its explicit symmetric irreflexive adjacency predicate and decidable adjacency instance (`SimpleGraph.instDecidableRelMoserSpindle`).
2. **Combinatorial invariants**: exact edge count `11` (`SimpleGraph.card_edgeFinset_moserSpindle`, `SimpleGraph.natCard_edgeSet_moserSpindle`), maximum degree `4` (`SimpleGraph.degree_moserSpindle_le_four`), forbidden subgraphs (`SimpleGraph.cliqueFree_four_moserSpindle`, `SimpleGraph.completeBipartiteGraph_two_three_free_moserSpindle`, `SimpleGraph.fiveWheelLikeFree_two_one_moserSpindle`), independence number `2` (`SimpleGraph.isIndepSet_moserSpindle_zero_three`, `SimpleGraph.IsIndepSet.ncard_le_two_moserSpindle`, `SimpleGraph.indepSetFree_three_moserSpindle`, `SimpleGraph.indepNum_moserSpindle`), and chromatic number `4` (`SimpleGraph.coloring_moserSpindle_eq_of_card_le_three`, `SimpleGraph.not_colorable_three_moserSpindle`, `SimpleGraph.moserSpindleColoringFour`, `SimpleGraph.colorable_four_moserSpindle`, `SimpleGraph.chromaticNumber_moserSpindle`).
3. **Strict planar unit-distance realization**: the orthogonal rotation `SimpleGraph.moserRotation` with `cos θ = 5 / 6` and `sin θ = √11 / 6`, the unrotated unit diamond `SimpleGraph.moserDiamondPoint`, the 7-point configuration `SimpleGraph.moserSpindlePoint`, its injectivity (`SimpleGraph.moserSpindlePoint_injective`), the exact unit-distance adjacency equivalence (`SimpleGraph.moserSpindle_adj_iff_dist_eq_one`), the bundled strict planar embedding (`SimpleGraph.moserSpindleStrictEmbeddingPlane`), and strict realizability in any 2-dimensional real inner product space (`SimpleGraph.isStrictUnitDistRealizable_moserSpindle_of_rank_eq_two`).
4. **Moser–Hadwiger–Nelson chromatic lower bound**: isometric embedding of `ℝ²` into any real inner product space with `2 ≤ Module.rank ℝ E` (`SimpleGraph.exists_linearIsometry_plane_of_two_le_rank`), strict realizability of Moser's spindle (`SimpleGraph.isStrictUnitDistRealizable_moserSpindle_of_two_le_rank`), failure of 3-colorability (`SimpleGraph.not_colorable_three_unitDistGraph_of_two_le_rank`), the lower bound `4 ≤ (unitDistGraph E).chromaticNumber` (`SimpleGraph.four_le_chromaticNumber_unitDistGraph_of_two_le_rank`), monochromatic unit-distance pairs under ≤ 3 colors (`SimpleGraph.exists_monochromatic_unit_dist_of_card_le_three`), concrete planar/Euclidean specializations, and the dimensional chromatic jump between `ℝ¹` and `ℝ²` (`SimpleGraph.chromaticNumber_unitDistGraph_dim_one_lt_dim_two`).

**Main declarations**

- `SimpleGraph.moserSpindle`, `SimpleGraph.instDecidableRelMoserSpindle`
- `SimpleGraph.card_edgeFinset_moserSpindle`, `SimpleGraph.natCard_edgeSet_moserSpindle`, `SimpleGraph.degree_moserSpindle_le_four`
- `SimpleGraph.cliqueFree_four_moserSpindle`, `SimpleGraph.completeBipartiteGraph_two_three_free_moserSpindle`, `SimpleGraph.fiveWheelLikeFree_two_one_moserSpindle`
- `SimpleGraph.isIndepSet_moserSpindle_zero_three`, `SimpleGraph.IsIndepSet.ncard_le_two_moserSpindle`, `SimpleGraph.indepSetFree_three_moserSpindle`, `SimpleGraph.indepNum_moserSpindle`
- `SimpleGraph.coloring_moserSpindle_eq_of_card_le_three`, `SimpleGraph.coloring_moserSpindle_fin_three_eq`, `SimpleGraph.not_colorable_three_moserSpindle`, `SimpleGraph.moserSpindleColoringFour`, `SimpleGraph.colorable_four_moserSpindle`, `SimpleGraph.chromaticNumber_moserSpindle`
- `SimpleGraph.moserRotation`, `SimpleGraph.moserDiamondPoint`, `SimpleGraph.moserSpindlePoint`, `SimpleGraph.moserSpindlePoint_injective`, `SimpleGraph.moserSpindle_adj_iff_dist_eq_one`, `SimpleGraph.moserSpindleStrictEmbeddingPlane`, `SimpleGraph.isStrictUnitDistRealizable_moserSpindle_plane`, `SimpleGraph.isUnitDistRealizable_moserSpindle_plane`, `SimpleGraph.isStrictUnitDistRealizable_moserSpindle_of_rank_eq_two`
- `SimpleGraph.exists_linearIsometry_plane_of_two_le_rank`, `SimpleGraph.isStrictUnitDistRealizable_moserSpindle_of_two_le_rank`, `SimpleGraph.not_colorable_three_unitDistGraph_of_two_le_rank`, `SimpleGraph.four_le_chromaticNumber_unitDistGraph_of_two_le_rank`, `SimpleGraph.exists_monochromatic_unit_dist_of_card_le_three`
- `SimpleGraph.not_colorable_three_unitDistGraph_plane`, `SimpleGraph.four_le_chromaticNumber_unitDistGraph_plane`, `SimpleGraph.four_le_chromaticNumber_unitDistGraph_euclidean`, `SimpleGraph.chromaticNumber_unitDistGraph_euclidean_one`, `SimpleGraph.chromaticNumber_unitDistGraph_dim_one_lt_dim_two`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Moser spindle construction, 7-vertex 4-chromatic planar unit-distance lower bound, and Lenz witnesses. (52 declarations; Exoo & Ismailescu 2020; Chilakamarri 1991; Shelah & Soifer 2003)

**Sources**: [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Exoo & Ismailescu 2020](https://doi.org/10.1007/s00454-019-00058-1), *The Chromatic Number of the Plane is At Least 5: A New Proof*; [Chilakamarri 1991](https://doi.org/10.1007/bf00181411), *Unit-distance graphs in Minkowski metric spaces*; [Shelah & Soifer 2003](https://doi.org/10.1016/s0097-3165(03)00102-x), *Axiom of choice and chromatic number of the plane*


### Planar Forbidden Subgraphs, 3D Realizations, and Reiman's $K_{2,t}$-Free Bound

`PaperLib.Combinatorics.SmallUnitDistance.PlanarObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SmallUnitDistance/PlanarObstruction.lean) · 48 public theorems · 16 definitions · 990 lines

This module develops the metric obstructions, forbidden-subgraph hierarchy ($K_4$, $K_{2,3}$, $W_5$), three-dimensional separation realizations in `ℝ³`, and Reiman's quadratic cherry and Kővári--Sós--Turán upper bounds for two-dimensional real inner product spaces (`Module.rank ℝ E = 2`) and finite simple graphs.

**Main declarations**

- `SimpleGraph.eq_of_unit_dist_two_centers`, `SimpleGraph.ncard_common_unit_sphere_le_two`, `SimpleGraph.eq_or_dist_eq_sqrt_three_of_shared_unit_base`, `SimpleGraph.dist_ne_one_of_shared_unit_base`, `SimpleGraph.not_exists_unit_five_wheel_points`
- `SimpleGraph.wheelFiveGraph`, `SimpleGraph.triangularDipyramidGraph`, `SimpleGraph.triangularDipyramidStrictEmbeddingFinThree`, `SimpleGraph.triangularDipyramidEmbeddingFinThree`, `SimpleGraph.wheelFiveStrictEmbeddingFinThree`
- `SimpleGraph.IsUnitDistRealizable.cliqueFree_four`, `SimpleGraph.IsUnitDistRealizable.completeBipartiteGraph_two_three_free`, `SimpleGraph.IsUnitDistRealizable.wheelFiveGraph_free`, `SimpleGraph.cliqueFree_four_wheelFiveGraph`, `SimpleGraph.completeBipartiteGraph_two_three_free_wheelFiveGraph`, `SimpleGraph.not_isUnitDistRealizable_wheelFiveGraph`
- `SimpleGraph.completeBipartiteGraph_two_free_iff`, `SimpleGraph.completeBipartiteGraph_two_free_iff_ncard_commonNeighbors`, `SimpleGraph.sum_degree_mul_sub_one_le_of_k2t_free`, `SimpleGraph.two_mul_card_edgeFinset_mul_sub_le_of_k2t_free`, `SimpleGraph.card_edgeFinset_le_reiman_of_k2t_free`, `SimpleGraph.extremalNumber_completeBipartiteGraph_two_le_reiman`, `SimpleGraph.maxUnitDistances_le_extremalNumber_k23`, `SimpleGraph.maxUnitDistances_le_reiman`, `SimpleGraph.reiman_three_le_asymp`, `SimpleGraph.planarMaxUnitDistances_le_reiman`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for K2,3 and wheel obstructions, common unit-circle intersections, and planar degree bounds. (48 declarations; Reiman 1958; Kővári, Sós & Turán 1954; Kaplan, Matoušek, Patáková & Sharir 2012)

**Sources**: [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Reiman 1958](https://doi.org/10.1007/bf02020254), *Über ein Problem von K. Zarankiewicz*; [Kővári, Sós & Turán 1954](https://doi.org/10.4064/cm-3-1-50-57), *On a problem of K. Zarankiewicz*; [Kaplan, Matoušek, Patáková & Sharir 2012](https://doi.org/10.1017/s0963548312000144), *Unit Distances in Three Dimensions*


### Small-Order Combinatorial Bounds and Exact Planar Unit-Distance Counts ($n \le 7$)

`PaperLib.Combinatorics.SmallUnitDistance.SmallOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SmallUnitDistance/SmallOrder.lean) · 55 public theorems · 6 definitions · 1,019 lines

This module establishes the sharp combinatorial edge bounds for $\{K_4, K_{2,3}, W_5\}$-free finite simple graphs on at most `7` vertices, constructs the centered-hexagonal planar configuration (`SimpleGraph.hexUnitPoint`, `SimpleGraph.wheelSixGraph`, `SimpleGraph.hexPrefixFinset`) and the non-isomorphic $3$-regular planar triangular prism realization (`SimpleGraph.prismThreeEmbeddingPlane`), and determines the exact extremal unit-distance numbers `u_E(n)` for `0 ≤ n ≤ 7` in `ℝ²` and in every two-dimensional real inner product space (`Module.rank ℝ E = 2`).

**Main declarations**

- `SimpleGraph.wheelFiveGraph_free_moserSpindle`
- `SimpleGraph.card_edgeFinset_induce_neighborFinset_le_three`, `SimpleGraph.card_edgeFinset_induce_neighborFinset_le_four`, `SimpleGraph.card_edgeFinset_le_five_of_card_eq_four`, `SimpleGraph.card_edgeFinset_le_seven_of_card_eq_five`, `SimpleGraph.card_edgeFinset_le_nine_of_card_eq_six`, `SimpleGraph.card_edgeFinset_le_twelve_of_card_eq_seven`
- `SimpleGraph.hexUnitPoint`, `SimpleGraph.hexUnitPoint_injective`, `SimpleGraph.wheelSixGraph`, `SimpleGraph.card_edgeFinset_wheelSixGraph`, `SimpleGraph.wheelSixGraph_adj_iff_dist_hexUnitPoint`, `SimpleGraph.wheelSixStrictEmbeddingPlane`, `SimpleGraph.chromaticNumber_wheelSixGraph`
- `SimpleGraph.hexPrefixFinset`, `SimpleGraph.card_hexPrefixFinset`
- `SimpleGraph.prismThreeEmbeddingPlane`, `SimpleGraph.isUnitDistRealizable_prism_three_plane`, `SimpleGraph.isRegularOfDegree_three_prism_three`, `SimpleGraph.natCard_edgeSet_prism_three`, `SimpleGraph.isEmpty_iso_prism_three_wheelSix_prefix_six`
- `SimpleGraph.maxUnitDistances_eq_planarMaxUnitDistances`, `SimpleGraph.maxUnitDistances_of_rank_eq_two`, `SimpleGraph.planarMaxUnitDistances_four_lt_euclideanMaxUnitDistances_three_four`, `SimpleGraph.planarMaxUnitDistances_five_lt_euclideanMaxUnitDistances_three_five`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Exact small-order planar unit-distance edge maxima u_2(n) on triangular-grid prefixes. (55 declarations; Reiman 1958; Kővári, Sós & Turán 1954; Kaplan, Matoušek, Patáková & Sharir 2012)

**Sources**: [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Reiman 1958](https://doi.org/10.1007/bf02020254), *Über ein Problem von K. Zarankiewicz*; [Kővári, Sós & Turán 1954](https://doi.org/10.4064/cm-3-1-50-57), *On a problem of K. Zarankiewicz*; [Kaplan, Matoušek, Patáková & Sharir 2012](https://doi.org/10.1017/s0963548312000144), *Unit Distances in Three Dimensions*


