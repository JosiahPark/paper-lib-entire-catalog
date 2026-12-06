# Linear Algebra — RandomlyPivotedCholesky – TensorTrain

Area `PaperLib.NumericalAnalysis.LinearAlgebra` of DeepMind's PaperLib: 363 modules, 17,073 public theorems, 2,651 definitions. This file is part 5 of 6 (65 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `RandomlyPivotedCholesky/Basic` | 64 | Randomly Pivoted Cholesky: Markov Kernel, Invariants, Rank Drop, and Loewner Concavity |
| `RandomlyPivotedCholesky/TraceBound` | 10 | Randomly Pivoted Cholesky: Projection Step and Expected Trace Error Bounds |
| `RankReduction/CPQR` | 20 | Column-Pivoted QR Factorization and Unitary Rank-Revealing Bases |
| `RankReduction/UnitarySVD` | 31 | Unitary Full and Reduced Singular Value Decompositions |
| `RankReduction/Wedderburn` | 27 | Cline–Funderlic Rank Reduction and Wedderburn Rank-One Deflation |
| `RayleighIteration` | 53 | Generalized Rayleigh Quotients, Shifted Inverse Iteration, and Rayleigh Quotient Iteration |
| `RectangularConditioning` | 32 | Rectangular Spectral Conditioning, Submatrix Monotonicity, and $\ell_0$-Regularized Least Squares |
| `RestrictedAdditiveSchwarz` | 79 | Restricted Additive Schwarz Preconditioning and Weighted Operator Norms |
| `RestrictedLowRank` | 62 | Restricted Low-Rank Matrix Approximation (Friedland–Torokhti Theory) |
| `RestrictedSchwarz` | 30 | Restricted Additive Schwarz and ORAS Domain Decomposition Preconditioners |
| `RichardsonLucy` | 68 | Richardson–Lucy Multiplicative Iteration and Csiszár Divergence Convergence |
| `RidgeLeverageMatrix` | 59 | PSD Ridge Leverage Scores, Effective Dimension, and Tail Eigenvalue Bounds |
| `RitzProjection` | 65 | Ritz–Galerkin Subspace Projection, Deflation, and Energy Safeguards |
| `RobustLeastSquares` | 68 | Robust Least Squares, Kronecker Vectorization, and Regularized Formulations |
| `RowSubmatrixGram` | 48 | Finite-Support Markov Contraction, Subset Row Submatrices, and Row-Block Gram Operators |
| `RugeStubenMultigrid/Convergence` | 60 | Ruge–Stüben Two-Grid Energy Norms, Convergence, Weighted Jacobi, and Perturbations |
| `RugeStubenMultigrid/FullWeighting` | 10 | Full-Weighting Prolongation and Kronecker Laplacian Two-Grid Approximation |
| `RuizScaling` | 87 | Symmetric Ruiz Equilibration, Diagonal Equilibration, and Van der Sluis Conditioning |
| `SampledTikhonov` | 105 | Sampled and Limited-Memory Tikhonov Regularization |
| `ScheduledJacobi` | 38 | Scheduled Relaxation Jacobi Cycles and Amplification Polynomials |
| `SchurMultigrid` | 55 | Two-Level Schur-Complement Multigrid, Prolongator Smoothing, and Local Kernel Reproduction |
| `SemiGeneralizedSylvester` | 31 | Schur-Reduced Semi-Generalized Sylvester Equations and Saddle-Point Lifting |
| `Semiseparable` | 41 | Semiseparable and Diagonal-Plus-Semiseparable Matrices |
| `SemiseparableExt` | 109 | Off-Diagonal Semiseparable Matrices, Block Low-Rank Obstructions, and $\mathcal{O}(N)$ Recurrences |
| `ShiftedCayley` | 43 | Shifted Cayley Transforms, Spectral Contraction, and Thin QR Congruence Norms |
| `SingularValueCalculus` | 19 | Kronecker Square Roots, Singular-Value Perturbations, and Sparse Triangular Norms |
| `SketchExpectation` | 44 | Bochner Measure-Theoretic Randomized Matrix Sketch Moments |
| `SketchMoments` | 34 | Pairwise-Symmetric Coordinate Selection and Randomized Sketching Matrix Moments |
| `SketchProjectOperators` | 45 | Sketch-and-Project Operators, Nyström Preconditioning, and Diagonalized Woodbury Identities |
| `SketchedLeastSquares` | 37 | Sketched Least Squares and Variational Rayleigh–Ritz Projections |
| `Sparsity/Frobenius` | 25 | Frobenius Projections, Preconditioner Residual Sandwiches, and Submatrix Norms |
| `Sparsity/Linearization` | 22 | Linearization and Maximum Rank of the Factored Inverse Map |
| `Sparsity/MatchingRank` | 34 | Sparsity Bipartite Graphs, Row-Saturating Matchings, and Full Row Rank |
| `Sparsity/NeumannDropping` | 47 | Truncated Neumann Series and Numerical Vector Dropping |
| `Sparsity/Subspaces` | 99 | Matrix Sparsity Patterns, Standard Matrix Subspaces, and Coordinate Projections |
| `Sparsity/WalkPattern` | 14 | Boolean Walk-Closure Patterns and Matrix Support Containment |
| `SpectralEquivalence` | 26 | Spectral Equivalence, Wielandt Product Positivity, and Loewner Squaring |
| `SpectralRangeFinder` | 27 | Gaussian Randomized Range Finder Expected Spectral-Norm Bounds |
| `SpectralTwoGrid` | 73 | Symmetrized Smoothers, Gauss–Seidel Spectral Equivalence, and Spectral Two-Grid Convergence |
| `Splitting` | 95 | Matrix Splittings, Stationary Linear Iterations, and Ostrowski–Reich Theory |
| `SquareRootKalman` | 39 | Square-Root Covariance Factorization and QR-Based Kalman Filtering Steps |
| `SteinEquation/Basic` | 29 | Rectangular Stein Equations: Operators and Spectral Conditioning |
| `SteinEquation/LowRankPCG` | 20 | Low-Rank Factored Matrix Algebra and Preconditioned CG Simulation |
| `SteinEquation/SmithCayley` | 43 | Rectangular Stein Equations: Smith Iteration, Squared Smith Doubling, and Cayley / ADI |
| `SubsampledFourier` | 49 | Subsampled Randomized Fourier and Hartley Oblivious Subspace Embeddings |
| `SubspaceEmbedding` | 39 | Oblivious Subspace Embeddings and Sketched Gram Conditioning |
| `SubspaceIteration` | 45 | Matrix Modified Gram–Schmidt QR, Power Iteration, and Orthogonal Subspace Iteration |
| `SubspacePreconditioning` | 62 | Null-Space Projectors, Block-Row Pseudoinverses, and Subspace Preconditioning |
| `SubstructuredSchwarz` | 107 | Substructured 2-by-2 Block Schwarz Iterations, Nataf–Nier Norm Bounds, and Block LU Equivalence |
| `Sylvester` | 49 | Additive Sylvester Operators, Accretive Algebra, and Dissipative Solvability |
| `SymmetricGaussSeidel/DiagDominance` | 38 | Diagonal Dominance, Transpose Duality, and Hermitian Convergence for Symmetric Gauss–Seidel |
| `SymmetricGaussSeidel/NormBridge` | 15 | Norm-to-Spectral-Radius Bridges and Real/Complex Convergence Equivalences |
| `SymmetricGaussSeidel/Sweeps` | 31 | Symmetric Gauss–Seidel Splittings, Component Sweeps, and Algebraic Bridges |
| `SymmetricLeastSquares` | 15 | Symmetric Matrix Least Squares, Diagonal Lyapunov Formula, and Multi-Secant Conditions |
| `SymmetrizedSmoother` | 64 | Symmetrized Smoothers, Petrov–Galerkin Two-Grid Spectra, and Matrix Kaczmarz Relaxation |
| `TProduct/Decompositions` | 41 | Tensor QR, Symmetric T-EIG, and T-PSD Factorization |
| `TProduct/Defs` | 178 | Tensor-Tensor Product (T-Product) Algebra and Geometry |
| `TProduct/Fourier` | 94 | Tube-Wise Discrete Fourier Transform, Real Conjugate Symmetry, and Parseval Geometry |
| `TProduct/FrontalTrace` | 39 | T-Product Slices, Block-Diagonalization, and Frontal Trace |
| `TProduct/PositiveDefinite` | 22 | Tensor Positive Definiteness, Spectral Square Roots, and Slice Lifting |
| `TProduct/Pseudoinverse` | 71 | Tensor Moore–Penrose Pseudoinverse, T-Invertibility, Least Squares, and CUR Recovery |
| `TProduct/TSVD` | 25 | Ordered Full and Economic T-SVD, Tubal Rank, and Tensor Mirsky–Eckart–Young |
| `TauMatrix` | 63 | Type-I Discrete Sine Transform and the Bini–Capovani τ-Matrix Algebra |
| `TensorSketch` | 39 | CountSketch and Pagh's TensorSketch for Kronecker-Structured Linear Algebra |
| `TensorTrain` | 68 | Tensor-Train Decompositions, Core Matricizations, and Matrix CUR Interpolation |

### Randomly Pivoted Cholesky: Markov Kernel, Invariants, Rank Drop, and Loewner Concavity

`PaperLib.NumericalAnalysis.LinearAlgebra.RandomlyPivotedCholesky.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RandomlyPivotedCholesky/Basic.lean) · 64 public theorems · 9 definitions · 1,015 lines

Flags: 3 formalization caveats

Formalizes the foundational single-step and multi-step Randomly Pivoted Cholesky (RPC) process on finite real matrices `A : Matrix ι ι ℝ` over a universe-polymorphic finite index type `ι`:

1. **Single RPC step** (`Matrix.rpcPivotCol`, `Matrix.rpcSchurStep`, `Matrix.rpcPivotPMF`, `Matrix.rpcStepPMF`): pivot sampling proportional to the positive part of the diagonal, rank-one Schur complement update, and PSD/Loewner/symmetry/support invariants.
2. **`k`-step RPC process** (`Matrix.rpcStepFactorUpdate`, `Matrix.rpcNStepsPMF`, `Matrix.rpcFactorPMF`, `Matrix.rpcResidualPMF`): residual invariant `R = A - F * Fᵀ`, Markov semigroup law, almost-sure Loewner bounds `0 ≤ F * Fᵀ ≤ A`, and diagonal `ℓ₁` invariant `Matrix.PosSemidef.sum_abs_diag_eq_trace`.
3. **Schur rank drop and exact low-rank recovery** (`Matrix.IsSymm.rank_rpcSchurStep`, `Matrix.PosSemidef.rpc_rank_eq`, `Matrix.PosSemidef.rpc_eq_self_of_rank_le`, `Matrix.PosSemidef.ae_mul_transpose_eq_of_rank_le`).
4. **Expected residual operator, variational identity, and Loewner concavity** (`Matrix.rpcExpectedResidualOp`, `Matrix.PosSemidef.integral_rpcStepPMF_eq`, `Matrix.PosSemidef.inner_rpcExpectedResidualOp_eq_iInf`, `Matrix.PosSemidef.rpcExpectedResidualOp_mono`, `Matrix.PosSemidef.integral_rpcExpectedResidualOp_le`, `Matrix.PosSemidef.integral_rpcNStepsPMF_le_iterate`, `Matrix.PosSemidef.integral_trace_sub_rpcFactorPMF_le_trace_iterate`).

**Main declarations**

- `Matrix.rpcPivotCol`, `Matrix.rpcSchurStep`, `Matrix.rpcPivotPMF`, `Matrix.rpcStepPMF`.
- `Matrix.rpcStepFactorUpdate`, `Matrix.rpcNStepsPMF`, `Matrix.rpcFactorPMF`, `Matrix.rpcResidualPMF`, `Matrix.PosSemidef.sum_abs_diag_eq_trace`, `Matrix.PosSemidef.col_eq_zero_iff_diag_eq_zero`.
- `Matrix.IsSymm.rank_rpcSchurStep`, `Matrix.PosSemidef.rank_rpcSchurStep`, `Matrix.PosSemidef.rpc_rank_eq`, `Matrix.PosSemidef.rpc_rank_le`, `Matrix.PosSemidef.rpc_eq_self_of_rank_le`, `Matrix.PosSemidef.ae_mul_transpose_eq_of_rank_le`.
- `Matrix.rpcExpectedResidualOp`, `Matrix.PosSemidef.integral_rpcStepPMF_eq`, `Matrix.PosSemidef.integral_rpcResidualPMF_one_eq`, `Matrix.PosSemidef.inner_rpcExpectedResidualOp_eq_iInf`, `Matrix.PosSemidef.rpcExpectedResidualOp_mono`, `Matrix.PosSemidef.integral_rpcExpectedResidualOp_le`, `Matrix.PosSemidef.integral_rpcNStepsPMF_le_iterate`, `Matrix.PosSemidef.integral_trace_sub_rpcFactorPMF_le_trace_iterate`.

**Literature-linked results**

- *theorem, exact match* — Defines the single-step and k-step Randomly Pivoted Cholesky (RPC) Markov kernel, rank-one Schur complement update, factor/residual distributions, and expected residual operator Φ(A) = A - A²/tr(A). (9 declarations; Chen, Epperly, Tropp & Webber 2024)
- *theorem, exact match* — Proves PSD and Loewner invariants, Schur rank drop and exact recovery of low-rank PSD matrices, variational Loewner concavity of Φ, and the multi-step expected residual Loewner bound. (13 declarations; Chen, Epperly, Tropp & Webber 2024; Halko, Martinsson & Tropp 2011)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Chen, Epperly, Tropp & Webber 2024](https://doi.org/10.1002/cpa.22234), *Randomly pivoted Cholesky: Practical approximation of a kernel matrix with few entry evaluations*; [Halko, Martinsson & Tropp 2011](https://doi.org/10.1137/090771806), *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*


### Randomly Pivoted Cholesky: Projection Step and Expected Trace Error Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.RandomlyPivotedCholesky.TraceBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RandomlyPivotedCholesky/TraceBound.lean) · 10 public theorems · 2 definitions · 1,168 lines

Develops the rank-`r` spectral projection inequality and the expected trace error bounds of Chen, Epperly, Tropp, and Webber (*Randomly Pivoted Cholesky: Practical Approximation of a Kernel Matrix with Few Entry Evaluations*) for Randomly Pivoted Cholesky (RPC) on real positive semidefinite matrices `A : Matrix ι ι ℝ`, together with explicit `Fin 2` examples:

1. **Spectral tail and rank-`r` projection step** (`Matrix.PosSemidef.posSemidef_sub_truncatedSVD`, `Matrix.PosSemidef.trace_sub_truncatedSVD`, `Matrix.PosSemidef.integral_trace_rpcResidualPMF_le_two_pow_mul`, `Matrix.PosSemidef.integral_trace_sub_rpcFactorPMF_rank_step_le`).
2. **Expected trace error bounds** (`Matrix.PosSemidef.integral_trace_sub_rpcFactorPMF_le_of_log_bound`, `Matrix.PosSemidef.integral_trace_sub_rpcFactorPMF_le_of_rank_bound`, `Matrix.PosSemidef.integral_trace_sub_rpcFactorPMF_le`).
3. **Explicit `Fin 2` examples** (`Matrix.rpc_rank_one_exact_fin_two`, `Matrix.exists_rpc_trace_bound_fin_two`, `Matrix.rpc_sharpness_witnesses_fin_two`).

**Main declarations**

- `Matrix.PosSemidef.posSemidef_sub_truncatedSVD`, `Matrix.PosSemidef.trace_sub_truncatedSVD`, `Matrix.PosSemidef.integral_trace_rpcResidualPMF_le_two_pow_mul`, `Matrix.PosSemidef.integral_trace_sub_rpcFactorPMF_rank_step_le`.
- `Matrix.PosSemidef.integral_trace_sub_rpcFactorPMF_le_of_log_bound`, `Matrix.PosSemidef.integral_trace_sub_rpcFactorPMF_le_of_rank_bound`, `Matrix.PosSemidef.integral_trace_sub_rpcFactorPMF_le`.
- `Matrix.rpc_rank_one_exact_fin_two`, `Matrix.exists_rpc_trace_bound_fin_two`, `Matrix.rpc_sharpness_witnesses_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Proves the rank-r spectral tail projection inequality and the Chen–Epperly–Tropp–Webber expected trace error bounds for Randomly Pivoted Cholesky. (9 declarations; Chen, Epperly, Tropp & Webber 2024; Halko, Martinsson & Tropp 2011)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Chen, Epperly, Tropp & Webber 2024](https://doi.org/10.1002/cpa.22234), *Randomly pivoted Cholesky: Practical approximation of a kernel matrix with few entry evaluations*; [Halko, Martinsson & Tropp 2011](https://doi.org/10.1137/090771806), *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*


### Column-Pivoted QR Factorization and Unitary Rank-Revealing Bases

`PaperLib.NumericalAnalysis.LinearAlgebra.RankReduction.CPQR` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RankReduction/CPQR.lean) · 20 public theorems · 0 definitions · 644 lines

This module develops column-pivoted QR (CPQR) factorizations and unitary rank-revealing column and row bases for arbitrary rectangular matrices `A : Matrix (Fin m) (Fin n) 𝕜` over `ℝ` or `ℂ` (`[RCLike 𝕜]`) inside `namespace Matrix`.

**Main declarations**

- `Matrix.mul_permMatrix`, `Matrix.mul_conjTranspose_permMatrix`, `Matrix.permMatrix_mul_eq_submatrix`, `Matrix.conjTranspose_permMatrix_mul_eq_submatrix`, `Matrix.permMatrix_mul_conjTranspose`, `Matrix.conjTranspose_permMatrix_mul`, `Matrix.conjTranspose_permMatrix_eq_inv`, `Matrix.isUnit_permMatrix`: permutation-matrix unitary identities (complementing `TauCeti`'s `Matrix.permMatrix_mem_unitaryGroup`), inverse-conjugate identity, and row/column reindexing.
- `Matrix.isUnitaryCols_submatrix_castLE_of_mem_unitaryGroup`, `Matrix.isUnitaryCols_submatrix_tail_of_mem_unitaryGroup`, `Matrix.conjTranspose_submatrix_tail_mul_castLE_of_mem_unitaryGroup`, `Matrix.submatrix_castLE_mul_conjTranspose_add_tail_of_mem_unitaryGroup`, `Matrix.IsUpperTrapezoidal.submatrix_castLE_isUpperTriangular`, `Matrix.IsUpperTrapezoidal.submatrix_castLE_rows`: orthogonal complementary column-block splitting of matrices in `unitaryGroup (Fin m) R` and leading-row/leading-block restrictions of upper-trapezoidal matrices.
- `Matrix.exists_cpqr_factorization`, `Matrix.exists_thin_cpqr_factorization`: full and thin rank-revealing column-pivoted QR factorizations `A = Q * R * (π.permMatrix 𝕜)ᴴ` with invertible leading `A.rank × A.rank` upper-triangular block of strictly positive real diagonal and vanishing trailing rows.
- `Matrix.exists_unitary_colBasis`, `Matrix.exists_unitary_rowBasis`: unitary bases for the column space and orthogonal complement of `Aᴴ` (resp. row space and kernel of `A`).
- `Matrix.exists_cpqr_fin_two_three`, `Matrix.not_isUnit_unpivoted_qr_fin_two`: concrete `2 × 3` rank-1 CPQR witness requiring pivoting and unpivoted `2 × 2` sharpness witness.

**Literature-linked results**

- *theorem, exact match* — Proves full and thin rank-revealing column-pivoted QR factorizations A = Q R Pᴴ and existence of unitary column- and row-space bases over ℝ and ℂ. (6 declarations; Businger & Golub 1965; Chan 1987; Gu & Eisenstat 1996; Golub & Van Loan 2013)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Businger & Golub 1965](https://doi.org/10.1007/bf01436084), *Linear least squares solutions by Householder transformations*; [Chan 1987](https://doi.org/10.1016/0024-3795(87)90103-0), *Rank revealing QR factorizations*; [Gu & Eisenstat 1996](https://doi.org/10.1137/0917055), *Efficient Algorithms for Computing a Strong Rank-Revealing QR Factorization*


### Unitary Full and Reduced Singular Value Decompositions

`PaperLib.NumericalAnalysis.LinearAlgebra.RankReduction.UnitarySVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RankReduction/UnitarySVD.lean) · 31 public theorems · 7 definitions · 768 lines

This module develops rectangular diagonal singular-value matrices (`Matrix.rectDiagMatrix`), full and reduced unitary singular value decomposition predicates (`Matrix.IsUnitaryFullSVD` and `Matrix.IsUnitaryReducedSVD`) over `[RCLike 𝕜]` (covering both `ℝ` and `ℂ`), unconditional existence, spectral identification with `LinearMap.singularValues`, Gram eigenvalue equations, leading-slice extraction at rank `A.rank`, singular-vector and fundamental-subspace identities, and concrete `Fin 2 × Fin 3` positive and negative witnesses.

**Main declarations**

- `Matrix.rectDiagMatrix`, `Matrix.rectDiagMatrix_conjTranspose`, `Matrix.rectDiagMatrix_isUpperTrapezoidal`, `Matrix.rectDiagMatrix_mul_conjTranspose`, `Matrix.conjTranspose_rectDiagMatrix_mul`: rectangular `m × n` diagonal matrix and Gram products.
- `Matrix.IsUnitaryFullSVD`, `Matrix.IsUnitaryReducedSVD`: full and rank-reduced unitary SVD predicates with `_def` and `@[simp, grind =] _iff` characterizations.
- `Matrix.exists_unitary_full_svd`, `Matrix.singularValues_eq_of_isUnitaryFullSVD`, `Matrix.mul_conjTranspose_mul_eq_of_isUnitaryFullSVD`, `Matrix.conjTranspose_mul_self_mul_eq_of_isUnitaryFullSVD`, `Matrix.isUnitaryReducedSVD_of_isUnitaryFullSVD`, `Matrix.exists_unitary_reduced_svd`: unconditional existence, spectral identification, Gram equations, and leading-slice extraction.
- `Matrix.mulVec_col_V_of_isUnitaryReducedSVD`, `Matrix.conjTranspose_mulVec_col_U_of_isUnitaryReducedSVD`, `Matrix.dotProduct_col_U_mulVec_col_V_self`, `Matrix.dotProduct_col_U_mulVec_col_V_ne`, `Matrix.conjTranspose_mul_mul_eq_diagonal_of_isUnitaryReducedSVD`, `Matrix.range_U_eq_range_of_isUnitaryReducedSVD`, `Matrix.range_V_eq_range_conjTranspose_of_isUnitaryReducedSVD`: singular-vector actions, biorthogonality, diagonalization, and column/row-space identities.
- `Matrix.exists_isUnitarySVD_rank_two_real`, `Matrix.exists_isUnitarySVD_rank_two_complex`, and negative `Fin 2 × Fin 3` sharpness witnesses over `ℝ` and `ℂ`.

**Literature-linked results**

- *theorem, exact match* — Defines rectangular singular-value diagonal matrices and full and rank-reduced unitary SVD predicates over ℝ and ℂ. (3 declarations; Golub & Van Loan 2013; Trefethen & Bau 1997; Horn & Johnson 2012)
- *theorem, exact match* — Proves existence of full and reduced unitary SVDs, spectral identification with singularValues, Gram eigenvalue identities, and fundamental-subspace characterizations. (8 declarations; Golub & Van Loan 2013; Trefethen & Bau 1997; Horn & Johnson 2012)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Cline–Funderlic Rank Reduction and Wedderburn Rank-One Deflation

`PaperLib.NumericalAnalysis.LinearAlgebra.RankReduction.Wedderburn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RankReduction/Wedderburn.lean) · 27 public theorems · 2 definitions · 773 lines

Flags: 1 formalization caveat

This module develops the exact rank-reduction theory of Cline–Funderlic and Chu–Funderlic–Golub together with Wedderburn's rank-one deflation sequence over an arbitrary field with involution `[Field K] [StarRing K]`:

1. **Cline–Funderlic / Chu–Funderlic–Golub rank-reduction theorem**:
- `Matrix.range_inf_eq_bot_and_le_of_rank_sub`: additive rank splitting `(A - B).rank = A.rank - B.rank` implies disjointness of `range (A - B).mulVecLin` and `range B.mulVecLin` together with column- and row-space inclusions `range B ≤ range A` and `range Bᴴ ≤ range Aᴴ`.
- `Matrix.rank_sub_mul_inv_mul_eq`: for any two-sided sketch `Ωc`, `Ωr` such that `G⁻¹ = Ωrᴴ * A * Ωc` with `IsUnit G`, putting `F := A * Ωc` and `H := Aᴴ * Ωr`, the rank-`k` update `F * G * Hᴴ` achieves exact rank reduction `(A - F * G * Hᴴ).rank = A.rank - (F * G * Hᴴ).rank`.
- `Matrix.rank_sub_eq_sub_rank_iff_of_rank_eq`: when `(F * G * Hᴴ).rank = Fintype.card k`, exact rank reduction `(A - F * G * Hᴴ).rank = A.rank - (F * G * Hᴴ).rank` holds if and only if `F = A * Ωc`, `H = Aᴴ * Ωr`, `IsUnit G`, and `G⁻¹ = Ωrᴴ * A * Ωc` for some sketch matrices `Ωc` and `Ωr`.
2. **Wedderburn rank-one reduction sequence (`Matrix.wedderburnStep`, `Matrix.wedderburnMat`)**: one-step deflation `A - (star v ⬝ᵥ (A *ᵥ u))⁻¹ • vecMulVec (A *ᵥ u) (star v ᵥ* A)`, kernel and cokernel annihilation, rank drop by `1`, finite termination at `k = A.rank`, outer-product decomposition, factored form `A = F * G * Hᴴ`, induced exact sketch factorization `A = A * Ωc * (Ωrᴴ * A * Ωc)⁻¹ * Ωrᴴ * A`, and unconditional existence of valid Wedderburn pivot sequences `Matrix.exists_wedderburn_seq`.
3. **Concrete witnesses and sharpness counterexample**: positive `2 × 2` non-diagonal rank-`2` Wedderburn reductions over `ℚ` and `ℝ`, and a `2 × 2` counterexample showing that the `→` direction of `Matrix.rank_sub_eq_sub_rank_iff_of_rank_eq` fails when `(F * G * Hᴴ).rank < Fintype.card k`, even with `A = 1`, `G = 1` invertible, and `F, H ≠ 0`.

**Main declarations**

- `Matrix.rank_sub_eq_iff_rank_eq_add`, `Matrix.range_inf_eq_bot_and_le_of_rank_sub`, `Matrix.rank_sub_mul_inv_mul_eq`, `Matrix.rank_sub_eq_sub_rank_iff_of_rank_eq`.
- `Matrix.wedderburnStep`, `Matrix.wedderburnStep_def`, `Matrix.wedderburnStep_apply`, `Matrix.wedderburnStep_zero`, `Matrix.wedderburnStep_mulVec`, `Matrix.vecMul_wedderburnStep`, `Matrix.rank_wedderburnStep_eq`.
- `Matrix.wedderburnMat`, `Matrix.wedderburnMat_def`, `Matrix.wedderburnMat_zero`, `Matrix.wedderburnMat_succ`, `Matrix.wedderburnMat_rank_eq`, `Matrix.wedderburnMat_eq_zero_of_rank_eq`, `Matrix.eq_sum_wedderburn_outerProduct`, `Matrix.eq_mul_diagonal_inv_mul_of_wedderburn`, `Matrix.exists_sketch_eq_of_wedderburn`, `Matrix.exists_wedderburn_seq`.
- `Matrix.wedderburn_fin_two_witness_rat`, `Matrix.wedderburn_fin_two_witness_real`, `Matrix.exists_rank_sub_eq_and_not_sketch_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Defines Wedderburn's one-step rank-one deflation and iterated rank-reduction sequence over arbitrary fields with involution. (2 declarations; Wedderburn 1934; Chu, Funderlic & Golub 1995)
- *theorem, exact match* — Proves the Cline–Funderlic / Chu–Funderlic–Golub exact rank-reduction characterization and Wedderburn's rank-one deflation factorization theorem. (11 declarations; Cline & Funderlic 1979; Chu, Funderlic & Golub 1995; Wedderburn 1934)

**Sources**: [Wedderburn 1934](https://doi.org/10.1090/coll/017), *Lectures on Matrices*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Chu, Funderlic & Golub 1995](https://doi.org/10.1137/1037124), *A Rank-One Reduction Formula and Its Applications to Matrix Factorizations*; [Cline & Funderlic 1979](https://doi.org/10.1016/0024-3795(79)90158-7), *The rank of a difference of matrices and associated generalized inverses*


### Generalized Rayleigh Quotients, Shifted Inverse Iteration, and Rayleigh Quotient Iteration

`PaperLib.NumericalAnalysis.LinearAlgebra.RayleighIteration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RayleighIteration.lean) · 53 public theorems · 4 definitions · 1,044 lines

Flags: 2 formalization caveats

Generalized Rayleigh quotients of real matrix pencils, minimal-residual optimality and symmetric quadratic accuracy of `Matrix.rayleighQuotient`, power-iteration dominance-ratio scaling, spectral shift-and-invert transformations, and Parlett's quantitative local cubic convergence theorem for real symmetric Rayleigh quotient iteration (RQI).

**Main definitions**

- `Matrix.pencilRayleighQuotient`: generalized Rayleigh quotient `(x ⬝ᵥ A *ᵥ x) / (x ⬝ᵥ B *ᵥ x)` of a real matrix pencil `(A, B)`.
- `Matrix.shiftedInverseMatrix`: shifted inverse matrix `(A - scalar n μ)⁻¹`.
- `Matrix.rqiUnnormalizedStep`: unnormalized Rayleigh quotient iteration step `(A.shiftedInverseMatrix (A.rayleighQuotient x.ofLp)).toEuclideanLin x`.
- `Matrix.rqiStep`: unit-normalized Rayleigh quotient iteration step `‖A.rqiUnnormalizedStep x‖⁻¹ • A.rqiUnnormalizedStep x`.

**Main results**

- **Generalized Rayleigh quotient**: `Matrix.pencilRayleighQuotient_smul`, `Matrix.pencilRayleighQuotient_add_smul_left`, `Matrix.pencilRayleighQuotient_sub_smul_left`, `Matrix.pencilRayleighQuotient_transpose_mul_mul`, `Matrix.pencilRayleighQuotient_le_iff`, `Matrix.le_pencilRayleighQuotient_iff`, `Matrix.pencilRayleighQuotient_eq_of_mulVec_eq`, `Matrix.PosDef.pencilRayleighQuotient_eq_of_mulVec_eq`, `Matrix.pencilRayleighQuotient_swap_eq_inv_of_mulVec_eq`.
- **Minimal-residual optimality & quadratic accuracy**: `Matrix.inner_toEuclideanLin_sub_rayleighQuotient_smul`, `Matrix.norm_toEuclideanLin_sub_smul_sq`, `Matrix.norm_toEuclideanLin_sub_rayleighQuotient_smul_le`, `Matrix.isLeast_norm_toEuclideanLin_sub_smul`, `Matrix.norm_toEuclideanLin_sub_smul_eq_iff`, `Matrix.IsHermitian.rayleighQuotient_sub_mul_norm_sq_eq`, `Matrix.IsHermitian.abs_rayleighQuotient_sub_le_norm_mul_div_sq`, `Matrix.IsHermitian.abs_rayleighQuotient_sub_le_norm_mul_sin_vecAngle_sq`.
- **Power iteration & shift-and-invert**: `Matrix.pow_mulVec_of_mulVec_eq_smul`, `Matrix.pow_mulVec_add_smul_of_mulVec_eq`, `Matrix.inv_smul_pow_mulVec_add_smul_of_mulVec_eq`, `Matrix.norm_inv_smul_pow_toEuclideanLin_sub_le_of_orthonormal`, `Matrix.tan_vecAngle_inv_smul_pow_toEuclideanLin_le_of_orthonormal`, `Matrix.sub_scalar_mulVec_eq_sub_smul_iff`, `Matrix.shiftedInverseMatrix_mulVec_of_mulVec_eq`, `Matrix.shiftedInverseMatrix_toEuclideanLin_of_toEuclideanLin_eq`, `Matrix.abs_sub_lt_iff_abs_inv_sub_lt`, `Matrix.rqiUnnormalizedStep_smul`, `Matrix.rqiStep_smul_pos`, `Matrix.norm_rqiStep_of_rqiUnnormalizedStep_ne_zero`, `Matrix.vecAngle_rqiStep_eq_of_rqiUnnormalizedStep_ne_zero`.
- **Parlett's symmetric RQI cubic convergence & witnesses**: `Matrix.IsHermitian.eigengap_sub_abs_le_abs_sub_of_ne`, `Matrix.IsHermitian.isUnit_sub_scalar_of_forall_ne_eigenvalues`, `Matrix.IsHermitian.isUnit_sub_scalar_rayleighQuotient`, `Matrix.IsHermitian.rqiUnnormalizedStep_ne_zero`, `Matrix.IsHermitian.norm_rqiStep_eq_one`, `Matrix.IsHermitian.sin_vecAngle_rqiStep_le`, `Matrix.IsHermitian.sin_vecAngle_rqiStep_le_cubic`, `Matrix.IsHermitian.sin_vecAngle_rqiStep_le_cubic_of_sin_sq_lt`, `Matrix.IsHermitian.exists_rqiStep_contraction_finTwo`, `Matrix.exists_pencilRayleighQuotient_ne_of_dotProduct_eq_zero_finTwo`.

**Literature-linked results**

- *theorem, exact match* — Generalized matrix-pencil Rayleigh quotient, shifted inverse matrix (A - μI)⁻¹, and unnormalized/normalized Rayleigh quotient iteration steps. (4 declarations; Parlett 1998; Golub & Van Loan 2013)
- *theorem, exact match* — Minimal-residual optimality and quadratic accuracy of the symmetric Rayleigh quotient, shift-and-invert eigenpair transformation, and Parlett's quantitative local cubic convergence of RQI. (7 declarations; Parlett 1998; Saad 2011)

**Sources**: [Parlett 1998](https://doi.org/10.1137/1.9781611971163), *The Symmetric Eigenvalue Problem*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Saad 2011](https://doi.org/10.1137/1.9781611970739), *Numerical Methods for Large Eigenvalue Problems*


### Rectangular Spectral Conditioning, Submatrix Monotonicity, and $\ell_0$-Regularized Least Squares

`PaperLib.NumericalAnalysis.LinearAlgebra.RectangularConditioning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RectangularConditioning.lean) · 32 public theorems · 3 definitions · 745 lines

Flags: 1 formalization caveat

For rectangular matrices over `RCLike` scalar fields (`ℝ` and `ℂ`) and $\ell_0$-regularized Frobenius least-squares problems over `ℝ`, this module develops:

1. **Rectangular spectral condition number (`Matrix.l2CondNumberRect`)**: the spectral ratio `‖A‖ / A.minSingularValue` in the `Matrix.Norms.L2Operator` norm, together with nonnegativity, zero-guard lemmas, the lower bound `1 ≤ A.l2CondNumberRect` for full-column-rank matrices, unit-sphere attainment of `Matrix.minSingularValue`, the inverse spectral norm identity `‖A⁻¹‖ = (A.minSingularValue)⁻¹`, and exact agreement with `Matrix.l2CondNumber` for arbitrary nonsingular square matrices `A : Matrix n n 𝕜` (including empty index types).
2. **Column-submatrix monotonicity and Gram positive definiteness**: extracting columns along an injective map `e : n' → n` never increases the spectral norm `‖A‖`, never decreases `Matrix.minSingularValue` (when `[Nonempty n']`), never increases `Matrix.l2CondNumberRect` (when `[Nonempty n']` and `0 < A.minSingularValue`), and preserves both Gram positive definiteness `(Aᴴ * A).PosDef` and Gram invertibility `IsUnit (Aᴴ * A)`.
3. **Singularity characterization and near-null ill-conditioning bounds**: nontrivial kernel vectors force `A.minSingularValue = 0` and `(Aᴴ * A).det = 0`, and conversely when `[Nonempty n]`, `A.minSingularValue = 0` implies `(Aᴴ * A).det = 0` and yields a unit kernel vector; quantitatively, any near-null vector `‖A.toEuclideanLin c‖ ≤ ε * ‖c‖` bounds `A.minSingularValue ≤ ε` from above and `‖A‖ / ε ≤ A.l2CondNumberRect` from below.
4. **$\ell_0$-regularized Frobenius least squares (`Matrix.l0FrobeniusObjective`)**: unconditional existence of a global minimizer of `‖B - A * X‖_F ^ 2 + lam * X.nnz` for any `0 ≤ lam` via orthogonal projection (`Submodule.starProjection`) onto finite support subspaces, columnwise additive decoupling, support-restricted least-squares optimality and normal equations `(Aᵀ * (A * X_opt - B)) i j = 0` on active entries, and sharpness of `0 ≤ lam` via a `1 × 1` non-existence witness for every `lam < 0`.

**Main declarations**

- `Matrix.l2CondNumberRect`, `Matrix.l2CondNumberRect_def`, `Matrix.l2CondNumberRect_nonneg`, `Matrix.l2CondNumberRect_zero`, `Matrix.l2CondNumberRect_of_minSingularValue_eq_zero`, `Matrix.l2CondNumberRect_of_isEmpty`, `Matrix.one_le_l2CondNumberRect`, `Matrix.l2CondNumberRect_eq_div_singularValues`, `Matrix.exists_norm_eq_one_norm_toEuclideanLin_eq_minSingularValue`, `Matrix.l2_opNorm_inv_eq_inv_minSingularValue`, `Matrix.l2CondNumberRect_eq_l2CondNumber`.
- `Matrix.l2_opNorm_submatrix_cols_le`, `Matrix.isUnit_gram_iff_injective_toEuclideanLin`, `Matrix.posDef_gram_iff_isUnit_gram`, `Matrix.minSingularValue_pos_iff_isUnit_gram`, `Matrix.minSingularValue_le_submatrix_cols`, `Matrix.l2CondNumberRect_submatrix_cols_le`, `Matrix.posDef_gram_submatrix_cols`, `Matrix.isUnit_gram_submatrix_cols`.
- `Matrix.minSingularValue_eq_zero_of_mulVec_eq_zero`, `Matrix.exists_unit_ker_of_minSingularValue_eq_zero`, `Matrix.minSingularValue_le_div_of_norm_mulVec_le`, `Matrix.div_le_l2CondNumberRect_of_norm_mulVec_le`.
- `Matrix.l0FrobeniusObjective`, `Matrix.l0FrobeniusObjective_def`, `Matrix.l0FrobeniusObjective_nonneg`, `Matrix.l0FrobeniusObjective_zero`, `Matrix.l0FrobeniusObjective_zero_param`, `Matrix.l0FrobeniusObjective_eq_sum_cols`, `Matrix.exists_isMin_l0FrobeniusObjective`, `Matrix.isMin_l0FrobeniusObjective_col`, `Matrix.isMin_frobenius_on_supportPattern_of_isMin_l0FrobeniusObjective`, `Matrix.isMin_l0FrobeniusObjective_normal_eq`, `Matrix.not_exists_isMin_l0FrobeniusObjective_of_neg`.

**Literature-linked results**

- *theorem, exact match* — Rectangular ℓ² spectral condition number and ℓ₀-regularized Frobenius least-squares objective. (2 declarations; Golub & Van Loan 2013; Björck 1996)
- *theorem, exact match* — Inverse-norm identity, agreement with square condition number, column-submatrix monotonicity of minimum singular value and condition number, and existence/normal equations for ℓ₀-regularized Frobenius least squares. (7 declarations; Golub & Van Loan 2013; Horn & Johnson 1985)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*


### Restricted Additive Schwarz Preconditioning and Weighted Operator Norms

`PaperLib.NumericalAnalysis.LinearAlgebra.RestrictedAdditiveSchwarz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RestrictedAdditiveSchwarz.lean) · 79 public theorems · 18 definitions · 1,239 lines

Abstract Petrov–Galerkin sesquilinear theory, matrix expanded-transfer algebra, nodal coordinate equivalence, and Hermitian positive-definite weighted operator norm theory for Restricted Additive Schwarz (RAS) domain-decomposition preconditioners over `RCLike` scalar fields and commutative rings.

**Main declarations**

- **Variational sesquilinear RAS (Part 1)**: `LinearMap.ConjDual`, `LinearMap.sesqToConjDual`, `LinearMap.conjDualPullback`, `LinearMap.rasPrecondInv`, `LinearMap.IsSesqSchwarzOp`, `LinearMap.isSesqSchwarzOp_of_equiv`, `LinearMap.eq_of_isSesqSchwarzOp`, `LinearMap.existsUnique_isSesqSchwarzOp`, `LinearMap.rasPrecondInv_comp_sesqToConjDual`, `LinearMap.exists_rasPrecondInv_ne_sum_comp_schwarz`, `LinearMap.rasIterStep`, `LinearMap.rasIterStep_sub_eq`, `LinearMap.rasIterStep_eq_add_sum_local`, `LinearMap.rasIterStep_eq_add_sum_of_local_var`.
- **Matrix RAS, expanded transfer, and nodal basis bridge (Part 2)**: `Matrix.rasMatrixPrecondInv`, `Matrix.rasMatrixStep`, `Matrix.rasErrorMatrix`, `Matrix.rasRowProlong`, `Matrix.rasColRestrict`, `Matrix.rasColProj`, `Matrix.rasExpandedTransfer`, `Matrix.rasRowProlong_mul_rasColRestrict`, `Matrix.rasRowProlong_mul_rasColProj`, `Matrix.rasErrorMatrix_eq_sum_of_pou`, `Matrix.rasErrorMatrix_eq_rasRowProlong_mul_of_pou`, `Matrix.rasErrorMatrix_mul_rasRowProlong_of_pou`, `Matrix.rasExpandedTransfer_mul_rasColRestrict_mul_rasRowProlong_of_pou`, `Matrix.pow_rasErrorMatrix_mul_rasRowProlong_of_pou`, `Matrix.pow_rasErrorMatrix_eq_expanded_of_pou`, `Matrix.pow_rasErrorMatrix_eq_expanded_of_pou_of_one_le`, `Matrix.sesqStiffness`, `Matrix.sesqLoadVec`, `Matrix.sesqConjDualEquiv`, `Matrix.repr_rasIterStep_eq_rasMatrixStep`.
- **Weighted operator norm and eigenvalue characterization (Part 3)**: `Matrix.weightedOpNorm`, `Matrix.energyNorm_toEuclideanLin_le_weightedOpNorm`, `Matrix.weightedOpNorm_mul_le`, `Matrix.weightedOpNorm_pow_le`, `Matrix.weightedOpNorm_pow_rasErrorMatrix_le_of_pou`, `Matrix.exists_unit_energyNorm_attains`, `Matrix.isGreatest_energyNorm_unit_sphere`, `Matrix.weightedOpNorm_eq_sSup_div`, `Matrix.sqrt_conj_inv_mul_conjTranspose_mul_mul`, `Matrix.spectrum_inv_mul_conjTranspose_mul_mul`, `Matrix.mem_spectrum_inv_mul_conjTranspose_mul_mul_nonneg`, `Matrix.isGreatest_spectrum_weightedOpNorm_sq`, `Matrix.weightedOpNorm_eq_sqrt_sSup_spectrum`, `Matrix.weightedOpNorm_eq_sqrt_eigenvalues₀`, `Matrix.weightedOpNorm_pow_eq_sqrt_sSup_spectrum`, `Matrix.exists_weightedOpNorm_transient_growth_complex_fin_two`, `Matrix.exists_overlapping_ras_pou_complex_fin_three`.

**Literature-linked results**

- *theorem, exact match* — Variational sesquilinear RAS operators, matrix partition-of-unity RAS preconditioner and expanded-transfer algebra, and HPD-weighted operator norm. (10 declarations; Cai & Sarkis 1999; Efstathiou & Gander 2003; Frommer & Szyld 2001)
- *theorem, exact match* — Well-posedness of local sesquilinear Schwarz solvers, expanded-transfer power intertwining under partitions of unity, nodal equivalence, and spectral characterization of HPD-weighted operator norms. (6 declarations; Cai & Sarkis 1999; Efstathiou & Gander 2003; Frommer & Szyld 2001)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Cai & Sarkis 1999](https://doi.org/10.1137/s106482759732678x), *A Restricted Additive Schwarz Preconditioner for General Sparse Linear Systems*; [Efstathiou & Gander 2003](https://doi.org/10.1023/b:bitn.0000014563.33622.1d), *Why Restricted Additive Schwarz Converges Faster than Additive Schwarz*; [Frommer & Szyld 2001](https://doi.org/10.1137/s0036142900370824), *An Algebraic Convergence Theory for Restricted Additive Schwarz Methods Using Weighted Max Norms*


### Restricted Low-Rank Matrix Approximation (Friedland–Torokhti Theory)

`PaperLib.NumericalAnalysis.LinearAlgebra.RestrictedLowRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RestrictedLowRank.lean) · 62 public theorems · 5 definitions · 1,147 lines

This module develops the variational geometry, closed-form Moore–Penrose truncated singular-value estimator, and sharp spectral-gap uniqueness theory for restricted low-rank Frobenius matrix approximation `min_{rank(W) ≤ r} ‖A - B * W * C‖_F` over `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`), following S. Friedland and A. Torokhti, *SIAM J. Matrix Anal. Appl.* 29(2), 656–659 (2007), together with the classical unconstrained theory of C. Eckart and G. Young (1936) and L. Mirsky (1960):

1. **Left and right Moore–Penrose orthogonal projectors (`Matrix.leftRangeProj`, `Matrix.rightRowProj`)**: algebraic projector identities (`P_B = B * B.pinv`, `Q_C = C.pinv * C`), Hermiticity, idempotence, cancellation, rank preservation, full-rank trivialization, compact orthonormal singular-value formulas `P_B = U * Uᴴ`, `Q_C = V * Vᴴ`, and bridges to `Matrix.rangeProjector` over `ℝ` (`LowRankPreconditioning.lean`), `Submodule.starProjection` (`PrincipalPivot/Basic.lean`), PSD/Loewner bounds, and Borel measurability.
2. **Projected target and Pythagorean Frobenius decomposition (`Matrix.restrictedTarget`)**: orthogonal splitting `‖A - B * W * C‖_F^2 = ‖P_B A Q_C - B * W * C‖_F^2 + ‖A - P_B A Q_C‖_F^2` and automatic two-sided subspace invariance `P_B * Z * Q_C = Z` of every best rank-at-most-`r` Frobenius approximant `Z` of `P_B * A * Q_C`.
3. **Friedland–Torokhti estimator and fiber-minimal Frobenius norm (`Matrix.restrictedLowRankSol`)**: closed-form rank-at-most-`r` minimizer `B.pinv * (restrictedTarget A B C).truncatedSVD r * C.pinv`, lifting of arbitrary best rank-at-most-`r` approximants of `restrictedTarget A B C`, and fiber-wise Pythagorean norm minimization `‖W‖_F^2 = ‖B⁺ (B W C) C⁺‖_F^2 + ‖W - B⁺ (B W C) C⁺‖_F^2`.
4. **Restricted spectral-gap uniqueness (`Matrix.IsRestrictedSpectralGap`)**: global minimum-norm uniqueness of `restrictedLowRankSol` under `r = 0 ∨ IsRestrictedSpectralGap (restrictedTarget A B C) r`, and exact necessary-and-sufficient spectral-gap characterizations of both optimal-product uniqueness and fiber-minimal rank-at-most-`r` uniqueness for `1 ≤ r`.
5. **Sharpness on `Matrix (Fin 2) (Fin 2) ℝ`**: when the spectral gap fails (`A = B = I_2`, `C = \mathrm{diag}(1, 2)`, `r = 1`), distinct rank-`1` minimizers attain different Frobenius norms depending on singular-basis ordering, while `\mathrm{diag}(0, 1/2)` is the unique global minimum-norm rank-at-most-`1` minimizer under standard Lean axioms.

**Main declarations**

- `Matrix.leftRangeProj`, `Matrix.rightRowProj`: left column-space and right row-space Moore–Penrose orthogonal projectors `B * B.pinv` and `C.pinv * C`.
- `Matrix.leftRangeProj_eq_rangeProjector`, `Matrix.rightRowProj_eq_rangeProjector_transpose`, `Matrix.toEuclideanLin_leftRangeProj`, `Matrix.toEuclideanLin_rightRowProj`, `Matrix.leftRangeProj_eq_of_range_eq`, `Matrix.rightRowProj_eq_of_ker_eq`, `Matrix.posSemidef_leftRangeProj`, `Matrix.posSemidef_rightRowProj`, `Matrix.leftRangeProj_le_one`, `Matrix.rightRowProj_le_one`, `Matrix.measurable_leftRangeProj`, `Matrix.measurable_rightRowProj`: canonical bridges to `Matrix.rangeProjector` and `Submodule.starProjection`, Loewner/PSD bounds, and measurability.
- `Matrix.leftRangeProj_eq_mul_conjTranspose_of_svd`, `Matrix.rightRowProj_eq_mul_conjTranspose_of_svd`: compact orthonormal SVD projector formulas.
- `Matrix.restrictedTarget`, `Matrix.frobenius_norm_sub_mul_mul_sq_eq`, `Matrix.frobenius_norm_restrictedTarget_sub_sq_eq`, `Matrix.bestApprox_restrictedTarget_invariance`: projected target, Pythagorean decomposition, and automatic subspace invariance of best low-rank approximants.
- `Matrix.restrictedLowRankSol`, `Matrix.rank_restrictedLowRankSol_le`, `Matrix.mul_restrictedLowRankSol_mul`, `Matrix.frobenius_norm_sub_restrictedLowRankSol_le`, `Matrix.frobenius_norm_sub_pinv_mul_pinv_le_of_bestApprox`, `Matrix.frobenius_norm_sq_eq_pinv_mul_pinv_add`, `Matrix.frobenius_norm_pinv_mul_pinv_le_of_mul_eq`: Friedland–Torokhti estimator and fiber-wise minimum Frobenius norm.
- `Matrix.IsRestrictedSpectralGap`, `Matrix.eq_truncatedSVD_of_isRestrictedSpectralGap`, `Matrix.frobenius_norm_restrictedLowRankSol_le_of_gap`, `Matrix.eq_restrictedLowRankSol_of_gap`, `Matrix.exists_ne_bestApprox_of_not_isRestrictedSpectralGap`, `Matrix.existsUnique_optimal_product_iff_isRestrictedSpectralGap`, `Matrix.existsUnique_fiberMinimal_iff_isRestrictedSpectralGap`: sharp spectral-gap uniqueness.
- `Matrix.not_isRestrictedSpectralGap_fin_two_witness`, `Matrix.unique_minNorm_restrictedLowRank_fin_two_witness`: `2 × 2` sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Left range and right row-space projectors, projected target, Friedland-Torokhti closed-form rank-constrained estimator, and spectral-gap uniqueness predicate. (5 declarations; Friedland & Torokhti 2007)
- *theorem, exact match* — Friedland-Torokhti optimality and minimum-norm uniqueness characterization for restricted low-rank Frobenius approximation min_{rank W ≤ r} ‖A - B W C‖_F. (6 declarations; Friedland & Torokhti 2007; Eckart & Young 1936; Mirsky 1960)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Friedland & Torokhti 2007](https://doi.org/10.1137/06065551), *Generalized Rank-Constrained Matrix Approximations*; [Eckart & Young 1936](https://doi.org/10.1007/bf02288367), *The Approximation of One Matrix by Another of Lower Rank*; [Mirsky 1960](https://doi.org/10.1093/qmath/11.1.50), *Symmetric Gauge Functions and Unitarily Invariant Norms*


### Restricted Additive Schwarz and ORAS Domain Decomposition Preconditioners

`PaperLib.NumericalAnalysis.LinearAlgebra.RestrictedSchwarz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RestrictedSchwarz.lean) · 30 public theorems · 5 definitions · 689 lines

Matrix theory of Boolean subdomain restriction matrices, discrete partitions of unity, Optimized Restricted Additive Schwarz (ORAS) preconditioners $M_{\mathrm{ORAS}}^{-1} = \sum_s R_s^{\mathrm{T}} D_s A_s^{-1} R_s$, and right-preconditioned GMRES residual invariance over commutative rings and `RCLike` fields $\mathbb{R}, \mathbb{C}$.

**Main declarations**

- **Boolean restriction & extension**: `Matrix.boolRestriction`, `Matrix.boolRestriction_def`, `Matrix.boolRestriction_apply`, `Matrix.boolRestriction_mulVec`, `Matrix.boolRestriction_transpose_mulVec`, `Matrix.boolRestriction_mul_transpose`, `Matrix.boolRestriction_transpose_mul`, `Matrix.boolRestriction_transpose_mul_diagonal_mul`, `Matrix.boolRestriction_mul_diagonal_mul_transpose`.
- **Discrete partition of unity**: `Matrix.IsDiscretePartitionOfUnity`, `Matrix.isDiscretePartitionOfUnity_def`, `Matrix.isDiscretePartitionOfUnity_iff`, `Matrix.isDiscretePartitionOfUnity_boolRestriction_iff`, `Matrix.subdomainMultiplicity`, `Matrix.invMultiplicityWeight`, `Matrix.isDiscretePartitionOfUnity_invMultiplicityWeight`.
- **ORAS preconditioner & exactness theorems**: `Matrix.orasPrecondInv`, `Matrix.orasPrecondInv_def`, `Matrix.orasPrecondInv_mulVec`, `Matrix.orasPrecondInv_one`, `Matrix.orasPrecondInv_unique`, `Matrix.mul_orasPrecondInv_unique`, `Matrix.orasPrecondInv_diagonal`, `Matrix.mul_orasPrecondInv_diagonal`, `Matrix.mul_orasPrecondInv_of_pairwiseDisjoint`, `Matrix.orasPrecondInv_mul_of_pairwiseDisjoint`.
- **Right-preconditioned GMRES residual invariance**: `Matrix.rightPrecondOp_mulVec_eq_iff`, `Matrix.linearResidual_rightPrecondOp`, `Matrix.norm_linearResidual_rightPrecondOp`, `Matrix.isLeast_norm_linearResidual_rightPrecondOp_gmresIterate`, `Matrix.norm_linearResidual_rightPrecondOp_gmresIterate_one_eq_zero`.
- **Sharpness**: `Matrix.exists_unscaled_additiveSchwarz_ne_one_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Boolean subdomain restriction matrices, discrete partitions of unity, inverse-multiplicity weights, and Optimized Restricted Additive Schwarz (ORAS) preconditioner. (5 declarations; St-Cyr, Gander & Thomas 2007; Cai & Sarkis 1999)
- *theorem, exact match* — Partition-of-unity property of inverse-multiplicity weights, exact inversion on diagonal and disjoint decompositions, and residual optimality of right-preconditioned GMRES. (5 declarations; St-Cyr, Gander & Thomas 2007; Cai & Sarkis 1999)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [St-Cyr, Gander & Thomas 2007](https://doi.org/10.1137/060652610), *Optimized Multiplicative, Additive, and Restricted Additive Schwarz Preconditioning*; [Cai & Sarkis 1999](https://doi.org/10.1137/s106482759732678x), *A Restricted Additive Schwarz Preconditioner for General Sparse Linear Systems*


### Richardson–Lucy Multiplicative Iteration and Csiszár Divergence Convergence

`PaperLib.NumericalAnalysis.LinearAlgebra.RichardsonLucy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RichardsonLucy.lean) · 68 public theorems · 6 definitions · 1,219 lines

Flags: 2 formalization caveats

This module develops finite-dimensional Richardson–Lucy (Expectation–Maximization) multiplicative deconvolution and Csiszár $I$-divergence convergence theory for nonnegative linear inverse problems $g = T f$ with $T : \mathrm{Matrix}\,m\,n\,\mathbb{R}$:

1. **Column sums, amplification factor, multiplicative step, and iteration**: `Matrix.colMass`, `Matrix.richardsonLucyAmp`, `Matrix.richardsonLucyStep`, and `Matrix.richardsonLucyIter`, together with bridges to `Matrix.colStochastic`, cone nonnegativity, strict positivity preservation, active observation positivity, boundary zero-pinning, scaling homogeneities, and weighted mass conservation.
2. **Exact solutions, fixed points, and null-space persistence**: fixed-point stationarity of exact consistent solutions and persistence of arbitrary kernel perturbations $F + w$ ($T w = 0$) across all iterations.
3. **Csiszár $I$-divergence Lyapunov descent and global convergence**: finite-vector Csiszár $I$-divergence `Matrix.csiszarDiv` (nonnegativity, definiteness, and coordinatewise convergence criterion), support-positivity invariance for consistent nonnegative data $g = T F$, the Csiszár–Tusnády Lyapunov descent inequality, unconditional forward-image convergence $T f^{(k)} \to T F$, solution-set cluster convergence, and global exact restoration $f^{(k)} \to F$ under nonnegative fiber uniqueness.
4. **Singular value mode sensitivity**: Fréchet directional derivative of `Matrix.richardsonLucyAmp` and exact singular-mode sensitivity along columns of `Matrix.CompactSVD` and `Matrix.FullSVD`, including first-order insensitivity to zero singular values and right null-space singular vectors.
5. **Rank-deficient `Fin 3` witnesses**: a singular $3 \times 3$ column-stochastic matrix with one-dimensional kernel exhibiting both global exact restoration of a boundary-pinned target $(1, 0, 0)$ and distinct strictly positive fixed-point persistence for an interior target $(1/3, 1/3, 1/3)$.

**Main declarations**

- **Column sums and Richardson–Lucy operators**: `Matrix.colMass`, `Matrix.colMass_smul`, `Matrix.colMass_nonneg`, `Matrix.colMass_pos_iff`, `Matrix.colMass_eq_one_of_mem_colStochastic`, `Matrix.sum_colMass_mul_eq_sum_mulVec`, `Matrix.richardsonLucyAmp`, `Matrix.richardsonLucyStep`, `Matrix.richardsonLucyIter`, `Matrix.richardsonLucyAmp_nonneg`, `Matrix.richardsonLucyStep_nonneg`, `Matrix.richardsonLucyIter_nonneg`, `Matrix.richardsonLucyStep_pos`, `Matrix.richardsonLucyIter_pos`, `Matrix.mulVec_richardsonLucyIter_pos_of_ne_zero`, `Matrix.richardsonLucyStep_eq_zero_of_eq_zero`, `Matrix.richardsonLucyIter_eq_zero_of_eq_zero`, `Matrix.richardsonLucyAmp_smul_left`, `Matrix.richardsonLucyAmp_smul_right`, `Matrix.richardsonLucyStep_smul_left`, `Matrix.richardsonLucyStep_smul_right`, `Matrix.richardsonLucyIter_smul`, `Matrix.smul_richardsonLucyStep`, `Matrix.sum_colMass_mul_richardsonLucyStep`, `Matrix.sum_richardsonLucyStep_of_mem_colStochastic`, `Matrix.sum_richardsonLucyIter_succ_of_mem_colStochastic`.
- **Exact solutions and null-space persistence**: `Matrix.richardsonLucyAmp_eq_one_of_mulVec_eq`, `Matrix.richardsonLucyStep_eq_self_of_mulVec_eq`, `Matrix.richardsonLucyIter_eq_self_of_mulVec_eq`, `Matrix.richardsonLucyIter_add_of_mulVec_eq_zero`.
- **Csiszár $I$-divergence and convergence**: `Matrix.csiszarDiv`, `Matrix.csiszarDiv_nonneg`, `Matrix.csiszarDiv_eq_zero_iff`, `Matrix.tendsto_of_tendsto_csiszarDiv_zero`, `Matrix.csiszarDiv_mulVec_le_sub_richardsonLucyStep`, `Matrix.antitone_csiszarDiv_richardsonLucyIter`, `Matrix.sum_range_csiszarDiv_mulVec_richardsonLucyIter_le`, `Matrix.tendsto_csiszarDiv_mulVec_richardsonLucyIter`, `Matrix.tendsto_mulVec_richardsonLucyIter`, `Matrix.tendsto_mulVec_richardsonLucyIter_of_pos`, `Matrix.tendsto_nhdsSet_richardsonLucyIter`, `Matrix.tendsto_richardsonLucyIter_of_unique_nonneg_mulVec`, `Matrix.tendsto_richardsonLucyIter_of_unique_nonneg_mulVec_of_pos`.
- **SVD mode sensitivity**: `Matrix.hasDerivAt_richardsonLucyAmp`, `Matrix.CompactSVD.IsCompactSVD.hasDerivAt_richardsonLucyAmp_col_V`, `Matrix.CompactSVD.IsCompactSVD.hasDerivAt_richardsonLucyAmp_col_V_of_eq_zero`, `Matrix.FullSVD.IsFullSVD.hasDerivAt_richardsonLucyAmp_col_V`, `Matrix.FullSVD.IsFullSVD.hasDerivAt_richardsonLucyAmp_col_V_of_eq_zero`, `Matrix.FullSVD.IsFullSVD.hasDerivAt_richardsonLucyAmp_col_V_of_ge`, `Matrix.FullSVD.IsFullSVD.hasDerivAt_richardsonLucyAmp_col_V_sq`, `Matrix.FullSVD.IsFullSVD.hasDerivAt_richardsonLucyAmp_col_V_sq_of_eq_zero`.
- **Rank-deficient `Fin 3` witnesses**: `Matrix.richardsonLucy_fin_three_boundary_restoration`, `Matrix.richardsonLucy_fin_three_interior_nonuniqueness`.

**Literature-linked results**

- *theorem, exact match* — Column mass weights, Richardson-Lucy multiplicative amplification factor and iteration, and Csiszár I-divergence. (5 declarations; Csiszár 1991)
- *theorem, exact match* — Mass conservation, definiteness and monotone descent of Csiszár I-divergence, forward-image and unique-solution convergence of Richardson-Lucy iterates, and amplification Fréchet derivative. (6 declarations; Csiszár 1991)

**Sources**: [Hansen 1998](https://doi.org/10.1137/1.9780898719697), *Rank-Deficient and Discrete Ill-Posed Problems*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Csiszár 1991](https://doi.org/10.1214/aos/1176348385), *Why Least Squares and Maximum Entropy? An Axiomatic Approach to Inference for Linear Inverse Problems*


### PSD Ridge Leverage Scores, Effective Dimension, and Tail Eigenvalue Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.RidgeLeverageMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RidgeLeverageMatrix.lean) · 59 public theorems · 5 definitions · 1,091 lines

For finite positive semidefinite matrices `A : Matrix n n 𝕜` over `[RCLike 𝕜]` (`ℝ` or `ℂ`) and regularization `lam > 0`, this module develops the matrix-theoretic ridge leverage and effective dimension API inside `namespace Matrix`:

1. **PSD ridge leverage scores (`psdRidgeLeverage`)**: diagonal entries `RCLike.re ((A * (shiftDiag A (lam : 𝕜))⁻¹) i i)`, real specialization, zero/diagonal evaluation, `[0, 1)` bounds, joint scale invariance, and equality with `Matrix.ridgeLeverageScore` for real Gram matrices `X * Xᵀ` and `Xᵀ * X`.
2. **PSD effective dimension (`psdEffectiveDim`)**: trace and eigenvalue formulas `∑ λ_j / (λ_j + lam)`, zero characterization, rank/dimension bounds, regularization antitonicity, Loewner monotonicity, and Cauchy interlacing bounds for principal submatrices and top-`b` spectral truncations `hA.spectralTrunc b`.
3. **Maximal degrees of freedom, tail condition number, and approximate scores**: `psdMaxDegFreedom`, `tailCondition` (including the shifted bound `≤ 2`), and `IsApproxRidgeLeverage` with exact and uniform constructions.
4. **Frangella–Tropp–Udell tail eigenvalue and tail sum bounds**: bounds on tail eigenvalues `eigenvalues₀ j ≤ lam`, tail sums `∑_{j ≥ k} λ_j ≤ k * lam`, and `2 * λ_r + r⁻¹ * ∑_{j ≥ r} λ_j ≤ (2 / 3) * rho` when `4 * psdEffectiveDim A rho ≤ r`.
5. **Concrete finite-dimensional witnesses**: `Fin 3` diagonal verification and `Fin 2` sharpness counterexamples.

**Main declarations**

- `Matrix.psdRidgeLeverage`, `Matrix.psdRidgeLeverage_mul_transpose_eq_ridgeLeverageScore`, `Matrix.psdRidgeLeverage_nonneg`, `Matrix.psdRidgeLeverage_lt_one`, `Matrix.psdRidgeLeverage_smul_eq`.
- `Matrix.psdEffectiveDim`, `Matrix.psdEffectiveDim_eq_sum_eigenvalues₀`, `Matrix.psdEffectiveDim_mul_transpose_eq_statDim`, `Matrix.psdEffectiveDim_le_rank`, `Matrix.psdEffectiveDim_antitone_lam`, `Matrix.psdEffectiveDim_mono`, `Matrix.psdEffectiveDim_submatrix_le`, `Matrix.psdEffectiveDim_submatrix_le_spectralTrunc`, `Matrix.psdEffectiveDim_spectralTrunc_le`.
- `Matrix.psdMaxDegFreedom`, `Matrix.tailCondition`, `Matrix.tailCondition_shiftDiag_bound`, `Matrix.IsApproxRidgeLeverage`, `Matrix.isApproxRidgeLeverage_exact`, `Matrix.isApproxRidgeLeverage_uniform`.
- `Matrix.eigenvalues₀_le_of_two_mul_psdEffectiveDim_le`, `Matrix.tail_sum_eigenvalues₀_le_of_psdEffectiveDim_le`, `Matrix.two_mul_eigenvalue_add_inv_mul_tail_le_of_four_mul_psdEffectiveDim_le`.
- `Matrix.exists_psdRidgeLeverage_tailCondition_witness_fin_three`, `Matrix.exists_tail_eigenvalue_sharpness_fin_two`.

**Literature-linked results**

- *theorem, exact match* — PSD ridge leverage scores, statistical effective dimension, maximum degrees of freedom, tail condition number, and approximate ridge-leverage predicate. (5 declarations; Cohen, Musco & Musco 2015; Martinsson & Tropp 2020)
- *theorem, exact match* — Unit upper bound on ridge leverage scores, trace and rank identities for effective dimension, and eigenvalue/tail-sum bounds controlled by statistical effective dimension. (6 declarations; Cohen, Musco & Musco 2015; Martinsson & Tropp 2020)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Cohen, Musco & Musco 2015](https://doi.org/10.48550/arxiv.1511.07263), *Input Sparsity Time Low-Rank Approximation via Ridge Leverage Score Sampling*; [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*


### Ritz–Galerkin Subspace Projection, Deflation, and Energy Safeguards

`PaperLib.NumericalAnalysis.LinearAlgebra.RitzProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RitzProjection.lean) · 65 public theorems · 6 definitions · 793 lines

Variational and algebraic theory of $A$-orthogonal (Ritz–Galerkin) subspace projections, deflated two-stage subspace correction, ridge-regularized Gram normal equations, and energy-acceptance safeguards for real symmetric positive definite matrices $A \in M_{I \times I}(\mathbb{R})$ and arbitrary (possibly rank-deficient or empty) column matrices $W \in M_{I \times J}(\mathbb{R})$:

1. **Energy inner product and `energyQuad` / `energyNorm` bridges**: identification of the Euclidean `A`-inner product with `u ⬝ᵥ (A *ᵥ v)`, bridging `Matrix.energyNorm` and `Matrix.energyQuad`.
2. **Ritz–Galerkin coefficients and projection (`Matrix.ritzCoeff`, `Matrix.ritzProjection`)**: Moore–Penrose normal-equation solvability `(Wᵀ * A * W) *ᵥ ritzCoeff A W b = Wᵀ *ᵥ b` for arbitrary `W` via `CFC.sqrt A`, $A$-orthogonality of the Ritz error, uniqueness of `W *ᵥ y`, Pythagorean energy splitting, variational `IsLeast` minimization over `J → ℝ` and `LinearMap.range W.mulVecLin`, column-span invariance, and nonsingular inverse specialization.
3. **Deflated two-stage Ritz, ridge-regularized Gram, and energy-acceptance safeguards**: nested two-stage `IsLeast` energy-norm optimality chain, exact energy identity and non-increase under positive-semidefinite ridge regularization `R`, symmetric energy-acceptance criterion, and optimal nonnegative step-size safeguard `Matrix.energyAcceptedStep`.
4. **Non-vacuity and sharpness witnesses on `Fin 2`**: concrete SPD `A` and rank-deficient `W` with duplicate columns exhibiting strict energy drop, span invariance, suboptimality of `R = 1` ridge regularization, and directional energy-acceptance separation.

**Main declarations**

- `Matrix.inner_toEuclideanLin_eq_dotProduct`, `Matrix.energyNorm_eq_sqrt_energyQuad`, `Matrix.energyNorm_sq_eq_energyQuad`, `Matrix.energyNorm_le_iff_energyQuad_le`.
- `Matrix.ritzCoeff`, `Matrix.ritzProjection`, `Matrix.PosDef.ritzCoeff_normal_eq`, `Matrix.PosDef.ritzProjection_orthog`, `Matrix.PosDef.mulVec_eq_ritzProjection_of_normal_eq`, `Matrix.PosDef.energyQuad_sub_mulVec_eq_add`, `Matrix.PosDef.energyQuad_sub_ritzProjection_le`, `Matrix.PosDef.energyQuad_sub_ritzProjection_eq_iff`, `Matrix.PosDef.isLeast_energyQuad_sub_ritzProjection`, `Matrix.PosDef.energyNorm_sub_ritzProjection_le`, `Matrix.PosDef.isLeast_energyNorm_sub_ritzProjection`, `Matrix.PosDef.isLeast_energyNorm_sub_ritzProjection_range`, `Matrix.PosDef.ritzProjection_eq_of_range_eq`, `Matrix.PosDef.ritzCoeff_eq_inv_of_injective`, `Matrix.PosDef.ritzProjection_eq_inv_of_injective`, `Matrix.PosDef.energyQuad_sub_ritzProjection_eq_sub_of_injective`.
- `Matrix.PosDef.deflated_ritzProjection_energyNorm_chain`, `Matrix.PosDef.energyQuad_sub_eq_of_ridge_normal_eq`, `Matrix.PosDef.energyQuad_sub_le_of_ridge_normal_eq`, `Matrix.IsSymm.energyQuad_sub_le_iff_two_mul_dotProduct`, `Matrix.energyAcceptedStep`, `Matrix.PosDef.energyQuad_sub_energyAcceptedStep_le`, `Matrix.PosDef.energyQuad_sub_energyAcceptedStep_le_smul`, `Matrix.exists_ritzProjection_rankDeficient_fin_two`, `Matrix.exists_ridge_not_attaining_ritz_min_fin_two`, `Matrix.exists_energyAcceptedStep_witness_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Ritz-Galerkin subspace projection coefficients and operator together with energy-safeguarded step acceptance. (3 declarations; Saad 2003; Greenbaum 1997)
- *theorem, exact match* — Galerkin orthogonality, idempotence, A-energy-norm optimality of Ritz projection over possibly rank-deficient subspaces, and optimality of energy-accepted steps. (6 declarations; Saad 2003; Greenbaum 1997)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Parlett 1998](https://doi.org/10.1137/1.9781611971163), *The Symmetric Eigenvalue Problem*


### Robust Least Squares, Kronecker Vectorization, and Regularized Formulations

`PaperLib.NumericalAnalysis.LinearAlgebra.RobustLeastSquares` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RobustLeastSquares.lean) · 68 public theorems · 5 definitions · 1,429 lines

Flags: 2 formalization caveats

This module develops minimum-Frobenius-norm matrix least squares, column-major Kronecker vectorization, the exact El Ghaoui–Lebret vector robust least-squares theorem with its augmented-perturbation total-least-squares bridge, matrix robust Frobenius perturbation bounds, regularized matrix least-squares objectives with SOCP epigraph formulations, and concrete separation witnesses over `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`):

1. **Minimum-Frobenius-norm `A.pinv * B` solution**: columnwise Pythagorean Frobenius norm identity `‖K‖_F^2 = ‖A⁺ B‖_F^2 + ‖K - A⁺ B‖_F^2` for `A.IsMatrixLeastSquaresSol B K`, global Frobenius-norm minimality, and `∃!` uniqueness of `A⁺ B` among matrix least-squares minimizers.
2. **Column-major Kronecker vectorization**: `(1 ⊗ₖ A) *ᵥ K.vec = (A * K).vec`, Euclidean `ℓ₂` isometry `‖toLp 2 M.vec‖_2 = ‖M‖_F`, residual preservation `‖(1 ⊗ₖ A) *ᵥ K.vec - B.vec‖_2 = ‖A * K - B‖_F`, and equivalence of matrix least-squares solutions with vectorized Euclidean least-squares solutions.
3. **Exact El Ghaoui–Lebret vector robust least-squares theorem**: exact `IsGreatest` closed form `robustLsVectorWorstCase A b lam x = ‖A x - b‖_2 + lam * √(‖x‖_2^2 + 1)` via Cauchy–Schwarz and an explicit rank-one perturbation witness, continuity, convexity, coercivity (`0 < lam`), global minimizer existence, and the real `PaperLib.Matrix.tlsAugmentedPerturbation` / `PaperLib.Matrix.isLeast_tls_fixed` bridge.
4. **Matrix robust Frobenius perturbation bounds and regularized matrix least squares**: tight operator-norm and Frobenius worst-case upper bounds `‖(A + δA) K - (B + δB)‖_F ≤ ‖A K - B‖_F + lam * √(‖K‖_{2→2}^2 + 1) ≤ robustLsOffsetObjective`, convexity, coercivity, and global minimizer existence for `robustLsObjective` and `robustLsOffsetObjective`, the zero-threshold sparsity criterion `‖A‖_{2→2} ≤ lam` (with strict uniqueness of `0` under `< lam`), unconstrained-to-constrained Frobenius-ball equivalence, `lam`-antitonicity of optimal Frobenius norms, and exact min-`θ` SOCP epigraph equivalences.
5. **Nontrivial separation witnesses**: `Fin 2` Kronecker factor-order failure `(A ⊗ₖ 1) *ᵥ K.vec ≠ (A * K).vec`, `Fin 1 × Fin 1` unique-minimizer separation (`0 ≠ 1`) between `robustLsObjective` and `robustLsOffsetObjective`, and `Fin 2 × Fin 2` strict separation between the matrix Frobenius worst-case supremum and the operator-norm / vectorized bound.

**Main declarations**

- `Matrix.frobenius_norm_sq_eq_norm_pinv_mul_sq_add_norm_sub_sq`, `Matrix.frobenius_norm_pinv_mul_le`, `Matrix.existsUnique_isMatrixLeastSquaresSol_frobenius_norm_eq`.
- `Matrix.kronecker_one_mulVec_vec`, `Matrix.norm_toLp_vec`, `Matrix.frobenius_norm_vec_sub_eq`, `Matrix.kronecker_one_mulVec_vec_sub_norm`, `Matrix.kronecker_one_toEuclideanLin_vec_sub_norm`, `Matrix.isMatrixLeastSquaresSol_iff_kronecker_isLeastSquaresSol`.
- `Matrix.robustLsVectorWorstCase`, `Matrix.isGreatest_robustLsVectorWorstCase`, `Matrix.robustLsVectorWorstCase_eq`, `Matrix.continuous_robustLsVectorWorstCase`, `Matrix.convexOn_robustLsVectorWorstCase`, `Matrix.tendsto_robustLsVectorWorstCase_cocompact`, `Matrix.exists_isMinOn_robustLsVectorWorstCase`, `Matrix.toEuclideanLin_tlsAugmentedPerturbation`.
- `Matrix.robustLsMatrixWorstCase`, `Matrix.robustLsObjective`, `Matrix.robustLsOffsetObjective`, `Matrix.frobenius_norm_add_mul_sub_add_le_opNorm`, `Matrix.frobenius_norm_add_mul_sub_add_le_frobenius`, `Matrix.convexOn_robustLsObjective`, `Matrix.exists_isMinOn_robustLsObjective`, `Matrix.isMinOn_zero_robustLsObjective_of_opNorm_le`, `Matrix.eq_zero_of_isMinOn_robustLsObjective_of_opNorm_lt`, `Matrix.isMinOn_residual_closedBall_of_isMinOn_robustLsObjective`, `Matrix.frobenius_norm_isMinOn_robustLsObjective_anti`, `Matrix.robustLsOffsetObjective_le_iff_exists_socp`, `Matrix.isMinOn_robustLsOffsetObjective_iff_isLeast_socp`.
- `Matrix.exists_kronecker_mul_right_one_mulVec_ne_vec_mul_fin_two`, `Matrix.exists_unique_minimizer_separation_robustLsObjective_vs_offset_fin_one`, `Matrix.exists_robustLsMatrixWorstCase_strict_lt_opNorm_bound_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Worst-case vector and matrix robust least-squares residuals and their regularized SOCP-representable objectives. (4 declarations; El Ghaoui & Lebret 1997)
- *theorem, exact match* — Minimum-Frobenius-norm least-squares optimality, Kronecker vectorization equivalence, El Ghaoui-Lebret exact worst-case formula and convexity, and SOCP epigraph equivalence. (7 declarations; El Ghaoui & Lebret 1997)

**Sources**: [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [El Ghaoui & Lebret 1997](https://doi.org/10.1137/s0895479896298130), *Robust Solutions to Least-Squares Problems with Uncertain Data*


### Finite-Support Markov Contraction, Subset Row Submatrices, and Row-Block Gram Operators

`PaperLib.NumericalAnalysis.LinearAlgebra.RowSubmatrixGram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RowSubmatrixGram.lean) · 48 public theorems · 6 definitions · 583 lines

For real linear systems `A x ≈ b` (`A : Matrix m n ℝ`) over finite-dimensional Euclidean spaces, this module develops two foundational components under standard Lean axioms:

1. **Finite-support `PMF` Markov iteration and Lyapunov contraction** (`PMF.iterBind`, `PMF.integral_bind_of_support_finite`, `PMF.integral_iterBind_le_pow`, `PMF.integral_iterBind_le_pow_add_div`): `k`-step monadic Markov transition laws, support finiteness, Bochner expectation chain rules, geometric contraction `ρ ^ k * V x₀`, and affine contraction with asymptotic horizon `ρ ^ k * V x₀ + c / (1 - ρ)`.
2. **Row vectors, unit-norm rows, subset row submatrices, and row-block Gram operators** (`Matrix.rowLp`, `Matrix.frobLp`, `Matrix.HasUnitNormRows`, `Matrix.finsetRowSubmatrix`, `Matrix.rowBlockGramLin`): Euclidean action formulas, Courant–Fischer singular-value monotonicity, equivalence with `Matrix.rowSubmatrix` along `Finset.orderEmbOfFin`, row-coherence and dual row-combination bounds, and quadratic and spectral norm contractions of `I - γ G_τ`.

**Main declarations**

- `PMF.iterBind`, `PMF.support_finite_iterBind`, `PMF.integral_bind_of_support_finite`, `PMF.integral_map_of_support_finite`, `PMF.integral_iterBind_le_pow`, `PMF.integral_iterBind_le_pow_add_geom`, `PMF.integral_iterBind_le_pow_add_div`.
- `Matrix.rowLp`, `Matrix.frobLp`, `Matrix.toEuclideanLin_apply_eq_inner_rowLp`, `Matrix.toEuclideanLin_transpose_apply_eq_sum_smul_rowLp`, `Matrix.HasUnitNormRows`, `Matrix.finsetRowSubmatrix`, `Matrix.opNorm_finsetRowSubmatrix_mono`, `Matrix.opNorm_finsetRowSubmatrix_le`, `Matrix.minSingularValue_finsetRowSubmatrix_mono`, `Matrix.opNorm_rowSubmatrix_orderEmbOfFin_eq`, `Matrix.minSingularValue_rowSubmatrix_orderEmbOfFin_eq`, `Matrix.sum_abs_inner_rowLp_le`, `Matrix.sum_abs_inner_rowLp_le_opNorm`, `Matrix.norm_sum_smul_rowLp_sq_le`, `Matrix.norm_sum_smul_rowLp_sq_le_opNorm`, `Matrix.norm_sum_rowLp_sq_le`, `Matrix.rowBlockGramLin`, `Matrix.norm_sub_smul_rowBlockGramLin_sq_le`, `Matrix.norm_sub_smul_rowBlockGramLin_le`.

**Literature-linked results**

- *theorem, exact match* — Finite-support PMF Markov iteration, Euclidean row embeddings, unit-norm row predicate, subset row submatrices, and row-block Gram linear operators. (6 declarations; Necoara 2019; Gower & Richtárik 2015)
- *theorem, exact match* — Lyapunov geometric contraction for finite-support Markov chains (with additive noise ceiling), symmetry, quadratic identity, and contraction bounds for row-block Gram operators. (6 declarations; Necoara 2019; Gower & Richtárik 2015)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Necoara 2019](https://doi.org/10.1137/19m1251643), *Faster Randomized Block Kaczmarz Algorithms*; [Gower & Richtárik 2015](https://doi.org/10.1137/15m1025487), *Randomized Iterative Methods for Linear Systems*


### Ruge–Stüben Two-Grid Energy Norms, Convergence, Weighted Jacobi, and Perturbations

`PaperLib.NumericalAnalysis.LinearAlgebra.RugeStubenMultigrid.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RugeStubenMultigrid/Convergence.lean) · 60 public theorems · 10 definitions · 1,093 lines

Flags: 4 formalization caveats

Algebraic and spectral convergence theory for two-grid Algebraic Multigrid (AMG) in the Ruge–Stüben energy inner-product framework, weighted Jacobi smoothing bounds, and nonnegative diagonal perturbation stability:

1. **Ruge–Stüben energy inner products, norms, and energy operator norm**: `Matrix.energyInner0`, `Matrix.energyInner1`, `Matrix.energyInner2`, `Matrix.energyNorm0`, `Matrix.energyNorm1`, `Matrix.energyNorm2`, `Matrix.energyInner1_sq_le_energyInner2_mul_energyInner0`, `Matrix.energyOpNorm1`, `Matrix.energyOpNorm1_le_iff`, and `Matrix.spectralRadius_le_energyOpNorm1`.
2. **Ruge–Stüben two-grid convergence theorem**: `Matrix.rugeStubenTwoGridMatrix`, `Matrix.rugeStubenTwoGridMatrix_eq_twoGridErrorMatrix`, `Matrix.rugeStubenTwoGridMatrix_eq_mul_sub`, `Matrix.rugeStuben_alpha_le_beta`, and `Matrix.rugeStuben_twoGrid_convergence`.
3. **Weighted Jacobi smoothing property and symmetric congruence similarity**: `Matrix.weightedJacobiMatrix`, `Matrix.diagNormalizedMatrix`, `Matrix.spectralRadius_diagInv_mul_eq_maxEigenvalue`, `Matrix.weightedJacobi_smoothing_property`, and `Matrix.weightedJacobi_smoothing_property_of_spectralRadius_lt`.
4. **Nonnegative diagonal perturbation bounds**: `Matrix.diagInv_mul_spectralRadius_add_diagonal_le` and `Matrix.approximation_property_add_diagonal`.

**Public declarations** (extracted from source; the module docstring lists none)

`energyInner0`, `energyInner0_def`, `energyInner0_apply`, `energyInner0_comm`, `PosDef.energyInner0_nonneg`, `PosDef.energyInner0_pos`, `energyInner1`, `energyInner1_def`, `energyInner1_apply`, `energyInner1_self_eq_energyQuad`, `IsSymm.energyInner1_comm`, `PosDef.energyInner1_comm`, `energyInner1_zero_left`, `energyInner1_zero_right`, `energyInner1_add_left`, `energyInner1_add_right`, `energyInner1_sub_left`, `energyInner1_sub_right`, `energyInner1_smul_left`, `energyInner1_smul_right`, `PosDef.energyInner1_nonneg`, `PosDef.energyInner1_pos`, `energyInner2`, `energyInner2_def`, `PosDef.energyInner2_apply`, `energyInner2_comm`, `PosDef.energyInner2_nonneg`, `PosDef.energyInner2_pos`, `energyNorm0`, `energyNorm1`, `energyNorm2`, `energyNorm0_def`, `energyNorm1_def`, `energyNorm2_def`, `energyNorm0_zero`, `energyNorm1_zero`, `energyNorm2_zero`, `energyNorm0_nonneg`, `energyNorm1_nonneg`, `energyNorm2_nonneg` …

**Literature-linked results**

- *theorem, exact match* — Defines the Ruge–Stüben energy inner products and norms (0, 1, 2), energy operator norm, two-grid AMG iteration matrix, weighted Jacobi smoother, and diagonally normalized matrix. (10 declarations; Brandt 1986; Stüben 2001; Stüben 1983)
- *theorem, exact match* — Proves the Ruge–Stüben two-grid algebraic multigrid convergence theorem √(1 - α/β), weighted Jacobi smoothing bounds, and nonnegative diagonal perturbation stability. (9 declarations; Brandt 1986; Stüben 2001; Stüben 1983)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Varga 2000](https://doi.org/10.1007/978-3-642-05156-2), *Matrix Iterative Analysis*; [Brandt 1986](https://doi.org/10.1016/0096-3003(86)90095-0), *Algebraic multigrid theory: The symmetric case*; [Stüben 2001](https://doi.org/10.1016/s0377-0427(00)00516-1), *A review of algebraic multigrid*; [Stüben 1983](https://doi.org/10.1016/0096-3003(83)90023-1), *Algebraic multigrid (AMG): experiences and comparisons*


### Full-Weighting Prolongation and Kronecker Laplacian Two-Grid Approximation

`PaperLib.NumericalAnalysis.LinearAlgebra.RugeStubenMultigrid.FullWeighting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RugeStubenMultigrid/FullWeighting.lean) · 10 public theorems · 3 definitions · 771 lines

This module develops 1D and 2D full-weighting restriction and prolongation operators and their Ruge–Stüben approximation bounds against 1D and 2D discrete Dirichlet Laplacians under standard Lean axioms, building on `PaperLib.NumericalAnalysis.LinearAlgebra.RugeStubenMultigrid.Convergence` and `PaperLib.Analysis.Matrix.ToeplitzSymbol`.

**Main definitions**

- `PaperLib.Matrix.fullWeighting1D`: the `[1, 2, 1]` 1D full-weighting restriction matrix `Fin (N / 2) × Fin N → ℝ`.
- `PaperLib.Matrix.fullWeighting2D`: the 2D Kronecker-product full-weighting restriction matrix `fullWeighting1D N ⊗ₖ fullWeighting1D N`.

**Main results**

- `PaperLib.Matrix.injective_mulVec_transpose_fullWeighting1D`, `PaperLib.Matrix.injective_mulVec_transpose_fullWeighting2D`: full column rank (injectivity) of the 1D and 2D full-weighting prolongation operators.
- `PaperLib.Matrix.exists_dotProduct_sub_fullWeighting1D_le`, `PaperLib.Matrix.exists_dotProduct_sub_fullWeighting2D_le`: sharp quadratic-form approximation inequalities against the 1D and 2D discrete Dirichlet Laplacians.
- `PaperLib.Matrix.rugeStuben_twoGrid_approximation_kron_laplacian`: `A`-energy approximation property for matrices with constant positive diagonal dominating the 2D Kronecker Laplacian.
- `PaperLib.Matrix.exists_rugeStuben_twoGrid_witness_fin_three`: explicit quantitative two-grid contraction witness on a `3 × 3` grid coarsened to `1 × 1`.

**Literature-linked results**

- *theorem, exact match* — Defines the 1D full-weighting restriction/prolongation operator and its 2D Kronecker tensor product. (2 declarations; Stüben 2001; Saad 2003)
- *theorem, exact match* — Proves full-column-rank prolongation, 1D/2D full-weighting approximation inequalities, and the Ruge–Stüben two-grid approximation property for Kronecker discrete Laplacians. (6 declarations; Stüben 2001; Brandt 1986)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Stüben 2001](https://doi.org/10.1016/s0377-0427(00)00516-1), *A review of algebraic multigrid*; [Brandt 1986](https://doi.org/10.1016/0096-3003(86)90095-0), *Algebraic multigrid theory: The symmetric case*


### Symmetric Ruiz Equilibration, Diagonal Equilibration, and Van der Sluis Conditioning

`PaperLib.NumericalAnalysis.LinearAlgebra.RuizScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RuizScaling.lean) · 87 public theorems · 7 definitions · 1,448 lines

This module develops symmetric Ruiz equilibration in the $\ell_\infty$ row norm, symmetric diagonal equilibration, van der Sluis's optimal diagonal conditioning theorem, and diagonal / $2 \times 2$ Ruiz convergence:

1. **Symmetric Ruiz equilibration (`Matrix.rowInfNorm`, `Matrix.ruizScaleVec`, `Matrix.symmRuizStep`, `Matrix.symmRuizSeq`, `Matrix.symmRuizDiag`)**: accumulated diagonal congruence, symmetry / SPD / invertibility preservation, exact preconditioned system equivalence, fixed points, and one-step entrywise bound `|A.symmRuizStep i j| ≤ 1` (`maxEigenvalue ≤ card ι`).
2. **Diagonal equilibration & van der Sluis (`Matrix.diagEquilibrate`, `Matrix.PosDef.congruenceDiagonal`, `Matrix.PosDef.spectralCond_diagEquilibrate_le`)**: unit diagonal, Cauchy–Schwarz bound `≤ 1`, spectral/`l2CondNumber` identification, and `κ₂(A.diagEquilibrate) ≤ card ι * κ₂(D A D)`.
3. **Asymptotic & finite-step convergence**: one-step convergence on positive diagonal matrices, superlinear contraction and asymptotic limit `1` for $2 \times 2$ PSD matrices, and finite-step stabilization for $2 \times 2$ SPD matrices.
4. **Non-vacuity & sharpness witnesses**: `Fin 2` strict conditioning reduction and two-step vs one-step equilibration, non-identity fixed point, `Fin 1` equality, `Fin 3` suboptimality (`54` vs `45`), and `e i = 0` degeneracy.

**Main declarations**

- **Symmetric Ruiz scaling**: `Matrix.rowInfNorm`, `Matrix.ruizScaleVec`, `Matrix.symmRuizStep`, `Matrix.symmRuizSeq`, `Matrix.symmRuizDiag`, `Matrix.abs_symmRuizStep_le_one`, `Matrix.maxEigenvalue_symmRuizStep_le_card`, `Matrix.symmRuizSeq_mulVec_eq_iff`.
- **Diagonal equilibration & van der Sluis**: `Matrix.PosDef.congruenceDiagonal`, `Matrix.diagEquilibrate`, `Matrix.PosDef.spectralCond_eq_l2CondNumber`, `Matrix.PosDef.spectralCond_diagEquilibrate_le`, `Matrix.PosDef.l2CondNumber_diagEquilibrate_le`.
- **Convergence & witnesses**: `Matrix.symmRuizSeq_diagonal_of_pos`, `Matrix.rowInfNorm_symmRuizSeq_finTwo_contract`, `Matrix.tendsto_rowInfNorm_symmRuizSeq_finTwo`, `Matrix.PosDef.exists_rowInfNorm_symmRuizSeq_eq_one_finTwo`, `Matrix.exists_diagEquilibrate_suboptimal_fin_three`.

**Literature-linked results**

- *theorem, exact match* — Row ℓ∞ norms, symmetric Ruiz equilibration scaling step/sequence, and symmetric diagonal equilibration. (7 declarations; Ruiz 2001; van der Sluis 1969)
- *theorem, exact match* — Van der Sluis optimal diagonal conditioning inequality and explicit contraction/convergence of symmetric Ruiz equilibration on diagonal and 2×2 SPD matrices. (6 declarations; Ruiz 2001; van der Sluis 1969)

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Ruiz 2001](https://openalex.org/W2099438994), *A Scaling Algorithm to Equilibrate Both Rows and Columns Norms in Matrices*; [van der Sluis 1969](https://doi.org/10.1007/bf02165096), *Condition numbers and equilibration of matrices*


### Sampled and Limited-Memory Tikhonov Regularization

`PaperLib.NumericalAnalysis.LinearAlgebra.SampledTikhonov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SampledTikhonov.lean) · 105 public theorems · 24 definitions · 1,448 lines

Flags: 1 formalization caveat

Deterministic linear-algebraic and variational theory of sequential sampled Tikhonov (`sTik`), windowed limited-memory sampled Tikhonov (`slimTik`), and sampled generalized cross-validation (`sGCV`) methods for block-partitioned regularized Euclidean linear least-squares over `ℝ`:

1. **Memory-block sampled Tikhonov subproblems (`Matrix.sampledTikObj`, `Matrix.sampledTikNormal`, `Matrix.sampledTikInvCurvature`, `Matrix.sampledTikBatchGrad`, `Matrix.sampledTikStep`)**: positive definiteness, shifted normal equations, exact quadratic excess, unique global minimization, and memoryless (`M = 0`) Sherman–Morrison–Woodbury / block Kaczmarz duality.
2. **Sequential `sTik` and windowed `slimTik` over block streams (`NumericalAnalysis.sTikTrajectory`, `NumericalAnalysis.slimTikWindow`, `NumericalAnalysis.slimTikStepAt`, `NumericalAnalysis.slimTikObjAt`)**: prefix normal-equation telescoping, initial-iterate independence, one-epoch full-Tikhonov exactness, global optimality of `slimTikObjAt`, `slimTik = sTik` for `j.val ≤ r`, and `r = 0` dual reduction.
3. **Sampled generalized cross-validation and Kronecker block replication (`Matrix.sampledTikInfluence`, `Matrix.sGcvDenom`, `Matrix.sGcvObj`)**: Woodbury inverse identity and positivity of `1 - sampledTikInfluence`, strict bounds `0 ≤ trace < card q` (`0 < sGcvDenom`), and Kronecker factorization under `M₀ ⊗ₖ 1` and `A₀ ⊗ₖ 1` with vectorized multi-target update formulas.
4. **Concrete `Fin 2` witnesses**: `2 × 2` witnesses for initial-iterate independence, one-epoch exactness, `slimTik` (`r = 0`) vs `sTik` (`r = 1`) separation, `0 < trace < 2`, and sharpness.

**Main declarations**

- `Matrix.sampledTikObj`, `Matrix.sampledTikNormal`, `Matrix.sampledTikInvCurvature`, `Matrix.sampledTikBatchGrad`, `Matrix.sampledTikStep`, `Matrix.posDef_sampledTikNormal`, `Matrix.sampledTikNormal_mulVec_eq_iff`, `Matrix.sampledTikObj_eq_add_quad`, `Matrix.isLeast_sampledTikObj`, `Matrix.sampledTikObj_le_forall_iff`, `Matrix.sampledTikStep_zero_mem_eq_dual`.
- `NumericalAnalysis.sTikNormalAt`, `NumericalAnalysis.sTikInvCurvatureAt`, `NumericalAnalysis.sTikStepAt`, `NumericalAnalysis.sTikTrajectory`, `NumericalAnalysis.sTikTrajectory_prefix_normal_eq`, `NumericalAnalysis.sTikTrajectory_succ_indep_init`, `NumericalAnalysis.sTikTrajectory_last_eq_full_tikhonov`, `NumericalAnalysis.slimTikWindow`, `NumericalAnalysis.slimTikNormalAt`, `NumericalAnalysis.slimTikInvCurvatureAt`, `NumericalAnalysis.slimTikStepAt`, `NumericalAnalysis.slimTikObjAt`, `NumericalAnalysis.slimTikTrajectory`, `NumericalAnalysis.slimTikObjAt_le_forall_iff`, `NumericalAnalysis.slimTikStepAt_eq_sTikStepAt_of_le`, `NumericalAnalysis.slimTikStepAt_zero_eq_dual`.
- `Matrix.sampledTikInfluence`, `Matrix.inv_one_sub_sampledTikInfluence`, `Matrix.posDef_one_sub_sampledTikInfluence`, `Matrix.trace_sampledTikInfluence_lt_card`, `Matrix.sGcvDenom`, `Matrix.sGcvDenom_pos`, `Matrix.sGcvObj`, `Matrix.sampledTikNormal_kronecker_one`, `Matrix.sampledTikInvCurvature_kronecker_one`, `Matrix.trace_sampledTikInfluence_kronecker_one`.

**Literature-linked results**

- *theorem, exact match* — Memory-block sampled Tikhonov (sTik) and windowed limited-memory sampled Tikhonov (slimTik) subproblems, trajectories, influence matrices, and sampled GCV objective. (10 declarations; Golub, Heath & Wahba 1979; Hansen 1998)
- *theorem, exact match* — Invertibility and global optimality of sampled Tikhonov normal equations, equivalence of full-memory sTik with batch Tikhonov, window coincidence, and PSD property of the influence matrix. (6 declarations; Golub, Heath & Wahba 1979; Hansen 1998)

**Sources**: [Hansen 1998](https://doi.org/10.1137/1.9780898719697), *Rank-Deficient and Discrete Ill-Posed Problems*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Golub, Heath & Wahba 1979](https://doi.org/10.1080/00401706.1979.10489751), *Generalized Cross-Validation as a Method for Choosing a Good Ridge Parameter*


### Scheduled Relaxation Jacobi Cycles and Amplification Polynomials

`PaperLib.NumericalAnalysis.LinearAlgebra.ScheduledJacobi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ScheduledJacobi.lean) · 38 public theorems · 5 definitions · 599 lines

General algebraic and spectral theory of Scheduled Relaxation Jacobi (SRJ) cycles for linear systems `A *ᵥ x = b`, valid under standard Lean axioms:

1. **SRJ steps, cycles, and amplification polynomials**: `Matrix.srjFactorMatrix`, `Matrix.srjStep`, `Matrix.srjCycle`, `Matrix.srjIterMatrix`, and `Polynomial.srjAmplificationPoly`, together with commutativity of SRJ factors, consistency `G_ω(1) = 1`, stiffness slope `G_ω'(1) = ∑ ω_i`, and unrelaxed power reduction `G_{(1,…,1)} = X^M`.
2. **Error recurrences and smoother equivalence**: residual update form `A.srjStep ω b x = x + ω • (A.diagPart⁻¹ *ᵥ (b - A *ᵥ x))`, exact fixed-point preservation of `A⁻¹ *ᵥ b`, multi-cycle error propagation `(A.srjCycle ω b)^[k] x₀ - A⁻¹ *ᵥ b = (srjIterMatrix A.jacobiMatrix ω)^k *ᵥ (x₀ - A⁻¹ *ᵥ b)`, and equivalence from `x₀ = 0` with non-stationary diagonal-preconditioned Richardson smoothing.
3. **Spectral mapping and global convergence**: exact complex spectral mapping `spectrum ℂ (srjIterMatrix B ω) = eval · '' spectrum ℂ B`, necessary and sufficient complex SRJ convergence via `spectralRadius ℂ (srjIterMatrix A.jacobiMatrix ω) < 1`, and real SRJ global convergence whenever `‖G_ω(z)‖ < 1` on a complex superset of `spectrum ℂ A.jacobiMatrix`.

**Main declarations**

- `Matrix.srjFactorMatrix`, `Matrix.srjStep`, `Matrix.srjCycle`, `Matrix.srjIterMatrix`, `Matrix.commute_srjFactorMatrix`, `Matrix.aeval_srjAmplificationPoly`.
- `Polynomial.srjAmplificationPoly`, `Polynomial.srjAmplificationPoly_eval_one`, `Polynomial.derivative_srjAmplificationPoly_eval_one`, `Polynomial.srjAmplificationPoly_replicate_one`.
- `Matrix.srjStep_eq_add_diagPart_inv_mulVec`, `Matrix.srjCycle_iterate_sub_inv_mulVec`, `Matrix.srjCycle_ofFn_zero_eq_richardsonSmootherIter`.
- `Matrix.spectrum_srjIterMatrix`, `Matrix.spectralRadius_srjIterMatrix_lt_one_of_forall`, `Matrix.forall_tendsto_srjCycle_iterate_iff_spectralRadius_lt_one`, `Matrix.forall_tendsto_srjCycle_iterate_of_real_spectrum_subset`.
- `Matrix.srj_fin_two_convergence_witness`, `Polynomial.srj_slope_two_witness`.

**Literature-linked results**

- *theorem, exact match* — Scheduled Relaxation Jacobi (SRJ) step/cycle operators, cycle iteration matrix, and univariate amplification polynomial. (5 declarations; Yang & Mittal 2014)
- *theorem, exact match* — Factor commutativity, polynomial spectral mapping for SRJ cycle matrices, and necessary/sufficient spectral-radius convergence criterion. (6 declarations; Yang & Mittal 2014; Varga 2000)

**Sources**: [Varga 2000](https://doi.org/10.1007/978-3-642-05156-2), *Matrix Iterative Analysis*; [Young 1971](https://doi.org/10.1016/c2013-0-11733-3), *Iterative Solution of Large Linear Systems*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Yang & Mittal 2014](https://doi.org/10.1016/j.jcp.2014.06.010), *Acceleration of the Jacobi iterative method by factors exceeding 100 using scheduled relaxation*


### Two-Level Schur-Complement Multigrid, Prolongator Smoothing, and Local Kernel Reproduction

`PaperLib.NumericalAnalysis.LinearAlgebra.SchurMultigrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SchurMultigrid.lean) · 55 public theorems · 7 definitions · 776 lines

Algebraic, block-diagonalization, positive-definiteness, and graph-locality foundations for two-level Schur-complement algebraic multigrid (ideal AMG / operator-adapted wavelets) and weighted-Jacobi prolongator smoothing on partitioned index spaces `C ⊕ F`.

**Main declarations**

- Ideal prolongation and Schur transfer: `Matrix.fineInjection`, `Matrix.fineInjection_def`, `Matrix.fineInjection_apply_inl`, `Matrix.fineInjection_apply_inr`, `Matrix.fineInjection_mulVec`, `Matrix.idealProlongation`, `Matrix.idealProlongation_def`, `Matrix.transpose_fineInjection_mulVec`, `Matrix.idealProlongation_apply_inl`, `Matrix.idealProlongation_apply_inr`, `Matrix.idealProlongation_zero_left`, `Matrix.idealProlongation_mulVec`, `Matrix.schurTransferMatrix`, `Matrix.schurTransferMatrix_def`, `Matrix.schurTransferMatrix_eq_blockLowerShear`, `Matrix.toBlocks₁₁_schurTransferMatrix`, `Matrix.toBlocks₁₂_schurTransferMatrix`, `Matrix.toBlocks₂₁_schurTransferMatrix`, `Matrix.toBlocks₂₂_schurTransferMatrix`, `Matrix.schurTransferMatrix_zero_left`, `Matrix.schurTransferMatrix_eq_fromCols`, `Matrix.isUnit_schurTransferMatrix`, `Matrix.inv_schurTransferMatrix`, `Matrix.det_schurTransferMatrix`, `Matrix.fromBlocks_mul_idealProlongation`, `Matrix.fineInjection_transpose_mul_idealProlongation`, `Matrix.idealProlongation_transpose_mul_idealProlongation`, `Matrix.schurTransferMatrix_transpose_mul_schurTransferMatrix`, `Matrix.inv_fromBlocks_eq_schurTransferMatrix_mul`, `Matrix.inv_fromBlocks_eq_idealProlongation_add_fineInjection`, `Matrix.inv_schurTransferMatrix_mul_inv_mul_schurTransferMatrix`, `Matrix.isBlockDiag_inv_schurTransferMatrix_mul_inv_iff`, `Matrix.isBlockDiag_inv_schurTransferMatrix_mul_inv_tfae`, `Matrix.isBlockDiag_inv_schurTransferMatrix_mul_inv_iff_eq_zero`, `Matrix.fromRows_one_mulVec_injective`, `Matrix.idealProlongation_mulVec_injective`.
- SPD specialization, Jacobi smoothing, locality, and witnesses: `Matrix.PosDef.toBlocks₁₁`, `Matrix.PosDef.toBlocks₂₂`, `Matrix.PosDef.galerkinCoarse_fromRows_one`, `Matrix.PosDef.schurComplement₂₂_posDef`, `Matrix.jacobiProlongationStep`, `Matrix.PosDef.inv_fromBlocks_eq_idealProlongation_add_fineInjection`, `Matrix.jacobiProlongationStep_def`, `Matrix.jacobiProlongationStep_zero_omega`, `Matrix.jacobiProlongationBlock`, `Matrix.jacobiProlongationBlock_zero`, `Matrix.jacobiProlongationBlock_succ`, `Matrix.jacobiProlongation`, `Matrix.jacobiProlongation_def`, `Matrix.jacobiProlongation_zero`, `Matrix.jacobiProlongation_apply_inl`, `Matrix.jacobiProlongation_apply_inr`, `Matrix.jacobiProlongation_mulVec_inl`, `Matrix.jacobiProlongation_mulVec_inr`, `Matrix.jacobiProlongation_succ_mulVec_inr`, `Matrix.symmSupportGraph`, `Matrix.jacobiProlongation_succ_mulVec_inr_of_diag_ne_zero`, `Matrix.symmSupportGraph_adj`, `Matrix.jacobiProlongation_local_kernel_reproduction`, `Matrix.jacobiProlongation_local_kernel_reproduction_symmSupportGraph`, `Matrix.exists_schurMultigrid_posDef_witness`, `Matrix.exists_jacobiProlongation_local_kernel_witness`.

**Literature-linked results**

- *theorem, exact match* — C/F fine injection, ideal Schur-complement prolongation and transfer matrix, weighted-Jacobi prolongator smoothing, and symmetric support graph. (7 declarations; Vassilevski 2008; Falgout & Vassilevski 2004)
- *theorem, exact match* — Unimodular invertibility and block diagonalization of the Schur transfer matrix and local kernel reproduction of weighted-Jacobi smoothed prolongators. (6 declarations; Vassilevski 2008; Falgout & Vassilevski 2004)

**Sources**: [Vassilevski 2008](https://doi.org/10.1007/978-0-387-71564-3), *Multilevel Block Factorization Preconditioners*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Falgout & Vassilevski 2004](https://doi.org/10.1137/s0036142903429742), *On Generalizing the Algebraic Multigrid Framework*


### Schur-Reduced Semi-Generalized Sylvester Equations and Saddle-Point Lifting

`PaperLib.NumericalAnalysis.LinearAlgebra.SemiGeneralizedSylvester` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SemiGeneralizedSylvester.lean) · 31 public theorems · 5 definitions · 735 lines

This module develops the direct column-by-column Schur solver for semi-generalized Sylvester equations $A X + E X M + F = 0$ over commutative rings with involution, $\mathbb{C}$, and $\mathbb{R}$, together with the index-1 saddle-point block linear-system lifting for Schur-complement state matrices $A = J_1 - J_2 J_4^{-1} J_3$. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Matrix.semiGenSylvesterMap`: the $R$-linear semi-generalized Sylvester operator $X \mapsto A X + E X M$ on `Matrix n r R`.
- `Matrix.semiGenSylvesterTriCol`, `Matrix.semiGenSylvesterTriSolve`: recursive column-by-column forward-substitution solver for upper-triangular $S$.
- `Matrix.semiGenSylvesterSchurSolve`: Schur-reduced solver recovering $X = \widetilde{X} Q^{\mathrm{H}}$ from a unitary Schur factorization $M = Q S Q^{\mathrm{H}}$.
- `Matrix.index1SaddleMatrix`: the shifted $2 \times 2$ block saddle-point matrix `fromBlocks (J₁ + s • E₁) J₂ J₃ J₄` associated with an index-1 descriptor pencil.

**Main results**

- **Unitary covariance & column decoupling**: `Matrix.semiGenSylvesterMap_mul_right`, `Matrix.semiGenSylvester_eq_zero_iff_mul_unitary`, `Matrix.semiGenSylvester_eq_zero_iff_cols`.
- **Triangular & Schur solver correctness and uniqueness**: `Matrix.semiGenSylvesterTriSolve_spec`, `Matrix.eq_semiGenSylvesterTriSolve_of_eq_zero`, `Matrix.existsUnique_semiGenSylvester_tri`, `Matrix.semiGenSylvesterSchurSolve_spec`, `Matrix.eq_semiGenSylvesterSchurSolve_of_eq_zero`, `Matrix.existsUnique_semiGenSylvester_of_schur`.
- **Complex & real spectral unique solvability**: `Matrix.existsUnique_semiGenSylvester_complex`, `Matrix.existsUnique_semiGenSylvester_real`.
- **Index-1 saddle-point lifting**: `Matrix.index1SaddleMatrix_mulVec_iff`, `Matrix.index1SaddleMatrix_mulVec_zero_iff`, `Matrix.det_index1SaddleMatrix`, `Matrix.isUnit_index1SaddleMatrix_iff`, `Matrix.inv_index1SaddleMatrix_mulVec_inl`.
- **Concrete `Fin 2` witnesses**: `Matrix.semiGenSylvester_fin2_witness`, `Matrix.index1Saddle_fin2_witness`, `Matrix.semiGenSylvester_singular_shift_witness`.

**Literature-linked results**

- *theorem, exact match* — Semi-generalized Sylvester operator A X + E X M, triangular column-by-column Bartels-Stewart-type solver, Schur-reduced solver, and index-1 saddle-point block matrix. (5 declarations; Bartels & Stewart 1972; Simoncini 2016)
- *theorem, exact match* — Exactness of the triangular back-substitution solver, unique complex/real solvability of semi-generalized Sylvester equations, and Schur-complement saddle-point lifting identities. (7 declarations; Bartels & Stewart 1972; Simoncini 2016)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Bartels & Stewart 1972](https://doi.org/10.1145/361573.361582), *Algorithm 432 [C2]: Solution of the matrix equation AX + XB = C*; [Simoncini 2016](https://doi.org/10.1137/130912839), *Computational Methods for Linear Matrix Equations*


### Semiseparable and Diagonal-Plus-Semiseparable Matrices

`PaperLib.NumericalAnalysis.LinearAlgebra.Semiseparable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Semiseparable.lean) · 41 public theorems · 6 definitions · 509 lines

This module develops the algebraic and low-rank block structure of triangular diagonal-offset truncations, `(p, q)`-semiseparable matrices, and diagonal-plus-`(p, q)`-semiseparable matrices over commutative semirings and rings satisfying the strong rank condition, following Bebendorf (*Hierarchical Matrices*, Definition 1.10) and Vandebril, Van Barel, and Mastronardi (*Matrix Computations and Semiseparable Matrices*, Vol. 1).

**Main declarations**

- `Matrix.upperTriPart`: upper triangular truncation keeping entries on and above the `k`-th superdiagonal (`k ≤ j - i`).
- `Matrix.lowerTriPart`: lower triangular truncation keeping entries on and below the `k`-th subdiagonal (`k ≤ i - j`).
- `Matrix.IsSemiseparable`: predicate that `A = (U * Vᵀ).upperTriPart 0 + (W * Zᵀ).lowerTriPart 1` for generators `U, V` of width `p` and `W, Z` of width `q`.
- `Matrix.IsDiagPlusSemiseparable`: predicate that `A = Matrix.diagonal d + (U * Vᵀ).upperTriPart 1 + (W * Zᵀ).lowerTriPart 1` for a diagonal `d` and generators `U, V` of width `p` and `W, Z` of width `q`.
- `Matrix.IsSemiseparable.isDiagPlusSemiseparable`, `Matrix.IsDiagPlusSemiseparable.transpose`, `Matrix.IsSemiseparable.add`, `Matrix.IsDiagPlusSemiseparable.add`: structural inclusions, transpose duality, monotonicity, and additive rank subadditivity.
- `Matrix.IsSemiseparable.rank_submatrix_upper_le`, `Matrix.IsDiagPlusSemiseparable.rank_submatrix_strictUpper_le`, `Matrix.IsDiagPlusSemiseparable.rank_submatrix_strictLower_le`: off-diagonal rectangular block rank bounds.

**Literature-linked results**

- *theorem, exact match* — Triangular diagonal-offset truncations and predicates for (p, q)-semiseparable and diagonal-plus-(p, q)-semiseparable matrices. (4 declarations; Vandebril, Van Barel & Mastronardi 2008; Bebendorf 2008)
- *theorem, exact match* — Algebraic closure properties (addition, scaling, transpose) and off-diagonal submatrix rank bounds for semiseparable and diagonal-plus-semiseparable matrices. (7 declarations; Vandebril, Van Barel & Mastronardi 2008; Bebendorf 2008)

**Sources**: [Vandebril, Van Barel & Mastronardi 2008](https://doi.org/10.1353/book.3417), *Matrix Computations and Semiseparable Matrices: Linear Systems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Bebendorf 2008](https://doi.org/10.1007/978-3-540-77147-0_3), *Hierarchical Matrices*


### Off-Diagonal Semiseparable Matrices, Block Low-Rank Obstructions, and $\mathcal{O}(N)$ Recurrences

`PaperLib.NumericalAnalysis.LinearAlgebra.SemiseparableExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SemiseparableExt.lean) · 109 public theorems · 11 definitions · 1,235 lines

Algebraic, block-rank, parity-alternating skew-symmetric, and linear-time matrix-vector infrastructure for off-diagonal semiseparable matrices in `namespace Matrix`:

1. **Strict upper, strict lower, and two-sided off-diagonal rank-`s` semiseparability**:
- `Matrix.IsStrictlyUpperSemiseparable`, `Matrix.IsStrictlyLowerSemiseparable`, and `Matrix.IsOffDiagSemiseparable` with `_def`/`_iff` API, rank-`0` characterizations, rank monotonicity (`.mono`), `0` and `Matrix.diagonal` membership, and closure under `.smul`, `.neg`, `.add_diagonal`, `.add`, `.sub`, `transpose`, and `conjTranspose`.
- Rank-1 generator matrices `Matrix.symmSemiseparableMatrix` (symmetric and `IsOffDiagSemiseparable 1`) and `Matrix.skewSemiseparableMatrix` (skew-symmetric `Aᵀ = -A` and `IsOffDiagSemiseparable 1`).
2. **Hackbusch off-diagonal block low-rank characterization**:
- Explicit rank-`s` factorization `A.submatrix r c = U * V` and strong-rank-condition bound `(A.submatrix r c).rank ≤ s` for strictly upper (`r i < c j`) and strictly lower (`c j < r i`) submatrices, plus contrapositive determinant obstructions.
3. **Parity-alternating skew-symmetric generator matrices**:
- `Matrix.paritySkewSemiseparable a b N` with skew-symmetry (`transpose_paritySkewSemiseparable`, `conjTranspose_paritySkewSemiseparable_complex`), exact rank-`2` off-diagonal semiseparability (`isOffDiagSemiseparable_two_paritySkewSemiseparable`) via mutually exclusive parity masks `Matrix.parityEvenFactor` and `Matrix.parityOddFactor`, and exact rank-`2` sharpness over integral domains (`4 ≤ N`, `a 2, a 3, b 0, b 1 ≠ 0` refuting rank `s < 2`).
4. **Linear-time $\mathcal{O}(N)$ prefix/suffix recurrences for `mulVec`**:
- Forward accumulator `Matrix.lowerSemiseparablePrefix` and backward accumulator `Matrix.upperSemiseparableSuffix` with single-step recurrences and partial-sum identities, combined into `Matrix.semiseparableFastMulVec` with `Matrix.semiseparableFastMulVec_eq_mulVec` and specialization to `Matrix.paritySkewSemiseparable a b N *ᵥ x`.
5. **Non-vacuity and sharpness witnesses over `ℝ`**:
- Concrete `Fin 4` parity-skew rank-2 witness (`IsOffDiagSemiseparable 2 ∧ ¬ IsOffDiagSemiseparable 1`), symmetric rank-1 separation from rank 0 on `Fin 3`, upper/lower asymmetry separation, and fast-sweep witness.

**Main declarations**

- `Matrix.IsStrictlyUpperSemiseparable`, `Matrix.isStrictlyUpperSemiseparable_def`, `Matrix.isStrictlyUpperSemiseparable_iff`, `Matrix.IsStrictlyLowerSemiseparable`, `Matrix.isStrictlyLowerSemiseparable_def`, `Matrix.isStrictlyLowerSemiseparable_iff`, `Matrix.IsOffDiagSemiseparable`, `Matrix.isOffDiagSemiseparable_def`, `Matrix.isOffDiagSemiseparable_iff`, `Matrix.isStrictlyUpperSemiseparable_zero_iff`, `Matrix.isStrictlyLowerSemiseparable_zero_iff`, `Matrix.isOffDiagSemiseparable_zero_iff`, `Matrix.isOffDiagSemiseparable_zero_iff_ne`, `Matrix.IsStrictlyUpperSemiseparable.mono`, `Matrix.IsStrictlyLowerSemiseparable.mono`, `Matrix.IsOffDiagSemiseparable.mono`, `Matrix.isOffDiagSemiseparable_zero`, `Matrix.isOffDiagSemiseparable_diagonal`, `Matrix.IsOffDiagSemiseparable.smul`, `Matrix.IsOffDiagSemiseparable.neg`, `Matrix.IsOffDiagSemiseparable.add_diagonal`, `Matrix.IsOffDiagSemiseparable.add`, `Matrix.IsOffDiagSemiseparable.sub`, `Matrix.isStrictlyUpperSemiseparable_transpose_iff`, `Matrix.isStrictlyLowerSemiseparable_transpose_iff`, `Matrix.isOffDiagSemiseparable_transpose_iff`, `Matrix.isStrictlyUpperSemiseparable_conjTranspose_iff`, `Matrix.isStrictlyLowerSemiseparable_conjTranspose_iff`, `Matrix.isOffDiagSemiseparable_conjTranspose_iff`.
- `Matrix.symmSemiseparableMatrix`, `Matrix.isSymm_symmSemiseparableMatrix`, `Matrix.isOffDiagSemiseparable_one_symmSemiseparableMatrix`, `Matrix.isOffDiagSemiseparable_two_symmSemiseparableMatrix`, `Matrix.skewSemiseparableMatrix`, `Matrix.transpose_skewSemiseparableMatrix`, `Matrix.isOffDiagSemiseparable_one_skewSemiseparableMatrix`.
- `Matrix.IsStrictlyUpperSemiseparable.exists_submatrix_eq_mul`, `Matrix.IsStrictlyLowerSemiseparable.exists_submatrix_eq_mul`, `Matrix.IsStrictlyUpperSemiseparable.rank_submatrix_le`, `Matrix.IsStrictlyLowerSemiseparable.rank_submatrix_le`, `Matrix.not_isStrictlyLowerSemiseparable_of_det_submatrix_ne_zero`, `Matrix.not_isStrictlyUpperSemiseparable_of_det_submatrix_ne_zero`.
- `Matrix.paritySkewSemiseparable`, `Matrix.paritySkewSemiseparable_def`, `Matrix.paritySkewSemiseparable_apply`, `Matrix.transpose_paritySkewSemiseparable`, `Matrix.conjTranspose_paritySkewSemiseparable`, `Matrix.conjTranspose_paritySkewSemiseparable_complex`, `Matrix.parityEvenFactor`, `Matrix.parityOddFactor`, `Matrix.isOffDiagSemiseparable_two_paritySkewSemiseparable`, `Matrix.not_isStrictlyLowerSemiseparable_paritySkewSemiseparable`, `Matrix.not_isStrictlyUpperSemiseparable_paritySkewSemiseparable`, `Matrix.not_isOffDiagSemiseparable_one_paritySkewSemiseparable`.
- `Matrix.lowerSemiseparablePrefix`, `Matrix.lowerSemiseparablePrefix_zero`, `Matrix.lowerSemiseparablePrefix_apply_zero`, `Matrix.lowerSemiseparablePrefix_succ`, `Matrix.lowerSemiseparablePrefix_eq_sum`, `Matrix.upperSemiseparableSuffix`, `Matrix.upperSemiseparableSuffix_last`, `Matrix.upperSemiseparableSuffix_fin_last`, `Matrix.upperSemiseparableSuffix_step`, `Matrix.upperSemiseparableSuffix_eq_sum`, `Matrix.semiseparableFastMulVec`, `Matrix.semiseparableFastMulVec_eq_mulVec`, `Matrix.paritySkewSemiseparable_mulVec_eq_semiseparableFastMulVec`.
- `Matrix.paritySkewSemiseparable_ones_fin_four`, `Matrix.exists_isOffDiagSemiseparable_two_and_not_one_fin_four`, `Matrix.exists_symm_isOffDiagSemiseparable_one_and_not_zero_fin_three`, `Matrix.exists_strictlyLower_not_strictlyUpper_zero_fin_three`, `Matrix.exists_paritySkewSemiseparable_fastMulVec_witness`.

**Literature-linked results**

- *theorem, exact match* — Strict upper/lower and off-diagonal semiseparability predicates, symmetric/skew/parity-alternating semiseparable constructions, and O(N) prefix-suffix fast matrix-vector multiplication. (9 declarations; Vandebril, Van Barel & Mastronardi 2008; Bebendorf 2008)
- *theorem, exact match* — Low-rank submatrix factorization, sharp rank-2 vs. rank-1 separation for parity skew-semiseparable matrices, and exactness of the O(N) prefix-suffix matrix-vector product. (6 declarations; Vandebril, Van Barel & Mastronardi 2008; Bebendorf 2008)

**Sources**: [Vandebril, Van Barel & Mastronardi 2008](https://doi.org/10.1353/book.3417), *Matrix Computations and Semiseparable Matrices: Linear Systems*; [Bebendorf 2008](https://doi.org/10.1007/978-3-540-77147-0_3), *Hierarchical Matrices*


### Shifted Cayley Transforms, Spectral Contraction, and Thin QR Congruence Norms

`PaperLib.NumericalAnalysis.LinearAlgebra.ShiftedCayley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ShiftedCayley.lean) · 43 public theorems · 1 definitions · 1,254 lines

This module develops the algebraic, spectral, contraction, annihilation, and thin-QR Frobenius congruence norm theory for shifted complex Cayley transforms arising in ADI and low-rank Cholesky ADI (LR-ADI) methods for continuous-time Lyapunov and Sylvester equations:

1. **Shifted Cayley transform & commutativity algebra**: `Matrix.shiftedCayley A α = (A + α • 1)⁻¹ * (A - star α • 1)` with definitional expansion, zero-shift identity, factor commutation `(A - star α • 1) * (A + α • 1)⁻¹`, shifted-resolvent form `1 - (2 * α.re : ℂ) • (A + α • 1)⁻¹`, unconditional pairwise commutativity `Matrix.commute_shiftedCayley_self`, unitary conjugation covariance, diagonal formula, and spectral invertibility bridge `IsUnit (A + α • 1) ↔ -α ∉ spectrum ℂ A`.
2. **Exact spectral mapping, spectral radius formula & left half-plane contraction**: unitary Schur triangularization proof of `Matrix.spectrum_shiftedCayley` and `Matrix.spectralRadius_shiftedCayley` (including `[Nonempty n]` real `sSup`/`Finset.sup'` forms and maximizing eigenvalue attainment), the scalar Möbius identity `‖μ + α‖ ^ 2 - ‖μ - star α‖ ^ 2 = 4 * μ.re * α.re`, closed left half-plane nonexpansiveness, and open left half-plane (Hurwitz) strict contraction `spectralRadius ℂ (A.shiftedCayley α) < 1`.
3. **Commuting Cayley product bounds, eigenvector action & complete-spectrum annihilation**: Gelfand submultiplicativity of `spectralRadius ℂ` for commuting `List.prod` and `Finset.noncommProd` Cayley products, eigenvector action and zeroing at conjugate shifts, complete-spectrum product nilpotency and vanishing spectral radius (with real-matrix complexification specialization), Frobenius and `ℓ₂`-operator congruence norm bounds on `C * U * Cᴴ`, and convergence of `C_k * U * C_kᴴ → 0` (including constant-shift Hurwitz and uniform-contraction corollaries).
4. **Thin QR Frobenius congruence norm reduction**: left and right Frobenius norm invariance under `Matrix.IsUnitaryCols`, QR congruence invariance `‖Z * Y * Zᴴ‖ = ‖R * Y * Rᴴ‖`, and existence via `Matrix.exists_thin_qr_factorization` for `z ≤ n`.
5. **Concrete `Fin 2` benchmarks & sharpness witnesses**: non-normal Hurwitz contraction and congruence convergence witness, complete-spectrum annihilation witness, and imaginary-axis / pole sharpness witnesses.

**Main declarations**

- `Matrix.shiftedCayley`, `Matrix.shiftedCayley_def`, `Matrix.shiftedCayley_zero_of_isUnit`, `Matrix.shiftedCayley_eq_mul_inv`, `Matrix.shiftedCayley_eq_one_sub`, `Matrix.add_smul_one_mul_shiftedCayley`, `Matrix.commute_shiftedCayley_self`, `Matrix.shiftedCayley_conj_unitary`, `Matrix.shiftedCayley_diagonal`, `Matrix.isUnit_add_smul_one_iff`.
- `Matrix.spectrum_shiftedCayley`, `Matrix.spectralRadius_shiftedCayley`, `Matrix.exists_mem_spectrum_eq_spectralRadius_shiftedCayley`, `Matrix.toReal_spectralRadius_shiftedCayley`, `Matrix.toReal_spectralRadius_shiftedCayley_eq_sup'`, `Matrix.norm_add_sq_sub_norm_sub_star_sq`, `Matrix.spectralRadius_shiftedCayley_le_one`, `Matrix.notMem_spectrum_neg_of_re_lt_zero`, `Matrix.spectralRadius_shiftedCayley_lt_one`.
- `Matrix.spectralRadius_mul_le_of_commute`, `Matrix.spectralRadius_listProd_shiftedCayley_le`, `Matrix.spectralRadius_noncommProd_shiftedCayley_le`, `Matrix.spectralRadius_range_noncommProd_shiftedCayley_le`, `Matrix.shiftedCayley_mulVec_of_mulVec_eq_smul`, `Matrix.shiftedCayley_star_mulVec_eq_zero`, `Matrix.shiftedCayley_self_mulVec_eq_zero`, `Matrix.pow_card_noncommProd_shiftedCayley_eq_zero`, `Matrix.spectralRadius_noncommProd_shiftedCayley_eq_zero`, `Matrix.star_mem_spectrum_map_ofReal`, `Matrix.spectralRadius_noncommProd_shiftedCayley_map_ofReal_eq_zero`, `Matrix.frobenius_norm_conj_le_opNorm_sq_mul`, `Matrix.frobenius_norm_conj_le_sq_mul`, `Matrix.tendsto_mul_conjTranspose_atTop_nhds_zero_of_tendsto`, `Matrix.tendsto_noncommProd_shiftedCayley_mul_conjTranspose_atTop_nhds_zero`, `Matrix.tendsto_pow_shiftedCayley_mul_conjTranspose_atTop_nhds_zero`, `Matrix.tendsto_noncommProd_shiftedCayley_mul_conjTranspose_of_opNorm_le`.
- `Matrix.IsUnitaryCols.frobenius_norm_mul`, `Matrix.IsUnitaryCols.frobenius_norm_mul_conjTranspose`, `Matrix.frobenius_norm_conj_of_qr`, `Matrix.exists_thin_qr_frobenius_norm_eq`.
- `Matrix.shiftedCayley_hurwitz_contraction_fin_two`, `Matrix.shiftedCayley_complete_annihilation_fin_two`, `Matrix.shiftedCayley_sharpness_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Shifted complex Cayley transform (A + αI)⁻¹ (A - ᾱI) arising in ADI and low-rank Cholesky ADI iterations. (1 declaration; Benner, Li & Penzl 2008; Simoncini 2016)
- *theorem, exact match* — Commutativity, unitary equivariance, spectral mapping and spectral radius formulas, asymptotic contraction of ADI Cayley products, and thin-QR Frobenius congruence norm invariance. (6 declarations; Benner, Li & Penzl 2008; Simoncini 2016)

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices*; [Benner, Li & Penzl 2008](https://doi.org/10.1002/nla.622), *Numerical solution of large-scale Lyapunov equations, Riccati equations, and linear-quadratic optimal control problems*; [Simoncini 2016](https://doi.org/10.1137/130912839), *Computational Methods for Linear Matrix Equations*


### Kronecker Square Roots, Singular-Value Perturbations, and Sparse Triangular Norms

`PaperLib.NumericalAnalysis.LinearAlgebra.SingularValueCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SingularValueCalculus.lean) · 19 public theorems · 0 definitions · 686 lines

Reusable matrix-analytic calculus over `ℝ` and `RCLike 𝕜` for preconditioned Kronecker and saddle-point operators:

1. **Kronecker Loewner monotonicity and square roots**: Loewner order preservation `A₁ ⊗ₖ B₁ ≤ A₂ ⊗ₖ B₂` for PSD matrices, `CFC.sqrt (A ⊗ₖ B) = CFC.sqrt A ⊗ₖ CFC.sqrt B`, and `(hA.kronecker hB).invSqrt = hA.invSqrt ⊗ₖ hB.invSqrt`.
2. **Minimum singular-value perturbation and Kronecker multiplicativity**: rectangular Weyl bound `σ_min(A + B) ≥ σ_min(B) - ‖A‖`, transpose invariance `σ_min(Aᵀ) = σ_min(A)`, left-factor inequality `σ_min(S * A) ≥ σ_min(S) * σ_min(A)`, rectangular Kronecker identity `σ_min(A ⊗ₖ B) = σ_min(A) * σ_min(B)`, SPD square-root spectrum and `κ₂(M^{1/2}) = √κ₂(M)`, and the congruence identity `λ_min(Z * W * Zᵀ) = σ_min(Z * W^{1/2}) ^ 2`.
3. **1-sparse disjoint-support norm bound**: if `L` has at most one nonzero entry per row and per column and `L` has disjoint support from `Lᵀ`, then `‖L‖ ≤ ‖L + Lᵀ‖`.

**Main declarations**

- `Matrix.kronecker_le_kronecker_of_nonneg`, `Matrix.PosSemidef.cfcSqrt_kronecker`, `Matrix.PosDef.invSqrt_kronecker`.
- `Matrix.minSingularValue_le_add_add_opNorm`, `Matrix.minSingularValue_sub_opNorm_le_add`, `Matrix.minSingularValue_conjTranspose`, `Matrix.minSingularValue_transpose`, `Matrix.minSingularValue_mul_ge`, `Matrix.minSingularValue_kronecker`.
- `Matrix.PosDef.posDef_sqrt`, `Matrix.PosDef.sq_minSingularValue_sqrt`, `Matrix.PosDef.minSingularValue_sqrt`, `Matrix.PosDef.opNorm_sqrt`, `Matrix.PosDef.minEigenvalue_eq_minSingularValue`, `Matrix.PosDef.spectralCond_sqrt`, `Matrix.minSingularValue_posDef_sqrt_mul_ge`, `Matrix.PosDef.minEigenvalue_mul_mul_transpose_eq_sq_minSingularValue_right`, `Matrix.PosDef.minEigenvalue_mul_mul_transpose_eq_sq_minSingularValue`.
- `Matrix.l2_opNorm_le_add_transpose_of_sparse`.

**Literature-linked results**

- *theorem, exact match* — Kronecker Loewner monotonicity and square-root factorization, additive/multiplicative minimum singular-value inequalities, square-root condition number, and sparse triangular operator-norm bound. (8 declarations; Horn & Johnson 1985; Bhatia 1997)

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Bochner Measure-Theoretic Randomized Matrix Sketch Moments

`PaperLib.NumericalAnalysis.LinearAlgebra.SketchExpectation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SketchExpectation.lean) · 44 public theorems · 7 definitions · 1,071 lines

For general probability and finite measure spaces `(Ω, μ)` and measurable random sketching matrices `S : Ω → Matrix m q ℝ` whose individual draws `S ω` may be rank-deficient or annihilate a target matrix `M : Matrix m n ℝ`, this module develops the Bochner expectation calculus for randomized sketch moments:

1. **Positive-definite sketch second-moment predicate and zero-testing exactness (`Matrix.HasPosDefSketchSecondMoment`)**: integrability and positive definiteness of `∫ ω, S ω * (S ω)ᵀ ∂μ`, bridges from finitely supported `PMF`s and `Matrix.IsSketchLaw`, principal-submatrix inheritance, quadratic expectation identity, almost-everywhere zero-testing exactness `(∀ᵐ ω ∂μ, (S ω)ᵀ *ᵥ y = 0) ↔ y = 0`, deterministic range-residual equivalence, and strict positivity of active sketch set measures for nonzero vectors and matrices.
2. **Normalized sketch moment `H̄` and system-scaled sketch moment `H(M)` (`Matrix.normalizedSketchMoment`, `Matrix.systemSketchMoment`)**: spectral-norm and Loewner `0 ≤ · ≤ 1` bounds, unconditional integrability, positive definiteness, and spectral bounds `0 < λ_min(H̄) ≤ λ_max(H̄) ≤ 1` for `H̄`; quadratic expectation identity for `H(M)^{1/2} M`, compressed quadratic lower bound without `H(M).PosDef`, unconditional kernel and rank invariance, surrogate smallest-positive-singular-value lower bound, and a sharp almost-everywhere non-annihilation criterion for `H(M).PosDef`.
3. **Orthogonal-kernel attainment, pushforward equivariance, and projector-compressed sketch comparison**: attainment of `Matrix.minPosSingularValue` on `(ker A)ᗮ`, subspace comparison for `minPosSingularValue`, and pushforward / orthogonal-projector comparison showing `σ_min⁺(H(A)^{1/2} A) ≤ σ_min⁺(H(M)^{1/2} M)` under `μ = μ̃.map T` and `(S ∘ T)ᵀ * M = S̃ᵀ * (A * P)` whenever `A * P ≠ 0` and `ker A ≤ ker (A * P)`.
4. **Concrete `[Nontrivial]` witnesses on `Fin 2`**: positive, negative, and sharpness witnesses exhibiting `HasPosDefSketchSecondMoment μ S` with `M ≠ 0` and non-`PosDef` `H(M)` preserving `ker (H(M)^{1/2} M) = ker M` and `0 < (H(M)^{1/2} M).minPosSingularValue`.

**Main declarations**

- `Matrix.HasPosDefSketchSecondMoment`, `Matrix.HasPosDefSketchSecondMoment.of_pmf_support_finite`, `Matrix.HasPosDefSketchSecondMoment.of_isSketchLaw`, `Matrix.HasPosDefSketchSecondMoment.submatrix`.
- `Matrix.transpose_mul_self_transpose_mulVec_eq_zero_iff`, `Matrix.HasPosDefSketchSecondMoment.integral_norm_sq_transpose_mulVec`, `Matrix.HasPosDefSketchSecondMoment.transpose_mulVec_ae_eq_zero_iff`, `Matrix.HasPosDefSketchSecondMoment.measure_transpose_mulVec_ne_zero_pos`, `Matrix.HasPosDefSketchSecondMoment.measure_transpose_mul_ne_zero_pos`.
- `Matrix.normalizedSketchMoment`, `Matrix.systemSketchMoment`, `Matrix.integrable_normalizedSketchIntegrand`, `Matrix.posSemidef_normalizedSketchMoment`, `Matrix.normalizedSketchMoment_le_one`, `Matrix.HasPosDefSketchSecondMoment.posDef_normalizedSketchMoment`, `Matrix.HasPosDefSketchSecondMoment.minEigenvalue_normalizedSketchMoment_pos`, `Matrix.maxEigenvalue_normalizedSketchMoment_le_one`.
- `Matrix.integrable_systemSketchIntegrand_of_finite_range`, `Matrix.posSemidef_systemSketchMoment`, `Matrix.norm_sqrt_systemSketchMoment_mul_sq`, `Matrix.minEigenvalue_normalizedSketchMoment_div_norm_sq_mul_le`, `Matrix.HasPosDefSketchSecondMoment.ker_sqrt_systemSketchMoment_mul`, `Matrix.HasPosDefSketchSecondMoment.rank_sqrt_systemSketchMoment_mul`, `Matrix.HasPosDefSketchSecondMoment.sqrt_systemSketchMoment_mul_ne_zero_iff`, `Matrix.HasPosDefSketchSecondMoment.sq_minPosSingularValue_sqrt_systemSketchMoment_ge`, `Matrix.HasPosDefSketchSecondMoment.posDef_systemSketchMoment`.
- `Matrix.exists_unit_mem_orthogonal_ker_norm_eq_minPosSingularValue`, `Matrix.minPosSingularValue_le_of_ker_le_of_norm_le`, `Matrix.HasPosDefSketchSecondMoment.minPosSingularValue_sqrt_systemSketch_le_of_map`, `Matrix.HasPosDefSketchSecondMoment.minPosSingularValue_sqrt_systemSketch_le_mul_proj`.
- `Matrix.exists_hasPosDefSketchSecondMoment_systemSketchMoment_not_posDef_fin_two`, `Matrix.exists_hasPosDefSketchSecondMoment_systemSketchMoment_posDef_fin_two`, `Matrix.not_hasPosDefSketchSecondMoment_zero_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Positive-definite sketch second-moment predicate and normalized/system Bochner sketch moment matrices. (3 declarations; Gower & Richtárik 2015; Martinsson & Tropp 2020)
- *theorem, exact match* — Almost-sure zero-testing exactness, kernel invariance, positive definiteness, and minimum positive singular-value lower bounds for Bochner-averaged sketch-and-project moments. (6 declarations; Gower & Richtárik 2015; Martinsson & Tropp 2020)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Gower & Richtárik 2015](https://doi.org/10.1137/15m1025487), *Randomized Iterative Methods for Linear Systems*; [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*


### Pairwise-Symmetric Coordinate Selection and Randomized Sketching Matrix Moments

`PaperLib.NumericalAnalysis.LinearAlgebra.SketchMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SketchMoments.lean) · 34 public theorems · 6 definitions · 1,058 lines

Measure-theoretic moment identities for random coordinate-selection projectors `Matrix.rowBlockProj V (T ω)` and fourth-moment outer-product sandwiches of isotropic Rademacher and multivariate Gaussian probing vectors:

1. **Pairwise-symmetric random subsets (`ProbabilityTheory.IsPairwiseSymmSubset`)**: measurability and pairwise symmetry `μ.real {ω | i ∈ T ω} = p₁` and `μ.real {ω | i ∈ T ω ∧ j ∈ T ω} = p₂` (`i ≠ j`), probability simplex inequalities `0 ≤ p₂ ≤ p₁ ≤ 1`, indicator integration formulas, pushforward/precomposition stability, and exact cardinality-to-marginal ratio identities.
2. **Canonical subset ensembles (`V → Bool`, `ProbabilityTheory.boolSubset`)**: uniform fixed-cardinality `t`-subset law `ProbabilityTheory.uniformBoolSubsetMeasure` with `p₁ = t / |V|` and `p₂ = t * (t - 1) / (|V| * (|V| - 1))`, and independent Bernoulli coordinate mask `ProbabilityTheory.bernoulliSubsetMeasure` with `p₁ = p` and `p₂ = p ^ 2`.
3. **Row-selection matrix moments (`Matrix`)**: first moment `matrixExpectation μ (fun ω ↦ rowBlockProj V (T ω)) = p₁ • 1`, two-sided row-block sandwich `matrixExpectation μ (fun ω ↦ rowBlockProj V (T ω) * Z * rowBlockProj V (T ω)) =` `p₂ • Z + (p₁ - p₂) • diagonal Z.diag`, and diagonal-projected Hadamard moment `matrixExpectation μ (fun ω ↦ rowBlockProj V (T ω) * U *` `diagonal (Vmat * rowBlockProj V (T ω) * W).diag) =` `p₂ • (U * diagonal (Vmat * W).diag) + (p₁ - p₂) • (U ⊙ Vmatᵀ ⊙ W)`.
4. **Fourth-moment outer-product sandwiches (`Matrix`)**: Rademacher fourth-moment matrix identity `E[(x xᵀ) * Z * (x xᵀ)] = Z + Zᵀ + Z.trace • 1 - 2 • diagonal Z.diag` and the covariance-weighted multivariate Gaussian identity `E[(y yᵀ) * Z * (y yᵀ)] = Λ * (Z + Zᵀ) * Λ + (Z * Λ).trace • Λ` for `y ~ N(0, Λ)`, together with concrete `[Nontrivial]` `Fin 2` positive and sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.IsPairwiseSymmSubset`, `ProbabilityTheory.isPairwiseSymmSubset_def`, `ProbabilityTheory.isPairwiseSymmSubset_iff`, `ProbabilityTheory.IsPairwiseSymmSubset.nonneg_single`, `ProbabilityTheory.IsPairwiseSymmSubset.single_le_one`, `ProbabilityTheory.IsPairwiseSymmSubset.nonneg_pair`, `ProbabilityTheory.IsPairwiseSymmSubset.pair_le_single`, `ProbabilityTheory.IsPairwiseSymmSubset.measurable`, `ProbabilityTheory.IsPairwiseSymmSubset.measurable_indicator`, `ProbabilityTheory.IsPairwiseSymmSubset.integrable_indicator`, `ProbabilityTheory.IsPairwiseSymmSubset.integral_indicator`, `ProbabilityTheory.IsPairwiseSymmSubset.integral_indicator_mul_of_ne`, `ProbabilityTheory.IsPairwiseSymmSubset.integral_indicator_mul`, `ProbabilityTheory.IsPairwiseSymmSubset.integral_card`, `ProbabilityTheory.IsPairwiseSymmSubset.single_eq_card_div`, `ProbabilityTheory.IsPairwiseSymmSubset.comp`.
- `ProbabilityTheory.boolSubset`, `ProbabilityTheory.boolSubset_def`, `ProbabilityTheory.mem_boolSubset_iff`, `ProbabilityTheory.uniformBoolSubsetPMF`, `ProbabilityTheory.uniformBoolSubsetPMF_def`, `ProbabilityTheory.uniformBoolSubsetPMF_apply`, `ProbabilityTheory.uniformBoolSubsetMeasure`, `ProbabilityTheory.uniformBoolSubsetMeasure_def`, `ProbabilityTheory.ae_card_boolSubset_uniformBoolSubsetMeasure`, `ProbabilityTheory.isPairwiseSymmSubset_uniformBoolSubsetMeasure`, `ProbabilityTheory.bernoulliSubsetMeasure`, `ProbabilityTheory.bernoulliSubsetMeasure_def`, `ProbabilityTheory.isPairwiseSymmSubset_bernoulliSubsetMeasure`.
- `ProbabilityTheory.IsPairwiseSymmSubset.measurable_rowBlockProj`, `Matrix.matrixExpectation_rowBlockProj`, `Matrix.matrixExpectation_rowBlockProj_mul`, `Matrix.matrixExpectation_rowBlockProj_mul_diagonal_apply`, `Matrix.matrixExpectation_rowBlockProj_mul_diagonal`.
- `Matrix.matrixExpectation_rademacher_outer_sandwich`, `Matrix.matrixExpectation_gaussian_outer_sandwich`, `Matrix.matrixExpectation_stdGaussian_outer_sandwich`.
- `Matrix.exists_sketchMoments_fin_two_witness`, `Matrix.exists_not_isPairwiseSymmSubset_and_gaussian_cov_trace_witness_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Pairwise-symmetric random coordinate-subset predicate together with uniform and Bernoulli subset sampling measures. (5 declarations; Woodruff 2014; Martinsson & Tropp 2020)
- *theorem, exact match* — Exact first-moment identities for random coordinate-selection projectors and fourth-moment outer-product sandwiches for isotropic Rademacher and Gaussian probing vectors. (7 declarations; Woodruff 2014; Martinsson & Tropp 2020)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Woodruff 2014](https://doi.org/10.1561/0400000060), *Sketching as a Tool for Numerical Linear Algebra*; [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*


### Sketch-and-Project Operators, Nyström Preconditioning, and Diagonalized Woodbury Identities

`PaperLib.NumericalAnalysis.LinearAlgebra.SketchProjectOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SketchProjectOperators.lean) · 45 public theorems · 4 definitions · 1,266 lines

For finite matrices over `[RCLike 𝕜]` (`ℝ` or `ℂ`), this module provides the reusable matrix-analytic API inside `namespace Matrix` for:

1. **Exact sketch-and-project (SAP) projection matrices (`Matrix.sapProjector`)**: definition `CFC.sqrt A * Sᴴ * (S * A * Sᴴ).pinv * S * CFC.sqrt A`, factorization identities (`(S * CFC.sqrt A).pinv * (S * CFC.sqrt A)`), orthogonal projection (`IsStarProjection`), PSD and Loewner upper bounds (`≤ A.pinv * A ≤ 1`), general left factor monotonicity `sapProjector A (T * S) ≤ sapProjector A S`, row-selection monotonicity and positive-definite submatrix specialization.
2. **Approximate Nyström projectors and preconditioned spectral constants (`Matrix.nystromProjector`, `Matrix.precondSmoothness`, `Matrix.precondMinEig`)**: definition `(eta : 𝕜) • (CFC.sqrt A * Sᴴ * (shiftDiag P (rho : 𝕜))⁻¹ * S * CFC.sqrt A)`, Hermiticity, PSD preservation, spectral commutativity, and positivity/ordering of `precondMinEig` and `precondSmoothness`.
3. **Loewner sandwich bounds under stepsize control**: `(eta * precondMinEig ...) • sapProjector A S ≤ nystromProjector A S P rho eta ≤ (eta * precondSmoothness ...) • sapProjector A S`, stepsize-controlled domination `nystromProjector ≤ sapProjector ≤ 1`, and eigenvalue bounds from two-sided Loewner preconditioning comparisons.
4. **Low-rank diagonalized shift Woodbury formulas**: exact inverse and inverse square-root identities for `U * diagonal d * Uᴴ + rho • 1` when `Uᴴ * U = 1`, matrix-vector evaluation formulas, and non-orthogonal Woodbury inverse.
5. **Concrete finite-dimensional witnesses**: non-trivial `Fin 2` / `Fin 3` positive witness verifying every operator, monotonicity, sandwich, and Woodbury identity, together with a `Fin 2` counterexample showing necessity of the stepsize condition `eta * precondSmoothness ... ≤ 1`.

**Main declarations**

- `Matrix.sapProjector`, `Matrix.sapProjector_def`, `Matrix.sapProjector_zero_left`, `Matrix.sapProjector_zero_right`, `Matrix.sapProjector_eq_conjTranspose_mul_pinv`, `Matrix.sapProjector_eq_pinv_mul_self`, `Matrix.sapProjector_isHermitian`, `Matrix.sapProjector_isStarProjection`, `Matrix.sapProjector_posSemidef`, `Matrix.sapProjector_le_one`, `Matrix.sapProjector_le_sqrt_mul_pinv`, `Matrix.sapProjector_le_pinv_mul_self`, `Matrix.sapProjector_mul_factor_le`, `Matrix.sapProjector_rowSelection_mono`, `Matrix.sapProjector_rowSelectionFinset_mono`, `Matrix.sapProjector_rowSelection_posDef_eq`, `Matrix.sapProjector_one_eq_one`, `Matrix.sapProjector_rowSelectionFinset_univ_eq`.
- `Matrix.nystromProjector`, `Matrix.nystromProjector_def`, `Matrix.nystromProjector_isHermitian`, `Matrix.nystromProjector_posSemidef`, `Matrix.precondSmoothness`, `Matrix.precondSmoothness_def`, `Matrix.precondSmoothness_eq`, `Matrix.precondSmoothness_nonneg`, `Matrix.precondSmoothness_pos`, `Matrix.precondSmoothness_eq_alg_form`, `Matrix.precondMinEig`, `Matrix.precondMinEig_def`, `Matrix.precondMinEig_eq`, `Matrix.precondMinEig_nonneg`, `Matrix.precondMinEig_pos`, `Matrix.precondMinEig_eq_alg_form`, `Matrix.precondMinEig_le_precondSmoothness`.
- `Matrix.smul_sapProjector_le_nystromProjector`, `Matrix.nystromProjector_le_smul_sapProjector`, `Matrix.nystromProjector_le_sapProjector`, `Matrix.nystromProjector_le_one`, `Matrix.precondSmoothness_le_of_loewner`, `Matrix.le_precondMinEig_of_loewner`.
- `Matrix.diag_shift_inv_woodbury`, `Matrix.diag_shift_inv_sqrt_woodbury_sq`, `Matrix.cfc_sqrt_diag_shift_inv_eq_woodbury`, `Matrix.diag_shift_inv_woodbury_mulVec`, `Matrix.cfc_sqrt_diag_shift_inv_woodbury_mulVec`, `Matrix.diag_shift_inv_woodbury_nonorthogonal`.
- `Matrix.exists_sap_nystrom_woodbury_witness`, `Matrix.exists_nystromProjector_gt_sapProjector_of_stepsize_violation`.

**Literature-linked results**

- *theorem, exact match* — Exact sketch-and-project (SAP) orthogonal projector, Nyström-preconditioned projector, and preconditioned smoothness/minimum-eigenvalue parameters. (4 declarations; Gower & Richtárik 2015; Frangella, Tropp & Udell 2023)
- *theorem, exact match* — Star-projection properties of SAP projectors, Loewner dominance of Nyström over SAP steps, and diagonalized Woodbury inverse and inverse-square-root identities. (6 declarations; Gower & Richtárik 2015; Frangella, Tropp & Udell 2023)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Gower & Richtárik 2015](https://doi.org/10.1137/15m1025487), *Randomized Iterative Methods for Linear Systems*; [Frangella, Tropp & Udell 2023](https://doi.org/10.1137/21m1466244), *Randomized Nyström Preconditioning*


### Sketched Least Squares and Variational Rayleigh–Ritz Projections

`PaperLib.NumericalAnalysis.LinearAlgebra.SketchedLeastSquares` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SketchedLeastSquares.lean) · 37 public theorems · 1 definitions · 987 lines

Thin polar factorizations, Frobenius matrix least squares, basis-invariance of variational Rayleigh–Ritz projections, sketched vector and matrix least-squares bounds, sketched Rayleigh–Ritz perturbation bounds, and Hermitian symmetrization optimality over `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`):

1. **Thin polar factorization & orthonormal extensions**: positive definiteness of `Bᴴ * B` and `B = U * H` (`U.IsUnitaryCols`, `H.PosDef`) for full-column-rank `B`, single-vector orthonormal-column extension, and `[RCLike 𝕜]` mixed spectral–Frobenius inequalities.
2. **Frobenius matrix least squares & Rayleigh–Ritz invariance**: `Matrix.IsMatrixLeastSquaresSol`, five-way `List.TFAE` equivalence, Moore–Penrose optimality and full-column-rank uniqueness, right-basis invariance under units `R`, and eigenpair/Ritz-vector preservation.
3. **Sketched vector & matrix least-squares bounds**: Bessel-inequality bound `‖B c_hat - b‖₂ ≤ (‖S‖₂ / σ_min(S * U)) * ‖B c_opt - b‖₂`, augmented-basis condition-number bound, and Frobenius matrix lifts.
4. **Sketched Rayleigh–Ritz perturbation & Hermitian symmetrization**: sharp and `+ 1` Rayleigh–Ritz error bounds, Pythagorean Hermitian–skew-Hermitian Frobenius splitting and symmetrization optimality, and `[Nontrivial]` `Fin 2` witnesses.

**Main declarations**

- `Matrix.posDef_conjTranspose_mul_self_of_mulVec_injective`, `Matrix.exists_thin_polar_of_mulVec_injective`, `Matrix.exists_isUnitaryCols_extension`, `Matrix.IsUnitaryCols.frobenius_norm_mul_left`, `Matrix.frobenius_norm_mul_le_opNorm_mul`, `Matrix.frobenius_norm_mul_le_mul_opNorm`, `Matrix.opNorm_inv_le_inv_minSingularValue`.
- `Matrix.IsMatrixLeastSquaresSol`, `Matrix.isMatrixLeastSquaresSol_iff_forall_col`, `Matrix.isMatrixLeastSquaresSol_iff_normal_eq`, `Matrix.isMatrixLeastSquaresSol_tfae`, `Matrix.isMatrixLeastSquaresSol_pinv_mul`, `Matrix.isMatrixLeastSquaresSol_iff_eq_pinv_mul_of_mulVec_injective`, `Matrix.existsUnique_isMatrixLeastSquaresSol_of_mulVec_injective`, `Matrix.isMatrixLeastSquaresSol_mul_right_iff`, `Matrix.isMatrixLeastSquaresSol_rayleighRitz_mul_right_iff`, `Matrix.mulVec_conj_inv_eq_smul_iff`, `Matrix.mul_mulVec_inv_eq`.
- `Matrix.norm_sketchedLeastSquares_sub_le_div_minSingularValue`, `Matrix.norm_sketchedLeastSquares_sub_le_of_range_le`, `Matrix.frobenius_norm_sketchedMatrixLeastSquares_sub_le_div_minSingularValue`, `Matrix.frobenius_norm_sketchedMatrixLeastSquares_sub_le_of_range_le`, `Matrix.frobenius_norm_rayleighRitz_sub_sketched_le_sharp`, `Matrix.frobenius_norm_rayleighRitz_sub_sketched_le`, `Matrix.IsHermitian.frobenius_norm_sq_sub_eq_symm_add_skew`, `Matrix.IsHermitian.frobenius_norm_sub_symmPart_le`.
- `Matrix.exists_isMatrixLeastSquaresSol_fin_two`, `Matrix.exists_not_isMatrixLeastSquaresSol_fin_two`, `Matrix.sketchedLeastSquares_bound_sharp_fin_two`, `Matrix.exists_hermitian_symmPart_strict_lt_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Variational Frobenius-norm matrix least-squares solution predicate. (1 declaration; Björck 1996; Woodruff 2014)
- *theorem, exact match* — Thin polar factorization, TFAE normal-equation characterization of matrix least squares, sketched least-squares and Rayleigh-Ritz perturbation bounds, and optimality of Hermitian symmetrization. (7 declarations; Woodruff 2014; Martinsson & Tropp 2020; Saad 2011)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Saad 2011](https://doi.org/10.1137/1.9781611970739), *Numerical Methods for Large Eigenvalue Problems*; [Woodruff 2014](https://doi.org/10.1561/0400000060), *Sketching as a Tool for Numerical Linear Algebra*; [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*


### Frobenius Projections, Preconditioner Residual Sandwiches, and Submatrix Norms

`PaperLib.NumericalAnalysis.LinearAlgebra.Sparsity.Frobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Sparsity/Frobenius.lean) · 25 public theorems · 0 definitions · 461 lines

This module develops Euclidean and Frobenius geometry for standard matrix subspaces over `RCLike` scalar fields (`ℝ` and `ℂ`), including:

1. **Frobenius orthogonal projection and Pythagorean best approximation**: columnwise Frobenius norm decomposition, Frobenius orthogonality of `Matrix.sparsityProj` and `Matrix.sparsityComplProj`, orthogonal-projection characterization of `Matrix.sparsityProj` onto `Matrix.sparsitySubmodule 𝕜 S`, Pythagorean distance formula, unique best approximation, and monotonicity/antitonicity in the sparsity pattern.
2. **Two-sided preconditioner residual sandwiches**: lower and upper inequalities relating `‖A * W - V‖` and `‖A * W * V⁻¹ - 1‖` in both the Frobenius norm (`Matrix.Norms.Frobenius`) and the Euclidean spectral operator norm (`Matrix.Norms.L2Operator`).
3. **Rectangular submatrix norm contractions, unitary-column invariance, and sharp cardinality Frobenius–spectral bounds**: Frobenius and spectral norm contraction under injective submatrix extraction, Euclidean isometry, orthogonal-projection Pythagorean identity, singular-value, `Matrix.minSingularValue`, and spectral norm invariance under left multiplication by `Matrix.IsUnitaryCols`, and the rectangular bound `‖M‖_F / √(max |k| |l|) ≤ ‖M‖_{2 → 2}`.

**Main declarations**

- `Matrix.frobenius_norm_sq_eq_sum_col_norm_sq`, `Matrix.frobenius_inner_sparsityProj_sparsityComplProj`, `Matrix.frobenius_norm_sq_add_sparsityComplProj`, `Matrix.sparsityProj_eq_iff_mem_and_inner_sub_eq_zero`, `Matrix.frobenius_norm_sq_sub_eq_add_of_mem_sparsitySubmodule`, `Matrix.frobenius_norm_sparsityComplProj_le_of_mem_sparsitySubmodule`, `Matrix.frobenius_norm_sub_eq_sparsityComplProj_iff`, `Matrix.frobenius_norm_sparsityProj_le`, `Matrix.frobenius_norm_sparsityComplProj_le`, `Matrix.frobenius_norm_sparsityComplProj_anti`, `Matrix.frobenius_norm_sparsityProj_mono`.
- `Matrix.frobenius_norm_mul_sub_le_mul_frobenius_norm`, `Matrix.frobenius_norm_mul_inv_sub_one_le_mul_frobenius_norm`, `Matrix.div_frobenius_norm_inv_le_frobenius_norm_mul_sub`, `Matrix.l2_opNorm_mul_sub_le_mul_l2_opNorm`, `Matrix.l2_opNorm_mul_inv_sub_one_le_mul_l2_opNorm`, `Matrix.div_l2_opNorm_inv_le_l2_opNorm_mul_sub`.
- `Matrix.frobenius_norm_submatrix_le`, `Matrix.l2_opNorm_submatrix_le`, `Matrix.IsUnitaryCols.norm_toEuclideanLin`, `Matrix.IsUnitaryCols.norm_sq_eq_add_norm_sq_sub_proj`, `Matrix.IsUnitaryCols.singularValues_mul`, `Matrix.IsUnitaryCols.minSingularValue_mul`, `Matrix.IsUnitaryCols.l2_opNorm_mul`, `Matrix.div_sqrt_max_card_frobenius_norm_le_opNorm_toEuclideanLin`.

**Literature-linked results**

- *theorem, exact match* — Proves Frobenius orthogonal projection and best approximation onto sparsity subspaces, two-sided Frobenius and spectral preconditioner residual sandwiches, submatrix norm contractions, and unitary-column invariance. (15 declarations; Grote & Huckle 1997; Benzi & Tůma 1999; Saad 2003; Golub & Van Loan 2013)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Grote & Huckle 1997](https://doi.org/10.1137/s1064827594276552), *Parallel Preconditioning with Sparse Approximate Inverses*; [Benzi & Tůma 1999](https://doi.org/10.1016/s0168-9274(98)00118-4), *A comparative study of sparse approximate inverse preconditioners*


### Linearization and Maximum Rank of the Factored Inverse Map

`PaperLib.NumericalAnalysis.LinearAlgebra.Sparsity.Linearization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Sparsity/Linearization.lean) · 22 public theorems · 3 definitions · 449 lines

Flags: 1 formalization caveat

This module develops the algebraic linearization of the factored inverse map $(V, W) \mapsto W V^{-1}$ on square matrices over commutative rings and fields, its exact nonlinear remainder identity, its restriction to pairs of standard matrix subspaces (`Matrix.sparsitySubmodule`), and the universal rank upper bound and exact maximum rank attainment at $(1, 1)$ inside `namespace Matrix`.

**Main declarations**

- **Linearization of `(V, W) ↦ W * V⁻¹`**: `Matrix.invProdLinearization`, `Matrix.invProdLinearization_def`, `Matrix.invProdLinearization_apply`, `Matrix.invProdLinearization_one`, `Matrix.invProdLinearization_eq_mul_sub_mul`, `Matrix.invProdLinearization_sub`, `Matrix.invProdLinearization_remainder`.
- **Restriction to standard matrix subspaces and diagonal-scaling kernel**: `Matrix.invProdLinearizationSubmodule`, `Matrix.invProdLinearizationSubmodule_def`, `Matrix.invProdLinearizationSubmodule_apply`, `Matrix.invProdLinearizationSubmodule_one_apply`, `Matrix.invProdLinearizationDiagKernelMap`, `Matrix.invProdLinearizationDiagKernelMap_def`, `Matrix.invProdLinearizationDiagKernelMap_apply`, `Matrix.invProdLinearizationSubmodule_comp_diagKernelMap`, `Matrix.invProdLinearizationDiagKernelMap_injective_of_isUnit_left`, `Matrix.invProdLinearizationDiagKernelMap_injective_of_isUnit_right`, `Matrix.invProdLinearizationDiagKernelMap_injective`.
- **Rank upper bound, exact rank at `(1, 1)`, and maximality**: `Matrix.finrank_range_invProdLinearizationSubmodule_le`, `Matrix.finrank_range_invProdLinearizationSubmodule_le_ncard`, `Matrix.range_invProdLinearizationSubmodule_one`, `Matrix.finrank_range_invProdLinearizationSubmodule_one_eq_ncard`, `Matrix.finrank_range_invProdLinearizationSubmodule_one`, `Matrix.finrank_range_invProdLinearizationSubmodule_le_one`, `Matrix.invProdLinearizationSubmodule_fin_two_witness`.

**Literature-linked results**

- *theorem, close match* — Defines the linearization of the factored inverse map (V, W) ↦ W V⁻¹, its restriction to standard sparsity subspaces, and the diagonal-scaling kernel embedding. (3 declarations; Benzi 2002; Saad 2003; Horn & Johnson 2012)
- *theorem, close match* — Proves the exact nonlinear remainder identity for (V, W) ↦ W V⁻¹, injectivity of the diagonal-scaling kernel, and the universal maximum-rank upper bound attained at (1, 1). (7 declarations; Benzi 2002; Horn & Johnson 2012)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Benzi 2002](https://doi.org/10.1006/jcph.2002.7176), *Preconditioning Techniques for Large Linear Systems: A Survey*


### Sparsity Bipartite Graphs, Row-Saturating Matchings, and Full Row Rank

`PaperLib.NumericalAnalysis.LinearAlgebra.Sparsity.MatchingRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Sparsity/MatchingRank.lean) · 34 public theorems · 2 definitions · 570 lines

This module develops the bipartite-graph matching characterization of full row rank for standard matrix subspaces (`Matrix.sparsitySubmodule`) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), following Belabbas, Chen, and Zelazo (2023):

1. **Row-column sparsity bipartite graph (`PaperLib.BipartiteGraph.ofSparsity`)**: associates to any sparsity pattern `S : Set (m × n)` the bipartite graph `BipartiteGraph m n` with edges `(i, j) ∈ S`, together with decidable adjacency and algebraic/support bridges.
2. **Row-saturating matchings (`PaperLib.BipartiteGraph.HasRowSaturatingMatching`)**: a matching subgraph `M` of `G.toSimpleGraph` covering every top-part vertex `Sum.inl a` (`a : A`), characterized by injective adjacency-preserving maps `f : A ↪ B` (`PaperLib.BipartiteGraph.hasRowSaturatingMatching_iff_exists_embedding`), with decidability, cardinality, empty/complete, and monotonicity lemmas.
3. **Full row rank equivalence (`PaperLib.Matrix.exists_mem_sparsitySubmodule_rank_eq_card_iff`)**: over any field `K` and finite index types `m` and `n`, `Matrix.sparsitySubmodule K S` contains a full row-rank matrix (`M.rank = Fintype.card m`) if and only if `PaperLib.BipartiteGraph.ofSparsity S` admits a row-saturating matching. Over any nontrivial commutative ring `R`, row-saturating matchings remain sufficient both for a `1`-valued `m × m` submatrix and for `M.rank = Fintype.card m`, and for square patterns `S : Set (n × n)` match `Matrix.IsNonsingularStandardSubspace R S`.
4. **Row/column support rank bounds**: explicit row- and column-support rank upper bounds and strict rank deficiency `M.rank < Fintype.card m` in the absence of a row-saturating matching.

**Main definitions**

- `PaperLib.BipartiteGraph.ofSparsity`: row-column sparsity bipartite graph of `S : Set (m × n)`.
- `PaperLib.BipartiteGraph.HasRowSaturatingMatching`: existence of a matching in `G.toSimpleGraph` covering every top-part vertex.

**Main results**

- `PaperLib.BipartiteGraph.hasRowSaturatingMatching_iff_exists_embedding`, `PaperLib.BipartiteGraph.hasRowSaturatingMatching_ofSparsity_iff`: injective-selector characterization of row-saturating matchings.
- `PaperLib.BipartiteGraph.HasRowSaturatingMatching.card_le`, `PaperLib.BipartiteGraph.HasRowSaturatingMatching.mono`: cardinality bound and monotonicity.
- `PaperLib.Matrix.rank_le_card_of_mem_sparsitySubmodule_rowSupport`, `PaperLib.Matrix.rank_le_card_of_mem_sparsitySubmodule_colSupport`: row- and column-support rank upper bounds for standard matrix subspaces.
- `PaperLib.Matrix.exists_mem_sparsitySubmodule_rank_eq_card_of_hasRowSaturatingMatching`, `PaperLib.Matrix.hasRowSaturatingMatching_of_mem_sparsitySubmodule_rank_eq_card`, `PaperLib.Matrix.exists_mem_sparsitySubmodule_rank_eq_card_iff`: matching characterization of full row rank.
- `PaperLib.Matrix.isNonsingularStandardSubspace_iff_hasRowSaturatingMatching`: characterization of square nonsingular standard subspaces over nontrivial commutative rings.

**Literature-linked results**

- *theorem, exact match* — Defines the row-column bipartite graph of a matrix sparsity pattern and row-saturating matchings. (2 declarations; Brualdi & Ryser 1991; Dulmage & Mendelsohn 1958; Edmonds 1967)
- *theorem, exact match* — Proves the bipartite-matching characterization of full row rank and nonsingularity for standard matrix sparsity subspaces over fields and commutative rings. (8 declarations; Dulmage & Mendelsohn 1958; Edmonds 1967; Brualdi & Ryser 1991)

**Sources**: [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Duff, Erisman & Reid 2017](https://doi.org/10.1093/acprof:oso/9780198508380.001.0001), *Direct Methods for Sparse Matrices*; [Davis 2006](https://doi.org/10.1137/1.9780898718881), *Direct Methods for Sparse Linear Systems*; [Dulmage & Mendelsohn 1958](https://doi.org/10.4153/cjm-1958-052-0), *Coverings of Bipartite Graphs*; [Edmonds 1967](https://doi.org/10.6028/jres.071b.033), *Systems of distinct representatives and linear algebra*


### Truncated Neumann Series and Numerical Vector Dropping

`PaperLib.NumericalAnalysis.LinearAlgebra.Sparsity.NeumannDropping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Sparsity/NeumannDropping.lean) · 47 public theorems · 5 definitions · 663 lines

This module develops two self-contained building blocks for sparse approximate-inverse factorizations in numerical linear algebra inside `namespace Matrix`:

1. **Truncated Neumann series (`Matrix.neumannTruncated`)**: finite partial sums $\sum_{l=0}^k S^l$ over arbitrary semirings, telescoping identities $(1 - S) \sum_{l=0}^k S^l = (\sum_{l=0}^k S^l)(1 - S) = 1 - S^{k+1}$ over rings, exact algebraic inversion for nilpotent matrices ($S^{k+1} = 0$), and Banach Neumann-series summability, invertibility, remainder error bound `‖(1 - S)⁻¹ - S.neumannTruncated k‖ ≤ ‖S‖ ^ (k + 1) / (1 - ‖S‖)`, and convergence in `Matrix.Norms.L2Operator` over `[RCLike 𝕜]`, accompanied by nilpotent and contraction witnesses on `Fin 2`.
2. **Numerical vector dropping by relative tolerance and count (`Matrix.dropVecByTolerance`, `Matrix.dropCountRank`, `Matrix.dropVecByCount`, `Matrix.dropVec`)**: entrywise relative-magnitude thresholding (`τ ≠ 0 ∧ ‖v.ofLp i‖ < τ * ‖v‖`) with $L^2$ truncation error bound `‖v - dropVecByTolerance τ v‖ ≤ √(|n|) * τ * ‖v‖`, deterministic descending-norm ranking via an index equivalence `e : n ≃ Fin (Fintype.card n)`, cardinality-bounded count dropping preserving the `p` largest entries, and their composition `Matrix.dropVec` over `[SeminormedAddCommGroup 𝕜]` (in particular `[RCLike 𝕜]`), together with concrete `Fin 2` witnesses over `[RCLike 𝕜]`.

**Main declarations**

- `Matrix.neumannTruncated`, `Matrix.neumannTruncated_def`, `Matrix.neumannTruncated_zero`, `Matrix.neumannTruncated_succ`, `Matrix.neumannTruncated_zero_matrix`.
- `Matrix.one_sub_mul_neumannTruncated`, `Matrix.neumannTruncated_mul_one_sub`, `Matrix.isUnit_one_sub_of_pow_eq_zero`, `Matrix.inv_one_sub_eq_neumannTruncated_of_pow_eq_zero`.
- `Matrix.summable_pow_of_l2_opNorm_lt_one`, `Matrix.isUnit_one_sub_of_l2_opNorm_lt_one`, `Matrix.inv_one_sub_eq_tsum_pow_of_l2_opNorm_lt_one`, `Matrix.l2_opNorm_inv_one_sub_sub_neumannTruncated_le`, `Matrix.tendsto_neumannTruncated_inv_one_sub`, `Matrix.neumannTruncated_witness_fin_two`.
- `Matrix.dropVecByTolerance`, `Matrix.dropVecByTolerance_def`, `Matrix.dropVecByTolerance_apply`, `Matrix.dropVecByTolerance_zero_tol`, `Matrix.dropVecByTolerance_of_nonpos`, `Matrix.dropVecByTolerance_zero_vec`, `Matrix.dropVecByTolerance_eq_zero_of_lt`, `Matrix.dropVecByTolerance_eq_self_of_le`, `Matrix.le_norm_of_dropVecByTolerance_ne_zero`, `Matrix.support_dropVecByTolerance_subset`, `Matrix.norm_dropVecByTolerance_le`, `Matrix.norm_sub_dropVecByTolerance_le`.
- `Matrix.dropCountRank`, `Matrix.dropCountRank_def`, `Matrix.dropCountRank_injective`, `Matrix.dropCountRank_lt_card`, `Matrix.dropCountRank_lt_of_norm_gt`.
- `Matrix.dropVecByCount`, `Matrix.dropVecByCount_def`, `Matrix.dropVecByCount_apply`, `Matrix.dropVecByCount_zero`, `Matrix.dropVecByCount_zero_vec`, `Matrix.dropVecByCount_of_card_le`, `Matrix.support_dropVecByCount_subset`, `Matrix.card_support_dropVecByCount_le`, `Matrix.norm_dropVecByCount_le`, `Matrix.norm_apply_le_of_dropVecByCount_ne_zero`.
- `Matrix.dropVec`, `Matrix.dropVec_def`, `Matrix.dropVec_zero_count`, `Matrix.dropVec_zero_vec`, `Matrix.dropVec_zero_tol_card_le`, `Matrix.support_dropVec_subset`, `Matrix.card_support_dropVec_le`, `Matrix.le_norm_of_dropVec_ne_zero`, `Matrix.norm_dropVec_le`, `Matrix.dropVec_witness_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Defines truncated Neumann series partial sums and numerical vector dropping by relative tolerance, largest-entry count, and their dual-threshold composition. (5 declarations; Saad 2003; Saad 1994; Benzi, Meyer & Tůma 1996)
- *theorem, exact match* — Proves nilpotent exactness and Banach convergence/error bounds for truncated Neumann series, L² tolerance dropping bounds, and cardinality-bounded count dropping. (10 declarations; Saad 2003; Saad 1994; Benzi, Meyer & Tůma 1996)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Saad 1994](https://doi.org/10.1002/nla.1680010405), *ILUT: A dual threshold incomplete LU factorization*; [Benzi, Meyer & Tůma 1996](https://doi.org/10.1137/s1064827594271421), *A Sparse Approximate Inverse Preconditioner for the Conjugate Gradient Method*


### Matrix Sparsity Patterns, Standard Matrix Subspaces, and Coordinate Projections

`PaperLib.NumericalAnalysis.LinearAlgebra.Sparsity.Subspaces` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Sparsity/Subspaces.lean) · 99 public theorems · 24 definitions · 771 lines

This module develops coordinate sparsity patterns on `m × n`, matrix support patterns and nonzero counts (`nnz`), columnwise and global standard matrix subspaces (`sparsitySubmodule`), coordinatewise sparsity projections and block-triangular splittings, linear equivalences and dimensions (`Module.finrank`), and nonsingular standard subspaces inside `namespace Matrix`.

**Main declarations**

- **Sparsity patterns & support**: `Matrix.diagSparsity`, `Matrix.upperTriangularSparsity`, `Matrix.lowerTriangularSparsity`, `Matrix.strictUpperTriangularSparsity`, `Matrix.strictLowerTriangularSparsity`, `Matrix.blockDiagSparsity`, `Matrix.blockUpperTriangularSparsity`, `Matrix.blockLowerTriangularSparsity`, `Matrix.strictBlockUpperTriangularSparsity`, `Matrix.strictBlockLowerTriangularSparsity`, `Matrix.supportPattern`, `Matrix.nnz`.
- **Column sparsity & standard matrix subspaces**: `Matrix.colSparsity`, `Matrix.colSparsitySubmodule`, `Matrix.sparsitySubmodule`, `Matrix.sparsitySubmodule_mono`, `Matrix.mem_sparsitySubmodule_iff_supportPattern_subset`, `Matrix.mem_sparsitySubmodule_iff_forall_col`, `Matrix.single_mem_sparsitySubmodule_of_mem`, `Matrix.sparsitySubmodule_eq_span_single`, `Matrix.one_mem_sparsitySubmodule_of_diagSparsity_subset`, `Matrix.mul_diagonal_mem_sparsitySubmodule`, `Matrix.diagonal_mul_mem_sparsitySubmodule`, `Matrix.transpose_mem_sparsitySubmodule_lowerTriangular_of_upper`, `Matrix.conjTranspose_mem_sparsitySubmodule_lowerTriangular_of_upper`, `Matrix.mem_sparsitySubmodule_upperTriangular_iff`, `Matrix.mem_sparsitySubmodule_lowerTriangular_iff`, `Matrix.mem_sparsitySubmodule_blockUpperTriangular_iff`, `Matrix.mem_sparsitySubmodule_diagSparsity_iff_isDiag`.
- **Coordinate projections & block splittings**: `Matrix.sparsityProj`, `Matrix.sparsityComplProj`, `Matrix.sparsityProj_mem_sparsitySubmodule`, `Matrix.sparsityProj_eq_self_iff`, `Matrix.sparsityProj_idem`, `Matrix.sparsityComplProj_idem`, `Matrix.sparsityProj_add_sparsityComplProj`, `Matrix.sub_sparsityProj_eq_sparsityComplProj`, `Matrix.sparsityProj_mul_diagonal`, `Matrix.sparsityComplProj_mul_diagonal`, `Matrix.sparsityProj_diagSparsity_eq_diagonal`, `Matrix.sparsityProjLinearMap`, `Matrix.sparsityComplProjLinearMap`, `Matrix.blockLowerPart`, `Matrix.blockDiagPart`, `Matrix.blockUpperPart`, `Matrix.blockLowerPart_add_blockDiagPart_add_blockUpperPart`.
- **Linear equivalence, dimension, and nonsingular standard subspaces**: `Matrix.sparsitySubmoduleEquivPi`, `Matrix.finrank_sparsitySubmodule`, `Matrix.finrank_sparsitySubmodule_diagSparsity`, `Matrix.IsNonsingularStandardSubspace`, `Matrix.isNonsingularStandardSubspace_of_diagSparsity_subset`, `Matrix.isNonsingularStandardSubspace_mono`, `Matrix.isUnit_iff_forall_diag_ne_zero_of_mem_upperTriangular`, `Matrix.isUnit_iff_forall_diag_ne_zero_of_mem_lowerTriangular`, `Matrix.isUnit_sparsityProj_diagSparsity_iff`, `Matrix.exists_isNonsingularStandardSubspace_fin_two`, `Matrix.exists_not_isNonsingularStandardSubspace_fin_two`, `Matrix.mul_diagonal_mul_mul_diagonal_inv`.

**Literature-linked results**

- *theorem, exact match* — Defines canonical matrix sparsity patterns, supportPattern, nnz, standard matrix subspaces, coordinate sparsity projections, block-triangular splittings, and nonsingular standard subspaces. (18 declarations; Saad 2003; Davis 2006; Davis, Rajamanickam & Sid-Lakhdar 2016)
- *theorem, exact match* — Proves algebraic characterizations of standard matrix subspaces, idempotence of sparsity projections, block-triangular splitting, and finrank dimension formulas. (7 declarations; Saad 2003; Davis 2006)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Davis 2006](https://doi.org/10.1137/1.9780898718881), *Direct Methods for Sparse Linear Systems*; [Duff, Erisman & Reid 2017](https://doi.org/10.1093/acprof:oso/9780198508380.001.0001), *Direct Methods for Sparse Matrices*; [Davis, Rajamanickam & Sid-Lakhdar 2016](https://doi.org/10.1017/s0962492916000076), *A survey of direct methods for sparse linear systems*


### Boolean Walk-Closure Patterns and Matrix Support Containment

`PaperLib.NumericalAnalysis.LinearAlgebra.Sparsity.WalkPattern` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Sparsity/WalkPattern.lean) · 14 public theorems · 1 definitions · 264 lines

Structural graph-walk sparsity theory for matrix powers `T ^ p` and Neumann / Jacobi series approximate inverses under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Boolean walk closure (`PaperLib.Matrix.walkPattern`)**: recursive `k`-step directed walk closure of a sparsity pattern `S : Set (ι × ι)`, with `walkPattern S 0 = Matrix.diagSparsity ι`, `walkPattern S 1 = S`, walk composition (`PaperLib.Matrix.walkPattern_add`), monotonicity under diagonal containment (`PaperLib.Matrix.walkPattern_mono`), and self-loop decomposition (`PaperLib.Matrix.walkPattern_diagSparsity_union`).
2. **Support containment and non-cancellation equality**: `(T ^ p).supportPattern ⊆ walkPattern T.supportPattern p` over any semiring (`PaperLib.Matrix.supportPattern_pow_subset_walkPattern`), equality `(T ^ p).supportPattern = walkPattern T.supportPattern p` for entrywise nonnegative real matrices (`PaperLib.Matrix.supportPattern_pow_eq_walkPattern_of_nonneg`), and containment of truncated Jacobi series supports `(jacobiApproxInv T (p + 1)).supportPattern ⊆ walkPattern T.supportPattern p` (`PaperLib.Matrix.supportPattern_jacobiApproxInv_succ_subset_walkPattern`).

**Main definitions**

- `PaperLib.Matrix.walkPattern`: `k`-step Boolean directed walk closure of a sparsity pattern `S : Set (ι × ι)`.

**Main results**

- `PaperLib.Matrix.walkPattern_def`, `PaperLib.Matrix.walkPattern_zero`, `PaperLib.Matrix.walkPattern_succ`, `PaperLib.Matrix.walkPattern_one`, `PaperLib.Matrix.mem_walkPattern_succ_iff`: recursion and base characterizations.
- `PaperLib.Matrix.walkPattern_mono_set`, `PaperLib.Matrix.walkPattern_mono`, `PaperLib.Matrix.walkPattern_add`, `PaperLib.Matrix.walkPattern_diagSparsity_union`, `PaperLib.Matrix.supportPattern_eq_diagSparsity_union_jacobiIterMatrix`, `PaperLib.Matrix.walkPattern_supportPattern_eq_iUnion`: monotonicity, walk composition, and diagonal-union / Jacobi-iteration decompositions.
- `PaperLib.Matrix.supportPattern_pow_subset_walkPattern`, `PaperLib.Matrix.supportPattern_jacobiApproxInv_succ_subset_walkPattern`, `PaperLib.Matrix.supportPattern_pow_eq_walkPattern_of_nonneg`: support containment for matrix powers and truncated Jacobi approximate inverses, and exact equality for entrywise nonnegative real matrices.

**Literature-linked results**

- *theorem, exact match* — Defines the k-step Boolean directed walk-closure pattern of a matrix sparsity pattern. (1 declaration; Brualdi & Ryser 1991; Saad 2003)
- *theorem, exact match* — Proves walk-closure composition, support containment of matrix powers and truncated Jacobi approximate inverses, and exact support equality for entrywise nonnegative matrices. (5 declarations; Brualdi & Ryser 1991; Berman & Plemmons 1994; Saad 2003)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Varga 2000](https://doi.org/10.1007/978-3-642-05156-2), *Matrix Iterative Analysis*


### Spectral Equivalence, Wielandt Product Positivity, and Loewner Squaring

`PaperLib.NumericalAnalysis.LinearAlgebra.SpectralEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SpectralEquivalence.lean) · 26 public theorems · 2 definitions · 1,204 lines

Reusable matrix-analytic foundations for preconditioned saddle-point and stochastic Galerkin Schur complements over `ℝ`:

1. **Spectral equivalence & generalized eigenpairs (`Matrix.IsSpectrallyEquiv`, `Matrix.IsGenEigenpair`)**: Loewner sandwich relation `a • B ≤ A ∧ A ≤ b • B` (`0 < a`), generalized eigenpairs `A *ᵥ v = μ • (B *ᵥ v)` (`v ≠ 0`), Rayleigh enclosure `μ ∈ [a, b]`, inversion/transitivity/nonnegative-scaling laws, invertible congruence invariance `Qᵀ * A * Q` and `Qᵀ * B * Q`, and additive PSD perturbation `(1 - ε₁)(A + R) ≤ A_r + R ≤ (1 + ε₂)(A + R)`.
2. **Wielandt SPD product positivity and non-commuting Loewner squaring**:
- Wielandt's angle inequality: for SPD `P, Q` with `δ_P = (κ_P - 1) / (κ_P + 1)`, `δ_Q = (κ_Q - 1) / (κ_Q + 1)`, and `δ_P ^ 2 + δ_Q ^ 2 < 1` (equivalently `κ_Q < ((√κ_P + 1) / (√κ_P - 1)) ^ 2` when `1 < κ_P`), `P * Q + Q * P` is SPD.
- Loewner squaring: from `a • B ≤ A ≤ b • B`, the generalized spectrum of `(A * W * A, B * W * B)` always lies in `[a ^ 2 / κ₂(W^{1/2} B W^{1/2}), b ^ 2 * κ₂(W^{1/2} B W^{1/2})]`, lies in `[a ^ 2, b ^ 2]` when `W^{1/2} A W^{1/2}` and `W^{1/2} B W^{1/2}` commute, and admits `Fin 2` separation witnesses for both non-commuting Loewner squaring and Wielandt's angle threshold.

**Main declarations**

- `Matrix.IsSpectrallyEquiv`, `Matrix.IsGenEigenpair`, `Matrix.IsSpectrallyEquiv.mem_Icc_of_isGenEigenpair`, `Matrix.IsSpectrallyEquiv.inv_bounds`, `Matrix.IsSpectrallyEquiv.trans`, `Matrix.IsSpectrallyEquiv.posDef`, `Matrix.isGenEigenpair_swap_iff`, `Matrix.isGenEigenpair_transpose_mul_mul_iff`, `Matrix.IsSpectrallyEquiv.transpose_mul_mul`, `Matrix.IsSpectrallyEquiv.add_posSemidef_perturbation`.
- `Matrix.PosDef.isPosDef_mul_add_mul_of_wielandt`, `Matrix.PosDef.spectralCond_lt_of_wielandt`, `Matrix.PosDef.posDef_sqrt_mul_mul_sqrt`, `Matrix.PosDef.loewner_square_genEigenpair_mem_Icc`, `Matrix.PosDef.loewner_square_genEigenpair_mem_Icc_of_commute`, `Matrix.exists_loewner_square_counterexample_fin_two`, `Matrix.exists_wielandt_separation_witness_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Two-sided Loewner spectral equivalence relation and generalized matrix-pencil eigenpair predicate. (2 declarations; Vassilevski 2008; Horn & Johnson 1985)
- *theorem, exact match* — Inversion and congruence closure of spectral equivalence, generalized eigenvalue enclosure, Wielandt symmetrized-product positive definiteness, and commuting Loewner-square enclosures. (6 declarations; Vassilevski 2008; Bhatia 1997)

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Vassilevski 2008](https://doi.org/10.1007/978-0-387-71564-3), *Multilevel Block Factorization Preconditioners*


### Gaussian Randomized Range Finder Expected Spectral-Norm Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.SpectralRangeFinder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SpectralRangeFinder.lean) · 27 public theorems · 1 definitions · 862 lines

Under standard Lean axioms, deterministic and expected Euclidean operator-norm (`ℓ² → ℓ²`) bounds for the Halko–Martinsson–Tropp Gaussian randomized range finder `A - (A * Ω).rangeProjector * A = (A * Ω).complRangeProjector * A` under `Ω ~ stdGaussianMatrix n (k + p)` (with no upper bound on `k` or `p` relative to `m` or `n`): tail Frobenius norm `Matrix.tailFrobeniusNorm` and equality with `‖A - A.truncatedSVD k‖_F`, deterministic block spectral range-finder bound via `w = Ω₁.pinv *ᵥ u` and symmetric two-sided compression, almost-sure exactness when `A.rank ≤ k`, global Bochner integrability, mixed and pure singular-value (`1 + 4 * √(min m n * (k + p)) / (p - 1)`) expectation bounds for `2 ≤ p`, adaptive tolerance guarantee, and a concrete `Fin 2` witness.

**Main declarations**

- `Matrix.tailFrobeniusNorm`, `Matrix.tailFrobeniusNorm_eq_frobenius_norm_sub_truncatedSVD`, `Matrix.tailFrobeniusNorm_le_sqrt_sub_mul_singularValues`, `Matrix.tailFrobeniusNorm_le_sqrt_min_mul_singularValues`.
- `Matrix.sub_rangeProjector_mul_eq_complRangeProjector_mul`, `Matrix.opNorm_rangeProjector_mul_le`, `Matrix.opNorm_complRangeProjector_mul_le`, `Matrix.opNorm_complRangeProjector_mul_fromBlocks_le`, `Matrix.opNorm_sq_complRangeProjector_mul_fromBlocks_le`, `Matrix.IsSymm.opNorm_sub_rangeProjector_mul_self_le`, `Matrix.IsSymm.opNorm_sub_mul_rangeProjector_mul_le`.
- `Matrix.integrable_opNorm_complRangeProjector_mul`, `Matrix.integrable_opNorm_sub_rangeProjector_mul`, `Matrix.ae_complRangeProjector_mul_eq_zero_of_rank_le`, `Matrix.ae_complRangeProjector_mul_eq_zero_of_min_le`, `Matrix.integral_opNorm_complRangeProjector_mul_le_hmt`, `Matrix.integral_opNorm_complRangeProjector_mul_le_hmt_truncatedSVD`, `Matrix.integral_opNorm_sub_rangeProjector_mul_le_hmt`, `Matrix.integral_opNorm_sub_rangeProjector_mul_le_hmt_sq`, `Matrix.integral_opNorm_sub_rangeProjector_mul_le_of_tol`, `Matrix.IsSymm.integral_opNorm_sub_mul_rangeProjector_mul_le_hmt`, `Matrix.exists_spectralRangeFinder_witness_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Tail Frobenius norm √(∑_{j ≥ k} σ_j(A)^2) measuring rank-k truncation residual energy. (1 declaration; Halko, Martinsson & Tropp 2011; Martinsson & Tropp 2020)
- *theorem, exact match* — Identification of tail Frobenius norm with rank-k SVD error and Halko-Martinsson-Tropp expected spectral-norm error bounds for Gaussian randomized range finders. (5 declarations; Halko, Martinsson & Tropp 2011; Martinsson & Tropp 2020)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Halko, Martinsson & Tropp 2011](https://doi.org/10.1137/090771806), *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*; [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*


### Symmetrized Smoothers, Gauss–Seidel Spectral Equivalence, and Spectral Two-Grid Convergence

`PaperLib.NumericalAnalysis.LinearAlgebra.SpectralTwoGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SpectralTwoGrid.lean) · 73 public theorems · 15 definitions · 1,498 lines

Algebraic, Loewner-order, generalized-eigenbasis, and domain-aggregation convergence theory for two-grid Algebraic Multigrid (AMG) with general non-symmetric smoothers and symmetric Gauss–Seidel:

1. **Symmetrized smoothers and Falgout–Vassilevski (2005) two-grid convergence**: `Matrix.symmSmoother` ($\bar{M} = M (M + M^{\mathsf{T}} - A)^{-1} M^{\mathsf{T}}$), `Matrix.adjointSymmSmoother` ($\tilde{M} = M^{\mathsf{T}} (M + M^{\mathsf{T}} - A)^{-1} M$), and `Matrix.twoGridPrecondInv`, together with exact inverse factorizations, symmetry and positive definiteness, Loewner dominance $A \le \bar{M}, \tilde{M}$, error-transfer identity $E_{\mathrm{TG}} = I - B_{\mathrm{TG}}^{-1} A$, smoother $A$-contraction, and the sharp Falgout–Vassilevski contraction bound $(1 - 1/K)$ for both one-step and $\nu$-step ($\nu \ge 1$) smoothed two-grid propagators.
2. **Contrast-independent symmetric Gauss–Seidel equivalence**: for any symmetric positive-definite matrix $A = D - L - U$ with at most $s$ nonzero entries per row and Gauss–Seidel smoother $M = D - L$, we establish $M + M^{\mathsf{T}} - A = D$, $\bar{M}^{-1} = M_{\mathrm{SGS}}^{-1}$, SPD entrywise Cauchy–Schwarz $A_{ij}^2 \le A_{ii} A_{jj}$, and the contrast-independent Loewner bounds $\tilde{M} \le s^2 D$ and $\bar{M} \le s^2 D$.
3. **Generalized eigenbasis local projection error estimate**: `Matrix.localSpectralProj`, complete $B$-orthonormal expansion, orthogonality, exact Parseval energy formulas, and spectral cutoff bounds $\|v - \Pi_S v\|_B^2 \le \lambda^{-1} \|v\|_A^2$ (with adaptive threshold and monotone prefix specializations).
4. **Partition-of-unity global aggregation, end-to-end two-grid contraction, and witnesses**: finite-overlap Cauchy–Schwarz $D$-norm aggregation, explicit aggregated prolongation `Matrix.spectralAggProlongation`, the combined two-grid contraction bound with $K_{\mathrm{TG}} = s^2 C_{\mathrm{ov}} C_A / \lambda_{\min}$, and concrete nontrivial witnesses on `Fin 2` and `Fin 3`.

**Main declarations**

- `Matrix.symmSmoother`, `Matrix.adjointSymmSmoother`, `Matrix.twoGridPrecondInv`, `Matrix.inv_symmSmoother`, `Matrix.inv_adjointSymmSmoother`, `Matrix.posDef_symmSmoother`, `Matrix.posDef_adjointSymmSmoother`, `Matrix.le_symmSmoother`, `Matrix.le_adjointSymmSmoother`, `Matrix.twoGridErrorMatrix_one_eq_one_sub_twoGridPrecondInv_mul`, `Matrix.energyQuad_twoGridErrorMatrix_one_le_of_weakApprox`, `Matrix.energyQuad_twoGridErrorMatrix_le_of_weakApprox`.
- `Matrix.PosDef.adjointSymmSmoother_gaussSeidel_le`, `Matrix.PosDef.symmSmoother_gaussSeidel_le`, `Matrix.inv_symmSmoother_gaussSeidel`, `Matrix.PosSemidef.sq_apply_le_diag_mul_diag`.
- `Matrix.localSpectralProj`, `Matrix.IsPencilEigenbasis.localSpectralProj_univ`, `Matrix.IsPencilEigenbasis.energyQuad_right_sub_localSpectralProj`, `Matrix.IsPencilEigenbasis.energyQuad_right_sub_localSpectralProj_le`, `Matrix.IsPencilEigenbasis.energyQuad_right_sub_localSpectralProj_filter_lt`, `Matrix.IsPencilEigenbasis.energyQuad_right_sub_localSpectralProj_prefix`.
- `Matrix.energyQuad_diagonal_sum_pou_le`, `Matrix.energyQuad_diagonal_sub_agg_le_of_local`, `Matrix.spectralAggProlongation`, `Matrix.energyQuad_twoGridErrorMatrix_gaussSeidel_spectral_le`.
- `Matrix.exists_symmGaussSeidel_twoGrid_highContrast_fin_three`, `Matrix.exists_localSpectralProj_eigenbasis_fin_two`, `Matrix.exists_overlapping_pou_spectralTwoGrid_fin_three`.

**Literature-linked results**

- *theorem, exact match* — Symmetrized and adjoint-symmetrized smoothers, additive two-grid preconditioner inverse, local spectral projector, and spectral aggregation prolongation. (5 declarations; Falgout, Vassilevski & Zikatanov 2005; Falgout & Vassilevski 2004; Spillane, Dolean, Hauret et al. 2013)
- *theorem, exact match* — Falgout-Vassilevski-Zikatanov two-grid energy contraction under weak approximation, symmetric Gauss-Seidel identification, and contrast-independent spectral aggregation convergence. (6 declarations; Falgout, Vassilevski & Zikatanov 2005; Falgout & Vassilevski 2004; Spillane, Dolean, Hauret et al. 2013)

**Sources**: [Vassilevski 2008](https://doi.org/10.1007/978-0-387-71564-3), *Multilevel Block Factorization Preconditioners*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Falgout, Vassilevski & Zikatanov 2005](https://doi.org/10.1002/nla.437), *On two-grid convergence estimates*; [Falgout & Vassilevski 2004](https://doi.org/10.1137/s0036142903429742), *On Generalizing the Algebraic Multigrid Framework*; [Spillane, Dolean, Hauret et al. 2013](https://doi.org/10.1007/s00211-013-0576-y), *Abstract robust coarse spaces for systems of PDEs via generalized eigenproblems in the overlaps*


### Matrix Splittings, Stationary Linear Iterations, and Ostrowski–Reich Theory

`PaperLib.NumericalAnalysis.LinearAlgebra.Splitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Splitting.lean) · 95 public theorems · 13 definitions · 1,201 lines

Convergence and contraction theory for stationary linear iterations `A = M - N`:

1. `Matrix.IsMatrixSplitting`, `Matrix.IsPRegularSplitting` (`2 × 2` witnesses), `Matrix.splittingIterMatrix`, `Matrix.splittingStep`, `Matrix.richardsonStep`, `Matrix.diagPart`, `Matrix.strictLowerNegPart`, `Matrix.strictUpperNegPart`, `Matrix.jacobiMatrix`, `Matrix.gaussSeidelMatrix`, `Matrix.sorM`, `Matrix.sorN`, and `Matrix.sorMatrix`.
2. Oldenburger–Householder theory: exact error recurrence, Householder extremal `ℓ₂` norm, four-way `List.TFAE` for `T ^ k → 0` on `Matrix I I ℂ`, and global convergence iff `spectralRadius < 1`.
3. Optimal Hermitian Richardson contraction (`ω_* = 2 / (μ + L)`, `(A.l2CondNumber - 1) / (A.l2CondNumber + 1)`) and `‖A.gaussSeidelMatrix‖ ≤ ‖A.jacobiMatrix‖ < 1` under `Matrix.IsStrictlyRowDiagDominant`.
4. Kahan SOR determinant/barrier `0 < ω ∧ ω < 2`, Stein–Lyapunov identity, Householder–John `P`-regularity `A.PosDef ↔ spectralRadius ℂ G < 1`, and Ostrowski–Reich SOR/Gauss–Seidel.

**Main declarations**

- `Matrix.IsMatrixSplitting`, `Matrix.IsPRegularSplitting`, `Matrix.splittingIterMatrix`, `Matrix.splittingStep`, `Matrix.richardsonStep`, `Matrix.diagPart`, `Matrix.strictLowerNegPart`, `Matrix.strictUpperNegPart`, `Matrix.jacobiMatrix`, `Matrix.gaussSeidelMatrix`, `Matrix.sorM`, `Matrix.sorN`, `Matrix.sorMatrix`, `Matrix.splittingStep_iterate_sub_inv_mulVec`.
- `Matrix.exists_isUnit_l2_opNorm_conj_le_of_forall_mem_spectrum`, `Matrix.exists_isUnit_l2_opNNNorm_conj_le_spectralRadius_add`, `Matrix.tendsto_pow_atTop_nhds_zero_tfae`, `Matrix.forall_tendsto_splittingStep_iterate_iff_spectralRadius_lt_one`.
- `Matrix.PosDef.l2_opNorm_one_sub_smul_lt_one`, `Matrix.PosDef.l2_opNorm_one_sub_optimal_smul_eq`, `Matrix.IsStrictlyRowDiagDominant.linfty_opNorm_jacobiMatrix_eq`, `Matrix.IsStrictlyRowDiagDominant.linfty_opNorm_gaussSeidelMatrix_le`, `Matrix.IsStrictlyRowDiagDominant.linfty_opNorm_gaussSeidelMatrix_lt_one`.
- `Matrix.det_sorMatrix`, `Matrix.nnnorm_sub_one_le_spectralRadius_sorMatrix`, `Matrix.mem_Ioo_zero_two_of_spectralRadius_sorMatrix_lt_one`, `Matrix.IsHermitian.stein_lyapunov_splittingIterMatrix`, `Matrix.IsHermitian.posDef_iff_spectralRadius_splittingIterMatrix_lt_one`, `Matrix.IsHermitian.spectralRadius_sorMatrix_lt_one_iff_posDef`, `Matrix.IsHermitian.spectralRadius_gaussSeidelMatrix_lt_one_iff_posDef`.

**Literature-linked results**

- *theorem, exact match* — Matrix splitting and P-regular splitting predicates together with Richardson, Jacobi, Gauss-Seidel, and SOR iteration matrices. (11 declarations; Varga 2000; Young 1971)
- *theorem, exact match* — Spectral-radius convergence characterization, strict diagonal dominance contraction, Kahan's necessary condition 0 &lt; ω &lt; 2, Stein-Lyapunov identity, and the Ostrowski-Reich theorem for SOR and Gauss-Seidel. (7 declarations; Varga 2000; Young 1971; Berman & Plemmons 1994)

**Sources**: [Varga 2000](https://doi.org/10.1007/978-3-642-05156-2), *Matrix Iterative Analysis*; [Young 1971](https://doi.org/10.1016/c2013-0-11733-3), *Iterative Solution of Large Linear Systems*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*


### Square-Root Covariance Factorization and QR-Based Kalman Filtering Steps

`PaperLib.NumericalAnalysis.LinearAlgebra.SquareRootKalman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SquareRootKalman.lean) · 39 public theorems · 6 definitions · 824 lines

This module develops a rank-agnostic algebraic and QR-existence theory for matrix square roots (`C = L * Lᵀ`) over `ℝ` and the linear-algebraic update primitives of square-root covariance filtering: QR-based covariance extrapolation (`Φ * C * Φᵀ + SigmaMat`), QR-based conventional measurement update (innovation factor, cross-covariance identity, Kalman gain formula, and posterior covariance square root), and the Joseph-form covariance square-root update. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Matrix.IsMatrixSqrt`: predicate `C = L * Lᵀ` expressing that `L` is a real matrix square root of `C`.
- `Matrix.extrapolationSqrtStack`, `Matrix.qrUpperStack`: stacked prediction pre-array `[(L_Cᵀ * Φᵀ); L_Sigmaᵀ]` and zero-padded upper QR output `[R; 0]`.
- `Matrix.correctionSqrtStack`, `Matrix.correctionQrUpper`: block pre-array and block upper-triangular post-array for conventional square-root measurement updates.
- `Matrix.josephSqrtUpdate`: Joseph-form square-root covariance update `(1 - K * H) * L`.

**Main results**

- **Matrix square-root invariants**: `Matrix.isMatrixSqrt_def`, `Matrix.isMatrixSqrt_iff`, `Matrix.isMatrixSqrt_mul_transpose`, `Matrix.IsMatrixSqrt.isSymm`, `Matrix.IsMatrixSqrt.posSemidef`, `Matrix.IsMatrixSqrt.mul_orthogonal`, `Matrix.IsMatrixSqrt.mul_orthogonal_of_transpose_mul`, `Matrix.IsMatrixSqrt.conj`, `Matrix.IsMatrixSqrt.kronecker`, `Matrix.isUnit_of_isMatrixSqrt_transpose`.
- **QR-based covariance extrapolation**: `Matrix.extrapolationSqrtStack_transpose_mul_self`, `Matrix.IsMatrixSqrt.extrapolationSqrtStack_transpose_mul_self`, `Matrix.qrUpperStack_transpose_mul_self`, `Matrix.isMatrixSqrt_of_extrapolation_qr`, `Matrix.exists_extrapolation_qr`.
- **Conventional QR measurement update**: `Matrix.correctionSqrtStack_transpose_mul_self`, `Matrix.correctionQrUpper_transpose_mul_self`, `Matrix.conventional_correction_qr_gram_of_orthogonal`, `Matrix.conventional_correction_qr_blocks`, `Matrix.conventional_correction_qr_kalmanGain`, `Matrix.conventional_correction_qr_posteriorSqrt`, `Matrix.exists_conventional_correction_qr`.
- **Joseph-form square-root update**: `Matrix.isMatrixSqrt_josephSqrtUpdate`.
- **Concrete positive-definite witnesses**: `Matrix.exists_extrapolation_qr_witness`, `Matrix.exists_josephSqrtUpdate_witness`, `Matrix.exists_conventional_correction_qr_witness`.

**Literature-linked results**

- *theorem, exact match* — Rectangular covariance square-root predicate, pre-array stacks for QR covariance extrapolation and measurement updates, and Joseph-form square-root update. (6 declarations; Bierman 1977)
- *theorem, exact match* — Existence and exactness of QR-based covariance time-update extrapolation, conventional QR measurement update (innovation factor, Kalman gain, posterior factor), and Joseph-form preservation. (7 declarations; Bierman 1977)

**Sources**: [Bierman 1977](https://doi.org/10.1016/s0076-5392(08)x6052-7), *Factorization Methods for Discrete Sequential Estimation*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Rectangular Stein Equations: Operators and Spectral Conditioning

`PaperLib.NumericalAnalysis.LinearAlgebra.SteinEquation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SteinEquation/Basic.lean) · 29 public theorems · 3 definitions · 503 lines

This module develops algebraic and spectral foundations for rectangular Stein matrix equations `X - A * X * B = C` and shifted rectangular Stein equations `A * X * B + d • X = C`:

1. **Rectangular Stein and shifted Stein operators**: `Matrix.steinSubMap` (`X ↦ X - A * X * B`) and `Matrix.steinShiftMap` (`X ↦ A * X * B + d • X`), Kronecker vectorization formulas (`1 - Bᵀ ⊗ₖ A` and `Bᵀ ⊗ₖ A + d • (1 ⊗ₖ 1)`), `Matrix.vecLinearEquiv` conjugations, and `(B ⊗ₖ A + d • (1 ⊗ₖ 1)) *ᵥ X.vec = C.vec ↔ A * X * B + d • X = C` when `B.IsSymm`.
2. **Positive definiteness and exact spectral conditioning of `B ⊗ₖ A + d • 1`**: `Matrix.PosSemidef.kronecker_real`, `Matrix.PosSemidef.posDef_kronecker_add_smul_one`, `Matrix.PosSemidef.posDef_kronecker_add_smul_one_kronecker_one`, `Matrix.PosSemidef.bijective_steinShiftMap`, `Matrix.PosSemidef.existsUnique_steinShift`, `Matrix.PosSemidef.steinShiftLinearEquiv`, exact extremal eigenvalues `Matrix.PosSemidef.maxEigenvalue_kronecker`, `Matrix.PosSemidef.minEigenvalue_kronecker`, `Matrix.PosSemidef.maxEigenvalue_kronecker_add_smul_one`, `Matrix.PosSemidef.minEigenvalue_kronecker_add_smul_one`, exact condition number `Matrix.PosSemidef.spectralCond_kronecker_add_smul_one`, upper bound `Matrix.PosSemidef.spectralCond_kronecker_add_smul_one_le`, and exact strict-inequality characterization `Matrix.PosSemidef.spectralCond_kronecker_add_smul_one_lt_iff`.

**Main declarations**

- `Matrix.steinSubMap`, `Matrix.vec_steinSubMap`, `Matrix.conj_vecLinearEquiv_steinSubMap`, `Matrix.steinSubMap_transpose_self`, `Matrix.steinShiftMap`, `Matrix.vec_steinShiftMap`, `Matrix.conj_vecLinearEquiv_steinShiftMap`, `Matrix.vec_steinShiftMap_of_isSymm`, `Matrix.kronecker_add_smul_mulVec_vec_eq_iff`.
- `Matrix.PosSemidef.kronecker_real`, `Matrix.PosSemidef.posDef_kronecker_add_smul_one`, `Matrix.PosSemidef.posDef_kronecker_add_smul_one_kronecker_one`, `Matrix.PosSemidef.bijective_steinShiftMap`, `Matrix.PosSemidef.existsUnique_steinShift`, `Matrix.PosSemidef.steinShiftLinearEquiv`, `Matrix.PosSemidef.maxEigenvalue_kronecker`, `Matrix.PosSemidef.minEigenvalue_kronecker`, `Matrix.IsSymm.maxEigenvalue_add_smul_one`, `Matrix.IsSymm.minEigenvalue_add_smul_one`, `Matrix.PosSemidef.maxEigenvalue_kronecker_add_smul_one`, `Matrix.PosSemidef.minEigenvalue_kronecker_add_smul_one`, `Matrix.PosSemidef.spectralCond_kronecker_add_smul_one`, `Matrix.PosSemidef.spectralCond_kronecker_add_smul_one_le`, `Matrix.PosSemidef.spectralCond_kronecker_add_smul_one_lt_iff`.

**Literature-linked results**

- *theorem, exact match* — Defines the rectangular Stein operator X ↦ X - A X B, the shifted Stein operator X ↦ A X B + d X, and its linear equivalence for positive semidefinite factors. (3 declarations; Horn & Johnson 1991; Simoncini 2016)
- *theorem, exact match* — Proves Kronecker vectorization of rectangular Stein operators, unique solvability and positive definiteness of B ⊗ A + d I, and exact extremal eigenvalue and spectral condition-number formulas. (10 declarations; Horn & Johnson 1991; Simoncini 2016; Kressner & Tobler 2010)

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Simoncini 2016](https://doi.org/10.1137/130912839), *Computational Methods for Linear Matrix Equations*; [Kressner & Tobler 2010](https://doi.org/10.1137/090756843), *Krylov Subspace Methods for Linear Systems with Tensor Product Structure*


### Low-Rank Factored Matrix Algebra and Preconditioned CG Simulation

`PaperLib.NumericalAnalysis.LinearAlgebra.SteinEquation.LowRankPCG` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SteinEquation/LowRankPCG.lean) · 20 public theorems · 17 definitions · 634 lines

Flags: 2 formalization caveats

This module builds on `PaperLib.LinearAlgebra.Matrix.Kronecker` and `PaperLib.NumericalAnalysis.LinearAlgebra.SteinEquation.Basic` to develop:

1. **Low-rank factored matrix algebra**: `PaperLib.Matrix.LowRankFactor` (`(U, V) ↦ U * Vᵀ`), rank bound `PaperLib.Matrix.LowRankFactor.rank_eval_le_card`, factored scaling (`lrScale`), negation (`lrNeg`), block-column addition (`lrSum`), shifted Stein operator multiplication (`lrSteinMult`), cyclic `r₁ × r₂` trace inner product (`lrTraceProd`), and exact evaluation and vectorization identities.
2. **Vector and Low-Rank Preconditioned Conjugate Gradient (`VectorPCG` / `LRPCG`)**: `PaperLib.Matrix.VectorPCGState`, `PaperLib.Matrix.vectorPcgInit`, `PaperLib.Matrix.vectorPcgStep`, `PaperLib.Matrix.vectorPcgIter`, `PaperLib.Matrix.LRPCGState`, `PaperLib.Matrix.lrpcgInit`, `PaperLib.Matrix.lrpcgStep`, `PaperLib.Matrix.lrpcgIter`, branch characterization lemmas, and the exact vectorization simulation theorems `PaperLib.Matrix.lrpcgStep_vec_eq_vectorPcgStep` and `PaperLib.Matrix.lrpcgIter_vec_eq_vectorPcgIter` showing that under any exact truncation operator and compatible low-rank preconditioner, `LRPCG` matches vector `PCG` for `A₁ ⊗ₖ A₂ + s² (1 ⊗ₖ 1)` at every iteration `k : ℕ`.

**Main definitions**

- `PaperLib.Matrix.LowRankFactor`, `PaperLib.Matrix.LowRankFactor.eval`, `PaperLib.Matrix.LowRankFactor.lrScale`, `PaperLib.Matrix.LowRankFactor.lrNeg`, `PaperLib.Matrix.LowRankFactor.lrSum`, `PaperLib.Matrix.LowRankFactor.lrSteinMult`, `PaperLib.Matrix.LowRankFactor.lrTraceProd`.
- `PaperLib.Matrix.VectorPCGState`, `PaperLib.Matrix.vectorPcgInit`, `PaperLib.Matrix.vectorPcgStep`, `PaperLib.Matrix.vectorPcgIter`, `PaperLib.Matrix.LRPCGState`, `PaperLib.Matrix.lrpcgInit`, `PaperLib.Matrix.lrpcgStep`, `PaperLib.Matrix.lrpcgIter`, `PaperLib.Matrix.LRPCGState.toVectorPCGState`.

**Main results**

- `PaperLib.Matrix.LowRankFactor.rank_eval_le_card`, `PaperLib.Matrix.LowRankFactor.eval_lrScale`, `PaperLib.Matrix.LowRankFactor.eval_lrNeg`, `PaperLib.Matrix.LowRankFactor.eval_lrSum`, `PaperLib.Matrix.LowRankFactor.eval_lrSteinMult`, `PaperLib.Matrix.LowRankFactor.vec_eval_lrSteinMult_of_isSymm`, `PaperLib.Matrix.LowRankFactor.lrTraceProd_eq_trace`, `PaperLib.Matrix.LowRankFactor.lrTraceProd_eq_dotProduct_vec`.
- `PaperLib.Matrix.vectorPcgStep_of_r_eq_zero`, `PaperLib.Matrix.vectorPcgStep_of_r_ne_zero`, `PaperLib.Matrix.lrpcgStep_of_lrTraceProd_eq_zero`, `PaperLib.Matrix.lrpcgStep_of_lrTraceProd_ne_zero`, `PaperLib.Matrix.lrpcgStep_vec_eq_vectorPcgStep`, `PaperLib.Matrix.lrpcgIter_vec_eq_vectorPcgIter`.

**Literature-linked results**

- *theorem, exact match* — Defines low-rank factored matrix arithmetic (U, V) ↦ U Vᵀ, cyclic trace inner products, vectorized PCG iterations, and low-rank preconditioned CG iterations for Kronecker/Stein systems. (16 declarations; Kressner & Tobler 2010; Kressner & Tobler 2011; Kressner, Plešinger & Tobler 2013; Simoncini 2016)
- *theorem, exact match* — Proves exact equivalence between low-rank factored PCG and vectorized PCG iterations on Kronecker-structured Stein systems under exact truncation. (9 declarations; Kressner & Tobler 2010; Kressner, Plešinger & Tobler 2013; Simoncini 2016)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Kressner & Tobler 2010](https://doi.org/10.1137/090756843), *Krylov Subspace Methods for Linear Systems with Tensor Product Structure*; [Kressner & Tobler 2011](https://doi.org/10.1137/100799010), *Low-Rank Tensor Krylov Subspace Methods for Parametrized Linear Systems*; [Kressner, Plešinger & Tobler 2013](https://doi.org/10.1002/nla.1919), *A preconditioned low-rank CG method for parameter-dependent Lyapunov matrix equations*; [Simoncini 2016](https://doi.org/10.1137/130912839), *Computational Methods for Linear Matrix Equations*


### Rectangular Stein Equations: Smith Iteration, Squared Smith Doubling, and Cayley / ADI

`PaperLib.NumericalAnalysis.LinearAlgebra.SteinEquation.SmithCayley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SteinEquation/SmithCayley.lean) · 43 public theorems · 6 definitions · 647 lines

Flags: 3 formalization caveats

This module develops iterative solvers and rational Cayley / ADI transformations for rectangular Stein matrix equations `X - A * X * B = C` and continuous-time Sylvester equations `A * X + X * B = C`:

1. **Smith iteration, squared Smith doubling, and rectangular Stein series convergence**: `Matrix.smithIter`, `Matrix.smithPowSeq`, `Matrix.squaredSmithIter`, `Matrix.rectSteinSeries`, closed-form partial sums and residuals, quadratic doubling `squaredSmithIter A B C k = smithIter A B C (2 ^ k - 1)`, convergence and unique solvability under `A.IsSchurStable` and `B.IsSchurStable`, and explicit Frobenius error bounds when `‖A‖ * ‖B‖ < 1`.
2. **Cayley / ADI equivalence between Sylvester and Stein equations**: `Matrix.cayley_sylvester_identity`, `Matrix.cayleyLeft`, `Matrix.cayleyRight`, `Matrix.sylvester_iff_steinSubMap_cayley`, `Matrix.PosDef.isUnit_smul_one_add`, `Matrix.PosDef.isSchurStable_cayleyLeft`, `Matrix.PosDef.isSchurStable_cayleyRight`, and `Matrix.PosDef.existsUnique_sylvester_via_cayley`.

**Main declarations**

- `Matrix.smithIter`, `Matrix.smithIter_eq_sum`, `Matrix.steinSubMap_smithIter`, `Matrix.smithPowSeq`, `Matrix.smithPowSeq_eq_pow`, `Matrix.squaredSmithIter`, `Matrix.squaredSmithIter_succ_smithPowSeq`, `Matrix.squaredSmithIter_eq_sum`, `Matrix.squaredSmithIter_eq_smithIter`, `Matrix.steinSubMap_squaredSmithIter`, `Matrix.rectSteinSeries`, `Matrix.IsSchurStable.summable_rectSteinSeries`, `Matrix.IsSchurStable.hasSum_rectSteinSeries`, `Matrix.IsSchurStable.steinSubMap_rectSteinSeries`, `Matrix.IsSchurStable.eq_rectSteinSeries_of_steinSubMap_eq`, `Matrix.IsSchurStable.existsUnique_steinSubMap`, `Matrix.IsSchurStable.tendsto_smithIter`, `Matrix.IsSchurStable.tendsto_squaredSmithIter`, `Matrix.summable_rectSteinSeries_of_norm_mul_lt`, `Matrix.steinSubMap_rectSteinSeries_of_norm_mul_lt`, `Matrix.existsUnique_steinSubMap_of_norm_mul_lt`, `Matrix.tendsto_smithIter_of_norm_mul_lt`, `Matrix.tendsto_squaredSmithIter_of_norm_mul_lt`, `Matrix.frobenius_norm_smithIter_sub_rectSteinSeries_le`, `Matrix.frobenius_norm_squaredSmithIter_sub_rectSteinSeries_le`.
- `Matrix.cayley_sylvester_identity`, `Matrix.cayleyLeft`, `Matrix.cayleyRight`, `Matrix.sylvester_iff_steinSubMap_cayley`, `Matrix.PosDef.isUnit_smul_one_add`, `Matrix.PosDef.isSchurStable_cayleyLeft`, `Matrix.PosDef.isSchurStable_cayleyRight`, `Matrix.PosDef.existsUnique_sylvester_via_cayley`.

**Literature-linked results**

- *theorem, exact match* — Defines Smith iteration, squared Smith doubling, the rectangular Stein power series, and Cayley/ADI rational matrix transforms. (6 declarations; Smith 1968; Zhou, Lam & Duan 2009; Penzl 1999; Wachspress 1988)
- *theorem, exact match* — Proves quadratic doubling of squared Smith iteration, convergence and Frobenius error bounds for Schur-stable rectangular Stein equations, and Cayley/ADI reduction of Sylvester equations. (14 declarations; Smith 1968; Zhou, Lam & Duan 2009; Wachspress 1988; Simoncini 2016)

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Wachspress 2013](https://doi.org/10.1007/978-1-4614-5122-8), *The ADI Model Problem*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Smith 1968](https://doi.org/10.1137/0116017), *Matrix Equation XA + BX = C*; [Zhou, Lam & Duan 2009](https://doi.org/10.1016/j.aml.2009.01.012), *On Smith-type iterative algorithms for the Stein matrix equation*; [Penzl 1999](https://doi.org/10.1137/s1064827598347666), *A Cyclic Low-Rank Smith Method for Large Sparse Lyapunov Equations*; [Wachspress 1988](https://doi.org/10.1016/0893-9659(88)90183-8), *Iterative solution of the Lyapunov matrix equation*; [Simoncini 2016](https://doi.org/10.1137/130912839), *Computational Methods for Linear Matrix Equations*


### Subsampled Randomized Fourier and Hartley Oblivious Subspace Embeddings

`PaperLib.NumericalAnalysis.LinearAlgebra.SubsampledFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SubsampledFourier.lean) · 49 public theorems · 9 definitions · 989 lines

Structured oblivious subspace embeddings from bounded-coherence unitary and orthogonal transforms over `RCLike` fields (`ℝ` and `ℂ`), following Ailon–Chazelle (2009), Tropp (2011), and Woodruff (2014): `IsBoundedCoherenceUnitary`, flat `dftMatrix` (`c = 1`) and `hartleyMatrix` (`c = 2`) for all `p : ℕ` (`[NeZero p]`), `rademacherDiag`, `uniformRowSketch`, `srftFromUnitary`, `complexSRFT`, `realSRFT`, `srftMeasure`, Rademacher row leverage-score flattening, strict `1 - δ` oblivious subspace embedding bounds (with column-space and polynomial-`δ` corollaries), and `Fin 2` witnesses.

**Main declarations**

- `Matrix.IsBoundedCoherenceUnitary`, `Matrix.hartleyMatrix`, `Matrix.isBoundedCoherenceUnitary_dftMatrix`, `Matrix.isBoundedCoherenceUnitary_hartleyMatrix`
- `Matrix.rademacherDiag`, `Matrix.uniformRowSketch`, `Matrix.srftFromUnitary`, `Matrix.complexSRFT`, `Matrix.realSRFT`, `Matrix.srftMeasure`, `Matrix.instIsProbabilityMeasureSrftMeasure`
- `Matrix.probReal_sqrt_leverageScore_mul_rademacherDiag_ge_le`, `Matrix.probReal_sqrt_leverageScore_mul_rademacherDiag_gt_le`, `Matrix.probReal_exists_leverageScore_mul_rademacherDiag_gt_le`, `Matrix.probReal_srftFromUnitary_isSubspaceEmbedding`, `Matrix.probReal_srftFromUnitary_isSubspaceEmbedding_range`, `Matrix.probReal_realSRFT_isSubspaceEmbedding`, `Matrix.probReal_complexSRFT_isSubspaceEmbedding`, `Matrix.probReal_realSRFT_isSubspaceEmbedding_range`, `Matrix.probReal_complexSRFT_isSubspaceEmbedding_range`, `Matrix.probReal_realSRFT_isSubspaceEmbedding_of_poly_delta`, `Matrix.probReal_complexSRFT_isSubspaceEmbedding_of_poly_delta`
- `Matrix.hartleyMatrix_two_and_dftMatrix_two_witness`, `Matrix.exists_realSRFT_isSubspaceEmbedding_witness_fin_two`, `Matrix.not_isSubspaceEmbedding_top_of_lt_card`, `Matrix.srftMeasure_realSRFT_isSubspaceEmbedding_top_fin_two_one_eq_zero`

**Literature-linked results**

- *theorem, exact match* — Bounded-coherence unitary transform predicate, real Hartley matrix, Rademacher sign diagonal, and complex/real subsampled randomized Fourier/Hartley transform (SRFT) sketching operators. (8 declarations; Tropp 2011; Ailon & Liberty 2013; Woodruff 2014)
- *theorem, exact match* — Flat coherence of DFT and Hartley transforms and high-probability oblivious subspace-embedding guarantees for real and complex SRFT operators. (7 declarations; Tropp 2011; Ailon & Liberty 2013; Woodruff 2014)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Tropp 2011](https://doi.org/10.1142/s1793536911000787), *Improved Analysis of the Subsampled Randomized Hadamard Transform*; [Ailon & Liberty 2013](https://doi.org/10.1145/2483699.2483701), *An Almost Optimal Unrestricted Fast Johnson-Lindenstrauss Transform*; [Woodruff 2014](https://doi.org/10.1561/0400000060), *Sketching as a Tool for Numerical Linear Algebra*


### Oblivious Subspace Embeddings and Sketched Gram Conditioning

`PaperLib.NumericalAnalysis.LinearAlgebra.SubspaceEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SubspaceEmbedding.lean) · 39 public theorems · 1 definitions · 695 lines

This module develops the deterministic linear-algebraic and spectral conditioning theory of $\varepsilon$-subspace embeddings $\Theta \in M_{s \times m}(\mathbb{K})$ on a subspace $Y \le \ell^2(m, \mathbb{K})$ over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$ (`[RCLike 𝕜]`):

1. **Subspace embeddings (`Matrix.IsSubspaceEmbedding`)**: two-sided squared Euclidean distortion bounds $(1 - \varepsilon)\|y\|_2^2 \le \|\Theta y\|_2^2 \le (1 + \varepsilon)\|y\|_2^2$ for $0 \le \varepsilon < 1$ and all $y \in Y$, square-root norm sandwiches, monotonicity in the subspace $Y$ and distortion parameter $\varepsilon$, injectivity on $Y$, and the identity embedding.
2. **Approximate inner-product preservation and bilinear spectral error bounds**: phase-rotated polarization and parallelogram bounds yielding $\|\langle y_1, y_2\rangle - \langle \Theta y_1, \Theta y_2\rangle\| \le \varepsilon \|y_1\|_2 \|y_2\|_2$ uniformly over `ℝ` and `ℂ` (plus the real specialization), and the induced bilinear operator-norm bound $\|A^*(\Theta^* \Theta - I)B\|_{2 \to 2} \le \varepsilon \|A\|_{2 \to 2}\|B\|_{2 \to 2}$ for matrices $A, B$ whose column spaces lie in $Y$.
3. **Sketched Gram conditioning and full-column-rank sketched least squares**: for $Q \in M_{m \times \ell}(\mathbb{K})$ with orthonormal columns ($Q^* Q = I_\ell$) and $\Theta$ an $\varepsilon$-subspace embedding for $\mathrm{range}(Q)$, two-sided quadratic form bounds on the sketched Gram matrix $(\Theta Q)^*(\Theta Q) = Q^* \Theta^* \Theta Q$, positive definiteness and invertibility, the inverse spectral-norm bound $\|((\Theta Q)^*(\Theta Q))^{-1}\|_{2 \to 2} \le (1 - \varepsilon)^{-1}$, injectivity of $(\Theta Q)\mathrm{mulVec}$, closed-form Moore–Penrose pseudoinverse and normal equations, unique vector least-squares characterization, general Frobenius Pythagorean optimality, and sketched Frobenius normal-equation optimality and uniqueness.
4. **Non-vacuity and sharpness witnesses**: concrete `Fin 2` witnesses exhibiting a nontrivial subspace embedding with $0 < \varepsilon < 1$ and a nonzero rank-deficient matrix failing to be a subspace embedding of $\top$ for every $\varepsilon \in \mathbb{R}$.

**Main declarations**

- `Matrix.IsSubspaceEmbedding`, `Matrix.isSubspaceEmbedding_def`, `Matrix.isSubspaceEmbedding_iff`, `Matrix.isSubspaceEmbedding_one`.
- `Matrix.IsSubspaceEmbedding.norm_inner_sub_le`, `Matrix.IsSubspaceEmbedding.abs_inner_sub_le`, `Matrix.IsSubspaceEmbedding.l2_opNorm_conjTranspose_mul_sub_one_mul_le`.
- `Matrix.IsSubspaceEmbedding.sketchedGram_quadratic_bounds`, `Matrix.IsSubspaceEmbedding.posDef_sketchedGram`, `Matrix.IsSubspaceEmbedding.posDef_conjTranspose_mul_sketchedGram`, `Matrix.IsSubspaceEmbedding.isUnit_sketchedGram`, `Matrix.IsSubspaceEmbedding.isUnit_conjTranspose_mul_sketchedGram`, `Matrix.IsSubspaceEmbedding.l2_opNorm_sketchedGram_inv_le`, `Matrix.IsSubspaceEmbedding.l2_opNorm_conjTranspose_mul_sketchedGram_inv_le`, `Matrix.IsSubspaceEmbedding.mulVec_injective_mul`, `Matrix.IsSubspaceEmbedding.pinv_mul_eq`, `Matrix.IsSubspaceEmbedding.pinv_mul_mul_eq_normal`, `Matrix.IsSubspaceEmbedding.isLeastSquaresSol_sketched_iff`, `Matrix.frobenius_norm_mul_sub_sq_eq_pinv`, `Matrix.frobenius_norm_mul_pinv_mul_sub_le`, `Matrix.IsSubspaceEmbedding.frobenius_sketched_leastSquares_le`, `Matrix.IsSubspaceEmbedding.frobenius_sketched_leastSquares_eq_iff`, `Matrix.IsSubspaceEmbedding.frobenius_sketched_leastSquares_normal_eq_iff`, `Matrix.IsSubspaceEmbedding.existsUnique_frobenius_sketched_leastSquares`.
- `Matrix.isSubspaceEmbedding_fin_two_diagonal`, `Matrix.exists_isSubspaceEmbedding_fin_two`, `Matrix.not_isSubspaceEmbedding_fin_two_proj`, `Matrix.exists_not_isSubspaceEmbedding_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Deterministic ε-subspace embedding predicate preserving squared Euclidean norms up to 1 ± ε on a subspace. (1 declaration; Woodruff 2014; Cohen 2016; Martinsson & Tropp 2020)
- *theorem, exact match* — Sketched Gram inverse spectral-norm bound, injectivity preservation, normal-equation equivalence, and (1 ± ε)-approximate optimality of sketched Frobenius least squares. (6 declarations; Woodruff 2014; Cohen 2016)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Woodruff 2014](https://doi.org/10.1561/0400000060), *Sketching as a Tool for Numerical Linear Algebra*; [Cohen 2016](https://doi.org/10.5555/2884435.2884456), *Nearly tight oblivious subspace embeddings by trace inequalities*; [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*


### Matrix Modified Gram–Schmidt QR, Power Iteration, and Orthogonal Subspace Iteration

`PaperLib.NumericalAnalysis.LinearAlgebra.SubspaceIteration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SubspaceIteration.lean) · 45 public theorems · 7 definitions · 1,458 lines

Flags: 1 formalization caveat

Reusable numerical linear algebra infrastructure for constructive Modified Gram–Schmidt (MGS) thin QR factorization, normalized single-vector power iteration, and orthogonal subspace iteration over `RCLike` fields (`ℝ` and `ℂ`) and `ℝ`:

1. **Matrix Modified Gram–Schmidt thin QR (`Matrix.mgsPaddedCol`, `Matrix.mgsColVec`, `Matrix.mgsColRes`, `Matrix.mgsQRQ`, `Matrix.mgsQRR`)**: recursive column orthogonalization via `InnerProductSpace.mgsFinalRes` and `InnerProductSpace.mgsCoeff`, unconditional factorization `W = mgsQRQ W * mgsQRR W` with upper-triangular `mgsQRR W` and nonnegative diagonal entries, exact coincidence with `InnerProductSpace.gramSchmidtNormed`, column orthonormality `(mgsQRQ W)ᴴ * mgsQRQ W = 1`, invertibility of `mgsQRR W`, and column-span / range equality under full column rank (`Function.Injective W.mulVec`), plus exact preservation (`mgsQRQ W = W`, `mgsQRR W = 1`) when `Wᴴ * W = 1`.
2. **Normalized single-vector power iteration (`Matrix.powerIter`)**: ray identity `v^(t) = ‖A^t v₀‖⁻¹ • A^t v₀` whenever `A^t v₀ ≠ 0`, quantitative `(μ_sub / ‖μ i₀‖) ^ t` `sin θ` convergence bound for any matrix admitting an orthonormal eigenbasis with `μ i₀ ≠ 0` and `⟨b i₀, v₀⟩ ≠ 0`, and geometric convergence of both `Real.sin (Submodule.vecAngle 𝕜 v^(t) (b i₀))` and the phase-aligned eigenvector error when `μ_sub < ‖μ i₀‖`.
3. **Orthogonal subspace iteration (`Matrix.subspaceIter`)**: positive definiteness and full column rank preservation under `G = 1 + η • (Xᵀ * X) ^ q`, invariant-subspace preservation and diagonal-eigenvalue fixed-point exactness, one-step Rayleigh trace ascent `(W₀ᵀ * G * W₀).trace ≤ ((subspaceIter G W₀ 1)ᵀ * G * subspaceIter G W₀ 1).trace` for real positive semidefinite `G` with `Function.Injective (G * W₀).mulVec`, and explicit `Fin 2` witnesses for strict ascent, MGS QR, indefinite descent, and non-leading eigenvector stagnation.

**Main declarations**

- `Matrix.mgsPaddedCol`, `Matrix.mgsColVec`, `Matrix.mgsColRes`, `Matrix.mgsQRQ`, `Matrix.mgsQRR`, `Matrix.mgsQR_eq_mul`, `Matrix.isUpperTriangular_mgsQRR`, `Matrix.mgsQRR_diag_nonneg`, `Matrix.mgsColVec_eq_gramSchmidtNormed`, `Matrix.mgsQRR_diag_pos`, `Matrix.isUnit_mgsQRR`, `Matrix.orthonormal_mgsColVec`, `Matrix.conjTranspose_mgsQRQ_mul_self`, `Matrix.mgsQRQ_isUnitaryCols`, `Matrix.mgsQRQ_isOrthonormalCols`, `Matrix.conjTranspose_mgsQRQ_mul_eq_mgsQRR`, `Matrix.span_mgsColVec_eq`, `Matrix.range_mgsQRQ_eq`, `Matrix.mgsQR_self_of_isUnitaryCols`, `Matrix.mgsQRQ_self_of_isOrthonormalCols`.
- `Matrix.powerIter`, `Matrix.powerIter_eq_smul_pow`, `Matrix.powerIter_eq_inv_norm_smul_pow`, `Matrix.norm_powerIter_eq_one`, `Matrix.sin_vecAngle_powerIter_le`, `Matrix.tendsto_sin_vecAngle_powerIter_zero`, `Matrix.tendsto_powerIter_sub_phase_eigenvector_zero`.
- `Matrix.subspaceIter`, `Matrix.posDef_one_add_smul_transpose_mul_self_pow`, `Matrix.IsOrthonormalCols.mulVec_injective_of_posDef`, `Matrix.subspaceIter_isOrthonormalCols`, `Matrix.subspaceIter_one_eq_mul_of_invariant`, `Matrix.subspaceIter_one_eq_self_of_diagonal`, `Matrix.subspaceIter_rayleigh_cauchy_schwarz`, `Matrix.trace_subspaceIter_one_le`, `Matrix.exists_subspaceIter_strict_ascent_and_mgsQR_fin_two`, `Matrix.exists_subspaceIter_indefinite_descent_fin_two`, `Matrix.exists_subspaceIter_trailing_stagnation_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Constructive Modified Gram-Schmidt (MGS) thin QR factors, single-vector normalized power iteration, and orthogonal subspace iteration. (6 declarations; Golub & Van Loan 2013; Saad 2011; Paige, Rozložník & Strakoš 2006)
- *theorem, exact match* — Exact MGS thin QR factorization and column orthonormality, power-iteration ray formula, orthonormality preservation of subspace iteration, and monotone Rayleigh-trace ascent for PSD matrices. (7 declarations; Golub & Van Loan 2013; Saad 2011; Paige, Rozložník & Strakoš 2006)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Saad 2011](https://doi.org/10.1137/1.9781611970739), *Numerical Methods for Large Eigenvalue Problems*; [Paige, Rozložník & Strakoš 2006](https://doi.org/10.1137/050630416), *Modified Gram-Schmidt (MGS), Least Squares, and Backward Stability of MGS-GMRES*


### Null-Space Projectors, Block-Row Pseudoinverses, and Subspace Preconditioning

`PaperLib.NumericalAnalysis.LinearAlgebra.SubspacePreconditioning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SubspacePreconditioning.lean) · 62 public theorems · 2 definitions · 957 lines

This module develops subspace-projection, block-row Moore–Penrose, singular-value interlacing, and Frobenius orthogonal-elimination theory over star-ordered fields and `RCLike` scalar fields:

1. **Null-space projector (`Matrix.nullSpaceProj`) and Euclidean affine projection**: `B.nullSpaceProj = 1 - B.pinv * B` is a Hermitian, idempotent, PSD projector onto `ker B` of rank `|n| - B.rank`, equals `(ker B.toEuclideanLin).starProjection`, and gives the unique closest-point projection onto `{z | B z = d}`.
2. **Row-orthogonal stacked pseudoinverse**: `B * Cᴴ = 0` implies `(fromRows B C).pinv = fromCols B.pinv C.pinv`, projector additivity, and rank additivity.
3. **Block elimination and subspace preconditioning**: unitriangular left factorization relates `fromRows B (C * B.nullSpaceProj)` to `fromRows B C`, yielding unconditional row orthogonality, solution-set equivalence, projector/rank additivity, and consistent minimum-norm decomposition.
4. **Singular-value interlacing & conditioning**: for all `i : ℕ`, `σ_{i + rank(B)}(fromRows B C) ≤ σ_i(C * B.nullSpaceProj) ≤ σ_i(fromRows B C)`, giving non-increase of spectral/Frobenius norms and condition numbers and non-decrease of `minPosSingularValue` when `C * B.nullSpaceProj ≠ 0`.
5. **Frobenius splitting, CPQR step (`Matrix.rowOrthStep`), and Eckart–Young tail bounds**: `‖A‖_F^2 = ‖A B⁺ B‖_F^2 + ‖A P‖_F^2`, exact rank-1 energy drop, greedy max-row contraction, tail lower bound for `B.rank ≤ k`, and a strict-improvement `Fin 2` witness.

**Main declarations**

- `Matrix.nullSpaceProj`, `Matrix.toEuclideanLin_nullSpaceProj_eq_starProjection_ker`, `Matrix.norm_sub_sq_eq_affine_proj`, `Matrix.existsUnique_affine_proj_min_norm`.
- `Matrix.pinv_fromRows_of_mul_conjTranspose_eq_zero`, `Matrix.fromRows_mulVec_eq_iff`, `Matrix.pinv_mul_fromRows_eq_add_nullSpaceProj`, `Matrix.rank_fromRows_eq_add_nullSpaceProj`, `Matrix.pinv_mulVec_fromRows_of_consistent`.
- `Matrix.singularValues_mul_nullSpaceProj_interlaces`, `Matrix.l2_opNorm_div_minPosSingularValue_mul_nullSpaceProj_le`, `Matrix.frobenius_norm_div_minPosSingularValue_mul_nullSpaceProj_le`.
- `Matrix.frobenius_norm_sq_eq_add_nullSpaceProj`, `Matrix.rowOrthStep`, `Matrix.frobenius_norm_sq_rowOrthStep_max_pivot_le`, `Matrix.sum_Ico_sq_singularValues_le_frobenius_norm_mul_nullSpaceProj_sq`, `Matrix.exists_subspacePrecond_strict_improvement_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Orthogonal null-space projector 1 - B⁺ B onto ker B and single-vector orthogonal row-elimination step. (2 declarations; Björck 1996; Censor & Elfving 2002)
- *theorem, exact match* — Idempotence and symmetry of nullSpaceProj, block-row rank additivity and singular-value comparison, Eckart-Young residual comparison, and Frobenius energy reduction of orthogonal row elimination. (7 declarations; Björck 1996; Golub & Van Loan 2013)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Censor & Elfving 2002](https://doi.org/10.1137/s089547980138705x), *Block-Iterative Algorithms with Diagonally Scaled Oblique Projections for the Linear Feasibility Problem*


### Substructured 2-by-2 Block Schwarz Iterations, Nataf–Nier Norm Bounds, and Block LU Equivalence

`PaperLib.NumericalAnalysis.LinearAlgebra.SubstructuredSchwarz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SubstructuredSchwarz.lean) · 107 public theorems · 19 definitions · 1,439 lines

Domain-agnostic algebraic and normed-algebra foundations for substructured $2 \times 2$ block Schwarz methods (parallel, double-sweep, and cross-sweep), submultiplicative algebra-norm convergence estimates in the style of Nataf–Nier (1997), and block LU factorization equivalence.

**Main declarations**

- `Matrix.substructuredSystem`, `Matrix.parallelSchwarzMatrix`, `Matrix.doubleSweepSchwarzOp`, `Matrix.doubleSweepSchwarzMatrix`, `Matrix.crossSweepSchwarzOp`, `Matrix.crossSweepSchwarzMatrix`.
- `Matrix.doubleSweepSchwarzOp_error_step`, `Matrix.parallelSchwarzMatrix_error_step`, `Matrix.crossSweepSchwarzOp_sq`, `Matrix.charpoly_crossSweepSchwarzOp_sq`, `Matrix.spectrum_crossSweepSchwarzOp_sq`, `Matrix.charpoly_crossSweepSchwarzMatrix_sq`, `Matrix.spectrum_crossSweepSchwarzMatrix_sq`.
- `Matrix.one_sub_mul_geom_sum_eq_one_of_pow_eq_zero`, `Matrix.geom_sum_mul_one_sub_eq_one_of_pow_eq_zero`, `Matrix.isUnit_one_sub_of_nilpotent_pow`, `Matrix.inv_one_sub_eq_geom_sum_of_pow_eq_zero`, `Matrix.doubleSweepSchwarzOp_eq_zero_of_zero`, `Matrix.parallelSchwarzMatrix_pow_two_mul_eq_zero`, `Matrix.parallelSchwarzMatrix_pow_eq_zero`, `Matrix.doubleSweepSchwarzOp_twoSubdomain`, `Matrix.parallelSchwarzMatrix_twoSubdomain_sq`.
- `Matrix.IsBlockSchwarzQuadruple`, `Matrix.schwarzBlockA`, `Matrix.schwarzBlockB`, `Matrix.schwarzBlockC`, `Matrix.schwarzBlockD`, `Matrix.isBlockSchwarzQuadruple_fromBlocks`, `Matrix.schwarzBlock_sum_eq_parallelSchwarzMatrix`.
- `Matrix.nn97GeomSum`, `Matrix.nn97Rho`, `Matrix.nn97Const`, `Matrix.nn97Const_eq_div`, `Matrix.norm_doubleSweep_le_nn97Rho`, `Matrix.norm_doubleSweep_pow_le_nn97Rho_pow`, `Matrix.norm_doubleSweep_pow_le_nn97`, `Matrix.norm_parallelSchwarz_pow_le_nat`, `Matrix.norm_parallelSchwarz_pow_le_zpow`, `Matrix.parallelSchwarz_pow_eq_zero_of_nn97Rho_eq_zero`.
- `Matrix.IsProdBlockLowerTriangular`, `Matrix.IsProdBlockUpperTriangular`, `Matrix.IsUnitProdBlockUpperTriangular`, `Matrix.IsBlockLU`, `Matrix.IsBlockLU.solve_eq`, `Matrix.IsBlockLU.unique_of_isUnit_left`, `Matrix.IsBlockLU.unique_of_isUnit`, `Matrix.IsBlockLU.perm_solve_eq`.
- `Matrix.exists_substructuredSchwarz_witness_fin_two`, `Matrix.exists_unique_isBlockLU_witness_fin_two`, `Matrix.exists_not_nilpotent_parallelSchwarz_fin_two`, `Matrix.exists_nn97Rho_ge_one_not_contractive_fin_two`, `Matrix.exists_nonunique_isBlockLU_without_unit_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Substructured 2×2 parallel, double-sweep, and cross-sweep Schwarz iteration matrices, Nataf-Nier geometric-series convergence constants, and product block LU predicate. (9 declarations; Nataf & Nier 1997)
- *theorem, exact match* — Nataf-Nier submultiplicative norm convergence bounds for double-sweep block Schwarz iterations together with exactness and uniqueness of block LU factorizations. (5 declarations; Nataf & Nier 1997; Golub & Van Loan 2013)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Nataf & Nier 1997](https://doi.org/10.1007/s002110050243), *Convergence rate of some domain decomposition methods for overlapping and nonoverlapping subdomains*


### Additive Sylvester Operators, Accretive Algebra, and Dissipative Solvability

`PaperLib.NumericalAnalysis.LinearAlgebra.Sylvester` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Sylvester.lean) · 49 public theorems · 3 definitions · 679 lines

This module builds on `PaperLib.LinearAlgebra.Matrix.Kronecker` and `PaperLib.Analysis.Matrix.NumericalRange` to develop the Fredholm theory of the additive Sylvester operator $X \mapsto L X + X R^\top$ and unique solvability under accretivity hypotheses:

1. **Additive Sylvester linear operator**: `Matrix.sylvesterAddLinearMap` sending $X \mapsto L X + X R^\top$, its bridge to `Matrix.sylvesterMap`, its column-stacking vectorization identity via `Matrix.kroneckerSum`, and a 5-way Fredholm `List.TFAE` over any field $K$.
2. **Algebraic and Kronecker API for accretive matrices**: reusing the canonical `Matrix.IsAccretive` and `Matrix.IsStrictlyAccretive` predicates from `PaperLib.Analysis.Matrix.NumericalRange`, we provide real dot-product characterizations, cone/transposition/sum closure, implicit time-stepping shift bridges ($I - c A$ and $I + c A$), `Matrix.PosDef`/`Matrix.PosSemidef` bridges, injectivity and unique linear-system solvability, and Kronecker product and Kronecker sum preservation.
3. **Frobenius energy identity and accretive Sylvester solvability**: the Frobenius energy decomposition for $X \mapsto L X + X R^\top$, injectivity/bijectivity/unique solvability and bundled linear equivalences when one factor is strictly accretive and the other is accretive, symmetric `PosDef`/`PosSemidef` corollaries, and the implicit Euler / BDF dissipative Sylvester corollary.
4. **Concrete `[Nontrivial]` witnesses on `Fin 2`**: explicit positive unique-solvability witness with closed-form solution $X = \frac{1}{3} F$ for $L = 2 I$, $R = I$, and negative sharpness witnesses for $L = I$, $R = -I$.

**Main declarations**

- `Matrix.sylvesterAddLinearMap`, `Matrix.sylvesterAddLinearMap_def`, `Matrix.sylvesterAddLinearMap_apply`, `Matrix.sylvesterAddLinearMap_eq_sylvesterMap`, `Matrix.vec_sylvesterAddLinearMap`, `Matrix.conj_vecLinearEquiv_sylvesterAddLinearMap`, `Matrix.sylvesterAddLinearMap_bijective_tfae`: additive Sylvester operator, Kronecker-sum vectorization, and 5-way Fredholm equivalence over fields.
- `Matrix.isAccretive_real_iff_dotProduct`, `Matrix.isStrictlyAccretive_real_iff_dotProduct`, `Matrix.isAccretive_zero`, `Matrix.isAccretive_one`, `Matrix.isStrictlyAccretive_one`, `Matrix.IsAccretive.add`, `Matrix.IsAccretive.smul`, `Matrix.IsStrictlyAccretive.add_isAccretive`, `Matrix.IsAccretive.add_isStrictlyAccretive`, `Matrix.IsStrictlyAccretive.smul`, `Matrix.IsAccretive.transpose`, `Matrix.IsStrictlyAccretive.transpose`, `Matrix.IsAccretive.sum`, `Matrix.isStrictlyAccretive_one_sub_smul`, `Matrix.isStrictlyAccretive_one_add_smul`, `Matrix.PosDef.isStrictlyAccretive`, `Matrix.PosSemidef.isAccretive`, `Matrix.IsStrictlyAccretive.mulVec_injective`, `Matrix.IsStrictlyAccretive.existsUnique_mulVec`, `Matrix.isAccretive_kronecker_one`, `Matrix.isAccretive_one_kronecker`, `Matrix.isStrictlyAccretive_kronecker_one`, `Matrix.isStrictlyAccretive_one_kronecker`, `Matrix.isStrictlyAccretive_kroneckerSum_of_left`, `Matrix.isStrictlyAccretive_kroneckerSum_of_right`: algebraic, `PosDef`, invertibility, and Kronecker calculus for accretive matrices.
- `Matrix.sum_mul_sylvesterAddLinearMap`, `Matrix.sylvesterAddLinearMap_injective_of_isStrictlyAccretive_left`, `Matrix.sylvesterAddLinearMap_bijective_of_isStrictlyAccretive_left`, `Matrix.existsUnique_sylvesterAdd_of_isStrictlyAccretive_left`, `Matrix.sylvesterAddLinearMap_injective_of_isStrictlyAccretive_right`, `Matrix.sylvesterAddLinearMap_bijective_of_isStrictlyAccretive_right`, `Matrix.existsUnique_sylvesterAdd_of_isStrictlyAccretive_right`, `Matrix.sylvesterAddEquivOfIsStrictlyAccretiveLeft`, `Matrix.sylvesterAddEquivOfIsStrictlyAccretiveRight`, `Matrix.existsUnique_sylvesterAdd_of_posDef_left`, `Matrix.existsUnique_sylvesterAdd_of_posDef_right`, `Matrix.existsUnique_sylvesterAdd_one_sub_smul`: Frobenius energy identity and accretive, positive-definite, and implicit dissipative Sylvester solvability.
- `Matrix.existsUnique_sylvesterAdd_two_one_fin_two`, `Matrix.not_injective_sylvesterAddLinearMap_one_neg_one_fin_two`, `Matrix.not_isAccretive_neg_one_fin_two`, `Matrix.exists_sylvesterAdd_fin_two_witnesses`: positive and negative witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Additive Sylvester linear operator X ↦ L X + X Rᵀ and linear equivalences induced by strict left or right accretivity. (3 declarations; Simoncini 2016; Horn & Johnson 1985)
- *theorem, exact match* — Kronecker-sum vectorization identity, Fredholm TFAE bijectivity, strict accretivity of Kronecker sums, and unique solvability of dissipative/SPD additive Sylvester equations. (7 declarations; Simoncini 2016; Bhatia 1997; Horn & Johnson 1985)

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Simoncini 2016](https://doi.org/10.1137/130912839), *Computational Methods for Linear Matrix Equations*


### Diagonal Dominance, Transpose Duality, and Hermitian Convergence for Symmetric Gauss–Seidel

`PaperLib.NumericalAnalysis.LinearAlgebra.SymmetricGaussSeidel.DiagDominance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SymmetricGaussSeidel/DiagDominance.lean) · 38 public theorems · 0 definitions · 715 lines

This module establishes operator-norm and spectral-radius convergence theorems for forward, backward, and symmetric Gauss–Seidel iterations:

1. **Strict row diagonal dominance contraction**: `Matrix.IsStrictlyRowDiagDominant.linfty_opNorm_backwardGaussSeidelMatrix_le`, `Matrix.IsStrictlyRowDiagDominant.linfty_opNorm_symmetricGaussSeidelMatrix_le`, and global complex/real convergence of GS, BGS, and SGS sweeps.
2. **Transpose `charpoly` duality and strict column diagonal dominance**: `Matrix.charpoly_backwardGaussSeidelMatrix_transpose`, `Matrix.charpoly_gaussSeidelMatrix_transpose`, `Matrix.charpoly_symmetricGaussSeidelMatrix_transpose`, transferring `ρ < 1` and global sweep convergence to strictly column diagonally dominant matrices.
3. **Dimension-2 coincidence, Hermitian `P`-regularity, and `Fin 3` witnesses**: `Matrix.charpoly_symmetricGaussSeidelMatrix_fin_two`, `Matrix.IsHermitian.isPRegularSplitting_symmetricGaussSeidel`, `Matrix.IsHermitian.spectralRadius_symmetricGaussSeidelMatrix_lt_one_of_posDef`, positive `Fin 3` tridiagonal witness, and `Fin 3` sharpness counterexample refuting `ρ(G_SGS) ≤ ρ(G_GS)`.

**Main declarations**

- `Matrix.IsStrictlyRowDiagDominant.linfty_opNorm_backwardGaussSeidelMatrix_le`, `Matrix.IsStrictlyRowDiagDominant.linfty_opNorm_backwardGaussSeidelMatrix_lt_one`, `Matrix.IsStrictlyRowDiagDominant.linfty_opNorm_symmetricGaussSeidelMatrix_le`, `Matrix.IsStrictlyRowDiagDominant.linfty_opNorm_symmetricGaussSeidelMatrix_lt_one`, `Matrix.IsStrictlyRowDiagDominant.spectralRadius_gaussSeidelMatrix_lt_one`, `Matrix.IsStrictlyRowDiagDominant.spectralRadius_backwardGaussSeidelMatrix_lt_one`, `Matrix.IsStrictlyRowDiagDominant.spectralRadius_symmetricGaussSeidelMatrix_lt_one`, `Matrix.IsStrictlyRowDiagDominant.spectralRadius_ofReal_gaussSeidel_lt_one`, `Matrix.IsStrictlyRowDiagDominant.spectralRadius_ofReal_backwardGaussSeidel_lt_one`, `Matrix.IsStrictlyRowDiagDominant.spectralRadius_ofReal_sgs_lt_one`, `Matrix.IsStrictlyRowDiagDominant.tendsto_forwardGaussSeidelStep`, `Matrix.IsStrictlyRowDiagDominant.tendsto_forwardGaussSeidelStep_real`, `Matrix.IsStrictlyRowDiagDominant.tendsto_backwardGaussSeidelStep`, `Matrix.IsStrictlyRowDiagDominant.tendsto_backwardGaussSeidelStep_real`, `Matrix.IsStrictlyRowDiagDominant.tendsto_symmetricGaussSeidelStep`, `Matrix.IsStrictlyRowDiagDominant.tendsto_symmetricGaussSeidelStep_real`.
- `Matrix.charpoly_backwardGaussSeidelMatrix_transpose`, `Matrix.charpoly_gaussSeidelMatrix_transpose`, `Matrix.charpoly_symmetricGaussSeidelMatrix_transpose`, `Matrix.IsStrictlyColDiagDominant.spectralRadius_gaussSeidelMatrix_lt_one`, `Matrix.IsStrictlyColDiagDominant.spectralRadius_backwardGaussSeidelMatrix_lt_one`, `Matrix.IsStrictlyColDiagDominant.spectralRadius_symmetricGaussSeidelMatrix_lt_one`, `Matrix.IsStrictlyColDiagDominant.spectralRadius_ofReal_gaussSeidel_lt_one`, `Matrix.IsStrictlyColDiagDominant.spectralRadius_ofReal_backwardGaussSeidel_lt_one`, `Matrix.IsStrictlyColDiagDominant.spectralRadius_ofReal_sgs_lt_one`, `Matrix.IsStrictlyColDiagDominant.tendsto_forwardGaussSeidelStep`, `Matrix.IsStrictlyColDiagDominant.tendsto_forwardGaussSeidelStep_real`, `Matrix.IsStrictlyColDiagDominant.tendsto_backwardGaussSeidelStep`, `Matrix.IsStrictlyColDiagDominant.tendsto_backwardGaussSeidelStep_real`, `Matrix.IsStrictlyColDiagDominant.tendsto_symmetricGaussSeidelStep`, `Matrix.IsStrictlyColDiagDominant.tendsto_symmetricGaussSeidelStep_real`.
- `Matrix.charpoly_symmetricGaussSeidelMatrix_fin_two`, `Matrix.spectralRadius_symmetricGaussSeidelMatrix_fin_two`, `Matrix.spectralRadius_ofReal_symmetricGaussSeidelMatrix_fin_two`, `Matrix.IsHermitian.isPRegularSplitting_symmetricGaussSeidel`, `Matrix.IsHermitian.spectralRadius_symmetricGaussSeidelMatrix_lt_one_of_posDef`.
- `Matrix.isStrictlyDiagDominant_and_posDef_sgs_threeByThree`, `Matrix.isStrictlyDiagDominant_gaussSeidel_lt_sgs_threeByThree`.

**Literature-linked results**

- *theorem, exact match* — Proves ℓ_∞ contraction and spectral-radius convergence of forward, backward, and symmetric Gauss–Seidel for strictly row/column diagonally dominant and Hermitian positive definite matrices, plus a 3×3 sharpness witness. (12 declarations; Varga 2000; Saad 2003; Varga 1976; Moré 1972)

**Sources**: [Varga 2000](https://doi.org/10.1007/978-3-642-05156-2), *Matrix Iterative Analysis*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Young 1971](https://doi.org/10.1016/c2013-0-11733-3), *Iterative Solution of Large Linear Systems*; [Varga 1976](https://doi.org/10.1016/0024-3795(76)90037-9), *On recurring theorems on diagonal dominance*; [Moré 1972](https://doi.org/10.1137/0709035), *Nonlinear Generalizations of Matrix Diagonal Dominance with Application to Gauss–Seidel Iterations*


### Norm-to-Spectral-Radius Bridges and Real/Complex Convergence Equivalences

`PaperLib.NumericalAnalysis.LinearAlgebra.SymmetricGaussSeidel.NormBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SymmetricGaussSeidel/NormBridge.lean) · 15 public theorems · 0 definitions · 540 lines

This module establishes finite-dimensional operator-norm, matrix-norm, and vector-norm bridges to `spectralRadius ℂ` and global convergence of linear stationary and affine fixed-point iterations extending `PaperLib.NumericalAnalysis.LinearAlgebra.Splitting`:

1. **Concrete operator and Frobenius norm bridges**: `Matrix.spectralRadius_lt_one_of_linfty_opNorm_lt_one`, `Matrix.linfty_opNorm_map_ofReal`, `Matrix.spectralRadius_map_ofReal_lt_one_of_linfty_opNorm_lt_one`, `Matrix.forall_tendsto_pow_mulVec_atTop_nhds_zero_of_linfty_opNorm_lt_one`, `Matrix.spectralRadius_lt_one_of_l2_opNorm_lt_one`, `Matrix.spectralRadius_lt_one_of_frobenius_norm_lt_one`, plus nilpotent/trace spectral criteria `Matrix.spectralRadius_eq_zero_of_pow_eq_zero` and `Matrix.pos_spectralRadius_of_trace_ne_zero`.
2. **Real Oldenburger and affine fixed-point equivalences**: `Matrix.forall_tendsto_pow_mulVec_atTop_nhds_zero_iff_spectralRadius_lt_one_real`, `Matrix.forall_tendsto_splittingStep_iterate_iff_spectralRadius_lt_one_real`, `Matrix.forall_tendsto_affine_iterate_iff_spectralRadius_lt_one`, and `Matrix.forall_tendsto_affine_iterate_iff_spectralRadius_lt_one_real`.
3. **General consistent matrix norms and compatible vector norms**: `Matrix.spectralRadius_map_ofReal_lt_one_of_submultiplicative_norm`, `Matrix.spectralRadius_map_ofReal_lt_one_of_compatible_vector_norm`, and the `2 × 2` diagonally weighted `ℓ_∞` witness `Matrix.spectralRadius_weighted_linfty_norm_witness`.

**Main declarations**

- `Matrix.spectralRadius_lt_one_of_linfty_opNorm_lt_one`, `Matrix.linfty_opNorm_map_ofReal`, `Matrix.spectralRadius_map_ofReal_lt_one_of_linfty_opNorm_lt_one`, `Matrix.forall_tendsto_pow_mulVec_atTop_nhds_zero_of_linfty_opNorm_lt_one`, `Matrix.forall_tendsto_pow_mulVec_atTop_nhds_zero_iff_spectralRadius_lt_one_real`, `Matrix.forall_tendsto_splittingStep_iterate_iff_spectralRadius_lt_one_real`, `Matrix.forall_tendsto_affine_iterate_iff_spectralRadius_lt_one`, `Matrix.forall_tendsto_affine_iterate_iff_spectralRadius_lt_one_real`, `Matrix.spectralRadius_lt_one_of_l2_opNorm_lt_one`, `Matrix.spectralRadius_lt_one_of_frobenius_norm_lt_one`, `Matrix.spectralRadius_eq_zero_of_pow_eq_zero`, `Matrix.pos_spectralRadius_of_trace_ne_zero`.
- `Matrix.spectralRadius_map_ofReal_lt_one_of_submultiplicative_norm`, `Matrix.spectralRadius_map_ofReal_lt_one_of_compatible_vector_norm`, `Matrix.spectralRadius_weighted_linfty_norm_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves operator-norm, Frobenius-norm, and general consistent matrix-norm bridges to ρ(M) &lt; 1, Oldenburger's matrix-power convergence theorem, and affine stationary-iteration convergence equivalences. (10 declarations; Oldenburger 1940; Varga 2000; Horn & Johnson 2012)

**Sources**: [Varga 2000](https://doi.org/10.1007/978-3-642-05156-2), *Matrix Iterative Analysis*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Oldenburger 1940](https://doi.org/10.1215/s0012-7094-40-00627-5), *Infinite powers of matrices and characteristic roots*


### Symmetric Gauss–Seidel Splittings, Component Sweeps, and Algebraic Bridges

`PaperLib.NumericalAnalysis.LinearAlgebra.SymmetricGaussSeidel.Sweeps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SymmetricGaussSeidel/Sweeps.lean) · 31 public theorems · 6 definitions · 460 lines

Flags: 4 formalization caveats

This module develops backward and symmetric Gauss–Seidel (BGS and SGS) splittings and component-wise updates on top of `Matrix.backwardGaussSeidelMatrix` (`PaperLib.NumericalAnalysis.LinearAlgebra.LocalMultigrid`) and `Matrix.gaussSeidelMatrix` (`PaperLib.NumericalAnalysis.LinearAlgebra.Splitting`):

1. **Matrix splittings and composite preconditioner identities**: `Matrix.backwardGaussSeidelMatrix_eq_splittingIterMatrix`, `Matrix.symmetricGaussSeidelMatrix`, `Matrix.sgsM`, `Matrix.sgsN`, determinant and inverse identities `Matrix.sgsM_inv_eq` and `Matrix.sgsM_inv_mulVec`, bridges to `Matrix.symmGaussSeidelPrecond` and `Matrix.symmGaussSeidelErrorMatrix`, and step composition `Matrix.splittingStep_symmetricGaussSeidel_eq_comp`.
2. **Component-wise sweeps and equivalence with matrix splittings**: `Matrix.forwardGaussSeidelStep`, `Matrix.backwardGaussSeidelStep`, and `Matrix.symmetricGaussSeidelStep` via well-founded recursion on `[LinearOrder I]`, together with exact equivalence to stationary splitting steps when all diagonal entries are nonzero.

**Main declarations**

- `Matrix.backwardGaussSeidelMatrix_eq_splittingIterMatrix`, `Matrix.backwardGaussSeidelMatrix_zero`, `Matrix.isMatrixSplitting_backwardGaussSeidel`, `Matrix.symmetricGaussSeidelMatrix`, `Matrix.symmetricGaussSeidelMatrix_def`, `Matrix.symmetricGaussSeidelMatrix_eq_mul_inv`, `Matrix.symmetricGaussSeidelMatrix_zero`, `Matrix.sgsM`, `Matrix.sgsM_def`, `Matrix.sgsM_zero`, `Matrix.sgsN`, `Matrix.sgsN_def`, `Matrix.sgsN_zero`, `Matrix.det_diagPart_sub_strictLowerNegPart`, `Matrix.det_diagPart_sub_strictUpperNegPart`, `Matrix.sgsM_inv_eq`, `Matrix.sgsM_inv_eq_symmGaussSeidelPrecond`, `Matrix.sgsM_inv_mul_sgsN`, `Matrix.sgsM_inv_mulVec`, `Matrix.splittingStep_symmetricGaussSeidel_eq_comp`, `Matrix.isMatrixSplitting_symmetricGaussSeidel`, `Matrix.splittingIterMatrix_symmetricGaussSeidel`, `Matrix.symmetricGaussSeidelMatrix_eq_symmGaussSeidelErrorMatrix_of_isUnit`, `Matrix.symmetricGaussSeidelMatrix_eq_symmGaussSeidelErrorMatrix`.
- `Matrix.forwardGaussSeidelStep`, `Matrix.forwardGaussSeidelStep_apply`, `Matrix.forwardGaussSeidelStep_zero_zero`, `Matrix.backwardGaussSeidelStep`, `Matrix.backwardGaussSeidelStep_apply`, `Matrix.backwardGaussSeidelStep_zero_zero`, `Matrix.symmetricGaussSeidelStep`, `Matrix.symmetricGaussSeidelStep_def`, `Matrix.symmetricGaussSeidelStep_apply`, `Matrix.symmetricGaussSeidelStep_zero_zero`, `Matrix.forwardGaussSeidelStep_eq_splittingStep`, `Matrix.backwardGaussSeidelStep_eq_splittingStep`, `Matrix.symmetricGaussSeidelStep_eq_splittingStep`.

**Literature-linked results**

- *theorem, exact match* — Defines the symmetric Gauss–Seidel splitting (sgsM, sgsN), iteration matrix, and well-founded component-wise forward, backward, and symmetric Gauss–Seidel sweeps. (6 declarations; Saad 2003; Varga 2000; Young 1971)
- *theorem, exact match* — Proves exact algebraic equivalence between component-wise forward/backward/symmetric Gauss–Seidel sweeps and their corresponding stationary matrix splittings. (10 declarations; Saad 2003; Varga 2000)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Varga 2000](https://doi.org/10.1007/978-3-642-05156-2), *Matrix Iterative Analysis*; [Young 1971](https://doi.org/10.1016/c2013-0-11733-3), *Iterative Solution of Large Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*


### Symmetric Matrix Least Squares, Diagonal Lyapunov Formula, and Multi-Secant Conditions

`PaperLib.NumericalAnalysis.LinearAlgebra.SymmetricLeastSquares` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SymmetricLeastSquares.lean) · 15 public theorems · 1 definitions · 647 lines

Algebraic, variational, and spectral theory for symmetric-constrained Frobenius matrix least squares, the diagonal Hadamard formula for `Matrix.lyapunovSolve`, the Yasuda–Hirai spectral enclosure, and Schnabel's multi-secant characterizations over arbitrary finite index sets, built on `PaperLib.Analysis.Matrix.ContinuousLyapunov` and `PaperLib.NumericalAnalysis.LinearAlgebra.UnitaryProcrustes`:

1. **Diagonal Hadamard formula for continuous-time Lyapunov equations**:
- Entrywise characterization `Matrix.diagonal_lyapunov_iff` and `Matrix.lyapunovSolve_diagonal_apply` for `Matrix.lyapunovSolve (diagonal d) F`.
2. **Symmetric-constrained Frobenius least squares**:
- The symmetric least-squares operator `Matrix.symmFrobeniusLeastSquares`, symmetric trace expansion, equivalence between normal-equation symmetrized stationarity and the Gram Lyapunov equation, symmetric Pythagorean splitting, and unique global symmetric optimality.
3. **Yasuda–Hirai spectral enclosure and Schnabel multi-secant characterizations**:
- Generalized Rayleigh quotient identity for symmetric Lyapunov eigenpairs, positive-definiteness preservation, similarity of `M⁻¹ * W` to `(CFC.sqrt M)⁻¹ * W * (CFC.sqrt M)⁻¹`, the Yasuda–Hirai spectral interval enclosure for ordered eigenvalues, Schnabel's necessary and sufficient conditions for symmetric and positive-definite multi-secant interpolation `Y = A * S`.

**Main declarations**

- Diagonal Lyapunov formula: `Matrix.diagonal_lyapunov_iff`, `Matrix.lyapunovSolve_diagonal_apply`.
- Symmetric Frobenius least squares: `Matrix.symmFrobeniusLeastSquares`, `Matrix.frobenius_norm_sub_mul_sq_eq_trace`, `Matrix.symmPart_gram_mul_sub_eq_zero_iff`, `Matrix.frobenius_norm_sub_mul_sq_eq_add_of_lyapunov`, `Matrix.isStrictMin_symmFrobeniusLeastSquares`.
- Yasuda–Hirai & Schnabel theory: `Matrix.eigenpair_lyapunov_eq_div`, `Matrix.posDef_of_lyapunov_posDef`, `Matrix.spectrum_inv_mul_eq_range_eigenvaluesInc`, `Matrix.eigenvaluesInc_mem_Icc_sInf_sSup_spectrum_inv_mul`, `Matrix.exists_isSymm_mul_eq_iff_isSymm`, `Matrix.exists_posDef_mul_eq_iff_posDef`.

**Literature-linked results**

- *theorem, exact match* — Closed-form symmetric-constrained Frobenius matrix least-squares minimizer via the continuous Lyapunov equation. (1 declaration; Dennis & Schnabel 1996; Bartels & Stewart 1972)
- *theorem, exact match* — Diagonal Hadamard Lyapunov formula, strict global optimality of symmetric Frobenius least squares, spectral enclosure, and Schnabel's symmetric and SPD multi-secant existence criteria. (7 declarations; Dennis & Schnabel 1996; Horn & Johnson 1985)

**Sources**: [Dennis & Schnabel 1996](https://doi.org/10.1137/1.9781611971200), *Numerical Methods for Unconstrained Optimization and Nonlinear Equations*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Bartels & Stewart 1972](https://doi.org/10.1145/361573.361582), *Algorithm 432 [C2]: Solution of the matrix equation AX + XB = C*


### Symmetrized Smoothers, Petrov–Galerkin Two-Grid Spectra, and Matrix Kaczmarz Relaxation

`PaperLib.NumericalAnalysis.LinearAlgebra.SymmetrizedSmoother` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/SymmetrizedSmoother.lean) · 64 public theorems · 5 definitions · 863 lines

Algebraic, Hermitian/positive-definite, spectral, and global-convergence theory for symmetrized relaxation smoothers, pre- and post-smoothed Petrov–Galerkin two-grid operators, and matrix Kaczmarz normal-equation splittings:

1. **Left- and right-symmetrized smoothers (`Matrix.leftSymmSmoother`, `Matrix.rightSymmSmoother`) and Petrov–Galerkin two-grid error propagator (`Matrix.petrovGalerkinTwoGrid`)**:
- Conjugate-transpose symmetries `(leftSymmSmoother A M)ᴴ = leftSymmSmoother Aᴴ M`, `(rightSymmSmoother A M)ᴴ = rightSymmSmoother Aᴴ M`, and duality `leftSymmSmoother A Mᴴ = rightSymmSmoother A M`.
- Over any commutative star-ring, when `M` and `Mᴴ + M - A` are units, explicit inverse formulas, non-Hermitian multiplicative error-propagator factorizations `1 - (leftSymmSmoother A M)⁻¹ * A = (1 - M⁻¹ * A) * (1 - (Mᴴ)⁻¹ * A)` and `1 - (rightSymmSmoother A M)⁻¹ * A = (1 - (Mᴴ)⁻¹ * A) * (1 - M⁻¹ * A)`, coincidence when `M.IsHermitian`, and specialization of `(rightSymmSmoother A (D - L))⁻¹` to the symmetric Gauss–Seidel preconditioner `(D - U)⁻¹ * D * (D - L)⁻¹`.
2. **Hermiticity, completion of squares, positive definiteness, generalized eigenvalue bound, and Gram-orthonormality converse**:
- When `A.IsHermitian`, both symmetrized smoothers are Hermitian and satisfy the completion-of-squares identities `leftSymmSmoother A M - A = (M - A) * (Mᴴ + M - A)⁻¹ * (M - A)ᴴ` and `rightSymmSmoother A M - A = (M - A)ᴴ * (Mᴴ + M - A)⁻¹ * (M - A)` whenever `Mᴴ + M - A` is a unit.
- Over `[RCLike 𝕜]`, `(Mᴴ + M - A).PosDef` yields positive semidefiniteness of `leftSymmSmoother A M - A` and `rightSymmSmoother A M - A`, positive definiteness of both smoothers when `IsUnit M`, the generalized eigenvalue bound `lam ≤ 1` for nonzero generalized eigenvectors `A *ᵥ v = (algebraMap ℝ 𝕜 lam) • (M_sym *ᵥ v)`, and the full Gram-orthonormality converse from `Vᴴ * leftSymmSmoother A M * V = 1` (and its right-symmetrized counterpart).
3. **Cyclic two-grid spectral invariance**:
- Characteristic-polynomial, spectrum, and spectral-radius equality between the pre- and post-smoothed Petrov–Galerkin operator `petrovGalerkinTwoGrid R_op A M P` and the consolidated single-smoother operator `amgErrorPropagation R_op A P * (1 - (leftSymmSmoother A M)⁻¹ * A)`, together with a concrete `Fin 2` → `Fin 1` positive-definite witness.
4. **Matrix Kaczmarz normal-equation splitting (`Matrix.kaczmarzFactor`, `Matrix.kaczmarzPrecond`) and unconditional global convergence**:
- Normal-equation positivity `Matrix.posDef_mul_conjTranspose_self_of_isUnit`, invertibility of `kaczmarzFactor A` and `kaczmarzPrecond A` for nonsingular `A`, valid splitting structure, normal-equation equivalence `Matrix.mul_conjTranspose_self_mulVec_eq_iff`, and exact step intertwining between forward Gauss–Seidel on `(A * Aᴴ) *ᵥ y = b` and Kaczmarz on `A *ᵥ x = b`.
- Similarity `1 - (kaczmarzPrecond A)⁻¹ * A = Aᴴ * gaussSeidelMatrix (A * Aᴴ) * (Aᴴ)⁻¹`, spectrum invariance, unconditional contraction `spectralRadius ℂ (1 - (kaczmarzPrecond A)⁻¹ * A) < 1`, global iterate convergence to `A⁻¹ *ᵥ b` over `ℂ`, and the invertible non-Hermitian zero-diagonal `Fin 2` witness `A = of ![![0, 1], ![2, 0]]` where direct Jacobi and Gauss–Seidel preconditioners are singular yet Kaczmarz converges globally.

**Main declarations**

- `Matrix.leftSymmSmoother`, `Matrix.leftSymmSmoother_def`, `Matrix.conjTranspose_leftSymmSmoother`, `Matrix.rightSymmSmoother`, `Matrix.rightSymmSmoother_def`, `Matrix.conjTranspose_rightSymmSmoother`, `Matrix.leftSymmSmoother_conjTranspose`, `Matrix.petrovGalerkinTwoGrid`, `Matrix.petrovGalerkinTwoGrid_def`.
- `Matrix.isUnit_leftSymmSmoother`, `Matrix.isUnit_rightSymmSmoother`, `Matrix.inv_leftSymmSmoother`, `Matrix.inv_leftSymmSmoother_eq_add_sub`, `Matrix.inv_rightSymmSmoother`, `Matrix.inv_rightSymmSmoother_eq_add_sub`, `Matrix.one_sub_inv_leftSymmSmoother_mul`, `Matrix.one_sub_inv_rightSymmSmoother_mul`, `Matrix.leftSymmSmoother_eq_rightSymmSmoother_of_isHermitian`, `Matrix.IsHermitian.inv_rightSymmSmoother_diagPart_sub_strictLowerNegPart`, `Matrix.inv_rightSymmSmoother_diagPart_sub_strictLowerNegPart`.
- `Matrix.isHermitian_leftSymmSmoother`, `Matrix.isHermitian_rightSymmSmoother`, `Matrix.leftSymmSmoother_sub`, `Matrix.rightSymmSmoother_sub`, `Matrix.posSemidef_leftSymmSmoother_sub`, `Matrix.posSemidef_rightSymmSmoother_sub`, `Matrix.posDef_leftSymmSmoother`, `Matrix.posDef_rightSymmSmoother`, `Matrix.le_one_of_mulVec_eq_smul_leftSymmSmoother`, `Matrix.le_one_of_mulVec_eq_smul_rightSymmSmoother`, `Matrix.posDef_of_conjTranspose_mul_leftSymmSmoother_mul_eq_one`, `Matrix.posDef_of_conjTranspose_mul_rightSymmSmoother_mul_eq_one`.
- `Matrix.charpoly_petrovGalerkinTwoGrid_eq`, `Matrix.spectrum_petrovGalerkinTwoGrid_eq`, `Matrix.spectralRadius_petrovGalerkinTwoGrid_eq`, `Matrix.exists_leftSymmSmoother_petrovGalerkinTwoGrid_fin_two`.
- `Matrix.kaczmarzFactor`, `Matrix.kaczmarzFactor_def`, `Matrix.kaczmarzPrecond`, `Matrix.kaczmarzPrecond_def`, `Matrix.posDef_mul_conjTranspose_self_of_isUnit`, `Matrix.isUnit_kaczmarzFactor`, `Matrix.isUnit_kaczmarzPrecond`, `Matrix.inv_kaczmarzPrecond`, `Matrix.isMatrixSplitting_kaczmarzPrecond`, `Matrix.splittingIterMatrix_kaczmarzPrecond`, `Matrix.splittingStep_kaczmarzPrecond`, `Matrix.mul_conjTranspose_self_mulVec_eq_iff`, `Matrix.conjTranspose_mulVec_splittingStep_kaczmarzFactor`, `Matrix.conjTranspose_mulVec_splittingStep_kaczmarzFactor_eq_splittingStep`, `Matrix.one_sub_inv_kaczmarzPrecond_mul`, `Matrix.spectrum_one_sub_inv_kaczmarzPrecond_mul`, `Matrix.spectralRadius_one_sub_inv_kaczmarzPrecond_mul_lt_one`, `Matrix.tendsto_splittingStep_kaczmarzPrecond_iterate`, `Matrix.kaczmarz_zero_diag_nonHermitian_fin_two`, `Matrix.exists_kaczmarz_zero_diag_nonHermitian_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Left- and right-symmetrized smoothers, pre-/post-smoothed Petrov-Galerkin two-grid operator, and matrix Kaczmarz splitting preconditioner. (5 declarations; Falgout, Vassilevski & Zikatanov 2005; Vassilevski 2008; Saad 2003)
- *theorem, exact match* — Positive definiteness of symmetrized smoothers, characteristic polynomial invariance of Petrov-Galerkin two-grid propagation, and global convergence of matrix Kaczmarz relaxation. (6 declarations; Falgout, Vassilevski & Zikatanov 2005; Vassilevski 2008; Saad 2003)

**Sources**: [Vassilevski 2008](https://doi.org/10.1007/978-0-387-71564-3), *Multilevel Block Factorization Preconditioners*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Falgout, Vassilevski & Zikatanov 2005](https://doi.org/10.1002/nla.437), *On two-grid convergence estimates*


### Tensor QR, Symmetric T-EIG, and T-PSD Factorization

`PaperLib.NumericalAnalysis.LinearAlgebra.TProduct.Decompositions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TProduct/Decompositions.lean) · 41 public theorems · 6 definitions · 1,085 lines

Flags: 1 formalization caveat

QR, symmetric eigendecomposition, positive semidefiniteness, and f-diagonal square-root factorizations for third-order real tensors `X : Fin p → Matrix (Fin m) (Fin n) ℝ` under the Kilmer–Martin T-product (`Matrix.tMul`), established via tube-wise discrete Fourier diagonalization (`Matrix.tFftReal`, `Matrix.tConjSymmLift`) and proven under standard Lean axioms:

1. **Tensor QR and Thin Tensor QR (`Matrix.IsFUpperTrapezoidal`, `Matrix.IsTQR`, `Matrix.IsThinTQR`)**: frontal-slice upper trapezoidality with Fourier characterization `isFUpperTrapezoidal_iff_tFftReal`, full and thin tensor QR existence (`exists_tQR`, `exists_thinTQR`) with real nonnegative Fourier diagonals (strictly positive under full slicewise column rank), and uniqueness (`thinTQR_unique`) for positive-Fourier-diagonal thin T-QR factorizations.
2. **Symmetric Tensor Eigendecomposition, T-PSD Cone, and F-Diagonal Square Root (`Matrix.IsTEig`, `Matrix.IsTPSD`, `Matrix.tSqrtFDiag`)**: existence of ordered real-Fourier symmetric T-EIG factorizations (`exists_tEig_of_isTSymmetric`), four-way `List.TFAE` equivalence (`isTPSD_tfae`) between T-PSD quadratic nonnegativity, slicewise Fourier positive semidefiniteness, nonnegative Fourier eigenvalues, and Gram factorization `Bᵀ * B`, together with the f-diagonal principal square root `tSqrtFDiag` and symmetric T-EIG Cholesky factorization `tEig_cholesky_factorization`.
3. **Concrete `3 × 2 × 2` (`p = 2`) witness**: positive-Fourier-diagonal thin T-QR factorization with nonzero frontal slices (`exists_thinTQR_pos_fourier_diag_fin_three_two`).

**Main declarations**

- `Matrix.IsFUpperTrapezoidal`, `Matrix.isFUpperTrapezoidal_iff_tFftReal`, `Matrix.IsTQR`, `Matrix.IsThinTQR`, `Matrix.exists_tQR`, `Matrix.exists_thinTQR`, `Matrix.thinTQR_unique`.
- `Matrix.IsTEig`, `Matrix.exists_tEig_of_isTSymmetric`, `Matrix.IsTPSD`, `Matrix.isTPSD_tfae`, `Matrix.isTPSD_iff_tFftReal_posSemidef`, `Matrix.isTPSD_iff_exists_tTranspose_tMul`, `Matrix.tSqrtFDiag`, `Matrix.tSqrtFDiag_isFDiagonal`, `Matrix.tSqrtFDiag_isTSymmetric`, `Matrix.tSqrtFDiag_isTPSD`, `Matrix.tSqrtFDiag_tMul_tSqrtFDiag`, `Matrix.tEig_cholesky_factorization`.
- `Matrix.exists_thinTQR_pos_fourier_diag_fin_three_two`.

**Literature-linked results**

- *theorem, exact match* — Defines f-upper-trapezoidal tensors, full and thin T-QR factorizations, symmetric T-EIG decompositions, T-PSD tensors, and the f-diagonal principal square root under the Kilmer–Martin t-product. (6 declarations; Kilmer & Martin 2011; Kilmer, Braman, Hao & Hoover 2013; Kilmer, Horesh, Avron & Newman 2021)
- *theorem, exact match* — Proves existence and uniqueness of thin T-QR, symmetric T-EIG existence, four-way TFAE characterization of T-PSD tensors, and T-EIG Cholesky factorization via Fourier diagonalization. (10 declarations; Kilmer & Martin 2011; Kilmer, Braman, Hao & Hoover 2013)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Kilmer & Martin 2011](https://doi.org/10.1016/j.laa.2010.09.020), *Factorization strategies for third-order tensors*; [Kilmer, Braman, Hao & Hoover 2013](https://doi.org/10.1137/110837711), *Third-Order Tensors as Operators on Matrices: A Theoretical and Computational Framework with Applications in Imaging*; [Kilmer, Horesh, Avron & Newman 2021](https://doi.org/10.1073/pnas.2015851118), *Tensor-tensor algebra for optimal representation and compression of multiway data*


### Tensor-Tensor Product (T-Product) Algebra and Geometry

`PaperLib.NumericalAnalysis.LinearAlgebra.TProduct.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TProduct/Defs.lean) · 178 public theorems · 22 definitions · 1,419 lines

Algebraic and metric foundations for the Kilmer–Martin tensor-tensor product (`tMul`) on third-order tensors represented directly on the canonical frontal-slice carrier `Fin p → Matrix m n R`:

1. **Mode-3 unfolding, folding, and block-circulant embedding**: vertical block-column unfolding `Matrix.tUnfold`, inverse folding `Matrix.tFold`, the `R`-linear equivalence `Matrix.tUnfoldLinearEquiv`, and the injective block-circulant operator `Matrix.tCirc`.
2. **T-product algebra and involutions**: circular slice convolution `Matrix.tMul`, block-circulant multiplicativity `tCirc (tMul X Y) = tCirc X * tCirc Y`, rectangular associativity and bilinearity over semirings, the identity tensor `Matrix.tIdentity`, and the mode-3 reversed transpose `Matrix.tTranspose` and conjugate transpose `Matrix.tConjTranspose`.
3. **Structural tensor predicates**: t-symmetry (`Matrix.IsTSymmetric`), orthonormal and unitary lateral slices (`Matrix.IsTOrthonormalCols`, `Matrix.IsTUnitaryCols`), square t-orthogonality and t-unitarity (`Matrix.IsTOrthogonal`, `Matrix.IsTUnitary`), and rectangular frontal-slice diagonality (`Matrix.IsFDiagonal`) with algebraic closure properties.
4. **Concatenations, Hadamard product, and Frobenius / entrywise norms**: mode-1 row concatenation `Matrix.tConcat1` and mode-2 column concatenation `Matrix.tConcat2` with partitioned `tMul` and orthonormality laws, entrywise Hadamard multiplication `Matrix.tHadamard` with identity `Matrix.tOnes`, and the real Frobenius inner product `Matrix.tFrobInner`, squared norm `Matrix.tFrobNormSq`, norm `Matrix.tFrobNorm`, and entrywise infinity norm `Matrix.tInfNorm`, including adjointness of `tMul`, first-slice trace identities, isometric invariance under `IsTOrthonormalCols`, and Pythagorean projection splitting.
5. **Concrete `Fin 2` / `Fin 3` witnesses (`p = 2`)**: positive and negative witnesses for `IsTOrthogonal`, `IsTSymmetric`, and `IsFDiagonal`, non-commutativity of `tMul` on `2 × 2 × 2` real tensors, and partitioned outer-product summation `tConcat2_tMul_tConcat1`.

**Main declarations**

- `Matrix.tUnfold`, `Matrix.tFold`, `Matrix.tFold_tUnfold`, `Matrix.tUnfold_tFold`, `Matrix.tUnfoldLinearEquiv`, `Matrix.tCirc`, `Matrix.tCirc_injective`, `Matrix.tCirc_inj`.
- `Matrix.tMul`, `Matrix.tMul_eq_tFold_tCirc_tUnfold`, `Matrix.tCirc_tMul`, `Matrix.tMul_assoc`, `Matrix.tIdentity`, `Matrix.tIdentity_tMul`, `Matrix.tMul_tIdentity`, `Matrix.tCirc_tIdentity`, `Matrix.tTranspose`, `Matrix.tConjTranspose`, `Matrix.tTranspose_tMul`, `Matrix.tConjTranspose_tMul`, `Matrix.tCirc_tTranspose`, `Matrix.tCirc_tConjTranspose`.
- `Matrix.IsTSymmetric`, `Matrix.IsTOrthonormalCols`, `Matrix.IsTUnitaryCols`, `Matrix.IsTOrthonormalCols.tTranspose_tMul_of_eq_tMul`, `Matrix.IsTOrthogonal`, `Matrix.IsTUnitary`, `Matrix.IsFDiagonal`, `Matrix.IsFDiagonal.tMul`.
- `Matrix.tConcat1`, `Matrix.tConcat2`, `Matrix.tConcat1_tMul`, `Matrix.tMul_tConcat2`, `Matrix.tConcat2_tMul_tConcat1`, `Matrix.tConcat2_isTOrthonormalCols_iff`, `Matrix.tOnes`, `Matrix.tHadamard`, `Matrix.tFrobInner`, `Matrix.tFrobNormSq`, `Matrix.tFrobNorm`, `Matrix.tInfNorm`, `Matrix.tFrobNormSq_eq_sum_frobenius_norm_sq`, `Matrix.tFrobInner_tMul_left`, `Matrix.tFrobInner_tMul_right`, `Matrix.trace_firstSlice_tMul_comm`, `Matrix.tFrobNormSq_eq_trace_firstSlice_tTranspose_tMul`, `Matrix.tFrobNormSq_eq_trace_firstSlice_tMul_tTranspose`, `Matrix.IsTOrthonormalCols.tFrobNormSq_tMul`, `Matrix.IsTOrthonormalCols.tFrobNormSq_sub_proj`, `Matrix.tFrobNormSq_tConcat1`, `Matrix.tFrobNormSq_tConcat2`.
- `Matrix.exists_isTOrthogonal_fin_two`, `Matrix.exists_not_isTOrthogonal_fin_two`, `Matrix.exists_isTSymmetric_fin_two`, `Matrix.exists_not_isTSymmetric_fin_two`, `Matrix.exists_isFDiagonal_fin_three_two`, `Matrix.exists_not_isFDiagonal_fin_three_two`, `Matrix.exists_tMul_ne_comm_fin_two`, `Matrix.exists_tConcat2_tMul_tConcat1_fin_three`.

**Literature-linked results**

- *theorem, exact match* — Defines the Kilmer–Martin third-order tensor t-product, unfold/fold/bcirc operators, identity and transpose involutions, t-orthogonality, f-diagonality, concatenations, and Frobenius norms. (21 declarations; Kilmer & Martin 2011; Kilmer, Braman, Hao & Hoover 2013; Braman 2010)
- *theorem, exact match* — Proves block-circulant multiplicativity, associativity, identity and involution laws, and Frobenius-norm invariance under t-orthonormal multiplication. (9 declarations; Kilmer & Martin 2011; Kilmer, Braman, Hao & Hoover 2013; Braman 2010)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Kilmer & Martin 2011](https://doi.org/10.1016/j.laa.2010.09.020), *Factorization strategies for third-order tensors*; [Kilmer, Braman, Hao & Hoover 2013](https://doi.org/10.1137/110837711), *Third-Order Tensors as Operators on Matrices: A Theoretical and Computational Framework with Applications in Imaging*; [Braman 2010](https://doi.org/10.1016/j.laa.2010.05.025), *Third-Order Tensors as Linear Operators on a Space of Matrices*


### Tube-Wise Discrete Fourier Transform, Real Conjugate Symmetry, and Parseval Geometry

`PaperLib.NumericalAnalysis.LinearAlgebra.TProduct.Fourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TProduct/Fourier.lean) · 94 public theorems · 9 definitions · 903 lines

Spectral diagonalization of the Kilmer–Martin T-product along mode-3 tubes via the discrete Fourier transform on `Fin p ≃+* ZMod p`:

1. **Tube-wise DFT and inverse DFT**: `Matrix.tFft`, `Matrix.tIfft`, and the `ℂ`-linear equivalence `Matrix.tFftLinearEquiv` built on `ZMod.dft` and `ZMod.finEquiv p`, with inversion, linearity, zeroth-frequency sum, submatrix commutation, and injectivity APIs.
2. **Real-Fourier conjugate symmetry and half-spectrum lift**: real-to-complex embedding `Matrix.tComplexOfReal`, real-part extraction `Matrix.tRe`, real-tensor transforms `Matrix.tFftReal` and `Matrix.tIfftReal`, conjugate-symmetry predicate `Matrix.IsConjSymmFreq`, exact characterization `isConjSymmFreq_iff_exists_tFftReal`, and half-spectrum conjugate reflection `Matrix.tConjSymmLift` (`ALG:Tp`).
3. **Fourier convolution theorem and slicewise structural bridges**: `tFft_tMul`, `tFftReal_tMul`, `tFft_tIdentity`, `tFft_tConjTranspose`, `tFft_tTranspose`, `tFftReal_tTranspose`, and Fourier characterizations of `IsTSymmetric`, `IsTOrthonormalCols`, `IsTUnitaryCols`, `IsTOrthogonal`, `IsTUnitary`, and `IsFDiagonal`.
4. **Parseval–Frobenius Plancherel identities**: complex trace inner-product and Frobenius norm-squared identities, together with real `tFrobInner_eq_tFftReal` and `tFrobNormSq_eq_sum_frobenius_norm_sq_tFftReal` (Eq. `eq_fou`).
5. **Concrete `p = 3` (`2 × 2 × 3`) witness**: non-real conjugate-paired frequency slices and exact Parseval identity verification `7 = 7`.

**Main declarations**

- `Matrix.tFft`, `Matrix.tIfft`, `Matrix.tFftLinearEquiv`, `Matrix.tFft_tIfft`, `Matrix.tIfft_tFft`, `Matrix.tFft_apply_zero`, `Matrix.tFft_injective`, `Matrix.tFft_inj`.
- `Matrix.tComplexOfReal`, `Matrix.tRe`, `Matrix.tFftReal`, `Matrix.tIfftReal`, `Matrix.IsConjSymmFreq`, `Matrix.isConjSymmFreq_tFftReal`, `Matrix.tComplexOfReal_tIfftReal_of_isConjSymmFreq`, `Matrix.tFftReal_tIfftReal_of_isConjSymmFreq`, `Matrix.tIfftReal_tFftReal`, `Matrix.isConjSymmFreq_iff_exists_tFftReal`, `Matrix.tConjSymmLift`, `Matrix.isConjSymmFreq_tConjSymmLift`, `Matrix.tMul_eq_tIfftReal_tConjSymmLift`.
- `Matrix.tFft_tMul`, `Matrix.tFftReal_tMul`, `Matrix.tFft_tIdentity`, `Matrix.tFftReal_tIdentity`, `Matrix.tFft_tConjTranspose`, `Matrix.tFft_tTranspose`, `Matrix.tFftReal_tTranspose`, `Matrix.isTSymmetric_iff_tFftReal_isHermitian`, `Matrix.isTOrthonormalCols_iff_tFftReal`, `Matrix.isTOrthogonal_iff_tFftReal_mem_unitaryGroup`, `Matrix.isFDiagonal_iff_tFftReal`.
- `Matrix.sum_trace_conjTranspose_mul_eq_tFft`, `Matrix.sum_frobenius_norm_sq_eq_tFft`, `Matrix.tFrobInner_eq_tFftReal`, `Matrix.tFrobNormSq_eq_sum_frobenius_norm_sq_tFftReal`.
- `Matrix.exists_isConjSymmFreq_nonreal_slice_parseval_fin_three`.

**Literature-linked results**

- *theorem, exact match* — Defines tube-wise discrete Fourier transforms (tFft, tIfft), real-Fourier conjugate symmetry, and half-spectrum conjugate reflection for the t-product. (9 declarations; Kilmer & Martin 2011; Kilmer, Braman, Hao & Hoover 2013; Kernfeld, Kilmer & Aeron 2015)
- *theorem, exact match* — Proves the tube-wise Fourier convolution theorem for tMul, conjugate-symmetry lifting, slicewise structural characterizations, and Parseval–Frobenius Plancherel identities. (12 declarations; Kilmer & Martin 2011; Kilmer, Braman, Hao & Hoover 2013; Kernfeld, Kilmer & Aeron 2015)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Kilmer & Martin 2011](https://doi.org/10.1016/j.laa.2010.09.020), *Factorization strategies for third-order tensors*; [Kilmer, Braman, Hao & Hoover 2013](https://doi.org/10.1137/110837711), *Third-Order Tensors as Operators on Matrices: A Theoretical and Computational Framework with Applications in Imaging*; [Kernfeld, Kilmer & Aeron 2015](https://doi.org/10.1016/j.laa.2015.07.021), *Tensor–tensor products with invertible linear transforms*


### T-Product Slices, Block-Diagonalization, and Frontal Trace

`PaperLib.NumericalAnalysis.LinearAlgebra.TProduct.FrontalTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TProduct/FrontalTrace.lean) · 39 public theorems · 7 definitions · 419 lines

Extensions to the canonical third-order tensor carrier `Fin p → Matrix m n R` under the Kilmer–Martin t-product (`Matrix.tMul`):

1. **Slices and fibers**: horizontal slices `Matrix.tHorizontalSlice`, lateral slices `Matrix.tLateralSlice`, column/row/tube fibers (`Matrix.tColFiber`, `Matrix.tRowFiber`, `Matrix.tTubeFiber`), and Parseval–Frobenius slice distance identities.
2. **Kronecker block-diagonalization**: block-diagonal operator `Matrix.tBdiag`, DFT conjugation `Matrix.dft_tCirc_dft_conjTranspose`, and inverse `Matrix.tCirc_eq_dft_conjTranspose_tBdiag_tFft`.
3. **Frontal trace**: `Matrix.tFTrace`, first-slice equality `Matrix.tFTrace_eq_firstSlice_trace`, cyclicity `Matrix.tFTrace_tMul_comm`, and Frobenius trace identities.

**Public declarations** (extracted from source; the module docstring lists none)

`tHorizontalSlice`, `tHorizontalSlice_def`, `tHorizontalSlice_apply`, `tLateralSlice`, `tLateralSlice_def`, `tLateralSlice_apply`, `tLateralSlice_sub`, `tMul_tLateralSlice`, `tColFiber`, `tColFiber_def`, `tColFiber_apply`, `tRowFiber`, `tRowFiber_def`, `tRowFiber_apply`, `tTubeFiber`, `tTubeFiber_def`, `tTubeFiber_apply`, `tFrobNormSq_eq_sum_tFrobNormSq_tLateralSlice`, `tFftReal_tLateralSlice`, `tFrobNormSq_tLateralSlice_sub_eq_inv_mul_sum_tFftReal`, `norm_sub_tFftReal_neg`, `tBdiag`, `tBdiag_def`, `tBdiag_apply`, `tBdiag_zero`, `tBdiag_add`, `tBdiag_const_one`, `tBdiag_tFftReal_tIdentity`, `dftMatrix_kronecker_one_mul_tCirc`, `dft_tCirc_dft_conjTranspose`, `tCirc_eq_dft_conjTranspose_tBdiag_tFft`, `dft_tCirc_real_dft_conjTranspose`, `tCirc_real_eq_dft_conjTranspose_tBdiag_tFftReal`, `tFTrace`, `tFTrace_def`, `tFTrace_eq_firstSlice_trace`, `tFTrace_zero`, `tFTrace_add`, `tFTrace_sub`, `tFTrace_smul` …

**Literature-linked results**

- *theorem, exact match* — Defines third-order tensor slices and fibers, Kronecker block-diagonalization tBdiag, and the frontal trace tFTrace. (7 declarations; Kilmer & Martin 2011; Kilmer, Braman, Hao & Hoover 2013; Martin, Shafer & LaRue 2013)
- *theorem, exact match* — Proves Kronecker DFT block-diagonalization of bcirc(A), first-slice equality and cyclicity of the frontal trace, and Frobenius trace identities. (7 declarations; Kilmer & Martin 2011; Kilmer, Braman, Hao & Hoover 2013; Zhang & Aeron 2017)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Kilmer & Martin 2011](https://doi.org/10.1016/j.laa.2010.09.020), *Factorization strategies for third-order tensors*; [Kilmer, Braman, Hao & Hoover 2013](https://doi.org/10.1137/110837711), *Third-Order Tensors as Operators on Matrices: A Theoretical and Computational Framework with Applications in Imaging*; [Martin, Shafer & LaRue 2013](https://doi.org/10.1137/110841229), *An Order-p Tensor Factorization with Applications in Imaging*; [Zhang & Aeron 2017](https://doi.org/10.1109/tsp.2016.2639466), *Exact Tensor Completion Using t-SVD*


### Tensor Positive Definiteness, Spectral Square Roots, and Slice Lifting

`PaperLib.NumericalAnalysis.LinearAlgebra.TProduct.PositiveDefinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TProduct/PositiveDefinite.lean) · 22 public theorems · 3 definitions · 305 lines

Extensions to the canonical third-order tensor carrier `Fin p → Matrix m n ℝ` under the Kilmer–Martin t-product (`Matrix.tMul`):

1. **Tensor positive definiteness (`Matrix.IsTPD`)**: slicewise Fourier characterization `Matrix.isTPD_iff_tFftReal_posDef`, cone closure (`IsTPD.add`, `IsTPD.smul`), inclusions (`IsTPD.isTPSD`, `IsTPD.isTInvertible`, `isTPD_tIdentity`), right-inverse equivalence `Matrix.isTInvertible_iff_exists_right_inv`, and `Matrix.isSymm_of_map_ofReal_isHermitian`.
2. **Spectral tensor square roots**: `Matrix.tPosDefSqrt`, `Matrix.tPosDefInvSqrt`, their Fourier slice identities, T-PD persistence, and multiplicative identities.
3. **Conjugate-symmetric slice lifting**: `Matrix.exists_tTensor_of_tFftReal_prop` lifting any conjugate-invariant Fourier-slice predicate to a real third-order tensor.
4. **Non-degenerate witness**: `2 × 2 × 2` off-diagonal `IsTPD` square-root witness `Matrix.exists_isTPD_tPosDefSqrt_witness_fin_two`.

**Public declarations** (extracted from source; the module docstring lists none)

`isSymm_of_map_ofReal_isHermitian`, `IsTPD`, `isTPD_def`, `isTPD_iff`, `IsTPD.isTSymmetric`, `IsTPD.posDef`, `isTPD_iff_tFftReal_posDef`, `IsTPD.isTPSD`, `IsTPD.isTInvertible`, `isTPD_tIdentity`, `IsTPD.add`, `IsTPD.smul`, `isTInvertible_iff_exists_right_inv`, `IsTOrthogonal.isTInvertible`, `tPosDefSqrt`, `tPosDefInvSqrt`, `tFftReal_tPosDefSqrt`, `tFftReal_tPosDefInvSqrt`, `isTPD_tPosDefSqrt`, `isTPD_tPosDefInvSqrt`, `tMul_tPosDefSqrt_self`, `tMul_tPosDefSqrt_tPosDefInvSqrt`, `tMul_tPosDefInvSqrt_tPosDefSqrt`, `exists_tTensor_of_tFftReal_prop`, `exists_isTPD_tPosDefSqrt_witness_fin_two`

**Literature-linked results**

- *theorem, exact match* — Defines tensor positive definiteness (IsTPD) and spectral square-root / inverse-square-root tensors under the t-product. (3 declarations; Kilmer, Braman, Hao & Hoover 2013; Kilmer & Martin 2011)
- *theorem, exact match* — Proves slicewise Fourier positive-definiteness characterization of IsTPD, spectral square-root factorization identities, and conjugate-symmetric Fourier slice lifting. (9 declarations; Kilmer, Braman, Hao & Hoover 2013; Kilmer & Martin 2011)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Kilmer, Braman, Hao & Hoover 2013](https://doi.org/10.1137/110837711), *Third-Order Tensors as Operators on Matrices: A Theoretical and Computational Framework with Applications in Imaging*; [Kilmer & Martin 2011](https://doi.org/10.1016/j.laa.2010.09.020), *Factorization strategies for third-order tensors*


### Tensor Moore–Penrose Pseudoinverse, T-Invertibility, Least Squares, and CUR Recovery

`PaperLib.NumericalAnalysis.LinearAlgebra.TProduct.Pseudoinverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TProduct/Pseudoinverse.lean) · 71 public theorems · 8 definitions · 1,324 lines

Flags: 2 formalization caveats

Spectral and algebraic theory of the tensor Moore–Penrose pseudoinverse under the Kilmer–Martin T-product on third-order tensors `Fin p → Matrix m n ℝ` and `Fin p → Matrix m n ℂ`:

1. **Tensor Moore–Penrose predicates and uniqueness (`Matrix.IsTMoorePenrose`, `Matrix.IsTMoorePenroseReal`)**: the four Penrose equations with `Matrix.tMul` and `Matrix.tConjTranspose` (complex) or `Matrix.tTranspose` (real), symmetry, slicewise Fourier characterizations, and algebraic uniqueness.
2. **Constructive tensor Moore–Penrose pseudoinverse (`Matrix.tMoorePenrose`, `Matrix.tMoorePenroseReal`)**: slicewise Moore–Penrose inversion in the discrete Fourier domain via `Matrix.tIfft` and `Matrix.tIfftReal`, preservation of real conjugate symmetry under entrywise conjugation of `Matrix.pinv`, Penrose verification, involution, and transpose / conjugate-transpose commutation.
3. **T-invertibility (`Matrix.IsTInvertible`, `Matrix.tInv`, `Matrix.tInvReal`) and full-rank normal formulas**: two-sided invertibility under `Matrix.tMul`, slicewise `IsUnit` characterization in the Fourier domain, product and transpose inversion laws, coincidence with `tMoorePenrose` / `tMoorePenroseReal`, and full-column-rank / full-row-rank normal-equation pseudoinverse identities.
4. **Tensor Frobenius least squares, two-sided optimality, and exact CUR skeleton recovery**: `Matrix.IsTLeastSquares`, Pythagorean residual decomposition via `tMul X (tMoorePenroseReal X)`, three-way equivalence (`List.TFAE`) between least-squares minimization, tensor normal equations, and range projection, minimum-norm uniqueness, two-sided Frobenius optimality of `tMul (tMul (tMoorePenroseReal C) A) (tMoorePenroseReal R)`, and exact tensor CUR skeleton recovery when every Fourier slice of `W` has the same rank as `X`.
5. **Concrete `2 × 2 × 2` (`p = 2`) singular non-invertible witness**: `A 0 = 1`, `A 1 = 1` on `Fin 2 → Matrix (Fin 2) (Fin 2) ℝ` is not t-invertible and satisfies `tMoorePenroseReal A = (1 / 4 : ℝ) • A` and `tMul A (tMoorePenroseReal A) = (1 / 2 : ℝ) • A ≠ 1`.

**Main declarations**

- `Matrix.IsTMoorePenrose`, `Matrix.IsTMoorePenrose.symm`, `Matrix.IsTMoorePenrose.eq`, `Matrix.isTMoorePenrose_iff_tFft`, `Matrix.IsTMoorePenroseReal`, `Matrix.IsTMoorePenroseReal.symm`, `Matrix.IsTMoorePenroseReal.eq`, `Matrix.isTMoorePenroseReal_iff_tFftReal`.
- `Matrix.tMoorePenrose`, `Matrix.tFft_tMoorePenrose`, `Matrix.isTMoorePenrose_tMoorePenrose`, `Matrix.tMoorePenrose_eq_iff`, `Matrix.tMoorePenrose_zero`, `Matrix.tMoorePenrose_tIdentity`, `Matrix.tMoorePenrose_tMoorePenrose`, `Matrix.tMoorePenrose_tConjTranspose`, `Matrix.tMoorePenroseReal`, `Matrix.isConjSymmFreq_pinv_tFftReal`, `Matrix.tFftReal_tMoorePenroseReal`, `Matrix.isTMoorePenroseReal_tMoorePenroseReal`, `Matrix.tMoorePenroseReal_eq_iff`, `Matrix.tMoorePenroseReal_zero`, `Matrix.tMoorePenroseReal_tIdentity`, `Matrix.tMoorePenroseReal_tMoorePenroseReal`, `Matrix.tMoorePenroseReal_tTranspose`.
- `Matrix.IsTInvertible`, `Matrix.IsTInvertible.existsUnique`, `Matrix.tInv`, `Matrix.tFft_tInv`, `Matrix.isTInvertible_iff_tFft_isUnit`, `Matrix.tMul_tInv_self`, `Matrix.tInv_tMul_self`, `Matrix.tMoorePenrose_eq_tInv`, `Matrix.tInvReal`, `Matrix.tFftReal_tInvReal`, `Matrix.isTInvertible_iff_tFftReal_isUnit`, `Matrix.tMul_tInvReal_self`, `Matrix.tInvReal_tMul_self`, `Matrix.tInvReal_tTranspose`, `Matrix.tInvReal_tMul`, `Matrix.tMoorePenroseReal_eq_tInvReal`, `Matrix.isTInvertible_tTranspose_tMul_self_of_mulVec_injective`, `Matrix.tMoorePenroseReal_eq_of_mulVec_injective`, `Matrix.tMoorePenroseReal_tMul_self_of_mulVec_injective`, `Matrix.isTInvertible_self_tMul_tTranspose_of_vecMul_injective`, `Matrix.tMoorePenroseReal_eq_of_vecMul_injective`, `Matrix.tMul_tMoorePenroseReal_self_of_vecMul_injective`.
- `Matrix.IsTLeastSquares`, `Matrix.tFrobNormSq_tMul_sub_eq_tMoorePenroseReal`, `Matrix.isTLeastSquares_tfae`, `Matrix.tFrobNormSq_tMoorePenroseReal_tMul_le`, `Matrix.tFrobNormSq_eq_tMoorePenroseReal_tMul_iff`, `Matrix.tFrobNormSq_sub_tMul_tMul_eq_tMoorePenroseReal`, `Matrix.tFrobNormSq_le_of_tMul_tMul_eq`, `Matrix.tFrobNormSq_eq_of_tMul_tMul_eq_iff`, `Matrix.tMul_tMul_tMoorePenroseReal_submatrix_eq`, `Matrix.tMul_tMul_tMoorePenroseReal_twoSided_submatrix_eq`.
- `Matrix.not_isTInvertible_const_one_fin_two`, `Matrix.tMoorePenroseReal_const_one_fin_two`, `Matrix.tMul_tMoorePenroseReal_const_one_fin_two_ne`, `Matrix.exists_not_isTInvertible_tMoorePenroseReal_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Defines the tensor Moore–Penrose pseudoinverse predicates and Fourier-domain constructions, t-invertibility, and tensor Frobenius least squares. (8 declarations; Jin, Bai, Benítez & Liu 2017; Behera, Sahoo, Mohapatra & Nashed 2021; Kilmer & Martin 2011)
- *theorem, exact match* — Proves existence, uniqueness, and Fourier slicewise formulas for tensor Moore–Penrose pseudoinverses, minimum-norm tensor least-squares optimality, and exact tensor CUR skeleton recovery. (11 declarations; Jin, Bai, Benítez & Liu 2017; Behera, Sahoo, Mohapatra & Nashed 2021; Tarzanagh & Michailidis 2018)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Jin, Bai, Benítez & Liu 2017](https://doi.org/10.1016/j.camwa.2017.04.017), *The generalized inverses of tensors and an application to linear models*; [Behera, Sahoo, Mohapatra & Nashed 2021](https://doi.org/10.1002/nla.2416), *Computation of generalized inverses of tensors via t-product*; [Kilmer & Martin 2011](https://doi.org/10.1016/j.laa.2010.09.020), *Factorization strategies for third-order tensors*; [Tarzanagh & Michailidis 2018](https://doi.org/10.1137/17m1159932), *Fast Randomized Algorithms for t-Product Based Tensor Operations and Decompositions with Applications to Imaging Data*


### Ordered Full and Economic T-SVD, Tubal Rank, and Tensor Mirsky–Eckart–Young

`PaperLib.NumericalAnalysis.LinearAlgebra.TProduct.TSVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TProduct/TSVD.lean) · 25 public theorems · 5 definitions · 1,151 lines

Tensor singular value decompositions, tubal rank, and optimal low-tubal-rank Frobenius approximation for third-order real tensors `X : Fin p → Matrix (Fin m) (Fin n) ℝ` under the Kilmer–Martin T-product (`Matrix.tMul`), established via tube-wise discrete Fourier diagonalization (`Matrix.tFftReal`, `Matrix.tConjSymmLift`) and proven under standard Lean axioms:

1. **Ordered Full and Economic T-SVD (`Matrix.IsFullTSVD`, `Matrix.IsOrderedFullTSVD`, `Matrix.IsEconomicTSVD`)**: existence of ordered full and economic T-SVD factorizations (`exists_orderedFullTSVD`, `exists_economicTSVD`) and uniqueness of Fourier singular values (`IsOrderedFullTSVD.fourier_singularValue_eq`).
2. **Tubal Rank and F-Diagonal Truncation (`Matrix.tubalRank`, `Matrix.tTruncateFDiag`)**: characterization of tubal rank as the number of nonzero singular-value tubes (`tubalRank_eq_card_nonzero_tubes`), transpose invariance (`tubalRank_tTranspose`), subadditivity (`tubalRank_add_le`), submultiplicativity (`tubalRank_tMul_le`), and the rank bound `tubalRank_tMul_tTruncateFDiag_le`.
3. **Tensor Mirsky–Eckart–Young Best Tubal-Rank-`R` Approximation (`Matrix.tEckartYoung_eq`, `Matrix.tEckartYoung_le`)**: exact squared Frobenius tail error and optimality among all tensors of tubal rank at most `R`.
4. **Concrete `2 × 2 × 2` (`p = 2`) witness**: T-PSD f-diagonal square-root and tubal-rank-`1` Eckart–Young verification `2 < 43` (`exists_isTPSD_tSqrtFDiag_tEckartYoung_fin_two`).

**Main declarations**

- `Matrix.IsFullTSVD`, `Matrix.IsOrderedFullTSVD`, `Matrix.IsEconomicTSVD`, `Matrix.exists_orderedFullTSVD`, `Matrix.exists_economicTSVD`, `Matrix.IsOrderedFullTSVD.fourier_singularValue_eq`.
- `Matrix.tubalRank`, `Matrix.tTruncateFDiag`, `Matrix.tubalRank_eq_card_nonzero_tubes`, `Matrix.tubalRank_tTranspose`, `Matrix.tubalRank_add_le`, `Matrix.tubalRank_tMul_le`, `Matrix.tubalRank_tMul_tTruncateFDiag_le`, `Matrix.tEckartYoung_eq`, `Matrix.tEckartYoung_le`.
- `Matrix.exists_isTPSD_tSqrtFDiag_tEckartYoung_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Defines full, ordered, and economic T-SVD factorizations, tubal rank, and f-diagonal rank truncation. (5 declarations; Kilmer & Martin 2011; Kilmer, Braman, Hao & Hoover 2013; Zhang & Aeron 2017)
- *theorem, exact match* — Proves existence of ordered full and economic T-SVDs, tubal-rank subadditivity/submultiplicativity, and the Tensor Mirsky–Eckart–Young best low-tubal-rank Frobenius approximation theorem. (9 declarations; Kilmer & Martin 2011; Kilmer, Braman, Hao & Hoover 2013; Zhang & Aeron 2017; Kilmer, Horesh, Avron & Newman 2021)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Kilmer & Martin 2011](https://doi.org/10.1016/j.laa.2010.09.020), *Factorization strategies for third-order tensors*; [Kilmer, Braman, Hao & Hoover 2013](https://doi.org/10.1137/110837711), *Third-Order Tensors as Operators on Matrices: A Theoretical and Computational Framework with Applications in Imaging*; [Zhang & Aeron 2017](https://doi.org/10.1109/tsp.2016.2639466), *Exact Tensor Completion Using t-SVD*; [Kilmer, Horesh, Avron & Newman 2021](https://doi.org/10.1073/pnas.2015851118), *Tensor-tensor algebra for optimal representation and compression of multiway data*


### Type-I Discrete Sine Transform and the Bini–Capovani τ-Matrix Algebra

`PaperLib.NumericalAnalysis.LinearAlgebra.TauMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TauMatrix.lean) · 63 public theorems · 4 definitions · 903 lines

Theory of the Type-I discrete sine transform (`Matrix.sineTransform`) and the Bini–Capovani `τ`-matrix algebra (`Matrix.tauMatrix`) over `ℝ`: orthogonal involutivity of `sineTransform`, symmetric Toeplitz and Hankel boundary-correction algebra (reusing `Matrix.symmToeplitz` from `PaperLib.Analysis.Toeplitz.WienerSzego`, plus `tauHankel`, `tauMatrix`, `tauEigenvalues`), the spectral diagonalization `tauMatrix m w = sineTransform m * diagonal (tauEigenvalues m w) * sineTransform m`, positivity, invertibility, extremal eigenvalue, and diagonal-dominance theorems, and `Fin 3`/`Fin 4` witnesses.

**Main declarations**

- `Matrix.sineTransform`, `Matrix.isSymm_sineTransform`, `Matrix.isHermitian_sineTransform`, `Matrix.sineTransform_mul_self`, `Matrix.isUnit_sineTransform`, `Matrix.sineTransform_inv`, `Matrix.sineTransform_mem_orthogonalGroup`.
- `Matrix.symmToeplitz_eq_toeplitzMatrix`, `Matrix.isSymm_symmToeplitz`, `Matrix.symmToeplitz_neg`, `Matrix.tauHankel`, `Matrix.tauHankel_eq_zero_of_tridiag`, `Matrix.tauMatrix`, `Matrix.tauMatrix_eq_symmToeplitz_of_tridiag`, `Matrix.tauEigenvalues`.
- `Matrix.tauMatrix_mul_sineTransform`, `Matrix.tauMatrix_eq_sineTransform_mul_diagonal`, `Matrix.sineTransform_mul_tauMatrix_mul_sineTransform`, `Matrix.tauMatrix_mul_comm`, `Matrix.isSymm_tauMatrix_mul`, `Matrix.tauMatrix_pow`, `Matrix.trace_tauMatrix_eq_sum`, `Matrix.det_tauMatrix_eq_prod`, `Matrix.tauMatrix_inv`.
- `Matrix.posSemidef_tauMatrix_iff`, `Matrix.posDef_tauMatrix_iff`, `Matrix.tauMatrix_posDef_of_tauEigenvalues_pos`, `Matrix.isUnit_tauMatrix_iff`, `Matrix.tauMatrix_isUnit_of_tauEigenvalues_ne_zero`, `Matrix.minEigenvalue_tauMatrix_eq`, `Matrix.maxEigenvalue_tauMatrix_eq`, `Matrix.abs_tauEigenvalues_sub_le`, `Matrix.tauEigenvalues_ge_of_nonpos`, `Matrix.posSemidef_tauMatrix_of_diag_dom`, `Matrix.posDef_tauMatrix_of_diag_dom`, `Matrix.minEigenvalue_tauMatrix_ge_of_diag_dom`.
- `Matrix.tauMatrix_laplacian_fin_three_witness`, `Matrix.tauMatrix_diagDom_fin_four_witness`, `Matrix.tauMatrix_indefinite_fin_three_witness`, `Matrix.tauMatrix_indefinite_fin_four_witness`.

**Literature-linked results**

- *theorem, exact match* — Orthogonal involutive Type-I discrete sine transform (DST-I), Hankel boundary correction, and the Bini-Capovani τ-matrix algebra and eigenvalue formula. (4 declarations; Bini & Capovani 1983)
- *theorem, exact match* — Involutivity and orthogonality of DST-I, exact spectral diagonalization of the Bini-Capovani τ-algebra, tridiagonal Toeplitz coincidence, and positive-definiteness criteria. (6 declarations; Bini & Capovani 1983)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Bini & Capovani 1983](https://doi.org/10.1016/0024-3795(83)80009-3), *Spectral and computational properties of band symmetric Toeplitz matrices*


### CountSketch and Pagh's TensorSketch for Kronecker-Structured Linear Algebra

`PaperLib.NumericalAnalysis.LinearAlgebra.TensorSketch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TensorSketch.lean) · 39 public theorems · 10 definitions · 1,446 lines

This module develops CountSketch (Charikar–Chen–Farach-Colton; Clarkson–Woodruff) and Pagh's order-$d$ TensorSketch (Pagh; Avron–Nguyen–Woodruff) for approximate matrix multiplication and oblivious subspace embeddings under standard Lean axioms:

1. **CountSketch (`Matrix.countSketchOp`)**: sparse sign-hashing matrices, measurability, bucket-wise action, and Gram formula $(\Phi^{\top}\Phi)_{ij} = \mathbf{1}_{h(i)=h(j)} s(i)s(j)$.
2. **Order-$d$ TensorSketch (`Matrix.tensorSketchMatrix`)**: modular sum hashes, product signs, measurability, and cyclic convolution for $\Phi (A_1 \otimes \cdots \otimes A_d)$.
3. **Hash and Rademacher families (`Matrix.IsThreeWiseUniformHash`, `Matrix.IsFourWiseRademacherSign`)**: collision probabilities, 4-moment Wick pairing, i.i.d. constructors, and finite product probability spaces.
4. **Second-moment AMM and subspace embeddings**: norm preservation $\mathbb{E}[\|\Phi A\|_{\mathrm{F}}^2] = \|A\|_{\mathrm{F}}^2$, the Avron–Nguyen–Woodruff $(2 + 3^d)/m$ TensorSketch and $2/m$ CountSketch bounds, Markov corollaries, and CountSketch $\gamma$-subspace embeddings on orthonormal ranges.

**Main declarations**

- `Matrix.countSketchOp`, `Matrix.measurable_countSketchOp`, `Matrix.countSketchOp_mulVec`, `Matrix.countSketchOp_mul_apply`, `Matrix.transpose_countSketchOp_mul_countSketchOp_apply`.
- `Matrix.tensorSketchHash`, `Matrix.tensorSketchSign`, `Matrix.tensorSketchMatrix`, `Matrix.measurable_tensorSketchMatrix`, `Matrix.tensorSketchMatrix_mul_modeKronOp`.
- `Matrix.IsThreeWiseUniformHash` (`.measureReal_pair_eq`, `.measureReal_triple_eq`, `.measureReal_collide_eq`), `Matrix.IsFourWiseRademacherSign` (`.integral_mul_two`, `.integral_mul_three`, `.integral_mul_four`), `Matrix.isThreeWiseUniformHash_of_iIndepFun`, `Matrix.isFourWiseRademacherSign_of_iIndepFun`, `Matrix.exists_tensorSketch_prob_space`, `Matrix.exists_tensorSketch_fin_four_witness`.
- `Matrix.integral_frobenius_norm_sq_countSketch_mul`, `Matrix.integral_frobenius_norm_sq_sub_tensorSketch_le`, `Matrix.measureReal_frobenius_norm_sq_sub_tensorSketch_le`, `Matrix.integral_frobenius_norm_sq_sub_countSketch_le`, `Matrix.measureReal_frobenius_norm_sq_sub_countSketch_le`, `Matrix.measureReal_countSketch_subspaceEmbedding_orthonormal`.

**Literature-linked results**

- *theorem, exact match* — CountSketch sparse sign-hashing operator, Pagh's order-d TensorSketch hash/sign matrix, and 3-wise uniform hash / 4-wise independent Rademacher sign predicates. (6 declarations; Clarkson & Woodruff 2012; Pagh 2011; Woodruff 2014)
- *theorem, exact match* — Second-moment variance and Chebyshev tail bounds for approximate matrix multiplication via CountSketch and TensorSketch, plus CountSketch subspace-embedding probability bound. (6 declarations; Clarkson & Woodruff 2012; Pagh 2011; Woodruff 2014)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Clarkson & Woodruff 2012](https://doi.org/10.48550/arxiv.1207.6365), *Low Rank Approximation and Regression in Input Sparsity Time*; [Pagh 2011](https://doi.org/10.48550/arxiv.1108.1320), *Compressed Matrix Multiplication*; [Woodruff 2014](https://doi.org/10.1561/0400000060), *Sketching as a Tool for Numerical Linear Algebra*


### Tensor-Train Decompositions, Core Matricizations, and Matrix CUR Interpolation

`PaperLib.NumericalAnalysis.LinearAlgebra.TensorTrain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TensorTrain.lean) · 68 public theorems · 21 definitions · 946 lines

Finite tensor-train (TT) decompositions on multiway arrays `((p : Fin d) → Fin (n p)) → R`, bounded-rank TT representations (`AdmitsTTWithRanks`) and storage counts (`storageCount`), three-way core matricizations with Kronecker bridges, and matrix CUR (cross-interpolation) approximations with one-sided cancellation laws. The exact fixed-rank TT unfolding rank predicate (`HasTTRank`) and fixed-rank TT manifold (`lowRankTTManifold`) live in `PaperLib.NumericalAnalysis.LinearAlgebra.TensorTrain.Rank`.

**Main declarations**

- `TensorTrain.TTDecomposition`, `TensorTrain.TTDecomposition.slice`, `TensorTrain.TTDecomposition.prefixMat`, `TensorTrain.TTDecomposition.suffixMat`, `TensorTrain.TTDecomposition.prefixMat_mul_suffixMat`, `TensorTrain.TTDecomposition.prefixMat_mul_slice_mul_suffixMat`, `TensorTrain.TTDecomposition.eval`, `TensorTrain.TTDecomposition.eval_eq_sum_prefix_slice_suffix`.
- `TensorTrain.TTDecomposition.mapCore`, `TensorTrain.TTDecomposition.eval_mapCore`, `TensorTrain.TTDecomposition.ofOuterProd`, `TensorTrain.TTDecomposition.eval_ofOuterProd`, `TensorTrain.TTDecomposition.smul`, `TensorTrain.TTDecomposition.eval_smul`, `TensorTrain.sumRank`, `TensorTrain.TTDecomposition.add`, `TensorTrain.TTDecomposition.eval_add`, `TensorTrain.TTDecomposition.reverse`, `TensorTrain.TTDecomposition.eval_reverse`, `TensorTrain.TTDecomposition.reverse_reverse`, `TensorTrain.AdmitsTTWithRanks`, `TensorTrain.storageCount`, `TensorTrain.storageCount_le_mul_sq`.
- `TensorTrain.coreLeftMat`, `TensorTrain.coreRightMat`, `TensorTrain.coreLeftMatEquiv`, `TensorTrain.coreRightMatEquiv`, `TensorTrain.kronecker_mul_coreLeftMat`, `TensorTrain.kronecker_one_mul_coreLeftMat`, `TensorTrain.one_kronecker_mul_coreLeftMat`, `TensorTrain.coreLeftMat_mul_transpose_right`, `TensorTrain.coreLeftMat_mul_transpose`, `TensorTrain.transpose_coreLeftMat_mul`.
- `Matrix.curCore`, `Matrix.curApprox`, `Matrix.curApprox_submatrix_rows_eq`, `Matrix.curApprox_submatrix_cols_eq`, `Matrix.curApprox_submatrix_eq`, `Matrix.curApprox_eq_of_factor`, `Matrix.eq_of_mul_eq_mul_of_exists_right_inv`, `Matrix.eq_of_mul_eq_mul_of_exists_left_inv`.
- `TensorTrain.exists_admitsTTWithRanks_one_fin_two`, `TensorTrain.not_admitsTTWithRanks_one_identity_fin_two`, `Matrix.exists_curApprox_eq_fin_two`, `Matrix.exists_curApprox_ne_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Oseledets tensor-train (TT) decomposition, evaluation, rank-bounded TT representation, core matricizations, and Goreinov-Tyrtyshnikov-Zamarashkin CUR/cross-interpolation approximation. (9 declarations; Oseledets 2011; Goreinov, Tyrtyshnikov & Zamarashkin 1997)
- *theorem, exact match* — TT prefix-slice-suffix contraction identity, rank-1 outer-product representability, Kronecker core-matricization identity, and exact row/column interpolation and recovery properties of CUR approximations. (6 declarations; Oseledets 2011; Goreinov, Tyrtyshnikov & Zamarashkin 1997)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Oseledets 2011](https://doi.org/10.1137/090752286), *Tensor-Train Decomposition*; [Goreinov, Tyrtyshnikov & Zamarashkin 1997](https://doi.org/10.1016/s0024-3795(96)00301-1), *A theory of pseudoskeleton approximations*


