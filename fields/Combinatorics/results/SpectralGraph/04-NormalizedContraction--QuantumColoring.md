# Spectral Graph — NormalizedContraction – QuantumColoring

Area `PaperLib.Combinatorics.SpectralGraph` of DeepMind's PaperLib: 310 modules, 11,703 public theorems, 1,828 definitions. This file is part 4 of 7 (31 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `NormalizedContraction` | 37 | Spectral Preorders, Vertex Contractions, and Normalized Laplacian Interlacing |
| `NormalizedLaplacian` | 52 | The Normalized Graph Laplacian |
| `NormalizedLaplacianSpectrum` | 41 | Normalized Laplacian Spectrum, Random-Walk Conjugation, Chung's Bounds, and Bipartite Rigidity |
| `NormalizedSignlessLaplacian` | 65 | The Normalized Signless Laplacian and Bipartite Gauge Symmetry |
| `NormalizedSubdivision` | 65 | Normalized Spectra of Simple Contractions, Pendant Graphs, and 1-Subdivisions |
| `Nosal` | 22 | Nosal's Spectral Theorem and Nosal Graphs |
| `OddCycleMoments` | 45 | Unoriented Cycle Counts, Odd-Girth Moments, and Triangle Traces |
| `OddCycleTheta` | 17 | Exact Lovász Theta Number and Shannon Capacity Bound for Odd Cycles |
| `OppenheimTrickleDown` | 13 | Oppenheim's Trickle-Down Spectral Expansion Theorem |
| `OrthogonalSwitching` | 125 | Orthogonal Switching, Regular Orthogonal Matrices, and Real Cospectrality |
| `PageRank` | 28 | PageRank and the Google Matrix on Simple Graphs |
| `PartiallyWalkRegular` | 46 | Partially Walk-Regular Graphs, Polynomial Trace Equivalence, and Graph Families |
| `ParvareshVardyArithmetic` | 4 | Executable Parvaresh–Vardy Polynomial Arithmetic over Explicit Binary Fields |
| `ParvareshVardyCode` | 27 | Algebraic Parvaresh–Vardy Lossless Vertex Expanders and Explicit Graph Families |
| `ParvareshVardyExpander` | 2 | Explicit Guruswami–Umans–Vadhan Lossless Bipartite Expanders |
| `PathEigenvectors` | 30 | Explicit Eigenvectors and Main-Eigenvalue Parity of Path Graphs |
| `PathPGST` | 8 | Pretty Good State Transfer on Path Graphs |
| `PathSpectrum` | 52 | Spectral Decomposition, Projections, State Transfer, and Fractional Revival on Path Graphs |
| `PerronVector` | 64 | Canonical Perron Vectors, Independent Perron Mass, Cioabă's Theorem, and Vertex-Critical Bounds |
| `PositiveSquareEnergy` | 52 | Positive Square Energy of Finite Simple Graphs and Weighted Caro–Wei Bounds |
| `PowerInertia` | 78 | Distance Chromatic Numbers, Partially Walk-Regular Graphs, and Polynomial Inertia Bounds |
| `PrincipalRatio` | 35 | Principal Eigenvector, Principal Ratio, and Degree-Radius Spectral Gaps |
| `ProductMatrix` | 50 | Adjacency and Degree Matrix Identities for Graph Operations, Splitting Graphs, and Coalescence |
| `ProductSplittingField` | 47 | Splitting Fields, Algebraic Degrees, and Connectedness of Product Graphs |
| `PseudorandomConjectures` | 8 | Hamiltonicity and Spanning-Tree Conjectures for Pseudorandom Graphs |
| `PseudorandomGraph` | 37 | Pseudorandom `(n, d, λ)`-Graphs and Strict Expander Mixing |
| `QDistance` | 51 | The `q`-Distance Matrix, Exponential Distance Matrix, and Tree Determinant Formulas |
| `QLaplacian` | 47 | The $q$-Laplacian, Matching Polynomials, and Tree Immanant Expansion |
| `QLaplacianTree` | 19 | Rooted-Tree Dynamic Programming for the $q$-Laplacian Generating Polynomial |
| `QuantumColoring/Basic` | 72 | Quantum Graph Homomorphisms, Quantum Distance-`k` Colorings, and Pinching Characterizations |
| `QuantumColoring/Pinching` | 22 | Matrix Pinching and Elphick–Wocjan Unitary Averaging |

### Spectral Preorders, Vertex Contractions, and Normalized Laplacian Interlacing

`PaperLib.Combinatorics.SpectralGraph.NormalizedContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NormalizedContraction.lean) · 37 public theorems · 7 definitions · 974 lines

This module develops spectral shift preorders and multiplicity stability for real Hermitian matrices together with vertex-contraction interlacing for the normalized graph Laplacian `SimpleGraph.normLapMatrix`.

**Main declarations**

- **Matrix (`Matrix`)**: `Matrix.SpectralLe`, `Matrix.spectralLe_def`, `Matrix.spectralLe_iff`, `Matrix.SpectralLe.refl`, `Matrix.SpectralLe.trans`, `Matrix.SpectralLe.mono_shift`, `Matrix.SpectralLe.reindex`, `Matrix.interlaces_iff_spectralLe`, `Matrix.SpectralLe.count_le_count_of_interlacing`, `Matrix.eq_sum_nsmul_of_spectral_bracketing`, `Matrix.eq_trace_sub_sum_of_one_missing`.
- **SimpleGraph contraction (`SimpleGraph`)**: `SimpleGraph.contractVertices`, `SimpleGraph.contractVertices_def`, `SimpleGraph.contractVertices_adj`, `SimpleGraph.instDecidableRelContractVerticesAdj`, `SimpleGraph.Quotient.mk_contractVertices_adj`, `SimpleGraph.IsSimpleContraction`, `SimpleGraph.isSimpleContraction_def`, `SimpleGraph.isSimpleContraction_iff`, `SimpleGraph.IsSimpleContraction.edgeSetEquiv`, `SimpleGraph.IsSimpleContraction.card_edgeFinset_contractVertices`, `SimpleGraph.IsSimpleContraction.degree_contractVertices`, `SimpleGraph.IsSimpleContraction.degree_pos_contractVertices`, `SimpleGraph.contractionPullbackLM`, `SimpleGraph.IsSimpleContraction.dotProduct_contractionPullbackLM`, `SimpleGraph.contractionPullbackLM_div_sqrt_degree`, `SimpleGraph.contractionPullbackLM_sub_of_adj`, `SimpleGraph.IsSimpleContraction.dotProduct_normLapMatrix_mulVec_contractionPullbackLM`, `SimpleGraph.IsSimpleContraction.contractionPullbackLM_injective`, `SimpleGraph.IsSimpleContraction.interlaces_of_dotProduct_eq`, `SimpleGraph.IsSimpleContraction.interlaces_normLapMatrix`.
- **Witnesses**: `SimpleGraph.pathFourContractSetoid`, `SimpleGraph.isSimpleContraction_pathGraph_four`, `SimpleGraph.interlaces_normLapMatrix_pathGraph_four_contractVertices`, `SimpleGraph.diamondSetoid`, `SimpleGraph.forall_degree_pos_diamondGraph`, `SimpleGraph.diamondSetoid_not_adj`, `SimpleGraph.not_isSimpleContraction_diamondGraph`, `SimpleGraph.not_interlaces_normLapMatrix_diamondGraph`.

**Literature-linked results**

- *theorem, close match* — Cauchy interlacing and spectral bracketing theorems for normalized graph Laplacians under simple vertex contractions. (37 declarations; Chung 1997; Haemers 1995; Bauer & Jost 2013)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Haemers 1995](https://doi.org/10.1016/0024-3795(95)00199-2), *Interlacing eigenvalues and graphs*; [Bauer & Jost 2013](https://doi.org/10.4310/cag.2013.v21.n4.a2), *Bipartite and neighborhood graphs and the spectrum of the normalized graph Laplace operator*


### The Normalized Graph Laplacian

`PaperLib.Combinatorics.SpectralGraph.NormalizedLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NormalizedLaplacian.lean) · 52 public theorems · 3 definitions · 720 lines

Flags: 2 formalization caveats

This module develops Fan Chung's normalized Laplacian matrix `SimpleGraph.normLapMatrix` of a finite simple graph with the Moore–Penrose diagonal convention at isolated vertices, together with the degree square-root scaling matrices `SimpleGraph.sqrtDegMatrix` and `SimpleGraph.invSqrtDegMatrix`, unconditional algebraic factorizations connecting the normalized and combinatorial Laplacians, edge-sum quadratic-form identities, positive semidefiniteness, the universal spectral enclosure `[0, 2]`, isomorphism invariance, and concrete sharpness witnesses.

**Main declarations**

- **Degree square-root scaling matrices**: `SimpleGraph.sqrtDegMatrix`, `SimpleGraph.sqrtDegMatrix_def`, `SimpleGraph.invSqrtDegMatrix`, `SimpleGraph.invSqrtDegMatrix_def`, `SimpleGraph.sqrtDegMatrix_mul_invSqrtDegMatrix`, `SimpleGraph.invSqrtDegMatrix_mul_sqrtDegMatrix`.
- **Normalized Laplacian definition and symmetry**: `SimpleGraph.normLapMatrix`, `SimpleGraph.normLapMatrix_def`, `SimpleGraph.normLapMatrix_apply_self`, `SimpleGraph.normLapMatrix_apply_self_of_degree_eq_zero`, `SimpleGraph.normLapMatrix_apply_self_of_degree_pos`, `SimpleGraph.normLapMatrix_apply_of_adj`, `SimpleGraph.normLapMatrix_apply_of_adj_eq_inv_mul`, `SimpleGraph.normLapMatrix_apply_of_ne_not_adj`, `SimpleGraph.normLapMatrix_bot`, `SimpleGraph.isSymm_normLapMatrix`, `SimpleGraph.isHermitian_normLapMatrix`.
- **Unconditional factorizations and nullspace**: `SimpleGraph.normLapMatrix_eq_invSqrtDegMatrix_mul_lapMatrix_mul`, `SimpleGraph.sqrtDegMatrix_mul_normLapMatrix_mul_sqrtDegMatrix_eq_lapMatrix`, `SimpleGraph.normLapMatrix_mulVec_sqrtDeg_eq_zero`, `SimpleGraph.dotProduct_normLapMatrix_mulVec_sqrtDeg`.
- **Quadratic forms and spectral enclosure `[0, 2]`**: `SimpleGraph.dotProduct_lapMatrix_mulVec_eq_half_sum`, `SimpleGraph.dotProduct_lapMatrix_mulVec_eq_sum_edgeFinset`, `SimpleGraph.dotProduct_normLapMatrix_mulVec_eq_half_sum`, `SimpleGraph.dotProduct_normLapMatrix_mulVec_eq_sum_edgeFinset`, `SimpleGraph.posSemidef_normLapMatrix`, `SimpleGraph.dotProduct_normLapMatrix_mulVec_eq_zero_iff`, `SimpleGraph.normLapMatrix_mulVec_eq_zero_iff`, `SimpleGraph.dotProduct_normLapMatrix_mulVec_le_two_mul`, `SimpleGraph.eigenvalues₀_normLapMatrix_nonneg`, `SimpleGraph.eigenvalues₀_normLapMatrix_le_two`, `SimpleGraph.trace_normLapMatrix`.
- **Isomorphism invariance**: `SimpleGraph.Iso.normLapMatrix_reindex`, `SimpleGraph.Iso.charpoly_normLapMatrix_eq`, `SimpleGraph.Iso.eigenvalues₀_normLapMatrix_eq`.
- **Concrete witnesses**: `SimpleGraph.normLapMatrix_bot_fin_one`, `SimpleGraph.exists_normLapMatrix_eq_zero_fin_one`, `SimpleGraph.normLapMatrix_top_fin_two`, `SimpleGraph.normLapMatrix_top_fin_two_mulVec_one`, `SimpleGraph.normLapMatrix_top_fin_two_mulVec_alt`, `SimpleGraph.eigenvalues₀_normLapMatrix_top_fin_two_zero`, `SimpleGraph.eigenvalues₀_normLapMatrix_top_fin_two_one`, `SimpleGraph.normLapMatrix_top_fin_two_ne_zero`.

**Literature-linked results**

- *theorem, close match* — Positive semidefiniteness, Dirichlet quadratic-form identities, trace formulas, and spectral containment in [0, 2] for normalized graph Laplacians. (52 declarations; Chung 1997; Chen & Zhang 2006; Bauer & Jost 2013)

