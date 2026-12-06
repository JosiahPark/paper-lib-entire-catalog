# Submodular Hypergraph

Area `PaperLib.Combinatorics.SubmodularHypergraph` of DeepMind's PaperLib: 12 modules, 374 public theorems, 86 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CenteredRayleigh` | 31 | Centered Rayleigh Quotient, Second-Eigenvalue Variational Identity, and Threshold Rounding |
| `CheegerInequalities` | 16 | Higher-Order Cheeger Inequalities for Submodular Hypergraph `p`-Laplacians |
| `ChoquetCoarea` | 7 | Discrete Choquet Coarea and Thresholding Inequalities for Submodular Hypergraphs |
| `Connectivity` | 34 | Connectivity, Effective Primal Graphs, and Indecomposable Hyperedge Reduction |
| `Defs` | 67 | Submodular Hypergraphs, Cut Conductance, and Multi-Way Cheeger Constants |
| `LovaszSubdiff` | 44 | Lovász Extension Subdifferentials, Symmetric Homogeneity, and Order Compatibility |
| `MinimaxSpectrum` | 35 | Nonsmooth Lusternik–Schnirelmann Minimax Spectrum on `𝒮_{p,μ}` |
| `NodalClique` | 23 | Eigenvector Balance, Strong Nodal Bounds, and Weak Nodal Clique Coupling |
| `NodalSpace` | 52 | Strong and Weak Nodal Domains and Nodal Energy Inequalities |
| `NodalTheorem` | 3 | Courant Nodal Domain Theorem for Weak Nodal Domains and Second Eigenvectors |
| `PLaplacian` | 50 | Set-Valued `p`-Laplacians and `p`-Dirichlet Energies on Submodular Hypergraphs |
| `VariationalEigenpairs` | 12 | Variational Eigenpair Characterizations for Submodular Hypergraph `p`-Laplacians |

### Centered Rayleigh Quotient, Second-Eigenvalue Variational Identity, and Threshold Rounding

`PaperLib.Combinatorics.SubmodularHypergraph.CenteredRayleigh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SubmodularHypergraph/CenteredRayleigh.lean) · 31 public theorems · 6 definitions · 1,141 lines

Flags: 3 formalization caveats

This module develops the shift-invariant centered `ℓ_{p,μ}` norm-power functional `Z_{p,μ}(x) = inf_{c ∈ ℝ} ‖x - c 1‖_{p,μ}^p`, the centered Rayleigh quotient `R_p^c(x) = Q_p(x) / Z_{p,μ}(x)`, the exact variational characterization `inf_{x nonconstant} R_p^c(x) = λ_2^{(p)}` (`1 ≤ p`) and `λ_2^{(1)} = h_2`, and the optimal sweep-cut conductance rounding bound `c(x) ≤ p * τ ^ ((p - 1) / p) * R_p^c(x) ^ (1 / p)` for every nonconstant vector `x : V → ℝ` (`1 ≤ p`).

**Main declarations**

- `SubmodularHypergraph.centeredNormPowAt`: shifted norm power `Z_{p,μ}(x, c) = ‖x - c 1‖_{p,μ}^p`.
- `SubmodularHypergraph.centeredNormPow`: centered norm power `Z_{p,μ}(x) = inf_{c ∈ ℝ} Z_{p,μ}(x, c)`.
- `SubmodularHypergraph.centeredRayleigh`: centered Rayleigh quotient `Q_p(x) / Z_{p,μ}(x)`.
- `SubmodularHypergraph.exists_isMinOn_centeredNormPowAt`: attainment of `Z_{p,μ}(x)` by an optimal shift `c_* ∈ ℝ` for `0 < p` and `[Nonempty V]`.
- `SubmodularHypergraph.centeredRayleigh_smul_add_const`: scale and constant-shift invariance `G.centeredRayleigh p (fun v ↦ a * x v + b) = G.centeredRayleigh p x` (`a ≠ 0`, `0 < p`).
- `SubmodularHypergraph.balVol` and `SubmodularHypergraph.lovaszExtension_balVol_eq_centeredNormPow_one`: exact identity between `Z_{1,μ}(x)` and the Lovász extension of `S ↦ min (G.vol S) (G.vol Sᶜ)`.
- `SubmodularHypergraph.sInf_centeredRayleigh_eq_minimaxEigenvalue_two`: variational identity `sInf (G.centeredRayleigh p '' {x : V → ℝ | ¬∃ c : ℝ, x = fun _ ↦ c}) = G.minimaxEigenvalue p 2` for all `1 ≤ p` and `[Nontrivial V]`.
- `SubmodularHypergraph.minimaxEigenvalue_one_two_eq_cheegerConstant_two` and `SubmodularHypergraph.sInf_centeredRayleigh_one_eq_cheegerConstant_two`: exact `1`-Laplacian Cheeger identities `G.minimaxEigenvalue 1 2 = G.cheegerConstant 2` and `inf_{x nonconstant} R_1^c(x) = h_2`.
- `SubmodularHypergraph.thresholdSet` and `SubmodularHypergraph.optThresholdConductance`: sweep-cut threshold set `{v | θ < x v}` and optimal threshold conductance `c(x)`.
- `SubmodularHypergraph.optThresholdConductance_le_centeredRayleigh` and `SubmodularHypergraph.optThresholdConductance_le_of_isMinOn_zero`: sweep-cut conductance rounding theorem `c(x) ≤ p * G.maxDegRatio ^ ((p - 1) / p) * (G.centeredRayleigh p x) ^ (1 / p)` for all nonconstant `x : V → ℝ` and `1 ≤ p`.

**Literature-linked results**

- *theorem, close match* — Proves second-eigenvalue variational characterizations and threshold-rounding inequalities relating centered Rayleigh quotients to Cheeger conductance. (31 declarations; Tudisco & Hein 2018; Yoshida 2019; Saito & Herbster 2022)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Tudisco & Hein 2018](https://doi.org/10.4171/jst/216), *A nodal domain theorem and a higher-order Cheeger inequality for the graph p-Laplacian*; [Yoshida 2019](https://doi.org/10.1137/1.9781611975482.160), *Cheeger Inequalities for Submodular Transformations*; [Saito & Herbster 2022](https://doi.org/10.1007/s10994-022-06264-y), *Generalizing p-Laplacian: spectral hypergraph theory and a partitioning algorithm*


### Higher-Order Cheeger Inequalities for Submodular Hypergraph `p`-Laplacians

`PaperLib.Combinatorics.SubmodularHypergraph.CheegerInequalities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SubmodularHypergraph/CheegerInequalities.lean) · 16 public theorems · 1 definitions · 800 lines

