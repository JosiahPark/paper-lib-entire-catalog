# Distance Spectrum

Area `PaperLib.Combinatorics.DistanceSpectrum` of DeepMind's PaperLib: 26 modules, 1,030 public theorems, 132 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Barbell` | 64 | Geodesic Distance Sums, Barbell Graphs, and Normalized Distance Laplacian Lower Bounds |
| `BaskoroObata` | 16 | Baskoro–Obata Complete-Graph Rigidity and Quadratic Embedding Functoriality |
| `BlockDeterminant` | 16 | Graham–Hoffman–Hosoya Formula and Block-Graph Distance Determinants |
| `BlockGraph` | 15 | Uniform Block Graphs, Isometric Blocks, and Leaf-Block Decompositions |
| `CofactorSum` | 35 | Matrix Cofactor Sums, Cut-Vertex Gluing, and Distance Polynomial Coefficients |
| `DAlpha` | 46 | The Distance $D_\alpha$-Matrix and $D_\alpha$-Spectral Radius |
| `Determinant` | 28 | Distance Matrix Determinants, Cut-Vertex Gluing, and Pendant Recurrences |
| `DiameterTwo` | 59 | Laplacian, Signless Laplacian, and Distance Laplacian Spectra at Diameter at Most Two |
| `EuclideanEmbedding` | 24 | Quadratic Embeddings, Schoenberg's Criterion, and Variational QEC Foundations |
| `Grafting` | 33 | Cut-Edge Contraction and Three-Way Cut-Vertex Graft Transformations |
| `Laplacian` | 61 | The Distance Laplacian Spectrum, Monotonicity, Multipartite Spectra, Twins, and Multiplicity |
| `MetricLaplacian` | 101 | Normalized Distance Laplacians of Finite Metric Spaces |
| `NormalizedLaplacian` | 93 | The Distance Normalized Laplacian, Variational Bounds, and Complete-Graph Rigidity |
| `PendantPaths` | 40 | Pendant-Path Grafting and the Liu–Lu Distance Signless Laplacian Inequality |
| `QuadraticEmbedding` | 38 | QEC Lagrange Multiplier Spectrum, Compressed Distance Operator, and Canonical Benchmarks |
| `Radius` | 23 | Distance Perron Eigenvectors, Transmission Bounds, and Diameter-Two Complements |
| `RealRooted` | 26 | Newton–Rolle Log-Concavity and Unimodality of Real-Rooted Polynomials |
| `Resolvent` | 26 | Matrix Neumann Series and the Graph Walk Resolvent |
| `SignlessLaplacian` | 75 | Vertex Transmissions, the Distance Signless Laplacian, and Perron–Frobenius Theory |
| `SpectralRadius` | 46 | Distance Spectral Radius, Wiener Bounds, Perron–Frobenius Theory, and Lin–Zhang Minimization |
| `StarDistancePeak` | 15 | Collins' Star Distance Peak Theorem and Small-Order Tree Verification |
| `Starlike` | 61 | Branch Vertices, Starlike Trees, Spider Graphs, and Tree Component Decompositions |
| `TransmissionRegular` | 8 | Transmission-Regular Graphs and Distance Eigenvalue Bounds |
| `TreeLaplacian` | 24 | Bapat's Laplacian–Distance Identity and Goubko's Bilinear Characterization of Trees |
| `TreePeakConjecture` | 42 | Normalized Tree Distance Coefficients and Peak Location Conjectures |
| `UnicyclicDeterminant` | 15 | Distance Matrix Determinants of Trees, Cycles, and Unicyclic Graphs |

### Geodesic Distance Sums, Barbell Graphs, and Normalized Distance Laplacian Lower Bounds

`PaperLib.Combinatorics.DistanceSpectrum.Barbell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/Barbell.lean) · 64 public theorems · 10 definitions · 1,397 lines

Flags: 1 formalization caveat · states conjecture(s)

This module provides reusable connected-graph diameter and geodesic distance-sum infrastructure together with canonical barbell graphs `SimpleGraph.barbellGraph` ($B(k_1, p, k_2)$) and clique–path–clique graphs `SimpleGraph.cliquePathClique` ($KPK_{n_1,n_2,n_3}$), establishing exact connectivity, isomorphism classification, metric lower/upper distance bounds, and the $\Omega(1/\sqrt{n})$ spectral-radius lower bound `2 - 16 / √n ≤ ρ(G)`.

**Main declarations**

- **Connected diameters & geodesic distance sums (`SimpleGraph`)**: `Connected.exists_walk_length_eq_diam`, `Connected.diam_le_card_sub_one`, `Connected.diam_pos`, `Connected.transmission_le_card_sub_one_mul_diam`, `Connected.transmission_le_card_mul_diam`, `dist_getVert_eq_sub_of_length_eq_dist`, `sum_dist_ge_of_subset_geodesic_support`, `sum_dist_ge_sq_div_eight_of_subset_geodesic_support`, `sum_dist_ge_ite_sq_div_eight_of_subset_geodesic_support`, `Connected.sum_dist_ge_sq_div_eight_of_subset_geodesic_support`, `Connected.sum_dist_ge_ite_sq_div_eight_of_subset_geodesic_support`.
- **Canonical barbell and clique–path–clique graphs (`SimpleGraph`)**: `barbellGraph`, `barbellGraph_def`, `barbellGraphSwapIso`, `connected_barbellGraph`, `barbellGraph_dist_inl_inr_inr_ge`, `two_sub_normDistLapSpectralRadius_barbellGraph_le`, `normDistLapSpectralRadius_barbellGraph_ge`, `cliquePathClique`, `cliquePathClique_def`, `connected_cliquePathClique`, `cliquePathCliqueIsoBarbellGraph`, `exists_connected_barbell_normDistLapSpectralRadius_ge`, and concrete benchmark witnesses.
- **Extremal spectral maximum & Reinhart's barbell conjecture (`SimpleGraph`)**: `connectedNormDistLapSpectralRadiusSet`, `maxNormDistLapSpectralRadius`, `two_sub_maxNormDistLapSpectralRadius_le`, `tendsto_maxNormDistLapSpectralRadius_atTop`, `maxNormDistLapSpectralRadius_two`, `exists_cliquePathClique_maxNormDistLapSpectralRadius_two`, `IsExtremalNormDistLap`, `exists_isExtremalNormDistLap`, `isExtremalNormDistLap_iff_forall`, `IsExtremalNormDistLap.iso_iff`, `ReinhartMaxBarbellConjecture`, `reinhartMaxBarbellConjecture_iff`.

**Literature-linked results**

- *theorem, close match* — Connectivity, isomorphism classification, geodesic distance-sum bounds, and asymptotic normalized distance Laplacian lower bounds on barbell and clique-path-clique graphs. (64 declarations; Reinhart 2021; Aouchiche & Hansen 2014; Chung 1997)
- *conjecture, exact match* — Canonical open conjecture of Reinhart that the maximum normalized distance Laplacian spectral radius over connected n-vertex graphs converges to 2 and is achieved by a clique-path-clique graph for all n ≥ 2. (1 declaration; Reinhart 2021; Aouchiche & Hansen 2014)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Reinhart 2021](https://doi.org/10.1515/spma-2020-0114), *The normalized distance Laplacian*; [Aouchiche & Hansen 2014](https://doi.org/10.1016/j.laa.2014.06.010), *Distance spectra of graphs: A survey*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*


### Baskoro–Obata Complete-Graph Rigidity and Quadratic Embedding Functoriality

`PaperLib.Combinatorics.DistanceSpectrum.BaskoroObata` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/BaskoroObata.lean) · 16 public theorems · 0 definitions · 284 lines

Building on `PaperLib.Combinatorics.DistanceSpectrum.QuadraticEmbedding` and `PaperLib.Combinatorics.DistanceSpectrum.EuclideanEmbedding`, this module establishes base-case evaluations of `SimpleGraph.qec` on subsingleton, empty, and complete graphs, functoriality of `SimpleGraph.IsQuadraticEmbedding` under graph isomorphisms and linear isometries together with bridges to `SimpleGraph.IsOfQEClass` and `G.qec ≤ 0`, injectivity of quadratic embeddings for connected graphs, and the Baskoro–Obata complete-graph lower bound and rigidity theorem (`-2 / 3 ≤ G.qec` and `-1 < G.qec` whenever `G ≠ ⊤`, hence `G.qec = -1 ↔ G = ⊤`) under standard Lean axioms.

**Main declarations**

- **Base-case QEC evaluations (`SimpleGraph`)**: `qec_eq_zero_of_subsingleton`, `qec_bot`, `qec_top`.
- **Quadratic-embedding functoriality & injectivity (`SimpleGraph`)**: `IsQuadraticEmbedding.comp_iso`, `IsQuadraticEmbedding.comp_linearIsometry`, `IsQuadraticEmbedding.isOfQEClass`, `IsQuadraticEmbedding.qec_nonpos`, `Connected.injective_of_isQuadraticEmbedding`.
- **Baskoro–Obata lower bound & complete-graph rigidity (`SimpleGraph`)**: `neg_one_le_qec`, `neg_two_div_three_le_qec_of_ne_top`, `neg_one_lt_qec_of_ne_top`, `qec_eq_neg_one_iff`.
- **Non-vacuity & sharpness witnesses (`SimpleGraph`)**: `qec_top_fin_three`, `qec_top_fin_one`, `not_qec_top_fin_one`, `not_injective_isQuadraticEmbedding_bot_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Functoriality of quadratic embeddings under graph isomorphisms and linear isometries, base-case evaluations, and Baskoro-Obata complete-graph rigidity for the quadratic embedding constant. (16 declarations; Baskoro & Obata 2021; Obata & Zakiyyah 2018; Schoenberg 1938)

**Sources**: [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Baskoro & Obata 2021](https://doi.org/10.5614/ejgta.2021.9.2.23), *Determining finite connected graphs along the quadratic embedding constants of paths*; [Obata & Zakiyyah 2018](https://doi.org/10.5614/ejgta.2018.6.1.4), *Distance matrices and quadratic embedding of graphs*; [Schoenberg 1938](https://doi.org/10.1090/s0002-9947-1938-1501980-0), *Metric spaces and positive definite functions*


### Graham–Hoffman–Hosoya Formula and Block-Graph Distance Determinants

`PaperLib.Combinatorics.DistanceSpectrum.BlockDeterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/BlockDeterminant.lean) · 16 public theorems · 2 definitions · 537 lines

This module establishes, under standard Lean axioms, leaf-block induction on finite connected simple graphs (`SimpleGraph.Connected.block_induction`), the Graham–Hoffman–Hosoya cofactor-sum and determinant formulas over arbitrary commutative rings (`SimpleGraph.Connected.distCofactorSum_eq_prod_blocks`, `SimpleGraph.Connected.distDet_eq_sum_blocks`), and the closed-form cofactor sum, signed distance determinant, strict zeroth-coefficient positivity, and nonsingularity of nontrivial finite block graphs (`SimpleGraph.IsBlockGraph.distCofactorSum_eq`, `SimpleGraph.IsBlockGraph.signed_distDet_eq`, `SimpleGraph.IsBlockGraph.distDet_ne_zero`).

**Main declarations**

- **Block induction & Graham–Hoffman–Hosoya (`SimpleGraph`)**: `Connected.block_induction`, `Connected.distCofactorSum_eq_prod_blocks`, `Connected.distDet_eq_sum_blocks`, `IsBlockGraph.distCofactorSum_eq_prod_blocks`, `IsBlockGraph.distDet_eq_sum_blocks`.
- **Block-graph closed forms & nonvanishing (`SimpleGraph`)**: `IsBlockGraph.two_le_card_of_mem_blockFinset`, `IsBlockGraph.sum_card_sub_one_blockFinset`, `IsBlockGraph.distCofactorSum_eq`, `IsBlockGraph.signed_distDet_eq`, `IsBlockGraph.signedDistCoeff_zero_pos`, `IsBlockGraph.distDet_ne_zero_of_charZero`, `IsBlockGraph.distDet_ne_zero`, `IsBlockGraph.distDet_int_ne_zero`.
- **Witnesses & sharpness (`SimpleGraph`)**: `isUniformBlockGraph_pathGraph_three`, `distDet_and_distCofactorSum_pathGraph_three`, `distDet_cycleGraph_four_eq_zero`.

**Literature-linked results**

- *theorem, exact match* — Leaf-block induction on connected graphs, the Graham-Hoffman-Hosoya cofactor-sum and distance-determinant formulas over commutative rings, and closed-form block-graph distance determinants. (16 declarations; Graham, Hoffman & Hosoya 1977; Bapat & Sivasubramanian 2011; Bapat, Kirkland & Neumann 2004)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Graham, Hoffman & Hosoya 1977](https://doi.org/10.1002/jgt.3190010116), *On the distance matrix of a directed graph*; [Bapat & Sivasubramanian 2011](https://doi.org/10.1080/03081087.2011.557374), *Inverse of the distance matrix of a block graph*; [Bapat, Kirkland & Neumann 2004](https://doi.org/10.1016/j.laa.2004.05.011), *On distance matrices and Laplacians*


### Uniform Block Graphs, Isometric Blocks, and Leaf-Block Decompositions

`PaperLib.Combinatorics.DistanceSpectrum.BlockGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/BlockGraph.lean) · 15 public theorems · 3 definitions · 416 lines

