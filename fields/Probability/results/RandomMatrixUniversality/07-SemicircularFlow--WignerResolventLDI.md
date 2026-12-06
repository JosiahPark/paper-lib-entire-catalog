# Random Matrix Universality — SemicircularFlow – WignerResolventLDI

Area `PaperLib.Probability.RandomMatrixUniversality` of DeepMind's PaperLib: 532 modules, 9,186 public theorems, 2,091 definitions. This file is part 7 of 7 (33 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SemicircularFlow` | 39 | Semicircular Flow, Poisson Regularization, and Complex Burgers' Equation |
| `SilversteinResolvent` | 46 | Silverstein Companion Stieltjes Transform and Anisotropic Sample Covariances |
| `SmoothGapObservable` | 22 | Smooth Resolvent Gap Observables and Rank-2 Perturbation Derivatives |
| `SpectralEdge` | 13 | Sharp Spectral Edge Bound for Generalized Wigner Matrices |
| `SpectralEdgeBound` | 10 | Coarse and Sharp Spectral Edge Bounds for Generalized Wigner Matrices |
| `SpectralLattice` | 27 | Spectral Lattice and Deterministic Schur Helpers |
| `SpectralMomentMap` | 7 | Spectral Moment Map, Confluent Vandermonde Jacobian, and Cholesky Bijection |
| `SpikedEdgeUniversality` | 13 | Johnstone--BBP Spiked Sample Covariance Edge Universality and Optimal Rank-One Shrinkage |
| `StochasticDomination` | 44 | Stochastic Domination Calculus, Uniform Moments, and Rigidity-to-Kolmogorov Transfer |
| `StrongLawBootstrap` | 16 | Strong Local Semicircle Law Bootstrap Infrastructure |
| `StrongLocalCore` | 7 | Strong Local Semicircle Law Core Engine |
| `StrongLocalLaw` | 7 | Strong Entrywise, Averaged, and Exterior Local Semicircle Laws |
| `StrongLocalTransfer` | 2 | Strong Local Semicircle Law Stage-0 and Grid-to-Box Transfer |
| `SubblockCmp` | 3 | Subblock Comparison for Localized Fixed-Energy Conditional GOE Measures |
| `SubgaussianMatrix` | 12 | Complex Sub-Gaussian Matrix Concentration and Packing Bounds |
| `SubgaussianTruncation` | 2 | Sub-Gaussian and GOE Resolvent Product Truncation |
| `TraceNormBound` | 9 | Spectral-Norm Bounds via Discovery-Tree Trace Moments |
| `TridiagonalGoe` | 11 | Dumitriu--Edelman Tridiagonalization of the GOE |
| `TridiagonalMomentMap` | 39 | Tridiagonal Moment Map and Coordinate Packings for the Dumitriu--Edelman Jacobian |
| `TruncWignerInterp` | 4 | Bridge from Normalized Truncated Wigner Ensembles to `IsInterpolatedWigner` |
| `UnitaryInvariance` | 34 | Unitary Invariance and Trace-Shift Anti-Concentration for GUE |
| `UnitarySkewCayley` | 45 | Skew-Hermitian Coordinates and Complex Unitary Cayley Transform |
| `UnitarySpectralLaw` | 20 | Spectral Density, Polar Haar Factorization, and Rational Independence |
| `UnitaryWeylCayley` | 21 | Unitary Weyl Cayley Chart, Fréchet Derivative, and Contraction Decomposition |
| `UnitaryWeylIntegration` | 37 | Weyl Integration Formula on $\mathfrak{u}(d)$ |
| `WallRepulsion` | 1 | Wall-Repulsion Theorem for Conditional Block Gibbs Measures |
| `WeakLocalLaw` | 2 | Weak Local Semicircle Law on the Spectral Lattice |
| `WignerEdgeConsequences` | 46 | Wigner Spectral-Norm Tightness and Joint Airy Edge Universality |
| `WignerEnsemble` | 83 | Generalized Wigner Ensembles, Subexponential Tails, and Low-Dimensional Spectra |
| `WignerEntryTruncation` | 57 | Entry Truncation, Variance Normalization, and Sub-Gaussian Wigner--GUE Interpolation |
| `WignerProductLaw` | 23 | Product-Space Representation and Linear Large Deviation Inequalities for Real Wigner Ensembles |
| `WignerProductSpace` | 46 | Wigner Upper-Triangular Product Space and Row/Column Operators |
| `WignerResolventLDI` | 34 | Measurability, Independence, and High-Moment LDI Bounds for Wigner Resolvents |

### Semicircular Flow, Poisson Regularization, and Complex Burgers' Equation

`PaperLib.Probability.RandomMatrixUniversality.SemicircularFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/SemicircularFlow.lean) · 39 public theorems · 6 definitions · 1,433 lines

Flags: 1 formalization caveat

Analytic foundations for the semicircular (free Ornstein--Uhlenbeck) flow on spectral measures on `ℝ` via the Pastur equation for `MeasureTheory.resolventTransform`: Poisson convolution and regularization (`poissonConv`, `cauchyPDFReal_conv_add`, `resolventTransform_poissonRegularized`), the Pastur equation, a priori bounds, and witnesses (`semicircularFlowScale`, `rescaledResolventTransform`, `IsSemicircularFlowTransform`, `norm_le_inv_sqrt_scale`, `semicircleReal_isSemicircularFlowTransform`, `not_const_dirac_isSemicircularFlowTransform`), complex Burgers' equation (`hasDerivAt_semicircularFlow_burgers`), short-time stability (`semicircularFlowDomain`, `semicircularFlow_shortTime_bounds`), and Hölder smoothing bounds (`semicircularFlow_hoelder_norm_le`, `semicircularFlow_hoelder_sub_le`, `semicircularFlow_hoelder_iteratedDeriv_le`, `semicircularFlow_hoelder_deriv_le`).

**Main declarations**

- `poissonConv`, `cauchyPDFReal_conv_add`, `resolventTransform_poissonRegularized`: Poisson convolution and regularization of `MeasureTheory.resolventTransform`.
- `semicircularFlowScale`, `rescaledResolventTransform`, `IsSemicircularFlowTransform`, `IsSemicircularFlowTransform.norm_le_inv_sqrt_scale`: Pastur functional equation and a priori upper-half-plane bounds, with witnesses `semicircleReal_isSemicircularFlowTransform` and `not_const_dirac_isSemicircularFlowTransform`.
- `hasDerivAt_semicircularFlow_burgers`: complex Burgers' equation along the semicircular flow.
- `semicircularFlowDomain`, `semicircularFlow_shortTime_bounds`: short-time stability on spectral strip domains.
- `semicircularFlow_hoelder_norm_le`, `semicircularFlow_hoelder_sub_le`, `semicircularFlow_hoelder_iteratedDeriv_le`, `semicircularFlow_hoelder_deriv_le`: Hölder smoothing and Cauchy derivative bounds.

**Literature-linked results**

- *theorem, close match* — Proves Cauchy-Poisson semigroup and Stieltjes regularization identities, analyticity and spatial differentiability of semicircular flow transforms, the complex Burgers PDE along characteristics, and short-time Hölder derivative bounds. (39 declarations; Pastur 1972; Biane & Speicher 1998; Landon & Yau 2017)

**Sources**: [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Pastur 1972](https://doi.org/10.1007/bf01035768), *On the spectrum of random matrices*; [Biane & Speicher 1998](https://doi.org/10.1007/s004400050194), *Stochastic calculus with respect to free Brownian motion and analysis on Wigner space*; [Landon & Yau 2017](https://doi.org/10.1007/s00220-017-2955-1), *Convergence of Local Statistics of Dyson Brownian Motion*


### Silverstein Companion Stieltjes Transform and Anisotropic Sample Covariances

`PaperLib.Probability.RandomMatrixUniversality.SilversteinResolvent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/SilversteinResolvent.lean) · 46 public theorems · 15 definitions · 1,073 lines

Flags: 2 formalization caveats

Foundations (under standard Lean axioms) for anisotropic sample covariance matrices `Q_n = Σ^{1/2} X Xᴴ Σ^{1/2}`, data and population-covariance ensembles with Rademacher and two-scale witnesses, unconditional existence and uniqueness of the Silverstein companion Stieltjes transform on `ℂ₊` and `(-∞, 0)`, effective ridge regularization scale `κ_n(λ)`, deterministic resolvent surrogates, and exact reduction to `TauCeti.Probability.marchenkoPastur` at `Σ = I`.

**Main declarations**

- `Matrix.anisotropicSampleCov`, `Matrix.anisotropicSampleCov_def`, `Matrix.posSemidef_anisotropicSampleCov`, `Matrix.isHermitian_anisotropicSampleCov`, `Matrix.anisotropicSampleCov_one`, `Matrix.anisotropicSampleCov_zero`, `Matrix.PosSemidef.neg_ofReal_notMem_spectrum`, `Matrix.PosSemidef.isUnit_add_smul_one`, `Matrix.PosSemidef.inv_add_smul_one_eq_conj_diagonal`, `Matrix.PosSemidef.isHermitian_inv_add_smul_one`.
- `ProbabilityTheory.IsSampleCovarianceDataEnsemble`, `ProbabilityTheory.IsRealDataEnsemble`, `ProbabilityTheory.IsComplexDataEnsemble`, `ProbabilityTheory.IsAnisotropicCovEnsemble`, `ProbabilityTheory.not_isComplexDataEnsemble_of_isRealDataEnsemble`, `ProbabilityTheory.anisotropicTwoScalePopCov`, `ProbabilityTheory.posDef_anisotropicTwoScalePopCov`, `ProbabilityTheory.anisotropicTwoScalePopCov_ne_smul_one`, `ProbabilityTheory.eigenvalues₀_anisotropicTwoScalePopCov_mem_Icc`, `ProbabilityTheory.rademacherDataMeasure`, `ProbabilityTheory.rademacherDataMatrix`, `ProbabilityTheory.isRealDataEnsemble_rademacher`, `ProbabilityTheory.isSampleCovarianceDataEnsemble_rademacher`, `ProbabilityTheory.isAnisotropicCovEnsemble_rademacher_one`, `ProbabilityTheory.isAnisotropicCovEnsemble_rademacher_twoScale`.
- `ProbabilityTheory.IsSilversteinCompanionUHP`, `ProbabilityTheory.existsUnique_silversteinCompanion_uhp`, `ProbabilityTheory.existsUnique_silversteinCompanion_negReal`, `ProbabilityTheory.silversteinCompanionTransform`, `ProbabilityTheory.isSilversteinCompanionUHP_silversteinCompanionTransform`, `ProbabilityTheory.eq_silversteinCompanionTransform_of_uhp`, `ProbabilityTheory.anisotropicResolventSurrogate`, `ProbabilityTheory.silversteinRidgeScale`, `ProbabilityTheory.silversteinMasterResolvent`, `ProbabilityTheory.anisotropicRidgeSurrogate`, `ProbabilityTheory.silversteinRidgeScale_pos`, `ProbabilityTheory.trace_mul_silversteinMasterResolvent`, `ProbabilityTheory.silversteinRidgeScale_fixedPoint`, `ProbabilityTheory.anisotropicRidgeSurrogate_eq`, `ProbabilityTheory.silversteinCompanionTransform_one_eq_marchenkoPastur`.

**Literature-linked results**

- *theorem, exact match* — Proves positive-semidefinite spectrum and resolvent properties, existence and uniqueness of the Silverstein companion transform on the upper half-plane and negative real half-line, ridge fixed-point identities, and isotropic reduction to the Marchenko-Pastur transform. (46 declarations; Marčenko & Pastur 1967; Silverstein & Bai 1995; Silverstein 1995; Knowles & Yin 2016)