This module establishes `ℓ_{p,μ}`-sphere block-indicator normalization, multi-way complement-mediant expansion-to-conductance uncrossing, and two-sided higher-order Cheeger inequalities for general and homogeneous submodular hypergraph `p`-Laplacians (`1 ≤ p`).

**Main declarations**

- `SubmodularHypergraph.setIndicator`: indicator vector `1_S : W → ℝ` of a finite subset `S`.
- `SubmodularHypergraph.maxDegRatio_pos_of_edges_nonempty`: strict positivity `0 < G.maxDegRatio` whenever `G.edges.Nonempty`.
- `SubmodularHypergraph.lpMuNormPow_sum_setIndicator_eq_one`: `ℓ_{p,μ}`-sphere normalization identity `∑ i, |α i| ^ p * G.vol (P i) = 1` for pairwise-disjoint block combinations.
- `SubmodularHypergraph.minimaxEigenvalue_le_cheegerConstant` and `SubmodularHypergraph.minimaxEigenvalue_le_cheegerConstant_of_isHomogeneous`: upper `k`-way Cheeger inequalities for general and homogeneous submodular hypergraphs.
- `SubmodularHypergraph.cheegerConstant_le_max_expansion`: exact constant-`1` `k`-way complement-mediant uncrossing (`2 ≤ m`).
- `SubmodularHypergraph.cheegerConstant_le_of_isEigenpair` and `SubmodularHypergraph.cheegerConstant_le_of_isEigenpair_of_isHomogeneous`: nodal-count lower Cheeger bounds for any `p`-Laplacian eigenpair.
- `SubmodularHypergraph.cheeger_bounds_minimaxEigenvalue` and `SubmodularHypergraph.cheeger_bounds_minimaxEigenvalue_of_isHomogeneous`: combined two-sided higher-order Cheeger inequalities for `G.minimaxEigenvalue p k`.

**Literature-linked results**

- *theorem, close match* — Proves higher-order Cheeger inequalities bounding k-way cut conductance by p-Laplacian minimax and Rayleigh eigenvalues. (16 declarations; Lee, Gharan & Trevisan 2014; Tudisco & Hein 2018; Yoshida 2019; Saito & Herbster 2022)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Bretto 2013](https://doi.org/10.1007/978-3-319-00080-0), *Hypergraph Theory*; [Lee, Gharan & Trevisan 2014](https://doi.org/10.1145/2665063), *Multiway Spectral Partitioning and Higher-Order Cheeger Inequalities*; [Tudisco & Hein 2018](https://doi.org/10.4171/jst/216), *A nodal domain theorem and a higher-order Cheeger inequality for the graph p-Laplacian*; [Yoshida 2019](https://doi.org/10.1137/1.9781611975482.160), *Cheeger Inequalities for Submodular Transformations*; [Saito & Herbster 2022](https://doi.org/10.1007/s10994-022-06264-y), *Generalizing p-Laplacian: spectral hypergraph theory and a partitioning algorithm*


### Discrete Choquet Coarea and Thresholding Inequalities for Submodular Hypergraphs

`PaperLib.Combinatorics.SubmodularHypergraph.ChoquetCoarea` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SubmodularHypergraph/ChoquetCoarea.lean) · 7 public theorems · 0 definitions · 831 lines

