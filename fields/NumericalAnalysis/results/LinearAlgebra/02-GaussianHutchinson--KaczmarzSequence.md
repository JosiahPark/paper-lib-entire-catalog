# Linear Algebra — GaussianHutchinson – KaczmarzSequence

Area `PaperLib.NumericalAnalysis.LinearAlgebra` of DeepMind's PaperLib: 363 modules, 17,073 public theorems, 2,651 definitions. This file is part 2 of 6 (45 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GaussianHutchinson` | 15 | Symmetric Frobenius and Positive Semidefinite Gaussian Hutchinson Concentration |
| `GaussianRangeFinder` | 11 | Gaussian Randomized Range-Finder Rank, Expectation, and Split Tail Bounds |
| `GeneralizedApprox` | 33 | Generalized Matrix Approximation, Exact-Rank SVD Factorizations, and Composed Sketching |
| `GeneralizedLeastSquares` | 34 | Generalized Linear Least Squares and the Joint Gram Range Operator |
| `GeneralizedNystrom` | 33 | Generalized Nyström Approximation, Best-Approximation CUR, and Leave-Right-Out Formulas |
| `GeneralizedSplitting` | 74 | Banded Generalized Splittings, Diagonal-Dominant Contraction, and Generalized Ostrowski–Reich |
| `GohbergSemencul` | 80 | Toeplitz Persymmetry, the Gohberg--Semencul Formula, and Norm Stability |
| `GraphBandedInverse` | 55 | Graph-Induced Matrix Bandwidth and Off-Diagonal Decay of Matrix Inverses |
| `HODLR/ClusterTree` | 52 | Binary Cluster Trees and Hierarchical Matrix Tessellations |
| `HODLR/Decomposition` | 18 | HODLR Matrix Decomposition and Algebraic Rank Characterization |
| `HSSMatrix` | 103 | Hierarchically Semiseparable and Block-Quasiseparable Matrices |
| `HankelSingularValues/Decay` | 22 | Beckermann–Townsend Exponential Singular-Value Decay for Hankel Matrices |
| `HankelSingularValues/Lifting` | 37 | Finite Hankel Lifting Space and Uniform Anti-Diagonal Projection |
| `HankelSingularValues/Quadrature` | 37 | Finite Gauss–Jacobi Moment Factorization and Two-Half-Line Splitting for Hankel Matrices |
| `HankelSingularValues/SkewShift` | 22 | Skew-Circulant Sylvester Displacement, Unitary Diagonalization, and ADI Spectral Separation |
| `HankelSingularValues/VandermondeDecay` | 4 | Exponential Singular-Value Decay for Unit-Interval Weighted Vandermonde Matrices |
| `HankelStructure` | 86 | Vectorization, Structure Matrix, and Kronecker Action for Hankel Matrices |
| `HermitianInverseDecay` | 3 | Exponential Entry Decay for Inverses of Positive Definite Graph-Structured Matrices |
| `HessenbergCompression` | 28 | Row-Vector-Aware Hessenberg Compression and Locked Arnoldi Compression |
| `HessianConditioning` | 26 | Spectral Conditioning, Weyl Extremal Bounds, and Hessian Condition Numbers |
| `HierarchicalMatrix` | 50 | Hierarchical $\mathcal{H}^2$ Matrices, Block Cluster Bases, and Coarse-Grid Reductions |
| `HierarchicalTucker/BinaryPartitionTree` | 108 | Hierarchical Tucker Dimension Trees, Subset Matricizations, and HT-HOSVD Truncation |
| `HierarchicalTucker/DimTree` | 80 | Hierarchical Tucker Dimension Trees, Basis Trees, and Layer Factorization |
| `HierarchicalTucker/DimensionTree` | 15 | Hierarchical Tucker Dimension Trees |
| `HierarchicalTucker/ErrorBound` | 15 | Constructive Leaves-to-Root Hierarchical Tucker SVD Error Bounds |
| `HierarchicalTucker/FrobTruncatedSVD` | 36 | Frobenius Error-Truncated SVD, Orthogonal Expansion, and Row Zero-Padding |
| `HierarchicalTucker/HSVD` | 23 | Hierarchical Tucker Matricization and Hierarchical SVD Truncation |
| `HierarchicalTucker/LayerResiduals` | 21 | Multi-Mode Pythagorean Inequality and HT Layerwise Telescoping Residual Bounds |
| `Householder` | 74 | Householder Reflections, Givens Rotations, and Unitary Hessenberg–QR Reduction |
| `HouseholderComplement` | 102 | Factored Householder Orthogonal Complements and Matrix-Free Subspace Actions |
| `HutchPP` | 33 | Variance-Reduced Stochastic Trace Estimation (`Hutch++`) |
| `InPlaceLU` | 48 | In-Place Permutations and Transpose-LU Matrix-Vector Multiplication |
| `IncompleteCholesky` | 50 | Sparse Incomplete Cholesky Factorizations and Manteuffel's Shift Theorem |
| `IncrementalSVD` | 86 | Right-Multiplied, Incremental Block-Column, and Re-Orthogonalized Compact SVDs |
| `IndefinitePencil/Basic` | 25 | Indefinite Matrix Pencils, Normalized Signature Diagonalization, and Trace Minimization |
| `IndefinitePencil/HyperbolicCS` | 7 | Hyperbolic CS Decomposition, Kantorovich Inequality, and Dimension-2 Witnesses |
| `InfiniteBanded` | 117 | Infinite Banded Matrices, Polynomial Calculus, and Triangular Inverses |
| `InterpolativeDecomposition` | 35 | Matrix Interpolative Decompositions and Singular-Value Error Bounds |
| `InterpolativeDecompositionExt` | 29 | Matrix Interpolative Decomposition and Skeleton Submatrix Transfer |
| `IterativeRefinement` | 74 | Stationary and Mixed-Precision Iterative Refinement for Linear Systems |
| `IterativeRefinement/AugmentedSaddle` | 75 | Augmented Least-Squares Saddle Systems, Block $LDL^T$ QR Solvers, and Björck Perturbation |
| `IterativeRefinement/LeastSquaresPerturbation` | 58 | Rectangular Conditioning, Perturbed QR Factors, and Least-Squares Perturbation |
| `Kaczmarz` | 77 | Kaczmarz Row-Action, Matrix-Weighted, and Block Affine Projections |
| `KaczmarzSequence/Basic` | 53 | Kaczmarz Update Sequences, Convex Relaxation, and Spanning Randomized Kaczmarz |
| `KaczmarzSequence/Contraction` | 4 | Uniform Subspace Contraction for Kaczmarz Update Sequences |

### Symmetric Frobenius and Positive Semidefinite Gaussian Hutchinson Concentration

`PaperLib.NumericalAnalysis.LinearAlgebra.GaussianHutchinson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/GaussianHutchinson.lean) · 15 public theorems · 0 definitions · 903 lines

Sharp sub-gamma and Weierstrass MGF concentration inequalities for Gaussian quadratic forms and multi-sample Gaussian Hutchinson stochastic trace estimation (`ProbabilityTheory.hutchinsonSampleEst`) on real symmetric and positive semidefinite matrices:

1. **Frobenius–spectral–trace bridges**: squared Frobenius norm identity `‖A‖_F ^ 2 = (Aᵀ * A).trace`, operator-to-Frobenius bound `‖A‖_2 ≤ ‖A‖_F`, positive semidefinite Frobenius-to-trace inequality `‖A‖_F ≤ A.trace`, and Kronecker quadratic-form identity `‖D₂ * G * W‖_F ^ 2 = ⟪vec(G), ((D₂ᵀ * D₂) ⊗ₖ (W * Wᵀ)) vec(G)⟫`.
2. **Symmetric Gaussian Hutchinson concentration**: two-sided sub-gamma MGF bounds from `GaussianQuadraticForm` summed across `m` independent standard Gaussian probe vectors yield the sharp deviation quantile `2 * ‖A‖_F * √(u / m) + 2 * ‖A‖_2 * (u / m)` with failure probability at most `2 * exp (-u)`, together with high-probability Frobenius error bounds.
3. **Positive semidefinite relative-error sample complexity**: `(ε, δ)` relative trace approximation for all real positive semidefinite matrices at `m ≥ 20 * log(2 / δ) / ε ^ 2` when `0 < ε ≤ 5`, and unconditionally for all `ε > 0` at `m ≥ max (20 / ε ^ 2) (8 / ε) * log(2 / δ)`.
4. **Weierstrass MGF and Kronecker Gaussian quadratic-form tails**: trace-only Weierstrass MGF concentration `P(⟪x, M x⟫ > 5 s² M.trace) ≤ exp (-s²)` for `s ≥ 1` and Kronecker diagonal sub-gamma upper tails used in randomized range finding.

**Main declarations**

- `Matrix.frobenius_norm_sq_eq_trace_transpose_mul_self`, `Matrix.l2_opNorm_le_frobenius`, `Matrix.PosSemidef.frobenius_norm_le_trace`, `Matrix.frobenius_norm_sq_mul_mul_eq_kronecker_quadForm`, `Matrix.posSemidef_diagonal_kronecker`.
- `ProbabilityTheory.measureReal_abs_hutchinsonSampleEst_sub_trace_gt_le_gaussian_symm`, `ProbabilityTheory.measureReal_abs_hutchinsonSampleEst_sub_trace_ge_le_gaussian_symm`, `ProbabilityTheory.measureReal_abs_hutchinsonSampleEst_sub_trace_le_ge_gaussian_symm`, `ProbabilityTheory.measureReal_abs_hutchinsonSampleEst_sub_trace_le_ge_gaussian_frobenius`.
- `ProbabilityTheory.measureReal_abs_hutchinsonSampleEst_sub_trace_le_ge_gaussian_posSemidef`, `ProbabilityTheory.measureReal_abs_hutchinsonSampleEst_sub_trace_lt_ge_gaussian_posSemidef` (plus `0 < ε ≤ 5` specializations `..._of_le_five`).
- `ProbabilityTheory.measureReal_inner_toEuclideanLin_gt_five_sq_mul_trace_stdGaussian_le`, `ProbabilityTheory.measureReal_inner_diagonal_kronecker_gt_stdGaussian_le`.

**Sources**: [Hutchinson 1990](https://doi.org/10.1080/03610919008812866), *A stochastic estimator of the trace of the influence matrix for Laplacian smoothing splines*; [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*; [Meyer, Musco, Musco & Woodruff 2021](https://doi.org/10.1137/1.9781611976496.16), *Hutch++: Optimal Stochastic Trace Estimation*; [Golub & Meurant 2009](https://doi.org/10.1515/9781400833887), *Matrices, Moments and Quadrature with Applications*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Gaussian Randomized Range-Finder Rank, Expectation, and Split Tail Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.GaussianRangeFinder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/GaussianRangeFinder.lean) · 11 public theorems · 1 definitions · 1,481 lines

Almost-sure rank preservation for real Gaussian sketches, Halko–Martinsson–Tropp expected Frobenius approximation error bounds, and split Frobenius deviation tail bounds for `(1 - (A * Ω).pinvProjLeft) * A` with `Ω ~ stdGaussianMatrix n (k + p)`:

1. **Almost-sure sketch rank**: for `l ≤ A.rank`, `A * Ω` a.s. has injective `mulVec` and rank `l`; for PSD `G` and `l ≤ G.rank`, `Ωᵀ * G * Ω` is a.s. positive definite and `((G * Ω).pinvProjLeft * G * (G * Ω).pinvProjLeft).rank = l`.
2. **Measurability & contraction**: `‖(1 - (A * Ω).pinvProjLeft) * A‖ ≤ ‖A‖` deterministically, giving Borel measurability and unconditional integrability of the residual and its square.
3. **HMT Frobenius expectation bounds**: for all `k : ℕ`, `2 ≤ p`, `𝔼[‖(I - P_{A Ω}) A‖_F ^ 2] ≤ (1 + k / (p - 1)) * ‖A - A_k‖_F ^ 2` and first-moment bound.
4. **HMT split Frobenius tail bounds**: for all `k : ℕ`, `4 ≤ p`, `1 ≤ t`, `0 ≤ u`, `P(‖(I - P_{A Ω}) A‖_F > (1 + t √(3k / (p + 1))) ‖A - A_k‖_F + u t (e √(k + p) / (p + 1)) σ_k) ≤ 2 t ^ (-p) + exp (-u ^ 2 / 2)` plus complementary lower bound.
5. **Non-vacuity witness**: concrete `Fin 2` witness on `Matrix.diagonal ![2, 1]`.

**Main declarations**

- `Matrix.ae_mulVec_injective_mul_stdGaussianMatrix`, `Matrix.PosSemidef.ae_posDef_transpose_mul_mul_stdGaussianMatrix`.
- `Matrix.frobenius_one_sub_pinvProjLeft_mul_le`, `Matrix.measurable_frobenius_one_sub_pinvProjLeft_mul`, `Matrix.integrable_frobenius_one_sub_pinvProjLeft_mul` / `_sq`.
- `Matrix.integral_frobenius_one_sub_pinvProjLeft_mul_sq_le_hmt` / `_le_hmt`.
- `Matrix.measureReal_frobenius_one_sub_pinvProjLeft_mul_gt_le_hmt_split` / `_le_ge_hmt_split`.
- `Matrix.exists_gaussianRangeFinder_witness_fin_two`.

**Sources**: [Halko, Martinsson & Tropp 2011](https://doi.org/10.1137/090771806), *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*; [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*


### Generalized Matrix Approximation, Exact-Rank SVD Factorizations, and Composed Sketching

`PaperLib.NumericalAnalysis.LinearAlgebra.GeneralizedApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/GeneralizedApprox.lean) · 33 public theorems · 2 definitions · 716 lines

This module develops deterministic optimality, Hermitian symmetrization, exact-rank SVD factorizations, and composed sketching foundations for the generalized matrix approximation problem $\min_X \|A - M X N\|_{\mathrm{F}}$ inside `namespace PaperLib.Matrix`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Matrix.generalizedApproxOpt`: exact Frobenius minimizer `M.pinv * A * N.pinv` for `min_X ‖A - M * X * N‖_F`.
- `PaperLib.Matrix.generalizedApproxSketched`: sketched solution `(S_M * M).pinv * (S_M * A * S_Nᴴ) * (N * S_Nᴴ).pinv`.

**Main results**

- `PaperLib.Matrix.pinv_mul_of_rank_eq_card`, `PaperLib.Matrix.pinv_mul_of_injective`, `PaperLib.Matrix.mul_pinv_mul_eq_of_mulVec_injective_vecMul_injective`, `PaperLib.Matrix.mul_pinv_mul_right_eq_of_mulVec_injective_vecMul_injective`.
- `PaperLib.Matrix.exists_exactRank_pos_svd`, `PaperLib.Matrix.exists_orthonormal_mul_fullRowRank`, `PaperLib.Matrix.exists_fullColRank_mul_orthonormal`, `PaperLib.Matrix.frobenius_norm_sq_and_opNorm_le_of_conjTranspose_mul_self`, `PaperLib.Matrix.frobenius_norm_sq_eq_card_of_orthonormalCols`.
- `PaperLib.Matrix.IsSubspaceEmbedding.comp`, `PaperLib.Matrix.IsSubspaceEmbedding.comp_same_eps`, `PaperLib.Matrix.IsSubspaceEmbedding.comp_half_of_le_one_fifth`, `PaperLib.Matrix.frobenius_norm_comp_sketch_amm_sub_le`, `PaperLib.Matrix.frobenius_norm_comp_sketch_amm_le_three_mul`, `PaperLib.Matrix.frobenius_norm_comp_sketch_amm_le_five_mul`.
- `PaperLib.Matrix.frobenius_norm_sub_mul_mul_sq_eq_opt`, `PaperLib.Matrix.frobenius_norm_sub_opt_le`, `PaperLib.Matrix.frobenius_norm_sub_mul_mul_eq_opt_iff`, `PaperLib.Matrix.isHermitian_generalizedApproxOpt`, `PaperLib.Matrix.frobenius_norm_sub_mul_conjTranspose_sq_eq`, `PaperLib.Matrix.frobenius_norm_sub_symm_mul_conjTranspose_le`.
- `PaperLib.Matrix.exists_generalizedApproxOpt_strict_fin_two`, `PaperLib.Matrix.exists_symm_mul_conjTranspose_strict_lt_fin_two`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Woodruff 2014](https://doi.org/10.1561/0400000060), *Sketching as a Tool for Numerical Linear Algebra*; [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*


### Generalized Linear Least Squares and the Joint Gram Range Operator

`PaperLib.NumericalAnalysis.LinearAlgebra.GeneralizedLeastSquares` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/GeneralizedLeastSquares.lean) · 34 public theorems · 6 definitions · 780 lines

This module develops the variational optimality, affine solution-set geometry, minimum-norm uniqueness, and Hilbert-space operator Moore–Penrose reformulation of generalized linear least squares (GLS) under standard Lean axioms:

1. **Generalized linear least squares (`Matrix.IsGLSSol`)**: minimization of `‖L x‖` over the Euclidean least-squares minimizers of `‖K x - g‖` over `[RCLike 𝕜]`, normal-equation and joint-Gram orthogonality criteria (with real symmetric specialization), optimality of `x₀ = (K.weightedPinv L).toEuclideanLin g`, affine coset `x₀ + ker(Kᴴ K + Lᴴ L)`, unique selection in `range(Kᴴ K + Lᴴ L)`, and Pythagorean minimum Euclidean norm characterization.
2. **Joint Gram range space (`Matrix.GramRangeSpace`) and restricted operator (`Matrix.gramRangeOp`)**: finite-dimensional real inner-product space on `range(Kᵀ K + Lᵀ L)` with `⟪u, v⟫ = ⟪(Kᵀ K + Lᵀ L) u, v⟫_ℝ = ⟪K u, K v⟫_ℝ + ⟪L u, L v⟫_ℝ` and contraction `v ↦ K v`.
3. **Adjoint, stacked least squares, and operator Moore–Penrose realization**: stacked formula `(Matrix.fromRows K L).pinv (y, 0) = ((K.jointGram L).pinv * Kᵀ) y`, Hilbert-space adjoint `((gramRangeOp K L).adjoint y).val = ((K.jointGram L).pinv * Kᵀ) y`, operator Moore–Penrose identity `((gramRangeOp K L).moorePenroseInverse g).val = (K.weightedPinv L).toEuclideanLin g`, and variational minimum-norm characterization on `GramRangeSpace K L`.
4. **Concrete `Fin 2` separation witnesses**: `2 × 2` real matrices showing `K.pinv g` need not solve `K.IsGLSSol L g` and separating `(gramRangeOp K L).moorePenroseInverse g` from `0` and `K.pinv g`.

**Main declarations**

- `Matrix.IsGLSSol`, `Matrix.isGLSSol_iff_normal_and_jointGram_orthog`, `Matrix.isGLSSol_iff_normal_and_jointGram_orthog_real`, `Matrix.isGLSSol_weightedPinv`, `Matrix.isGLSSol_iff_sub_mem_ker_jointGram`, `Matrix.setOf_isGLSSol_eq`, `Matrix.existsUnique_mem_range_jointGram_isGLSSol`, `Matrix.eq_weightedPinv_iff_isGLSSol_and_forall_norm_le`.
- `Matrix.GramRangeSpace`, `Matrix.GramRangeSpace.equivRange`, `Matrix.gramRangeOp`, `Matrix.norm_gramRangeOp_apply_le`.
- `Matrix.pinv_fromRows_inl_eq_pinv_jointGram_mul_transpose`, `Matrix.val_adjoint_gramRangeOp`, `Matrix.val_moorePenroseInverse_gramRangeOp`, `Matrix.eq_moorePenroseInverse_gramRangeOp_iff`.
- `Matrix.exists_not_isGLSSol_pinv_fin_two`, `Matrix.exists_gramRangeOp_moorePenroseInverse_ne_zero_fin_two`.

**Sources**: [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Generalized Nyström Approximation, Best-Approximation CUR, and Leave-Right-Out Formulas

`PaperLib.NumericalAnalysis.LinearAlgebra.GeneralizedNystrom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/GeneralizedNystrom.lean) · 33 public theorems · 5 definitions · 838 lines

This module develops generalized Nyström matrix approximation, best-approximation CUR optimality (Park–Nakatsukasa), CUR skeleton interpolation and Schur-complement column residuals, and the deterministic equivalence between the naive and fast Leave-Right-Out (LRO) error formulas inside `namespace Matrix`:

1. **Generalized Nyström approximation (`Matrix.genNystromApprox`)**: definition `(A * X) * (Yᴴ * A * X)⁺ * (Yᴴ * A)`, zero and conjugate-transpose identities, exact rank-preserving recovery (`Matrix.genNystromApprox_eq_self_of_rank_eq`), and coordinate-selection identification with `Matrix.pinvCurApprox` (`Matrix.genNystromApprox_submatrix_one_eq_pinvCurApprox`).
2. **Best-approximation CUR optimality (`Matrix.curBestApprox`)**: definition `C * (C⁺ * A * R₀⁺) * R₀`, zero and conjugate-transpose identities, two-sided normal equations, Frobenius orthogonality (`Matrix.frobenius_inner_sub_curBestApprox_mul_eq_zero`), Pythagorean residual splitting (`Matrix.frobenius_norm_sq_sub_cur_eq_add`), and global Frobenius optimality (`Matrix.frobenius_norm_sub_curBestApprox_le`).
3. **CUR skeleton interpolation & column residuals**: full-column-rank column interpolation (`Matrix.submatrix_pinvCurApprox_cols_eq_of_rank`), full-row-rank row interpolation (`Matrix.submatrix_pinvCurApprox_rows_eq_of_rank`), and the Schur-complement column residual identity (`Matrix.sub_pinvCurApprox_submatrix_cols`).
4. **Leave-Right-Out (LRO) for Generalized Nyström**: leave-one-column-out approximation (`Matrix.genNystromLeaveCol`), naive LRO (`Matrix.naiveLRO`), fast LRO (`Matrix.fastLRO`), positive real part of diagonal entries of `(Hᴴ * H)⁻¹` (`Matrix.pos_re_diag_inv_gram_of_mulVec_injective`), and the exact identity `Matrix.naiveLRO_eq_fastLRO`.
5. **Concrete non-vacuity and separation witnesses**: strict improvement of `curBestApprox` over `pinvCurApprox` on `Fin 2`, non-diagonal `Fin 2` verification of `naiveLRO = fastLRO`, and a `4 × 4` block-diagonal failure witness where CUR LRO equals `1` while the true Frobenius error exceeds `10`.

**Main declarations**

