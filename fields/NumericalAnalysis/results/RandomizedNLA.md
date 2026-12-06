# Randomized NLA

Area `PaperLib.NumericalAnalysis.RandomizedNLA` of DeepMind's PaperLib: 7 modules, 153 public theorems, 8 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Core/HutchinsonTrace` | 20 | Hutchinson Stochastic Trace Estimation and Hutch++ Variance Reduction |
| `Core/RandomizedSVD` | 12 | Halko–Martinsson–Tropp Randomized SVD and Range-Finder Error Bounds |
| `Core/SubspaceEmbeddingSketching` | 55 | Oblivious Subspace Embeddings, Johnson–Lindenstrauss Sketching, and Sketched Least Squares |
| `NystromColumnIDSketchSVD/RandomizedRangeNystrom` | 44 | Randomized Range-Finder, Generalized Nyström, and Subspace-Embedding Bounds |
| `RandomizedSVDSketch/GaussianRangeFinder` | 5 | Gaussian Range-Finder Expected Frobenius Error Bounds |
| `RandomizedSVDSketch/RandomizedRangeFinder` | 10 | Deterministic Halko–Martinsson–Tropp Range-Finder and Power-Iteration Bounds |
| `RandomizedSVDSketch/RandomizedSketchNystrom` | 7 | PSD Nyström Schur-Complement Error and Oblivious Subspace Embedding Least Squares |

### Hutchinson Stochastic Trace Estimation and Hutch++ Variance Reduction

`PaperLib.NumericalAnalysis.RandomizedNLA.Core.HutchinsonTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RandomizedNLA/Core/HutchinsonTrace.lean) · 20 public theorems · 1 definitions · 817 lines

This module establishes foundational results on stochastic trace estimation under standard Lean axioms, using Mathlib's canonical Frobenius matrix norm (`Matrix.Norms.Frobenius`) and `Matrix.symmPart`:

1. **Frobenius Norm Identities**: trace characterizations, orthogonal invariance, SVD tail identities, and the symmetric-part off-diagonal decomposition for `‖A‖ ^ 2`.
2. **Hutchinson's Stochastic Trace Estimator**: unbiasedness for arbitrary isotropic probes, exact fourth-moment variance formula, Rademacher variance optimality, and exact mean-variance formulas (`hutchinson_rademacher_mean_variance`, `hutchinson_gaussian_mean_variance`).
3. **Hutch++ Variance Reduction**: PSD low-rank Frobenius tail inequality, unbiasedness of `hutchPlusPlusEst`, and `O(1 / (m₂ * k))` variance reduction for PSD matrices.

**Public declarations** (extracted from source; the module docstring lists none)

`frobenius_norm_sq_eq_sum_sq`, `frobenius_norm_sq_eq_trace_transpose_mul`, `frobenius_norm_sq_eq_trace_mul_transpose`, `frobenius_norm_sq_mul_left_of_orthonormal`, `frobenius_norm_sq_mul_right_of_orthonormal`, `frobenius_norm_sq_svd_tail`, `two_mul_frobenius_norm_sq_symmPart_sub_diag`, `hutchinson_unbiased_of_isotropic`, `hutchinsonSampleEst_unbiased_of_isotropic`, `variance_hutchinsonEst_of_indep_fourth_moment`, `variance_hutchinsonEst_ge_rademacher`, `hutchinson_rademacher_mean_variance`, `hutchinson_gaussian_mean_variance`, `exists_psd_lowRank_tail_bound`, `hutchPlusPlusEst`, `hutchPlusPlusEst_def`, `trace_deflation_decomp`, `hutchPlusPlusEst_unbiased_of_isotropic`, `variance_hutchPlusPlusEst_rademacher_le`, `variance_hutchPlusPlusEst_gaussian_le`, `exists_nontrivial_hutchinson_witness`

**Literature-linked results**

- *theorem, exact match* — Unbiasedness and variance formulas for Hutchinson Rademacher/Gaussian trace estimators, Rademacher variance optimality, and Hutch++ variance reduction. (6 declarations; Hutchinson 1990; Roosta-Khorasani & Ascher 2014; Meyer, Musco, Musco & Woodruff 2021)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Vershynin 2018](https://openalex.org/W2787248994), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Meyer, Musco, Musco & Woodruff 2021](https://doi.org/10.1137/1.9781611976496.16), *Hutch++: Optimal Stochastic Trace Estimation*; [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*; [Hutchinson 1990](https://doi.org/10.1080/03610919008812866), *A stochastic estimator of the trace of the influence matrix for Laplacian smoothing splines*; [Roosta-Khorasani & Ascher 2014](https://doi.org/10.1007/s10208-014-9220-1), *Improved Bounds on Sample Size for Implicit Matrix Trace Estimators*


### Halko–Martinsson–Tropp Randomized SVD and Range-Finder Error Bounds

`PaperLib.NumericalAnalysis.RandomizedNLA.Core.RandomizedSVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RandomizedNLA/Core/RandomizedSVD.lean) · 12 public theorems · 1 definitions · 1,265 lines