This module defines uniform block graphs (`SimpleGraph.IsUniformBlockGraph`) on top of the canonical `PaperLib.SimpleGraph.IsBlockGraph` predicate, proves under standard Lean axioms that every block of a simple graph is an isometric induced subgraph (`SimpleGraph.IsBlock.dist_induce_eq`), establishes the leaf-block cut-vertex decomposition for finite connected graphs with at least two blocks (`SimpleGraph.Connected.exists_leaf_isBlock_decomp`), and evaluates the distance characteristic polynomial, distance determinant, and distance cofactor sum of complete graphs (`⊤`).

**Main declarations**

- **Uniform block graphs (`SimpleGraph`)**: `IsUniformBlockGraph`, `isUniformBlockGraph_def`, `isUniformBlockGraph_iff`, `IsUniformBlockGraph.isBlockGraph`, `IsUniformBlockGraph.ncard_eq`, `Iso.isUniformBlockGraph_iff`, `IsTree.isUniformBlockGraph_two`, `isUniformBlockGraph_top`.
- **Finite block sets & leaf-block decomposition (`SimpleGraph`)**: `blockFinset`, `card_blockFinset_eq_blockCount`, `IsBlock.dist_induce_eq`, `Connected.exists_leaf_isBlock_decomp`.
- **Complete-graph distance invariants (`SimpleGraph`)**: `distCharpoly_top`, `distDet_top`, `distCofactorSum_top`.

**Literature-linked results**

- *theorem, close match* — Isometric embedding of blocks in simple graphs and leaf-block cut-vertex decompositions for finite connected graphs. (15 declarations; Bapat & Sivasubramanian 2011; Graham, Hoffman & Hosoya 1977; Bapat 2004)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Tutte 1966](https://doi.org/10.3138/9781487584863), *Connectivity in Graphs*; [Bapat & Sivasubramanian 2011](https://doi.org/10.1080/03081087.2011.557374), *Inverse of the distance matrix of a block graph*; [Graham, Hoffman & Hosoya 1977](https://doi.org/10.1002/jgt.3190010116), *On the distance matrix of a directed graph*; [Bapat 2004](https://doi.org/10.1016/j.laa.2004.06.017), *Distance matrix and Laplacian of a tree with attached graphs*


### Matrix Cofactor Sums, Cut-Vertex Gluing, and Distance Polynomial Coefficients

`PaperLib.Combinatorics.DistanceSpectrum.CofactorSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/CofactorSum.lean) · 35 public theorems · 11 definitions · 579 lines

This module develops, under standard Lean axioms, matrix cofactor sums, rank-one all-ones determinant updates, cut-vertex additive matrix gluing over arbitrary commutative rings, and the distance determinant, distance cofactor sum, monic distance characteristic polynomial, and signed distance characteristic coefficient sequence of finite simple graphs.

**Main declarations**

- **Matrix cofactor sums & cut-vertex gluing (`Matrix`)**: `cofactorSum`, `cofactorSum_transpose`, `cofactorSum_reindex`, `cofactorSum_subsingleton`, `det_add_smul_ones`, `det_add_ones`, `cofactorSum_eq_mul_of_cut_add`, `det_eq_add_mul_cofactorSum_of_cut_add`.
- **Distance polynomial invariants & coefficients (`SimpleGraph`)**: `distCofactorSum`, `distDet`, `distCharpoly`, `Iso.distCofactorSum_eq`, `Iso.distDet_eq`, `Iso.distCharpoly_eq`, `monic_distCharpoly`, `natDegree_distCharpoly`, `splits_distCharpoly_real`, `coeff_distCharpoly_card_sub_one`, `coeff_distCharpoly_zero`, `distDetCoeff`, `distDetCoeff_eq_coeff_det_sub_X`, `signedDistCoeff`, `signedDistCoeff_eq_neg_coeff`, `signedDistCoeff_zero_eq`, `signedDistCoeff_card_sub_one`, `signedDistCoeff_card`, `Iso.distDetCoeff_eq`, `Iso.signedDistCoeff_eq`, `signedDistCoeffSeq`, `Iso.signedDistCoeffSeq_eq`.

**Literature-linked results**

- *theorem, exact match* — All-ones rank-one determinant update formulas, cut-vertex additive matrix gluing over arbitrary commutative rings, and structural identities for distance polynomial coefficients. (35 declarations; Graham, Hoffman & Hosoya 1977; Graham & Lovász 1978; Bapat 2005)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Graham, Hoffman & Hosoya 1977](https://doi.org/10.1002/jgt.3190010116), *On the distance matrix of a directed graph*; [Graham & Lovász 1978](https://doi.org/10.1016/0001-8708(78)90005-1), *Distance matrix polynomials of trees*; [Aouchiche & Hansen 2014](https://doi.org/10.1016/j.laa.2014.06.010), *Distance spectra of graphs: A survey*; [Bapat 2005](https://doi.org/10.1016/j.laa.2005.02.022), *Determinant of the distance matrix of a tree with matrix weights*


### The Distance $D_\alpha$-Matrix and $D_\alpha$-Spectral Radius

`PaperLib.Combinatorics.DistanceSpectrum.DAlpha` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/DAlpha.lean) · 46 public theorems · 3 definitions · 808 lines

Flags: 1 formalization caveat

This module develops the generalized distance matrix `SimpleGraph.distAlphaMatrix` (`D_α(G) = α • Tr(G) + (1 - α) • D(G)` for `α : ℝ`, primarily `α ∈ [0, 1]`) of a finite simple graph `G`, together with its real spectral radius `SimpleGraph.distAlphaSpectralRadius` (`ρ_α(G)`), specializations at `α = 0` (`D(G)`, `λ_1(G)`), `α = 1/2` (`(1/2) D^Q(G)`, `μ_1(G) / 2`), and `α = 1` (`Tr(G)`, `Tr_max(G)`), quadratic-form and Rayleigh bounds for `α ∈ [0, 1]`, irreducibility and unique strictly positive unit Perron eigenvector `SimpleGraph.Connected.distAlphaPerronVec` for `0 ≤ α < 1`, and concrete `[Nontrivial]` and `α = 1` sharpness witnesses.

**Main declarations**

- **Matrix & basic API (`SimpleGraph`)**: `distAlphaMatrix`, `distAlphaMatrix_def`, `distAlphaMatrix_apply_eq`, `distAlphaMatrix_apply_ne`, `distAlphaMatrix_zero`, `distAlphaMatrix_half`, `distAlphaMatrix_one`, `distAlphaMatrix_bot`, `isSymm_distAlphaMatrix`, `isHermitian_distAlphaMatrix`, `distAlphaMatrix_nonneg`, `Iso.reindex_distAlphaMatrix`, `distAlphaMatrix_mulVec_apply`, `dotProduct_distAlphaMatrix_mulVec`, `dotProduct_sub_distAlphaMatrix_mulVec`.
- **Spectral radius & Rayleigh theory (`SimpleGraph`)**: `distAlphaSpectralRadius`, `distAlphaSpectralRadius_def`, `distAlphaSpectralRadius_nonneg`, `distAlphaSpectralRadius_isEmpty`, `distAlphaSpectralRadius_bot`, `distAlphaSpectralRadius_subsingleton`, `distAlphaSpectralRadius_zero`, `distAlphaSpectralRadius_half`, `distAlphaSpectralRadius_one`, `distAlphaSpectralRadius_eq_maxEigenvalue`, `distAlphaSpectralRadius_dotProduct_mulVec_le`, `le_distAlphaSpectralRadius_of_dotProduct_mulVec`, `mulVec_eq_distAlphaSpectralRadius_smul_of_dotProduct`, `sub_distAlphaSpectralRadius_ge_dotProduct`, `distAlphaSpectralRadius_lt_of_dotProduct_sub_pos`, `sub_distAlphaMatrix_mulVec_eq_zero_of_spectralRadius_eq`, `Iso.distAlphaSpectralRadius_eq`.
- **Irreducibility & Perron vector (`SimpleGraph`)**: `Connected.isIrreducible_distAlphaMatrix`, `Connected.existsUnique_pos_unit_eigenvector_distAlphaSpectralRadius`, `Connected.distAlphaPerronVec`, `Connected.distAlphaPerronVec_pos`, `Connected.distAlphaPerronVec_dotProduct_self`, `Connected.distAlphaMatrix_mulVec_perronVec`, `Connected.distAlphaSpectralRadius_mul_perronVec`, `Connected.eq_distAlphaPerronVec`, `Connected.distAlphaPerronVec_comp_iso`, `Connected.distAlphaPerronVec_comp_aut`.
- **Bounds & concrete witnesses (`SimpleGraph`)**: `distAlphaSpectralRadius_top`, `distAlphaSpectralRadius_le_maxTransmission`, `distAlphaSpectralRadius_top_fin_three`, `not_distAlphaSpectralRadius_pos_fin_one`, `not_forall_pos_eigenvector_distAlphaMatrix_one_pathGraph_three`.

**Literature-linked results**

- *theorem, exact match* — Specializations of D_α(G) at α = 0, 1/2, and 1, quadratic form and monotonicity bounds, row-sum inequalities, and Perron-Frobenius properties of ρ_α(G). (46 declarations; Cui, He & Tian 2018; Nikiforov 2017; Xing, Zhou & Li 2013)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Cui, He & Tian 2018](https://doi.org/10.1016/j.laa.2018.10.014), *The generalized distance matrix*; [Nikiforov 2017](https://doi.org/10.2298/aadm1701081n), *Merging the A- and Q-spectral theories*; [Aouchiche & Hansen 2014](https://doi.org/10.1016/j.laa.2014.06.010), *Distance spectra of graphs: A survey*; [Xing, Zhou & Li 2013](https://doi.org/10.1080/03081087.2013.828720), *On the distance signless Laplacian spectral radius of graphs*


### Distance Matrix Determinants, Cut-Vertex Gluing, and Pendant Recurrences

`PaperLib.Combinatorics.DistanceSpectrum.Determinant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/Determinant.lean) · 28 public theorems · 6 definitions · 1,432 lines

This module develops the determinant theory of graph distance matrices `SimpleGraph.distanceMatrix` under cut-vertex wedge gluings, bridge-to-pendant reductions, pendant-vertex attachments, pendant-path recurrences, and four-row linear relations.

**Main declarations**

- **Cut-vertex wedge gluing (`SimpleGraph`)**: `wedgeGraph`, `wedgeGraph_def`, `wedgeGraph_adj_inl_inl`, `wedgeGraph_adj_inr_inr`, `wedgeGraph_adj_inl_inr`, `wedgeGraph_adj_inr_inl`, `instDecidableRelWedgeGraphAdj`, `wedgeGraphInlEmb`, `wedgeGraphInlEmb_apply`, `wedgeGraphInrEmb`, `wedgeGraphInrEmb_apply_self`, `wedgeGraphInrEmb_apply_ne`, `Connected.wedgeGraph`, `card_edgeFinset_wedgeGraph`, `Connected.dist_wedgeGraph_inl_inl`, `Connected.dist_wedgeGraph_inr_inr`, `Connected.dist_wedgeGraph_inl_inr`, `Connected.dist_wedgeGraph_inr_inl`.
- **Bridge-join connectedness and distances (`SimpleGraph`)**: `Connected.bridgeJoin`, `card_edgeFinset_bridgeJoin`, `Connected.dist_bridgeJoin_inl_inl`, `Connected.dist_bridgeJoin_inr_inr`, `Connected.dist_bridgeJoin_inl_inr`, `Connected.dist_bridgeJoin_inr_inl`.
- **Distance-matrix determinant transformations (`SimpleGraph`)**: `Iso.det_distanceMatrix_eq`, `det_distanceMatrix_attachPendantPaths_one_eq`, `det_distanceMatrix_attachPendantPaths_one_indep`, `det_distanceMatrix_bridgeJoin_eq`, `det_distanceMatrix_attachPendantPaths_add_two`, `det_fromBlocks_wedge_zero`, `det_fromBlocks_wedge_pendant`, `det_eq_zero_of_four_rows_relation`.

**Literature-linked results**

