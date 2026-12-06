# Skew Spectrum

Area `PaperLib.Combinatorics.SkewSpectrum` of DeepMind's PaperLib: 10 modules, 451 public theorems, 64 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BipartiteRigidity` | 27 | Bipartite Skew Spectral Radius and Sign-Diagonal Similarity Rigidity |
| `BlockDiagonal` | 20 | Block-Diagonal Disjoint Sums, Isolated Vertices, and Reindexing for Skew Spectra |
| `EdgeDeletion` | 15 | Edge Deletion Recurrences for Skew Characteristic Polynomials |
| `MatchingSachs` | 60 | Matching Polynomials, Elementary Even Subgraphs, and the Skew Sachs Coefficient Theorem |
| `OddCycleCospectral` | 40 | Odd-Cycle Graph Cospectrality and Matching Polynomial Equivalence |
| `SkewAdjacency` | 88 | Orientations, Skew Adjacency Matrices, and Odd-Cycle Graphs |
| `SkewEnergy` | 58 | Skew Energy, Coulson Integral Formula, Coefficient Quasi-Order, and Vertex Switching |
| `SkewSpectralRadius` | 59 | Skew Spectral Radius, Variational Characterization, and Strict Edge-Deletion Monotonicity |
| `Unicyclic` | 24 | Unicyclic Skew Sachs Coefficients, Quasi-Order Dominance, and Extremal Orientations |
| `UnicyclicSwitching` | 60 | Acyclic and Unicyclic Switching Equivalence and Cycle Orientation Classification |

### Bipartite Skew Spectral Radius and Sign-Diagonal Similarity Rigidity

`PaperLib.Combinatorics.SkewSpectrum.BipartiteRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SkewSpectrum/BipartiteRigidity.lean) · 27 public theorems · 1 definitions · 967 lines

This module develops the skew spectral radius theory of bipartite simple graphs and establishes Cavers et al.'s bipartite spectral-radius equality and sign-diagonal similarity rigidity theorem.

**Main declarations**

- **Canonical bipartite skew adjacency matrix (`SimpleGraph`)**: `SimpleGraph.bipartiteSkewAdjMatrix`, `SimpleGraph.bipartiteSkewAdjMatrix_def`, `SimpleGraph.bipartiteSkewAdjMatrix_of_not_adj`, `SimpleGraph.bipartiteSkewAdjMatrix_of_adj_of_mem_of_notMem`, `SimpleGraph.bipartiteSkewAdjMatrix_of_adj_of_notMem_of_mem`, `SimpleGraph.bipartiteSkewAdjMatrix_of_mem_of_mem`, `SimpleGraph.bipartiteSkewAdjMatrix_of_notMem_of_notMem`, `SimpleGraph.transpose_bipartiteSkewAdjMatrix`, `SimpleGraph.isSkewAdjMatrix_bipartiteSkewAdjMatrix`, `SimpleGraph.IsBipartiteWith.mem_left_iff_notMem_left_of_adj`, `SimpleGraph.IsBipartiteWith.isSkewAdjMatrix_bipartiteSkewAdjMatrix`.
- **Bipartite spectral-radius equality (`SimpleGraph`)**: `SimpleGraph.realSpectralRadius_bipartiteSkewAdjMatrix`, `SimpleGraph.IsBipartite.skewSpectralRadius_eq_adjSpectralRadius`, `SimpleGraph.bipartiteSkewAdjMatrix_range_inl_eq_fromBlocks`, `SimpleGraph.isSkewAdjMatrix_fromBlocks_of_adjMatrix_eq_fromBlocks`, `SimpleGraph.isSkewAdjMatrix_eq_fromBlocks_of_adjMatrix_eq_fromBlocks`, `SimpleGraph.realSpectralRadius_fromBlocks_eq_adjSpectralRadius`, `SimpleGraph.blockBipartite_skewSpectralRadius_eq_adjSpectralRadius`, `SimpleGraph.blockBipartite_skewSpectralRadius_eq_realSpectralRadius_fromBlocks`.
- **Connected bipartite sign-diagonal similarity rigidity (`SimpleGraph`)**: `SimpleGraph.Connected.bipartite_realSpectralRadius_eq_iff_exists_sign_diagonal`, `SimpleGraph.Connected.blockBipartite_realSpectralRadius_eq_iff_exists_sign_diagonal`, `SimpleGraph.Connected.blockBipartite_fromBlocks_eq_iff_exists_sign_diagonal`, `SimpleGraph.Connected.charpoly_eq_bipartiteSkewAdjMatrix`, `SimpleGraph.Connected.charpoly_eq_of_isBipartite_of_forall_realSpectralRadius_eq`.
- **Concrete `[Nontrivial]` witnesses and sharpness counterexample (`SimpleGraph`)**: `SimpleGraph.skewSpectralRadius_completeBipartiteGraph_fin_two_two`, `SimpleGraph.realSpectralRadius_bipartiteSkewAdjMatrix_completeBipartite_fin_two_two`, `SimpleGraph.exists_isSkewAdjMatrix_completeBipartite_fin_two_two_sqrt_two`, `SimpleGraph.exists_not_connected_bipartite_eq_radius_not_sign_similar`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Bipartite skew-adjacency matrices and spectral orientation rigidity. (27 declarations; Cavers, Cioabă, Fallat et al. 2012; Hou & Lei 2011; Tian 2011)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Cavers, Cioabă, Fallat et al. 2012](https://doi.org/10.1016/j.laa.2012.01.019), *Skew-adjacency matrices of graphs*; [Hou & Lei 2011](https://doi.org/10.37236/643), *Characteristic Polynomials of Skew-Adjacency Matrices of Oriented Graphs*; [Tian 2011](https://doi.org/10.1016/j.laa.2011.04.007), *On the skew energy of orientations of hypercubes*


### Block-Diagonal Disjoint Sums, Isolated Vertices, and Reindexing for Skew Spectra

`PaperLib.Combinatorics.SkewSpectrum.BlockDiagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SkewSpectrum/BlockDiagonal.lean) · 20 public theorems · 1 definitions · 454 lines

