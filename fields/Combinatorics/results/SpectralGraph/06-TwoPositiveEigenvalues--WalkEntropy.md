# Spectral Graph — TwoPositiveEigenvalues – WalkEntropy

Area `PaperLib.Combinatorics.SpectralGraph` of DeepMind's PaperLib: 310 modules, 11,703 public theorems, 1,828 definitions. This file is part 6 of 7 (6 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `TwoPositiveEigenvalues` | 22 | Graphs with Two Positive Adjacency Eigenvalues and Zero Nullity |
| `UnboundedAdjacency` | 50 | Unbounded Adjacency Operators and Root Spectral Measures on Locally Finite Graphs |
| `UniformMixing` | 75 | Type-II Matrices, Cyclic Roots, and Uniform Mixing of Quantum Walks |
| `UnitGainLaplacian` | 50 | Complex Unit Gain Graph Laplacians, Subgraph Restrictions, and Extremal Eigenvalues |
| `VertexEnergy` | 35 | Vertex Energy, Kronecker Functional Calculus, and Splitting/Shadow Graphs |
| `WalkEntropy` | 64 | Walk-Regular Graphs, Subgraph Centrality, Walk Entropy, and Benzi's Theorem |

### Graphs with Two Positive Adjacency Eigenvalues and Zero Nullity

`PaperLib.Combinatorics.SpectralGraph.TwoPositiveEigenvalues` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/TwoPositiveEigenvalues.lean) · 22 public theorems · 11 definitions · 966 lines

This module formalizes **Oboudi's (2016) structural characterization** of finite simple graphs with exactly two strictly positive adjacency eigenvalues and zero nullity (*Ars Math. Contemp.* 12, 271–286, Theorem 2.18), together with the canonical family of **reduced half-complete graphs** `SimpleGraph.reducedHalfCompleteGraph t` ($G_t$, Duan et al. 2023; Oboudi 2016) and the universal invertibility of `A(G_t) + I` for all `t ≥ 2`.

**Main declarations**

- **Reduced half-complete graphs $G_t$**:
- `SimpleGraph.reducedHalfCompleteGraph` (`_def`, `_adj`, `_two_mul_adj`, `_two_mul_add_one_adj`, `instDecidableRelReducedHalfCompleteGraphAdj`),
- `SimpleGraph.reducedHalfCompleteGraphFourIsoPathGraph`,
- `SimpleGraph.complDoubleNestedGraphIsoSubstReducedHalfCompleteGraph`,
- `SimpleGraph.complDoubleNestedGraphSumBotIsoSubstReducedHalfCompleteGraph`,
- `SimpleGraph.Embedding.reducedHalfCompleteGraphPred`, `SimpleGraph.Embedding.reducedHalfCompleteGraphOfLe`,
- `SimpleGraph.isUnit_det_adjMatrix_add_one_reducedHalfCompleteGraph`.
- **Non-negative inertia obstructions**:
- `SimpleGraph.nonnegInertia_adjMatrix_real_eq_card_pos_add_card_zero`,
- `SimpleGraph.nonnegInertia_adjMatrix_real_le_of_embedding`,
- `SimpleGraph.Iso.nonnegInertia_adjMatrix_real_eq`,
- `SimpleGraph.three_le_nonnegInertia_bot_fin_three`,
- `SimpleGraph.three_le_nonnegInertia_cycleGraph_four`,
- `SimpleGraph.three_le_nonnegInertia_cycleGraph_five`,
- `SimpleGraph.three_le_nonnegInertia_reducedHalfCompleteGraph_thirteen`,
- `SimpleGraph.isChainGraph_compl_of_nonnegInertia_le_two`,
- `SimpleGraph.isEmpty_embedding_reducedHalfCompleteGraph_thirteen_of_nonnegInertia_le_two`.
- **Oboudi's Theorem 2.18 (2016)**:
- `SimpleGraph.oboudi_disconnected_two_pos_eigenvalues_zero_nullity`,
- `SimpleGraph.oboudi_connected_two_pos_eigenvalues_zero_nullity`.
- **Concrete witnesses**:
- `SimpleGraph.connected_reducedHalfCompleteGraph_four`,
- `SimpleGraph.card_pos_adjEigenvalues_reducedHalfCompleteGraph_four`,
- `SimpleGraph.card_zero_adjEigenvalues_reducedHalfCompleteGraph_four`,
- `SimpleGraph.not_connected_top_fin_two_sum_top_fin_two`,
- `SimpleGraph.card_pos_adjEigenvalues_top_fin_two_sum_top_fin_two`,
- `SimpleGraph.card_zero_adjEigenvalues_top_fin_two_sum_top_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Oboudi (2016) Theorem 2.18 characterizing disconnected and connected graphs with two positive eigenvalues and zero nullity. (2 declarations; Oboudi 2016)
- *theorem, close match* — Nonnegative inertia obstructions, invertibility of A(G_t) + I, chain-graph complement structure, and concrete spectral witnesses. (20 declarations; Oboudi 2016; Duan, Huang & Huang 2019)

**Sources**: [Oboudi 2016](https://doi.org/10.26493/1855-3974.1077.5b6), *Characterization of graphs with exactly two non-negative eigenvalues*; [Duan, Huang & Huang 2019](https://doi.org/10.26493/1855-3974.1516.58f), *On graphs with exactly two positive eigenvalues*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*


### Unbounded Adjacency Operators and Root Spectral Measures on Locally Finite Graphs

`PaperLib.Combinatorics.SpectralGraph.UnboundedAdjacency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/UnboundedAdjacency.lean) · 50 public theorems · 9 definitions · 1,070 lines