This module establishes elementary and Amghibech two-point scalar power-difference inequalities, hyperedge subtype restriction of `edgeLovasz`, and discrete Choquet coarea expansion and conductance thresholding bounds for general and homogeneous submodular hypergraph `p`-Laplacians (`1 ≤ p`).

**Main declarations**

- `SubmodularHypergraph.rpow_sub_rpow_le_mul_rpow`: elementary power-difference bound `a ^ p - b ^ p ≤ p * (a - b) * a ^ (p - 1)` for `0 ≤ b ≤ a` and `1 ≤ p`.
- `SubmodularHypergraph.rpow_sub_rpow_le_of_le` and `SubmodularHypergraph.abs_rpow_sub_rpow_le`: Amghibech's two-point power-difference inequality `a ^ p - b ^ p ≤ (p / 2 ^ (1 - 1 / p)) * (a - b) * (a ^ p + b ^ p) ^ (1 - 1 / p)`.
- `SubmodularHypergraph.exists_threshold_expansion_one_le`: discrete Choquet coarea thresholding at `p = 1`.
- `SubmodularHypergraph.exists_threshold_expansion_le` and `SubmodularHypergraph.exists_threshold_expansion_le_of_isHomogeneous`: discrete Choquet expansion thresholding for `1 ≤ p` in general and homogeneous submodular hypergraphs.
- `SubmodularHypergraph.exists_threshold_conductance_le_of_vol_support_le`: conductance thresholding under the half-volume support bound `G.vol (posSupport x) ≤ G.vol Finset.univ / 2`.

**Literature-linked results**

- *theorem, close match* — Proves scalar power-difference inequalities, discrete Choquet coarea identities, and threshold conductance bounds for Lovász extensions. (7 declarations; Lovász 1983; Yoshida 2019; Tudisco & Hein 2018)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Berge 1989](https://doi.org/10.1016/s0924-6509(08)x7007-2), *Hypergraphs - Combinatorics of Finite Sets*; [Lovász 1983](https://doi.org/10.1007/978-3-642-68874-4_10), *Submodular functions and convexity*; [Yoshida 2019](https://doi.org/10.1137/1.9781611975482.160), *Cheeger Inequalities for Submodular Transformations*; [Tudisco & Hein 2018](https://doi.org/10.4171/jst/216), *A nodal domain theorem and a higher-order Cheeger inequality for the graph p-Laplacian*


### Connectivity, Effective Primal Graphs, and Indecomposable Hyperedge Reduction

`PaperLib.Combinatorics.SubmodularHypergraph.Connectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SubmodularHypergraph/Connectivity.lean) · 34 public theorems · 11 definitions · 835 lines

This module develops cut-volume connectivity, hyperedge inseparability equivalence classes, the effective primal graph, canonical indecomposable hyperedge reduction, and non-homogeneous separation witnesses for `SubmodularHypergraph V`:

1. **Cut-volume connectivity and Cheeger positivity**: `AreVertConnected`, `IsConnected`, and equivalence with `0 < G.cheegerConstant 2` on `[Nontrivial V]`.
2. **Hyperedge inseparability and `effectiveGraph`**: zero-cut uncrossing (`edgeCut_eq_add_of_edgeCut_eq_zero`), `EdgeInseparable`, `eComp`, additive block decomposition (`edgeCut_eq_sum_eComp`), `effectiveGraph`, and equivalence between `effectiveGraph.Reachable` / `effectiveGraph.Connected` and `AreVertConnected` / `IsConnected`.
3. **Canonical indecomposable reduction**: `IsIndecomposable`, one-shot canonical reduction `reduced`, and `exists_indecomposable_reduction` preserving `mu`, `cutVol`, and `effectiveGraph` while ensuring all active hyperedges are indecomposable.
4. **Non-vacuity and inhomogeneity witness**: `cardSymmCutFinFour`, `inhomogeneousFinFour`, and `exists_connected_not_isHomogeneous_fin_four` on `Fin 4`.

**Main declarations**

- `SubmodularHypergraph.AreVertConnected`, `SubmodularHypergraph.IsConnected`, `SubmodularHypergraph.isConnected_iff_cheegerConstant_two_pos`.
- `SubmodularHypergraph.edgeCut_eq_add_of_edgeCut_eq_zero`, `SubmodularHypergraph.EdgeInseparable`, `SubmodularHypergraph.eComp`, `SubmodularHypergraph.edgeCut_eq_sum_eComp`, `SubmodularHypergraph.effectiveGraph`, `SubmodularHypergraph.effectiveGraph_reachable_iff_areVertConnected`, `SubmodularHypergraph.isConnected_iff_effectiveGraph_connected`.
- `SubmodularHypergraph.IsIndecomposable`, `SubmodularHypergraph.reduced`, `SubmodularHypergraph.exists_indecomposable_reduction`.
- `SubmodularHypergraph.cardSymmCutFinFour`, `SubmodularHypergraph.inhomogeneousFinFour`, `SubmodularHypergraph.exists_connected_not_isHomogeneous_fin_four`.

**Literature-linked results**

- *theorem, close match* — Proves connected-component decompositions and faithful reductions collapsing inseparable hyperedges while preserving Dirichlet energies. (34 declarations; Yoshida 2019; Lovász 1983)

**Sources**: [Berge 1989](https://doi.org/10.1016/s0924-6509(08)x7007-2), *Hypergraphs - Combinatorics of Finite Sets*; [Bretto 2013](https://doi.org/10.1007/978-3-319-00080-0), *Hypergraph Theory*; [Yoshida 2019](https://doi.org/10.1137/1.9781611975482.160), *Cheeger Inequalities for Submodular Transformations*; [Lovász 1983](https://doi.org/10.1007/978-3-642-68874-4_10), *Submodular functions and convexity*


### Submodular Hypergraphs, Cut Conductance, and Multi-Way Cheeger Constants

`PaperLib.Combinatorics.SubmodularHypergraph.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SubmodularHypergraph/Defs.lean) · 67 public theorems · 17 definitions · 747 lines