This module provides isolated-vertex reduction, equivalence reindexing invariance, and block-diagonal Cauchy-convolution and quasi-order monotonicity lemmas for `Matrix.skewCharpolyCoeff`, `Matrix.SkewCoeffLe`, and `Matrix.SkewCoeffLt`, together with induced-subgraph and disjoint-union `SimpleGraph.IsSkewAdjMatrix` constructors and graph-isomorphism transfer lemmas.

**Main declarations**

- **Isolated vertices and reindexing (`Matrix`)**: `Matrix.charpoly_eq_X_mul_submatrix_erase`, `Matrix.skewCharpolyCoeff_submatrix_erase`, `Matrix.skewCharpolyCoeff_submatrix_equiv`, `Matrix.skewCharpolyCoeff_reindex`, `Matrix.SkewCoeffLe.reindex`, `Matrix.SkewCoeffLt.reindex`.
- **Block-diagonal disjoint sums (`Matrix`)**: `Matrix.skewCharpolyCoeff_fromBlocks_zero`, `Matrix.skewCharpolyCoeff_fromBlocks_zero_two_mul`, `Matrix.SkewCoeffLe.fromBlocks_zero`, `Matrix.SkewCoeffLt.fromBlocks_zero_left`, `Matrix.SkewCoeffLt.fromBlocks_zero_right`.
- **Induced subgraphs, disjoint sums, and isomorphism transfer (`SimpleGraph`)**: `SimpleGraph.IsSkewAdjMatrix.induce`, `SimpleGraph.IsSkewAdjMatrix.sum`, `SimpleGraph.IsSkewAdjMatrix.charpoly_eq_X_mul_induce_of_degree_eq_zero`, `SimpleGraph.IsSkewAdjMatrix.skewCharpolyCoeff_induce_of_degree_eq_zero`, `SimpleGraph.Iso.skewCoeffLe_reindex_iff`, `SimpleGraph.Iso.skewCoeffLt_reindex_iff`.
- **Concrete witness (`SimpleGraph`)**: `SimpleGraph.isSkewAdjMatrix_sum_cycleGraph_four_neg`, `SimpleGraph.skewCharpolyCoeff_fromBlocks_cycleGraph_four_neg_four`, `SimpleGraph.skewCoeffLt_fromBlocks_cycleGraph_four_left`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Block-diagonal reductions and vertex-erasure recurrences for skew characteristic coefficients. (20 declarations; Cavers, Cioabă, Fallat et al. 2012; Hou & Lei 2011)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Cavers, Cioabă, Fallat et al. 2012](https://doi.org/10.1016/j.laa.2012.01.019), *Skew-adjacency matrices of graphs*; [Hou & Lei 2011](https://doi.org/10.37236/643), *Characteristic Polynomials of Skew-Adjacency Matrices of Oriented Graphs*


### Edge Deletion Recurrences for Skew Characteristic Polynomials

`PaperLib.Combinatorics.SkewSpectrum.EdgeDeletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SkewSpectrum/EdgeDeletion.lean) · 15 public theorems · 3 definitions · 943 lines

This module develops matrix and graph edge-deletion operations (`Matrix.deleteEdgeMatrix`) and proves the Hou–Lei non-even-cycle edge-deletion characteristic polynomial identity together with its even-coefficient and pendant-edge specializations, plus the canonical linear-order skew adjacency matrix and concrete witnesses on `pawGraph` and `C₄`.

**Main declarations**

- **Matrix edge deletion (`Matrix`)**: `Matrix.deleteEdgeMatrix`, `Matrix.deleteEdgeMatrix_def`, `Matrix.deleteEdgeMatrix_apply_of_eq`, `Matrix.deleteEdgeMatrix_apply_of_ne`, `Matrix.deleteEdgeMatrix_apply`, `Matrix.transpose_deleteEdgeMatrix_eq_neg`.
- **Non-even-cycle and pendant edge-deletion recurrences (`SimpleGraph`)**: `SimpleGraph.IsSkewAdjMatrix.deleteEdges_singleton`, `SimpleGraph.IsSkewAdjMatrix.charpoly_eq_deleteEdgeMatrix_add_submatrix`, `SimpleGraph.IsSkewAdjMatrix.charpoly_eq_deleteEdgeMatrix_add_submatrix_of_simpleCycle`, `SimpleGraph.IsSkewAdjMatrix.skewCharpolyCoeff_eq_deleteEdgeMatrix_add_submatrix`, `SimpleGraph.IsSkewAdjMatrix.skewCharpolyCoeff_eq_erase_add_erase_of_degree_eq_one`.
- **Canonical linear-order orientation and concrete witnesses (`SimpleGraph`)**: `SimpleGraph.linearOrderSkewAdjMatrix`, `SimpleGraph.linearOrderSkewAdjMatrix_def`, `SimpleGraph.linearOrderSkewAdjMatrix_apply`, `SimpleGraph.isSkewAdjMatrix_linearOrderSkewAdjMatrix`, `SimpleGraph.skewCharpolyCoeff_pawGraph_four`, `SimpleGraph.not_charpoly_eq_deleteEdgeMatrix_add_submatrix_cycleGraph_four`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Edge-deletion formulas and linear-order skew-adjacency matrix identities. (15 declarations; Cavers, Cioabă, Fallat et al. 2012; Adiga, Balakrishnan & So 2009; Hou & Lei 2011)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Cavers, Cioabă, Fallat et al. 2012](https://doi.org/10.1016/j.laa.2012.01.019), *Skew-adjacency matrices of graphs*; [Adiga, Balakrishnan & So 2009](https://doi.org/10.1016/j.laa.2009.11.034), *The skew energy of a digraph*; [Hou & Lei 2011](https://doi.org/10.37236/643), *Characteristic Polynomials of Skew-Adjacency Matrices of Oriented Graphs*


### Matching Polynomials, Elementary Even Subgraphs, and the Skew Sachs Coefficient Theorem

`PaperLib.Combinatorics.SkewSpectrum.MatchingSachs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SkewSpectrum/MatchingSachs.lean) · 60 public theorems · 20 definitions · 1,343 lines

