# Spectral Graph — LaplacianInterop – NormalizedCheeger

Area `PaperLib.Combinatorics.SpectralGraph` of DeepMind's PaperLib: 310 modules, 11,703 public theorems, 1,828 definitions. This file is part 3 of 7 (43 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `LaplacianInterop/LaplacianSpectralBridge` | 63 | Unified Graph Spectral Radius and Laplacian Interoperability Bridge |
| `LaplacianMoments` | 63 | Non-Harmonic Laplacian Spectral Moments, Smallest Positive Eigenvalue, and 1D Interval Graphs |
| `LaplacianNullity` | 29 | Laplacian Nullity over Characteristic-Zero Fields and Component-Indicator Bases |
| `LaplacianRayleigh` | 59 | Laplacian Rayleigh Bounds, Centering Projections, Vector Laplacians, and Cycle Spectra |
| `LaplacianSpectrum` | 51 | Laplacian Eigenspaces, Multiplicity, Vertex Gluing, and Path Simplicity |
| `LaplacianSubgraphSpectrum` | 13 | Sorted Vertex Degrees, Laplacian Monotonicity, and Subgraph Eigenvalue Surgery |
| `LaplacianZero` | 40 | Graph Laplacian Zero Dynamics, Shortest-Path Relative Degree, and Neighborhood Domination |
| `LazyWalkAvoidance` | 46 | Stationary Lazy Random Walks and Avoidance Bounds |
| `LeastEigenvalue` | 28 | Least Adjacency Eigenvalue, Complete Bipartite Equality, and Cut Bounds |
| `LeastEigenvalueExt` | 29 | Adjacency Least Eigenvalue Spectral Extensions, Cauchy Interlacing, and Line Graph Bound |
| `LineGraphPerturbation` | 22 | Line-Graph Incidence Spectra and Perturbation Bounds |
| `LineGraphSpectrum` | 29 | Line-Graph Spectra, Vertex-Edge Incidence Identities, and Regular Graph Eigenvalues |
| `LovaszThetaSpectral` | 27 | Spectral Characterization and Submultiplicativity of the Lovász $\vartheta$-Number |
| `MainEigenvalue` | 37 | Main Eigenvalues, 2-Walk Linearity, and Internal Paths of Simple Graphs |
| `MatrixWeightedLaplacian` | 44 | Matrix-Weighted Graph Laplacian and Positive-Definite Connectivity |
| `MaximumSpread` | 11 | Breen–Riasanovsky–Tait–Urschel Maximum Spectral Spread Theorems |
| `MedianEigenvalues/AverageEnergy` | 37 | Average Energy, McClelland Rigidity, and the Li–Li–Shi–Gutman Bound |
| `MedianEigenvalues/Basic` | 49 | Median Eigenvalues of Finite Simple Graphs |
| `MedianEigenvalues/Conjectures` | 37 | Open Conjectures on Median Eigenvalues and Sharpness Below Degree Two |
| `MedianEigenvalues/MomentsIntegrality` | 24 | Spectral Moments, Extremal Eigenvalue Multiplicity, and Eigenvalue-Product Integrality |
| `MerrisFengYu` | 12 | Merris Vertex Bound and Feng–Yu (2009) Equality Characterization |
| `MetropolisWalk` | 63 | Finite-State Metropolis–Hastings, Bistochastic Quadratic Forms, and Graph Metropolis Walks |
| `ModalLaplacian` | 36 | Modal Laplacian Decomposition, Disagreement Subspace, and Kronecker Actions |
| `ModifiedLaplacian` | 73 | Modified Graph Laplacians and Associated Doubly Stochastic Matrices |
| `ModifiedLaplacianMetric` | 19 | Metric, Centrality, and Heat-Equation Properties of Modified Graph Laplacians |
| `MultipartiteSpectrum` | 42 | Adjacency Spectra of Complete Multipartite Graphs and Smith's Theorem |
| `NetLaplacian/Basic` | 103 | Signed Simple Graphs: Structure, Signs, Subgraphs, Degrees, and Isomorphisms |
| `NetLaplacian/Coalescence` | 52 | Signed Simple Graph Coalescence, Decomposition, and Complete Half-Negative Joins |
| `NetLaplacian/Nullity` | 78 | The Signed Net Laplacian Matrix, Spectrum, Nullity, and Decompositions |
| `NetworkSheaf/Basic` | 69 | Directed Network Sheaves, Coboundaries, and Sheaf Laplacians |
| `NetworkSheaf/RelativeHodge` | 96 | Network Subcomplexes, Relative Cohomology, and Weighted Hodge Extensions |
| `NonBacktracking/ChebyshevPoly` | 112 | Vieta–Fibonacci, Vieta–Lucas, and Parameterized Serre–Chebyshev Polynomials |
| `NonbipartiteSpectralGap` | 8 | Spectral Gap of Connected Non-Bipartite Regular Multigraphs |
| `NonnegMatrixBounds` | 43 | Nonnegative Matrix Spectral Bounds and Spectral Extremal Foundations |
| `NormDirichletEnergy` | 24 | Normalized Graph Dirichlet Energy and Activation Contraction |
| `NormalCayley` | 68 | Weighted Cayley Matrices and the Spectrum of Normal Cayley Graphs |
| `NormalCayleyDigraph` | 74 | Spectra, Splitting Fields, and Algebraic Degrees of Normal Cayley Digraphs |
| `NormalCayleyExt` | 59 | Ordered Distinct Adjacency Eigenvalues and Spectra of Normal Cayley Graphs |
| `NormalCayleyExtra` | 11 | Normal Cayley Weighted Adjacency Bridges and Extreme Character Eigenvalues |
| `NormalizedAdjacency` | 87 | Normalized Adjacency Matrix, Degree Inner Products, and Extremal Eigenvalues |
| `NormalizedCheeger` | 46 | Normalized Cheeger Constant, Median Coarea, and Two-Sided Cheeger Inequality |
| `NormalizedCheeger/Basic` | 45 | Graph Volume, Edge Cheeger Constant, and Second Normalized Laplacian Eigenvalue |
| `NormalizedCheeger/CheegerInequality` | 14 | Normalized Cheeger Inequalities and Complete-Graph Spectral Gaps |

### Unified Graph Spectral Radius and Laplacian Interoperability Bridge

`PaperLib.Combinatorics.SpectralGraph.LaplacianInterop.LaplacianSpectralBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/LaplacianInterop/LaplacianSpectralBridge.lean) · 63 public theorems · 4 definitions · 905 lines

This module unifies the graph spectral-radius and Laplacian operator APIs across `Mathlib`, `TauCeti`, and `PaperLib`:

1. **Adjacency Spectral Radius Unification**: Proves the exact identity `G.spectralRadius = G.adjSpectralRadius`, uniting the `SimpleGraph.Energy` norm-based definition and the `SpectralGraph.SpectralRadius` Perron-Frobenius definition (including the empty-graph edge case), together with Euclidean operator-norm and positivity bridges.
2. **Combinatorial vs. Weighted Laplacian Bridge**: Proves that the unit-weight matrix-tree Laplacian `SimpleGraph.weightedLapMatrix G (fun _ _ ↦ 1)` coincides identically with Mathlib's combinatorial Laplacian `G.lapMatrix R = D - A` over every ring `R`, and extends to arbitrary constant edge weights `c` and zero-grounded Laplacians.
3. **Random-Walk Laplacian, Generator, and Symmetric Normalized Laplacian**: Defines the inverse-degree diagonal matrix `invDegMatrix`, the random-walk Laplacian `L_rw = I - P`, and the Markov generator `Q = P - I = -L_rw` on top of `SimpleGraph.normWalkMatrix`, proving:
- `L_rw = D⁻¹ * L` when all vertices have positive degree,
- the exact similarity `L_rw = D^{-1/2} * L_norm * D^{1/2}` and characteristic-polynomial equality `L_rw.charpoly = L_norm.charpoly`,
- exact eigenvector intertwining for both `L_rw` and `Q = -L_rw`,
- on `d`-regular graphs (`1 ≤ d`), `L_norm = I - (1 / d) • A = (1 / d) • L = L_rw`.
4. **Regular-Graph Eigenvalue Translations**: Proves the exact sorted eigenvalue identities `λ_k(L) = d - μ_{n-1-k}(A)` and `λ_k(L_norm) = 1 - μ_{n-1-k}(A) / d` (both in descending `eigenvalues₀` order and ascending `Fin.rev` order).
5. **Unified Quadratic Dirichlet Forms**: Defines `dirichletForm M x = x ⬝ᵥ (M *ᵥ x)` and unifies the quadratic forms of `G.lapMatrix`, `G.weightedLapMatrix`, `orientedIncidence`, `G.normLapMatrix`, `randomWalkLaplacian`, and `randomWalkGenerator` (with exact opposite sign for `Q = P - I`).

**Main declarations**

- `SimpleGraph.LaplacianInterop.spectralRadius_eq_adjSpectralRadius`: `G.spectralRadius = G.adjSpectralRadius`.
- `SimpleGraph.LaplacianInterop.weightedLapMatrix_const_one_eq_lapMatrix`: `G.weightedLapMatrix (fun _ _ ↦ (1 : R)) = G.lapMatrix R`.
- `SimpleGraph.LaplacianInterop.invDegMatrix`, `SimpleGraph.LaplacianInterop.randomWalkLaplacian`, and `SimpleGraph.LaplacianInterop.randomWalkGenerator`: canonical degree-inverse, random-walk Laplacian `I - P`, and opposite-sign Markov generator `P - I`.
- `SimpleGraph.LaplacianInterop.normLapMatrix_regular_eq_one_sub_inv_deg_adj`: on a `d`-regular graph (`1 ≤ d`), `G.normLapMatrix = 1 - ((d : ℝ)⁻¹) • G.adjMatrix ℝ`.
- `SimpleGraph.LaplacianInterop.randomWalkLaplacian_similar_normLapMatrix`: for positive-degree graphs, `randomWalkLaplacian G = G.invSqrtDegMatrix * G.normLapMatrix * G.sqrtDegMatrix`.
- `SimpleGraph.LaplacianInterop.lapEigenvalues_regular_eq_deg_sub_adjEigenvalues` and `SimpleGraph.LaplacianInterop.normLapEigenvalues_regular_eq_one_sub_adjEigenvalues_div`: exact sorted eigenvalue translations on `d`-regular graphs.
- `SimpleGraph.LaplacianInterop.dirichletForm` and `SimpleGraph.LaplacianInterop.dirichletForm_lapMatrix_eq_half_edgeSum`: unified quadratic Dirichlet-form identities across `L`, `weightedLapMatrix`, `Bᵀ`, `L_norm`, `L_rw`, and `Q`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Random-walk Laplacians, Dirichlet forms, and adjacency spectral radius bridges. (63 declarations; Mohar 1997; Mohar 1992)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Mohar 1997](https://doi.org/10.1007/978-94-015-8937-6_6), *Some applications of Laplace eigenvalues of graphs*; [Mohar 1992](https://doi.org/10.1016/0012-365x(92)90288-q), *Laplace eigenvalues of graphs—a survey*


### Non-Harmonic Laplacian Spectral Moments, Smallest Positive Eigenvalue, and 1D Interval Graphs

`PaperLib.Combinatorics.SpectralGraph.LaplacianMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/LaplacianMoments.lean) · 63 public theorems · 7 definitions · 1,393 lines

Flags: 4 formalization caveats

This module develops two reusable components of spectral and geometric graph theory on top of `Mathlib.Combinatorics.SimpleGraph.LapMatrix`, `Mathlib.Analysis.Matrix.Spectrum`, `Mathlib.Analysis.Matrix.PosDef`, and `PaperLib.Combinatorics.SpectralGraph.BoxProduct`:

1. **Non-harmonic Laplacian spectrum, degree-only spectral moments, and smallest positive eigenvalue**: for any finite simple graph `G : SimpleGraph V`, analyzes the strictly positive eigenvalues of the combinatorial Laplacian `G.lapMatrix ℝ`, defines the positive eigenvalue count `SimpleGraph.posEigenvalueCount`, the non-harmonic spectral mean `SimpleGraph.laplacianSpectralMean`, variance `SimpleGraph.laplacianSpectralVariance`, standard deviation `SimpleGraph.laplacianSpectralStdDev`, and smallest strictly positive eigenvalue `SimpleGraph.laplacianMinPosEigenvalue`. Proves exact degree-only trace formulas for the first and second spectral moments, nonnegativity and positivity criteria, bridges to `SimpleGraph.algebraicConnectivity` on connected graphs and across connected components, and graph isomorphism invariance (`SimpleGraph.Iso`).
2. **One-dimensional unit-interval (proximity) graphs and closed-form Betti-0**: defines the proximity graph `SimpleGraph.intervalGraph pos r` on any index type `ι` with vertex positions `pos : ι → ℝ` and threshold radius `r : ℝ`, establishes filtration monotonicity and antitone component counts, proves the closed-form Betti-0 gap-counting formula for strictly increasing finite point clouds `Fin (m + 1) → ℝ` (and general `Fin n`), characterizes negative, small, and large radius regimes, and links component counts to the nullspace dimension of `(intervalGraph pos r).lapMatrix ℝ`.
3. **Concrete `[Nontrivial]` witnesses**: evaluates Betti-0 on `![1, 3, 8]` across all three radius regimes and computes all spectral summaries on `K₂`, edgeless `⊥` on `Fin 2`, and `P₃` (giving a strictly positive standard-deviation witness).

**Main declarations**

- **Non-harmonic Laplacian eigenvalues & traces**: `SimpleGraph.lapMatrix_eigenvalues_nonneg`, `SimpleGraph.posEigenvalueCount`, `SimpleGraph.posEigenvalueCount_def`, `SimpleGraph.posEigenvalueCount_eq_rank`, `SimpleGraph.posEigenvalueCount_eq_card_sub_card_connectedComponent`, `SimpleGraph.posEigenvalueCount_eq_zero_iff`, `SimpleGraph.posEigenvalueCount_eq_zero_iff_forall_degree_eq_zero`, `SimpleGraph.posEigenvalueCount_bot`, `SimpleGraph.trace_lapMatrix_eq_sum_degree`, `SimpleGraph.sum_posEigenvalues_eq_trace`, `SimpleGraph.sum_posEigenvalues_eq_sum_degree`, `SimpleGraph.trace_lapMatrix_sq_eq_sum_degree_sq_add_degree`, `SimpleGraph.sum_posEigenvalues_sq_eq_trace_sq`, `SimpleGraph.sum_posEigenvalues_sq_eq_sum_degree_sq_add_degree`.
- **Non-harmonic spectral moments**: `SimpleGraph.laplacianSpectralMean`, `SimpleGraph.laplacianSpectralMean_def`, `SimpleGraph.laplacianSpectralMean_of_count_eq_zero`, `SimpleGraph.laplacianSpectralMean_bot`, `SimpleGraph.laplacianSpectralMean_eq_sum_degree_div`, `SimpleGraph.laplacianSpectralMean_nonneg`, `SimpleGraph.laplacianSpectralMean_pos_of_posEigenvalueCount_pos`, `SimpleGraph.laplacianSpectralVariance`, `SimpleGraph.laplacianSpectralVariance_def`, `SimpleGraph.laplacianSpectralVariance_of_count_eq_zero`, `SimpleGraph.laplacianSpectralVariance_bot`, `SimpleGraph.laplacianSpectralVariance_eq_degree_formula`, `SimpleGraph.laplacianSpectralVariance_nonneg`, `SimpleGraph.laplacianSpectralStdDev`, `SimpleGraph.laplacianSpectralStdDev_def`, `SimpleGraph.laplacianSpectralStdDev_of_count_eq_zero`, `SimpleGraph.laplacianSpectralStdDev_bot`, `SimpleGraph.laplacianSpectralStdDev_eq_degree_formula`, `SimpleGraph.laplacianSpectralStdDev_nonneg`.
- **Smallest positive Laplacian eigenvalue & component bridge**: `SimpleGraph.laplacianMinPosEigenvalue`, `SimpleGraph.laplacianMinPosEigenvalue_def`, `SimpleGraph.laplacianMinPosEigenvalue_of_count_eq_zero`, `SimpleGraph.laplacianMinPosEigenvalue_bot`, `SimpleGraph.laplacianMinPosEigenvalue_nonneg`, `SimpleGraph.laplacianMinPosEigenvalue_pos_iff`, `SimpleGraph.laplacianMinPosEigenvalue_le_of_pos`, `SimpleGraph.exists_pos_eigenvalue_eq_laplacianMinPosEigenvalue`, `SimpleGraph.laplacianMinPosEigenvalue_le_laplacianSpectralMean`, `SimpleGraph.Connected.laplacianMinPosEigenvalue_eq_algebraicConnectivity`, `SimpleGraph.laplacianMinPosEigenvalue_eq_inf'_connectedComponent`, `SimpleGraph.laplacianMinPosEigenvalue_eq_inf'_connectedComponent_minPos`.
- **Isomorphism invariance**: `SimpleGraph.Iso.charpoly_lapMatrix_eq`, `SimpleGraph.Iso.posEigenvalueCount_eq`, `SimpleGraph.Iso.laplacianSpectralMean_eq`, `SimpleGraph.Iso.laplacianSpectralVariance_eq`, `SimpleGraph.Iso.laplacianSpectralStdDev_eq`, `SimpleGraph.Iso.laplacianMinPosEigenvalue_eq`.
- **One-dimensional unit-interval graphs**: `SimpleGraph.intervalGraph`, `SimpleGraph.intervalGraph_def`, `SimpleGraph.intervalGraph_adj`, `SimpleGraph.instDecidableRelIntervalGraphAdj`, `SimpleGraph.intervalGraph_mono`, `SimpleGraph.intervalGraph_eq_bot_of_neg`, `SimpleGraph.card_connectedComponent_intervalGraph_anti`, `SimpleGraph.card_connectedComponent_intervalGraph_isEmpty`, `SimpleGraph.card_connectedComponent_intervalGraph_strictMono_succ`, `SimpleGraph.card_connectedComponent_intervalGraph_strictMono`, `SimpleGraph.card_connectedComponent_intervalGraph_of_lt_gaps`, `SimpleGraph.card_connectedComponent_intervalGraph_of_gaps_le`, `SimpleGraph.finrank_ker_toLin'_lapMatrix_intervalGraph`.
- **Concrete `[Nontrivial]` witnesses**: `SimpleGraph.card_connectedComponent_intervalGraph_three_witness`, `SimpleGraph.laplacianMoments_top_fin_two_witness`, `SimpleGraph.laplacianMoments_bot_fin_two_witness`, `SimpleGraph.laplacianMoments_pathGraph_three_witness`.

**Literature-linked results**

- *theorem, close match* — Exact degree-sum trace formulas for first and second positive Laplacian spectral moments together with Betti-0 gap-counting formulas for 1D interval graphs. (63 declarations; Merris 1994; Fiedler 1973; Grone, Merris & Sunder 1990)

**Sources**: [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Merris 1994](https://doi.org/10.1016/0024-3795(94)90486-3), *Laplacian matrices of graphs: a survey*; [Fiedler 1973](https://doi.org/10.21136/cmj.1973.101168), *Algebraic connectivity of graphs*; [Grone, Merris & Sunder 1990](https://doi.org/10.1137/0611016), *The Laplacian Spectrum of a Graph*


### Laplacian Nullity over Characteristic-Zero Fields and Component-Indicator Bases

`PaperLib.Combinatorics.SpectralGraph.LaplacianNullity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/LaplacianNullity.lean) · 29 public theorems · 2 definitions · 552 lines

This module transfers the classical real graph-Laplacian nullity theorem to any field `F` of characteristic zero via scalar-extension invariance of matrix rank and constructs the explicit connected-component indicator basis of `LinearMap.ker (G.lapMatrix F).mulVecLin`:

1. **Scalar-extension invariance of rank and kernel dimension**: `PaperLib.Matrix.rank_map_rat` and `PaperLib.Matrix.finrank_ker_mulVecLin_map` / `PaperLib.Matrix.finrank_ker_mulVecLin_map_rat` combine `Matrix.rank_map` (`TauCeti.LinearAlgebra.Matrix.Rank`) with `LinearMap.finrank_range_add_finrank_ker`, alongside `PaperLib.Matrix.ker_mulVecLin_neg`.
2. **Characteristic-zero Laplacian nullity**: `PaperLib.SimpleGraph.lapMatrix_eq_map_rat` identifies `G.lapMatrix F` as the entrywise image of `G.lapMatrix ℚ`; bridging `ℚ → ℝ` and `ℚ → F` via `Matrix.toLin'_apply'` yields `PaperLib.SimpleGraph.card_connectedComponent_eq_finrank_ker_mulVecLin_lapMatrix`, `PaperLib.SimpleGraph.card_connectedComponent_eq_finrank_ker_adjMatrix_sub_degMatrix`, and `PaperLib.SimpleGraph.rank_lapMatrix`.
3. **Component-indicator basis**: `PaperLib.SimpleGraph.connectedComponentIndicator` satisfies `PaperLib.SimpleGraph.lapMatrix_mulVec_connectedComponentIndicator` over any `[NonAssocRing F]` (hence any `[Ring F]`), `PaperLib.SimpleGraph.connectedComponentIndicator_mem_ker_mulVecLin_lapMatrix` and `PaperLib.SimpleGraph.linearIndependent_connectedComponentIndicator_ker` over any `[CommRing F]`, and assembles into `PaperLib.SimpleGraph.lapMatrixKerBasis` (`Module.Basis G.ConnectedComponent F ...`) over any `[Field F] [CharZero F]`, giving `PaperLib.SimpleGraph.lapMatrix_mulVec_eq_zero_iff_forall_reachable_of_charZero`.
4. **Sharpness witness**: `PaperLib.SimpleGraph.exists_field_ringChar_ne_two_card_connectedComponent_ne_finrank_ker` (backed by private `K₃ = ⊤ : SimpleGraph (Fin 3)` witnesses over `ℚ` and `ZMod 3`, where `ringChar (ZMod 3) = 3 ≠ 2` yet nullity is `2 ≠ 1`).

**Main declarations**

- **Matrix rank and kernel invariance (`PaperLib.Matrix`)**: `PaperLib.Matrix.rank_map_rat`, `PaperLib.Matrix.finrank_ker_mulVecLin_map`, `PaperLib.Matrix.finrank_ker_mulVecLin_map_rat`, `PaperLib.Matrix.ker_mulVecLin_neg`.
- **Characteristic-zero Laplacian nullity (`PaperLib.SimpleGraph`)**: `PaperLib.SimpleGraph.lapMatrix_eq_map_rat`, `PaperLib.SimpleGraph.card_connectedComponent_eq_finrank_ker_mulVecLin_lapMatrix`, `PaperLib.SimpleGraph.card_connectedComponent_eq_finrank_ker_adjMatrix_sub_degMatrix`, `PaperLib.SimpleGraph.rank_lapMatrix`.
- **Component-indicator vectors and kernel basis (`PaperLib.SimpleGraph`)**: `PaperLib.SimpleGraph.connectedComponentIndicator`, `PaperLib.SimpleGraph.connectedComponentIndicator_def`, `PaperLib.SimpleGraph.connectedComponentIndicator_apply`, `PaperLib.SimpleGraph.connectedComponentIndicator_apply_eq`, `PaperLib.SimpleGraph.connectedComponentIndicator_apply_ne`, `PaperLib.SimpleGraph.connectedComponentIndicator_apply_self`, `PaperLib.SimpleGraph.connectedComponentIndicator_apply_of_adj`, `PaperLib.SimpleGraph.connectedComponentIndicator_apply_of_reachable`, `PaperLib.SimpleGraph.connectedComponentIndicator_ne_zero`, `PaperLib.SimpleGraph.sum_connectedComponentIndicator_apply`, `PaperLib.SimpleGraph.sum_connectedComponentIndicator`, `PaperLib.SimpleGraph.lapMatrix_mulVec_connectedComponentIndicator`, `PaperLib.SimpleGraph.connectedComponentIndicator_mem_ker_mulVecLin_lapMatrix`, `PaperLib.SimpleGraph.connectedComponentIndicator_mem_ker_mulVecLin_adjMatrix_sub_degMatrix`, `PaperLib.SimpleGraph.linearIndependent_connectedComponentIndicator`, `PaperLib.SimpleGraph.linearIndependent_connectedComponentIndicator_ker`, `PaperLib.SimpleGraph.lapMatrixKerBasis`, `PaperLib.SimpleGraph.lapMatrixKerBasis_def`, `PaperLib.SimpleGraph.lapMatrixKerBasis_apply`, `PaperLib.SimpleGraph.coe_lapMatrixKerBasis_apply`, `PaperLib.SimpleGraph.lapMatrixKerBasis_repr_apply`, `PaperLib.SimpleGraph.lapMatrix_mulVec_eq_zero_iff_forall_reachable_of_charZero`.
- **Sharpness result (`PaperLib.SimpleGraph`)**: `PaperLib.SimpleGraph.exists_field_ringChar_ne_two_card_connectedComponent_ne_finrank_ker`.

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Merris 1994](https://doi.org/10.1016/0024-3795(94)90486-3), *Laplacian matrices of graphs: a survey*; [Wang & Luo 2012](https://doi.org/10.1016/j.laa.2012.03.004), *On Laplacian-energy-like invariant of a graph*


### Laplacian Rayleigh Bounds, Centering Projections, Vector Laplacians, and Cycle Spectra

`PaperLib.Combinatorics.SpectralGraph.LaplacianRayleigh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/LaplacianRayleigh.lean) · 59 public theorems · 7 definitions · 1,443 lines

Flags: 1 formalization caveat

This module develops spectral Rayleigh bounds and matrix-algebraic infrastructure for combinatorial graph Laplacians `SimpleGraph.lapMatrix` on finite simple graphs, building on `Mathlib.Combinatorics.SimpleGraph.LapMatrix`, `PaperLib.Combinatorics.SpectralGraph.BoxProduct`, and `PaperLib.Combinatorics.Optimization.IncidenceMatrix`:

1. **Maximum & ascending Laplacian spectrum**: `SimpleGraph.maxLapEigenvalue` (guarded with `0` on empty vertex types), `SimpleGraph.ascLapEigenvalue` ($0 = \lambda_1 \le \dots \le \lambda_n$ identifying $\lambda_2 = a(G)$ and $\lambda_n = \lambda_{\max}(G)$), degree bound $\lambda_{\max}(G) \le 2 d$, Rayleigh sandwich, and spectral norm bounds for $L$ and $a I + b L$.
2. **Centering projection**: `Matrix.centeringProj V` ($M = I - \frac{1}{|V|} J$), symmetry, idempotence, zero-sum projection, compatibility with `G.lapMatrix ℝ` and `D.incMatrix ℝ` (reusing `SimpleGraph.exists_isOrientationOf`), and quadratic/Euclidean contractions.
3. **Vector Laplacian & pathwise bounds**: `SimpleGraph.vecLap`, coordinate identification with `G.lapMatrix ℝ`, Kronecker-lifted Rayleigh bounds on `EuclideanSpace ℝ ι`, and connected pathwise pair-difference and mean-zero inner-product bounds.
4. **Cycle graph Laplacian spectrum (`m ≥ 3`)**: connectivity of `cycleGraph m`, real Fourier eigenbasis, $a(C_m) = 2 - 2\cos(2\pi / m)$, $\lambda_{\max}(C_m) \le 4$ (equality for even $m$), $C_{10}$ evaluation, and `[Nontrivial]` witnesses on `Fin 2`.

**Main declarations**