Flags: 5 formalization caveats

This module defines vertex-weighted submodular hypergraphs `SubmodularHypergraph V` on finite vertex sets and develops their degree, volume, cut-boundary, conductance, and multi-way Cheeger invariants:

1. **Submodular hypergraph carrier and constructors**: `SubmodularHypergraph`, normalized symmetric submodular hyperedge cut weights, hyperedge cardinality lower bound (`two_le_card_of_mem_edges`), bridge to `Hypergraph V` (`toHypergraph`), homogeneity predicate (`IsHomogeneous`), and canonical constructors from homogeneous hypergraphs (`ofHomogeneous`) and weighted simple graphs (`ofSimpleGraph`).
2. **Degrees, volumes, cut boundaries, and multi-way Cheeger constants**: `degree`, `maxDegRatio`, `maxEdgeCard`, `vol`, `boundary`, `cutVol` (with symmetric submodularity and boundary-restricted sum formula), `expansion`, `conductance`, `kWayPartitions`, `maxBlockConductance`, and `cheegerConstant` (with finite attainment and `k = 1, 2` specializations).

**Main declarations**

- `SubmodularHypergraph`, `SubmodularHypergraph.toHypergraph`, `SubmodularHypergraph.IsHomogeneous`, `SubmodularHypergraph.homogeneousEdgeCut`, `SubmodularHypergraph.ofHomogeneous`, `SubmodularHypergraph.ofSimpleGraph`.
- `SubmodularHypergraph.degree`, `SubmodularHypergraph.maxDegRatio`, `SubmodularHypergraph.maxEdgeCard`, `SubmodularHypergraph.vol`, `SubmodularHypergraph.boundary`, `SubmodularHypergraph.cutVol`, `SubmodularHypergraph.expansion`, `SubmodularHypergraph.conductance`, `SubmodularHypergraph.kWayPartitions`, `SubmodularHypergraph.maxBlockConductance`, `SubmodularHypergraph.cheegerConstant`.

**Literature-linked results**