**Sources**: [Bai & Silverstein 2009](https://doi.org/10.1007/978-1-4419-0661-8), *Spectral Analysis of Large Dimensional Random Matrices*; [Pastur & Shcherbina 2011](https://doi.org/10.1090/surv/171), *Eigenvalue Distribution of Large Random Matrices*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Marčenko & Pastur 1967](https://doi.org/10.1070/sm1967v001n04abeh001994), *Distribution of eigenvalues for some sets of random matrices*; [Silverstein & Bai 1995](https://doi.org/10.1006/jmva.1995.1051), *On the Empirical Distribution of Eigenvalues of a Class of Large Dimensional Random Matrices*; [Silverstein 1995](https://doi.org/10.1006/jmva.1995.1083), *Strong Convergence of the Empirical Distribution of Eigenvalues of Large Dimensional Random Matrices*; [Knowles & Yin 2016](https://doi.org/10.1007/s00440-016-0730-4), *Anisotropic local laws for random matrices*


### Smooth Resolvent Gap Observables and Rank-2 Perturbation Derivatives

`PaperLib.Probability.RandomMatrixUniversality.SmoothGapObservable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/SmoothGapObservable.lean) · 22 public theorems · 9 definitions · 1,496 lines

Flags: 1 formalization caveat

Approximates the microscopic bulk gap tuple `bulkGapTuple` of an `N × N` Hermitian matrix by a `C^∞` resolvent functional `smoothGapTuple` built from the integrated Stieltjes transform `smoothEigCount` and a compactly supported `ContDiffBump` cutoff, and establishes:

1. **Exact gap integral identity**: `λ_j - λ_i = ∫_a^b 1_{i+1 ≤ N(x) ≤ j} dx` (valid even with degenerate eigenvalues).
2. **Smooth counting approximation & resolvent entry bounds**: via an elementary `[d, 2d]` comparison, `|smoothEigCount A η x - eigCount A hA x| < 1/4` away from `[λ_k - ℓ, λ_k + ℓ]`, and `‖(A - (x + i η) • 1)⁻¹ u v‖ ≤ 4 (η₀ / η) + 10 log (10 / η₀)`.
3. **Exact FTC `k`-th derivatives and rank-2 Woodbury transfer**: for `V = hermitianDir p`, `iteratedDeriv k (s ↦ smoothEigCount (A + s • V) η x)` collapses via FTC to a difference of `((R * V)^k).trace` terms bounded by `(2 M)^k`, yielding explicit `k`-th derivative bounds on `s ↦ O (smoothGapTuple (A + s • V) ...)` for any `O ∈ C_c^∞(ℝ^m)`.

**Public declarations** (extracted from source; the module docstring lists none)

`eigAsc`, `eigAsc_def`, `monotone_eigAsc`, `bulkGapTuple`, `eigCount`, `eigCount_eq_card_eigenvalues`, `setOf_eigCount_between_eq_Ico`, `eigAsc_sub_eq_integral_indicator`, `smoothEigCount`, `smoothEigCount_eq_sum_arctan`, `inv_le_five_mul_integral_inv_sq_add`, `abs_smoothEigCount_sub_eigCount_le`, `norm_resolvent_apply_le_of_diag_im_le`, `norm_resolvent_neg_four_le_one`, `gapCountBump`, `gapCountCutoff`, `contDiff_gapCountCutoff`, `gapCountCutoff_mem_Icc`, `gapCountCutoff_eq_indicator_of_abs_sub_lt`, `exists_bound_iteratedFDeriv_gapCountCutoff`, `smoothGapTuple`, `norm_bulkGapTuple_sub_smoothGapTuple_le`, `norm_resolvent_mul_hermitianDir_pow_trace_le`, `norm_perturbedResolvent_apply_le_of_woodbury`, `contDiff_smoothEigCount_perturbed_joint`, `deriv_smoothEigCount_perturbed`, `iteratedDeriv_smoothEigCount_perturbed`, `contDiff_smoothGapTuple_perturbed`, `exists_bound_iteratedDeriv_comp_smoothGapTuple`

**Literature-linked results**

- *theorem, close match* — Proves exact indicator-integral gap representations, arctan Stieltjes counting approximations, quantitative bulkGapTuple-to-smoothGapTuple error bounds, and arbitrary-order Woodbury perturbation derivative bounds. (22 declarations; Erdős, Yau & Yin 2011; Erdős & Yau 2015; Tao & Vu 2011)

**Sources**: [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Erdős, Yau & Yin 2011](https://doi.org/10.1007/s00440-011-0390-3), *Bulk universality for generalized Wigner matrices*; [Erdős & Yau 2015](https://doi.org/10.4171/jems/548), *Gap universality of generalized Wigner and beta-ensembles*; [Tao & Vu 2011](https://doi.org/10.1007/s11511-011-0061-3), *Random matrices: Universality of local eigenvalue statistics*


### Sharp Spectral Edge Bound for Generalized Wigner Matrices

`PaperLib.Probability.RandomMatrixUniversality.SpectralEdge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/SpectralEdge.lean) · 13 public theorems · 1 definitions · 1,481 lines

Pure-proof under standard Lean axioms that all eigenvalues of an asymptotically generalized Wigner matrix with uniform finite moments lie inside `[-2 - N^(-2/3 + ε), 2 + N^(-2/3 + ε)]` with overwhelming probability:

1. Coarse upper bound `‖H_N‖ ≤ 10` via a far-exterior `E`-continuity chain (`E ∈ [10, 2 N²]` with `η = E N^(-7/12)`), direct self-consistent contraction, two-step LDI upgrade, and `measureReal_fluctuation_average_gt_le`.
2. Sharp edge exclusion on `[2 + N^(-2/3 + ε), 10]` via the exterior local semicircle law (`isAsymptoticallyDominated_exterior_local_law`) and `card_eigenvalues_Icc_le_two_mul_im_resolvent`.
3. Two-sided sharp edge bound `|λ_k(H_N)| ≤ 2 + N^(-2/3 + ε)` by negation symmetry `-H_N`.

**Public declarations** (extracted from source; the module docstring lists none)

`norm_resolventTransform_le_two_div_re`, `inv_two_mul_le_norm_resolventTransform`, `norm_resolventTransform_add_inv_le`, `im_resolventTransform_le_five_mul_div_sq`, `abs_eigenvalues₀_le_of_entry_bound`, `far_base_resolvent_bounds`, `farSpectralPt`, `farSpectralPt_def`, `far_diag_contraction`, `far_offDiag_bound`, `far_im_trace_div_le`, `far_two_step_upgrade`, `card_eigenvalues_abs_sub_le_two_mul_im_trace`, `far_no_eigenvalue_Icc`

**Literature-linked results**

- *theorem, close match* — Proves far-exterior semicircle Stieltjes decay bounds, deterministic diagonal contraction and two-step off-diagonal upgrades, and eigenvalue exclusion on intervals with small normalized imaginary trace. (13 declarations; Erdős, Yau & Yin 2012; Erdős, Knowles, Yau & Yin 2013; Bai & Yin 1988)

**Sources**: [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Bai & Silverstein 2009](https://doi.org/10.1007/978-1-4419-0661-8), *Spectral Analysis of Large Dimensional Random Matrices*; [Erdős, Yau & Yin 2012](https://doi.org/10.1016/j.aim.2011.12.010), *Rigidity of eigenvalues of generalized Wigner matrices*; [Erdős, Knowles, Yau & Yin 2013](https://doi.org/10.1214/ejp.v18-2473), *The local semicircle law for a general class of random matrices*; [Bai & Yin 1988](https://doi.org/10.1214/aop/1176991594), *Necessary and Sufficient Conditions for Almost Sure Convergence of the Largest Eigenvalue of a Wigner Matrix*


### Coarse and Sharp Spectral Edge Bounds for Generalized Wigner Matrices

`PaperLib.Probability.RandomMatrixUniversality.SpectralEdgeBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/SpectralEdgeBound.lean) · 10 public theorems · 1 definitions · 1,334 lines

Completes the spectral edge theorem using the far-exterior deterministic machinery in `SpectralEdge.lean` and the exterior local semicircle law in `StrongLocalLaw.lean`:

1. `exists_N0_coarse_upper_edge`: `λ_k(H_N) ≤ 10` with overwhelming probability via the far-exterior `E`-continuity chain on `[10, 2 N²]` and fluctuation averaging.
2. `exists_N0_sharp_upper_edge`: `λ_k(H_N) ≤ 2 + N^(-2/3 + ε)` with overwhelming probability via `isAsymptoticallyDominated_exterior_local_law` on a grid covering `[2 + N^(-2/3 + ε), 10]`.
3. `exists_N0_spectral_edge_bound`: `|λ_k(H_N)| ≤ 2 + N^(-2/3 + ε)` with overwhelming probability by applying `exists_N0_sharp_upper_edge` to `H` and `-H`.

**Public declarations** (extracted from source; the module docstring lists none)

`farGridE`, `farGridE_def`, `farGridE_zero`, `farGridE_last`, `farGridE_mem_Icc`, `farGridE_step`, `far_grid_lipschitz_step`, `far_chain_induct`, `exists_N0_coarse_upper_edge`, `exists_N0_sharp_upper_edge`, `exists_N0_spectral_edge_bound`

**Literature-linked results**

- *theorem, exact match* — Proves far-exterior grid Lipschitz continuity chains, overwhelming-probability coarse operator-norm bounds ‖H_N‖ ≤ 10, and the sharp ±(2 + N^{-2/3+ε}) spectral-edge theorem. (10 declarations; Erdős, Yau & Yin 2012; Erdős, Knowles, Yau & Yin 2012; Bai & Yin 1988)

**Sources**: [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Erdős, Yau & Yin 2012](https://doi.org/10.1016/j.aim.2011.12.010), *Rigidity of eigenvalues of generalized Wigner matrices*; [Erdős, Knowles, Yau & Yin 2012](https://doi.org/10.1007/s00220-012-1527-7), *Spectral Statistics of Erdős-Rényi Graphs II: Eigenvalue Spacing and the Extreme Eigenvalues*; [Bai & Yin 1988](https://doi.org/10.1214/aop/1176991594), *Necessary and Sufficient Conditions for Almost Sure Convergence of the Largest Eigenvalue of a Wigner Matrix*


### Spectral Lattice and Deterministic Schur Helpers

`PaperLib.Probability.RandomMatrixUniversality.SpectralLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/SpectralLattice.lean) · 27 public theorems · 7 definitions · 601 lines

Product-space Wigner hypotheses (`WignerProdHyp`), spectral-parameter resolvent Lipschitz bounds, the finite spectral lattice `gridPt` covering `[-E₀, E₀] × [N^(-1+ε), max η₀ 4]` at resolution `N^(-5)`, and deterministic Schur perturbation inequalities shared by the weak and strong local semicircle laws.

**Public declarations** (extracted from source; the module docstring lists none)

`momentBound`, `momentBound_def`, `momentBound_nonneg`, `WignerProdHyp`, `norm_inv_sub_smul_one_apply_sub_le`, `norm_avg_inv_sub_smul_one_sub_le`, `gridKE`, `gridKE_def`, `gridKEta`, `gridKEta_def`, `gridE`, `gridE_def`, `gridEta`, `gridEta_def`, `gridPt`, `gridPt_def`, `gridPt_re`, `gridPt_im`, `gridEta_zero`, `abs_gridE_le`, `gridEta_bounds`, `gridEta_pos`, `gridEta_antitone`, `gridEta_step_le`, `gridPt_step_div_im_le`, `gridEta_scale_facts`, `card_grid_le`, `exists_gridPt_dist_le`, `measureReal_iUnion_le_sum`, `exists_nat_rpow_ge`, `diag_bounds_of_le_delta0`, `sum_im_minor_single_le`, `norm_schur_rem_weak_le`, `norm_semicircleResidual_le_of_schur`

**Literature-linked results**

- *theorem, close match* — Proves resolvent spectral-parameter Lipschitz bounds, grid cardinality and mesh-approximation bounds, union-bound helpers, and weak-regime Schur residual inequalities. (27 declarations; Erdős, Knowles, Yau & Yin 2013; Erdős, Yau & Yin 2012)