- `Matrix.genNystromApprox`, `Matrix.genNystromApprox_def`, `Matrix.genNystromApprox_zero`, `Matrix.genNystromApprox_zero_left`, `Matrix.genNystromApprox_zero_right`, `Matrix.genNystromApprox_conjTranspose`, `Matrix.genNystromApprox_eq_self_of_isInnerInverse`, `Matrix.genNystromApprox_eq_self_of_rank_eq`, `Matrix.genNystromApprox_submatrix_one_eq_pinvCurApprox`.
- `Matrix.curBestApprox`, `Matrix.curBestApprox_def`, `Matrix.curBestApprox_zero_left`, `Matrix.curBestApprox_zero_middle`, `Matrix.curBestApprox_zero_right`, `Matrix.curBestApprox_conjTranspose`, `Matrix.conjTranspose_mul_sub_curBestApprox_mul_conjTranspose`, `Matrix.frobenius_inner_sub_curBestApprox_mul_eq_zero`, `Matrix.frobenius_norm_sq_sub_cur_eq_add`, `Matrix.frobenius_norm_sub_curBestApprox_le`.
- `Matrix.submatrix_pinvCurApprox_cols_eq_of_rank`, `Matrix.submatrix_pinvCurApprox_rows_eq_of_rank`, `Matrix.sub_pinvCurApprox_submatrix_cols`.
- `Matrix.genNystromLeaveCol`, `Matrix.genNystromLeaveCol_def`, `Matrix.genNystromLeaveCol_zero`, `Matrix.naiveLRO`, `Matrix.naiveLRO_def`, `Matrix.naiveLRO_zero`, `Matrix.naiveLRO_nonneg`, `Matrix.fastLRO`, `Matrix.fastLRO_def`, `Matrix.fastLRO_zero_left`, `Matrix.fastLRO_nonneg`, `Matrix.pos_re_diag_inv_gram_of_mulVec_injective`, `Matrix.naiveLRO_eq_fastLRO`.
- `Matrix.exists_curBestApprox_strict_lt_fin_two`, `Matrix.naiveLRO_eq_fastLRO_witness_fin_two`, `Matrix.exists_curLRO_underestimate_witness_fin_four`.

**Sources**: [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*; [Mahoney 2011](https://doi.org/10.1561/2200000035), *Randomized Algorithms for Matrices and Data*; [Goreinov, Tyrtyshnikov & Zamarashkin 1997](https://doi.org/10.1016/s0024-3795(96)00301-1), *A theory of pseudoskeleton approximations*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*


### Banded Generalized Splittings, Diagonal-Dominant Contraction, and Generalized Ostrowski–Reich

`PaperLib.NumericalAnalysis.LinearAlgebra.GeneralizedSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/GeneralizedSplitting.lean) · 74 public theorems · 7 definitions · 1,262 lines

Reusable convergence theory for banded generalized stationary linear iterations associated with the three-way banded decomposition `A = T_m - E_m - F_m` (`m : ℕ`), where `T_m = bandedPart m A` is the symmetric `(m, m)`-band truncation of `A : Matrix (Fin n) (Fin n) R` and `E_m`, `F_m` are its negated strict off-band lower and upper parts:

1. **Off-band decomposition (`E_m`, `F_m`) and `m = 0` bridge**: `Matrix.bandedStrictLowerNegPart`, `Matrix.bandedStrictUpperNegPart`, exact 3-part splitting `A = bandedPart m A - bandedStrictLowerNegPart m A - bandedStrictUpperNegPart m A`, conjugate transpose symmetries, and specialization to `diagPart`, `strictLowerNegPart`, and `strictUpperNegPart` at `m = 0`.
2. **Generalized Jacobi (GJ), Generalized Gauss–Seidel (GGS), and Generalized SOR (GSOR)**: `Matrix.gJacobiMatrix`, `Matrix.gGaussSeidelMatrix`, `Matrix.gsorM`, `Matrix.gsorN`, and `Matrix.gsorMatrix`, together with `m = 0` / `ω = 1` reductions, `IsMatrixSplitting` proofs, real-to-complex `.map Complex.ofReal` compatibility, and real `splittingStep` convergence from complex `spectralRadius < 1`.
3. **Strict row diagonal dominance theory**: preservation under band truncation and `gsorM` for `‖ω‖ ≤ 1`, unit invertibility, and Levy–Desplanques spectral-radius contraction `spectralRadius ℂ < 1` for GJ, GGS, and GSOR (`0 < ω ≤ 1`).
4. **Generalized Ostrowski–Reich & Stein–Lyapunov barrier**: unconditional invertibility of `gsorM` when `A.PosDef`, `(bandedPart m A).PosDef`, and `ω ∈ Set.Ioo 0 2`, `P`-regularity of `(gsorM, gsorN)`, the equivalence `spectralRadius ℂ (gsorMatrix m A ω) < 1 ↔ A.PosDef`, the unconditional SPD forward theorem, real GSOR inner convergence, and the necessary barrier `0 < ω < 2` whenever `A.PosDef` and `(bandedPart m A).PosSemidef`.
5. **Sharpness and non-vacuity witnesses (`Fin 3`)**: an SPD matrix with SPD `1`-band, an SPD matrix whose `1`-band fails `PosDef` (necessity of `(bandedPart m A).PosDef`), and `ω = 2` oscillation on `1 : Matrix (Fin 3) (Fin 3) ℝ`.

**Main declarations**

- `Matrix.bandedStrictLowerNegPart`, `Matrix.bandedStrictUpperNegPart`, `Matrix.eq_bandedPart_sub_bandedStrictLowerNegPart_sub_bandedStrictUpperNegPart`, `Matrix.bandedPart_zero_eq_diagPart`, `Matrix.bandedStrictLowerNegPart_zero_band`, `Matrix.bandedStrictUpperNegPart_zero_band`.
- `Matrix.gJacobiMatrix`, `Matrix.gGaussSeidelMatrix`, `Matrix.gsorM`, `Matrix.gsorN`, `Matrix.gsorMatrix`, `Matrix.splittingIterMatrix_gsor`, `Matrix.isMatrixSplitting_gsor`, `Matrix.forall_tendsto_splittingStep_iterate_of_spectralRadius_map_lt_one`.
- `Matrix.IsStrictlyRowDiagDominant.bandedPart`, `Matrix.IsStrictlyRowDiagDominant.isUnit_bandedPart`, `Matrix.IsStrictlyRowDiagDominant.spectralRadius_gJacobiMatrix_lt_one`, `Matrix.IsStrictlyRowDiagDominant.spectralRadius_gGaussSeidelMatrix_lt_one`, `Matrix.IsStrictlyRowDiagDominant.spectralRadius_gsorMatrix_lt_one`, `Matrix.IsStrictlyRowDiagDominant.forall_tendsto_gsor_iterate`.
- `Matrix.PosDef.isUnit_gsorM`, `Matrix.IsHermitian.isPRegularSplitting_gsor`, `Matrix.IsHermitian.spectralRadius_gsorMatrix_lt_one_iff_posDef`, `Matrix.PosDef.spectralRadius_gsorMatrix_lt_one`, `Matrix.PosDef.forall_tendsto_gsor_iterate_of_posDef`, `Matrix.PosDef.mem_Ioo_zero_two_of_spectralRadius_gsorMatrix_lt_one`.
- `Matrix.exists_posDef_and_bandedPart_posDef_fin_three`, `Matrix.exists_posDef_and_not_bandedPart_posDef_fin_three`, `Matrix.gsor_omega_two_oscillates_fin_three`.

**Sources**: [Varga 2000](https://doi.org/10.1007/978-3-642-05156-2), *Matrix Iterative Analysis*; [Young 1971](https://doi.org/10.1016/c2013-0-11733-3), *Iterative Solution of Large Linear Systems*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*


### Toeplitz Persymmetry, the Gohberg--Semencul Formula, and Norm Stability

`PaperLib.NumericalAnalysis.LinearAlgebra.GohbergSemencul` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/GohbergSemencul.lean) · 80 public theorems · 7 definitions · 1,347 lines

This module develops the algebraic and operator-norm theory of the Gohberg--Semencul inversion formula for Toeplitz matrices:

1. **Toeplitz closure and inverse persymmetry**: `1`, `-A`, and `A - B` preserve `Matrix.IsToeplitz`; every Toeplitz matrix satisfies `T.antitranspose = T`; and every invertible Toeplitz matrix over a commutative ring satisfies `(T⁻¹).antitranspose = T⁻¹`, identifying its top/bottom rows with reversed boundary columns `T⁻¹ *ᵥ e₀` and `T⁻¹ *ᵥ e_{n-1}`.
2. **Gohberg--Semencul triangular factors and inversion theorem**: `Matrix.gsfLower`, `Matrix.gsfUpper`, `Matrix.gsfStrictLower`, `Matrix.gsfStrictUpper`, `Matrix.gsfCore`, and `Matrix.gsfInv`, together with transpose duality via `Fin.rev`, Toeplitz closure, and the Gohberg--Semencul inversion formula over commutative rings (`Matrix.IsToeplitz.smul_inv_eq_gsfCore`) and fields (`Matrix.IsToeplitz.inv_eq_gsfInv`).
3. **Induced `ℓ¹`/`ℓ∞` operator norms, `ℓ¹` condition number, and GSF stability**: submultiplicativity and identity formulas for `Matrix.maxColL1Norm` and `Matrix.maxRowL1Norm`, `Matrix.l1CondNumber`, exact `ℓ¹`/`ℓ∞` norms of GSF triangular factors, and uniform `ℓ¹`, `ℓ∞`, and `ℓ²` perturbation bounds for `Matrix.gsfInv`.
4. **Low-dimensional witnesses**: an explicit invertible non-symmetric `Fin 3` Toeplitz matrix and a `Fin 2` exchange-matrix sharpness witness showing necessity of `x 0 ≠ 0`.

**Main declarations**

- `Matrix.isToeplitz_one`, `Matrix.IsToeplitz.neg`, `Matrix.IsToeplitz.sub`, `Matrix.IsToeplitz.antitranspose_eq`, `Matrix.IsToeplitz.antitranspose_inv_eq`, `Matrix.IsToeplitz.inv_apply_rev`, `Matrix.IsToeplitz.inv_mulVec_single_zero_apply_zero_eq_last`.
- `Matrix.gsfLower`, `Matrix.gsfUpper`, `Matrix.gsfStrictLower`, `Matrix.gsfStrictUpper`, `Matrix.gsfCore`, `Matrix.gsfInv`, `Matrix.gsfUpper_eq_transpose_gsfLower`, `Matrix.gsfStrictUpper_eq_transpose_gsfStrictLower`.
- `Matrix.IsToeplitz.smul_inv_eq_gsfCore`, `Matrix.IsToeplitz.inv_eq_gsfInv`, `Matrix.IsToeplitz.inv_eq_gsfInv_apply`.
- `Matrix.maxRowL1Norm_mul_le`, `Matrix.maxColL1Norm_mul_le`, `Matrix.l1CondNumber`, `Matrix.one_le_l1CondNumber`, `Matrix.maxColL1Norm_gsfLower`, `Matrix.maxRowL1Norm_gsfLower`, `Matrix.maxColL1Norm_gsfUpper`, `Matrix.maxRowL1Norm_gsfUpper`, `Matrix.maxColL1Norm_gsfStrictLower_le`, `Matrix.maxRowL1Norm_gsfStrictLower_le`, `Matrix.maxColL1Norm_gsfStrictUpper_le`, `Matrix.maxRowL1Norm_gsfStrictUpper_le`, `Matrix.maxColL1Norm_gsfInv_sub_gsfInv_le`, `Matrix.maxRowL1Norm_gsfInv_sub_gsfInv_le`, `Matrix.l2_opNorm_gsfInv_sub_gsfInv_le`.
- `Matrix.exists_gsfInv_fin_three`, `Matrix.exists_isToeplitz_gsfInv_ne_inv_fin_two`.

**Sources**: [Heinig & Rost 1984](https://doi.org/10.1007/978-3-0348-6241-7), *Algebraic Methods for Toeplitz-like Matrices and Operators*; [Ng 2004](https://doi.org/10.1093/oso/9780198504207.001.0001), *Iterative Methods for Toeplitz Systems*; [Bini & Pan 1994](https://doi.org/10.1007/978-1-4612-0265-3), *Polynomial and Matrix Computations: Fundamental Algorithms*


### Graph-Induced Matrix Bandwidth and Off-Diagonal Decay of Matrix Inverses

`PaperLib.NumericalAnalysis.LinearAlgebra.GraphBandedInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/GraphBandedInverse.lean) · 55 public theorems · 4 definitions · 1,213 lines

Flags: 1 formalization caveat

For matrices indexed over arbitrary types equipped with vertex-set assignments on an undirected simple graph `G : SimpleGraph V`, this module develops the algebraic calculus of graph-induced matrix bandwidth and proves exponential off-diagonal decay of inverses of banded nonsingular real matrices under standard Lean axioms:

1. **Graph-induced bandwidth and algebraic closure** (`Matrix.HasGraphBandwidth`): monotonicity in the bandwidth threshold and graph order; bandwidth `0` of diagonal and identity matrices under pairwise-disjoint vertex assignments; closure under zero, addition, negation, subtraction, scalar multiplication, finite sums, transposition, conjugate transposition, and reindexed submatrix extraction.
2. **Product, power, and minimum graph bandwidth** (`Matrix.HasGraphBandwidth.mul`, `Matrix.HasGraphBandwidth.pow`, `Matrix.graphBandwidth`): triangle-inequality subadditivity under matrix multiplication and powers (Shin–Anitescu–Zavala 2022), attainment and subadditivity of the minimum graph bandwidth `sInf {B | A.HasGraphBandwidth G I J B}`, and finite bandwidth existence on finite graphs whenever nonzero entries connect reachable vertices.
3. **Symmetric Gram iteration and Neumann contraction**: invertibility from Euclidean lower bounds, singular-value specialization (`Matrix.minSingularValue` and `‖X‖`), symmetry and spectral contraction `‖1 - c • (Xᵀ * X)‖ ≤ (σ_max ^ 2 - σ_min ^ 2) / (σ_max ^ 2 + σ_min ^ 2) < 1` at `c = 2 / (σ_max ^ 2 + σ_min ^ 2)`, and convergent Neumann representation `X⁻¹ = ∑' m : ℕ, c • (M ^ m * Xᵀ)`.
4. **Exponential off-diagonal decay of banded matrix inverses** (Demko–Moss–Smith 1984; Shin–Anitescu–Zavala 2022): `ℓ²` operator norm contraction of injective submatrix extraction, subblock `ℓ²` operator norm decay bounds, entrywise absolute-value decay bounds, and canonical singular-value specializations.
5. **Path-graph witnesses and hypothesis sharpness**: a concrete `Fin 3` path graph (`0 - 1 - 2`), an explicit non-symmetric bidiagonal `3 × 3` matrix with dense inverse verifying the decay bound strictly at distance `2`, and concrete `3 × 3` sharpness witnesses demonstrating necessity of both `HasGraphBandwidth` and `IsUnit` (`0 < σ_min`).

**Main declarations**

- `Matrix.HasGraphBandwidth`, `Matrix.hasGraphBandwidth_iff`, `Matrix.hasGraphBandwidth_diagonal_of_pairwise_disjoint`, `Matrix.hasGraphBandwidth_one_of_pairwise_disjoint`, `Matrix.HasGraphBandwidth.mul`, `Matrix.HasGraphBandwidth.pow`.
- `Matrix.graphBandwidth`, `Matrix.hasGraphBandwidth_graphBandwidth`, `Matrix.graphBandwidth_le_iff`, `Matrix.exists_hasGraphBandwidth_of_reachable`, `Matrix.graphBandwidth_mul_le`.
- `Matrix.isUnit_of_pos_mul_norm_le_toEuclideanLin`, `Matrix.minSingularValue_pos_and_norm_toEuclideanLin_bounds_of_isUnit`, `Matrix.l2_opNorm_one_sub_two_div_smul_transpose_mul_self_le`, `Matrix.summable_gram_neumann_series`, `Matrix.inv_eq_tsum_gram_neumann_series`.
- `Matrix.l2_opNorm_submatrix_le_of_injective`, `Matrix.l2_opNorm_inv_submatrix_le_of_hasGraphBandwidth`, `Matrix.l2_opNorm_inv_submatrix_subtype_le_of_hasGraphBandwidth`, `Matrix.abs_inv_apply_le_of_hasGraphBandwidth`, `Matrix.l2_opNorm_inv_submatrix_le_singularValues_of_hasGraphBandwidth`, `Matrix.abs_inv_apply_le_singularValues_of_hasGraphBandwidth`.
- `Matrix.pathGraphFin3`, `Matrix.edist_pathGraphFin3_zero_two`, `Matrix.bidiagDecayWitnessFin3`, `Matrix.bidiagDecayWitnessFin3_decay_spec`, `Matrix.exists_fin_three_not_hasGraphBandwidth_inv_decay_counterexample`, `Matrix.exists_fin_three_not_isUnit_gram_contraction_counterexample`, `Matrix.exists_fin_three_hasGraphBandwidth_inv_apply_gt`.

**Sources**: [Demko, Moss & Smith 1984](https://doi.org/10.1090/s0025-5718-1984-0758197-9), *Decay Rates for Inverses of Band Matrices*; [Benzi & Golub 1999](https://doi.org/10.1023/a:1022362401426), *Bounds for the Entries of Matrix Functions with Applications to Preconditioning*; [Golub & Meurant 2009](https://doi.org/10.1515/9781400833887), *Matrices, Moments and Quadrature with Applications*; [Mason & Handscomb 2002](https://doi.org/10.1201/9781420036114), *Chebyshev Polynomials*


### Binary Cluster Trees and Hierarchical Matrix Tessellations

`PaperLib.NumericalAnalysis.LinearAlgebra.HODLR.ClusterTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HODLR/ClusterTree.lean) · 52 public theorems · 15 definitions · 773 lines

Reusable foundations for binary cluster trees on finite index sets `Fin N` with `L + 1` levels (`0, 1, ..., L`), induced level partitions, sibling-pair off-diagonal block tessellations, and uniform power-of-two cluster trees:

1. **Binary tree navigation (`leftChild`, `rightChild`, `parentNode`, `siblingNode`)**: level-indexed node navigation on `Fin (2 ^ ℓ)` with involution, distinctness, and parent-child characterization lemmas.
2. **Cluster trees (`Matrix.ClusterTree`)**: binary trees of depth `L` over `Fin N` in which every node owns a nonempty consecutive interval subset of `Fin N`, the root owns `Finset.univ`, and each parent splits into the disjoint union of its two children.
3. **Level partitions and tessellation**: proofs that the `2 ^ ℓ` nodes at every level `ℓ` form a pairwise disjoint partition of `Fin N`, yielding `2 ^ L ≤ N`, the exact off-diagonal block count `2 ^ (L + 1) - 2`, a mutually exclusive entrywise tessellation of `Fin N × Fin N` into leaf diagonal blocks and sibling off-diagonal blocks, and canonical `Equiv` bridges `ClusterTree.childrenEquiv`, `ClusterTree.levelEquiv`, and `ClusterTree.rootEquiv`.
4. **Uniform cluster trees (`Matrix.uniformClusterTree`)**: canonical equal-sized partitioning of `Fin (m * 2 ^ L)` (`0 < m`) into consecutive intervals of size `m * 2 ^ (L - ℓ)`.

**Main declarations**

- `Matrix.leftChild`, `Matrix.rightChild`, `Matrix.parentNode`, `Matrix.siblingNode`.
- `Matrix.IsConsecutiveSubset`, `Matrix.ClusterTree`.
- `Matrix.ClusterTree.level_pairwiseDisjoint`, `Matrix.ClusterTree.level_biUnion_eq_univ`, `Matrix.ClusterTree.existsUnique_node_at_level`, `Matrix.ClusterTree.two_pow_le`, `Matrix.ClusterTree.card_sibling_pairs_eq`, `Matrix.ClusterTree.tessellation_dichotomy`.
- `Matrix.ClusterTree.nodeSubmatrix`, `Matrix.ClusterTree.leafBlock`, `Matrix.ClusterTree.offDiagBlock`, `Matrix.ClusterTree.childrenEquiv`, `Matrix.ClusterTree.levelEquiv`, `Matrix.ClusterTree.rootEquiv`, `Matrix.ClusterTree.nodeSubmatrix_submatrix_childrenEquiv`.
- `Matrix.uniformClusterTree`, `Matrix.uniformClusterTree_nodes_card`.

**Sources**: [Hackbusch 2015](https://doi.org/10.1007/978-3-662-47324-5), *Hierarchical Matrices: Algorithms and Analysis*; [Ambikasaran & Darve 2013](https://doi.org/10.1007/s10915-013-9714-z), *An O(N log N) Fast Direct Solver for Partial Hierarchically Semi-Separable Matrices*


### HODLR Matrix Decomposition and Algebraic Rank Characterization

`PaperLib.NumericalAnalysis.LinearAlgebra.HODLR.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HODLR/Decomposition.lean) · 18 public theorems · 10 definitions · 441 lines

Reusable foundations for Hierarchically Off-Diagonal Low-Rank (HODLR) matrices relative to a binary cluster tree `Matrix.ClusterTree N L`:

1. **Off-diagonal rank and HODLR predicate (`ClusterTree.maxOffDiagRank`, `ClusterTree.IsHODLRMatrix`)**: exact maximum algebraic rank across all `2 ^ (L + 1) - 2` sibling off-diagonal blocks `T.offDiagBlock A hℓ α (siblingNode α)` over a field `K`.
2. **Factorized HODLR representation (`Matrix.HODLRFactors`)**: leaf diagonal blocks `leafDiag α`, left low-rank bases `leftBasis ℓ α`, and right low-rank bases `rightBasis ℓ α`, with uniform-rank constructor `HODLRFactors.ofUniform`, off-diagonal representation predicate `HODLRFactors.RepresentsOffDiag`, recursive assembly `HODLRFactors.toMatrix`, block-recovery theorems, uniqueness (`eq_toMatrix_of_representsOffDiag`), and the rank-bound existence and characterization theorems `Matrix.exists_hodlrFactors_of_isHODLRMatrix` and `Matrix.HODLRFactors.isHODLRMatrix_toMatrix_uniform`.

**Main declarations**

- `Matrix.ClusterTree.maxOffDiagRank`, `Matrix.ClusterTree.IsHODLRMatrix`, `Matrix.ClusterTree.isHODLRMatrix_iff_maxOffDiagRank_le`.
- `Matrix.HODLRFactors`, `Matrix.HODLRFactors.ofUniform`, `Matrix.HODLRFactors.RepresentsOffDiag`, `Matrix.HODLRFactors.siblingOffDiagFactor`, `Matrix.HODLRFactors.toMatrixNode`, `Matrix.HODLRFactors.toMatrix`, `Matrix.HODLRFactors.nodeSubmatrix_toMatrix`, `Matrix.HODLRFactors.leafBlock_toMatrix`, `Matrix.HODLRFactors.offDiagBlock_toMatrix`, `Matrix.HODLRFactors.representsOffDiag_toMatrix`, `Matrix.HODLRFactors.eq_toMatrix_of_representsOffDiag`, `Matrix.exists_hodlrFactors_of_isHODLRMatrix`, `Matrix.HODLRFactors.isHODLRMatrix_toMatrix_uniform`.

**Sources**: [Hackbusch 2015](https://doi.org/10.1007/978-3-662-47324-5), *Hierarchical Matrices: Algorithms and Analysis*; [Ambikasaran & Darve 2013](https://doi.org/10.1007/s10915-013-9714-z), *An O(N log N) Fast Direct Solver for Partial Hierarchically Semi-Separable Matrices*


### Hierarchically Semiseparable and Block-Quasiseparable Matrices

`PaperLib.NumericalAnalysis.LinearAlgebra.HSSMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HSSMatrix.lean) · 103 public theorems · 31 definitions · 1,416 lines

Domain-agnostic algebraic, rank, complexity, and inversion theory for sequential block $(\alpha, \beta)$-HSS (hierarchically semiseparable / block-quasiseparable) matrices on an ordered block partition `grp : I → Fin m`, together with Hadamard outer-product diagonal scaling and the Fiedler–Markham complementary off-diagonal rank invariance theorem:

1. **Hadamard rank submultiplicativity and diagonal scaling**: `(A ⊙ B).rank ≤ A.rank * B.rank`, `C ⊙ vecMulVec u v = diagonal u * C * diagonal v`, pointwise-scaled `mulVec`, and spectral bounds `‖diagonal u * C * diagonal v‖ ≤ ‖u‖ * ‖v‖ * ‖C‖`.
2. **Complementary off-diagonal rank invariance under inversion**: `R`-linear kernel equivalence `Matrix.kerSubmatrixInvEquiv` and off-diagonal block rank preservation under inversion.
3. **Block $(\alpha, \beta)$-HSS generators, equivalence, inverse, fast matvec, and closure**: `Matrix.subdiagTrans`, `Matrix.supdiagTrans`, `Matrix.HSSGen`, `Matrix.IsHSSBlockRankLe`, `Matrix.isHSSBlockRankLe_iff_exists_hssGen`, `Matrix.IsHSSBlockRankLe.inv`, `Matrix.HSSGen.exists_inv`, `Matrix.HSSGen.fastMulVec` ($O((\alpha + \beta + 1) N)$ flops), and constructive closure operations.
4. **Rational `Fin 4` witnesses**: invertible `(1, 1)`-HSS witness `Matrix.hssFin4WitnessGen` with exact cut rank `1` vs `Matrix.hssFin4Counterexample` of subdiagonal cut rank `2`.

**Main declarations**

- `Matrix.rank_hadamard_le`, `Matrix.hadamard_vecMulVec_eq_diagonal_mul_diagonal`, `Matrix.diagonal_mul_diagonal_mulVec`, `Matrix.l2_opNorm_diagonal_mul_diagonal_le`, `Matrix.kerSubmatrixInvEquiv`, `Matrix.rank_submatrix_inv_inr_inl`, `Matrix.rank_submatrix_inv_compl`.
- `Matrix.subdiagTrans`, `Matrix.supdiagTrans`, `Matrix.HSSGen`, `Matrix.HSSGen.toMatrix`, `Matrix.IsHSSBlockRankLe`, `Matrix.isHSSBlockRankLe_iff_exists_hssGen`, `Matrix.IsHSSBlockRankLe.inv`, `Matrix.HSSGen.exists_inv`.
- `Matrix.HSSGen.fastMulVec`, `Matrix.HSSGen.fastMulVec_eq_mulVec`, `Matrix.HSSGen.fastMulVecFlops`, `Matrix.HSSGen.fastMulVecFlops_le`, `Matrix.HSSGen.diagScale`, `Matrix.HSSGen.add`, `Matrix.HSSGen.castRank`, `Matrix.HSSGen.finSum`, `Matrix.HSSGen.hadamardSumOuter`, `Matrix.exists_hssFin4_invertible_witness`, `Matrix.not_exists_hssGen_hssFin4Counterexample`.

**Sources**: [Chandrasekaran, Gu & Pals 2006](https://doi.org/10.1137/s0895479803436652), *A Fast ULV Decomposition Solver for Hierarchically Semiseparable Representations*; [Xia, Chandrasekaran, Gu & Li 2009](https://doi.org/10.1002/nla.691), *Fast algorithms for hierarchically semiseparable matrices*; [Vandebril, Van Barel & Mastronardi 2008](https://doi.org/10.1353/book.3417), *Matrix Computations and Semiseparable Matrices: Linear Systems*; [Hackbusch 2015](https://doi.org/10.1007/978-3-662-47324-5), *Hierarchical Matrices: Algorithms and Analysis*


### Beckermann–Townsend Exponential Singular-Value Decay for Hankel Matrices

`PaperLib.NumericalAnalysis.LinearAlgebra.HankelSingularValues.Decay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HankelSingularValues/Decay.lean) · 22 public theorems · 1 definitions · 843 lines

This module proves the **Beckermann–Townsend singular-value decay theorem** for real positive definite and positive semidefinite Hankel matrices under standard Lean axioms, together with logarithmic-rank spectral approximation and sharpness of positive semidefiniteness:

1. **Gram singular-value squaring and anti-diagonal reversal** (`Matrix.singularValues_transpose_mul_self`, `Matrix.hankelRevPerm`, `Matrix.isSymm_hankelRevPerm`, `Matrix.isHankelMatrix_hankelRevPerm`, `Matrix.hankelRevPerm_mul_self`, `Matrix.hankelRevPerm_mem_unitaryGroup`): for every square matrix `A : Matrix (Fin n) (Fin n) ℝ`, `σ_k(Aᵀ * A) = σ_k(A) ^ 2`; the anti-diagonal reversal matrix `hankelRevPerm n` is symmetric, Hankel, involutive, and orthogonal.
2. **Unit-interval / reciprocal splitting on `[0, ∞)`** (`Matrix.exists_unit_interval_vandermonde_splitting`, `Matrix.singularValues_weightedVandermonde_gram_le`): splitting `[0, ∞)` nodes at `1` and mapping `x l > 1` to `(x l)⁻¹ ∈ [0, 1]` via `hankelRevPerm n` decomposes any nonnegative-node Vandermonde Gram matrix `Fᵀ * F` as `F₁ᵀ * F₁ + hankelRevPerm n * (F₂ᵀ * F₂) * hankelRevPerm n` with Loewner spectral-norm domination and half-line decay `σ_{4 q p}(Fᵀ * F) ≤ 2 * (1 / 81) ^ q * σ_0(Fᵀ * F)`.
3. **Beckermann–Townsend singular-value decay and low-rank approximation** (`Matrix.IsHankelMatrix.singularValues_le_of_posDef`, `Matrix.IsHankelMatrix.singularValues_le_of_posSemidef`, `Matrix.exists_hankel_posDef_singularValues_decay`, `Matrix.exists_hankel_posSemidef_singularValues_decay`, `Matrix.IsHankelMatrix.exists_rank_le_norm_toEuclideanCLM_sub_le`): every `n × n` (`2 ≤ n`) positive definite or positive semidefinite real Hankel matrix satisfies `σ_j(H) ≤ 324 * (3 ^ (1 / 18)) ^ (-(j + 1) / log n) * σ_0(H)` for all `j : ℕ`, yielding `O(log n · log(1 / ε))`-rank spectral approximations via right-singular orthogonal projection.
4. **Positive definite witness and orthogonal reversal sharpness counterexample** (`Matrix.singularValues_zero_vandermondeHankel_pos`, `Matrix.singularValues_vandermondeHankel_le`, `Matrix.singularValues_hankelRevPerm`, `Matrix.not_posSemidef_hankelRevPerm`, `Matrix.not_posDef_hankelRevPerm`, `Matrix.not_exists_hankel_singularValues_decay_without_posSemidef`): `vandermondeHankel n` (`2 ≤ n`) provides a non-degenerate positive definite witness, while `hankelRevPerm n` has all `n` singular values equal to `1` and is neither positive semidefinite nor positive definite for `2 ≤ n`, proving that positive (semi)definiteness cannot be dropped.

**Main definitions**

- `Matrix.hankelRevPerm`: the `n × n` anti-diagonal reversal permutation matrix `(hankelRevPerm n) i j = 1` if `i = Fin.rev j` and `0` otherwise.

**Main results**

- `Matrix.singularValues_transpose_mul_self`, `Matrix.isSymm_hankelRevPerm`, `Matrix.transpose_hankelRevPerm`, `Matrix.isHankelMatrix_hankelRevPerm`, `Matrix.hankelRevPerm_mul_self`, `Matrix.hankelRevPerm_mem_unitaryGroup`: Gram singular-value squaring and symmetry, Hankel structure, involution, and orthogonality of `hankelRevPerm n`.
- `Matrix.exists_unit_interval_vandermonde_splitting`, `Matrix.singularValues_weightedVandermonde_gram_le`: unit-interval / reciprocal splitting of nonnegative-node weighted Vandermonde Gram matrices and half-line Gram singular-value decay.
- `Matrix.IsHankelMatrix.singularValues_le_of_posDef`, `Matrix.IsHankelMatrix.singularValues_le_of_posSemidef`, `Matrix.exists_hankel_posDef_singularValues_decay`, `Matrix.exists_hankel_posSemidef_singularValues_decay`, `Matrix.IsHankelMatrix.singularValues_le_mul_of_posSemidef`, `Matrix.IsHankelMatrix.exists_rank_le_norm_toEuclideanCLM_sub_le`: Beckermann–Townsend exponential singular-value decay for positive definite and positive semidefinite real Hankel matrices and logarithmic-rank spectral approximation.
- `Matrix.singularValues_zero_vandermondeHankel_pos`, `Matrix.singularValues_vandermondeHankel_le`, `Matrix.singularValues_hankelRevPerm`, `Matrix.not_posSemidef_hankelRevPerm`, `Matrix.not_posDef_hankelRevPerm`, `Matrix.not_exists_hankel_singularValues_decay_without_posSemidef`: non-degenerate positive definite witness and orthogonal reversal sharpness counterexample.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Beckermann & Townsend 2017](https://doi.org/10.1137/16m1096426), *On the Singular Values of Matrices with Displacement Structure*


### Finite Hankel Lifting Space and Uniform Anti-Diagonal Projection

`PaperLib.NumericalAnalysis.LinearAlgebra.HankelSingularValues.Lifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HankelSingularValues/Lifting.lean) · 37 public theorems · 7 definitions · 692 lines

This module develops the finite-dimensional Hankel lifting operator, the structural subspace of rectangular Hankel matrices, and the uniform anti-diagonal averaging projector over `[RCLike 𝕜]`, all proved unconditionally under standard Lean axioms:

1. **Finite Hankel lifting linear map and Hankel subspace** (`Matrix.hankelLiftLin`, `Matrix.hankelSubspace`, `Matrix.hankelLiftEquiv`): `hankelLiftLin R q K` embeds `R^(q + K - 1)` as `q × K` Hankel matrices via `(i, j) ↦ z (i + j)`, agrees entrywise with `Matrix.hankelOfSeq`, is injective whenever `0 < q` and `0 < K`, has range `hankelSubspace R q K` equal to `{Z | Z.IsHankelMatrix}` unconditionally for all `q, K : ℕ`, and gives a linear equivalence `(Fin (q + K - 1) → R) ≃ₗ[R] hankelSubspace R q K` of `finrank` `q + K - 1` over division rings.
2. **Anti-diagonal index sets, multiplicity, and uniform averaging** (`Matrix.antiDiagIndexSet`, `Matrix.antiDiagAvg`, `Matrix.antiDiagAvgLin`): exact cardinality formula `(antiDiagIndexSet q K ℓ).card = min (ℓ + 1) (min q (min K (q + K - 1 - ℓ)))` for `0 < q` and `0 < K` (nonempty when `ℓ < q + K - 1`), left-inverse property `antiDiagAvg (hankelLiftLin 𝕜 q K z) = z`, and Hankel consistency `hankelLiftLin 𝕜 q K (antiDiagAvg Z) = Z` for `Z.IsHankelMatrix`.
3. **Frobenius orthogonality, Pythagorean splitting, and least-squares optimality** (`Matrix.frobenius_inner_sub_hankelLiftLin_antiDiagAvg`, `Matrix.frobenius_norm_sub_hankelLiftLin_sq`, `Matrix.frobenius_norm_sub_antiDiagAvg_le`, `Matrix.isLeast_antiDiagAvg_frobenius`, `Matrix.existsUnique_isMin_frobenius_hankelSubspace`, `Matrix.hankelFrobeniusSubspace`, `Matrix.starProjection_hankelSubspace_eq`): `M - hankelLiftLin 𝕜 q K (antiDiagAvg M)` is Frobenius-orthogonal to `hankelSubspace 𝕜 q K`, yielding Pythagorean squared-norm splitting, unique global Frobenius minimization over `hankelSubspace 𝕜 q K`, and identification with `(hankelFrobeniusSubspace 𝕜 q K).starProjection M`.
4. **Concrete and sharpness witnesses** (`Matrix.exists_antiDiagAvg_fin_two_three`, `Matrix.not_injective_hankelLiftLin_zero_left`): explicit `2 × 3` anti-diagonal averaging witness and degenerate-dimension counterexample showing `0 < q` and `0 < K` cannot be dropped.

**Main definitions**

- `Matrix.hankelLiftLin`, `Matrix.hankelSubspace`, `Matrix.hankelLiftEquiv`: finite Hankel lifting linear map `(Fin (q + K - 1) → R) →ₗ[R] Matrix (Fin q) (Fin K) R`, the `R`-submodule of `q × K` Hankel matrices, and the induced linear equivalence for `0 < q` and `0 < K`.
- `Matrix.antiDiagIndexSet`, `Matrix.antiDiagAvg`, `Matrix.antiDiagAvgLin`: the `ℓ`-th anti-diagonal index set, uniform anti-diagonal averaging operator, and its bundled `𝕜`-linear map over `[RCLike 𝕜]`.
- `Matrix.hankelFrobeniusSubspace`, `Matrix.Norms.Frobenius.instHasOrthogonalProjectionHankelFrobeniusSubspace`: the Frobenius-inner-product Hankel submodule and its scoped orthogonal projection instance.

**Main results**

- `Matrix.hankelLiftLin_eq_hankelOfSeq`, `Matrix.isHankelMatrix_hankelLiftLin`, `Matrix.hankelLiftLin_injective`, `Matrix.ker_hankelLiftLin_eq_bot`, `Matrix.mem_hankelSubspace_iff`, `Matrix.finrank_hankelSubspace`: sequence-Hankel identification, injectivity and trivial kernel for positive dimensions, unconditional characterization as `{Z | Z.IsHankelMatrix}`, and dimension `q + K - 1` over division rings.
- `Matrix.antiDiagIndexSet_nonempty`, `Matrix.antiDiagIndexSet_card_pos`, `Matrix.antiDiagIndexSet_card`, `Matrix.antiDiagAvg_hankelLiftLin`, `Matrix.antiDiagAvg_isHankelMatrix`: exact anti-diagonal multiplicity formula, nonemptiness for `ℓ < q + K - 1`, left-inverse law, and Hankel consistency.
- `Matrix.frobenius_inner_hankelLiftLin`, `Matrix.frobenius_inner_sub_hankelLiftLin_antiDiagAvg`, `Matrix.frobenius_norm_sub_hankelLiftLin_sq`, `Matrix.frobenius_norm_sub_antiDiagAvg_le`, `Matrix.frobenius_norm_sub_hankelLiftLin_eq_iff`, `Matrix.isLeast_antiDiagAvg_frobenius`, `Matrix.isMin_frobenius_hankelSubspace_iff`, `Matrix.existsUnique_isMin_frobenius_hankelSubspace`, `Matrix.starProjection_hankelSubspace_eq`: fiberwise Frobenius pairing, residual orthogonality, Pythagorean splitting, unique least-squares Frobenius minimization, and identification with `Submodule.starProjection`.
- `Matrix.exists_antiDiagAvg_fin_two_three`, `Matrix.not_injective_hankelLiftLin_zero_left`: concrete `2 × 3` averaging witness and degenerate-dimension sharpness counterexample.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Beckermann & Townsend 2017](https://doi.org/10.1137/16m1096426), *On the Singular Values of Matrices with Displacement Structure*


### Finite Gauss–Jacobi Moment Factorization and Two-Half-Line Splitting for Hankel Matrices

`PaperLib.NumericalAnalysis.LinearAlgebra.HankelSingularValues.Quadrature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HankelSingularValues/Quadrature.lean) · 37 public theorems · 5 definitions · 786 lines