- *theorem, close match* — Proves basic submodularity, symmetry, homogeneity reductions, and nonnegativity properties of cut volumes and multi-way Cheeger constants. (67 declarations; Yoshida 2019; Lovász 1983; Tudisco & Hein 2018; Lee, Gharan & Trevisan 2014)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Berge 1989](https://doi.org/10.1016/s0924-6509(08)x7007-2), *Hypergraphs - Combinatorics of Finite Sets*; [Yoshida 2019](https://doi.org/10.1137/1.9781611975482.160), *Cheeger Inequalities for Submodular Transformations*; [Lovász 1983](https://doi.org/10.1007/978-3-642-68874-4_10), *Submodular functions and convexity*; [Tudisco & Hein 2018](https://doi.org/10.4171/jst/216), *A nodal domain theorem and a higher-order Cheeger inequality for the graph p-Laplacian*; [Lee, Gharan & Trevisan 2014](https://doi.org/10.1145/2665063), *Multiway Spectral Partitioning and Higher-Order Cheeger Inequalities*


### Lovász Extension Subdifferentials, Symmetric Homogeneity, and Order Compatibility

`PaperLib.Combinatorics.SubmodularHypergraph.LovaszSubdiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SubmodularHypergraph/LovaszSubdiff.lean) · 44 public theorems · 6 definitions · 887 lines

This module develops the convex subdifferential calculus of the Lovász extension on finite ground sets, its symmetry and sign-scaling laws for normalized symmetric submodular functions, strict coordinate-order compatibility (`CoordStrictCompatible`), hyperedge base-polytope support locality, and discrete Choquet chain-prefix telescoping identities:

1. **Convex subdifferentials and base-polyhedron argmax duality**: `lovaszSubdiff`, equivalence with `basePolyhedron F` support maximization (`mem_lovaszSubdiff_iff_mem_basePolyhedron`), greedy subgradient membership (`greedyVec_mem_lovaszSubdiff`), support-function supremum formula (`lovaszExtension_eq_sSup_basePolyhedron`), global Lipschitz continuity, and bridge to `VariationalAnalysis.clarkeGradSubdiff` on `EuclideanSpace ℝ V`.
2. **Symmetric submodular calculus**: automatic nonnegativity (`nonneg_of_isSymmSubmodular_of_map_empty`), evenness (`lovaszExtension_neg_of_isSymmSubmodular`), absolute scalar homogeneity (`lovaszExtension_smul_abs`), set-valued sign scaling (`realSignSet`, `lovaszSubdiff_smul_of_ne_zero`, `signSet_smul_lovaszSubdiff_subset`, `lovaszSubdiff_zero_eq_basePolyhedron`), and constant-vector orthogonality (`sum_eq_zero_of_mem_lovaszSubdiff`).
3. **Strict coordinate-order compatibility**: `CoordStrictCompatible` (`x ⇀ x'`), preservation of antitone enumerations, subgradient inclusion (`lovaszSubdiff_subset_of_coordStrictCompatible`), and inner-product evaluation (`sum_mul_eq_lovaszExtension_of_coordStrictCompatible`).
4. **Hyperedge Lovász extensions and discrete Choquet telescoping**: `edgeLovasz`, `edgeSubdiff`, `edgeBasePolytope`, support vanishing outside `e`, coordinate locality on `e`, homogeneous oscillation formula (`edgeLovasz_of_isHomogeneous`), and chain-prefix telescoping (`lovaszExtension_eq_sum_chainPrefix`).

**Main declarations**

- `SubmodularHypergraph.lovaszSubdiff`, `SubmodularHypergraph.mem_lovaszSubdiff_iff_mem_basePolyhedron`, `SubmodularHypergraph.greedyVec_mem_lovaszSubdiff`, `SubmodularHypergraph.lovaszExtension_eq_sSup_basePolyhedron`, `SubmodularHypergraph.clarkeGradSubdiff_lovaszExtension_eq`.
- `SubmodularHypergraph.realSignSet`, `SubmodularHypergraph.nonneg_of_isSymmSubmodular_of_map_empty`, `SubmodularHypergraph.lovaszExtension_neg_of_isSymmSubmodular`, `SubmodularHypergraph.lovaszExtension_smul_abs`, `SubmodularHypergraph.lovaszSubdiff_smul_of_ne_zero`, `SubmodularHypergraph.signSet_smul_lovaszSubdiff_subset`, `SubmodularHypergraph.sum_eq_zero_of_mem_lovaszSubdiff`.
- `SubmodularHypergraph.CoordStrictCompatible`, `SubmodularHypergraph.lovaszSubdiff_subset_of_coordStrictCompatible`, `SubmodularHypergraph.sum_mul_eq_lovaszExtension_of_coordStrictCompatible`.
- `SubmodularHypergraph.edgeLovasz`, `SubmodularHypergraph.edgeSubdiff`, `SubmodularHypergraph.edgeBasePolytope`, `SubmodularHypergraph.apply_eq_zero_of_mem_edgeBasePolytope`, `SubmodularHypergraph.edgeLovasz_congr_on_edge`, `SubmodularHypergraph.edgeLovasz_of_isHomogeneous`, `SubmodularHypergraph.lovaszExtension_eq_sum_chainPrefix`.

**Literature-linked results**

- *theorem, close match* — Proves subdifferential characterization, symmetric positive homogeneity, and Edmonds-type order-compatibility identities for Lovász extensions. (44 declarations; Lovász 1983; Yoshida 2019)

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Lovász 1983](https://doi.org/10.1007/978-3-642-68874-4_10), *Submodular functions and convexity*; [Yoshida 2019](https://doi.org/10.1137/1.9781611975482.160), *Cheeger Inequalities for Submodular Transformations*


### Nonsmooth Lusternik–Schnirelmann Minimax Spectrum on `𝒮_{p,μ}`

`PaperLib.Combinatorics.SubmodularHypergraph.MinimaxSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SubmodularHypergraph/MinimaxSpectrum.lean) · 35 public theorems · 7 definitions · 1,415 lines

Flags: 4 formalization caveats

This file develops the Krasnoselskii-genus Lusternik–Schnirelmann minimax theory for locally Lipschitz even functionals on the weighted `ℓ_{p,μ}` sphere `𝒮_{p,μ}` (`p ≥ 1`) of a finite submodular hypergraph via a finite-dimensional tent-partition descent deformation and Lebourg's mean value theorem, and specializes it to the variational spectrum `{λ_k^{(p)}}_{k = 1}^N` of `△_p`.

**Main declarations**

- `SubmodularHypergraph.sphereGenusFamily`, `SubmodularHypergraph.IsSphereLocallyLipschitz`, `SubmodularHypergraph.sphereProj`, `SubmodularHypergraph.zeroHomogExt`, `SubmodularHypergraph.lsCriticalSet`, `SubmodularHypergraph.lsMinimaxValue`, `SubmodularHypergraph.minimaxEigenvalue`.
- `SubmodularHypergraph.subspace_inter_mem_sphereGenusFamily`, `SubmodularHypergraph.krasnoselskiiGenus_lsCriticalSet_ge_of_eq`, `SubmodularHypergraph.exists_mem_lsCriticalSet_of_minimizingSet`.
- `SubmodularHypergraph.exists_isEigenpair_minimaxEigenvalue`, `SubmodularHypergraph.exists_isEigenpair_of_minimizingSet`, `SubmodularHypergraph.krasnoselskiiGenus_eigenpairSet_ge_of_eq`, `SubmodularHypergraph.minimaxEigenvalue_one_eq_zero`, `SubmodularHypergraph.minimaxEigenvalue_two_pos_of_isConnected`.

**Literature-linked results**

- *theorem, close match* — Proves deformation lemmas, Palais–Smale compactness, and Lusternik–Schnirelmann critical-point existence for minimax eigenvalues of the p-Laplacian. (35 declarations; Tudisco & Hein 2018; Deidda, Putti & Tudisco 2023)

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Tudisco & Hein 2018](https://doi.org/10.4171/jst/216), *A nodal domain theorem and a higher-order Cheeger inequality for the graph p-Laplacian*; [Deidda, Putti & Tudisco 2023](https://doi.org/10.1016/j.acha.2022.12.003), *Nodal domain count for the generalized graph p-Laplacian*


### Eigenvector Balance, Strong Nodal Bounds, and Weak Nodal Clique Coupling

`PaperLib.Combinatorics.SubmodularHypergraph.NodalClique` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SubmodularHypergraph/NodalClique.lean) · 23 public theorems · 3 definitions · 1,181 lines

This file proves the global mass-balance identities for `p`-Laplacian eigenvectors, the Courant nodal upper bound for strong nodal domains across all `1 ≤ p`, and the `eComp` clique-level absorption, energy-tightness, and disjoint-bridge coefficient-coupling theorems for weak nodal domains when `1 < p`.

**Main declarations**

- `SubmodularHypergraph.muPosPow`, `SubmodularHypergraph.muZeroVol`, `SubmodularHypergraph.muNegPow`.
- `SubmodularHypergraph.muPosPow_eq_muNegPow_of_one_lt`, `SubmodularHypergraph.abs_muPosPow_sub_muNegPow_le_muZeroVol`, `SubmodularHypergraph.isMinOn_lpMuNormPow_sub_const_zero`.
- `SubmodularHypergraph.two_le_card_weakNodalDomains_of_one_lt`, `SubmodularHypergraph.two_le_card_strongNodalDomains_of_one_lt`, `SubmodularHypergraph.card_strongNodalDomains_le_of_isEigenpair`.
- `SubmodularHypergraph.clique_posWeakNodal_absorbs`, `SubmodularHypergraph.clique_negWeakNodal_absorbs`, `SubmodularHypergraph.weakNodal_energy_eq_tightness`, `SubmodularHypergraph.eq_of_disjoint_eComp_bridge`.

**Literature-linked results**

- *theorem, close match* — Proves global mass-balance identities, strong nodal domain upper bounds, and weak nodal clique coupling inequalities. (23 declarations; Tudisco & Hein 2018; Deidda, Putti & Tudisco 2023; Lee, Gharan & Trevisan 2014)

**Sources**: [Bretto 2013](https://doi.org/10.1007/978-3-319-00080-0), *Hypergraph Theory*; [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Tudisco & Hein 2018](https://doi.org/10.4171/jst/216), *A nodal domain theorem and a higher-order Cheeger inequality for the graph p-Laplacian*; [Deidda, Putti & Tudisco 2023](https://doi.org/10.1016/j.acha.2022.12.003), *Nodal domain count for the generalized graph p-Laplacian*; [Lee, Gharan & Trevisan 2014](https://doi.org/10.1145/2665063), *Multiway Spectral Partitioning and Higher-Order Cheeger Inequalities*


### Strong and Weak Nodal Domains and Nodal Energy Inequalities

`PaperLib.Combinatorics.SubmodularHypergraph.NodalSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SubmodularHypergraph/NodalSpace.lean) · 52 public theorems · 18 definitions · 1,441 lines