- **Maximum & ascending Laplacian spectrum**: `SimpleGraph.maxLapEigenvalue`, `SimpleGraph.maxLapEigenvalue_def`, `SimpleGraph.maxLapEigenvalue_isEmpty`, `SimpleGraph.maxLapEigenvalue_nonneg`, `SimpleGraph.dotProduct_lapMatrix_mulVec_le_maxLapEigenvalue`, `SimpleGraph.algebraicConnectivity_le_maxLapEigenvalue`, `SimpleGraph.le_maxLapEigenvalue_of_eigenvector`, `SimpleGraph.maxLapEigenvalue_le_two_mul_of_forall_degree_le`, `SimpleGraph.ascLapEigenvalue`, `SimpleGraph.ascLapEigenvalue_def`, `SimpleGraph.ascLapEigenvalue_apply`, `SimpleGraph.ascLapEigenvalue_mono`, `SimpleGraph.ascLapEigenvalue_nonneg`, `SimpleGraph.ascLapEigenvalue_zero`, `SimpleGraph.ascLapEigenvalue_one_eq_algebraicConnectivity`, `SimpleGraph.ascLapEigenvalue_last_eq_maxLapEigenvalue`, `SimpleGraph.Connected.ascLapEigenvalue_one_pos`, `SimpleGraph.lapMatrix_rayleigh_sandwich`, `SimpleGraph.Connected.lapMatrix_rayleigh_sandwich`, `SimpleGraph.sum_sq_lapMatrix_mulVec_le_mul_dotProduct`, `SimpleGraph.sum_sq_lapMatrix_mulVec_le`, `SimpleGraph.sum_sq_affine_lapMatrix_le_of_mul_nonpos`, `SimpleGraph.sum_sq_affine_lapMatrix_le`.
- **Centering projection**: `Matrix.centeringProj`, `Matrix.centeringProj_def`, `Matrix.centeringProj_apply`, `Matrix.isSymm_centeringProj`, `Matrix.isHermitian_centeringProj`, `Matrix.centeringProj_mulVec_apply`, `Matrix.centeringProj_mul_centeringProj`, `Matrix.centeringProj_mulVec_one`, `Matrix.sum_centeringProj_mulVec`, `Matrix.centeringProj_mulVec_eq_self_of_sum_eq_zero`, `Matrix.dotProduct_centeringProj_mulVec_eq_self`, `Matrix.dotProduct_centeringProj_mulVec_le`, `Matrix.sum_sq_centeringProj_mulVec_le`, `SimpleGraph.centeringProj_mul_lapMatrix`, `SimpleGraph.lapMatrix_mul_centeringProj`, `Digraph.centeringProj_mul_incMatrix`.
- **Vector Laplacian & pathwise bounds**: `SimpleGraph.vecLap`, `SimpleGraph.vecLap_def`, `SimpleGraph.vecLap_apply`, `SimpleGraph.vecLap_apply_coord`, `SimpleGraph.sum_vecLap_eq_zero`, `SimpleGraph.vecLap_sub_const`, `SimpleGraph.vecLap_sub_mean`, `SimpleGraph.sum_inner_vecLap_ge_algebraicConnectivity`, `SimpleGraph.sum_inner_vecLap_le_maxLapEigenvalue`, `SimpleGraph.Connected.sum_norm_sub_le_neighbor_sum`, `SimpleGraph.Connected.abs_sum_inner_le_neighbor_sum`.
- **Cycle Laplacian spectrum & witnesses**: `SimpleGraph.connected_cycleGraph_of_ge_three`, `SimpleGraph.algebraicConnectivity_cycleGraph`, `SimpleGraph.maxLapEigenvalue_cycleGraph_le`, `SimpleGraph.maxLapEigenvalue_cycleGraph_of_even`, `SimpleGraph.algebraicConnectivity_cycleGraph_ten`, `SimpleGraph.maxLapEigenvalue_cycleGraph_ten`, `SimpleGraph.maxLapEigenvalue_top_fin_two`, `SimpleGraph.maxLapEigenvalue_bot_fin_two`, `SimpleGraph.ascLapEigenvalue_top_fin_two_zero`, `SimpleGraph.ascLapEigenvalue_top_fin_two_one`, `SimpleGraph.ascLapEigenvalue_bot_fin_two_one`, `Matrix.centeringProj_fin_two_ne_zero`, `Matrix.centeringProj_fin_two_ne_one`.

**Literature-linked results**

- *theorem, close match* — Rayleigh quotient sandwiches for combinatorial Laplacians, maximum-degree bounds on largest Laplacian eigenvalues, pathwise disagreement bounds, and exact cycle spectra. (59 declarations; Fiedler 1973; Merris 1994; Das 2004)

**Sources**: [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Fiedler 1973](https://doi.org/10.21136/cmj.1973.101168), *Algebraic connectivity of graphs*; [Merris 1994](https://doi.org/10.1016/0024-3795(94)90486-3), *Laplacian matrices of graphs: a survey*; [Das 2004](https://doi.org/10.1016/j.camwa.2004.05.005), *The Laplacian spectrum of a graph*


### Laplacian Eigenspaces, Multiplicity, Vertex Gluing, and Path Simplicity

`PaperLib.Combinatorics.SpectralGraph.LaplacianSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/LaplacianSpectrum.lean) · 51 public theorems · 6 definitions · 914 lines

This module develops the real eigenspace, characteristic-root spectrum multiset, and eigenvalue multiplicity API for combinatorial graph Laplacians `SimpleGraph.lapMatrix`, together with dimension-counting coordinate-vanishing lemmas, leaf-deletion eigenspace restriction, zero-anchored eigenvector extension across vertex coalescence (`SimpleGraph.vertexGlue`) and cut vertices, and the simplicity of the Laplacian spectrum on path graphs (`SimpleGraph.pathGraph` and `SimpleGraph.IsFinitePathGraph`).

**Main declarations**

- **Laplacian eigenspaces, spectrum multiset, and multiplicity**: `SimpleGraph.laplacianEigenspace`, `SimpleGraph.laplacianEigenspace_def`, `SimpleGraph.mem_laplacianEigenspace_iff`, `SimpleGraph.mem_laplacianEigenspace_iff_forall`, `SimpleGraph.Iso.mem_laplacianEigenspace_comp_iff`, `SimpleGraph.Iso.laplacianEigenspaceLinearEquiv`, `SimpleGraph.Iso.laplacianEigenspaceLinearEquiv_def`, `SimpleGraph.Iso.laplacianEigenspaceLinearEquiv_apply`, `SimpleGraph.Iso.laplacianEigenspaceLinearEquiv_symm_apply`, `SimpleGraph.laplacianSpectrum`, `SimpleGraph.laplacianSpectrum_def`, `SimpleGraph.card_laplacianSpectrum`, `SimpleGraph.Iso.laplacianSpectrum_eq`, `SimpleGraph.laplacianMultiplicity`, `SimpleGraph.laplacianMultiplicity_def`, `SimpleGraph.count_laplacianSpectrum_eq_laplacianMultiplicity`, `SimpleGraph.Iso.laplacianMultiplicity_eq`, `SimpleGraph.nonneg_of_mem_laplacianSpectrum`, `SimpleGraph.finrank_laplacianEigenspace_eq_laplacianMultiplicity`, `SimpleGraph.mem_laplacianSpectrum_iff_pos_laplacianMultiplicity`, `SimpleGraph.mem_laplacianSpectrum_iff_exists_eigenvector`, `SimpleGraph.laplacianMultiplicity_zero_eq_card_connectedComponent`, `SimpleGraph.Connected.laplacianMultiplicity_zero`.
- **Coordinate-vanishing subspace lemmas**: `SimpleGraph.exists_mem_laplacianEigenspace_ne_zero_vanishing`, `SimpleGraph.exists_mem_laplacianEigenspace_ne_zero_of_card_eq_sub_one`.
- **Leaf-deletion restriction and zero-anchored vertex gluing**: `SimpleGraph.eq_zero_of_mem_leaves_of_mem_laplacianEigenspace`, `SimpleGraph.induce_compl_singleton_mem_laplacianEigenspace_of_mem_leaves`, `SimpleGraph.eq_zero_and_induce_mem_laplacianEigenspace_of_mem_leaves`, `SimpleGraph.vertexGlue_mem_laplacianEigenspace_of_eq_zero`, `SimpleGraph.vertexGlue_inl_mem_laplacianEigenspace_of_eq_zero`, `SimpleGraph.extend_zero_mem_laplacianEigenspace_of_cutVertex`, `SimpleGraph.mem_laplacianEigenspace_of_union_inter_singleton`.
- **Path graph cosine eigenvectors, spectrum simplicity, and `IsFinitePathGraph`**: `SimpleGraph.pathLaplacianCosVec`, `SimpleGraph.pathLaplacianCosVec_def`, `SimpleGraph.pathLaplacianCosVec_apply`, `SimpleGraph.pathLaplacianCosVec_eq_smul_pathLaplacianBasis`, `SimpleGraph.pathLaplacianCosVec_ne_zero`, `SimpleGraph.lapMatrix_mulVec_pathLaplacianCosVec`, `SimpleGraph.pathLaplacianCosVec_mem_laplacianEigenspace`, `SimpleGraph.pathLaplacianEigenvalue_strictMono`, `SimpleGraph.pathLaplacianEigenvalue_lt_four`, `SimpleGraph.laplacianSpectrum_pathGraph`, `SimpleGraph.mem_laplacianSpectrum_pathGraph_iff`, `SimpleGraph.laplacianMultiplicity_pathGraph_pathLaplacianEigenvalue`, `SimpleGraph.laplacianMultiplicity_pathGraph_eq_one_of_mem_laplacianSpectrum`, `SimpleGraph.mem_laplacianEigenspace_pathGraph_iff_exists_smul`, `SimpleGraph.IsFinitePathGraph`, `SimpleGraph.isFinitePathGraph_def`, `SimpleGraph.isFinitePathGraph_pathGraph`, `SimpleGraph.Iso.isFinitePathGraph_iff`, `SimpleGraph.IsFinitePathGraph.isTree`, `SimpleGraph.IsFinitePathGraph.laplacianMultiplicity_eq_one_of_mem_laplacianSpectrum`, `SimpleGraph.IsFinitePathGraph.mem_Ico_zero_four_of_mem_laplacianSpectrum`.
- **Concrete non-vacuity and sharpness witnesses**: `SimpleGraph.laplacianMultiplicity_pathGraph_three_one`, `SimpleGraph.laplacianMultiplicity_pathGraph_three_three`, `SimpleGraph.laplacianMultiplicity_top_fin_three`, `SimpleGraph.not_isFinitePathGraph_top_fin_three`.

**Literature-linked results**

- *theorem, close match* — Laplacian eigenspace multiplicity bounds under vertex coalescence and exact simplicity of path graph Laplacian spectra. (51 declarations; Merris 1994; Merris 1998; Guo 2005; Guo 2007)

**Sources**: [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Merris 1994](https://doi.org/10.1016/0024-3795(94)90486-3), *Laplacian matrices of graphs: a survey*; [Merris 1998](https://doi.org/10.1016/s0024-3795(97)10080-5), *Laplacian graph eigenvectors*; [Guo 2005](https://doi.org/10.1016/j.laa.2005.08.002), *The effect on the Laplacian spectral radius of a graph by adding or grafting edges*; [Guo 2007](https://doi.org/10.1016/j.camwa.2007.02.009), *The Laplacian spectral radius of a graph under perturbation*


### Sorted Vertex Degrees, Laplacian Monotonicity, and Subgraph Eigenvalue Surgery

`PaperLib.Combinatorics.SpectralGraph.LaplacianSubgraphSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/LaplacianSubgraphSpectrum.lean) · 13 public theorems · 0 definitions · 886 lines

This module develops sorting-bijection and complement-reversal lemmas for `SimpleGraph.sortedDegreeSeq`, spanning subgraph monotonicity, complement spectral duality, isomorphism invariance, Grone–Merris (`Δ + 1 ≤ λ_max`) and Fiedler (`a(G) ≤ δ`) endpoint inequalities, and Rayleigh vertex-deletion / disjoint-sum spectral estimates for finite simple graphs.

**Main declarations**

- **Sorted vertex degrees & ordering**: `SimpleGraph.exists_monotone_equiv_degree`, `SimpleGraph.degree_comp_eq_sortedDegreeSeq`, `SimpleGraph.sortedDegreeSeq_compl`.
- **Laplacian monotonicity, complement duality & isomorphism invariance**: `SimpleGraph.ascLapEigenvalue_mono_of_le`, `SimpleGraph.ascLapEigenvalue_add_compl`, `SimpleGraph.ascLapEigenvalue_reindex`.
- **Grone–Merris & Fiedler endpoint bounds**: `SimpleGraph.add_one_le_maxLapEigenvalue_of_degree_pos`, `SimpleGraph.add_one_le_maxLapEigenvalue_of_ne_bot`, `SimpleGraph.algebraicConnectivity_le_minDegree_of_ne_top`.
- **Disjoint-sum and vertex-deletion spectral estimates**: `SimpleGraph.sum_lapMatrix_mulVec_elim`, `SimpleGraph.one_le_ascLapEigenvalue_top_sum`, `SimpleGraph.ascLapEigenvalue_erase_isolated`, `SimpleGraph.ascLapEigenvalue_erase_universal`.

**Literature-linked results**

- *theorem, close match* — Sorted degree sequences, interlacing under edge deletion, and Laplacian eigenvalue monotonicity for spanning subgraphs. (13 declarations; Haemers 1995; Guo 2005; Guo 2010; Merris 1994)

**Sources**: [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Haemers 1995](https://doi.org/10.1016/0024-3795(95)00199-2), *Interlacing eigenvalues and graphs*; [Guo 2005](https://doi.org/10.1016/j.laa.2005.08.002), *The effect on the Laplacian spectral radius of a graph by adding or grafting edges*; [Guo 2010](https://doi.org/10.1016/j.laa.2010.04.046), *The algebraic connectivity of graphs under perturbation*; [Merris 1994](https://doi.org/10.1016/0024-3795(94)90486-3), *Laplacian matrices of graphs: a survey*


### Graph Laplacian Zero Dynamics, Shortest-Path Relative Degree, and Neighborhood Domination

`PaperLib.Combinatorics.SpectralGraph.LaplacianZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/LaplacianZero.lean) · 40 public theorems · 1 definitions · 790 lines

This module develops four interrelated themes in spectral and combinatorial graph theory, building directly on `PaperLib.Combinatorics.Digraph.WeightedLaplacian`, `Mathlib.Combinatorics.SimpleGraph.LapMatrix`, `Mathlib.Combinatorics.SimpleGraph.Metric`, and `PaperLib.Combinatorics.SimpleGraph.DistancePower`:

1. **Simple-graph and weighted-digraph Laplacian bridge**: identifies the adjacency matrix `G.adjMatrix R` of a simple graph as a nonnegative weight matrix whose weighted out-degree is `G.degree`, whose out-Laplacian `Matrix.outLaplacian` equals `G.lapMatrix R`, and whose strong connectivity coincides with `G.Preconnected`, together with displacement-form consensus identities for `-A.outLaplacian` and `-G.lapMatrix R`.
2. **Absence of nonnegative real Laplacian invariant zeros**: via a discrete minimum principle along directed support paths, proves that for any strongly connected nonnegative weight matrix `A : Matrix V V ℝ`, scalar `μ ≥ 0`, and actuator/sensor vertices `v_a, v_m : V`, any solution to `(μ • 1 + A.outLaplacian) *ᵥ x = g • Pi.single v_a 1` with `x v_m = 0` must satisfy `x = 0` (and `g = 0`). Extends this to complex shifts `μ` with `0 ≤ μ.re` and real state vectors, and specializes to connected simple graphs `G.lapMatrix`.
3. **Shortest-path characterization of Laplacian powers**: proves over any ring `R` that `((-G.lapMatrix R) ^ k) v u = 0` whenever `k < G.edist u v`, and that at exact distance `k = G.edist u v`, `((-G.lapMatrix R) ^ k) v u = ((G.adjMatrix R) ^ k) v u` counts the shortest walks between `v` and `u`. Deduces strict positivity over strictly ordered rings, nonvanishing over characteristic-zero rings (including `ℝ` and `ℂ`), and the path-length bound `G.dist u v + 1 ≤ Fintype.card V`.
4. **Closed-neighborhood domination and adjacency-matrix characterization**: introduces `SimpleGraph.NeighborDominates G v_m v_τ` ($N_G(v_\tau) \subseteq N_G[v_m]$), proves it is a preorder invariant under graph isomorphism, establishes equivalence with universal shortest-path domination (`∀ v_a ≠ v_τ, G.dist v_a v_m ≤ G.dist v_a v_τ` on connected graphs, and the unconditional `edist` version), and proves the algebraic adjacency characterization `e_{v_τ}ᵀ A (I + A) e_{v_m} = e_{v_τ}ᵀ A² e_{v_τ}` over any characteristic-zero semiring, accompanied by explicit `Fin 3` and `Fin 2` non-vacuity and sharpness witnesses.

**Main declarations**

- **Weighted-digraph bridge**: `SimpleGraph.isNonnegWeightMatrix_adjMatrix`, `SimpleGraph.outWeight_adjMatrix`, `SimpleGraph.outLaplacian_adjMatrix`, `SimpleGraph.supportDigraph_adjMatrix_adj`, `SimpleGraph.isStronglyConnected_adjMatrix_iff`, `SimpleGraph.map_lapMatrix`, `Matrix.neg_outLaplacian_mulVec_apply`, `SimpleGraph.neg_lapMatrix_mulVec_apply`.
- **Laplacian invariant-zero exclusion**: `Matrix.eq_zero_of_outLaplacian_zeroDynamics_of_nonneg`, `Matrix.gain_eq_zero_of_outLaplacian_zeroDynamics_of_nonneg`, `Matrix.eq_zero_of_outLaplacian_complex_zeroDynamics_real_state_of_nonneg_re`, `SimpleGraph.Connected.eq_zero_of_lapMatrix_zeroDynamics_of_nonneg`, `SimpleGraph.Connected.eq_zero_of_lapMatrix_complex_zeroDynamics_real_state_of_nonneg_re`.
- **Shortest-path Laplacian powers**: `SimpleGraph.neg_lapMatrix_pow_apply_eq_zero_of_lt_edist`, `SimpleGraph.lapMatrix_pow_apply_eq_zero_of_lt_edist`, `SimpleGraph.neg_lapMatrix_pow_apply_eq_adjMatrix_pow_of_edist_eq`, `SimpleGraph.Reachable.neg_lapMatrix_pow_dist_eq_adjMatrix_pow`, `SimpleGraph.Reachable.lapMatrix_pow_dist_eq`, `SimpleGraph.Reachable.neg_lapMatrix_pow_dist_pos`, `SimpleGraph.Reachable.neg_lapMatrix_pow_dist_ne_zero`, `SimpleGraph.Reachable.lapMatrix_pow_dist_ne_zero`, `SimpleGraph.Reachable.dist_add_one_le_card`.
- **Closed-neighborhood domination**: `SimpleGraph.NeighborDominates`, `SimpleGraph.neighborDominates_def`, `SimpleGraph.neighborDominates_iff`, `SimpleGraph.neighborDominates_iff_neighborFinset_subset`, `SimpleGraph.instDecidableNeighborDominates`, `SimpleGraph.neighborDominates_self`, `SimpleGraph.NeighborDominates.trans`, `SimpleGraph.Iso.neighborDominates_iff`, `SimpleGraph.neighborDominates_iff_forall_edist_le`, `SimpleGraph.Connected.neighborDominates_iff_forall_dist_le`, `SimpleGraph.adjMatrix_sq_diag`, `SimpleGraph.adjMatrix_mul_one_add_apply`, `SimpleGraph.neighborDominates_iff_adjMatrix_mul_one_add_apply`, `SimpleGraph.neighborDominates_iff_adjMatrix_mul_one_add`.
- **Witnesses**: `SimpleGraph.neighborDominates_pathGraph_three_one_zero`, `SimpleGraph.neighborDominates_pathGraph_three_two_zero`, `SimpleGraph.not_neighborDominates_pathGraph_three_zero_one`, `SimpleGraph.neg_lapMatrix_pow_pathGraph_three_witness`, `SimpleGraph.zeroDynamics_pathGraph_three_neg_shift_witness`, `SimpleGraph.zeroDynamics_bot_fin_two_witness`.

**Literature-linked results**

- *theorem, close match* — Absence of nonnegative real and right-half-plane Laplacian invariant zeros, shortest-path characterization of Laplacian powers, and neighborhood domination equivalence. (40 declarations; Merris 1994; Andreasson, Dimarogonas, Sandberg & Johansson 2014; Bliman & Ferrari-Trecate 2008)

**Sources**: [Mieghem 2010](https://doi.org/10.1017/cbo9780511921681), *Graph Spectra for Complex Networks*; [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*; [Merris 1994](https://doi.org/10.1016/0024-3795(94)90486-3), *Laplacian matrices of graphs: a survey*; [Andreasson, Dimarogonas, Sandberg & Johansson 2014](https://doi.org/10.1109/tac.2014.2309281), *Distributed Control of Networked Dynamical Systems: Static Feedback, Integral Action and Consensus*; [Bliman & Ferrari-Trecate 2008](https://doi.org/10.1016/j.automatica.2007.12.010), *Average consensus problems in networks of agents with delayed communications*


### Stationary Lazy Random Walks and Avoidance Bounds

`PaperLib.Combinatorics.SpectralGraph.LazyWalkAvoidance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/LazyWalkAvoidance.lean) · 46 public theorems · 12 definitions · 1,314 lines

Flags: 2 formalization caveats

This module formalizes stationary lazy random walks on finite simple graphs, connects their finite-horizon path measures to `TauCeti.Probability.markovChainLaw`, proves the Krivelevich–Nenadov spectral avoidance bound in terms of `SimpleGraph.edgeIsoperimetric` and `SimpleGraph.maxDegree`, and deduces the partial connected hitting-set corollary:

1. **One-step transition kernel and stationary distribution (`lazyWalkStepProb`, `lazyStationaryProb`)**: at each vertex `u`, the walk stays at `u` with probability `1 / 2` (or `1` if `u` is isolated) and moves to each neighbor of `u` with probability `1 / (2 * deg_H(u))`; the degree-proportional distribution `lazyStationaryProb` is reversible and stationary (`sum_lazyWalkStepProb_stationary`).
2. **Finite-horizon path and avoidance probabilities (`lazyWalkPathProb`, `lazyWalkAvoidProb`)**: product path weights over `Fin (t + 1) → V`, total mass `1`, connectivity of the induced subgraph on the image of any positive-probability trajectory (`connected_image_of_lazyWalkPathProb_pos`), and total mass `lazyWalkAvoidProb W t` of paths avoiding `W : Finset V` up to time `t`.
3. **Markov-chain law bridge (`lazyStationaryPMF`, `lazyWalkStepPMF`, `lazyWalkKernel`, `lazyWalkLaw`)**: realizes the stationary lazy walk on `[DiscreteMeasurableSpace V]` via `ProbabilityTheory.Kernel.ofPMF` and `TauCeti.Probability.markovChainLaw`, identifying `lazyWalkAvoidProb W t` with the exact cylinder-event probability `markovChainLaw_lazyWalk_avoid_eq`.
4. **Krivelevich–Nenadov avoidance bound and partial connected hitting sets (`lazyWalkAvoidProb_le`, `exists_connected_meet_card_le`)**: compares `H.edgeIsoperimetric` against `H.cheegerConstant`, applies `SimpleGraph.Connected.cheegerConstant_sq_div_two_le` to bound the second eigenvalue `H.normAdjEigenvalue ⟨1, _⟩` of the normalized adjacency operator (conjugate via `D^{1/2}` to `H.normWalkMatrix`), iterates the `degInner` Rayleigh contraction for the unsymmetrized lazy transition operator `P = (I + D⁻¹ A) / 2` over `W`-avoiding vectors, and extracts a connected subset `T` of size at most `t + 1` hitting at least `q * (1 - exp (-α ^ 3 * w * t / (8 * N)))` target sets.

**Main declarations**

- `PaperLib.SimpleGraph.lazyWalkStepProb`, `PaperLib.SimpleGraph.lazyWalkStepProb_def`, `PaperLib.SimpleGraph.lazyWalkStepProb_nonneg`, `PaperLib.SimpleGraph.sum_lazyWalkStepProb_eq_one`, `PaperLib.SimpleGraph.lazyWalkStepProb_pos_iff`.
- `PaperLib.SimpleGraph.lazyStationaryProb`, `PaperLib.SimpleGraph.lazyStationaryProb_def`, `PaperLib.SimpleGraph.lazyStationaryProb_nonneg`, `PaperLib.SimpleGraph.sum_lazyStationaryProb_eq_one`, `PaperLib.SimpleGraph.sum_lazyStationaryProb_eq_one_of_maxDegree_pos`, `PaperLib.SimpleGraph.sum_lazyStationaryProb_eq_one_of_nonempty`, `PaperLib.SimpleGraph.lazyStationaryProb_mul_lazyWalkStepProb_comm`, `PaperLib.SimpleGraph.sum_lazyWalkStepProb_stationary`.
- `PaperLib.SimpleGraph.lazyWalkPathProb`, `PaperLib.SimpleGraph.lazyWalkPathProb_def`, `PaperLib.SimpleGraph.lazyWalkPathProb_nonneg`, `PaperLib.SimpleGraph.sum_lazyWalkPathProb_eq_one`, `PaperLib.SimpleGraph.lazyWalkPathProb_pos_adj_or_eq`, `PaperLib.SimpleGraph.connected_image_of_lazyWalkPathProb_pos`.
- `PaperLib.SimpleGraph.lazyWalkAvoidProb`, `PaperLib.SimpleGraph.lazyWalkAvoidProb_def`, `PaperLib.SimpleGraph.lazyWalkAvoidProb_nonneg`, `PaperLib.SimpleGraph.lazyWalkAvoidProb_le_one`.
- `PaperLib.SimpleGraph.lazyStationaryPMF`, `PaperLib.SimpleGraph.lazyWalkStepPMF`, `PaperLib.SimpleGraph.lazyWalkKernel`, `PaperLib.SimpleGraph.lazyWalkLaw`, `PaperLib.SimpleGraph.lazyWalkLaw_prefix_singleton`, `PaperLib.SimpleGraph.lazyWalkLaw_avoid_eq`, `PaperLib.SimpleGraph.lazyWalkLaw_real_avoid_eq`, `PaperLib.SimpleGraph.markovChainLaw_lazyWalk_avoid_eq`.
- `PaperLib.SimpleGraph.edgeIsoperimetric_div_maxDegree_le_cheegerConstant`, `PaperLib.SimpleGraph.lazyWalkAvoidProb_le`, `PaperLib.SimpleGraph.exists_connected_meet_card_le`, `PaperLib.SimpleGraph.exists_connected_meet_card_le_nat`, `PaperLib.SimpleGraph.exists_connected_meet_card_le_of_nat`.

**Literature-linked results**

- *theorem, close match* — Stationarity and reversibility of lazy random walks together with Krivelevich–Nenadov spectral avoidance upper bounds and connected hitting-set corollaries. (46 declarations; Chung 1997; Frieze & Krivelevich 2002; Krivelevich, Sudakov & Szabó 2004)

**Sources**: [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Mohar 1989](https://doi.org/10.1016/0095-8956(89)90029-4), *Isoperimetric numbers of graphs*; [Frieze & Krivelevich 2002](https://doi.org/10.1016/s0012-365x(01)00464-2), *Hamilton cycles in random subgraphs of pseudo-random graphs*; [Krivelevich, Sudakov & Szabó 2004](https://doi.org/10.1007/s00493-004-0025-8), *Triangle Factors In Sparse Pseudo-Random Graphs*


### Least Adjacency Eigenvalue, Complete Bipartite Equality, and Cut Bounds

`PaperLib.Combinatorics.SpectralGraph.LeastEigenvalue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/LeastEigenvalue.lean) · 28 public theorems · 2 definitions · 903 lines

Flags: 1 formalization caveat

This module develops the theory of the least real adjacency eigenvalue `SimpleGraph.leastAdjEigenvalue` of finite simple graphs on top of `PaperLib.Combinatorics.SpectralGraph.BipartiteSpectrum`, `PaperLib.Combinatorics.SpectralGraph.MultipartiteSpectrum`, and `PaperLib.Combinatorics.SpectralGraph.SpectralSDP`:

1. **Least adjacency eigenvalue and Rayleigh variational API**: `SimpleGraph.leastAdjEigenvalue`, `SimpleGraph.leastAdjEigenvalue_def`, `SimpleGraph.leastAdjEigenvalue_congr`, `SimpleGraph.leastAdjEigenvalue_isEmpty`, `SimpleGraph.leastAdjEigenvalue_eq_adjEigenvalues_last`, `SimpleGraph.leastAdjEigenvalue_bot`, `SimpleGraph.Iso.leastAdjEigenvalue_eq`, `SimpleGraph.leastAdjEigenvalue_le_adjEigenvalues`, `SimpleGraph.leastAdjEigenvalue_nonpos`, `SimpleGraph.neg_adjSpectralRadius_le_leastAdjEigenvalue`, `SimpleGraph.leastAdjEigenvalue_le_dotProduct_mulVec`, `SimpleGraph.leastAdjEigenvalue_le_of_dotProduct_mulVec`, `SimpleGraph.exists_eigenvector_leastAdjEigenvalue`, and `SimpleGraph.leastAdjEigenvalue_le_neg_one_of_edgeFinset_nonempty`.
2. **Quadratic eigenvalue-edge inequality**: `SimpleGraph.leastAdjEigenvalue_sq_le_card_edgeFinset` proves `λₙ(G)^2 ≤ |E(G)|` for every finite simple graph `G` with at least one edge, combining `λₙ(G) ≤ -1` and `-ρ(G) ≤ λₙ(G)` with the second spectral moment identity `∑ i, λᵢ(G)^2 = 2 |E(G)|`.
3. **Complete bipartite equality characterization**: `SimpleGraph.leastAdjEigenvalue_sq_eq_card_edgeFinset_iff` characterizes equality `λₙ(G)^2 = |E(G)|` for nonempty-edge graphs `G` as isomorphism to `(⊥ : SimpleGraph (Fin t)) ⊕g completeMultipartiteGraphFin ![a, b]` (`1 ≤ a`, `1 ≤ b`), via Smith's theorem and bipartite spectral symmetry.
4. **Eigenvalue-cut bounds**: For any nonzero eigenvector `x` of `G.adjMatrix ℝ` with eigenvalue `λₙ(G)`, letting `X := Finset.univ.filter fun v ↦ 0 ≤ x v`, the spanning bipartite subgraph `H := G.between (X : Set V) (X : Set V)ᶜ` satisfies `H.IsBipartite`, `H ≤ G`, edge-count identities (`SimpleGraph.edgeFinset_between_compl`, `SimpleGraph.card_edgeFinset_between_compl_eq_filter`, `SimpleGraph.card_edgeFinset_between_compl_eq_card_prod_filter`), and the quadratic cut bounds `SimpleGraph.leastAdjEigenvalue_sq_le_cut_card` and `SimpleGraph.exists_bipartite_subgraph_leastAdjEigenvalue_sq_le`.
5. **Concrete `[Nontrivial]` witnesses**: Equality attainment on `(⊥ : SimpleGraph (Fin 1)) ⊕g completeMultipartiteGraphFin ![1, 2]` (`λₙ^2 = 2 = |E|`), strict inequality on `completeGraph (Fin 3)` (`λₙ = -1`, `λₙ^2 = 1 < 3`), and an explicit cut-bound witness on `completeGraph (Fin 3)`.

**Main declarations**

- `SimpleGraph.leastAdjEigenvalue`, `SimpleGraph.leastAdjEigenvalue_def`, `SimpleGraph.leastAdjEigenvalue_congr`, `SimpleGraph.leastAdjEigenvalue_isEmpty`, `SimpleGraph.leastAdjEigenvalue_eq_adjEigenvalues_last`, `SimpleGraph.leastAdjEigenvalue_bot`, `SimpleGraph.Iso.leastAdjEigenvalue_eq`, `SimpleGraph.leastAdjEigenvalue_le_adjEigenvalues`, `SimpleGraph.leastAdjEigenvalue_nonpos`, `SimpleGraph.neg_adjSpectralRadius_le_leastAdjEigenvalue`, `SimpleGraph.leastAdjEigenvalue_le_dotProduct_mulVec`, `SimpleGraph.leastAdjEigenvalue_le_of_dotProduct_mulVec`, `SimpleGraph.exists_eigenvector_leastAdjEigenvalue`, `SimpleGraph.leastAdjEigenvalue_le_neg_one_of_edgeFinset_nonempty`.
- `SimpleGraph.leastAdjEigenvalue_sq_le_card_edgeFinset`.
- `SimpleGraph.leastAdjEigenvalue_sq_eq_card_edgeFinset_iff`.
- `SimpleGraph.edgeFinset_between_compl`, `SimpleGraph.card_edgeFinset_between_compl_eq_filter`, `SimpleGraph.card_edgeFinset_between_compl_eq_card_prod_filter`, `SimpleGraph.dotProduct_between_compl_adjMatrix_mulVec_le`, `SimpleGraph.leastAdjEigenvalue_sq_le_card_edgeFinset_between_compl`, `SimpleGraph.leastAdjEigenvalue_sq_le_cut_card`, `SimpleGraph.exists_bipartite_subgraph_leastAdjEigenvalue_sq_le`, `SimpleGraph.exists_cut_leastAdjEigenvalue_sq_le`.
- Concrete witnesses on `(⊥ : SimpleGraph (Fin 1)) ⊕g completeMultipartiteGraphFin ![1, 2]` and `completeGraph (Fin 3)`.

**Literature-linked results**

- *theorem, close match* — Variational Rayleigh bounds for the least adjacency eigenvalue, complete bipartite attainability, and cut-based inequalities. (28 declarations; Hoffman 1977; Cioabă, Gregory & Nikiforov 2006; Fan, Wang & Gao 2008)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Hoffman 1977](https://doi.org/10.1016/0024-3795(77)90027-1), *On graphs whose least eigenvalue exceeds − 1 − √2*; [Cioabă, Gregory & Nikiforov 2006](https://doi.org/10.1016/j.jctb.2006.07.006), *Extreme eigenvalues of nonregular graphs*; [Fan, Wang & Gao 2008](https://doi.org/10.1016/j.laa.2008.03.012), *Minimizing the least eigenvalues of unicyclic graphs with application to spectral spread*


### Adjacency Least Eigenvalue Spectral Extensions, Cauchy Interlacing, and Line Graph Bound

`PaperLib.Combinatorics.SpectralGraph.LeastEigenvalueExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/LeastEigenvalueExt.lean) · 29 public theorems · 2 definitions · 559 lines