**Sources**: [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Chen & Zhang 2006](https://doi.org/10.1016/j.dam.2006.09.008), *Resistance distance and the normalized Laplacian spectrum*; [Bauer & Jost 2013](https://doi.org/10.4310/cag.2013.v21.n4.a2), *Bipartite and neighborhood graphs and the spectrum of the normalized graph Laplace operator*


### Normalized Laplacian Spectrum, Random-Walk Conjugation, Chung's Bounds, and Bipartite Rigidity

`PaperLib.Combinatorics.SpectralGraph.NormalizedLaplacianSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NormalizedLaplacianSpectrum.lean) · 41 public theorems · 4 definitions · 1,402 lines

Flags: 1 formalization caveat

This module develops the spectral theory of Fan Chung's normalized graph Laplacian `SimpleGraph.normLapMatrix` (with the Moore–Penrose convention at isolated vertices) and the random-walk normalized Laplace operator `SimpleGraph.rwNormLap` on finite simple graphs, following Fan Chung, *Spectral Graph Theory* (AMS, 1997, Chapter 1, Lemma 1.7) and Bauer–Jost (2013):

1. **Ascending spectrum (`SimpleGraph.ascNormLapEigenvalue`)**: monotone nondecreasing enumeration in `[0, 2]`, isomorphism invariance, orthonormal-basis uniqueness, and eigenvector range.
2. **Random-walk normalized Laplacian (`SimpleGraph.rwNormLap`)**: unconditional intertwining `D^{1/2} (Δ f) = ℒ (D^{1/2} f)` and spectral equivalence under positive degrees.
3. **Trace and nullspace**: sum of eigenvalues equal to the count of non-isolated vertices, orthogonal connected-component basis of `ker ℒ(G)` giving `dim ker ℒ(G) = #{i | λᵢ = 0} = Fintype.card G.ConnectedComponent`, `λ₀ = 0`, `0 < λ₁ ↔ G.Connected`, and cospectral invariance.
4. **Complete-graph spectrum and Chung's bounds**: `ℒ(Kₙ) = (n / (n - 1)) • Matrix.centeringProj V`, spectrum `(0, n/(n-1), …, n/(n-1))`, `λ₁ ≤ 1` when `G ≠ ⊤`, and `λ₁ ≤ n / (n - 1)` with connected equality rigidity `G = ⊤`.
5. **Dual quadratic form and bipartiteness**: edge-sum identity for `2 (y ⬝ᵥ y) - y ⬝ᵥ (ℒ y)` under positive degrees and `λ_{n-1} = 2 ↔ G.IsBipartite` for connected nontrivial graphs.
6. **Regular bridge, component union, and witnesses**: `ℒ = 1 - d⁻¹ • A` for `d`-regular graphs (`0 < d`), componentwise spectrum decomposition, and order-3 witnesses on `K₃` and `pathGraph 3`.

**Main declarations**

- **Ascending spectrum**: `SimpleGraph.ascNormLapEigenvalue`, `SimpleGraph.ascNormLapEigenvalue_def`, `SimpleGraph.ascNormLapEigenvalue_apply`, `SimpleGraph.ascNormLapEigenvalue_mono`, `SimpleGraph.ascNormLapEigenvalue_nonneg`, `SimpleGraph.ascNormLapEigenvalue_le_two`, `SimpleGraph.Iso.ascNormLapEigenvalue_eq`, `SimpleGraph.ascNormLapEigenvalue_eq_of_orthonormalBasis`, `SimpleGraph.mem_range_ascNormLapEigenvalue_iff`.
- **Random-walk operator**: `SimpleGraph.rwNormLap`, `SimpleGraph.rwNormLap_def`, `SimpleGraph.rwNormLap_apply`, `SimpleGraph.rwNormLap_apply_of_degree_pos`, `SimpleGraph.rwNormLap_apply_of_degree_eq_zero`, `SimpleGraph.sqrtDegMatrix_mulVec_rwNormLap`, `SimpleGraph.rwNormLap_eq_smul_iff_normLapMatrix`, `SimpleGraph.mem_range_ascNormLapEigenvalue_iff_exists_rwNormLap`.
- **Trace and kernel**: `SimpleGraph.sum_ascNormLapEigenvalue`, `SimpleGraph.sum_ascNormLapEigenvalue_of_degree_pos`, `SimpleGraph.Connected.sum_ascNormLapEigenvalue`, `SimpleGraph.ascNormLapEigenvalue_zero`, `SimpleGraph.finrank_ker_toLin'_normLapMatrix`, `SimpleGraph.card_ascNormLapEigenvalue_eq_zero`, `SimpleGraph.ascNormLapEigenvalue_one_pos_iff_connected`, `SimpleGraph.connected_of_charpoly_normLapMatrix_eq`.
- **Complete graph and Chung's bounds**: `SimpleGraph.normLapMatrix_top`, `SimpleGraph.ascNormLapEigenvalue_top_of_ne_zero`, `SimpleGraph.ascNormLapEigenvalue_one_le_one_of_ne_top`, `SimpleGraph.Connected.ascNormLapEigenvalue_one_le`, `SimpleGraph.Connected.ascNormLapEigenvalue_one_eq_div_iff_eq_top`, `SimpleGraph.Connected.forall_ascNormLapEigenvalue_eq_div_iff_eq_top`.
- **Dual form, regular bridge, components, and witnesses**: `SimpleGraph.two_mul_dotProduct_sub_normLapMatrix_mulVec`, `SimpleGraph.two_mul_dotProduct_sub_normLapMatrix_mulVec_eq_sum_edgeFinset`, `SimpleGraph.Connected.ascNormLapEigenvalue_last_eq_two_iff_isBipartite`, `SimpleGraph.IsRegularOfDegree.normLapMatrix_eq`, `SimpleGraph.IsRegularOfDegree.mem_range_ascNormLapEigenvalue_iff_charpoly`, `SimpleGraph.mem_range_ascNormLapEigenvalue_iff_exists_connectedComponent`, `SimpleGraph.ascNormLapEigenvalue_top_fin_three_zero`, `SimpleGraph.ascNormLapEigenvalue_top_fin_three_one`, `SimpleGraph.ascNormLapEigenvalue_top_fin_three_two`, `SimpleGraph.ascNormLapEigenvalue_pathGraph_three_zero`, `SimpleGraph.ascNormLapEigenvalue_pathGraph_three_one`, `SimpleGraph.ascNormLapEigenvalue_pathGraph_three_two`.

**Literature-linked results**

- *theorem, close match* — Random-walk similarity conjugation, Fan Chung's eigenvalue sum and upper bounds, and bipartite characterization of normalized eigenvalue 2. (41 declarations; Chung 1997; Bauer & Jost 2013; Chen & Zhang 2006; Sun & Das 2020)

**Sources**: [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Bauer & Jost 2013](https://doi.org/10.4310/cag.2013.v21.n4.a2), *Bipartite and neighborhood graphs and the spectrum of the normalized graph Laplace operator*; [Chen & Zhang 2006](https://doi.org/10.1016/j.dam.2006.09.008), *Resistance distance and the normalized Laplacian spectrum*; [Sun & Das 2020](https://doi.org/10.1016/j.dam.2020.03.041), *Normalized Laplacian spectrum of complete multipartite graphs*


### The Normalized Signless Laplacian and Bipartite Gauge Symmetry

`PaperLib.Combinatorics.SpectralGraph.NormalizedSignlessLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NormalizedSignlessLaplacian.lean) · 65 public theorems · 2 definitions · 982 lines

Flags: 1 formalization caveat

This module develops Fan Chung's normalized signless Laplacian `SimpleGraph.normSignlessLapMatrix` (`Q̃(G) = D^{-1/2} Q(G) D^{-1/2}`) with the Moore–Penrose convention at isolated vertices, congruence factorizations with `SimpleGraph.signlessLapMatrix`, quadratic forms, positive semidefiniteness, the `[0, 2]` spectral enclosure, the complement identity with `normLapMatrix` (`ℒ(G)`), nullspace dimension and component counts, bipartite gauge symmetry (`D_s ℒ(G) D_s = Q̃(G)`), isomorphism invariance, and `[Nontrivial]` and sharpness witnesses.

**Main declarations**

- **Matrix, factorizations & quadratic forms**: `normSignlessLapMatrix`, `normSignlessLapMatrix_def`, `normSignlessLapMatrix_apply_{self,of_adj,of_ne_not_adj}`, `normSignlessLapMatrix_bot`, `normSignlessLapMatrix_nonneg`, `is{Symm,Hermitian}_normSignlessLapMatrix`, `trace_normSignlessLapMatrix`, congruence factorizations with `signlessLapMatrix ℝ`, `normSignlessLapMatrix_mulVec_sqrtDeg_eq_two_smul`, `dotProduct_normSignlessLapMatrix_mulVec_sqrtDeg`, `dotProduct_normSignlessLapMatrix_mulVec_eq_{half_sum,sum_edgeFinset,zero_iff}`, `posSemidef_normSignlessLapMatrix`, `normSignlessLapMatrix_mulVec_eq_zero_iff`, `dotProduct_normSignlessLapMatrix_mulVec_le_two_mul`, `[0, 2]` eigenvalue bounds (`eigenvalues₀_*`, `eigenvaluesInc_*`), `normLapMatrix_add_normSignlessLapMatrix`, `normSignlessLapMatrix_eq_two_smul_one_sub_normLapMatrix`, `eigenvaluesInc_normSignlessLapMatrix_eq_two_sub_rev`.
- **Nullspace, connectivity, bipartite gauge & witnesses**: `finrank_ker_toLin'_normLapMatrix_eq_card_connectedComponent`, `count_zero_eigenvaluesInc_normLapMatrix_eq_{card_connectedComponent,one_iff_connected}`, `zero_mem_range_eigenvaluesInc_normLapMatrix`, `eigenvaluesInc_zero_normLapMatrix_eq_zero`, `two_mem_range_eigenvaluesInc_normSignlessLapMatrix{_iff_ne_bot,}`, `eigenvaluesInc_last_normSignlessLapMatrix_eq_two`, `IsBipartite.*`, `Connected.*`, `Iso.*`, and `Fin 1`/`2`/`3` witnesses.

**Literature-linked results**

- *theorem, close match* — Bipartite sign-gauge conjugation between normalized Laplacians and normalized signless Laplacians, establishing spectral bounds and bipartiteness criteria. (65 declarations; Chung 1997; Cvetkovic & Simic 2009; Cvetković & Simić 2009; Cvetković & Simić 2010)

**Sources**: [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Cvetkovic & Simic 2009](https://doi.org/10.2298/pim0999019c), *Towards a spectral theory of graphs based on the signless Laplacian, I*; [Cvetković & Simić 2009](https://doi.org/10.1016/j.laa.2009.05.020), *Towards a spectral theory of graphs based on the signless Laplacian, II*; [Cvetković & Simić 2010](https://doi.org/10.2298/aadm1000001c), *Towards a spectral theory of graphs based on the signless Laplacian, III*


### Normalized Spectra of Simple Contractions, Pendant Graphs, and 1-Subdivisions

`PaperLib.Combinatorics.SpectralGraph.NormalizedSubdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/NormalizedSubdivision.lean) · 65 public theorems · 3 definitions · 1,488 lines

Spectral contraction, auxiliary-graph, and `1`-subdivision tools for Fan Chung's normalized Laplacian `SimpleGraph.normLapMatrix` (`ℒ(G)`) and normalized signless Laplacian `SimpleGraph.normSignlessLapMatrix` (`Q̃(G)`): block Schur identity & root shifts (`Matrix`), signless contraction interlacing & `2 - λ` reflection, Randi\'{c} bridges & auxiliary spectra (`K_r`, `K_{p,q}`, $\widehat{K}_r$), map-indexed pendant attachment `SimpleGraph.attachPendantsBy` (distinct from `SimpleGraph.attachPendants` in `PendantPruning`) & `pendantCompleteBipartite`, `1`-subdivision spectra & isospectrality transfer, and concrete witnesses.

**Main declarations**

- Matrix block Schur & shifts (`pow_card_mul_det_fromBlocks_scalar`, `charpoly_one_add`, `charpoly_one_sub`, `IsHermitian.multiset_ofFn_eigenvaluesInc_eq_roots_charpoly`, `IsHermitian.roots_charpoly_one_add`, `IsHermitian.roots_charpoly_one_sub`).
- Contractions & reflections (`dotProduct_normSignlessLapMatrix_mulVec_contractionPullbackLM`, `interlaces_normSignlessLapMatrix`, `spectralLe_normLapMatrix*`, `spectralLe_normSignlessLapMatrix*`, `roots_charpoly_normSignlessLapMatrix_eq_map_two_sub`).
- Randi\'{c} bridges & auxiliary spectra (`normLapMatrix_eq_one_sub_weightedAdjMatrix_randicWeight`, `normSignlessLapMatrix_eq_one_add_weightedAdjMatrix_randicWeight`, `charpoly_*_top`, `roots_*_top`, `charpoly_*_completeBipartiteFin`, `roots_*_completeBipartiteFin`, `charpoly_*_corona_top_bot`, `roots_*_corona_top_bot`).
- Pendants & `1`-subdivisions (`attachPendantsBy`, `pendantCompleteBipartite`, `charpoly_*_pendantCompleteBipartite`, `roots_*_pendantCompleteBipartite`, `degree_oneSubdivision_inl`/`inr`, `X_pow_card_mul_charpoly_weightedAdjMatrix_oneSubdivision`, `roots_charpoly_*_oneSubdivision*`, `charpoly_*_oneSubdivision_eq`, concrete witnesses).

**Literature-linked results**

- *theorem, close match* — Normalized Laplacian spectral transformations for simple vertex contractions, pendant attachments, and 1-subdivisions of graphs. (65 declarations; Chung 1997; Bauer & Jost 2013; Chen & Zhang 2006)

**Sources**: [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Bauer & Jost 2013](https://doi.org/10.4310/cag.2013.v21.n4.a2), *Bipartite and neighborhood graphs and the spectrum of the normalized graph Laplace operator*; [Chen & Zhang 2006](https://doi.org/10.1016/j.dam.2006.09.008), *Resistance distance and the normalized Laplacian spectrum*


### Nosal's Spectral Theorem and Nosal Graphs

`PaperLib.Combinatorics.SpectralGraph.Nosal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/Nosal.lean) · 22 public theorems · 1 definitions · 424 lines

This module establishes spectral monotonicity under injective graph homomorphisms and induced subgraphs, proves Nosal's (1970) spectral bound `ρ(G)^2 ≤ |E(G)|` for triangle-free finite simple graphs, and introduces the `SimpleGraph.IsNosal` predicate (`√|E(G)| < ρ(G)`) with its full API and `[Nontrivial]` non-vacuity and sharpness witnesses.

**Main declarations**

- **Injective homomorphism & induced subgraph monotonicity**: `SimpleGraph.Hom.adjSpectralRadius_le_of_injective`, `SimpleGraph.adjSpectralRadius_induce_le`, `SimpleGraph.two_le_adjSpectralRadius_of_not_cliqueFree_three`, `SimpleGraph.three_le_card_of_not_cliqueFree_three`, `SimpleGraph.three_le_card_edgeFinset_of_not_cliqueFree_three`.
- **Nosal's spectral theorem**: `SimpleGraph.CliqueFree.adjSpectralRadius_sq_le_card_edgeFinset`, `SimpleGraph.CliqueFree.adjSpectralRadius_le_sqrt_card_edgeFinset`.
- **Nosal graphs (`SimpleGraph.IsNosal`) & witnesses**: `SimpleGraph.IsNosal`, `SimpleGraph.isNosal_def`, `SimpleGraph.isNosal_congr`, `SimpleGraph.isNosal_iff_card_edgeFinset_lt_sq`, `SimpleGraph.Iso.isNosal_iff`, `SimpleGraph.IsNosal.not_cliqueFree_three`, `SimpleGraph.IsNosal.two_le_adjSpectralRadius`, `SimpleGraph.IsNosal.three_le_card`, `SimpleGraph.IsNosal.three_le_card_edgeFinset`, `SimpleGraph.IsNosal.nonempty`, `SimpleGraph.not_isNosal_bot`, `SimpleGraph.not_isNosal_of_cliqueFree_three`, `SimpleGraph.not_isNosal_completeBipartiteGraph`, `SimpleGraph.isNosal_completeGraph_fin_three`, `SimpleGraph.not_isNosal_pathGraph_three`, `SimpleGraph.not_isNosal_completeBipartiteGraph_fin_one`.

**Literature-linked results**

- *theorem, close match* — Adjacency spectral monotonicity under injective graph homomorphisms, proof of Nosal's triangle-free spectral radius inequality, and equality characterization. (22 declarations; Tait & Tobin 2017; Nikiforov 2006; He, Jin & Zhang 2011; Stevanovic & Hansen 2008)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Tait & Tobin 2017](https://doi.org/10.1016/j.jctb.2017.04.006), *Three conjectures in extremal spectral graph theory*; [Haemers 1995](https://doi.org/10.1016/0024-3795(95)00199-2), *Interlacing eigenvalues and graphs*; [Nikiforov 2006](https://doi.org/10.1016/j.laa.2006.02.003), *Walks and the spectral radius of graphs*; [He, Jin & Zhang 2011](https://doi.org/10.1016/j.laa.2011.10.008), *Sharp bounds for the signless Laplacian spectral radius in terms of clique number*; [Stevanovic & Hansen 2008](https://doi.org/10.13001/1081-3810.1253), *The minimum spectral radius of graphs with a given clique number*


### Unoriented Cycle Counts, Odd-Girth Moments, and Triangle Traces

`PaperLib.Combinatorics.SpectralGraph.OddCycleMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/OddCycleMoments.lean) · 45 public theorems · 2 definitions · 850 lines

This module bridges unoriented simple cycles (`SimpleGraph.SimpleCycle`), odd girth (`SimpleGraph.eoddGirth`, `SimpleGraph.oddGirth`), triangle counts (`SimpleGraph.triangleCount`), and adjacency spectral moments `tr(A(G)^k) = ∑ i, λ_i(G)^k` on finite simple graphs.

**Main declarations**

- **Unoriented $k$-cycle finsets, counts, and triangle bridge**: `SimpleGraph.cyclesOfLength`, `SimpleGraph.cyclesOfLength_def`, `SimpleGraph.mem_cyclesOfLength`, `SimpleGraph.cycleCount`, `SimpleGraph.cycleCount_def`, `SimpleGraph.cyclesOfLength_eq_empty_of_lt_three`, `SimpleGraph.cycleCount_eq_zero_of_lt_three`, `SimpleGraph.cyclesOfLength_eq_empty_of_card_lt`, `SimpleGraph.cycleCount_eq_zero_of_isBipartite_of_odd`, `SimpleGraph.cycleCount_eq_zero_of_odd_lt_eoddGirth`, `SimpleGraph.cycleCount_eq_zero_of_odd_lt_oddGirth`, `SimpleGraph.cycleCount_oddGirth_pos`, `SimpleGraph.Iso.cycleCount_eq`, `SimpleGraph.cycleCount_three_eq_card_cliqueFinset_three`, `SimpleGraph.cycleCount_three_eq_triangleCount`.
- **Spectral moment and closed-walk trace formulas**: `SimpleGraph.trace_adjMatrix_pow_eq_sum_adjEigenvalues_pow`, `SimpleGraph.trace_adjMatrix_pow_eq_card_closedWalks`, `SimpleGraph.trace_adjMatrix_pow_eq_zero_of_odd_of_isBipartite`, `SimpleGraph.sum_adjEigenvalues_pow_eq_zero_of_odd_of_isBipartite`, `SimpleGraph.trace_adjMatrix_pow_eq_zero_of_odd_lt_eoddGirth`, `SimpleGraph.sum_adjEigenvalues_pow_eq_zero_of_odd_lt_eoddGirth`, `SimpleGraph.trace_adjMatrix_pow_eq_zero_of_odd_lt_oddGirth`, `SimpleGraph.sum_adjEigenvalues_pow_eq_zero_of_odd_lt_oddGirth`.
- **Shortest odd closed walks, dihedral fibers, odd-girth moments, and triangle trace `(P1)`**: `SimpleGraph.Walk.isCycle_of_odd_length_eq_eoddGirth`, `SimpleGraph.Walk.isCycle_of_odd_length_eq_oddGirth`, `SimpleGraph.Walk.isCycle_of_length_eq_three`, `SimpleGraph.card_cycleWalkFiber`, `SimpleGraph.card_isCycle_closedWalks_eq_two_mul`, `SimpleGraph.sum_card_closedWalks_eq_two_mul_cycleCount_of_forall_isCycle`, `SimpleGraph.sum_card_closedWalks_oddGirth`, `SimpleGraph.trace_adjMatrix_pow_oddGirth`, `SimpleGraph.sum_adjEigenvalues_pow_oddGirth`, `SimpleGraph.sum_card_closedWalks_three_eq_six_mul_triangleCount`, `SimpleGraph.trace_adjMatrix_cube_eq_six_mul_cycleCount`, `SimpleGraph.trace_adjMatrix_cube_eq_six_mul_triangleCount`, `SimpleGraph.sum_adjEigenvalues_cube_eq_six_mul_triangleCount`.
- **Concrete `[Nontrivial]` witnesses**: `SimpleGraph.triangleCount_completeGraph_fin_three`, `SimpleGraph.cycleCount_three_completeGraph_fin_three`, `SimpleGraph.trace_adjMatrix_cube_completeGraph_fin_three`, `SimpleGraph.cycleCount_three_cycleGraph_five`, `SimpleGraph.triangleCount_cycleGraph_five`, `SimpleGraph.cycleCount_five_cycleGraph_five`, `SimpleGraph.trace_adjMatrix_cube_cycleGraph_five`, `SimpleGraph.trace_adjMatrix_pow_five_cycleGraph_five`, `SimpleGraph.triangleCount_cycleGraph_four`, `SimpleGraph.trace_adjMatrix_cube_cycleGraph_four`, `SimpleGraph.trace_adjMatrix_pow_odd_cycleGraph_four`.

**Literature-linked results**

- *theorem, close match* — Trace formulas equating moments of adjacency eigenvalues to closed walk and triangle counts together with odd-girth vanishing criteria. (45 declarations; Li, Sun & Yu 2021; Nikiforov 2006; Margulis 1982)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Li, Sun & Yu 2021](https://doi.org/10.1016/j.disc.2021.112633), *Adjacency eigenvalues of graphs without short odd cycles*; [Nikiforov 2006](https://doi.org/10.1016/j.laa.2006.02.003), *Walks and the spectral radius of graphs*; [Margulis 1982](https://doi.org/10.1007/bf02579283), *Explicit constructions of graphs without short cycles and low density codes*


### Exact Lovász Theta Number and Shannon Capacity Bound for Odd Cycles

`PaperLib.Combinatorics.SpectralGraph.OddCycleTheta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/OddCycleTheta.lean) · 17 public theorems · 3 definitions · 571 lines

This module proves Lovász's closed-form formula for the Lovász $\vartheta$-number of every odd cycle `cycleGraph (2 * k + 1)` (`1 ≤ k`), together with the resulting upper bound on Shannon zero-error capacity and concrete small-cycle specializations:

1. **Dual semidefinite certificate (`oddCycleDualMatrix`)**: The explicit circulant dual matrix supported on the diagonal and adjacent pairs of `cycleGraph (2 * k + 1)` satisfies `oddCycleDualMatrix k - J ⪰ 0` via expansion in the real discrete Fourier basis `cycleFourierBasis (2 * k + 1)`, establishing `lovaszTheta_cycleGraph_odd_le`.
2. **Primal three-dimensional Gram matrix (`oddCyclePrimalVec`, `oddCyclePrimalMatrix`)**: The three-dimensional harmonic unit-vector embedding at frequency `k` yields a normalized Gram matrix belonging to `(cycleGraph (2 * k + 1)).lovaszThetaSet` whose entry sum matches the dual bound, establishing `lovaszTheta_cycleGraph_odd_ge`.
3. **Exact Lovász $\vartheta$-formula and Shannon capacity bound**: Combining primal attainment and dual certification yields `lovaszTheta_cycleGraph_odd` and `shannonCapacity_cycleGraph_odd_le` for all `1 ≤ k`, together with concrete sanity witnesses on `cycleGraph 3` and `cycleGraph 5`.

**Main declarations**

- `SimpleGraph.oddCycleDualMatrix`, `SimpleGraph.oddCycleDualMatrix_def`, `SimpleGraph.oddCycleDualMatrix_apply`, `SimpleGraph.isSymm_oddCycleDualMatrix`, `SimpleGraph.posSemidef_oddCycleDualMatrix_sub_allOnes`, `SimpleGraph.lovaszTheta_cycleGraph_odd_le`.
- `SimpleGraph.oddCyclePrimalVec`, `SimpleGraph.oddCyclePrimalVec_def`, `SimpleGraph.oddCyclePrimalVec_apply`, `SimpleGraph.oddCyclePrimalMatrix`, `SimpleGraph.oddCyclePrimalMatrix_def`, `SimpleGraph.oddCyclePrimalMatrix_apply`, `SimpleGraph.oddCyclePrimalMatrix_mem_lovaszThetaSet`, `SimpleGraph.sum_oddCyclePrimalMatrix`, `SimpleGraph.lovaszTheta_cycleGraph_odd_ge`.
- `SimpleGraph.lovaszTheta_cycleGraph_odd`, `SimpleGraph.shannonCapacity_cycleGraph_odd_le`.
- `SimpleGraph.lovaszTheta_cycleGraph_three`, `SimpleGraph.shannonCapacity_cycleGraph_three`, `SimpleGraph.lovaszTheta_cycleGraph_five_eq_odd_formula`.

**Literature-linked results**

- *theorem, close match* — Proof of Lovász's exact formula for the Lovász theta number of every odd cycle and resulting Shannon capacity upper bounds for C_5 and higher odd cycles. (17 declarations; Lovász 1979; Chung 1997)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Lovász 2007](https://doi.org/10.1090/chel/361), *Combinatorial Problems and Exercises*; [Lovász 1979](https://doi.org/10.1109/tit.1979.1055985), *On the Shannon capacity of a graph*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*


### Oppenheim's Trickle-Down Spectral Expansion Theorem

`PaperLib.Combinatorics.SpectralGraph.OppenheimTrickleDown` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/OppenheimTrickleDown.lean) · 13 public theorems · 2 definitions · 1,039 lines

