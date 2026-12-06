# Spectral Graph — Weighted – ZhaiShu

Area `PaperLib.Combinatorics.SpectralGraph` of DeepMind's PaperLib: 310 modules, 11,703 public theorems, 1,828 definitions. This file is part 7 of 7 (14 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Weighted/Basic` | 132 | Canonical Weighted Graphs, Effective Resistance, Cuts, and Weighted Cheeger Constant |
| `Weighted/Laplacian` | 63 | Weighted Combinatorial and Normalized Laplacians, Spectrum, and Bipartiteness |
| `Weighted/LaplacianCheeger` | 9 | Weighted Discrete Coarea, Sweep Cuts, and Two-Sided Weighted Cheeger Inequality |
| `WeightedConnectivity` | 29 | Weighted Graph Algebraic Connectivity and Semidefinite Characterization |
| `WeightedDegreeBounds` | 38 | Weighted Graph Degree–Eigenvalue Bounds (Farber–Kaminer) |
| `WeightedGroverWalk` | 53 | Weighted Discrete-Time Grover Walks and Exact Spectral Mapping |
| `WeightedHoffman` | 19 | Weighted Hoffman Ratio Bound for Cross-Independent Vertex Sets |
| `WeightedHoffmanExt` | 29 | Weighted Hoffman Ratio Bound and Equality-Case Eigenspace Characterization |
| `WeightedLaplacian` | 36 | Edge-Weighted Graph Laplacian Spectra, Rayleigh Sandwich, and Loewner Monotonicity |
| `WeightedLaplacian/AlgebraicConnectivity` | 69 | Weighted Undirected Graph Laplacians, Incidence Matrices, and Algebraic Connectivity |
| `WeightedLaplacian/KronReduction` | 23 | Kron Reduction for Weighted Graph Laplacians |
| `WeightedLaplacianSpectrum` | 22 | Weighted Laplacian Spectrum, Connected Components, and Normalized Affinity |
| `WeightedRayleigh` | 25 | Weighted Graph Laplacians, Variational Algebraic Connectivity, and Rayleigh Bounds |
| `ZhaiShu` | 25 | Zhai–Shu and Lin–Ning–Wu Spectral Extremal Theorems for Triangle-Free Non-Bipartite Graphs |

### Canonical Weighted Graphs, Effective Resistance, Cuts, and Weighted Cheeger Constant

`PaperLib.Combinatorics.SpectralGraph.Weighted.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/Weighted/Basic.lean) · 132 public theorems · 25 definitions · 1,360 lines

Flags: 1 formalization caveat

This module defines universe-polymorphic, loopless, symmetric, nonnegative real-weighted undirected graphs `Combinatorics.WeightedGraph V` together with:

1. **Core structure & operations**: support simple graph `supportGraph`, connectedness `Connected`, unit-weight embedding `ofSimpleGraph`, induced weighted subgraphs `induce`, relabelling `map`, nonnegative scaling `scale`, and edgewise addition `add`.
2. **Resistor-network equivalence & effective resistance**: canonical equivalence `resistorNetworkEquiv : WeightedGraph V ≃ ElectricalNetwork.ResistorNetwork V`, effective resistance `effectiveResistance` and conductance `effectiveConductance`, Thomson/Dirichlet duality, Rayleigh monotonicity, scaling, isomorphism invariance, and Foster's first theorem.
3. **Weighted degrees, volume, and handshaking**: `weightMatrix`, `weightedDegree`, `volume`, `totalVolume`, and the weighted handshaking identities (both as double sums and over support edges).
4. **Cuts, conductance, and weighted Cheeger constant**: `cutWeight`, boundary cut bounds, `conductance`, `cheegerCuts`, `cheegerConst`, scale and isomorphism invariance, connectedness characterization, and exact compatibility with `SimpleGraph.cheegerConstant`.
5. **Non-degenerate witnesses**: weighted paths `weightedPath3` (with unequal weights `(1, 2)` and series effective resistance) and weighted 4-cycles `weightedCycle4` (with alternating weights `(1, 2, 1, 2)` and exact conductance `1 / 3`).

**Main declarations**

- `Combinatorics.WeightedGraph`, `Combinatorics.WeightedGraph.supportGraph`, `Combinatorics.WeightedGraph.Connected`, `Combinatorics.WeightedGraph.zero`, `Combinatorics.WeightedGraph.ofSimpleGraph`, `Combinatorics.WeightedGraph.induce`, `Combinatorics.WeightedGraph.map`, `Combinatorics.WeightedGraph.scale`, `Combinatorics.WeightedGraph.add`.
- `Combinatorics.WeightedGraph.toResistorNetwork`, `Combinatorics.WeightedGraph.ofResistorNetwork`, `Combinatorics.WeightedGraph.resistorNetworkEquiv`, `Combinatorics.WeightedGraph.effectiveResistance`, `Combinatorics.WeightedGraph.effectiveConductance`, `Combinatorics.WeightedGraph.effectiveResistance_anti_of_le`, `Combinatorics.WeightedGraph.foster_first_theorem`.
- `Combinatorics.WeightedGraph.weightMatrix`, `Combinatorics.WeightedGraph.weightedDegree`, `Combinatorics.WeightedGraph.volume`, `Combinatorics.WeightedGraph.totalVolume`, `Combinatorics.WeightedGraph.totalVolume_eq_sum_sum_weight`, `Combinatorics.WeightedGraph.totalVolume_eq_two_mul_sum_edgeFinset`.
- `Combinatorics.WeightedGraph.cutWeight`, `Combinatorics.WeightedGraph.conductance`, `Combinatorics.WeightedGraph.cheegerCuts`, `Combinatorics.WeightedGraph.cheegerConst`, `Combinatorics.WeightedGraph.cheegerConst_eq_zero_iff`, `Combinatorics.WeightedGraph.cheegerConst_scale`, `Combinatorics.WeightedGraph.cheegerConst_map`, `Combinatorics.WeightedGraph.cheegerConst_ofSimpleGraph`.
- `Combinatorics.WeightedGraph.weightedPath3`, `Combinatorics.WeightedGraph.weightedCycle4`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Undirected weighted graphs, weighted degree conductance, and Cheeger constant. (132 declarations; Ghosh, Boyd & Saberi 2008; Friedland & Nabben 2002; Mohar 1997)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Ghosh, Boyd & Saberi 2008](https://doi.org/10.1137/050645452), *Minimizing Effective Resistance of a Graph*; [Friedland & Nabben 2002](https://doi.org/10.1002/jgt.10037), *On Cheeger-type inequalities for weighted graphs*; [Mohar 1997](https://doi.org/10.1007/978-94-015-8937-6_6), *Some applications of Laplace eigenvalues of graphs*


### Weighted Combinatorial and Normalized Laplacians, Spectrum, and Bipartiteness

`PaperLib.Combinatorics.SpectralGraph.Weighted.Laplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/Weighted/Laplacian.lean) · 63 public theorems · 6 definitions · 1,196 lines

This module develops the combinatorial and symmetric normalized Laplacians and spectral theory for finite weighted graphs `Combinatorics.WeightedGraph V`:

1. **Combinatorial weighted Laplacian `combLaplacian`**: `L_G = D_G - W_G`, symmetry, positive semidefiniteness, exact Dirichlet quadratic-form identity `x ⬝ᵥ (L_G *ᵥ x) = (1 / 2) ∑ u, ∑ v, w(u, v) (x u - x v)^2`, equality with resistor-network Dirichlet energy, and exact kernel characterization as functions locally constant on connected components of `G.supportGraph` (`dim ker L_G = #components`).
2. **Symmetric normalized weighted Laplacian `normLaplacian`**: `ℒ_G = D_G^{-1/2} L_G D_G^{-1/2}` (agreeing with `I - D_G^{-1/2} W_G D_G^{-1/2}` whenever all weighted degrees are positive, and with `SimpleGraph.normLapMatrix` on unit-weight graphs), symmetry, congruence identities, Dirichlet quadratic form, `PosSemidef`, and dual signless identity establishing `ℒ_G ≤ 2 I`.
3. **Normalized spectrum & bipartiteness**: ascending eigenvalue enumeration `normLapEigenvalue : Fin (Fintype.card V) → ℝ` inside `[0, 2]`, kernel dimension equal to the number of connected components, `0 < λ₁ ↔ G.Connected`, and the exact bipartite characterization: `2 ∈ Set.range G.normLapEigenvalue` if and only if `G.supportGraph` has a nontrivial bipartite connected component.