Building on `SimpleGraph.adjMinEigenvalue` and its foundational Rayleigh/bipartite theory from `PaperLib.Combinatorics.SpectralGraph.CaoHong`, this module establishes additional symmetric matrix and graph least-eigenvalue characterizations (empty/zero matrix identities, ascending eigenvalue index, spectrum membership, Rayleigh upper-bound and equality criteria, `-1` edge bound, edgeless characterization, and complete-graph formula `λ_min(K_n) = -1`), proves Cauchy eigenvalue interlacing and `λ_min`-monotonicity for graph embeddings `H ↪g G`, and proves the Hoffman–Sachs lower bound `-2 ≤ G.lineGraph.adjMinEigenvalue` via the vertex-edge incidence matrix Gram identity together with concrete `[Nontrivial]` sharpness and non-line-graph separation witnesses.

**Main declarations**

- **Symmetric matrix minimum eigenvalue extensions (`Matrix.IsSymm`)**: `Matrix.IsSymm.minEigenvalue_isEmpty`, `Matrix.IsSymm.minEigenvalue_zero`, `Matrix.IsSymm.minEigenvalue_eq_eigenvaluesInc_zero`.
- **Adjacency least eigenvalue, spectral membership, and Rayleigh extensions (`SimpleGraph`)**: `SimpleGraph.adjMinEigenvalue_eq_eigenvaluesInc_zero`, `SimpleGraph.adjMinEigenvalue_mem_spectrumMultiset`, `SimpleGraph.adjMinEigenvalue_le_of_mulVec_eq_smul`, `SimpleGraph.adjMinEigenvalue_le_of_mem_spectrumMultiset`, `SimpleGraph.adjMinEigenvalue_le_of_dotProduct_mulVec`, `SimpleGraph.mulVec_eq_adjMinEigenvalue_smul_of_dotProduct`, `SimpleGraph.mem_eigenspace_adjMinEigenvalue_iff_dotProduct`, `SimpleGraph.adjMinEigenvalue_le_neg_one_of_adj`, `SimpleGraph.adjMinEigenvalue_eq_zero_iff`, `SimpleGraph.adjMinEigenvalue_top`, `SimpleGraph.Colorable.adjMinEigenvalue_eq_neg_adjSpectralRadius`.
- **Embedding Cauchy interlacing and line-graph `-2` bound (`SimpleGraph`)**: `SimpleGraph.Embedding.adjMatrix_eq_submatrix`, `SimpleGraph.Embedding.interlaces_adjMatrix`, `SimpleGraph.Embedding.adjMinEigenvalue_le`, `SimpleGraph.incMatrix_edgeSet_transpose_mul_self`, `SimpleGraph.sum_sq_sum_incident_eq_lineGraph_quadForm`, `SimpleGraph.neg_two_le_adjMinEigenvalue_lineGraph`, `SimpleGraph.isEmpty_embedding_lineGraph_of_adjMinEigenvalue_lt_neg_two`, `SimpleGraph.isEmpty_iso_lineGraph_of_adjMinEigenvalue_lt_neg_two`.
- **Concrete `[Nontrivial]` witnesses (`SimpleGraph`)**: `SimpleGraph.adjMinEigenvalue_top_fin_three`, `SimpleGraph.lineGraphCycleGraphFourIso`, `SimpleGraph.adjMinEigenvalue_lineGraph_cycleGraph_four`, `SimpleGraph.adjMinEigenvalue_completeBipartiteGraph_fin_one_three`, `SimpleGraph.neg_two_lt_adjMinEigenvalue_completeBipartiteGraph_fin_one_three`, `SimpleGraph.adjMinEigenvalue_completeBipartiteGraph_fin_one_five`, `SimpleGraph.adjMinEigenvalue_completeBipartiteGraph_fin_one_five_lt_neg_two`, `SimpleGraph.isEmpty_embedding_completeBipartiteGraph_fin_one_five_lineGraph`, `SimpleGraph.isEmpty_iso_completeBipartiteGraph_fin_one_five_lineGraph`.

**Literature-linked results**

- *theorem, close match* — Cauchy interlacing extensions for minimum adjacency eigenvalues and proof that every line graph has least adjacency eigenvalue at least minus two. (29 declarations; Hoffman 1977; Haemers 1995; Cioabă, Gregory & Nikiforov 2006; Doob 1973)

**Sources**: [Cvetkovic, Rowlinson & Simic 2004](https://doi.org/10.1017/cbo9780511751752), *Spectral Generalizations of Line Graphs*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Hoffman 1977](https://doi.org/10.1016/0024-3795(77)90027-1), *On graphs whose least eigenvalue exceeds − 1 − √2*; [Haemers 1995](https://doi.org/10.1016/0024-3795(95)00199-2), *Interlacing eigenvalues and graphs*; [Cioabă, Gregory & Nikiforov 2006](https://doi.org/10.1016/j.jctb.2006.07.006), *Extreme eigenvalues of nonregular graphs*; [Doob 1973](https://doi.org/10.1016/0095-8956(73)90030-0), *An interrelation between line graphs, eigenvalues, and matroids*


### Line-Graph Incidence Spectra and Perturbation Bounds

`PaperLib.Combinatorics.SpectralGraph.LineGraphPerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/LineGraphPerturbation.lean) · 22 public theorems · 3 definitions · 1,001 lines

This module develops the spectral theory of unoriented vertex–edge incidence matrices of finite simple graphs, establishes the classical upper bound relating the adjacency spectral radius of a graph to that of its line graph, and proves the Li–Wang–Van Mieghem (2012) spectral-radius perturbation bounds under edge addition, vertex deletion, edge relocation, and pendant-vertex merging:

1. **Restricted vertex–edge incidence matrix (`SimpleGraph.edgeSetIncMatrix`)**: restricts Mathlib's `SimpleGraph.incMatrix` to columns indexed by `G.edgeSet`, proving the Gram identities `B * Bᵀ = D(G) + A(G)` and `Bᵀ * B = A(L(G)) + 2 I` over any semiring `R`.
2. **Line-graph spectral radius bound**: using the equality `‖B‖₂² = ‖Bᵀ‖₂²` of squared Euclidean operator norms and Rayleigh-quotient comparison `v ⬝ᵥ (A(G) *ᵥ v) ≤ v ⬝ᵥ ((B * Bᵀ) *ᵥ v)`, proves `ρ(G) ≤ ρ(L(G)) + 2`, along with the multiplicative corollaries `ρ(G) ≤ 2 ρ(L(G))` when `2 ≤ ρ(L(G))` or when `ρ(G) ≤ 2` and `1 ≤ ρ(L(G))`.
3. **Li–Wang–Van Mieghem (2012) perturbation bounds**:
- **Edge addition**: for `F₂ = F₁ ⊔ fromEdgeSet {s(i, j)}` (`i ≠ j`, `¬ F₁.Adj i j`), `0 < 2 w_i w_j ≤ ρ(F₂) - ρ(F₁) ≤ 2 x_i x_j ≤ 1` for unit Perron eigenvectors `w` of `F₁` and `x` of `F₂`.
- **Vertex deletion**: for connected `F` with `|V| ≥ 2` and positive unit Perron eigenvector `x`, `(1 - 2 x_i^2) ρ(F) ≤ ρ(F - i) ≤ ρ(F)`.
- **Edge relocation and vertex merge**: relocating a single edge changes `ρ` by at most `1`, and merging a vertex of degree at most `1` into a non-adjacent vertex changes `ρ` by at most `1`.
4. **Concrete `[Nontrivial]` witnesses**: verifies `Bᵀ * B = A(L(G)) + 2 I` and `L(K_{1,3}) ≃g K_3` on `starGraph (0 : Fin 4)`, and verifies strict Li–Wang–Van Mieghem inequalities `0 < 1/2 < 2 - √2 < 2/3 < 1` on `pathGraph 3 < completeGraph (Fin 3)`.

**Main declarations**

- **Restricted edge-incidence matrix**: `SimpleGraph.edgeSetIncMatrix`, `SimpleGraph.edgeSetIncMatrix_def`, `SimpleGraph.edgeSetIncMatrix_apply`, `SimpleGraph.edgeSetIncMatrix_apply_eq_one_iff`, `SimpleGraph.edgeSetIncMatrix_apply_eq_zero_iff`, `SimpleGraph.edgeSetIncMatrix_mul_transpose`, `SimpleGraph.edgeSetIncMatrix_mul_transpose_eq_diagonal_add_adjMatrix`, `SimpleGraph.transpose_mul_edgeSetIncMatrix`, `SimpleGraph.lineGraph_adjMatrix_eq_transpose_mul_edgeSetIncMatrix_sub_two_smul_one`.
- **Line-graph spectral radius bounds**: `SimpleGraph.adjSpectralRadius_le_adjSpectralRadius_lineGraph_add_two`, `SimpleGraph.adjSpectralRadius_le_two_mul_adjSpectralRadius_lineGraph_of_two_le`, `SimpleGraph.adjSpectralRadius_le_two_mul_adjSpectralRadius_lineGraph_of_le_two_of_one_le`.
- **Li–Wang–Van Mieghem perturbation bounds**: `SimpleGraph.adjSpectralRadius_edge_add_upper_bound`, `SimpleGraph.adjSpectralRadius_edge_add_lower_bound`, `SimpleGraph.Connected.exists_edge_add_spectralRadius_bounds`, `SimpleGraph.adjSpectralRadius_induce_ne_le`, `SimpleGraph.Connected.adjSpectralRadius_induce_ne_bounds`, `SimpleGraph.adjSpectralRadius_abs_sub_le_one_of_edge_relocate`, `SimpleGraph.adjSpectralRadius_abs_sub_le_one_of_vertex_merge`.
- **Concrete `[Nontrivial]` witnesses**: `SimpleGraph.starGraphFinFourEdgeOfFin`, `SimpleGraph.starGraphFinFourLineGraphIsoTop`, `SimpleGraph.starGraphFinFourLineGraphIsoTop_symm_apply_coe`, `SimpleGraph.transpose_mul_edgeSetIncMatrix_starGraph_fin_four`, `SimpleGraph.completeGraph_fin_three_eq_pathGraph_three_sup_edge`, `SimpleGraph.strict_edge_add_spectralRadius_bounds_pathGraph_three`.

**Literature-linked results**

- *theorem, close match* — Li–Wang–Van Mieghem perturbation bounds governing line graph adjacency spectral radii under edge addition, vertex deletion, edge relocation, and pendant merging. (22 declarations; Van Mieghem, Stevanović, Kuipers et al. 2011; Ramane, Walikar, Rao et al. 2005; Guo 2005)

**Sources**: [Beineke & Bagga 2021](https://doi.org/10.1007/978-3-030-81386-4), *Line Graphs and Line Digraphs*; [Mieghem 2010](https://doi.org/10.1017/cbo9780511921681), *Graph Spectra for Complex Networks*; [Van Mieghem, Stevanović, Kuipers et al. 2011](https://doi.org/10.1103/physreve.84.016101), *Decreasing the spectral radius of a graph by link removals*; [Ramane, Walikar, Rao et al. 2005](https://doi.org/10.1016/j.aml.2004.04.012), *Spectra and energies of iterated line graphs of regular graphs*; [Guo 2005](https://doi.org/10.1016/j.laa.2005.08.002), *The effect on the Laplacian spectral radius of a graph by adding or grafting edges*


### Line-Graph Spectra, Vertex-Edge Incidence Identities, and Regular Graph Eigenvalues

`PaperLib.Combinatorics.SpectralGraph.LineGraphSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/LineGraphSpectrum.lean) · 29 public theorems · 2 definitions · 884 lines

This module develops the spectral theory of line graphs of regular finite simple graphs on top of `PaperLib.InformationTheory.Coding.GraphIncidence` (`SimpleGraph.edgeIncMatrix`), `PaperLib.Combinatorics.SpectralGraph.LaplacianCospectrality`, and Mathlib's `SimpleGraph.lineGraph` (see Cvetković–Rowlinson–Simić, *An Introduction to the Theory of Graph Spectra*, 2009; Godsil–Royle, *Algebraic Graph Theory*, 2001):

1. **Scaled Weinstein–Aronszajn / Sylvester determinant identity**: `Matrix.pow_mul_det_smul_one_sub_mul_comm` gives $a^{|m|} \det(a I_n - B A) = a^{|n|} \det(a I_m - A B)$ over any commutative ring.
2. **Canonical edge equivalence and incidence Gram identities**: `SimpleGraph.edgeFinsetEquivEdgeSet` bridges `G.edgeFinset` and `G.edgeSet`. Reusing `SimpleGraph.edgeIncMatrix` ($R(G) \in R^{V \times E(G)}$), row and column sums equal `G.degree v` and `2`, $R(G) R(G)^T = D(G) + A(G)$ ($= A(G) + r I = 2 r I - L(G)$ when `G` is $r$-regular), and $R(G)^T R(G)$ identifies along `G.edgeFinsetEquivEdgeSet` with $A(\mathcal{L}(G)) + 2 I_{E(G)}$.
3. **Line-graph degrees**: for every edge $e \in E(G)$, $\deg_{\mathcal{L}(G)}(e) + 2 = \sum_{v \in e} \deg_G(v)$, specializing to $2 r$ when $G$ is $r$-regular.
4. **Characteristic polynomial and spectrum of $\mathcal{L}(G)$**: for any $r$-regular graph $G$, we establish the determinant factorization of $a I - b(A(\mathcal{L}(G)) + 2 I)$, the unconditional polynomial identity $(X + 2)^{|V|} \chi_{A(\mathcal{L}(G))}(X) = (X + 2)^{|E(G)|} \chi_{A(G) + (r - 2) I}(X)$, and for $|V| \le |E(G)|$ the full characteristic polynomial and real adjacency/Laplacian spectrum multisets of $\mathcal{L}(G)$.
5. **Concrete witnesses**: spectral computations for $\mathcal{L}(K_3)$, $\mathcal{L}(C_4)$, and $\mathcal{L}(K_4)$.

**Main declarations**

- **Matrix identity**: `Matrix.pow_mul_det_smul_one_sub_mul_comm`.
- **Edge equivalence and incidence Gram calculus**: `SimpleGraph.edgeFinsetEquivEdgeSet`, `SimpleGraph.edgeFinsetEquivEdgeSet_def`, `SimpleGraph.edgeFinsetEquivEdgeSet_apply`, `SimpleGraph.edgeFinsetEquivEdgeSet_symm_apply`, `SimpleGraph.LineGraphSpectrum.instDecidableRelLineGraphAdj`, `SimpleGraph.sum_edgeIncMatrix_row`, `SimpleGraph.sum_edgeIncMatrix_col`, `SimpleGraph.edgeIncMatrix_mul_transpose`, `SimpleGraph.IsRegularOfDegree.edgeIncMatrix_mul_transpose_eq_adjMatrix_add`, `SimpleGraph.IsRegularOfDegree.edgeIncMatrix_mul_transpose_eq_two_mul_sub_lapMatrix`, `SimpleGraph.transpose_edgeIncMatrix_mul_self`, `SimpleGraph.reindex_transpose_edgeIncMatrix_mul_self`.
- **Line-graph degrees**: `SimpleGraph.card_lineGraph_neighborFinset_eq`, `SimpleGraph.IsRegularOfDegree.lineGraph_degree_add_two`.
- **Line-graph spectra of regular graphs**: `SimpleGraph.IsRegularOfDegree.det_smul_one_sub_smul_add_two_adjMatrix_lineGraph`, `SimpleGraph.IsRegularOfDegree.pow_mul_charpoly_lineGraph`, `SimpleGraph.IsRegularOfDegree.charpoly_lineGraph`, `SimpleGraph.IsRegularOfDegree.spectrumMultiset_lineGraph`, `SimpleGraph.IsRegularOfDegree.spectrumMultiset_lineGraph_eq_map_adjEigenvalues`, `SimpleGraph.IsRegularOfDegree.spectrumMultiset_lineGraph_lapMatrix`, `SimpleGraph.IsRegularOfDegree.spectrumMultiset_lineGraph_eq_map_lapEigenvaluesAsc`.
- **Concrete witnesses**: `SimpleGraph.lineGraph_degree_completeGraph_fin_three`, `SimpleGraph.charpoly_adjMatrix_lineGraph_completeGraph_fin_three`, `SimpleGraph.spectrumMultiset_lineGraph_completeGraph_fin_three`, `SimpleGraph.lineGraph_degree_cycleGraph_four`, `SimpleGraph.charpoly_adjMatrix_lineGraph_cycleGraph_four`, `SimpleGraph.spectrumMultiset_lineGraph_cycleGraph_four`, `SimpleGraph.lineGraph_degree_completeGraph_fin_four`, `SimpleGraph.charpoly_adjMatrix_lineGraph_completeGraph_fin_four`, `SimpleGraph.spectrumMultiset_lineGraph_completeGraph_fin_four`.

**Literature-linked results**

- *theorem, close match* — Vertex–edge incidence identity linking line graph adjacency matrices to signless Laplacians, deriving exact spectra and characteristic polynomials for regular line graphs. (29 declarations; Doob 1973; Gutman & Sciriha 2001; Germina, Hameed K & Zaslavsky 2011)

**Sources**: [Cvetkovic, Rowlinson & Simic 2004](https://doi.org/10.1017/cbo9780511751752), *Spectral Generalizations of Line Graphs*; [Beineke & Bagga 2021](https://doi.org/10.1007/978-3-030-81386-4), *Line Graphs and Line Digraphs*; [Doob 1973](https://doi.org/10.1016/0095-8956(73)90030-0), *An interrelation between line graphs, eigenvalues, and matroids*; [Harary & Nash-Williams 1965](https://doi.org/10.4153/cmb-1965-051-3), *On Eulerian and Hamiltonian Graphs and Line Graphs*; [Gutman & Sciriha 2001](https://doi.org/10.1016/s0012-365x(00)00187-4), *On the nullity of line graphs of trees*; [Germina, Hameed K & Zaslavsky 2011](https://doi.org/10.1016/j.laa.2010.10.026), *On products and line graphs of signed graphs, their eigenvalues and energy*


### Spectral Characterization and Submultiplicativity of the Lovász $\vartheta$-Number

`PaperLib.Combinatorics.SpectralGraph.LovaszThetaSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/LovaszThetaSpectral.lean) · 27 public theorems · 1 definitions · 513 lines

This module develops the Gram-matrix formulation, orthonormal-representation infimum characterization, maximum-eigenvalue SDP characterization, and union submultiplicativity of the Lovász $\vartheta$-number on `SimpleGraph`:

1. **Lovász Gram feasible set `G.lovaszGramSet`**: real positive-semidefinite matrices with unit diagonal vanishing on distinct non-adjacent vertex pairs of `G`, together with membership, monotonicity, submatrix restriction, and equivalence with real orthonormal representations.
2. **Orthonormal representation infimum formula**: exact `sInf` characterization of `G.lovaszTheta` over real orthonormal representations and non-orthogonal unit handles.
3. **Spectral characterization of $\vartheta(\overline{G})$**: equality of `Gᶜ.lovaszTheta` with the supremum (attained) of the largest eigenvalue `maxEigenvalue` over `M ∈ G.lovaszGramSet`, plus chromatic and induced-subgraph spectral bounds.
4. **Submultiplicativity under graph union**: `(G₁ ⊔ G₂)ᶜ.lovaszTheta ≤ G₁ᶜ.lovaszTheta * G₂ᶜ.lovaszTheta` via Hadamard products of dual certificates, yielding `Fintype.card V ≤ ∏ i, (G i)ᶜ.lovaszTheta` for graph coverings of `⊤` and edge labelings.
5. **Concrete evaluations on `Fin 3`**: `(⊤ : SimpleGraph V)ᶜ.lovaszTheta = Fintype.card V` and explicit identity and all-ones Gram witnesses on `K₃` and `⊥`.

**Main declarations**

- `SimpleGraph.lovaszGramSet`, `SimpleGraph.lovaszGramSet_def`, `SimpleGraph.mem_lovaszGramSet_iff`, `SimpleGraph.lovaszGramSet_mono`, `SimpleGraph.one_mem_lovaszGramSet`, `SimpleGraph.lovaszGramSet_nonempty`, `SimpleGraph.posSemidef_of_mem_lovaszGramSet`, `SimpleGraph.isHermitian_of_mem_lovaszGramSet`, `SimpleGraph.isSymm_of_mem_lovaszGramSet`, `SimpleGraph.mem_lovaszGramSet_bot_iff`, `SimpleGraph.mem_lovaszGramSet_top_iff`, `SimpleGraph.lovaszGramSet_submatrix`, `SimpleGraph.lovaszGramSet_induce`.
- `SimpleGraph.mem_lovaszGramSet_of_isOrthonormalRep`, `SimpleGraph.mem_lovaszGramSet_iff_exists_isOrthonormalRep`, `SimpleGraph.lovaszTheta_eq_sInf_isOrthonormalRep`.
- `SimpleGraph.maxEigenvalue_le_lovaszTheta_compl`, `SimpleGraph.exists_mem_lovaszGramSet_maxEigenvalue_eq_lovaszTheta_compl`, `SimpleGraph.lovaszTheta_compl_eq_sSup_maxEigenvalue`, `SimpleGraph.lovaszTheta_compl_mono`, `SimpleGraph.lovaszTheta_compl_le_of_colorable`, `SimpleGraph.maxEigenvalue_induce_le_of_colorable`.
- `SimpleGraph.lovaszTheta_compl_sup_le`, `SimpleGraph.card_le_prod_lovaszTheta_compl`, `SimpleGraph.card_le_prod_lovaszTheta_compl_labelGraph`.
- `SimpleGraph.lovaszTheta_compl_top_eq_card`, `SimpleGraph.one_mem_lovaszGramSet_maxEigenvalue_fin_three`, `SimpleGraph.allOnes_mem_lovaszGramSet_top_and_not_bot_fin_three`.

**Literature-linked results**

- *theorem, close match* — Equivalence between eigenvalue-minimization, orthonormal-representation, and Gram-matrix formulations of Lovász theta together with product submultiplicativity. (27 declarations; Lovász 1979; Haemers 1995; Cameron, Montanaro, Newman et al. 2007)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Lovász 2007](https://doi.org/10.1090/chel/361), *Combinatorial Problems and Exercises*; [Lovász 1979](https://doi.org/10.1109/tit.1979.1055985), *On the Shannon capacity of a graph*; [Haemers 1995](https://doi.org/10.1016/0024-3795(95)00199-2), *Interlacing eigenvalues and graphs*; [Cameron, Montanaro, Newman et al. 2007](https://doi.org/10.37236/999), *On the Quantum Chromatic Number of a Graph*


### Main Eigenvalues, 2-Walk Linearity, and Internal Paths of Simple Graphs

`PaperLib.Combinatorics.SpectralGraph.MainEigenvalue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/MainEigenvalue.lean) · 37 public theorems · 8 definitions · 812 lines

This module develops main eigenvalues of finite simple graphs, 2-walk `(a, b)`-linearity, Hagos's theorem characterizing graphs with two main eigenvalues, Hou–Tian integrality, the Hu–Li–Zhu two-vertex parameter formulas, and internal path length bounds in 2-walk-linear graphs, reusing `SimpleGraph.neighborDegreeSum` and `SimpleGraph.adjEigenvalues`.

**Main declarations**

- **Main eigenvalues**: `IsMainEigenvalue`, `isMainEigenvalue_def`, `isMainEigenvalue_iff`, `mainEigenvalues`, `mem_mainEigenvalues_iff`, `isMainEigenvalue_iff_exists_eigenvectorBasis`, `finite_mainEigenvalues`, `mainEigenvalues_eq_empty_iff`, `nonempty_mainEigenvalues`, `Iso.isMainEigenvalue_iff`, `Iso.mainEigenvalues_eq`, `Iso.ncard_mainEigenvalues_eq`, `ncard_mainEigenvalues_eq_one_iff`, `ncard_mainEigenvalues_eq_one_iff_nonempty_and_regular`.
- **2-walk linearity, Hagos, Hou–Tian, Hu–Li–Zhu**: `IsTwoWalkLinearWith`, `isTwoWalkLinearWith_def`, `IsTwoWalkLinear`, `isTwoWalkLinear_def`, `isTwoWalkLinear_iff_exists_isTwoWalkLinearWith`, `IsTwoWalkLinearWith.eq_of_isTwoWalkLinearWith`, `isTwoWalkLinearWith_iff_exists_degree_ne`, `Iso.isTwoWalkLinearWith_iff`, `Iso.isTwoWalkLinear_iff`, `IsTwoWalkLinearWith.param_eq_of_degree_ne`, `IsTwoWalkLinearWith.exists_int_eq`, `IsTwoWalkLinearWith.sq_eq_of_mem_mainEigenvalues`, `ncard_mainEigenvalues_eq_two_iff_isTwoWalkLinear`.
- **Internal paths, cycles, and witnesses**: `Walk.IsInternalPath`, `Walk.isInternalPath_def`, `Walk.IsInternalCycle`, `Walk.isInternalCycle_def`, `neighborDegreeSum_eq_add_of_degree_eq_two`, `Walk.IsPath.neighborDegreeSum_getVert_eq_of_degree_eq_two`, `Walk.IsCycle.neighborDegreeSum_getVert_eq_of_degree_eq_two`, `IsTwoWalkLinear.length_le_three_of_isInternalPath`, `IsTwoWalkLinear.degree_eq_of_isInternalPath_length_three`, `IsTwoWalkLinear.not_exists_degree_two_bridge_of_isInternalPath_length_three`, `IsTwoWalkLinear.not_exists_path_length_two_bridge_of_isInternalPath_length_three`, `isTwoWalkLinearWith_pathGraph_three`, `isTwoWalkLinear_pathGraph_three`, `ncard_mainEigenvalues_pathGraph_three`, `ncard_mainEigenvalues_completeGraph_fin_three`, `not_isTwoWalkLinear_completeGraph_fin_three`.

**Literature-linked results**

- *theorem, close match* — Hagos's characterization of graphs with two main eigenvalues, Hou–Tian integrality results, and Hu–Li–Zhu spectral discriminant formulas. (37 declarations; Rowlinson 2007; Hagos 2002; Hou & Tian 2006; Hou, Tang & Shiu 2011)