This module develops spectral bounds for higher-order random walks on finite weighted pure `d`-dimensional simplicial complexes, the symmetrized transition matrix of the non-lazy upper walk, Garland's quadratic-form upper-walk inequality, and Oppenheim's single-step and iterated trickle-down theorems.

**Main definitions**

- `WeightedPureComplex.HasSpectralBound`: variational spectral bound `λ₂(M) ≤ γ` on mean-zero functions.
- `WeightedPureComplex.symmUpperWalkMatrix`: symmetrized transition matrix `D^{1/2} N_r D^{-1/2}` of the non-lazy upper walk `N_r`.

**Main results**

- `WeightedPureComplex.garland_upperWalk_bound`: local-to-global quadratic form bound for `N_r`.
- `oppenheim_trickle_down`: Oppenheim's single-step trickle-down theorem `γ ↦ γ / (1 - γ)`.
- `oppenheim_trickle_down_iterated`: iterated trickle-down descent across all codimensions.

**Sources**: [Oppenheim 2018](https://doi.org/10.1007/s00454-017-9948-x), *Local Spectral Expansion Approach to High Dimensional Expanders Part I: Descent of Spectral Gaps*


### Orthogonal Switching, Regular Orthogonal Matrices, and Real Cospectrality

`PaperLib.Combinatorics.SpectralGraph.OrthogonalSwitching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/OrthogonalSwitching.lean) · 125 public theorems · 33 definitions · 1,486 lines

Matrix-theoretic and graph-theoretic foundations of orthogonal graph switching on `SimpleGraph`:

1. **Real cospectrality (`SimpleGraph.AreRCospectral`)**: equivalence relation, isomorphism and complement invariance, orthogonal conjugation (`areRCospectral_of_mul_eq_of_allOnes`), and generalized cospectrality.
2. **Regular orthogonal matrices & integral columns**: `Matrix.IsRegularOrthogonal` (`s ^ 2 = 1`, column sums, `Qᵀ J Q = J`), `Matrix.HasNoIntegralCols` (`Q ↔ Qᵀ`, block-identity trap `not_hasNoIntegralCols_fromBlocks_one`), and `Matrix.AreMatrixEquivalent`.
3. **Respecting vectors & switching graphs**: `Matrix.IsBinaryVec`, `Matrix.IsRespectingVec`, `Matrix.respectingVecs` (`binaryVecEquivBool`, `ratRespectingBools`, `respectingVecsEquivOfPerm`), `Matrix.switchedAdjMatrix`, `Matrix.IsSwitchingGraph`, `Matrix.isRatSwitchingGraph`, complement closure, and `isAdjMatrix_iff_isZeroOneMatrix`.
4. **Host `Q`-switching, `autQ`, and distinguishing**: `SimpleGraph.HasQSwitchingTuple`, `HasQSwitchingSet`, `HasQGammaSwitchingTuple`, `switchingMatrix`, `qSwitch`, cospectrality / `ℝ`-cospectrality / generalized cospectrality, transpose inversion, complement switching, `permVecAct`, `respectingVecsStab`, `autQ`, `IsDistinguishing`, `IsSwitchingDistinguishing`, and mate criterion (`isSwitchingDistinguishing_of_exists_cospectralMate_qSwitch`).
5. **GM₄ and sharpness witnesses**: `Matrix.qGM4`, genuine generalized cospectral mate `SimpleGraph.gm4MateGraph` (`C₆ ⊔ K₁` → `S(K₁,₃)`), `Matrix.nonRegularOrth`, and `Matrix.qReg3x3` sharpness witnesses failing `IsDistinguishing` and `IsSwitchingDistinguishing`.

**Public declarations** (extracted from source; the module docstring lists none)

`AreRCospectral`, `AreRCospectral.refl`, `AreRCospectral.symm`, `AreRCospectral.trans`, `Iso.areRCospectral`, `AreRCospectral.areCospectral`, `AreRCospectral.card_eq`, `AreRCospectral.compl`, `areRCospectral_compl_iff`, `AreRCospectral.areGeneralizedCospectral`, `areRCospectral_of_mul_eq_of_allOnes`, `IsRegularOrthogonal`, `IsRegularOrthogonal.mem_orthogonalGroup`, `IsRegularOrthogonal.sq_eq_one`, `IsRegularOrthogonal.sum_col_eq`, `IsRegularOrthogonal.transpose`, `IsRegularOrthogonal.transpose_mul_allOnes_mul`, `IsRegularOrthogonal.mul_allOnes_mul_transpose`, `isRegularOrthogonal_one`, `IsRegularOrthogonal.mul`, `isRegularOrthogonal_permMatrix`, `HasNoIntegralCols`, `hasNoIntegralCols_iff_transpose`, `not_hasNoIntegralCols_fromBlocks_one`, `AreMatrixEquivalent`, `AreMatrixEquivalent.refl`, `AreMatrixEquivalent.symm`, `AreMatrixEquivalent.trans`, `AreMatrixEquivalent.mem_orthogonalGroup_iff`, `AreMatrixEquivalent.isRegularOrthogonal_iff`, `AreMatrixEquivalent.hasNoIntegralCols_iff`, `IsBinaryVec`, `isBinaryVec_zero`, `isBinaryVec_one`, `IsBinaryVec.one_sub`, `binaryVecEquivBool`, `IsRespectingVec`, `respectingVecs`, `zero_mem_respectingVecs`, `ones_mem_respectingVecs_iff` …

**Literature-linked results**

- *theorem, close match* — Cospectrality invariance under regular orthogonal conjugation and Godsil–McKay switching conditions producing non-isomorphic cospectral graphs. (125 declarations; Godsil & McKay 1982; van Dam & Haemers 2003; Godsil & McKay 1980)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Godsil & McKay 1982](https://doi.org/10.1007/bf02189621), *Constructing cospectral graphs*; [van Dam & Haemers 2003](https://doi.org/10.1016/s0024-3795(03)00483-x), *Which graphs are determined by their spectrum?*; [Godsil & McKay 1980](https://doi.org/10.1016/0024-3795(80)90180-9), *Feasibility conditions for the existence of walk-regular graphs*


### PageRank and the Google Matrix on Simple Graphs

`PaperLib.Combinatorics.SpectralGraph.PageRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/PageRank.lean) · 28 public theorems · 5 definitions · 578 lines

Flags: 2 formalization caveats

This module develops the Brin–Page Google matrix and PageRank stationary distribution on finite simple graphs under standard Lean axioms. Dangling (isolated) vertices transition uniformly across the vertex set, while non-isolated vertices step uniformly to an adjacent neighbor, and damping factor `α ∈ [0, 1)` mixes the random walk with uniform teleportation.

**Main declarations**

- **Operators and PageRank vector**: `SimpleGraph.stochasticWalkMatrix`, `SimpleGraph.stochasticWalkMatrix_def`, `SimpleGraph.stochasticWalkMatrix_apply`, `SimpleGraph.googleMatrix`, `SimpleGraph.googleMatrix_def`, `SimpleGraph.googleMatrix_apply`, `SimpleGraph.pageRankStep`, `SimpleGraph.pageRankStep_def`, `SimpleGraph.pageRankStep_apply`, `SimpleGraph.pageRankVec`, `SimpleGraph.pageRankVec_def`.
- **Row stochasticity**: `SimpleGraph.stochasticWalkMatrix_nonneg`, `SimpleGraph.sum_stochasticWalkMatrix_eq_one`, `SimpleGraph.stochasticWalkMatrix_eq_normWalkMatrix`, `SimpleGraph.googleMatrix_nonneg`, `SimpleGraph.googleMatrix_pos`, `SimpleGraph.sum_googleMatrix_eq_one`.
- **Stationarity, uniqueness, bounds, and geometric convergence**: `SimpleGraph.pageRankVec_fixedPoint`, `SimpleGraph.googleMatrix_transpose_mulVec_pageRankVec`, `SimpleGraph.eq_pageRankVec_of_pageRankStep_eq`, `SimpleGraph.le_pageRankVec`, `SimpleGraph.pageRankVec_pos`, `SimpleGraph.pageRankVec_nonneg`, `SimpleGraph.sum_pageRankVec_eq_one`, `SimpleGraph.pageRankVec_le_one_sub`, `SimpleGraph.pageRankVec_lt_one`, `SimpleGraph.l1_dist_iterate_pageRankStep_le`.
- **Regular graphs and witnesses**: `SimpleGraph.IsRegularOfDegree.pageRankVec_eq`, `SimpleGraph.pageRankVec_top_fin_two`, `SimpleGraph.pageRankVec_pathGraph_three`, `SimpleGraph.pageRankVec_pathGraph_three_center_gt`, `SimpleGraph.exists_pageRankVec_ne_uniform`.

**Literature-linked results**

- *theorem, close match* — Banach contraction existence, uniqueness, positivity, and probabilistic invariance of the Brin–Page PageRank stationary distribution. (28 declarations; Langville & Meyer 2004; Fernández 2008; Chung 2007)

**Sources**: [Mieghem 2010](https://doi.org/10.1017/cbo9780511921681), *Graph Spectra for Complex Networks*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Langville & Meyer 2004](https://doi.org/10.1080/15427951.2004.10129091), *Deeper Inside PageRank*; [Fernández 2008](https://doi.org/10.1007/bf02985759), *Google’s pagerank and beyond: The science of search engine rankings*; [Chung 2007](https://doi.org/10.1073/pnas.0708838104), *The heat kernel as the pagerank of a graph*


### Partially Walk-Regular Graphs, Polynomial Trace Equivalence, and Graph Families

`PaperLib.Combinatorics.SpectralGraph.PartiallyWalkRegular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/PartiallyWalkRegular.lean) · 46 public theorems · 11 definitions · 769 lines

This module develops $k$-partially walk-regular finite simple graphs (`SimpleGraph.IsWalkRegularUpTo`), polynomial diagonal constancy and spectral trace equivalences, canonical graph families (Kneser graphs, cycles, generalized Petersen graphs $\mathrm{GP}(n, k)$ and full walk-regularity of $\mathrm{GP}(5, 2)$, $\mathrm{GP}(8, 3)$, and $\mathrm{GP}(10, 2)$), and strict hierarchy separation witnesses between levels $k = 1, 2, 3$:

1. **Definition and Core API**: `G.IsWalkRegularUpTo k` requires closed walks of every length `ℓ ≤ k` to have vertex-independent counts. It holds unconditionally for `k ≤ 1`, specializes at `k = 2` to regularity (`G.IsRegularOfDegree d`), extends to `k = 3` for triangle-free regular graphs (`G.CliqueFree 3`), is monotonic in `k`, invariant under graph isomorphisms, and converges to full walk-regularity (`G.IsWalkRegular`) across all `k : ℕ`.
2. **Polynomial Diagonal Constancy and Trace Equivalence**: for any `G.IsWalkRegularUpTo k` and polynomial `p : ℝ[X]` of degree `p.natDegree ≤ k`, `Polynomial.aeval (G.adjMatrix ℝ) p` has constant diagonal entries equal to `trace / |V| = (∑ i, p.eval (λᵢ)) / |V|`, so vanishing of `∑ i, p.eval (λᵢ)` is equivalent to diagonal vanishing of `p(A(G))`.
3. **Graph Families**: vertex-transitivity establishes full walk-regularity (and hence `k`-partial walk-regularity for all `k`) for Kneser graphs `kneserGraph V r`, cycle graphs `cycleGraph n`, and the three generalized Petersen graphs `GP(5, 2)`, `GP(8, 3)`, and `GP(10, 2)`, while cubic regularity yields `2`-partial walk-regularity for `GP(n, k)` whenever `3 ≤ n`, `1 ≤ k`, and `2 * k < n`.
4. **Sharpness and Hierarchy Witnesses**: `pathGraph 3` is `1`-partially walk-regular but not `2`-partially walk-regular, and the $8$-vertex cubic graph `fin8TwoPwrNotThreePwr` (two copies of `K₄ - e` joined by two matching edges) is `2`-partially walk-regular (`3`-regular) yet fails `3`-partial walk-regularity because `(A³)_{0,0} = 2 ≠ 4 = (A³)_{2,2}`.

**Main declarations**

- **Core API**: `SimpleGraph.IsWalkRegularUpTo`, `SimpleGraph.isWalkRegularUpTo_def`, `SimpleGraph.isWalkRegularUpTo_iff_forall_one_le`, `SimpleGraph.isWalkRegularUpTo_iff_adjMatrix_pow_diag_eq`, `SimpleGraph.isWalkRegularUpTo_iff_adjMatrix_real_pow_diag_eq`, `SimpleGraph.isWalkRegularUpTo_zero`, `SimpleGraph.isWalkRegularUpTo_one`, `SimpleGraph.IsWalkRegularUpTo.mono`, `SimpleGraph.isWalkRegular_iff_forall_isWalkRegularUpTo`, `SimpleGraph.IsWalkRegular.isWalkRegularUpTo`, `SimpleGraph.Iso.isWalkRegularUpTo_iff`, `SimpleGraph.isWalkRegularUpTo_of_forall_exists_aut`, `SimpleGraph.isWalkRegularUpTo_of_subsingleton`, `SimpleGraph.IsWalkRegularUpTo.nontrivial_of_not`, `SimpleGraph.isWalkRegularUpTo_bot`, `SimpleGraph.isWalkRegularUpTo_top`, `SimpleGraph.isWalkRegularUpTo_two_iff_forall_degree_eq`, `SimpleGraph.IsWalkRegularUpTo.degree_eq`, `SimpleGraph.IsWalkRegularUpTo.exists_isRegularOfDegree`, `SimpleGraph.IsRegularOfDegree.isWalkRegularUpTo_two`, `SimpleGraph.CliqueFree.adjMatrix_cube_diag_eq_zero`, `SimpleGraph.IsRegularOfDegree.isWalkRegularUpTo_three_of_cliqueFree`.
- **Polynomial diagonal constancy & trace equivalence**: `SimpleGraph.aeval_adjMatrix_trace_eq_sum_eval_eigenvalues`, `SimpleGraph.aeval_adjMatrix_trace_eq_sum_eval_adjEigenvalues`, `SimpleGraph.IsWalkRegularUpTo.aeval_adjMatrix_diag_eq`, `SimpleGraph.IsWalkRegularUpTo.aeval_adjMatrix_diag_eq_trace_div`, `SimpleGraph.IsWalkRegularUpTo.aeval_adjMatrix_diag_eq_sum_eigenvalues_div`, `SimpleGraph.IsWalkRegularUpTo.aeval_adjMatrix_diag_eq_sum_adjEigenvalues_div`, `SimpleGraph.IsWalkRegularUpTo.sum_eval_eigenvalues_eq_zero_iff_diag_eq_zero`, `SimpleGraph.IsWalkRegularUpTo.sum_eval_adjEigenvalues_eq_zero_iff_diag_eq_zero`.
- **Graph families**: `SimpleGraph.isWalkRegular_kneserGraph`, `SimpleGraph.isWalkRegularUpTo_kneserGraph`, `SimpleGraph.isWalkRegularUpTo_two_generalizedPetersenGraph`, `SimpleGraph.isWalkRegularUpTo_cycleGraph`, `SimpleGraph.isWalkRegular_generalizedPetersenGraph_five_two`, `SimpleGraph.isWalkRegularUpTo_generalizedPetersenGraph_five_two`, `SimpleGraph.isWalkRegular_generalizedPetersenGraph_eight_three`, `SimpleGraph.isWalkRegularUpTo_generalizedPetersenGraph_eight_three`, `SimpleGraph.isWalkRegular_generalizedPetersenGraph_ten_two`, `SimpleGraph.isWalkRegularUpTo_generalizedPetersenGraph_ten_two`.
- **Sharpness & hierarchy witnesses**: `SimpleGraph.isWalkRegularUpTo_one_pathGraph_three`, `SimpleGraph.not_isWalkRegularUpTo_two_pathGraph_three`, `SimpleGraph.fin8TwoPwrNotThreePwr`, `SimpleGraph.fin8TwoPwrNotThreePwr_def`, `SimpleGraph.fin8TwoPwrNotThreePwr_adj`, `SimpleGraph.instDecidableRelFin8TwoPwrNotThreePwrAdj`, `SimpleGraph.isRegularOfDegree_fin8TwoPwrNotThreePwr`, `SimpleGraph.isWalkRegularUpTo_two_fin8TwoPwrNotThreePwr`, `SimpleGraph.not_isWalkRegularUpTo_three_fin8TwoPwrNotThreePwr`.

**Literature-linked results**

- *theorem, close match* — Equivalence between k-partial walk-regularity and polynomial diagonal constancy up to degree k, plus walk-regularity of Kneser, cycle, and generalized Petersen families. (46 declarations; Godsil & McKay 1980; Dalfó, Fiol & Garriga 2009)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Godsil & McKay 1980](https://doi.org/10.1016/0024-3795(80)90180-9), *Feasibility conditions for the existence of walk-regular graphs*; [Dalfó, Fiol & Garriga 2009](https://doi.org/10.37236/136), *On k-Walk-Regular Graphs*


### Executable Parvaresh–Vardy Polynomial Arithmetic over Explicit Binary Fields

`PaperLib.Combinatorics.SpectralGraph.ParvareshVardyArithmetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/ParvareshVardyArithmetic.lean) · 4 public theorems · 25 definitions · 1,236 lines