- *theorem, close match* — Metric decomposition formulas for wedge and bridge-join graphs, bridge-to-pendant reductions, pendant-vertex determinant formulas, and pendant-path four-row recurrences. (28 declarations; Graham, Hoffman & Hosoya 1977; Bapat, Kirkland & Neumann 2004; Bapat 2004)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Graham, Hoffman & Hosoya 1977](https://doi.org/10.1002/jgt.3190010116), *On the distance matrix of a directed graph*; [Bapat, Kirkland & Neumann 2004](https://doi.org/10.1016/j.laa.2004.05.011), *On distance matrices and Laplacians*; [Bapat 2004](https://doi.org/10.1016/j.laa.2004.06.017), *Distance matrix and Laplacian of a tree with attached graphs*


### Laplacian, Signless Laplacian, and Distance Laplacian Spectra at Diameter at Most Two

`PaperLib.Combinatorics.DistanceSpectrum.DiameterTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/DiameterTwo.lean) · 59 public theorems · 7 definitions · 845 lines

This module develops Laplacian, signless Laplacian, and distance Laplacian spectrum multisets, eigenspaces, and integrality predicates for finite simple graphs, Nikiforov's $A_\alpha$-specializations, and the Aouchiche–Hansen distance Laplacian spectral theory for connected graphs of diameter at most two, with explicit witnesses on `pathGraph 3` and sharpness counterexamples on `pathGraph 4`.

**Main declarations**

- **Spectra, integrality & Nikiforov identities (`SimpleGraph`)**: `Iso.reindex_lapMatrix`, `lapSpectrum`, `signlessLapSpectrum`, `distLapSpectrum`, `IsLaplacianIntegral`, `IsDistLapIntegral`, `lapEigenspace`, `distLapEigenspace`, `convexAdjSpectrum_zero_eq_spectrumMultiset`, `signlessLapSpectrum_eq_map_two_mul_convexAdjSpectrum_half`, `sub_convexAdjMatrix_div_eq_lapMatrix`.
- **Aouchiche–Hansen diameter `≤ 2` theory (`SimpleGraph`)**: `eigenvalues₀_lapMatrix_le_card`, `Connected.distanceMatrix_eq_of_diam_le_two`, `Connected.transmission_eq_of_diam_le_two`, `Connected.distLapMatrix_eq_of_diam_le_two`, `Connected.lapEigenspace_zero_eq_span_one`, `Connected.distLapEigenspace_zero_eq_span_one`, `Connected.lapEigenspace_eq_distLapEigenspace_of_diam_le_two`, `Connected.distLapSpectrum_eq_of_diam_le_two`, `Connected.eigenvalues₀_distLapMatrix_of_diam_le_two`, `Connected.isDistLapIntegral_iff_isLaplacianIntegral_of_diam_le_two`.
- **Witnesses (`SimpleGraph`)**: `diam_pathGraph_three`, `lapSpectrum_pathGraph_three`, `distLapSpectrum_pathGraph_three`, `isLaplacianIntegral_pathGraph_three`, `isDistLapIntegral_pathGraph_three`, `lapEigenspace_three_ne_distLapEigenspace_five_pathGraph_three`, `lapEigenspace_six_ne_distLapEigenspace_zero_pathGraph_three`, `trace_distLapMatrix_pathGraph_four`, `distLapMatrix_pathGraph_four_ne`, `distLapSpectrum_pathGraph_four_ne`.

**Literature-linked results**

- *theorem, exact match* — Nikiforov A_α-recovery identities and Aouchiche-Hansen linear relations linking the distance Laplacian spectrum to the Laplacian spectrum for connected graphs of diameter at most two. (59 declarations; Aouchiche & Hansen 2013; Cvetković, Rowlinson & Simić 2007; Nikiforov 2017)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Aouchiche & Hansen 2013](https://doi.org/10.1016/j.laa.2013.02.030), *Two Laplacians for the distance matrix of a graph*; [Cvetković, Rowlinson & Simić 2007](https://doi.org/10.1016/j.laa.2007.01.009), *Signless Laplacians of finite graphs*; [Nikiforov 2017](https://doi.org/10.2298/aadm1701081n), *Merging the A- and Q-spectral theories*


### Quadratic Embeddings, Schoenberg's Criterion, and Variational QEC Foundations

`PaperLib.Combinatorics.DistanceSpectrum.EuclideanEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/EuclideanEmbedding.lean) · 24 public theorems · 5 definitions · 494 lines

Flags: 1 formalization caveat

Quadratic embeddings of simple graphs into real seminormed and Hilbert spaces, the QE class `SimpleGraph.IsOfQEClass`, the codimension-two unit zero-sum sphere `SimpleGraph.qecSphere`, and the Obata–Zakiyyah quadratic embedding constant `SimpleGraph.qec` (`QEC(G)`), building on `SimpleGraph.distanceMatrix` and `TauCeti.IsConditionallyNegDef`.

**Main declarations**

- **Quadratic embeddings & QE class (`SimpleGraph`)**: `IsQuadraticEmbedding`, `isQuadraticEmbedding_def`, `isQuadraticEmbedding_iff`, `IsOfQEClass`, `isOfQEClass_def`.
- **Unit zero-sum sphere & `qec` (`SimpleGraph`)**: `qecSphere`, `qecSphere_def`, `mem_qecSphere_iff`, `nonempty_qecSphere`, `isCompact_qecSphere`, `qec`, `qec_def`, `isGreatest_image_qecSphere`, `exists_mem_qecSphere_eq_qec`, `le_qec_of_mem_qecSphere`, `dotProduct_distanceMatrix_le_qec_mul_sum_sq`, `qec_le_iff`.
- **Schoenberg's equivalence (`SimpleGraph`)**: `IsQuadraticEmbedding.isConditionallyNegDef_distanceMatrix`, `isConditionallyNegDef_distanceMatrix_iff_forall_zero_sum`, `exists_euclideanSpace_isQuadraticEmbedding_of_isConditionallyNegDef`, `isOfQEClass_iff_exists_euclideanSpace`, `isOfQEClass_iff_isConditionallyNegDef_distanceMatrix`, `isConditionallyNegDef_distanceMatrix_iff_qec_le_zero`, `isOfQEClass_iff_qec_le_zero`.
- **Invariance, monotonicity & edge bound (`SimpleGraph`)**: `Iso.qec_eq`, `Iso.isOfQEClass_iff`, `qec_le_of_dist_eq`, `Connected.neg_one_le_qec`.

**Literature-linked results**

- *theorem, exact match* — Schoenberg's characterization of quadratic embeddability via conditional negative definiteness and variational foundations for QEC(G). (24 declarations; Schoenberg 1935; Schoenberg 1937; Schoenberg 1938; Obata & Zakiyyah 2018)

**Sources**: [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Schoenberg 1935](https://doi.org/10.2307/1968654), *Remarks to Maurice Fréchet's article "Sur la définition axiomatique d'une classe d'espaces distanciés vectoriellement applicable sur l'espace de Hilbert"*; [Schoenberg 1937](https://doi.org/10.2307/1968835), *On certain metric spaces arising from Euclidean spaces by a change of metric and their imbedding in Hilbert space*; [Obata & Zakiyyah 2018](https://doi.org/10.5614/ejgta.2018.6.1.4), *Distance matrices and quadratic embedding of graphs*; [Schoenberg 1938](https://doi.org/10.1090/s0002-9947-1938-1501980-0), *Metric spaces and positive definite functions*


### Cut-Edge Contraction and Three-Way Cut-Vertex Graft Transformations

`PaperLib.Combinatorics.DistanceSpectrum.Grafting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/Grafting.lean) · 33 public theorems · 4 definitions · 1,175 lines

This module develops two spectral grafting operations for `SimpleGraph.distSignlessLapSpectralRadius` (`ρ_Q`):

1. **Cut-edge `C`-transformation** (`SimpleGraph.cutEdgeCTransform`): move every neighbor `w ≠ u` of `v` onto `u` while keeping `uv`. When `s(u, v)` is a bridge of a connected graph `G`, `v` becomes a leaf adjacent only to `u`, connectivity and tree structure are preserved, and `ρ_Q(G.cutEdgeCTransform u v) < ρ_Q(G)` when `v` is not a leaf and `u` has a leaf neighbor `z`.
2. **Three-way cut-vertex grafting** (`SimpleGraph.IsCutVertexDecomp`, `SimpleGraph.cutVertexGraft`): for `G` decomposed at `v₀` into nonempty pairwise disjoint branches `V₁, V₂, V₃` with no cross-edges, moving `V₃` from `v₀` to `u ∈ V₂` preserves connectivity and tree structure, and strictly increases `ρ_Q` whenever the Perron quadratic sum over `V₃ × insert v₀ V₁` dominates that over `V₃ × insert v₀ V₂` (hence for at least one of any `u₁ ∈ V₁`, `u₂ ∈ V₂`).

**Main declarations**

- **Cut-edge `C`-transformation (`SimpleGraph`)**: `walk_mem_support_of_cut_boundary`, `cutEdgeCTransform`, `cutEdgeCTransform_def`, `cutEdgeCTransform_adj`, `cutEdgeCTransform_self`, `cutEdgeCTransform_adj_right_iff`, `isLeaf_cutEdgeCTransform`, `Connected.cutEdgeCTransform`, `IsTree.cutEdgeCTransform`, `Connected.dist_cutEdgeCTransform_of_mem_left`, `Connected.dist_cutEdgeCTransform_of_mem_right`, `Connected.dist_cutEdgeCTransform_left_right_add_one`, `Connected.dist_cutEdgeCTransform_right_self`, `Connected.dist_cutEdgeCTransform_left_self`, `Connected.distSignlessLapSpectralRadius_cutEdgeCTransform_lt`, `IsTree.distSignlessLapSpectralRadius_cutEdgeCTransform_lt`.
- **Three-way cut-vertex graft (`SimpleGraph`)**: `IsCutVertexDecomp`, `isCutVertexDecomp_def`, `isCutVertexDecomp_iff`, `IsCutVertexDecomp.symm`, `cutVertexGraft`, `cutVertexGraft_def`, `cutVertexGraft_adj`, `cutVertexGraft_self`, `IsCutVertexDecomp.connected_cutVertexGraft`, `IsTree.cutVertexGraft`, `IsCutVertexDecomp.dist_cutVertexGraft_of_notMem`, `IsCutVertexDecomp.dist_cutVertexGraft_of_mem_third`, `IsCutVertexDecomp.dist_cutVertexGraft_third_first`, `IsCutVertexDecomp.dist_cutVertexGraft_third_second_ge`, `IsCutVertexDecomp.distSignlessLapSpectralRadius_lt_cutVertexGraft`, `IsCutVertexDecomp.distSignlessLapSpectralRadius_lt_cutVertexGraft_or`.
- **Concrete `[Nontrivial]` witnesses**: `distSignlessLapSpectralRadius_cutEdgeCTransform_pathGraph_four_lt`, `not_distSignlessLapSpectralRadius_cutEdgeCTransform_pathGraph_three_lt`, `exists_isCutVertexDecomp_fin_four`, `not_isCutVertexDecomp_completeGraph_fin_four`.

**Literature-linked results**

- *theorem, exact match* — Connectivity and tree preservation under cut-edge C-transformations and cut-vertex grafts, together with strict monotonicity inequalities for the distance signless Laplacian spectral radius. (33 declarations; Lin & Zhou 2016; Yu, Wu, Zhang & Shu 2011; Yu, Jia, Zhang & Shu 2011)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Lin & Zhou 2016](https://doi.org/10.1016/j.laa.2016.04.020), *The effect of graft transformations on distance signless Laplacian spectral radius*; [Yu, Wu, Zhang & Shu 2011](https://doi.org/10.1016/j.disc.2011.05.040), *Some graft transformations and its application on a distance spectrum*; [Xing, Zhou & Li 2013](https://doi.org/10.1080/03081087.2013.828720), *On the distance signless Laplacian spectral radius of graphs*; [Yu, Jia, Zhang & Shu 2011](https://doi.org/10.1016/j.aml.2011.09.007), *Some graft transformations and its applications on the distance spectral radius of a graph*


### The Distance Laplacian Spectrum, Monotonicity, Multipartite Spectra, Twins, and Multiplicity

`PaperLib.Combinatorics.DistanceSpectrum.Laplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/Laplacian.lean) · 61 public theorems · 6 definitions · 1,196 lines

This module develops the real spectral theory of the distance Laplacian matrix `SimpleGraph.distLapMatrix` (`D^L(G) = \mathrm{Tr}(G) - D(G)`) of a finite simple graph `G`: decreasingly ordered eigenvalues `SimpleGraph.distLapEigenvalue` (`\partial_i^L(G)`), spectral radius `SimpleGraph.distLapSpectralRadius`, eigenvalue interval counts `SimpleGraph.distLapEigenvalueCount`, and eigenvalue multiplicities `SimpleGraph.distLapMultiplicity` with an exact eigenspace dimension bridge.

**Main declarations**