**Sources**: [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Rowlinson 2007](https://doi.org/10.2298/aadm0702445r), *The main eigenvalues of a graph: A survey*; [Hagos 2002](https://doi.org/10.1016/s0024-3795(02)00324-5), *Some results on graph spectra*; [Hou & Tian 2006](https://doi.org/10.1016/j.aml.2005.11.025), *Unicyclic graphs with exactly two main eigenvalues*; [Hou, Tang & Shiu 2011](https://doi.org/10.1016/j.aml.2011.11.025), *Some results on graphs with exactly two main eigenvalues*; [Hu, Li & Zhu 2009](https://doi.org/10.1016/j.laa.2009.06.022), *Bicyclic graphs with exactly two main eigenvalues*


### Matrix-Weighted Graph Laplacian and Positive-Definite Connectivity

`PaperLib.Combinatorics.SpectralGraph.MatrixWeightedLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/MatrixWeightedLaplacian.lean) · 44 public theorems · 7 definitions · 712 lines

This module develops the foundational spectral graph theory of undirected matrix-weighted graphs with real symmetric positive semidefinite matrix edge weights `W : V → V → Matrix ι ι ℝ`:

1. **Matrix-weighted adjacency, degree, and Laplacian matrices**: `Matrix.matrixWeightedAdj`, `Matrix.matrixWeightedDeg`, and `Matrix.matrixWeightedLaplacian` on `V × ι`, together with entrywise formulas, linearity in the weight family, invariance under diagonal self-weights, and the blockwise action identity `(matrixWeightedLaplacian W *ᵥ x) (i, a) = ∑ j, ∑ b, W i j a b * (x (i, b) - x (j, b))`.
2. **Symmetry, quadratic form, positive semidefiniteness, and kernel**: `Matrix.isSymm_matrixWeightedLaplacian`, `Matrix.isHermitian_matrixWeightedLaplacian`, the Dirichlet quadratic form identity `Matrix.dotProduct_matrixWeightedLaplacian_mulVec`, `Matrix.posSemidef_matrixWeightedLaplacian`, Loewner monotonicity `Matrix.posSemidef_sub_matrixWeightedLaplacian`, containment of block-constant consensus vectors `Matrix.matrixWeightedLaplacian_mulVec_constBlock`, and exact nullspace characterization `Matrix.matrixWeightedLaplacian_mulVec_eq_zero_iff`.
3. **Positive-definite and nonzero edge graphs**: `Matrix.posDefEdgeGraph` and `Matrix.nonzeroEdgeGraph`, the inclusion `Matrix.posDefEdgeGraph_le_nonzeroEdgeGraph`, propagation of consensus along positive-definite paths `Matrix.matrixWeightedLaplacian_mulVec_eq_of_posDefEdgeGraph_reachable`, and the consensus kernel theorem `Matrix.matrixWeightedLaplacian_mulVec_eq_zero_iff_const_of_posDefEdgeGraph_connected`.
4. **Concrete witnesses on `Fin 3 × Fin 2`**: `Matrix.path3IdentityWeight` (positive-definite connectivity implying trivial consensus kernel) and `Matrix.path3RankOneWeight` (connected nonzero-weight graph with rank-one weights admitting a non-consensus kernel vector, showing sharpness of positive-definite connectivity).

**Main declarations**

- **Block matrices**: `Matrix.matrixWeightedAdj`, `Matrix.matrixWeightedDeg`, `Matrix.matrixWeightedLaplacian`, `Matrix.matrixWeightedLaplacian_mulVec_apply`, `Matrix.isSymm_matrixWeightedLaplacian`, `Matrix.isHermitian_matrixWeightedLaplacian`.
- **Quadratic form and kernel**: `Matrix.dotProduct_matrixWeightedLaplacian_mulVec`, `Matrix.posSemidef_matrixWeightedLaplacian`, `Matrix.posSemidef_sub_matrixWeightedLaplacian`, `Matrix.matrixWeightedLaplacian_mulVec_constBlock`, `Matrix.dotProduct_matrixWeightedLaplacian_mulVec_eq_zero_iff`, `Matrix.matrixWeightedLaplacian_mulVec_eq_zero_iff`.
- **Induced graphs and consensus**: `Matrix.posDefEdgeGraph`, `Matrix.nonzeroEdgeGraph`, `Matrix.posDefEdgeGraph_le_nonzeroEdgeGraph`, `Matrix.connected_nonzeroEdgeGraph_of_posDefEdgeGraph`, `Matrix.matrixWeightedLaplacian_mulVec_eq_of_posDefEdgeGraph_adj`, `Matrix.matrixWeightedLaplacian_mulVec_eq_of_posDefEdgeGraph_reachable`, `Matrix.matrixWeightedLaplacian_mulVec_eq_zero_iff_const_of_posDefEdgeGraph_connected`, `Matrix.dotProduct_matrixWeightedLaplacian_mulVec_eq_zero_iff_const_of_posDefEdgeGraph_connected`.
- **Concrete witnesses**: `Matrix.path3IdentityWeight`, `Matrix.connected_posDefEdgeGraph_path3IdentityWeight`, `Matrix.matrixWeightedLaplacian_path3IdentityWeight_mulVec_eq_zero_iff`, `Matrix.path3RankOneWeight`, `Matrix.connected_nonzeroEdgeGraph_path3RankOneWeight`, `Matrix.not_connected_posDefEdgeGraph_path3RankOneWeight`, `Matrix.exists_nonconst_ker_matrixWeightedLaplacian_path3RankOneWeight`.

**Literature-linked results**

- *theorem, close match* — Symmetry, positive semidefiniteness, Loewner monotonicity, Dirichlet quadratic form, and positive-definite connectivity characterization of the block-consensus nullspace. (44 declarations; Tran, Trinh & Ahn 2021; Tuna 2017; Pan, Shao, Mesbahi et al. 2022; Pan, Shao, Mesbahi et al. 2020)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*; [Tran, Trinh & Ahn 2021](https://doi.org/10.1109/tcns.2021.3068367), *Discrete-Time Matrix-Weighted Consensus*; [Tuna 2017](https://doi.org/10.1109/tac.2017.2758172), *Observability Through a Matrix-Weighted Graph*; [Pan, Shao, Mesbahi et al. 2022](https://doi.org/10.1016/j.automatica.2022.110308), *Cluster consensus on matrix-weighted switching networks*; [Pan, Shao, Mesbahi et al. 2020](https://doi.org/10.1109/lcsys.2020.2981038), *On the Controllability of Matrix-Weighted Networks*


### Breen–Riasanovsky–Tait–Urschel Maximum Spectral Spread Theorems

`PaperLib.Combinatorics.SpectralGraph.MaximumSpread` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/MaximumSpread.lean) · 11 public theorems · 2 definitions · 1,492 lines

Formalization of the extremal spectral spread theorems of Breen, Riasanovsky, Tait, and Urschel (2022) on symmetric entrywise nonnegative real matrices, finite undirected simple graphs, and zero-diagonal symmetric entrywise nonnegative real matrices, all proved unconditionally under standard Lean axioms via the stability and extremal-structure pipeline in `PaperLib.Combinatorics.SpectralGraph.ExtremalSpread` and the `(0, 1)`-rigidity theorems of `PaperLib.Combinatorics.SpectralGraph.SplitSpread`.

**Main declarations**

- **Symmetric nonnegative maximum spread (`PaperLib.Matrix.IsSymm`)**: `breen_riasanovsky_tait_urschel_symm_spread`, `realSpectralSpread_le_two_mul_card_div_sqrt_three`, `maxEigenvalue_sub_minEigenvalue_le_two_mul_card_div_sqrt_three`, `realSpectralSpread_eq_two_mul_div_sqrt_three_kronecker_iff_of_norm_eq_one`, `realSpectralSpread_eq_two_mul_div_sqrt_three_kronecker_iff_of_ne_zero`, `realSpectralSpread_eq_two_mul_card_div_sqrt_three_iff_of_ne_zero`.
- **Undirected graph and zero-diagonal spread (`PaperLib.SimpleGraph`, `PaperLib.Matrix`)**: `PaperLib.SimpleGraph.breen_riasanovsky_tait_urschel_graph_spread`, `PaperLib.SimpleGraph.exists_forall_graphSpread_le_and_eq_iff`, `PaperLib.Matrix.exists_forall_isMaxOn_zeroDiagSymmUnitNonnegSet_iff`, `PaperLib.Matrix.exists_forall_zeroDiag_symm_realSpectralSpread_le`, `PaperLib.Matrix.exists_forall_card_zeroDiag_symm_realSpectralSpread_le`.

**Literature-linked results**

- *theorem, exact match* — Breen–Riasanovsky–Tait–Urschel spectral spread theorem for nonnegative symmetric matrices (proved unconditionally under standard Lean axioms), bounding the spread by 2n / sqrt(3) times the entrywise supremum norm and characterizing equality via looped split-clique configurations. (1 declaration; Breen, Riasanovsky, Tait & Urschel 2022; Gregory, Hershkowitz & Kirkland 2001)
- *theorem, exact match* — Unconditional proof under standard Lean axioms of the Breen–Riasanovsky–Tait–Urschel theorem for sufficiently large finite simple graphs, establishing that maximum adjacency spectral spread is uniquely attained by the split clique–independent-set join. (1 declaration; Breen, Riasanovsky, Tait & Urschel 2022; Gregory, Hershkowitz & Kirkland 2001)
- *theorem, close match* — Unconditional and normalized spectral spread inequalities and extremizer uniqueness characterizations for nonnegative symmetric matrices, finite graphs, and zero-diagonal symmetric nonnegative matrices (all proved under standard Lean axioms). (9 declarations; Breen, Riasanovsky, Tait & Urschel 2022; Gregory, Hershkowitz & Kirkland 2001; Liu & Mu-huo 2008; Fan, Wang & Gao 2008)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Breen, Riasanovsky, Tait & Urschel 2022](https://doi.org/10.1090/cams/14), *Maximum spread of graphs and bipartite graphs*; [Gregory, Hershkowitz & Kirkland 2001](https://doi.org/10.1016/s0024-3795(00)00086-0), *The spread of the spectrum of a graph*; [Liu & Mu-huo 2008](https://doi.org/10.1016/j.disc.2008.06.026), *On the spread of the spectrum of a graph*; [Fan, Wang & Gao 2008](https://doi.org/10.1016/j.laa.2008.03.012), *Minimizing the least eigenvalues of unicyclic graphs with application to spectral spread*


### Average Energy, McClelland Rigidity, and the Li–Li–Shi–Gutman Bound

`PaperLib.Combinatorics.SpectralGraph.MedianEigenvalues.AverageEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/MedianEigenvalues/AverageEnergy.lean) · 37 public theorems · 1 definitions · 798 lines

Flags: 1 formalization caveat

This module develops the average energy (energy per vertex) `PaperLib.SimpleGraph.averageEnergy` of a finite simple graph, its zero-trace positive- and negative-part spectral representations, half-energy subset sum bounds, the Li–Li–Shi–Gutman inequality bounding both median eigenvalues in absolute value by `PaperLib.SimpleGraph.averageEnergy`, McClelland's `√d` upper bound under `G.averageDegree ≤ d` together with complete equality rigidity (edgeless graphs at `d = 0` and spanning matchings / `1`-regular graphs at `d = 1`, hence strict inequality `< √d` for all `1 < d`), average-degree median eigenvalue corollaries, and concrete evaluations on `⊤ : SimpleGraph (Fin 2)` ($K_2$) and `⊤ : SimpleGraph (Fin 3)` ($K_3$).

**Main declarations**

- **Average energy and zero-trace spectral representations**: `PaperLib.SimpleGraph.averageEnergy`, `PaperLib.SimpleGraph.averageEnergy_def`, `PaperLib.SimpleGraph.averageEnergy_congr_decidable`, `PaperLib.SimpleGraph.averageEnergy_eq_sum_abs_div`, `PaperLib.SimpleGraph.averageEnergy_mul_card_eq_energy`, `PaperLib.SimpleGraph.averageEnergy_nonneg`, `PaperLib.SimpleGraph.averageEnergy_bot`, `PaperLib.SimpleGraph.averageEnergy_eq_zero_of_isEmpty`, `PaperLib.SimpleGraph.averageEnergy_eq_zero_iff_eq_bot`, `PaperLib.SimpleGraph.Iso.averageEnergy_eq`, `PaperLib.SimpleGraph.energy_eq_two_mul_sum_filter_pos`, `PaperLib.SimpleGraph.energy_eq_two_mul_sum_filter_nonneg`, `PaperLib.SimpleGraph.energy_eq_neg_two_mul_sum_filter_neg`, `PaperLib.SimpleGraph.energy_eq_neg_two_mul_sum_filter_nonpos`, `PaperLib.SimpleGraph.averageEnergy_eq_two_div_card_mul_sum_filter_nonneg`, `PaperLib.SimpleGraph.averageEnergy_eq_neg_two_div_card_mul_sum_filter_nonpos`, `PaperLib.SimpleGraph.abs_sum_adjEigenvalues_le_half_energy`, `PaperLib.SimpleGraph.abs_sum_adjEigenvalues_le_half_averageEnergy_mul_card`.
- **Li–Li–Shi–Gutman median-eigenvalue bound**: `PaperLib.SimpleGraph.upperMedianEigenvalue_le_averageEnergy`, `PaperLib.SimpleGraph.neg_averageEnergy_le_lowerMedianEigenvalue`, `PaperLib.SimpleGraph.abs_upperMedianEigenvalue_le_averageEnergy`, `PaperLib.SimpleGraph.abs_lowerMedianEigenvalue_le_averageEnergy`.
- **McClelland bound, equality rigidity, and median-eigenvalue corollaries**: `PaperLib.SimpleGraph.top_isMatching_iff_isRegularOfDegree_one`, `PaperLib.SimpleGraph.top_isPerfectMatching_iff_isRegularOfDegree_one`, `PaperLib.SimpleGraph.averageEnergy_le_sqrt_averageDegree`, `PaperLib.SimpleGraph.averageEnergy_le_sqrt_of_averageDegree_le`, `PaperLib.SimpleGraph.averageEnergy_eq_sqrt_iff_isRegularOfDegree_one_of_averageDegree_le`, `PaperLib.SimpleGraph.averageEnergy_eq_sqrt_iff_of_averageDegree_le`, `PaperLib.SimpleGraph.averageEnergy_eq_sqrt_averageDegree_iff`, `PaperLib.SimpleGraph.averageEnergy_lt_sqrt_of_averageDegree_le`, `PaperLib.SimpleGraph.abs_upperMedianEigenvalue_le_sqrt_averageDegree`, `PaperLib.SimpleGraph.abs_lowerMedianEigenvalue_le_sqrt_averageDegree`, `PaperLib.SimpleGraph.abs_upperMedianEigenvalue_le_sqrt_of_averageDegree_le`, `PaperLib.SimpleGraph.abs_lowerMedianEigenvalue_le_sqrt_of_averageDegree_le`.
- **Concrete benchmark witnesses**: `PaperLib.SimpleGraph.averageEnergy_top_fin_two`, `PaperLib.SimpleGraph.energy_top_fin_three`, `PaperLib.SimpleGraph.averageEnergy_top_fin_three`, `PaperLib.SimpleGraph.averageEnergy_top_fin_three_lt_sqrt_two`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for average graph energy, McClelland rigidity, and energy-based median eigenvalue bounds. (37 declarations; McClelland 1971; Mohar 2014; Ye, Yang, Mandal & Klein 2016)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Li, Shi & Gutman 2012](https://doi.org/10.1007/978-1-4614-4220-2), *Graph Energy*; [McClelland 1971](https://doi.org/10.1063/1.1674889), *Properties of the Latent Roots of a Matrix: The Estimation of pi-Electron Energies*; [Mohar 2014](https://doi.org/10.1016/j.jctb.2014.12.001), *Median eigenvalues and the HOMO–LUMO index of graphs*; [Ye, Yang, Mandal & Klein 2016](https://doi.org/10.1016/j.laa.2016.10.020), *Graph invertibility and median eigenvalues*


### Median Eigenvalues of Finite Simple Graphs

`PaperLib.Combinatorics.SpectralGraph.MedianEigenvalues.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/MedianEigenvalues/Basic.lean) · 49 public theorems · 4 definitions · 591 lines

This module develops the zero-indexed median indices `PaperLib.SimpleGraph.upperMedianIndex` and `PaperLib.SimpleGraph.lowerMedianIndex`, the upper and lower median adjacency eigenvalues `PaperLib.SimpleGraph.upperMedianEigenvalue` and `PaperLib.SimpleGraph.lowerMedianEigenvalue` of nonempty finite simple graphs, their behavior under parity, `Fin.rev` order reversal, graph isomorphisms, and bipartite spectral symmetry, spectral-radius and maximum-degree bounds, spectral tail-counting (quantile) characterizations, and concrete benchmark evaluations on `⊥`, `⊤ : SimpleGraph (Fin 2)` ($K_2$), and `⊤ : SimpleGraph (Fin 3)` ($K_3$).

**Main declarations**

- **Median indices**: `PaperLib.SimpleGraph.upperMedianIndex`, `PaperLib.SimpleGraph.lowerMedianIndex`, `PaperLib.SimpleGraph.upperMedianIndex_def`, `PaperLib.SimpleGraph.lowerMedianIndex_def`, `PaperLib.SimpleGraph.val_upperMedianIndex`, `PaperLib.SimpleGraph.val_lowerMedianIndex`, `PaperLib.SimpleGraph.val_upperMedianIndex_add_one`, `PaperLib.SimpleGraph.val_lowerMedianIndex_add_one`, `PaperLib.SimpleGraph.upperMedianIndex_le_lowerMedianIndex`, `PaperLib.SimpleGraph.upperMedianIndex_eq_lowerMedianIndex_iff`, `PaperLib.SimpleGraph.upperMedianIndex_lt_lowerMedianIndex_iff`, `PaperLib.SimpleGraph.rev_upperMedianIndex`, `PaperLib.SimpleGraph.rev_lowerMedianIndex`, `PaperLib.SimpleGraph.two_mul_val_upperMedianIndex_lt`, `PaperLib.SimpleGraph.card_le_two_mul_val_upperMedianIndex_add_one`, `PaperLib.SimpleGraph.card_le_two_mul_sub_val_lowerMedianIndex`.
- **Median eigenvalues, symmetry, and degree bounds**: `PaperLib.SimpleGraph.upperMedianEigenvalue`, `PaperLib.SimpleGraph.lowerMedianEigenvalue`, `PaperLib.SimpleGraph.upperMedianEigenvalue_def`, `PaperLib.SimpleGraph.lowerMedianEigenvalue_def`, `PaperLib.SimpleGraph.upperMedianEigenvalue_congr_decidable`, `PaperLib.SimpleGraph.lowerMedianEigenvalue_congr_decidable`, `PaperLib.SimpleGraph.lowerMedianEigenvalue_le_upperMedianEigenvalue`, `PaperLib.SimpleGraph.upperMedianEigenvalue_eq_lowerMedianEigenvalue_of_odd`, `PaperLib.SimpleGraph.Iso.upperMedianEigenvalue_eq`, `PaperLib.SimpleGraph.Iso.lowerMedianEigenvalue_eq`, `PaperLib.SimpleGraph.IsBipartite.lowerMedianEigenvalue_eq_neg_upperMedianEigenvalue`, `PaperLib.SimpleGraph.IsBipartite.upperMedianEigenvalue_eq_neg_lowerMedianEigenvalue`, `PaperLib.SimpleGraph.IsBipartite.upperMedianEigenvalue_nonneg`, `PaperLib.SimpleGraph.IsBipartite.lowerMedianEigenvalue_nonpos`, `PaperLib.SimpleGraph.abs_upperMedianEigenvalue_le_adjSpectralRadius`, `PaperLib.SimpleGraph.abs_lowerMedianEigenvalue_le_adjSpectralRadius`, `PaperLib.SimpleGraph.abs_upperMedianEigenvalue_le_maxDegree`, `PaperLib.SimpleGraph.abs_lowerMedianEigenvalue_le_maxDegree`, `PaperLib.SimpleGraph.abs_upperMedianEigenvalue_le_of_maxDegree_le`, `PaperLib.SimpleGraph.abs_lowerMedianEigenvalue_le_of_maxDegree_le`.
- **Spectral tail-counting (quantile) characterizations**: `PaperLib.SimpleGraph.upperMedianEigenvalue_le_adjEigenvalues`, `PaperLib.SimpleGraph.adjEigenvalues_le_lowerMedianEigenvalue`, `PaperLib.SimpleGraph.lt_adjEigenvalues_of_lt_upperMedianEigenvalue`, `PaperLib.SimpleGraph.adjEigenvalues_lt_of_lowerMedianEigenvalue_lt`, `PaperLib.SimpleGraph.upperMedianEigenvalue_le_iff_card_filter_lt`, `PaperLib.SimpleGraph.lt_upperMedianEigenvalue_iff_le_card_filter`, `PaperLib.SimpleGraph.le_lowerMedianEigenvalue_iff_card_filter_lt`, `PaperLib.SimpleGraph.lowerMedianEigenvalue_lt_iff_le_card_filter`.
- **Concrete benchmark witnesses**: `PaperLib.SimpleGraph.upperMedianEigenvalue_bot`, `PaperLib.SimpleGraph.lowerMedianEigenvalue_bot`, `PaperLib.SimpleGraph.upperMedianEigenvalue_top_fin_two`, `PaperLib.SimpleGraph.lowerMedianEigenvalue_top_fin_two`, `PaperLib.SimpleGraph.lowerMedianEigenvalue_lt_upperMedianEigenvalue_top_fin_two`, `PaperLib.SimpleGraph.upperMedianEigenvalue_top_fin_three`, `PaperLib.SimpleGraph.lowerMedianEigenvalue_top_fin_three`, `PaperLib.SimpleGraph.upperMedianEigenvalue_top_fin_three_lt_zero`, `PaperLib.SimpleGraph.lowerMedianEigenvalue_ne_neg_upperMedianEigenvalue_top_fin_three`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for upper and lower median adjacency eigenvalues of finite simple graphs and spectral ordering properties. (49 declarations; Mohar 2014; Ye, Yang, Mandal & Klein 2016)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Mohar 2014](https://doi.org/10.1016/j.jctb.2014.12.001), *Median eigenvalues and the HOMO–LUMO index of graphs*; [Ye, Yang, Mandal & Klein 2016](https://doi.org/10.1016/j.laa.2016.10.020), *Graph invertibility and median eigenvalues*


### Open Conjectures on Median Eigenvalues and Sharpness Below Degree Two

`PaperLib.Combinatorics.SpectralGraph.MedianEigenvalues.Conjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/MedianEigenvalues/Conjectures.lean) · 37 public theorems · 8 definitions · 896 lines

Flags: states conjecture(s)

This module formulates canonical `Prop` statements under standard Lean axioms for the central open conjectures on median eigenvalues of bounded-degree and bounded-average-degree finite simple graphs, establishes their `Fin (n + 1)` and universe-polymorphic characterizations and conditional implications, characterizes vertex-disjoint unions of projective-plane incidence graphs of order `3` (`PG(2, 3)`), and constructs the infinite family `PaperLib.SimpleGraph.triangleEdgeUnionGraph a b` ($a K_3 \sqcup b K_2$) refuting the `√(d - 1)` median-eigenvalue bound across the entire average- degree interval `d ∈ [1, 2)`.

**Main declarations**