This module implements bit-level arithmetic in the quotient ring `𝔽_{2^t}[X] / (X ^ (2 * 3 ^ k) + X ^ (3 ^ k) + 1)` over `Cslib.BinaryField t`, proves exact algebraic agreement with the Parvaresh–Vardy neighbor map `PaperLib.ParvareshVardy.pvNeighbor`, and certifies polynomial-time computability on multi-tape Turing machines (`Turing.MultiTapeTM.ComputableInPolyTime`) as well as polynomial-size De Morgan neighbor-list circuits, under standard Lean axioms.

**Main definitions**

- `PaperLib.ParvareshVardy.encPvParam`: multi-tape Turing-machine encoding for parameters `(searchBound, t, s, m, hBits, yBits)` of the Parvaresh–Vardy neighbor computation.
- `PaperLib.ParvareshVardy.pvNeighborBits`: executable bit-level computation of the `(m + 1) * t` little-endian bits of `(y, f(y), (f^h mod E)(y), …, (f^(h^(m-1)) mod E)(y))`.
- `PaperLib.ParvareshVardy.pvNeighborNat`: natural-number neighbor function on `Fin M` along `Fin (2 ^ t)` into `Fin ((2 ^ t) ^ (m + 1))`.

**Main results**

- `PaperLib.ParvareshVardy.computableInPolyTime_pvNeighborBits`: `pvNeighborBits` is computable in polynomial time with respect to `encPair encBits encPvParam` and `encBits`.
- `PaperLib.ParvareshVardy.isBipartiteExpander_pvNeighborNat`: when `Nat.Coprime t 6`, `h ≥ 2`, `m ≥ 1`, `Nat.clog 2 M ≤ 2 * 3 ^ k * t`, `r ≤ h ^ m`, and `m * (h - 1) * (2 * 3 ^ k - 1) < 2 ^ t`, `pvNeighborNat` defines an `(r, 2 ^ t, (1 - ε) * 2 ^ t)` bipartite expander on `Fin M` and `Fin ((2 ^ t) ^ (m + 1))`.
- `PaperLib.ParvareshVardy.exists_circuit_pvNeighborNat`: `pvNeighborNat` admits De Morgan neighbor-list circuits of size at most `C₀ * (2 ^ t + Nat.clog 2 M + 2) ^ K₀` for absolute constants `C₀ K₀ : ℕ`.

**Sources**: [Guruswami, Umans & Vadhan 2009](https://doi.org/10.1145/1538902.1538904), *Unbalanced expanders and randomness extractors from Parvaresh-Vardy codes*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*


### Algebraic Parvaresh–Vardy Lossless Vertex Expanders and Explicit Graph Families

`PaperLib.Combinatorics.SpectralGraph.ParvareshVardyCode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/ParvareshVardyCode.lean) · 27 public theorems · 12 definitions · 999 lines

This module proves the algebraic lossless bipartite vertex expansion of the Guruswami–Umans–Vadhan graph built from Parvaresh–Vardy multivariate polynomial codes over finite fields, the irreducibility of the explicit `3 ^ (k + 1)`-th cyclotomic trinomials `X ^ (2 * 3 ^ k) + X ^ (3 ^ k) + 1` over binary fields of degree coprime to `6`, and the general conversion from polynomial-time explicit bipartite graph families to polynomial-size Boolean neighbor-list circuits, under standard Lean axioms.

**Main definitions**

- `PaperLib.ParvareshVardy.trinom`: the cyclotomic trinomial `X ^ (2 * 3 ^ k) + X ^ (3 ^ k) + 1`.
- `PaperLib.ParvareshVardy.PvLeft`, `PaperLib.ParvareshVardy.pvLeftEquiv`: left vertex space of polynomials of degree strictly less than `E.natDegree` and its coordinate equivalence.
- `PaperLib.ParvareshVardy.pvPowerRem`, `PaperLib.ParvareshVardy.pvNeighbor`, `PaperLib.ParvareshVardy.pvAdj`: iterated `h`-th power remainders, neighbor map, and bipartite incidence relation of the Parvaresh–Vardy expander.
- `PaperLib.ParvareshVardy.lsbValue`: little-endian natural-number value of `List Bool`.
- `PaperLib.ParvareshVardy.ExplicitBipartiteFamily`: left-regular bipartite graph family whose neighbor function is computable in polynomial time on binary encodings.

**Main results**

- `PaperLib.ParvareshVardy.irreducible_trinom`: `trinom F k` is irreducible of degree `2 * 3 ^ k` over every finite field `F` of cardinality `2 ^ t` with `Nat.Coprime t 6`.
- `PaperLib.ParvareshVardy.isBipartiteExpander_pvAdj`, `PaperLib.ParvareshVardy.isVertexExpander_pvAdj`: `pvAdj E h m` is an `(h ^ m, |F|, |F| - m * (h - 1) * (E.natDegree - 1))`-expander.
- `PaperLib.ParvareshVardy.isBipartiteExpander_pullback`: expansion is preserved under pulling back along a left injection and a right equivalence.
- `PaperLib.ParvareshVardy.exists_circuit_family_of_polyTime_bits`: fixing a parameter and input width of a polynomial-time Boolean predicate yields polynomial-size De Morgan circuits.
- `PaperLib.ParvareshVardy.exists_neighbor_circuit_of_explicit`: every `ExplicitBipartiteFamily` admits polynomial-size De Morgan circuits computing the binary neighbor list of a left vertex.

**Sources**: [Parvaresh & Vardy 2005](https://doi.org/10.1109/sfcs.2005.29), *Correcting Errors Beyond the Guruswami-Sudan Radius in Polynomial Time*; [Guruswami, Umans & Vadhan 2009](https://doi.org/10.1145/1538902.1538904), *Unbalanced expanders and randomness extractors from Parvaresh-Vardy codes*; [van Lint 1999](https://zbmath.org/?q=an:0936.94014), *Introduction to Coding Theory*


### Explicit Guruswami–Umans–Vadhan Lossless Bipartite Expanders

`PaperLib.Combinatorics.SpectralGraph.ParvareshVardyExpander` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/ParvareshVardyExpander.lean) · 2 public theorems · 7 definitions · 956 lines

This module instantiates the Parvaresh–Vardy construction over `Cslib.BinaryField t` modulo the irreducible cyclotomic trinomials `X ^ (2 * 3 ^ k) + X ^ (3 ^ k) + 1` to establish the explicit unbalanced lossless bipartite vertex expander theorem of Guruswami, Umans, and Vadhan (2009), under standard Lean axioms:

- `guruswami_umans_vadhan_expander`: for all real `γ > 0`, all `M r : ℕ` with `r ≤ M`, and all real `0 < ε < 1`, constructs an `(r, d, (1 - ε) * d)`-expander on `Fin M` and `Fin N` with `d ≤ C_γ * (max 1 (log₂ M) * max 1 (log₂ r) / ε) ^ (1 + 1 / γ)`, `N ≤ d ^ 2 * r ^ (1 + γ)`, and a De Morgan neighbor-list circuit of size at most `C₀ * (d + Nat.clog 2 M + 2) ^ K₀` for universal constants `C₀ K₀ : ℕ`.
- `guruswami_umans_vadhan_explicit_family`: for all positive rationals `γ = p / q` and `ε = 1 / B ∈ (0, 1)` and any polynomial-time parameter `rFn : ℕ → ℕ`, constructs a uniform zero-advice `ExplicitBipartiteFamily` (`Turing.MultiTapeTM.ComputableInPolyTime`) realizing these bounds.

**Main results**

- `PaperLib.ParvareshVardy.guruswami_umans_vadhan_expander`: general real-parameter Guruswami–Umans–Vadhan lossless bipartite expander with polynomial-size neighbor-list circuits.
- `PaperLib.ParvareshVardy.guruswami_umans_vadhan_explicit_family`: uniform polynomial-time `ExplicitBipartiteFamily` for rational `γ > 0` and `ε = 1 / B ∈ (0, 1)`.

**Sources**: [Guruswami, Umans & Vadhan 2009](https://doi.org/10.1145/1538902.1538904), *Unbalanced expanders and randomness extractors from Parvaresh-Vardy codes*


### Explicit Eigenvectors and Main-Eigenvalue Parity of Path Graphs

`PaperLib.Combinatorics.SpectralGraph.PathEigenvectors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/PathEigenvectors.lean) · 30 public theorems · 1 definitions · 541 lines

Explicit trigonometric adjacency eigenvectors `SimpleGraph.pathAdjEigenvec`, simplicity and `1`-dimensional eigenspace spans, palindromic/skew-palindromic coordinate reversal symmetry, the Lagrange sine summation identity `Real.sin_half_mul_sum_sin`, and the exact parity characterization of the main eigenvalues of `SimpleGraph.pathGraph n` on top of `PaperLib.Combinatorics.SpectralGraph.BridgeSpectrum` and `PaperLib.Combinatorics.SpectralGraph.MainEigenvalue`.

**Main declarations**

- **Lagrange sine summation**: `Real.sin_half_mul_sum_sin`.
- **Explicit path eigenvectors**: `SimpleGraph.pathAdjEigenvec`, `SimpleGraph.pathAdjEigenvec_def`, `SimpleGraph.pathAdjEigenvec_apply`, `SimpleGraph.pathAdjEigenvec_zero_pos`, `SimpleGraph.pathAdjEigenvec_ne_zero`, `SimpleGraph.pathAdjEigenvec_mem_eigenspace`.
- **Simplicity & 1D eigenspaces**: `SimpleGraph.eigenvalueMultiplicity_pathGraph_pathAdjEigenvalue`, `SimpleGraph.finrank_eigenspace_pathGraph_pathAdjEigenvalue`, `SimpleGraph.eigenspace_pathGraph_eq_span_pathAdjEigenvec`, `SimpleGraph.mem_eigenspace_pathGraph_iff_exists_smul`, `SimpleGraph.pathGraph_spectrum_iff`.
- **Palindromic / skew-palindromic symmetry**: `SimpleGraph.pathAdjEigenvec_rev`, `SimpleGraph.mem_eigenspace_pathGraph_rev`, `SimpleGraph.sum_eq_zero_of_skew_palindromic`.
- **Main-eigenvalue parity characterization**: `SimpleGraph.sin_half_mul_sum_pathAdjEigenvec`, `SimpleGraph.sin_lagrange_tail_ne_zero`, `SimpleGraph.sum_pathAdjEigenvec_eq_zero_iff`, `SimpleGraph.sum_eq_zero_of_mem_eigenspace_pathGraph_iff`, `SimpleGraph.exists_ne_zero_mem_eigenspace_pathGraph_sum_eq_zero_iff`, `SimpleGraph.isMainEigenvalue_pathAdjEigenvalue_iff`, `SimpleGraph.not_isMainEigenvalue_pathGraph_iff_exists_sum_eq_zero`, `SimpleGraph.mainEigenvalues_pathGraph_eq`, `SimpleGraph.ncard_mainEigenvalues_pathGraph`.
- **Concrete witnesses**: `SimpleGraph.isMainEigenvalue_pathAdjEigenvalue_three_zero`, `SimpleGraph.not_isMainEigenvalue_pathAdjEigenvalue_three_one`, `SimpleGraph.isMainEigenvalue_pathAdjEigenvalue_three_two`, `SimpleGraph.pi_lt_lagrange_angle_five_two`, `SimpleGraph.sin_lagrange_angle_five_two_ne_zero`, `SimpleGraph.sum_pathAdjEigenvec_five_two_ne_zero`, `SimpleGraph.isMainEigenvalue_pathAdjEigenvalue_five_two`.

**Literature-linked results**

- *theorem, close match* — Orthogonality, spectral simplicity, and exact parity characterization of main adjacency eigenvalues on finite paths. (30 declarations; Rowlinson 2007; Hagos 2002; Coutinho, Guo & van Bommel 2017)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Rowlinson 2007](https://doi.org/10.2298/aadm0702445r), *The main eigenvalues of a graph: A survey*; [Hagos 2002](https://doi.org/10.1016/s0024-3795(02)00324-5), *Some results on graph spectra*; [Coutinho, Guo & van Bommel 2017](https://doi.org/10.26421/qic17.9-10-5), *Pretty good state transfer between internal nodes of paths*


### Pretty Good State Transfer on Path Graphs

`PaperLib.Combinatorics.SpectralGraph.PathPGST` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/PathPGST.lean) · 8 public theorems · 0 definitions · 928 lines

This module derives continuous-time Kronecker simultaneous exponential approximation from `UnitAddTorus` continuous-multiplier approximation and establishes the complete characterization of pretty good state transfer (PGST) on finite path graphs `SimpleGraph.pathGraph n` under standard Lean axioms.

**Main declarations**

- **Continuous-time Kronecker simultaneous approximation**: `Real.exists_simultaneous_exp_approx_of_linearIndependent`, `Real.exists_seq_tendsto_exp_of_linearIndependent`.
- **Pretty good state transfer on path graphs**: `SimpleGraph.exists_universal_pgst_seq_pathGraph`, `SimpleGraph.hasPrettyGoodStateTransfer_pathGraph_iff`.
- **Concrete witnesses**: `SimpleGraph.hasPrettyGoodStateTransfer_pathGraph_four_zero_three`, `SimpleGraph.hasPrettyGoodStateTransfer_pathGraph_four_one_two`, `SimpleGraph.hasPrettyGoodStateTransfer_pathGraph_five_zero_four`, `SimpleGraph.not_hasPrettyGoodStateTransfer_pathGraph_eight`.

**Literature-linked results**