- **Core distance Laplacian spectrum & multiplicity (`SimpleGraph`)**: `dotProduct_distLapMatrix_mulVec_nonneg`, `posSemidef_distLapMatrix`, `distLapMatrix_mulVec_ones`, `sum_distLapMatrix_mulVec_eq_zero`, `Connected.distLapMatrix_mulVec_eq_zero_iff`, `distLapEigenvalue` (`_def`, `_antitone`, `_nonneg`, `_last`, `sum_distLapEigenvalue_eq_sum_transmission`), `distLapSpectralRadius` (`_def`, `_nonneg`, `_isEmpty`, `_bot`, `_eq_distLapEigenvalue_zero`, `_eq_if_nonempty`, `_eq_maxEigenvalue`), `distLapEigenvalue_le_distLapSpectralRadius`, `dotProduct_distLapMatrix_mulVec_div_le_distLapSpectralRadius`, `dotProduct_distLapMatrix_mulVec_le_distLapSpectralRadius_mul`, `le_distLapSpectralRadius_of_dotProduct_mulVec`, `distLapEigenvalueCount` (`_def`, `_mono`, `_Ico_add_Icc`), `le_distLapEigenvalue_of_lt_count_Ici`, `distLapEigenvalue_le_of_count_Ioi_le`, `distLapMultiplicity` (`_def`, `_le_distLapEigenvalueCount`, `finrank_ker_distLapMatrix_sub_smul`, `finrank_le_distLapMultiplicity_of_mulVec_eq_smul`), `Iso.distLapEigenvalue_eq`, `Iso.distLapSpectralRadius_eq`, `Iso.distLapEigenvalueCount_eq`, `Iso.distLapMultiplicity_eq`.
- **Spanning-subgraph & edge-deletion monotonicity (`SimpleGraph`)**: `Connected.distLapEigenvalue_le_of_le`, `Connected.distLapSpectralRadius_le_of_le`, `Connected.distLapEigenvalue_le_deleteEdges`, `Connected.distLapSpectralRadius_le_deleteEdges`.
- **Complement component multiplicity of `|V|` (`SimpleGraph`)**: `two_mul_dotProduct_distLapMatrix_sub_card_mul`, `Connected.card_mul_dotProduct_le_dotProduct_distLapMatrix_mulVec`, `Connected.card_le_distLapEigenvalue_of_lt_last`, `Connected.distLapMultiplicity_card_eq_natCard_compl_components_sub_one`, `Connected.distLapMultiplicity_card_eq_compl_components_sub_one`.
- **Clique twins, independent twins, multipartite spectra & benchmarks (`SimpleGraph`)**: `transmission_eq_of_isClique_twins`, `card_sub_one_le_distLapMultiplicity_of_isClique_twins`, `transmission_eq_of_isClique_neighborFinset`, `card_sub_one_le_distLapMultiplicity_of_isClique_neighborFinset`, `Connected.dist_eq_two_of_isIndepSet_twins`, `transmission_eq_of_isIndepSet_twins`, `Connected.card_sub_one_le_distLapMultiplicity_of_isIndepSet_twins`, `Connected.card_sub_one_le_distLapMultiplicity_of_isIndepSet_neighborFinset`, `connected_completeMultipartiteGraphFin`, `connected_completeMultipartiteGraphFin_iff`, `dist_completeMultipartiteGraphFin`, `transmission_completeMultipartiteGraphFin`, `map_distLapEigenvalue_completeMultipartiteGraphFin`, `distLapEigenvalue_completeMultipartiteGraphFin_of_antitone`, `distLapSpectralRadius_completeMultipartiteGraphFin_of_antitone`, `distLapSpectralRadius_completeMultipartiteGraphFin_two_two`, `distLapMultiplicity_pathGraph_three`, `distLapSpectralRadius_pathGraph_three`.

**Literature-linked results**

- *theorem, exact match* — Positive semidefiniteness, edge-addition monotonicity, complete multipartite spectra, and twin-vertex eigenvalue multiplicity bounds for the distance Laplacian. (61 declarations; Aouchiche & Hansen 2013; Aouchiche & Hansen 2014; Aouchiche & Hansen 2014)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Aouchiche & Hansen 2013](https://doi.org/10.1016/j.laa.2013.02.030), *Two Laplacians for the distance matrix of a graph*; [Aouchiche & Hansen 2014](https://doi.org/10.1007/s10587-014-0129-2), *Some properties of the distance Laplacian eigenvalues of a graph*; [Aouchiche & Hansen 2014](https://doi.org/10.1016/j.laa.2014.06.010), *Distance spectra of graphs: A survey*


### Normalized Distance Laplacians of Finite Metric Spaces

`PaperLib.Combinatorics.DistanceSpectrum.MetricLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/MetricLaplacian.lean) · 101 public theorems · 11 definitions · 1,095 lines

Flags: 5 formalization caveats

For finite pseudometric and metric spaces `(X, d)`, this module develops vertex transmissions `Metric.transmission` (`t_X(u)`), maximum transmission `Metric.maxTransmission` (`t_max(X)`), minimum pairwise separation `Metric.minSepDist` (`δ(X)`), the diagonal transmission scaling matrices `Metric.transmissionMatrix` (`T(X)`), `Metric.sqrtTransmissionMatrix` (`T(X)^{1/2}`), and `Metric.invSqrtTransmissionMatrix` (`T(X)^{-1/2}`), the distance Laplacian `Metric.distLapMatrix` (`D^L(X)`), and the normalized distance Laplacian `Metric.normDistLapMatrix` (`𝓓^𝓛(X)`), together with its ascending eigenvalues `Metric.normDistLapEigenvalue` (`∂_i(X)`) and spectral gap `Metric.normDistLapSpectralGap` (`∂_2(X)`), built on top of `Metric.distMatrix` from `PaperLib.Topology.MetricSpace.NegativeType.Basic`.

**Main declarations**

- **Transmissions & minimum separation**: `transmission`, `maxTransmission`, `minSepDist`, with `@[simp]` empty/subsingleton evaluations, attainment, positivity, comparison bounds, and `IsometryEquiv` invariance.
- **Distance & Laplacian matrices**: `distMatrix_self`, `isHermitian_distMatrix`, `reindex_distMatrix_isometryEquiv`, `transmissionMatrix`, `sqrtTransmissionMatrix`, `invSqrtTransmissionMatrix`, `distLapMatrix`, `normDistLapMatrix`, congruence factorizations `normDistLapMatrix_eq_invSqrtTransmissionMatrix_mul_distLapMatrix_mul` and `sqrtTransmission_mul_normDistLap_mul_sqrtTransmission_eq_distLap`, sum-of-squares identities, constant-vector kernel `dotProduct_distLapMatrix_mulVec_eq_zero_iff_const`, positive semidefiniteness, and `[0, 2]` Rayleigh bounds.
- **Eigenvalues & spectral gap**: `normDistLapEigenvalue` (`_def`, `_mono`, `_nonneg`, `_le_two`, `_zero`, `_congr_isometryEquiv`, `sum_normDistLapEigenvalue_eq_trace`), `normDistLapSpectralGap` (`_def`, `_eq_eigenvalue_one`, `_subsingleton`, `_congr_isometryEquiv`, `_pos`, `isLeast_pos_normDistLapEigenvalue`).
- **Concrete benchmarks**: `minSepDist_eq_maxTransmission_of_card_eq_two`, `normDistLapSpectralGap_of_card_eq_two`, `collinearThreeSet`, `card_collinearThreeSet`, `fintype_card_collinearThreeSet`, `minSepDist_collinearThreeSet`, `maxTransmission_collinearThreeSet`.

**Literature-linked results**

- *theorem, close match* — Symmetry, positive semidefiniteness, congruence factorizations, spectral interval bounds, and spectral-gap inequalities for normalized distance Laplacians of finite pseudometric and metric spaces. (101 declarations; Reinhart 2021; Chung 1997; Aouchiche & Hansen 2013)

**Sources**: [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Reinhart 2021](https://doi.org/10.1515/spma-2020-0114), *The normalized distance Laplacian*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Aouchiche & Hansen 2013](https://doi.org/10.1016/j.laa.2013.02.030), *Two Laplacians for the distance matrix of a graph*


### The Distance Normalized Laplacian, Variational Bounds, and Complete-Graph Rigidity

`PaperLib.Combinatorics.DistanceSpectrum.NormalizedLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/NormalizedLaplacian.lean) · 93 public theorems · 8 definitions · 1,466 lines

Flags: 4 formalization caveats

This module develops `SimpleGraph.normDistLapMatrix` (`D^{\mathcal{L}}(G)`) of a finite simple graph `G` with the Moore–Penrose convention at zero-transmission vertices, together with `SimpleGraph.sqrtTransmissionMatrix` (`T^{1/2}`), `SimpleGraph.invSqrtTransmissionMatrix` (`T^{-1/2}`), `SimpleGraph.distLapMatrix` (`D^L(G)`), unconditional congruence factorizations, `[0, 2]` spectral enclosure, ascending eigenvalues `SimpleGraph.normDistLapEigenvalue` (`∂_i^L(G)`), spectral radius `SimpleGraph.normDistLapSpectralRadius`, Rayleigh quotients `normDistLapRayleigh` and `normDistLapDualRayleigh`, harmonic eigenvectors and Courant–Fischer characterizations, trace bounds, connected-component monotonicity, complete-graph rigidity, and explicit benchmarks.

**Main declarations**

- **Scaling & distance Laplacian**: `sqrtTransmissionMatrix`, `invSqrtTransmissionMatrix`, `distLapMatrix`, `@[simp]` entry/action/bot API, `isSymm_*`, `isHermitian_*`, `Iso.reindex_*`, projection identities, and `two_mul_dotProduct_distLapMatrix_mulVec`.
- **Distance normalized Laplacian**: `normDistLapMatrix`, `@[simp]` entry/bot API, `isSymm_*`, `isHermitian_*`, `Iso.reindex_normDistLapMatrix`, `trace_normDistLapMatrix`, `normDistLapMatrix_eq_invSqrtTransmissionMatrix_mul_distLapMatrix_mul`, `sqrtTransmission_mul_normDistLap_mul_sqrtTransmission_eq_distLap`, `normDistLapMatrix_mulVec_sqrtTransmission_eq_zero`, `dotProduct_normDistLapMatrix_mulVec_sqrtTransmission`.
- **Spectrum & Rayleigh quotients**: `dotProduct_distLapMatrix_mulVec_eq_half_sum`, `dotProduct_normDistLapMatrix_mulVec_eq_half_sum`, `posSemidef_normDistLapMatrix`, `dotProduct_normDistLapMatrix_mulVec_le_two_mul`, `normDistLapEigenvalue` (`_def`, `_mono`, `_nonneg`, `_le_two`, `_zero`, `Iso.*`, `sum_normDistLapEigenvalue_eq_trace`), `normDistLapSpectralRadius`, `normDistLapRayleigh`, `normDistLapDualRayleigh`, `normDistLapRayleigh_add_normDistLapDualRayleigh_eq_two`, `normDistLapRayleigh_eq_rayleighQuotient_sqrtTransmission`, `normDistLapRayleigh_le_normDistLapSpectralRadius`.
- **Variational characterizations, bounds & rigidity**: `Connected.exists_harmonicEigenvector_normDistLapEigenvalue`, `Connected.exists_harmonicEigenvector_normDistLapSpectralRadius`, `Connected.normDistLapEigenvalue_one_le_of_sum_mul_transmission_eq_zero`, `Connected.normDistLapEigenvalue_one_eq_sInf`, `Connected.normDistLapSpectralRadius_eq_sSup_orthog`, `Connected.normDistLapSpectralRadius_eq_sSup`, `Connected.two_sub_normDistLapSpectralRadius_eq_sInf_dualRayleigh`, `normDistLapEigenvalue_top_of_pos`, `normDistLapSpectralRadius_top`, `normDistLapEigenvalue_one_le_card_div_card_sub_one`, `Connected.card_div_card_sub_one_le_normDistLapSpectralRadius`, `normDistLapSpectralRadius_ge_induce_component`, `normDistLapSpectralRadius_gt_of_not_connected_of_ne_bot`, `normDistLapSpectralRadius_eq_card_div_sub_one_iff_eq_top`, and finite benchmarks.

**Literature-linked results**

- *theorem, exact match* — Unconditional congruence factorizations, variational Rayleigh quotient characterizations, eigenvalue bounds in [0, 2], and complete-graph spectral rigidity for the normalized distance Laplacian. (93 declarations; Reinhart 2021; Chung 1997; Aouchiche & Hansen 2014)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Reinhart 2021](https://doi.org/10.1515/spma-2020-0114), *The normalized distance Laplacian*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Aouchiche & Hansen 2013](https://doi.org/10.1016/j.laa.2013.02.030), *Two Laplacians for the distance matrix of a graph*; [Aouchiche & Hansen 2014](https://doi.org/10.1016/j.laa.2014.06.010), *Distance spectra of graphs: A survey*


### Pendant-Path Grafting and the Liu–Lu Distance Signless Laplacian Inequality

`PaperLib.Combinatorics.DistanceSpectrum.PendantPaths` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/PendantPaths.lean) · 40 public theorems · 11 definitions · 1,240 lines

This module introduces the canonical graph construction `SimpleGraph.attachPendantPaths` (`G_{p,q}`) attaching two internally disjoint pendant paths of lengths `p` and `q` at a distinguished vertex `u` of a base graph `G`, establishes its structural, connectivity, acyclicity/tree, and exact all-pairs shortest-path distance properties, and proves the Liu–Lu strict spectral radius grafting inequality: for any connected finite simple graph `G` on a nontrivial vertex type `V`, any attachment vertex `u : V`, and any `1 ≤ p ≤ q`, `ρ_Q(G_{p,q}) < ρ_Q(G_{p - 1, q + 1})`.

**Main declarations**