**Sources**: [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Erdős, Knowles, Yau & Yin 2013](https://doi.org/10.1214/ejp.v18-2473), *The local semicircle law for a general class of random matrices*; [Erdős, Yau & Yin 2012](https://doi.org/10.1016/j.aim.2011.12.010), *Rigidity of eigenvalues of generalized Wigner matrices*


### Spectral Moment Map, Confluent Vandermonde Jacobian, and Cholesky Bijection

`PaperLib.Probability.RandomMatrixUniversality.SpectralMomentMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/SpectralMomentMap.lean) · 7 public theorems · 3 definitions · 1,219 lines

This module proves the spectral side of the Dumitriu--Edelman change of variables:

- `ProbabilityTheory.specMomentMap`: the spectral moment map `(λ, w') ↦ (∑ w_i λ_i^{k+1})`, its global differentiability, injectivity on `ProbabilityTheory.specDomain`, and confluent Vandermonde Jacobian determinant `(∏ i, w i) * (tmVdmProd λ) ^ 4`.
- `ProbabilityTheory.triEigenvalues`, `ProbabilityTheory.exists_specDomain_of_triDomain`, `ProbabilityTheory.exists_triDomain_of_specDomain`, and `ProbabilityTheory.image_triMomentMap_eq_image_specMomentMap`: exact bijective identification of the images of `triMomentMap` and `specMomentMap`, together with the Krylov--Hankel determinant identity and Frobenius trace-squared identity.

**Public declarations** (extracted from source; the module docstring lists none)

`specMomentMap`, `differentiable_specMomentMap`, `injOn_specMomentMap`, `abs_det_fderiv_specMomentMap`, `triEigenvalues`, `triEigenvalues_apply`, `exists_specDomain_of_triDomain`, `exists_triDomain_of_specDomain`, `image_triMomentMap_eq_image_specMomentMap`

**Literature-linked results**

- *theorem, exact match* — Proves global differentiability, injectivity, exact confluent Vandermonde Jacobian determinant formulas for specMomentMap, and image equivalence with the tridiagonal moment map via Cholesky factorization. (7 declarations; Dumitriu & Edelman 2002; Trotter 1984)

**Sources**: [Forrester 2010](https://doi.org/10.1515/9781400835416), *Log-Gases and Random Matrices*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Dumitriu & Edelman 2002](https://doi.org/10.1063/1.1507823), *Matrix models for beta ensembles*; [Trotter 1984](https://doi.org/10.1016/0001-8708(84)90037-9), *Eigenvalue distributions of large Hermitian matrices; Wigner's semi-circle law and a theorem of Kac, Murdock, and Szegö*


### Johnstone--BBP Spiked Sample Covariance Edge Universality and Optimal Rank-One Shrinkage

`PaperLib.Probability.RandomMatrixUniversality.SpikedEdgeUniversality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/SpikedEdgeUniversality.lean) · 13 public theorems · 0 definitions · 482 lines

This module formalizes the Johnstone--Baik--Ben Arous--Péché (BBP) soft-edge universality and spiked phase-transition theory for high-dimensional sample covariance matrices on top of the canonical `SpikedSampleCovariance` and `RandomMatrixUniversality` infrastructure:

1. Under standard Lean axioms, spiked sample covariance matrices (`spikedSampleCov`), sorted top eigenvalues and canonical eigenvectors (`spikedTopEigenvalue`, `spikedTopEigenvector`), soft-edge Airy-scale rescaling (`bbpRescaledTopEigenvalue`), asymptotic unit eigenvector sequences (`IsAsymptoticUnitEigenvectorSeq`), and exact finite-sample Frobenius excess-loss identities (`gavishDonoho_excessLoss_eq_sq`, `sInf_frobenius_norm_sq_spikedCovariance_sub_Ici`), re-exported via `SpikedEnsemble`.
2. The canonical unified theorem `johnstone_bbp_spiked_edge_universality` covering Johnstone (2001), Baik--Ben Arous--Péché (2005), Baik--Silverstein (2006), Paul (2007), Bao--Pan--Zhou (2015), and Bloemendal--Knowles--Yau--Yin (2016) for real (`β = 1`, `TW₁`) and complex (`β = 2`, `TW₂`) spiked sample covariance ensembles.
3. Proved consequences: unspiked and subcritical Tracy--Widom edge limits, the unified rank-one BBP limit, and the flagship Gavish--Donoho--Nadakuditi optimal rank-one Frobenius shrinkage theorems across all positive spike regimes (including at the critical threshold `θ = √γ`).
4. Base-case (under standard Lean axioms) witnesses (`spikedSampleCov_one_by_one_base_case`, `gavishDonoho_excessLoss_eq_sq`, `isAsymptoticUnitEigenvectorSeq_eigenvectorBasis`) and sharpness counterexamples (`not_isAsymptoticUnitEigenvectorSeq_zero`, `subcritical_vs_supercritical_bbp_separation`).

**Main declarations**

- Under standard Lean axioms, spiked sample covariance and eigenvector API (re-exported from `SpikedEnsemble`): `spikedSampleCov`, `spikedSampleCov_def`, `posSemidef_spikedSampleCov`, `isHermitian_spikedSampleCov`, `spikedSampleCov_zero_rank`, `spikedSampleCov_rank_one_anisotropic`, `spikedSampleCov_rank_one_eq`, `spikedTopEigenvalue`, `spikedTopEigenvalue_def`, `spikedTopEigenvalue_of_lt`, `spikedTopEigenvalue_of_ge`, `spikedTopEigenvector`, `spikedTopEigenvector_def`, `norm_spikedTopEigenvector`, `toEuclideanLin_spikedTopEigenvector`, `bbpRescaledTopEigenvalue`, `bbpRescaledTopEigenvalue_def`, `bbpRescaledTopEigenvalue_of_pos`, `IsAsymptoticUnitEigenvectorSeq`, `isAsymptoticUnitEigenvectorSeq_iff`, `eventually_lt_pDim_of_tendsto_ratio`, `isAsymptoticUnitEigenvectorSeq_eigenvectorBasis`, `not_isAsymptoticUnitEigenvectorSeq_zero`, `norm_star_dotProduct_eq_norm_inner`, `gavishDonoho_excessLoss_eq_sq`, `sInf_frobenius_norm_sq_spikedCovariance_sub_Ici`.
- Main theorem: `johnstone_bbp_spiked_edge_universality`.
- Proved consequences: `johnstone_unspiked_tracy_widom_real`, `johnstone_unspiked_tracy_widom_complex`, `bbp_subcritical_tracy_widom_real`, `bbp_subcritical_tracy_widom_complex`, `bbp_rank_one_top_eigenvalue_and_alignment`, `ae_tendsto_gavishDonohoOracleShrinker`, `ae_tendsto_gavishDonohoDataShrinker`, `ae_tendsto_gavishDonohoShrinker_diff`, `ae_tendsto_gavishDonohoExcessLoss`, `ae_tendsto_gavishDonohoExcessLoss_sInf`.
- Base-case (under standard Lean axioms) witnesses & sharpness counterexamples: `spikedSampleCov_one_by_one_base_case`, `subcritical_vs_supercritical_bbp_separation`.

**Literature-linked results**

- *theorem, exact match* — Proves Johnstone unspiked and BBP subcritical Tracy-Widom edge universality, supercritical outlier location and eigenvector alignment limits, and almost-sure optimality of Gavish-Donoho rank-one Frobenius shrinkage. (13 declarations; Johnstone 2001; Baik, Ben Arous & Péché 2005; Baik & Silverstein 2005; Benaych-Georges & Nadakuditi 2011)

**Sources**: [Bai & Silverstein 2009](https://doi.org/10.1007/978-1-4419-0661-8), *Spectral Analysis of Large Dimensional Random Matrices*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Johnstone 2001](https://doi.org/10.1214/aos/1009210544), *On the distribution of the largest eigenvalue in principal components analysis*; [Baik, Ben Arous & Péché 2005](https://doi.org/10.1214/009117905000000233), *Phase transition of the largest eigenvalue for nonnull complex sample covariance matrices*; [Baik & Silverstein 2005](https://doi.org/10.1016/j.jmva.2005.08.003), *Eigenvalues of large sample covariance matrices of spiked population models*; [Benaych-Georges & Nadakuditi 2011](https://doi.org/10.1016/j.aim.2011.02.007), *The eigenvalues and eigenvectors of finite, low rank perturbations of large random matrices*; [Donoho, Gavish & Johnstone 2018](https://doi.org/10.1214/17-aos1601), *Optimal shrinkage of eigenvalues in the spiked covariance model*; [Gavish & Donoho 2017](https://doi.org/10.1109/tit.2017.2653801), *Optimal Shrinkage of Singular Values*


### Stochastic Domination Calculus, Uniform Moments, and Rigidity-to-Kolmogorov Transfer

`PaperLib.Probability.RandomMatrixUniversality.StochasticDomination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/StochasticDomination.lean) · 44 public theorems · 7 definitions · 1,024 lines

Foundations (under standard Lean axioms) for random matrix universality: Erdős--Knowles--Yau--Yin uniform stochastic domination (`IsAsymptoticallyDominated`) over `N`-indexed measure spaces with full algebraic calculus, convergence in probability, and Rademacher witnesses; uniform finite moments (`HasUniformMoments`) transferred from subexponential tails and the standard Wigner predicate (`IsStandardWignerMatrix`) with GOE/GUE witnesses; and the semicircle edge-density comparison and deterministic rigidity-to-Kolmogorov--Smirnov transfer.

**Main declarations**

- `IsAsymptoticallyDominated`, `isAsymptoticallyDominated_iff`, `isAsymptoticallyDominated_of_nonneg_iff`, `IsAsymptoticallyDominated.refl`, `isAsymptoticallyDominated_zero`, `IsAsymptoticallyDominated.mono`, `IsAsymptoticallyDominated.of_subset`, `IsAsymptoticallyDominated.comp_index`, `IsAsymptoticallyDominated.congr_ae`, `IsAsymptoticallyDominated.add`, `IsAsymptoticallyDominated.add_same`, `IsAsymptoticallyDominated.const_smul`, `IsAsymptoticallyDominated.mul`, `IsAsymptoticallyDominated.of_norm_le_pullback`, `IsAsymptoticallyDominated.tendsto_measureReal_gt_zero`, `isAsymptoticallyDominated_rademacher_id`, `not_isAsymptoticallyDominated_rademacher_one_inv`.
- `HasUniformMoments`, `hasUniformMoments_def`, `HasUniformMoments.neg`, `hasUniformMoments_of_hasSubexpTail`, `hasUniformMoments_gaussianEnsemble_one`, `hasUniformMoments_gaussianEnsemble_two`, `IsStandardWignerMatrix`, `isStandardWignerMatrix_def`, `IsStandardWignerMatrix.isHermitian`, `IsStandardWignerMatrix.neg`, `isStandardWignerMatrix_gaussianEnsemble_one`, `isStandardWignerMatrix_gaussianEnsemble_two`.
- `semicircleSymmetricRank`, `semicircleSymmetricRank_def`, `one_le_semicircleSymmetricRank`, `semicircleSymmetricRank_le`, `semicircleSymmetricRank_rev`, `semicircleKolmogorovDist`, `semicircleKolmogorovDist_def`, `semicircleKolmogorovDist_nonneg`, `abs_cdf_spectralMeasure_sub_le_semicircleKolmogorovDist`, `semicircleKolmogorovDist_le_iff`, `semicircleKolmogorovDist_neg`, `semicircleEdgeDensityConst`, `semicircleEdgeDensityConst_def`, `semicircleEdgeDensityConst_pos`, `semicircleKolmogorovRigidityConst`, `semicircleKolmogorovRigidityConst_def`, `four_le_semicircleKolmogorovRigidityConst`, `semicircleKolmogorovRigidityConst_pos`, `stdSemicircleDensity_le_mul_min_cdf_rpow`, `semicircleKolmogorovDist_le_of_eigenvalue_rigidity`.

**Literature-linked results**

- *theorem, exact match* — Proves the algebraic ring and pullback calculus of stochastic domination, subexponential-to-uniform-moment implications, GOE/GUE standard Wigner instances, and deterministic eigenvalue-rigidity bounds from Kolmogorov distance. (44 declarations; Erdős, Knowles, Yau & Yin 2013; Erdős, Yau & Yin 2012)

**Sources**: [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Erdős, Knowles, Yau & Yin 2013](https://doi.org/10.1214/ejp.v18-2473), *The local semicircle law for a general class of random matrices*; [Erdős, Yau & Yin 2012](https://doi.org/10.1016/j.aim.2011.12.010), *Rigidity of eigenvalues of generalized Wigner matrices*


### Strong Local Semicircle Law Bootstrap Infrastructure

`PaperLib.Probability.RandomMatrixUniversality.StrongLawBootstrap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/StrongLawBootstrap.lean) · 16 public theorems · 2 definitions · 1,148 lines

Deterministic resolvent estimates, fluctuation-set pullbacks, geometric bootstrap scales, and vertical-chain improvement passes (under standard Lean axioms) for upgrading the weak local semicircle law to the strong entrywise and averaged local semicircle laws via Erdős--Yau--Yin fluctuation averaging.

**Main definitions**

- `PaperLib.Probability.bootExp`: geometric bootstrap exponent sequence `α₀ = 1 / 4`, `α_{k + 1} = (1 + α_k) / 2` converging to `1`.
- `PaperLib.Probability.strongBootScale`: intermediate bootstrap control scale `Ψ_N(z) + (N Im z)^{-bootExp k}`.

**Main results**

- `PaperLib.Probability.norm_rankOneError_le_sq`: quadratic `r`-scaled bound on `rankOneError`.
- `PaperLib.Probability.measureReal_fluctGoodSet_compl_le`: pullback of `(fluctGoodSet)ᶜ` from the product entry measure to `P`.
- `PaperLib.Probability.norm_trace_minorResolvent_sub_empty_le`: trace-minor difference bound.
- `PaperLib.Probability.localLawDomain_subset_of_le`, `PaperLib.Probability.localLawControl_le_three_rpow`, `PaperLib.Probability.strongBootScale_le_three_rpow`, `PaperLib.Probability.sqrt_strongBootScale_div_le`: domain monotonicity and scale contraction.
- `PaperLib.Probability.strong_pass_pointwise`, `PaperLib.Probability.strong_pass_chain`: deterministic pointwise and vertical-chain fluctuation-averaging improvement passes on `localLawDomain N τ E_max η_max`.

**Literature-linked results**

- *theorem, close match* — Proves rank-one Schur error bounds, high-probability fluctuation good-set bounds, geometric convergence of bootExp to 1, and pointwise-to-chain strong local-law bootstrap passes. (16 declarations; Erdős, Yau & Yin 2012; Erdős, Knowles, Yau & Yin 2013)

**Sources**: [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Erdős, Yau & Yin 2012](https://doi.org/10.1016/j.aim.2011.12.010), *Rigidity of eigenvalues of generalized Wigner matrices*; [Erdős, Knowles, Yau & Yin 2013](https://doi.org/10.1214/ejp.v18-2473), *The local semicircle law for a general class of random matrices*


### Strong Local Semicircle Law Core Engine

`PaperLib.Probability.RandomMatrixUniversality.StrongLocalCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/StrongLocalCore.lean) · 7 public theorems · 7 definitions · 1,466 lines

Under standard Lean axioms, building blocks for the strong local semicircle law: semicircle lower/monotonicity bounds, resolvent Lipschitz transfer, sharp Schur-error residual and fluctuation-averaging transfer, pointwise concentration, deterministic vertical bootstrap, and single-stage grid bootstrap step.

**Public declarations** (extracted from source; the module docstring lists none)

`strongLocal_norm_msc_ge_and_im_div`, `strongLocal_im_msc_div_im_anti`, `strongLocal_resolvent_lip_transfer`, `strongLocal_avg_residual_le_of_schur`, `strongLocal_point_bad_le`, `strongLocal_vertical_bootstrap_opNorm`, `strongLocal_grid_bootstrap_step`

**Literature-linked results**

- *theorem, close match* — Proves semicircle monotonicity bounds, resolvent Lipschitz transfers, sharp Schur-residual fluctuation-averaging bounds, pointwise concentration, vertical operator-norm bootstraps, and single-stage grid bootstrap steps. (7 declarations; Erdős, Yau & Yin 2012; Erdős, Knowles, Yau & Yin 2013)

**Sources**: [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Erdős, Yau & Yin 2012](https://doi.org/10.1016/j.aim.2011.12.010), *Rigidity of eigenvalues of generalized Wigner matrices*; [Erdős, Knowles, Yau & Yin 2013](https://doi.org/10.1214/ejp.v18-2473), *The local semicircle law for a general class of random matrices*


### Strong Entrywise, Averaged, and Exterior Local Semicircle Laws

`PaperLib.Probability.RandomMatrixUniversality.StrongLocalLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/StrongLocalLaw.lean) · 7 public theorems · 0 definitions · 1,458 lines

Pure-proof under standard Lean axioms of:

1. `exists_N0_strong_local_law_event`: strong entrywise and quadratic-averaged local law on `localLawDomain N τ τ⁻¹ τ⁻¹` via the Erdős--Yau--Yin fluctuation-averaging bootstrap.
2. `isAsymptoticallyDominated_averaged_local_law` (Clause 2): averaged trace local law `N⁻¹ tr (H_N - zI)⁻¹ - m_sc(z) ≺ (N Im z)⁻¹` on `localLawDomain N τ τ⁻¹ τ⁻¹`.
3. `isAsymptoticallyDominated_exterior_local_law` (Clause 3): exterior averaged local law `N⁻¹ tr (H_N - zI)⁻¹ - m_sc(z) ≺ exteriorLocalLawControl N z` on `exteriorLocalLawDomain`.

**Public declarations** (extracted from source; the module docstring lists none)

`strong_pass_chain_prob`, `strong_pass_of_prior`, `exists_N0_strongBoot_event`, `exists_N0_strong_diag_event`, `exists_N0_strong_local_law_event`, `isAsymptoticallyDominated_averaged_local_law`, `isAsymptoticallyDominated_exterior_local_law`

**Literature-linked results**

- *theorem, exact match* — Proves overwhelming-probability strong entrywise and quadratic-averaged local semicircle events together with optimal O_≺((N η)⁻¹) averaged bulk and exterior local semicircle laws. (7 declarations; Erdős, Yau & Yin 2012; Erdős, Knowles, Yau & Yin 2013)

**Sources**: [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Erdős, Yau & Yin 2012](https://doi.org/10.1016/j.aim.2011.12.010), *Rigidity of eigenvalues of generalized Wigner matrices*; [Erdős, Knowles, Yau & Yin 2013](https://doi.org/10.1214/ejp.v18-2473), *The local semicircle law for a general class of random matrices*


### Strong Local Semicircle Law Stage-0 and Grid-to-Box Transfer

`PaperLib.Probability.RandomMatrixUniversality.StrongLocalTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/StrongLocalTransfer.lean) · 2 public theorems · 0 definitions · 617 lines

Under standard Lean axioms, stage-0 weak-to-strong initialization (`strongLocal_stage0_bad_le`) and continuous grid-to-box transfer (`strongLocal_grid_to_box`) exporting simultaneously entrywise, universal averaged, and sharp outside-spectrum averaged resolvent bounds on `|z.re| ≤ E₀, ηm ≤ z.im ≤ η₀`.

**Public declarations** (extracted from source; the module docstring lists none)

`strongLocal_stage0_bad_le`, `strongLocal_grid_to_box`

**Literature-linked results**

- *theorem, close match* — Proves stage-0 weak-to-strong bad-event bounds and simultaneous entrywise, universal-averaged, and outside-spectrum averaged transfers from the spectral lattice to continuum spectral boxes. (2 declarations; Erdős, Knowles, Yau & Yin 2013; Erdős, Yau & Yin 2012)

**Sources**: [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Erdős, Knowles, Yau & Yin 2013](https://doi.org/10.1214/ejp.v18-2473), *The local semicircle law for a general class of random matrices*; [Erdős, Yau & Yin 2012](https://doi.org/10.1016/j.aim.2011.12.010), *Rigidity of eigenvalues of generalized Wigner matrices*


### Subblock Comparison for Localized Fixed-Energy Conditional GOE Measures

`PaperLib.Probability.RandomMatrixUniversality.SubblockCmp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/SubblockCmp.lean) · 3 public theorems · 0 definitions · 1,479 lines

Proves:

1. `abs_goeCondBlock_subBlock_eq_superblock_le`: compares the expectation of `blockResProd` on a subblock `[A + off, A + off + K)` under the superblock measure `goeCondBlockMeasure hA hNL z_big` with the classical-anchor subblock expectation.
2. `abs_goeCondBlock_superblock_shift_le`: compares two subblocks `[A + off, A + off + K)` and `[A + off', A + off' + K)` under the same superblock measure when `|off' - off| ≤ C_m N^{4τ}`.
3. `exists_N0_goeCondBlock_localizedFixedCmp_le`: combines Steps 1 and 2 with density switching to prove fixed-energy localized comparison between classical anchors `(a, y₀)` and `(a', y₁)`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_N0_goeCondBlock_localizedFixedCmp_le`

**Literature-linked results**

- *theorem, close match* — Proves subblock-to-superblock expectation comparison, classical-anchor shift bounds, and localized fixed-energy comparison for conditional GOE block Gibbs measures. (3 declarations; Landon, Sosoe & Yau 2019; Bourgade, Erdős & Yau 2014)

**Sources**: [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Forrester 2010](https://doi.org/10.1515/9781400835416), *Log-Gases and Random Matrices*; [Landon, Sosoe & Yau 2019](https://doi.org/10.1016/j.aim.2019.02.010), *Fixed energy universality of Dyson Brownian motion*; [Bourgade, Erdős & Yau 2014](https://doi.org/10.1215/00127094-2649752), *Universality of general β-ensembles*


### Complex Sub-Gaussian Matrix Concentration and Packing Bounds

`PaperLib.Probability.RandomMatrixUniversality.SubgaussianMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/SubgaussianMatrix.lean) · 12 public theorems · 3 definitions · 1,287 lines

Complex linear and quadratic (Hanson--Wright) sub-Gaussian tail inequalities, a volumetric `1/4`-net packing lemma on the Euclidean unit ball, and operator-norm and leave-one-out independence bounds for sub-Gaussian Hermitian Wigner matrices.

**Main declarations**

- `ProbabilityTheory.indepFun_measureReal_and_le`: product-measure conditioning bound for independent measurable maps.
- `ProbabilityTheory.iIndepFun_re_im_sum`: joint independence of real and imaginary parts of mutually independent complex random variables with independent real/imaginary components.
- `ProbabilityTheory.measureReal_norm_sum_mul_ge_le_of_subgaussian`: complex sub-Gaussian linear combination tail inequality.
- `ProbabilityTheory.measureReal_norm_quadForm_sub_ge_le_of_subgaussian`: complex sub-Gaussian Hanson--Wright inequality via `2 × 2` realification.
- `ProbabilityTheory.exists_quarter_net_closedBall_complex`: volumetric `1/4`-net of size `≤ 9 ^ (2 * m)` in the unit ball of `EuclideanSpace ℂ (Fin m)`.
- `ProbabilityTheory.IsSubgaussianWignerMatrix`, `ProbabilityTheory.IsSubgaussianWignerMatrix.measureReal_l2_opNorm_gt_le`, `ProbabilityTheory.IsSubgaussianWignerMatrix.indepFun_minor_col`: sub-Gaussian Wigner matrix predicate, high-probability Euclidean operator-norm bound, and principal-minor/column independence.

**Literature-linked results**

- *theorem, close match* — Proves complex sub-Gaussian linear and quadratic concentration bounds, 1/4-net coverings of the complex Euclidean unit ball, exponential operator-norm tail bounds, and principal-minor column independence. (12 declarations; Hanson & Wright 1971; Buldygin & Kozachenko 1980; Latała 2004)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Hanson & Wright 1971](https://doi.org/10.1214/aoms/1177693335), *A Bound on Tail Probabilities for Quadratic Forms in Independent Random Variables*; [Buldygin & Kozachenko 1980](https://doi.org/10.1007/bf01087176), *Sub-Gaussian random variables*; [Latała 2004](https://doi.org/10.1090/s0002-9939-04-07800-1), *Some estimates of norms of random matrices*


### Sub-Gaussian and GOE Resolvent Product Truncation

`PaperLib.Probability.RandomMatrixUniversality.SubgaussianTruncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/SubgaussianTruncation.lean) · 2 public theorems · 0 definitions · 528 lines

Replaces `bulkResolventProd` under any sub-Gaussian upper-triangular product measure `Measure.pi ν` (and specifically under `gaussianMatrixMeasure N` via `integral_gaussianEnsemble_one_eq_pi`) by the smooth-capped centered block product `blockResProd` with threshold `M_res = N^{5τ}` up to `O(N^{-1/5})`.

**Public declarations** (extracted from source; the module docstring lists none)

`abs_integral_bulkResolventProd_sub_blockResProd_le_of_subgaussian_pi`, `abs_integral_goe_bulkResolventProd_sub_blockResProd_le`

**Literature-linked results**

- *theorem, close match* — Proves quantitative expectation comparison between full microscopic bulk resolvent products and smooth-capped centered block resolvent products under sub-Gaussian product measures and GOE. (2 declarations; Erdős, Yau & Yin 2011; Landon, Sosoe & Yau 2019; Hanson & Wright 1971)

**Sources**: [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Erdős, Yau & Yin 2011](https://doi.org/10.1007/s00440-011-0390-3), *Bulk universality for generalized Wigner matrices*; [Landon, Sosoe & Yau 2019](https://doi.org/10.1016/j.aim.2019.02.010), *Fixed energy universality of Dyson Brownian motion*; [Hanson & Wright 1971](https://doi.org/10.1214/aoms/1177693335), *A Bound on Tail Probabilities for Quadratic Forms in Independent Random Variables*


### Spectral-Norm Bounds via Discovery-Tree Trace Moments

`PaperLib.Probability.RandomMatrixUniversality.TraceNormBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/TraceNormBound.lean) · 9 public theorems · 23 definitions · 1,499 lines

Pure-proof development under standard Lean axioms of even-moment trace bounds and spectral-norm upper tail bounds for real symmetric random matrices with mutually independent, centered upper-triangular entries, via closed-walk trace expansion, four-tag discovery-tree geodesic counting, and Markov's inequality.

**Main definitions**

- `PaperLib.ProbabilityTheory.survivingWalks`: length-`2 * k` closed walks on `Fin N` visiting `t` distinct vertices in which every traversed undirected `Sym2 (Fin N)` edge is used at least twice.

**Main results**

- `PaperLib.ProbabilityTheory.l2_opNorm_pow_two_mul_le_trace_pow_re`: `‖A‖ ^ (2 * k) ≤ ((A ^ (2 * k)).trace).re` for Hermitian `A : Matrix ι ι ℂ` (`Nonempty ι`).
- `PaperLib.ProbabilityTheory.trace_pow_eq_sum_closedWalks`: expansion of `(A ^ m).trace` (`1 ≤ m`) over closed walks `w : Fin m → ι` for any commutative semiring `R`.
- `PaperLib.ProbabilityTheory.mem_survivingWalks_iff`, `PaperLib.ProbabilityTheory.card_survivingWalks_le`: membership characterization and discovery-tree counting bound `#(survivingWalks N k t) ≤ 16 ^ k * N ^ t * (2 * k) ^ (2 * g)`.
- `PaperLib.ProbabilityTheory.integral_trace_pow_two_mul_re_le_of_moments`, `PaperLib.ProbabilityTheory.measureReal_l2_opNorm_gt_le_of_moments`: general non-asymptotic trace-moment and Markov spectral-norm tail bounds under Bernstein-type entry moment bounds.
- `PaperLib.ProbabilityTheory.integral_trace_pow_two_mul_re_le`: high-moment trace bound for bounded real symmetric asymptotic Wigner matrices.
- `PaperLib.ProbabilityTheory.measureReal_l2_opNorm_gt_le_of_tendsto_log_sq`, `PaperLib.ProbabilityTheory.measureReal_l2_opNorm_gt_le`: superpolynomial spectral-norm tail bounds `P.real {ω | t < ‖H ω‖} ≤ N ^ (-D)` for arbitrary threshold `t > 4 √c₂`.

**Literature-linked results**

- *theorem, exact match* — Proves operator-norm domination by even trace powers, closed-walk trace expansions, discovery-tree counting bounds for surviving walks, general high-order trace moment bounds, non-asymptotic Markov spectral-norm tail bounds, and superpolynomial tail bounds above 4 sqrt(c2). (9 declarations; Füredi & Komlós 1981; Wigner 1955; Bai & Yin 1988)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Bai & Silverstein 2009](https://doi.org/10.1007/978-1-4419-0661-8), *Spectral Analysis of Large Dimensional Random Matrices*; [Füredi & Komlós 1981](https://doi.org/10.1007/bf02579329), *The eigenvalues of random symmetric matrices*; [Wigner 1955](https://doi.org/10.2307/1970079), *Characteristic Vectors of Bordered Matrices With Infinite Dimensions*; [Bai & Yin 1988](https://doi.org/10.1214/aop/1176991594), *Necessary and Sufficient Conditions for Almost Sure Convergence of the Largest Eigenvalue of a Wigner Matrix*


### Dumitriu--Edelman Tridiagonalization of the GOE

`PaperLib.Probability.RandomMatrixUniversality.TridiagonalGoe` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/TridiagonalGoe.lean) · 11 public theorems · 17 definitions · 1,454 lines