Finitely supported core `finitelySupportedSpan`, canonical basis vectors `lpBasisVec`, formal adjacency operator `adjFormalDiff`, unbounded symmetric adjacency operator `adjOpPMap`, bounded-degree continuous linear extension `adjOpCLMOfBddDegree`, unitary equivalence `isoUnitaryEquiv` induced by graph isomorphisms, root spectral measures `rootSpectralMeasure`, resolvent identities, finite-graph trace-to-root spectral measure bridge, and strong-resolvent convergence of root spectral measures on locally finite simple graphs.

**Public declarations** (extracted from source; the module docstring lists none)

`finitelySupportedSpan`, `finitelySupportedSpan_def`, `mem_finitelySupportedSpan_iff`, `single_mem_finitelySupportedSpan`, `finitelySupportedSpan_eq_span_single`, `finitelySupportedSpan_eq_top`, `dense_finitelySupportedSpan`, `lpBasisVec`, `lpBasisVec_def`, `lpBasisVec_apply`, `lpBasisVec_mem_finitelySupportedSpan`, `norm_lpBasisVec`, `inner_lpBasisVec_left`, `inner_lpBasisVec_right`, `adjFormalDiff`, `adjFormalDiff_def`, `adjFormalDiff_zero`, `adjFormalDiff_add`, `adjFormalDiff_smul`, `adjFormalDiff_single`, `finite_support_adjFormalDiff`, `adjOpPMap`, `adjOpPMap_domain`, `adjOpPMap_apply`, `dense_adjOpPMap_domain`, `isFormalAdjoint_adjOpPMap`, `adjOpPMap_isClosable`, `memℓp_adjFormalDiff_of_bddDegree`, `adjOpCLMOfBddDegree`, `adjOpCLMOfBddDegree_apply`, `norm_adjOpCLMOfBddDegree_le`, `isSelfAdjoint_adjOpCLMOfBddDegree`, `adjOpPMap_le_toPMap_adjOpCLMOfBddDegree`, `adjOpPMap_closure_eq_toPMap_of_bddDegree`, `isEssentiallySelfAdjoint_adjOpPMap_of_bddDegree`, `adjOpCLMOfFintype`, `adjOpCLMOfFintype_def`, `adjOpCLMOfFintype_apply`, `isSelfAdjoint_adjOpCLMOfFintype`, `adjOpPMap_eq_toPMap_of_fintype` …