This module develops `k`-vertex matchings, the matching polynomial `m(G, x)`, the complex identity relating `(-i)^n m(G, ix)` to `Matrix.skewCharpolyCoeff`, even dicycles and their bridge to `SimpleGraph.IsOddCycleGraph`, elementary even subgraphs (`SimpleGraph.ElemEvenSubgraph`), routings, cycle signs, and the Hou–Gutman / Cavers et al. skew Sachs coefficient theorem.

**Main declarations**

- `SimpleGraph.IsKMatching`, `SimpleGraph.kMatchings`, `SimpleGraph.matchingCount`, `SimpleGraph.matchingPoly`, `SimpleGraph.coeff_matchingPoly`, `SimpleGraph.neg_I_pow_mul_matchingPoly_comp_I_mul_X`, `SimpleGraph.charpoly_map_complex_eq_matchingPoly_iff`, `SimpleGraph.IsSkewAdjMatrix.charpoly_map_complex_eq_matchingPoly_iff_even`: `k`-vertex matchings, `m_k(G)`, `m(G, x)`, and complex substitution equivalence.
- `SimpleGraph.IsEvenDicycle`, `SimpleGraph.IsEvenDicycle.not_isOddCycleGraph`, `SimpleGraph.not_isOddCycleGraph_iff_exists_isEvenDicycle`: even dicycles and equivalence with the failure of `SimpleGraph.IsOddCycleGraph`.
- `SimpleGraph.cycleSupport`, `SimpleGraph.ElemEvenSubgraph`, `SimpleGraph.IsElemEvenSubgraph`, `SimpleGraph.toElemEvenSubgraph`, `SimpleGraph.ElemEvenSubgraph.cycleCount`, `SimpleGraph.dicycleSign`, `SimpleGraph.cycleSign`, `SimpleGraph.ElemEvenSubgraph.posCycleCount`, `SimpleGraph.ElemEvenSubgraph.negCycleCount`, `SimpleGraph.routings`, `SimpleGraph.elemEvenSubgraphs`: elementary even subgraphs `\mathcal{U}_k`, routings, cycle signs, and `c^+(U)`, `c^-(U)`.
- `SimpleGraph.IsSkewAdjMatrix.skewCharpolyCoeff_eq_matchingCount_add_sum_of_even`: skew Sachs coefficient theorem for even-indexed coefficients of a skew adjacency matrix.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Sachs coefficient theorem, k-matchings, and even-dicycle expansions for skew-adjacency polynomials. (60 declarations; Cavers, Cioabă, Fallat et al. 2012; Hou & Lei 2011)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Cavers, Cioabă, Fallat et al. 2012](https://doi.org/10.1016/j.laa.2012.01.019), *Skew-adjacency matrices of graphs*; [Hou & Lei 2011](https://doi.org/10.37236/643), *Characteristic Polynomials of Skew-Adjacency Matrices of Oriented Graphs*


### Odd-Cycle Graph Cospectrality and Matching Polynomial Equivalence

`PaperLib.Combinatorics.SkewSpectrum.OddCycleCospectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SkewSpectrum/OddCycleCospectral.lean) · 40 public theorems · 5 definitions · 808 lines

This module proves the Cavers et al. characterization of finite odd-cycle graphs via skew characteristic polynomials, matching polynomials, and uniform skew spectral radii.

**Main declarations**

- **Forward direction and uniform skew spectral radius**: `SimpleGraph.IsOddCycleGraph.skewCharpolyCoeff_eq_matchingCount`, `SimpleGraph.IsOddCycleGraph.charpoly_map_complex_eq_matchingPoly`, `SimpleGraph.IsOddCycleGraph.charpoly_eq_of_isSkewAdjMatrix`, `SimpleGraph.IsOddCycleGraph.realSpectralRadius_eq_skewSpectralRadius`, `SimpleGraph.IsOddCycleGraph.realSpectralRadius_eq_of_isSkewAdjMatrix`, `SimpleGraph.IsTree.realSpectralRadius_eq_skewSpectralRadius`, `SimpleGraph.IsTree.realSpectralRadius_eq_of_isSkewAdjMatrix`.
- **Cycle edge sets, edge-flipping, and shortest-even-cycle Sachs expansion**: `SimpleGraph.dicycleEdges`, `SimpleGraph.cycleEdges`, `SimpleGraph.IsEvenDicycle.card_dicycleEdges`, `SimpleGraph.IsEvenDicycle.eq_or_eq_inv_of_dicycleEdges_eq`, `SimpleGraph.IsEvenDicycle.pair_inv_eq_of_dicycleEdges_eq`, `SimpleGraph.flipEdges`, `SimpleGraph.flipEdge`, `SimpleGraph.IsSkewAdjMatrix.flipEdges`, `SimpleGraph.IsSkewAdjMatrix.flipEdge`, `SimpleGraph.IsEvenDicycle.dicycleSign_flipEdges`, `SimpleGraph.IsEvenDicycle.cycleSign_flipEdges`, `SimpleGraph.IsEvenDicycle.cycleSign_flipEdge`, `SimpleGraph.evenCyclesOfLen`, `SimpleGraph.IsSkewAdjMatrix.skewCharpolyCoeff_eq_of_min_evenDicycle`.
- **Converse and main TFAE equivalences**: `SimpleGraph.exists_isSkewAdjMatrix_charpoly_ne_of_not_isOddCycleGraph`, `SimpleGraph.isOddCycleGraph_tfae`, `SimpleGraph.isOddCycleGraph_iff_forall_isSkewAdjMatrix_charpoly_eq_matchingPoly`, `SimpleGraph.forall_isSkewAdjMatrix_charpoly_eq_iff_isOddCycleGraph`.
- **Concrete `[Nontrivial]` witnesses**: `SimpleGraph.forall_isSkewAdjMatrix_charpoly_eq_top_fin_three`, `SimpleGraph.charpoly_map_complex_eq_matchingPoly_top_fin_three`, `SimpleGraph.exists_isSkewAdjMatrix_charpoly_ne_cycleGraph_four`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Odd-unicyclic cospectrality, orientation sign-flipping, and matching-polynomial equivalence. (40 declarations; Cavers, Cioabă, Fallat et al. 2012; Hou & Lei 2011; Gong & Xu 2011)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Cavers, Cioabă, Fallat et al. 2012](https://doi.org/10.1016/j.laa.2012.01.019), *Skew-adjacency matrices of graphs*; [Hou & Lei 2011](https://doi.org/10.37236/643), *Characteristic Polynomials of Skew-Adjacency Matrices of Oriented Graphs*; [Gong & Xu 2011](https://doi.org/10.1016/j.laa.2011.03.067), *3-Regular digraphs with optimum skew energy*


### Orientations, Skew Adjacency Matrices, and Odd-Cycle Graphs

`PaperLib.Combinatorics.SkewSpectrum.SkewAdjacency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SkewSpectrum/SkewAdjacency.lean) · 88 public theorems · 12 definitions · 903 lines