- **Order-`3` projective-plane incidence unions**: `PaperLib.SimpleGraph.IsProjectivePlaneOrderThreeIncidenceUnion`, `PaperLib.SimpleGraph.isProjectivePlaneOrderThreeIncidenceUnion_def`, `PaperLib.SimpleGraph.isProjectivePlaneOrderThreeIncidenceUnion_iff_order`, `PaperLib.SimpleGraph.Iso.isProjectivePlaneOrderThreeIncidenceUnion_iff`, `PaperLib.SimpleGraph.IsProjectivePlaneOrderThreeIncidenceUnion.card_supp_eq_twenty_six`, `PaperLib.SimpleGraph.IsProjectivePlaneOrderThreeIncidenceUnion.twenty_six_dvd_card`, `PaperLib.SimpleGraph.not_isProjectivePlaneOrderThreeIncidenceUnion_top_fin_four`.
- **Canonical open conjectures on median eigenvalues**: `PaperLib.SimpleGraph.MoharMedianEigenvalueConjecture`, `PaperLib.SimpleGraph.moharMedianEigenvalueConjecture_def`, `PaperLib.SimpleGraph.moharMedianEigenvalueConjecture_iff_fin`, `PaperLib.SimpleGraph.moharMedianEigenvalueConjecture_iff`, `PaperLib.SimpleGraph.SubquarticLowerMedianConjecture`, `PaperLib.SimpleGraph.subquarticLowerMedianConjecture_def`, `PaperLib.SimpleGraph.subquarticLowerMedianConjecture_iff_fin`, `PaperLib.SimpleGraph.subquarticLowerMedianConjecture_iff`, `PaperLib.SimpleGraph.subquarticLowerMedianConjecture_iff_lowerMedianEigenvalue`, `PaperLib.SimpleGraph.SubquarticStrengthenedMedianConjecture`, `PaperLib.SimpleGraph.subquarticStrengthenedMedianConjecture_def`, `PaperLib.SimpleGraph.subquarticStrengthenedMedianConjecture_iff_fin`, `PaperLib.SimpleGraph.subquarticStrengthenedMedianConjecture_iff`, `PaperLib.SimpleGraph.AverageDegreeMedianEigenvalueConjecture`, `PaperLib.SimpleGraph.averageDegreeMedianEigenvalueConjecture_def`, `PaperLib.SimpleGraph.averageDegreeMedianEigenvalueConjecture_iff_fin`, `PaperLib.SimpleGraph.averageDegreeMedianEigenvalueConjecture_iff`, `PaperLib.SimpleGraph.MoharMedianEigenvalueConjecture.subquarticLowerMedianConjecture`, `PaperLib.SimpleGraph.AverageDegreeMedianEigenvalueConjecture.moharMedianEigenvalueConjecture`, `PaperLib.SimpleGraph.AverageDegreeMedianEigenvalueConjecture.subquarticLowerMedianConjecture`, `PaperLib.SimpleGraph.not_moharMedianEigenvalueConjecture_one`.
- **Disjoint triangle-edge unions $a K_3 \sqcup b K_2$ and counterexamples on $d \in [1, 2)$**: `PaperLib.SimpleGraph.triangleEdgeUnionGraph`, `PaperLib.SimpleGraph.triangleEdgeUnionGraph_def`, `PaperLib.SimpleGraph.instDecidableRelTriangleEdgeUnionGraphAdj`, `PaperLib.SimpleGraph.card_verts_triangleEdgeUnionGraph`, `PaperLib.SimpleGraph.averageDegree_triangleEdgeUnionGraph`, `PaperLib.SimpleGraph.charpoly_adjMatrix_triangleEdgeUnionGraph`, `PaperLib.SimpleGraph.spectrumMultiset_triangleEdgeUnionGraph`, `PaperLib.SimpleGraph.upperMedianEigenvalue_triangleEdgeUnionGraph_of_pos_left`, `PaperLib.SimpleGraph.lowerMedianEigenvalue_triangleEdgeUnionGraph_of_pos_left`, `PaperLib.SimpleGraph.upperMedianEigenvalue_triangleEdgeUnionGraph_zero_left`, `PaperLib.SimpleGraph.lowerMedianEigenvalue_triangleEdgeUnionGraph_zero_left`, `PaperLib.SimpleGraph.abs_upperMedianEigenvalue_triangleEdgeUnionGraph`, `PaperLib.SimpleGraph.abs_lowerMedianEigenvalue_triangleEdgeUnionGraph`, `PaperLib.SimpleGraph.sqrt_averageDegree_sub_one_lt_abs_medianEigenvalues_triangleEdgeUnionGraph`, `PaperLib.SimpleGraph.exists_fin_one_lt_averageDegree_le_and_medianEigenvalues_eq_neg_one`, `PaperLib.SimpleGraph.exists_fin_averageDegree_le_and_sqrt_sub_one_lt_abs_medianEigenvalues`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for canonical open conjectures on median eigenvalues of bounded-degree and bounded-average-degree graphs and sharpness below degree two. (38 declarations; Mohar 2014; Mohar & Tayfeh-Rezaie 2014; Mohar 2016; Wang & Zhang 2023)
- *conjecture, exact match* — Mohar maximum-degree median eigenvalue conjecture bounding both median eigenvalues by sqrt(d - 1). (1 declaration; Mohar 2014; Mohar 2016)
- *conjecture, exact match* — Subquartic lower median-eigenvalue conjecture bounding median eigenvalues below by -sqrt(3) for maxDegree at most 4. (1 declaration; Mohar 2014; Mohar & Tayfeh-Rezaie 2014)
- *conjecture, exact match* — Strengthened subquartic median-eigenvalue conjecture bounding median eigenvalues by sqrt(2) outside unions of order-3 projective plane incidence graphs. (1 declaration; Mohar 2014; Mohar & Tayfeh-Rezaie 2014; Wang & Zhang 2023)
- *conjecture, exact match* — Average-degree median eigenvalue conjecture bounding both median eigenvalues by sqrt(d - 1) for averageDegree at most d. (1 declaration; Mohar 2014; Ye, Yang, Mandal & Klein 2016; Wang & Zhang 2023)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Li, Shi & Gutman 2012](https://doi.org/10.1007/978-1-4614-4220-2), *Graph Energy*; [Mohar 2014](https://doi.org/10.1016/j.jctb.2014.12.001), *Median eigenvalues and the HOMO–LUMO index of graphs*; [Mohar & Tayfeh-Rezaie 2014](https://doi.org/10.1007/s10801-014-0558-x), *Median eigenvalues of bipartite graphs*; [Mohar 2016](https://doi.org/10.1017/s0963548316000201), *Median Eigenvalues of Bipartite Subcubic Graphs*; [Wang & Zhang 2023](https://doi.org/10.1016/j.dam.2023.09.015), *A note on median eigenvalues of subcubic graphs*; [Ye, Yang, Mandal & Klein 2016](https://doi.org/10.1016/j.laa.2016.10.020), *Graph invertibility and median eigenvalues*


### Spectral Moments, Extremal Eigenvalue Multiplicity, and Eigenvalue-Product Integrality

`PaperLib.Combinatorics.SpectralGraph.MedianEigenvalues.MomentsIntegrality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/MedianEigenvalues/MomentsIntegrality.lean) · 24 public theorems · 0 definitions · 675 lines

This module develops three foundational spectral-combinatorial tools for bounding interior and median adjacency eigenvalues of finite simple graphs:

1. **Adjacency spectral moments in average-degree form**: exact second-moment identity `∑ i, λᵢ(G)² = d̄(G) · |V|`, nonnegativity and triangle-freeness characterization of the third moment `∑ i, λᵢ(G)³`, fourth-moment lower bounds `∑ v, (2 d(v)² - d(v)) ≤ ∑ i, λᵢ(G)⁴` and `(2 d̄(G)² - d̄(G)) · |V| ≤ ∑ i, λᵢ(G)⁴` (via Cauchy–Schwarz), and maximum-degree upper bounds on `|λᵢ(G)|` and `d̄(G)`.
2. **Extremal eigenvalue multiplicity bounds**: for any finite simple graph `G` with `G.maxDegree ≤ d` and any `μ : ℝ` with `|μ| = d`, every connected component supporting a nonzero `μ`-eigenvector is `d`-regular of order at least `d + 1` with constant eigenvector modulus, so the multiplicity of `μ` satisfies `mult(μ, G) * (d + 1) ≤ |V|` (and strictly `< |V| / 2` on nonempty graphs when `2 ≤ d`).
3. **Eigenvalue-product integrality**: if a monic integer polynomial `P : ℤ[X]` splits over `ℝ` as `∏ i, (X - μᵢ)`, then for every integer `c : ℤ` the product of `(c - μᵢ)` over indices with `μᵢ ≠ c` is a nonzero integer and hence has absolute value at least `1`. Specializing to `(G.adjMatrix ℤ).charpoly` and `((G.adjMatrix ℤ) ^ 2).charpoly` yields integrality and `≥ 1` modulus lower bounds for shifted adjacency eigenvalue products and squared-eigenvalue products.

**Main declarations**

- **Spectral moments and degree bounds (`PaperLib.SimpleGraph`)**: `PaperLib.SimpleGraph.sum_adjEigenvalues_sq_eq_averageDegree_mul_card`, `PaperLib.SimpleGraph.sum_adjEigenvalues_cube_nonneg`, `PaperLib.SimpleGraph.sum_adjEigenvalues_cube_eq_zero_iff_cliqueFree_three`, `PaperLib.SimpleGraph.sum_two_mul_degree_sq_sub_degree_le_sum_adjEigenvalues_pow_four`, `PaperLib.SimpleGraph.two_mul_averageDegree_sq_sub_mul_card_le_sum_adjEigenvalues_pow_four`, `PaperLib.SimpleGraph.abs_adjEigenvalues_le_of_maxDegree_le`, `PaperLib.SimpleGraph.averageDegree_le_of_maxDegree_le`.
- **Extremal eigenvalue multiplicity (`PaperLib.SimpleGraph`)**: `PaperLib.SimpleGraph.card_filter_adjEigenvalues_eq_mul_succ_le_card`, `PaperLib.SimpleGraph.card_filter_adjEigenvalues_eq_natCast_mul_succ_le_card`, `PaperLib.SimpleGraph.card_filter_adjEigenvalues_eq_neg_natCast_mul_succ_le_card`, `PaperLib.SimpleGraph.two_mul_card_filter_adjEigenvalues_eq_lt_card`, `PaperLib.SimpleGraph.two_mul_card_filter_adjEigenvalues_eq_neg_lt_card`.
- **Eigenvalue-product integrality (`PaperLib.Polynomial`, `PaperLib.SimpleGraph`)**: `PaperLib.Polynomial.exists_int_ne_zero_prod_sub_of_monic_map_eq_prod`, `PaperLib.Polynomial.one_le_prod_abs_sub_of_monic_map_eq_prod`, `PaperLib.SimpleGraph.exists_int_ne_zero_prod_add_adjEigenvalues`, `PaperLib.SimpleGraph.one_le_prod_abs_add_adjEigenvalues`, `PaperLib.SimpleGraph.charpoly_adjMatrix_sq_real_eq_prod`, `PaperLib.SimpleGraph.exists_int_ne_zero_prod_sub_adjEigenvalues_sq`, `PaperLib.SimpleGraph.one_le_prod_abs_sub_adjEigenvalues_sq`, `PaperLib.SimpleGraph.one_le_prod_abs_sub_adjEigenvalues_sq_of_abs_ne_sqrt`.
- **Concrete `[Nontrivial]` benchmarks (`PaperLib.SimpleGraph`)**: `PaperLib.SimpleGraph.card_filter_adjEigenvalues_eq_two_top_fin_three`, `PaperLib.SimpleGraph.sum_adjEigenvalues_cube_top_fin_three`, `PaperLib.SimpleGraph.sum_adjEigenvalues_cube_cycleGraph_four`, `PaperLib.SimpleGraph.sum_adjEigenvalues_pow_four_top_fin_three`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for adjacency spectral moments in average-degree form, extremal eigenvalue multiplicities, and eigenvalue-product integrality. (24 declarations; Mohar 2014; Guo & Mohar 2014; Ye, Yang, Mandal & Klein 2016)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Mohar 2014](https://doi.org/10.1016/j.jctb.2014.12.001), *Median eigenvalues and the HOMO–LUMO index of graphs*; [Guo & Mohar 2014](https://doi.org/10.1016/j.laa.2014.02.016), *Large regular bipartite graphs with median eigenvalue 1*; [Ye, Yang, Mandal & Klein 2016](https://doi.org/10.1016/j.laa.2016.10.020), *Graph invertibility and median eigenvalues*


### Merris Vertex Bound and Feng–Yu (2009) Equality Characterization

`PaperLib.Combinatorics.SpectralGraph.MerrisFengYu` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/MerrisFengYu.lean) · 12 public theorems · 1 definitions · 418 lines

This module defines Merris's vertex average 2-degree bound `SimpleGraph.merrisVertexBound`, computes the signless Laplacian spectral radius `q(G) = d₁ + d₂` of arbitrary finite semi-regular bipartite graphs, and establishes the Feng–Yu (2009) equality characterization: for a connected finite simple graph `G` on a nontrivial vertex type, `q(G) = sup' u, G.merrisVertexBound u` holds if and only if `G` is regular or semi-regular bipartite.

**Main declarations**

- **Merris vertex bound & semi-regular bipartite signless radius (`SimpleGraph`)**: `SimpleGraph.merrisVertexBound`, `SimpleGraph.merrisVertexBound_def`, `SimpleGraph.merrisVertexBound_apply`, `SimpleGraph.Iso.merrisVertexBound_eq`, `SimpleGraph.IsRegularOfDegree.merrisVertexBound_eq`, `SimpleGraph.IsSemiRegularBipartiteWith.merrisVertexBound_eq`, `SimpleGraph.IsSemiRegularBipartiteWith.signlessLapSpectralRadius_eq`.
- **Feng–Yu characterization (`SimpleGraph`)**: `SimpleGraph.Connected.signlessLapSpectralRadius_le_sup'_merris`, `SimpleGraph.Connected.signlessLapSpectralRadius_eq_sup'_merris_iff`.
- **Concrete `[Nontrivial]` and strict-inequality witnesses (`SimpleGraph`)**: `SimpleGraph.completeGraph_fin_three_signlessLapSpectralRadius_eq_sup'_merris`, `SimpleGraph.signlessLapSpectralRadius_pathGraph_three`, `SimpleGraph.pathGraph_three_signlessLapSpectralRadius_eq_sup'_merris`, `SimpleGraph.starPlusEdgeGraph_four_signlessLapSpectralRadius_lt_sup'_merris`.

**Literature-linked results**

- *theorem, close match* — Merris's upper bound on the signless Laplacian spectral radius and Feng–Yu's connected regular or bipartite-semiregular equality characterization. (12 declarations; Merris 1998; Feng & Yu 2009; Cvetkovic & Simic 2009; Cvetkovic, Rowlinson & Simic 2007)

**Sources**: [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Merris 1998](https://doi.org/10.1016/s0024-3795(98)10148-9), *A note on Laplacian graph eigenvalues*; [Feng & Yu 2009](https://doi.org/10.2298/pim0999035f), *On three conjectures involving the signless Laplacian spectral radius of graphs*; [Cvetkovic & Simic 2009](https://doi.org/10.2298/pim0999019c), *Towards a spectral theory of graphs based on the signless Laplacian, I*; [Cvetkovic, Rowlinson & Simic 2007](https://doi.org/10.2298/pim0795011c), *Eigenvalue bounds for the signless laplacian*


### Finite-State Metropolis–Hastings, Bistochastic Quadratic Forms, and Graph Metropolis Walks

`PaperLib.Combinatorics.SpectralGraph.MetropolisWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/MetropolisWalk.lean) · 63 public theorems · 3 definitions · 886 lines

Flags: 1 formalization caveat

This module develops finite-state Metropolis–Hastings transition matrices and their Billera–Diaconis `π`-weighted off-diagonal `ℓ¹` projection optimality, Gram contraction and Dirichlet quadratic-form bounds for doubly stochastic matrices, and the simple random-walk and uniformizing Metropolis transition matrices of a finite simple graph:

1. **Finite-state Metropolis–Hastings (`Matrix.metropolisHastings`)**: row-sum conservation, `π`-reversibility, `π`-stationarity, row-stochasticity, constant-weight reduction to `π = 1`, and the Billera–Diaconis geometric `ℓ¹` optimality theorem over `π`-reversible matrices.
2. **Doubly stochastic Gram matrices and symmetric quadratic forms**: closure of `doublyStochastic ℝ V` under `Q * Qᵀ`, symmetry, positive semidefiniteness, left `ℓ²` contraction `(v ᵥ* Q) ⬝ᵥ (v ᵥ* Q) ≤ v ⬝ᵥ v`, and paired quadratic identities enclosing the numerical range and spectrum of symmetric doubly stochastic matrices in `[-1, 1]`.
3. **Graph random-walk transition matrix (`SimpleGraph.walkMatrix`)**: degree-normalized adjacency transitions, row-stochasticity and `D^{1/2}` similarity to `1 - G.normLapMatrix` when degrees are positive, unconditional real-eigenvalue enclosure in `[-1, 1]`, characterization of eigenvalue `-1` by bipartite connected components, and regular-graph specialization.
4. **Uniformizing graph Metropolis matrix (`SimpleGraph.metropolisMatrix`) and witnesses**: unconditional symmetry, double stochasticity, quadratic and eigenvalue bounds in `[-1, 1]`, identification with `Matrix.metropolisHastings G.walkMatrix 1` and off-diagonal `ℓ¹` optimality, regular-graph coincidence with `G.walkMatrix`, and `[Nontrivial]` witnesses on `pathGraph 3` and `Fin 2`.

**Main declarations**

- **Finite-state Metropolis–Hastings (`Matrix`)**: `Matrix.metropolisHastings`, `Matrix.mul_metropolisHastings_comm`, `Matrix.vecMul_metropolisHastings_self`, `Matrix.metropolisHastings_mem_rowStochastic`, `Matrix.metropolisHastings_one_mem_doublyStochastic`, `Matrix.sum_offDiag_abs_metropolisHastings_sub`, `Matrix.sum_offDiag_abs_metropolisHastings_le`, `Matrix.sum_offDiag_abs_metropolisHastings_one_le`.
- **Doubly stochastic Gram & quadratic forms (`Matrix`)**: `Matrix.mul_transpose_mem_doublyStochastic`, `Matrix.posSemidef_mul_transpose`, `Matrix.vecMul_dotProduct_self_le_of_mem_doublyStochastic`, `Matrix.dotProduct_self_sub_mulVec_of_symm_doublyStochastic`, `Matrix.dotProduct_self_add_mulVec_of_symm_doublyStochastic`, `Matrix.IsHermitian.eigenvalues₀_mem_Icc_of_mem_doublyStochastic`.
- **Graph random-walk & Metropolis matrices (`SimpleGraph`)**: `SimpleGraph.walkMatrix`, `SimpleGraph.sqrtDegMatrix_mul_walkMatrix_mul_invSqrtDegMatrix`, `SimpleGraph.charpoly_walkMatrix_eq`, `SimpleGraph.walkMatrix_eigenvalue_mem_Icc`, `SimpleGraph.exists_walkMatrix_mulVec_eq_neg_smul_iff`, `SimpleGraph.Connected.exists_walkMatrix_mulVec_eq_neg_smul_iff_isBipartite`, `SimpleGraph.metropolisMatrix`, `SimpleGraph.metropolisMatrix_mem_doublyStochastic`, `SimpleGraph.eigenvalues₀_metropolisMatrix_mem_Icc`, `SimpleGraph.metropolisMatrix_eq_metropolisHastings_walkMatrix_one`, `SimpleGraph.sum_offDiag_abs_metropolisMatrix_sub_walkMatrix_le`, `SimpleGraph.IsRegularOfDegree.metropolisMatrix_eq_walkMatrix`.

**Literature-linked results**

- *theorem, close match* — Reversibility, bistochastic Dirichlet quadratic-form identities, and spectral gap properties of graph Metropolis walks. (63 declarations; Billera & Diaconis 2001; Chung 1997; Alon 1986)

**Sources**: [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Billera & Diaconis 2001](https://doi.org/10.1214/ss/1015346318), *A Geometric Interpretation of the Metropolis-Hastings Algorithm*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Alon 1986](https://doi.org/10.1007/bf02579166), *Eigenvalues and expanders*


### Modal Laplacian Decomposition, Disagreement Subspace, and Kronecker Actions

`PaperLib.Combinatorics.SpectralGraph.ModalLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/ModalLaplacian.lean) · 36 public theorems · 10 definitions · 615 lines

This module develops the orthogonal modal decomposition of the combinatorial graph Laplacian `SimpleGraph.lapMatrix` on the disagreement subspace $\mathbf{1}^\perp \subseteq \mathbb{R}^V$, together with vector-valued agreement/disagreement modal projections, Parseval energy identities, and Kronecker modal actions for networked multi-agent systems:

1. **Disagreement subspace and Laplacian eigenbasis**:
- `SimpleGraph.onesVec`: the all-ones agreement vector $\mathbf{1} \in \mathbb{R}^V$.
- `SimpleGraph.disagreeSubmodule`: the orthogonal complement $\mathbf{1}^\perp$, characterized by zero coordinate sum (`SimpleGraph.mem_disagreeSubmodule_iff`) and dimension `SimpleGraph.laplacianDisagreeDim` ($|V| - 1$, `SimpleGraph.finrank_disagreeSubmodule`).
- `SimpleGraph.disagreeLaplacianMap`: the symmetric restriction of $L(G)$ to `SimpleGraph.disagreeSubmodule`.
- `SimpleGraph.laplacianDisagreeBasis` and `SimpleGraph.laplacianDisagreeEigenvalues`: orthonormal eigenbasis and antitone disagreement eigenvalues $\lambda_0(G) \ge \dots \ge \lambda_{|V|-2}(G)$ (`SimpleGraph.antitone_laplacianDisagreeEigenvalues`), identifying the largest disagreement eigenvalue with `SimpleGraph.maxLapEigenvalue` (`SimpleGraph.laplacianDisagreeEigenvalues_zero_eq_maxLapEigenvalue`) and establishing spectral enclosure `SimpleGraph.mem_Icc_laplacianDisagreeEigenvalues` in $[a(G), \lambda_{\max}(G)]$.
- `SimpleGraph.lapMatrix_completeGraph_eq`: explicit formula $L(K_V) = |V| I - \mathbf{1}\mathbf{1}^\top$ for the complete graph.
2. **Vector-valued modal projections, Parseval identities, and Kronecker actions**:
- `SimpleGraph.agreeAvg`, `SimpleGraph.agreeModalCoord`, `SimpleGraph.disagreeModalCoord`, and `SimpleGraph.disagreePart` for node-indexed state arrays `x : V → d → ℝ`.
- Exact Pythagorean/Parseval identities `SimpleGraph.sum_sq_eq_agree_add_sum_disagree`, `SimpleGraph.sum_sq_disagreePart_eq`, and `SimpleGraph.sum_sq_agreeAvg_eq`.
- Kronecker modal decoupling identities `SimpleGraph.agreeModalCoord_mulVec`, `SimpleGraph.disagreeModalCoord_mulVec`, `SimpleGraph.agreeModalCoord_lapMulVec`, `SimpleGraph.disagreeModalCoord_lapMulVec`, and `SimpleGraph.agreeAvg_lapMulVec`.

**Main declarations**

- `SimpleGraph.laplacianDisagreeDim`, `SimpleGraph.pos_laplacianDisagreeDim`, `SimpleGraph.onesVec`, `SimpleGraph.disagreeSubmodule`, `SimpleGraph.mem_disagreeSubmodule_iff`, `SimpleGraph.finrank_disagreeSubmodule`, `SimpleGraph.disagreeLaplacianMap`, `SimpleGraph.laplacianDisagreeBasis`, `SimpleGraph.laplacianDisagreeEigenvalues`, `SimpleGraph.antitone_laplacianDisagreeEigenvalues`, `SimpleGraph.lapMatrix_mulVec_laplacianDisagreeBasis`, `SimpleGraph.sum_laplacianDisagreeBasis_eq_zero`, `SimpleGraph.algebraicConnectivity_le_laplacianDisagreeEigenvalues`, `SimpleGraph.laplacianDisagreeEigenvalues_le_max`, `SimpleGraph.laplacianDisagreeEigenvalues_zero_eq_maxLapEigenvalue`, `SimpleGraph.mem_Icc_laplacianDisagreeEigenvalues`, `SimpleGraph.lapMatrix_completeGraph_eq`.
- `SimpleGraph.agreeAvg`, `SimpleGraph.agreeModalCoord`, `SimpleGraph.disagreeModalCoord`, `SimpleGraph.disagreePart`, `SimpleGraph.sum_sq_eq_agree_add_sum_disagree`, `SimpleGraph.sum_sq_disagreePart_eq`, `SimpleGraph.sum_sq_agreeAvg_eq`, `SimpleGraph.agreeModalCoord_mulVec`, `SimpleGraph.disagreeModalCoord_mulVec`, `SimpleGraph.agreeModalCoord_lapMulVec`, `SimpleGraph.disagreeModalCoord_lapMulVec`, `SimpleGraph.agreeAvg_lapMulVec`.

**Literature-linked results**

- *theorem, close match* — Modal Parseval energy identities, identification of maximum disagreement eigenvalues with maxLapEigenvalue, and Kronecker modal consensus actions. (35 declarations; Merris 1994; Hammond, Vandergheynst & Gribonval 2010; Nedic, Ozdaglar & Parrilo 2010; Andreasson, Dimarogonas, Sandberg & Johansson 2014)

**Sources**: [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Merris 1994](https://doi.org/10.1016/0024-3795(94)90486-3), *Laplacian matrices of graphs: a survey*; [Hammond, Vandergheynst & Gribonval 2010](https://doi.org/10.1016/j.acha.2010.04.005), *Wavelets on graphs via spectral graph theory*; [Nedic, Ozdaglar & Parrilo 2010](https://doi.org/10.1109/tac.2010.2041686), *Constrained Consensus and Optimization in Multi-Agent Networks*; [Andreasson, Dimarogonas, Sandberg & Johansson 2014](https://doi.org/10.1109/tac.2014.2309281), *Distributed Control of Networked Dynamical Systems: Static Feedback, Integral Action and Consensus*


### Modified Graph Laplacians and Associated Doubly Stochastic Matrices

`PaperLib.Combinatorics.SpectralGraph.ModifiedLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/ModifiedLaplacian.lean) · 73 public theorems · 4 definitions · 600 lines

Foundational definitions and structural properties for modified graph Laplacians $\tilde{L}_G = L_G + I$, shifted implicit-Euler graph Laplacians $\tilde{L}_G^h = I + h L_G$, their doubly stochastic inverse matrices $B_G = \tilde{L}_G^{-1}$ and $(\tilde{L}_G^h)^{-1}$, and the cone-graph Laplacian submatrix realization, proved under standard Lean axioms.

**Main declarations**

- **Cone-graph degree and submatrix realization**: `SimpleGraph.coneGraph_degree_some` and `SimpleGraph.coneGraph_lapMatrix_submatrix_some` (on `SimpleGraph.coneGraph` from `PaperLib.Combinatorics.EdgeConnectivity.RainbowExtremal`).
- **Modified and shifted graph Laplacians**: `SimpleGraph.modLapMatrix` ($\tilde{L}_G = L_G + I$) and `SimpleGraph.shiftedLapMatrix` ($\tilde{L}_G^h = I + h L_G$), with entrywise formulas, symmetry, positive definiteness, invertibility for $h > 0$, and action on vectors and `1`.
- **Doubly stochastic inverse matrices**: `SimpleGraph.doublyStochMatrix` ($B_G = \tilde{L}_G^{-1}$) and `SimpleGraph.shiftedDoublyStochMatrix` ($(\tilde{L}_G^h)^{-1}$), with symmetry, positive definiteness, linear system characterizations, discrete minimum-principle nonnegativity, exact walk-reachability characterization of positivity, and membership in `doublyStochastic ℝ V`.
- **Isomorphism invariance and benchmark graphs**: `SimpleGraph.Iso.modLapMatrix_reindex`, `SimpleGraph.Iso.doublyStochMatrix_reindex`, `SimpleGraph.Iso.doublyStochMatrix_apply`, `SimpleGraph.modLapMatrix_bot`, `SimpleGraph.doublyStochMatrix_bot`, and `SimpleGraph.doublyStochMatrix_top_apply`.

**Literature-linked results**

- *theorem, close match* — Positive definiteness, discrete minimum-principle nonnegativity, walk-reachability positivity, doubly stochasticity, and cone-graph realization. (73 declarations; Chebotarev & Shamis 2002; Merris 1994; Chen & Zhang 2006)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*; [Chebotarev & Shamis 2002](https://doi.org/10.1016/s1571-0653(04)00058-7), *The Forest Metrics for Graph Vertices*; [Merris 1994](https://doi.org/10.1016/0024-3795(94)90486-3), *Laplacian matrices of graphs: a survey*; [Chen & Zhang 2006](https://doi.org/10.1016/j.dam.2006.09.008), *Resistance distance and the normalized Laplacian spectrum*


### Metric, Centrality, and Heat-Equation Properties of Modified Graph Laplacians

`PaperLib.Combinatorics.SpectralGraph.ModifiedLaplacianMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/ModifiedLaplacianMetric.lean) · 19 public theorems · 3 definitions · 360 lines

Path-product inequalities, strict diagonal dominance, the induced modified-Laplacian vertex metric $\rho(v_i, v_j) = b_{ii} + b_{jj} - 2 b_{ij}$, vertex remoteness centrality $r(i) = \sum_j \rho(v_i, v_j)$, and matrix exponential factorizations for the discrete heat propagator $\exp(t L_G) = \exp(-t I) \exp(t \tilde{L}_G) = e^{-t} \exp(t \tilde{L}_G)$, proved under standard Lean axioms.

**Main declarations**

- **Path-product inequality and diagonal dominance**: `SimpleGraph.shiftedDoublyStochMatrix_mul_le_diag_mul`, `SimpleGraph.doublyStochMatrix_mul_le_diag_mul`, `SimpleGraph.shiftedDoublyStochMatrix_le_diag`, `SimpleGraph.doublyStochMatrix_le_diag`, `SimpleGraph.shiftedDoublyStochMatrix_lt_diag`, and `SimpleGraph.doublyStochMatrix_lt_diag`.
- **Modified-Laplacian vertex metric and remoteness centrality**: `SimpleGraph.modLapDist`, `SimpleGraph.modLapMetricSpace`, `SimpleGraph.modLapRemoteness`, `SimpleGraph.modLapRemoteness_eq`, `SimpleGraph.modLapRemoteness_le_iff`, and `SimpleGraph.isMin_modLapRemoteness_iff`.
- **Discrete heat-equation matrix exponential identities**: `SimpleGraph.exp_smul_lapMatrix_eq_mul_exp_modLapMatrix` and `SimpleGraph.exp_smul_lapMatrix_eq_smul_exp_modLapMatrix`.

**Literature-linked results**

- *theorem, close match* — Path-product inequalities, strict diagonal dominance, remoteness optimality characterizations, and discrete heat-propagator matrix exponential identities. (19 declarations; Chebotarev & Shamis 2002; Chen & Zhang 2006; Merris 1994)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*; [Chebotarev & Shamis 2002](https://doi.org/10.1016/s1571-0653(04)00058-7), *The Forest Metrics for Graph Vertices*; [Chen & Zhang 2006](https://doi.org/10.1016/j.dam.2006.09.008), *Resistance distance and the normalized Laplacian spectrum*; [Merris 1994](https://doi.org/10.1016/0024-3795(94)90486-3), *Laplacian matrices of graphs: a survey*


### Adjacency Spectra of Complete Multipartite Graphs and Smith's Theorem

`PaperLib.Combinatorics.SpectralGraph.MultipartiteSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/MultipartiteSpectrum.lean) · 42 public theorems · 2 definitions · 1,354 lines

This module develops the classical adjacency spectral theory of complete multipartite graphs (Esser–Harary 1980), general degree bounds on the adjacency spectral radius, zero-insertion for disjoint unions with isolated vertices, exact sorted spectra of complete equipartite graphs, and Smith's theorem characterizing finite simple graphs with exactly one positive adjacency eigenvalue (Cvetković–Doob–Sachs).

**Main declarations**

- **Esser–Harary characteristic polynomial** (`\label{thm:specgraph-esser-harary-charpoly}`): `SimpleGraph.charpoly_completeMultipartiteQuotientMatrix_adjWeight`, `SimpleGraph.charpoly_adjMatrix_completeMultipartiteGraphFin`, `SimpleGraph.charpoly_adjMatrix_completeMultipartiteGraphFin_two`, `SimpleGraph.charpoly_adjMatrix_completeMultipartiteGraphFin_three`.
- **Degree bounds & Esser–Harary largest-eigenvalue bounds** (`\label{prop:specgraph-degree-bounds-radius}`): `SimpleGraph.avgDegree_le_adjSpectralRadius`, `SimpleGraph.minDegree_le_adjSpectralRadius`, `SimpleGraph.adjSpectralRadius_le_maxDegree`, `SimpleGraph.sub_last_le_adjEigenvalues_zero_completeMultipartiteGraphFin`, `SimpleGraph.adjEigenvalues_zero_completeMultipartiteGraphFin_le_sub_first`.
- **Esser–Harary interlacing & sign counts** (`\label{thm:specgraph-esser-harary-interlace}`): `SimpleGraph.symmCompleteMultipartiteQuotientMatrix_adjWeight_eq_diagonal_add_vecMulVec`, `SimpleGraph.quotientEigenvalues_completeMultipartite_interlace`, `SimpleGraph.quotientEigenvalues_completeMultipartite_zero_pos`, `SimpleGraph.adjEigenvalues_completeMultipartiteGraphFin_zero`, `SimpleGraph.adjEigenvalues_completeMultipartiteGraphFin_middle`, `SimpleGraph.adjEigenvalues_completeMultipartiteGraphFin_tail`, `SimpleGraph.adjEigenvalues_completeMultipartiteGraphFin_interlace`, `SimpleGraph.card_pos_adjEigenvalues_completeMultipartiteGraphFin`, `SimpleGraph.card_zero_adjEigenvalues_completeMultipartiteGraphFin`, `SimpleGraph.card_neg_adjEigenvalues_completeMultipartiteGraphFin`.
- **Isolated-vertex zero insertion & equipartite spectra** (`\label{prop:specgraph-bot-sum-equipartite}`): `SimpleGraph.adjEigenvalues_bot_sum`, `SimpleGraph.adjEigenvalues_bot_sum_of_lt`, `SimpleGraph.adjEigenvalues_bot_sum_of_mem`, `SimpleGraph.adjEigenvalues_bot_sum_of_le`, `SimpleGraph.card_pos_adjEigenvalues_bot_sum`, `SimpleGraph.card_zero_adjEigenvalues_bot_sum`, `SimpleGraph.card_neg_adjEigenvalues_bot_sum`, `SimpleGraph.charpoly_adjMatrix_completeEquipartiteGraph`, `SimpleGraph.adjEigenvalues_completeEquipartiteGraph`, `SimpleGraph.adjEigenvalues_completeEquipartiteGraph_two`, `SimpleGraph.adjEigenvalues_completeEquipartiteGraph_three`, `SimpleGraph.adjEigenvalues_completeMultipartiteGraphFin_two_const`, `SimpleGraph.adjEigenvalues_completeMultipartiteGraphFin_three_const`.
- **Smith's theorem** (`\label{thm:specgraph-smith}`): `SimpleGraph.isCompleteMultipartite_iff_forall`, `SimpleGraph.Iso.isCompleteMultipartite_iff`, `SimpleGraph.isCompleteMultipartite_iff_exists_iso_completeMultipartiteGraphFin`, `SimpleGraph.support_nonempty_and_isCompleteMultipartite_induce_support_iff`, `SimpleGraph.card_pos_adjEigenvalues_eq_one_iff`, `SimpleGraph.card_pos_adjEigenvalues_eq_one_iff_exists_iso_bot_sum_completeMultipartite`.
- **Concrete `[Nontrivial]` witnesses** (`\label{prop:specgraph-multipartite-witnesses}`): `SimpleGraph.isCompleteMultipartite_completeMultipartiteGraphFin_one_two`, `SimpleGraph.card_pos_adjEigenvalues_completeMultipartiteGraphFin_one_two`, `SimpleGraph.not_isCompleteMultipartite_pathGraph_four`, `SimpleGraph.card_pos_adjEigenvalues_pathGraph_four`.

**Literature-linked results**

- *theorem, close match* — Esser–Harary and Smith spectral characterizations of complete multipartite graphs, positive eigenvalue uniqueness, and regular multipartite eigenvalues. (42 declarations; Esser & Harary 1980; Cvetkovic & Simic 2009)

**Sources**: [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Esser & Harary 1980](https://doi.org/10.1016/s0195-6698(80)80004-7), *On the Spectrum of a Complete Multipartite Graph*; [Cvetkovic & Simic 2009](https://doi.org/10.2298/pim0999019c), *Towards a spectral theory of graphs based on the signless Laplacian, I*


### Signed Simple Graphs: Structure, Signs, Subgraphs, Degrees, and Isomorphisms

`PaperLib.Combinatorics.SpectralGraph.NetLaplacian.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NetLaplacian/Basic.lean) · 103 public theorems · 23 definitions · 689 lines

Foundational theory for signed simple graphs on a vertex type `V`:

1. **Core structure, signs, and subgraphs**: `SignedSimpleGraph V` packages edge-disjoint simple graphs `pos` and `neg` on `V`, with `SignedSimpleGraph.toSimpleGraph`, `SignedSimpleGraph.edgeSign`, `SignedSimpleGraph.adjSign`, `SignedSimpleGraph.ofSign`, `SignedSimpleGraph.allPos`, `SignedSimpleGraph.allNeg`, `Neg (SignedSimpleGraph V)`, `PartialOrder (SignedSimpleGraph V)`, `SignedSimpleGraph.restrictGraph`, `SignedSimpleGraph.deleteEdges`, and `SignedSimpleGraph.induce`.
2. **Degrees and edge-set sign counts**: `SignedSimpleGraph.posDegree`, `SignedSimpleGraph.negDegree`, `SignedSimpleGraph.netDegree`, `SignedSimpleGraph.posEdgeCount`, `SignedSimpleGraph.negEdgeCount`, and `SignedSimpleGraph.edgeSetSign`.
3. **Signed graph isomorphisms (`SignedSimpleGraph.Iso`)**: Sign-preserving bijections `Γ₁ ≃ₛ Γ₂` inducing `SimpleGraph.Iso` and preserving signs and degrees.

**Main declarations**

- `SignedSimpleGraph`, `SignedSimpleGraph.toSimpleGraph`, `SignedSimpleGraph.edgeSign`, `SignedSimpleGraph.adjSign`, `SignedSimpleGraph.ofSign`, `SignedSimpleGraph.allPos`, `SignedSimpleGraph.allNeg`, `SignedSimpleGraph.restrictGraph`, `SignedSimpleGraph.deleteEdges`, `SignedSimpleGraph.induce`
- `SignedSimpleGraph.posDegree`, `SignedSimpleGraph.negDegree`, `SignedSimpleGraph.netDegree`, `SignedSimpleGraph.posEdgeCount`, `SignedSimpleGraph.negEdgeCount`, `SignedSimpleGraph.edgeSetSign`
- `SignedSimpleGraph.Iso`, `SignedSimpleGraph.Iso.toSimpleGraphIso`, `SignedSimpleGraph.Iso.neg`, `SignedSimpleGraph.Iso.edgeSign_map`, `SignedSimpleGraph.Iso.netDegree_map`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Signed simple graphs, signed edge incidence, and balancedness fundamentals. (103 declarations; Hou, Li & Pan 2003; Hou 2004; Belardo & Simić 2015; Belardo 2014)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Hou, Li & Pan 2003](https://doi.org/10.1080/0308108031000053611), *On the Laplacian Eigenvalues of Signed Graphs*; [Hou 2004](https://doi.org/10.1007/s10114-004-0437-9), *Bounds for the Least Laplacian Eigenvalue of a Signed Graph*; [Belardo & Simić 2015](https://doi.org/10.1016/j.laa.2015.02.007), *On the Laplacian coefficients of signed graphs*; [Belardo 2014](https://doi.org/10.1016/j.laa.2014.01.001), *Balancedness and the least eigenvalue of Laplacian of signed graphs*


### Signed Simple Graph Coalescence, Decomposition, and Complete Half-Negative Joins

`PaperLib.Combinatorics.SpectralGraph.NetLaplacian.Coalescence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NetLaplacian/Coalescence.lean) · 52 public theorems · 15 definitions · 865 lines

Pointed vertex coalescence, separating-vertex decompositions, complete half-negative joins `K_m ▽⁻ K_m`, and concrete `[Nontrivial]` witnesses for `SignedSimpleGraph`:

1. **Vertex coalescence**: `SignedSimpleGraph.CoalesceVertex`, `SignedSimpleGraph.coalesceInl`, `SignedSimpleGraph.coalesceInr`, `SignedSimpleGraph.coalesce`, connectedness and tree preservation, and net-degree additivity.
2. **Coalescence decompositions and joins**: `SignedSimpleGraph.IsCoalescenceDecomp`, `SignedSimpleGraph.isoCoalesceOfDecomp`, and `SignedSimpleGraph.completeHalfNegJoin`.
3. **Concrete `[Nontrivial]` witnesses**: `Fin 2`, `completeHalfNegJoin 2`, and `P₃`.

**Main declarations**

- `SignedSimpleGraph.CoalesceVertex`, `SignedSimpleGraph.coalesceInl`, `SignedSimpleGraph.coalesceInr`, `SignedSimpleGraph.coalesce`, `SignedSimpleGraph.toSimpleGraph_coalesce_connected`, `SignedSimpleGraph.toSimpleGraph_coalesce_isTree`, `SignedSimpleGraph.coalesce_netDegree_none`
- `SignedSimpleGraph.IsCoalescenceDecomp`, `SignedSimpleGraph.isoCoalesceOfDecomp`, `SignedSimpleGraph.completeHalfNegJoin`, `SignedSimpleGraph.toSimpleGraph_completeHalfNegJoin`, `SignedSimpleGraph.netDegree_completeHalfNegJoin_inl`, `SignedSimpleGraph.netDegree_completeHalfNegJoin_inr`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Vertex coalescence of signed graphs and net-Laplacian gluing operations. (52 declarations; Stanić 2020; Hou 2004; Belardo & Simić 2015)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Stanić 2020](https://doi.org/10.7151/dmgt.2314), *Some properties of the eigenvalues of the net Laplacian matrix of a signed graph*; [Hou 2004](https://doi.org/10.1007/s10114-004-0437-9), *Bounds for the Least Laplacian Eigenvalue of a Signed Graph*; [Belardo & Simić 2015](https://doi.org/10.1016/j.laa.2015.02.007), *On the Laplacian coefficients of signed graphs*


### The Signed Net Laplacian Matrix, Spectrum, Nullity, and Decompositions

`PaperLib.Combinatorics.SpectralGraph.NetLaplacian.Nullity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NetLaplacian/Nullity.lean) · 78 public theorems · 12 definitions · 1,195 lines