**Literature-linked results**

- *theorem, close match* — Symmetric dense-core identities and root spectral moment measures for adjacency operators on locally finite graphs. (50 declarations; Mohar 1982; Kesten 1959)

**Sources**: [Mohar 1982](https://doi.org/10.1016/0024-3795(82)90111-2), *The spectrum of an infinite graph*; [Kesten 1959](https://doi.org/10.1090/s0002-9947-1959-0109367-6), *Symmetric random walks on groups*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*


### Type-II Matrices, Cyclic Roots, and Uniform Mixing of Quantum Walks

`PaperLib.Combinatorics.SpectralGraph.UniformMixing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/UniformMixing.lean) · 75 public theorems · 11 definitions · 968 lines

This module develops the matrix-theoretic and spectral foundations of uniform mixing for continuous-time quantum walks on finite simple graphs:

1. **Schur inverses, Nomura Type-II matrices, and complex Hadamard matrices** (`Matrix.schurInv`, `Matrix.IsTypeII`): entrywise matrix inversion, Hadamard-product cancellation with the all-ones matrix, scalar and reindexing closure, and the characterization of complex Hadamard matrices as Type-II matrices with unit-modulus entries (`Matrix.isHadamard_iff_isTypeII_and_norm_eq_one`).
2. **Row-circulant complements, Björck's cyclic `n`-roots, and Mullin's correspondence** (`Matrix.IsCyclicRoot`, `Matrix.cyclicRootFirstRow`, `Matrix.normalizedRow`, `Matrix.consecutiveRatio`): symmetry and multiplication laws for `Matrix.rowCirculant`, the prefix-product modular recurrence, and both directions of the equivalence between Type-II / complex Hadamard row-circulant matrices on `Fin (m + 1)` and (unimodular) cyclic `(m + 1)`-roots.
3. **Uniform mixing of continuous-time quantum walks** (`SimpleGraph.HasUniformMixingAt`, `SimpleGraph.HasUniformMixing`): time-reversal symmetry, isomorphism invariance, Mullin's scaling obstruction producing a complex Hadamard and Type-II matrix `√|V| • G.quantumWalk t`, non-mixing at `t = 0` for `|V| ≥ 2`, the complete-graph classification (`1 ≤ |V| ≤ 4`), and explicit positive witnesses on `K₂`, `C₃`, and `C₄`.

**Main declarations**

- **Schur inverses & Type-II matrices**: `Matrix.schurInv`, `Matrix.schurInv_apply`, `Matrix.transpose_schurInv`, `Matrix.schurInv_schurInv`, `Matrix.hadamard_schurInv`, `Matrix.hadamard_schurInv_transpose_of_isSymm`, `Matrix.IsTypeII`, `Matrix.isTypeII_iff`, `Matrix.IsTypeII.apply_ne_zero`, `Matrix.IsTypeII.hadamard_schurInv`, `Matrix.IsTypeII.mul_schurInv_transpose`, `Matrix.IsTypeII.smul`, `Matrix.IsTypeII.reindex`, `Matrix.IsHadamard.isTypeII`, `Matrix.isHadamard_iff_isTypeII_and_norm_eq_one`, `Matrix.IsHadamard.smul_of_norm_eq_one`.
- **Row-circulants & Björck's cyclic roots**: `Matrix.rowCirculant_zero_left`, `Matrix.conjTranspose_rowCirculant`, `Matrix.rowCirculant_isSymm_iff`, `Matrix.rowCirculant_mul`, `Matrix.IsCyclicRoot`, `Matrix.isCyclicRoot_iff`, `Matrix.IsCyclicRoot.pos`, `Matrix.IsCyclicRoot.sum_prod_eq_zero`, `Matrix.IsCyclicRoot.prod_eq_one`, `Matrix.IsCyclicRoot.apply_ne_zero`, `Matrix.cyclicRootFirstRow`, `Matrix.cyclicRootFirstRow_apply`, `Matrix.cyclicRootFirstRow_zero`, `Matrix.cyclicRootFirstRow_succ`, `Matrix.cyclicRootFirstRow_add_one`, `Matrix.normalizedRow`, `Matrix.consecutiveRatio`, `Matrix.IsCyclicRoot.isTypeII_rowCirculant`, `Matrix.IsCyclicRoot.isHadamard_rowCirculant`, `Matrix.isCyclicRoot_of_isTypeII_rowCirculant`, `Matrix.isHadamard_rowCirculant_normalizedRow`, `Matrix.isCyclicRoot_of_isHadamard_rowCirculant`.
- **Uniform mixing on simple graphs**: `SimpleGraph.HasUniformMixingAt`, `SimpleGraph.hasUniformMixingAt_iff`, `SimpleGraph.hasUniformMixingAt_iff_of_nonempty`, `SimpleGraph.HasUniformMixingAt.norm_eq`, `SimpleGraph.HasUniformMixingAt.neg`, `SimpleGraph.Iso.hasUniformMixingAt_iff`, `SimpleGraph.HasUniformMixing`, `SimpleGraph.Iso.hasUniformMixing_iff`, `SimpleGraph.HasUniformMixingAt.isHadamard_sqrt_smul`, `SimpleGraph.HasUniformMixingAt.isTypeII_sqrt_smul`, `SimpleGraph.not_hasUniformMixingAt_zero`, `SimpleGraph.quantumWalk_top_apply`, `SimpleGraph.hasUniformMixingAt_top_iff`, `SimpleGraph.hasUniformMixing_top_iff`, `SimpleGraph.not_hasUniformMixing_top`, `SimpleGraph.hasUniformMixingAt_completeGraph_fin_two`, `SimpleGraph.hasUniformMixing_completeGraph_fin_two`, `SimpleGraph.hasUniformMixingAt_cycleGraph_three`, `SimpleGraph.hasUniformMixing_cycleGraph_three`, `SimpleGraph.quantumWalk_cycleGraph_four_apply`, `SimpleGraph.hasUniformMixingAt_cycleGraph_four`, `SimpleGraph.hasUniformMixing_cycleGraph_four`.

**Literature-linked results**

- *theorem, close match* — Spectral criteria for uniform mixing of quantum walks, Type-II matrix duality, and cyclic/Cayley mixing characterizations. (75 declarations; Godsil & Zhan 2017; Godsil 2011)

**Sources**: [Godsil & Zhan 2017](https://doi.org/10.37236/6855), *Uniform Mixing on Cayley Graphs*; [Godsil 2011](https://doi.org/10.1016/j.disc.2011.06.032), *State transfer on graphs*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*


### Complex Unit Gain Graph Laplacians, Subgraph Restrictions, and Extremal Eigenvalues

`PaperLib.Combinatorics.SpectralGraph.UnitGainLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/UnitGainLaplacian.lean) · 50 public theorems · 9 definitions · 856 lines