Constructs the Householder tridiagonalization of real symmetric matrices and proves the Dumitriu--Edelman theorem for the Gaussian Orthogonal Ensemble (`β = 1`): the ordered eigenvalues of `gaussianEnsemble 1 N` under `gaussianMatrixMeasure N` have the same law as the ordered eigenvalues of the scaled symmetric tridiagonal matrix `(√N)⁻¹ • T_N` whose diagonal entries are independent `N(0, 2)` and whose subdiagonal entries are independent `χ_{N - 1 - i}` (`0 ≤ i < N - 1`).

**Main definitions**

- `ProbabilityTheory.tridiagMatrix`: symmetric `N × N` tridiagonal matrix from diagonal `d` and subdiagonal `e`.
- `ProbabilityTheory.tridiagMatrixScaled`: `(√N)⁻¹ • tridiagMatrix N d e`.
- `ProbabilityTheory.dumitriuEdelmanDiagMeasure`, `ProbabilityTheory.dumitriuEdelmanSubdiagMeasure`, `ProbabilityTheory.dumitriuEdelmanMeasure`: independent product laws of diagonal `N(0, 2)` and subdiagonal `χ_{N - 1 - i}` entries.

**Main results**

- `ProbabilityTheory.isHermitian_tridiagMatrix`, `ProbabilityTheory.isHermitian_tridiagMatrixScaled`.
- `ProbabilityTheory.goe_eigenvalues₀_map_eq_dumitriuEdelman`: exact equality of the laws of the decreasing eigenvalue lists of `gaussianEnsemble 1 N` and `tridiagMatrixScaled N`.