Develops the signed adjacency matrix `SignedSimpleGraph.netAdjMatrix`, diagonal net-degree matrix `SignedSimpleGraph.netDegMatrix`, and net Laplacian matrix `SignedSimpleGraph.netLapMatrix` of a finite signed graph `Γ : SignedSimpleGraph V`, together with its real spectrum, rank, nullity, spanning-forest characteristic polynomial, decomposition formulas, and concrete non-vacuity witnesses:

1. **Matrices**: `L^±(Γ) = L(G⁺) - L(G⁻) = L(G, σ)`, symmetry, Hermitian property, zero row/column sums, singularity, sign reversal, `[DecidableEq V]` independence, and `Iso` conjugation.
2. **Spectrum, rank, nullity, and characteristic polynomial**: `SignedSimpleGraph.netLapEigenvalues`, `SignedSimpleGraph.netLapRank`, `SignedSimpleGraph.netLapNullity`, rank-nullity, eigenvalue-zero and charpoly-root-multiplicity characterizations, `1 ≤ Γ.netLapNullity`, all-minors forest expansion, and the nullity-`1` signed spanning-tree criterion.
3. **Decompositions**: partition additivity, connected-component additivity, edgeless criterion, and vertex-coalescence additivity (`IsCoalescenceDecomp.netLapNullity_eq`).
4. **Concrete `[Nontrivial]` witnesses**: `Fin 2` signed complete graphs `allPos ⊤` / `allNeg ⊤`, negative complete joins `completeHalfNegJoin m` (`1 ≤ m`), and `Fin 3` coalesced signed paths.

**Main declarations**

- Matrices: `SignedSimpleGraph.netAdjMatrix`, `SignedSimpleGraph.netDegMatrix`, `SignedSimpleGraph.netLapMatrix` (`_def`, `_apply*`, `net*_eq_sub*`, `netLapMatrix_eq_weightedLapMatrix`, `isSymm_*`, `isHermitian_netLapMatrix`, `sum_col_netLapMatrix_eq_zero`, `sum_row_netLapMatrix_eq_zero`, `netLapMatrix_mulVec_one_eq_zero`, `det_netLapMatrix_eq_zero`, `*_neg`, `netLapMatrix_congr_decEq`, `Iso.reindex_net*Matrix`, `Iso.charpoly_netLapMatrix_eq`).
- Spectrum, rank, nullity & charpoly: `SignedSimpleGraph.netLapEigenvalues` (`_eq`, `_antitone`, `_neg`, `Iso.netLapEigenvalues_eq`), `SignedSimpleGraph.netLapRank` (`_def`, `_eq_rank`, `_add_netLapNullity`, `_eq_card_non_zero_eigenvalues₀`, `_le_card_sub_one`, `_neg`, `Iso.netLapRank_eq`), `SignedSimpleGraph.netLapNullity` (`_def`, `_eq_finrank_ker`, `_eq_card_eigenvalues₀_eq_zero`, `_eq_rootMultiplicity_charpoly`, `one_le_netLapNullity`, `_neg`, `Iso.netLapNullity_eq`), `SignedSimpleGraph.charpoly_netLapMatrix_eq`, `SignedSimpleGraph.coeff_*_charpoly_netLapMatrix`, `SignedSimpleGraph.netLapNullity_eq_one_iff_*`.
- Decompositions: `SignedSimpleGraph.netLapNullity_eq_sum_of_partition`, `SignedSimpleGraph.netLapNullity_eq_sum_connectedComponent`, `SignedSimpleGraph.netLapRank_eq_sum_connectedComponent`, `SignedSimpleGraph.netLapNullity_eq_card_iff_toSimpleGraph_eq_bot`, `SignedSimpleGraph.netLapRank_eq_zero_iff_toSimpleGraph_eq_bot`, `SignedSimpleGraph.netLapNullity_le_card_sub_one_of_connected`, `SignedSimpleGraph.netLapNullity_coalesce`, `SignedSimpleGraph.netLapRank_coalesce`, `SignedSimpleGraph.IsCoalescenceDecomp.netLapNullity_eq`.
- Witnesses: `SignedSimpleGraph.netLapMatrix_allPos_top_fin_two`, `SignedSimpleGraph.netLapMatrix_allNeg_top_fin_two`, `SignedSimpleGraph.netLapNullity_allPos_top_fin_two`, `SignedSimpleGraph.netLapNullity_allNeg_top_fin_two`, `SignedSimpleGraph.netLapEigenvalues_allPos_top_fin_two`, `SignedSimpleGraph.netLapEigenvalues_allNeg_top_fin_two`, `SignedSimpleGraph.netLapMatrix_completeHalfNegJoin_eq`, `SignedSimpleGraph.netLapRank_completeHalfNegJoin`, `SignedSimpleGraph.netLapNullity_completeHalfNegJoin*`, `SignedSimpleGraph.netLapNullity_coalesce_fin_two_eq_one`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Net adjacency, net degree, and net Laplacian matrices, eigenvalues, and rank/nullity. (78 declarations; Stanić 2020; Hou 2004; Belardo & Simić 2015)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Stanić 2020](https://doi.org/10.7151/dmgt.2314), *Some properties of the eigenvalues of the net Laplacian matrix of a signed graph*; [Hou 2004](https://doi.org/10.1007/s10114-004-0437-9), *Bounds for the Least Laplacian Eigenvalue of a Signed Graph*; [Belardo & Simić 2015](https://doi.org/10.1016/j.laa.2015.02.007), *On the Laplacian coefficients of signed graphs*


### Directed Network Sheaves, Coboundaries, and Sheaf Laplacians

`PaperLib.Combinatorics.SpectralGraph.NetworkSheaf.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NetworkSheaf/Basic.lean) · 69 public theorems · 19 definitions · 935 lines

Hilbert-space foundations for directed network sheaves over finite graphs `(V, E)` with real Hilbert stalk families `F_V : V → Type*` and `F_E : E → Type*` (with no finite-dimensionality assumption on the stalks):

- `L²` cochain spaces `ZeroCochain F_V := PiLp 2 F_V` and `OneCochain F_E := PiLp 2 F_E`, together with coordinate projections (`evalVertex`, `evalEdge`) and coordinate inclusions (`singleVertex`, `singleEdge`) and their adjoint identities.
- `DirectedNetworkSheaf F_V F_E` and `ResponseSheafHom F`, including the reciprocal response homomorphism `ResponseSheafHom.reciprocal` and the causal response homomorphism `ResponseSheafHom.causal`.
- The bounded response operator `DirectedNetworkSheaf.responseOp`, coboundary `DirectedNetworkSheaf.coboundary`, global sections submodule `DirectedNetworkSheaf.globalSections`, and explicit adjoint formula `adjoint_responseOp_apply`.
- Edge-wise block-diagonal operators `blockDiagEdgeOp` (preserving self-adjointness, positivity, and strict positivity), `M`-weighted inner products `weightedInner` / quadratic forms `weightedNormSq`, and the sheaf and directed Laplacians (`sheafLaplacian`, `directedLaplacian`).
- Hodge-type kernel identification `ker_sheafLaplacian_eq_ker_coboundary` and `ker_sheafLaplacian_eq_globalSections` for strictly positive edge-weight operators `M`.

**Main definitions**

- `PaperLib.NetworkSheaf.ZeroCochain`, `PaperLib.NetworkSheaf.OneCochain`, `PaperLib.NetworkSheaf.evalVertex`, `PaperLib.NetworkSheaf.evalEdge`, `PaperLib.NetworkSheaf.singleVertex`, `PaperLib.NetworkSheaf.singleEdge`.
- `PaperLib.NetworkSheaf.DirectedNetworkSheaf`, `PaperLib.NetworkSheaf.ResponseSheafHom`, `PaperLib.NetworkSheaf.ResponseSheafHom.reciprocal`, `PaperLib.NetworkSheaf.ResponseSheafHom.causal`.
- `PaperLib.NetworkSheaf.DirectedNetworkSheaf.responseOp`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.coboundary`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.globalSections`.
- `PaperLib.NetworkSheaf.blockDiagEdgeOp`, `PaperLib.NetworkSheaf.weightedInner`, `PaperLib.NetworkSheaf.weightedNormSq`.
- `PaperLib.NetworkSheaf.DirectedNetworkSheaf.sheafLaplacian`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.directedLaplacian`.

**Main results**

- `PaperLib.NetworkSheaf.adjoint_singleVertex`, `PaperLib.NetworkSheaf.adjoint_evalVertex`, `PaperLib.NetworkSheaf.adjoint_singleEdge`, `PaperLib.NetworkSheaf.adjoint_evalEdge`.
- `PaperLib.NetworkSheaf.DirectedNetworkSheaf.isClosed_globalSections`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.adjoint_responseOp_apply`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.adjoint_responseOp_apply_const`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.adjoint_coboundary_apply`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.adjoint_responseOp_causal_apply`.
- `PaperLib.NetworkSheaf.adjoint_blockDiagEdgeOp`, `PaperLib.NetworkSheaf.isSelfAdjoint_blockDiagEdgeOp_iff`, `PaperLib.NetworkSheaf.isPositive_blockDiagEdgeOp_iff`, `PaperLib.NetworkSheaf.isStrictlyPositive_blockDiagEdgeOp_iff`.
- `PaperLib.NetworkSheaf.weightedInner_symm`, `PaperLib.NetworkSheaf.weightedNormSq_nonneg`, `PaperLib.NetworkSheaf.weightedNormSq_eq_zero_iff`.
- `PaperLib.NetworkSheaf.DirectedNetworkSheaf.directedLaplacian_reciprocal`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.isSelfAdjoint_sheafLaplacian`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.inner_sheafLaplacian_self`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.isPositive_sheafLaplacian`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.sheafLaplacian_eq_zero_iff`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.ker_sheafLaplacian_eq_ker_coboundary`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.ker_sheafLaplacian_eq_globalSections`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.sheafLaplacian_blockDiagEdgeOp_apply`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.directedLaplacian_blockDiagEdgeOp_apply`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.directedLaplacian_causal_blockDiagEdgeOp_apply`.

**Sources**: [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*; [Kashiwara & Schapira 1990](https://doi.org/10.1007/978-3-662-02661-8), *Sheaves on Manifolds*; [Hansen & Ghrist 2019](https://doi.org/10.1007/s41468-019-00038-7), *Toward a spectral theory of cellular sheaves*; [Hansen & Ghrist 2021](https://doi.org/10.1137/20m1341088), *Opinion Dynamics on Discourse Sheaves*


### Network Subcomplexes, Relative Cohomology, and Weighted Hodge Extensions

`PaperLib.Combinatorics.SpectralGraph.NetworkSheaf.RelativeHodge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NetworkSheaf/RelativeHodge.lean) · 96 public theorems · 30 definitions · 1,457 lines

General weighted Hodge theory for bounded operators between complete real Hilbert spaces and its specialization to directed network sheaves equipped with a boundary subcomplex `B`:

- Part 1 (complete real Hilbert spaces `E₀, E₁`): `metricLaplacian`, coercivity criteria, closed range, `weightedDiffusiveOp`, `weightedHarmonicProj`, `M`-orthogonal Hodge decomposition and quotient isomorphism, `weightedHarmonic_tfae`, weighted Penrose identities, and coincidence with `ContinuousLinearMap.moorePenrose` when `M = 1`.
- Part 2 (directed network sheaves with boundary subcomplexes `B`): `NetworkSubcomplex`, `piLpSplitEquiv`, `cochain0SplitEquiv`, `cochain1SplitEquiv`, block-triangular `splitCoboundary` (`δ^{BU} = 0`), `relH0`, `relH1`, `blockMetric`, `splitLaplacian`, `relLaplacian` (`L^{UU}`), `diffusiveOp`, `harmonicProj`, `IsHarmonicExtension`, `harmonicExtension_existsUnique`, `harmonicExtension_tfae`, `extensionResidual_eq_harmonicProj`, and `relHarmonicQuotientEquiv`.

**Main definitions**

- `PaperLib.NetworkSheaf.metricLaplacian`, `PaperLib.NetworkSheaf.weightedDiffusiveOp`, `PaperLib.NetworkSheaf.weightedHarmonicProj`, `PaperLib.NetworkSheaf.weightedHarmonicQuotientEquiv`.
- `PaperLib.NetworkSheaf.NetworkSubcomplex`, `PaperLib.NetworkSheaf.FreeZeroCochain`, `PaperLib.NetworkSheaf.BoundaryZeroCochain`, `PaperLib.NetworkSheaf.FreeOneCochain`, `PaperLib.NetworkSheaf.BoundaryOneCochain`, `PaperLib.NetworkSheaf.piLpSplitEquiv`, `PaperLib.NetworkSheaf.cochain0SplitEquiv`, `PaperLib.NetworkSheaf.cochain1SplitEquiv`.
- `PaperLib.NetworkSheaf.DirectedNetworkSheaf.splitCoboundary`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.relCoboundary`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.boundaryToFreeCoboundary`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.boundaryCoboundary`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.relH0`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.relH1`, `PaperLib.NetworkSheaf.blockMetric`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.splitLaplacian`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.relLaplacian`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.diffusiveOp`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.harmonicProj`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.IsHarmonicExtension`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.relHarmonicQuotientEquiv`.

**Main results**

- `PaperLib.NetworkSheaf.isStrictlyPositive_metricLaplacian_iff_isUnit`, `PaperLib.NetworkSheaf.isStrictlyPositive_metricLaplacian_of_forall_norm_le`, `PaperLib.NetworkSheaf.isStrictlyPositive_metricLaplacian_iff_forall_norm_le`, `PaperLib.NetworkSheaf.isClosed_range_of_isStrictlyPositive_metricLaplacian`, `PaperLib.NetworkSheaf.isStrictlyPositive_metricLaplacian_of_finiteDimensional`, `PaperLib.NetworkSheaf.isStrictlyPositive_metricLaplacian_iff_ker_eq_bot`.
- `PaperLib.NetworkSheaf.weightedDiffusiveOp_comp_self`, `PaperLib.NetworkSheaf.weightedHarmonicProj_comp_self`, `PaperLib.NetworkSheaf.weightedHarmonicProj_comp_idem`, `PaperLib.NetworkSheaf.adjoint_comp_metric_comp_weightedHarmonicProj`, `PaperLib.NetworkSheaf.inner_map_metric_weightedHarmonicProj`, `PaperLib.NetworkSheaf.weightedHarmonicProj_eq_zero_iff`, `PaperLib.NetworkSheaf.metric_comp_weightedHarmonicProj_eq`, `PaperLib.NetworkSheaf.isCompl_range_self_range_weightedHarmonicProj`, `PaperLib.NetworkSheaf.weightedHarmonic_tfae`, `PaperLib.NetworkSheaf.eq_neg_weightedDiffusiveOp_of_forall_inner_le`, `PaperLib.NetworkSheaf.weightedDiffusiveOp_isLeastSquares`, `PaperLib.NetworkSheaf.eq_weightedDiffusiveOp_of_forall_inner_sub_le`, `PaperLib.NetworkSheaf.weightedDiffusiveOp_weightedPenrose`, `PaperLib.NetworkSheaf.weightedDiffusiveOp_unique_of_weightedPenrose`, `PaperLib.NetworkSheaf.weightedDiffusiveOp_one_eq_moorePenrose`.
- `PaperLib.NetworkSheaf.DirectedNetworkSheaf.boundaryOfFreeCoboundary_eq_zero`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.splitCoboundary_eq_blockOp`, `PaperLib.NetworkSheaf.isSelfAdjoint_blockMetric_iff`, `PaperLib.NetworkSheaf.isStrictlyPositive_blockMetric_iff`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.splitLaplacian_blockMetric`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.isStrictlyPositive_relLaplacian_iff_isUnit`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.isStrictlyPositive_relLaplacian_iff_forall_norm_le`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.isStrictlyPositive_relLaplacian_iff_relH0_eq_bot`.
- `PaperLib.NetworkSheaf.DirectedNetworkSheaf.harmonicExtension_existsUnique`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.weightedNormSq_add_eq_of_isHarmonicExtension`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.harmonicExtension_tfae`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.extensionResidual_eq_harmonicProj`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.extensionResidual_eq_zero_iff_relH1_mk_eq_zero`, `PaperLib.NetworkSheaf.DirectedNetworkSheaf.isCompl_range_relCoboundary_range_harmonicProj`.

**Sources**: [Kashiwara & Schapira 1990](https://doi.org/10.1007/978-3-662-02661-8), *Sheaves on Manifolds*; [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*; [Lim 2020](https://doi.org/10.1137/18m1223101), *Hodge Laplacians on Graphs*; [Hansen & Ghrist 2019](https://doi.org/10.1007/s41468-019-00038-7), *Toward a spectral theory of cellular sheaves*


### Vieta–Fibonacci, Vieta–Lucas, and Parameterized Serre–Chebyshev Polynomials

`PaperLib.Combinatorics.SpectralGraph.NonBacktracking.ChebyshevPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NonBacktracking/ChebyshevPoly.lean) · 112 public theorems · 7 definitions · 1,482 lines

This module develops the Vieta–Fibonacci polynomials $X_r \in R[X]$, the Vieta–Lucas polynomials $Y_r \in R[X]$ (normalized with $Y_0 = 1$), and the parameterized Serre–Chebyshev polynomials $X_{r,q} \in K[X]$ ($q \in \mathbb{N}^\infty$, with $q^{-1} = 0$ at $q = 0, \infty$) governing non-backtracking walk operators and spherical functions on regular graphs and trees:

1. Recurrences, specializations $X_{r,1} = Y_r$ and $X_{r,\infty} = X_r$, scalar-extension invariance, monicity, degree $r$, the basis `PaperLib.Polynomial.serreChebyshevBasis` and expansion `PaperLib.Polynomial.eq_sum_serreChebyshev`, parity, and values at $0$.
2. Inversion $X_r = \sum_{k=0}^{\lfloor r/2 \rfloor} q^{-k} X_{r-2k,q}$, Joukowsky Laurent identities, formal derivative $Y'_{r+1} = (r + 1) X_r$, `Polynomial.Chebyshev.T`/`U` bridges, trigonometric evaluations, and $\|X_{r,q}(t + t^{-1})\| \le (r + 1) \|t\|^r$ ($q \neq 0$, $\|t\| \ge 1$).
3. Rational generating function $(1 - q^{-1} t^2) / (1 - (z + z^{-1}) t + t^2)$, compact uniform convergence, and real specializations on $[-R - R^{-1}, R + R^{-1}]$ and $[-2, 2]$.
4. Ballot binomial differences `PaperLib.Polynomial.ballotChooseDiff` and monomial expansions of $X^n$.

**Main declarations**

- `PaperLib.Polynomial.vietaFibonacci`, `PaperLib.Polynomial.vietaLucas`, `PaperLib.Polynomial.serreParamInv`, `PaperLib.Polynomial.serreChebyshev`, `PaperLib.Polynomial.serreChebyshev_add_three`, `PaperLib.Polynomial.serreChebyshevBasis`, `PaperLib.Polynomial.eq_sum_serreChebyshev`.
- `PaperLib.Polynomial.vietaFibonacci_eq_sum_serreChebyshev`, `PaperLib.Polynomial.eval_vietaFibonacci_add_inv_sum`, `PaperLib.Polynomial.mul_eval_vietaFibonacci_add_inv`, `PaperLib.Polynomial.eval_vietaFibonacci_add_inv`, `PaperLib.Polynomial.eval_vietaLucas_add_inv`, `PaperLib.Polynomial.eval_vietaLucas_zero_one_add_inv_ne`, `PaperLib.Polynomial.derivative_vietaLucas`, `PaperLib.Polynomial.eval_vietaFibonacci_eq_eval_chebyshevU`, `PaperLib.Polynomial.eval_vietaLucas_eq_two_mul_eval_chebyshevT`, `PaperLib.Polynomial.eval_vietaLucas_two_mul_cos`, `PaperLib.Polynomial.eval_vietaFibonacci_two_mul_cos_mul_sin`, `PaperLib.Polynomial.norm_eval_serreChebyshev_add_inv_le`.
- `PaperLib.Polynomial.one_sub_add_inv_mul_add_sq`, `PaperLib.Polynomial.one_sub_add_inv_mul_add_sq_ne_zero`, `PaperLib.Polynomial.hasSum_eval_serreChebyshev_add_inv_mul_pow`, `PaperLib.Polynomial.summable_norm_eval_serreChebyshev_add_inv_mul_pow`, `PaperLib.Polynomial.tendstoUniformlyOn_eval_serreChebyshev_add_inv_mul_pow`, `PaperLib.Polynomial.hasSum_eval_serreChebyshev_real_mul_pow_of_abs_le_add_inv`, `PaperLib.Polynomial.hasSum_eval_serreChebyshev_real_mul_pow_of_abs_le_two`.
- `PaperLib.Polynomial.ballotChooseDiff`, `PaperLib.Polynomial.ballotChooseDiff_nonneg`, `PaperLib.Polynomial.X_pow_eq_sum_vietaLucas`, `PaperLib.Polynomial.X_pow_eq_sum_vietaFibonacci`, `PaperLib.Polynomial.X_pow_eq_sum_serreChebyshev`.

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Alon, Benjamini, Lubetzky & Sodin 2007](https://doi.org/10.1142/s0219199707002551), *Non-Backtracking Random Walks Mix Faster*; [Serre 1997](https://doi.org/10.1090/s0894-0347-97-00220-8), *Répartition asymptotique des valeurs propres de l’opérateur de Hecke T_p*; [Lubotzky, Phillips & Sarnak 1988](https://doi.org/10.1007/bf02126799), *Ramanujan graphs*


### Spectral Gap of Connected Non-Bipartite Regular Multigraphs

`PaperLib.Combinatorics.SpectralGraph.NonbipartiteSpectralGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NonbipartiteSpectralGap.lean) · 8 public theorems · 2 definitions · 927 lines