- **Construction & adjacency API (`SimpleGraph`)**: `attachPendantPaths`, `attachPendantPaths_def`, `attachPendantPaths_adj_inl_inl`, `attachPendantPaths_adj_inl_inr_inl`, `attachPendantPaths_adj_inr_inl_inl`, `attachPendantPaths_adj_inl_inr_inr`, `attachPendantPaths_adj_inr_inr_inl`, `attachPendantPaths_adj_inr_inl_inr_inl`, `attachPendantPaths_adj_inr_inr_inr_inr`, `attachPendantPaths_adj_inr_inl_inr_inr`, `attachPendantPaths_adj_inr_inr_inr_inl`, `instDecidableRelAttachPendantPathsAdj`.
- **Isomorphisms, connectivity & trees (`SimpleGraph`)**: `attachPendantPathsSwapIso`, `attachPendantPathsSwapIso_inl`, `attachPendantPathsSwapIso_inr_inl`, `attachPendantPathsSwapIso_inr_inr`, `attachPendantPathsSwapIso_symm`, `distSignlessLapSpectralRadius_attachPendantPaths_comm`, `attachPendantPathsZeroZeroIso`, `attachPendantPathsZeroZeroIso_inl`, `attachPendantPathsZeroZeroIso_symm_apply`, `distSignlessLapSpectralRadius_attachPendantPaths_zero_zero`, `attachPendantPathsCongrIso`, `Connected.attachPendantPaths`, `IsAcyclic.attachPendantPaths`, `IsTree.attachPendantPaths`, `exists_iso_attachPendantPaths_of_two_path_components`.
- **Exact shortest-path distances (`SimpleGraph`)**: `Connected.dist_attachPendantPaths_inl_inl`, `Connected.dist_attachPendantPaths_inl_inr_inl`, `Connected.dist_attachPendantPaths_inr_inl_inl`, `Connected.dist_attachPendantPaths_inl_inr_inr`, `Connected.dist_attachPendantPaths_inr_inr_inl`, `Connected.dist_attachPendantPaths_inr_inl_inr_inl`, `Connected.dist_attachPendantPaths_inr_inr_inr_inr`, `Connected.dist_attachPendantPaths_inr_inl_inr_inr`, `Connected.dist_attachPendantPaths_inr_inr_inr_inl`.
- **Liu–Lu grafting inequality & corollaries (`SimpleGraph`)**: `Connected.distSignlessLapSpectralRadius_attachPendantPaths_lt`, `Connected.distSignlessLapSpectralRadius_attachPendantPaths_lt_of_sum_eq`, `Connected.distSignlessLapSpectralRadius_attachPendantPaths_lt_zero`, `Connected.distSignlessLapSpectralRadius_lt_of_iso_attachPendantPaths`, `Connected.distSignlessLapSpectralRadius_lt_of_iso_attachPendantPaths_zero`.
- **Sharpness & witnesses (`SimpleGraph`)**: `attachPendantPathsUniqueIso`, `distSignlessLapSpectralRadius_attachPendantPaths_eq_of_unique`, `not_distSignlessLapSpectralRadius_attachPendantPaths_lt_fin_one`, `distSignlessLapSpectralRadius_attachPendantPaths_top_fin_two_one_one`, `isTree_attachPendantPaths_top_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Connectivity, tree preservation, exact all-pairs shortest-path distance formulas, and strict monotonicity of the distance signless Laplacian spectral radius under balancing pendant-path lengths. (40 declarations; Lin & Zhou 2016; Yu, Wu, Zhang & Shu 2011; Xing, Zhou & Li 2013; Stevanovic & Ilic 2010)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Lin & Zhou 2016](https://doi.org/10.1016/j.laa.2016.04.020), *The effect of graft transformations on distance signless Laplacian spectral radius*; [Yu, Wu, Zhang & Shu 2011](https://doi.org/10.1016/j.disc.2011.05.040), *Some graft transformations and its application on a distance spectrum*; [Xing, Zhou & Li 2013](https://doi.org/10.1080/03081087.2013.828720), *On the distance signless Laplacian spectral radius of graphs*; [Stevanovic & Ilic 2010](https://doi.org/10.13001/1081-3810.1366), *Distance spectral radius of trees with fixed maximum degree*


### QEC Lagrange Multiplier Spectrum, Compressed Distance Operator, and Canonical Benchmarks

`PaperLib.Combinatorics.DistanceSpectrum.QuadraticEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/QuadraticEmbedding.lean) · 38 public theorems · 5 definitions · 653 lines

Flags: 1 formalization caveat

Building on `PaperLib.Combinatorics.DistanceSpectrum.EuclideanEmbedding`, this module develops the Lagrange multiplier stationary equations for `SimpleGraph.qec`, the zero-sum hyperplane `SimpleGraph.qecZeroSumSubspace`, the zero-sum orthogonal projection `SimpleGraph.qecZeroSumProj`, and the symmetric compressed distance operator `SimpleGraph.qecCompressedOp` (`P_W D(G)|_W`), establishing that the Lagrange multiplier spectrum `SimpleGraph.qecLagrangeSpectrum` coincides with the eigenvalue set of `SimpleGraph.qecCompressedOp` and has greatest element `G.qec` whenever `Nontrivial V`. We conclude with exact evaluations and QE / non-QE witnesses on complete graphs, small path graphs (`P₂`, `P₃`, `P₄`), and complete bipartite graphs (`K₂,₂` and `K₂,₃`).

**Main declarations**

- **Lagrange stationary triples & multiplier spectrum (`SimpleGraph`)**: `IsQECLagrangeSolution`, `isQECLagrangeSolution_def`, `isQECLagrangeSolution_iff`, `isQECLagrangeSolution_iff_mulVec`, `qecLagrangeSpectrum`, `qecLagrangeSpectrum_def`, `mem_qecLagrangeSpectrum_iff`, `IsQECLagrangeSolution.mem_qecSphere`, `IsQECLagrangeSolution.lam_eq`.
- **Zero-sum hyperplane, projection & compressed distance operator (`SimpleGraph`)**: `qecZeroSumSubspace`, `qecZeroSumSubspace_def`, `mem_qecZeroSumSubspace_iff`, `finrank_qecZeroSumSubspace`, `qecZeroSumProj`, `qecZeroSumProj_def`, `coe_qecZeroSumProj_apply`, `qecZeroSumProj_coe_self`, `qecZeroSumProj_ones`, `inner_qecZeroSumProj_left`, `qecCompressedOp`, `qecCompressedOp_def`, `qecCompressedOp_apply`, `inner_qecCompressedOp_apply`, `isSymmetric_qecCompressedOp`.
- **Spectral identification & maximum theorems (`SimpleGraph`)**: `mem_qecLagrangeSpectrum_iff_exists_unit_eigenvector`, `mem_qecLagrangeSpectrum_iff_hasEigenvalue`, `qecLagrangeSpectrum_eq_setOf_hasEigenvalue`, `nonempty_qecLagrangeSpectrum`, `finite_qecLagrangeSpectrum`, `isGreatest_qecLagrangeSpectrum`, `qec_eq_sSup_qecLagrangeSpectrum`, `isGreatest_qecLagrangeSpectrum_inter_Ici`, `qec_eq_sSup_qecLagrangeSpectrum_inter_Ici`.
- **Canonical benchmarks & witnesses (`SimpleGraph`)**: `qec_completeGraph`, `isOfQEClass_completeGraph`, `qec_pathGraph_two`, `qec_pathGraph_three`, `qec_pathGraph_four`, `qec_completeBipartiteGraph_two_two`, `isOfQEClass_completeBipartiteGraph_two_two`, `two_div_five_le_qec_completeBipartiteGraph_two_three`, `qec_completeBipartiteGraph_two_three_pos`, `not_isOfQEClass_completeBipartiteGraph_two_three`.

**Literature-linked results**

- *theorem, exact match* — Lagrange multiplier stationarity conditions, spectral characterization of QEC(G) via the compressed distance operator, and canonical benchmark evaluations. (38 declarations; Obata & Zakiyyah 2018; Baskoro & Obata 2021; Schoenberg 1938)

**Sources**: [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Obata & Zakiyyah 2018](https://doi.org/10.5614/ejgta.2018.6.1.4), *Distance matrices and quadratic embedding of graphs*; [Baskoro & Obata 2021](https://doi.org/10.5614/ejgta.2021.9.2.23), *Determining finite connected graphs along the quadratic embedding constants of paths*; [Schoenberg 1938](https://doi.org/10.1090/s0002-9947-1938-1501980-0), *Metric spaces and positive definite functions*


### Distance Perron Eigenvectors, Transmission Bounds, and Diameter-Two Complements

`PaperLib.Combinatorics.DistanceSpectrum.Radius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/Radius.lean) · 23 public theorems · 1 definitions · 490 lines

This module develops Perron–Frobenius eigenvector theory, transmission and edge-count bounds, and diameter-at-most-two complement identities for the distance spectral radius `PaperLib.SimpleGraph.distSpectralRadius` (`ρ_D(G)`) of finite simple graphs under standard Lean axioms.

**Main declarations**

- **Rayleigh equality & distance Perron vector (`SimpleGraph`)**: `mulVec_eq_distSpectralRadius_smul_of_dotProduct`, `Connected.existsUnique_pos_unit_eigenvector_distSpectralRadius`, `Connected.distPerronVec`, `Connected.distPerronVec_pos`, `Connected.distPerronVec_dotProduct_self`, `Connected.distanceMatrix_mulVec_distPerronVec`, `Connected.distSpectralRadius_mul_distPerronVec`, `Connected.eq_distPerronVec`, `Connected.distPerronVec_comp_iso`, `Connected.distPerronVec_comp_aut`.
- **Transmission, degree, and edge-count bounds (`SimpleGraph`)**: `sum_transmission_div_card_le_distSpectralRadius`, `le_distSpectralRadius_of_forall_le_transmission`, `distSpectralRadius_le_of_forall_transmission_le`, `distSpectralRadius_top_fin_two`, `Connected.card_sub_one_le_distSpectralRadius`, `Connected.two_mul_card_sub_one_sub_degree_le_transmission`, `Connected.transmission_eq_of_ediam_le_two`, `Connected.card_le_distSpectralRadius_of_ediam_le_two_of_degree_le`, `not_card_le_distSpectralRadius_fin_one`, `Connected.two_mul_card_sub_one_sub_le_distSpectralRadius`.
- **Diameter at most `2` & complement bounds (`SimpleGraph`)**: `distanceMatrix_eq_of_ediam_le_two`, `Connected.adjSpectralRadius_compl_le_distSpectralRadius`, `Connected.smul_one_sub_adjMatrix_compl_mulVec_distPerronVec`, `ediam_le_two_of_two_le_card_connectedComponent_compl`.

**Literature-linked results**

- *theorem, close match* — Rayleigh equality characterizations, transmission and edge-count bounds, and diameter-at-most-two complement identities for the distance spectral radius. (23 declarations; Aouchiche & Hansen 2014; Indulal 2008; Stevanović & Indulal 2009)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Aouchiche & Hansen 2014](https://doi.org/10.1016/j.laa.2014.06.010), *Distance spectra of graphs: A survey*; [Indulal 2008](https://doi.org/10.1016/j.laa.2008.07.005), *Sharp bounds on the distance spectral radius and the distance energy of graphs*; [Stevanović & Indulal 2009](https://doi.org/10.1016/j.aml.2008.11.007), *The distance spectrum and energy of the compositions of regular graphs*


### Newton–Rolle Log-Concavity and Unimodality of Real-Rooted Polynomials

`PaperLib.Combinatorics.DistanceSpectrum.RealRooted` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/RealRooted.lean) · 26 public theorems · 0 definitions · 567 lines

This module establishes, under standard Lean axioms, the unconditional Newton–Rolle log-concavity inequalities for polynomials splitting over `ℝ` and the unimodality and local mode characterization of strictly positive log-concave finite sequences over strictly ordered commutative semirings:

1. **Reversal closure of real-rooted polynomials**: polynomial reversal (`Polynomial.Splits.reverse`) preserves `Polynomial.Splits` over `ℝ` (complementing `Polynomial.Splits.derivative` and `Polynomial.Splits.iterate_derivative` from `PaperLib.Algebra.Polynomial.DerivativeSplits`).
2. **Quadratic discriminant and unconditional Newton–Rolle log-concavity**: nonnegativity of the quadratic discriminant (`Polynomial.Splits.four_mul_coeff_two_mul_coeff_zero_le_sq`), the cleared-denominator Newton inequality (`Polynomial.Splits.mul_coeff_mul_coeff_le_sq`), strict adjacent log-concavity when `a_{j-1} a_{j+1} > 0` (`Polynomial.Splits.coeff_mul_coeff_lt_sq_of_mul_pos`), unconditional adjacent log-concavity without sign restrictions (`Polynomial.Splits.coeff_mul_coeff_le_sq`, `Polynomial.Splits.coeff_mul_coeff_add_two_le_sq`), and finite-slice `IsLogConcaveFin` closure (`Polynomial.Splits.isLogConcaveFin_coeff`, `Polynomial.Splits.isLogConcaveFin_neg_coeff`, `Polynomial.Splits.isLogConcaveFin_coeff_shift`, `Polynomial.Splits.isLogConcaveFin_neg_coeff_shift`).
3. **Positive log-concave unimodality, local mode criterion, and sharpness witnesses**: unimodality (`IsLogConcaveFin.isUnimodalFin_of_pos`, `IsLogConcaveFin.isUnimodalFin_succ_of_pos`) and two-step local mode characterization (`IsLogConcaveFin.isModeOfFin_iff_of_pos`) for strictly positive log-concave sequences, with real-rooted specializations and mixed-sign (`(X - 1)(X + 2)`), valley (`(X - 1)^2`), and non-real-rooted (`X^2 + 1`) sharpness witnesses.

**Main declarations**

- `Polynomial.Splits.reverse`.
- `Polynomial.Splits.four_mul_coeff_two_mul_coeff_zero_le_sq`, `Polynomial.Splits.mul_coeff_mul_coeff_le_sq`, `Polynomial.Splits.coeff_mul_coeff_lt_sq_of_mul_pos`, `Polynomial.Splits.coeff_mul_coeff_add_two_lt_sq_of_mul_pos`, `Polynomial.Splits.coeff_mul_coeff_le_sq`, `Polynomial.Splits.coeff_mul_coeff_add_two_le_sq`.
- `Polynomial.Splits.isLogConcaveFin_coeff`, `Polynomial.Splits.isLogConcaveFin_neg_coeff`, `Polynomial.Splits.isLogConcaveFin_coeff_shift`, `Polynomial.Splits.isLogConcaveFin_neg_coeff_shift`.
- `IsLogConcaveFin.isUnimodalFin_of_pos`, `IsLogConcaveFin.isUnimodalFin_succ_of_pos`, `IsLogConcaveFin.isModeOfFin_iff_of_pos`, `Polynomial.Splits.isUnimodalFin_coeff_of_pos`, `Polynomial.Splits.isUnimodalFin_neg_coeff_of_neg`, `Polynomial.Splits.isUnimodalFin_coeff_shift_of_pos`, `Polynomial.Splits.isUnimodalFin_neg_coeff_shift_of_neg`.
- `Polynomial.splits_X_sub_one_mul_X_add_two`, `Polynomial.coeff_zero_X_sub_one_mul_X_add_two`, `Polynomial.isLogConcaveFin_coeff_X_sub_one_mul_X_add_two`, `Polynomial.not_isUnimodalFin_coeff_X_sub_one_sq`, `Polynomial.not_splits_X_sq_add_one`, `Polynomial.not_isLogConcaveFin_coeff_X_sq_add_one`, `Polynomial.exists_nontrivial_splits_neg_coeff_isLogConcaveFin`, `Polynomial.exists_nontrivial_splits_pos_coeff_isUnimodalFin`.

**Literature-linked results**

- *theorem, exact match* — Reversal closure of real-rooted polynomials, unconditional Newton-Rolle log-concavity inequalities, and unimodality and local mode characterizations of strictly positive log-concave sequences. (26 declarations; Stanley 1989; Graham & Lovász 1978)

**Sources**: [Beckenbach & Bellman 1961](https://doi.org/10.1007/978-3-642-64971-4), *Inequalities*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Stanley 1989](https://doi.org/10.1111/j.1749-6632.1989.tb16434.x), *Log-Concave and Unimodal Sequences in Algebra, Combinatorics, and Geometry*; [Graham & Lovász 1978](https://doi.org/10.1016/0001-8708(78)90005-1), *Distance matrix polynomials of trees*


### Matrix Neumann Series and the Graph Walk Resolvent

`PaperLib.Combinatorics.DistanceSpectrum.Resolvent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/Resolvent.lean) · 26 public theorems · 1 definitions · 711 lines

