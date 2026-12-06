# Matrix Completion

Area `PaperLib.Optimization.MatrixCompletion` of DeepMind's PaperLib: 3 modules, 107 public theorems, 17 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 79 | Nuclear-Norm Matrix Completion: Polar Invariants, Ensembles, and Dual Certificates |
| `CandesRecht` | 8 | Candès–Recht Probabilistic Exact Matrix Completion Theorem and Corollaries |
| `SingularValueProx` | 20 | Generalized Singular Value Thresholding and Spectral Proximal Operators |

### Nuclear-Norm Matrix Completion: Polar Invariants, Ensembles, and Dual Certificates

`PaperLib.Optimization.MatrixCompletion.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MatrixCompletion/Basic.lean) · 79 public theorems · 12 definitions · 1,259 lines

Standard Lean axioms for low-rank matrix completion via nuclear-norm convex relaxation (`Matrix.IsNuclearCompletionMinimizer`): positive compact SVDs (`Matrix.IsPosCompactSVD`), uniqueness of row/column projectors and the polar partial isometry `U * Vᵀ`, Candès–Recht subspace and joint coherence (`HasSubspaceCoherence`, `HasJointCoherence`) with sharp universal bounds and Cauchy–Schwarz reduction, uniform fixed-size entry sampling (`uniformSampleMeasure`), `O(N)`-invariant Stiefel Haar probability measures (`stiefelHaarProb`), Borel measurability of unique recovery, deterministic dual-certificate optimality and strict uniqueness, and unconditional base-case and hypothesis-sharpness counterexamples.

**Main declarations**

- **Completion & polar factor**: `AgreesOnMask`, `IsNuclearCompletionMinimizer`, `IsPosCompactSVD`, `isPosCompactSVD_iff_sum_vecMulVec`, `exists_isPosCompactSVD`, `IsPosCompactSVD.rank_eq`, `IsPosCompactSVD.inner_dim_eq`, `IsPosCompactSVD.col_proj_eq`, `IsPosCompactSVD.row_proj_eq`, `IsPosCompactSVD.polar_eq`, `IsPosCompactSVD.sum_sq_polar_eq`, `IsPosCompactSVD.opNorm_polar_le_one`, `IsPosCompactSVD.opNorm_polar_eq_one`.
- **Coherence (A0) & (A1)**: `HasSubspaceCoherence`, `HasJointCoherence`, `IsPosCompactSVD.hasSubspaceCoherence_iff`, `IsPosCompactSVD.hasJointCoherence_iff`, `HasSubspaceCoherence.hasJointCoherence_mul_sqrt`, `HasSubspaceCoherence.one_le`, `HasJointCoherence.one_le`, `hasSubspaceCoherence_max_div_rank`, `hasJointCoherence_sqrt_mul_div_rank`, `hasSubspaceCoherence_single_one_iff`, `hasJointCoherence_single_one_iff`.
- **Ensembles & measurability**: `uniformSampleSet`, `uniformSampleMeasure`, `uniformSampleMeasure_real_mem`, `uniformSampleMeasure_real_notMem`, `orthogonalHaarProb`, `stiefelProj`, `stiefelHaarProb`, `stiefelHaarProb_orthonormalCols`, `map_mul_left_stiefelHaarProb`, `randomOrthogonalMeasure`, `stiefelHaarProb_prod_rank_eq`, `measurableSet_uniqueNuclearCompletionMinimizer`, `measurableSet_randomOrthogonalRecoveryEvent`.
- **Dual certificates**: `IsCompletionDualCert`, `isNuclearCompletionMinimizer_of_dualCert`, `nuclearNorm_lt_of_strictDualCert`, `isNuclearCompletionMinimizer_iff_eq_of_strictDualCert`.
- **Base cases & sharpness**: `isNuclearCompletionMinimizer_zero_iff`, `uniformSampleMeasure_real_unique_zero`, `randomOrthogonalMeasure_real_unique_zero`, `uniformSampleMeasure_real_unique_full`, `rank_single_one`, `isNuclearCompletionMinimizer_single_one_iff_of_notMem`, `isNuclearCompletionMinimizer_single_one_iff_of_mem`, `uniformSampleMeasure_real_minimizer_single_one`, `uniformSampleMeasure_real_unique_single_one`, `not_exists_coherence_free_completion_bound`, `uniformSampleMeasure_real_minimizer_zero_samples_of_ne_zero`, `uniformSampleMeasure_real_unique_zero_of_zero_samples`, `hadamardRankOneCoherence_fin_two`.

**Literature-linked results**

- *theorem, close match* — Proves uniqueness of polar partial isometries U V^T, coherence bounds >= 1, probability-measure properties of uniform mask and Haar Stiefel ensembles, sufficiency of strict dual certificates for unique nuclear-norm recovery, and coherence necessity. (79 declarations; Candès & Recht 2009)

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Candès & Recht 2009](https://doi.org/10.1007/s10208-009-9045-5), *Exact Matrix Completion via Convex Optimization*


### Candès–Recht Probabilistic Exact Matrix Completion Theorem and Corollaries

`PaperLib.Optimization.MatrixCompletion.CandesRecht` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MatrixCompletion/CandesRecht.lean) · 8 public theorems · 3 definitions · 1,219 lines

Proves the foundational probabilistic nuclear-norm matrix completion theorem on the uniform fixed-size sampling measure (`Matrix.uniformSampleMeasure`) developed in `PaperLib.Optimization.MatrixCompletion.Basic` unconditionally under standard Lean axioms via Gross's golfing scheme (`PaperLib.Optimization.Conic.MatrixCompletion.GolfingScheme`), proves high-probability subspace and joint coherence of the Stiefel Haar Random Orthogonal Model (`Matrix.stiefelHaarProb_prod_hasCoherence`), and derives the Random Orthogonal Model completion theorem and accompanying corollaries:

1. **Incoherent matrix completion (`Matrix.candes_recht_incoherent_matrix_completion`)**: under Candès–Recht subspace coherence `(A0)` (`HasSubspaceCoherence r μ₀`) and joint coherence `(A1)` (`HasJointCoherence r μ₁`), `m ≥ C max(μ₀, μ₁²) n r (log n)²` uniformly sampled entries recover `M` uniquely via nuclear-norm minimization with probability at least `1 - c n⁻³` (Candès–Recht 2009, Thms. 1.2–1.3; Candès–Tao 2010, Thm. 1.2; Gross 2011; Recht 2011, Thm. 2).
2. **Stiefel Haar coherence concentration (`Matrix.stiefelHaarProb_prod_hasCoherence`, under standard Lean axioms)**: independent Stiefel Haar frames `(U, V)` satisfy `(A0)` and `(A1)` with parameter `80 log n` simultaneously with probability at least `1 - 7 n⁻³` (Candès–Recht 2009, Lemma 2.2).
3. **Corollaries (under standard Lean axioms, derived from `Matrix.candes_recht_incoherent_matrix_completion`)**:
- `Matrix.candes_recht_random_orthogonal_matrix_completion`: for independent Stiefel Haar frames `(U, V)` and positive singular values `σ`, `m ≥ C n^{5/4} r log n` (and `m ≥ C n^{6/5} r log n` when `r ≤ n^{1/5}`) uniformly sampled entries recover `U * diagonal σ * Vᵀ` uniquely with probability at least `1 - c n⁻³` (Candès–Recht 2009, Thm. 1.1).
- `Matrix.candes_recht_subspace_coherence_matrix_completion`: subspace-only `(A0)` sufficiency at `m ≥ C μ₀² n r² (log n)²` via Cauchy–Schwarz (`HasSubspaceCoherence.hasJointCoherence_mul_sqrt`).
- `Matrix.candes_recht_incoherent_matrix_completion_rpow`: Candès–Recht polynomial-exponent `n^{6/5} r log n` and `n^{5/4} r log n` incoherent bounds across all `n₁, n₂ ≥ 1`.
- `Matrix.candes_recht_random_orthogonal_vecMulVec`: rank-one outer-product synthesis form `∑ k : Fin r, σ k • vecMulVec (U · k) (V · k)` of the Random Orthogonal Model theorem.
- `Matrix.candes_recht_random_orthogonal_probSpace`: pushforward transfer of the Random Orthogonal Model theorem to arbitrary probability spaces carrying mutually independent random variables `(U, V, Ω)` via `measurableSet_randomOrthogonalRecoveryEvent`.

**Main declarations**

- Main theorem: `Matrix.candes_recht_incoherent_matrix_completion`.
- Unconditional coherence concentration and existence (under standard Lean axioms): `Matrix.stiefelHaarProb_prod_hasCoherence`, `Matrix.exists_hasCoherence_log`.
- Corollaries: `Matrix.candes_recht_random_orthogonal_matrix_completion`, `Matrix.candes_recht_subspace_coherence_matrix_completion`, `Matrix.candes_recht_incoherent_matrix_completion_rpow`, `Matrix.candes_recht_random_orthogonal_vecMulVec`, `Matrix.candes_recht_random_orthogonal_probSpace`.

**Literature-linked results**

- *theorem, exact match* — Proved unconditionally under standard Lean axioms via Gross's golfing scheme and finite-space Matrix Bernstein: an incoherent rank-r n_1 x n_2 matrix is the unique nuclear-norm completion minimizer from m >= C max(mu_0, mu_1^2) n r (log n)^2 uniformly sampled entries with probability at least 1 - c n^{-3}. (1 declaration; Candès & Recht 2009)
- *theorem, close match* — Derives subspace-only O(mu_0^2 n r^2 (log n)^2) exact completion corollaries and rpow probability reformulations. (2 declarations; Candès & Tao 2010)
- *theorem, close match* — Proves high-probability Stiefel Haar coherence bounds and derives exact nuclear-norm matrix completion for the random orthogonal model. (5 declarations; Recht 2011)

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Candès & Recht 2009](https://doi.org/10.1007/s10208-009-9045-5), *Exact Matrix Completion via Convex Optimization*; [Candès & Tao 2010](https://doi.org/10.1109/tit.2010.2044061), *The Power of Convex Relaxation: Near-Optimal Matrix Completion*; [Recht 2011](https://doi.org/10.5555/1953048.2185803), *A Simpler Approach to Matrix Completion*


### Generalized Singular Value Thresholding and Spectral Proximal Operators

`PaperLib.Optimization.MatrixCompletion.SingularValueProx` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MatrixCompletion/SingularValueProx.lean) · 20 public theorems · 2 definitions · 489 lines

This module develops generalized spectral sums (`Matrix.spectralSum`), generalized singular value thresholding (`Matrix.spectralThreshold`), Parseval–Frobenius error identities, and global optimality theorems for spectrally regularized matrix proximal problems under standard Lean axioms.

**Main declarations**

- `Matrix.spectralSum`, `Matrix.spectralSum_def`, `Matrix.spectralSum_apply`, `Matrix.spectralSum_zero`, `Matrix.spectralSum_id_eq_nuclearNorm`, `Matrix.spectralSum_nonneg`, `Matrix.spectralSum_mono`, `Matrix.spectralSum_transpose`: spectral sum `∑ i : Fin (min n m), φ (σᵢ(M))`, its nuclear-norm specialization at `φ = id`, nonnegativity, monotonicity, and transposition invariance.
- `Matrix.spectralThreshold`, `Matrix.spectralThreshold_def`, `Matrix.spectralThreshold_eq_mul`, `Matrix.spectralThreshold_apply`, `Matrix.spectralThreshold_eq_sum_vecMulVec`: generalized singular value thresholding operator `D.U * Matrix.diagonal p * D.Vᵀ` and rank-one expansion.
- `Matrix.frobenius_norm_sq_orthonormal_mul_diagonal_mul_transpose`, `Matrix.frobenius_norm_sq_sub_spectralThreshold`: Parseval–Frobenius identity for orthonormal factors and exact squared Frobenius error `‖A - spectralThreshold D p‖_F ^ 2 = ∑ i, (D.s i - p i) ^ 2`.
- `Matrix.isOrderedThinSVD_spectralThreshold`, `Matrix.spectralSum_spectralThreshold`: preservation of `CompactSVD.IsOrderedThinSVD` and exact spectral sum evaluation under nonnegative nonincreasing thresholding profiles.
- `Matrix.isMinOn_spectralSum_add_half_frobenius_sq`, `Matrix.isMinOn_spectralSum_add_half_frobenius_sq_of_monotone`, `Matrix.isMinOn_nuclearNorm_add_half_frobenius_sq`: global proximal optimality for GSVT, monotone scalar proximal maps, and nuclear-norm soft-thresholding.
- `Matrix.gsvt_diagonal_witness_fin_two`, `Matrix.not_isOrderedThinSVD_spectralThreshold_of_not_antitone`: explicit `Fin 2` non-vacuity, strict objective improvement, and `Antitone`-sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Frobenius-norm Parseval identities and exact global optimality of singular value soft-thresholding for nuclear-norm proximal minimization. (16 declarations; Cai, Candès & Shen 2010)
- *theorem, close match* — Establishes global optimality of generalized singular value thresholding for arbitrary monotone spectral penalties, together with order-preservation witnesses. (4 declarations; Lu, Zhu, Xu et al. 2015)

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Cai, Candès & Shen 2010](https://doi.org/10.1137/080738970), *A Singular Value Thresholding Algorithm for Matrix Completion*; [Lu, Zhu, Xu et al. 2015](https://doi.org/10.1609/aaai.v29i1.9464), *Generalized Singular Value Thresholding*