Flags: 2 formalization caveats

Building on `SimpleGraph.UnitGain` (`PaperLib.Combinatorics.SimpleGraph.UnitGain`), this module develops subgraph restriction, edge deletion, and vertex-induced subgraph operations on complex unit gain graphs together with the spectral theory of the unweighted gain Laplacian matrix `SimpleGraph.UnitGain.lapMatrix` (`L(Φ) = D(G) - A(Φ)`), its Rayleigh quadratic form, extremal eigenvalues `minLapEigenvalue` and `maxLapEigenvalue`, connected balance characterization, and signless Laplacian spectral radius dominance.

**Main declarations**

- **Implicit-edge evaluation and subgraph operations (`SimpleGraph.UnitGain`)**: `SimpleGraph.UnitGain.ofAdj`, `SimpleGraph.UnitGain.ofAdj_symm`, `SimpleGraph.UnitGain.coe_ofAdj_symm`, `SimpleGraph.UnitGain.switch_ofAdj`, `SimpleGraph.UnitGain.restrict`, `SimpleGraph.UnitGain.deleteEdges`, `SimpleGraph.UnitGain.induce`, `SimpleGraph.UnitGain.IsBalanced.restrict`, `SimpleGraph.UnitGain.IsBalanced.deleteEdges`, `SimpleGraph.UnitGain.IsBalanced.induce`, `SimpleGraph.UnitGain.IsBalanced.of_acyclic`.
- **Unweighted gain Laplacian, unitary switching, Rayleigh form, and extremal eigenvalues**: `SimpleGraph.UnitGain.adjMatrix_neg_one`, `SimpleGraph.UnitGain.lapMatrix`, `SimpleGraph.UnitGain.lapMatrix_eq_weightedLapMatrix_const_one`, `SimpleGraph.UnitGain.isHermitian_lapMatrix`, `SimpleGraph.UnitGain.lapMatrix_one`, `SimpleGraph.UnitGain.lapMatrix_neg_one`, `SimpleGraph.UnitGain.switchingUnitary`, `SimpleGraph.UnitGain.adjMatrix_switch_switchingUnitary`, `SimpleGraph.UnitGain.lapMatrix_switch`, `SimpleGraph.UnitGain.dotProduct_star_lapMatrix_mulVec_eq`, `SimpleGraph.UnitGain.re_dotProduct_star_lapMatrix_mulVec`, `SimpleGraph.UnitGain.posSemidef_lapMatrix`, `SimpleGraph.UnitGain.lapMatrix_mulVec_eq_zero_iff`, `SimpleGraph.UnitGain.minLapEigenvalue`, `SimpleGraph.UnitGain.maxLapEigenvalue`, `SimpleGraph.UnitGain.minLapEigenvalue_mul_le_rayleigh`, `SimpleGraph.UnitGain.rayleigh_le_maxLapEigenvalue_mul`, `SimpleGraph.UnitGain.IsSwitchingEquiv.minLapEigenvalue_eq`, `SimpleGraph.UnitGain.IsSwitchingEquiv.maxLapEigenvalue_eq`, `SimpleGraph.UnitGain.IsBalanced.minLapEigenvalue_eq_zero`, `SimpleGraph.UnitGain.Connected.minLapEigenvalue_eq_zero_iff`, `SimpleGraph.UnitGain.maxLapEigenvalue_le_signlessLapSpectralRadius`, `SimpleGraph.UnitGain.maxLapEigenvalue_neg_one`, `SimpleGraph.UnitGain.Connected.maxLapEigenvalue_eq_signlessLapSpectralRadius_iff`, `SimpleGraph.UnitGain.Connected.maxLapEigenvalue_eq_signlessLapSpectralRadius_iff_isAntiBalanced`.
- **Concrete $K_3$ witnesses**: `SimpleGraph.UnitGain.completeGraph_fin_three_one_minLapEigenvalue_eq_zero`, `SimpleGraph.UnitGain.completeGraph_fin_three_switched_one_minLapEigenvalue_eq_zero`, `SimpleGraph.UnitGain.completeGraph_fin_three_neg_one_minLapEigenvalue_pos`, `SimpleGraph.UnitGain.completeGraph_fin_three_maxLapEigenvalue_lt_four`, `SimpleGraph.UnitGain.completeGraph_fin_three_maxLapEigenvalue_neg_one`.