This module establishes the deterministic and probabilistic foundations of randomized singular value decomposition (Halko–Martinsson–Tropp) under standard Lean axioms, built on Mathlib's canonical Frobenius matrix norm (`Matrix.Norms.Frobenius`) and `Matrix.rangeProjector` / `Matrix.complRangeProjector`:

1. **Projector Contraction Bounds**: Frobenius and spectral-norm contractions for symmetric idempotent projectors and `Matrix.complRangeProjector`.
2. **Deterministic Range-Finder and Power Iteration**: structural error inequalities (`deterministic_rangeFinder_projector_bound`) and power-iteration singular-value gap amplification (`powerIteration_rangeFinder_projector_bound`).
3. **Expected Gaussian Randomized-SVD Error**: inverse chi-squared moments, bilateral Gaussian Frobenius expectations, Gaussian pseudoinverse moments, and the expected Frobenius error bound (`halkoMartinssonTropp_expected_frobenius_error`).

**Public declarations** (extracted from source; the module docstring lists none)

`frobenius_norm_sq_proj_mul_le`, `spectralOpNorm_proj_mul_le`, `frobenius_norm_sq_complRangeProjector_mul_le`, `spectralOpNorm_complRangeProjector_mul_le`, `deterministic_rangeFinder_projector_bound`, `powerIteration_rangeFinder_projector_bound`, `integral_inv_chiSquaredMeasure`, `integral_frobenius_norm_sq_mul_stdGaussianMatrix_mul`, `integral_frobenius_norm_sq_pinv_stdGaussianMatrix`, `halkoMartinssonTropp_expected_frobenius_sq_error`, `halkoMartinssonTropp_expected_frobenius_error`, `exists_nontrivial_hutchinson_and_rsvd_witness`

**Literature-linked results**