This file defines strong and weak nodal domains and their induced nodal subspaces `Ξ(x)` and `ξ(x)` for vectors on a finite submodular hypergraph `G`, establishes `ξ(x) ≤ Ξ(x)` and exact dimension identities, proves the two-point power inequality with equality characterization, and proves the submodular nodal energy bound `Q_p(y) ≤ λ ‖y‖_{ℓ_p,μ}^p` across `Ξ(x)` and `ξ(x)` via an internal `eComp` clique subgradient decomposition.

**Main declarations**

- `SubmodularHypergraph.restrictVec`, `SubmodularHypergraph.posSupport`, `SubmodularHypergraph.negSupport`, `SubmodularHypergraph.zeroSupport`, `SubmodularHypergraph.nonnegSupport`, `SubmodularHypergraph.nonposSupport`.
- `SubmodularHypergraph.IsSubgraphConnected`, `SubmodularHypergraph.IsMaxConnComponent`, `SubmodularHypergraph.posStrongNodalDomains`, `SubmodularHypergraph.negStrongNodalDomains`, `SubmodularHypergraph.strongNodalDomains`, `SubmodularHypergraph.posWeakNodalDomains`, `SubmodularHypergraph.negWeakNodalDomains`, `SubmodularHypergraph.weakNodalDomains`, `SubmodularHypergraph.strongNodalSpace`, `SubmodularHypergraph.weakNodalSpace`.
- `SubmodularHypergraph.finrank_strongNodalSpace`, `SubmodularHypergraph.finrank_weakNodalSpace`, `SubmodularHypergraph.weakNodalSpace_le_strongNodalSpace`, `SubmodularHypergraph.pDirichlet_le_of_mem_strongNodalSpace`, `SubmodularHypergraph.pDirichlet_le_of_mem_weakNodalSpace`, `SubmodularHypergraph.pDirichlet_one_eq_of_sameSign_strongNodal`.