This module develops the finite-dimensional positive moment representation and two-half-line weighted Vandermonde Gram decomposition for real positive definite Hankel matrices:

1. **Hankel matrices, anti-diagonal invariance, and weighted Vandermonde factors** (`Matrix.hankelOfSeq`, `Matrix.IsHankelMatrix`, `Matrix.weightedVandermonde`, `Matrix.hankelSignDiag`, `Matrix.vandermondeHankel`): structural anti-diagonal characterization `i₁ + j₁ = i₂ + j₂ → H i₁ j₁ = H i₂ j₂`, equivalence with sequence generation `hankelOfSeq`, symmetry, cone closure, concrete `Fin 2` positive/negative witnesses, and the canonical strictly positive definite `n × n` integer-node Vandermonde Hankel matrix `vandermondeHankel n`.
2. **Finite-dimensional Gauss–Jacobi positive moment factorization** (`Matrix.IsHankelMatrix.exists_pos_vandermonde_factorization`, `Matrix.IsHankelMatrix.exists_gauss_jacobi_quadrature`): every `n × n` (`1 ≤ n`) positive definite real Hankel matrix `H` admits `n` pairwise distinct real nodes `x : Fin n → ℝ` (`Function.Injective x`) and strictly positive weights `w : Fin n → ℝ` (`0 < w l`) such that `H = (vandermonde x)ᵀ * diagonal w * vandermonde x`, i.e., `H i j = ∑ l : Fin n, w l * (x l) ^ (i.val + j.val)`, proved purely algebraically via the shifted symmetric Hankel matrix and symmetric Jacobi similarity without infinite Hamburger moment extensions.
3. **Two-half-line nonnegative Vandermonde splitting and spectral-norm monotonicity** (`Matrix.IsHankelMatrix.exists_half_line_splitting`): splitting the quadrature nodes across `[0, ∞)` and `(-∞, 0)` expresses any positive definite real Hankel matrix as `H = H₁ + hankelSignDiag n * H₂ * hankelSignDiag n`, where `H₁` and `H₂` are nonnegative-node weighted Vandermonde Gram matrices `(weightedVandermonde n w x)ᵀ * weightedVandermonde n w x` satisfying `(toEuclideanLin H₁).singularValues 0 ≤ (toEuclideanLin H).singularValues 0` and `(toEuclideanLin H₂).singularValues 0 ≤ (toEuclideanLin H).singularValues 0`.

**Main declarations**

- `Matrix.hankelOfSeq`, `Matrix.IsHankelMatrix`, `Matrix.isHankelMatrix_iff_exists_hankelOfSeq`, `Matrix.exists_isHankelMatrix_fin_two`, `Matrix.exists_not_isHankelMatrix_fin_two`.
- `Matrix.weightedVandermonde`, `Matrix.hankelSignDiag`, `Matrix.hankelSignDiag_mem_unitaryGroup`, `Matrix.vandermondeHankel`, `Matrix.posDef_vandermondeHankel`.
- `Matrix.singularValues_zero_le_of_posSemidef_sub`, `Matrix.IsHankelMatrix.exists_gauss_jacobi_quadrature`, `Matrix.IsHankelMatrix.exists_pos_vandermonde_factorization`, `Matrix.IsHankelMatrix.exists_half_line_splitting`.

**Sources**: [Golub & Meurant 2009](https://doi.org/10.1515/9781400833887), *Matrices, Moments and Quadrature with Applications*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Beckermann & Townsend 2017](https://doi.org/10.1137/16m1096426), *On the Singular Values of Matrices with Displacement Structure*


### Skew-Circulant Sylvester Displacement, Unitary Diagonalization, and ADI Spectral Separation

`PaperLib.NumericalAnalysis.LinearAlgebra.HankelSingularValues.SkewShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HankelSingularValues/SkewShift.lean) · 22 public theorems · 7 definitions · 737 lines

This module establishes the skew-circulant Sylvester displacement, complex unitary eigendecomposition, quadratic rational spectral separation, and geometric Alternating Direction Implicit (ADI) contraction bounds underlying unit-interval weighted Vandermonde singular-value decay:

1. **Real skew-circulant shift and rank-one Sylvester displacement** (`Matrix.skewShift`, `Matrix.diagonal_mul_weightedVandermonde_sub_mul_skewShift`, `Matrix.rank_diagonal_mul_weightedVandermonde_sub_mul_skewShift_le`): for `1 ≤ n` and `V = Matrix.weightedVandermonde n u t : Matrix (Fin m) (Fin n) ℝ`, `diagonal t * V - V * skewShift n` is a rank-`≤ 1` outer product.
2. **Complex unitary eigendecomposition of `skewShift n`** (`Matrix.skewShiftRoot`, `Matrix.skewShiftUnitary`, `Matrix.skewShiftUnitary_mem_unitaryGroup`, `Matrix.map_skewShift_mul_skewShiftUnitary`): `(skewShift n).map Complex.ofRealHom` is unitarily diagonalized by `U_{j, r} = (√n)⁻¹ * (star (ζ n r)) ^ j` at `ζ n r = exp(I * (2 r + 1) π / n)`.
3. **Quadratic rational spectral separation and ADI geometric shifts** (`Matrix.vandermondeQuadP₀`, `Matrix.vandermondeQuadQ₀`, `Matrix.vandermondeAdiSteps`, `Matrix.vandermondeAdiShift`, `Matrix.prod_abs_sub_div_add_vandermondeAdiShift_le`): `(P₀, Q₀)` with `δ = 1 / n ^ 2` maps `[0, 1]` into `[1 / (16 n ^ 2), 2]` and maps every `ζ n r` to `-μ_r` with `μ_r ∈ [1 / (16 n ^ 2), 2]`, while `p = ⌈log(32 n ^ 2)⌉₊ ≤ 9 log n` geometric shifts contract `[1 / (16 n ^ 2), 2]` by at most `1 / 3`.

**Main declarations**

- `Matrix.skewShift`, `Matrix.diagonal_mul_weightedVandermonde_sub_mul_skewShift`, `Matrix.rank_diagonal_mul_weightedVandermonde_sub_mul_skewShift_le`.
- `Matrix.skewShiftRoot`, `Matrix.skewShiftUnitary`, `Matrix.skewShiftUnitary_mem_unitaryGroup`, `Matrix.map_skewShift_mul_skewShiftUnitary`.
- `Matrix.vandermondeQuadP₀`, `Matrix.vandermondeQuadQ₀`, `Matrix.eval_vandermondeQuadP₀_div_mem_Icc`, `Matrix.aeval_skewShiftRoot_vandermondeQuadQ₀_ne_zero`, `Matrix.exists_skewShiftRoot_quad_ratio_mem_Icc`.
- `Matrix.vandermondeAdiSteps`, `Matrix.one_le_vandermondeAdiSteps`, `Matrix.vandermondeAdiSteps_le_nine_mul_log`, `Matrix.vandermondeAdiShift`, `Matrix.vandermondeAdiShift_pos`, `Matrix.prod_abs_sub_div_add_vandermondeAdiShift_le`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Beckermann & Townsend 2017](https://doi.org/10.1137/16m1096426), *On the Singular Values of Matrices with Displacement Structure*


### Exponential Singular-Value Decay for Unit-Interval Weighted Vandermonde Matrices

`PaperLib.NumericalAnalysis.LinearAlgebra.HankelSingularValues.VandermondeDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HankelSingularValues/VandermondeDecay.lean) · 4 public theorems · 2 definitions · 657 lines

This module proves exponential singular-value decay for real weighted Vandermonde matrices `V = Matrix.weightedVandermonde n u t : Matrix (Fin m) (Fin n) ℝ` with unit-interval nodes `t l ∈ [0, 1]` and column count `2 ≤ n`:

1. **Pure-`ℝ` matrix polynomial displacement rank telescoping** (`Matrix.vandermondeAdiPolyP`, `Matrix.vandermondeAdiPolyQ`, `Matrix.rank_vandermondeAdiPoly_displacement_le`): composing `q` repetitions of the `p = Matrix.vandermondeAdiSteps n` ADI shifts produces real matrix polynomials `P` and `Q` satisfying `(P(diagonal t) * V * Q(skewShift n) - Q(diagonal t) * V * P(skewShift n)).rank ≤ 2 * q * p`.
2. **Real operator-norm contraction via complex unitary lifting and Eckart–Young bound** (`Matrix.singularValues_weightedVandermonde_le`): inverting `Q(diagonal t)` (positive diagonal) and `P(skewShift n)` (nonvanishing complex spectrum on `Matrix.skewShiftRoot n`) yields `‖toEuclideanCLM (Q(diagonal t)⁻¹ * P(diagonal t))‖ ≤ (1 / 3) ^ q` and `‖toEuclideanCLM (Q(skewShift n) * P(skewShift n)⁻¹)‖ ≤ (1 / 3) ^ q`, whence `(toEuclideanLin (weightedVandermonde n u t)).singularValues (2 * q * p) ≤ (1 / 9) ^ q * (toEuclideanLin (weightedVandermonde n u t)).singularValues 0`.

**Main declarations**

- `Matrix.vandermondeAdiPolyP`, `Matrix.vandermondeAdiPolyQ`, `Matrix.rank_vandermondeAdiPoly_displacement_le`, `Matrix.singularValues_weightedVandermonde_le`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Beckermann & Townsend 2017](https://doi.org/10.1137/16m1096426), *On the Singular Values of Matrices with Displacement Structure*


### Vectorization, Structure Matrix, and Kronecker Action for Hankel Matrices

`PaperLib.NumericalAnalysis.LinearAlgebra.HankelStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HankelStructure.lean) · 86 public theorems · 10 definitions · 934 lines

This module develops column-major linear vectorization, the binary Hankel structure matrix `S ∈ {0, 1}^{n² × (2n - 1)}`, its positive definite diagonal Gram matrix `Sᵀ * S`, Kronecker-vectorization identities for the Hankel action matrix `C(x) = (I_n ⊗ xᵀ) S`, and nonnegative eigenpair incompatibility:

1. **Column-major linear vectorization** (`Matrix.vecFin`, `Matrix.unvecFin`, `Matrix.vecFinLinearEquiv`, `Matrix.inner_toLp_vecFin`, `Matrix.norm_toLp_vecFin`, `Matrix.norm_unvecFin`, `Matrix.vecFin_dotProduct_vecFin`, `Matrix.star_vecFin_dotProduct_vecFin`): linear equivalence between `Matrix (Fin m) (Fin n) R` and `Fin (n * m) → R` via `finProdFinEquiv`, preserving the Frobenius inner product, Frobenius norm, and trace pairings `(Aᵀ * B).trace` and `(Aᴴ * B).trace`.
2. **Anti-diagonal parametrization and Hankel subspace dimension** (`Matrix.hankelOfVec`, `Matrix.vecOfHankel`, `Matrix.hankelSubmodule`, `Matrix.hankelLinearEquiv`, `Matrix.finrank_hankelSubmodule`): canonical linear isomorphism between `Fin (2 * n - 1) → R` and the `R`-submodule of `n × n` Hankel matrices, proving `Module.finrank F (hankelSubmodule n F) = 2 * n - 1` for every field `F` and every `n : ℕ` (including `n = 0`).
3. **Binary Hankel structure matrix and Gram positive definiteness** (`Matrix.hankelStructureMatrix`, `Matrix.hankelStructureMatrix_mulVec`, `Matrix.isHankelMatrix_iff_exists_vecFin_eq`, `Matrix.entrywiseNonneg_add_unvecFin_iff`, `Matrix.antiDiagCount`, `Matrix.transpose_hankelStructureMatrix_mul_self`, `Matrix.posDef_transpose_hankelStructureMatrix_mul_self`, `Matrix.mulVec_injective_hankelStructureMatrix`, `Matrix.norm_sq_hankelStructureMatrix_mulVec`, `Matrix.frobenius_norm_sq_unvecFin_hankelStructureMatrix_mulVec`): parametrization `vecFin (hankelOfVec n c) = S *ᵥ c` and exact diagonal Gram factorization `Sᵀ * S = diagonal (fun k ↦ min (k + 1) (2 * n - 1 - k))`, which is strictly positive definite over `ℝ` for every `n : ℕ`.
4. **Kronecker-vectorization identities and Hankel action matrix** (`Matrix.kronecker_row_one_mulVec_vec`, `Matrix.kronecker_one_row_mulVec_vec`, `Matrix.IsSymm.kronecker_one_row_mulVec_vec`, `Matrix.hankelActionMatrix`, `Matrix.hankelActionMatrix_mulVec_eq_unvecFin_mulVec`, `Matrix.hankelActionMatrix_map_mulVec_eq`): action of `(xᵀ ⊗ I_m)` and `(I_n ⊗ xᵀ)` on vectorized matrices and the identity `C(x) *ᵥ z = unvecFin n n (S *ᵥ z) *ᵥ x`, including its complexified real-perturbation form.
5. **Nonnegative eigenpair incompatibility and low-dimensional witnesses** (`Matrix.not_mulVec_eq_smul_of_nonneg_of_neg`, `Matrix.exists_spectralRadius_mulVec_eq_smul_of_nonneg_hankel`, `Matrix.exists_hankelStructureMatrix_witness_fin2`, `Matrix.exists_not_mem_range_hankelStructureMatrix_fin2`, `Matrix.exists_hankelActionMatrix_witness_fin2`, `Matrix.exists_hankelActionMatrix_kernel_witness_fin3`, `Matrix.exists_not_mulVec_eq_smul_hankel_fin3`): incompatibility of negative eigenvalues with nonzero entrywise nonnegative eigenvectors for nonnegative matrices and explicit `Fin 2` and `Fin 3` witnesses.

**Main declarations**

- `Matrix.vecFin`, `Matrix.unvecFin`, `Matrix.vecFinLinearEquiv`, `Matrix.inner_toLp_vecFin`, `Matrix.norm_toLp_vecFin`, `Matrix.norm_unvecFin`, `Matrix.vecFin_dotProduct_vecFin`, `Matrix.star_vecFin_dotProduct_vecFin`.
- `Matrix.hankelOfVec`, `Matrix.vecOfHankel`, `Matrix.hankelSubmodule`, `Matrix.hankelLinearEquiv`, `Matrix.finrank_hankelSubmodule`.
- `Matrix.hankelStructureMatrix`, `Matrix.hankelStructureMatrix_mulVec`, `Matrix.unvecFin_hankelStructureMatrix_mulVec`, `Matrix.isHankelMatrix_iff_exists_vecFin_eq`, `Matrix.entrywiseNonneg_add_unvecFin_iff`, `Matrix.antiDiagCount`, `Matrix.transpose_hankelStructureMatrix_mul_self`, `Matrix.posDef_transpose_hankelStructureMatrix_mul_self`, `Matrix.mulVec_injective_hankelStructureMatrix`, `Matrix.norm_sq_hankelStructureMatrix_mulVec`, `Matrix.frobenius_norm_sq_unvecFin_hankelStructureMatrix_mulVec`.
- `Matrix.kronecker_row_one_mulVec_vec`, `Matrix.kronecker_one_row_mulVec_vec`, `Matrix.IsSymm.kronecker_one_row_mulVec_vec`, `Matrix.vecFin_dotProduct_kronecker_mulVec_vecFin`, `Matrix.hankelActionMatrix`, `Matrix.hankelActionMatrix_mulVec_eq_unvecFin_mulVec`, `Matrix.hankelActionMatrix_map_mulVec_eq`.
- `Matrix.not_mulVec_eq_smul_of_nonneg_of_neg`, `Matrix.exists_spectralRadius_mulVec_eq_smul_of_nonneg_hankel`, `Matrix.exists_hankelStructureMatrix_witness_fin2`, `Matrix.exists_not_mem_range_hankelStructureMatrix_fin2`, `Matrix.exists_hankelActionMatrix_witness_fin2`, `Matrix.exists_hankelActionMatrix_kernel_witness_fin3`, `Matrix.exists_not_mulVec_eq_smul_hankel_fin3`.

**Sources**: [Heinig & Rost 1984](https://doi.org/10.1007/978-3-0348-6241-7), *Algebraic Methods for Toeplitz-like Matrices and Operators*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*


### Exponential Entry Decay for Inverses of Positive Definite Graph-Structured Matrices

`PaperLib.NumericalAnalysis.LinearAlgebra.HermitianInverseDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HermitianInverseDecay.lean) · 3 public theorems · 0 definitions · 678 lines

This module proves the Demko–Moss–Smith exponential off-diagonal decay theorem for the inverse of a real symmetric positive definite matrix whose sparsity pattern is supported on a simple graph.

**Main declarations**

- `Matrix.IsHermitian.abs_inv_entry_le_decay_of_ne`: for a real symmetric positive definite matrix `H` with eigenvalues in `[a, b]` (`0 < a ≤ b`) supported on a simple graph `G`, every pair of distinct reachable vertices `i ≠ j` satisfies `|(H⁻¹) i j| ≤ ((1 + √(b / a)) ^ 2 / (2 * b)) * λ ^ (G.dist i j)`, where `λ = (√(b / a) - 1) / (√(b / a) + 1)`.
- `Matrix.IsHermitian.abs_inv_entry_le_decay`: uniform Demko–Moss–Smith bound across all reachable vertex pairs (including the diagonal `i = j`) with constant `max (1 / a) ((1 + √(b / a)) ^ 2 / (2 * b))`.
- `Matrix.IsHermitian.inv_entry_eq_zero_of_not_reachable`: vanishing of `(H⁻¹) i j` when `i` and `j` lie in distinct connected components of `G`.

**Sources**: [Demko, Moss & Smith 1984](https://doi.org/10.1090/s0025-5718-1984-0758197-9), *Decay Rates for Inverses of Band Matrices*; [Benzi & Golub 1999](https://doi.org/10.1023/a:1022362401426), *Bounds for the Entries of Matrix Functions with Applications to Preconditioning*; [Golub & Meurant 2009](https://doi.org/10.1515/9781400833887), *Matrices, Moments and Quadrature with Applications*; [Mason & Handscomb 2002](https://doi.org/10.1201/9781420036114), *Chebyshev Polynomials*


### Row-Vector-Aware Hessenberg Compression and Locked Arnoldi Compression

`PaperLib.NumericalAnalysis.LinearAlgebra.HessenbergCompression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HessenbergCompression.lean) · 28 public theorems · 3 definitions · 875 lines

This module develops row-stacking (`Matrix.stackRow`), unitary upper-Hessenberg reduction fixing the last standard basis vector (`Matrix.exists_hessenberg_fixing_last`), simultaneous unitary upper-Hessenberg conjugation of a square block and compression of an accompanying row vector onto its final coordinate (`Matrix.exists_unitary_conj_isUpperHessenberg_and_row_eq_single_last`), the exact block-conjugation identity for upper two-block matrices stacked over a row, and the abstract locked-Hessenberg Arnoldi compression theorem on arbitrary modules, normed spaces, and inner product spaces.

**Main declarations**

- `Matrix.stackRow`, `Matrix.stackRow_def`, `Matrix.stackRow_apply_castSucc`, `Matrix.stackRow_apply_last`, `Matrix.topSquare_stackRow`, `Matrix.stackRow_mul`, `Matrix.isRectUpperHessenberg_stackRow_iff`: stacking a row vector beneath a matrix and characterizing rectangular upper-Hessenberg structure.
- `Matrix.exists_hessenberg_fixing_last`: unitary upper-Hessenberg reduction fixing the final coordinate vector `e_{q - 1}`.
- `Matrix.exists_unitary_conj_isUpperHessenberg_and_row_eq_single_last`: simultaneous unitary conjugation of `R` to upper-Hessenberg form and compression of row `a` to `β e_{q - 1}ᵀ` with `‖β‖ = ‖a‖₂`, preserving rectangular upper-Hessenberg form of `stackRow (Pᴴ * R * P) (a ᵥ* P)`.
- `Matrix.fromBlocks_zero₂₁_conj_blockDiag`, `Matrix.vecMul_sumElim_fromBlocks_blockDiag`, `Matrix.stackRow_fromBlocks_zero₂₁_conj_blockDiag`: exact block-conjugation identity by `blockDiag(I, P₂, 1)`.
- `Matrix.arnoldiCompressedBasis`, `Matrix.locked_arnoldi_eq`, `Matrix.active_arnoldi_eq`, `Matrix.locked_arnoldi_invariant_of_eq_zero`, `Matrix.norm_locked_arnoldi_residual_eq`, `Matrix.norm_locked_arnoldi_residual_le`, `Matrix.active_arnoldi_residual_eq_zero`, `Matrix.orthonormal_arnoldiCompressedBasis`, `Matrix.orthonormal_lastCases_arnoldiCompressedBasis`, `Matrix.exists_locked_hessenberg_arnoldi_compression`: abstract locked-Hessenberg Arnoldi compression with exact locked/active identities, exact invariant-pair limit, normed residual bounds, and orthonormality preservation.
- `Matrix.exists_stackRow_isRectUpperHessenberg_and_not_fin_two`, `Matrix.exists_hessenberg_compression_witness_fin_two`, `Matrix.exists_locked_arnoldi_compression_witness_fin_three`: concrete non-vacuity witnesses.

**Sources**: [Stewart 2002](https://doi.org/10.1137/s0895479800371529), *A Krylov-Schur Algorithm for Large Eigenproblems*; [Sorensen 1992](https://doi.org/10.1137/0613025), *Implicit Application of Polynomial Filters in a k-Step Arnoldi Method*; [Saad 2011](https://doi.org/10.1137/1.9781611970739), *Numerical Methods for Large Eigenvalue Problems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Kressner 2005](https://doi.org/10.1007/3-540-28502-4), *Numerical Methods for General and Structured Eigenvalue Problems*


### Spectral Conditioning, Weyl Extremal Bounds, and Hessian Condition Numbers

`PaperLib.NumericalAnalysis.LinearAlgebra.HessianConditioning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HessianConditioning.lean) · 26 public theorems · 0 definitions · 638 lines

This module develops spectral conditioning calculus for Hermitian and positive semidefinite matrices over `[RCLike 𝕜]` and `ℝ` using canonical `Matrix.IsHermitian.minEigenvalue`, `Matrix.IsHermitian.maxEigenvalue`, `CFC.sqrt`, and `Matrix.l2CondNumber`, verified under standard Lean axioms:

1. **Scaling, identity shifts, rank deficiency, and squaring**:
- `Matrix.IsHermitian.maxEigenvalue_smul_of_nonneg` and `Matrix.IsHermitian.minEigenvalue_smul_of_nonneg`: nonnegative scalar multiplication scales both extreme eigenvalues by `c`.
- `Matrix.IsHermitian.maxEigenvalue_one_add` and `Matrix.IsHermitian.minEigenvalue_one_add`: adding the identity matrix shifts both extreme eigenvalues by `1`.
- `Matrix.PosSemidef.minEigenvalue_eq_zero_of_rank_lt` and `Matrix.PosSemidef.minEigenvalue_eq_zero_of_not_injective`: rank deficiency or non-injectivity of `A.mulVec` forces `minEigenvalue = 0` for positive semidefinite `A`.
- `Matrix.PosSemidef.maxEigenvalue_pow_two` and `Matrix.PosSemidef.minEigenvalue_pow_two`: squaring a real positive semidefinite matrix squares both extreme eigenvalues.
2. **Reindexing invariance**:
- `Matrix.IsHermitian.eigenvalues₀_submatrix`, `Matrix.IsHermitian.maxEigenvalue_reindex`, `Matrix.IsHermitian.minEigenvalue_reindex`, and `Matrix.PosDef.l2CondNumber_reindex`: invariance of sorted eigenvalues, extreme eigenvalues, and Euclidean condition number under index equivalences.
3. **Weyl's additive eigenvalue inequalities**:
- `Matrix.IsHermitian.eigenvalues₀_add_le_add_maxEigenvalue` and `Matrix.IsHermitian.minEigenvalue_add_eigenvalues₀_le_add`: indexwise Weyl shifts.
- `Matrix.IsHermitian.maxEigenvalue_add_ge_max` and `Matrix.IsHermitian.minEigenvalue_add_le_min`: two-branch extremal Weyl bounds for sums of Hermitian matrices.
4. **Wang–Zhang product eigenvalue bounds**:
- `Matrix.PosSemidef.maxEigenvalue_sqrt_sandwich_comm`, `Matrix.PosSemidef.maxEigenvalue_sqrt_mul_mul_sqrt_le`, and `Matrix.PosSemidef.le_maxEigenvalue_sqrt_mul_mul_sqrt`: commutativity and upper/lower bounds on the largest eigenvalue of `CFC.sqrt A₁ * A₂ * CFC.sqrt A₁`.
5. **Rectangular congruence spectral identity and bounds**:
- `Matrix.PosSemidef.maxEigenvalue_conjTranspose_mul_mul_eq`, `Matrix.PosSemidef.maxEigenvalue_conjTranspose_mul_mul_le`, and `Matrix.PosSemidef.maxEigenvalue_conjTranspose_mul_mul_ge`: identification of `λ_max(Uᴴ K U)` with `λ_max(CFC.sqrt (U Uᴴ) * K * CFC.sqrt (U Uᴴ))` and its multiplicative eigenvalue bounds.
6. **Hessian spectral condition-number bounds**:
- `Matrix.PosSemidef.l2CondNumber_one_add_of_minEigenvalue_eq_zero`: exact identity `κ₂(1 + M) = 1 + λ_max(M)` for singular positive semidefinite `M`.
- `Matrix.PosDef.l2CondNumber_inv_add_conjTranspose_mul_mul_le`, `Matrix.PosDef.l2CondNumber_inv_add_conjTranspose_mul_mul_ge_general`, and `Matrix.PosDef.l2CondNumber_inv_add_conjTranspose_mul_mul_ge`: upper and lower bounds on `κ₂(B⁻¹ + Hᴴ R⁻¹ H)` in terms of `κ₂(B)` and extreme eigenvalues of `B` and `Hᴴ R⁻¹ H`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsHermitian.maxEigenvalue_smul_of_nonneg`, `IsHermitian.minEigenvalue_smul_of_nonneg`, `IsHermitian.maxEigenvalue_one_add`, `IsHermitian.minEigenvalue_one_add`, `PosSemidef.minEigenvalue_eq_zero_of_rank_lt`, `PosSemidef.minEigenvalue_eq_zero_of_not_injective`, `PosSemidef.maxEigenvalue_pow_two`, `PosSemidef.minEigenvalue_pow_two`, `IsHermitian.eigenvalues₀_submatrix`, `IsHermitian.maxEigenvalue_reindex`, `IsHermitian.minEigenvalue_reindex`, `PosDef.l2CondNumber_reindex`, `IsHermitian.eigenvalues₀_add_le_add_maxEigenvalue`, `IsHermitian.minEigenvalue_add_eigenvalues₀_le_add`, `IsHermitian.maxEigenvalue_add_ge_max`, `IsHermitian.minEigenvalue_add_le_min`, `PosSemidef.maxEigenvalue_sqrt_sandwich_comm`, `PosSemidef.maxEigenvalue_sqrt_mul_mul_sqrt_le`, `PosSemidef.le_maxEigenvalue_sqrt_mul_mul_sqrt`, `PosSemidef.maxEigenvalue_conjTranspose_mul_mul_eq`, `PosSemidef.maxEigenvalue_conjTranspose_mul_mul_le`, `PosSemidef.maxEigenvalue_conjTranspose_mul_mul_ge`, `PosSemidef.l2CondNumber_one_add_of_minEigenvalue_eq_zero`, `PosDef.l2CondNumber_inv_add_conjTranspose_mul_mul_le`, `PosDef.l2CondNumber_inv_add_conjTranspose_mul_mul_ge_general`, `PosDef.l2CondNumber_inv_add_conjTranspose_mul_mul_ge`

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Hierarchical $\mathcal{H}^2$ Matrices, Block Cluster Bases, and Coarse-Grid Reductions

`PaperLib.NumericalAnalysis.LinearAlgebra.HierarchicalMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HierarchicalMatrix.lean) · 50 public theorems · 5 definitions · 770 lines

Algebraic, recursive, and positive-definite foundations for one-level and multilevel $\mathcal{H}^2$ (hierarchical block low-rank) matrices and Petrov–Galerkin / Galerkin coarse-grid reductions built directly on `Matrix.blockDiagonal'`, `Matrix.amgCoarseMatrix`, `Matrix.posDef_amgCoarseMatrix`, and `Matrix.energyQuad`:

1. **One-level near/far $\mathcal{H}^2$ decomposition (`Matrix.h2OneLevelMatrix`)**:
- `h2OneLevelMatrix D U S V = D + U * S * V` with definitional expansion, zero/identity simplifications, `transpose`, `conjTranspose`, `mulVec`, and entrywise `apply` formulas.
- Specialization to block-diagonal cluster bases `Matrix.blockDiagonal' u` and `Matrix.blockDiagonal' v` on sigma-indexed spaces `(Σ i, m i) → R`: diagonal and off-diagonal block evaluations (`h2OneLevelMatrix_blockDiagonal'_apply_eq`, `h2OneLevelMatrix_blockDiagonal'_apply_ne`), blockwise left- and right-isometry criteria (`transpose_blockDiagonal'_mul_blockDiagonal'_eq_one_iff`, `blockDiagonal'_mul_transpose_blockDiagonal'_eq_one_iff`), column-injectivity from left isometry (`injective_mulVec_of_transpose_mul_eq_one`), and blockwise injectivity (`injective_mulVec_blockDiagonal'_iff`, `injective_mulVec_blockDiagonal'`).
2. **Multilevel recursive $\mathcal{H}^2$ matrix trees (`Matrix.H2Mat`)**:
- Inductive tree `H2Mat R I` with `leaf` and `split` constructors, assembled operator `H2Mat.toMatrix`, `H2Mat.depth`, and recursive matrix-vector `H2Mat.downwardSweep` satisfying `H2Mat.downwardSweep_eq_toMatrix_mulVec`.
3. **Hierarchical Petrov–Galerkin and Galerkin coarse operators (`Matrix.amgCoarseMatrix`)**:
- General Petrov–Galerkin expansion (`Matrix.amgCoarseMatrix_h2OneLevel`), isometric collapse of far-field transfer factors (`Matrix.h2Coarse_eq_add_of_isometry`, `Matrix.h2Coarse_symm_eq_add_of_isometry`), and recursive depth-reducing preservation on `H2Mat.split` (`Matrix.amgCoarseMatrix_toMatrix_split_split`, `Matrix.amgCoarseMatrix_h2Mat_split_split`).
- Symmetry, Hermitianity, positive definiteness, and `energyQuad` inheritance (`Matrix.isSymm_h2OneLevel`, `Matrix.isHermitian_h2OneLevel`, `Matrix.posDef_h2OneLevel_of_posDef`, `Matrix.posDef_h2Coarse_of_posDef`, `Matrix.posDef_amgCoarseMatrix_blockDiagonal'`, `Matrix.PosDef.energyQuad_amgErrorPropagation_blockDiagonal'_le`).
4. **Nontrivial positive and negative witnesses over `ℝ`**:
- Positive `Fin 2 × Fin 2` → `Fin 2 × Fin 1` orthonormal cluster witness with SPD near+far operator `D + U * S * Uᵀ` and strictly smaller SPD coarse matrix `Uᵀ * D * U + S`, plus a depth-`2` multilevel coarsening witness.
- Negative witnesses for non-orthonormal transfer (`Uᵀ * U ≠ 1` failing exact `S` collapse) and rank-deficient block-diagonal transfer (one zero block breaking `PosDef` of `amgCoarseMatrix`).

**Main declarations**