**Main declarations**

- `Combinatorics.WeightedGraph.combLaplacian`, `Combinatorics.WeightedGraph.combLaplacian_eq_outLaplacian`, `Combinatorics.WeightedGraph.posSemidef_combLaplacian`, `Combinatorics.WeightedGraph.dotProduct_combLaplacian_mulVec`, `Combinatorics.WeightedGraph.dotProduct_combLaplacian_mulVec_eq_dirichletEnergy`, `Combinatorics.WeightedGraph.combLaplacian_mulVec_eq_zero_iff_adj`, `Combinatorics.WeightedGraph.combLaplacian_mulVec_eq_zero_iff_reachable`, `Combinatorics.WeightedGraph.combLaplacian_mulVec_eq_zero_iff_exists_connectedComponent`, `Combinatorics.WeightedGraph.finrank_ker_toLin'_combLaplacian`.
- `Combinatorics.WeightedGraph.sqrtDegMatrix`, `Combinatorics.WeightedGraph.invSqrtDegMatrix`, `Combinatorics.WeightedGraph.normLaplacian`, `Combinatorics.WeightedGraph.normLaplacian_eq_one_sub`, `Combinatorics.WeightedGraph.sqrtDegMatrix_mul_normLaplacian_mul_sqrtDegMatrix`, `Combinatorics.WeightedGraph.posSemidef_normLaplacian`, `Combinatorics.WeightedGraph.dotProduct_normLaplacian_mulVec`, `Combinatorics.WeightedGraph.two_mul_dotProduct_sub_normLaplacian_mulVec`, `Combinatorics.WeightedGraph.posSemidef_two_smul_one_sub_normLaplacian`.
- `Combinatorics.WeightedGraph.normLapEigenvalue`, `Combinatorics.WeightedGraph.normLapEigenvalue_mem_Icc`, `Combinatorics.WeightedGraph.normLapEigenvalue_eq_of_orthonormalBasis`, `Combinatorics.WeightedGraph.mem_range_normLapEigenvalue_iff`, `Combinatorics.WeightedGraph.normLapEigenvalue_zero`, `Combinatorics.WeightedGraph.finrank_ker_toLin'_normLaplacian`, `Combinatorics.WeightedGraph.card_normLapEigenvalue_eq_zero`, `Combinatorics.WeightedGraph.normLapEigenvalue_one_pos_iff_connected`, `Combinatorics.WeightedGraph.two_mem_range_normLapEigenvalue_iff`, `Combinatorics.WeightedGraph.Connected.normLapEigenvalue_last_eq_two_iff_isBipartite`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Combinatorial and normalized weighted graph Laplacians and spectral Cheeger inequalities. (63 declarations; Ghosh, Boyd & Saberi 2008; Friedland & Nabben 2002; Mohar 1997)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Ghosh, Boyd & Saberi 2008](https://doi.org/10.1137/050645452), *Minimizing Effective Resistance of a Graph*; [Friedland & Nabben 2002](https://doi.org/10.1002/jgt.10037), *On Cheeger-type inequalities for weighted graphs*; [Mohar 1997](https://doi.org/10.1007/978-94-015-8937-6_6), *Some applications of Laplace eigenvalues of graphs*


### Weighted Discrete Coarea, Sweep Cuts, and Two-Sided Weighted Cheeger Inequality

`PaperLib.Combinatorics.SpectralGraph.Weighted.LaplacianCheeger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/Weighted/LaplacianCheeger.lean) · 9 public theorems · 0 definitions · 901 lines

This module establishes the discrete coarea / sweep-cut averaging machinery and the two-sided weighted Cheeger inequality relating the first nontrivial normalized Laplacian eigenvalue `λ₁(ℒ_G)` to the weighted Cheeger constant `h_G`, proved unconditionally under standard Lean axioms:

1. **Weighted discrete coarea & sweep-cut threshold existence**: for any nonnegative `ϕ : V → ℝ` whose positive support has at most half the total volume, exact threshold-level decomposition yields both a concrete sweep cut `S = {u | t ≤ ϕ u} ∈ G.cheegerCuts` satisfying `φ_G(S) * ∑ u, d_G(u) ϕ(u) ≤ (1 / 2) ∑ u, ∑ v, w(u, v) |ϕ(u) - ϕ(v)|` (`PaperLib.Combinatorics.WeightedGraph.exists_sweepCut_conductance_le`) and the weighted coarea inequality `h_G * ∑ u, d_G(u) ϕ(u) ≤ (1 / 2) ∑ u, ∑ v, w(u, v) |ϕ(u) - ϕ(v)|` (`PaperLib.Combinatorics.WeightedGraph.weighted_coarea_inequality`).
2. **Two-sided weighted Cheeger inequality**:
- Upper bound (`PaperLib.Combinatorics.WeightedGraph.weighted_cheeger_upper`): `λ₁(ℒ_G) ≤ 2 * h_G` unconditionally for `2 ≤ Fintype.card V`.
- Lower bound (`PaperLib.Combinatorics.WeightedGraph.weighted_cheeger_lower`, `PaperLib.Combinatorics.WeightedGraph.Connected.weighted_cheeger_lower`): `h_G^2 / 2 ≤ λ₁(ℒ_G)` whenever `2 ≤ Fintype.card V` and `∀ v, 0 < d_G(v)`.
- Combined two-sided bound (`PaperLib.Combinatorics.WeightedGraph.weighted_cheeger_inequality`).
3. **Non-degenerate spectral & Cheeger witnesses**: exact spectrum `(0, 2/3, 4/3, 2)` on `weightedCycle4 1 2` (`PaperLib.Combinatorics.WeightedGraph.normLapEigenvalue_weightedCycle4_one_two`), witnessing exact upper-Cheeger sharpness `λ₁ = 2 h_G`, strict lower bound `h_G^2 / 2 < λ₁`, and `2 ∈ spec` (`PaperLib.Combinatorics.WeightedGraph.weightedCycle4_one_two_cheeger_sharp`), alongside `ofSimpleGraph (⊤ : SimpleGraph (Fin 3))` witnessing `2 ∉ spec` for a non-bipartite graph (`PaperLib.Combinatorics.WeightedGraph.two_notMem_range_normLapEigenvalue_complete3`).

**Main results**

- `PaperLib.Combinatorics.WeightedGraph.exists_sweepCut_conductance_le`, `PaperLib.Combinatorics.WeightedGraph.weighted_coarea_inequality`.
- `PaperLib.Combinatorics.WeightedGraph.weighted_cheeger_upper`, `PaperLib.Combinatorics.WeightedGraph.weighted_cheeger_lower`, `PaperLib.Combinatorics.WeightedGraph.Connected.weighted_cheeger_lower`, `PaperLib.Combinatorics.WeightedGraph.weighted_cheeger_inequality`.
- `PaperLib.Combinatorics.WeightedGraph.normLapEigenvalue_weightedCycle4_one_two`, `PaperLib.Combinatorics.WeightedGraph.weightedCycle4_one_two_cheeger_sharp`, `PaperLib.Combinatorics.WeightedGraph.two_notMem_range_normLapEigenvalue_complete3`.

**Sources**: [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*


### Weighted Graph Algebraic Connectivity and Semidefinite Characterization

`PaperLib.Combinatorics.SpectralGraph.WeightedConnectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/WeightedConnectivity.lean) · 29 public theorems · 3 definitions · 819 lines

Flags: 2 formalization caveats

This module develops the variational theory of the algebraic connectivity (Fiedler value) for real symmetric matrices and finite undirected weighted graphs (`ElectricalNetwork.ResistorNetwork`), together with concavity of affine matrix pencils and the exact linear matrix inequality (LMI) characterization via the centering orthogonal projection `Matrix.centeringProj`:

1. **Matrix Fiedler value**: `Matrix.fiedlerValue` defined variationally as the infimum of `u ⬝ᵥ L.mulVec u` over unit mean-zero vectors `u : V → ℝ` (`∑ x, u x ^ 2 = 1`, `∑ x, u x = 0`), Rayleigh lower bounds, Fiedler eigenvector attainment, and `IsLeast` characterization for symmetric matrices annihilating `1`.
2. **Weighted graph algebraic connectivity**: `ElectricalNetwork.ResistorNetwork.algebraicConnectivity`, identification with `Matrix.fiedlerValue N.laplacianMatrix` and `SimpleGraph.algebraicConnectivity`, Fiedler's connectivity criterion (`0 < N.algebraicConnectivity ↔ N.Connected`), edge-weight monotonicity, and first-order Fiedler perturbation upper bounds under parallel weight addition and single-edge augmentation (`ElectricalNetwork.singleEdgeNetwork`).
3. **Concavity and semidefinite characterization**: concavity of `x ↦ Matrix.fiedlerValue (Matrix.lmiEval L₀ L x)` on convex sets, exact LMI equivalence `s • Matrix.centeringProj V ≤ L ↔ s ≤ Matrix.fiedlerValue L`, and dimensionality sharpness when `|V|⁻¹` is replaced by `J⁻¹` for `J > |V|`.

**Main declarations**

- **Symmetric matrix Fiedler value**: `Matrix.fiedlerValue`, `Matrix.fiedlerValue_def`, `Matrix.fiedlerValue_of_subsingleton`, `Matrix.fiedlerValue_le_dotProduct`, `Matrix.fiedlerValue_mul_sum_sq_le`, `Matrix.exists_unit_eigenvector_fiedlerValue`, `Matrix.isLeast_fiedlerValue`, `Matrix.fiedlerValue_le_of_eigenvector`.
- **Weighted network algebraic connectivity and perturbation bounds**: `ElectricalNetwork.ResistorNetwork.algebraicConnectivity`, `ElectricalNetwork.ResistorNetwork.algebraicConnectivity_def`, `ElectricalNetwork.ResistorNetwork.algebraicConnectivity_eq_fiedlerValue`, `ElectricalNetwork.ResistorNetwork.algebraicConnectivity_eq_sInf_laplacianMatrix`, `ElectricalNetwork.ResistorNetwork.algebraicConnectivity_of_subsingleton`, `ElectricalNetwork.ResistorNetwork.algebraicConnectivity_nonneg`, `ElectricalNetwork.ResistorNetwork.algebraicConnectivity_mul_sum_sq_le`, `ElectricalNetwork.ResistorNetwork.algebraicConnectivity_mul_sum_sq_le_laplacianMatrix`, `ElectricalNetwork.ResistorNetwork.exists_unit_eigenvector_algebraicConnectivity`, `ElectricalNetwork.ResistorNetwork.isLeast_algebraicConnectivity`, `ElectricalNetwork.ResistorNetwork.algebraicConnectivity_le_of_eigenvector`, `ElectricalNetwork.ResistorNetwork.algebraicConnectivity_pos_iff_connected`, `ElectricalNetwork.ResistorNetwork.algebraicConnectivity_mono`, `ElectricalNetwork.ResistorNetwork.algebraicConnectivity_add_le`, `ElectricalNetwork.singleEdgeNetwork`, `ElectricalNetwork.singleEdgeNetwork_conductance`, `ElectricalNetwork.dirichletEnergy_singleEdgeNetwork`, `ElectricalNetwork.ResistorNetwork.algebraicConnectivity_add_singleEdge_le`, `SimpleGraph.resistorNetwork_algebraicConnectivity`.
- **Concavity and semidefinite characterization**: `Matrix.concaveOn_fiedlerValue`, `Matrix.concaveOn_fiedlerValue_lmiEval`, `Matrix.smul_centeringProj_le_iff_le_fiedlerValue`, `ElectricalNetwork.ResistorNetwork.smul_centeringProj_le_laplacianMatrix_iff`, `Matrix.not_smul_one_sub_inv_allOnes_le_of_lt`.

**Literature-linked results**

- *theorem, close match* — Rayleigh attainment, eigenvalue equivalence, monotonicity under parallel conductance addition, and first-order Fiedler perturbation bounds. (29 declarations; Fiedler 1973; Fiedler 1989; Mohar 1989)

**Sources**: [Fiedler 1973](https://doi.org/10.21136/cmj.1973.101168), *Algebraic connectivity of graphs*; [Fiedler 1989](https://doi.org/10.4064/-25-1-57-70), *Laplacian of graphs and algebraic connectivity*; [Mohar 1989](https://doi.org/10.1016/0095-8956(89)90029-4), *Isoperimetric numbers of graphs*; [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*


### Weighted Graph Degree–Eigenvalue Bounds (Farber–Kaminer)

`PaperLib.Combinatorics.SpectralGraph.WeightedDegreeBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/WeightedDegreeBounds.lean) · 38 public theorems · 7 definitions · 1,060 lines

Flags: 3 formalization caveats

This module develops vertex weighted degrees, induced weighted subgraphs, weighted complements, and the ascending combinatorial Laplacian spectrum `PaperLib.SimpleGraph.WeightedGraph.ascLapEigenvalue` on finite weighted undirected graphs `PaperLib.SimpleGraph.WeightedGraph V`, together with Farber–Kaminer's degree–eigenvalue sandwich bounds: \[ d_m(X) - \Delta(X[l_m]) \le \lambda_m(X) \le d_{m-1}(X) + (m - 1) a - \delta(X[s_{m-1}]). \]

**Main declarations**

- **Weighted degrees & extrema**: `PaperLib.SimpleGraph.WeightedGraph.weightedDegree`, `PaperLib.SimpleGraph.WeightedGraph.maxWeightedDegree`, `PaperLib.SimpleGraph.WeightedGraph.minWeightedDegree`, `PaperLib.SimpleGraph.WeightedGraph.maxEdgeWeight`, `PaperLib.SimpleGraph.WeightedGraph.weightedDegree_ofSimpleGraph`.
- **Induced subgraphs & weighted complement**: `PaperLib.SimpleGraph.WeightedGraph.induce`, `PaperLib.SimpleGraph.WeightedGraph.weightedCompl`, `PaperLib.SimpleGraph.WeightedGraph.weightedCompl_laplacian_add`, `PaperLib.SimpleGraph.WeightedGraph.weightedCompl_ofSimpleGraph`.
- **Ascending spectrum & complement duality**: `PaperLib.SimpleGraph.WeightedGraph.ascLapEigenvalue`, `PaperLib.SimpleGraph.WeightedGraph.ascLapEigenvalue_mono`, `PaperLib.SimpleGraph.WeightedGraph.ascLapEigenvalue_zero`, `PaperLib.SimpleGraph.WeightedGraph.ascLapEigenvalue_ofSimpleGraph`, `PaperLib.SimpleGraph.WeightedGraph.ascLapEigenvalue_one_eq_algebraicConnectivity`, `PaperLib.SimpleGraph.WeightedGraph.ascLapEigenvalue_add_weightedCompl`.
- **Farber–Kaminer weighted degree–eigenvalue bounds**: `PaperLib.SimpleGraph.WeightedGraph.sub_maxWeightedDegree_le_ascLapEigenvalue`, `PaperLib.SimpleGraph.WeightedGraph.ascLapEigenvalue_le_add_maxEdgeWeight_sub_minWeightedDegree`, `PaperLib.SimpleGraph.WeightedGraph.exists_monotone_equiv_weightedDegree`, `PaperLib.SimpleGraph.WeightedGraph.sub_maxWeightedDegree_le_ascLapEigenvalue_of_monotone`, and `PaperLib.SimpleGraph.WeightedGraph.ascLapEigenvalue_le_add_maxEdgeWeight_sub_minWeightedDegree_` `of_monotone`.
- **Witness**: `PaperLib.SimpleGraph.WeightedGraph.weightedK2_ascLapEigenvalue_bounds`.

**Literature-linked results**

- *theorem, close match* — Farber-Kaminer ascending Laplacian eigenvalue sandwich inequalities in terms of weighted vertex degrees. (38 declarations; Farber & Kaminer 2011; Das & Bapat 2005; Merris 1994)

**Sources**: [Farber & Kaminer 2011](https://doi.org/10.48550/arxiv.1106.0769), *Upper bound for the Laplacian eigenvalues of a graph*; [Das & Bapat 2005](https://doi.org/10.1016/j.laa.2005.06.024), *A sharp upper bound on the largest Laplacian eigenvalue of weighted graphs*; [Merris 1994](https://doi.org/10.1016/0024-3795(94)90486-3), *Laplacian matrices of graphs: a survey*; [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*


### Weighted Discrete-Time Grover Walks and Exact Spectral Mapping

`PaperLib.Combinatorics.SpectralGraph.WeightedGroverWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/WeightedGroverWalk.lean) · 53 public theorems · 8 definitions · 1,440 lines