- *theorem, exact match* — Deterministic range-finder and power-iteration projector inequalities, Gaussian pseudoinverse expectation, and Halko-Martinsson-Tropp expected Frobenius error bounds. (5 declarations; Halko, Martinsson & Tropp 2011; Martinsson & Tropp 2020)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Halko, Martinsson & Tropp 2011](https://doi.org/10.1137/090771806), *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*; [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*


### Oblivious Subspace Embeddings, Johnson–Lindenstrauss Sketching, and Sketched Least Squares

`PaperLib.NumericalAnalysis.RandomizedNLA.Core.SubspaceEmbeddingSketching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RandomizedNLA/Core/SubspaceEmbeddingSketching.lean) · 55 public theorems · 5 definitions · 1,446 lines

Non-asymptotic theory of `ε`-subspace embeddings, oblivious subspace embeddings (OSEs), sub-Gaussian and Gaussian Johnson–Lindenstrauss (JL) sketching, approximate matrix multiplication (AMM), sketched least squares, and sketch-based preconditioning over `ℝ`:

1. `IsSubspaceEmbedding`, `IsObliviousSubspaceEmbedding`, definitional/simplification APIs, monotonicity in `(ε, δ, V, d)`, closedness/measurability, and `⊥`/`1` specializations.
2. `isSubspaceEmbedding_of_net` (quarter-net sphere lifting), `subgaussianJL_singleVector_prob` (Hanson–Wright row quadratic-form concentration), `subgaussianJL_subspaceEmbedding_prob`, and `gaussianJL_subspaceEmbedding_prob` (`scaledGaussianMatrix`).
3. Singular-value preservation `singVal_mul_orthonormal_mem_Icc_sqrt` and `singVal_mul_orthonormal_mem_Icc` for orthonormal columns `Uᵀ * U = 1`.
4. Polarization and AMM bounds `amm_opNorm_toEuclideanLin_le`, `amm_spectralOpNorm_le`, and `amm_l2OpNorm_le`.
5. Sarlós–Woodruff sketched least-squares bounds `sketchedLeastSquares_sqrt_relError_le`, `sketchedLeastSquares_relError_le`, and `obliviousSketch_leastSquares_prob`.
6. Blendenpik / LSRN preconditioning `preconditioned_norm_sq_bounds`, `preconditioned_singVal_bounds`, `preconditioned_condNumber_sqrt_le`, and `preconditioned_condNumber_le`.
7. Positive and negative non-vacuity and sharpness witnesses for the main results.

**Public declarations** (extracted from source; the module docstring lists none)

`IsSubspaceEmbedding`, `isSubspaceEmbedding_def`, `isSubspaceEmbedding_iff`, `isSubspaceEmbedding_bot`, `isSubspaceEmbedding_one`, `IsSubspaceEmbedding.mono_eps`, `IsSubspaceEmbedding.mono_submodule`, `IsSubspaceEmbedding.mono`, `IsSubspaceEmbedding.le_norm_sq`, `IsSubspaceEmbedding.norm_sq_le`, `IsSubspaceEmbedding.abs_norm_sq_sub_le`, `IsSubspaceEmbedding.eps_nonneg_of_ne_bot`, `IsSubspaceEmbedding.sqrt_mul_norm_le`, `IsSubspaceEmbedding.norm_le_sqrt_mul`, `IsSubspaceEmbedding.eq_zero_of_apply_eq_zero`, `IsSubspaceEmbedding.injOn`, `IsSubspaceEmbedding.finrank_map_eq`, `isClosed_setOf_isSubspaceEmbedding`, `measurableSet_setOf_isSubspaceEmbedding`, `IsObliviousSubspaceEmbedding`, `isObliviousSubspaceEmbedding_def`, `isObliviousSubspaceEmbedding_iff`, `IsObliviousSubspaceEmbedding.mono_dim`, `IsObliviousSubspaceEmbedding.mono_delta`, `IsObliviousSubspaceEmbedding.mono_eps`, `IsObliviousSubspaceEmbedding.mono`, `isObliviousSubspaceEmbedding_zero_dim`, `isObliviousSubspaceEmbedding_dirac_one`, `isSubspaceEmbedding_of_net`, `subgaussianJLRate`, `subgaussianJLRate_def`, `subgaussianJLRate_pos`, `subgaussianJLExpConst`, `subgaussianJLExpConst_def`, `subgaussianJLExpConst_pos`, `subgaussianJL_singleVector_prob`, `subgaussianJL_subspaceEmbedding_prob`, `gaussianJL_subspaceEmbedding_prob`, `singVal_mul_orthonormal_mem_Icc_sqrt`, `singVal_mul_orthonormal_mem_Icc` …

**Literature-linked results**

- *theorem, exact match* — Singular-value and condition-number distortion bounds for subspace-embedding-preconditioned least-squares matrices. (3 declarations; Woodruff 2014; Martinsson & Tropp 2020)

**Sources**: [Vershynin 2018](https://openalex.org/W2787248994), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Woodruff 2014](https://doi.org/10.1561/0400000060), *Sketching as a Tool for Numerical Linear Algebra*; [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*


### Randomized Range-Finder, Generalized Nyström, and Subspace-Embedding Bounds

`PaperLib.NumericalAnalysis.RandomizedNLA.NystromColumnIDSketchSVD.RandomizedRangeNystrom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RandomizedNLA/NystromColumnIDSketchSVD/RandomizedRangeNystrom.lean) · 44 public theorems · 1 definitions · 1,170 lines

Deterministic randomized NLA error bounds proved under standard Lean axioms in `namespace NumericalAnalysis.SchwarzFilterHalko`, reusing canonical `PaperLib` carriers (`Matrix.sketchNystromApprox`, `Matrix.nystromApprox`, `Matrix.IsSubspaceEmbedding`):