This module proves the Alon–Sudakov / Reingold spectral-gap lower bound for connected non-bipartite regular multigraphs represented by rotation maps (`Cslib.RotationMap`), under standard Lean axioms:

**Main definitions**

- `PaperLib.RotationMap.IsBipartite`: bipartiteness of a rotation-map multigraph via a `Bool` 2-coloring flipping across every dart (so any multigraph with a self-loop or odd cycle is non-bipartite).

**Main results**

- `PaperLib.RotationMap.isBipartite_iff`: characterization of `IsBipartite`.
- `PaperLib.RotationMap.not_isBipartite_of_loop`: any rotation map with a self-loop is non-bipartite.
- `PaperLib.RotationMap.secondEigenvalue_le_one_sub_of_preconnected`: every connected `D`-regular multigraph on `|V| ≥ 2` vertices with `|D| ≥ 1` satisfies `G.secondEigenvalue ≤ 1 - 1 / (|D| * |V| ^ 2)`.
- `PaperLib.RotationMap.spectralExpansion_le_one_sub_of_not_isBipartite`: **Alon–Sudakov Non-Bipartite Spectral Gap Theorem**, `G.spectralExpansion ≤ 1 - 1 / (|D| * |V| ^ 2)` for every connected non-bipartite `D`-regular multigraph `G`.
- `PaperLib.RotationMap.le_one_sub_spectralExpansion_of_not_isBipartite`: equivalent spectral-gap form `1 / (|D| * |V| ^ 2) ≤ 1 - G.spectralExpansion`.

**Sources**: [Alon & Sudakov 2000](https://doi.org/10.1017/s0963548399004071), *Bipartite Subgraphs and the Smallest Eigenvalue*; [Reingold 2008](https://doi.org/10.1145/1391289.1391291), *Undirected connectivity in log-space*


### Nonnegative Matrix Spectral Bounds and Spectral Extremal Foundations

`PaperLib.Combinatorics.SpectralGraph.NonnegMatrixBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NonnegMatrixBounds.lean) · 43 public theorems · 3 definitions · 790 lines

Flags: 1 formalization caveat

Develops Collatz–Wielandt and row-sum/column-sum spectral-radius bounds for entrywise nonnegative real matrices, applies them to squared adjacency matrices and max-normalized Perron eigenvectors of finite simple graphs, proves component-restriction invariance and disconnected edge-addition strict monotonicity, and sets up the spectral extremal graph-theory API (`SimpleGraph.spexRadius`, `SimpleGraph.IsSpexExtremal`, `SimpleGraph.IsMinorSpexExtremal`) together with concrete nontrivial positive, negative, and hypothesis-sharpness witnesses under standard Lean axioms.

**Main definitions**

- `SimpleGraph.spexRadius`: the spectral extremal radius `ex_sp(n, H)` of a forbidden graph `H` at order `n`.
- `SimpleGraph.IsSpexExtremal`: spectral `H`-extremality among `H`-free graphs on a finite vertex type `V`.
- `SimpleGraph.IsMinorSpexExtremal`: spectral `H`-minor-extremality among `H`-minor-free graphs on a finite vertex type `V`.

**Main results**

- `Matrix.le_realSpectralRadius_of_le_mulVec`, `Matrix.realSpectralRadius_le_of_rowSum_le`, `Matrix.realSpectralRadius_le_of_colSum_le`: Collatz–Wielandt lower bound and row-sum/column-sum upper bounds for entrywise nonnegative real matrices.
- `SimpleGraph.adjSpectralRadius_sq_le_of_sum_degree_neighborFinset_le`, `SimpleGraph.adjSpectralRadius_sq_le_of_sum_degree_neighborFinset_le_nat`: second-order neighbor-degree sum bounds on `G.adjSpectralRadius ^ 2`.
- `SimpleGraph.exists_maxUnit_nonneg_eigenvector_adjSpectralRadius`, `SimpleGraph.adjSpectralRadius_mul_apply_eq_sum_neighborFinset`, `SimpleGraph.adjSpectralRadius_mul_apply_le_degree`, `SimpleGraph.apply_le_degree_div_adjSpectralRadius`: max-normalized Perron eigenvectors and coordinatewise degree bounds.
- `SimpleGraph.adjSpectralRadius_induce_eq_of_component_of_ne_zero`, `SimpleGraph.adjSpectralRadius_induce_eq_of_component`, `SimpleGraph.adjSpectralRadius_lt_add_edge_of_not_connected`, `SimpleGraph.adjSpectralRadius_lt_sup_edge_of_not_mem_component`: component spectral-radius invariance and strict spectral increase under disconnected edge addition.
- `SimpleGraph.adjSpectralRadius_le_spexRadius`, `SimpleGraph.exists_adjSpectralRadius_eq_spexRadius`, `SimpleGraph.isSpexExtremal_iff_adjSpectralRadius_eq_spexRadius`, `SimpleGraph.exists_isSpexExtremal`, `SimpleGraph.IsSpexExtremal.isMinorSpexExtremal`, `SimpleGraph.exists_isMinorSpexExtremal`: basic spectral extremal existence, characterization, and isomorphism-invariance API.
- `Matrix.exists_le_mulVec_realSpectralRadius_lt_of_eq_zero`, `Matrix.exists_le_mulVec_realSpectralRadius_lt_of_neg_entry`, `Matrix.exists_rowSum_le_realSpectralRadius_gt_of_neg_entry`, `SimpleGraph.isSpexExtremal_pathGraph_three_top_fin_three`, `SimpleGraph.spexRadius_three_top_fin_three`, `SimpleGraph.isMinorSpexExtremal_pathGraph_three_top_fin_three`, `SimpleGraph.not_isSpexExtremal_bot_fin_three`, `SimpleGraph.isSpexExtremal_completeBipartiteGraph_fin_two_two_and_not_isMinorSpexExtremal`: concrete nontrivial extremal evaluations and hypothesis-sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Collatz–Wielandt and row-sum bounds for nonnegative matrices, squared-adjacency degree bounds, and component-restriction strict monotonicity. (43 declarations; Tait & Tobin 2017; Hong, Shu & Fang 2001; Yuan 1988; Shu & Wu 2003)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Tait & Tobin 2017](https://doi.org/10.1016/j.jctb.2017.04.006), *Three conjectures in extremal spectral graph theory*; [Hong, Shu & Fang 2001](https://doi.org/10.1006/jctb.2000.1997), *A Sharp Upper Bound of the Spectral Radius of Graphs*; [Yuan 1988](https://doi.org/10.1016/0024-3795(88)90183-8), *A bound on the spectral radius of graphs*; [Shu & Wu 2003](https://doi.org/10.1016/j.laa.2003.07.015), *Sharp upper bounds on the spectral radius of graphs*


### Normalized Graph Dirichlet Energy and Activation Contraction

`PaperLib.Combinatorics.SpectralGraph.NormDirichletEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NormDirichletEnergy.lean) · 24 public theorems · 1 definitions · 573 lines

This module defines the multi-channel normalized Dirichlet energy `SimpleGraph.normDirichletEnergy` of a node feature matrix `X : Matrix V d ℝ` on a finite simple graph `G : SimpleGraph V` via Fan Chung's normalized graph Laplacian `G.normLapMatrix`, establishes its algebraic, edge-sum, spectral, and Cauchy–Schwarz identities, and proves the Oono–Suzuki (2019) operator-norm and ReLU contraction inequalities.

**Main declarations**

- **Normalized Dirichlet energy**: `SimpleGraph.normDirichletEnergy`, `SimpleGraph.normDirichletEnergy_def`, `SimpleGraph.normDirichletEnergy_eq_sum_cols`, `SimpleGraph.normDirichletEnergy_eq_half_sum`, `SimpleGraph.normDirichletEnergy_eq_sum_edgeFinset`, `SimpleGraph.normDirichletEnergy_nonneg`, `SimpleGraph.normDirichletEnergy_zero`, `SimpleGraph.normDirichletEnergy_neg`, `SimpleGraph.normDirichletEnergy_smul`, `SimpleGraph.normDirichletEnergy_add`, `SimpleGraph.normDirichletEnergy_sub`, `SimpleGraph.normDirichletEnergy_eq_zero_iff`, `SimpleGraph.normDirichletEnergy_le_two_mul_frobenius_sq`.
- **Spectral formula, cross-term Cauchy–Schwarz, and triangle inequalities**: `SimpleGraph.normDirichletEnergy_eq_sum_eigenvalues`, `SimpleGraph.trace_transpose_mul_cfc_normLapMatrix_mul`, `SimpleGraph.normDirichletEnergy_cfc`, `SimpleGraph.normDirichletEnergy_cfc_le`, `SimpleGraph.trace_transpose_mul_normLapMatrix_mul_le`, `SimpleGraph.sqrt_normDirichletEnergy_add_le`, `SimpleGraph.abs_sqrt_normDirichletEnergy_sub_le`, `SimpleGraph.normDirichletEnergy_add_le_two_mul`.
- **Oono–Suzuki linear-transform and ReLU inequalities**: `SimpleGraph.normDirichletEnergy_mul_le`, `SimpleGraph.normDirichletEnergy_relu_le`.
- **Concrete examples**: `SimpleGraph.normDirichletEnergy_top_fin_two_alt`, `SimpleGraph.normDirichletEnergy_relu_pathGraph_three`.

**Literature-linked results**

- *theorem, close match* — Edge-sum, spectral, and Cauchy–Schwarz Dirichlet energy identities alongside Oono–Suzuki linear transformation and ReLU activation contraction bounds. (24 declarations; Chung 1997; Osting, White & Oudet 2014; Yan, Hashemi, Swersky et al. 2022)

**Sources**: [Mieghem 2010](https://doi.org/10.1017/cbo9780511921681), *Graph Spectra for Complex Networks*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Osting, White & Oudet 2014](https://doi.org/10.1137/130934568), *Minimal Dirichlet Energy Partitions for Graphs*; [Yan, Hashemi, Swersky et al. 2022](https://doi.org/10.1109/icdm54844.2022.00169), *Two Sides of the Same Coin: Heterophily and Oversmoothing in Graph Convolutional Neural Networks*


### Weighted Cayley Matrices and the Spectrum of Normal Cayley Graphs

`PaperLib.Combinatorics.SpectralGraph.NormalCayley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NormalCayley.lean) · 68 public theorems · 9 definitions · 1,279 lines

This module develops the spectral theory of weighted Cayley convolution matrices and normal (conjugation-invariant) Cayley simple graphs on finite groups, culminating in the Babai–Diaconis–Shahshahani–Roichman character formula for characteristic polynomials, real spectrum multisets, and eigenvalue multiplicities:

1. **Weighted Cayley matrices and normal Cayley graphs**: `SimpleGraph.cayleyWeightMatrix`, linearity, entrywise functoriality, trace, transpose/symmetry and conjugate-transpose/Hermitian criteria, constant row and column sums, all-ones eigenvector, left/right and conjugation symmetry of `SimpleGraph.mulCayley S` under conjugation invariance, membership in `(mulCayley S).weightedAdjSet`, and identification of `(mulCayley S).adjMatrix R` with an indicator weighted Cayley matrix.
2. **Normal Cayley character eigenvalues and spectrum decomposition**: `SimpleGraph.normalCayleyEigenvalue` and `SimpleGraph.normalCayleySetEigenvalue`, reality of character eigenvalues for inverse-symmetric real weights, the central group-algebra factorization of `(cayleyWeightMatrix w).charpoly` over `ℂ` and `ℝ` via primitive central idempotents, root multiset and algebraic multiplicity formulas, and specializations to `SimpleGraph.mulCayley S` both for arbitrary complete irreducible families and canonically via `TauCeti.irreducibleRepresentation`.
3. **Non-abelian `S₃` transposition witnesses and normality sharpness**: on the non-abelian symmetric group `Equiv.Perm (Fin 3)`, the conjugacy class of transpositions `swapClassFinThree = {σ | σ.IsSwap}` realizes `mulCayley swapClassFinThree ≃g K_{3,3}` with character eigenvalues `3`, `-3`, and `0` on the trivial, sign, and two-dimensional standard representations and multiplicities `1`, `1`, and `2² = 4`; by contrast, the non-normal singleton transposition `{Equiv.swap 0 1}` has standard-character value `0` yet multiplicity `0` at `0`.

**Main declarations**

- **Weighted Cayley matrices & normal `mulCayley` bridges**: `SimpleGraph.cayleyWeightMatrix`, `SimpleGraph.cayleyWeightMatrix_def`, `SimpleGraph.cayleyWeightMatrix_apply`, `SimpleGraph.trace_cayleyWeightMatrix`, `SimpleGraph.cayleyWeightMatrix_zero`, `SimpleGraph.cayleyWeightMatrix_add`, `SimpleGraph.cayleyWeightMatrix_sub`, `SimpleGraph.cayleyWeightMatrix_neg`, `SimpleGraph.cayleyWeightMatrix_smul`, `SimpleGraph.cayleyWeightMatrix_sum`, `SimpleGraph.map_cayleyWeightMatrix`, `SimpleGraph.transpose_cayleyWeightMatrix`, `SimpleGraph.isSymm_cayleyWeightMatrix`, `SimpleGraph.conjTranspose_cayleyWeightMatrix`, `SimpleGraph.isHermitian_cayleyWeightMatrix`, `SimpleGraph.sum_cayleyWeightMatrix_row`, `SimpleGraph.sum_cayleyWeightMatrix_col`, `SimpleGraph.cayleyWeightMatrix_mulVec_const`, `SimpleGraph.mulCayley_isConj_adj_iff`, `SimpleGraph.mulCayley_adj_mul_right_iff`, `SimpleGraph.mulCayley_adj_conj_iff`, `SimpleGraph.mulCayley_adj_iff_mul_inv_mem`, `SimpleGraph.mulCayley_adj_iff_mul_inv_mem_of_one_notMem`, `SimpleGraph.cayleyWeightMatrix_mem_weightedAdjSet`, `SimpleGraph.adjMatrix_mulCayley_eq_cayleyWeightMatrix`, `SimpleGraph.adjMatrix_mulCayley_eq_cayleyWeightMatrix_of_one_notMem`.
- **Babai–Diaconis–Shahshahani–Roichman theorem**: `SimpleGraph.normalCayleyEigenvalue`, `SimpleGraph.normalCayleySetEigenvalue`, `SimpleGraph.normalCayleyEigenvalue_trivial`, `SimpleGraph.normalCayleyEigenvalue_eq_of_equiv`, `SimpleGraph.im_normalCayleyEigenvalue_ofReal`, `SimpleGraph.coe_re_normalCayleyEigenvalue_ofReal`, `SimpleGraph.charpoly_cayleyWeightMatrix_complex`, `SimpleGraph.charpoly_cayleyWeightMatrix_real`, `SimpleGraph.roots_charpoly_cayleyWeightMatrix_real`, `SimpleGraph.count_roots_charpoly_cayleyWeightMatrix_real`, `SimpleGraph.charpoly_normalMulCayley_complex`, `SimpleGraph.charpoly_adjMatrix_mulCayley_real`, `SimpleGraph.spectrumMultiset_mulCayley`, `SimpleGraph.eigenvalueMultiplicity_normalMulCayley`, `SimpleGraph.spectrumMultiset_mulCayley_eq_sum_irreducibleRepresentation`, `SimpleGraph.eigenvalueMultiplicity_mulCayley_eq_sum_irreducibleRepresentation`.
- **Non-abelian `Equiv.Perm (Fin 3)` witnesses**: `SimpleGraph.not_mul_comm_perm_fin_three`, `SimpleGraph.swapClassFinThree`, `SimpleGraph.mulCayleyPermFinThreeSwapSetIsoCompleteBipartite`, `SimpleGraph.normalCayleySetEigenvalue_permFinThreeSwapSet_trivial`, `SimpleGraph.normalCayleySetEigenvalue_permFinThreeSwapSet_sign`, `SimpleGraph.normalCayleySetEigenvalue_permFinThreeSwapSet_standard`, `SimpleGraph.charpoly_adjMatrix_mulCayley_permFinThreeSwapSet`, `SimpleGraph.eigenvalueMultiplicity_mulCayley_permFinThreeSwapSet_three`, `SimpleGraph.eigenvalueMultiplicity_mulCayley_permFinThreeSwapSet_neg_three`, `SimpleGraph.eigenvalueMultiplicity_mulCayley_permFinThreeSwapSet_zero`, `SimpleGraph.not_conjInvariant_singleton_swap_perm_fin_three`, `SimpleGraph.normalCayleySetEigenvalue_singleton_swap_standard`, `SimpleGraph.eigenvalueMultiplicity_mulCayley_singleton_swap_zero`.

**Literature-linked results**

- *theorem, close match* — Babai–Diaconis–Shahshahani–Roichman character-degree formulas for characteristic polynomials and spectra of conjugation-invariant Cayley graphs. (68 declarations; Babai 1979; Wang, Wang & Xu 1998; Zieschang 1988)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Babai 1979](https://doi.org/10.1016/0095-8956(79)90079-0), *Spectra of Cayley graphs*; [Wang, Wang & Xu 1998](https://doi.org/10.1007/bf02879042), *Normal Cayley graphs of finite groups*; [Zieschang 1988](https://doi.org/10.1016/0021-8693(88)90033-6), *Cayley graphs of finite groups*


### Spectra, Splitting Fields, and Algebraic Degrees of Normal Cayley Digraphs

`PaperLib.Combinatorics.SpectralGraph.NormalCayleyDigraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NormalCayleyDigraph.lean) · 74 public theorems · 10 definitions · 1,425 lines

This module develops the complex adjacency spectral theory, cyclotomic Galois stabilizer theory, algebraic-degree formulas, generator equivalence classes, and integrality criteria for finite normal and abelian right-translation Cayley digraphs `Digraph.rightCayley G S` (allowing arbitrary, not necessarily inverse-closed and possibly looped connection sets `S : Set G`):

1. **Normal connection sets and simple-graph bridges**: `Group.IsNormalSet S`, closure laws, automatic normality over commutative groups, `Digraph.rightCayley G S = Digraph.cayley G S` for normal `S`, and `(SimpleGraph.rightCayley S).toDigraph = Digraph.rightCayley G S` (with equal adjacency matrices and characteristic polynomials) when `1 ∉ S` and `S⁻¹ = S`.
2. **Zieschang–Ito–Babai complex spectral theorem**: transpose convolution `(Aᵀ *ᵥ u) = 𝟏_S ⋆ u` and group Fourier inversion factor `((Digraph.rightCayley G S).adjMatrix ℂ).charpoly` into linear factors at `SimpleGraph.normalCayleyCharVal S (ρ i)` of multiplicity `(Module.finrank ℂ (V i)) ^ 2`, identifying the complex root set and splitting field `Digraph.rightCayleySplittingField G S`.
3. **Modular unit reduction, coprime power stabilizers, and algebraic degree formulas**: `ZMod.card_ker_unitsMap`, `ZMod.index_comap_unitsMap`, `ZMod.totient_div_card_dvd_of_map_unitsMap_le`, `Group.powerStabilizer`, `Group.orderPowerStabilizer`, cyclotomic containment `SF ≤ ℚ(ζ_m)`, Galois equivariance `σ (λ_S(ρ)) = λ_{S^u}(ρ)`, fixing-subgroup characterization via character completeness, and the Wang–Arezoomand–Feng / Lu–Mönius degree formulas.
4. **Generator equivalence classes and Alperin–Peterson integrality criterion**: `Group.genClass`, coprime power characterization, `Group.genClassEquivUnitsZMod`, `(genClass g).ncard = (orderOf g).totient`, and equivalence of `Module.finrank ℚ SF = 1`, `SF = ⊥`, integer roots, `powerStabilizer G S = ⊤`, and `∀ s ∈ S, Group.genClass s ⊆ S`.
5. **Concrete witnesses**: algebraic degrees `2`, `1`, and `4` on `Multiplicative (ZMod 5)` (both symmetric and non-symmetric) and normal/non-normal witnesses on `DihedralGroup 3`.

**Main declarations**

- `Group.IsNormalSet`, `Group.isNormalSet_of_commGroup`, `Group.isNormalSet_of_isMulCommutative`, `Digraph.rightCayley_eq_cayley_of_isNormalSet`, `SimpleGraph.toDigraph_rightCayley_eq`, `SimpleGraph.toDigraph_adjMatrix`, `SimpleGraph.adjMatrix_rightCayley_eq_digraphAdjMatrix`, `SimpleGraph.charpoly_adjMatrix_rightCayley_eq_digraph`, `Digraph.rightCayleySplittingField`, `Digraph.finiteDimensional_rightCayleySplittingField`.
- `Digraph.charpoly_adjMatrix_rightCayley_complex`, `Digraph.mem_rootSet_charpoly_adjMatrix_rightCayley_iff`, `Digraph.rootSet_charpoly_adjMatrix_rightCayley_eq_range`, `Digraph.rightCayleySplittingField_eq_adjoin_range`, `Digraph.adjoin_rootSet_charpoly_adjMatrix_rightCayley_eq`.
- `ZMod.card_ker_unitsMap`, `ZMod.index_comap_unitsMap`, `ZMod.totient_div_card_dvd_of_map_unitsMap_le`, `Group.instNeZeroExponent`, `Group.powerStabilizer`, `Group.orderPowerStabilizer`, `Group.orderPowerStabilizer_eq_comap_unitsMap`, `Group.totient_card_div_orderPowerStabilizer_eq`.
- `Digraph.rightCayleySplittingField_le_cyclotomic`, `Digraph.map_normalCayleyCharVal_eq_image_pow`, `Digraph.forall_mem_rightCayleySplittingField_apply_eq_iff_mem_powerStabilizer`, `Digraph.finrank_rightCayleySplittingField_mul_card_powerStabilizer`, `Digraph.card_powerStabilizer_dvd_totient_exponent`, `Digraph.finrank_rightCayleySplittingField_eq_totient_exponent_div`, `Digraph.finrank_rightCayleySplittingField_mul_card_orderPowerStabilizer`, `Digraph.card_orderPowerStabilizer_dvd_totient_card`, `Digraph.finrank_rightCayleySplittingField_eq_totient_card_div`, `Digraph.finrank_rightCayleySplittingField_abelian_eq_totient_card_div`, `Digraph.finrank_rightCayleySplittingField_abelian_eq_totient_exponent_div`, `Digraph.finrank_adjoin_rootSet_rightCayley_eq_totient_exponent_div`, `Digraph.finrank_adjoin_rootSet_rightCayley_eq_totient_card_div`.
- `Group.genClass`, `Group.genClass_eq_or_disjoint`, `Group.pow_mem_genClass_iff_coprime`, `Group.genClassEquivUnitsZMod`, `Group.ncard_genClass_eq_totient_orderOf`, `Group.ncard_genClass_eq_totient_orderOf_of_finite`, `Digraph.powerStabilizer_eq_top_iff_forall_genClass_subset`, `Digraph.finrank_rightCayleySplittingField_eq_one_iff`, `Digraph.rightCayleySplittingField_eq_bot_iff`, `Digraph.forall_rootSet_rightCayley_mem_int_iff`.
- `Digraph.finrank_rightCayleySplittingField_zmod5_pair`, `Digraph.finrank_rightCayleySplittingField_zmod5_four`, `Digraph.finrank_rightCayleySplittingField_zmod5_singleton`, `Digraph.finrank_rightCayleySplittingField_dihedral3_rotations`, `Group.not_isNormalSet_dihedral3_sr_zero`.

**Literature-linked results**

- *theorem, close match* — Zieschang–Ito–Babai complex spectral theorem for normal Cayley digraphs and the Alperin–Peterson integrality criterion. (74 declarations; Babai 1979; Alperin & Peterson 2012; Wang, Wang & Xu 1998; Zieschang 1988)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Babai 1979](https://doi.org/10.1016/0095-8956(79)90079-0), *Spectra of Cayley graphs*; [Alperin & Peterson 2012](https://doi.org/10.37236/2053), *Integral Sets and Cayley Graphs of Finite Groups*; [Wang, Wang & Xu 1998](https://doi.org/10.1007/bf02879042), *Normal Cayley graphs of finite groups*; [Zieschang 1988](https://doi.org/10.1016/0021-8693(88)90033-6), *Cayley graphs of finite groups*


### Ordered Distinct Adjacency Eigenvalues and Spectra of Normal Cayley Graphs

`PaperLib.Combinatorics.SpectralGraph.NormalCayleyExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NormalCayleyExt.lean) · 59 public theorems · 9 definitions · 1,208 lines

This module develops two general spectral-graph-theoretic pillars and verifies them on concrete nontrivial graph witnesses:

1. **Ordered distinct adjacency eigenvalues (`SimpleGraph.distinctEigenvalues`)**: the strictly decreasing duplicate-free list of distinct real adjacency eigenvalues of a finite simple graph, its uniqueness, isomorphism invariance, rank characterization via the count of strictly larger distinct eigenvalues, and agreement of its `0`-th entry with `SimpleGraph.adjSpectralRadius`.
2. **Undirected normal Cayley connection sets (`SimpleGraph.IsNormalCayleySet`) and basic Cayley graph structure**: simplified adjacency `u⁻¹ * v ∈ S` (and `v * u⁻¹ ∈ S` under normality), exact neighborhoods, `|S|`-regularity, and `2`-colorability induced by a sign-type homomorphism `ε : G →* ℤˣ` sending `S` to `-1`.
3. **Zieschang's Normal Cayley Graph Spectrum Theorem** (Babai 1979; Diaconis–Shahshahani 1981; Zieschang 1988): for any finite group `G` and normal Cayley connection set `S : Set G`, the character ratios `SimpleGraph.normalCayleyCharEigenvalue S χ = ∑ g ∈ S.toFinset, χ g / χ 1` are real, the monic adjacency characteristic polynomial of `SimpleGraph.mulCayley S` over both `ℂ` and `ℝ` factors as `∏ i, (X - λ_i) ^ (d_i ^ 2)` across any complete irredundant family of simple `FDRep ℂ G` modules (and across `TauCeti.irreducibleCharacter ℂ` / `TauCeti.characterDegree ℂ`), each eigenvalue multiplicity equals `∑_{j : λ_j = θ} d_j ^ 2`, and `SimpleGraph.mulCayley S` is integral whenever all character ratios lie in `ℤ`.
4. **Concrete `[Nontrivial]` witnesses**: `(⊤ : SimpleGraph (Fin 3)).distinctEigenvalues = [2, -1]`, and on the non-abelian symmetric group `Equiv.Perm (Fin 3)` with transposition set `{σ : Equiv.Perm (Fin 3) | σ.IsSwap}`, normality, connectedness, `3`-regularity, `2`-colorability, integrality, eigenvalue multiplicities `1, 4, 1` at `3, 0, -3`, and `distinctEigenvalues = [3, 0, -3]`.

**Main declarations**

- **Ordered distinct eigenvalues (`SimpleGraph`)**: `SimpleGraph.distinctEigenvalues`, `SimpleGraph.distinctEigenvalues_def`, `SimpleGraph.nodup_distinctEigenvalues`, `SimpleGraph.pairwise_gt_distinctEigenvalues`, `SimpleGraph.mem_distinctEigenvalues_iff`, `SimpleGraph.toFinset_distinctEigenvalues`, `SimpleGraph.distinctEigenvalues_eq_of_pairwise_gt`, `SimpleGraph.Iso.distinctEigenvalues_eq`, `SimpleGraph.distinctEigenvalues_ne_nil`, `SimpleGraph.length_distinctEigenvalues_pos`, `SimpleGraph.distinctEigenvalues_getElem?_eq_some_iff`, `SimpleGraph.distinctEigenvalues_getElem?_zero`.
- **Cayley regularity, sign-coloring & normal Cayley sets (`SimpleGraph`)**: `SimpleGraph.mulCayley_adj_of_inv_eq_self_of_notMem_one`, `SimpleGraph.neighborFinset_mulCayley_of_inv_eq_self_of_notMem_one`, `SimpleGraph.degree_mulCayley_of_inv_eq_self_of_notMem_one`, `SimpleGraph.isRegularOfDegree_mulCayley_of_inv_eq_self_of_notMem_one`, `SimpleGraph.mulCayleySignColoringBool`, `SimpleGraph.coe_mulCayleySignColoringBool`, `SimpleGraph.mulCayleySignColoringBool_apply`, `SimpleGraph.colorable_two_mulCayley_of_forall_mem_eq_neg_one`, `SimpleGraph.IsNormalCayleySet`, `SimpleGraph.isNormalCayleySet_def`, `SimpleGraph.isNormalCayleySet_iff`, `SimpleGraph.IsNormalCayleySet.notMem_one`, `SimpleGraph.IsNormalCayleySet.inv_eq_self`, `SimpleGraph.IsNormalCayleySet.inv_mem`, `SimpleGraph.IsNormalCayleySet.conj_mem`, `SimpleGraph.IsNormalCayleySet.adj_iff`, `SimpleGraph.IsNormalCayleySet.adj_iff_mul_inv`, `SimpleGraph.IsNormalCayleySet.neighborFinset_mulCayley`, `SimpleGraph.IsNormalCayleySet.degree_mulCayley`, `SimpleGraph.IsNormalCayleySet.isRegularOfDegree_mulCayley`.
- **Zieschang's Normal Cayley Graph Spectrum Theorem (`SimpleGraph`)**: `SimpleGraph.normalCayleyCharEigenvalue`, `SimpleGraph.normalCayleyCharEigenvalue_def`, `SimpleGraph.normalCayleyCharEigenvalue_eq_sum_div`, `SimpleGraph.IsNormalCayleySet.conj_normalCayleyCharEigenvalue_character`, `SimpleGraph.IsNormalCayleySet.im_normalCayleyCharEigenvalue_character`, `SimpleGraph.IsNormalCayleySet.coe_re_normalCayleyCharEigenvalue_character`, `SimpleGraph.IsNormalCayleySet.im_normalCayleyCharEigenvalue_irreducibleCharacter`, `SimpleGraph.IsNormalCayleySet.coe_re_normalCayleyCharEigenvalue_irreducibleCharacter`, `SimpleGraph.IsNormalCayleySet.charpoly_adjMatrix_complex_eq_prod`, `SimpleGraph.IsNormalCayleySet.charpoly_adjMatrix_real_eq_prod`, `SimpleGraph.IsNormalCayleySet.spectrumMultiset_eq_sum`, `SimpleGraph.IsNormalCayleySet.mem_spectrumMultiset_iff_exists`, `SimpleGraph.IsNormalCayleySet.eigenvalueMultiplicity_eq_sum`, `SimpleGraph.IsNormalCayleySet.isIntegral_mulCayley_of_complete_family`, `SimpleGraph.IsNormalCayleySet.charpoly_adjMatrix_complex_eq_prod_irreducibleCharacter`, `SimpleGraph.IsNormalCayleySet.charpoly_adjMatrix_real_eq_prod_irreducibleCharacter`, `SimpleGraph.IsNormalCayleySet.spectrumMultiset_eq_sum_irreducibleCharacter`, `SimpleGraph.IsNormalCayleySet.mem_spectrumMultiset_iff_exists_irreducibleCharacter`, `SimpleGraph.IsNormalCayleySet.eigenvalueMultiplicity_eq_sum_characterDegree_sq`, `SimpleGraph.IsNormalCayleySet.coe_eigenvalueMultiplicity_eq_sum_irreducibleCharacter_one_sq`, `SimpleGraph.IsNormalCayleySet.isIntegral_mulCayley_of_forall_exists_int`.
- **Concrete `[Nontrivial]` witnesses (`SimpleGraph`)**: `SimpleGraph.distinctEigenvalues_top_fin_three`, `SimpleGraph.isNormalCayleySet_isSwap_fin_three`, `SimpleGraph.connected_mulCayley_isSwap_fin_three`, `SimpleGraph.isRegularOfDegree_mulCayley_isSwap_fin_three`, `SimpleGraph.colorable_two_mulCayley_isSwap_fin_three`, `SimpleGraph.eigenvalueMultiplicity_mulCayley_isSwap_fin_three_three`, `SimpleGraph.eigenvalueMultiplicity_mulCayley_isSwap_fin_three_zero`, `SimpleGraph.eigenvalueMultiplicity_mulCayley_isSwap_fin_three_neg_three`, `SimpleGraph.isIntegral_mulCayley_isSwap_fin_three`, `SimpleGraph.distinctEigenvalues_mulCayley_isSwap_fin_three`.

**Literature-linked results**

- *theorem, close match* — Zieschang's normal Cayley graph spectrum theorem giving explicit characteristic polynomials, multiplicities, and non-abelian dihedral witnesses. (58 declarations; Babai 1979; Zieschang 1988; Ahmady, Bell & Mohar 2014; Lu, Huang & Huang 2017)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Babai 1979](https://doi.org/10.1016/0095-8956(79)90079-0), *Spectra of Cayley graphs*; [Zieschang 1988](https://doi.org/10.1016/0021-8693(88)90033-6), *Cayley graphs of finite groups*; [Ahmady, Bell & Mohar 2014](https://doi.org/10.1137/130925487), *Integral Cayley Graphs and Groups*; [Lu, Huang & Huang 2017](https://doi.org/10.1007/s10801-017-0787-x), *Integral Cayley graphs over dihedral groups*


### Normal Cayley Weighted Adjacency Bridges and Extreme Character Eigenvalues

`PaperLib.Combinatorics.SpectralGraph.NormalCayleyExtra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NormalCayleyExtra.lean) · 11 public theorems · 0 definitions · 302 lines