**Literature-linked results**

- *theorem, close match* — Rayleigh quadratic form, positive semidefiniteness, connected balance characterization, and signless Laplacian dominance for unit-gain Laplacians. (50 declarations; Reff 2012)

**Sources**: [Reff 2012](https://doi.org/10.1016/j.laa.2011.10.021), *Spectral properties of complex unit gain graphs*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*


### Vertex Energy, Kronecker Functional Calculus, and Splitting/Shadow Graphs

`PaperLib.Combinatorics.SpectralGraph.VertexEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/VertexEnergy.lean) · 35 public theorems · 10 definitions · 816 lines

This module develops the real vertex energy `SimpleGraph.vertexEnergy` of finite simple graphs (Arizmendi–Hidalgo–Juárez-Romero, 2018), multiplicative functional calculus for Kronecker products of real Hermitian matrices, and the general $m$-splitting graph `SimpleGraph.multiSplittingGraph`, $m$-shadow graph `SimpleGraph.shadowGraph`, and $2$-shadow graph `SimpleGraph.doubleShadowGraph`.

**Main declarations**

- **Kronecker and idempotent functional calculus**: `Matrix.IsHermitian.cfc_kronecker`, `Matrix.IsHermitian.cfc_abs_kronecker`, `Matrix.cfc_abs_allOnes`, `Matrix.aeval_sum_three_idempotents`.
- **Vertex energy of finite simple graphs**: `SimpleGraph.vertexEnergy`, `SimpleGraph.vertexEnergy_def`, `SimpleGraph.vertexEnergy_eq_cfc_adjMatrix`, `SimpleGraph.vertexEnergy_eq_sum_spectralProj`, `SimpleGraph.vertexEnergy_eq_sum_orthonormalBasis`, `SimpleGraph.vertexEnergy_eq_sum_eigenvectorBasis`, `SimpleGraph.vertexEnergy_nonneg`, `SimpleGraph.sum_vertexEnergy_eq_energy`, `SimpleGraph.Iso.vertexEnergy_eq`, `SimpleGraph.vertexEnergy_bot`, `SimpleGraph.vertexEnergy_eq_zero_iff_degree_eq_zero`, `SimpleGraph.vertexEnergy_pos_iff_degree_pos`, `SimpleGraph.vertexEnergy_le_energy`, `SimpleGraph.vertexEnergy_eq_of_exists_aut`.
- **General $m$-splitting and $m$-shadow graphs**: `SimpleGraph.multiSplittingGraph`, `SimpleGraph.multiSplittingGraph_def`, `SimpleGraph.instDecidableRelMultiSplittingGraphAdj`, `SimpleGraph.multiSplittingGraph_adj_inl_inl`, `SimpleGraph.multiSplittingGraph_adj_inl_inr`, `SimpleGraph.multiSplittingGraph_adj_inr_inl`, `SimpleGraph.multiSplittingGraph_adj_inr_inr`, `SimpleGraph.degree_multiSplittingGraph_inl`, `SimpleGraph.degree_multiSplittingGraph_inr`, `SimpleGraph.multiSplittingGraphZeroIso`, `SimpleGraph.multiSplittingGraphOneIso`, `SimpleGraph.shadowGraph`, `SimpleGraph.shadowGraph_def`, `SimpleGraph.instDecidableRelShadowGraphAdj`, `SimpleGraph.shadowGraph_adj`, `SimpleGraph.degree_shadowGraph`, `SimpleGraph.adjMatrix_shadowGraph`, `SimpleGraph.shadowGraphOneIso`, `SimpleGraph.doubleShadowGraph`, `SimpleGraph.doubleShadowGraph_def`, `SimpleGraph.instDecidableRelDoubleShadowGraphAdj`, `SimpleGraph.doubleShadowGraph_adj_inl_inl`, `SimpleGraph.doubleShadowGraph_adj_inl_inr`, `SimpleGraph.doubleShadowGraph_adj_inr_inl`, `SimpleGraph.doubleShadowGraph_adj_inr_inr`, `SimpleGraph.shadowGraphTwoIso`.
- **Concrete witnesses**: `SimpleGraph.vertexEnergy_top_fin_two`, `SimpleGraph.vertexEnergy_pathGraph_three`.

**Literature-linked results**

- *theorem, close match* — Arizmendi-Hidalgo-Juarez-Romero vertex-energy inequalities, Kronecker product multiplicativity, and splitting/shadow formulas. (35 declarations; Arizmendi, Fernandez Hidalgo & Juarez-Romero 2018)

**Sources**: [Arizmendi, Fernandez Hidalgo & Juarez-Romero 2018](https://doi.org/10.1016/j.laa.2018.08.014), *Energy of a vertex*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Walk-Regular Graphs, Subgraph Centrality, Walk Entropy, and Benzi's Theorem

`PaperLib.Combinatorics.SpectralGraph.WalkEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/WalkEntropy.lean) · 64 public theorems · 8 definitions · 940 lines