**Literature-linked results**

- *theorem, exact match* — Proves symmetry and Hermiticity of tridiagonal matrices and the Dumitriu-Edelman theorem identifying the ordered GOE eigenvalue law with the scaled chi-tridiagonal eigenvalue law. (11 declarations; Dumitriu & Edelman 2002; Trotter 1984)

**Sources**: [Forrester 2010](https://doi.org/10.1515/9781400835416), *Log-Gases and Random Matrices*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Golub & Van Loan 2012](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Parlett 1998](https://doi.org/10.1137/1.9781611971163), *The Symmetric Eigenvalue Problem*; [Dumitriu & Edelman 2002](https://doi.org/10.1063/1.1507823), *Matrix models for beta ensembles*; [Trotter 1984](https://doi.org/10.1016/0001-8708(84)90037-9), *Eigenvalue distributions of large Hermitian matrices; Wigner's semi-circle law and a theorem of Kac, Murdock, and Szegö*


### Tridiagonal Moment Map and Coordinate Packings for the Dumitriu--Edelman Jacobian

`PaperLib.Probability.RandomMatrixUniversality.TridiagonalMomentMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/TridiagonalMomentMap.lean) · 39 public theorems · 16 definitions · 1,195 lines

This module establishes the coordinate packings, simplex volume, Vandermonde product, and tridiagonal moment-map half of the Dumitriu--Edelman change of variables:

- `ProbabilityTheory.tmVdmProd`: ordered Vandermonde product `∏_{i < j} (x i - x j)` with `@[simp]` base cases, scaling, permutation invariance of its square, and equality with `(Matrix.vandermonde x).det ^ 2`.
- `ProbabilityTheory.packTri`, `ProbabilityTheory.packSpec`: Lebesgue-measure-preserving packings of `(Fin (m + 1) → ℝ) × (Fin m → ℝ)` into `Fin (2 * m + 1) → ℝ`.
- `ProbabilityTheory.openSimplex` and `ProbabilityTheory.volume_openSimplex`: the open `m`-simplex has Lebesgue volume `(m ! : ℝ)⁻¹`.
- `ProbabilityTheory.triMomentMap`: the tridiagonal moment map `v ↦ ((T(v)^{k+1})_{0,0})`, its global differentiability, injectivity on `ProbabilityTheory.triDomain`, and exact lower-triangular Jacobian determinant `2 ^ m * ∏ j, b j ^ (4 * (m - j) - 1)`.

**Public declarations** (extracted from source; the module docstring lists none)

`tmVdmProd`, `vandermondeProd_eq_prod_Ioi`, `vandermondeProd_zero`, `vandermondeProd_one`, `vandermondeProd_sq_eq_det_vandermonde_sq`, `vandermondeProd_pos_of_strictAnti`, `vandermondeProd_ne_zero_iff`, `vandermondeProd_smul`, `vandermondeProd_comp_perm_sq`, `continuous_tm_vdmProd`, `triIndexEquiv`, `triIndexEquiv_inl`, `triIndexEquiv_inr`, `packTri`, `packTri_symm_fst`, `packTri_symm_snd`, `volume_preserving_packTri`, `specIndexEquiv`, `specIndexEquiv_inl`, `specIndexEquiv_inr`, `packSpec`, `packSpec_symm_fst`, `packSpec_symm_snd`, `volume_preserving_packSpec`, `triDomain`, `mem_triDomain`, `measurableSet_triDomain`, `openSimplex`, `mem_openSimplex`, `measurableSet_openSimplex`, `volume_openSimplex`, `fullWeights`, `fullWeights_castSucc`, `fullWeights_last`, `sum_fullWeights`, `fullWeights_pos`, `specDomain`, `mem_specDomain`, `measurableSet_specDomain`, `toMatrix_fderiv_pi_apply` …

**Literature-linked results**

- *theorem, exact match* — Proves Vandermonde determinant identities, volume preservation of coordinate packings, exact open-simplex Lebesgue volume, lower-triangular Fréchet derivative structure, injectivity, and exact Jacobian determinant of triMomentMap. (39 declarations; Dumitriu & Edelman 2002; Trotter 1984)

**Sources**: [Forrester 2010](https://doi.org/10.1515/9781400835416), *Log-Gases and Random Matrices*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Parlett 1998](https://doi.org/10.1137/1.9781611971163), *The Symmetric Eigenvalue Problem*; [Dumitriu & Edelman 2002](https://doi.org/10.1063/1.1507823), *Matrix models for beta ensembles*; [Trotter 1984](https://doi.org/10.1016/0001-8708(84)90037-9), *Eigenvalue distributions of large Hermitian matrices; Wigner's semi-circle law and a theorem of Kac, Murdock, and Szegö*


### Bridge from Normalized Truncated Wigner Ensembles to `IsInterpolatedWigner`

`PaperLib.Probability.RandomMatrixUniversality.TruncWignerInterp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/TruncWignerInterp.lean) · 4 public theorems · 3 definitions · 650 lines

Under standard Lean axioms, bridge constructing `IsInterpolatedWigner` on the product space `Ω × (Fin N × Fin N → ℝ)` from `IsNormalizedTruncWigner A P c₂ τ` together with uniform `√N`-scaled real-coordinate moment bounds, plus a convenience wrapper producing interpolated Wigner--GUE data directly from `IsStandardWignerMatrix` + `IsComplexHermitianEnsemble` + `HasUniformMoments`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsNormalizedTruncWigner.isInterpolatedWigner`, `truncMomentSeq`, `truncMomentSeq_zero`, `truncMomentSeq_succ`, `exists_interpolatedWigner_of_standard_wigner`

**Literature-linked results**

- *theorem, close match* — Constructs product-space interpolated Wigner-GUE ensembles from normalized truncated and standard complex Hermitian Wigner matrices. (4 declarations; Erdős, Yau & Yin 2012; Tao & Vu 2010; Lee & Schnelli 2017)

**Sources**: [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Erdős, Yau & Yin 2012](https://doi.org/10.1016/j.aim.2011.12.010), *Rigidity of eigenvalues of generalized Wigner matrices*; [Tao & Vu 2010](https://doi.org/10.1007/s00220-010-1044-5), *Random Matrices: Universality of Local Eigenvalue Statistics up to the Edge*; [Lee & Schnelli 2017](https://doi.org/10.1007/s00440-017-0787-8), *Local law and Tracy–Widom limit for sparse random matrices*


### Unitary Invariance and Trace-Shift Anti-Concentration for GUE

`PaperLib.Probability.RandomMatrixUniversality.UnitaryInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/UnitaryInvariance.lean) · 34 public theorems · 6 definitions · 1,180 lines

This module establishes the spectral symmetry and trace-shift anti-concentration estimates needed for the coupled Dyson Brownian motion analysis of bulk eigenvalue gaps:

1. **General orthogonal invariance of product standard Gaussians** (`measurePreserving_pi_gaussianReal_of_sum_sq_eq`), together with unnormalized GUE coordinates `gueMat` / `gueCoords`, Frobenius norm invariance under unitary conjugation, and exact unitary invariance of `gaussianEnsemble 2 N` (`map_conj_gaussianEnsemble_two`, `map_eigAsc_matrixOUMix_eq_diag`), plus Weyl inequality and monotonicity for `eigAsc`.
2. **Trace-shift anti-concentration** (`prob_exists_eigAsc_gue_close_le`): via a Householder reflection swapping the `(0, 0)` coordinate with the normalized trace direction, the probability that any eigenvalue of `GUE(N)` lies within `δ` of any entry of a deterministic vector `y : Fin N → ℝ` is at most `N ^ 3 * δ`.

**Public declarations** (extracted from source; the module docstring lists none)

`pi_gaussianReal_eq_withDensity`, `measurePreserving_pi_gaussianReal_of_sum_sq_eq`, `gueMat`, `gueCoords`, `diagReal`, `beyFrobSq`, `gueMat_apply`, `gueCoords_apply`, `frobNormSq_def`, `diagReal_apply`, `isHermitian_diagReal`, `isHermitian_gueMat`, `gueCoords_gueMat`, `gueMat_gueCoords`, `gaussianEnsemble_two_eq_smul_gueMat`, `frobNormSq_eq_trace_re`, `frobNormSq_conj_unitary`, `frobNormSq_gueMat`, `beyFrobSq_nonneg`, `norm_le_sqrt_frobNormSq`, `bulk_mp_gueConj`, `map_conj_gaussianEnsemble_two`, `bulk_isHerm_conj_unit`, `eigAsc_conj_unitary`, `eigAsc_diagReal_of_monotone`, `exists_unitary_eq_conj_diagReal_eigAsc`, `map_eigAsc_matrixOUMix_eq_diag`, `abs_eigAsc_sub_le_norm`, `eigAsc_le_eigAsc_add_of_posSemidef`, `eigAsc_add_diagReal_mono`, `gaussianReal_abs_sub_lt_le`, `gaussianReal_abs_sub_le_le`, `eigAsc_add_real_smul_one`, `prob_exists_eigAsc_gue_close_le`, `gaussianMatrixMeasure_le_volume`, `prob_sum_sq_gt_le`, `prob_frobNormSq_gueMat_gt_le`, `frobNormSq_add_smul_le`