- `Matrix.h2OneLevelMatrix`, `Matrix.h2OneLevelMatrix_def`, `Matrix.h2OneLevelMatrix_apply`, `Matrix.h2OneLevelMatrix_zero_D`, `Matrix.h2OneLevelMatrix_zero_U`, `Matrix.h2OneLevelMatrix_zero_S`, `Matrix.h2OneLevelMatrix_zero_V`, `Matrix.h2OneLevelMatrix_one_U_V`, `Matrix.h2OneLevelMatrix_transpose`, `Matrix.h2OneLevelMatrix_conjTranspose`, `Matrix.h2OneLevelMatrix_mulVec`, `Matrix.h2OneLevelMatrix_blockDiagonal'_apply`, `Matrix.h2OneLevelMatrix_blockDiagonal'_apply_eq`, `Matrix.h2OneLevelMatrix_blockDiagonal'_apply_ne`, `Matrix.transpose_blockDiagonal'_mul_blockDiagonal'_eq_one_iff`, `Matrix.blockDiagonal'_mul_transpose_blockDiagonal'_eq_one_iff`, `Matrix.conjTranspose_blockDiagonal'_mul_blockDiagonal'_eq_one_iff`, `Matrix.blockDiagonal'_mul_conjTranspose_blockDiagonal'_eq_one_iff`, `Matrix.injective_mulVec_of_transpose_mul_eq_one`, `Matrix.injective_mulVec_of_conjTranspose_mul_eq_one`, `Matrix.injective_mulVec_blockDiagonal'_iff`, `Matrix.injective_mulVec_blockDiagonal'`, `Matrix.H2Mat`, `Matrix.H2Mat.toMatrix`, `Matrix.H2Mat.depth`, `Matrix.H2Mat.downwardSweep`, `Matrix.H2Mat.downwardSweep_eq_toMatrix_mulVec`, `Matrix.amgCoarseMatrix_h2OneLevelMatrix`, `Matrix.amgCoarseMatrix_h2OneLevel`, `Matrix.h2Coarse_eq_add_of_isometry`, `Matrix.h2Coarse_symm_eq_add_of_isometry`, `Matrix.h2Coarse_eq_add_of_conjTranspose_isometry`, `Matrix.h2Coarse_hermitian_eq_add_of_isometry`, `Matrix.amgCoarseMatrix_toMatrix_split`, `Matrix.amgCoarseMatrix_toMatrix_split_split`, `Matrix.amgCoarseMatrix_h2Mat_split_split`, `Matrix.isSymm_h2OneLevel`, `Matrix.isHermitian_h2OneLevel`, `Matrix.posDef_h2OneLevel_of_posDef`, `Matrix.posDef_h2Coarse_of_posDef`, `Matrix.posDef_h2Coarse_of_isometry`, `Matrix.posDef_h2Coarse_transpose_of_isometry`, `Matrix.posDef_amgCoarseMatrix_blockDiagonal'`, `Matrix.PosDef.energyQuad_amgErrorPropagation_blockDiagonal'_le`, `Matrix.exists_h2Coarse_blockDiagonal'_posDef_witness`, `Matrix.exists_h2Mat_depth_two_coarsen_witness`, `Matrix.exists_nonIsometry_amgCoarseMatrix_ne`, `Matrix.exists_blockDiagonal'_not_injective_not_posDef`.

**Sources**: [Hackbusch 2015](https://doi.org/10.1007/978-3-662-47324-5), *Hierarchical Matrices: Algorithms and Analysis*; [Börm 2010](https://doi.org/10.4171/091), *Efficient Numerical Methods for Non-local Operators: H2-Matrix Compression, Algorithms and Analysis*; [Börm, Grasedyck & Hackbusch 2003](https://doi.org/10.1016/s0955-7997(02)00152-2), *Introduction to hierarchical matrices with applications*; [Hackbusch 1999](https://doi.org/10.1007/s006070050015), *A Sparse Matrix Arithmetic Based on H-Matrices. Part I: Introduction to H-Matrices*


### Hierarchical Tucker Dimension Trees, Subset Matricizations, and HT-HOSVD Truncation

`PaperLib.NumericalAnalysis.LinearAlgebra.HierarchicalTucker.BinaryPartitionTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HierarchicalTucker/BinaryPartitionTree.lean) · 108 public theorems · 32 definitions · 1,467 lines

Reusable infrastructure for the Hierarchical Tucker (HT) tensor format inside `namespace HierarchicalTucker`:

1. **Dimension trees (`HierarchicalTucker.BinaryDimTree`)**: Inductive binary partition trees over finite mode-index subsets `S : Finset (Fin d)` with nonempty disjoint sibling splits, node/leaf/internal-node collections, completeness and singleton-leaf predicates, cardinality laws, and the canonical 4D `unsplitTree4` and `splitTree4` architectures.
2. **Subset (`t`-mode) matricization and mode projections (`modeMatricize`, `applyModeProj`)**: Canonical index splitting `splitEquiv` between `(j : Fin d) → Fin (n j)` and `SubIdx n t × CompIdx n t`, Frobenius-isometric matricization and unmatricization, symmetric idempotent mode-`t` projection calculus, disjoint-mode commutation, and Kronecker joint mode projectors on `s ∪ t`.
3. **Rank-`r` left-singular orthogonal projector and HT-HOSVD truncation (`leftTruncProj`, `htProj`, `htTrunc`)**: Symmetric idempotent rank-`r` left-singular projectors spanning the top `r` left singular vectors, Eckart–Young Frobenius tail identity, singular-value contraction under orthogonal projections, bottom-up HT-HOSVD projection `htTrunc`, Grasedyck's Frobenius error bound, leading-discarded-singular-value corollary, and exact recovery for low-rank and rank-1 tensors.
4. **Storage degrees of freedom (`htDof`) and concrete `2 × 2 × 2 × 2` witnesses**: Recursive hierarchical Tucker DOF count, `O(d N r + (d - 2) r^3 + r^2)` bound for complete singleton-leaf trees, and concrete `2 × 2 × 2 × 2` witnesses on `unsplitTree4` and `splitTree4`.

**Main declarations**

- `HierarchicalTucker.PartitionTree`, `HierarchicalTucker.BinaryDimTree`, `HierarchicalTucker.BinaryDimTree.leaf`, `HierarchicalTucker.BinaryDimTree.node`, `HierarchicalTucker.BinaryDimTree.nodes`, `HierarchicalTucker.BinaryDimTree.leaves`, `HierarchicalTucker.BinaryDimTree.internalNodes`, `HierarchicalTucker.BinaryDimTree.IsComplete`, `HierarchicalTucker.BinaryDimTree.IsSingletonLeaf`, `HierarchicalTucker.unsplitTree4`, `HierarchicalTucker.splitTree4`.
- `HierarchicalTucker.SubIdx`, `HierarchicalTucker.CompIdx`, `HierarchicalTucker.splitEquiv`, `HierarchicalTucker.modeMatricize`, `HierarchicalTucker.modeUnmatricize`, `HierarchicalTucker.frobNorm_modeMatricize`, `HierarchicalTucker.applyModeProj`, `HierarchicalTucker.applyModeProj_comm`.
- `HierarchicalTucker.leftTruncProj`, `HierarchicalTucker.frobNorm_sub_leftTruncProj_mul_sq`, `HierarchicalTucker.singularValues_mul_le_of_isSymm_idemp`, `HierarchicalTucker.htProj`, `HierarchicalTucker.htTrunc`, `HierarchicalTucker.norm_sub_htTrunc_sq_le`, `HierarchicalTucker.norm_sub_htTrunc_le`, `HierarchicalTucker.norm_sub_htTrunc_le_const_mul_sup`, `HierarchicalTucker.htTrunc_outerProd`.
- `HierarchicalTucker.htDof`, `HierarchicalTucker.htDof_le_of_singletonLeaf`, `HierarchicalTucker.rankOneWitness4`, `HierarchicalTucker.rankTwoWitness4`.

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Grasedyck 2010](https://doi.org/10.1137/090764189), *Hierarchical Singular Value Decomposition of Tensors*; [Hackbusch & Kühn 2009](https://doi.org/10.1007/s00041-009-9094-9), *A New Scheme for the Tensor Representation*


### Hierarchical Tucker Dimension Trees, Basis Trees, and Layer Factorization

`PaperLib.NumericalAnalysis.LinearAlgebra.HierarchicalTucker.DimTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HierarchicalTucker/DimTree.lean) · 80 public theorems · 36 definitions · 1,168 lines

Foundational infrastructure for the Hierarchical Tucker (HT) tensor format inside `namespace PaperLib.HierarchicalTucker`:

1. **Binary dimension trees (`DimTree`)**: leaf and node counts (`numLeaves`, `numNodes`), tree depths (`depth`, `minDepth`), balancedness (`IsBalanced`), leaf lists and mode-validity (`leaves`, `ValidModes`), depth-layer node counts (`layerNodeCount`), and the canonical logarithmic-depth balanced binary tree construction (`DimTree.balanced`).
2. **Tree-shaped multi-indices (`DimTree.Index`)**: recursive Cartesian product multi-indices indexed by `DimTree (Fin d)` with canonical equivalence `DimTree.indexEquiv` to flat multi-indices `(j : Fin d) → Fin (n j)`, tensor transport `DimTree.tensorEquiv`, rank-1 `DimTree.treeOuterProd`, and Frobenius inner-product and norm preservation.
3. **HT rank trees and basis trees (`RankTree`, `HTBasisTree`)**: explicit tree-structured rank assignments `RankTree t` and leaf/transfer matrix hierarchies `HTBasisTree n rt`, recursive basis matrix `HTBasisTree.basisMat`, subtree/node orthonormality (`HTBasisTree.IsOrthonormal`), layerwise index types (`RankTree.LayerIndex`) and Kronecker layer transition matrices (`HTBasisTree.layerMat`), and the telescopic layer-product factorization `HTBasisTree.prod_layerMat_eq_basisMat` (together with the internal-node tail factorization `HTBasisTree.prod_layerMat_node_tail_eq_kronecker`).

**Main definitions**

- `PaperLib.HierarchicalTucker.DimTree`, `DimTree.numLeaves`, `DimTree.numNodes`, `DimTree.depth`, `DimTree.minDepth`, `DimTree.IsBalanced`, `DimTree.leaves`, `DimTree.ValidModes`, `DimTree.layerNodeCount`, `DimTree.balanced`.
- `DimTree.Index`, `DimTree.indexEquiv`, `DimTree.tensorEquiv`, `DimTree.treeOuterProd`.
- `PaperLib.HierarchicalTucker.RankTree`, `RankTree.LayerIndex`, `RankTree.layerIndexEquivOfDepthLt`, `PaperLib.HierarchicalTucker.HTBasisTree`, `HTBasisTree.basisMat`, `HTBasisTree.IsOrthonormal`, `HTBasisTree.layerMat`, `HTBasisTree.layerProd`, `HTBasisTree.layerTailProd`.

**Main results**

- `PaperLib.HierarchicalTucker.DimTree.numNodes_eq_two_mul_numLeaves_sub_one`, `DimTree.numLeaves_eq_of_validModes`, `DimTree.exists_node_of_two_le_numLeaves`, `DimTree.sum_layerNodeCount_eq_numNodes`, `DimTree.sum_layerNodeCount_Icc_one_eq`, `DimTree.validModes_balanced`, `DimTree.isBalanced_balanced`, `DimTree.depth_balanced_eq_clog`.
- `PaperLib.HierarchicalTucker.DimTree.frobeniusInner_tensorEquiv`, `DimTree.frobeniusNorm_tensorEquiv`, `DimTree.frobeniusNorm_submatrix_indexEquiv`.
- `PaperLib.HierarchicalTucker.RankTree.layerIndex_eq_index_of_depth_lt`, `PaperLib.HierarchicalTucker.HTBasisTree.isOrthonormalCols_basisMat`, `HTBasisTree.isOrthonormalCols_layerMat`, `HTBasisTree.prod_layerMat_eq_basisMat`, `HTBasisTree.prod_layerMat_node_tail_eq_kronecker`.

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Hackbusch & Kühn 2009](https://doi.org/10.1007/s00041-009-9094-9), *A New Scheme for the Tensor Representation*; [Grasedyck 2010](https://doi.org/10.1137/090764189), *Hierarchical Singular Value Decomposition of Tensors*


### Hierarchical Tucker Dimension Trees

`PaperLib.NumericalAnalysis.LinearAlgebra.HierarchicalTucker.DimensionTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HierarchicalTucker/DimensionTree.lean) · 15 public theorems · 8 definitions · 389 lines

Dimension trees for Hierarchical Tucker (HT) tensor decompositions on a finite mode set `ι` (Grasedyck 2010, Definition 3.1; Hackbusch 2012, Definition 11.1), together with bottom-up post-order traversals, balanced binary dimension trees on `Fin n`, and HT parameter storage counts.

**Main declarations**

- `HierarchicalTucker.DimensionTree`: laminar finite tree of nonempty mode subsets containing the full mode set `Finset.univ` and every singleton `{i}`.
- `HierarchicalTucker.DimensionTree.nonRootNodes`: non-root nodes `T.nodes.erase Finset.univ`.
- `HierarchicalTucker.DimensionTree.bottomUpList`: cardinality-nondecreasing traversal of `T.nonRootNodes` ensuring every proper descendant precedes its ancestors.
- `HierarchicalTucker.DimensionTree.balancedBinary`: canonical balanced binary dimension tree on `Fin n` (`0 < n`) with at most `2 * n` nodes.
- `HierarchicalTucker.htStorageCount`, `HierarchicalTucker.htStorageCount_le_uniform`: HT parameter count and cubic-rank scaling bound.

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Grasedyck 2010](https://doi.org/10.1137/090764189), *Hierarchical Singular Value Decomposition of Tensors*


### Constructive Leaves-to-Root Hierarchical Tucker SVD Error Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.HierarchicalTucker.ErrorBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HierarchicalTucker/ErrorBound.lean) · 15 public theorems · 15 definitions · 1,322 lines

This module develops the bottom-up Hierarchical Tucker frontier tree (`PaperLib.HierarchicalTucker.PartialHT`), single-layer and multi-layer constructive runners (`PaperLib.HierarchicalTucker.stepPartialHT`, `PaperLib.HierarchicalTucker.runPartialHT`, `PaperLib.HierarchicalTucker.runPartialHTBuildFromInit`, `PaperLib.HierarchicalTucker.runPartialHTBuildFromInit_spec`), and the constructive leaves-to-root HT-SVD approximation theorems for order-`d` tensors (`2d - 3` error terms) inside `namespace PaperLib.HierarchicalTucker`.

**Main definitions**

- `PaperLib.HierarchicalTucker.PartialHT`, `PaperLib.HierarchicalTucker.PartialHT.FrontierIndex`, `PaperLib.HierarchicalTucker.PartialHT.basisMat`, `PaperLib.HierarchicalTucker.PartialHT.IsOrthonormal`, `PaperLib.HierarchicalTucker.PartialHT.closeOne`, `PaperLib.HierarchicalTucker.PartialHT.init`, `PaperLib.HierarchicalTucker.PartialHT.frontierIndexEquivOfDepthLt`, `PaperLib.HierarchicalTucker.PartialHT.AgreesFrom`, `PaperLib.HierarchicalTucker.PartialHT.AgreesFrom.frontierEquiv`.
- `PaperLib.HierarchicalTucker.truncSVDOnFrontier`, `PaperLib.HierarchicalTucker.stepPartialHTBuild`, `PaperLib.HierarchicalTucker.runPartialHTBuild`, `PaperLib.HierarchicalTucker.runPartialHTBuildFromInit`.

**Main results**

- `PaperLib.HierarchicalTucker.PartialHT.isOrthonormalCols_basisMat`, `PaperLib.HierarchicalTucker.PartialHT.isOrthonormal_closeOne`, `PaperLib.HierarchicalTucker.PartialHT.basisMat_closeOne`, `PaperLib.HierarchicalTucker.PartialHT.isOrthonormal_init`, `PaperLib.HierarchicalTucker.PartialHT.basisMat_eq_one_submatrix_of_depth_lt`.
- `PaperLib.HierarchicalTucker.truncSVDOnFrontier_spec`, `PaperLib.HierarchicalTucker.stepPartialHT`, `PaperLib.HierarchicalTucker.runPartialHT`, `PaperLib.HierarchicalTucker.runPartialHTBuildFromInit_spec`.
- `PaperLib.HierarchicalTucker.ht_total_error_of_nodewise_bound`, `PaperLib.HierarchicalTucker.exists_ht_leaves_to_root_nodewise`.

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Grasedyck 2010](https://doi.org/10.1137/090764189), *Hierarchical Singular Value Decomposition of Tensors*


### Frobenius Error-Truncated SVD, Orthogonal Expansion, and Row Zero-Padding

`PaperLib.NumericalAnalysis.LinearAlgebra.HierarchicalTucker.FrobTruncatedSVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HierarchicalTucker/FrobTruncatedSVD.lean) · 36 public theorems · 7 definitions · 752 lines

Flags: 1 formalization caveat

This module develops Frobenius error-truncated singular value decompositions (`PaperLib.Matrix.IsFrobTruncatedSVD`), unconditional existence and column-space inclusion, incremental orthogonal column expansion (`PaperLib.Matrix.concatCols_isOrthonormalCols_of_isFrobTruncatedSVD`), and row zero-padding (`PaperLib.Matrix.zeroPadRows`, `PaperLib.Matrix.padPairRows`) inside `namespace PaperLib.Matrix`.

**Main definitions**

- `PaperLib.Matrix.frobTruncTailSum`: tail sum of squared singular values beyond rank `r`.
- `PaperLib.Matrix.frobTruncRank`: minimal truncation rank at Frobenius tolerance `tol`.
- `PaperLib.Matrix.IsFrobTruncatedSVD`: Frobenius error-truncated SVD column basis predicate.
- `PaperLib.Matrix.zeroPadRows`, `PaperLib.Matrix.padPairRows`: row zero-padding operators.

**Main results**

- `PaperLib.Matrix.exists_isFrobTruncatedSVD`, `PaperLib.Matrix.exists_svd_pair_approx`: unconditional existence of one-sided and two-sided Frobenius truncated SVDs.
- `PaperLib.Matrix.frobenius_inner_proj_residual_eq_zero`, `PaperLib.Matrix.frobeniusNorm_proj_eq`, `PaperLib.Matrix.sq_frobeniusNorm_sub_proj_eq_sub_sq`: orthogonal projection and Pythagorean identities.
- `PaperLib.Matrix.concatCols_mul_transpose`, `PaperLib.Matrix.concatCols_isOrthonormalCols_of_orth`, `PaperLib.Matrix.concatCols_isOrthonormalCols_of_isFrobTruncatedSVD`: incremental orthogonal column expansion.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Grasedyck 2010](https://doi.org/10.1137/090764189), *Hierarchical Singular Value Decomposition of Tensors*


### Hierarchical Tucker Matricization and Hierarchical SVD Truncation

`PaperLib.NumericalAnalysis.LinearAlgebra.HierarchicalTucker.HSVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HierarchicalTucker/HSVD.lean) · 23 public theorems · 18 definitions · 1,420 lines

Multi-index tensor matricization `X^{(t)}(\Psi)` across bipartitions `(t, \bar{t})` of a finite mode set `ι` (Grasedyck 2010, Definition 3.3), hierarchical singular values `\sigma_\alpha^{(t)}`, fixed-rank Hierarchical Tucker (HT) classes, bottom-up Hierarchical Singular Value Decomposition (HSVD) truncation `\Pi_r` (Grasedyck 2010, Algorithm 2), Grasedyck's Frobenius tail truncation error bound (Grasedyck 2010, Theorem 3.11), and exponential approximation under exponential hierarchical spectral decay.

**Main declarations**

- `HierarchicalTucker.TensorSpace`, `HierarchicalTucker.RowIdx`, `HierarchicalTucker.ColIdx`, `HierarchicalTucker.splitIndexEquiv`: multi-way tensor carrier and mode bipartition index splitting.
- `HierarchicalTucker.matricize`, `HierarchicalTucker.matricize_apply`, `HierarchicalTucker.matricizeLinearEquiv`, `HierarchicalTucker.frobenius_norm_matricize_sq`: mode-subset matricization and Euclidean/Frobenius norm preservation.
- `HierarchicalTucker.hsvdSingularValues`, `HierarchicalTucker.htRank`, `HierarchicalTucker.IsFixedRankHT`: hierarchical singular values, HT node ranks, and fixed-rank HT tensor classes.
- `HierarchicalTucker.nodeTruncProj`: single-node rank-`r` SVD truncation projector with Pythagorean norm splitting and rank/singular-value monotonicity across nested or disjoint nodes.
- `HierarchicalTucker.hsvdTrunc`, `HierarchicalTucker.isFixedRankHT_hsvdTrunc`, `HierarchicalTucker.norm_sub_hsvdTrunc_sq_le`, `HierarchicalTucker.norm_sub_hsvdTrunc_le_of_expDecay`: bottom-up HSVD truncation into fixed-rank HT tensors and rank-dependent approximation guarantees.

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Grasedyck 2010](https://doi.org/10.1137/090764189), *Hierarchical Singular Value Decomposition of Tensors*


### Multi-Mode Pythagorean Inequality and HT Layerwise Telescoping Residual Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.HierarchicalTucker.LayerResiduals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HierarchicalTucker/LayerResiduals.lean) · 21 public theorems · 7 definitions · 717 lines

This module develops batched mode unfoldings (`PaperLib.HierarchicalTucker.batchedModeUnfold`), the multi-mode Pythagorean projection inequality (`sq_frobeniusNorm_sub_transpose_modeKronOp_mul_le`, `twoMode_sq_frobeniusNorm_sub_kronecker_mul_le`), layerwise HT residual lists and contracted intermediate tensors (`HTBasisTree.layerResiduals`, `HTBasisTree.layerContracted`), telescoping Frobenius error bounds (`HTBasisTree.sq_frobeniusNorm_sub_basisMat_proj_le`, `HTBasisTree.sq_frobeniusNorm_sub_kronecker_basisMat_proj_le`), and sharp `2 × 2` witnesses inside `namespace PaperLib.HierarchicalTucker`.

**Main definitions**

- `PaperLib.HierarchicalTucker.batchedModeUnfold`, `PaperLib.HierarchicalTucker.flattenLeft`, `PaperLib.HierarchicalTucker.flattenRight`.
- `PaperLib.HierarchicalTucker.HTBasisTree.layerResiduals`, `PaperLib.HierarchicalTucker.HTBasisTree.layerContracted`.

**Main results**

- `PaperLib.HierarchicalTucker.frobeniusNorm_batchedModeUnfold`, `PaperLib.HierarchicalTucker.sq_frobeniusNorm_sub_transpose_modeKronOp_mul_le`.
- `PaperLib.HierarchicalTucker.frobeniusNorm_flattenLeft`, `PaperLib.HierarchicalTucker.frobeniusNorm_flattenRight`, `PaperLib.HierarchicalTucker.twoMode_sq_frobeniusNorm_sub_kronecker_mul_le`.
- `PaperLib.HierarchicalTucker.HTBasisTree.length_layerResiduals`, `PaperLib.HierarchicalTucker.HTBasisTree.sq_frobeniusNorm_sub_transpose_layerMat_succ_mul_le`, `PaperLib.HierarchicalTucker.HTBasisTree.sq_frobeniusNorm_sub_transpose_layerMat_mul_le`.
- `PaperLib.HierarchicalTucker.HTBasisTree.layerContracted_zero`, `PaperLib.HierarchicalTucker.HTBasisTree.layerContracted_one_node`, `PaperLib.HierarchicalTucker.HTBasisTree.sq_frobeniusNorm_sub_basisMat_proj_le`, `PaperLib.HierarchicalTucker.HTBasisTree.sq_frobeniusNorm_sub_kronecker_basisMat_proj_le`.

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Ballani, Grasedyck & Kluge 2013](https://doi.org/10.1016/j.laa.2011.08.010), *Black box approximation of tensors in hierarchical Tucker format*; [Grasedyck 2010](https://doi.org/10.1137/090764189), *Hierarchical Singular Value Decomposition of Tensors*


### Householder Reflections, Givens Rotations, and Unitary Hessenberg–QR Reduction

`PaperLib.NumericalAnalysis.LinearAlgebra.Householder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Householder.lean) · 74 public theorems · 10 definitions · 960 lines