Flags: 1 formalization caveat

This module develops Neumann-series resolvent expansions and entrywise monotonicity for real symmetric matrices, reachability characterizations for entries of the adjacency resolvent of a finite simple graph, the total walk resolvent `SimpleGraph.walkResolvent`, and Cauchy–Schwarz spectral lower bounds.

**Main declarations**

- **Symmetric matrix Neumann series (`Matrix`)**: `Matrix.IsSymm.isSchurStable_inv_smul`, `Matrix.IsSymm.isUnit_smul_one_sub`, `Matrix.IsSymm.hasSum_inv_pow_smul_sub_inv`, `Matrix.IsSymm.smul_sub_inv_apply_eq_tsum`, `Matrix.IsSymm.smul_sub_inv_apply_nonneg`, `Matrix.IsSymm.smul_sub_inv_apply_anti`, `Matrix.IsSymm.smul_sub_inv_apply_pos_of_pow_pos`, `Matrix.IsSymm.smul_sub_inv_apply_strictAnti_of_pow_pos`, `Matrix.IsSymm.smul_sub_inv_apply_self_pos`, `Matrix.IsSymm.smul_sub_inv_apply_self_strictAnti`.
- **Adjacency resolvent reachability (`SimpleGraph`)**: `SimpleGraph.exists_adjMatrix_pow_pos_iff_reachable`, `SimpleGraph.adjResolvent_apply_pos_iff_reachable`, `SimpleGraph.adjResolvent_apply_eq_zero_of_not_reachable`, `SimpleGraph.adjResolvent_apply_strictAntiOn_of_reachable`.
- **Graph walk resolvent and spectral lower bounds (`SimpleGraph`)**: `SimpleGraph.walkResolvent`, `SimpleGraph.walkResolvent_def`, `SimpleGraph.walkResolvent_isEmpty`, `SimpleGraph.walkResolvent_bot`, `SimpleGraph.Iso.walkResolvent_eq`, `SimpleGraph.walkResolvent_eq_tsum_adjWalkCount`, `SimpleGraph.walkResolvent_pos`, `SimpleGraph.walkResolvent_strictAntiOn`, `SimpleGraph.walkResolvent_sum`, `SimpleGraph.walkResolvent_eq_sum_connectedComponent`, `SimpleGraph.two_mul_card_edgeFinset_div_card_le_adjSpectralRadius`, `SimpleGraph.card_div_sub_avg_deg_le_walkResolvent`, `SimpleGraph.card_div_sub_avg_deg_lt_walkResolvent_of_not_regular`.

**Literature-linked results**

- *theorem, close match* — Neumann-series expansions and entrywise monotonicity for real symmetric resolvents, reachability positivity of adjacency resolvent entries, and Cauchy-Schwarz spectral lower bounds. (26 declarations; Estrada & Higham 2010; Berman & Plemmons 1994)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Meyer 2000](https://doi.org/10.1137/1.9780898719512), *Matrix Analysis and Applied Linear Algebra*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Estrada & Higham 2010](https://doi.org/10.1137/090761070), *Network Properties Revealed through Matrix Functions*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*


### Vertex Transmissions, the Distance Signless Laplacian, and Perron–Frobenius Theory

`PaperLib.Combinatorics.DistanceSpectrum.SignlessLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/SignlessLaplacian.lean) · 75 public theorems · 7 definitions · 914 lines

This module develops vertex transmissions `SimpleGraph.transmission` (`Tr_G(u)`), maximum transmission `SimpleGraph.maxTransmission` (`Tr_max(G)`), the all-pairs distance matrix `SimpleGraph.distanceMatrix` (`D(G)`), the transmission diagonal matrix `SimpleGraph.transmissionMatrix` (`Tr(G)`), the distance signless Laplacian matrix `SimpleGraph.distSignlessLapMatrix` (`Q_D(G) = Tr(G) + D(G)`), and its real spectral radius `SimpleGraph.distSignlessLapSpectralRadius` (`ρ_Q(G)`).

**Main declarations**

- **Transmissions (`SimpleGraph`)**: `transmission`, `transmission_def`, `transmission_top`, `transmission_eq_zero_of_subsingleton`, `Connected.transmission_pos`, `Iso.transmission_eq`, `transmission_map_aut`, `maxTransmission`, `maxTransmission_def`, `maxTransmission_top`, `transmission_le_maxTransmission`, `exists_transmission_eq_maxTransmission`, `Iso.maxTransmission_eq`, `Connected.maxTransmission_pos`.
- **Matrices & quadratic forms (`SimpleGraph`)**: `distanceMatrix`, `distanceMatrix_apply`, `distanceMatrix_self`, `isSymm_distanceMatrix`, `isHermitian_distanceMatrix`, `Iso.reindex_distanceMatrix`, `transmissionMatrix`, `transmissionMatrix_apply_eq`, `transmissionMatrix_apply_ne`, `Iso.reindex_transmissionMatrix`, `distSignlessLapMatrix`, `distSignlessLapMatrix_apply_eq`, `distSignlessLapMatrix_apply_ne`, `isSymm_distSignlessLapMatrix`, `Connected.distSignlessLapMatrix_pos`, `distSignlessLapMatrix_mulVec_apply_split`, `distSignlessLapMatrix_mulVec_apply`, `two_mul_dotProduct_distSignlessLapMatrix_mulVec`, `dotProduct_distSignlessLapMatrix_mulVec`, `dotProduct_distSignlessLapMatrix_mulVec_eq_sum_sym2`, `dotProduct_sub_distSignlessLapMatrix_mulVec`, `posSemidef_distSignlessLapMatrix`, `Connected.posDef_distSignlessLapMatrix`.
- **Spectral radius, Rayleigh criteria & Perron vector (`SimpleGraph`)**: `distSignlessLapSpectralRadius`, `distSignlessLapSpectralRadius_def`, `distSignlessLapSpectralRadius_eq_maxEigenvalue`, `distSignlessLapSpectralRadius_dotProduct_mulVec_le`, `le_distSignlessLapSpectralRadius_of_dotProduct_mulVec`, `mulVec_eq_distSignlessLapSpectralRadius_smul_of_dotProduct`, `sub_distSignlessLapSpectralRadius_ge_dotProduct`, `distSignlessLapSpectralRadius_lt_of_dotProduct_sub_pos`, `sub_distSignlessLapMatrix_mulVec_eq_zero_of_spectralRadius_eq`, `Iso.distSignlessLapSpectralRadius_eq`, `Connected.existsUnique_pos_unit_eigenvector_distSignlessLapSpectralRadius`, `Connected.distSignlessLapPerronVec`, `Connected.distSignlessLapPerronVec_pos`, `Connected.distSignlessLapPerronVec_dotProduct_self`, `Connected.distSignlessLapMatrix_mulVec_perronVec`, `Connected.distSignlessLapSpectralRadius_mul_perronVec`, `Connected.eq_distSignlessLapPerronVec`, `Connected.distSignlessLapPerronVec_comp_iso`, `Connected.distSignlessLapPerronVec_comp_aut`.
- **Minc's bound & witnesses (`SimpleGraph`)**: `Connected.transmission_lt_distSignlessLapSpectralRadius`, `Connected.maxTransmission_lt_distSignlessLapSpectralRadius`, `distSignlessLapSpectralRadius_top`, `distSignlessLapSpectralRadius_top_fin_two`, `distSignlessLapSpectralRadius_top_fin_three`, `posDef_distSignlessLapMatrix_completeGraph_fin_three`, `not_posDef_distSignlessLapMatrix_completeGraph_fin_two`, `not_maxTransmission_lt_distSignlessLapSpectralRadius_fin_one`.

**Literature-linked results**

- *theorem, exact match* — Symmetry, positive semidefiniteness, irreducibility on connected graphs, Perron-Frobenius existence and uniqueness, and transmission bounds for the distance signless Laplacian. (75 declarations; Aouchiche & Hansen 2013; Aouchiche & Hansen 2015; Xing, Zhou & Li 2013; Cvetkovic & Simic 2009)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Aouchiche & Hansen 2013](https://doi.org/10.1016/j.laa.2013.02.030), *Two Laplacians for the distance matrix of a graph*; [Aouchiche & Hansen 2015](https://doi.org/10.1080/03081087.2015.1073215), *On the distance signless Laplacian of a graph*; [Xing, Zhou & Li 2013](https://doi.org/10.1080/03081087.2013.828720), *On the distance signless Laplacian spectral radius of graphs*; [Cvetkovic & Simic 2009](https://doi.org/10.2298/pim0999019c), *Towards a spectral theory of graphs based on the signless Laplacian, I*


### Distance Spectral Radius, Wiener Bounds, Perron–Frobenius Theory, and Lin–Zhang Minimization

`PaperLib.Combinatorics.DistanceSpectrum.SpectralRadius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/SpectralRadius.lean) · 46 public theorems · 4 definitions · 1,440 lines

This module develops the Wiener index `SimpleGraph.distanceWienerIndex` ($W(G)$), the real distance spectral radius `SimpleGraph.distMatrixSpectralRadius` ($\rho_D(G)$) of the all-pairs distance matrix `SimpleGraph.distanceMatrix` ($D(G)$), row-sum and Rayleigh bounds, Perron–Frobenius existence and uniqueness for $D(G)$ on connected graphs (`SimpleGraph.Connected.distMatrixPerronVec`), the Xing–Zhou–Li lower bound and transmission-regularity equality characterization for the distance signless Laplacian spectral radius $\rho_Q(G)$, Lin–Zhang strict spectral monotonicity under edge addition/deletion on connected graphs, and Lin–Zhang's extremal clique-join minimization theorem for $K_s \vee \bigsqcup_{i=1}^p K_{n_i}$.

**Main declarations**