- *theorem, close match* — Pretty good state transfer criteria on finite path graphs derived via continuous-time Kronecker simultaneous exponential approximation. (8 declarations; van Bommel 2019; Coutinho, Guo & van Bommel 2017; Godsil, Kirkland, Severini & Smith 2012)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [van Bommel 2019](https://doi.org/10.26421/qic19.7-8-5), *A complete characterization of pretty good state transfer on paths*; [Coutinho, Guo & van Bommel 2017](https://doi.org/10.26421/qic17.9-10-5), *Pretty good state transfer between internal nodes of paths*; [Godsil, Kirkland, Severini & Smith 2012](https://doi.org/10.1103/physrevlett.109.050502), *Number-Theoretic Nature of Communication in Quantum Spin Systems*


### Spectral Decomposition, Projections, State Transfer, and Fractional Revival on Path Graphs

`PaperLib.Combinatorics.SpectralGraph.PathSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/PathSpectrum.lean) · 52 public theorems · 4 definitions · 1,144 lines

This module develops the complete real adjacency spectral decomposition, rank-one orthogonal spectral projections, vertex eigenvalue supports, and canonical continuous-time quantum state transfer / proper fractional revival theorems for finite path graphs `SimpleGraph.pathGraph n` (and the four-cycle `SimpleGraph.cycleGraph 4`) under standard Lean axioms.

**Main declarations**

- **Path eigenvalues & sine eigenbasis**: `SimpleGraph.pathEigenvalue`, `SimpleGraph.strictAnti_pathEigenvalue`, `SimpleGraph.pathEigenvalue_injective`, `SimpleGraph.neg_two_lt_pathEigenvalue`, `SimpleGraph.pathEigenvalue_lt_two`, `SimpleGraph.pathEigenvalue_rev`, `SimpleGraph.pathSinVec`, `SimpleGraph.pathSinVec_rev`, `SimpleGraph.adjMatrix_mulVec_pathSinVec`, `SimpleGraph.sum_sin_sq_pathGraph`, `SimpleGraph.orthonormal_pathSinVec`, `SimpleGraph.pathEigenbasis`.
- **Eigenspaces, projections, reflection & support**: `SimpleGraph.adjEuclideanEigenspace_pathEigenvalue`, `SimpleGraph.finrank_adjEuclideanEigenspace_pathEigenvalue`, `SimpleGraph.count_roots_charpoly_pathEigenvalue`, `SimpleGraph.mem_roots_charpoly_pathGraph_iff`, `SimpleGraph.spectrumMultiset_toFinset_pathGraph`, `SimpleGraph.spectralProj_pathEigenvalue_apply`, `SimpleGraph.spectralProj_pathGraph_eq_zero_of_notMem_range`, `SimpleGraph.spectralProj_pathEigenvalue_rev_right`, `SimpleGraph.spectralProj_pathEigenvalue_self_rev`, `SimpleGraph.pathEigenvalue_mem_eigenvalueSupport_iff`, `SimpleGraph.eigenvalueSupport_pathGraph_zero`, `SimpleGraph.spectralProj_pathEigenvalue_mulVec_sub_single_eq_zero_iff`, `SimpleGraph.quantumWalk_pathGraph_apply`, `SimpleGraph.quantumWalk_mulVec_of_adjMatrix_mulVec`.
- **Concrete state-transfer & fractional-revival classifications**: `SimpleGraph.hasPerfectStateTransferAt_pathGraph_three`, `SimpleGraph.isPeriodicAt_pathGraph_three_one`, `SimpleGraph.hasProperFractionalRevivalWithAt_pathGraph_four`, `SimpleGraph.hasProperFractionalRevival_pathGraph_four`, `SimpleGraph.not_isPeriodicAt_pathGraph_four`, `SimpleGraph.not_hasPerfectStateTransfer_pathGraph_four`, `SimpleGraph.not_hasPerfectStateTransfer_pathGraph_five`, `SimpleGraph.hasPerfectStateTransferAt_cycleGraph_four_zero_two`, `SimpleGraph.hasPerfectStateTransferAt_cycleGraph_four_one_three`.

**Literature-linked results**

- *theorem, close match* — Complete adjacency spectral decomposition for path graphs together with exact characterizations of perfect state transfer, pretty good state transfer, and fractional revival. (52 declarations; Christandl, Datta, Ekert & Landahl 2004; Chan, Coutinho, Tamon et al. 2019; van Bommel 2019; Genest, Vinet & Zhedanov 2016)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Christandl, Datta, Ekert & Landahl 2004](https://doi.org/10.1103/physrevlett.92.187902), *Perfect State Transfer in Quantum Spin Networks*; [Chan, Coutinho, Tamon et al. 2019](https://doi.org/10.1016/j.dam.2018.12.017), *Quantum fractional revival on graphs*; [Godsil 2011](https://doi.org/10.1016/j.disc.2011.06.032), *State transfer on graphs*; [van Bommel 2019](https://doi.org/10.26421/qic19.7-8-5), *A complete characterization of pretty good state transfer on paths*; [Genest, Vinet & Zhedanov 2016](https://doi.org/10.1016/j.aop.2016.05.009), *Quantum spin chains with fractional revival*


### Canonical Perron Vectors, Independent Perron Mass, Cioabă's Theorem, and Vertex-Critical Bounds

`PaperLib.Combinatorics.SpectralGraph.PerronVector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/PerronVector.lean) · 64 public theorems · 6 definitions · 1,385 lines

Flags: 2 formalization caveats

This module develops canonical Perron vectors for finite simple graphs, connected spectral degree bounds and shortest-path Perron decay, independent Perron mass and complement Rayleigh quotients (including Cioabă's theorem and the minimum-eigenvalue gap characterization), and minimum-degree and subgraph-extraction bounds for vertex-critical graphs:

1. **Symmetric matrix minimum-eigenvalue Rayleigh rigidity (`Matrix`)**: `Matrix.IsSymm.mulVec_eq_minEigenvalue_smul_of_rayleigh_eq` proves that equality in the minimum-eigenvalue Rayleigh lower bound forces an eigenvector.
2. **Canonical Perron vector & uniqueness (`SimpleGraph`)**: `SimpleGraph.perronVector` chooses the unique strictly positive unit Perron eigenvector of a connected finite simple graph (defaulting to `0` otherwise), with `_def`, `_congr`, positivity, unit norm, neighbor-sum eigenequation, uniqueness from positive or nonnegative unit eigenvectors, isomorphism equivariance, and regular-graph evaluation `1 / √|V|`.
3. **Connected spectral degree bounds & shortest-path Perron decay (`SimpleGraph`)**: positivity and `1 ≤ ρ(G)` on nontrivial connected graphs, strict inequality `ρ(G) < d` and `ρ(G) < G.maxDegree` for non-regular connected graphs, `1 / |V| ≤ x(v₀)^2` at a maximum entry, and shortest-path exponential decay `x(u) ≤ ρ(G)^dist(u, v) * x(v)`.
4. **Perron mass, independent Perron mass, complement Rayleigh quotient, and Cioabă's theorem**: `SimpleGraph.perronMass`, `SimpleGraph.indepPerronMass`, `SimpleGraph.perronComplEdgeSum`, `SimpleGraph.perronComplRayleigh`, the gap identities `1 / 2 - perronMass S = perronComplEdgeSum S / ρ(G) = R_S / (4 ρ(G) - 2 R_S)` for independent sets `S`, the minimum-eigenvalue lower bound and equality characterization on `G[Sᶜ]`, and Cioabă's theorem `indepPerronMass ≤ 1 / 2` with equality iff `G` is bipartite.
5. **Vertex-critical minimum degree & minimal induced subgraph extraction**: `SimpleGraph.IsVertexCritical.pred_le_degree` and `SimpleGraph.exists_isVertexCritical_induce_of_le_chromaticNumber`.
6. **Concrete `[Nontrivial]` and sharpness witnesses**: exact Perron vectors and masses on `K₂`, `K₃`, `P₃`, and the `K₁` sharpness witness for `[Nontrivial V]` in Cioabă's theorem.

**Main declarations**

- `Matrix.IsSymm.mulVec_eq_minEigenvalue_smul_of_rayleigh_eq`
- `SimpleGraph.perronVector`, `SimpleGraph.perronVector_def`, `SimpleGraph.perronVector_congr`, `SimpleGraph.Connected.perronVector_pos`, `SimpleGraph.Connected.perronVector_dotProduct_self`, `SimpleGraph.Connected.sum_sq_perronVector_eq_one`, `SimpleGraph.Connected.perronVector_le_one`, `SimpleGraph.Connected.adjMatrix_mulVec_perronVector`, `SimpleGraph.Connected.perronVector_neighbor_sum`, `SimpleGraph.Connected.eq_perronVector_of_pos_unit_eigenvector`, `SimpleGraph.Connected.eq_perronVector_of_nonneg_unit_eigenvector`, `SimpleGraph.Connected.Iso.perronVector_comp`, `SimpleGraph.Connected.perronVector_eq_of_isRegularOfDegree`
- `SimpleGraph.Connected.adjSpectralRadius_pos_of_nontrivial`, `SimpleGraph.Connected.one_le_adjSpectralRadius_of_nontrivial`, `SimpleGraph.Connected.adjSpectralRadius_lt_of_forall_degree_le_of_not_isRegular`, `SimpleGraph.Connected.adjSpectralRadius_lt_maxDegree_of_not_isRegular`, `SimpleGraph.Connected.exists_max_perronVector`, `SimpleGraph.Connected.inv_card_le_max_perronVector_sq`, `SimpleGraph.Connected.perronVector_le_adjSpectralRadius_pow_mul`, `SimpleGraph.Connected.perronVector_dist_lower_bound`
- `SimpleGraph.perronMass`, `SimpleGraph.indepPerronMass`, `SimpleGraph.perronComplEdgeSum`, `SimpleGraph.perronComplRayleigh`, `SimpleGraph.Connected.compl_nonempty_of_isIndepSet_of_nontrivial`, `SimpleGraph.Connected.half_sub_perronMass_eq_div_perronComplEdgeSum`, `SimpleGraph.Connected.half_sub_perronMass_eq_rayleigh_gap`, `SimpleGraph.Connected.half_sub_perronMass_ge_minEigenvalue_gap`, `SimpleGraph.Connected.half_sub_perronMass_eq_minEigenvalue_gap_iff`, `SimpleGraph.Connected.perronMass_le_half`, `SimpleGraph.Connected.indepPerronMass_le_half`, `SimpleGraph.Connected.perronMass_eq_half_iff_isBipartiteWith`, `SimpleGraph.Connected.indepPerronMass_eq_half_iff_isBipartite`
- `SimpleGraph.IsVertexCritical.pred_le_degree`, `SimpleGraph.exists_isVertexCritical_induce_of_le_chromaticNumber`
- `SimpleGraph.perronVector_completeGraph_fin_two`, `SimpleGraph.indepPerronMass_completeGraph_fin_two`, `SimpleGraph.perronVector_completeGraph_fin_three`, `SimpleGraph.perronMass_completeGraph_fin_three_singleton`, `SimpleGraph.adjSpectralRadius_pathGraph_three_lt_maxDegree`, `SimpleGraph.perronMass_completeGraph_fin_one_univ`

**Literature-linked results**

- *theorem, close match* — Perron–Frobenius Rayleigh characterizations, Cioabă's independent-set Perron mass bound with bipartite equality, and vertex-critical spectral bounds. (64 declarations; Cioabă, Gregory & Nikiforov 2006; Tait & Tobin 2018; Tait & Tobin 2017; Das & Kumar 2004)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Cioabă, Gregory & Nikiforov 2006](https://doi.org/10.1016/j.jctb.2006.07.006), *Extreme eigenvalues of nonregular graphs*; [Tait & Tobin 2018](https://doi.org/10.13001/1081-3810.3200), *Characterizing Graphs Of Maximum Principal Ratio*; [Tait & Tobin 2017](https://doi.org/10.1016/j.jctb.2017.04.006), *Three conjectures in extremal spectral graph theory*; [Das & Kumar 2004](https://doi.org/10.1016/j.disc.2003.08.005), *Some new bounds on the spectral radius of graphs*


### Positive Square Energy of Finite Simple Graphs and Weighted Caro–Wei Bounds

`PaperLib.Combinatorics.SpectralGraph.PositiveSquareEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/PositiveSquareEnergy.lean) · 52 public theorems · 5 definitions · 1,181 lines

Defines the positive and negative square energies `SimpleGraph.posSquareEnergy` and `SimpleGraph.negSquareEnergy` on finite simple graphs, proves the general positive-part diagonal lower bound `Matrix.IsHermitian.mul_sq_le_posPart_apply_self` and its connected-component Perron consequence for graphs, packages the Caro–Wei random greedy partition into Mathlib's `Finpartition` and `PMF` APIs, and establishes the Liu–Tang–Zhang (2026) weighted Caro–Wei inequality and positive square-energy strengthening of Turán's theorem.

**Main declarations**

- **Hermitian positive-part diagonal bound**: `Matrix.IsHermitian.mul_sq_le_posPart_apply_self`.
- **Graph positive & negative square energies**: `SimpleGraph.posSquareEnergy`, `SimpleGraph.negSquareEnergy`, `SimpleGraph.posSquareEnergy_eq_sum_pos_adjEigenvalues`, `SimpleGraph.posSquareEnergy_add_negSquareEnergy`, `SimpleGraph.Iso.posSquareEnergy_eq`, `SimpleGraph.posSquareEnergy_eq_sq_adjSpectralRadius_of_card_pos_eq_one`, `SimpleGraph.posSquareEnergy_completeEquipartiteGraph`, `SimpleGraph.posPart_adjMatrix_apply_self_pos_of_adj`.
- **Caro–Wei `Finpartition` & distribution**: `SimpleGraph.caroWeiFinpartition`, `SimpleGraph.sepEdgeWeightSum`, `SimpleGraph.caroWeiDist`, `SimpleGraph.weighted_caroWei_avg_sepEdgeWeightSum`, `SimpleGraph.weighted_caroWei_pmf_sepEdgeWeightSum`.
- **Liu–Tang–Zhang positive square-energy Turán bound**: `SimpleGraph.sqrt_posSquareEnergy_le`, `SimpleGraph.posSquareEnergy_le_sq`, and `Fin 3` / `K_{2,2}` witnesses.

**Literature-linked results**

- *theorem, close match* — Hermitian positive-part diagonal lower bounds, Liu–Tang–Zhang weighted Caro–Wei inequalities, and positive square-energy sharpenings of Turán's theorem. (52 declarations; Elphick, Farber, Goldberg & Wocjan 2016; Akbari, Kumar, Mohar & Pragada 2025; Jiongsheng & Xinmao 1998; Tian & Wang 2022)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Elphick, Farber, Goldberg & Wocjan 2016](https://doi.org/10.1016/j.disc.2016.01.021), *Conjectured bounds for the sum of squares of positive eigenvalues of a graph*; [Akbari, Kumar, Mohar & Pragada 2025](https://doi.org/10.37236/13467), *A Linear Lower Bound for the Square Energy of Graphs*; [Jiongsheng & Xinmao 1998](https://doi.org/10.1007/bf02683829), *Lower bound of the sum of positive eigenvalues of a graph*; [Tian & Wang 2022](https://doi.org/10.1016/j.laa.2022.07.008), *On the multiplicity of positive eigenvalues of a graph*


### Distance Chromatic Numbers, Partially Walk-Regular Graphs, and Polynomial Inertia Bounds

`PaperLib.Combinatorics.SpectralGraph.PowerInertia` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/PowerInertia.lean) · 78 public theorems · 5 definitions · 1,298 lines

This module develops the foundational spectral and combinatorial machinery for distance powers of finite simple graphs on top of `PaperLib.Combinatorics.SimpleGraph.DistancePower`, `PaperLib.Combinatorics.SimpleGraph.Spectrum`, `PaperLib.Combinatorics.SpectralGraph.FourCycleTrace`, `PaperLib.Analysis.Matrix.HermitianSpectralCount`, and `PaperLib.Combinatorics.GraphImmersion.Clique`:

1. **Distance chromatic numbers $\chi_k(G)$**: `SimpleGraph.distChromaticNum` defined as the chromatic number of the $k$-th distance power $G^{(k)}$, with base cases (`k = 0, 1`, `⊥`, `⊤`, empty graphs), monotonicity in both $k$ and $G$, isomorphism invariance, and the $\alpha_k$–$\chi_k$ packing bounds (`card_le_distIndepNum_mul_toNat_distChromaticNum`, `ceilDiv_distIndepNum_le_toNat_distChromaticNum`, `card_div_distIndepNum_le_toNat_distChromaticNum`).
2. **Elementary adjacency-power diagonal identities**: diagonal entries of $(A_G)^0$, $A_G$, and (reusing `SimpleGraph.adjMatrix_sq_apply_self` from `FourCycleTrace`) $(A_G)^2$, the local triangle finset `SimpleGraph.trianglesAt`, the length-$3$ closed-walk identity $((A_G)^3)_{vv} = 2 \cdot |G.\mathrm{trianglesAt}\;v|$, and the polynomial trace identity $\mathrm{tr}(p(A_G)) = \sum_i p(\lambda_i(G))$.
3. **`k`-partially walk-regular graphs**: `SimpleGraph.IsPartiallyWalkRegular` requiring $((A_G)^l)_{uu} = ((A_G)^l)_{vv}$ for all $l \le k$ and $u, v \in V$, closed-walk cardinality equivalence, universal $0$- and $1$-partial walk-regularity, $2$-partial walk-regularity for regular graphs, isomorphism invariance, vertex-transitivity sufficiency, and the constant-diagonal spectral average formula for polynomials of degree at most $k$.
4. **Extremal polynomial diagonal bounds**: `SimpleGraph.diagMin` ($w(p)$) and `SimpleGraph.diagMax` ($W(p)$), attainment by vertices, and collapse to the spectral average for $k$-partially walk-regular graphs.
5. **Abiad–Coutinho–Fiol (2019) polynomial inertia-type bounds**: `SimpleGraph.distIndepNum_le_inertia_poly` bounding $\alpha_k(G)$ by $\min\{|\{i : w(p) \le p(\lambda_i)\}|, |\{i : p(\lambda_i) \le W(p)\}|\}$ for every real polynomial $p$ of degree at most $k$, its specialization `SimpleGraph.IsPartiallyWalkRegular.distIndepNum_le_inertia_poly`, and the induced first lower bounds on $\chi_k(G)$ (`SimpleGraph.card_le_inertia_poly_mul_toNat_distChromaticNum`, `SimpleGraph.le_distChromaticNum_of_inertia_poly`).
6. **Concrete `[Nontrivial]` witnesses and separations**: exact computations and sharpness witnesses on `cycleGraph 4` ($C_4$), `pathGraph 4` ($P_4$), `completeGraph (Fin 3)` ($K_3$), and separation between `pathGraph 3` ($P_3$) and `cycleGraph 4` ($C_4$) for `SimpleGraph.IsPartiallyWalkRegular`.

**Main declarations**

- **Distance chromatic numbers**: `SimpleGraph.distChromaticNum`, `SimpleGraph.distChromaticNum_def`, `SimpleGraph.distChromaticNum_one`, `SimpleGraph.distChromaticNum_zero`, `SimpleGraph.distChromaticNum_of_isEmpty`, `SimpleGraph.distChromaticNum_bot`, `SimpleGraph.distChromaticNum_top`, `SimpleGraph.distChromaticNum_le_card`, `SimpleGraph.distChromaticNum_ne_top`, `SimpleGraph.distChromaticNum_pos`, `SimpleGraph.distChromaticNum_mono`, `SimpleGraph.distChromaticNum_mono_graph`, `SimpleGraph.distChromaticNum_congr`, `SimpleGraph.card_le_distIndepNum_mul_toNat_distChromaticNum`, `SimpleGraph.ceilDiv_distIndepNum_le_toNat_distChromaticNum`, `SimpleGraph.card_div_distIndepNum_le_toNat_distChromaticNum`.
- **Diagonal identities and `trianglesAt`**: `SimpleGraph.adjMatrix_pow_zero_apply_self`, `SimpleGraph.adjMatrix_apply_self`, `SimpleGraph.trianglesAt`, `SimpleGraph.trianglesAt_def`, `SimpleGraph.mem_trianglesAt_iff`, `SimpleGraph.mem_trianglesAt_iff_exists`, `SimpleGraph.adjMatrix_cube_apply_self`, `SimpleGraph.trace_aeval_adjMatrix_eq_sum_eval_adjEigenvalues`.
- **`k`-partially walk-regular graphs**: `SimpleGraph.IsPartiallyWalkRegular`, `SimpleGraph.isPartiallyWalkRegular_def`, `SimpleGraph.isPartiallyWalkRegular_iff_card_walk`, `SimpleGraph.IsPartiallyWalkRegular.anti`, `SimpleGraph.isPartiallyWalkRegular_zero`, `SimpleGraph.isPartiallyWalkRegular_one`, `SimpleGraph.IsRegularOfDegree.isPartiallyWalkRegular_two`, `SimpleGraph.Iso.adjMatrix_pow_apply`, `SimpleGraph.Iso.isPartiallyWalkRegular_iff`, `SimpleGraph.isPartiallyWalkRegular_of_forall_exists_iso`, `SimpleGraph.IsPartiallyWalkRegular.aeval_apply_diag_eq`, `SimpleGraph.IsPartiallyWalkRegular.aeval_apply_diag_eq_sum_eval_div`.
- **Diagonal extrema**: `SimpleGraph.diagMin`, `SimpleGraph.diagMax`, `SimpleGraph.diagMin_def`, `SimpleGraph.diagMax_def`, `SimpleGraph.diagMin_le`, `SimpleGraph.le_diagMax`, `SimpleGraph.diagMin_le_diagMax`, `SimpleGraph.exists_eq_diagMin`, `SimpleGraph.exists_eq_diagMax`, `SimpleGraph.IsPartiallyWalkRegular.diagMin_eq_apply`, `SimpleGraph.IsPartiallyWalkRegular.diagMax_eq_apply`, `SimpleGraph.IsPartiallyWalkRegular.diagMin_eq_diagMax`, `SimpleGraph.IsPartiallyWalkRegular.diagMin_eq_sum_eval_div`, `SimpleGraph.IsPartiallyWalkRegular.diagMax_eq_sum_eval_div`.
- **Abiad–Coutinho–Fiol (2019) inertia-type bounds**: `SimpleGraph.distIndepNum_le_inertia_poly`, `SimpleGraph.inertia_poly_pos`, `SimpleGraph.IsPartiallyWalkRegular.distIndepNum_le_inertia_poly`, `SimpleGraph.card_le_inertia_poly_mul_toNat_distChromaticNum`, `SimpleGraph.le_distChromaticNum_of_inertia_poly`, `SimpleGraph.ceilDiv_inertia_poly_le_toNat_distChromaticNum`, `SimpleGraph.IsPartiallyWalkRegular.card_le_inertia_poly_mul_toNat_distChromaticNum`, `SimpleGraph.IsPartiallyWalkRegular.le_distChromaticNum_of_inertia_poly`.
- **Concrete witnesses**: `SimpleGraph.isPartiallyWalkRegular_cycleGraph`, `SimpleGraph.distChromaticNum_cycleGraph_four_one`, `SimpleGraph.distIndepNum_cycleGraph_four_two`, `SimpleGraph.distChromaticNum_cycleGraph_four_two`, `SimpleGraph.charpoly_adjMatrix_cycleGraph_four`, `SimpleGraph.inertia_poly_cycleGraph_four_two_eq_one`, `SimpleGraph.distChromaticNum_pathGraph_four_one`, `SimpleGraph.distChromaticNum_pathGraph_four_two`, `SimpleGraph.distChromaticNum_pathGraph_four_three`, `SimpleGraph.diagMin_pathGraph_four_X_sq`, `SimpleGraph.diagMax_pathGraph_four_X_sq`, `SimpleGraph.not_isPartiallyWalkRegular_pathGraph_four_two`, `SimpleGraph.inertia_poly_pathGraph_four_X_sq_eq_two`, `SimpleGraph.isPartiallyWalkRegular_completeGraph`, `SimpleGraph.card_trianglesAt_completeGraph_fin_three`, `SimpleGraph.adjMatrix_cube_apply_self_completeGraph_fin_three`, `SimpleGraph.distChromaticNum_completeGraph_fin_three_one`, `SimpleGraph.isPartiallyWalkRegular_pathGraph_three_one`, `SimpleGraph.not_isPartiallyWalkRegular_pathGraph_three_two`, `SimpleGraph.card_trianglesAt_pathGraph_three`, `SimpleGraph.adjMatrix_cube_apply_self_pathGraph_three`.

**Literature-linked results**

- *theorem, close match* — Abiad–Coutinho–Fiol polynomial inertia-type bounds on k-independence and distance chromatic numbers with explicit cycle and path sharpness witnesses. (78 declarations; Abiad, Cioabă & Tait 2016; Dalfó, Fiol & Garriga 2009; Elphick & Wocjan 2017)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Abiad, Cioabă & Tait 2016](https://doi.org/10.1016/j.laa.2016.08.024), *Spectral bounds for the k-independence number of a graph*; [Dalfó, Fiol & Garriga 2009](https://doi.org/10.37236/136), *On k-Walk-Regular Graphs*; [Chellali, Favaron, Hansberg & Volkmann 2011](https://doi.org/10.1007/s00373-011-1040-3), *k-Domination and k-Independence in Graphs: A Survey*; [Elphick & Wocjan 2017](https://doi.org/10.37236/6404), *An Inertial Lower Bound for the Chromatic Number of a Graph*


### Principal Eigenvector, Principal Ratio, and Degree-Radius Spectral Gaps

`PaperLib.Combinatorics.SpectralGraph.PrincipalRatio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/PrincipalRatio.lean) · 35 public theorems · 2 definitions · 1,015 lines