Flags: 1 formalization caveat

This module builds the combinatorial and linear-algebraic foundation for the skew spectrum of simple graphs: edge orientations as sign functions bridged canonically to `TauCeti.DoubledQuiver.Orientation` and `(Graph.ofSimpleGraph G).Orientation`, real skew adjacency matrices `SimpleGraph.IsSkewAdjMatrix`, sign-diagonal similarity and graph-isomorphism invariance, vanishing of odd-indexed skew characteristic polynomial coefficients via `PaperLib.LinearAlgebra.Determinant.Pfaffian` and `Matrix.charpoly_coeff_eq_sum_minors`, and odd-cycle graphs (`SimpleGraph.IsOddCycleGraph`) together with their interaction with König's bipartiteness theorem.

**Main declarations**

- `SimpleGraph.IsOrientation`, `SimpleGraph.isOrientation_def`, `SimpleGraph.isOrientation_iff`: edge orientations as antisymmetric `{-1, 0, 1}`-valued sign functions supported on adjacent pairs, bridged via `SimpleGraph.isOrientationEquivDoubledQuiver` and `SimpleGraph.isOrientationEquivGraphOrientation` to `TauCeti.DoubledQuiver.Orientation` and `(Graph.ofSimpleGraph G).Orientation`, with order-free existence `SimpleGraph.defaultSignOrientation` and finiteness `SimpleGraph.finite_setOf_isOrientation`.
- `Matrix.diagonal_mul_diagonal_eq_one`, `Matrix.inv_diagonal_eq_self`: involutive sign-diagonal matrix identities for diagonal matrices with entries in `{-1, 1}`.
- `SimpleGraph.skewAdjMatrix`, `SimpleGraph.IsSkewAdjMatrix`, `SimpleGraph.isSkewAdjMatrix_def`, `SimpleGraph.isSkewAdjMatrix_iff`: skew adjacency matrices of orientations and real skew adjacency matrices of a simple graph, with sign-diagonal conjugation invariance (`SimpleGraph.IsSkewAdjMatrix.sign_diagonal_conj`), isomorphism reindexing (`SimpleGraph.Iso.isSkewAdjMatrix_reindex`), characterizations via orientations, entrywise absolute value, and entrywise square (`isSkewAdjMatrix_iff_exists_isOrientation`, `isSkewAdjMatrix_iff_transpose_and_abs`, `isSkewAdjMatrix_iff_transpose_and_sq`), existence, finiteness, and `[Nontrivial]` / finite-graph positive and negative witnesses.
- `Matrix.skewCharpolyCoeff`, `Matrix.skewCharpolyCoeff_def`, `Matrix.skewCharpolyCoeff_eq_sum_minors`, `Matrix.IsAlternating.skewCharpolyCoeff_eq_zero_of_odd`, `Matrix.skewCharpolyCoeff_eq_zero_of_transpose_eq_neg_of_odd`, `SimpleGraph.IsSkewAdjMatrix.skewCharpolyCoeff_eq_zero_of_odd`, `SimpleGraph.IsSkewAdjMatrix.charpoly_eq_iff_skewCharpolyCoeff_eq_of_even`: guarded coefficients `c_k(S) = [x^{n - k}] charpoly(S)` of the characteristic polynomial, principal-minor expansion, odd-index vanishing for alternating matrices over every commutative ring, and even-coefficient determination of the skew characteristic polynomial.
- `SimpleGraph.IsOddCycleGraph`, `SimpleGraph.isOddCycleGraph_def`, `SimpleGraph.isOddCycleGraph_iff`: graphs in which every cycle has odd length, closed under injective homomorphisms, embeddings, induced subgraphs, subgraphs, and spanning subgraphs, together with `SimpleGraph.isAcyclic_iff_isBipartite_and_isOddCycleGraph`, `SimpleGraph.isTree_iff_connected_and_isBipartite_and_isOddCycleGraph`, and witnesses on `K₃` and `C₄`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Graph orientations, skew-adjacency matrices, and skew characteristic polynomial coefficients. (88 declarations; Cavers, Cioabă, Fallat et al. 2012; Adiga, Balakrishnan & So 2009; Hou & Lei 2011)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Cavers, Cioabă, Fallat et al. 2012](https://doi.org/10.1016/j.laa.2012.01.019), *Skew-adjacency matrices of graphs*; [Adiga, Balakrishnan & So 2009](https://doi.org/10.1016/j.laa.2009.11.034), *The skew energy of a digraph*; [Hou & Lei 2011](https://doi.org/10.37236/643), *Characteristic Polynomials of Skew-Adjacency Matrices of Oriented Graphs*


### Skew Energy, Coulson Integral Formula, Coefficient Quasi-Order, and Vertex Switching

`PaperLib.Combinatorics.SkewSpectrum.SkewEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SkewSpectrum/SkewEnergy.lean) · 58 public theorems · 8 definitions · 1,153 lines

This module develops the **skew energy** $\mathcal{E}_s(S) = \sum_{\lambda \in \mathrm{Sp}(S)} |\lambda|$ of real skew-symmetric matrices and oriented graphs (`Matrix.skewEnergy`), proves nonnegativity and edge-count evaluation of `Matrix.skewCharpolyCoeff`, derives the Coulson-type logarithmic integral formula on both $(0, \infty)$ and $\mathbb{R}$, establishes monotonicity and strict equality rigidity for the coefficientwise skew quasi-order (`Matrix.SkewCoeffLe`, `Matrix.SkewCoeffLt`), and proves switching-equivalence invariance (`Matrix.SwitchingEquiv`) via sign-diagonal conjugation.

**Main declarations**

- **Skew characteristic polynomial coefficients**: `Matrix.IsAlternating.skewCharpolyCoeff_nonneg`, `Matrix.skewCharpolyCoeff_nonneg_of_transpose_eq_neg`, `SimpleGraph.IsSkewAdjMatrix.skewCharpolyCoeff_nonneg`, `SimpleGraph.IsSkewAdjMatrix.skewCharpolyCoeff_two`.
- **Skew energy and Coulson integral formula**: `Matrix.skewEnergy`, `Matrix.skewEnergy_def`, `Matrix.skewEnergy_nonneg`, `Matrix.skewEnergy_of_charpoly_eq`, `Matrix.skewEnergy_reindex`, `Matrix.skewEnergy_conj_of_mul_eq_one`, `Matrix.skewEnergy_sign_diagonal_conj`, `Matrix.skewEnergy_neg`, `Matrix.skewEnergy_zero`, `Matrix.skewEnergy_isEmpty`, `Matrix.skewEnergy_eq_sum_abs_eigenvalues`, `Matrix.integrableOn_skewEnergy_Ioi`, `Matrix.integrable_skewEnergy`, `Matrix.two_div_pi_mul_integral_Ioi_skewEnergy`, `Matrix.one_div_pi_mul_integral_skewEnergy`, `Matrix.skewEnergy_eq_two_mul_sqrt_of_quartic`.
- **Coefficientwise skew quasi-order**: `Matrix.SkewCoeffLe`, `Matrix.skewCoeffLe_def`, `Matrix.skewCoeffLe_iff`, `Matrix.SkewCoeffLt`, `Matrix.skewCoeffLt_def`, `Matrix.skewCoeffLt_iff`, `Matrix.SkewCoeffLe.refl`, `Matrix.SkewCoeffLe.trans`, `Matrix.SkewCoeffLe.trans_skewCoeffLt`, `Matrix.SkewCoeffLt.trans_skewCoeffLe`, `Matrix.SkewCoeffLt.trans`, `Matrix.SkewCoeffLe.skewEnergy_le`, `Matrix.SkewCoeffLt.skewEnergy_lt`, `Matrix.eq_of_skewCoeffLe_of_skewEnergy_eq`.
- **Vertex switching and switching equivalence**: `Matrix.switchVerts`, `Matrix.switchVerts_def`, `Matrix.switchVerts_apply`, `Matrix.SwitchingEquiv`, `Matrix.switchingEquiv_def`, `Matrix.switchingEquiv_iff`, `Matrix.switchingEquiv_iff_exists_switchVerts`, `Matrix.switchingEquiv_iff_reflTransGen_switchVerts`, `Matrix.SwitchingEquiv.refl`, `Matrix.SwitchingEquiv.symm`, `Matrix.SwitchingEquiv.trans`, `SimpleGraph.IsSkewAdjMatrix.switchVerts`, `SimpleGraph.IsSkewAdjMatrix.switchingEquiv`, `Matrix.SwitchingEquiv.charpoly_eq`, `Matrix.SwitchingEquiv.skewEnergy_eq`, `SimpleGraph.Iso.skewEnergy_reindex`.
- **Concrete witnesses**: `SimpleGraph.skewAdjMatrixCycleGraphFourNeg`, `SimpleGraph.skewAdjMatrixCycleGraphFourPos`, `SimpleGraph.isSkewAdjMatrix_cycleGraph_four_neg`, `SimpleGraph.isSkewAdjMatrix_cycleGraph_four_pos`, `SimpleGraph.charpoly_cycleGraph_four_neg`, `SimpleGraph.charpoly_cycleGraph_four_pos`, `SimpleGraph.skewEnergy_cycleGraph_four_neg`, `SimpleGraph.skewEnergy_cycleGraph_four_pos`, `SimpleGraph.not_switchingEquiv_cycleGraph_four`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Skew energy of oriented graphs, Hermitian lifts, and Coulson-type coefficient bounds. (58 declarations; Adiga, Balakrishnan & So 2009; Gong & Xu 2011; Tian 2011)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Adiga, Balakrishnan & So 2009](https://doi.org/10.1016/j.laa.2009.11.034), *The skew energy of a digraph*; [Gong & Xu 2011](https://doi.org/10.1016/j.laa.2011.03.067), *3-Regular digraphs with optimum skew energy*; [Tian 2011](https://doi.org/10.1016/j.laa.2011.04.007), *On the skew energy of orientations of hypercubes*


### Skew Spectral Radius, Variational Characterization, and Strict Edge-Deletion Monotonicity

`PaperLib.Combinatorics.SkewSpectrum.SkewSpectralRadius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SkewSpectrum/SkewSpectralRadius.lean) · 59 public theorems · 4 definitions · 1,292 lines