Develops edge-weighted discrete-time Grover walks on finite simple graphs `G : SimpleGraph V` equipped with a dart weight `w : G.Dart → ℝ`:

1. **Weighted measures, transition probabilities, and coin/shift operators**: `SimpleGraph.weightedMeasure`, `SimpleGraph.weightedTransProb`, `SimpleGraph.weightedDartIncidence`, `SimpleGraph.weightedBoundaryMatrix`, `SimpleGraph.weightedGroverRealMatrix`, and `SimpleGraph.weightedGroverMatrix`.
2. **Factorization, orthogonality, unitarity, and unit-weight specialization**: proves `D * (Dᵀ * D) = D`, orthogonality of `weightedGroverRealMatrix`, unitarity of `weightedGroverMatrix` for every nonnegative dart weight `w` (including weights vanishing on subsets of edges), the shift-coin factorization `U = S * (2 d* d - I)`, and agreement with `SimpleGraph.groverMatrix` when `w = fun _ ↦ 1`.
3. **Weighted random walk and exact eigenvector lift (Spectral Mapping)**: `SimpleGraph.weightedWalkMatrix` and `SimpleGraph.weightedSymWalkMatrix`, the similarity `W_sym = M^{1/2} W M^{-1/2}`, stationary vector `W *ᵥ 1 = 1`, and the exact closed-form lift `ψ a = √(w a) (f (t a) - μ f (o a))` from `W f = c • f` to `U ψ = μ • ψ` whenever `μ^2 - 2 c μ + 1 = 0`, together with exact `L²` norm formulas for `μ = exp (±i θ)` and `μ = ±1`.
4. **Concrete witnesses**: weighted Grover walks on `K₂` and `K₃` with explicit non-uniform weights verifying unitarity, stationary vectors, and exact eigenvalue lifting.

**Main declarations**

- `SimpleGraph.weightedMeasure` (`_def`, `_apply`, `_nonneg`, `_pos_of_exists`, `_one`).
- `SimpleGraph.weightedTransProb` (`_def`, `_apply`, `_nonneg`, `_one`).
- `SimpleGraph.weightedDartIncidence` (`_def`, `_apply`, `_one`, `weightedDartIncidence_transpose_mul_apply`, `weightedDartIncidence_mul_transpose_mul_self`, `weightedDartIncidence_mul_transpose_apply`).
- `SimpleGraph.weightedBoundaryMatrix` (`_def`, `_apply`, `weightedBoundaryMatrix_eq_transpose_mul_dartReversal`).
- `SimpleGraph.weightedGroverRealMatrix` (`_def`, `_apply`, `_one`, `weightedGroverRealMatrix_mul_transpose`, `transpose_mul_weightedGroverRealMatrix`).
- `SimpleGraph.weightedGroverMatrix` (`_def`, `_apply`, `_one`, `weightedGroverMatrix_eq_shift_mul_coin`, `weightedGroverMatrix_mem_unitaryGroup`, `isStarNormal_weightedGroverMatrix`).
- `SimpleGraph.weightedWalkMatrix` (`_def`, `_apply`, `_mulVec_one`, `_apply_of_not_adj`), `SimpleGraph.weightedSymWalkMatrix` (`_def`, `_apply`, `isSymm_weightedSymWalkMatrix`, `weightedSymWalkMatrix_eq_conj_weightedWalkMatrix`).
- `SimpleGraph.weightedGroverMatrix_mulVec_lift`, `SimpleGraph.weightedGroverMatrix_mulVec_lift_exp_I`, `SimpleGraph.weightedGroverMatrix_mulVec_lift_neg_exp_I`, `SimpleGraph.normSq_lift_exp_I`, `SimpleGraph.weightedWalkMatrix_eq_sign_of_mulVec`, `SimpleGraph.weightedGroverMatrix_mulVec_lift_sign`, `SimpleGraph.normSq_lift_sign`, `SimpleGraph.weightedGroverMatrix_mulVec_one_of_const`, `SimpleGraph.weightedSymWalkMatrix_quadForm_sub`, `SimpleGraph.weightedSymWalkMatrix_quadForm_add`.
- `SimpleGraph.weightedGroverMatrix_top_fin_two_unitary_witness`, `SimpleGraph.weightedGroverMatrix_top_fin_three_lift_witness`.

**Literature-linked results**

- *theorem, close match* — Orthogonality, unitarity, shift-coin factorization U = S*(2 d* d - I), and exact spectral mapping between weighted walks and Grover eigenvectors. (53 declarations; Higuchi, Konno, Sato & Segawa 2014; Szegedy 2004)

**Sources**: [Higuchi, Konno, Sato & Segawa 2014](https://doi.org/10.1016/j.jfa.2014.09.003), *Spectral and asymptotic properties of Grover walks on crystal lattices*; [Szegedy 2004](https://doi.org/10.1109/focs.2004.53), *Quantum speed-up of Markov chain based algorithms*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*


### Weighted Hoffman Ratio Bound for Cross-Independent Vertex Sets

`PaperLib.Combinatorics.SpectralGraph.WeightedHoffman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/WeightedHoffman.lean) · 19 public theorems · 3 definitions · 1,048 lines

This module develops the general weighted Hoffman ratio bound for cross-independent vertex subsets `S₁, S₂ : Finset V` of a finite simple graph `G` with respect to any real symmetric zero-diagonal weighted adjacency matrix `W ∈ G.weightedAdjSet` (allowing negative off-diagonal edge weights) having constant row sum `r`:

1. **Constant row sums, orthogonal polarization, and root-erase Rayleigh bridge**: `mulVec_one_eq_smul_iff_forall_sum_eq`, invariance of `1^⊥` under symmetric constant-row-sum matrices (`mulVec_dotProduct_one_eq_mul`, `mulVec_dotProduct_one_eq_zero`), the elementary bilinear polarization bound `abs_dotProduct_mulVec_le_of_dotProduct_one_eq_zero` on `1^⊥`, and the characteristic-polynomial root-erase Rayleigh bridges `abs_dotProduct_mulVec_le_of_roots_charpoly_erase` and `abs_dotProduct_mulVec_le_of_charpoly_roots_eq_cons`.
2. **Weighted Hoffman bounds for cross-independent vertex sets**: multiplicative (`0 ≤ r`) and ratio (`0 < r`) cross-independent bounds in Rayleigh-on-`1^⊥` form (`weighted_hoffman_cross_mul_le_of_dotProduct_one_eq_zero`, `weighted_hoffman_cross_le_of_dotProduct_one_eq_zero`), characteristic-polynomial root-erase form (`weighted_hoffman_cross_mul_le_of_roots_charpoly_erase`, `weighted_hoffman_cross_le_of_roots_charpoly_erase`), and descending-modulus eigenvalue form when `θ 0 = r` (`weighted_hoffman_cross_le_of_antitone_abs_roots`).
3. **Single-set specializations, singleton non-degeneracy, and equality rigidity**: singleton non-degeneracy (`card_ge_two_and_rowSum_le_mul_of_weightedAdjSet`), single independent set corollaries (`weighted_hoffman_indep_le_of_dotProduct_one_eq_zero`, `weighted_hoffman_indep_le_of_roots_charpoly_erase`, `weighted_hoffman_indep_le_of_antitone_abs_roots`), and exact equality characterization together with weighted degree regularity (`weighted_hoffman_cross_eq_iff`, `sum_eq_ite_of_weighted_hoffman_cross_eq`).
4. **Sharpness and sign-indefinite counterexample witnesses**: exact attainment on `K₃` (`weighted_hoffman_sharp_top_fin_three`) and a concrete six-vertex sign-indefinite counterexample on `K₄ ⊔ K₂` (`exists_weightedAdjSet_mulVec_one_and_lt_sqrt_fin_six`) showing that `θ 0 = r` cannot be omitted even when `r > 0` and the largest-modulus eigenvalue `θ 0 > 0` is simple.

**Main declarations**

- `SimpleGraph.mulVec_one_eq_smul_iff_forall_sum_eq`, `SimpleGraph.mulVec_dotProduct_one_eq_mul`, `SimpleGraph.mulVec_dotProduct_one_eq_zero`, `SimpleGraph.abs_dotProduct_mulVec_le_of_dotProduct_one_eq_zero`, `SimpleGraph.abs_dotProduct_mulVec_le_of_roots_charpoly_erase`, `SimpleGraph.abs_dotProduct_mulVec_le_of_charpoly_roots_eq_cons`.
- `SimpleGraph.weighted_hoffman_cross_mul_le_of_dotProduct_one_eq_zero`, `SimpleGraph.weighted_hoffman_cross_le_of_dotProduct_one_eq_zero`, `SimpleGraph.weighted_hoffman_cross_mul_le_of_roots_charpoly_erase`, `SimpleGraph.weighted_hoffman_cross_le_of_roots_charpoly_erase`, `SimpleGraph.weighted_hoffman_cross_le_of_antitone_abs_roots`.
- `SimpleGraph.card_ge_two_and_rowSum_le_mul_of_weightedAdjSet`, `SimpleGraph.weighted_hoffman_indep_le_of_dotProduct_one_eq_zero`, `SimpleGraph.weighted_hoffman_indep_le_of_roots_charpoly_erase`, `SimpleGraph.weighted_hoffman_indep_le_of_antitone_abs_roots`, `SimpleGraph.weighted_hoffman_cross_eq_iff`, `SimpleGraph.sum_eq_ite_of_weighted_hoffman_cross_eq`.
- `SimpleGraph.weighted_hoffman_sharp_top_fin_three`, `SimpleGraph.exists_weightedAdjSet_mulVec_one_and_lt_sqrt_fin_six`.

**Literature-linked results**

- *theorem, close match* — General weighted Hoffman ratio bounds for cross-independent vertex subsets of weighted Hermitian matrices. (19 declarations; Haemers 2021; Haemers 1995; Lovász 1979)

**Sources**: [Haemers 2021](https://doi.org/10.1016/j.laa.2021.02.010), *Hoffman's ratio bound*; [Haemers 1995](https://doi.org/10.1016/0024-3795(95)00199-2), *Interlacing eigenvalues and graphs*; [Lovász 1979](https://doi.org/10.1109/tit.1979.1055985), *On the Shannon capacity of a graph*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*


### Weighted Hoffman Ratio Bound and Equality-Case Eigenspace Characterization

`PaperLib.Combinatorics.SpectralGraph.WeightedHoffmanExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/WeightedHoffmanExt.lean) · 29 public theorems · 4 definitions · 453 lines