- **Wiener index (`SimpleGraph`)**: `distanceWienerIndex`, `distanceWienerIndex_def`, `two_mul_distanceWienerIndex_eq_sum_transmission`, `distanceWienerIndex_isEmpty`, `distanceWienerIndex_bot`, `distanceWienerIndex_eq_zero_of_subsingleton`, `distanceWienerIndex_top`, `Iso.distanceWienerIndex_eq`, `Connected.card_mul_sub_one_sub_card_edgeFinset_le_distanceWienerIndex`.
- **Distance spectral radius & Rayleigh/row-sum/Wiener bounds (`SimpleGraph`)**: `distMatrixSpectralRadius`, `distMatrixSpectralRadius_def`, `distMatrixSpectralRadius_nonneg`, `distMatrixSpectralRadius_isEmpty`, `distMatrixSpectralRadius_bot`, `distMatrixSpectralRadius_subsingleton`, `distMatrixSpectralRadius_eq_maxEigenvalue`, `distMatrixSpectralRadius_dotProduct_mulVec_le`, `le_distMatrixSpectralRadius_of_dotProduct_mulVec`, `mulVec_eq_distMatrixSpectralRadius_smul_of_dotProduct`, `exists_unit_nonneg_eigenvector_distMatrixSpectralRadius`, `sub_distMatrixSpectralRadius_ge_dotProduct`, `distMatrixSpectralRadius_lt_of_dotProduct_sub_pos`, `Iso.distMatrixSpectralRadius_eq`, `distMatrixSpectralRadius_le_of_mulVec_le`, `distMatrixSpectralRadius_le_maxTransmission`, `distSignlessLapSpectralRadius_le_two_mul_maxTransmission`, `two_mul_distanceWienerIndex_div_le_distMatrixSpectralRadius`, `two_mul_distanceWienerIndex_div_lt_distMatrixSpectralRadius_of_not_transmissionRegular`.
- **Distance Perron vector & Xing–Zhou–Li inequality (`SimpleGraph`)**: `Connected.isIrreducible_distMatrix`, `Connected.existsUnique_pos_unit_eigenvector_distMatrixSpectralRadius`, `Connected.distMatrixPerronVec`, `Connected.distMatrixPerronVec_pos`, `Connected.distMatrixPerronVec_dotProduct_self`, `Connected.distanceMatrix_mulVec_distMatrixPerronVec`, `Connected.distMatrixSpectralRadius_mul_distMatrixPerronVec`, `Connected.eq_distMatrixPerronVec`, `Connected.distMatrixPerronVec_comp_iso`, `Connected.distMatrixPerronVec_comp_aut`, `Connected.four_mul_distanceWienerIndex_div_le_distSignlessLapSpectralRadius`, `Connected.four_mul_distanceWienerIndex_div_eq_distSignlessLapSpectralRadius_iff`.
- **Lin–Zhang monotonicity & clique-join minimization (`SimpleGraph`)**: `Connected.distMatrixSpectralRadius_lt_of_lt_connected`, `Connected.distMatrixSpectralRadius_lt_deleteEdge`, `distMatrixSpectralRadius_extremalJoinClique_le_joinCliqueUnion`.
- **Concrete witnesses (`SimpleGraph`)**: `distMatrixSpectralRadius_top`, `distMatrixSpectralRadius_top_fin_three`, `distanceWienerIndex_top_fin_three`, `distMatrixSpectralRadius_completeGraph_fin_three_lt_pathGraph_three`, `not_distMatrixSpectralRadius_lt_of_not_connected`, `exists_lt_not_distMatrixSpectralRadius_lt_of_not_connected`.

**Literature-linked results**

- *theorem, close match* — Wiener-index and row-sum lower bounds, Rayleigh characterizations, Perron-Frobenius positivity and uniqueness, and extremal distance spectral radius minimization results. (46 declarations; Aouchiche & Hansen 2014; Indulal 2008; Ilić 2010; Stevanovic & Ilic 2010)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Aouchiche & Hansen 2014](https://doi.org/10.1016/j.laa.2014.06.010), *Distance spectra of graphs: A survey*; [Indulal 2008](https://doi.org/10.1016/j.laa.2008.07.005), *Sharp bounds on the distance spectral radius and the distance energy of graphs*; [Wiener 1947](https://doi.org/10.1021/ja01193a005), *Structural Determination of Paraffin Boiling Points*; [Ilić 2010](https://doi.org/10.1016/j.dam.2010.06.018), *Distance spectral radius of trees with given matching number*; [Stevanovic & Ilic 2010](https://doi.org/10.13001/1081-3810.1366), *Distance spectral radius of trees with fixed maximum degree*


### Collins' Star Distance Peak Theorem and Small-Order Tree Verification

`PaperLib.Combinatorics.DistanceSpectrum.StarDistancePeak` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/StarDistancePeak.lean) · 15 public theorems · 1 definitions · 563 lines

This module proves, under standard Lean axioms, the closed-form distance characteristic polynomial and normalized distance characteristic coefficients of arbitrary finite star graphs `starGraph r`, establishes Collins' 1989 theorem that `⌊|V| / 2⌋` is a mode of `(starGraph r).normDistCoeffSeq` for every star graph on `3 ≤ |V|` vertices (`SimpleGraph.hasGrahamLovaszPeak_starGraph`), and verifies `SimpleGraph.GrahamLovaszTreePeakConjectureAt` unconditionally for `n = 3` and `n = 4`.

**Main declarations**

- **Star distance polynomial & Collins' star peak theorem (`SimpleGraph`)**: `distCharpoly_starGraph`, `normDistCoeff_starGraph`, `normDistCoeffSeq_starGraph_pos`, `isModeOfFin_normDistCoeffSeq_starGraph`, `isUnimodalFin_normDistCoeffSeq_starGraph`, `hasGrahamLovaszPeak_starGraph`.
- **Small-order verifications (`n = 3` and `n = 4`, `SimpleGraph`)**: `distCharpoly_pathGraph_three`, `normDistCoeffSeq_pathGraph_three`, `hasGrahamLovaszPeak_pathGraph_three`, `grahamLovaszTreePeakConjectureAt_three`, `normDistCoeffSeq_starGraph_fin_four`, `distCharpoly_pathGraph_four`, `normDistCoeffSeq_pathGraph_four`, `hasGrahamLovaszPeak_pathGraph_four`, `grahamLovaszTreePeakConjectureAt_four`.

**Literature-linked results**

- *theorem, exact match* — Closed-form distance characteristic polynomial and normalized coefficient sequence of star graphs, Collins's theorem locating the mode at ⌊n/2⌋, and small-order tree peak verifications. (15 declarations; Collins 1989; Graham & Lovász 1978; Merris 1990)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Collins 1989](https://doi.org/10.1016/0166-218x(89)90044-9), *On a conjecture of Graham and Lovász about distance matrices*; [Graham & Lovász 1978](https://doi.org/10.1016/0001-8708(78)90005-1), *Distance matrix polynomials of trees*; [Merris 1990](https://doi.org/10.1002/jgt.3190140309), *The distance spectrum of a tree*


### Branch Vertices, Starlike Trees, Spider Graphs, and Tree Component Decompositions

`PaperLib.Combinatorics.DistanceSpectrum.Starlike` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/Starlike.lean) · 61 public theorems · 7 definitions · 986 lines

Reusable Layer-3 combinatorics of branch vertices (vertices of degree at least `3`), starlike trees, spider graphs (extending `SimpleGraph.spiderGraph` from `PaperLib.Combinatorics.ErdosHajnal.Closures`), the classification of finite starlike trees as spider graphs, and vertex-deletion component decompositions for arbitrary finite trees.

**Main declarations**

- **Branch vertices & starlike trees**: `IsBranchVertex`, `branchVertexSet`, `branchVertexFinset`, `IsStarlike`, degree/cardinality characterizations, `Iso` invariance, witnesses (`pathGraph`, `starGraph`, `doubleStar`), handshaking leaf formula (`IsTree.sum_degree_sub_two_eq_card_leafFinset`), and non-starlike lower bounds (`IsTree.card_branchVertexFinset_add_two_le_card_leafFinset`, `IsTree.four_le_card_leafFinset_of_not_isStarlike`, `IsTree.six_le_card_of_not_isStarlike`).
- **Tree distances & spider graph API**: `IsTree.dist_eq_length_of_isPath`, `dist_spiderGraph_none_some`, `dist_spiderGraph_some_none`, `dist_spiderGraph_some_same_of_le`, `dist_spiderGraph_some_same`, `dist_spiderGraph_some_ne`, `card_edgeFinset_spiderGraph`, `degree_spiderGraph_none(_eq_card_filter)`, `isLeaf_spiderGraph_some_iff`, `isNonLeaf_spiderGraph_some_iff`, `degree_spiderGraph_some`, `not_isBranchVertex_spiderGraph_some`, `isStarlike_spiderGraph`, `isCaterpillar_spiderGraph_iff`, `not_isCaterpillar_spiderGraph_iff`, `spiderGraphIsoOfEquiv`.
- **Starlike-spider classification**: `IsTree.exists_iso_pathGraph_start_zero`, `IsTree.exists_iso_spiderGraph_of_forall_ne_not_isBranchVertex`, `IsStarlike.exists_iso_spiderGraph`.
- **Vertex-deletion component decomposition**: `IsTree.not_isCaterpillar_iff_exists_three_nonLeaf_neighbors`, `IsTree.isTree_connectedComponent_induce_compl_singleton`, `IsTree.sum_card_connectedComponent_compl_singleton(_add_one)`, `IsTree.two_le_card_connectedComponent_compl_singleton_iff`, `IsTree.exists_vertex_three_ge_two_components_of_not_isCaterpillar`, `IsTree.seven_le_card_of_not_isCaterpillar`.

**Literature-linked results**

- *theorem, close match* — Classification of finite starlike trees as spider graphs and vertex-deletion component decompositions for arbitrary finite trees. (61 declarations; Omidi & Tajbakhsh 2007; Lepović & Gutman 2002; Ruzieh & Powers 1990)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Cvetković, Rowlinson & Simić 1997](https://doi.org/10.1017/cbo9781139086547), *Eigenspaces of Graphs*; [Omidi & Tajbakhsh 2007](https://doi.org/10.1016/j.laa.2006.11.028), *Starlike trees are determined by their Laplacian spectrum*; [Lepović & Gutman 2002](https://doi.org/10.1016/s0012-365x(01)00169-8), *No starlike trees are cospectral*; [Merris 1990](https://doi.org/10.1002/jgt.3190140309), *The distance spectrum of a tree*; [Ruzieh & Powers 1990](https://doi.org/10.1080/03081089008818032), *The distance spectrum of the path Pₙ and the first distance eigenvector*


### Transmission-Regular Graphs and Distance Eigenvalue Bounds

`PaperLib.Combinatorics.DistanceSpectrum.TransmissionRegular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/TransmissionRegular.lean) · 8 public theorems · 0 definitions · 604 lines

Relates the quadratic embedding constant `SimpleGraph.qec` of a finite simple graph to the ordered eigenvalues `(G.isHermitian_distanceMatrix ℝ).eigenvalues₀` of its distance matrix `G.distanceMatrix ℝ`:

1. **All-ones eigenvector & zero-sum invariance**: when `PaperLib.SimpleGraph.IsTransmissionRegular G`, the all-ones vector `1 : V → ℝ` is an eigenvector of `G.distanceMatrix ℝ` with eigenvalue `(G.maxTransmission : ℝ)`, and the zero-sum hyperplane `qecZeroSumSubspace V` is invariant under `G.distanceMatrix ℝ`.
2. **Interlacing & Perron–Frobenius strict inequality**: for any connected finite simple graph `G` on `2 ≤ Fintype.card V` vertices, the second largest distance eigenvalue satisfies `(G.isHermitian_distanceMatrix ℝ).eigenvalues₀ ⟨1, hV⟩ ≤ G.qec` and `G.qec < PaperLib.SimpleGraph.distSpectralRadius G`.
3. **Exact equality for transmission-regular graphs**: when `G` is connected and transmission-regular on `2 ≤ Fintype.card V` vertices, `G.qec = (G.isHermitian_distanceMatrix ℝ).eigenvalues₀ ⟨1, hV⟩`.
4. **Concrete witnesses**: `cycleGraph 4` (`qec = δ₂ = 0`) and `pathGraph 3` (`δ₂ = 1 - √3 < -2/3 = qec`).

**Main declarations**

- `SimpleGraph.IsTransmissionRegular.distanceMatrix_mulVec_ones`: `G.distanceMatrix ℝ *ᵥ (1 : V → ℝ) = (G.maxTransmission : ℝ) • (1 : V → ℝ)`.
- `SimpleGraph.IsTransmissionRegular.qecCompressedOp_eq_restrict`: on `qecZeroSumSubspace V`, `G.qecCompressedOp x` has underlying vector `(G.distanceMatrix ℝ) *ᵥ (x : EuclideanSpace ℝ V).ofLp`.
- `SimpleGraph.eigenvalues₀_one_le_qec`: `(G.isHermitian_distanceMatrix ℝ).eigenvalues₀ ⟨1, hV⟩ ≤ G.qec`.
- `SimpleGraph.Connected.qec_lt_distSpectralRadius`: `G.qec < PaperLib.SimpleGraph.distSpectralRadius G`.
- `SimpleGraph.IsTransmissionRegular.qec_eq_eigenvalues₀_one`: `G.qec = (G.isHermitian_distanceMatrix ℝ).eigenvalues₀ ⟨1, hV⟩`.
- `SimpleGraph.qec_cycleGraph_four`, `SimpleGraph.eigenvalues₀_one_distanceMatrix_cycleGraph_four`, `SimpleGraph.eigenvalues₀_one_distanceMatrix_pathGraph_three`.

**Literature-linked results**

- *theorem, exact match* — All-ones Perron eigenvector invariance on transmission-regular graphs and exact relations between QEC(G) and the ordered eigenvalues of the distance matrix. (8 declarations; Obata & Zakiyyah 2018; Aouchiche & Hansen 2014; Stevanović & Indulal 2009)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Obata & Zakiyyah 2018](https://doi.org/10.5614/ejgta.2018.6.1.4), *Distance matrices and quadratic embedding of graphs*; [Aouchiche & Hansen 2014](https://doi.org/10.1016/j.laa.2014.06.010), *Distance spectra of graphs: A survey*; [Stevanović & Indulal 2009](https://doi.org/10.1016/j.aml.2008.11.007), *The distance spectrum and energy of the compositions of regular graphs*


### Bapat's Laplacian–Distance Identity and Goubko's Bilinear Characterization of Trees

`PaperLib.Combinatorics.DistanceSpectrum.TreeLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/TreeLaplacian.lean) · 24 public theorems · 1 definitions · 710 lines