This module develops the spectral radius theory of real skew-symmetric matrices and the maximum skew spectral radius `SimpleGraph.skewSpectralRadius` ($\rho_s(G)$) of finite simple graphs directly on top of `Matrix.realSpectralRadius`.

**Main declarations**

- **Symmetric block lift and spectral bridges (`Matrix`)**: `Matrix.skewSymmBlockMatrix`, `Matrix.skewSymmBlockMatrix_def`, `Matrix.isSymm_skewSymmBlockMatrix`, `Matrix.skewSymmBlockMatrix_mul_self`, `Matrix.skewSymmBlockMatrix_mulVec_sumElim`, `Matrix.sumElim_dotProduct_skewSymmBlockMatrix_mulVec`, `Matrix.dotProduct_mulVec_self_eq_zero_of_transpose_eq_neg`, `Matrix.two_mul_dotProduct_mulVec_eq_sum_sub`, `Matrix.norm_le_realSpectralRadius_of_isRoot_charpoly`, `Matrix.realSpectralRadius_eq_of_charpoly_eq`, `Matrix.realSpectralRadius_neg`, `Matrix.realSpectralRadius_reindex`, `Matrix.realSpectralRadius_conj_of_mul_eq_one`, `Matrix.realSpectralRadius_orthogonal_conj`, `Matrix.realSpectralRadius_sign_diagonal_conj`, `Matrix.re_eq_zero_of_isRoot_charpoly_of_transpose_eq_neg`, `Matrix.realSpectralRadius_eq_maxEigenvalue_skewSymmBlockMatrix`, `Matrix.realSpectralRadius_sq_eq_maxEigenvalue_transpose_mul_self`, `Matrix.realSpectralRadius_eq_sqrt_maxEigenvalue_transpose_mul_self`, `Matrix.isRoot_charpoly_I_mul_realSpectralRadius`, `Matrix.isRoot_charpoly_neg_I_mul_realSpectralRadius`, `Matrix.isRoot_charpoly_I_mul_realSpectralRadius_or_neg`, `Matrix.exists_isRoot_charpoly_and_norm_eq_realSpectralRadius`.
- **Bilinear Rayleigh characterization (`Matrix`)**: `Matrix.two_mul_dotProduct_mulVec_le_realSpectralRadius`, `Matrix.two_mul_dotProduct_mulVec_eq_realSpectralRadius_iff`, `Matrix.exists_unit_pair_realSpectralRadius`, `Matrix.le_realSpectralRadius_of_le_two_mul_dotProduct_mulVec`, `Matrix.realSpectralRadius_le_of_forall_two_mul_dotProduct_mulVec_le`.
- **Maximum skew spectral radius (`SimpleGraph`)**: `SimpleGraph.skewAdjMatrixFinset`, `SimpleGraph.mem_skewAdjMatrixFinset`, `SimpleGraph.skewAdjMatrixFinset_nonempty`, `SimpleGraph.skewSpectralRadius`, `SimpleGraph.skewSpectralRadius_def`, `SimpleGraph.IsSkewAdjMatrix.realSpectralRadius_le`, `SimpleGraph.exists_isSkewAdjMatrix_realSpectralRadius_eq`, `SimpleGraph.skewSpectralRadius_le_iff`, `SimpleGraph.skewSpectralRadius_nonneg`, `SimpleGraph.skewSpectralRadius_bot`, `SimpleGraph.skewSpectralRadius_isEmpty`, `SimpleGraph.Iso.skewSpectralRadius_eq`, `SimpleGraph.IsSkewAdjMatrix.realSpectralRadius_le_adjSpectralRadius`, `SimpleGraph.skewSpectralRadius_le_adjSpectralRadius`, `SimpleGraph.IsSkewAdjMatrix.realSpectralRadius_eq_skewSpectralRadius_of_forall_eq`, `SimpleGraph.IsSkewAdjMatrix.realSpectralRadius_eq_skewSpectralRadius_of_forall_charpoly_eq`.
- **Subgraph and strict edge-deletion monotonicity (`SimpleGraph`)**: `SimpleGraph.extendSkewAdjMatrix`, `SimpleGraph.extendSkewAdjMatrix_def`, `SimpleGraph.isSkewAdjMatrix_extendSkewAdjMatrix`, `SimpleGraph.two_mul_dotProduct_mulVec_extendSkewAdjMatrix_sub`, `SimpleGraph.skewSpectralRadius_mono`, `SimpleGraph.Connected.eq_of_le_of_skewSpectralRadius_eq`, `SimpleGraph.Connected.skewSpectralRadius_eq_iff_eq_of_le`, `SimpleGraph.Connected.skewSpectralRadius_lt_of_lt`, `SimpleGraph.Connected.skewSpectralRadius_deleteEdges_singleton_lt`, `SimpleGraph.skewSpectralRadius_top_fin_two`, `SimpleGraph.skewSpectralRadius_bot_fin_two`, `SimpleGraph.exists_lt_skewSpectralRadius_eq_of_not_connected`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Skew spectral radius, symmetric block lifts, and extremal orientations. (59 declarations; Cavers, Cioabă, Fallat et al. 2012; Adiga, Balakrishnan & So 2009; Tian 2011)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Cavers, Cioabă, Fallat et al. 2012](https://doi.org/10.1016/j.laa.2012.01.019), *Skew-adjacency matrices of graphs*; [Adiga, Balakrishnan & So 2009](https://doi.org/10.1016/j.laa.2009.11.034), *The skew energy of a digraph*; [Tian 2011](https://doi.org/10.1016/j.laa.2011.04.007), *On the skew energy of orientations of hypercubes*


### Unicyclic Skew Sachs Coefficients, Quasi-Order Dominance, and Extremal Orientations

`PaperLib.Combinatorics.SkewSpectrum.Unicyclic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SkewSpectrum/Unicyclic.lean) · 24 public theorems · 2 definitions · 685 lines

This module develops the skew Sachs coefficient expansion and coefficientwise quasi-order dominance for finite unicyclic simple graphs:

1. **Cycle vertex set, cycle deletion `G - C`, and pendant existence**: defines `SimpleGraph.IsUnicyclic.cycleVertFinset` and `SimpleGraph.IsUnicyclic.cycleDeletedGraph` (`G - C`), proves `G - C` is acyclic (`SimpleGraph.IsUnicyclic.isAcyclic_cycleDeletedGraph`), and proves that every unicyclic graph strictly larger than its unique cycle (`hG.girth < Fintype.card V`) has a pendant vertex outside its cycle (`SimpleGraph.IsUnicyclic.exists_isPendant_of_girth_lt_card`).
2. **Unicyclic skew Sachs coefficient formulas**: proves the exact formulas for `S.skewCharpolyCoeff (2 * k)` when `G` has odd girth, when `2 * k < hG.girth`, and when `G` has even girth with `hG.girth ≤ 2 * k`, together with the specializations to `IsCycleMinOriented` (`G⁻`) and `IsCycleMaxOriented` (`G⁺`).
3. **Unicyclic quasi-order dominance and skew energy inequalities**: establishes `Smin ≼ S ≼ Smax` for every skew adjacency matrix `S` of `G`, strict dominance `Smin ≺ Smax` and strict energy gap `Smin.skewEnergy < Smax.skewEnergy` when `Even hG.girth`, and uniform skew energy when `Odd hG.girth`.
4. **Concrete witnesses**: verifies `skewCoeffLt_cycleGraph_four` (`C_4^- ≺ C_4^+`) via the general unicyclic theorem, together with `isUnicyclic_pawGraph` (`girth = 3 < 4`) witnessing pendant existence and uniform odd-girth skew energy.

**Main declarations**

- **Cycle vertices, `G - C`, and pendant existence**: `SimpleGraph.IsUnicyclic.cycleVertFinset`, `SimpleGraph.IsUnicyclic.cycleVertFinset_def`, `SimpleGraph.IsUnicyclic.card_cycleVertFinset`, `SimpleGraph.IsUnicyclic.mem_cycleVertFinset_iff_mem_edges`, `SimpleGraph.IsUnicyclic.two_le_degree_of_mem_cycleVertFinset`, `SimpleGraph.IsUnicyclic.cycleDeletedGraph`, `SimpleGraph.IsUnicyclic.cycleDeletedGraph_def`, `SimpleGraph.IsUnicyclic.isAcyclic_cycleDeletedGraph`, `SimpleGraph.IsUnicyclic.exists_isPendant_of_girth_lt_card`.
- **Unicyclic skew Sachs coefficient formulas**: `SimpleGraph.IsUnicyclic.skewCharpolyCoeff_eq_of_odd_girth`, `SimpleGraph.IsUnicyclic.skewCharpolyCoeff_eq_of_lt_girth`, `SimpleGraph.IsUnicyclic.skewCharpolyCoeff_eq_of_even_girth`, `SimpleGraph.IsUnicyclic.skewCharpolyCoeff_eq_of_isCycleMinOriented`, `SimpleGraph.IsUnicyclic.skewCharpolyCoeff_eq_of_isCycleMaxOriented`.
- **Quasi-order dominance and skew energy**: `SimpleGraph.IsUnicyclic.skewCoeffLe_of_isCycleMaxOriented`, `SimpleGraph.IsUnicyclic.skewCoeffLe_of_isCycleMinOriented`, `SimpleGraph.IsUnicyclic.skewCoeffLe_of_isCycleMinOriented_of_isCycleMaxOriented`, `SimpleGraph.IsUnicyclic.skewCoeffLt_of_isCycleMinOriented_of_isCycleMaxOriented`, `SimpleGraph.IsUnicyclic.skewEnergy_le_of_isCycleMaxOriented`, `SimpleGraph.IsUnicyclic.skewEnergy_le_of_isCycleMinOriented`, `SimpleGraph.IsUnicyclic.skewEnergy_lt_of_isCycleMinOriented_of_isCycleMaxOriented`, `SimpleGraph.IsUnicyclic.skewEnergy_eq_of_odd_girth`.
- **Concrete witnesses**: `SimpleGraph.skewCoeffLt_cycleGraph_four`, `SimpleGraph.isUnicyclic_pawGraph`, `SimpleGraph.girth_pawGraph`, `SimpleGraph.exists_isPendant_pawGraph`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Unicyclic graphs, unique cycle vertex decomposition, and skew characteristic structure. (24 declarations; Hou & Lei 2011; Cavers, Cioabă, Fallat et al. 2012; Gong & Xu 2011)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Hou & Lei 2011](https://doi.org/10.37236/643), *Characteristic Polynomials of Skew-Adjacency Matrices of Oriented Graphs*; [Cavers, Cioabă, Fallat et al. 2012](https://doi.org/10.1016/j.laa.2012.01.019), *Skew-adjacency matrices of graphs*; [Gong & Xu 2011](https://doi.org/10.1016/j.laa.2011.03.067), *3-Regular digraphs with optimum skew energy*


### Acyclic and Unicyclic Switching Equivalence and Cycle Orientation Classification

`PaperLib.Combinatorics.SkewSpectrum.UnicyclicSwitching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SkewSpectrum/UnicyclicSwitching.lean) · 60 public theorems · 8 definitions · 1,179 lines