Flags: 4 formalization caveats

This module develops rank-one Householder reflection matrices, planar Givens rotation matrices, cancellation-free coordinate elimination on Euclidean spaces, rectangular and thin QR factorizations, and unitary upper-Hessenberg and Hermitian tridiagonal reductions inside `namespace Matrix`.

**Main declarations**

- `Matrix.IsUnitaryCols`, `Matrix.IsUpperTrapezoidal`, `Matrix.IsTridiagonal`: rectangular unitary-column predicate `Qᴴ * Q = 1`, rectangular upper-trapezoidal predicate on `Fin m × Fin n`, and tridiagonal predicate on `Fin n × Fin n`, with `[Nontrivial]` witnesses.
- `Matrix.householder`, `Matrix.householderPhase`, `Matrix.householderTarget`, `Matrix.householderElimVec`: Householder reflection `I - (2 / ‖v‖²) v vᴴ`, Hermitian involution and unitary group membership, scalar invariance, real determinant `-1`, action on `v` and `v⊥`, and cancellation-free coordinate compression onto `EuclideanSpace.single k 1`.
- `Matrix.givensMatrix`, `Matrix.givensCos`, `Matrix.givensSin`: planar Givens rotation matrix, unitary group membership, determinant `1`, and constructive annihilation parameters.
- `Matrix.exists_qr_factorization`, `Matrix.exists_thin_qr_factorization`, `Matrix.thin_qr_unique`, `Matrix.exists_unitary_conj_isUpperHessenberg`, `Matrix.exists_unitary_conj_isTridiagonal_of_isHermitian`: full rectangular QR, thin QR with positive-diagonal uniqueness at full rank, and unitary Hessenberg and tridiagonal reductions.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Bindel, Demmel, Kahan & Marques 2002](https://doi.org/10.1145/567806.567809), *On computing Givens rotations reliably and efficiently*; [Demmel 1997](https://doi.org/10.1137/1.9781611971446), *Applied Numerical Linear Algebra*


### Factored Householder Orthogonal Complements and Matrix-Free Subspace Actions

`PaperLib.NumericalAnalysis.LinearAlgebra.HouseholderComplement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HouseholderComplement.lean) · 102 public theorems · 20 definitions · 1,095 lines

Flags: 1 formalization caveat

This module develops matrix-free rank-one Householder updates, sequential factored reflector products, column-eliminating Householder vector sequences, diagonal-unitary compression of orthonormal-column matrices over `ℝ` and `ℂ`, universal orthogonal-complement projector uniqueness, and exact matrix-free right and left actions against the trailing `(N - r)`-dimensional Householder orthogonal complement inside `namespace Matrix`.

**Main declarations**

- `Matrix.extractTrailingCols`, `Matrix.padTopZero`: trailing `(N - r)`-column extraction and zero-top-padded `N × p` block embedding for `r ≤ N`.
- `Matrix.householderBeta`, `Matrix.householderRightMul`, `Matrix.householderLeftMul`, `Matrix.householderSeqProd`, `Matrix.applyHouseholderRightSeq`, `Matrix.applyHouseholderLeftSeq`: unified Householder normalization scalar `β(u)`, single-step and `r`-step matrix-free right/left rank-one updates, and factored unitary reflector products.
- `Matrix.householderRankOneSeqFlops`, `Matrix.denseSeqMulFlops`, `Matrix.householderVecStorage`: arithmetic operation and factored-vector storage count formulas and strict complexity comparisons against dense reflector multiplication and dense storage.
- `Matrix.IsUpperTriangular.isDiag_of_mem_unitaryGroup`, `Matrix.concatOrthonormalCols`, `Matrix.mul_conjTranspose_add_complement_eq_one`, `Matrix.complement_mul_conjTranspose_eq_one_sub`: diagonal unitarity of upper-triangular unitary matrices and universal resolution of the identity `V₁ V₁ᴴ + W Wᴴ = 1` for arbitrary orthonormal complements.
- `Matrix.prependZeroEuclidean`, `Matrix.householderQRVecs`, `Matrix.householderLeadingCols`, `Matrix.householderComplement`, `Matrix.householderUpperFactor`, `Matrix.matrixFreeMulComplement`, `Matrix.matrixFreeComplementMul`: recursive column-eliminating Householder vector sequence, upper-trapezoidal QR compression, orthonormal complement projector decomposition, exact matrix-free products `A * V̂` and `V̂ * B`, and `[Nontrivial]` complex-phase and hypothesis-sharpness witnesses on `Matrix (Fin 2) (Fin 1) ℂ`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*


### Variance-Reduced Stochastic Trace Estimation (`Hutch++`)

`PaperLib.NumericalAnalysis.LinearAlgebra.HutchPP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/HutchPP.lean) · 33 public theorems · 3 definitions · 1,008 lines

Algebraic trace splitting, residual contraction, unbiasedness, high-probability relative error, and `O(√(log(1 / δ)) / ε + log(1 / δ))` matrix-vector query complexity for the `Hutch++` stochastic trace estimator on real positive semidefinite matrices:

1. **`Hutch++` operators and estimator**: range projector `Matrix.hutchPPRangeProj A S := (A * S).rangeProjector`, compressed residual `Matrix.hutchPPResidual A S := (1 - P) * A * (1 - P)`, and two-stage trace estimator `Matrix.hutchPPEst A S m G` combining the exact low-rank projection trace `(P * A * P).trace` with an `m`-sample Hutchinson estimate on `A.hutchPPResidual S`.
2. **Trace splitting, orthonormal compression, and residual contraction**: for every square matrix `A` and sketch `S`, `A.trace = (P * A * P).trace + (A.hutchPPResidual S).trace`; any factor `Q` with `Q * Qᵀ = P` (in particular any column-orthonormal basis of the range of `A * S`) satisfies `(Qᵀ * A * Q).trace = (P * A * P).trace`; `‖A.hutchPPResidual S‖_F ≤ ‖(1 - P) * A‖_F`; and `A.PosSemidef` implies `(A.hutchPPResidual S).PosSemidef`.
3. **Unbiasedness**: for every square matrix `A`, `0 < m`, and standard Gaussian probing matrix `G`, `hutchPPEst` has expectation `A.trace` both conditionally for any fixed sketch `S` and jointly for independent Gaussian matrices `(S, G)`.
4. **High-probability relative error and `O(1 / ε)` query complexity**: combining the positive semidefinite randomized range-finder Frobenius bound `‖(1 - P) * A‖_F ≤ 11 * A.trace / √k` with two-sided sub-gamma Gaussian Hutchinson concentration on `A.hutchPPResidual S` yields `(ε, δ)` relative trace approximation using `O(√(log(2 / δ)) / ε + log(2 / δ))` total matrix-vector queries for all `ε > 0` and `0 < δ < 1` (and `O(√(log(1 / δ)) / ε + log(1 / δ))` for `δ ≤ 1 / 2`).
5. **Non-vacuity witnesses**: explicit `2 × 2` deterministic 3–4–5 projector splitting and Gaussian probabilistic witnesses on `Matrix.diagonal ![3, 4]`.

**Main declarations**

- `Matrix.hutchPPRangeProj`, `Matrix.hutchPPResidual`, `Matrix.hutchPPEst`.
- `Matrix.trace_hutchPPRangeProj_mul_add_hutchPPResidual`, `Matrix.hutchPPEst_sub_trace`, `Matrix.rangeProjector_eq_mul_transpose_of_transpose_mul_self`, `Matrix.trace_conjTranspose_mul_mul_eq_hutchPPRangeProj`, `Matrix.trace_conjTranspose_mul_mul_eq_hutchPPRangeProj_of_orthonormal`, `Matrix.frobenius_norm_hutchPPResidual_le`, `Matrix.PosSemidef.hutchPPResidual_posSemidef`.
- `Matrix.integral_hutchPPEst_eq_trace_fixed`, `Matrix.integral_hutchPPEst_eq_trace_gaussian`.
- `Matrix.PosSemidef.measureReal_abs_hutchPPEst_sub_trace_le_ge_of_params`, `Matrix.PosSemidef.measureReal_abs_hutchPPEst_sub_trace_le_ge`, `Matrix.PosSemidef.measureReal_abs_hutchPPEst_sub_trace_lt_ge`, `Matrix.PosSemidef.exists_hutchPPEst_sample_complexity`.
- `Matrix.exists_hutchPP_splitting_witness_fin_two`, `Matrix.exists_hutchPP_gaussian_witness_fin_two`.

**Sources**: [Meyer, Musco, Musco & Woodruff 2021](https://doi.org/10.1137/1.9781611976496.16), *Hutch++: Optimal Stochastic Trace Estimation*; [Hutchinson 1990](https://doi.org/10.1080/03610919008812866), *A stochastic estimator of the trace of the influence matrix for Laplacian smoothing splines*; [Golub & Meurant 2009](https://doi.org/10.1515/9781400833887), *Matrices, Moments and Quadrature with Applications*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### In-Place Permutations and Transpose-LU Matrix-Vector Multiplication

`PaperLib.NumericalAnalysis.LinearAlgebra.InPlaceLU` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/InPlaceLU.lean) · 48 public theorems · 14 definitions · 855 lines

Reusable numerical linear algebra infrastructure for in-place permutation application, unit lower-triangular and transpose-LU factorizations, unconditional field existence of transpose-LU decompositions, and packed two-pass in-place matrix-vector multiplication:

1. **In-place permutation preparation and application**: `Matrix.swapVec`, forward swap schedule `Matrix.applyPermutation`, and cycle-following target computation `Matrix.preparePermutation` (`Matrix.preparePermStep`), with monotonicity `i ≤ preparePermutation σ i`, functional exactness `applyPermutation (preparePermutation σ) v = v ∘ σ`, and the `Equiv.Perm.permMatrix` bridge.
2. **Unit lower-triangular matrices and transpose-LU factorization**: `Matrix.IsUnitLowerTriangular` (reusing `Matrix.IsLowerTriangular`), `Matrix.IsTransposeLU` ($B^\top = P_\sigma L U$), the transposed product $B = U^\top L^\top P_\sigma^\top$, determinant formula, finite-order unit and nonzero pivots ($B^k = I$, $k > 0$), and unconditional existence `Matrix.exists_isTransposeLU` over any field.
3. **Packed storage and two-pass in-place matvec**: `Matrix.packTransposeLU`, forward unit-upper sweep `Matrix.applyUpperUnitInPlace` ($L^\top v$), backward lower sweep `Matrix.applyLowerInPlace` ($U^\top v$), combined `Matrix.applyMatrixInPlace`, and end-to-end exactness `Matrix.IsTransposeLU.applyMatrixInPlace_eq_mulVec`.
4. **Concrete `[Nontrivial]` witnesses on `Fin 2` over `ℤ`**: positive finite-order and pivoted witnesses, and negative witnesses for unit lower triangularity, non-upper-triangular $U$, and mandatory pivoting on the swap matrix.

**Main declarations**

- `Matrix.swapVec`, `Matrix.swapVec_def`, `Matrix.swapVec_apply`, `Matrix.swapVec_eq_update`, `Matrix.swapVec_self`, `Matrix.swapVec_swapVec`, `Matrix.swapVec_comm`, `Matrix.applyPermutation`, `Matrix.applyPermutation_def`, `Matrix.applyPermutation_id`, `Matrix.preparePermStep`, `Matrix.preparePermutation`, `Matrix.preparePermutation_def`, `Matrix.preparePermutation_ge`, `Matrix.applyPermutation_preparePermutation_eq_comp`, `Matrix.applyPermutation_preparePermutation_eq_mulVec`.
- `Matrix.IsUnitLowerTriangular`, `Matrix.isUnitLowerTriangular_def`, `Matrix.isUnitLowerTriangular_one`, `Matrix.IsUnitLowerTriangular.mul`, `Matrix.det_of_isUnitLowerTriangular`, `Matrix.IsTransposeLU`, `Matrix.isTransposeLU_def`, `Matrix.IsTransposeLU.eq_mul_transpose`, `Matrix.IsTransposeLU.det_eq`, `Matrix.isUnit_det_of_pow_eq_one`, `Matrix.IsTransposeLU.isUnit_diag_of_pow_eq_one`, `Matrix.IsTransposeLU.diag_ne_zero_of_pow_eq_one`, `Matrix.exists_isTransposeLU`.
- `Matrix.packTransposeLU`, `Matrix.packTransposeLU_def`, `Matrix.packTransposeLU_apply`, `Matrix.applyUpperUnitInPlace`, `Matrix.applyUpperUnitInPlace_apply`, `Matrix.applyUpperUnitInPlace_packTransposeLU`, `Matrix.applyLowerInPlace`, `Matrix.applyLowerInPlace_apply`, `Matrix.applyLowerInPlace_packTransposeLU`, `Matrix.applyMatrixInPlace`, `Matrix.applyMatrixInPlace_def`, `Matrix.IsTransposeLU.applyMatrixInPlace_eq_mulVec`.
- `Matrix.exists_isTransposeLU_orderThree_fin_two`, `Matrix.exists_isTransposeLU_swap_fin_two`, `Matrix.not_isUnitLowerTriangular_upper_fin_two`, `Matrix.not_isTransposeLU_of_not_isUpperTriangular_fin_two`, `Matrix.not_exists_isTransposeLU_one_swapMatrix_fin_two`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Demmel 1997](https://doi.org/10.1137/1.9781611971446), *Applied Numerical Linear Algebra*; [Watkins 2002](https://doi.org/10.1002/0471249718), *Fundamentals of Matrix Computations*


### Sparse Incomplete Cholesky Factorizations and Manteuffel's Shift Theorem

`PaperLib.NumericalAnalysis.LinearAlgebra.IncompleteCholesky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/IncompleteCholesky.lean) · 50 public theorems · 12 definitions · 885 lines

This module develops the mathematical theory of sparse incomplete Cholesky (`IC`) factorizations for real matrices indexed by an arbitrary finite linearly ordered type `I` inside `namespace Matrix`, verified under standard Lean axioms:

1. **Lower-triangular sparsity patterns**: `Matrix.IsLowerSparsityPattern` characterizing patterns `diagSparsity I ⊆ S ⊆ lowerTriangularSparsity I`, and the zero-fill sparsity pattern `Matrix.icZeroSparsity` (`IC(0)`) together with diagonal-perturbation invariance.
2. **Declarative incomplete Cholesky factorizations**: `Matrix.IsIncompleteCholesky`, establishing strict positivity of determinants, invertibility, positive-definiteness of the reconstructed preconditioner `L * Lᵀ`, exact recovery `L * Lᵀ = A` and `A.PosDef` on the full lower-triangular pattern when `A` is symmetric, and columnwise uniqueness (`Matrix.IsIncompleteCholesky.unique`).
3. **Constructive columnwise incomplete Cholesky recursion and breakdown-freedom**: `Matrix.icUnscaled`, `Matrix.icFactor`, `Matrix.IsICBreakdownFree`, and partial diagonal updates `Matrix.icDiagPartial`, proving the exact equivalence between existence of an incomplete Cholesky factor on `S` and strict positivity of all unscaled diagonal pivots.
4. **Manteuffel's shifted incomplete Cholesky theorem** (Manteuffel 1980): `Matrix.exists_shift_isIncompleteCholesky`, proving that for every real matrix `A`, lower sparsity pattern `S`, and pivot floor `τ > 0`, there exists `α₀ ≥ 0` such that every diagonal shift `A + α • 1` with `α ≥ α₀` satisfies `(A + α • 1).icUnscaled S j j ≥ τ` for all `j` and admits an incomplete Cholesky factorization on `S`.
5. **Dimension-3 and dimension-4 positive-definite witnesses**: a `3 × 3` symmetric positive definite integer matrix whose `IC(0)` factorization succeeds with nonzero dropped fill-in defect `L * Lᵀ ≠ A`, and a `4 × 4` symmetric positive-definite integer matrix whose unshifted `IC(0)` recursion breaks down with negative pivot `-8` at the final column while shifted `IC(0)` succeeds.

**Main declarations**

- **Lower sparsity patterns & `IC(0)`**: `Matrix.IsLowerSparsityPattern`, `Matrix.isLowerSparsityPattern_diagSparsity`, `Matrix.isLowerSparsityPattern_lowerTriangularSparsity`, `Matrix.icZeroSparsity`, `Matrix.isLowerSparsityPattern_icZeroSparsity`, `Matrix.icZeroSparsity_add_diagonal`, `Matrix.icZeroSparsity_add_smul_one`.
- **Declarative `IC` predicate & uniqueness**: `Matrix.IsIncompleteCholesky`, `Matrix.IsIncompleteCholesky.det_pos`, `Matrix.IsIncompleteCholesky.isUnit`, `Matrix.IsIncompleteCholesky.posDef_mul_transpose`, `Matrix.IsIncompleteCholesky.mul_transpose_eq_of_lowerTriangularSparsity`, `Matrix.IsIncompleteCholesky.posDef_of_lowerTriangularSparsity`, `Matrix.IsIncompleteCholesky.unique`.
- **Constructive `IC` factor, breakdown-freedom & partial pivots**: `Matrix.icUnscaled`, `Matrix.icFactor`, `Matrix.IsICBreakdownFree`, `Matrix.IsICBreakdownFree.isIncompleteCholesky_icFactor`, `Matrix.IsIncompleteCholesky.eq_icFactor_and_isICBreakdownFree`, `Matrix.exists_isIncompleteCholesky_iff`, `Matrix.icDiagPartial`, `Matrix.icDiagPartial_antitone`, `Matrix.icUnscaled_diag_le_icDiagPartial`, `Matrix.icDiagPartial_univ_eq_icUnscaled`.
- **Manteuffel shift theorem**: `Matrix.exists_shift_isIncompleteCholesky`.
- **Sharpness & breakdown witnesses**: `Matrix.icFillDefectMatrixFinThree`, `Matrix.exists_posDef_icZero_fill_defect_fin_three`, `Matrix.icBreakdownPosDefMatrixFinFour`, `Matrix.exists_posDef_not_isICBreakdownFree_icZero_fin_four`.

**Sources**: [Manteuffel 1980](https://doi.org/10.1090/s0025-5718-1980-0559197-0), *An Incomplete Factorization Technique for Positive Definite Linear Systems*; [Meijerink & van der Vorst 1977](https://doi.org/10.2307/2005786), *An Iterative Solution Method for Linear Systems of Which the Coefficient Matrix is a Symmetric M-Matrix*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Axelsson 1994](https://doi.org/10.1017/cbo9780511624100), *Iterative Solution Methods*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*


### Right-Multiplied, Incremental Block-Column, and Re-Orthogonalized Compact SVDs

`PaperLib.NumericalAnalysis.LinearAlgebra.IncrementalSVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/IncrementalSVD.lean) · 86 public theorems · 10 definitions · 956 lines

Deterministic block and subspace update operations for real compact singular value decompositions (`Matrix.CompactSVD`) inside `namespace Matrix`, building on `PaperLib.Analysis.Matrix.CompactSVD` and `PaperLib.LinearAlgebra.TensorProduct.Rank`.

**Main declarations**

- Right-multiplied SVD & zero-column compression: `CompactSVD.rightCore`, `CompactSVD.rightMul`, `CompactSVD.rightMul_eval`, `CompactSVD.IsCompactSVD.rightMul`, `CompactSVD.IsCompactSVD.rightCore_transpose_mul_self`, `mul_submatrix_mul_transpose_eq_of_zero_cols`, `trace_transpose_mul_self_submatrix_eq_of_zero_cols`.
- Incremental block-column SVD & head truncation: `colAppend`, `diagAppend`, `IsOrthonormalCols.diagAppend`, `IsOrthonormalCols.colAppend`, `orthComplCols`, `transpose_mul_orthComplCols_eq_zero`, `exists_orthComplCols_factor`, `CompactSVD.incrementalCore`, `CompactSVD.incrementalAssemble`, `CompactSVD.IsCompactSVD.incrementalAssemble`, `CompactSVD.IsCompactSVD.exists_incrementalSVD`, `CompactSVD.truncateHead`, `CompactSVD.isCompactSVD_truncateHead`, `CompactSVD.sum_sq_eval_sub_truncateHead_eval`.
- Subspace QR–SVD re-orthogonalization: `WithinOrthonormalDiagTol`, `IsOrthonormalCols.withinOrthonormalDiagTol`, `CompactSVD.reorthogonalize`, `CompactSVD.isCompactSVD_reorthogonalize`, `CompactSVD.withinOrthonormalDiagTol_reorthogonalize_U`, `mul_transpose_mul_eq_of_mul_eq_mul`, `left_factor_eq_and_proj_eq_of_mul_eq_mul`, `proj_and_compressed_eq_of_left_qr`.
- Witnesses: `exists_withinOrthonormalDiagTol_not_isOrthonormalCols_fin_two`, `exists_not_withinOrthonormalDiagTol_fin_two`, `exists_isCompactSVD_rightMul_fin_two`, `exists_not_isCompactSVD_rightMul_fin_two`, `exists_isCompactSVD_incrementalAssemble_fin_two`, `exists_not_isCompactSVD_incrementalAssemble_fin_two`.