Bridges `RepresentationTheory.realRightWalkMatrix` and `RepresentationTheory.cayleyEigenvalue` (`PaperLib.RepresentationTheory.Character.NormalCayleySpectrum`) with `SimpleGraph.weightedAdjSet`, `Matrix.HasConstRowSum`, `SimpleGraph.weightedMinEigenvalue` (`PaperLib.Combinatorics.SpectralGraph.WeightedHoffman`), and `TauCeti.irreducibleRepresentation` / `TauCeti.characterTable`, proved under standard Lean axioms.

**Main declarations**

- `SimpleGraph.realRightWalkMatrix_mem_weightedAdjSet`
- `RepresentationTheory.hasConstRowSum_realRightWalkMatrix`, `RepresentationTheory.weightedDegree_comp_mk`, `RepresentationTheory.hasConstRowSum_realRightWalkMatrix_conjClasses`, `RepresentationTheory.cayleyEigenvalue_irreducibleRepresentation`, `RepresentationTheory.cayleyEigenvalue_comp_mk_irreducibleRepresentation`
- `Matrix.IsSymm.range_eigenvalues₀_eq_spectrum`
- `SimpleGraph.exists_eigenvalues₀_zero_realRightWalkMatrix`, `SimpleGraph.exists_weightedMinEigenvalue_realRightWalkMatrix`, `SimpleGraph.exists_weightedMinEigenvalue_realRightWalkMatrix_irreducibleRepresentation`, `SimpleGraph.permFinThreeTransWeight_weightedHoffman_benchmark`

**Literature-linked results**

- *theorem, close match* — Compatibility identities connecting representation-theoretic right-walk matrices to extreme character eigenvalues of normal Cayley graphs. (11 declarations; Babai 1979; Wang, Wang & Xu 1998; Zieschang 1988)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Babai 1979](https://doi.org/10.1016/0095-8956(79)90079-0), *Spectra of Cayley graphs*; [Wang, Wang & Xu 1998](https://doi.org/10.1007/bf02879042), *Normal Cayley graphs of finite groups*; [Zieschang 1988](https://doi.org/10.1016/0021-8693(88)90033-6), *Cayley graphs of finite groups*


### Normalized Adjacency Matrix, Degree Inner Products, and Extremal Eigenvalues

`PaperLib.Combinatorics.SpectralGraph.NormalizedAdjacency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NormalizedAdjacency.lean) · 87 public theorems · 8 definitions · 1,470 lines

Flags: 2 formalization caveats

Canonical spectral theory of normalized adjacency operators for finite simple graphs, supporting the random-walk operator `SimpleGraph.normWalkMatrix` (`D⁻¹ A` under Moore–Penrose `0⁻¹ = 0`) and Fan Chung's symmetric normalized adjacency operator `SimpleGraph.normSymmAdjMatrix` (`1 - G.normLapMatrix`):

1. **Degree-weighted inner product & norm (`degInner`, `degNorm`, `degConstVec`)**: bilinear API, positivity when `∀ v, 0 < G.degree v`, Cauchy–Schwarz, and unit constant vector `degConstVec`.
2. **Walk & symmetric normalized adjacency (`normWalkMatrix`, `normSymmAdjMatrix`)**: entries, symmetry, agreement with `normAdjMatrix d` on regular graphs, unconditional intertwining `D^{1/2} P(G) = M(G) D^{1/2}`, Lemma-1 edge-energy identities `⟨f, (I ∓ D⁻¹A) f⟩_G`, and similarity when `∀ v, 0 < G.degree v`.
3. **Sorted eigenvalues `SimpleGraph.normAdjEigenvalue`**: duality `μᵢ = 1 - λ_{|V|-1-i}(ℒ)`, `[-1, 1]` enclosure, `μ₀ = 1`, component multiplicity `#{i | μᵢ = 1} = #ConnectedComponent`, `-1` characterization via a non-edgeless bipartite component, and isolated-vertex pruning.
4. **Rayleigh bounds, orthogonal eigenfunctions, and witnesses**: variational bounds for `μ_{n-1}` and `μ₁`, orthogonal `(μ_{n-1}, μ_{n-2})` eigenpairs, isomorphism invariance, and concrete witnesses on `Fin 1`, `K₂`, `K₃`, and `K₂ ⊔ K₁`.

**Main declarations**

- `SimpleGraph.degInner`, `SimpleGraph.degNorm`, `SimpleGraph.degConstVec`, `SimpleGraph.abs_degInner_le`, `SimpleGraph.degNorm_pos_of_ne_zero`.
- `SimpleGraph.normWalkMatrix`, `SimpleGraph.normSymmAdjMatrix`, `SimpleGraph.normSymmAdjMatrix_eq_normAdjMatrix_of_regular`, `SimpleGraph.sqrtDegMatrix_mulVec_normWalkMatrix`, `SimpleGraph.degInner_normWalkMatrix_comm`, `SimpleGraph.degInner_sub_normWalkMatrix`, `SimpleGraph.degInner_add_normWalkMatrix`, `SimpleGraph.invSqrtDegMatrix_mul_sqrtDegMatrix_eq_one`, `SimpleGraph.sqrtDegMatrix_mul_invSqrtDegMatrix_eq_one`, `SimpleGraph.charpoly_normWalkMatrix_eq`, `SimpleGraph.normWalkMatrix_mulVec_eq_smul_iff`.
- `SimpleGraph.normAdjEigenvalue`, `SimpleGraph.normAdjEigenvalue_eq_one_sub_normLapMatrix`, `SimpleGraph.neg_one_le_normAdjEigenvalue`, `SimpleGraph.normAdjEigenvalue_le_one`, `SimpleGraph.normAdjEigenvalue_zero_eq_one`, `SimpleGraph.finrank_ker_normLapMatrix_eq_card_connectedComponent`, `SimpleGraph.card_filter_normAdjEigenvalue_eq_one`, `SimpleGraph.normAdjEigenvalue_one_eq_one_iff`, `SimpleGraph.Connected.normAdjEigenvalue_one_lt_one`, `SimpleGraph.normAdjEigenvalue_last_eq_neg_one_iff`, `SimpleGraph.Connected.normAdjEigenvalue_last_eq_neg_one_iff`, `SimpleGraph.normAdjEigenvalue_induce_posDegree`, `SimpleGraph.Iso.normAdjEigenvalue_eq`.
- `SimpleGraph.normAdjEigenvalue_last_mul_degInner_le`, `SimpleGraph.Connected.degInner_normWalkMatrix_le_normAdjEigenvalue_one`, `SimpleGraph.exists_normWalkMatrix_eigenvector_pair`, `SimpleGraph.exists_normWalkMatrix_eigenvector_of_connected`, and `Fin 1`/`K₂`/`K₃`/`K₂ ⊔ K₁` witnesses.

**Literature-linked results**

- *theorem, close match* — Extremal spectral characterizations, degree-weighted Rayleigh quotients, and random-walk similarity equivalences for normalized adjacency matrices. (87 declarations; Chung 1997; Bauer & Jost 2013; Chen & Zhang 2006)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Bauer & Jost 2013](https://doi.org/10.4310/cag.2013.v21.n4.a2), *Bipartite and neighborhood graphs and the spectrum of the normalized graph Laplace operator*; [Chen & Zhang 2006](https://doi.org/10.1016/j.dam.2006.09.008), *Resistance distance and the normalized Laplacian spectrum*


### Normalized Cheeger Constant, Median Coarea, and Two-Sided Cheeger Inequality

`PaperLib.Combinatorics.SpectralGraph.NormalizedCheeger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NormalizedCheeger.lean) · 46 public theorems · 4 definitions · 1,447 lines

Flags: 1 formalization caveat

This module develops Fan Chung's vertex-volume and conductance theory for finite simple graphs on top of `PaperLib.Combinatorics.SpectralGraph.NormalizedAdjacency`, reusing `SimpleGraph.edgeCutCount` from `PaperLib.Combinatorics.SpectralGraph.SpectralCutBounds`:

1. **Subset volumes, cut bounds, and conductance (`vol`, `edgeExpansion`, `cheegerCuts`, `cheegerConstant`)**: degree-sum volumes `vol S = ∑ u ∈ S, deg_G(u)`, upper cut bound `edgeCutCount S ≤ vol S`, connectedness positivity, positive-volume bipartition family `cheegerCuts`, normalized Cheeger constant `cheegerConstant ∈ [0, 1]`, characterization of `h = 0` via disconnectedness under `∀ v, 0 < G.degree v`, isomorphism invariance, and invariance under deleting isolated vertices (`cheegerConstant_induce_posDegree`).
2. **Coarea and weighted-median `ℓ¹` inequality**: discrete coarea bound for nonnegative sub-half-volume functions, unconditional cleared-denominator mean-zero `ℓ¹` inequality `(h(G) / 2) * ∑ |f(u)| d_u ≤ ∑_{{u,v} ∈ E} |f(u) - f(v)|`, and its quotient form when every vertex has positive degree.
3. **Two-sided normalized Cheeger inequality**: unconditional upper bound `1 - μ₁(G) ≤ 2 * h(G)` (`2 ≤ Fintype.card V`), and lower bound `h(G)^2 / 2 ≤ 1 - μ₁(G)` whenever `∀ v, 0 < G.degree v` (and in particular whenever `G.Connected` with `2 ≤ Fintype.card V`).
4. **Concrete sharpness witnesses**: `K₁` (`h = 0`), `K₂` (`h = 1`, sharp upper bound), `K₃` (`h = 1`), `C₄` (`h = 1 / 2`, non-complete regular witness attaining `1 - μ₁ = 2 * h`), and `K₂ ⊔ K₁` (`h = 1` despite `μ₁ = 1`, showing sharpness of the positive-degree requirement in both the quotient `ℓ¹` coarea bound and lower Cheeger).

**Main declarations**

- `SimpleGraph.vol`, `SimpleGraph.vol_def`, `SimpleGraph.vol_add_vol_compl`, `SimpleGraph.edgeCutCount_le_vol`, `SimpleGraph.edgeCutCount_pos_of_connected`, `SimpleGraph.edgeExpansion`, `SimpleGraph.cheegerCuts`, `SimpleGraph.cheegerConstant`, `SimpleGraph.cheegerConstant_nonneg`, `SimpleGraph.cheegerConstant_le_one`, `SimpleGraph.cheegerConstant_pos_of_connected`, `SimpleGraph.cheegerConstant_eq_zero_iff`, `SimpleGraph.Iso.vol_eq`, `SimpleGraph.Iso.edgeCutCount_eq`, `SimpleGraph.Iso.cheegerConstant_eq`, `SimpleGraph.cheegerConstant_induce_posDegree`.
- `SimpleGraph.cheegerConstant_mul_degInner_le_sum_edgeFinset_abs_sub_of_nonneg`, `SimpleGraph.cheegerConstant_mul_degInner_le_two_mul_sum_edgeFinset_abs_sub`, `SimpleGraph.cheegerConstant_div_two_le_sum_edgeFinset_abs_sub_div`.
- `SimpleGraph.one_sub_normAdjEigenvalue_one_le_two_mul_cheegerConstant`, `SimpleGraph.cheegerConstant_sq_div_two_le`, `SimpleGraph.Connected.cheegerConstant_sq_div_two_le`.
- `SimpleGraph.cheegerConstant_bot_fin_one`, `SimpleGraph.cheegerConstant_top_fin_two`, `SimpleGraph.cheegerConstant_top_fin_three`, `SimpleGraph.cheegerConstant_cycleGraph_four`, `SimpleGraph.cheegerConstant_k2_disjoint_k1`.

**Literature-linked results**

- *theorem, close match* — Median coarea formulas and Fan Chung's two-sided discrete Cheeger inequality relating normalized Laplacian spectral gaps to graph conductance. (46 declarations; Chung 1997; Alon & Milman 1985; Lee, Gharan & Trevisan 2014; Chung 2005)

**Sources**: [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Mohar 1989](https://doi.org/10.1016/0095-8956(89)90029-4), *Isoperimetric numbers of graphs*; [Alon & Milman 1985](https://doi.org/10.1016/0095-8956(85)90092-9), *λ1, Isoperimetric inequalities for graphs, and superconcentrators*; [Lee, Gharan & Trevisan 2014](https://doi.org/10.1145/2665063), *Multiway Spectral Partitioning and Higher-Order Cheeger Inequalities*; [Chung 2005](https://doi.org/10.1007/s00026-005-0237-z), *Laplacians and the Cheeger Inequality for Directed Graphs*


### Graph Volume, Edge Cheeger Constant, and Second Normalized Laplacian Eigenvalue

`PaperLib.Combinatorics.SpectralGraph.NormalizedCheeger.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NormalizedCheeger/Basic.lean) · 45 public theorems · 4 definitions · 1,089 lines

Flags: 3 formalization caveats

This module develops the basic combinatorial and spectral invariants needed for the normalized Cheeger inequality on finite simple graphs `SimpleGraph V`:

1. **Graph volume (`PaperLib.SimpleGraph.volume`)**: degree sum over a vertex finset, with empty/ singleton/universe evaluations, complement sum identity, monotonicity, isomorphism invariance, strict positivity on connected nontrivial graphs, regular-graph evaluation, and edge-boundary bound `(G.edgeBoundaryFinset S).card ≤ PaperLib.SimpleGraph.volume G S`.
2. **Cheeger cut ratio and edge Cheeger constant (`PaperLib.SimpleGraph.cheegerCutRatio`, `PaperLib.SimpleGraph.edgeCheegerConstant`)**: cut expansion `|∂_G S| / min (vol S) (vol Sᶜ)` and its minimum over proper nonempty cuts when `2 ≤ Fintype.card V` (defaulting to `0` otherwise), proving `[0, 1]`-enclosure, complement symmetry, cut attainment, strict positivity on connected graphs with `2 ≤ Fintype.card V`, and isomorphism invariance.
3. **Second-smallest normalized Laplacian eigenvalue (`PaperLib.SimpleGraph.normLapSecondEigenvalue`)**: the eigenvalue `eigenvalues₀ ⟨Fintype.card V - 2, _⟩` of `G.normLapMatrix` (defaulting to `0` when `Fintype.card V ≤ 1`), `[0, 2]`-enclosure, isomorphism invariance, kernel characterization `ker ℒ(G) = span {√deg}` and strict spectral gap `0 < ν₂(G)` on connected graphs, variational Rayleigh lower bound and eigenfunction attainment in `G.lapMatrix ℝ` generalized-eigenvector form, and the regular-graph identity `ν₂(G) = a(G) / k`.
4. **Concrete witnesses**: evaluations of `PaperLib.SimpleGraph.edgeCheegerConstant` and `PaperLib.SimpleGraph.normLapSecondEigenvalue` on `K₂ = (⊤ : SimpleGraph (Fin 2))` (`1` and `2`) and the edgeless graph `(⊥ : SimpleGraph (Fin 2))` (`0` and `0`).

**Main definitions**

- `PaperLib.SimpleGraph.volume`: degree sum `∑ v ∈ S, G.degree v` of a vertex finset `S`.
- `PaperLib.SimpleGraph.cheegerCutRatio`: cut ratio `|∂_G S| / min (vol S) (vol Sᶜ)`.
- `PaperLib.SimpleGraph.edgeCheegerConstant`: minimum of `cheegerCutRatio` over proper nonempty cuts when `2 ≤ Fintype.card V`, and `0` otherwise.
- `PaperLib.SimpleGraph.normLapSecondEigenvalue`: second-smallest eigenvalue `ν₂(G)` of `G.normLapMatrix` when `2 ≤ Fintype.card V`, and `0` otherwise.

**Main results**

- **Graph volume**: `PaperLib.SimpleGraph.volume_def`, `PaperLib.SimpleGraph.volume_empty`, `PaperLib.SimpleGraph.volume_singleton`, `PaperLib.SimpleGraph.volume_mono`, `PaperLib.SimpleGraph.volume_univ`, `PaperLib.SimpleGraph.volume_add_volume_compl`, `PaperLib.SimpleGraph.Iso.volume_image`, `PaperLib.SimpleGraph.Connected.volume_pos_of_nonempty`, `PaperLib.SimpleGraph.IsRegularOfDegree.volume_eq`, `PaperLib.SimpleGraph.card_edgeBoundaryFinset_le_volume`.
- **Cheeger cut ratio & edge Cheeger constant**: `PaperLib.SimpleGraph.cheegerCutRatio_def`, `PaperLib.SimpleGraph.cheegerCutRatio_nonneg`, `PaperLib.SimpleGraph.cheegerCutRatio_compl`, `PaperLib.SimpleGraph.cheegerCutRatio_le_one`, `PaperLib.SimpleGraph.Connected.cheegerCutRatio_pos`, `PaperLib.SimpleGraph.Iso.card_edgeBoundaryFinset_image`, `PaperLib.SimpleGraph.Iso.cheegerCutRatio_image`, `PaperLib.SimpleGraph.edgeCheegerConstant_def`, `PaperLib.SimpleGraph.edgeCheegerConstant_of_card_le_one`, `PaperLib.SimpleGraph.edgeCheegerConstant_nonneg`, `PaperLib.SimpleGraph.edgeCheegerConstant_le_one`, `PaperLib.SimpleGraph.edgeCheegerConstant_le_cheegerCutRatio`, `PaperLib.SimpleGraph.exists_finset_cheegerCutRatio_eq_edgeCheegerConstant`, `PaperLib.SimpleGraph.Connected.edgeCheegerConstant_pos`, `PaperLib.SimpleGraph.Iso.edgeCheegerConstant_eq`, `PaperLib.SimpleGraph.edgeCheegerConstant_bot`.
- **Second normalized Laplacian eigenvalue & variational theory**: `PaperLib.SimpleGraph.normLapSecondEigenvalue_def`, `PaperLib.SimpleGraph.normLapSecondEigenvalue_of_card_le_one`, `PaperLib.SimpleGraph.normLapSecondEigenvalue_nonneg`, `PaperLib.SimpleGraph.normLapSecondEigenvalue_le_two`, `PaperLib.SimpleGraph.Iso.normLapSecondEigenvalue_eq`, `PaperLib.SimpleGraph.normLapSecondEigenvalue_bot`, `PaperLib.SimpleGraph.eigenvalues₀_last_normLapMatrix_eq_zero`, `PaperLib.SimpleGraph.Connected.normLapMatrix_mulVec_eq_zero_iff`, `PaperLib.SimpleGraph.Connected.ker_toEuclideanLin_normLapMatrix`, `PaperLib.SimpleGraph.Connected.normLapSecondEigenvalue_pos`, `PaperLib.SimpleGraph.Connected.normLapSecondEigenvalue_mul_sum_degree_sq_le`, `PaperLib.SimpleGraph.Connected.exists_eigenfunction_normLapSecondEigenvalue`, `PaperLib.SimpleGraph.eigenvalues₀_lapMatrix_second_eq_algebraicConnectivity`, `PaperLib.SimpleGraph.normLapMatrix_eq_inv_smul_lapMatrix_of_regular`, `PaperLib.SimpleGraph.IsRegularOfDegree.normLapSecondEigenvalue_eq_div`.
- **Concrete witnesses**: `PaperLib.SimpleGraph.edgeCheegerConstant_top_fin_two`, `PaperLib.SimpleGraph.edgeCheegerConstant_bot_fin_two`, `PaperLib.SimpleGraph.normLapSecondEigenvalue_top_fin_two`, `PaperLib.SimpleGraph.normLapSecondEigenvalue_bot_fin_two`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Graph Volume, Edge Cheeger Constant, and Second Normalized Laplacian Eigenvalue. (25 declarations; Alon & Milman 1985; Chung 2005; Mohar 1989)
- *theorem, close match* — Theorems proved under standard Lean axioms in Graph Volume, Edge Cheeger Constant, and Second Normalized Laplacian Eigenvalue. (20 declarations; Alon & Milman 1985; Chung 2005; Mohar 1989)

**Sources**: [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Milman 1985](https://doi.org/10.1016/0095-8956(85)90092-9), *λ1, Isoperimetric inequalities for graphs, and superconcentrators*; [Chung 2005](https://doi.org/10.1007/s00026-005-0237-z), *Laplacians and the Cheeger Inequality for Directed Graphs*; [Mohar 1989](https://doi.org/10.1016/0095-8956(89)90029-4), *Isoperimetric numbers of graphs*


### Normalized Cheeger Inequalities and Complete-Graph Spectral Gaps

`PaperLib.Combinatorics.SpectralGraph.NormalizedCheeger.CheegerInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NormalizedCheeger/CheegerInequality.lean) · 14 public theorems · 0 definitions · 865 lines

This module proves the two-sided normalized Cheeger inequality relating the edge Cheeger constant `PaperLib.SimpleGraph.edgeCheegerConstant` ($h(G)$) and the second-smallest normalized Laplacian eigenvalue `PaperLib.SimpleGraph.normLapSecondEigenvalue` ($\nu_2(G)$) on every connected finite simple graph $G$ with at least two vertices:

1. **Complete-graph spectral gaps**: exact evaluations `PaperLib.SimpleGraph.completeGraph_algebraicConnectivity` ($a(K_V) = |V|$) and `PaperLib.SimpleGraph.normLapSecondEigenvalue_top` ($\nu_2(K_V) = |V| / (|V| - 1)$) for every nontrivial finite vertex type `V`.
2. **Upper normalized Cheeger inequality**: `PaperLib.SimpleGraph.Connected.normLapSecondEigenvalue_le_two_mul_edgeCheegerConstant` ($\nu_2(G) \le 2\, h(G)$), proved by testing the Rayleigh quotient against a degree-orthogonal two-valued cut function supported on an optimal Cheeger cut.
3. **Discrete coarea inequality & Chung's lower normalized Cheeger inequality**:
- `PaperLib.SimpleGraph.Connected.two_mul_edgeCheegerConstant_mul_sum_degree_le`: discrete coarea inequality $2\, h(G) \sum_v \deg_G(v)\, h(v) \le \sum_{u \sim v} |h(u) - h(v)|$ for nonnegative $h$ with $\mathrm{vol}_G(\{h > 0\}) \le \mathrm{vol}_G(\{h = 0\})$, proved by strong induction on $|\{h > 0\}|$.
- `PaperLib.SimpleGraph.Connected.one_sub_sqrt_one_sub_sq_le_normLapSecondEigenvalue`: Chung's sharp radical lower bound $1 - \sqrt{1 - h(G)^2} \le \nu_2(G)$ via positive-part truncation of a generalized $\nu_2(G)$-eigenfunction, discrete coarea on $g^2$, and Cauchy--Schwarz.
- `PaperLib.SimpleGraph.Connected.half_sq_edgeCheegerConstant_lt_normLapSecondEigenvalue`: strict quadratic lower bound $h(G)^2 / 2 < \nu_2(G)$.
4. **Concrete `[Nontrivial]` witnesses**: complete evaluations and Cheeger-inequality sharpness witnesses on $K_2$ (`⊤ : SimpleGraph (Fin 2)`), $K_3$ (`⊤ : SimpleGraph (Fin 3)`), and $P_3$ (`SimpleGraph.pathGraph 3`), demonstrating equality in the upper bound on $K_2$ and equality in Chung's radical lower bound on $P_3$.

**Main results**

- **Complete graphs**: `PaperLib.SimpleGraph.completeGraph_algebraicConnectivity`, `PaperLib.SimpleGraph.normLapSecondEigenvalue_top`.
- **Upper Cheeger inequality**: `PaperLib.SimpleGraph.Connected.normLapSecondEigenvalue_le_two_mul_edgeCheegerConstant`.
- **Discrete coarea & lower Cheeger inequalities**: `PaperLib.SimpleGraph.Connected.two_mul_edgeCheegerConstant_mul_sum_degree_le`, `PaperLib.SimpleGraph.Connected.one_sub_sqrt_one_sub_sq_le_normLapSecondEigenvalue`, `PaperLib.SimpleGraph.Connected.half_sq_edgeCheegerConstant_lt_normLapSecondEigenvalue`.
- **Concrete witnesses**: `PaperLib.SimpleGraph.cheeger_inequality_top_fin_two`, `PaperLib.SimpleGraph.completeGraph_algebraicConnectivity_fin_three`, `PaperLib.SimpleGraph.normLapSecondEigenvalue_top_fin_three`, `PaperLib.SimpleGraph.edgeCheegerConstant_top_fin_three`, `PaperLib.SimpleGraph.cheeger_inequality_top_fin_three`, `PaperLib.SimpleGraph.edgeCheegerConstant_pathGraph_three`, `PaperLib.SimpleGraph.normLapSecondEigenvalue_pathGraph_three`, `PaperLib.SimpleGraph.cheeger_inequality_pathGraph_three`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Normalized Cheeger Inequalities and Complete-Graph Spectral Gaps. (14 declarations; Alon & Milman 1985; Chung 2005; Mohar 1989)

**Sources**: [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Milman 1985](https://doi.org/10.1016/0095-8956(85)90092-9), *λ1, Isoperimetric inequalities for graphs, and superconcentrators*; [Chung 2005](https://doi.org/10.1007/s00026-005-0237-z), *Laplacians and the Cheeger Inequality for Directed Graphs*; [Mohar 1989](https://doi.org/10.1016/0095-8956(89)90029-4), *Isoperimetric numbers of graphs*