This module proves the weighted Hoffman ratio bound for the independence number of a finite simple graph with respect to constant-row-sum (`Matrix.HasConstRowSum`) real symmetric weighted adjacency matrices, together with the Rayleigh quotient equality characterization of tight independent sets via balanced characteristic vectors, under standard Lean axioms.

**Main declarations**

- `Matrix.HasConstRowSum.mulVec_const`, `SimpleGraph.hasConstRowSum_adjMatrix_of_isRegularOfDegree`, `SimpleGraph.charVec`, `SimpleGraph.balancedCharVec`, `SimpleGraph.sum_balancedCharVec`, `SimpleGraph.balancedCharVec_dotProduct_self`, `SimpleGraph.charVec_dotProduct_mulVec_eq_zero`, `SimpleGraph.balancedCharVec_dotProduct_mulVec`.
- `SimpleGraph.weightedMinEigenvalue`, `SimpleGraph.le_weightedMinEigenvalue_iff`, `SimpleGraph.weightedMinEigenvalue_nonpos`, `SimpleGraph.weightedMinEigenvalue_le_rowSum`, `SimpleGraph.weightedMinEigenvalue_lt_zero_of_pos_rowSum`.
- `SimpleGraph.mulVec_eq_smul_of_dotProduct_eq_weightedMinEigenvalue`, `SimpleGraph.IsIndepSet.mul_card_le_weighted_hoffman`, `SimpleGraph.IsIndepSet.card_le_weighted_hoffman_ratio`, `SimpleGraph.indepNum_le_weighted_hoffman_ratio`, `SimpleGraph.indepNum_le_weighted_hoffman_ratio_of_pos`, `SimpleGraph.mulVec_balancedCharVec_of_weighted_hoffman_eq`, `SimpleGraph.mem_eigenspace_of_weighted_hoffman_eq`, `SimpleGraph.weighted_hoffman_eq_iff_mulVec_balancedCharVec`.
- `SimpleGraph.exists_unequal_weighted_hoffman_eq_cycleGraph_four`, `SimpleGraph.exists_weightedAdjSet_minEigenvalue_eq_rowSum_top_fin_three`.

**Literature-linked results**

- *theorem, close match* — Weighted Hoffman ratio bound on independence number together with exact eigenspace equality characterization. (29 declarations; Haemers 2021; Haemers 1995; Lovász 1979)