This module develops Bapat's Laplacian–distance matrix identity for finite trees, Goubko's bilinear matrix characterization of trees (without assuming arborescent degree sum or symmetry), arborescent degree sequences, and the internal-vertex upper bound on tree distances.

**Main declarations**

- `SimpleGraph.IsArborescent`, `SimpleGraph.isArborescent_def`, `SimpleGraph.isArborescent_iff`, `SimpleGraph.isArborescent_comp_equiv`, `SimpleGraph.IsTree.isArborescent_degree`, `SimpleGraph.isTree_of_connected_of_isArborescent`, `SimpleGraph.isTree_of_isAcyclic_of_isArborescent`, `SimpleGraph.isTree_iff_connected_and_isArborescent`, `SimpleGraph.isTree_iff_isAcyclic_and_isArborescent`
- `SimpleGraph.IsTree.existsUnique_neighbor_dist_add_one`, `SimpleGraph.IsTree.sum_neighbor_dist_sub_degree_mul_dist`, `SimpleGraph.IsTree.lapMatrix_mul_distanceMatrix_apply_of_ne`, `SimpleGraph.IsTree.lapMatrix_mul_distanceMatrix_apply_self`, `SimpleGraph.IsTree.lapMatrix_mul_distanceMatrix_add_two_one`
- `SimpleGraph.isAcyclic_and_eq_one_of_laplacian_dist_eq`, `SimpleGraph.isTree_and_eq_dist_of_laplacian_dist_eq`
- `SimpleGraph.IsTree.dist_le_card_internal_add_one`, `SimpleGraph.IsTree.dist_le_card_internal_add_two`
- `SimpleGraph.isArborescent_degree_pathGraph`, `SimpleGraph.not_isArborescent_degree_top_fin_three`, `SimpleGraph.bapat_pathGraph_three_witness`, `SimpleGraph.goubko_pathGraph_three_witness`, `SimpleGraph.dist_pathGraph_three_zero_two`, `SimpleGraph.not_exists_laplacian_dist_eq_top_fin_three`, `SimpleGraph.laplacian_dist_eq_zero_top_fin_three`

**Literature-linked results**

- *theorem, exact match* — Bapat's Laplacian-distance matrix identity for finite trees, bilinear matrix characterizations of trees, and internal-vertex upper bounds on tree distances. (24 declarations; Bapat, Kirkland & Neumann 2004; Bapat 2004; Merris 1990)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Bapat, Kirkland & Neumann 2004](https://doi.org/10.1016/j.laa.2004.05.011), *On distance matrices and Laplacians*; [Bapat 2004](https://doi.org/10.1016/j.laa.2004.06.017), *Distance matrix and Laplacian of a tree with attached graphs*; [Dobrynin, Entringer & Gutman 2001](https://doi.org/10.1023/a:1010767517079), *Wiener Index of Trees: Theory and Applications*; [Merris 1990](https://doi.org/10.1002/jgt.3190140309), *The distance spectrum of a tree*


### Normalized Tree Distance Coefficients and Peak Location Conjectures

`PaperLib.Combinatorics.DistanceSpectrum.TreePeakConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/TreePeakConjecture.lean) · 42 public theorems · 8 definitions · 511 lines

Flags: 1 formalization caveat · states conjecture(s)

This module develops, under standard Lean axioms, normalized distance characteristic coefficients `SimpleGraph.normDistCoeff` and `SimpleGraph.normDistCoeffSeq` of finite simple graphs, proves Graham and Lovász's tree determinant specialization (`T.normDistCoeff 0 = |V| - 1` for `2 ≤ |V|`), formulates the open Graham–Lovász–Collins tree distance peak conjecture (`SimpleGraph.HasGrahamLovaszPeak`, `SimpleGraph.GrahamLovaszTreePeakConjectureAt`, `SimpleGraph.GrahamLovaszTreePeakConjecture`) and the block-graph distance peak conjecture of Abiad, Brimkov, Hayat, Khramova, and Koolen (`SimpleGraph.HasBlockGraphPeak`, `SimpleGraph.BlockGraphPeakConjectureAt`, `SimpleGraph.BlockGraphPeakConjecture`) as canonical `Prop` predicates, proves geometric-rescaling invariance and unconditional real-rooted log-concavity for all finite simple graphs, and establishes order-threshold sharpness at `n = 1` and `n = 2`.

**Main declarations**

- **Normalized distance characteristic coefficients & tree determinant (`SimpleGraph`)**: `normDistCoeff`, `normDistCoeff_def`, `normDistCoeff_eq_neg_coeff_div`, `Iso.normDistCoeff_eq`, `normDistCoeffSeq`, `normDistCoeffSeq_def`, `normDistCoeffSeq_apply`, `Iso.normDistCoeffSeq_eq`, `IsTree.card_blockFinset_eq`, `IsTree.distDet_eq`, `IsTree.signedDistCoeff_zero_eq`, `IsTree.normDistCoeff_zero_eq`.
- **Graham–Lovász–Collins tree peak conjecture (`SimpleGraph`)**: `HasGrahamLovaszPeak`, `hasGrahamLovaszPeak_def`, `hasGrahamLovaszPeak_iff`, `HasGrahamLovaszPeak.isUnimodalFin`, `Iso.hasGrahamLovaszPeak_iff`, `GrahamLovaszTreePeakConjectureAt`, `grahamLovaszTreePeakConjectureAt_def`, `grahamLovaszTreePeakConjectureAt_iff`, `grahamLovaszTreePeakConjectureAt_iff_forall_fintype`, `GrahamLovaszTreePeakConjectureAt.hasGrahamLovaszPeak`, `GrahamLovaszTreePeakConjecture`, `grahamLovaszTreePeakConjecture_def`, `grahamLovaszTreePeakConjecture_iff`, `GrahamLovaszTreePeakConjecture.hasGrahamLovaszPeak`.
- **Block-graph peak interval conjecture (`SimpleGraph`)**: `HasBlockGraphPeak`, `hasBlockGraphPeak_def`, `hasBlockGraphPeak_iff`, `Iso.hasBlockGraphPeak_iff`, `BlockGraphPeakConjectureAt`, `BlockGraphPeakConjecture`.
- **Geometric rescaling, unconditional log-concavity & sharpness (`SimpleGraph`)**: `isLogConcaveFin_normDistCoeffSeq_iff`, `isLogConcaveFin_signedDistCoeffSeq`, `isLogConcaveFin_normDistCoeffSeq`, `normDistCoeffSeq_top_fin_two`, `not_hasGrahamLovaszPeak_top_fin_two`, `not_grahamLovaszTreePeakConjectureAt_two`, `not_hasGrahamLovaszPeak_top_fin_one`, `not_grahamLovaszTreePeakConjectureAt_one`, `blockGraphPeakConjectureAt_two`, `not_blockGraphPeakConjectureAt_one`.

**Literature-linked results**

- *theorem, close match* — Graham-Lovász tree determinant specialization, isomorphism invariance, geometric-rescaling log-concavity lemmas, and structural bridges for distance characteristic polynomial peak predicates. (42 declarations; Graham & Lovász 1978; Collins 1989; Abiad, Brimkov, Hayat et al. 2023; Aalipour, Abiad, Berikkyzy et al. 2018)
- *conjecture, exact match* — Fixed-order open Graham-Lovász-Collins tree distance peak conjecture at vertex count n asserting that every tree on Fin n satisfies the peak condition in [⌊n/2⌋, ⌈(1 - 1/√5)n⌉]. (1 declaration; Graham & Lovász 1978; Collins 1989; Aalipour, Abiad, Berikkyzy et al. 2018)
- *conjecture, exact match* — Canonical open Graham-Lovász-Collins conjecture asserting that for every tree on n ≥ 3 vertices, the normalized distance characteristic coefficient sequence has a mode in [⌊n/2⌋, ⌈(1 - 1/√5)n⌉]. (1 declaration; Graham & Lovász 1978; Collins 1989; Aalipour, Abiad, Berikkyzy et al. 2018)
- *conjecture, exact match* — Fixed-order open block-graph distance peak conjecture at vertex count n asserting that every block graph on Fin n has a signed distance characteristic coefficient mode in [⌊n/3⌋, ⌊n/2⌋]. (1 declaration; Abiad, Brimkov, Hayat et al. 2023; Graham & Lovász 1978)
- *conjecture, exact match* — Canonical open conjecture of Abiad, Brimkov, Hayat, Khramova, and Koolen asserting that for every block graph on n ≥ 2 vertices, the signed distance characteristic coefficient sequence has a mode in [⌊n/3⌋, ⌊n/2⌋]. (1 declaration; Abiad, Brimkov, Hayat et al. 2023; Graham & Lovász 1978)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Graham & Lovász 1978](https://doi.org/10.1016/0001-8708(78)90005-1), *Distance matrix polynomials of trees*; [Collins 1989](https://doi.org/10.1016/0166-218x(89)90044-9), *On a conjecture of Graham and Lovász about distance matrices*; [Abiad, Brimkov, Hayat et al. 2023](https://doi.org/10.1016/j.laa.2023.03.027), *Extending a conjecture of Graham and Lovász on the distance characteristic polynomial*; [Aalipour, Abiad, Berikkyzy et al. 2018](https://doi.org/10.13001/1081-3810.3493), *Proof of a Conjecture of Graham and Lovasz concerning Unimodality of Coefficients of the Distance Characteristic Polynomial of a Tree*


### Distance Matrix Determinants of Trees, Cycles, and Unicyclic Graphs

`PaperLib.Combinatorics.DistanceSpectrum.UnicyclicDeterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceSpectrum/UnicyclicDeterminant.lean) · 15 public theorems · 10 definitions · 1,463 lines

This module proves the planted-tree determinant collapse onto induced subgraphs with equal cyclomatic number, the Graham–Pollack determinant formula for paths and finite trees, the even- and odd-cycle pendant-path determinant formulas, the Bapat–Kirkland–Neumann determinant formulas for unicyclic graphs, and concrete positive and negative witnesses.

**Main declarations**

- **Planted-tree determinant collapse (`SimpleGraph`)**: `det_distanceMatrix_eq_attachPendantPaths_of_embedding`, `det_distanceMatrix_eq_attachPendantPaths_of_cyclomaticNumber_eq`.
- **Graham–Pollack formula (`SimpleGraph`)**: `det_distanceMatrix_pathGraph`, `det_distanceMatrix_isTree`.
- **Cycle and pendant-cycle determinants (`SimpleGraph`)**: `det_distanceMatrix_cycleGraph_even`, `det_distanceMatrix_cycleGraph_attachPendantPaths_even`, `det_distanceMatrix_cycleGraph_attachPendantPaths_odd_zero`, `det_distanceMatrix_cycleGraph_attachPendantPaths_odd_succ`, `det_distanceMatrix_cycleGraph_attachPendantPaths_odd`.
- **Unicyclic graph determinants (`SimpleGraph`)**: `det_distanceMatrix_isUnicyclic_even`, `det_distanceMatrix_isUnicyclic_odd`.
- **Concrete witnesses (`SimpleGraph`)**: `det_distanceMatrix_pathGraph_four`, `det_distanceMatrix_cycleGraph_three`, `det_distanceMatrix_cycleGraph_four`, `not_det_distanceMatrix_attachPendantPaths_indep_disconnected`.

**Literature-linked results**

- *theorem, exact match* — Planted-tree determinant collapse onto equal-cyclomatic-number induced subgraphs, the Graham-Pollack tree distance determinant formula, cycle-with-pendant-paths formulas, and the Bapat-Kirkland-Neumann determinant theorem for unicyclic graphs. (15 declarations; Bapat, Kirkland & Neumann 2004; Graham, Hoffman & Hosoya 1977; Bapat 2005)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bapat, Kirkland & Neumann 2004](https://doi.org/10.1016/j.laa.2004.05.011), *On distance matrices and Laplacians*; [Graham, Hoffman & Hosoya 1977](https://doi.org/10.1002/jgt.3190010116), *On the distance matrix of a directed graph*; [Bapat 2005](https://doi.org/10.1016/j.laa.2005.02.022), *Determinant of the distance matrix of a tree with matrix weights*