Flags: states conjecture(s)

This module develops walk-regular simple graphs (`SimpleGraph.IsWalkRegular`), inverse-temperature subgraph centrality (`SimpleGraph.subgraphCentrality`), walk entropy (`SimpleGraph.walkEntropy`) and its Gibbs probability mass function (`SimpleGraph.subgraphCentralityPMF`), Benzi's 2014 accumulation-point theorem resolving the Estrada–de la Peña–Hatano conjecture, and the canonical open conjectures of Estrada and Kloster–Král'–Sullivan on walk-entropy maximality:

- `G.IsWalkRegular` requires closed-walk counts of every length `ℓ : ℕ` to be vertex-independent, characterized spectrally by diagonal constancy of every spectral projection `G.spectralProj θ`.
- `G.subgraphCentrality β v := (NormedSpace.exp (β • G.adjMatrix ℝ)) v v` is strictly positive and real-analytic on `ℝ`, sums to `(NormedSpace.exp (β • G.adjMatrix ℝ)).trace` (`G.estradaIndex` at `β = 1`), and has `k`-th derivative `(G.adjMatrix ℝ ^ k) v v` at `β = 0`.
- `G.walkEntropy β` equals `InformationTheory.pmfShannonEntropyReal (G.subgraphCentralityPMF β)` on nonempty graphs, satisfies `0 ≤ G.walkEntropy β ≤ Real.log (Fintype.card V)` with equality iff `G.subgraphCentrality β` is constant across vertices, and forces `G.IsWalkRegular` whenever maximum entropy holds on a subset `I ⊆ ℝ` admitting an accumulation point.