Flags: 2 formalization caveats

This module develops the Perron–Frobenius principal eigenvector `SimpleGraph.principalEigenvector`, the principal eigenvector ratio `SimpleGraph.principalRatio`, distance/diameter exponential bounds on the principal ratio, regular spectral radius characterizations, the quadratic-mean degree lower bound on the adjacency spectral radius, and the Cioabă–Gregory–Nikiforov (2007) spectral gap lower bound `1 / (|V| * (diam(G) + 1)) ≤ Δ(G) - ρ(G)` for non-regular connected finite simple graphs, all under standard Lean axioms.

**Main declarations**

- **Principal eigenvector (`\label{def:specgraph-princratio-eigenvector}`, `\label{prop:specgraph-princratio-eigenvector-api}`)**: `SimpleGraph.principalEigenvector`, `SimpleGraph.principalEigenvector_def`, `SimpleGraph.principalEigenvector_congr`, `SimpleGraph.principalEigenvector_of_not_connected`, `SimpleGraph.Connected.principalEigenvector_pos`, `SimpleGraph.Connected.principalEigenvector_nonneg`, `SimpleGraph.Connected.principalEigenvector_ne_zero`, `SimpleGraph.Connected.dotProduct_principalEigenvector_self`, `SimpleGraph.Connected.adjMatrix_mulVec_principalEigenvector`, `SimpleGraph.Connected.sum_neighborFinset_principalEigenvector`, `SimpleGraph.Connected.principalEigenvector_eq_of_pos_unit`, `SimpleGraph.Connected.exists_pos_smul_principalEigenvector_of_nonneg_mulVec_eq_smul`, `SimpleGraph.Connected.principalEigenvector_comp_aut`, `SimpleGraph.Iso.principalEigenvector_comp`.
- **Principal ratio (`\label{def:specgraph-princratio-ratio}`, `\label{prop:specgraph-princratio-ratio-api}`)**: `SimpleGraph.principalRatio`, `SimpleGraph.principalRatio_def`, `SimpleGraph.principalRatio_of_not_connected`, `SimpleGraph.principalRatio_congr`, `SimpleGraph.Connected.principalRatio_eq_sup'_div_inf'`, `SimpleGraph.Connected.principalRatio_pos`, `SimpleGraph.Connected.one_le_principalRatio`, `SimpleGraph.Connected.div_le_principalRatio`, `SimpleGraph.Connected.exists_max_min_principalRatio`, `SimpleGraph.Iso.principalRatio_eq`, `SimpleGraph.Connected.principalRatio_eq_one_iff_isRegular`.
- **Distance & diameter bounds (`\label{thm:specgraph-princratio-diam-bounds}`)**: `SimpleGraph.Connected.principalEigenvector_div_le_adjSpectralRadius_pow_dist`, `SimpleGraph.Connected.principalRatio_le_adjSpectralRadius_pow_diam`, `SimpleGraph.Connected.principalRatio_le_maxDegree_pow_diam`, `SimpleGraph.Connected.principalRatio_le_card_sub_one_pow_diam`.
- **Regularity & quadratic-mean degree (`\label{thm:specgraph-princratio-regular-quad}`)**: `SimpleGraph.adjSpectralRadius_eq_of_isRegularOfDegree`, `SimpleGraph.IsRegularOfDegree.adjSpectralRadius_eq_of_connected`, `SimpleGraph.Connected.adjSpectralRadius_eq_maxDegree_iff_isRegular`, `SimpleGraph.sqrt_sum_sq_degree_div_card_le_adjSpectralRadius`.
- **Cioabă–Gregory–Nikiforov (2007) (`\label{thm:specgraph-princratio-cgn}`)**: `SimpleGraph.Connected.cioabaGregoryNikiforov_maxDegree_sub_adjSpectralRadius`.
- **Concrete witnesses (`\label{prop:specgraph-princratio-witnesses}`)**: `SimpleGraph.principalRatio_completeGraph_fin_three`, `SimpleGraph.principalRatio_pathGraph_three`, `SimpleGraph.cioabaGregoryNikiforov_pathGraph_three_witness`.

**Literature-linked results**

- *theorem, close match* — Uniform entry bounds on principal eigenvectors and proof of the Cioabă–Gregory–Nikiforov degree-radius spectral gap inequality. (35 declarations; Cioabă, Gregory & Nikiforov 2006; Tait & Tobin 2018; Tait & Tobin 2017)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Cioabă, Gregory & Nikiforov 2006](https://doi.org/10.1016/j.jctb.2006.07.006), *Extreme eigenvalues of nonregular graphs*; [Tait & Tobin 2018](https://doi.org/10.13001/1081-3810.3200), *Characterizing Graphs Of Maximum Principal Ratio*; [Tait & Tobin 2017](https://doi.org/10.1016/j.jctb.2017.04.006), *Three conjectures in extremal spectral graph theory*


### Adjacency and Degree Matrix Identities for Graph Operations, Splitting Graphs, and Coalescence

`PaperLib.Combinatorics.SpectralGraph.ProductMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/ProductMatrix.lean) · 50 public theorems · 4 definitions · 798 lines

This module develops two canonical graph constructions — the Sampathkumar–Walikar splitting graph `SimpleGraph.splittingGraph` and vertex coalescence (gluing) `SimpleGraph.vertexGlue` with its vertex-isolation equivalences `SimpleGraph.vertexIsolateEquiv` and `SimpleGraph.vertexGlueDecompEquiv` — together with exact degree, block-matrix, and Kronecker matrix formulas for the adjacency matrix `SimpleGraph.adjMatrix` and degree matrix `SimpleGraph.degMatrix` under all standard graph operations:

- **Splitting graph** $S(G)$ (`SimpleGraph.splittingGraph`);
- **Vertex coalescence** $G \cdot H$ (`SimpleGraph.vertexGlue`);
- **Disjoint union** $G \oplus_g H$ (`SimpleGraph.sum`);
- **Complete join** $G \vee H$ (`SimpleGraph.join`);
- **Cartesian (box) product** $G \mathbin{\square} H$ (`SimpleGraph.boxProd`, reusing `SimpleGraph.adjMatrix_boxProd` and `SimpleGraph.degree_boxProd`);
- **Direct (tensor) product** $G \times H$ (`SimpleGraph.tensorProd`);
- **Strong product** $G \boxtimes H$ (`SimpleGraph.strongProd`).

**Main declarations**

- **Splitting graph**: `SimpleGraph.splittingGraph`, `SimpleGraph.splittingGraph_def`, `SimpleGraph.instDecidableRelSplittingGraphAdj`, `SimpleGraph.splittingGraph_adj_inl_inl`, `SimpleGraph.splittingGraph_adj_inl_inr`, `SimpleGraph.splittingGraph_adj_inr_inl`, `SimpleGraph.splittingGraph_adj_inr_inr`, `SimpleGraph.degree_splittingGraph_inl`, `SimpleGraph.degree_splittingGraph_inr`, `SimpleGraph.adjMatrix_splittingGraph`, `SimpleGraph.degMatrix_splittingGraph`.
- **Vertex isolation and vertex coalescence (gluing)**: `SimpleGraph.vertexIsolateEquiv`, `SimpleGraph.vertexIsolateEquiv_def`, `SimpleGraph.vertexIsolateEquiv_apply_self`, `SimpleGraph.vertexIsolateEquiv_apply_of_ne`, `SimpleGraph.vertexIsolateEquiv_symm_apply_inl`, `SimpleGraph.vertexIsolateEquiv_symm_apply_inr`, `SimpleGraph.vertexGlue`, `SimpleGraph.vertexGlue_def`, `SimpleGraph.instDecidableRelVertexGlueAdj`, `SimpleGraph.vertexGlue_adj_inl_inl`, `SimpleGraph.vertexGlue_adj_inr_inr`, `SimpleGraph.vertexGlue_adj_inl_inr`, `SimpleGraph.vertexGlue_adj_inr_inl`, `SimpleGraph.vertexGlueDecompEquiv`, `SimpleGraph.vertexGlueDecompEquiv_def`, `SimpleGraph.vertexGlueDecompEquiv_apply_inl_self`, `SimpleGraph.vertexGlueDecompEquiv_apply_inl_of_ne`, `SimpleGraph.vertexGlueDecompEquiv_apply_inr`, `SimpleGraph.vertexGlueDecompEquiv_symm_apply_inl`, `SimpleGraph.vertexGlueDecompEquiv_symm_apply_inr_inl`, `SimpleGraph.vertexGlueDecompEquiv_symm_apply_inr_inr`, `SimpleGraph.degree_vertexGlue_inl_self`, `SimpleGraph.degree_vertexGlue_inl_of_ne`, `SimpleGraph.degree_vertexGlue_inr`, `SimpleGraph.reindex_vertexIsolateEquiv_adjMatrix`, `SimpleGraph.reindex_vertexIsolateEquiv_degMatrix`, `SimpleGraph.reindex_vertexGlueDecompEquiv_adjMatrix`, `SimpleGraph.reindex_vertexGlueDecompEquiv_degMatrix`.
- **Disjoint union and join matrices**: `SimpleGraph.adjMatrix_sum_eq_fromBlocks`, `SimpleGraph.degMatrix_sum`, `SimpleGraph.adjMatrix_join`, `SimpleGraph.degMatrix_join`.
- **Product degrees and matrices**: `SimpleGraph.degMatrix_boxProd`, `SimpleGraph.degree_tensorProd`, `SimpleGraph.adjMatrix_tensorProd`, `SimpleGraph.degMatrix_tensorProd`, `SimpleGraph.degree_strongProd`, `SimpleGraph.adjMatrix_strongProd`, `SimpleGraph.degMatrix_strongProd`, `SimpleGraph.adjMatrix_strongProd_eq_add`, `SimpleGraph.degMatrix_strongProd_eq_add`.
- **Concrete nontriviality witnesses**: `SimpleGraph.splittingGraph_fin_two_witness`, `SimpleGraph.vertexGlue_fin_two_witness`, `SimpleGraph.tensorProd_fin_two_witness`, `SimpleGraph.strongProd_fin_two_witness`.

**Literature-linked results**

- *theorem, close match* — Adjacency and degree matrix Kronecker identities for Cartesian, tensor, and strong products alongside splitting and vertex-gluing degree formulas. (50 declarations; Weichsel 1962; Godsil & McKay 1978)

**Sources**: [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Weichsel 1962](https://doi.org/10.1090/s0002-9939-1962-0133816-6), *The Kronecker Product of Graphs*; [Godsil & McKay 1978](https://doi.org/10.1017/s0004972700007760), *A new graph product and its spectrum*


### Splitting Fields, Algebraic Degrees, and Connectedness of Product Graphs

`PaperLib.Combinatorics.SpectralGraph.ProductSplittingField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/ProductSplittingField.lean) · 47 public theorems · 0 definitions · 894 lines

Splitting-field, algebraic-degree, and Cayley connectedness theorems on `SimpleGraph`:

1. **Kronecker products** (`boxProd`, `tensorProd`, `strongProd`): real characteristic polynomials, complex root sets over `ℚ`, `≤ G.splittingField ⊔ H.splittingField`, and integral equalities.
2. **Lexicographic product** (`lexProd`): `adjMatrix_lexProd` and regular-factor reduction `(G.lexProd H).splittingField = G.splittingField`.
3. **Cayley product graphs**: `rightCayley` product identities, generation and connectedness (including non-abelian `tensorProd` parity), and integral-factor reductions.
4. **Sharpness witnesses**: `P_3.tensorProd P_3`, `P_2.lexProd K_{1,4}`, and `2`-colorable tensor disconnectedness.

**Main declarations (all in `namespace SimpleGraph`)**