**Literature-linked results**

- *theorem, close match* — Proves orthogonal invariance of standard Gaussian product measures, unitary conjugation invariance of GUE and Ornstein-Uhlenbeck mixtures, Weyl eigenvalue perturbation bounds, and Gaussian Frobenius tail inequalities. (34 declarations; Dyson 1962; Erdős, Schlein & Yau 2010)

**Sources**: [Mehta 1967](https://doi.org/10.1016/c2013-0-12505-6), *Random Matrices and the Statistical Theory of Energy Levels*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Dyson 1962](https://doi.org/10.1063/1.1703862), *A Brownian-Motion Model for the Eigenvalues of a Random Matrix*; [Erdős, Schlein & Yau 2010](https://doi.org/10.1007/s00222-010-0302-7), *Universality of random matrices and local relaxation flow*


### Skew-Hermitian Coordinates and Complex Unitary Cayley Transform

`PaperLib.Probability.RandomMatrixUniversality.UnitarySkewCayley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/UnitarySkewCayley.lean) · 45 public theorems · 13 definitions · 718 lines

Defines the real skew-Hermitian coordinate space `SkewHermCoord d`, the matrix reconstruction `skewHermOfCoord` and coordinate projection `coordOfSkewHerm`, the unitary adjoint action `adSkewCLM U` with `|(adSkewCLM U).det| = 1`, the complex Cayley transform `cayleyComplex` and `cayleyUnitaryComplex` on zero-diagonal skew-Hermitian matrices together with its inverse `invCayleyComplex`, the open Weyl chamber `unitaryWeylChamber d`, and the Cayley ball `complexCayleyBall d`.

**Public declarations** (extracted from source; the module docstring lists none)

`SkewHermCoord`, `skewHermOfCoord`, `skewHermOfCoord_def`, `coordOfSkewHerm`, `coordOfSkewHerm_def`, `skewHermOfCoord_conjTranspose`, `coordOfSkewHerm_skewHermOfCoord`, `skewHermOfCoord_coordOfSkewHerm`, `skewHermOfCoord_add`, `skewHermOfCoord_smul`, `conj_unitary_skewHerm`, `two_mul_card_strictUpperFin`, `trace_conjTranspose_mul_skewHermOfCoord`, `adSkewCLM`, `adSkewCLM_def`, `skewHermOfCoord_adSkewCLM`, `adSkewCLM_mul`, `adSkewCLM_one`, `adSkewCLM_inv_apply`, `adSkewCLM_apply_inv`, `skewHermBasis`, `skewHermBasis_def`, `skewHermBasis_repr_apply`, `abs_det_adSkewCLM`, `offDiagSkewHerm`, `offDiagSkewHerm_def`, `offDiagSkewHerm_conjTranspose`, `offDiagSkewHerm_diag`, `offDiagSkewHerm_add`, `offDiagSkewHerm_smul`, `isUnit_det_one_sub_of_skewHerm`, `isUnit_det_one_add_of_skewHerm`, `cayleyComplex`, `cayleyComplex_def`, `cayleyComplex_eq_inv_mul`, `cayleyComplex_eq_mul_inv`, `cayleyComplex_conjTranspose_eq_inv_mul`, `cayleyComplex_mem_unitaryGroup`, `cayleyUnitaryComplex`, `cayleyUnitaryComplex_def` …

**Literature-linked results**

- *theorem, close match* — Proves unitary equivariance and unit Jacobian determinant of the adjoint action on u(d), bijectivity and unitarity of the complex Cayley transform near 0, and openness of the Weyl chamber and Cayley ball. (45 declarations; Harish-Chandra 1957)

**Sources**: [Weyl 1947](https://doi.org/10.1515/9781400883905), *The Classical Groups*; [Hall 2015](https://doi.org/10.1007/978-3-319-13467-3), *Lie Groups, Lie Algebras, and Representations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Harish-Chandra 1957](https://doi.org/10.2307/2372387), *Differential Operators on a Semisimple Lie Algebra*


### Spectral Density, Polar Haar Factorization, and Rational Independence

`PaperLib.Probability.RandomMatrixUniversality.UnitarySpectralLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/UnitarySpectralLaw.lean) · 20 public theorems · 4 definitions · 528 lines

Derives from the Weyl integration formula (`UnitaryWeylIntegration`):

1. The induced symmetrized and Weyl-chamber spectral eigenvalue probability measures `spectralDensityMeasure d f` and `spectralChamberDensityMeasure d f` associated with a unitarily invariant density `f : SkewHermCoord d → ℝ`.
2. The polar Haar factorization `map_skewHermPolarMap_prod_spectralDensityMeasure` and `map_skewHermPolarMap_prod_spectralChamberDensityMeasure`, independence and marginal laws of eigenvector frames and eigenvalues (`indepFun_fst_snd_haarProdSpectralDensity`, `indepFun_fst_snd_haarProdSpectralChamberDensity`), and the eigenvalue law `map_skewHermIncreasingEigenvalues_withDensity`.
3. Almost sure `ℚ`-linear independence of eigenvalues under Lebesgue measure and any absolutely continuous spectral law (`ae_linearIndependent_rat_volume`, `ae_linearIndependent_rat_spectralDensityMeasure`, `ae_linearIndependent_rat_spectralChamberDensityMeasure`).

**Public declarations** (extracted from source; the module docstring lists none)

`spectralDensity`, `spectralDensity_def`, `spectralDensity_nonneg`, `measurable_spectralDensity`, `spectralDensityMeasure`, `spectralDensityMeasure_def`, `spectralChamberDensityMeasure`, `spectralChamberDensityMeasure_def`, `skewHermPolarMap`, `skewHermPolarMap_def`, `skewHermPolarMap_eq_coordOfSkewHerm`, `continuous_skewHermPolarMap`, `isProbabilityMeasure_spectralDensityMeasure`, `isProbabilityMeasure_spectralChamberDensityMeasure`, `spectralDensityMeasure_not_injective_eq_zero`, `map_skewHermPolarMap_prod_spectralDensityMeasure`, `map_skewHermPolarMap_prod_spectralChamberDensityMeasure`, `indepFun_fst_snd_haarProdSpectralDensity`, `indepFun_fst_snd_haarProdSpectralChamberDensity`, `map_skewHermIncreasingEigenvalues_withDensity`, `ae_linearIndependent_rat_volume`, `ae_linearIndependent_rat_of_absolutelyContinuous`, `ae_linearIndependent_rat_spectralDensityMeasure`, `ae_linearIndependent_rat_spectralChamberDensityMeasure`

**Literature-linked results**

- *theorem, exact match* — Proves polar Haar-spectral measure factorization, independence of Haar eigenvectors and eigenvalues for unitarily invariant densities on u(d), and almost-sure Q-linear independence of eigenvalues. (20 declarations; Harish-Chandra 1957; Dyson 1962)

**Sources**: [Weyl 1947](https://doi.org/10.1515/9781400883905), *The Classical Groups*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Mehta 1967](https://doi.org/10.1016/c2013-0-12505-6), *Random Matrices and the Statistical Theory of Energy Levels*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Harish-Chandra 1957](https://doi.org/10.2307/2372387), *Differential Operators on a Semisimple Lie Algebra*; [Dyson 1962](https://doi.org/10.1063/1.1703862), *A Brownian-Motion Model for the Eigenvalues of a Random Matrix*


### Unitary Weyl Cayley Chart, Fréchet Derivative, and Contraction Decomposition

`PaperLib.Probability.RandomMatrixUniversality.UnitaryWeylCayley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/UnitaryWeylCayley.lean) · 21 public theorems · 10 definitions · 1,239 lines

Builds on `UnitarySkewCayley` to define the unitary Weyl chart `unitaryWeylChart U`, prove its global injectivity on `unitaryWeylChamber d ×ˢ complexCayleyBall d`, compute its factored Fréchet derivative `unitaryWeylChartFDeriv U xk` and exact Jacobian determinant, and construct an open identity neighborhood `unitaryCayleyOpenNbhd d` in `U(d)` contained in `TauCeti.unitaryTorus (Fin d) * (cayleyUnitaryComplex '' complexCayleyBall d)⁻¹`.

**Public declarations** (extracted from source; the module docstring lists none)

`unitaryWeylChart`, `unitaryWeylChart_def`, `skewHermOfCoord_unitaryWeylChart`, `unitaryWeylChart_eq_adSkewCLM`, `injOn_unitaryWeylChart`, `unitaryWeylDiagCLM`, `unitaryWeylDiagCLM_def`, `det_unitaryWeylDiagCLM`, `cayleyComplexTangentCLM`, `cayleyComplexTangentCLM_def`, `cayleyComplexJacDet`, `cayleyComplexJacDet_def`, `continuous_cayleyComplexJacDet`, `cayleyComplexJacDet_zero`, `cayleyComplexJacDet_zero_pos`, `unitaryWeylChartFDeriv`, `unitaryWeylChartFDeriv_def`, `hasFDerivAt_unitaryWeylChart`, `abs_det_unitaryWeylChartFDeriv`, `unitaryCayleyOpenNbhd`, `unitaryCayleyOpenNbhd_def`, `mem_unitaryCayleyOpenNbhd_iff`, `isOpen_unitaryCayleyOpenNbhd`, `one_mem_unitaryCayleyOpenNbhd`, `inv_mem_unitaryCayleyOpenNbhd_iff`, `unitaryCayleyOpenNbhd_subset_torus_mul_inv_cayley`, `exists_open_nhd_one_subset_torus_mul_inv_cayley`

**Literature-linked results**

- *theorem, close match* — Proves injectivity on the Weyl chamber times Cayley ball, exact Fréchet derivatives, factored Vandermonde-squared Jacobian determinants, and local torus-Cayley decompositions in U(d). (21 declarations; Harish-Chandra 1957)

**Sources**: [Weyl 1947](https://doi.org/10.1515/9781400883905), *The Classical Groups*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Hall 2015](https://doi.org/10.1007/978-3-319-13467-3), *Lie Groups, Lie Algebras, and Representations*; [Harish-Chandra 1957](https://doi.org/10.2307/2372387), *Differential Operators on a Semisimple Lie Algebra*


### Weyl Integration Formula on $\mathfrak{u}(d)$

`PaperLib.Probability.RandomMatrixUniversality.UnitaryWeylIntegration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/UnitaryWeylIntegration.lean) · 37 public theorems · 11 definitions · 1,114 lines

Establishes the Weyl integration formula on the Lie algebra of complex skew-Hermitian matrices $\mathfrak{u}(d)$ (represented via `SkewHermCoord d`) under standard Lean axioms:

1. Skew-Hermitian eigenvalue maps (`isHermitian_neg_I_smul`, `skewHermEigenvalues`, `skewHermIncreasingEigenvalues`), continuity via `Matrix.continuous_eigenvalues₀`, unitary diagonalization, and full Lebesgue measure of simple spectra (`unitaryWeylChamber d`) via the characteristic polynomial resultant and `MvPolynomial.volume_setOfPred_eval_eq_zero`.
2. Constant Haar fiber measure `weylComplexHaarFiberConst d` of the unitary Weyl chart cover over every simple-spectrum matrix, using $\sigma$-compactness of the torus-Cayley fiber set and positivity on the open identity neighborhood `unitaryCayleyOpenNbhd d`.
3. Ordered and symmetrized Weyl integration formulas `weylIntegration_chamber_lintegral`, `weylIntegration_lintegral`, `weylIntegration_integrable_iff`, and `weylIntegration_integral`.

**Public declarations** (extracted from source; the module docstring lists none)