**Sources**: [Haemers 2021](https://doi.org/10.1016/j.laa.2021.02.010), *Hoffman's ratio bound*; [Lovász 1979](https://doi.org/10.1109/tit.1979.1055985), *On the Shannon capacity of a graph*; [Haemers 1995](https://doi.org/10.1016/0024-3795(95)00199-2), *Interlacing eigenvalues and graphs*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*


### Edge-Weighted Graph Laplacian Spectra, Rayleigh Sandwich, and Loewner Monotonicity

`PaperLib.Combinatorics.SpectralGraph.WeightedLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/WeightedLaplacian.lean) · 36 public theorems · 4 definitions · 1,094 lines

Flags: 2 formalization caveats

This module develops the real spectral and Rayleigh-quotient theory for edge-weighted combinatorial graph Laplacians `SimpleGraph.weightedLapMatrix` (`PaperLib.Combinatorics.MatrixTree.Laplacian`) on finite simple graphs `G : SimpleGraph V`, together with bridges to the unweighted spectral theory in `PaperLib.Combinatorics.SpectralGraph.LaplacianRayleigh` and `PaperLib.Combinatorics.MatrixTree.SpectralKirchhoff`:

1. **Matrix-vector action, mean-centering, and quadratic form identities**: coordinatewise action `((G.weightedLapMatrix w) *ᵥ x) i`, annihilation of constants, vanishing coordinate sum, Dirichlet bilinear and quadratic form identities `y ⬝ᵥ (G.weightedLapMatrix w *ᵥ x)` and `x ⬝ᵥ (G.weightedLapMatrix w *ᵥ x)`, Hermitian symmetry, positive semidefiniteness for nonnegative edge weights, and mean-subtraction invariance.
2. **Weighted Laplacian eigenvalues and algebraic connectivity**: `SimpleGraph.weightedMaxLapEigenvalue`, `SimpleGraph.weightedAscLapEigenvalue` ($0 = \lambda_1 \le \dots \le \lambda_n$), and `SimpleGraph.weightedAlgConnectivity` ($\lambda_2$, guarded by `0` on subsingleton vertex types), defined via symmetrized weights so they are total for arbitrary real weight functions `w : V → V → ℝ`.
3. **Rayleigh sandwich, strict positivity on connected graphs, and spectral norm bounds**: mean-zero Rayleigh sandwich `weightedAlgConnectivity G w * (y ⬝ᵥ y) ≤ y ⬝ᵥ (L_w y) ≤ ...`, dispersion Rayleigh sandwich for arbitrary `x : V → ℝ` relative to its vertex mean, strict positivity `0 < G.weightedAlgConnectivity w` for connected graphs with strictly positive edge weights, and spectral norm bounds `‖L_w y‖₂² ≤ λ_max(L_w) * y ⬝ᵥ (L_w y)` and `‖L_w y‖₂² ≤ λ_max(L_w)² * ‖y - ȳ‖₂²`.
4. **Loewner monotonicity, eigenvalue monotonicity, unweighted bridge, and witnesses**: positive semidefiniteness of weighted Laplacian differences `L_{G₂, w₂} - L_{G₁, w₁}` for `G₁ ≤ G₂` and pointwise nondecreasing weights, Weyl Loewner monotonicity of `weightedMaxLapEigenvalue` and `weightedAlgConnectivity`, identification with `maxLapEigenvalue` and `algebraicConnectivity` at unit weights `w = fun _ _ ↦ 1`, and concrete witnesses on weighted `K₂` (`Fin 2`) and unequally weighted `P₃` (`Fin 3`).

**Main declarations**

- **Action & quadratic forms**: `SimpleGraph.weightedLapMatrix_mulVec_apply`, `SimpleGraph.weightedLapMatrix_mulVec_const`, `SimpleGraph.sum_weightedLapMatrix_mulVec_eq_zero`, `SimpleGraph.weightedLapMatrix_toLinearMap₂'`, `SimpleGraph.dotProduct_weightedLapMatrix_mulVec`, `SimpleGraph.weightedLapMatrix_dotProduct_mulVec`, `SimpleGraph.isHermitian_weightedLapMatrix`, `SimpleGraph.posSemidef_weightedLapMatrix`, `SimpleGraph.weightedLapMatrix_dotProduct_mulVec_sub_mean`.
- **Weighted spectrum**: `SimpleGraph.weightedMaxLapEigenvalue`, `SimpleGraph.weightedMaxLapEigenvalue_def`, `SimpleGraph.weightedMaxLapEigenvalue_isEmpty`, `SimpleGraph.weightedMaxLapEigenvalue_nonneg`, `SimpleGraph.weightedAscLapEigenvalue`, `SimpleGraph.weightedAscLapEigenvalue_def`, `SimpleGraph.weightedAscLapEigenvalue_apply`, `SimpleGraph.weightedAscLapEigenvalue_mono`, `SimpleGraph.weightedAscLapEigenvalue_nonneg`, `SimpleGraph.weightedAscLapEigenvalue_zero`, `SimpleGraph.weightedAscLapEigenvalue_last_eq_weightedMaxLapEigenvalue`, `SimpleGraph.weightedAlgConnectivity`, `SimpleGraph.weightedAlgConnectivity_def`, `SimpleGraph.weightedAlgConnectivity_of_subsingleton`, `SimpleGraph.weightedAlgConnectivity_nonneg`, `SimpleGraph.weightedAlgConnectivity_le_weightedMaxLapEigenvalue`, `SimpleGraph.weightedAlgConnectivity_eq_weightedAscLapEigenvalue_one`.
- **Rayleigh & norm bounds**: `SimpleGraph.weightedLapMatrix_rayleigh_sandwich`, `SimpleGraph.weightedLapMatrix_dispersion_rayleigh_sandwich`, `SimpleGraph.weightedAlgConnectivity_pos_of_connected`, `SimpleGraph.sum_sq_weightedLapMatrix_mulVec_le_mul_dotProduct`, `SimpleGraph.sum_sq_weightedLapMatrix_mulVec_le`.
- **Loewner monotonicity & unweighted bridge**: `SimpleGraph.posSemidef_weightedLapMatrix_sub`, `SimpleGraph.weightedMaxLapEigenvalue_mono`, `SimpleGraph.weightedAlgConnectivity_mono`, `SimpleGraph.weightedMaxLapEigenvalue_one_eq`, `SimpleGraph.weightedAlgConnectivity_one_eq`.
- **Witnesses**: `SimpleGraph.weightedAlgConnectivity_top_fin_two_three`, `SimpleGraph.weightedMaxLapEigenvalue_top_fin_two_three`, `SimpleGraph.weightedLapMatrix_path_fin_three_witness`.

**Literature-linked results**

- *theorem, close match* — Rayleigh sandwiches, Loewner monotonicity under nonnegative edge-weight increments, and weighted Laplacian spectral inequalities. (36 declarations; Das & Bapat 2005; Fiedler 1973; Merris 1994)

**Sources**: [Das & Bapat 2005](https://doi.org/10.1016/j.laa.2005.06.024), *A sharp upper bound on the largest Laplacian eigenvalue of weighted graphs*; [Fiedler 1989](https://doi.org/10.4064/-25-1-57-70), *Laplacian of graphs and algebraic connectivity*; [Fiedler 1973](https://doi.org/10.21136/cmj.1973.101168), *Algebraic connectivity of graphs*; [Merris 1994](https://doi.org/10.1016/0024-3795(94)90486-3), *Laplacian matrices of graphs: a survey*; [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*


### Weighted Undirected Graph Laplacians, Incidence Matrices, and Algebraic Connectivity

`PaperLib.Combinatorics.SpectralGraph.WeightedLaplacian.AlgebraicConnectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/WeightedLaplacian/AlgebraicConnectivity.lean) · 69 public theorems · 9 definitions · 1,011 lines

Flags: 1 formalization caveat

Finite weighted undirected graphs `PaperLib.SimpleGraph.WeightedGraph`, combinatorial weighted Laplacians `X.laplacian := X.weightMatrix.outLaplacian`, oriented weighted incidence matrices `X.incidenceMatrix`, weighted algebraic connectivity `X.algebraicConnectivity`, Rayleigh and span-energy inequalities, and $K_2$, $P_3$, $\overline{K_2}$ witnesses.

**Main declarations**

- **Weighted graphs & Laplacians**: `PaperLib.SimpleGraph.WeightedGraph`, `WeightedGraph.weight_nonneg`, `WeightedGraph.weight_self`, `WeightedGraph.weight_pos_iff`, `WeightedGraph.ofSimpleGraph`, `WeightedGraph.weightMatrix`, `WeightedGraph.isSymm_weightMatrix`, `WeightedGraph.isNonnegWeightMatrix_weightMatrix`, `WeightedGraph.isStronglyConnected_weightMatrix_iff`, `WeightedGraph.laplacian`, `WeightedGraph.laplacian_def`, `WeightedGraph.isSymm_laplacian`, `WeightedGraph.isHermitian_laplacian`, `WeightedGraph.posSemidef_laplacian`, `WeightedGraph.laplacian_mulVec_apply`, `WeightedGraph.laplacian_mulVec_one`, `WeightedGraph.vecMul_one_laplacian`, `WeightedGraph.laplacian_mulVec_const`, `WeightedGraph.laplacian_mulVec_add_const`, `WeightedGraph.laplacian_mulVec_sub_const`, `WeightedGraph.dotProduct_laplacian_mulVec_eq_dirichlet`, `WeightedGraph.dotProduct_laplacian_mulVec_nonneg`.
- **Oriented weighted incidence matrices**: `WeightedGraph.edgeEndpoints`, `WeightedGraph.incidenceMatrix`, `WeightedGraph.edgeCard`, `WeightedGraph.edgeCard_eq_card_edgeFinset`, `WeightedGraph.edgeCard_pos_of_connected`, `WeightedGraph.vecMul_one_incidenceMatrix`, `WeightedGraph.incidenceMatrix_mul_transpose`, `WeightedGraph.dotProduct_transpose_incidenceMatrix_mulVec`, `WeightedGraph.neg_incidenceMatrix_mulVec_odd_eq_neighbor_sum`, `WeightedGraph.neg_incidenceMatrix_mulVec_odd_const_eq_neighbor_sum`.
- **Weighted algebraic connectivity & witnesses**: `WeightedGraph.algebraicConnectivity`, `WeightedGraph.algebraicConnectivity_def`, `WeightedGraph.algebraicConnectivity_nonneg`, `WeightedGraph.finrank_ker_toLin'_laplacian_eq_one`, `WeightedGraph.rootMultiplicity_zero_charpoly_laplacian_eq_one`, `WeightedGraph.algebraicConnectivity_pos`, `WeightedGraph.algebraicConnectivity_mem_range_eigenvalues`, `WeightedGraph.algebraicConnectivity_le_of_eigenvalue_ne_zero`, `WeightedGraph.isLeast_nonzero_eigenvalue_algebraicConnectivity`, `WeightedGraph.algebraicConnectivity_attained`, `WeightedGraph.algebraicConnectivity_mul_dotProduct_le`, `WeightedGraph.algebraicConnectivity_mul_quad_le_quad_sq`, `WeightedGraph.algebraicConnectivity_mul_span_sq_le`, `WeightedGraph.laplacian_quad_le_sum_weight_mul_span_sq`, `WeightedGraph.laplacian_quad_eq_zero_iff_const`, `WeightedGraph.weightedK2`, `WeightedGraph.algebraicConnectivity_weightedK2`, `WeightedGraph.weightedK2_span_energy_eq`, `WeightedGraph.algebraicConnectivity_ofSimpleGraph_pathGraph_three`, `WeightedGraph.algebraicConnectivity_ofSimpleGraph_bot_fin_two`, `WeightedGraph.finrank_ker_toLin'_laplacian_ofSimpleGraph_bot_fin_two`.

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Fiedler 1973](https://doi.org/10.21136/cmj.1973.101168), *Algebraic connectivity of graphs*; [de Abreu 2006](https://doi.org/10.1016/j.laa.2006.08.017), *Old and new results on algebraic connectivity of graphs*; [Mohar 1989](https://doi.org/10.1016/0095-8956(89)90029-4), *Isoperimetric numbers of graphs*


### Kron Reduction for Weighted Graph Laplacians

`PaperLib.Combinatorics.SpectralGraph.WeightedLaplacian.KronReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/WeightedLaplacian/KronReduction.lean) · 23 public theorems · 3 definitions · 789 lines

Flags: 3 formalization caveats

Schur-complement (Kron) reduction of block matrices and weighted undirected graph Laplacians, kernel and symmetry preservation, positive semidefiniteness via Schur complements, block linear-system reduction, Sherman–Morrison rank-one perturbation formulas for interior and boundary updates, and Moore–Penrose pseudoinverse projection identities for connected weighted graphs.

**Main declarations**

- **Block Kron reduction (`PaperLib.Matrix`)**: `PaperLib.Matrix.kronReducedLaplacian`, `PaperLib.Matrix.kronReducedLaplacian_def`, `PaperLib.Matrix.kronReducedLaplacian_apply`, `PaperLib.Matrix.kronReducedVector`, `PaperLib.Matrix.kronReducedVector_def`, `PaperLib.Matrix.kronReducedVector_apply`, `PaperLib.Matrix.kronReducedLaplacian_mulVec_one`, `PaperLib.Matrix.vecMul_one_kronReducedLaplacian`, `PaperLib.Matrix.IsSymm.kronReducedLaplacian`, `PaperLib.Matrix.PosSemidef.kronReducedLaplacian`, `PaperLib.Matrix.kronReduced_mulVec_eq_iff`.
- **Rank-one perturbation identities (`PaperLib.Matrix`)**: `PaperLib.Matrix.kronReducedLaplacian_sub_vecMulVec_rankOne_interior`, `PaperLib.Matrix.kronReducedVector_sub_rankOne_interior`, `PaperLib.Matrix.kronReducedLaplacian_add_vecMulVec_rankOne_boundary`, `PaperLib.Matrix.kronReducedVector_add_rankOne_boundary`.
- **Weighted graph Kron reduction (`PaperLib.SimpleGraph.WeightedGraph`)**: `PaperLib.SimpleGraph.WeightedGraph.posDef_submatrix_laplacian_inr`, `PaperLib.SimpleGraph.WeightedGraph.isUnit_submatrix_laplacian_inr`, `PaperLib.SimpleGraph.WeightedGraph.kronReducedLaplacian`, `PaperLib.SimpleGraph.WeightedGraph.kronReducedLaplacian_def`, `PaperLib.SimpleGraph.WeightedGraph.isSymm_kronReducedLaplacian`, `PaperLib.SimpleGraph.WeightedGraph.kronReducedLaplacian_mulVec_one`, `PaperLib.SimpleGraph.WeightedGraph.vecMul_one_kronReducedLaplacian`, `PaperLib.SimpleGraph.WeightedGraph.posSemidef_kronReducedLaplacian`, `PaperLib.SimpleGraph.WeightedGraph.kronReducedLaplacian_quad_eq_zero_iff_const`, `PaperLib.SimpleGraph.WeightedGraph.kronReducedLaplacian_mulVec_eq_zero_iff_const`, `PaperLib.SimpleGraph.WeightedGraph.kronReducedLaplacian_mul_pinv`.

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Dörfler & Bullo 2013](https://doi.org/10.1109/tcsi.2012.2215780), *Kron Reduction of Graphs With Applications to Electrical Networks*; [Fiedler 1973](https://doi.org/10.21136/cmj.1973.101168), *Algebraic connectivity of graphs*; [de Abreu 2006](https://doi.org/10.1016/j.laa.2006.08.017), *Old and new results on algebraic connectivity of graphs*


### Weighted Laplacian Spectrum, Connected Components, and Normalized Affinity

`PaperLib.Combinatorics.SpectralGraph.WeightedLaplacianSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/WeightedLaplacianSpectrum.lean) · 22 public theorems · 3 definitions · 481 lines

Spectral and combinatorial theory of the symmetric weighted graph Laplacian `S.outLaplacian` (`D_S - S`) and the symmetric normalized affinity matrix `S.symNormAffinity` (`D_S⁻¹/² S D_S⁻¹/²`) for real symmetric nonnegative weight matrices `S : Matrix V V ℝ`, building on `PaperLib.Combinatorics.Digraph.WeightedLaplacian` and `TauCeti.Analysis.Matrix.Eigenvalues.Basic`:

1. **Symmetry, Hermitian structure, and positive semidefiniteness**: `Matrix.isSymm_outLaplacian`, `Matrix.isHermitian_outLaplacian`, and `Matrix.posSemidef_outLaplacian`.
2. **Matrix Dirichlet trace identity**: `Matrix.trace_transpose_mul_outLaplacian_mul`, expressing `(Qᵀ * S.outLaplacian * Q).trace` for `Q : Matrix V (Fin c) ℝ` as half the `S`-weighted sum of squared Euclidean row differences.
3. **Nullspace and connected-component multiplicity**: `Matrix.outLaplacian_mulVec_eq_zero_iff_adj`, `Matrix.outLaplacian_mulVec_eq_zero_iff_reachable`, explicit component-indicator kernel basis `Matrix.outLaplacianKerBasis`, `Matrix.finrank_ker_toLin'_outLaplacian_eq_card_connectedComponent`, `Matrix.card_eigenvalues₀_eq_zero_outLaplacian_eq_card_connectedComponent`, `Matrix.rank_outLaplacian_eq_sub_card_connectedComponent`, and `Matrix.card_connectedComponent_eq_iff_rank_outLaplacian_eq`.
4. **Symmetric normalized affinity**: `Matrix.symNormAffinity`, `Matrix.isSymm_symNormAffinity`, `Matrix.symNormAffinity_nonneg`, `Matrix.symNormAffinity_eq_invSqrt_mul`, and `Matrix.symNormAffinity_eq_diagonal_mul`.
5. **Concrete `Fin 3` disconnected witness**: `Matrix.disconnectedWeighted3` with `2` connected components, zero-eigenvalue multiplicity `2`, and Laplacian rank `1`.

**Main declarations**

- `Matrix.isSymm_outLaplacian`, `Matrix.isHermitian_outLaplacian`, `Matrix.posSemidef_outLaplacian`
- `Matrix.trace_transpose_mul_outLaplacian_mul`
- `Matrix.outLaplacian_mulVec_eq_zero_iff_adj`, `Matrix.outLaplacian_mulVec_eq_zero_iff_reachable`, `Matrix.outLaplacianKerBasis`, `Matrix.finrank_ker_toLin'_outLaplacian_eq_card_connectedComponent`, `Matrix.card_eigenvalues₀_eq_zero_outLaplacian_eq_card_connectedComponent`, `Matrix.rank_outLaplacian_eq_sub_card_connectedComponent`, `Matrix.card_connectedComponent_eq_iff_rank_outLaplacian_eq`
- `Matrix.symNormAffinity`, `Matrix.symNormAffinity_def`, `Matrix.symNormAffinity_apply`, `Matrix.isSymm_symNormAffinity`, `Matrix.symNormAffinity_nonneg`, `Matrix.eq_zero_of_outWeight_eq_zero`, `Matrix.symNormAffinity_eq_invSqrt_mul`, `Matrix.symNormAffinity_eq_diagonal_mul`
- `Matrix.disconnectedWeighted3`, `Matrix.disconnectedWeighted3_properties`

**Literature-linked results**

- *theorem, close match* — Exact identification of zero-eigenvalue multiplicity with connected components of the positive-weight support graph. (22 declarations; Merris 1994; Fiedler 1973; Fiedler 1989)

**Sources**: [Merris 1994](https://doi.org/10.1016/0024-3795(94)90486-3), *Laplacian matrices of graphs: a survey*; [Fiedler 1973](https://doi.org/10.21136/cmj.1973.101168), *Algebraic connectivity of graphs*; [Fiedler 1989](https://doi.org/10.4064/-25-1-57-70), *Laplacian of graphs and algebraic connectivity*; [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*


### Weighted Graph Laplacians, Variational Algebraic Connectivity, and Rayleigh Bounds

`PaperLib.Combinatorics.SpectralGraph.WeightedRayleigh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/WeightedRayleigh.lean) · 25 public theorems · 5 definitions · 607 lines

Flags: 2 formalization caveats

This module develops spectral and variational Rayleigh bounds for symmetric and weight-balanced nonnegative weight matrices `A : Matrix V V ℝ` on finite vertex sets, extending the unweighted simple-graph Rayleigh theory in `PaperLib.Combinatorics.SpectralGraph.LaplacianRayleigh` and the Dirichlet energy identities in `PaperLib.Combinatorics.Digraph.WeightedLaplacian`:

1. **Undirected positive-weight support graph**: `Matrix.supportSimpleGraph A`, joining distinct vertices `u ≠ v` with `0 < A u v` and `0 < A v u`, its identification with `A.supportDigraph` when `A` is symmetric, and equivalence of connectivity with `A.IsStronglyConnected`.
2. **Weighted variational algebraic connectivity & maximum Laplacian eigenvalue**: `Matrix.algebraicConnectivity A` and `Matrix.maxLapEigenvalue A`, nonnegativity, subsingleton vanishing, entrywise weight monotonicity, comparison with `SimpleGraph.algebraicConnectivity`, strict positivity `0 < A.algebraicConnectivity` on nontrivial connected symmetric weight graphs, and maximum-degree upper bounds.
3. **Weighted Laplacian Rayleigh sandwich & operator-norm bounds**: `Matrix.outLaplacian_rayleigh_sandwich`, `Matrix.symOutLaplacian_rayleigh_sandwich`, `Matrix.sum_sq_outLaplacian_mulVec_le_mul_dotProduct`, and `Matrix.sum_sq_outLaplacian_mulVec_le`, together with concrete `Fin 3` path and triangle witnesses.

**Main declarations**

- `Matrix.supportSimpleGraph`, `Matrix.supportSimpleGraph_def`, `Matrix.supportSimpleGraph_adj`, `Matrix.IsSymm.supportSimpleGraph_adj`, `Matrix.IsSymm.isStronglyConnected_iff_connected`
- `Matrix.algebraicConnectivity`, `Matrix.algebraicConnectivity_def`, `Matrix.algebraicConnectivity_nonneg`, `Matrix.algebraicConnectivity_of_subsingleton`, `Matrix.algebraicConnectivity_mul_sum_sq_le`, `Matrix.algebraicConnectivity_mul_dotProduct_le_outLaplacian`, `Matrix.algebraicConnectivity_mono`, `Matrix.mul_algebraicConnectivity_le_of_adj_le`, `Matrix.IsSymm.algebraicConnectivity_pos_of_connected`
- `Matrix.maxLapEigenvalue`, `Matrix.maxLapEigenvalue_def`, `Matrix.maxLapEigenvalue_isEmpty`, `Matrix.maxLapEigenvalue_nonneg`, `Matrix.algebraicConnectivity_le_maxLapEigenvalue`, `Matrix.dotProduct_outLaplacian_mulVec_le_maxLapEigenvalue`, `Matrix.outLaplacian_rayleigh_sandwich`, `Matrix.symOutLaplacian_rayleigh_sandwich`, `Matrix.sum_sq_outLaplacian_mulVec_le_mul_dotProduct`, `Matrix.sum_sq_outLaplacian_mulVec_le`, `Matrix.maxLapEigenvalue_mono`, `Matrix.maxLapEigenvalue_le_two_mul_of_forall_outWeight_le`
- `Matrix.weightedPath3`, `Matrix.weightedTriangle3`, `Matrix.algebraicConnectivity_weightedPath3_pos`, `Matrix.algebraicConnectivity_weightedPath3_le_weightedTriangle3`

**Literature-linked results**

- *theorem, close match* — Variational Rayleigh bounds, eigenvector attainment, and edge-weight comparison inequalities for algebraic connectivity. (25 declarations; Fiedler 1973; Fiedler 1989; Mohar 1989)

**Sources**: [Fiedler 1973](https://doi.org/10.21136/cmj.1973.101168), *Algebraic connectivity of graphs*; [Merris 1994](https://doi.org/10.1016/0024-3795(94)90486-3), *Laplacian matrices of graphs: a survey*; [Fiedler 1989](https://doi.org/10.4064/-25-1-57-70), *Laplacian of graphs and algebraic connectivity*; [Mohar 1989](https://doi.org/10.1016/0095-8956(89)90029-4), *Isoperimetric numbers of graphs*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Zhai–Shu and Lin–Ning–Wu Spectral Extremal Theorems for Triangle-Free Non-Bipartite Graphs

`PaperLib.Combinatorics.SpectralGraph.ZhaiShu` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/ZhaiShu.lean) · 25 public theorems · 2 definitions · 963 lines

This module defines the Zhai–Shu cubic `Z_m(X) = X^3 - X^2 - (m - 2) X + (m - 3)` (`SimpleGraph.zhaiShuPoly m`) and its largest real root `β(m)` (`SimpleGraph.zhaiShuBeta m`), and proves under standard Lean axioms:

1. `(subdividedCompleteBipartite 2 b).adjSpectralRadius = zhaiShuBeta (2 * b + 1)` for `b ≥ 2`.
2. **Zhai–Shu theorem (2022)**: every finite triangle-free non-bipartite `G` has `5 ≤ |E(G)|` and `G.adjSpectralRadius ≤ zhaiShuBeta |E(G)|`, with equality (for positive degrees) iff `|E(G)|` is odd and `G ≃g subdividedCompleteBipartite 2 ((|E(G)| - 1) / 2)`.
3. **Lin–Ning–Wu theorem (2021)**: `G.adjSpectralRadius ≤ √(|E(G)| - 1)`, with equality (for positive degrees) iff `|E(G)| = 5` and `G ≃g cycleGraph 5`.
4. **Benchmarks and sharpness** on `cycleGraph 5`, `subdividedCompleteBipartite 2 3`, and $K_{2,3}$.

**Main declarations**

- `SimpleGraph.zhaiShuPoly`, `SimpleGraph.zhaiShuBeta`, `SimpleGraph.adjSpectralRadius_subdividedCompleteBipartite_two_eq_zhaiShuBeta`.
- `SimpleGraph.CliqueFree.five_le_card_edgeFinset_of_not_isBipartite`, `SimpleGraph.CliqueFree.adjSpectralRadius_le_zhaiShuBeta`, `SimpleGraph.CliqueFree.adjSpectralRadius_eq_zhaiShuBeta_iff`, `SimpleGraph.CliqueFree.adjSpectralRadius_le_sqrt_card_edgeFinset_sub_one`, `SimpleGraph.CliqueFree.adjSpectralRadius_eq_sqrt_card_edgeFinset_sub_one_iff`.
- `SimpleGraph.adjSpectralRadius_cycleGraph_five`, `SimpleGraph.adjSpectralRadius_subdividedCompleteBipartite_two_three_lt_sqrt`, `SimpleGraph.zhaiShuBeta_lt_adjSpectralRadius_completeBipartiteGraph_two_three`.

**Literature-linked results**

- *theorem, close match* — Zhai-Shu spectral Mantel bound for triangle-free non-bipartite graphs, extremal characterization by S_1(K_{2,b}), and sqrt(m - 1) spectral bound with C_5 equality. (25 declarations; Zhai & Shu 2022; Li & Peng 2022; Li, Feng & Peng 2024; Ning & Zhai 2023)

**Sources**: [Zhai & Shu 2022](https://doi.org/10.1016/j.disc.2021.112630), *A spectral version of Mantel's theorem*; [Li & Peng 2022](https://doi.org/10.37236/11236), *The Maximum Spectral Radius of Non-Bipartite Graphs Forbidding Short Odd Cycles*; [Li, Feng & Peng 2024](https://doi.org/10.37236/12009), *A Spectral Extremal Problem on Non-Bipartite Triangle-Free Graphs*; [Ning & Zhai 2023](https://doi.org/10.1016/j.ejc.2023.103685), *Counting substructures and eigenvalues I: Triangles*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