- `charpoly_adjMatrix_{boxProd,tensorProd,strongProd}_real`, `mem_rootSet_charpoly_adjMatrix_{boxProd,tensorProd,strongProd}_iff`, `splittingField_{boxProd,tensorProd,strongProd}_le`, `splittingField_tensorProd_bot`, `algebraicDegree_tensorProd_bot`, `{splittingField,algebraicDegree}_{boxProd,tensorProd,strongProd}_of_isIntegral`, `adjMatrix_lexProd`, `mem_rootSet_charpoly_adjMatrix_lexProd_regular_subset`, `exists_rootSet_lexProd_of_rootSet_left`, `{splittingField,algebraicDegree}_lexProd_of_isIntegral_regular`, `rightCayley_prod_*Iso`, `closure_prod{Box,Strong,Lex,Tensor}_eq_top`, `closure_prodLex_eq_top_of_nonempty`, `connected_rightCayley_prod{Box,Strong,Lex,Tensor}`, `connected_rightCayley_prodLex_of_nontrivial`, `{splittingField,algebraicDegree}_rightCayley_prod{Box,Tensor,Strong,Lex}_of_isIntegral`, `algebraicDegree_tensorProd_pathGraph_three_eq_one`, `not_isIntegralGraph_pathGraph_two_lexProd_k14`, `not_connected_tensorProd_of_colorable_two`.

**Literature-linked results**

- *theorem, close match* — Characteristic polynomial factorizations, eigenvalue splitting-field inclusions, and integrality preservation across Kronecker, lexicographic, and right-Cayley graph products. (47 declarations; Weichsel 1962; Godsil & McKay 1978; Babai 1979; Zieschang 1988)

**Sources**: [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Weichsel 1962](https://doi.org/10.1090/s0002-9939-1962-0133816-6), *The Kronecker Product of Graphs*; [Godsil & McKay 1978](https://doi.org/10.1017/s0004972700007760), *A new graph product and its spectrum*; [Babai 1979](https://doi.org/10.1016/0095-8956(79)90079-0), *Spectra of Cayley graphs*; [Zieschang 1988](https://doi.org/10.1016/0021-8693(88)90033-6), *Cayley graphs of finite groups*


### Hamiltonicity and Spanning-Tree Conjectures for Pseudorandom Graphs

`PaperLib.Combinatorics.SpectralGraph.PseudorandomConjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/PseudorandomConjectures.lean) · 8 public theorems · 3 definitions · 260 lines

Flags: states conjecture(s)

This module formulates two canonical open conjectures on spanning substructures of pseudorandom `(n, d, λ)`-graphs (`PaperLib.SimpleGraph.IsNDLambdaGraph`) under standard Lean axioms, together with their universe-polymorphic characterizations, distance-power Hamiltonicity consequence, and the unconditional `Δ ≤ 1` base case:

1. **Krivelevich–Sudakov Hamiltonicity Conjecture** (`PaperLib.SimpleGraph.KrivelevichSudakovConjecture`): existence of an absolute constant `C > 0` such that every `(n, d, λ)`-graph `G` with `C ≤ d / λ` is Hamiltonian, together with its universe-polymorphic equivalence and the implied Hamiltonicity of all positive distance powers `G.graphPower k` (`1 ≤ k`).
2. **Bounded-Degree Spanning Trees in Squares of Pseudorandom Graphs** (`PaperLib.SimpleGraph.PseudorandomSquareSpanningTreeConjecture`): for every maximum-degree bound `Δ : ℕ`, existence of `C > 0` such that for every `(n, d, λ)`-graph `G` with `C < d / λ` and every `n`-vertex tree `T` of maximum degree at most `Δ`, the graph square `G.graphPower 2` contains a copy of `T`, together with its universe-polymorphic equivalence and the unconditional base case `Δ ≤ 1` realized with `C = 2`.

**Main declarations**

- **Krivelevich–Sudakov Hamiltonicity conjecture**: `PaperLib.SimpleGraph.KrivelevichSudakovConjecture`, `PaperLib.SimpleGraph.krivelevichSudakovConjecture_iff`, `PaperLib.SimpleGraph.krivelevichSudakovConjecture_iff_forall_fintype`, `PaperLib.SimpleGraph.KrivelevichSudakovConjecture.exists_isHamiltonian_graphPower`.
- **Bounded-degree spanning trees in squares**: `PaperLib.SimpleGraph.PseudorandomSquareSpanningTreeConjecture`, `PaperLib.SimpleGraph.pseudorandomSquareSpanningTreeConjecture_iff`, `PaperLib.SimpleGraph.pseudorandomSquareSpanningTreeConjecture_iff_forall_fintype`, `PaperLib.SimpleGraph.not_isTree_of_forall_degree_le_one`, `PaperLib.SimpleGraph.isContained_graphPower_two_of_le_one`, `PaperLib.SimpleGraph.exists_isContained_graphPower_two_of_le_one`.

**Literature-linked results**

- *conjecture, close match* — Open Krivelevich-Sudakov Hamiltonicity conjecture (J. Graph Theory 42, 2003, 17-33, Conjecture 1.1; surveyed in Krivelevich-Sudakov 2006) asserting an absolute spectral-ratio threshold C &lt;= d / lambda guaranteeing Hamiltonicity of every (n, d, lambda)-graph. (1 declaration; Krivelevich & Sudakov 2006; Frieze & Krivelevich 2002)
- *conjecture, related* — Open conjecture of Krivelevich (2023, arXiv:2305.08442) asking whether every sufficiently expanding (n, d, lambda)-graph has a graph square containing every n-vertex tree of bounded maximum degree. (1 declaration; Krivelevich & Sudakov 2006; Bollobás 1998)
- *theorem, related* — Universe-polymorphic equivalences, distance-power Hamiltonicity implication, and unconditional degree-at-most-one base case for pseudorandom graph conjectures. (8 declarations; Krivelevich & Sudakov 2006; Alon & Chung 1988; Bollobás 1998)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Krivelevich & Sudakov 2006](https://doi.org/10.1007/978-3-540-32439-3_10), *Pseudo-random Graphs*; [Frieze & Krivelevich 2002](https://doi.org/10.1016/s0012-365x(01)00464-2), *Hamilton cycles in random subgraphs of pseudo-random graphs*; [Alon & Chung 1988](https://doi.org/10.1016/0012-365x(88)90189-6), *Explicit construction of linear sized tolerant networks*


### Pseudorandom `(n, d, λ)`-Graphs and Strict Expander Mixing

`PaperLib.Combinatorics.SpectralGraph.PseudorandomGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/PseudorandomGraph.lean) · 37 public theorems · 2 definitions · 774 lines

This module formalizes `(n, d, λ)`-pseudorandom regular graphs (`PaperLib.SimpleGraph.IsNDLambdaGraph`) on finite vertex sets without pre-assuming connectedness, identifies the top real adjacency eigenvalue `d` of arbitrary (possibly disconnected) `d`-regular graphs on nonempty finite vertex types, bridges `(n, d, λ)`-graphs to directed spectral expanders (`Digraph.IsSpectralExpander`) unconditionally and to connected undirected spectral expanders (`SimpleGraph.IsSpectralExpander`) whenever `λ < d`, establishes the second-moment trace variance bound `d * (n - d) ≤ (n - 1) * λ ^ 2` and the universal lower bound `1 ≤ λ` for `1 ≤ d`, proves both the non-strict and strict Alon–Chung Expander Mixing Lemmas, and determines exact `(n, d, λ)` thresholds for complete equipartite graphs, complete graphs, and disjoint unions of regular graphs.

**Main declarations**

- **Regular top eigenvalue and `(n, d, λ)`-graph API**: `PaperLib.SimpleGraph.IsRegularOfDegree.adjEigenvalues_zero_eq`, `PaperLib.SimpleGraph.IsNDLambdaGraph`, `PaperLib.SimpleGraph.isNDLambdaGraph_iff`, `PaperLib.SimpleGraph.IsNDLambdaGraph.card_eq`, `PaperLib.SimpleGraph.IsNDLambdaGraph.pos`, `PaperLib.SimpleGraph.IsNDLambdaGraph.card_pos`, `PaperLib.SimpleGraph.IsNDLambdaGraph.nonneg`, `PaperLib.SimpleGraph.IsNDLambdaGraph.nonempty`, `PaperLib.SimpleGraph.IsNDLambdaGraph.isRegularOfDegree`, `PaperLib.SimpleGraph.IsNDLambdaGraph.abs_adjEigenvalues_le`, `PaperLib.SimpleGraph.IsNDLambdaGraph.adjEigenvalues_zero_eq`, `PaperLib.SimpleGraph.IsNDLambdaGraph.d_lt_n`, `PaperLib.SimpleGraph.IsNDLambdaGraph.mono`, `PaperLib.SimpleGraph.IsNDLambdaGraph.of_isSpectralExpander`, `PaperLib.SimpleGraph.IsNDLambdaGraph.of_isSpectralExpander_of_card_eq`, `PaperLib.SimpleGraph.Iso.isNDLambdaGraph_iff`, `PaperLib.SimpleGraph.IsRegularOfDegree.isNDLambdaGraph_self`.
- **Directed bridge, connectedness under `λ < d`, and `IsSpectralExpander` equivalence**: `PaperLib.SimpleGraph.IsNDLambdaGraph.toDigraph_isSpectralExpander`, `PaperLib.SimpleGraph.IsNDLambdaGraph.connected_of_lt`, `PaperLib.SimpleGraph.IsNDLambdaGraph.isSpectralExpander_of_lt`, `PaperLib.SimpleGraph.isNDLambdaGraph_iff_isSpectralExpander_of_lt`.
- **Trace-square variance bound and `1 ≤ λ`**: `PaperLib.SimpleGraph.IsNDLambdaGraph.mul_sub_le_sub_one_mul_sq`, `PaperLib.SimpleGraph.IsNDLambdaGraph.one_le_lam`.
- **Non-strict and strict Expander Mixing Lemmas**: `PaperLib.SimpleGraph.IsNDLambdaGraph.abs_card_interedges_sub_le_density`, `PaperLib.SimpleGraph.IsNDLambdaGraph.abs_card_interedges_sub_div_le`, `PaperLib.SimpleGraph.IsNDLambdaGraph.abs_card_rel_interedges_sub_div_le`, `PaperLib.SimpleGraph.IsNDLambdaGraph.abs_two_mul_card_edgeFinset_induce_sub_le`, `PaperLib.SimpleGraph.IsNDLambdaGraph.abs_card_interedges_sub_div_lt_of_lam_pos`, `PaperLib.SimpleGraph.IsNDLambdaGraph.abs_card_interedges_sub_div_lt`, `PaperLib.SimpleGraph.IsNDLambdaGraph.abs_card_rel_interedges_sub_div_lt`.
- **Complete equipartite, complete, and disjoint-union families**: `PaperLib.SimpleGraph.isNDLambdaGraph_completeEquipartiteGraph_iff`, `PaperLib.SimpleGraph.isNDLambdaGraph_completeEquipartiteGraph`, `PaperLib.SimpleGraph.completeEquipartiteGraph_ne_top`, `PaperLib.SimpleGraph.isNDLambdaGraph_top_iff`, `PaperLib.SimpleGraph.isNDLambdaGraph_top`, `PaperLib.SimpleGraph.isNDLambdaGraph_sum_iff`, `PaperLib.SimpleGraph.isNDLambdaGraph_sum`, `PaperLib.SimpleGraph.isNDLambdaGraph_top_sum_top_iff`.

**Literature-linked results**

- *theorem, close match* — Alon–Chung expander mixing lemmas (non-strict and strict), regular top eigenvalue and connectedness bridge, trace-square variance bounds, and exact (n, d, lambda) determinations for complete equipartite graphs, complete graphs, and regular disjoint unions. (37 declarations; Alon & Chung 1988; Alon, Bruck, Naor et al. 1992; Alon, Krivelevich & Sudakov 1999; Frieze & Krivelevich 2002)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Alon & Chung 1988](https://doi.org/10.1016/0012-365x(88)90189-6), *Explicit construction of linear sized tolerant networks*; [Alon, Bruck, Naor et al. 1992](https://doi.org/10.1109/18.119713), *Construction of asymptotically good low-rate error-correcting codes through pseudo-random graphs*; [Alon, Krivelevich & Sudakov 1999](https://doi.org/10.1007/s004939970001), *List Coloring of Random and Pseudo-Random Graphs*; [Frieze & Krivelevich 2002](https://doi.org/10.1016/s0012-365x(01)00464-2), *Hamilton cycles in random subgraphs of pseudo-random graphs*; [Krivelevich, Sudakov & Szabó 2004](https://doi.org/10.1007/s00493-004-0025-8), *Triangle Factors In Sparse Pseudo-Random Graphs*


### The `q`-Distance Matrix, Exponential Distance Matrix, and Tree Determinant Formulas

`PaperLib.Combinatorics.SpectralGraph.QDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/QDistance.lean) · 51 public theorems · 4 definitions · 864 lines

This module develops the `q`-bracket `SimpleGraph.qBracket`, the `q`-distance matrix `SimpleGraph.qDistanceMatrix`, the exponential distance matrix `SimpleGraph.expDistanceMatrix`, the bordered `q`-distance matrix `SimpleGraph.qBorderedDistanceMatrix`, and the Bapat–Lal–Pati / Yan–Yeh determinant formulas for finite trees over an arbitrary commutative ring `R`, all proved under standard Lean axioms.

**Main declarations**

- **`q`-bracket (`SimpleGraph`)**: `qBracket`, `qBracket_def`, `qBracket_zero`, `qBracket_succ`, `qBracket_add_one`, `qBracket_one`, `qBracket_eval_one`, `qBracket_eval_zero`, `qBracket_neg_one`, `sub_one_mul_qBracket`, `qBracket_eq_div_of_ne_one`, `map_qBracket`, `qBracket_add`.
- **Distance matrices (`SimpleGraph`)**: `qDistanceMatrix`, `expDistanceMatrix`, `qBorderedDistanceMatrix`, `_def`/`_apply` APIs, `_self`, `isSymm_*`, `Iso.reindex_*`, `map_*`, `*_one`, and `sub_one_smul_qDistanceMatrix`.
- **Tree determinant formulas (`SimpleGraph.IsTree`)**: `det_expDistanceMatrix`, `det_qBorderedDistanceMatrix_of_subsingleton`, `det_qBorderedDistanceMatrix`, `det_qDistanceMatrix_of_subsingleton`, `det_qDistanceMatrix`, `det_qDistanceMatrix_zpow`, `det_distanceMatrix_of_subsingleton`, `det_distanceMatrix`.
- **Concrete witnesses and sharpness (`SimpleGraph`)**: `det_*_pathGraph_{two,three,four}`, `det_*_top_fin_three`, and `det_*_top_fin_three_ne`.

**Literature-linked results**

- *theorem, close match* — Proof of the Bapat–Lal–Pati q-distance and Yan–Yeh exponential distance determinant formulas for finite trees together with specialization to classical tree distance determinants. (51 declarations; Bapat, Lal & Pati 2006; Li, Su & Zhang 2013; Edelberg, Garey & Graham 1976; Boesch 1969)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Bapat, Lal & Pati 2006](https://doi.org/10.1016/j.laa.2005.12.023), *A q-analogue of the distance matrix of a tree*; [Li, Su & Zhang 2013](https://doi.org/10.7151/dmgt.1720), *On the determinant of q-distance matrix of a graph*; [Edelberg, Garey & Graham 1976](https://doi.org/10.1016/0012-365x(76)90003-0), *On the distance matrix of a tree*; [Boesch 1969](https://doi.org/10.1090/qam/265210), *Properties of the distance matrix of a tree*


### The $q$-Laplacian, Matching Polynomials, and Tree Immanant Expansion

`PaperLib.Combinatorics.SpectralGraph.QLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/QLaplacian.lean) · 47 public theorems · 14 definitions · 1,038 lines

This module develops the $q$-Laplacian matrix $L_q(G)$ of a finite simple graph, canonical two-cycle involutions in $\mathfrak{S}_n$, matching and binomial-inverted $q$-Laplacian polynomials, and the tree matching expansion of $\mathrm{Imm}^\mu(L_q(T))$:

1. **The $q$-Laplacian (`SimpleGraph.qLaplacian`)**: $L_q(G) = I + q^2(D(G) - I) - q A(G)$, specializing to $L(G)$ at $q = 1$ and $I$ at $q = 0$, together with ring-homomorphism and graph-isomorphism compatibility.
2. **Canonical involutions (`Equiv.Perm.twoCyclePerm`, `Equiv.Perm.twoCyclePartition`)**: canonical product of $j$ disjoint $2$-cycles in $\mathfrak{S}_n$ ($2j \le n$), cycle type $(2^j)$, sign $(-1)^j$, partition type $(2^j, 1^{n-2j})$, and Specht character conjugation invariance.
3. **Matching and $q$-Laplacian polynomials (`SimpleGraph.matchingCoeffPoly`, `SimpleGraph.qLaplacianPoly`, `SimpleGraph.qLaplacianGenPoly`)**: matching-permutation bijection `SimpleGraph.matchingFinsetsEquivMatchingPerms`, $m_j^G(t)$, $a_i^G(t) = \sum_{j=i}^{\lfloor n/2 \rfloor} (-1)^{j-i} \binom{j}{i} m_j^G(t)$, binomial inversion, bivariate generating polynomial $P_G(y)$, and isomorphism invariance.
4. **Tree immanant expansion (`SimpleGraph.IsTree.spechtImmanant_qLaplacian_eq`)**: proof that graph-compatible permutations on acyclic graphs are matching involutions, expanding $\mathrm{Imm}^\mu(L_q(T))$ in $a_i^T(q^2)$ and $\chi^\mu(\pi_j)$.

**Public declarations** (extracted from source; the module docstring lists none)