`isHermitian_neg_I_smul`, `isSkewHermitian_diagonal_I`, `skewHermEigenvalues`, `skewHermEigenvalues_def`, `skewHermIncreasingEigenvalues`, `skewHermIncreasingEigenvalues_def`, `monotone_skewHermIncreasingEigenvalues`, `continuous_skewHermOfCoord`, `continuous_skewHermIncreasingEigenvalues`, `skewHermIncreasingEigenvalues_conj`, `skewHermIncreasingEigenvalues_diagonal`, `skewHermIncreasingEigenvalues_eq_eigenvalues_comp`, `exists_unitary_diag_skewHermIncreasingEigenvalues`, `isAddHaarMeasure_skewHermCoord`, `volume_skewHermIncreasingEigenvalues_not_mem_chamber`, `unitaryWeylChartImage`, `unitaryWeylChartImage_def`, `mem_unitaryWeylChartImage_iff_adSkewCLM`, `measurableSet_unitaryWeylChartImage`, `continuous_adSkew_inv_uncurry`, `unitaryCayleyFiberSet`, `unitaryCayleyFiberSet_def`, `isCompact_unitaryTorus`, `measurableSet_unitaryCayleyFiberSet`, `weylComplexHaarFiberConst`, `weylComplexHaarFiberConst_def`, `weylComplexHaarFiberConst_pos_and_ne_top`, `lintegral_haar_indicator_unitaryWeylChartImage`, `cayleyComplexJacIntegral`, `cayleyComplexJacIntegral_def`, `cayleyComplexJacIntegral_pos_and_ne_top`, `weylUnitaryConstENN`, `weylUnitaryConstENN_def`, `weylUnitaryConstENN_pos_and_ne_top`, `weylUnitaryConst`, `weylUnitaryConst_def`, `weylUnitaryConst_pos`, `ofReal_weylUnitaryConst`, `skewHermOfCoord_pair_zero`, `weylComplexHaarFiberConst_mul_lintegral_skewHermCoord` …

**Literature-linked results**

- *theorem, exact match* — Proves continuity and unitary invariance of skew-Hermitian eigenvalues, positivity and finiteness of the Weyl normalization constant, and the Lebesgue and Bochner Weyl integration formulas on u(d). (36 declarations; Harish-Chandra 1957)

**Sources**: [Weyl 1947](https://doi.org/10.1515/9781400883905), *The Classical Groups*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Hall 2015](https://doi.org/10.1007/978-3-319-13467-3), *Lie Groups, Lie Algebras, and Representations*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Harish-Chandra 1957](https://doi.org/10.2307/2372387), *Differential Operators on a Semisimple Lie Algebra*


### Wall-Repulsion Theorem for Conditional Block Gibbs Measures

`PaperLib.Probability.RandomMatrixUniversality.WallRepulsion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/WallRepulsion.lean) · 1 public theorems · 0 definitions · 1,279 lines

Instantiates the affine boundary contractions of `BlockRepulsion` at layer thickness `k_wall = ⌊N^{1/10}⌋`, contraction `α = 1 - N^{-2/5}`, and gap `δ_wall = N^{-3/2}` to prove `goeCondBlockMeasure_wallGap_compl_le`: `σ_y({u | u 0 - y_L < N^{-3/2} ∨ y_R - u_{K-1} < N^{-3/2}}) ≤ 9 * N^{-1/5}` uniformly for all rigid exterior configurations `y ∈ extRigidEvent N a K τ`.

**Public declarations** (extracted from source; the module docstring lists none)

`goeCondBlockMeasure_wallGap_compl_le`

**Literature-linked results**

- *theorem, close match* — Proves polynomial probability decay for boundary particles approaching the left or right walls under conditional GOE block Gibbs measures. (1 declaration; Landon, Sosoe & Yau 2019; Bourgade, Erdős & Yau 2014)

**Sources**: [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Forrester 2010](https://doi.org/10.1515/9781400835416), *Log-Gases and Random Matrices*; [Landon, Sosoe & Yau 2019](https://doi.org/10.1016/j.aim.2019.02.010), *Fixed energy universality of Dyson Brownian motion*; [Bourgade, Erdős & Yau 2014](https://doi.org/10.1215/00127094-2649752), *Universality of general β-ensembles*


### Weak Local Semicircle Law on the Spectral Lattice

`PaperLib.Probability.RandomMatrixUniversality.WeakLocalLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/WeakLocalLaw.lean) · 2 public theorems · 1 definitions · 1,081 lines

High-probability fluctuation and linear-form bounds on the finite spectral lattice `gridPt`, base-line stability at `η = max η₀ 4`, vertical continuity induction via `vertical_grid_continuity_dichotomy`, and the weak local semicircle law (`weak_local_law_on_grid`) giving uniform bounds `Λ_d, Λ_o ≤ weakScale N δ₁ z` on the entire lattice.

**Public declarations** (extracted from source; the module docstring lists none)

`weakScale`, `weakScale_def`, `weak_local_law_on_grid`

**Literature-linked results**

- *theorem, exact match* — Proves the uniform high-probability weak entrywise local semicircle law across the finite spectral lattice. (2 declarations; Erdős, Yau & Yin 2012; Erdős, Knowles, Yau & Yin 2013; Erdős, Schlein & Yau 2008)

**Sources**: [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Erdős, Yau & Yin 2012](https://doi.org/10.1016/j.aim.2011.12.010), *Rigidity of eigenvalues of generalized Wigner matrices*; [Erdős, Knowles, Yau & Yin 2013](https://doi.org/10.1214/ejp.v18-2473), *The local semicircle law for a general class of random matrices*; [Erdős, Schlein & Yau 2008](https://doi.org/10.1007/s00220-008-0636-9), *Local Semicircle Law and Complete Delocalization for Wigner Random Matrices*


### Wigner Spectral-Norm Tightness and Joint Airy Edge Universality

`PaperLib.Probability.RandomMatrixUniversality.WignerEdgeConsequences` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/WignerEdgeConsequences.lean) · 46 public theorems · 4 definitions · 987 lines

Flags: 10 results depend on megatheorems · 1 formalization caveat

Airy-scale operator-norm consequences of Tracy--Widom edge universality together with Soshnikov-- Erdős--Yau--Yin joint `k`-point Airy edge universality for standard Wigner ensembles (`β ∈ {1, 2}`).

**Main declarations**

- standard Lean axioms Hermitian operator-norm and Airy-rescaled sandwich theory: `Matrix.IsHermitian.l2_opNorm_eq_max_eigenvalues₀`, `wignerRescaledOpNorm`, `wignerRescaledOpNorm_def`, `wignerRescaledOpNorm_eq_max_eigenvalues₀`, `wignerOpNorm_cdf_ge`, `wignerOpNorm_cdf_le`, `wignerOpNorm_tail_le`, `liminf_le_limsup_wignerOpNorm_rescaled`.
- standard Lean axioms GOE (`β = 1`) Airy-scale operator-norm bounds under sharp uniform `(4 + ε)`-moment bounds: `liminf_wignerOpNorm_rescaled_ge_goe`, `limsup_wignerOpNorm_rescaled_le_goe`.
- Proved `@[megatheorem_corollary]` Airy-scale operator-norm bounds, tightness, and convergence in probability (`β ∈ {1, 2}` under sharp uniform `(4 + ε)`-moment bounds): `liminf_wignerOpNorm_rescaled_ge_gue`, `limsup_wignerOpNorm_rescaled_le_gue`, `isTightMeasureSet_wignerOpNorm_rescaled_goe`, `isTightMeasureSet_wignerOpNorm_rescaled_gue`, `uniformTight_wignerOpNorm_rescaled_goe`, `uniformTight_wignerOpNorm_rescaled_gue`, `tendsto_measureReal_wignerOpNorm_sub_two_goe`, `tendsto_measureReal_wignerOpNorm_sub_two_gue`, `tendstoInMeasure_wignerOpNorm_goe`, `tendstoInMeasure_wignerOpNorm_gue`, `goe_wignerOpNorm_converges_two`, `gue_wignerOpNorm_converges_two`.
- Under standard Lean axioms, joint `k`-point edge definitions and comparison predicate: `topEigenvalue`, `topEigenvalue_def`, `topEigenvalue_of_lt`, `topEigenvalue_of_ge`, `topEigenvalue_zero`, `jointEdgeGapProb`, `jointEdgeGapProb_def`, `jointEdgeGapProb_nonneg`, `jointEdgeGapProb_le_one`, `jointEdgeGapProb_fin_one_eq`, `HasJointEdgeGapComparison`, `hasJointEdgeGapComparison_iff`.
- Canonical `megatheorem` pillar: `soshnikov_eyy_joint_edge_universality_goe`.
- Proved (under standard Lean axioms) joint `k`-point Airy edge universality (`β = 2`) and consequences: `soshnikov_eyy_joint_edge_universality_gue`, `hasJointEdgeGapComparison_gue`, `tendsto_jointEdgeGapProb_sub_gue`, `soshnikov_eyy_joint_edge_gue_of_subexp_tail`.
- Proved `@[megatheorem_corollary]` `GOE` joint edge consequences: `hasJointEdgeGapComparison_goe`, `tendsto_jointEdgeGapProb_sub_goe`, `soshnikov_eyy_joint_edge_goe_of_subexp_tail`.
- Base-case (under standard Lean axioms) witnesses and sharpness counterexamples: `hasJointEdgeGapComparison_goe_self`, `hasJointEdgeGapComparison_gue_self`, `wignerRescaledOpNorm_fin_one_eq`, `isHermitian_real_smul_one`, `l2_opNorm_real_smul_one`, `topEigenvalue_real_smul_one`, `zero_and_four_smul_one_refute_jointEdgeGapComparison`, `four_smul_one_refutes_opNorm_converges_two`.

**Literature-linked results**

- *theorem, exact match* — Proves Airy-scale tightness and Tracy-Widom convergence of rescaled Wigner operator norms, convergence in probability of ‖H_N‖ to 2, and Soshnikov-Erdős-Yau-Yin joint k-point edge universality for real symmetric and complex Hermitian Wigner ensembles. (46 declarations; Soshnikov 1999; Erdős, Yau & Yin 2012; Erdős, Knowles, Yau & Yin 2012; Tao & Vu 2010)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Soshnikov 1999](https://doi.org/10.1007/s002200050743), *Universality at the Edge of the Spectrum in Wigner Random Matrices*; [Erdős, Yau & Yin 2012](https://doi.org/10.1016/j.aim.2011.12.010), *Rigidity of eigenvalues of generalized Wigner matrices*; [Erdős, Knowles, Yau & Yin 2012](https://doi.org/10.1007/s00220-012-1527-7), *Spectral Statistics of Erdős-Rényi Graphs II: Eigenvalue Spacing and the Extreme Eigenvalues*; [Tao & Vu 2010](https://doi.org/10.1007/s00220-010-1044-5), *Random Matrices: Universality of Local Eigenvalue Statistics up to the Edge*; [Erdős & Yau 2012](https://doi.org/10.1090/s0273-0979-2012-01372-1), *Universality of local spectral statistics of random matrices*


### Generalized Wigner Ensembles, Subexponential Tails, and Low-Dimensional Spectra

`PaperLib.Probability.RandomMatrixUniversality.WignerEnsemble` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/WignerEnsemble.lean) · 83 public theorems · 11 definitions · 1,381 lines

Flags: 1 formalization caveat

Foundations (under standard Lean axioms) for generalized Wigner universality: standard semicircle density, CDF, quantiles, classical locations, and variance rescaling; subexponential tails with real-order Gamma moment bounds and a Pareto counterexample; generalized/asymptotic Wigner ensembles and symmetry classes; deterministic Hermitian rescaling, resolvent/Stieltjes perturbation bounds, negation, `1 × 1`/`2 × 2` spectra, and hollow Rayleigh--Ritz; and GOE/GUE witnesses with sub-Gaussian tails.

**Main declarations**

- `stdSemicircleDensity`, `integral_stdSemicircleDensity`, `cdf_semicircleReal_zero_one_of_mem_Icc`, `hasDerivAt_cdf_semicircleReal_zero_one`, `resolventTransform_semicircleReal_zero`, `semicircleQuantile`, `semicircleQuantile_one_sub`, `hasDerivAt_semicircleQuantile`, `semicircleClassicalLocation`, `semicircleClassicalLocation_rev`, `semicircleClassicalLocation_one_zero`.
- `HasSubexpTail`, `HasSubexpTail.memLp_of_pos`, `HasSubexpTail.integral_norm_rpow_le`, `HasSubexpTail.memLp_of_nat`, `HasSubexpTail.integral_norm_pow_le`, `not_hasSubexpTail_paretoMeasure`.
- `IsGeneralizedWignerMatrix`, `IsAsymptoticWignerMatrix`, `IsRealSymmetricEnsemble`, `IsComplexHermitianEnsemble`, `not_isComplexHermitianEnsemble_of_isRealSymmetricEnsemble`.
- `Matrix.IsHermitian.eigenvalues₀_smul_of_pos`, `resolventTransform_spectralMeasure_smul`, `inv_smul_sub_smul_one`, `l2_opNorm_inv_smul_sub_smul_one_sub_le`, `norm_resolventTransform_spectralMeasure_smul_sub_le`, `eigenvalues₀_neg`, `eigenvalues₀_fin_one`, `resolventTransform_spectralMeasure_fin_one`, `eigenvalues₀_fin_two_zero`, `eigenvalues₀_fin_two_one`, `eigenvalues₀_fin_two_gap`, `norm_apply_le_eigenvalues₀_zero_of_diag_zero`.
- `gaussianMatrixMeasure`, `isGeneralizedWignerMatrix_gaussianEnsemble_two`, `gaussianEnsemble_two_subgaussian_tail`, `isAsymptoticWignerMatrix_gaussianEnsemble_one`, `not_isGeneralizedWignerMatrix_gaussianEnsemble_one`, `gaussianEnsemble_one_subgaussian_tail`, `isGeneralizedWignerMatrix_rescaled_gaussianEnsemble_one`.