1. **Range-finder**: `rangeComplProj`, `halkoMartinssonTropp_deterministicRangeErr` (Frobenius & spectral) and `halkoMartinssonTropp_powerIteration_damping`.
2. **Generalized PSD Nyström & CUR**: Loewner bounds and Schur trace error factorizations on `Matrix.sketchNystromApprox`, `generalizedNystrom_psdSchurApprox_traceBound`, and coordinate `Matrix.nystromApprox` Loewner and rank-recovery bridges.
3. **Subspace embeddings & sketched least squares**: `subspaceEmbedding_sketchedLeastSquares_eps` (`√((1+ε)/(1-ε))`, `(1+ε)/(1-ε)`, `sInf`) and `subspaceEmbedding_pinv_sketchedLeastSquares_eps` on `Matrix.IsSubspaceEmbedding`.
4. **Concrete positive and negative witnesses** for all three frameworks.

**Public declarations** (extracted from source; the module docstring lists none)

`rangeComplProj`, `rangeComplProj_def`, `rangeComplProj_apply`, `rangeComplProj_zero`, `rangeComplProj_transpose`, `rangeComplProj_isSymm`, `rangeComplProj_isHermitian`, `rangeComplProj_mul_self_eq_zero`, `rangeComplProj_mul_rangeComplProj`, `rangeComplProj_posSemidef`, `rangeComplProj_mul_sub_mul_left`, `frobenius_norm_sq_eq_trace_transpose_mul_self`, `spectralOpNorm_transpose`, `frobenius_norm_sq_add_compl_of_symm_idemp`, `frobenius_norm_sq_proj_mul_le`, `spectralOpNorm_proj_mul_le`, `frobenius_norm_sq_rangeComplProj_mul_le`, `spectralOpNorm_rangeComplProj_mul_le`, `halkoMartinssonTropp_deterministicRangeErr`, `tail_powerIteration_damping`, `halkoMartinssonTropp_powerIteration_damping`, `sketchNystromApprox_self_eq_transpose`, `sketchNystromApprox_self_posSemidef`, `sketchNystromApprox_self_block_posSemidef`, `sketchNystromApprox_self_sub_posSemidef`, `sketchNystromApprox_self_loewner_le`, `sketchNystromApprox_self_trace_bounds`, `sketchNystromApprox_self_sub_eq_factor`, `sketchNystromApprox_self_sub_trace_eq_factor`, `sketchNystromApprox_self_sub_eq_sqrt`, `sketchNystromApprox_self_sub_trace_eq_sqrt`, `generalizedNystrom_psdSchurApprox_traceBound_of_factor`, `generalizedNystrom_psdSchurApprox_traceBound`, `sketchNystromApprox_submatrix_one_eq_nystromApprox`, `nystromApprox_loewner_and_trace_of_posSemidef`, `nystromApprox_sub_trace_eq_zero_of_rank_eq`, `subspaceEmbedding_sketchedLeastSquares_eps`, `pinv_mul_toEuclideanLin_isSketchedMinimizer`, `subspaceEmbedding_pinv_sketchedLeastSquares_eps`, `halkoMartinssonTropp_rangeFinder_positive_witness` …

**Literature-linked results**