`qLaplacian`, `qLaplacian_def`, `qLaplacian_apply_same`, `qLaplacian_apply_of_ne`, `isSymm_qLaplacian`, `qLaplacian_one`, `qLaplacian_zero`, `map_qLaplacian`, `Iso.submatrix_qLaplacian`, `twoCyclePerm`, `twoCyclePerm_def`, `twoCyclePerm_eq_one_of_lt`, `twoCyclePerm_zero`, `twoCyclePerm_cycleType`, `twoCyclePerm_sq`, `sign_twoCyclePerm`, `twoCyclePerm_partition_parts`, `twoCyclePartition`, `twoCyclePartition_def`, `twoCyclePartition_parts`, `twoCyclePartition_succ_eq_adjoinOne`, `spechtChar_twoCyclePerm_eq_value`, `isConj_permCongr_twoCyclePerm`, `spechtChar_eq_twoCyclePerm_of_cycleType`, `IsMatchingPerm`, `isMatchingPerm_def`, `isMatchingPerm_iff`, `IsMatchingPerm.apply_apply`, `IsMatchingPerm.sq_eq_one`, `IsMatchingPerm.inv_eq`, `matchingPerms`, `matchingPerms_def`, `mem_matchingPerms_iff`, `matchingFinsetsEquivMatchingPerms`, `cycleType_matchingFinsetsEquivMatchingPerms`, `support_matchingFinsetsEquivMatchingPerms`, `matchingCoeffPoly`, `matchingCoeffPoly_def`, `matchingCoeffPoly_eq_zero_of_lt`, `qLaplacianPoly` …

**Literature-linked results**

- *theorem, close match* — Matching-permutation bijections and proof of the Bapat–Sivasubramanian hook-character immanant expansion of q-Laplacians of finite trees. (47 declarations; Nagar & Sivasubramanian 2017; Bapat & Sivasubramanian 2013; Merris 1994)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*; [Nagar & Sivasubramanian 2017](https://doi.org/10.1016/j.laa.2017.02.016), *Hook immanantal and Hadamard inequalities for q-Laplacians of trees*; [Bapat & Sivasubramanian 2013](https://doi.org/10.1007/978-81-322-1053-5_3), *The Third Immanant of q-Laplacian Matrices of Trees and Laplacians of Regular Graphs*; [Bapat, Lal & Pati 2006](https://doi.org/10.1016/j.laa.2005.12.023), *A q-analogue of the distance matrix of a tree*; [Merris 1994](https://doi.org/10.1016/0024-3795(94)90486-3), *Laplacian matrices of graphs: a survey*


### Rooted-Tree Dynamic Programming for the $q$-Laplacian Generating Polynomial

`PaperLib.Combinatorics.SpectralGraph.QLaplacianTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/QLaplacianTree.lean) · 19 public theorems · 12 definitions · 1,252 lines

This module establishes the rooted-tree dynamic programming decomposition and coefficientwise nonnegativity of the bivariate rooted-tree matching polynomials associated with `SimpleGraph.qLaplacian`:

1. **Sector finsets and root degree helpers (`SimpleGraph.IsTree.sectorFinset`, `SimpleGraph.IsTree.card_sectorFinset_lt`, `SimpleGraph.IsTree.childrenFinset_root_eq_neighborFinset`)**: finite rooted sectors, strict vertex-count drop onto child sectors, and identification of root children with neighbors.
2. **Rooted-tree matching polynomials (`SimpleGraph.rootedTreeFPoly`, `SimpleGraph.rootedTreeSPoly`, `SimpleGraph.qLaplacianGenPoly_eq_rootedTreeSPoly_sub`)**: the unmatched-root generating polynomial $F(G, r)$ and shifted-root generating polynomial $S(G, r)$ satisfying $P_G(y) = S(G, r) - t \, F(G, r)$ for every finite simple graph `G`.
3. **Child-sector DP and nonnegativity (`SimpleGraph.IsTree.rootedTreeFPoly_eq_prod`, `SimpleGraph.IsTree.rootedTreeGPoly`, `SimpleGraph.IsTree.rootedTreeSPoly_eq_add`, `SimpleGraph.IsTree.coeff_rootedTreeFPoly_nonneg`, `SimpleGraph.IsTree.coeff_rootedTreeGPoly_nonneg`, `SimpleGraph.IsTree.coeff_rootedTreeSPoly_nonneg`)**: recursive decomposition $F(T, r) = \prod_{c \in \mathrm{ch}(r)} S(T_c, c)$ and $S(T, r) = F(T, r) + t y \, G(T, r)$ yielding nonnegative integer coefficients in $(t, y)$ for $F(T, r)$, $G(T, r)$, and $S(T, r)$.

**Public declarations** (extracted from source; the module docstring lists none)

`IsTree.sectorFinset`, `IsTree.sectorFinset_def`, `IsTree.mem_sectorFinset_iff`, `IsTree.coe_sectorFinset`, `IsTree.self_mem_sectorFinset`, `IsTree.isTree_induce_sectorFinset`, `IsTree.card_sectorFinset_lt`, `IsTree.childrenFinset_root_eq_neighborFinset`, `rootedTreeFPoly`, `rootedTreeFPoly_def`, `rootedTreeFPoly_subsingleton`, `rootedTreeSPoly`, `rootedTreeSPoly_def`, `rootedTreeSPoly_subsingleton`, `qLaplacianGenPoly_eq_rootedTreeSPoly_sub`, `IsTree.rootedTreeFPoly_eq_prod`, `IsTree.rootedTreeGPoly`, `IsTree.rootedTreeGPoly_def`, `IsTree.rootedTreeGPoly_subsingleton`, `IsTree.rootedTreeSPoly_eq_add`, `IsTree.coeff_rootedTreeFPoly_nonneg`, `IsTree.coeff_rootedTreeGPoly_nonneg`, `IsTree.coeff_rootedTreeSPoly_nonneg`

**Literature-linked results**

- *theorem, close match* — Dynamic programming child-sector product decomposition for q-Laplacian generating polynomials on rooted trees and proof of coefficientwise nonnegativity. (19 declarations; Nagar & Sivasubramanian 2017; Bapat & Sivasubramanian 2013)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*; [Nagar & Sivasubramanian 2017](https://doi.org/10.1016/j.laa.2017.02.016), *Hook immanantal and Hadamard inequalities for q-Laplacians of trees*; [Bapat & Sivasubramanian 2013](https://doi.org/10.1007/978-81-322-1053-5_3), *The Third Immanant of q-Laplacian Matrices of Trees and Laplacians of Regular Graphs*


### Quantum Graph Homomorphisms, Quantum Distance-`k` Colorings, and Pinching Characterizations

`PaperLib.Combinatorics.SpectralGraph.QuantumColoring.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/QuantumColoring/Basic.lean) · 72 public theorems · 8 definitions · 1,360 lines

Flags: 1 formalization caveat

This module develops quantum graph homomorphisms, Mančinska–Roberson monotonicity for the Lovász $\vartheta$-number, quantum colorings, quantum distance-$k$ colorings, and their matrix-pinching characterizations on top of `PaperLib.Combinatorics.AssociationScheme.LovaszTheta`, `PaperLib.Combinatorics.SimpleGraph.DistancePower`, and `PaperLib.Combinatorics.SpectralGraph.QuantumColoring.Pinching`:

1. **Quantum homomorphisms and Mančinska–Roberson monotonicity (`SimpleGraph.IsQuantumHom`)**: projective-measurement graph homomorphisms, classical embeddings, isomorphism/subgraph functoriality, and `SimpleGraph.IsQuantumHom.lovaszTheta_compl_le` (`ϑ(Gᶜ) ≤ ϑ(Hᶜ)`).
2. **Quantum colorings and distance-`k` quantum colorings**: `SimpleGraph.IsQuantumColoring`, `SimpleGraph.IsQuantumColorable`, `SimpleGraph.quantumChromaticNumber` ($\chi_q(G)$), `SimpleGraph.IsQuantumDistColoring`, `SimpleGraph.IsQuantumDistColorable`, and `SimpleGraph.quantumDistChromaticNumber` ($\chi_q^{(k)}(G) = \chi_q(G^{(k)})$), with Lovász lower bounds, classical upper bounds, monotonicity, isomorphism invariance, and exact values on $\bot$, $\top$, and `cycleGraph 4`.
3. **Pinching characterizations & witnesses**: `SimpleGraph.blockDiagProj`, forward pinching vanishing for `M ⊗ₖ 1`, diagonal invariance, power and polynomial pinching theorems (`(A_G^ℓ - diag) ⊗ₖ 1` for `ℓ ≤ k` and `(p(A_G) - diag) ⊗ₖ 1` for `deg p ≤ k`), the `k = 1` adjacency corollary, converse pinching reconstruction `SimpleGraph.exists_isQuantumDistColoring_of_pinching` and `SimpleGraph.exists_isQuantumDistColoring_of_pinching_adjMatrix_pow`, and non-vacuity / sharpness witnesses (including `K_2` at `k = 2, ℓ = 2` showing necessity of diagonal subtraction).

**Main declarations**

- **Quantum homomorphisms**: `SimpleGraph.IsQuantumHom`, `SimpleGraph.isQuantumHom_def`, `SimpleGraph.isQuantumHom_iff`, `SimpleGraph.isQuantumHom_iff_adj`, `SimpleGraph.IsQuantumHom.of_hom`, `SimpleGraph.IsQuantumHom.congr`, `SimpleGraph.IsQuantumHom.mono_left`, `SimpleGraph.IsQuantumHom.mono_right`, `SimpleGraph.IsQuantumHom.lovaszTheta_compl_le`.
- **Quantum colorings & distance-`k` quantum colorings**: `SimpleGraph.IsQuantumColoring`, `SimpleGraph.isQuantumColoring_def`, `SimpleGraph.isQuantumColoring_iff`, `SimpleGraph.isQuantumColoring_iff_isQuantumHom_top`, `SimpleGraph.IsQuantumColoring.of_coloring`, `SimpleGraph.IsQuantumColoring.congr`, `SimpleGraph.IsQuantumColoring.mono`, `SimpleGraph.IsQuantumColoring.anti`, `SimpleGraph.IsQuantumColoring.comap`, `SimpleGraph.IsQuantumColorable`, `SimpleGraph.isQuantumColorable_def`, `SimpleGraph.isQuantumColorable_iff_exists_isQuantumHom_top`, `SimpleGraph.Colorable.isQuantumColorable`, `SimpleGraph.isQuantumColorable_of_isEmpty`, `SimpleGraph.isQuantumColorable_zero_iff`, `SimpleGraph.isQuantumColorable_one_iff`, `SimpleGraph.IsQuantumColorable.mono`, `SimpleGraph.IsQuantumColorable.of_hom`, `SimpleGraph.IsQuantumColorable.congr`, `SimpleGraph.IsQuantumColorable.lovaszTheta_compl_le`, `SimpleGraph.quantumChromaticNumber`, `SimpleGraph.quantumChromaticNumber_def`, `SimpleGraph.isQuantumColorable_quantumChromaticNumber`, `SimpleGraph.quantumChromaticNumber_le_of_isQuantumColorable`, `SimpleGraph.quantumChromaticNumber_le_iff`, `SimpleGraph.quantumChromaticNumber_le_chromaticNumber_toNat`, `SimpleGraph.cast_quantumChromaticNumber_le_chromaticNumber`, `SimpleGraph.lovaszTheta_compl_le_quantumChromaticNumber`, `SimpleGraph.quantumChromaticNumber_mono_of_hom`, `SimpleGraph.quantumChromaticNumber_congr`, `SimpleGraph.quantumChromaticNumber_of_isEmpty`, `SimpleGraph.quantumChromaticNumber_bot`, `SimpleGraph.quantumChromaticNumber_top`, `SimpleGraph.quantumChromaticNumber_cycleGraph_four`, `SimpleGraph.IsQuantumDistColoring`, `SimpleGraph.isQuantumDistColoring_def`, `SimpleGraph.isQuantumDistColoring_iff`, `SimpleGraph.isQuantumDistColoring_one_iff`, `SimpleGraph.isQuantumDistColoring_zero_iff`, `SimpleGraph.IsQuantumDistColoring.anti`, `SimpleGraph.IsQuantumDistColoring.anti_graph`, `SimpleGraph.IsQuantumDistColoring.of_coloring`, `SimpleGraph.IsQuantumDistColorable`, `SimpleGraph.isQuantumDistColorable_def`, `SimpleGraph.isQuantumDistColorable_one_iff`, `SimpleGraph.quantumDistChromaticNumber`, `SimpleGraph.quantumDistChromaticNumber_def`, `SimpleGraph.quantumDistChromaticNumber_one`, `SimpleGraph.quantumDistChromaticNumber_zero`, `SimpleGraph.quantumDistChromaticNumber_le_distChromaticNumber`, `SimpleGraph.cast_quantumDistChromaticNumber_le_chromaticNumber`, `SimpleGraph.lovaszTheta_compl_graphPower_le_quantumDistChromaticNumber`, `SimpleGraph.quantumDistChromaticNumber_congr`, `SimpleGraph.quantumDistChromaticNumber_mono`, `SimpleGraph.quantumDistChromaticNumber_mono_graph`.
- **Pinching characterizations & witnesses**: `SimpleGraph.blockDiagProj`, `SimpleGraph.blockDiagProj_def`, `SimpleGraph.blockDiagProj_apply`, `SimpleGraph.blockDiagProj_eq_sum_single_kronecker`, `SimpleGraph.IsQuantumDistColoring.isStarProjection_blockDiagProj`, `SimpleGraph.IsQuantumDistColoring.sum_blockDiagProj_eq_one`, `SimpleGraph.IsQuantumDistColoring.pinching_kronecker_one_eq_zero`, `SimpleGraph.IsQuantumDistColoring.pinching_diagonal_kronecker_one`, `SimpleGraph.IsQuantumDistColoring.pinching_adjMatrix_pow_sub_diag_eq_zero`, `SimpleGraph.IsQuantumDistColoring.pinching_aeval_adjMatrix_sub_diag_eq_zero`, `SimpleGraph.IsQuantumColoring.pinching_adjMatrix_kronecker_one`, `SimpleGraph.exists_isQuantumDistColoring_of_pinching`, `SimpleGraph.exists_isQuantumDistColoring_of_pinching_adjMatrix_pow`, `SimpleGraph.exists_quantumDistColoring_two_top_fin_two_pinching_adjMatrix_sq_ne_zero`, `SimpleGraph.not_isQuantumColorable_one_top_fin_two`, `SimpleGraph.quantumDistChromaticNumber_cycleGraph_four_two`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Quantum graph homomorphisms, quantum chromatic number, and orthogonal projection colorings. (72 declarations; Cameron, Montanaro, Newman et al. 2007; Mančinska & Roberson 2016; Paulsen & Todorov 2015)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Cameron, Montanaro, Newman et al. 2007](https://doi.org/10.37236/999), *On the Quantum Chromatic Number of a Graph*; [Mančinska & Roberson 2016](https://doi.org/10.1016/j.jctb.2015.12.009), *Quantum homomorphisms*; [Paulsen & Todorov 2015](https://doi.org/10.1093/qmath/hav004), *Quantum Chromatic Numbers via Operator Systems*


### Matrix Pinching and Elphick–Wocjan Unitary Averaging

`PaperLib.Combinatorics.SpectralGraph.QuantumColoring.Pinching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/QuantumColoring/Pinching.lean) · 22 public theorems · 3 definitions · 387 lines

This module develops matrix pinching and the Elphick–Wocjan unitary averaging calculus on top of `PaperLib.Analysis.Matrix.HermitianSpectralCount`:

1. **Matrix pinching (`Matrix.pinching`, `Matrix.pinchingLinearMap`)**: linearity, preservation of `1` by a complete family of idempotents, left/right absorption under pairwise orthogonality, commutation with fixed points (`Matrix.commute_of_pinching_eq_self`), and Hermiticity.
2. **Elphick–Wocjan Fourier unitary averaging (`Matrix.elphickWocjanUnitary`)**: the unitary `U := ∑ s : Fin c, exp(2πi s / c) • P s`, its spectral powers `U ^ k`, the averaging identity `c • pinching P X = ∑ k, (U ^ k) * X * (U ^ k)ᴴ`, and the zero-pinching equivalence `pinching P X = 0 ↔ -X = ∑ k ∈ Finset.univ.erase 0, (U ^ k) * X * (U ^ k)ᴴ`.

**Main declarations**

- `Matrix.pinching`, `Matrix.pinching_def`, `Matrix.pinching_zero`, `Matrix.pinching_add`, `Matrix.pinching_sum`, `Matrix.pinching_neg`, `Matrix.pinching_sub`, `Matrix.pinching_smul`, `Matrix.pinchingLinearMap`, `Matrix.pinchingLinearMap_apply`, `Matrix.pinching_one`, `Matrix.mul_pinching_of_pairwise`, `Matrix.pinching_mul_of_pairwise`, `Matrix.commute_of_pinching_eq_self_of_pairwise`, `Matrix.commute_of_pinching_eq_self`, `Matrix.pinching_conjTranspose`, `Matrix.IsHermitian.pinching`.
- `Matrix.elphickWocjanUnitary`, `Matrix.elphickWocjanUnitary_def`, `Matrix.elphickWocjanUnitary_apply`, `Matrix.elphickWocjanUnitary_mul_conjTranspose`, `Matrix.elphickWocjanUnitary_conjTranspose_mul`, `Matrix.elphickWocjanUnitary_pow_eq`, `Matrix.smul_pinching_eq_sum_elphickWocjanUnitary`, `Matrix.pinching_eq_zero_iff_neg_eq_sum_unitary`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Matrix pinching operators and Elphick-Wocjan unitary spectral bounds for quantum coloring. (22 declarations; Elphick & Wocjan 2019; Cameron, Montanaro, Newman et al. 2007; Mančinska & Roberson 2016)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Elphick & Wocjan 2019](https://doi.org/10.1016/j.jcta.2019.06.008), *Spectral lower bounds for the quantum chromatic number of a graph*; [Cameron, Montanaro, Newman et al. 2007](https://doi.org/10.37236/999), *On the Quantum Chromatic Number of a Graph*; [Mančinska & Roberson 2016](https://doi.org/10.1016/j.jctb.2015.12.009), *Quantum homomorphisms*