**Literature-linked results**

- *theorem, close match* — Proves subgraph-connected component decompositions and quadratic/p-Dirichlet nodal energy restriction inequalities. (52 declarations; Tudisco & Hein 2018; Deidda, Putti & Tudisco 2023; Lee, Gharan & Trevisan 2014)

**Sources**: [Bretto 2013](https://doi.org/10.1007/978-3-319-00080-0), *Hypergraph Theory*; [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Tudisco & Hein 2018](https://doi.org/10.4171/jst/216), *A nodal domain theorem and a higher-order Cheeger inequality for the graph p-Laplacian*; [Deidda, Putti & Tudisco 2023](https://doi.org/10.1016/j.acha.2022.12.003), *Nodal domain count for the generalized graph p-Laplacian*; [Lee, Gharan & Trevisan 2014](https://doi.org/10.1145/2665063), *Multiway Spectral Partitioning and Higher-Order Cheeger Inequalities*


### Courant Nodal Domain Theorem for Weak Nodal Domains and Second Eigenvectors

`PaperLib.Combinatorics.SubmodularHypergraph.NodalTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SubmodularHypergraph/NodalTheorem.lean) · 3 public theorems · 2 definitions · 1,055 lines

This file completes the Courant nodal domain theorem for submodular hypergraph `p`-Laplacians by proving `#(weakNodalDomains x) ≤ k` for every `λ_k^{(p)}`-eigenpair when `1 < p` on a connected submodular hypergraph (without multiplicity or gap hypotheses), together with exact two-nodal-domain corollaries for `λ_2^{(p)}`-eigenvectors.

**Main declarations**

- `SubmodularHypergraph.card_weakNodalDomains_le_of_isEigenpair`: on a connected submodular hypergraph with `1 < p` and `1 ≤ k`, every `λ_k^{(p)}`-eigenvector induces at most `k` weak nodal domains.
- `SubmodularHypergraph.card_weakNodalDomains_eq_two_of_second_eigenpair`: on a connected nontrivial submodular hypergraph with `1 < p`, every `λ_2^{(p)}`-eigenvector induces exact `2` weak nodal domains.
- `SubmodularHypergraph.card_strongNodalDomains_eq_two_of_second_eigenpair`: on a connected nontrivial submodular hypergraph with `1 < p`, if `λ_2^{(p)}` is simple (`3 ≤ |V| → λ_2 < λ_3`), then every `λ_2^{(p)}`-eigenvector induces exact `2` strong nodal domains.

**Literature-linked results**

- *theorem, close match* — Proves the Courant nodal domain theorem for weak nodal domains and second eigenvectors of submodular hypergraph p-Laplacians. (3 declarations; Tudisco & Hein 2018; Deidda, Putti & Tudisco 2023; Lee, Gharan & Trevisan 2014)

**Sources**: [Bretto 2013](https://doi.org/10.1007/978-3-319-00080-0), *Hypergraph Theory*; [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Tudisco & Hein 2018](https://doi.org/10.4171/jst/216), *A nodal domain theorem and a higher-order Cheeger inequality for the graph p-Laplacian*; [Deidda, Putti & Tudisco 2023](https://doi.org/10.1016/j.acha.2022.12.003), *Nodal domain count for the generalized graph p-Laplacian*; [Lee, Gharan & Trevisan 2014](https://doi.org/10.1145/2665063), *Multiway Spectral Partitioning and Higher-Order Cheeger Inequalities*


### Set-Valued `p`-Laplacians and `p`-Dirichlet Energies on Submodular Hypergraphs

`PaperLib.Combinatorics.SubmodularHypergraph.PLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SubmodularHypergraph/PLaplacian.lean) · 50 public theorems · 11 definitions · 1,236 lines

Flags: 2 formalization caveats

This file develops the nonlinear set-valued `p`-Laplacian operator `△_p` (`p ≥ 1`), the weighted `ℓ_{p,μ}` norm and unit sphere `𝒮_{p,μ}`, the `p`-Dirichlet energy `Q_p`, the Rayleigh quotient `R_p`, and the exact Clarke generalized gradient identity `∂^C Q_p(x) = p • △_p(x)` on finite submodular hypergraphs.

**Main declarations**

- `SubmodularHypergraph.lpMuNormPow`, `SubmodularHypergraph.lpMuNorm`, `SubmodularHypergraph.lpMuSphere`, `SubmodularHypergraph.lpMuSphereEuc`: weighted `ℓ_{p,μ}` norm and unit sphere.
- `SubmodularHypergraph.powerSignSet`, `SubmodularHypergraph.muPowerSignSet`: set-valued power-sign map `(φ_p(x))_v = |x_v|^{p - 1} sgn(x_v)` and vertex-weighted image `U φ_p(x)`.
- `SubmodularHypergraph.pDirichlet`, `SubmodularHypergraph.pLaplacian`, `SubmodularHypergraph.pRayleigh`: `p`-Dirichlet energy `Q_p(x) = ∑_{e ∈ E} ϑ_e f_e(x)^p`, set-valued `p`-Laplacian `△_p(x)`, and Rayleigh quotient `R_p(x) = Q_p(x) / ‖x‖_{ℓ_p,μ}^p`.
- `SubmodularHypergraph.convexOn_pDirichlet`, `SubmodularHypergraph.continuous_pDirichlet`, `SubmodularHypergraph.clarkeGradSubdiff_pDirichlet_eq`: convexity, continuity, and exact Clarke generalized gradient `∂^C Q_p(x) = p • △_p(x)` for all `1 ≤ p`.

**Literature-linked results**

- *theorem, close match* — Proves convexity, homogeneity, subdifferential inclusion, and energy identities for nonlinear set-valued hypergraph p-Laplacians. (50 declarations; Tudisco & Hein 2018; Yoshida 2019; Lovász 1983; Saito & Herbster 2022)

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Tudisco & Hein 2018](https://doi.org/10.4171/jst/216), *A nodal domain theorem and a higher-order Cheeger inequality for the graph p-Laplacian*; [Yoshida 2019](https://doi.org/10.1137/1.9781611975482.160), *Cheeger Inequalities for Submodular Transformations*; [Lovász 1983](https://doi.org/10.1007/978-3-642-68874-4_10), *Submodular functions and convexity*; [Saito & Herbster 2022](https://doi.org/10.1007/s10994-022-06264-y), *Generalizing p-Laplacian: spectral hypergraph theory and a partitioning algorithm*


### Variational Eigenpair Characterizations for Submodular Hypergraph `p`-Laplacians

`PaperLib.Combinatorics.SubmodularHypergraph.VariationalEigenpairs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SubmodularHypergraph/VariationalEigenpairs.lean) · 12 public theorems · 4 definitions · 1,212 lines

This file establishes the nonlinear eigenpair theory of the set-valued `p`-Laplacian `△_p` on finite submodular hypergraphs, characterizing zero-eigenvalue eigenvectors on connected hypergraphs and proving the variational equivalences between `△_p`-eigenpairs, critical points of the sphere restriction `Q_p|_{𝒮_{p,μ}}` via metric projection onto the geometric Bouligand tangent cone `T_x(𝒮_{p,μ})`, and Clarke critical points of the Rayleigh quotient `R_p`.

**Main declarations**

- `SubmodularHypergraph.IsEigenpair`: nonlinear eigenpair relation `△_p(x) ∩ (λ • U φ_p(x)) ≠ ∅` for `x ≠ 0`.
- `SubmodularHypergraph.sphereTangentCone`, `SubmodularHypergraph.IsSphereCriticalPoint`, `SubmodularHypergraph.IsRayleighCriticalPoint`: geometric Bouligand tangent cone `T_x(𝒮_{p,μ})`, sphere critical points of `Q_p|_{𝒮_{p,μ}}`, and Clarke critical points `0 ∈ ∂^C R_p(x)`.
- `SubmodularHypergraph.eq_const_of_isEigenpair_zero`, `SubmodularHypergraph.isEigenpair_iff_isSphereCriticalPoint`, `SubmodularHypergraph.isEigenpair_iff_isRayleighCriticalPoint_of_one_lt`, `SubmodularHypergraph.isEigenpair_of_isRayleighCriticalPoint_one`.

**Literature-linked results**

- *theorem, close match* — Proves equivalence between set-valued eigenpairs and critical points of the p-Dirichlet energy and p-Rayleigh quotient. (12 declarations; Tudisco & Hein 2018; Deidda, Putti & Tudisco 2023; Lovász 1983)

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Tudisco & Hein 2018](https://doi.org/10.4171/jst/216), *A nodal domain theorem and a higher-order Cheeger inequality for the graph p-Laplacian*; [Deidda, Putti & Tudisco 2023](https://doi.org/10.1016/j.acha.2022.12.003), *Nodal domain count for the generalized graph p-Laplacian*; [Lovász 1983](https://doi.org/10.1007/978-3-642-68874-4_10), *Submodular functions and convexity*