- *theorem, exact match* — Loewner-order and trace bounds for PSD Nystrom approximation, exact recovery when rank matches, and (1 + epsilon)-relative error for sketched least squares. (4 declarations; Gittens & Mahoney 2013; Tropp, Yurtsever, Udell & Cevher 2017; Woodruff 2014)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Halko, Martinsson & Tropp 2011](https://doi.org/10.1137/090771806), *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*; [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*; [Gittens & Mahoney 2013](https://doi.org/10.48550/arxiv.1303.1849), *Revisiting the Nystrom Method for Improved Large-Scale Machine Learning*; [Tropp, Yurtsever, Udell & Cevher 2017](https://doi.org/10.48550/arxiv.1706.05736), *Fixed-Rank Approximation of a Positive-Semidefinite Matrix from Streaming Data*; [Woodruff 2014](https://doi.org/10.1561/0400000060), *Sketching as a Tool for Numerical Linear Algebra*


### Gaussian Range-Finder Expected Frobenius Error Bounds

`PaperLib.NumericalAnalysis.RandomizedNLA.RandomizedSVDSketch.GaussianRangeFinder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RandomizedNLA/RandomizedSVDSketch/GaussianRangeFinder.lean) · 5 public theorems · 0 definitions · 1,059 lines

This module establishes expected squared Frobenius norm bounds for Moore–Penrose pseudoinverses of standard Gaussian rectangular matrices and the resulting expected Frobenius error bounds for randomized Gaussian range finders, proved unconditionally under standard Lean axioms:

1. **Gaussian Bilinear Second Moment**: for `G ~ N(0, 1)^{r × l}` and deterministic `S, T`, `𝔼[‖S * G * T‖_F²] = ‖S‖_F² * ‖T‖_F²`.
2. **Gaussian Pseudoinverse Second Moment**: for `G ~ N(0, 1)^{k × (k + p)}` with `p ≥ 2`, `𝔼[‖G⁺‖_F²] = k / (p - 1)`.
3. **Gaussian Range-Finder Expected Squared Frobenius Error**: for `A ∈ ℝ^{m × n}`, target rank `k`, oversampling `p ≥ 2`, and `Ω ~ N(0, 1)^{n × (k + p)}`, `𝔼[‖(1 - (A * Ω) * (A * Ω).pinv) * A‖_F²] ≤ (1 + k / (p - 1)) * ∑_{j ≥ k} σ_j(A)²`.
4. **Gaussian Range-Finder Expected Frobenius Error**: by Jensen's inequality, `𝔼[‖(1 - (A * Ω) * (A * Ω).pinv) * A‖_F] ≤ √(1 + k / (p - 1)) * (∑_{j ≥ k} σ_j(A)²)^{1/2}`.

**Main results**

- `PaperLib.NumericalAnalysis.RandomizedNLA.integral_frobenius_norm_sq_mul_stdGaussianMatrix_mul`: integrability and exact expectation `‖S‖ ^ 2 * ‖T‖ ^ 2` of `‖S * G * T‖ ^ 2` under `stdGaussianMatrix r l` (HMT Proposition 10.1).
- `PaperLib.NumericalAnalysis.RandomizedNLA.ae_isUnit_mul_transpose_stdGaussianMatrix`: almost-sure invertibility of the Gram matrix `G * Gᵀ` for `G ~ N(0, 1)^{k × l}` with `k ≤ l`.
- `PaperLib.NumericalAnalysis.RandomizedNLA.integral_frobenius_norm_sq_pinv_stdGaussianMatrix`: integrability and exact expectation `k / (p - 1)` of `‖G.pinv‖ ^ 2` under `stdGaussianMatrix k (k + p)` for `2 ≤ p`.
- `PaperLib.NumericalAnalysis.RandomizedNLA.gaussianRangeFinder_expectedFrobenius_sq_bound`: expected squared Frobenius error bound for the Gaussian range finder `Y = A * Ω`.
- `PaperLib.NumericalAnalysis.RandomizedNLA.gaussianRangeFinder_expectedFrobenius_bound`: expected Frobenius error bound for the Gaussian range finder `Y = A * Ω`.

**Sources**: [Halko, Martinsson & Tropp 2011](https://doi.org/10.1137/090771806), *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*


### Deterministic Halko–Martinsson–Tropp Range-Finder and Power-Iteration Bounds

`PaperLib.NumericalAnalysis.RandomizedNLA.RandomizedSVDSketch.RandomizedRangeFinder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RandomizedNLA/RandomizedSVDSketch/RandomizedRangeFinder.lean) · 10 public theorems · 0 definitions · 963 lines

This module develops deterministic foundations for randomized low-rank matrix range-finding and subspace power iteration under standard Lean axioms, built on Mathlib's Frobenius norm (`Matrix.Norms.Frobenius`), ordered singular values (`Matrix.OrderedSVD`), and Moore–Penrose pseudoinverses (`Matrix.pinv`) with orthogonal range projectors `Y * Y.pinv`:

1. **Orthogonal Projector Norm Contractions**: Frobenius and spectral-norm contraction bounds for general symmetric idempotent projectors and `Y * Y.pinv` / `1 - Y * Y.pinv`.
2. **Halko–Martinsson–Tropp Deterministic Range-Finder Master Bound**: structural residual error inequalities `hmtDeterministic_rangeFinder_projector_bound` and `hmtDeterministic_rangeFinder_errorBound` in both Frobenius and spectral norms.
3. **Power-Iteration Spectral-Gap Amplification**: `powerIteration_randomizedSVD_spectralDecay`, establishing both squared `(σ_k / σ_{k - 1}) ^ (4 * q)` and non-squared `(σ_k / σ_{k - 1}) ^ (2 * q)` error bounds for `B = (A * Aᵀ) ^ q * A` in Frobenius and spectral norms.