**Sources**: [Brand 2005](https://doi.org/10.1016/j.laa.2005.07.021), *Fast low-rank modifications of the thin singular value decomposition*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*


### Indefinite Matrix Pencils, Normalized Signature Diagonalization, and Trace Minimization

`PaperLib.NumericalAnalysis.LinearAlgebra.IndefinitePencil.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/IndefinitePencil/Basic.lean) · 25 public theorems · 2 definitions · 1,156 lines

This module develops the spectral theory and variational trace characterization of real symmetric indefinite matrix pencils $(A, J_{n,d})$, where $A \in M_{(n+d) \times (n+d)}(\mathbb{R})$ is symmetric positive (semi)definite and $$J_{n,d} \coloneqq \mathrm{diag}(I_n, -I_d) \in M_{(\mathrm{Fin}\,n \oplus \mathrm{Fin}\,d) \times (\mathrm{Fin}\,n \oplus \mathrm{Fin}\,d)} (\mathbb{R})$$ is the canonical indefinite signature matrix (`Matrix.indefiniteSignature`):

1. **Indefinite signature matrix `Matrix.indefiniteSignature`**: block definition `Matrix.fromBlocks 1 0 0 (-1)`, entrywise `@[simp, grind =]` evaluation lemmas, symmetry and Hermiticity, involution `J_{n,d}^2 = 1`, unit determinant, and split quadratic form $x^{\top} J_{n,d} x = \sum_{i < n} x_{\mathrm{inl}(i)}^2 - \sum_{j < d} x_{\mathrm{inr}(j)}^2$.
2. **Simultaneous and $J_{n,d}$-normalized congruence diagonalization**: simultaneous congruence of a positive-definite matrix $A$ and a nonsingular symmetric matrix $B$, and—via Sylvester's law of inertia (`Matrix.IsHermitian.signature_congr`)—existence of an invertible $J_{n,d}$-orthogonal matrix $V$ ($V^{\top} J_{n,d} V = J_{n,d}$) diagonalizing $A > 0$ to $V^{\top} A V = \mathrm{diag}(|\lambda_1|, \dots, |\lambda_{n+d}|)$ with $n$ positive generalized eigenvalues and $d$ negative generalized eigenvalues satisfying $A v_k = \lambda_k J_{n,d} v_k$.
3. **Sorted generalized eigenvalues and Kovač-Striko–Veselić trace minimization**: sorted pencil eigenvalues `Matrix.indefinitePencilEigenvalues₀` defined from the symmetric congruence $A^{1/2} J_{n,d} A^{1/2}$, characteristic polynomial invariance $\det(t I - J_{n,d} A) = \det(t I - A^{1/2} J_{n,d} A^{1/2})$, Courant–Fischer inertia sign separation ($\lambda_0 \ge \dots \ge \lambda_{n-1} \ge 0 \ge \lambda_n \ge \dots \ge \lambda_{n+d-1}$, strict when $A > 0$), and the Kovač-Striko–Veselić variational trace bound $$-\sum_{j &lt; d} \lambda_{n + j}(A, J_{n,d}) \le \mathrm{tr}(X^{\top} A X)$$ for all $X \in M_{(n+d) \times d}(\mathbb{R})$ with $X^{\top} J_{n,d} X = -I_d$, together with exact attainment by generalized eigenvectors.

**Main declarations**

- `Matrix.PosDef.isSymm`: real positive-definite matrices are symmetric.
- `Matrix.indefiniteSignature`, `Matrix.indefiniteSignature_def`, `Matrix.indefiniteSignature_inl_inl`, `Matrix.indefiniteSignature_inl_inr`, `Matrix.indefiniteSignature_inr_inl`, `Matrix.indefiniteSignature_inr_inr`, `Matrix.isHermitian_indefiniteSignature`, `Matrix.isSymm_indefiniteSignature`, `Matrix.indefiniteSignature_mul_self`, `Matrix.isUnit_det_indefiniteSignature`, `Matrix.dotProduct_indefiniteSignature_mulVec`: canonical signature matrix $J_{n,d}$ and API.
- `Matrix.PosDef.exists_simultaneous_congruence_diag_of_isUnit`: simultaneous congruence diagonalization of an SPD matrix and a nonsingular symmetric matrix.
- `Matrix.PosDef.exists_indefiniteSignature_congruence_diag_pos`, `Matrix.PosDef.exists_indefiniteSignature_congruence_diag`: normalized $J_{n,d}$-orthogonal congruence diagonalization of an SPD matrix.
- `Matrix.indefinitePencilEigenvalues₀`, `Matrix.indefinitePencilEigenvalues₀_def`, `Matrix.indefinitePencilEigenvalues₀_antitone`, `Matrix.charpoly_indefiniteSignature_mul_eq`, `Matrix.indefinitePencilEigenvalues₀_nonneg`, `Matrix.indefinitePencilEigenvalues₀_nonpos`, `Matrix.PosDef.indefinitePencilEigenvalues₀_pos`, `Matrix.PosDef.indefinitePencilEigenvalues₀_neg`: sorted generalized eigenvalues, characteristic polynomial identity, and inertia sign separation.
- `Matrix.trace_transpose_mul_mul_ge_of_posSemidef`, `Matrix.trace_transpose_mul_mul_eq_of_eigenvectors`, `Matrix.PosDef.exists_eigenvectors_indefinitePencil`: Kovač-Striko–Veselić trace minimization and eigenvector attainment.

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Parlett 1998](https://doi.org/10.1137/1.9781611971163), *The Symmetric Eigenvalue Problem*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Onn, Steinhardt & Bojanczyk 1991](https://doi.org/10.1109/78.134396), *The hyperbolic singular value decomposition and applications*


### Hyperbolic CS Decomposition, Kantorovich Inequality, and Dimension-2 Witnesses

`PaperLib.NumericalAnalysis.LinearAlgebra.IndefinitePencil.HyperbolicCS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/IndefinitePencil/HyperbolicCS.lean) · 7 public theorems · 0 definitions · 675 lines

This module establishes the hyperbolic cosine–sine (CS) decomposition for $J_{n,d}$-isometric matrices, the classical Kantorovich inequality for symmetric positive-definite matrices, and non-vacuity and sharpness witnesses on `Fin 2`:

1. **Hyperbolic CS decomposition (`Matrix.exists_hyperbolicCS`, `Matrix.hyperbolicCS_converse`, `Matrix.hyperbolicCS_iff`)**: for $n \ge d$ and $X \in M_{(n+d) \times d}(\mathbb{R})$, $$X^{\top} J_{n,d} X = -I_d$$ holds if and only if there exist orthogonal matrices $Q, Z \in O(d)$, a column-orthonormal matrix $P \in M_{n \times d}(\mathbb{R})$ ($P^{\top} P = I_d$), and hyperbolic singular values $s, c \in \mathbb{R}^d$ satisfying $c_i^2 - s_i^2 = 1$, $s_i \ge 0$, and $c_i \ge 1$ such that $$X = \begin{pmatrix} P & 0 \\ 0 & Q \end{pmatrix} \begin{pmatrix} \mathrm{diag}(s) \\ \mathrm{diag}(c) \end{pmatrix} Z^{\top}.$$ The forward construction applies `Matrix.canonicalThinSVD` directly to the top $n \times d$ block of $X$ and recovers $Q$ from the bottom $d \times d$ block via $c_i = \sqrt{1 + s_i^2}$.
2. **Kantorovich inequality (`Matrix.PosDef.dotProduct_mulVec_mul_dotProduct_inv_mulVec_le`)**: for every real symmetric positive-definite matrix $M$ on a nonempty finite index type with extremal eigenvalues $\lambda_{\min}(M) \le \lambda_{\max}(M)$ and every vector $x$, $$(x^{\top} M x)(x^{\top} M^{-1} x) \le \frac{(\lambda_{\max}(M) + \lambda_{\min}(M))^2}{4 \lambda_{\max}(M) \lambda_{\min}(M)} (x^{\top} x)^2.$$
3. **Concrete `Fin 2` witnesses**: non-diagonal `Fin 2` attainment and strict suboptimality witnesses for Kovač-Striko–Veselić trace minimization (`Matrix.exists_indefinitePencil_witness_fin_two`), hyperbolic CS factorization and perturbation obstruction (`Matrix.exists_hyperbolicCS_witness_fin_two`), and Kantorovich equality versus strict inequality (`Matrix.kantorovich_sharpness_witness_fin_two`).

**Main declarations**

- `Matrix.exists_hyperbolicCS`, `Matrix.hyperbolicCS_converse`, `Matrix.hyperbolicCS_iff`: constructive hyperbolic CS decomposition and equivalence for $J_{n,d}$-orthonormal matrices.
- `Matrix.PosDef.dotProduct_mulVec_mul_dotProduct_inv_mulVec_le`: Kantorovich inequality for real symmetric positive-definite matrices.
- `Matrix.exists_indefinitePencil_witness_fin_two`, `Matrix.exists_hyperbolicCS_witness_fin_two`, `Matrix.kantorovich_sharpness_witness_fin_two`: explicit `Fin 2` non-vacuity and sharpness witnesses.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Onn, Steinhardt & Bojanczyk 1991](https://doi.org/10.1109/78.134396), *The hyperbolic singular value decomposition and applications*; [Binding & Ye 1995](https://doi.org/10.1016/0024-3795(93)00187-5), *Variational principles for indefinite eigenvalue problems*


### Infinite Banded Matrices, Polynomial Calculus, and Triangular Inverses

`PaperLib.NumericalAnalysis.LinearAlgebra.InfiniteBanded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/InfiniteBanded.lean) · 117 public theorems · 15 definitions · 1,063 lines

Reusable algebraic infrastructure for infinite matrices `ℕ → ℕ → R` with finite bandwidth or finite row/column supports, including:

1. **Identity, transpose, symmetry, and finite supports**: `InfiniteMatrix.id`, `InfiniteMatrix.transpose`, `InfiniteMatrix.IsSymm`, `InfiniteMatrix.HasFiniteRowSupport`, and `InfiniteMatrix.HasFiniteColSupport`.
2. **Bandedness and block-bandedness**: `InfiniteMatrix.IsBanded` (`(l, u)`-bandedness avoiding truncated `ℕ` subtraction) and `InfiniteMatrix.IsBlockBanded` with respect to an arbitrary level map `block : ℕ → ℕ`.
3. **Finite-support multiplication, powers, and polynomial calculus**: `InfiniteMatrix.mul`, `InfiniteMatrix.pow`, `InfiniteMatrix.evalPoly`, `InfiniteMatrix.matVec`, and `InfiniteMatrix.dot`, with full associativity, transpose, bandwidth-sum, and polynomial homomorphism/commutation theorems.
4. **Finite principal truncations and upper-triangular inverses**: `InfiniteMatrix.topLeft` bridging to `Matrix (Fin n) (Fin n) R`, and `InfiniteMatrix.upperTriInv` providing an explicit two-sided upper-triangular inverse over a field whenever diagonal entries are nonzero.
5. **Positive and negative witnesses**: concrete tridiagonal/square witnesses and unilateral-shift counterexamples on `ℕ → ℕ → ℝ`.

**Main declarations**

- `InfiniteMatrix.id`, `InfiniteMatrix.transpose`, `InfiniteMatrix.IsSymm`, `InfiniteMatrix.HasFiniteRowSupport`, `InfiniteMatrix.HasFiniteColSupport`.
- `InfiniteMatrix.IsBanded`, `InfiniteMatrix.IsBlockBanded`, `InfiniteMatrix.mul`, `InfiniteMatrix.pow`, `InfiniteMatrix.evalPoly`, `InfiniteMatrix.matVec`, `InfiniteMatrix.dot`.
- `InfiniteMatrix.IsBanded.mul`, `InfiniteMatrix.IsBanded.pow`, `InfiniteMatrix.IsBanded.evalPoly`, `InfiniteMatrix.evalPoly_mul`, `InfiniteMatrix.evalPoly_comm`, `InfiniteMatrix.isSymm_evalPoly`.
- `InfiniteMatrix.topLeft`, `InfiniteMatrix.upperTriInv`, `InfiniteMatrix.mul_upperTriInv`, `InfiniteMatrix.upperTriInv_mul`.
- `InfiniteMatrix.exists_tridiagonal_sq_not_tridiagonal_real`, `InfiniteMatrix.not_isBanded_shift_diag`.

**Sources**: [Vandebril, Van Barel & Mastronardi 2008](https://doi.org/10.1353/book.3417), *Matrix Computations and Semiseparable Matrices: Linear Systems*; [Trefethen & Embree 2005](https://doi.org/10.1515/9780691213101), *Spectra and Pseudospectra*


### Matrix Interpolative Decompositions and Singular-Value Error Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.InterpolativeDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/InterpolativeDecomposition.lean) · 35 public theorems · 6 definitions · 790 lines

This module develops the real matrix theory of interpolative decompositions (ID) under standard Lean axioms:

1. **Interpolative approximation operators and predicates**: column-subset approximation `Matrix.idApprox A J C = A.submatrix id J * C`, exactness predicate `Matrix.IsExactID`, bounded-coefficient interpolation rule `Matrix.IsInterpRule` (`Function.Injective J`, `C.submatrix id J = 1`, `|C i j| ≤ 1`), and combined predicate `Matrix.IsInterpolativeDecomp`.
2. **Column-injection factorizations and residual multipliers**: right-hand column basis selector `Matrix.colBasisMatrix J` and interpolation residual multiplier `Matrix.idErrorFactor J C`, low-rank perturbation identity `idApprox A J C - A = (A - A₀) * idErrorFactor J C`, and sharp Frobenius (`√((|r| + 1)(|n| - |r|))`) and spectral `ℓ₂` (`√(|r|(|n| - |r|) + 1)`) norm bounds on `idErrorFactor J C`.
3. **Maximum-volume Cramer existence and rank-at-most-`r` extension**: constructive existence of exact bounded-entry interpolative decompositions for matrices of rank `r` (`Matrix.exists_isInterpolativeDecomp_of_rank_eq`) and rank at most `r` (`Matrix.exists_isInterpolativeDecomp_of_rank_le`).
4. **Simultaneous singular-value and Eckart–Young tail error bounds**: unconditional existence of bounded interpolation rules `(J, C)` for `A : Matrix m (Fin N) ℝ` (`r ≤ N`) simultaneously attaining the Gu–Eisenstat / Martinsson–Rokhlin–Tygert spectral `ℓ₂` bound `√(r(N - r) + 1) σ_{r + 1}(A)`, the single-singular-value Frobenius bound `√((r + 1)(N - r)) σ_{r + 1}(A)`, and the Eckart–Young tail Frobenius bound `√(r(N - r) + 1) (∑_{j ≥ r} σ_{j + 1}(A)²)^{1/2}`, plus Moore–Penrose least-squares dominance.

**Main declarations**

- `Matrix.idApprox`, `Matrix.idApprox_def`, `Matrix.idApprox_apply`, `Matrix.col_idApprox_eq_sum`.
- `Matrix.IsExactID`, `Matrix.isExactID_def`, `Matrix.isExactID_iff`, `Matrix.IsInterpRule`, `Matrix.isInterpRule_def`, `Matrix.isInterpRule_iff`, `Matrix.IsInterpolativeDecomp`, `Matrix.isInterpolativeDecomp_def`, `Matrix.isInterpolativeDecomp_iff`, `Matrix.isInterpolativeDecomp_iff_exact_and_rule`, `Matrix.idApprox_submatrix_basis_eq`.
- `Matrix.colBasisMatrix`, `Matrix.colBasisMatrix_def`, `Matrix.colBasisMatrix_apply`, `Matrix.mul_colBasisMatrix`, `Matrix.idApprox_eq_mul_colBasisMatrix_mul`.
- `Matrix.idErrorFactor`, `Matrix.idErrorFactor_def`, `Matrix.idErrorFactor_apply`, `Matrix.idApprox_sub_eq_mul_idErrorFactor`, `Matrix.mul_idErrorFactor_eq_zero_of_isExactID`, `Matrix.idApprox_sub_eq_sub_mul_idErrorFactor`, `Matrix.idErrorFactor_apply_basis_col`, `Matrix.idErrorFactor_apply_basis_row_nonbasis_col`, `Matrix.idErrorFactor_apply_nonbasis_row`.
- `Matrix.frobenius_norm_idErrorFactor_sq_le`, `Matrix.frobenius_norm_idErrorFactor_le`, `Matrix.l2_opNorm_idErrorFactor_le`, `Matrix.l2_opNorm_idApprox_sub_le_of_isInterpolativeDecomp`, `Matrix.frobenius_idApprox_sub_le_opNorm_of_isInterpolativeDecomp`, `Matrix.frobenius_idApprox_sub_le_frobenius_of_isInterpolativeDecomp`.
- `Matrix.exists_isInterpolativeDecomp_of_rank_eq`, `Matrix.exists_isInterpolativeDecomp_of_rank_le`, `Matrix.exists_interpRule_spectral_frobenius_and_tail_bounds`, `Matrix.exists_interpRule_spectral_and_frobenius_sigma_bounds`, `Matrix.frobenius_idApprox_pinv_mul_le`, `Matrix.idApprox_pinv_mul_submatrix_basis_eq`.

**Sources**: [Cheng, Gimbutas, Martinsson & Rokhlin 2005](https://doi.org/10.1137/030602678), *On the Compression of Low Rank Matrices*; [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*; [Halko, Martinsson & Tropp 2011](https://doi.org/10.1137/090771806), *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Hackbusch 2015](https://doi.org/10.1007/978-3-662-47324-5), *Hierarchical Matrices: Algorithms and Analysis*


### Matrix Interpolative Decomposition and Skeleton Submatrix Transfer

`PaperLib.NumericalAnalysis.LinearAlgebra.InterpolativeDecompositionExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/InterpolativeDecompositionExt.lean) · 29 public theorems · 5 definitions · 525 lines

This module develops deterministic and norm-bounded **Interpolative Decomposition (ID)** theory on canonical `Matrix` types inside `namespace Matrix`, building directly on `PaperLib.LinearAlgebra.Matrix.SubmatrixCramer` and `PaperLib.LinearAlgebra.Matrix.CrossApproximation`:

1. **Exact row- and column-interpolative decompositions (`Matrix.rowInterpFactor`, `Matrix.colInterpFactor`, `Matrix.IsRowID`, `Matrix.IsColID`)**:
- Construction of the exact row-interpolation matrix `rowInterpFactor A S T = A.submatrix id T * (A.submatrix S T)⁻¹` and its column dual `colInterpFactor A S T = (A.submatrix S T)⁻¹ * A.submatrix S id`.
- `IsRowID A S U := U.submatrix S id = 1 ∧ U * A.submatrix S id = A` and its dual `IsColID`, Cramer entry evaluation, transpose duality, exactness from any nonsingular `A.rank × A.rank` minor, and rank/skeleton-cardinality bounds (`A.rank ≤ Fintype.card r`, `(A.submatrix S id).rank = A.rank`).
2. **Maximum-volume bounded-entry row-ID existence (`Matrix.exists_rowID_abs_le_one`)**:
- Over any strictly linearly ordered field `K`, every finite matrix `A : Matrix m n K` admits a row skeleton `S : Fin A.rank ↪ m` and interpolation matrix `U : Matrix m (Fin A.rank) K` satisfying `IsRowID A S U` and uniform entry bound `∀ i k, |U i k| ≤ 1`.
3. **Approximate row-ID (`Matrix.IsApproxRowID`) and column-submatrix transfer**:
- Approximate row-ID predicate combining skeleton identity `U.submatrix S id = 1`, entry bound `∀ i k, ‖U i k‖ ≤ C`, and Frobenius approximation bound `‖A - U * A.submatrix S id‖_F ≤ ε`.
- Exact algebraic residual splitting for transferring a row-ID on a reduced column submatrix `M.submatrix id J` to the full matrix `M`, yielding both the Frobenius-norm transfer inequality and exact column-span recovery when `(M.submatrix id J).rank = M.rank`.
4. **Nontrivial `[Nontrivial]` witnesses over strictly linearly ordered fields and `ℝ`**:
- Positive `3 × 2` rank-`2` maxvol witness achieving `IsRowID` with `|U i k| ≤ 1`, paired with sharpness witnesses showing that a non-maxvol basis violates `|U i k| ≤ 1` and a rank-`1` row skeleton cannot recover a rank-`2` matrix.

**Main declarations**

- `Matrix.rowInterpFactor`, `Matrix.colInterpFactor`, `Matrix.IsRowID`, `Matrix.IsColID`.
- `Matrix.isRowID_rowInterpFactor`, `Matrix.isColID_colInterpFactor`, `Matrix.isRowID_transpose_iff`, `Matrix.IsRowID.rank_le_card`, `Matrix.IsRowID.rank_submatrix_eq`.
- `Matrix.exists_rowID_abs_le_one`: unconditional maxvol bounded-entry row-ID existence.
- `Matrix.IsApproxRowID`, `Matrix.sub_mul_submatrix_eq_add`, `Matrix.frobenius_norm_sub_mul_submatrix_le`, `Matrix.IsRowID.of_rank_submatrix_col_eq`.
- `Matrix.exists_rowID_abs_le_one_fin_three_two`, `Matrix.exists_nonMaxvol_rowID_abs_gt_one_fin_three_two`, `Matrix.exists_rank_deficient_not_isRowID_fin_two`.

**Sources**: [Cheng, Gimbutas, Martinsson & Rokhlin 2005](https://doi.org/10.1137/030602678), *On the Compression of Low Rank Matrices*; [Goreinov, Tyrtyshnikov & Zamarashkin 1997](https://doi.org/10.1016/s0024-3795(96)00301-1), *A theory of pseudoskeleton approximations*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Hackbusch 2015](https://doi.org/10.1007/978-3-662-47324-5), *Hierarchical Matrices: Algorithms and Analysis*


### Stationary and Mixed-Precision Iterative Refinement for Linear Systems

`PaperLib.NumericalAnalysis.LinearAlgebra.IterativeRefinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/IterativeRefinement.lean) · 74 public theorems · 7 definitions · 861 lines

Algebraic, spectral, Euclidean-contraction, and three-precision perturbation theory of iterative refinement (defect correction) for linear systems $A x = b$ with approximate solver $M$:

1. **Exact stationary iterative refinement**: residual `Matrix.iterRefineResidual` (bridged to `Matrix.linearResidual`), step `Matrix.iterRefineStep`, iterate `Matrix.iterRefineIter`, `Matrix.IsMatrixSplitting` / `Matrix.splittingStep` bridge, `Matrix.iterRefineErrorMat` ($I - M^{-1} A$) and $I - A M^{-1}$, intertwining, exact error/residual recurrences, one-step termination for $M = A$, and Schulz–Neumann zero-guess telescope sums.
2. **Euclidean contraction & spectral convergence**: norm contraction, automatic nonsingularity and inverse-norm bound under `IsUnit M` and $\|I - M^{-1} A\|_{2 \to 2} < 1$, geometric convergence, Wilkinson–Moler contraction under $\|A^{-1}\|_{2 \to 2} \|M - A\|_{2 \to 2} < 1 / 2$, and spectral-radius convergence equivalence over $\mathbb{C}$.
3. **Perturbed / three-precision iterative refinement**: `Matrix.perturbedIterRefineStep`, `Matrix.perturbedIterRefineIter`, and `Matrix.IsPerturbedIterRefineSeq` with perturbations $(\Delta r_k, \Delta h_k, \Delta x_k)$, Duhamel convolution formulas, $(1 - \rho^k) / (1 - \rho)$ and $1 / (1 - \rho)$ accuracy bounds, three-precision stage bounds, and eventual accuracy entry.
4. **Dimension-$2$ witnesses**: contractive convergent vs. ill-preconditioned divergent $2 \times 2$ real systems, `Matrix.IsPerturbedIterRefineSeq` witnesses, and sharp Duhamel plateau attainment.

**Main declarations**

- `Matrix.iterRefineResidual`, `Matrix.iterRefineStep`, `Matrix.iterRefineIter`, `Matrix.iterRefineErrorMat`, `Matrix.isMatrixSplitting_sub_self`, `Matrix.iterRefineStep_eq_splittingStep`, `Matrix.iterRefineIter_eq_splittingStep_iterate`, `Matrix.mul_iterRefineErrorMat_pow`, `Matrix.iterRefineIter_sub_inv_mulVec`, `Matrix.sub_mulVec_iterRefineIter`, `Matrix.iterRefineIter_self_matrix`, `Matrix.iterRefineIter_zero_init_eq_sum_mulVec`, `Matrix.iterRefineIter_zero_init_eq_sum_mul_inv`, `Matrix.sum_iterRefineErrorMat_pow_mul_inv_mul`.
- `Matrix.norm_toLp_iterRefineIter_sub_inv_mulVec_le`, `Matrix.isUnit_of_isUnit_of_norm_iterRefineErrorMat_lt_one`, `Matrix.norm_inv_le_of_isUnit_of_norm_iterRefineErrorMat_lt_one`, `Matrix.tendsto_iterRefineIter_of_isUnit_left_of_norm_lt_one`, `Matrix.tendsto_iterRefineIter_of_isUnit_right_of_norm_lt_one`, `Matrix.isUnit_and_norm_iterRefineErrorMat_lt_one_of_norm_inv_mul_lt`, `Matrix.spectrum_iterRefineErrorMat_eq_one_sub_mul_inv`, `Matrix.spectralRadius_iterRefineErrorMat_eq_one_sub_mul_inv`, `Matrix.forall_tendsto_iterRefineIter_iff_spectralRadius_lt_one`.
- `Matrix.perturbedIterRefineStep`, `Matrix.perturbedIterRefineIter`, `Matrix.IsPerturbedIterRefineSeq`, `Matrix.perturbedIterRefineIter_succ_sub_inv_mulVec`, `Matrix.perturbedIterRefineIter_sub_inv_mulVec_eq_add_sum`, `Matrix.norm_toLp_perturbedIterRefineIter_sub_inv_mulVec_le`, `Matrix.norm_toLp_perturbedIterRefineIter_sub_inv_mulVec_le_div`, `Matrix.norm_toLp_perturbedIterRefineIter_sub_inv_mulVec_le_three_prec`, `Matrix.eventually_norm_toLp_perturbedIterRefineIter_sub_inv_mulVec_lt`.
- `Matrix.exists_norm_iterRefineErrorMat_lt_one_and_tendsto_fin_two`, `Matrix.exists_one_lt_norm_iterRefineErrorMat_and_not_tendsto_fin_two`, `Matrix.exists_isPerturbedIterRefineSeq_fin_two`, `Matrix.exists_not_isPerturbedIterRefineSeq_fin_two`, `Matrix.exists_perturbedIterRefineIter_norm_eq_fin_two`.

**Sources**: [Carson & Higham 2018](https://doi.org/10.1137/17m1140819), *Accelerating the Solution of Linear Systems by Iterative Refinement in Three Precisions*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Demmel 1997](https://doi.org/10.1137/1.9781611971446), *Applied Numerical Linear Algebra*


### Augmented Least-Squares Saddle Systems, Block $LDL^T$ QR Solvers, and Björck Perturbation

`PaperLib.NumericalAnalysis.LinearAlgebra.IterativeRefinement.AugmentedSaddle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/IterativeRefinement/AugmentedSaddle.lean) · 75 public theorems · 9 definitions · 1,479 lines