**Main declarations**

- **Walk-regular simple graphs**: `SimpleGraph.IsWalkRegular`, `SimpleGraph.isWalkRegular_def`, `SimpleGraph.isWalkRegular_iff_forall_one_le`, `SimpleGraph.isWalkRegular_iff_adjMatrix_pow_diag_eq`, `SimpleGraph.isWalkRegular_iff_adjMatrix_real_pow_diag_eq`, `SimpleGraph.isWalkRegular_iff_spectralProj_diag_eq`, `SimpleGraph.IsWalkRegular.degree_eq`, `SimpleGraph.IsWalkRegular.exists_isRegularOfDegree`, `SimpleGraph.Iso.isWalkRegular_iff`, `SimpleGraph.isWalkRegular_of_forall_exists_aut`, `SimpleGraph.isWalkRegular_of_subsingleton`, `SimpleGraph.IsWalkRegular.nontrivial_of_not`, `SimpleGraph.isWalkRegular_bot`, `SimpleGraph.isWalkRegular_top`, `SimpleGraph.isWalkRegular_cycleGraph`, `SimpleGraph.not_isWalkRegular_pathGraph_three`.
- **Subgraph centrality**: `SimpleGraph.subgraphCentrality`, `SimpleGraph.subgraphCentrality_def`, `SimpleGraph.subgraphCentrality_eq_exp_adjMatrix_apply`, `SimpleGraph.subgraphCentrality_zero`, `SimpleGraph.sum_subgraphCentrality_eq_trace_exp`, `SimpleGraph.sum_subgraphCentrality_one_eq_estradaIndex`, `SimpleGraph.Iso.subgraphCentrality_eq`, `SimpleGraph.exp_smul_adjMatrix_eq_sum_spectralProj`, `SimpleGraph.subgraphCentrality_eq_sum_spectralProj`, `SimpleGraph.subgraphCentrality_eq_sum_orthonormalBasis`, `SimpleGraph.subgraphCentrality_eq_sum_eigenvectorBasis`, `SimpleGraph.subgraphCentrality_pos`, `SimpleGraph.sum_subgraphCentrality_pos`, `SimpleGraph.hasSum_subgraphCentrality`, `SimpleGraph.analyticOnNhd_subgraphCentrality`, `SimpleGraph.continuous_subgraphCentrality`, `SimpleGraph.iteratedDeriv_subgraphCentrality`, `SimpleGraph.iteratedDeriv_subgraphCentrality_zero`, `SimpleGraph.deriv_subgraphCentrality_zero`, `SimpleGraph.iteratedDeriv_two_subgraphCentrality_zero`.
- **Walk entropy and Benzi's theorem**: `SimpleGraph.walkEntropy`, `SimpleGraph.walkEntropy_def`, `SimpleGraph.walkEntropy_eq_exp_adjMatrix`, `SimpleGraph.walkEntropy_isEmpty`, `SimpleGraph.walkEntropy_zero`, `SimpleGraph.Iso.walkEntropy_eq`, `SimpleGraph.continuous_walkEntropy`, `SimpleGraph.subgraphCentralityPMF`, `SimpleGraph.subgraphCentralityPMF_def`, `SimpleGraph.subgraphCentralityPMF_apply`, `SimpleGraph.toReal_subgraphCentralityPMF_apply`, `SimpleGraph.walkEntropy_eq_pmfShannonEntropyReal`, `SimpleGraph.walkEntropy_nonneg`, `SimpleGraph.walkEntropy_le_log_card`, `SimpleGraph.walkEntropy_eq_log_card_iff`, `SimpleGraph.IsWalkRegular.subgraphCentrality_eq`, `SimpleGraph.IsWalkRegular.walkEntropy_eq_log_card`, `SimpleGraph.isWalkRegular_of_accPt_walkEntropy_eq_log_card`, `SimpleGraph.isWalkRegular_iff_forall_nonneg_walkEntropy_eq_log_card`, `SimpleGraph.isWalkRegular_iff_forall_walkEntropy_eq_log_card`.
- **Open conjectures and witnesses**: `SimpleGraph.EstradaWalkEntropyAtOneConjecture`, `SimpleGraph.WalkEntropyRationalTempConjecture`, `SimpleGraph.WalkEntropyRationalTempConjecture.estradaWalkEntropyAtOneConjecture`, `SimpleGraph.WalkEntropyMaxRootsConjecture`, `SimpleGraph.walkEntropy_cycleGraph_four`, `SimpleGraph.walkEntropy_pathGraph_three_lt_log_three`.