**Public declarations** (extracted from source; the module docstring lists none)

`frobenius_norm_sq_proj_mul_le`, `spectralOpNorm_proj_mul_le`, `frobenius_norm_sq_rangeProj_mul_le`, `frobenius_norm_sq_one_sub_rangeProj_mul_le`, `frobenius_norm_one_sub_rangeProj_mul_le`, `spectralOpNorm_rangeProj_mul_le`, `spectralOpNorm_one_sub_rangeProj_mul_le`, `hmtDeterministic_rangeFinder_projector_bound`, `hmtDeterministic_rangeFinder_errorBound`, `powerIteration_randomizedSVD_spectralDecay`

**Literature-linked results**

- *theorem, exact match* — Deterministic Frobenius and spectral-norm range-finder error bounds and power-iteration singular-value decay inequality. (3 declarations; Halko, Martinsson & Tropp 2011; Martinsson & Tropp 2020)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Halko, Martinsson & Tropp 2011](https://doi.org/10.1137/090771806), *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*; [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*


### PSD Nyström Schur-Complement Error and Oblivious Subspace Embedding Least Squares

`PaperLib.NumericalAnalysis.RandomizedNLA.RandomizedSVDSketch.RandomizedSketchNystrom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RandomizedNLA/RandomizedSVDSketch/RandomizedSketchNystrom.lean) · 7 public theorems · 0 definitions · 572 lines

This module establishes structural positive-semidefinite (PSD) Nyström approximation results, Schur-complement residual identities, and oblivious subspace embedding least-squares guarantees under standard Lean axioms, reusing canonical `Matrix.sketchNystromApprox` and Moore–Penrose orthogonal range projectors `Y * Y.pinv`.

**Main results**

- `PaperLib.NumericalAnalysis.RandomizedNLA.sketchNystromApprox_isSymm`: symmetry preservation for `Matrix.sketchNystromApprox S (A * S)` when `A` is symmetric.
- `PaperLib.NumericalAnalysis.RandomizedNLA.sketchNystromApprox_eq_sqrt_mul_rangeProj`: square-root orthogonal-projector factorization `A^{1/2} P_{A^{1/2} S} A^{1/2}` for PSD `A`.
- `PaperLib.NumericalAnalysis.RandomizedNLA.sub_sketchNystromApprox_eq_sqrt_mul_one_sub_rangeProj`: square-root factorization of the Nyström residual `A - Matrix.sketchNystromApprox S (A * S)`.
- `PaperLib.NumericalAnalysis.RandomizedNLA.nystromPSD_lowRank_schurError`: Loewner sandwich `0 ≤ Matrix.sketchNystromApprox S (A * S) ≤ A`, unconditional column interpolation, and exact Schur-complement identity whenever `(Sᵀ * A * S).PosDef`.
- `PaperLib.NumericalAnalysis.RandomizedNLA.nystromPSD_blockPartition_schurComplement`: equivalence between coordinate-column Nyström elimination and the classical block Schur complement.
- `PaperLib.NumericalAnalysis.RandomizedNLA.obliviousSubspaceEmbedding_leastSquares_approx`: high-probability `(1 ± ε)` residual preservation and relative-error least-squares guarantee for oblivious subspace embeddings.
- `PaperLib.NumericalAnalysis.RandomizedNLA.subspaceEmbedding_leastSquares_approx`: deterministic squared-norm subspace embedding least-squares approximation bound.

**Literature-linked results**

- *theorem, exact match* — Exact square-root projector representation and Schur-complement error identity for PSD Nystrom approximations, plus OSE least-squares approximation. (4 declarations; Gittens & Mahoney 2013; Carlson 1986; Woodruff 2014)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Gittens & Mahoney 2013](https://doi.org/10.48550/arxiv.1303.1849), *Revisiting the Nystrom Method for Improved Large-Scale Machine Learning*; [Carlson 1986](https://doi.org/10.1016/0024-3795(86)90127-8), *What are Schur complements, anyway?*; [Woodruff 2014](https://doi.org/10.1561/0400000060), *Sketching as a Tool for Numerical Linear Algebra*