Flags: 1 formalization caveat

For rectangular matrices `A : Matrix m n ℝ` and linear least-squares problems over `ℝ`, this module develops Björck's augmented `(m ⊕ n) × (m ⊕ n)` saddle-point formulation, its explicit block inverse and full-QR block `L D Lᵀ` solver, and Björck's two-sided and symmetric saddle-point perturbation bounds:

1. **Björck's scaled and unscaled augmented saddle-point matrices (`PaperLib.Matrix.scaledAugmentedMatrix`, `PaperLib.Matrix.augmentedMatrix`)**: $2 \times 2$ block definitions `[[α • 1, A], [Aᵀ, 0]]` and `[[1, A], [Aᵀ, 0]]`, block entry evaluation, bridge to `Matrix.stabilizedSaddleMatrix`, and partitioned matrix-vector multiplication on `Sum.elim r x`.
2. **Symmetry, least-squares equivalence, diagonal scaling, and split-preconditioning congruence**: symmetry, equivalence of `augmentedMatrix A *ᵥ Sum.elim r x = Sum.elim b 0` with `r = b - A *ᵥ x ∧ Aᵀ *ᵥ r = 0` and `Matrix.IsLeastSquaresSol`, scaled equivalence (`α ≠ 0`), asymmetric/symmetric diagonal scaling, and split-preconditioning congruences.
3. **Nullspace projector, explicit block inverse, full-QR block `L D Lᵀ`, and 4-step QR solver**: kernel characterization `A.complRangeProjector *ᵥ v = v ↔ Aᵀ *ᵥ v = 0`, explicit block inverses of `scaledAugmentedMatrix A α` and `augmentedMatrix A`, rectangular padding/splitting helpers (`PaperLib.Matrix.padRows`, `PaperLib.Matrix.padDiagBot`, `PaperLib.Matrix.vecTop`, `PaperLib.Matrix.vecBot`, `PaperLib.Matrix.vecJoin`), full-QR block `L D Lᵀ` and `complRangeProjector`, and `PaperLib.Matrix.augmentedQRExactSolve`.
4. **Björck's saddle-point perturbation theorem (`PaperLib.Matrix.twoSidedSaddleMatrix`)**: under `Function.Injective A.mulVec` and `β = (√2 + 1) * ε * rectCondNumber A < 1` (`χ = rectCondNumber A / √(1 - β)`), nonsingularity and sharp spectral-norm bounds for all four inverse blocks of `twoSidedSaddleMatrix (A + E₁) (A + E₂)`, closed-form and unit-leading coupled residual forward bounds, symmetric sharpening, and a `3 × 2` real witness with `E₁ ≠ E₂`.

**Main declarations**

- `PaperLib.Matrix.scaledAugmentedMatrix`, `PaperLib.Matrix.augmentedMatrix`, `PaperLib.Matrix.scaledAugmentedMatrix_eq_stabilizedSaddleMatrix`, `PaperLib.Matrix.isSymm_scaledAugmentedMatrix`, `PaperLib.Matrix.isSymm_augmentedMatrix`, `PaperLib.Matrix.augmentedMatrix_mulVec_sumElim_eq_iff`, `PaperLib.Matrix.augmentedMatrix_mulVec_sumElim_ofLp_eq_iff_isLeastSquaresSol`, `PaperLib.Matrix.scaledAugmentedMatrix_mulVec_sumElim_inv_smul_eq_iff`, `PaperLib.Matrix.diagonal_scaling_augmentedMatrix`, `PaperLib.Matrix.symm_diagonal_congruence_augmentedMatrix`, `PaperLib.Matrix.splitPrecond_congruence_scaledAugmentedMatrix`, `PaperLib.Matrix.splitPrecond_qr_congruence_scaledAugmentedMatrix`, `PaperLib.Matrix.splitPrecond_qr_congruence_augmentedMatrix`.
- `PaperLib.Matrix.complRangeProjector_mulVec_eq_self_iff`, `PaperLib.Matrix.scaledAugmentedMatrix_inv`, `PaperLib.Matrix.isUnit_scaledAugmentedMatrix_of_mulVec_injective`, `PaperLib.Matrix.augmentedMatrix_inv`, `PaperLib.Matrix.isUnit_augmentedMatrix_of_mulVec_injective`, `PaperLib.Matrix.padRows`, `PaperLib.Matrix.padDiagBot`, `PaperLib.Matrix.vecTop`, `PaperLib.Matrix.vecBot`, `PaperLib.Matrix.vecJoin`, `PaperLib.Matrix.norm_toLp_vecJoin_sq`, `PaperLib.Matrix.augmentedMatrix_eq_ldl_of_qr`, `PaperLib.Matrix.complRangeProjector_eq_of_qr`, `PaperLib.Matrix.augmentedQRExactSolve`, `PaperLib.Matrix.augmentedQRExactSolve_spec`.
- `PaperLib.Matrix.twoSidedSaddleMatrix`, `PaperLib.Matrix.l2_opNorm_complRangeProjector_le_one`, `PaperLib.Matrix.bjorck_twoSidedSaddle_inverse_bounds`, `PaperLib.Matrix.bjorck_symmSaddle_inverse_bounds`, `PaperLib.Matrix.bjorck_symmSaddle_perturbation`, `PaperLib.Matrix.bjorck_twoSidedSaddle_perturbation`, `PaperLib.Matrix.exists_bjorck_twoSidedSaddle_witness_fin_three_two`.

**Sources**: [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Björck 1967](https://doi.org/10.1007/bf01939321), *Iterative refinement of linear least squares solutions I*; [Björck 1968](https://doi.org/10.1007/bf01939974), *Iterative refinement of linear least squares solutions II*


### Rectangular Conditioning, Perturbed QR Factors, and Least-Squares Perturbation

`PaperLib.NumericalAnalysis.LinearAlgebra.IterativeRefinement.LeastSquaresPerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/IterativeRefinement/LeastSquaresPerturbation.lean) · 58 public theorems · 3 definitions · 1,341 lines

Flags: 2 formalization caveats

For rectangular matrices over `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`) and full-column-rank Euclidean least-squares problems over `ℝ`, this module develops:

1. **Rectangular Euclidean 2-norm condition number (`PaperLib.Matrix.rectCondNumber`)**: `κ₂(A) = ‖A‖_{2 → 2} * ‖A⁺‖_{2 → 2}` via `Matrix.pinv` and `Matrix.Norms.L2Operator`, with involution, conjugate-transpose, transpose, nonzero scalar, lower-bound (`A ≠ 0 → 1 ≤ κ₂(A)`), and square nonsingular (`PaperLib.Matrix.rectCondNumber A = A.l2CondNumber`) laws.
2. **Unitary-column isometries, thin QR conditioning, and singular-value formulas**: Euclidean action preservation `‖(Q * B) x‖ = ‖B x‖`, right conjugate-transpose norm invariance `‖B * Qᴴ‖ = ‖B‖`, unit norm bounds `‖Q‖ ≤ 1` (`= 1` on `[Nonempty n]`) and `‖Qᴴ‖ ≤ 1`, closed-form thin QR pseudoinverse and conditioning identities `A.pinv = R⁻¹ * Qᴴ`, `‖A‖ = ‖R‖`, `‖A.pinv‖ = ‖R⁻¹‖`, and `PaperLib.Matrix.rectCondNumber A = R.l2CondNumber`, and singular-value formulas `‖A.pinv‖ = (A.minSingularValue)⁻¹` and `PaperLib.Matrix.rectCondNumber A = ‖A‖ / A.minSingularValue`.
3. **Perturbed QR `R`-factor stability and semi-normal equations iteration matrix**: Frobenius-to-spectral perturbation transfer `‖E‖ ≤ √|n| * ε * ‖A‖`, perturbed Gram congruence via `PaperLib.Matrix.qrGramPerturbation`, invertibility and inverse-norm bounds `‖R_hat⁻¹‖ ≤ (1 / (1 - α)) * ‖R⁻¹‖` (`α < 1`) and `‖R_hat⁻¹‖ ≤ (1 + 2 * α) * ‖R⁻¹‖` (`2 * α + α ^ 2 < 1`), conditioned `R_hat` bounds, and similarity and contraction bounds for `PaperLib.Matrix.semiNormalIterMatrix`.
4. **Full-column-rank least-squares perturbation (Wedin) and quadratic conditioning sharpness**: Stewart's full-column-rank pseudoinverse bound, exact `(ΔA, Δb)` and relative `ε`-parametrized least-squares forward sensitivity bounds without `1 + ε` loss, zero-solution orthogonal-residual specializations, and a concrete `3 × 2` real witness attaining `κ₂(A)² * (‖r‖ / ‖A‖)`.

**Main declarations**

- `PaperLib.Matrix.rectCondNumber`, `PaperLib.Matrix.one_le_rectCondNumber_of_ne_zero`, `PaperLib.Matrix.IsUnit.rectCondNumber_eq_l2CondNumber`.
- `PaperLib.Matrix.IsUnitaryCols.norm_mul_toEuclideanLin`, `PaperLib.Matrix.IsUnitaryCols.l2_opNorm_right_mul_conjTranspose`, `PaperLib.Matrix.IsUnitaryCols.l2_opNorm_le_one`, `PaperLib.Matrix.IsUnitaryCols.l2_opNorm_eq_one`, `PaperLib.Matrix.IsUnitaryCols.l2_opNorm_conjTranspose_le_one`, `PaperLib.Matrix.IsUnitaryCols.pinv_eq_inv_mul_conjTranspose`, `PaperLib.Matrix.IsUnitaryCols.thin_qr_conditioning`, `PaperLib.Matrix.l2_opNorm_pinv_eq_inv_minSingularValue_of_mulVec_injective`, `PaperLib.Matrix.rectCondNumber_eq_div_minSingularValue_of_mulVec_injective`.
- `PaperLib.Matrix.qrGramPerturbation`, `PaperLib.Matrix.transpose_mul_self_eq_mul_one_add_qrGramPerturbation_mul`, `PaperLib.Matrix.l2_opNorm_qrGramPerturbation_le_rectCondNumber`, `PaperLib.Matrix.isUnit_and_l2_opNorm_inv_le_of_perturbed_qr`, `PaperLib.Matrix.l2_opNorm_inv_le_one_add_two_mul_of_perturbed_qr`, `PaperLib.Matrix.l2CondNumber_le_of_perturbed_qr`, `PaperLib.Matrix.semiNormalIterMatrix`, `PaperLib.Matrix.semiNormalIterMatrix_eq_conj_one_sub_gram`, `PaperLib.Matrix.one_sub_transpose_mul_self_mul_inv_eq`, `PaperLib.Matrix.l2_opNorm_semiNormalIterMatrix_le`, `PaperLib.Matrix.l2_opNorm_semiNormalIterMatrix_le_of_lt_one`, `PaperLib.Matrix.l2_opNorm_semiNormalIterMatrix_le_of_quad_lt_one`.
- `PaperLib.Matrix.mulVec_injective_add_and_l2_opNorm_pinv_le`, `PaperLib.Matrix.norm_pinv_add_sub_le_of_mulVec_injective`, `PaperLib.Matrix.wedin_leastSquares_perturbation`, `PaperLib.Matrix.wedin_leastSquares_perturbation_of_transpose_mulVec_eq_zero`, `PaperLib.Matrix.wedin_leastSquares_matrix_perturbation_of_transpose_mulVec_eq_zero`, `PaperLib.Matrix.wedin_leastSquares_cond_sq_sharp_fin_three_two`.

**Sources**: [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Wedin 1973](https://doi.org/10.1007/bf01933494), *Perturbation theory for pseudo-inverses*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*


### Kaczmarz Row-Action, Matrix-Weighted, and Block Affine Projections

`PaperLib.NumericalAnalysis.LinearAlgebra.Kaczmarz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Kaczmarz.lean) · 77 public theorems · 5 definitions · 917 lines

This module develops the algebraic, metric, and variational theory of Kaczmarz affine-projection methods for consistent linear systems over fields, commutative rings, and `ℝ` (Kaczmarz 1937, Tanabe 1971, Elfving 1980, Needell–Tropp 2014):

1. **Classical row-action Kaczmarz (`Matrix.kaczmarzStep`)**: single-hyperplane projection, feasibility, error orthogonality, idempotence, Euclidean Pythagorean error splitting, monotone and strict contraction, and `IsLeast` Euclidean hyperplane optimality over `ℝ`.
2. **Matrix-weighted single-row Kaczmarz (`Matrix.weightedKaczmarzStep`)**: metric-weighted row update, reduction to `kaczmarzStep` at `W = 1`, feasibility, error orthogonality, idempotence, and real SPD nondegeneracy.
3. **Matrix-weighted block Kaczmarz & oblique error projector (`Matrix.blockKaczmarzStep`, `Matrix.kaczmarzErrorProj`, `Matrix.blockKaczmarzStepPinv`)**: block updates over commutative rings, column-oriented transpose helpers, oblique error projector identities, unconditional diagonal rescaling invariance over fields, single-row reduction, pseudoinverse block Kaczmarz over `ℝ` bridging to `WeightedMinNorm`, unconditional zero-row padding invariance via `Matrix.pinv_fromBlocks_zero`, and `W⁻¹`-Pythagorean error decomposition and `IsLeast` variational characterization.
4. **Concrete witnesses**: a `2 × 3` real SPD block Kaczmarz witness and a rank-deficient `2 × 2` sharpness witness separating `blockKaczmarzStep` from `blockKaczmarzStepPinv`.

**Main declarations**

- **Classical row-action Kaczmarz**: `Matrix.kaczmarzStep`, `Matrix.dotProduct_kaczmarzStep`, `Matrix.dotProduct_sub_self_eq_kaczmarzStep_add`, `Matrix.isLeast_dotProduct_sub_kaczmarzStep`, `Matrix.eq_kaczmarzStep_iff_dotProduct_sub_eq`, `Matrix.isLeast_norm_sq_sub_kaczmarzStep`.
- **Weighted single-row Kaczmarz**: `Matrix.weightedKaczmarzStep`, `Matrix.weightedKaczmarzStep_one`, `Matrix.dotProduct_weightedKaczmarzStep`, `Matrix.dotProduct_posDef_mulVec_ne_zero_iff`.
- **Block Kaczmarz & oblique projector**: `Matrix.blockKaczmarzStep`, `Matrix.mulVec_blockKaczmarzStep`, `Matrix.kaczmarzErrorProj`, `Matrix.mul_kaczmarzErrorProj_eq_zero`, `Matrix.kaczmarzErrorProj_mul_mul_transpose_eq_zero`, `Matrix.mul_kaczmarzErrorProj_self`, `Matrix.inv_diagonal_mul_mul_diagonal`, `Matrix.blockKaczmarzStep_diagonal_mul`, `Matrix.blockKaczmarzStep_mul_diagonal_transpose`, `Matrix.kaczmarzErrorProj_diagonal_mul`, `Matrix.blockKaczmarzStep_replicateRow`.
- **Pseudoinverse block Kaczmarz & optimality**: `Matrix.blockKaczmarzStepPinv`, `Matrix.mulVec_blockKaczmarzStepPinv`, `Matrix.blockKaczmarzStepPinv_elim_zero`, `Matrix.weightedNormSq_sub_eq_blockKaczmarzStepPinv_add`, `Matrix.isLeast_weightedNormSq_sub_blockKaczmarzStepPinv`, `Matrix.eq_blockKaczmarzStepPinv_iff_weightedNormSq_sub_eq`, `Matrix.weightedNormSq_sub_eq_blockKaczmarzStep_add`, `Matrix.isLeast_weightedNormSq_sub_blockKaczmarzStep`, `Matrix.weightedNormSq_sub_eq_weightedKaczmarzStep_add`.
- **Witnesses**: `Matrix.blockKaczmarzStep_spd_two_three_witness`, `Matrix.blockKaczmarzStepPinv_rank_deficient_fin_two_witness`.

**Sources**: [Kaczmarz 1993](https://doi.org/10.1080/00207179308934446), *Approximate solution of systems of linear equations*; [Tanabe 1971](https://doi.org/10.1007/bf01436376), *Projection method for solving a singular system of linear equations and its applications*; [Elfving 1980](https://doi.org/10.1007/bf01396365), *Block-iterative methods for consistent and inconsistent linear equations*; [Needell & Tropp 2013](https://doi.org/10.1016/j.laa.2012.12.022), *Paved with good intentions: Analysis of a randomized block Kaczmarz method*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*


### Kaczmarz Update Sequences, Convex Relaxation, and Spanning Randomized Kaczmarz

`PaperLib.NumericalAnalysis.LinearAlgebra.KaczmarzSequence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/KaczmarzSequence/Basic.lean) · 53 public theorems · 9 definitions · 862 lines

For consistent linear systems over `ℝ`, this module develops the Euclidean affine operator calculus of single-row, relaxed, sequential, and spanning-subset randomized Kaczmarz updates:

1. **Single-row Euclidean projection and relaxed Kaczmarz steps** (`Matrix.kaczmarzProjLin`, `Matrix.kaczmarzAffineOffset`, `Matrix.relaxedKaczmarzStep`): linear orthogonal projection `I - (a ⬝ᵥ a)⁻¹ a aᵀ`, affine offset, symmetry and idempotence, exact norm-squared reduction, and the obtuse-triangle inequality `‖xNext - x_star‖ ^ 2 + ‖xNext - x‖ ^ 2 ≤ ‖x - x_star‖ ^ 2` for relaxation parameters `α ∈ [0, 1]`.
2. **Finite Kaczmarz sequences and convex relaxation** (`Matrix.kaczmarzSeqApply`, `Matrix.kaczmarzSeqLinear`, `Matrix.kaczmarzSeqOffset`, `Matrix.rowSpanSubmodule`, `Matrix.relaxedKaczmarzSeqApply`): affine decomposition `T_R v + v_R`, invariance of `rowSpanSubmodule M R`, orthogonal-complement fixity, global nonexpansiveness, and convex-hull reduction bounding any relaxed Kaczmarz sequence by a full-step subsequence.
3. **Spanning-subset randomized Kaczmarz contraction** (`Matrix.normalizedRowGram`, `Matrix.posDef_normalizedRowGram_of_span_eq_top`, `Matrix.exists_rk_contraction_const_of_span_eq_top`): positive definiteness of the probability- weighted normalized row Gram matrix on any spanning subset `S` and strict expected squared-error contraction.

**Main declarations**

- `Matrix.kaczmarzProjLin`, `Matrix.kaczmarzAffineOffset`, `Matrix.kaczmarzStep_toLp`, `Matrix.norm_kaczmarzProjLin_le`, `Matrix.relaxedKaczmarzStep`, `Matrix.norm_sq_relaxedKaczmarzStep_sub_add_le`.
- `Matrix.kaczmarzSeqApply`, `Matrix.kaczmarzSeqLinear`, `Matrix.kaczmarzSeqOffset`, `Matrix.rowSpanSubmodule`, `Matrix.kaczmarzSeqApply_eq_add`, `Matrix.kaczmarzSeqOffset_mem_rowSpanSubmodule`, `Matrix.kaczmarzSeqLinear_mem_rowSpanSubmodule`, `Matrix.kaczmarzSeqLinear_eq_self_of_mem_orthogonal`, `Matrix.norm_kaczmarzSeqLinear_le`, `Matrix.relaxedKaczmarzSeqApply`, `Matrix.exists_sublist_norm_relaxedKaczmarzSeqApply_le`.
- `Matrix.normalizedRowGram`, `Matrix.posDef_normalizedRowGram_of_span_eq_top`, `Matrix.exists_rk_contraction_const_of_span_eq_top`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Strohmer & Vershynin 2008](https://doi.org/10.1007/s00041-008-9030-4), *A Randomized Kaczmarz Algorithm with Exponential Convergence*; [Needell 2010](https://doi.org/10.1007/s10543-010-0265-5), *Randomized Kaczmarz solver for noisy linear systems*


### Uniform Subspace Contraction for Kaczmarz Update Sequences

`PaperLib.NumericalAnalysis.LinearAlgebra.KaczmarzSequence.Contraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/KaczmarzSequence/Contraction.lean) · 4 public theorems · 0 definitions · 714 lines

For any real matrix `M : Matrix m n ℝ` with nonzero rows (`∀ ℓ, M ℓ ≠ 0`) and right-hand side `b : m → ℝ`, this module proves the uniform subspace-contraction and affine-offset boundedness theorem (`Matrix.exists_kaczmarzSeq_contraction_bounds`) and global affine trajectory bound (`Matrix.norm_kaczmarzSeqApply_le_of_contraction`), together with concrete `Fin 2 × Fin 2` contraction and zero-row sharpness witnesses.

**Main declarations**

- `Matrix.exists_kaczmarzSeq_contraction_bounds`
- `Matrix.norm_kaczmarzSeqApply_le_of_contraction`
- `Matrix.exists_kaczmarzSeq_fin_two_witness`
- `Matrix.not_kaczmarzSeq_contraction_zero_row_fin_two`

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Strohmer & Vershynin 2008](https://doi.org/10.1007/s00041-008-9030-4), *A Randomized Kaczmarz Algorithm with Exponential Convergence*; [Needell 2010](https://doi.org/10.1007/s10543-010-0265-5), *Randomized Kaczmarz solver for noisy linear systems*