**Literature-linked results**

- *conjecture, exact match* — Estrada unit-temperature walk-entropy conjecture (Kloster-Kral'-Sullivan 2018 Conjecture 4; originally Estrada 2013). (1 declaration; Kloster, Král' & Sullivan 2018)
- *conjecture, exact match* — Kloster-Kral'-Sullivan (2018) Conjecture 5 characterizing walk-regularity via maximum walk entropy at a positive rational temperature. (1 declaration; Kloster, Král' & Sullivan 2018)
- *conjecture, exact match* — Kloster-Kral'-Sullivan (2018) Conjecture 6 bounding the cardinality of maximum-entropy roots for non-walk-regular graphs. (1 declaration; Kloster, Král' & Sullivan 2018)
- *theorem, exact match* — Benzi (2014) Theorem 2.2 proving walk-regularity from maximum walk entropy on a subset admitting an accumulation point. (1 declaration; Benzi 2014)
- *theorem, close match* — Resolution of the Estrada-de la Pena-Hatano conjecture, analytic subgraph-centrality identities, conjecture equivalences, and walk-entropy witnesses. (63 declarations; Benzi 2014; Estrada & de la Peña 2014; Kloster, Král' & Sullivan 2018)

**Sources**: [Kloster, Král' & Sullivan 2018](https://doi.org/10.1016/j.laa.2018.02.009), *Walk entropy and walk-regularity*; [Benzi 2014](https://doi.org/10.1016/j.laa.2013.12.014), *A note on walk entropies in graphs*; [Estrada & de la Peña 2014](https://doi.org/10.1016/j.laa.2014.06.030), *Maximum walk entropy implies walk regularity*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*