**Literature-linked results**

- *theorem, exact match* — Proves semicircle CDF and quantile calculus, Gamma moment bounds for subexponential random variables with a Pareto counterexample, Hermitian spectral rescaling identities, 1×1 and 2×2 explicit spectra, and GOE/GUE generalized Wigner properties. (83 declarations; Wigner 1958; Erdős, Yau & Yin 2012; Erdős, Knowles, Yau & Yin 2013)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Mehta 1967](https://doi.org/10.1016/c2013-0-12505-6), *Random Matrices and the Statistical Theory of Energy Levels*; [Wigner 1958](https://doi.org/10.2307/1970008), *On the Distribution of the Roots of Certain Symmetric Matrices*; [Erdős, Yau & Yin 2012](https://doi.org/10.1016/j.aim.2011.12.010), *Rigidity of eigenvalues of generalized Wigner matrices*; [Erdős, Knowles, Yau & Yin 2013](https://doi.org/10.1214/ejp.v18-2473), *The local semicircle law for a general class of random matrices*


### Entry Truncation, Variance Normalization, and Sub-Gaussian Wigner--GUE Interpolation

`PaperLib.Probability.RandomMatrixUniversality.WignerEntryTruncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/WignerEntryTruncation.lean) · 57 public theorems · 12 definitions · 1,479 lines

Flags: 1 formalization caveat

Under standard Lean axioms, entry-level truncation, recentering, variance normalization, high-probability operator-norm/Weyl closeness, and continuous Wigner--GUE interpolation with sub-Gaussian `ℓ²` operator-norm tails for complex Hermitian standard Wigner ensembles.

**Public declarations** (extracted from source; the module docstring lists none)

`wignerRealCoord`, `wignerRealCoord_def`, `wignerRealCoord_diag`, `wignerRealCoord_of_lt`, `wignerRealCoord_of_gt`, `wignerRealCoord_add`, `wignerRealCoord_sub`, `wignerRealCoord_real_smul`, `hermitianOfRealCoord`, `hermitianOfRealCoord_def`, `hermitianOfRealCoord_diag`, `hermitianOfRealCoord_of_lt`, `hermitianOfRealCoord_of_gt`, `isHermitian_hermitianOfRealCoord`, `wignerRealCoord_hermitianOfRealCoord`, `hermitianOfRealCoord_wignerRealCoord`, `wignerRealCoord_gaussianEnsemble_two`, `abs_wignerRealCoord_le_norm_of_isHermitian`, `norm_hermitianOfRealCoord_le`, `measurable_wignerRealCoord_apply`, `measurable_hermitianOfRealCoord_apply`, `measurable_hermitianOfRealCoord`, `iIndepFun_wignerRealCoord`, `integral_wignerRealCoord_eq_zero`, `integral_sq_wignerRealCoord_offDiag`, `integral_sq_wignerRealCoord_diag_le`, `truncCoord`, `truncCoord_def`, `truncWignerMatrix`, `truncWignerMatrix_def`, `isHermitian_truncWignerMatrix`, `wignerRealCoord_truncWignerMatrix`, `measurable_truncCoord`, `measurable_truncWignerMatrix_apply`, `measurable_truncWignerMatrix`, `iIndepFun_wignerRealCoord_truncWignerMatrix`, `integral_wignerRealCoord_truncWignerMatrix`, `integral_sq_diag_truncWignerMatrix_le`, `IsNormalizedTruncWigner`, `exists_isNormalizedTruncWigner` …

**Literature-linked results**

- *theorem, close match* — Proves existence of normalized truncated Wigner matrices, Weyl operator-norm and eigenvalue truncation tail bounds, uniform coordinate moment bounds, and sub-Gaussian operator-norm concentration along Wigner-GUE interpolations. (57 declarations; Tao & Vu 2011; Tao & Vu 2010; Erdős, Yau & Yin 2012)

**Sources**: [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Bai & Silverstein 2009](https://doi.org/10.1007/978-1-4419-0661-8), *Spectral Analysis of Large Dimensional Random Matrices*; [Tao & Vu 2011](https://doi.org/10.1007/s11511-011-0061-3), *Random matrices: Universality of local eigenvalue statistics*; [Tao & Vu 2010](https://doi.org/10.1007/s00220-010-1044-5), *Random Matrices: Universality of Local Eigenvalue Statistics up to the Edge*; [Erdős, Yau & Yin 2012](https://doi.org/10.1016/j.aim.2011.12.010), *Rigidity of eigenvalues of generalized Wigner matrices*


### Product-Space Representation and Linear Large Deviation Inequalities for Real Wigner Ensembles

`PaperLib.Probability.RandomMatrixUniversality.WignerProductLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/WignerProductLaw.lean) · 23 public theorems · 7 definitions · 908 lines

Under standard Lean axioms, product-space reduction for real symmetric standard Wigner matrices, trigonometric interpolation preserving `IsStandardRealWignerFamily`, and elementary `L^{2q}` linear large deviation inequalities on finite product measures.

**Main declarations**

- `UpperTri`, `upperTriIdx`, `symmMatrixOfUpper`, `isHermitian_symmMatrixOfUpper`, `isRealSymmetric_symmMatrixOfUpper`, `continuous_symmMatrixOfUpper`.
- `IsStandardRealWignerFamily`, `exists_standardRealWignerFamily_of_isStandardWignerMatrix`, `exists_standardRealWignerFamily_goe`, `interpEntryLaw`, `isStandardRealWignerFamily_interp`.
- `measure_pi_map_comp`, `linearLDIConst`, `linearComplexLDIConst`, `integral_pow_two_mul_sum_le_real`, `integral_norm_pow_two_mul_sum_le`.

**Literature-linked results**

- *theorem, close match* — Proves product-measure representations for standard real Wigner and GOE matrices, closure of IsStandardRealWignerFamily under trigonometric interpolation, and real and complex L^{2q} linear large-deviation inequalities. (23 declarations; Erdős, Yau & Yin 2011; Johansson 2001; Tao & Vu 2011)

**Sources**: [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Erdős, Yau & Yin 2011](https://doi.org/10.1007/s00440-011-0390-3), *Bulk universality for generalized Wigner matrices*; [Johansson 2001](https://doi.org/10.1007/s002200000328), *Universality of the Local Spacing Distribution in Certain Ensembles of Hermitian Wigner Matrices*; [Tao & Vu 2011](https://doi.org/10.1007/s11511-011-0061-3), *Random matrices: Universality of local eigenvalue statistics*


### Wigner Upper-Triangular Product Space and Row/Column Operators

`PaperLib.Probability.RandomMatrixUniversality.WignerProductSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/WignerProductSpace.lean) · 46 public theorems · 12 definitions · 760 lines

Represents an `N × N` Hermitian Wigner matrix on its independent upper-triangular product space `UpperIdx N → ℂ`, constructs the row/column conditional expectation `E_i` (`rowColExp`) and fluctuation operator `Q_i = I - E_i` (`rowColFluct`), establishes independence/orthogonality properties, `L^k` contraction bounds, and unconditional measurability of all minor resolvents.

**Main declarations**

- `UpperIdx`, `upperPair`, `hermOfUpper`, `upperProj`, `wignerProdMeasure`, `map_upperProj_eq_wignerProdMeasure`, `wignerProdMeasure_marginal_stats`.
- `rowColPred`, `rowColEquiv`, `rowColInMeasure`, `rowColOutMeasure`, `measurePreserving_rowColEquiv`, `IndepOfRowCol`, `rowColExp`, `rowColFluct`.
- `indepOfRowCol_minorResEntry`, `integral_mul_rowColFluct_eq_zero`, `integral_norm_rowColExp_pow_le`, `integral_norm_rowColFluct_pow_le`, `measurable_minorResEntry_hermOfUpper`.

**Literature-linked results**

- *theorem, close match* — Proves measure-preserving row/column product splittings, independence of deleted-minor resolvents from incident rows/columns, L^p contraction, and orthogonality of row/column fluctuation operators. (46 declarations; Erdős, Knowles, Yau & Yin 2013; Erdős, Yau & Yin 2012)

**Sources**: [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Erdős, Knowles, Yau & Yin 2013](https://doi.org/10.1214/ejp.v18-2473), *The local semicircle law for a general class of random matrices*; [Erdős, Yau & Yin 2012](https://doi.org/10.1016/j.aim.2011.12.010), *Rigidity of eigenvalues of generalized Wigner matrices*


### Measurability, Independence, and High-Moment LDI Bounds for Wigner Resolvents

`PaperLib.Probability.RandomMatrixUniversality.WignerResolventLDI` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMatrixUniversality/WignerResolventLDI.lean) · 34 public theorems · 10 definitions · 1,254 lines

Flags: 1 formalization caveat

Foundations (under standard Lean axioms) for the local semicircle law on asymptotic generalized Wigner matrices:

1. Measurability of `minorResolvent (H ω) T z` and independence of rows/pairs of rows from deleted-minor resolvents via `iIndepFun.indepFun_finset`.
2. Deterministic Schur self-consistent identities, Ward identities, AM-GM rank-one bounds, and upper-half-plane Lipschitz estimates for `resolventTransform (semicircleReal 0 1)`.
3. Self-normalized high-moment LDI tail bounds for single entries, diagonal averages, diagonal Schur fluctuations `diagFluct`, and off-diagonal bilinear forms `offDiagBilinear`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsoUIdx`, `isoUPair`, `iso_upperPair_of_le`, `iso_upperPair_of_lt`, `upperPair_self`, `isHermitian_apply_eq_upperPair`, `measurable_matrix_inv_apply`, `upperDisjointSet`, `upperRowSet`, `upperPair_mem_upperDisjointSet`, `upperPair_mem_upperRowSet`, `disjoint_upperRowSet_upperDisjointSet`, `minorResolventOfUpper`, `measurable_minorResolventOfUpper`, `minorResolvent_eq_minorResolventOfUpper`, `measurable_minorResolvent_of_wigner`, `iIndepFun_diag_of_wigner`, `iIndepFun_col_of_wigner`, `indepFun_col_minorResolvent_of_wigner`, `iIndepFun_two_cols_of_wigner`, `indepFun_two_cols_minorResolvent_of_wigner`, `wignerEntryVar`, `wignerEntryVar_def`, `wignerEntryVar_nonneg`, `wignerEntryVar_symm`, `diagFluct`, `diagFluct_def`, `offDiagBilinear`, `offDiagBilinear_def`, `rankOneError`, `rankOneError_def`, `diagSchurError`, `diagSchurError_def`, `norm_trace_minorResolvent_sub_le_inv_im`, `inv_minorResolvent_self_eq_selfConsistent`, `sum_norm_minorResolvent_col_sq`, `sum_norm_minorResolvent_sq_eq_trace_im_div`, `trace_im_minorResolvent_nonneg`, `norm_rankOneError_le`, `norm_resolventTransform_semicircleReal_sub_le` …

**Literature-linked results**

- *theorem, close match* — Proves measurability and row/two-row independence of Wigner minor resolvents, Ward column-norm identities, cleared-denominator self-consistent equations, and high-probability large-deviation tail bounds. (34 declarations; Erdős, Yau & Yin 2012; Erdős, Knowles, Yau & Yin 2013; Erdős, Schlein & Yau 2008)

**Sources**: [Erdős & Yau 2017](https://doi.org/10.1090/cln/028), *A Dynamical Approach to Random Matrix Theory*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Erdős, Yau & Yin 2012](https://doi.org/10.1016/j.aim.2011.12.010), *Rigidity of eigenvalues of generalized Wigner matrices*; [Erdős, Knowles, Yau & Yin 2013](https://doi.org/10.1214/ejp.v18-2473), *The local semicircle law for a general class of random matrices*; [Erdős, Schlein & Yau 2008](https://doi.org/10.1007/s00220-008-0636-9), *Local Semicircle Law and Complete Delocalization for Wigner Random Matrices*