This module classifies switching equivalence (`Matrix.SwitchingEquiv`) of real skew adjacency matrices on finite acyclic and unicyclic simple graphs, introduces the canonical unique-cycle orientation sign `SimpleGraph.IsUnicyclic.uniqueCycleSign`, defines evenly (`G⁻`, `SimpleGraph.IsUnicyclic.IsCycleMinOriented`) and oddly (`G⁺`, `SimpleGraph.IsUnicyclic.IsCycleMaxOriented`) oriented skew adjacency matrices, proves their existence, switching invariance, isomorphism invariance, and stability under pendant-vertex deletion, and establishes the odd-girth up-to-negation switching classification together with an even-girth sharpness counterexample on `C₄`.

**Main declarations**

- **Acyclic switching equivalence**: `SimpleGraph.IsAcyclic.switchingEquiv_of_isSkewAdjMatrix`, `SimpleGraph.IsTree.switchingEquiv_of_isSkewAdjMatrix`.
- **Unique cycle structure and cycle sign on unicyclic graphs**: `SimpleGraph.IsUnicyclic.uniqueSimpleCycle`, `SimpleGraph.IsUnicyclic.eq_uniqueSimpleCycle`, `SimpleGraph.IsUnicyclic.girth`, `SimpleGraph.IsUnicyclic.three_le_girth`, `SimpleGraph.IsUnicyclic.girth_le_card`, `SimpleGraph.IsUnicyclic.even_girth_iff_isBipartite`, `SimpleGraph.IsUnicyclic.odd_girth_iff_isOddCycleGraph`, `SimpleGraph.IsUnicyclic.uniqueCyclePerm`, `SimpleGraph.IsUnicyclic.uniqueEvenCyclePair`, `SimpleGraph.IsUnicyclic.isEvenDicycle_uniqueCyclePerm`, `SimpleGraph.IsUnicyclic.pair_inv_eq_uniqueEvenCyclePair`, `SimpleGraph.IsUnicyclic.uniqueCycleSign`, `SimpleGraph.IsUnicyclic.uniqueCycleSign_eq_dicycleSign`, `SimpleGraph.IsUnicyclic.uniqueCycleSign_eq_one_or_neg_one`, `SimpleGraph.IsUnicyclic.uniqueCycleSign_sign_diagonal_conj`, `SimpleGraph.Iso.unicyclic_girth_eq`, `SimpleGraph.Iso.uniqueCycleSign_reindex`.
- **Unicyclic switching classification and `G⁻`/`G⁺` orientation classes**: `SimpleGraph.IsUnicyclic.switchingEquiv_iff_dicycleSign_eq`, `SimpleGraph.IsUnicyclic.switchingEquiv_iff_uniqueCycleSign_eq`, `SimpleGraph.IsUnicyclic.switchingEquiv_or_neg`, `SimpleGraph.IsUnicyclic.IsCycleMinOriented`, `SimpleGraph.IsUnicyclic.IsCycleMaxOriented`, `SimpleGraph.IsUnicyclic.exists_isCycleMinOriented`, `SimpleGraph.IsUnicyclic.exists_isCycleMaxOriented`, `SimpleGraph.IsUnicyclic.switchingEquiv_of_isCycleMinOriented`, `SimpleGraph.IsUnicyclic.switchingEquiv_of_isCycleMaxOriented`, `SimpleGraph.IsUnicyclic.charpoly_eq_of_isCycleMinOriented`, `SimpleGraph.IsUnicyclic.charpoly_eq_of_isCycleMaxOriented`, `SimpleGraph.IsUnicyclic.skewEnergy_eq_of_isCycleMinOriented`, `SimpleGraph.IsUnicyclic.skewEnergy_eq_of_isCycleMaxOriented`, `SimpleGraph.Iso.isCycleMinOriented_reindex_iff`, `SimpleGraph.Iso.isCycleMaxOriented_reindex_iff`.
- **Pendant-deletion stability**: `SimpleGraph.IsUnicyclic.induce_erase_of_degree_eq_one`, `SimpleGraph.IsUnicyclic.girth_induce_erase_of_degree_eq_one`, `SimpleGraph.IsUnicyclic.uniqueCycleSign_submatrix_erase_of_degree_eq_one`, `SimpleGraph.IsUnicyclic.IsCycleMinOriented.induce_erase_of_degree_eq_one`, `SimpleGraph.IsUnicyclic.IsCycleMaxOriented.induce_erase_of_degree_eq_one`.
- **Concrete witnesses**: `SimpleGraph.isUnicyclic_cycleGraph_four`, `SimpleGraph.girth_cycleGraph_four`, `SimpleGraph.isCycleMinOriented_cycleGraph_four_neg`, `SimpleGraph.isCycleMaxOriented_cycleGraph_four_pos`, `SimpleGraph.switchingEquiv_neg_self_cycleGraph_four_pos`, `SimpleGraph.not_switchingEquiv_cycleGraph_four_neg_neg_pos`, `SimpleGraph.switchingEquiv_or_neg_completeGraph_fin_three`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Vertex switching equivalence on acyclic and unicyclic oriented graphs. (60 declarations; Cavers, Cioabă, Fallat et al. 2012; Hou & Lei 2011; Gong & Xu 2011)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Cavers, Cioabă, Fallat et al. 2012](https://doi.org/10.1016/j.laa.2012.01.019), *Skew-adjacency matrices of graphs*; [Hou & Lei 2011](https://doi.org/10.37236/643), *Characteristic Polynomials of Skew-Adjacency Matrices of Oriented Graphs*; [Gong & Xu 2011](https://doi.org/10.1016/j.laa.2011.03.067), *3-Regular digraphs with optimum skew energy*


