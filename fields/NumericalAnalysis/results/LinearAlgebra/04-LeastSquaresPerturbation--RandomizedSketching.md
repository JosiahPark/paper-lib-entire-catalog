# Linear Algebra — LeastSquaresPerturbation – RandomizedSketching

Area `PaperLib.NumericalAnalysis.LinearAlgebra` of DeepMind's PaperLib: 363 modules, 17,073 public theorems, 2,651 definitions. This file is part 4 of 6 (66 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `LeastSquaresPerturbation` | 32 | Least-Squares Perturbation Theory, LSQR Stopping Bounds, and Backward Error |
| `LeverageLeastSquares` | 23 | Moore–Penrose Leverage Scores and Sketched Frobenius Least Squares |
| `LinearSmoother` | 86 | Linear Smoother Risk Functionals, Leaving-Out-One Identities, and Craven–Wahba Optimality |
| `LocalMultigrid` | 104 | Local Multilevel Preconditioning, Five-Level Smoothing Hierarchy, and BEK Complexity |
| `LovaszPermReduction` | 23 | Lovász Column-Permutation Reduction (LLL-P) and Inverse-Transpose Norms |
| `LowRankManifold` | 74 | Fixed-Rank Matrix Manifolds, Tangent-Space and Galerkin Projections, and Weyl Perturbation |
| `LowRankPreconditioning` | 72 | Low-Rank Preconditioning, Woodbury Inverses, and Orthogonal Range Projectors |
| `ManteuffelEllipse` | 36 | Manteuffel Shifted Complex Ellipses and Chebyshev-Ellipse Polynomials |
| `MatrixCompletion/AdaptiveCompletion` | 25 | Adaptive Low-Rank Matrix Completion (Krishnamurthy–Singh) |
| `MatrixCompletion/Coherence` | 36 | Subspace Coherence, Khatri–Rao Full Rank, and Column-Pivoted QR |
| `MatrixCompletion/Jennrich` | 16 | Modified Jennrich Simultaneous Diagonalization and Sphere Non-Degeneracy |
| `MatrixCompletion/QueryTree` | 74 | Adaptive Query Trees and Sequential Product-Measure Supermartingales |
| `MatrixLeastSquares` | 37 | Matrix-Valued Frobenius Least Squares, Real Stacking, and Box Projection |
| `MatrixLogarithmScaling` | 37 | Principal Matrix Logarithm: Holomorphic Calculus, Scaling and Squaring, and Scaled DB |
| `MatrixPhi/BackwardError` | 32 | Logarithmic Backward-Error Majorant $\tilde{h}_{m+2}$ and Admissible Thresholds $\theta_m(\tau)$ |
| `MatrixPhi/BackwardErrorBounds` | 23 | Unconditional Banach-Algebra Backward-Error Bounds for $\varphi_1$ Algorithms |
| `MatrixPhi/ErrorSeries` | 33 | $\alpha_p$ Power Bounds, Truncated Exponential Error Series, and Logarithmic Inversion |
| `MatrixPhi/OneNorm` | 55 | Vector $\ell^1$ Norm, Matrix $1$-Norm, and Scoped `PaperLib.Matrix.Norms.L1Operator` Instances |
| `MatrixPhi/PatersonStockmeyer` | 79 | Paterson–Stockmeyer Polynomial Evaluation and Truncated Exponential Taylor Bounds |
| `MatrixPhi/ScalingSquaring` | 68 | Scaling-and-Modified-Squaring and Scaling-and-Sum Evaluation of $\varphi_1$ |
| `MatrixPolynomial/BackwardError` | 41 | One-Sided Factorizations, Weighted Backward Errors, and Linearization Transfer |
| `MatrixPolynomial/Basic` | 33 | Matrix Polynomials, Linear Pencils, and Block Spectral Operator Norm Bounds |
| `MatrixPolynomial/CompanionStability` | 38 | Companion Matrix Stability, Schur Polynomials, and Four-Block Companion Power Bounds |
| `MatrixPolynomial/Linearization` | 19 | Strong Linearizations and the First Frobenius Companion Pencil |
| `MatrixPowerNorm` | 35 | Matrix and Normed-Ring Power Norm Suprema and Sastre–Ibáñez–Ruiz–Defez Bounds |
| `MatrixVolume` | 49 | Matrix Volume, Singular-Value Perturbation, Entry Max Norm, and Triangular Inverse Bounds |
| `McLachlanProjection/Pencil` | 111 | Complex Frame Pencils, Orthogonal Range Projectors, and McLachlan Projection |
| `McLachlanProjection/Perturbation` | 33 | Hermitian Pencil Conditioning, Propagator Perturbation, and Spectral Flooring |
| `Multigrid` | 70 | Smoothed Two-Grid Multigrid Contraction, V-Cycle Work Complexity, and Prolongation Operators |
| `MultiplicativeSchwarz` | 19 | Abstract Multiplicative Schwarz Error Propagation and Energy Contraction |
| `MultitermSylvester` | 70 | Multiterm Sylvester Operators, Frobenius Positive Definiteness, and Two-Sided Galerkin Projections |
| `NearestKronecker` | 32 | Van Loan–Pitsianis Rearrangement and Nearest Kronecker Product Approximation |
| `NewtonSchulzSqrt/Basic` | 34 | Coupled Newton–Schulz Iteration for the Matrix Square Root |
| `NumericalRank` | 90 | Numerical Rank, Two-Sided Low-Rank Approximation, and Factored Generalized Eigenproblems |
| `ObliviousSketch/Balancing` | 32 | Geometric Mean Spectral Balancing for Subspace-Embedded Matrices |
| `ObliviousSketch/Conjecture` | 5 | Single-Sketch Extreme-Values Conjecture (Mango–Katende) |
| `ObliviousSketch/CountSketchOSE` | 4 | CountSketch Oblivious Subspace Embedding Theorem |
| `ObliviousSketch/Defs` | 42 | Rank-Relative Condition Number, Norm Subspace Embeddings, and Oblivious Subspace Embeddings |
| `ObliviousSketch/DeltaLowerBound` | 3 | Failure-Probability Lower Bound for Oblivious Subspace Embeddings |
| `ObliviousSketch/GaussianOSE` | 12 | Gaussian Oblivious Subspace Embeddings via $\varepsilon$-Net Concentration |
| `ObliviousSketch/LowerBound` | 7 | Nelson–Nguyên Oblivious Subspace Embedding Lower Bound |
| `ObliviousSketch/RankLowerBound` | 2 | Column-Submatrix Restriction and Rank-Distortion Lower Bound for Oblivious Subspace Embeddings |
| `OptimalAMG` | 44 | Falgout–Vassilevski–Zikatanov Two-Grid Identity and Optimal AMG Interpolation |
| `OrthogonalDiagonal` | 91 | Orthogonal-Conjugate Diagonal Preconditioners and Reflexive DCT-II Diagonalization |
| `OrthonormalSubmatrix/Basic` | 20 | Smallest Singular Values, Inverse Operator Norms, and Orthonormal Submatrix Preliminaries |
| `OrthonormalSubmatrix/Conjecture` | 10 | The Goreinov–Tyrtyshnikov–Zamarashkin Orthonormal Submatrix Conjecture |
| `PaigeUnitary` | 22 | Paige Householder Reflections and Backward-Error Orthogonalizations |
| `PalindromicPencil/AntiTriangularSchur` | 30 | Anti-Triangular Schur Decomposition and Reciprocal Eigenvalue Ordering |
| `PalindromicPencil/Basic` | 138 | Projective Reciprocal Involution and Additive Palindromic Matrix Pencils |
| `PalindromicPencil/DeflatingSubspace` | 37 | Deflating Subspaces, Spectral Uniqueness, and Isotropy for Palindromic Pencils |
| `PalindromicPencil/DoublingConvergence` | 39 | Algebraic Invariants and R-Quadratic Convergence of Standard-Form Doubling |
| `PencilFastDiag` | 24 | Generalized Eigendecomposition of SPD Matrix Pencils and Fast Diagonalization |
| `PencilThreshold` | 53 | Oblique Orthogonal Projections, Restricted Riesz Inverses, and GenEO Thresholds |
| `PerturbedTSVD` | 35 | Perturbed Truncated Singular Value Regularization |
| `PivotedPartialCholesky` | 42 | Pivoted Partial Cholesky Factorization and Schur Complement Equivalence |
| `PivotedQR` | 58 | Column-Pivoted QR Factorizations, Subset Selection, and D-Optimal Design |
| `PowerIteration` | 37 | Normalized Power Iteration and Hermitian Top-Eigenvector Perturbation |
| `Preconditioning` | 66 | Linear System Preconditioning, No-Fill ILU(0), and Two-Grid AMG Correction |
| `QRFiltering` | 74 | QR Angle–Length Filtering and Pollock–Rebholz Triangular Inverse Bounds |
| `QRUpdating` | 68 | QR Updating, Givens Column-Deletion Downdating, and Block Singular-Value Bounds |
| `Quasimatrix` | 59 | Continuous Quasimatrices, Hilbert-Space Range Projectors, and Exact `Hutch++` Trace Splitting |
| `QuasimatrixSVD` | 52 | Compact Singular Value Decomposition of Hilbert Quasimatrices |
| `RandomizedKaczmarz` | 46 | Randomized, Noisy, and Averaged Block Kaczmarz Iterations |
| `RandomizedNystrom` | 36 | Randomized Nyström Approximation and Spectral Error Bounds |
| `RandomizedRangeFinder` | 8 | Gaussian Randomized Range Finder Frobenius and Weighted Inverse-Wishart Tail Bounds |
| `RandomizedSketching` | 51 | Rectangular Singular Values and Normalized Randomized Matrix Sketching |

### Least-Squares Perturbation Theory, LSQR Stopping Bounds, and Backward Error

`PaperLib.NumericalAnalysis.LinearAlgebra.LeastSquaresPerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/LeastSquaresPerturbation.lean) · 32 public theorems · 3 definitions · 1,393 lines

Flags: 1 formalization caveat

This module develops Euclidean perturbation theory, range-projection error estimates, and backward perturbation analysis for real linear least-squares problems `min_x ‖A x - b‖_2` on `Matrix m n ℝ` and `EuclideanSpace ℝ m`, built on `Matrix.spectralNorm`, `Matrix.pinv`, `Matrix.pinvL2CondNumber` (`PaperLib.NumericalAnalysis.PseudoinverseConditioning`), `Matrix.pinv_mul_self_eq_one_of_mulVec_injective` (`PaperLib.NumericalAnalysis.LinearAlgebra.NumericalRank`), and `Matrix.IsLeastSquaresSol`:

1. **Pseudoinverse spectral condition number identities (`Matrix.pinvL2CondNumber`)**: bridge to `Matrix.spectralNorm` (`pinvL2CondNumber_eq_spectralNorm_mul`), together with transpose, pseudoinverse, nonzero-scalar, nonzero-matrix division, and identity-matrix invariance identities complementing `PaperLib.NumericalAnalysis.PseudoinverseConditioning`.
2. **Direct LSQR range-projection error and stopping criterion bounds**: the exact identity `A A⁺ b - A x_bar = (A⁺)ᵀ Aᵀ (b - A x_bar)`, operator-norm bound `‖A A⁺ b - A x_bar‖ ≤ ‖A⁺‖_2 ‖Aᵀ r_bar‖`, Pythagorean residual splitting `‖r_bar‖^2 = ‖r‖^2 + ‖A A⁺ b - A x_bar‖^2`, and quantitative bounds under the relative normal-equation stopping criterion `‖Aᵀ r_bar‖ ≤ τ ‖A‖_2 ‖r_bar‖` with `κ_2^+(A) τ < 1`.
3. **Paige–Saunders rank-at-most-one backward perturbation (`Matrix.lsqrBackwardPerturb`)**: explicit construction `E = -(1 / ‖r_bar‖^2) r_bar (Aᵀ r_bar)ᵀ` (for `r_bar ≠ 0`), exact spectral norm `‖E‖_2 = ‖Aᵀ r_bar‖ / ‖r_bar‖`, exact orthogonality `(A + E)ᵀ r_bar = 0`, unconditional least-squares optimality `(A + E).IsLeastSquaresSol b x_bar`, and exact residual preservation when `⟪r_bar, A x_bar⟫_ℝ = 0`.
4. **Full-column-rank least-squares perturbation bounds (`Δb = 0`)**: preservation of full column rank and the pseudoinverse norm bound `‖(A + E)⁺‖_2 ≤ ‖A⁺‖_2 / (1 - κ_2^+(A) ε)` under `‖E‖_2 ≤ ε ‖A‖_2` and `κ_2^+(A) ε < 1`, forward solution sensitivity bounds (both the `‖A⁺‖_2` form and the `κ_2^+(A) / ‖A‖_2` form, plus the consistent `A x = b` specialization), and range-projector / residual perturbation bounds `‖r - r_hat‖ ≤ min 1 (κ_2^+(A) ε / (1 - κ_2^+(A) ε)) ‖b‖ ≤ 2 κ_2^+(A) ε ‖b‖`.
5. **Non-vacuity and sharpness witnesses**: concrete `Fin 3 × Fin 2` witnesses with `κ_2^+(A) = 2`, nonzero residual, and nontrivial perturbations for both forward sensitivity and LSQR stopping, together with a sharpness witness showing that `κ_2^+(A) ε = 1` admits a rank-deficient perturbation `A + E`.

**Main declarations**

- `Matrix.pinvL2CondNumber_eq_spectralNorm_mul`, `Matrix.pinvL2CondNumber_transpose`, `Matrix.pinvL2CondNumber_pinv`, `Matrix.pinvL2CondNumber_smul_of_ne_zero`, `Matrix.pinvL2CondNumber_div_spectralNorm_of_ne_zero`, `Matrix.pinvL2CondNumber_one`.
- `Matrix.rangeProj_sub_eq_pinv_transpose_mul`, `Matrix.norm_rangeProj_sub_le`, `Matrix.norm_sq_residual_eq_add`, `Matrix.norm_rangeProj_sub_le_of_lsqr_stop`, `Matrix.norm_rangeProj_sub_le_three_mul`.
- `Matrix.lsqrBackwardPerturb`, `Matrix.lsqrBackwardPerturb_def`, `Matrix.spectralNorm_lsqrBackwardPerturb`, `Matrix.transpose_add_lsqrBackwardPerturb_mulVec_residual`, `Matrix.isLeastSquaresSol_add_lsqrBackwardPerturb`, `Matrix.add_lsqrBackwardPerturb_residual_eq_of_inner_eq_zero`.
- `Matrix.mulVec_injective_add_of_pinvL2CondNumber_mul_lt_one`, `Matrix.spectralNorm_pinv_add_le`, `Matrix.norm_pinv_add_apply_sub_le`, `Matrix.norm_pinv_add_apply_sub_le_cond_div_spectralNorm`, `Matrix.norm_pinv_add_apply_sub_le_of_consistent`, `Matrix.norm_residual_add_sub_le`.
- `Matrix.exists_ls_perturbation_witness_fin_three_two`, `Matrix.exists_lsqr_stopping_witness_fin_three_two`, `Matrix.exists_rank_deficient_at_cond_mul_eq_one_fin_three_two`.

**Sources**: [Paige & Saunders 1982](https://doi.org/10.1145/355984.355989), *LSQR: An Algorithm for Sparse Linear Equations and Sparse Least Squares*; [Wedin 1973](https://doi.org/10.1007/bf01933494), *Perturbation theory for pseudo-inverses*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Moore–Penrose Leverage Scores and Sketched Frobenius Least Squares

`PaperLib.NumericalAnalysis.LinearAlgebra.LeverageLeastSquares` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/LeverageLeastSquares.lean) · 23 public theorems · 5 definitions · 1,133 lines

This module develops general-rank Moore–Penrose statistical leverage scores, leverage-score row-sampling probability measures, Frobenius least-squares approximation guarantees, and subspace-embedding sketch distortion bounds over `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`):

1. **General-rank orthonormal column bases and Moore–Penrose leverage scores (`Matrix.mpLeverageScore`, `Matrix.mpLeverageScorePMF`, `Matrix.mpLeverageScoreProductMeasure`)**: existence of an orthonormal column basis `Q : Matrix m (Fin A.rank) 𝕜` spanning the column space of any (possibly rank-deficient) matrix `A : Matrix m n 𝕜`, equality of the range projectors `A * (Aᴴ * A).pinv * Aᴴ = A * A.pinv = Q * Qᴴ`, entrywise agreement of `A.mpLeverageScore i = RCLike.re ((A * (Aᴴ * A).pinv * Aᴴ) i i)` with `Q.leverageScore i`, bounds `0 ≤ A.mpLeverageScore i ≤ 1`, trace-rank sum `∑ i, A.mpLeverageScore i = A.rank`, and exact zeroing of rows whose leverage-score sampling probability vanishes.
2. **Sketched Frobenius least-squares approximation and distortion (`Matrix.sketchDistortion`, `Matrix.probReal_leverageScore_leastSquares`)**: deterministic Pythagorean and Cauchy–Schwarz least-squares error reduction under subspace embeddings and cross-term norm bounds, the probabilistic `(1 + ε)` Frobenius least-squares approximation theorem under `O(n * max (log (n / δ)) (1 / (ε * δ)))` i.i.d. leverage-score row draws, and spectral distortion bounds `D(S, A) = ‖S * Q‖₂ / σ_min⁺(S * Q) - 1 ≤ √((1 + ε) / (1 - ε)) - 1` together with the SVD computation formula `S * Q = S * A * V * Sigma⁻¹`.
3. **Concrete rank-deficient witness**: exact leverage scores, rank-sum identity, and leverage-score sampling instantiation on a rank-`1` `3 × 2` matrix.

**Main declarations**

- `Matrix.exists_orthonormal_range_eq`, `Matrix.mul_pinv_eq_mul_conjTranspose_of_range_eq`.
- `Matrix.mpLeverageScore`, `Matrix.mpLeverageScore_def`, `Matrix.mpLeverageScore_eq_leverageScore`, `Matrix.mpLeverageScore_nonneg`, `Matrix.mpLeverageScore_le_one`, `Matrix.sum_mpLeverageScore_eq_rank`, `Matrix.mpLeverageScore_eq_of_real`.
- `Matrix.mpLeverageScorePMF`, `Matrix.mpLeverageScorePMF_apply`, `Matrix.mpLeverageScorePMF_toReal`, `Matrix.eq_zero_row_of_mpLeverageScorePMF_eq_zero`, `Matrix.mpLeverageScoreProductMeasure`, `Matrix.leverageRowSketch`, `Matrix.leverageRowSketch_def`, `Matrix.leverageRowSketch_apply`.
- `Matrix.frobenius_norm_sketched_leastSquares_le_of_embedding`, `Matrix.probReal_leverageScore_leastSquares`.
- `Matrix.sketchDistortion`, `Matrix.sketchDistortion_def`, `Matrix.sketchDistortion_le_of_isSubspaceEmbedding`, `Matrix.sketchDistortion_eq_of_svd_factorization`.
- `Matrix.mpLeverageScore_witness_rank_one`, `Matrix.leverageScore_leastSquares_witness_fin_three`.

**Sources**: [Drineas, Magdon-Ismail, Mahoney & Woodruff 2012](https://doi.org/10.5555/2503308.2503352), *Fast approximation of matrix coherence and statistical leverage*; [Woodruff 2014](https://doi.org/10.1561/0400000060), *Sketching as a Tool for Numerical Linear Algebra*; [Mahoney 2011](https://doi.org/10.1561/2200000035), *Randomized Algorithms for Matrices and Data*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*


### Linear Smoother Risk Functionals, Leaving-Out-One Identities, and Craven–Wahba Optimality

`PaperLib.NumericalAnalysis.LinearAlgebra.LinearSmoother` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/LinearSmoother.lean) · 86 public theorems · 12 definitions · 1,085 lines

Flags: 3 formalization caveats

Statistical risk, leave-one-out cross-validation, Golub–Heath–Wahba unitary DFT circulant diagonalization, and Craven–Wahba expectation-optimality for finite-dimensional linear smoothers `H : Matrix m m ℝ` acting on noisy observations `b = b_bar + e` in `EuclideanSpace ℝ m`.

**Main declarations**

- `PaperLib.Matrix.smootherEffDof`, `PaperLib.Matrix.upreFunctional`, `PaperLib.Matrix.ocvFunctional`, `PaperLib.Matrix.gcvTildeFunctional`, `PaperLib.Matrix.gcvFunctional`, `PaperLib.Matrix.expectedPredRisk`, `PaperLib.Matrix.meanExpectedPredRisk`, `PaperLib.Matrix.expectedGcvProxy`, `PaperLib.Matrix.upreFunctional_orthogonal_conj`, `PaperLib.Matrix.gcvFunctional_orthogonal_conj`.
- `PaperLib.ProbabilityTheory.IsIsotropicWhiteNoise`, `PaperLib.ProbabilityTheory.isIsotropicWhiteNoise_id_multivariateGaussian`, `PaperLib.ProbabilityTheory.isIsotropicWhiteNoise_smul_of_hasLaw_stdGaussian`, `PaperLib.ProbabilityTheory.IsIsotropicWhiteNoise.integral_norm_toEuclideanLin_sq_eq`, `PaperLib.ProbabilityTheory.IsIsotropicWhiteNoise.integral_norm_one_sub_toEuclideanLin_sq_eq_iff`, `PaperLib.ProbabilityTheory.IsIsotropicWhiteNoise.integral_upreFunctional_add_eq`, `PaperLib.ProbabilityTheory.IsIsotropicWhiteNoise.integral_gcvTildeFunctional_add_eq`.
- `PaperLib.Matrix.existsUnique_imputed_loo`, `PaperLib.Matrix.tikhonovLooObjective`, `PaperLib.Matrix.dampedTikhonovLooSol`, `PaperLib.Matrix.wahba_tikhonov_leaving_out_one`, `PaperLib.Matrix.unitaryDFTMatrix`, `PaperLib.Matrix.unitaryDFTMatrix_mul_diagonal_mul_conjTranspose_eq_rowCirculant`, `PaperLib.Matrix.expectedGcvProxy_sub_sq_sub_meanExpectedPredRisk`, `PaperLib.Matrix.abs_expectedGcvProxy_sub_sq_sub_div_meanExpectedPredRisk_le`, `PaperLib.Matrix.tendsto_meanExpectedPredRisk_div_atTop_one`, `PaperLib.Matrix.ocvFunctional_not_orthogonal_invariant_fin_two`.

**Sources**: [Wahba 1990](https://doi.org/10.1137/1.9781611970128), *Spline Models for Observational Data*; [Vogel 2002](https://doi.org/10.1137/1.9780898717570), *Computational Methods for Inverse Problems*; [Hansen 2010](https://doi.org/10.1137/1.9780898718836), *Discrete Inverse Problems*; [Mallows 1973](https://doi.org/10.1080/00401706.1973.10489103), *Some Comments on Cp*; [Craven & Wahba 1978](https://doi.org/10.1007/bf01404567), *Smoothing noisy data with spline functions*; [Golub, Heath & Wahba 1979](https://doi.org/10.1080/00401706.1979.10489751), *Generalized Cross-Validation as a Method for Choosing a Good Ridge Parameter*


### Local Multilevel Preconditioning, Five-Level Smoothing Hierarchy, and BEK Complexity

`PaperLib.NumericalAnalysis.LinearAlgebra.LocalMultigrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/LocalMultigrid.lean) · 104 public theorems · 24 definitions · 1,018 lines

Domain-agnostic Layer 3 foundations built on `Matrix.twoGridErrorMatrix`, `Matrix.energyQuad`, `Matrix.amgCoarseMatrix`, `Matrix.diagPart`, `Matrix.strictLowerNegPart`, `Matrix.strictUpperNegPart`, and `Matrix.gaussSeidelMatrix`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsMultilevelNodeHierarchy`, `isMultilevelNodeHierarchy_iff`, `mono`, `nodes_subset_succ`, `fineNodes_subset`, `nodes_mono`, `nodes_card_mono`, `nodes_card_succ`, `fineNodes_card_eq_sub`, `card_nodes_zero_add_sum_fineNodes`, `sum_fineNodes_card_eq_sub`, `sum_card_le_of_proportional_nat`, `sum_card_range_le_of_proportional_nat`, `sum_card_le_of_proportional`, `sum_card_range_le_of_proportional`, `LocalSmootherKind`, `rank`, `rank_injective`, `hb_le`, `le_mg`, `smoothingNodes`, `smoothingNodes_def`, `smoothingNodes_hb`, `smoothingNodes_bpx`, `smoothingNodes_bek`, `smoothingNodes_onering`, `smoothingNodes_mg`, `smoothingRatio`, `smoothingRatio_def`, `smoothingRatio_mg_of_nonempty`, `IsLocalSmoothingHierarchy`, `isLocalSmoothingHierarchy_iff`, `smoothingNodes_mono`, `smoothingRatio_mono`, `smoothingRatio_le_one`, `supportContainedNodes`, `supportContainedNodes_def`, `supportIntersectNodes`, `supportIntersectNodes_def`, `mem_supportContainedNodes` …

**Sources**: [Bramble, Pasciak & Xu 1990](https://doi.org/10.1090/s0025-5718-1990-1023042-6), *Parallel Multilevel Preconditioners*; [Bank, Dupont & Yserentant 1988](https://doi.org/10.1007/bf01462238), *The hierarchical basis multigrid method*; [Xu 1992](https://doi.org/10.1137/1034116), *Iterative Methods by Space Decomposition and Subspace Correction*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Axelsson 1994](https://doi.org/10.1017/cbo9780511624100), *Iterative Solution Methods*


### Lovász Column-Permutation Reduction (LLL-P) and Inverse-Transpose Norms

`PaperLib.NumericalAnalysis.LinearAlgebra.LovaszPermReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/LovaszPermReduction.lean) · 23 public theorems · 10 definitions · 903 lines

Flags: 1 formalization caveat

This module develops the Lovász condition, the weighted LLL potential function, constructive LLL-P column-permutation reduction with certified swap traces, leading principal submatrix invariance of column-permuted QR, and Hassibi's V-BLAST inverse-transpose column-norm formula inside `namespace Matrix`.

**Main declarations**

- `Matrix.IsLovaszReduced`, `Matrix.isLovaszReduced_def`, `Matrix.isLovaszReduced_iff`: adjacent-column Lovász condition `δ * R k k ^ 2 ≤ R k (k + 1) ^ 2 + R (k + 1) (k + 1) ^ 2`.
- `Matrix.qrLllPotential`, `Matrix.qrLllPotential_adjSwap_lt_smul`, `Matrix.qrLllPotential_adjSwap_lt`: weighted LLL potential and quantitative contraction under Lovász-violating adjacent swaps.
- `Matrix.adjSwapOfFin`, `Matrix.prodAdjSwaps`, `Matrix.lllPermReduce`, `Matrix.lllPermTrace`, `Matrix.isLovaszReduced_qrPermFactor_lllPermReduce`, `Matrix.lllPermReduce_diag_bounds`, `Matrix.qrLllPotential_lllPermReduce_le_pow`, `Matrix.lllPermTrace_length_le_factorial`, `Matrix.lllPermTrace_spec`: constructive LLL-P reduction algorithm, diagonal bounds, swap-count bound, and certified swap trace.
- `Matrix.restrictPerm`, `Matrix.submatrix_qrPermFactor_of_fixes_ge`, `Matrix.inv_transpose_isLowerTriangular`, `Matrix.inv_transpose_qrPermFactor`, `Matrix.inv_transpose_qrPermFactor_swap`, `Matrix.qrPermFactor_swap_diag_eq_inv_norm`: leading principal submatrix invariance and V-BLAST inverse-transpose norm theorem.
- `Matrix.exists_isLovaszReduced_fin_two`, `Matrix.exists_not_isLovaszReduced_fin_two`, `Matrix.lllPermReduce_fin_two_example`, `Matrix.qrPermFactor_swap_diag_fin_two_example`: concrete `Fin 2` witnesses.

**Sources**: [Lenstra, Lenstra & Lovász 1982](https://doi.org/10.1007/bf01457454), *Factoring polynomials with rational coefficients*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*


### Fixed-Rank Matrix Manifolds, Tangent-Space and Galerkin Projections, and Weyl Perturbation

`PaperLib.NumericalAnalysis.LinearAlgebra.LowRankManifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/LowRankManifold.lean) · 74 public theorems · 8 definitions · 1,238 lines

This module develops Weyl additive singular-value perturbation inequalities for low-rank truncations, factored rank-`r` truncated singular value decompositions and basis-invariant orthonormal range projectors, and the geometry of fixed-rank matrix manifolds, intrinsic (`Matrix.lowRankTangentProj`) and factored (`Matrix.factorTangentProj`) tangent-space projections, two-sided Petrov–Galerkin projections, and Koch–Lubich dynamical low-rank factor evolution inside `namespace Matrix`:

1. **Weyl additive singular-value inequalities and low-rank Frobenius perturbation bounds**: building on `Matrix.singularValues_le_l2_opNorm_sub_of_rank_le` (`LowRankTangent`), `Matrix.singularValues_add_le` (`TraceWeyl`), and `Matrix.truncatedSVD_of_rank_le` / `Matrix.frobenius_norm_truncatedSVD_le` (`FrobeniusSVD`), we establish the low-rank Weyl shift `σ_{r+j}(Y + E) ≤ σ_j(E)` when `rank(Y) ≤ r`, full-rank reproduction of `Matrix.truncatedSVD`, Pythagorean Frobenius splitting, the sharp Frobenius low-rank perturbation bound `‖(Y + E) - (Y + E).truncatedSVD r‖_F ≤ ‖E‖_F`, and the explicit rank-count Weyl bound `‖(Y + E) - (Y + E).truncatedSVD r‖_F ^ 2 ≤ (min(min(|n|, |m|), K) - r) * ‖E‖_F ^ 2`.
2. **Factored rank-`r` truncated SVD and orthonormal column-range bases (`orthoCols`)**: explicit real SVD factors `Matrix.truncatedSVDLeft`, `Matrix.truncatedSVDDiag`, and `Matrix.truncatedSVDRight` satisfying `U_r * Σ_r * V_rᵀ = A.truncatedSVD r` with unitary columns, orthonormal column-range basis predicate `Matrix.IsOrthonormalRangeBasis` and canonical constructor `Matrix.orthoCols`, basis-invariance `Q * Qᵀ = X.rangeProjector`, subspace-inclusion fixed-point identities, square orthonormal matrix identities, and Frobenius non-expansiveness of symmetric idempotent projectors.
3. **Fixed-rank manifold `lowRankManifold`, `lowRankTangentProj` vs. `factorTangentProj` and two-sided Galerkin projections, and Koch–Lubich factor evolution**: `Matrix.lowRankManifold`, `Matrix.lowRankClosure`, `Matrix.factorTangentProj`, bridges `colProj A = A.rangeProjector`, `rowProj A = (Aᵀ).rangeProjector`, and `lowRankTangentProj Y Z = Y.rangeProjector * Z - Y.rangeProjector * Z * (Yᵀ).rangeProjector + Z * (Yᵀ).rangeProjector`, factor-to-manifold agreement for `U * S * Vᵀ` with invertible `S`, full-rank collapse at `r = min(|m|, |n|)`, manifold density approximation for singular `S`, two-sided Galerkin dominance over tangent-space projection, the Koch–Lubich factor evolution derivative identity, and concrete `Fin 2` witnesses exhibiting strict Galerkin improvement.

**Main declarations**

- `Matrix.singularValues_toEuclideanLin_nonneg`, `Matrix.singularValues_add_le_of_rank_le`, `Matrix.truncatedSVD_eq_self_of_min_le`, `Matrix.frobenius_norm_truncatedSVD_sq_add_sub_sq`, `Matrix.frobenius_norm_add_sub_truncatedSVD_le`, `Matrix.frobenius_norm_add_sub_truncatedSVD_sq_le_sum_singularValues`, `Matrix.frobenius_norm_add_sub_truncatedSVD_sq_le_card`.
- `Matrix.truncatedSVDLeft`, `Matrix.truncatedSVDDiag`, `Matrix.truncatedSVDRight`, `Matrix.isUnitaryCols_truncatedSVDLeft`, `Matrix.isUnitaryCols_truncatedSVDRight`, `Matrix.truncatedSVDLeft_mul_diag_mul_transpose_right`, `Matrix.IsOrthonormalRangeBasis`, `Matrix.orthoCols`, `Matrix.isOrthonormalRangeBasis_orthoCols`, `Matrix.IsOrthonormalRangeBasis.mul_transpose_eq_rangeProjector`, `Matrix.orthoCols_mul_transpose`, `Matrix.rangeProjector_mul_of_range_le`, `Matrix.mul_rangeProjector_of_range_transpose_le`, `Matrix.IsUnitaryCols.mul_transpose_self`, `Matrix.IsUnitaryCols.range_transpose_mul_mulVecLin_eq`, `Matrix.frobenius_norm_mul_le_of_isSymm_idempotent`, `Matrix.frobenius_norm_mul_right_le_of_isSymm_idempotent`, `Matrix.frobenius_norm_mul_mul_le_of_isSymm_idempotent`.
- `Matrix.lowRankManifold`, `Matrix.lowRankClosure`, `Matrix.factorTangentProj`, `Matrix.colProj_eq_rangeProjector`, `Matrix.rowProj_eq_rangeProjector_transpose`, `Matrix.lowRankTangentProj_eq_rangeProjector`, `Matrix.sub_factorTangentProj`, `Matrix.sub_lowRankTangentProj_eq_complRangeProjector`, `Matrix.frobenius_norm_sq_eq_factorTangentProj_add_sub`, `Matrix.frobenius_norm_sq_eq_lowRankTangentProj_add_sub`, `Matrix.mem_lowRankManifold_of_isUnitaryCols_of_isUnit`, `Matrix.lowRankTangentProj_mul_mul_transpose_of_isUnitaryCols_of_isUnit`, `Matrix.lowRankTangentProj_eq_self_of_mem_lowRankManifold_min`, `Matrix.exists_mem_lowRankManifold_norm_sub_lt_and_lowRankTangentProj_eq`, `Matrix.mul_factorTangentProj_mul_eq`, `Matrix.frobenius_norm_sub_twoSidedProj_sq_add_sq_eq`, `Matrix.frobenius_norm_sub_twoSidedProj_le_sub_factorTangentProj`, `Matrix.hasDerivAt_kochLubich_mul`, `Matrix.exists_strict_galerkin_lt_lowRankTangentProj_fin_two`.

**Sources**: [Koch & Lubich 2007](https://doi.org/10.1137/050639703), *Dynamical Low-Rank Approximation*; [Vandereycken 2013](https://doi.org/10.1137/110845768), *Low-Rank Matrix Completion by Riemannian Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Low-Rank Preconditioning, Woodbury Inverses, and Orthogonal Range Projectors

`PaperLib.NumericalAnalysis.LinearAlgebra.LowRankPreconditioning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/LowRankPreconditioning.lean) · 72 public theorems · 2 definitions · 1,301 lines

This module develops spectral conditioning calculus for real symmetric positive definite matrices, symmetric Woodbury inversion and low-rank preconditioning bounds, and Moore–Penrose orthogonal range projectors:

1. **Spectral conditioning calculus** (extending `Matrix.IsSymm.minEigenvalue`, `Matrix.IsSymm.maxEigenvalue`, and `Matrix.PosDef.spectralCond`): Loewner monotonicity of extremal eigenvalues, subadditivity of `maxEigenvalue`, identity spectral shifts `λ_min(1 + A) = 1 + λ_min(A)` and `λ_max(1 + A) = 1 + λ_max(A)`, inverse invariance `κ₂(A⁻¹) = κ₂(A)`, orthogonal congruence invariance `κ₂(Qᵀ A Q) = κ₂(A)`, Gram commutativity `κ₂(L Lᵀ) = κ₂(Lᵀ L)` and `λ_max(B Bᵀ) = λ_max(Bᵀ B)`, the `1 + S` conditioning bound `κ₂(1 + S) ≤ 1 + λ_max(S)` with exact singularity equality characterization, the block PSD bound `λ_max(fromBlocks A B Bᵀ C) ≤ λ_max(A) + λ_max(C)`, and identification of `λ_max(S)` with `‖S.toEuclideanLin.toContinuousLinearMap‖`.
2. **Symmetric Woodbury matrix identity and low-rank preconditioner spectrum**: positive definiteness and exact inverse formula for `D + V * C⁻¹ * Vᵀ` (together with the `C = 1` specialization), and spectral conditioning bounds for low-rank preconditioners `P = D + V Vᵀ` against `H = D + V Vᵀ + R` (`R ≥ 0`): `P⁻¹/² H P⁻¹/² = 1 + P⁻¹/² R P⁻¹/² ≥ 1`, `κ₂(P⁻¹/² H P⁻¹/²) ≤ 1 + λ_max(P⁻¹/² R P⁻¹/²)` bounded above by `1 + λ_max(D⁻¹/² R D⁻¹/²)`, with equality iff `¬ IsUnit R.det`.
3. **Orthogonal range projectors via `Matrix.pinv`**: `Matrix.rangeProjector A = A * A.pinv` and `Matrix.complRangeProjector A = 1 - A * A.pinv`, symmetry, idempotence, positive semidefiniteness, Loewner monotonicity `rangeProjector (A * B) ≤ rangeProjector A`, invariance under full-row-rank right factors, block projector formulas and Loewner upper bound for `Z = fromRows 1 F`, and Borel measurability of `Matrix.pinv` and `Matrix.rangeProjector` via pointwise Tikhonov regularization limits.
4. **Concrete `Fin 2` witnesses**: non-vacuity and sharpness witnesses for the Woodbury inverse, orthogonal range projectors, and equality versus strict inequality in `PosSemidef.spectralCond_one_add_le`.

**Main declarations**

- `Matrix.IsSymm.minEigenvalue_le_of_le`, `Matrix.IsSymm.maxEigenvalue_le_of_le`, `Matrix.IsSymm.maxEigenvalue_add_le`, `Matrix.IsSymm.minEigenvalue_one_add`, `Matrix.IsSymm.maxEigenvalue_one_add`, `Matrix.PosDef.spectralCond_inv`, `Matrix.PosDef.spectralCond_congr_orthogonal`, `Matrix.PosDef.spectralCond_mul_transpose_self_eq`, `Matrix.PosSemidef.spectralCond_one_add_le`, `Matrix.PosSemidef.spectralCond_one_add_eq_iff`, `Matrix.PosSemidef.maxEigenvalue_fromBlocks_le_add`, `Matrix.PosSemidef.maxEigenvalue_eq_l2_opNorm`.
- `Matrix.PosDef.posDef_add_mul_inv_mul_transpose`, `Matrix.PosDef.woodbury_inv`, `Matrix.PosDef.woodbury_inv_one`, `Matrix.PosDef.inv_sqrt_mul_add_mul_inv_sqrt`, `Matrix.PosDef.spectralCond_lowRankPrecond_le`, `Matrix.PosDef.spectralCond_lowRankPrecond_eq_iff`.
- `Matrix.rangeProjector`, `Matrix.complRangeProjector`, `Matrix.rangeProjector_mul_le`, `Matrix.rangeProjector_mul_eq_of_vecMul_injective`, `Matrix.rangeProjector_fromRows_one`, `Matrix.complRangeProjector_fromRows_one_le`, `Matrix.measurable_pinv`, `Matrix.measurable_rangeProjector`, `Matrix.measurable_complRangeProjector`.
- `Matrix.exists_woodbury_inv_witness_fin_two`, `Matrix.exists_rangeProjector_witness_fin_two`, `Matrix.exists_spectralCond_one_add_sharpness_witness_fin_two`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*


### Manteuffel Shifted Complex Ellipses and Chebyshev-Ellipse Polynomials

`PaperLib.NumericalAnalysis.LinearAlgebra.ManteuffelEllipse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ManteuffelEllipse.lean) · 36 public theorems · 6 definitions · 796 lines

General theory of shifted elliptical spectral regions in `ℂ` and Manteuffel's (1977) shifted Chebyshev-ellipse residual/amplification polynomials for nonsymmetric iterative linear solvers, proved under standard Lean axioms:

1. **Shifted elliptical domains**: `Complex.shiftedClosedEllipse`, `Complex.shiftedOpenEllipse`, and `Complex.shiftedEllipseBoundary` defined without division-by-zero degeneracies at minor axis `b = 0`, together with quadratic inequalities for `a, b > 0`, relation to `Complex.bernsteinEllipse`, compactness, openness, closure, frontier inclusion, and trigonometric boundary parametrization.
2. **Manteuffel shifted Chebyshev-ellipse polynomials**: `Polynomial.manteuffelFocalDist`, `Polynomial.manteuffelEllipsePoly`, and `Polynomial.manteuffelWeight` parameterized by any ellipse center `x₀ : ℝ` and semi-axes `0 ≤ b < a` with `x₀ + a < 1`, establishing `P_M(1) = 1`, the unconditional maximum-modulus contraction bound `‖P_M(z)‖ ≤ T_M(a / f) / T_M((1 - x₀) / f) < 1` over `shiftedClosedEllipse x₀ a b` (and across the real interval `[x₀ - a, 1)`), and exact factorization into `M` positive nodal SRJ weights.

**Main declarations**

- `Complex.shiftedClosedEllipse`, `Complex.shiftedOpenEllipse`, `Complex.shiftedEllipseBoundary`, `Complex.mem_shiftedClosedEllipse_iff_sq`, `Complex.mem_shiftedClosedEllipse_zero_minor`, `Complex.isCompact_shiftedClosedEllipse`, `Complex.isOpen_shiftedOpenEllipse`, `Complex.closure_shiftedOpenEllipse`, `Complex.frontier_shiftedOpenEllipse_subset`.
- `Polynomial.manteuffelFocalDist`, `Polynomial.manteuffelEllipsePoly`, `Polynomial.manteuffelEllipsePoly_eval_one`, `Polynomial.norm_eval_manteuffelEllipsePoly_le`, `Polynomial.manteuffel_ellipse_ratio_lt_one`, `Polynomial.norm_eval_manteuffelEllipsePoly_lt_one`, `Polynomial.abs_eval_manteuffelEllipsePoly_lt_one_of_mem_Ico`, `Polynomial.manteuffelWeight`, `Polynomial.manteuffelWeight_pos`, `Polynomial.manteuffelEllipsePoly_eq_srjAmplificationPoly`.
- `Polynomial.manteuffel_deg_one_witness`, `Polynomial.manteuffel_deg_two_witness`.

**Sources**: [Manteuffel 1977](https://doi.org/10.1007/bf01389971), *The Tchebychev iteration for nonsymmetric linear systems*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Mason & Handscomb 2002](https://doi.org/10.1201/9781420036114), *Chebyshev Polynomials*


### Adaptive Low-Rank Matrix Completion (Krishnamurthy–Singh)

`PaperLib.NumericalAnalysis.LinearAlgebra.MatrixCompletion.AdaptiveCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/MatrixCompletion/AdaptiveCompletion.lean) · 25 public theorems · 7 definitions · 1,485 lines

Flags: 1 formalization caveat

This module formalizes the Krishnamurthy–Singh adaptive column-space matrix completion algorithm (`PaperLib.Matrix.ksAdaptiveMatrixComplete`) inside `namespace PaperLib.Matrix`, together with deterministic query and rank bounds, the full probabilistic recovery guarantee under subspace coherence, and concrete positive and rank-budget sharpness witnesses:

1. **Algorithm and sampling space**: `PaperLib.Matrix.ksBlockSize` defines the column-wise uniform row sample budget `m₀ = ⌈12 μ₀ r log(2 r² / δ)⌉`, `PaperLib.Matrix.ksRowBlockMeasure` and `PaperLib.Matrix.ksMeasure` construct the uniform product sampling measures, `PaperLib.Matrix.ksBasisMatrix` packs the accumulated basis columns, and `PaperLib.Matrix.ksAdaptiveStep` / `PaperLib.Matrix.ksAdaptiveMatrixComplete` realize the adaptive `PaperLib.ProbabilityTheory.AdaptiveQueryTree` algorithm (with explicit domain guards and a direct full-query branch when `n ≤ m₀ + r`) independently of `M`.
2. **Deterministic query and rank bounds**: `PaperLib.Matrix.queryCount_ksAdaptiveMatrixComplete_le_nat` proves the unconditional bound `queryCount ≤ n * m₀ + 2 * n * r` via a telescoping rank-growth invariant along `seqFin`; `PaperLib.Matrix.queryCount_ksAdaptiveMatrixComplete_le` deduces the `36 μ₀ n r log²(2 r² / δ)` bound; and `PaperLib.Matrix.rank_eval_ksAdaptiveMatrixComplete_le` shows that outputs outside the full-matrix branch always have rank at most `r`.
3. **Probabilistic recovery via Matrix Chernoff and sequential supermartingale**: `PaperLib.Matrix.ksAdaptiveMatrixComplete_spec` combines orthonormal column-space extension, leverage-score monotonicity (`PaperLib.Matrix.leverageScore_eq_norm_sq_starProjection`, `PaperLib.Submodule.norm_sq_starProjection_mono`), the lower-tail Matrix Chernoff bound (`Matrix.probReal_minEigenvalue_sum_le_exp_div_three`), and the rank-budget sequential stopping-time theorem (`PaperLib.ProbabilityTheory.measureReal_seqRun_fail_le_of_rankBudget`) to prove exact recovery with probability at least `1 - δ`.
4. **Coherence and `r ≥ 2` corollaries, plus concrete witnesses**: `PaperLib.Matrix.ksAdaptiveMatrixComplete_of_coherence` and `PaperLib.Matrix.ksAdaptiveMatrixComplete_rank_ge_two` package the bound in terms of `PaperLib.Submodule.coherence`; concrete witnesses verify exact `Fin 2` rank-`1` recovery and sharpness when the rank budget `r` is set below `M.rank`.

**Main declarations**

- `PaperLib.Matrix.ksBlockSize`, `PaperLib.Matrix.ksBlockSize_def`, `PaperLib.Matrix.ksBlockSize_zero_left`.
- `PaperLib.Matrix.ksRowBlockMeasure`, `PaperLib.Matrix.ksRowBlockMeasure_def`, `PaperLib.Matrix.instIsProbabilityMeasureKsRowBlockMeasure`, `PaperLib.Matrix.ksMeasure`, `PaperLib.Matrix.ksMeasure_def`, `PaperLib.Matrix.ksMeasure_eq_pi`, `PaperLib.Matrix.instIsProbabilityMeasureKsMeasure`.
- `PaperLib.Matrix.ksBasisMatrix`, `PaperLib.Matrix.ksBasisMatrix_def`, `PaperLib.Matrix.ksBasisMatrix_apply`, `PaperLib.Matrix.ksAdaptiveStep`, `PaperLib.Matrix.ksAdaptiveStep_def`, `PaperLib.Matrix.ksAdaptiveMatrixComplete`, `PaperLib.Matrix.ksAdaptiveMatrixComplete_def`, `PaperLib.Matrix.ksAdaptiveMatrixComplete_zero_rank`, `PaperLib.Matrix.ksAdaptiveMatrixComplete_zero_dim`, `PaperLib.Matrix.ksAdaptiveMatrixComplete_of_one_le`, `PaperLib.Matrix.ksAdaptiveMatrixComplete_of_lt_one`, `PaperLib.Matrix.ksAdaptiveMatrixComplete_of_le`, `PaperLib.Matrix.ksAdaptiveMatrixComplete_of_lt`.
- `PaperLib.Matrix.queryCount_ksAdaptiveMatrixComplete_le_nat`, `PaperLib.Matrix.queryCount_ksAdaptiveMatrixComplete_le`, `PaperLib.Matrix.eval_ksAdaptiveMatrixComplete_of_le`, `PaperLib.Matrix.rank_eval_ksAdaptiveMatrixComplete_le`.
- `PaperLib.Matrix.ksAdaptiveMatrixComplete_spec`, `PaperLib.Matrix.ksAdaptiveMatrixComplete_of_coherence`, `PaperLib.Matrix.ksAdaptiveMatrixComplete_rank_ge_two`.
- `PaperLib.Matrix.ksAdaptiveMatrixComplete_witness_fin_two`, `PaperLib.Matrix.ksAdaptiveMatrixComplete_rank_budget_sharpness_fin_two`, `PaperLib.Matrix.ksAdaptiveMatrixComplete_rank_budget_sharpness`.

**Literature-linked results**

- *theorem, exact match* — Krishnamurthy-Singh adaptive column-space matrix completion algorithm, sampling block size, product sampling measure, and adaptive update step. (6 declarations; Krishnamurthy & Singh 2013)
- *theorem, exact match* — Deterministic query-count and rank bounds together with the probabilistic exact-recovery guarantee for Krishnamurthy-Singh adaptive matrix completion under bounded coherence. (5 declarations; Krishnamurthy & Singh 2013; Candès & Recht 2009)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Krishnamurthy & Singh 2013](https://doi.org/10.1184/r1/6475868), *Low-Rank Matrix and Tensor Completion via Adaptive Sampling*; [Candès & Recht 2009](https://doi.org/10.1007/s10208-009-9045-5), *Exact Matrix Completion via Convex Optimization*


### Subspace Coherence, Khatri–Rao Full Rank, and Column-Pivoted QR

`PaperLib.NumericalAnalysis.LinearAlgebra.MatrixCompletion.Coherence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/MatrixCompletion/Coherence.lean) · 36 public theorems · 6 definitions · 1,183 lines

Flags: 1 formalization caveat

This module develops subspace coherence in finite-dimensional Euclidean spaces (`namespace PaperLib.Submodule`) together with leverage-score bridges, Khatri–Rao full-column-rank criteria, and constructive greedy column-pivoted QR factorization (`namespace PaperLib.Matrix`) for low-rank matrix completion and tensor recovery.

**Main declarations**

- `PaperLib.Submodule.coherence`, `PaperLib.Submodule.coherence_def`, `PaperLib.Submodule.coherence_bot`, `PaperLib.Submodule.coherence_nonneg`, `PaperLib.Submodule.coherence_top`, `PaperLib.Submodule.sum_norm_sq_starProjection_single`, `PaperLib.Submodule.one_le_coherence`, `PaperLib.Submodule.coherence_le_card_div_finrank`, `PaperLib.Submodule.norm_sq_starProjection_single_le`, `PaperLib.Submodule.norm_starProjection_mono`, `PaperLib.Submodule.norm_sq_starProjection_mono`, `PaperLib.Submodule.norm_sq_apply_le_norm_sq_mul_starProjection`, `PaperLib.Submodule.norm_sq_apply_le_coherence`: subspace coherence `(n / r) * max_i ‖P_U e_i‖²` (guarded to `0` at `U = ⊥`), projection monotonicity under `V ≤ U`, range bounds `1 ≤ μ(U) ≤ n / r`, and unit-vector coordinate delocalization bounds.
- `PaperLib.Matrix.starProjection_range_toEuclideanLin_of_isUnitaryCols`, `PaperLib.Matrix.leverageScore_eq_norm_sq_starProjection`, `PaperLib.Matrix.coherence_range_toEuclideanLin_of_isUnitaryCols`, `PaperLib.Matrix.finrank_range_toEuclideanLin_eq_rank`: bridge between orthonormal-column bases (`Qᴴ * Q = 1`), orthogonal range projections `Q * Qᴴ`, row leverage scores, and subspace coherence.
- `PaperLib.Matrix.mulVec_injective_khatriRao`, `PaperLib.Matrix.mulVec_injective_khatriRao_of_injective`, `PaperLib.Matrix.rank_khatriRao_eq_card`: full column rank of the column-wise Khatri–Rao product `A.khatriRao B` over any integral domain (assuming nonzero columns in `A` and injective `B.mulVec`).
- `PaperLib.Matrix.colPivotPerm`, `PaperLib.Matrix.colPivotPerm_zero_left`, `PaperLib.Matrix.colPivotPerm_zero_right`, `PaperLib.Matrix.colPivotPerm_succ_succ_spec`, `PaperLib.Matrix.exists_qr_colPivot`, `PaperLib.Matrix.mulVec_injective_transpose_submatrix_colPivot`, `PaperLib.Matrix.exists_isUnit_row_submatrix_of_mulVec_injective`: constructive greedy column-pivoted Householder QR factorization (`Golub–Van Loan` Algorithm 5.4.1) and rank-revealing row/column submatrix selection.
- `PaperLib.Submodule.coherence_top_fin_two`, `PaperLib.Submodule.coherence_span_single_fin_two`, `PaperLib.Submodule.coherence_span_ones_fin_two`, `PaperLib.Matrix.mulVec_injective_khatriRao_fin_two`, `PaperLib.Matrix.not_mulVec_injective_khatriRao_zero_fin_two`, `PaperLib.Matrix.witnessTwoThree`, `PaperLib.Matrix.colPivotPerm_witness_fin_two_three`, `PaperLib.Matrix.exists_qr_colPivot_witness_fin_two_three`: concrete `Fin 2` / `Fin 3` sharpness and non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Candès-Recht subspace coherence parameter μ(U) and greedy column-pivoted QR permutation. (2 declarations; Candès & Recht 2009; Candès & Tao 2010; Businger & Golub 1965)
- *theorem, exact match* — Fundamental bounds 1 ≤ μ(U) ≤ n / dim(U), leverage-score identification for orthonormal bases, Khatri-Rao full-column-rank criterion, and constructive column-pivoted QR existence. (6 declarations; Candès & Recht 2009; Candès & Tao 2010; Kruskal 1977; Businger & Golub 1965)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Candès & Recht 2009](https://doi.org/10.1007/s10208-009-9045-5), *Exact Matrix Completion via Convex Optimization*; [Candès & Tao 2010](https://doi.org/10.1109/tit.2010.2044061), *The Power of Convex Relaxation: Near-Optimal Matrix Completion*; [Businger & Golub 1965](https://doi.org/10.1007/bf01436084), *Linear least squares solutions by Householder transformations*; [Kruskal 1977](https://doi.org/10.1016/0024-3795(77)90069-6), *Three-way arrays: rank and uniqueness of trilinear decompositions, with application to arithmetic complexity and statistics*


### Modified Jennrich Simultaneous Diagonalization and Sphere Non-Degeneracy

`PaperLib.NumericalAnalysis.LinearAlgebra.MatrixCompletion.Jennrich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/MatrixCompletion/Jennrich.lean) · 16 public theorems · 2 definitions · 930 lines

Deterministic modified Jennrich simultaneous diagonalization for rank-`r` matrix pairs `(T_u, T_v) = (A D_u B^T, A D_v B^T)` and almost-sure non-degeneracy of independent uniform unit sphere projections `(u, v) \in \mathbb{S}^{s-1} \times \mathbb{S}^{s-1}` under Kruskal rank at least `2`:

1. **Deterministic modified Jennrich recovery (`namespace PaperLib.Matrix`)**: Given `T_u, T_v \in \mathbb{R}^{n \times n}`, `PaperLib.Matrix.jennrichDecomp` forms `M = T_u T_v^+`, extracts the `r` distinct nonzero characteristic roots in sorted order when present, picks one nonzero eigenvector per eigenspace for `A_hat`, and solves `B_hat = (A_hat^+ T_u)^T`. Under full column rank of `A, B`, nonzero `du, dv`, and distinct eigenvalue ratios `du / dv`, `PaperLib.Matrix.jennrichDecomp_spec` proves exact recovery of `(A, B)` up to a shared column permutation and nonzero reciprocal column scalings `α_j β_j = (du)_{σ(j)}`, and `PaperLib.Matrix.jennrichDecomp_mulVec_injective` preserves full column rank.
2. **Almost-sure sphere projection non-degeneracy (`namespace PaperLib.ProbabilityTheory`)**: `PaperLib.ProbabilityTheory.jennrichGoodSet` is the Borel-measurable (open) subset of pairs `(u, v)` on `Metric.sphere (0 : EuclideanSpace ℝ (Fin s)) 1` for which every `⟨c_j, u⟩ ≠ 0`, `⟨c_j, v⟩ ≠ 0`, and all ratios `⟨c_i, u⟩ / ⟨c_i, v⟩` are pairwise distinct. Via the coordinate Beta law (`TauCeti.Probability.map_inner_uniformSphereMeasure`) and Fubini's theorem (`Measure.prod_apply`), any nonzero vector has a null equator (`PaperLib.ProbabilityTheory.uniformSphereMeasure_inner_eq_zero`), and `PaperLib.ProbabilityTheory.jennrichGoodSet_measureReal_eq_one_of_two_le_kruskalRank` establishes measure `1` whenever `2 ≤ Module.kruskalRank ℝ C_Sᵀ`.
3. **Concrete witnesses and sharpness**: Positive `Fin 2` recovery on non-diagonal factors, a sharpness counterexample with equal ratios `du = ![2, 2], dv = ![1, 1]` where `M = 2 • 1` has only one distinct nonzero eigenvalue, and a rank-deficient `Fin 2 × Fin 3` Kruskal-rank `2` witness for `jennrichGoodSet`.

**Main declarations**

- `PaperLib.Matrix.jennrichDecomp`, `PaperLib.Matrix.jennrichDecomp_def`, `PaperLib.Matrix.jennrichDecomp_zero_rank`, `PaperLib.Matrix.jennrichDecomp_spec`, `PaperLib.Matrix.jennrichDecomp_mulVec_injective`, `PaperLib.Matrix.jennrichDecomp_mul_transpose_eq`.
- `PaperLib.ProbabilityTheory.jennrichGoodSet`, `PaperLib.ProbabilityTheory.jennrichGoodSet_def`, `PaperLib.ProbabilityTheory.mem_jennrichGoodSet_iff`, `PaperLib.ProbabilityTheory.jennrichGoodSet_zero_rank`, `PaperLib.ProbabilityTheory.measurableSet_jennrichGoodSet`, `PaperLib.ProbabilityTheory.uniformSphereMeasure_inner_eq_zero`, `PaperLib.ProbabilityTheory.jennrichGoodSet_measure_compl_eq_zero`, `PaperLib.ProbabilityTheory.jennrichGoodSet_measureReal_eq_one`, `PaperLib.ProbabilityTheory.jennrichGoodSet_measureReal_eq_one_of_two_le_kruskalRank`.
- `PaperLib.Matrix.exists_jennrichDecomp_recovery_fin_two`, `PaperLib.Matrix.exists_jennrichDecomp_equal_ratio_fail_fin_two`, `PaperLib.ProbabilityTheory.exists_jennrichGoodSet_measureReal_eq_one_fin_two_three`.

**Literature-linked results**

- *theorem, exact match* — Deterministic modified Jennrich simultaneous-diagonalization factor recovery and non-degenerate projection pair set on the unit sphere. (2 declarations; Leurgans, Ross & Abel 1993; Kruskal 1977)
- *theorem, exact match* — Exact factor recovery for modified Jennrich simultaneous diagonalization and almost-sure non-degeneracy of independent uniform unit-sphere projections when Kruskal rank ≥ 2. (5 declarations; Leurgans, Ross & Abel 1993; Kruskal 1977)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Leurgans, Ross & Abel 1993](https://doi.org/10.1137/0614071), *A Decomposition for Three-Way Arrays*; [Kruskal 1977](https://doi.org/10.1016/0024-3795(77)90069-6), *Three-way arrays: rank and uniqueness of trilinear decompositions, with application to arithmetic complexity and statistics*


### Adaptive Query Trees and Sequential Product-Measure Supermartingales

`PaperLib.NumericalAnalysis.LinearAlgebra.MatrixCompletion.QueryTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/MatrixCompletion/QueryTree.lean) · 74 public theorems · 12 definitions · 1,322 lines

This module develops deterministic adaptive query trees and sequential product-measure supermartingale and stopping-time bounds used in adaptive matrix completion:

1. **Adaptive query trees and obliviousness (`PaperLib.ProbabilityTheory.AdaptiveQueryTree`)**: an inductive query-tree model over index type `ι`, answer type `Val`, and output type `Out`, together with path evaluation `eval`, query count `queryCount`, observed index set `observed`, the cardinality bound `card_observed_le_queryCount`, and non-peeking / obliviousness theorems (`eval_eq_of_eqOn`, `observed_eq_of_eqOn`, `queryCount_eq_of_eqOn`).
2. **Query-tree combinators**: monadic sequential composition (`bind`), index-reindexing (`liftIdx`), list-indexed and `Fin m`-indexed batch queries (`queryList`, `queryFin`), and fixed-horizon sequential state loops (`seqFin`) with full `@[simp, grind =]` evaluator laws and query bounds.
3. **Sequential product-measure supermartingales and rank-budget bounds (`PaperLib.ProbabilityTheory.seqRun`)**: sequential trajectories on `(i : Fin N) → α i` under `MeasureTheory.Measure.pi μ`, coordinate prefix-dependence (`seqRun_eq_of_eq_lt`, `seqRun_insertNth_of_le`), supermartingale expectation bounds (`integral_seqRun_le_of_step`, `integral_seqRun_le_of_step_finite`), rank-budget stopping-time failure bounds (`measureReal_seqRun_fail_le_of_rankBudget`), and first-failure stopping union bounds (`measureReal_seqRun_stoppedFail_le`).
4. **Concrete witnesses on `Bool` and `Fin 2`**: query-count equality and strict-inequality witnesses, obliviousness separation, exact rank-budget sharpness, multi-step rank-budget and supermartingale equality witnesses, and a counterexample showing necessity of the budget-full stability hypothesis.

**Main declarations**

- `PaperLib.ProbabilityTheory.AdaptiveQueryTree`, `PaperLib.ProbabilityTheory.AdaptiveQueryTree.eval`, `PaperLib.ProbabilityTheory.AdaptiveQueryTree.queryCount`, `PaperLib.ProbabilityTheory.AdaptiveQueryTree.observed`, `PaperLib.ProbabilityTheory.AdaptiveQueryTree.card_observed_le_queryCount`, `PaperLib.ProbabilityTheory.AdaptiveQueryTree.eval_eq_of_eqOn`, `PaperLib.ProbabilityTheory.AdaptiveQueryTree.observed_eq_of_eqOn`, `PaperLib.ProbabilityTheory.AdaptiveQueryTree.queryCount_eq_of_eqOn`.
- `PaperLib.ProbabilityTheory.AdaptiveQueryTree.bind`, `PaperLib.ProbabilityTheory.AdaptiveQueryTree.liftIdx`, `PaperLib.ProbabilityTheory.AdaptiveQueryTree.queryList`, `PaperLib.ProbabilityTheory.AdaptiveQueryTree.queryFin`, `PaperLib.ProbabilityTheory.AdaptiveQueryTree.seqFin`, `PaperLib.ProbabilityTheory.AdaptiveQueryTree.queryCount_seqFin_le_sum`, `PaperLib.ProbabilityTheory.AdaptiveQueryTree.queryCount_seqFin_le`.
- `PaperLib.ProbabilityTheory.seqRun`, `PaperLib.ProbabilityTheory.seqRun_eq_foldl`, `PaperLib.ProbabilityTheory.seqRun_eq_of_eq_lt`, `PaperLib.ProbabilityTheory.seqRun_insertNth_of_le`, `PaperLib.ProbabilityTheory.seqRun_insertNth_removeNth_of_le`, `PaperLib.ProbabilityTheory.integral_seqRun_le_of_step`, `PaperLib.ProbabilityTheory.integral_seqRun_le_of_step_finite`, `PaperLib.ProbabilityTheory.measureReal_seqRun_fail_le_of_rankBudget`, `PaperLib.ProbabilityTheory.seqRunFirstFail`, `PaperLib.ProbabilityTheory.seqRun_fail_eq_iUnion_firstFail`, `PaperLib.ProbabilityTheory.pairwise_disjoint_seqRunFirstFail`, `PaperLib.ProbabilityTheory.measureReal_seqRun_fail_eq_sum_firstFail`, `PaperLib.ProbabilityTheory.measureReal_seqRun_firstFail_le`, `PaperLib.ProbabilityTheory.measureReal_seqRun_stoppedFail_le`.
- `PaperLib.ProbabilityTheory.exists_adaptiveQueryTree_card_observed_eq_queryCount_fin_two`, `PaperLib.ProbabilityTheory.exists_adaptiveQueryTree_card_observed_lt_queryCount_fin_two`, `PaperLib.ProbabilityTheory.exists_adaptiveQueryTree_oblivious_separation_fin_two`, `PaperLib.ProbabilityTheory.exists_measureReal_seqRun_fail_eq_rankBudget_fin_two`, `PaperLib.ProbabilityTheory.exists_measureReal_seqRun_fail_strict_rankBudget_fin_two`, `PaperLib.ProbabilityTheory.exists_measureReal_seqRun_fail_gt_of_not_budgetFull_fin_two`, `PaperLib.ProbabilityTheory.exists_measureReal_seqRun_stoppedFail_eq_fin_two`, `PaperLib.ProbabilityTheory.exists_integral_seqRun_eq_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Inductive adaptive query trees (evaluation, query complexity, observed indices, monadic bind) and sequential product-measure run/first-failure events. (7 declarations; Krishnamurthy & Singh 2013)
- *theorem, exact match* — Observed-set cardinality bound, sequential product-measure supermartingale expectation inequality, and first-failure / rank-budget union bounds for adaptive matrix completion. (5 declarations; Krishnamurthy & Singh 2013)

**Sources**: Rudin 1991, *Functional Analysis*; [Krishnamurthy & Singh 2013](https://doi.org/10.1184/r1/6475868), *Low-Rank Matrix and Tensor Completion via Adaptive Sampling*


### Matrix-Valued Frobenius Least Squares, Real Stacking, and Box Projection

`PaperLib.NumericalAnalysis.LinearAlgebra.MatrixLeastSquares` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/MatrixLeastSquares.lean) · 37 public theorems · 6 definitions · 714 lines

This module develops matrix-valued Frobenius Tikhonov regularization, complex-to-real block-column stacking, and entrywise Frobenius box projection over `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`):

1. **Block Frobenius identities (`Matrix.frobenius_norm_sq_fromCols`, `Matrix.frobenius_norm_sq_fromRows`)**: additivity of the squared Frobenius norm across horizontal and vertical block partitions.
2. **Complex-to-real block-column stacking (`Matrix.realStack`)**: stacking real and imaginary parts vertically via `Matrix.fromRows (X.map RCLike.re) (X.map RCLike.im)`, multiplication compatibility `(A * X).realStack = A.realify * X.realStack`, Frobenius norm preservation `‖X.realStack‖ ^ 2 = ‖X‖ ^ 2`, and Frobenius norm doubling `‖A.realify‖ ^ 2 = 2 * ‖A‖ ^ 2`.
3. **Matrix Frobenius Tikhonov regularization (`Matrix.frobeniusRidgeObj`, `Matrix.frobeniusRidgeSol`, `Matrix.frobeniusRidgeObj_sub_frobeniusRidgeSol`, `Matrix.isLeast_frobeniusRidgeObj`, `Matrix.frobeniusRidgeObj_eq_iff`)**: exact quadratic excess identities and unique global minimality for `‖A * X - B‖ ^ 2 + lam * ‖X - X₀‖ ^ 2`.
4. **Two-block right-multiplication Frobenius ridge regularization (`Matrix.frobeniusTwoBlockRightRidgeObj`, `Matrix.frobeniusTwoBlockRightRidgeSol`, `Matrix.frobeniusTwoBlockRightRidgeObj_sub_sol`, `Matrix.isLeast_frobeniusTwoBlockRightRidgeObj`, `Matrix.frobeniusTwoBlockRightRidgeObj_eq_iff`)**: exact quadratic excess and unique global minimality for `‖Y₁ - H * X₁‖ ^ 2 + ‖Y₂ - H * X₂‖ ^ 2 + gam * ‖H‖ ^ 2`.
5. **Entrywise Frobenius box projection (`Matrix.complexBoxClamp`)**: entrywise clamping of real and imaginary parts onto `[-B, B]` (`0 ≤ B`), variational characterization, and unique global Frobenius distance minimization on `{Z | ∀ i j, |(Z i j).re| ≤ B ∧ |(Z i j).im| ≤ B}`.

**Main declarations**

- `Matrix.frobenius_norm_sq_fromCols`, `Matrix.frobenius_norm_sq_fromRows`: horizontal and vertical block Frobenius norm additivity.
- `Matrix.realStack`, `Matrix.realStack_mul`, `Matrix.frobenius_norm_sq_realStack`, `Matrix.frobenius_norm_sq_realify`: vertical real-imaginary matrix stacking and realification norm scaling.
- `Matrix.frobeniusRidgeObj`, `Matrix.frobeniusRidgeSol`, `Matrix.frobeniusRidgeObj_sub_frobeniusRidgeSol`, `Matrix.isLeast_frobeniusRidgeObj`, `Matrix.frobeniusRidgeObj_eq_iff`: matrix Frobenius ridge regularization.
- `Matrix.frobeniusTwoBlockRightRidgeObj`, `Matrix.frobeniusTwoBlockRightRidgeSol`, `Matrix.frobeniusTwoBlockRightRidgeObj_sub_sol`, `Matrix.isLeast_frobeniusTwoBlockRightRidgeObj`, `Matrix.frobeniusTwoBlockRightRidgeObj_eq_iff`: two-block right-multiplication ridge regularization.
- `Matrix.complexBoxClamp`, `Matrix.complexBoxClamp_mem`, `Matrix.isMinOn_frobenius_complexBoxClamp_iff`: unique Frobenius projection onto complex entrywise boxes.

**Literature-linked results**

- *theorem, exact match* — Complex-to-real stacking, matrix Frobenius Tikhonov ridge objective and closed-form solution, two-block right ridge regression, and entrywise complex box projection. (6 declarations; Björck 1996; Hansen 1998)
- *theorem, exact match* — Block Frobenius norm additivity, unique global optimality of Frobenius ridge and two-block right-ridge estimators, and variational characterization of complex box projection. (6 declarations; Björck 1996; Golub & Van Loan 2013)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Hansen 1998](https://doi.org/10.1137/1.9780898719697), *Rank-Deficient and Discrete Ill-Posed Problems*


### Principal Matrix Logarithm: Holomorphic Calculus, Scaling and Squaring, and Scaled DB

`PaperLib.NumericalAnalysis.LinearAlgebra.MatrixLogarithmScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/MatrixLogarithmScaling.lean) · 37 public theorems · 4 definitions · 1,157 lines

Flags: 1 formalization caveat

This module develops the holomorphic functional calculus characterization, convergent power series, inverse scaling-and-squaring identities, and determinantal-scaled Denman–Beavers square-root iteration for the canonical principal matrix logarithm `PaperLib.LieAlgebra.principalMatrixLog`.

**Main declarations**

- `LieAlgebra.principalMatrixLog_eq_holoCalc`, `LieAlgebra.spectrum_principalMatrixLog`, `LieAlgebra.eigenvalue_im_lt_pi_of_spectrum_slitPlane`, `LieAlgebra.principalMatrixLog_unique_of_exp`, `LieAlgebra.principalMatrixLog_unique_of_exp_spectrum`.
- `LieAlgebra.spectrum_one_sub_subset_slitPlane_of_ball`, `LieAlgebra.exp_principalMatrixLog_one_sub_of_ball`, `LieAlgebra.neg_principalMatrixLog_one_sub_eq_tsum`, `LieAlgebra.principalMatrixLog_one_add_eq_tsum`, `LieAlgebra.neg_principalMatrixLog_one_sub_eq_tsum_of_spectralRadius_lt_one`, `LieAlgebra.principalMatrixLog_one_add_eq_tsum_of_spectralRadius_lt_one`.
- `NumericalAnalysis.principalMatrixRootPow2`, `NumericalAnalysis.principalMatrixRootPow2_def`, `NumericalAnalysis.isUnit_principalMatrixRootPow2`, `NumericalAnalysis.principalMatrixRootPow2_zero`, `NumericalAnalysis.principalMatrixRootPow2_succ_sq`, `NumericalAnalysis.principalMatrixRootPow2_pow`, `NumericalAnalysis.spectrum_principalMatrixRootPow2`, `NumericalAnalysis.abs_arg_mem_spectrum_principalMatrixRootPow2_lt`, `NumericalAnalysis.spectrum_principalMatrixRootPow2_subset_slitPlane`, `NumericalAnalysis.principalMatrixLog_eq_two_pow_smul_principalMatrixRootPow2`, `NumericalAnalysis.principalMatrixLog_eq_two_pow_smul_of_pow_eq_of_exp`, `NumericalAnalysis.principalMatrixLog_eq_two_pow_smul_of_pow_eq_of_abs_arg_lt`.
- `NumericalAnalysis.scaledDenmanBeaversFactor`, `NumericalAnalysis.scaledDenmanBeaversFactor_def`, `NumericalAnalysis.scaledDenmanBeaversFactor_ne_zero`, `NumericalAnalysis.scaledDenmanBeaversStep`, `NumericalAnalysis.scaledDenmanBeaversStep_def`, `NumericalAnalysis.scaledDenmanBeaversStep_fst`, `NumericalAnalysis.scaledDenmanBeaversStep_snd`, `NumericalAnalysis.scaledDenmanBeaversSeq`, `NumericalAnalysis.scaledDenmanBeaversSeq_zero`, `NumericalAnalysis.scaledDenmanBeaversSeq_succ`, `NumericalAnalysis.scaledDenmanBeaversStep_commute`, `NumericalAnalysis.scaledDenmanBeaversStep_fst_eq`, `NumericalAnalysis.scaledDenmanBeaversStep_fst_mul_inv_snd`, `NumericalAnalysis.scaledDenmanBeaversSeq_invariant`, `NumericalAnalysis.scaledDenmanBeaversSeq_fst_mul_inv_snd`, `NumericalAnalysis.scaledDenmanBeaversStep_fixed_sq`, `NumericalAnalysis.scaledDenmanBeaversSeq_diagonal_four_one_witness`, `NumericalAnalysis.principalMatrixLog_branch_cut_sharpness_witness`.

**Literature-linked results**

- *theorem, exact match* — Repeated principal matrix square roots and determinantal-scaled Denman-Beavers square-root iteration. (4 declarations; Higham 2008; Denman & Beavers 1976)
- *theorem, exact match* — Riesz-Dunford functional calculus identification and uniqueness of the principal matrix logarithm, Mercator series convergence on the spectral unit disk, and Denman-Beavers commutativity and product invariants. (7 declarations; Higham 2008; Al-Mohy & Higham 2012; Denman & Beavers 1976)

**Sources**: [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Denman & Beavers 1976](https://doi.org/10.1016/0096-3003(76)90020-5), *The matrix sign function and computations in systems*; [Al-Mohy & Higham 2012](https://doi.org/10.1137/110852553), *Improved Inverse Scaling and Squaring Algorithms for the Matrix Logarithm*


### Logarithmic Backward-Error Majorant $\tilde{h}_{m+2}$ and Admissible Thresholds $\theta_m(\tau)$

`PaperLib.NumericalAnalysis.LinearAlgebra.MatrixPhi.BackwardError` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/MatrixPhi/BackwardError.lean) · 32 public theorems · 6 definitions · 781 lines

Flags: 1 formalization caveat

This module develops the formal logarithmic backward-error series coefficients, the Al-Mohy--Higham nonnegative scalar majorant $\tilde{h}_{m+2}$, and admissible step-size thresholds $\theta_m(\tau)$:

1. **Formal logarithmic backward-error series $h_{m+2}(Z) = \log(1 + E_m(Z))$**: rational coefficients $c_{m,k} = \sum_{j=1}^k \frac{(-1)^{j-1}}{j} [Z^k](E_m(Z)^j)$, vanishing for $k < m + 2$, exact leading term $c_{m,m+2} = -((m + 2)!)^{-1}$, and coefficient comparison against $\widetilde{E}_m(Z) = \sum_{n=0}^\infty |d_{m,n}| Z^n$.
2. **Al-Mohy--Higham majorant $\tilde{h}_{m+2}$ and thresholds $\theta_m(\tau)$**: convergence domain $\mathcal{D}_m$, lower bound $r^{m+1}/(m + 2)! \le \tilde{h}_{m+2}(r)$, strict monotonicity on $\mathcal{D}_m$, continuity on $[0, R]$ for $R \in \mathcal{D}_m$, logarithmic domination $r \tilde{h}_{m+2}(r) \le -\log(1 - W_m(r))$ when $W_m(r) < 1$, partial-sum supremum thresholds $\theta_m(\tau)$, and verification that $W_m(\theta_m(2^{-53})) < 1$ for all $m \le 49$.

**Main definitions**

- `PaperLib.NumericalAnalysis.phiLogCoeff`: rational coefficients $c_{m,k}$ of $\log(1 + E_m(Z))$.
- `PaperLib.NumericalAnalysis.absExpTaylorErrSeries`: formal power series $\widetilde{E}_m(Z) = \sum_{n=0}^\infty |d_{m,n}| Z^n$.
- `PaperLib.NumericalAnalysis.phiBackwardErrorMajorant`, `PaperLib.NumericalAnalysis.phiBackwardErrorDomain`: Al-Mohy--Higham scalar backward-error majorant $\tilde{h}_{m+2}(r)$ and its convergence domain $\mathcal{D}_m$.
- `PaperLib.NumericalAnalysis.phiBackwardErrorThreshold`: admissible backward-error step threshold $\theta_m(\tau)$.

**Main results**

- `PaperLib.NumericalAnalysis.phiLogCoeff_def`, `PaperLib.NumericalAnalysis.phiLogCoeff_zero`, `PaperLib.NumericalAnalysis.phiLogCoeff_eq_zero_of_lt`, `PaperLib.NumericalAnalysis.phiLogCoeff_succ_succ`, `PaperLib.NumericalAnalysis.absExpTaylorErrSeries_def`, `PaperLib.NumericalAnalysis.coeff_absExpTaylorErrSeries`, `PaperLib.NumericalAnalysis.abs_phiLogCoeff_le`, `PaperLib.NumericalAnalysis.abs_cast_phiLogCoeff_le`.
- `PaperLib.NumericalAnalysis.phiBackwardErrorMajorant_def`, `PaperLib.NumericalAnalysis.phiBackwardErrorDomain_def`, `PaperLib.NumericalAnalysis.mem_phiBackwardErrorDomain_iff`, `PaperLib.NumericalAnalysis.zero_mem_phiBackwardErrorDomain`, `PaperLib.NumericalAnalysis.phiBackwardErrorMajorant_zero`, `PaperLib.NumericalAnalysis.phiBackwardErrorMajorant_nonneg`, `PaperLib.NumericalAnalysis.pow_div_factorial_le_phiBackwardErrorMajorant`, `PaperLib.NumericalAnalysis.phiBackwardErrorMajorant_pos`, `PaperLib.NumericalAnalysis.phiBackwardErrorDomain_downward_closed`, `PaperLib.NumericalAnalysis.phiBackwardErrorMajorant_strictMonoOn`, `PaperLib.NumericalAnalysis.phiBackwardErrorMajorant_monoOn`, `PaperLib.NumericalAnalysis.phiBackwardErrorMajorant_continuousOn`, `PaperLib.NumericalAnalysis.mem_phiBackwardErrorDomain_of_expTaylorErrMajorant_lt_one`, `PaperLib.NumericalAnalysis.mul_phiBackwardErrorMajorant_le_neg_log`, `PaperLib.NumericalAnalysis.summable_and_phiBackwardErrorMajorant_le_iff`, `PaperLib.NumericalAnalysis.phiBackwardErrorThreshold_def`, `PaperLib.NumericalAnalysis.phiBackwardErrorThreshold_nonneg`, `PaperLib.NumericalAnalysis.phiBackwardErrorThreshold_le_rpow`, `PaperLib.NumericalAnalysis.phiBackwardErrorThreshold_mem_domain`, `PaperLib.NumericalAnalysis.phiBackwardErrorMajorant_threshold_le`, `PaperLib.NumericalAnalysis.le_phiBackwardErrorThreshold_iff`, `PaperLib.NumericalAnalysis.phiBackwardErrorThreshold_pos`, `PaperLib.NumericalAnalysis.expTaylorErrMajorant_le_pow_div_factorial_mul_exp`, `PaperLib.NumericalAnalysis.expTaylorErrMajorant_phiBackwardErrorThreshold_lt_one`.

**Literature-linked results**

- *theorem, exact match* — Proves vanishing for k &lt; m + 2 and exact leading term −1/(m+2)!, coefficient comparison, monotonicity and continuity of h̃_{m+2}, logarithmic domination by −log(1 − W_m(r)), and strict admissibility of θ_m(τ). (9 declarations; Al-Mohy & Higham 2011)

**Sources**: [Al-Mohy & Higham 2011](https://doi.org/10.1137/100788860), *Computing the Action of the Matrix Exponential, with an Application to Exponential Integrators*; [Al-Mohy & Higham 2009](https://doi.org/10.1137/09074721x), *A New Scaling and Squaring Algorithm for the Matrix Exponential*


### Unconditional Banach-Algebra Backward-Error Bounds for $\varphi_1$ Algorithms

`PaperLib.NumericalAnalysis.LinearAlgebra.MatrixPhi.BackwardErrorBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/MatrixPhi/BackwardErrorBounds.lean) · 23 public theorems · 3 definitions · 1,060 lines

This module establishes unconditional Banach-algebra backward-error convergence, norm bounds, analytic continuation across $\mathcal{D}_m$, and step-size equivalences for truncated-Taylor $\varphi_1$ algorithms:

1. **Banach-algebra backward-error series $\Delta x = \sum_{k=0}^\infty c_{m,k+m+2} x^{k+m+2}$**: absolute convergence and bound $\|\Delta x\| \le \|x\| \tilde{h}_{m+2}(\alpha_p(x)) \le \|x\| \tilde{h}_{m+2}(\theta)$ whenever $1 \le p$, $p(p - 1) \le m + 2$, and $\alpha_p(x) \le \theta \in \mathcal{D}_m$; identification $\Delta x = h_{m+2}(x)$ when $W_m(\alpha_p(x)) < 1$; and analytic continuation proving $\exp(x + \Delta x) = \tilde{T}_m(x)$ across all of $\mathcal{D}_m$.
2. **Algorithmic backward-error corollaries and optimal step characterizations**: scaling-and-modified-squaring and scaling-and-sum backward-error bounds and telescoping identities, matrix-vector backward error under the matrix $1$-norm, optimal integer step equivalences, and a nontrivial `Fin 2` witness.

**Main definitions**

- `PaperLib.NumericalAnalysis.phiBackwardErrorSeries`: logarithmic backward-error power series $\Delta x = \sum_{k=0}^\infty c_{m, k+m+2} x^{k+m+2}$.

**Main results**

- `PaperLib.NumericalAnalysis.phiBackwardErrorSeries_def`, `PaperLib.NumericalAnalysis.phiBackwardErrorSeries_zero`, `PaperLib.NumericalAnalysis.commute_phiBackwardErrorSeries`, `PaperLib.NumericalAnalysis.commute_phiBackwardErrorSeries_self`: unfolding, zero evaluation, and commutation preservation.
- `PaperLib.NumericalAnalysis.hasSum_phiBackwardErrorSeries`, `PaperLib.NumericalAnalysis.norm_phiBackwardErrorSeries_le`, `PaperLib.NumericalAnalysis.norm_phiBackwardErrorSeries_le_majorant`, `PaperLib.NumericalAnalysis.phiBackwardErrorSeries_eq_phiBackwardError`, `PaperLib.NumericalAnalysis.exp_add_phiBackwardErrorSeries`: Banach-algebra convergence, Al-Mohy–Higham norm bounds, identification with `PaperLib.NumericalAnalysis.phiBackwardError`, and analytic continuation across $\mathcal{D}_m$.
- `PaperLib.NumericalAnalysis.norm_scalingSquaring_backwardError_le`, `PaperLib.NumericalAnalysis.mul_phiScalingSquaring_eq_exp_add_sub_one`, `PaperLib.NumericalAnalysis.phiScalingSquaring_mul_eq_exp_add_sub_one`, `PaperLib.NumericalAnalysis.scalingSquaring_backwardError_eq_phiBackwardError`, `PaperLib.NumericalAnalysis.norm_scalingSum_backwardError_le`, `PaperLib.NumericalAnalysis.mul_phiScalingSum_eq_exp_add_sub_one`, `PaperLib.NumericalAnalysis.phiScalingSum_mul_eq_exp_add_sub_one`, `PaperLib.NumericalAnalysis.scalingSum_backwardError_eq_phiBackwardError`, `PaperLib.NumericalAnalysis.matrix_mulVec_phiScalingSumVec_backwardError`: scaling-and-modified-squaring and scaling-and-sum backward-error bounds, exact exponential identities, and matrix $1$-norm vector-action backward error.
- `PaperLib.NumericalAnalysis.two_pow_inv_mul_le_iff`, `PaperLib.NumericalAnalysis.two_pow_inv_mul_le_threshold_iff`, `PaperLib.NumericalAnalysis.nat_inv_mul_le_iff`, `PaperLib.NumericalAnalysis.nat_inv_mul_le_threshold_iff`: optimal integer scaling-step characterizations.
- `PaperLib.NumericalAnalysis.exists_nonDiag_phiBackwardErrorSeries_fin_two`: nontrivial `Fin 2` witness under the matrix $1$-norm.

**Literature-linked results**

- *theorem, exact match* — Proves summability and α_p majorant norm bounds on the backward-error series, extends exp(x + Δx) = T̃_m(x) to all of D_m by analytic continuation, and derives backward-error bounds for scaling-and-modified-squaring and scaling-and-sum φ_1 algorithms. (9 declarations; Al-Mohy & Higham 2011)

**Sources**: [Al-Mohy & Higham 2011](https://doi.org/10.1137/100788860), *Computing the Action of the Matrix Exponential, with an Application to Exponential Integrators*; [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices*


### $\alpha_p$ Power Bounds, Truncated Exponential Error Series, and Logarithmic Inversion

`PaperLib.NumericalAnalysis.LinearAlgebra.MatrixPhi.ErrorSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/MatrixPhi/ErrorSeries.lean) · 33 public theorems · 6 definitions · 784 lines

This module establishes the spectral and power-norm prerequisites for backward error analysis of truncated-Taylor $\varphi_1$ and exponential integrators:

1. **Sylvester coin lemma and $\alpha_p$-norm parameter**: every $k \ge p(p-1)$ ($p \ge 1$) is a nonnegative integer combination $i p + j (p + 1)$, yielding $\alpha_p(a) = \max(\|a^p\|^{1/p}, \|a^{p+1}\|^{1/(p+1)})$, power bounds $\|a^k\| \le \alpha_p(a)^k \le \|a\| \alpha_p(a)^{k-1}$, and the Gelfand spectral-radius bound $\rho_{\mathrm{G}}(a) \le \alpha_p(a)$.
2. **Exact backward-error remainder series and majorant $W_m$**: exact rational coefficients $d_{m,j} = (-1)^{j-m-1} / ((m+1)!(j-m-2)! j)$ ($j \ge m + 2$) of $\exp(-x)\tilde{T}_m(x) - 1$, Banach-algebra convergence, and the entire nonnegative majorant $W_m(r) = \sum_{j=m+2}^\infty |d_{m,j}| r^j \le r^{m+2} e^r$.
3. **Analytic inversion on $\rho_{\mathrm{G}}(y - 1) < 1$ and $h_{m+2}$**: analytic continuation proving $\exp(\log y) = y$ whenever $\mathrm{gelfandRadius}(y - 1) < 1$ in any real Banach algebra, yielding $\tilde{T}_m(x) = \exp(x + h_{m+2}(x))$ on $\Omega_m$ (including spectral radius $< 1$ on complex matrices).

**Main definitions**

- `PaperLib.NumericalAnalysis.alphaParam`: Al-Mohy--Higham norm-power parameter $\alpha_p(a)$.
- `PaperLib.NumericalAnalysis.expTaylorErrPoly`, `PaperLib.NumericalAnalysis.expTaylorErrSeries`, `PaperLib.NumericalAnalysis.expTaylorErrCoeff`, `PaperLib.NumericalAnalysis.expTaylorErrMajorant`: truncated exponential remainder polynomial, formal power series $\exp(-X)\tilde{T}_m(X) - 1$, rational coefficients $d_{m,j}$, and entire scalar majorant $W_m(r)$.
- `PaperLib.NumericalAnalysis.phiBackwardError`: logarithmic backward-error perturbation $h_{m+2}(x) = \log(\exp(-x)\tilde{T}_m(x))$.

**Main results**

- `PaperLib.NumericalAnalysis.exists_mul_add_mul_succ_eq`, `PaperLib.NumericalAnalysis.alphaParam_def`, `PaperLib.NumericalAnalysis.alphaParam_zero`, `PaperLib.NumericalAnalysis.alphaParam_of_pos`, `PaperLib.NumericalAnalysis.alphaParam_nonneg`, `PaperLib.NumericalAnalysis.alphaParam_le_norm`, `PaperLib.NumericalAnalysis.alphaParam_one`, `PaperLib.NumericalAnalysis.alphaParam_smul`, `PaperLib.NumericalAnalysis.norm_pow_le_alphaParam_pow`, `PaperLib.NumericalAnalysis.norm_pow_le_norm_mul_alphaParam_pow_pred`, `PaperLib.NumericalAnalysis.gelfandRadius_le_alphaParam`.
- `PaperLib.NumericalAnalysis.expTaylorErrCoeff_def`, `PaperLib.NumericalAnalysis.expTaylorErrCoeff_zero`, `PaperLib.NumericalAnalysis.expTaylorErrCoeff_eq_zero_of_le`, `PaperLib.NumericalAnalysis.expTaylorErrCoeff_of_ge`, `PaperLib.NumericalAnalysis.abs_expTaylorErrCoeff_le`, `PaperLib.NumericalAnalysis.hasSum_exp_neg_mul_expTaylor_sub_one`, `PaperLib.NumericalAnalysis.expTaylorErrMajorant_def`, `PaperLib.NumericalAnalysis.expTaylorErrMajorant_zero`, `PaperLib.NumericalAnalysis.summable_expTaylorErrMajorant`, `PaperLib.NumericalAnalysis.expTaylorErrMajorant_nonneg`, `PaperLib.NumericalAnalysis.expTaylorErrMajorant_mono`, `PaperLib.NumericalAnalysis.expTaylorErrMajorant_le_pow_mul_exp`, `PaperLib.NumericalAnalysis.norm_exp_neg_mul_expTaylor_sub_one_le_majorant`, `PaperLib.NumericalAnalysis.gelfandRadius_exp_neg_mul_expTaylor_sub_one_lt_one`.
- `PaperLib.NumericalAnalysis.exp_log_of_gelfandRadius_sub_one_lt_one`, `PaperLib.NumericalAnalysis.phiBackwardError_def`, `PaperLib.NumericalAnalysis.phiBackwardError_zero`, `PaperLib.NumericalAnalysis.commute_phiBackwardError_self`, `PaperLib.NumericalAnalysis.exp_add_phiBackwardError`, `PaperLib.NumericalAnalysis.gelfandRadius_lt_one_iff_spectralRadius_lt_one`, `PaperLib.NumericalAnalysis.matrix_exp_add_phiBackwardError_of_spectralRadius_lt_one`, `PaperLib.NumericalAnalysis.exp_add_phiBackwardError_of_majorant_lt_one`.

**Literature-linked results**

- *theorem, exact match* — Proves Sylvester's coin representation for k ≥ p(p−1), derives α_p power and Gelfand spectral-radius bounds, proves the exact remainder coefficients and W_m bound, and proves exp(x + PaperLib.NumericalAnalysis.phiBackwardError) = T̃_m(x) when spectral radius or majorant is &lt; 1. (9 declarations; Al-Mohy & Higham 2009)

**Sources**: [Al-Mohy & Higham 2009](https://doi.org/10.1137/09074721x), *A New Scaling and Squaring Algorithm for the Matrix Exponential*; [Al-Mohy & Higham 2011](https://doi.org/10.1137/100788860), *Computing the Action of the Matrix Exponential, with an Application to Exponential Integrators*


### Vector $\ell^1$ Norm, Matrix $1$-Norm, and Scoped `PaperLib.Matrix.Norms.L1Operator` Instances

`PaperLib.NumericalAnalysis.LinearAlgebra.MatrixPhi.OneNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/MatrixPhi/OneNorm.lean) · 55 public theorems · 13 definitions · 810 lines

This module develops the induced vector $\ell^1$ norm `PaperLib.Matrix.vecNormL1` over arbitrary normed types, extends the maximum absolute column-sum norm `Matrix.maxColL1Norm` (from `PaperLib.Analysis.Matrix.OperatorNormSchur` and `PaperLib.NumericalAnalysis.LinearAlgebra.GohbergSemencul`) with algebraic, matrix-power, vector-action, and $\ell^\infty$-equivalence bounds, and endows finite matrices with the scoped `PaperLib.Matrix.Norms.L1Operator` normed group, normed space, normed ring, normed algebra, and completeness instances whose topology and uniformity coincide definitionally with the native product matrix topology and uniformity.

**Main definitions**

- **Vector $\ell^1$ norm**: `PaperLib.Matrix.vecNormL1`.
- **Scoped `PaperLib.Matrix.Norms.L1Operator` instances and topology**: `PaperLib.Matrix.l1OpUniformSpace`, `PaperLib.Matrix.l1OpTopologicalSpace`, `PaperLib.Matrix.l1OpSeminormedAddCommGroup`, `PaperLib.Matrix.l1OpNormedAddCommGroup`, `PaperLib.Matrix.l1OpNormedSpace`, `PaperLib.Matrix.l1OpNonUnitalSemiNormedRing`, `PaperLib.Matrix.l1OpSemiNormedRing`, `PaperLib.Matrix.l1OpNonUnitalNormedRing`, `PaperLib.Matrix.l1OpNormedRing`, `PaperLib.Matrix.l1OpNormedAlgebra`.
- **Concrete `Fin 2` witnesses**: `PaperLib.Matrix.oneNormSepWitness`, `PaperLib.Matrix.oneNormAttainVec`.

**Main results**

- **Vector $\ell^1$ norm**: `PaperLib.Matrix.vecNormL1_def`, `PaperLib.Matrix.vecNormL1_zero`, `PaperLib.Matrix.vecNormL1_neg`, `PaperLib.Matrix.vecNormL1_smul`, `PaperLib.Matrix.vecNormL1_nonneg`, `PaperLib.Matrix.norm_apply_le_vecNormL1`, `PaperLib.Matrix.vecNormL1_eq_zero_iff`, `PaperLib.Matrix.vecNormL1_add_le`, `PaperLib.Matrix.vecNormL1_sub_le`, `PaperLib.Matrix.vecNormL1_sub_comm`, `PaperLib.Matrix.vecNormL1_sum_le`, `PaperLib.Matrix.vecNormL1_single`, `PaperLib.Matrix.vecNormL1_eq_piLp_norm`.
- **Induced matrix $1$-norm API**: `PaperLib.Matrix.maxRowL1Norm_eq_linfty_opNorm`, `PaperLib.Matrix.maxColL1Norm_eq_linfty_opNorm_transpose`, `PaperLib.Matrix.maxColL1Norm_sum_le`, `PaperLib.Matrix.maxColL1Norm_eq_zero_iff`, `PaperLib.Matrix.norm_apply_le_maxColL1Norm`, `PaperLib.Matrix.maxColL1Norm_one_le`, `PaperLib.Matrix.maxColL1Norm_diagonal`, `PaperLib.Matrix.maxColL1Norm_replicateCol`, `PaperLib.Matrix.maxColL1Norm_replicateRow`, `PaperLib.Matrix.maxColL1Norm_pow_le`, `PaperLib.Matrix.vecNormL1_mulVec_le_maxColL1Norm`, `PaperLib.Matrix.exists_unit_vecNormL1_mulVec_eq_maxColL1Norm`, `PaperLib.Matrix.maxColL1Norm_le_card_mul_maxRowL1Norm`, `PaperLib.Matrix.maxRowL1Norm_le_card_mul_maxColL1Norm`.
- **Scoped `PaperLib.Matrix.Norms.L1Operator` topology and operator bounds**: `PaperLib.Matrix.isUniformInducing_transpose`, `PaperLib.Matrix.l1OpUniformSpace_eq`, `PaperLib.Matrix.l1OpTopologicalSpace_eq`, `PaperLib.Matrix.l1OpIsBoundedSMul`, `PaperLib.Matrix.l1OpNormSMulClass`, `PaperLib.Matrix.l1OpNormOneClass`, `PaperLib.Matrix.l1OpCompleteSpace`, `PaperLib.Matrix.l1_opNorm_def`, `PaperLib.Matrix.l1_opNNNorm_def`, `PaperLib.Matrix.l1_opNorm_one_le`, `PaperLib.Matrix.l1_opNorm_diagonal`, `PaperLib.Matrix.l1_opNorm_replicateCol`, `PaperLib.Matrix.l1_opNorm_replicateRow`, `PaperLib.Matrix.l1_opNorm_mul`, `PaperLib.Matrix.l1_opNorm_pow_le`, `PaperLib.Matrix.l1_opNorm_mulVec`, `PaperLib.Matrix.l1_opNorm_exp_le`, `PaperLib.Matrix.l1_opNorm_exp_add_of_commute`, `PaperLib.Matrix.summable_l1_opNorm_log_term`, `PaperLib.Matrix.hasSum_log_of_l1_opNorm_sub_one_lt_one`, `PaperLib.Matrix.l1_opNorm_log_le`.
- **Concrete `Fin 2` witnesses**: `PaperLib.Matrix.oneNormSepWitness_def`, `PaperLib.Matrix.oneNormSepWitness_apply`, `PaperLib.Matrix.oneNormAttainVec_def`, `PaperLib.Matrix.oneNormAttainVec_apply`, `PaperLib.Matrix.exists_maxColL1Norm_ne_maxRowL1Norm`, `PaperLib.Matrix.exists_l1_opNorm_ne_linfty_opNorm`, `PaperLib.Matrix.oneNormSepWitness_attainment`.

**Literature-linked results**

- *theorem, exact match* — Identifies PaperLib.Matrix.vecNormL1 with PiLp 1, proves submultiplicative power, action, exp, and log bounds in the matrix 1-norm, and provides explicit Fin 2 attainment and ℓ¹/ℓ^∞ separation witnesses. (9 declarations; Higham 2008)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices*


### Paterson–Stockmeyer Polynomial Evaluation and Truncated Exponential Taylor Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.MatrixPhi.PatersonStockmeyer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/MatrixPhi/PatersonStockmeyer.lean) · 79 public theorems · 11 definitions · 1,003 lines

This module develops general Paterson–Stockmeyer polynomial evaluation over arbitrary semirings, proves exact nonscalar multiplication-count optimality for the optimal degree sequence $\mathbb{M} = \{2, 4, 6, 9, 12, 16, 20, 25, 30, 36, 42, 49, \dots\}$, and defines the truncated Taylor polynomials `PaperLib.NumericalAnalysis.phiTaylor` and `PaperLib.NumericalAnalysis.expTaylor` for $\varphi_1$ and $\exp$ with algebraic evaluation identities, Banach-algebra truncation error bounds, and local $O(\|x\|^{m+2})$ asymptotics reusing `NormedSpace.expTail` and `_root_.NumericalAnalysis.phiSeries`.

**Main definitions**

- `PaperLib.NumericalAnalysis.psBlock`, `PaperLib.NumericalAnalysis.psEval`, `PaperLib.NumericalAnalysis.psHornerAux`, `PaperLib.NumericalAnalysis.psHornerEval`: Paterson–Stockmeyer polynomial block decomposition and direct and Horner-form evaluation in powers of $x^q$.
- `PaperLib.NumericalAnalysis.psMulCount`, `PaperLib.NumericalAnalysis.psOptimalStep`, `PaperLib.NumericalAnalysis.psPiCost`, `PaperLib.NumericalAnalysis.psOptimalSeq`: exact nonscalar multiplication count, optimal step $q = \lceil \sqrt{m} \rceil$, literature cost formula $\pi_m$, and optimal degree sequence $m_i = \lfloor (i + 3) / 2 \rfloor \cdot \lfloor (i + 4) / 2 \rfloor$.
- `PaperLib.NumericalAnalysis.phiTaylor`, `PaperLib.NumericalAnalysis.expTaylor`: truncated Taylor polynomials approximating $\varphi_1$ and $\exp$.

**Main results**

- `PaperLib.NumericalAnalysis.psHornerEval_eq_psEval`, `PaperLib.NumericalAnalysis.psEval_eq_sum`, `PaperLib.NumericalAnalysis.psHornerEval_eq_sum`: exact equivalence of direct and Horner-form Paterson–Stockmeyer evaluation with $\sum_{j=0}^m c_j \cdot x^j$.
- `PaperLib.NumericalAnalysis.psOptimalStep_psOptimalSeq`, `PaperLib.NumericalAnalysis.psOptimalStep_dvd_psOptimalSeq`, `PaperLib.NumericalAnalysis.psPiCost_psOptimalSeq`, `PaperLib.NumericalAnalysis.psMulCount_psOptimalSeq`, `PaperLib.NumericalAnalysis.natFloor_sqrt_psOptimalSeq`, `PaperLib.NumericalAnalysis.natFloor_sqrt_psOptimalSeq_eq_div`, `PaperLib.NumericalAnalysis.one_le_psMulCount`, `PaperLib.NumericalAnalysis.psMulCount_ge_of_gt_psOptimalSeq`, `PaperLib.NumericalAnalysis.psMulCount_le_of_le_psOptimalSeq`, `PaperLib.NumericalAnalysis.psMulCount_eq_of_mem_Ioc_psOptimalSeq`, `PaperLib.NumericalAnalysis.psOptimalStep_eq_of_mem_Ioc_psOptimalSeq`, `PaperLib.NumericalAnalysis.psMulCount_psOptimalStep_eq_of_mem_Ioc`, `PaperLib.NumericalAnalysis.psMulCount_psOptimalStep_le`, `PaperLib.NumericalAnalysis.psMulCount_natFloor_sqrt_eq_psOptimalStep`: plateau optimality and global optimality across all step sizes $q \ge 1$.
- `PaperLib.NumericalAnalysis.phiTaylor_eq_psEval`, `PaperLib.NumericalAnalysis.phiTaylor_eq_psHornerEval`, `PaperLib.NumericalAnalysis.expTaylor_eq_sum`, `PaperLib.NumericalAnalysis.commute_phiTaylor`, `PaperLib.NumericalAnalysis.commute_expTaylor`, `PaperLib.NumericalAnalysis.expTaylor_eq_sub_expTail`, `PaperLib.NumericalAnalysis.phiSeries_one_sub_phiTaylor`, `PaperLib.NumericalAnalysis.mul_phiSeries_one_sub_phiTaylor`, `PaperLib.NumericalAnalysis.norm_phiSeries_one_sub_phiTaylor_le`, `PaperLib.NumericalAnalysis.isBigO_phiSeries_one_sub_phiTaylor`, `PaperLib.NumericalAnalysis.norm_exp_sub_expTaylor_le`, `PaperLib.NumericalAnalysis.isBigO_exp_sub_expTaylor`, `PaperLib.NumericalAnalysis.matrix_phiSeries_one_sub_phiTaylor`, `PaperLib.NumericalAnalysis.matrix_mul_phiSeries_one_sub_phiTaylor`: Paterson–Stockmeyer evaluation, commutation, remainder identities against `_root_.NumericalAnalysis.phiSeries` and `NormedSpace.expTail`, Banach-algebra norm bounds, and `𝓝 0` asymptotic bounds.
- `PaperLib.NumericalAnalysis.exists_nonDiag_psHornerEval_fin_two`, `PaperLib.NumericalAnalysis.natFloor_sqrt_five_ne_div_ceil_sqrt_five`, `PaperLib.NumericalAnalysis.psPiCost_five_ne_psMulCount_five`: nontrivial `Fin 2` non-diagonal matrix witness and `m = 5` separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves direct and Horner-form Paterson–Stockmeyer evaluators agree exactly with the full polynomial sum and establishes norm and big-O remainder bounds for phiTaylor and expTaylor in arbitrary Banach algebras. (9 declarations; Higham 2008)

**Sources**: [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices*; [Al-Mohy & Higham 2011](https://doi.org/10.1137/100788860), *Computing the Action of the Matrix Exponential, with an Application to Exponential Integrators*


### Scaling-and-Modified-Squaring and Scaling-and-Sum Evaluation of $\varphi_1$

`PaperLib.NumericalAnalysis.LinearAlgebra.MatrixPhi.ScalingSquaring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/MatrixPhi/ScalingSquaring.lean) · 68 public theorems · 10 definitions · 1,007 lines

This module develops the functional identities and numerical evaluation algorithms for $\varphi_1$ and its matrix-vector action $\varphi_1(A) b$:

1. **$\varphi_1$-series addition, doubling, and scaling identities**: the invertibility-free addition identity $(\alpha + \beta)\varphi_1((\alpha + \beta)a) = \beta \exp(\alpha a)\varphi_1(\beta a) + \alpha \varphi_1(\alpha a)$ via the Cauchy product and binomial theorem, its divided form for $\alpha + \beta \ne 0$, the doubling identity $\varphi_1(2a) = \frac{1}{2}\varphi_1(a)(\exp(a) + 1)$, the iterated scaling-and-squaring factorization $\varphi_1(A) = 2^{-s}\varphi_1(2^{-s}A)\prod_{j=0}^{s-1}(\exp(2^{j-s}A)+1)$, and the scaling-and-sum factorization $\varphi_1(A) = s^{-1}\varphi_1(s^{-1}A)\sum_{j=0}^{s-1}\exp(j s^{-1} A)$, together with norm-instance-free matrix specializations.
2. **Block $2 \times 2$ matrix exponential and exponential Euler identity**: exact characterization of $\exp\begin{pmatrix} A & I \\ 0 & 0 \end{pmatrix}$ via `_root_.NumericalAnalysis.augmentedBlockMatrix` ($p = 1$) and the exponential Euler forcing identity $\exp(hA)y + h\varphi_1(hA)v = y + h\varphi_1(hA)(Ay + v)$.
3. **Scaling-and-modified-squaring and scaling-and-sum algorithms**: truncated-Taylor scaling-and-modified-squaring `PaperLib.NumericalAnalysis.phiScalingSquaring`, tail-recursive loop `PaperLib.NumericalAnalysis.phiSquaringLoopAux` / `PaperLib.NumericalAnalysis.phiScalingSquaringLoop`, scaling-and-sum `PaperLib.NumericalAnalysis.phiScalingSum`, matrix-vector recurrence `PaperLib.NumericalAnalysis.phiScalingSumLoop` / `PaperLib.NumericalAnalysis.phiScalingSumVec`, exact loop equivalences, exact algebraic telescoping identities $A \cdot \Phi_{m,s}^{\mathrm{sq}}(A) = \tilde{T}_m(2^{-s}A)^{2^s} - I$ and $A \cdot \Phi_{m,s}^{\mathrm{vec}}(A, b) = (\tilde{T}_m(s^{-1}A)^s - I)b$, and nontrivial `Fin 2` witnesses.

**Main definitions**

- `PaperLib.NumericalAnalysis.phiSquaringFactorProd`, `PaperLib.NumericalAnalysis.phiSquaringLoopAux`, `PaperLib.NumericalAnalysis.phiScalingSquaring`, `PaperLib.NumericalAnalysis.phiScalingSquaringLoop`: squaring-factor product, tail-recursive loop accumulator, and scaling-and-modified-squaring approximants for $\varphi_1$.
- `PaperLib.NumericalAnalysis.phiScalingSum`, `PaperLib.NumericalAnalysis.phiScalingSumIter`, `PaperLib.NumericalAnalysis.phiScalingSumLoop`, `PaperLib.NumericalAnalysis.phiScalingSumVec`: scaling-and-sum evaluator and matrix-vector recurrence.

**Main results**

- `PaperLib.NumericalAnalysis.mul_phiSquaringFactorProd`, `PaperLib.NumericalAnalysis.phiSquaringFactorProd_mul`: squaring-factor telescoping identities.
- `PaperLib.NumericalAnalysis.smul_phiSeries_one_add_smul`, `PaperLib.NumericalAnalysis.phiSeries_one_add_smul_eq`, `PaperLib.NumericalAnalysis.two_smul_phiSeries_one_two_smul`, `PaperLib.NumericalAnalysis.phiSeries_one_two_smul`, `PaperLib.NumericalAnalysis.two_smul_phiSeries_one_two_smul_real`, `PaperLib.NumericalAnalysis.phiSeries_one_two_smul_real`, `PaperLib.NumericalAnalysis.two_smul_phiSeries_one_two_smul_complex`, `PaperLib.NumericalAnalysis.phiSeries_one_two_smul_complex`, `PaperLib.NumericalAnalysis.phiSeries_one_two_pow_smul`, `PaperLib.NumericalAnalysis.phiSeries_one_eq_scaling_squaring`, `PaperLib.NumericalAnalysis.nsmul_phiSeries_one_nsmul`, `PaperLib.NumericalAnalysis.nsmul_phiSeries_one_nsmul_succ`, `PaperLib.NumericalAnalysis.phiSeries_one_eq_scaling_sum`, `PaperLib.NumericalAnalysis.matrix_smul_phiSeries_one_add_smul`, `PaperLib.NumericalAnalysis.matrix_phiSeries_one_eq_scaling_squaring`, `PaperLib.NumericalAnalysis.matrix_phiSeries_one_eq_scaling_sum`: $\varphi_1$ addition, doubling, scaling-squaring, and scaling-sum identities.
- `PaperLib.NumericalAnalysis.exp_fromBlocks_one_zero_zero`, `PaperLib.NumericalAnalysis.exp_smul_fromBlocks_one_zero_zero`, `PaperLib.NumericalAnalysis.exp_smul_mulVec_add_phiSeries`: block $2 \times 2$ exponential and Euler forcing identities.
- `PaperLib.NumericalAnalysis.phiScalingSquaringLoop_eq_phiScalingSquaring`, `PaperLib.NumericalAnalysis.mul_phiScalingSquaring`, `PaperLib.NumericalAnalysis.phiScalingSquaring_mul`, `PaperLib.NumericalAnalysis.mul_phiSeries_one_sub_phiScalingSquaring`: scaling-and-modified-squaring loop equivalence and telescoping.
- `PaperLib.NumericalAnalysis.phiScalingSumLoop_eq_phiScalingSumVec`, `PaperLib.NumericalAnalysis.mul_phiScalingSum`, `PaperLib.NumericalAnalysis.phiScalingSum_mul`, `PaperLib.NumericalAnalysis.mulVec_phiScalingSumVec`, `PaperLib.NumericalAnalysis.mulVec_phiScalingSquaring`: scaling-and-sum matrix-vector loop equivalence and telescoping.
- `PaperLib.NumericalAnalysis.exists_nonDiag_phiScalingSquaring_fin_two`, `PaperLib.NumericalAnalysis.exists_nonDiag_exp_fromBlocks_fin_two`, `PaperLib.NumericalAnalysis.exists_nonDiag_phiScalingSumVec_fin_two`: nontrivial `Fin 2` witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves the invertibility-free addition and doubling identities for φ_1, proves loop equivalence with phiScalingSumVec, and verifies exact action identities and non-diagonal Fin 2 witnesses. (8 declarations; Hochbruck & Ostermann 2010)

**Sources**: [Hochbruck & Ostermann 2010](https://doi.org/10.1017/s0962492910000048), *Exponential integrators*; [Al-Mohy & Higham 2011](https://doi.org/10.1137/100788860), *Computing the Action of the Matrix Exponential, with an Application to Exponential Integrators*


### One-Sided Factorizations, Weighted Backward Errors, and Linearization Transfer

`PaperLib.NumericalAnalysis.LinearAlgebra.MatrixPolynomial.BackwardError` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/MatrixPolynomial/BackwardError.lean) · 41 public theorems · 14 definitions · 1,144 lines

This module develops the perturbation and backward-error theory for matrix polynomials and linear matrix pencils over an `RCLike` field `𝕜` (`ℝ` or `ℂ`):

1. **One-sided factorizations and eigenvector recovery**: exact eigenvector recovery and residual operator-norm transfer bounds for right factorizations $H_{\rm R} L = P(z) E_{\rm R}$ (`MatrixPolynomial.prop_one_sided_right_recovery`), left factorizations $L H_{\rm L} = E_{\rm L} P(z)$ (`MatrixPolynomial.prop_one_sided_left_recovery`), and their scalar-multiplier forms (`MatrixPolynomial.norm_toEuclideanLin_le_of_mul_eq_smul_right`, `MatrixPolynomial.norm_conjTranspose_toEuclideanLin_le_of_mul_eq_smul_left`).
2. **Weighted normwise backward errors for matrix polynomials**: definitions `MatrixPolynomial.weightedRightBackwardError` and `MatrixPolynomial.weightedLeftBackwardError` together with exact attainment and closed-form residual characterizations (`MatrixPolynomial.isLeast_weightedRightBackwardError`, `MatrixPolynomial.weightedRightBackwardError_eq`, `MatrixPolynomial.isLeast_weightedLeftBackwardError`, `MatrixPolynomial.weightedLeftBackwardError_eq`).
3. **Standard norm weights, pencil backward errors, and scaling/reversal invariance**: `MatrixPolynomial.normWeights`, `MatrixPolynomial.polyWeightSum`, `MatrixPolynomial.rightBackwardError`, `MatrixPolynomial.leftBackwardError`, `MatrixPolynomial.pencilWeightSum`, `MatrixPolynomial.pencilRightBackwardError`, `MatrixPolynomial.pencilLeftBackwardError`, exact closed-form pencil formulas (`MatrixPolynomial.pencilRightBackwardError_eq`, `MatrixPolynomial.pencilLeftBackwardError_eq`), and scaling/reversal invariance (`MatrixPolynomial.polyWeightSum_scale`, `MatrixPolynomial.polyWeightSum_rev`, `MatrixPolynomial.rightBackwardError_scale`, `MatrixPolynomial.leftBackwardError_scale`, `MatrixPolynomial.rightBackwardError_rev`, `MatrixPolynomial.leftBackwardError_rev`).
4. **Backward-error transfer under one-sided factorizations**: residual amplification factors `MatrixPolynomial.rightResidualFactor`, `MatrixPolynomial.leftResidualFactor`, recovery ratio `MatrixPolynomial.recoveryRatio`, transfer inequalities `MatrixPolynomial.rightBackwardError_le_transfer`, `MatrixPolynomial.leftBackwardError_le_transfer`, and scalar-multiplier transfer inequalities `MatrixPolynomial.rightBackwardError_le_transfer_smul`, `MatrixPolynomial.leftBackwardError_le_transfer_smul`.
5. **Concrete example**: a grade-2 $2 \times 2$ complex matrix polynomial illustrating the Frobenius strong linearization theorem, zero backward error at an exact eigenpair, and positive backward error at a non-eigenpair.

**Main declarations**

- `MatrixPolynomial.prop_one_sided_right_recovery`, `MatrixPolynomial.prop_one_sided_left_recovery`, `MatrixPolynomial.norm_toEuclideanLin_le_of_mul_eq_smul_right`, `MatrixPolynomial.norm_conjTranspose_toEuclideanLin_le_of_mul_eq_smul_left`.
- `MatrixPolynomial.weightedRightBackwardError`, `MatrixPolynomial.weightedLeftBackwardError`, `MatrixPolynomial.isLeast_weightedRightBackwardError`, `MatrixPolynomial.weightedRightBackwardError_eq`, `MatrixPolynomial.isLeast_weightedLeftBackwardError`, `MatrixPolynomial.weightedLeftBackwardError_eq`.
- `MatrixPolynomial.normWeights`, `MatrixPolynomial.polyWeightSum`, `MatrixPolynomial.rightBackwardError`, `MatrixPolynomial.leftBackwardError`, `MatrixPolynomial.pencilWeightSum`, `MatrixPolynomial.pencilRightBackwardError`, `MatrixPolynomial.pencilLeftBackwardError`, `MatrixPolynomial.pencilRightBackwardError_eq`, `MatrixPolynomial.pencilLeftBackwardError_eq`.
- `MatrixPolynomial.polyWeightSum_scale`, `MatrixPolynomial.polyWeightSum_rev`, `MatrixPolynomial.rightBackwardError_scale`, `MatrixPolynomial.leftBackwardError_scale`, `MatrixPolynomial.rightBackwardError_rev`, `MatrixPolynomial.leftBackwardError_rev`.
- `MatrixPolynomial.rightResidualFactor`, `MatrixPolynomial.leftResidualFactor`, `MatrixPolynomial.recoveryRatio`, `MatrixPolynomial.rightBackwardError_le_transfer`, `MatrixPolynomial.leftBackwardError_le_transfer`, `MatrixPolynomial.rightBackwardError_le_transfer_smul`, `MatrixPolynomial.leftBackwardError_le_transfer_smul`.

**Sources**: [Gohberg, Lancaster & Rodman 2009](https://doi.org/10.1137/1.9780898719024), *Matrix Polynomials*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Tisseur 2000](https://doi.org/10.1016/s0024-3795(99)00063-4), *Backward error and condition of polynomial eigenvalue problems*; [Higham, Mackey & Tisseur 2006](https://doi.org/10.1137/050628283), *The Conditioning of Linearizations of Matrix Polynomials*; [Mackey, Mackey, Mehl & Mehrmann 2006](https://doi.org/10.1137/050628350), *Vector Spaces of Linearizations for Matrix Polynomials*


### Matrix Polynomials, Linear Pencils, and Block Spectral Operator Norm Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.MatrixPolynomial.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/MatrixPolynomial/Basic.lean) · 33 public theorems · 9 definitions · 474 lines

This module develops the foundational algebraic calculus for grade-$d$ matrix polynomials $P(\lambda) = \sum_{k=0}^d \lambda^k P_k$ and $dn \times dn$ linear matrix pencils $L(\lambda) = \lambda X + Y$, together with a block spectral operator norm (`Matrix.l2OpNorm`) toolkit on `Fin d × Fin n` over `RCLike` fields (`ℝ` and `ℂ`):

1. **Grade-$d$ matrix polynomials and linear pencils**: evaluation `MatrixPolynomial.eval`, polynomial-matrix embedding `MatrixPolynomial.toPolyMatrix`, grade-$d$ reversal `MatrixPolynomial.rev`, simultaneous scalar/variable scaling `MatrixPolynomial.scale`, and linear pencil evaluation/embedding `MatrixPolynomial.pencilEval` and `MatrixPolynomial.pencilToPolyMatrix`.
2. **Block `Matrix.l2OpNorm` toolkit on `Fin d × Fin n`**: Euclidean block extraction `MatrixPolynomial.blockVec`, canonical block column/row selectors `MatrixPolynomial.blockColSelector` and `MatrixPolynomial.blockRowSelector`, block-row and block-column operator norm bounds (`MatrixPolynomial.l2OpNorm_rowBlocks_le`, `MatrixPolynomial.l2OpNorm_colBlocks_le`), partial-bijection block matrix bounds (`MatrixPolynomial.l2OpNorm_comp_le_of_unique_block_per_row_col`), and single-block-row bounds (`MatrixPolynomial.l2OpNorm_comp_singleRow_le`).

**Main declarations**

- `MatrixPolynomial.eval`, `MatrixPolynomial.toPolyMatrix`, `MatrixPolynomial.toPolyMatrix_map_eval`, `MatrixPolynomial.rev`, `MatrixPolynomial.rev_rev`, `MatrixPolynomial.eval_rev`, `MatrixPolynomial.scale`, `MatrixPolynomial.eval_scale`, `MatrixPolynomial.pencilEval`, `MatrixPolynomial.pencilToPolyMatrix`, `MatrixPolynomial.pencilToPolyMatrix_map_eval`.
- `MatrixPolynomial.blockVec`, `MatrixPolynomial.norm_sq_eq_sum_blockVec`, `MatrixPolynomial.norm_blockVec_le`, `MatrixPolynomial.blockColSelector`, `MatrixPolynomial.blockRowSelector`, `MatrixPolynomial.blockRowSelector_mul_blockColSelector_self`, `MatrixPolynomial.toEuclideanRectCLM_blockRowSelector`, `MatrixPolynomial.l2OpNorm_blockColSelector_le_one`, `MatrixPolynomial.l2OpNorm_blockRowSelector_le_one`, `MatrixPolynomial.norm_toEuclideanLin_le`, `MatrixPolynomial.l2OpNorm_rowBlocks_le`, `MatrixPolynomial.l2OpNorm_colBlocks_le`, `MatrixPolynomial.l2OpNorm_comp_le_of_unique_block_per_row_col`, `MatrixPolynomial.l2OpNorm_comp_singleRow_le`.

**Sources**: [Gohberg, Lancaster & Rodman 2009](https://doi.org/10.1137/1.9780898719024), *Matrix Polynomials*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Mackey, Mackey, Mehl & Mehrmann 2006](https://doi.org/10.1137/050628350), *Vector Spaces of Linearizations for Matrix Polynomials*


### Companion Matrix Stability, Schur Polynomials, and Four-Block Companion Power Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.MatrixPolynomial.CompanionStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/MatrixPolynomial/CompanionStability.lean) · 38 public theorems · 8 definitions · 1,289 lines

Spectral-decay, Schur-polynomial, and power-boundedness theory for scalar and upper-triangular block companion matrices over `ℂ` (and commutative rings / fields):

1. **Scalar companion polynomial and matrix**: `MatrixPolynomial.scalarCompanionPoly`, `MatrixPolynomial.scalarCompanion`, `MatrixPolynomial.scalarCompanion_mulVec_eq_smul_iff`, `MatrixPolynomial.charpoly_scalarCompanion`, and `MatrixPolynomial.mem_spectrum_scalarCompanion_iff`.
2. **Geometric power decay**: `MatrixPolynomial.exists_norm_pow_le_geometric_of_forall_mem_spectrum` and scalar companion decay (`MatrixPolynomial.exists_norm_pow_le_geometric_scalarCompanion`, `MatrixPolynomial.summable_norm_pow_scalarCompanion`, `MatrixPolynomial.summable_norm_pow_scalarCompanion_mulVec`).
3. **Nonnegative-coefficient Schur polynomials**: `MatrixPolynomial.forall_norm_lt_one_iff_eval_one_pos_of_nonneg` and boundary/companion forms.
4. **Four-block companion matrix (`blockCompanion4`)**: `MatrixPolynomial.generalBlockCompanion`, `MatrixPolynomial.blockCompanion4Block`, `MatrixPolynomial.blockCompanion4`, `MatrixPolynomial.charpoly_blockCompanion4`, power formulas, `MatrixPolynomial.powerBounded_blockCompanion4`, and `MatrixPolynomial.unbounded_blockCompanion4_of_sum_eq_one`.
5. **Low-order stability and instability examples**: order-2 and order-5 instances.

**Main declarations**

- `MatrixPolynomial.scalarCompanionPoly`, `MatrixPolynomial.scalarCompanion`, `MatrixPolynomial.scalarCompanion_mulVec_eq_smul_iff`, `MatrixPolynomial.charpoly_scalarCompanion`, `MatrixPolynomial.mem_spectrum_scalarCompanion_iff`.
- `MatrixPolynomial.exists_norm_pow_le_geometric_of_forall_mem_spectrum`, `MatrixPolynomial.exists_norm_pow_le_geometric_scalarCompanion`, `MatrixPolynomial.summable_norm_pow_scalarCompanion`, `MatrixPolynomial.summable_norm_pow_scalarCompanion_mulVec`.
- `MatrixPolynomial.forall_norm_lt_one_iff_eval_one_pos_of_nonneg`, `MatrixPolynomial.eval_one_eq_zero_and_norm_le_one_of_sum_eq_one`, `MatrixPolynomial.forall_norm_lt_one_iff_eval_one_pos_scalarCompanionPoly_of_nonneg`, `MatrixPolynomial.eval_one_eq_zero_and_norm_le_one_scalarCompanionPoly_of_sum_eq_one`.
- `MatrixPolynomial.generalBlockCompanion`, `MatrixPolynomial.blockCompanion4Block`, `MatrixPolynomial.blockCompanion4`, `MatrixPolynomial.blockTriangular_blockCompanion4`, `MatrixPolynomial.charpoly_blockCompanion4`, `MatrixPolynomial.blockCompanion4_pow_mulVec_three`, `MatrixPolynomial.blockCompanion4_pow_mulVec_zero_add_m`, `MatrixPolynomial.blockCompanion4_pow_mulVec_zero_mul_m`, `MatrixPolynomial.powerBounded_blockCompanion4`, `MatrixPolynomial.unbounded_blockCompanion4_of_sum_eq_one`.
- `MatrixPolynomial.exists_powerBounded_blockCompanion4_two`, `MatrixPolynomial.exists_powerBounded_blockCompanion4_five`, `MatrixPolynomial.exists_unbounded_blockCompanion4_two`, `MatrixPolynomial.exists_unbounded_blockCompanion4_five`, `MatrixPolynomial.exists_unbounded_blockCompanion4_of_one_lt_norm`.

**Sources**: [Gohberg, Lancaster & Rodman 2009](https://doi.org/10.1137/1.9780898719024), *Matrix Polynomials*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Trefethen & Embree 2005](https://doi.org/10.1515/9780691213101), *Spectra and Pseudospectra*


### Strong Linearizations and the First Frobenius Companion Pencil

`PaperLib.NumericalAnalysis.LinearAlgebra.MatrixPolynomial.Linearization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/MatrixPolynomial/Linearization.lean) · 19 public theorems · 9 definitions · 1,377 lines

This module develops unimodular polynomial matrix equivalences, linearizations, and strong linearizations of grade-$d$ matrix polynomials ($d \ge 1$):

1. **Unimodularity and padded diagonal form**: `MatrixPolynomial.IsUnimodular`, its unit-constant determinant characterization over a field `MatrixPolynomial.isUnimodular_iff_exists_unit_C`, and `MatrixPolynomial.diagPad`.
2. **Linearizations and strong linearizations**: `MatrixPolynomial.IsLinearization` and `MatrixPolynomial.IsStrongLinearization`, together with invariance under strict equivalence (`MatrixPolynomial.IsLinearization.of_strictEquiv`, `MatrixPolynomial.IsStrongLinearization.of_strictEquiv`), scaling (`MatrixPolynomial.IsLinearization.scale`, `MatrixPolynomial.IsStrongLinearization.scale`), and reversal (`MatrixPolynomial.IsStrongLinearization.rev`).
3. **First Frobenius companion pencil**: `MatrixPolynomial.frobeniusCompanionX`, `MatrixPolynomial.frobeniusCompanionY`, the strong linearization theorem over arbitrary commutative rings (`MatrixPolynomial.isStrongLinearization_frobeniusCompanion`), and the exact eigenvector characterization (`MatrixPolynomial.frobeniusCompanion_mulVec_eq_zero_iff`).

**Main declarations**

- `MatrixPolynomial.IsUnimodular`, `MatrixPolynomial.isUnimodular_iff_exists_unit_C`, `MatrixPolynomial.diagPad`, `MatrixPolynomial.IsLinearization`, `MatrixPolynomial.IsStrongLinearization`, `MatrixPolynomial.IsLinearization.of_strictEquiv`, `MatrixPolynomial.IsStrongLinearization.of_strictEquiv`, `MatrixPolynomial.IsLinearization.scale`, `MatrixPolynomial.IsStrongLinearization.scale`, `MatrixPolynomial.IsStrongLinearization.rev`.
- `MatrixPolynomial.frobeniusCompanionX`, `MatrixPolynomial.frobeniusCompanionY`, `MatrixPolynomial.isStrongLinearization_frobeniusCompanion`, `MatrixPolynomial.frobeniusCompanion_mulVec_eq_zero_iff`.

**Sources**: [Gohberg, Lancaster & Rodman 2009](https://doi.org/10.1137/1.9780898719024), *Matrix Polynomials*; [Mackey, Mackey, Mehl & Mehrmann 2006](https://doi.org/10.1137/050628350), *Vector Spaces of Linearizations for Matrix Polynomials*; [De Terán, Dopico & Mackey 2014](https://doi.org/10.1016/j.laa.2014.07.007), *Spectral equivalence of matrix polynomials and the Index Sum Theorem*


### Matrix and Normed-Ring Power Norm Suprema and Sastre–Ibáñez–Ruiz–Defez Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.MatrixPowerNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/MatrixPowerNorm.lean) · 35 public theorems · 5 definitions · 692 lines

Flags: 1 formalization caveat

This module develops upper bounds on the asymptotic growth of power norms `‖a ^ k‖` in an arbitrary normed ring `𝔸` via the tail supremum `NumericalAnalysis.powerNormSup`: $$ \alpha_m(a) \coloneqq \sup_{k \ge \max(m, 1)} \|a^k\|^{1/k}. $$ It establishes the basic calculus of `powerNormSup`, the finite-window recurrence reduction of Sastre–Ibáñez–Ruiz–Defez (2013, Theorem 1), its two-step even and odd corollaries ($t = 2$), tail power-series convergence and norm bounds in normed algebras, bridges to `gelfandRadius` and `spectralRadius`, and nontrivial `Fin 2` witnesses under `Matrix.Norms.L2Operator` showing strict sharpness over the one-step norm `‖a‖`.

**Main declarations**

- `NumericalAnalysis.powerNormSup`, `NumericalAnalysis.powerNormSup_def`, `NumericalAnalysis.powerNormSup_nonneg`, `NumericalAnalysis.powerNormSup_zero_ring`, `NumericalAnalysis.powerNormSup_zero_eq_one`, `NumericalAnalysis.powerNormSup_le_norm`, `NumericalAnalysis.rpow_inv_le_powerNormSup`, `NumericalAnalysis.norm_pow_le_powerNormSup_pow`, `NumericalAnalysis.powerNormSup_le_of_forall`, `NumericalAnalysis.powerNormSup_antitone`, `NumericalAnalysis.powerNormSup_eq_zero_of_pow_eq_zero`: definition and basic properties of the tail power-norm supremum in a normed ring.
- `NumericalAnalysis.sirdIndexSet`, `NumericalAnalysis.sirdIndexSet_def`, `NumericalAnalysis.sirdIndexSet_nonempty`, `NumericalAnalysis.mem_sirdIndexSet`, `NumericalAnalysis.sirdIndexSet_card_le`, `NumericalAnalysis.existsUnique_dvd_mem_Ico`, `NumericalAnalysis.sirdAlpha`, `NumericalAnalysis.sirdAlpha_def`, `NumericalAnalysis.rpow_inv_le_sirdAlpha`, `NumericalAnalysis.sirdAlpha_nonneg`, `NumericalAnalysis.norm_pow_le_sirdAlpha_pow`, `NumericalAnalysis.powerNormSup_le_sirdAlpha`: the Sastre–Ibáñez–Ruiz–Defez index set, supremum bound, and power-norm recurrence theorem.
- `NumericalAnalysis.powerNormSup_le_of_even`, `NumericalAnalysis.max_sqrt_norm_sq_eq_even`, `NumericalAnalysis.powerNormSup_le_of_odd`: two-step ($t = 2$) even and odd corollaries.
- `NumericalAnalysis.norm_tsum_pow_ge_le_powerNormSup`, `NumericalAnalysis.gelfandRadius_le_powerNormSup`, `NumericalAnalysis.spectralRadius_le_ofReal_powerNormSup_of_normedField`, `NumericalAnalysis.spectralRadius_le_ofReal_powerNormSup`: tail power-series summability and norm estimates, Gelfand radius bound, and spectral radius bound.
- `NumericalAnalysis.jordanNilpotentTwo`, `NumericalAnalysis.jordanNilpotentTwo_apply`, `NumericalAnalysis.jordanNilpotentTwo_sq`, `NumericalAnalysis.powerNormSup_jordanNilpotentTwo`, `NumericalAnalysis.l2_opNorm_jordanNilpotentTwo`, `NumericalAnalysis.powerNormSup_jordanNilpotentTwo_lt_l2_opNorm`, `NumericalAnalysis.upperTriangularHalfOneTwo`, `NumericalAnalysis.upperTriangularHalfOneTwo_apply`, `NumericalAnalysis.one_lt_l2_opNorm_upperTriangularHalfOneTwo`, `NumericalAnalysis.powerNormSup_four_lt_l2_opNorm_upperTriangularHalfOneTwo`: concrete `Fin 2` witnesses under `Matrix.Norms.L2Operator`.

**Literature-linked results**

- *theorem, exact match* — Tail power-norm supremum α_m(a) and the finite-window Sastre-Ibáñez-Ruiz-Defez index set and bound functional. (3 declarations; Sastre, Ibáñez, Ruiz & Defez 2013; Higham 2008)
- *theorem, exact match* — Sastre-Ibáñez-Ruiz-Defez finite-window upper bound on tail power norms together with Gelfand and spectral radius bounds. (7 declarations; Sastre, Ibáñez, Ruiz & Defez 2013; Higham 2008)

**Sources**: [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Sastre, Ibáñez, Ruiz & Defez 2013](https://doi.org/10.1080/00207160.2013.791392), *Accurate and efficient matrix exponential computation*


### Matrix Volume, Singular-Value Perturbation, Entry Max Norm, and Triangular Inverse Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.MatrixVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/MatrixVolume.lean) · 49 public theorems · 1 definitions · 985 lines

This module develops four reusable components for numerical linear algebra in `namespace Matrix`:

1. **Weyl, Eckart–Young, submatrix interlacing, and product singular-value bounds**: rank-vanishing, Weyl additive and Lipschitz bounds, Eckart–Young `IsLeast` characterization via `truncatedSVD`, injective submatrix contraction, codimension-one row/column interlacing via `Fin.succAbove`, product bounds, and Gram squaring $\sigma_i(A^{\top} A) = \sigma_i(A A^{\top}) = \sigma_i(A)^2$.
2. **Matrix volume (`Matrix.matrixVolume`)**: $\mathrm{vol}(A) = \prod_{j < \min(m, n)} \sigma_j(A)$ with invariance, rank/determinant, tall Gram, submatrix, and Cauchy–Binet volume bounds.
3. **Entry max norm comparisons & Faddeev–Faddeeva bounds**: re-exporting `Matrix.entryMaxNorm` and its core norm API from `PaperLib.Analysis.Matrix.SymmVec`, adding `Finset.fold`, submatrix, $D_1(A) = \|A\|_{\max}$, spectral/Frobenius comparisons, and Faddeev–Faddeeva exponential entrywise and Frobenius bounds $\|U^{-1}\|_{\mathrm{F}}^2 \le (4^k + 6k - 1)/9 \le 4^k$.
4. **Non-vacuity and sharpness witnesses**: `Fin 2`, `Fin 3 × Fin 2`, and `Fin 3` witnesses for `matrixVolume`, Cauchy–Binet strict drop, `entryMaxNorm` vs. spectral norm, and Faddeev–Faddeeva.

**Main declarations**

- `Matrix.matrixSingularValue_eq_zero_of_rank_le`, `Matrix.matrixSingularValue_add_index_le`, `Matrix.matrixSingularValue_add_le`, `Matrix.abs_matrixSingularValue_sub_le`, `Matrix.matrixSingularValue_le_matrixSingularValue_sub_of_rank_le`, `Matrix.eckartYoung_isLeast_l2OpNorm_sub`, `Matrix.matrixSingularValue_submatrix_cols_le`, `Matrix.matrixSingularValue_submatrix_le`, `Matrix.matrixSingularValue_succ_le_submatrix_dropCol`, `Matrix.matrixSingularValue_succ_le_submatrix_dropRow`, `Matrix.matrixSingularValue_mul_le_l2OpNorm_left`, `Matrix.matrixSingularValue_mul_le_l2OpNorm_right`, `Matrix.matrixSingularValue_mul_add_index_le`, `Matrix.matrixSingularValue_transpose_mul_self`, `Matrix.matrixSingularValue_mul_transpose_self`.
- `Matrix.matrixVolume`, `Matrix.matrixVolume_def`, `Matrix.matrixVolume_nonneg`, `Matrix.matrixVolume_eq_one_of_min_eq_zero`, `Matrix.matrixVolume_zero`, `Matrix.matrixVolume_one`, `Matrix.matrixVolume_transpose`, `Matrix.matrixVolume_submatrix_equiv`, `Matrix.matrixVolume_orthogonal_mul`, `Matrix.matrixVolume_mul_orthogonal`, `Matrix.matrixVolume_smul`, `Matrix.matrixVolume_pos_iff_rank`, `Matrix.matrixVolume_eq_zero_iff`, `Matrix.matrixVolume_eq_abs_det`, `Matrix.matrixVolume_transpose_mul_self`, `Matrix.matrixVolume_sq_eq_det_transpose_mul_self`, `Matrix.matrixVolume_submatrix_le`, `Matrix.matrixVolume_transpose_mul_le`.
- `Matrix.entryMaxNorm` (from `PaperLib.Analysis.Matrix.SymmVec`), `Matrix.entryMaxNorm_eq_fold_max`, `Matrix.entryMaxNorm_submatrix_le`, `Matrix.entryMaxNorm_eq_maxSubdet_one`, `Matrix.entryMaxNorm_le_l2OpNorm`, `Matrix.frobenius_norm_sq_le_card_mul_entryMaxNorm_sq`, `Matrix.l2OpNorm_le_sqrt_mul_entryMaxNorm`, `Matrix.abs_inv_apply_le_of_isUpperUnitriangular`, `Matrix.sum_sq_inv_le_of_isUpperUnitriangular`, `Matrix.sum_sq_inv_le_four_pow_of_isUpperUnitriangular`, `Matrix.abs_inv_apply_le_of_isUnitLowerTriangular`, `Matrix.sum_sq_inv_le_of_isUnitLowerTriangular`, `Matrix.sum_sq_inv_le_four_pow_of_isUnitLowerTriangular`.
- `Matrix.matrixVolume_witness_fin_two`, `Matrix.matrixVolume_transpose_mul_strict_witness`, `Matrix.entryMaxNorm_l2OpNorm_witness_fin_two`, `Matrix.faddeev_faddeeva_sharp_fin_three`, `Matrix.faddeev_faddeeva_offDiag_gt_one_witness_fin_three`.

**Literature-linked results**

- *theorem, exact match* — Matrix volume defined as the product of the first min(m, n) singular values. (1 declaration; Goreinov, Tyrtyshnikov & Zamarashkin 1997; Horn & Johnson 1985)
- *theorem, exact match* — Weyl additive and Lipschitz singular-value bounds, Eckart-Young spectral-norm optimality, row/column interlacing, Gram determinant volume identity, and Faddeev-Faddeeva exponential bounds for unitriangular inverses. (8 declarations; Horn & Johnson 1985; Eckart & Young 1936; Higham 2002)

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Goreinov, Tyrtyshnikov & Zamarashkin 1997](https://doi.org/10.1016/s0024-3795(96)00301-1), *A theory of pseudoskeleton approximations*; [Eckart & Young 1936](https://doi.org/10.1007/bf02288367), *The Approximation of One Matrix by Another of Lower Rank*


### Complex Frame Pencils, Orthogonal Range Projectors, and McLachlan Projection

`PaperLib.NumericalAnalysis.LinearAlgebra.McLachlanProjection.Pencil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/McLachlanProjection/Pencil.lean) · 111 public theorems · 15 definitions · 1,440 lines

This module formalizes complex frame matrix pencils `(Vᴴ * V, Vᴴ * H * V)`, orthogonal range and complement projectors, the McLachlan time-dependent variational principle and four-way Galerkin equivalence, Gram-norm conservation and reduced exponential flows, and the a posteriori projection defect and variation-of-constants trajectory error bound for linear Schrödinger equations.

**Main declarations**

- `PaperLib.Matrix.mclachlanGram`, `PaperLib.Matrix.mclachlanProjOp`, `PaperLib.Matrix.mclachlanRangeProj`, `PaperLib.Matrix.mclachlanComplProj`, `PaperLib.Matrix.mclachlanGenerator`: the frame Gram matrix `Vᴴ * V`, projected operator `Vᴴ * H * V`, orthogonal range and complement projectors, and reduced pencil generator `(mclachlanGram V)⁻¹ * mclachlanProjOp V H`.
- `PaperLib.Matrix.mclachlanResidual`, `PaperLib.Matrix.galerkinLinearResidual`: McLachlan variational and general linear Galerkin velocity residuals on `EuclideanSpace ℂ κ`.
- `PaperLib.Matrix.mclachlanDefect`, `PaperLib.Matrix.mclachlanCumulError`: instantaneous projection defect and cumulative a posteriori error bound.
- `PaperLib.Matrix.mclachlanCoeffFlow`, `PaperLib.Matrix.mclachlanStateFlow`: reduced coefficient propagator flow and lifted state trajectory.
- `PaperLib.Matrix.mclachlanResidual_eq_add`, `PaperLib.Matrix.mclachlan_variational_tfae`, `PaperLib.Matrix.existsUnique_mclachlanResidual_minimizer`: exact Pythagorean residual splitting, four-way variational/Galerkin equivalence, and unique velocity minimizer.
- `PaperLib.Matrix.hasDerivAt_inner_mclachlanGram_eq_zero`, `PaperLib.Matrix.inner_mclachlanGram_conserved`, `PaperLib.Matrix.eq_mclachlanCoeffFlow_of_ode`, `PaperLib.Matrix.eq_mclachlanStateFlow_of_ode`: Gram-norm conservation and global ODE uniqueness of reduced and lifted McLachlan flows.
- `PaperLib.Matrix.norm_mclachlanComplProj_arnoldi`, `PaperLib.Matrix.schrodingerFlow_sub_eq_duhamel`, `PaperLib.Matrix.norm_schrodingerFlow_sub_le_mclachlanCumulError`, `PaperLib.Matrix.mclachlanCumulError_eq_zero_of_invariant`: Arnoldi defect identity, exact Duhamel error formula, variation-of-constants defect bound, and exactness on `H`-invariant subspaces.

**Literature-linked results**

- *theorem, exact match* — Proves vanishing of the cumulative a posteriori error and exact coincidence of the reduced McLachlan state flow with the full Schrödinger flow on invariant subspaces, verified on coupled (positive defect) and invariant benchmark Hamiltonians. (6 declarations; Lubich 2008)

**Sources**: [McLachlan 1964](https://doi.org/10.1080/00268976400100041), *A variational solution of the time-dependent Schrodinger equation*; [Lubich 2008](https://doi.org/10.4171/067), *From Quantum to Classical Molecular Dynamics: Reduced Models and Numerical Analysis*


### Hermitian Pencil Conditioning, Propagator Perturbation, and Spectral Flooring

`PaperLib.NumericalAnalysis.LinearAlgebra.McLachlanProjection.Perturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/McLachlanProjection/Perturbation.lean) · 33 public theorems · 1 definitions · 1,000 lines

For Hermitian pencils $(S, H)$ on $\mathbb{C}^m$ with positive-definite overlap matrix $S \succ 0$, Hermitian operator $H$, and reduced generator $G = S^{-1} H$, this module establishes square-root similarity bounds for the Schrödinger propagator $e^{-i t G}$, left-preconditioned Neumann perturbation and trajectory stability bounds under inexact overlap and Hamiltonian estimates, sharpness counterexamples when Hermiticity is dropped, and spectral eigenvalue flooring $A_\tau = \mathrm{cfc}(\lambda \mapsto \max(\lambda, \tau), A)$ for ill-conditioned overlap matrices.

**Main declarations**

- **Square-root similarity and condition-number propagator bounds**: `PaperLib.Matrix.PosSemidef.l2_opNorm_cfcSqrt`, `PaperLib.Matrix.PosDef.l2_opNorm_cfcSqrt`, `PaperLib.Matrix.PosDef.l2_opNorm_inv_cfcSqrt`, `PaperLib.Matrix.PosDef.l2_opNorm_cfcSqrt_mul_inv`, `PaperLib.Matrix.PosDef.cfcSqrt_pencil_similarity`, `PaperLib.Matrix.PosDef.inv_cfcSqrt_pencil_conj`, `PaperLib.Matrix.PosDef.isHermitian_inv_cfcSqrt_mul_mul`, `PaperLib.Matrix.PosDef.exp_neg_I_smul_inv_mul_eq_conj`, `PaperLib.Matrix.PosDef.l2_opNorm_exp_neg_I_smul_inv_mul_le`, `PaperLib.Matrix.PosDef.norm_toEuclideanLin_exp_neg_I_smul_inv_mul_le`, `PaperLib.Matrix.exists_l2_opNorm_exp_pencil_eq_sqrt_l2CondNumber_fin_two`.
- **Sampled-pencil perturbation and positive-definiteness persistence**: `PaperLib.Matrix.isUnit_add_and_l2_opNorm_inv_le_of_mul_lt_one`, `PaperLib.Matrix.l2_opNorm_pencilGenerator_sub_le`, `PaperLib.Matrix.PosDef.posDef_add_of_isHermitian_of_l2_opNorm_inv_mul_lt_one`, `PaperLib.Matrix.PosDef.l2_opNorm_pencilExp_sub_le_abs`, `PaperLib.Matrix.PosDef.l2_opNorm_pencilExp_sub_le`, `PaperLib.Matrix.PosDef.norm_pencilExp_sub_le`, `PaperLib.Matrix.PosDef.norm_pencilODE_sub_le`, `PaperLib.Matrix.exists_nonHermitian_deltaH_violates_pencilFlow_bound`, `PaperLib.Matrix.exists_nonHermitian_deltaS_violates_pencilFlow_bound`.
- **Spectral eigenvalue flooring**: `PaperLib.Matrix.hermitianFloor`, `PaperLib.Matrix.hermitianFloor_def`, `PaperLib.Matrix.hermitianFloor_zero`, `PaperLib.Matrix.hermitianFloor_one`, `PaperLib.Matrix.hermitianFloor_diagonal`, `PaperLib.Matrix.conjTranspose_hermitianFloor`, `PaperLib.Matrix.IsHermitian.hermitianFloor_eq_conjStarAlgAut`, `PaperLib.Matrix.IsHermitian.isHermitian_hermitianFloor`, `PaperLib.Matrix.IsHermitian.posDef_hermitianFloor`, `PaperLib.Matrix.IsHermitian.smul_one_le_hermitianFloor`, `PaperLib.Matrix.IsHermitian.le_hermitianFloor`, `PaperLib.Matrix.IsHermitian.hermitianFloor_eq_self_of_posSemidef`, `PaperLib.Matrix.IsHermitian.l2_opNorm_inv_hermitianFloor_le`, `PaperLib.Matrix.IsHermitian.l2CondNumber_hermitianFloor_le`, `PaperLib.Matrix.exists_small_frobenius_large_precond_and_floored_lt_one_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Proves square-root congruence similarity for S⁻¹ H_K and the sharp bound ‖e^{−it S⁻¹ H_K}‖₂ ≤ √κ₂(S), proves Neumann perturbation bounds for the generator and exponential propagator, and proves positive definiteness and condition-number bounds under hermitianFloor. (10 declarations; Lubich 2008)

**Sources**: [Lubich 2008](https://doi.org/10.4171/067), *From Quantum to Classical Molecular Dynamics: Reduced Models and Numerical Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Smoothed Two-Grid Multigrid Contraction, V-Cycle Work Complexity, and Prolongation Operators

`PaperLib.NumericalAnalysis.LinearAlgebra.Multigrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Multigrid.lean) · 70 public theorems · 8 definitions · 937 lines

Algebraic and energy-norm foundations for smoothed two-grid multigrid cycles, geometric coarsening work bounds, and finite-element intergrid prolongation operators built directly on `Matrix.amgCoarseMatrix`, `Matrix.amgCoarseCorrection`, and `Matrix.amgErrorPropagation`:

1. **Symmetrized `ν`-step smoothed two-grid error propagator (`Matrix.twoGridErrorMatrix`) and `A`-energy quadratic form (`Matrix.energyQuad`)**:
- Definition `twoGridErrorMatrix A P S_pre S_post ν` `= S_post ^ ν * amgErrorPropagation Pᵀ A P * S_pre ^ ν` with base-step API (`ν = 0`, `ν = 1`, `ν + 1`, zero matrix/prolongation, identity smoothers).
- `A`-energy quadratic form `energyQuad A e = e ⬝ᵥ (A *ᵥ e)` with positivity, homogeneity, and direct bridge `PosDef.energyQuad_amgErrorPropagation_le` to `Matrix.amgErrorPropagation_energy_le`.
- `A`-self-adjointness: splitting smoothers `1 - M⁻¹ * A` and `1 - (Mᵀ)⁻¹ * A` form an `A`-adjoint pair (`Matrix.mul_one_sub_inv_transpose_mul`), and whenever `A.IsSymm` and `A * S_post = S_preᵀ * A`, the symmetrized `ν`-step two-grid error propagator is `A`-self-adjoint (`Matrix.mul_twoGridErrorMatrix_eq_transpose_mul`, `Matrix.isSymm_mul_twoGridErrorMatrix`).
- `A`-energy contraction for `ν`-step smoothed two-grid (`Matrix.energyQuad_twoGridErrorMatrix_le`) and logarithmic mesh-independent cycle counts (`Matrix.pow_le_of_log_div_log_le`, `Matrix.energyQuad_pow_le_tol`, `Matrix.energyQuad_pow_le_tol_inv`, `Matrix.energyQuad_twoGridErrorMatrix_pow_le_tol`).
2. **Geometric coarsening sequences (`Matrix.IsGeometricCoarsening`) and `O(n₀)` V-cycle work complexity (`Matrix.vCycleWork`)**:
- Exponential level decay `(n k : ℝ) ≤ (n 0 : ℝ) / C_m ^ k`, geometric series total-DOF bound `∑ k < L + 1, n k ≤ (C_m / (C_m - 1)) * n 0` (strict when `0 < n 0`), factor-of-`2` bound for `2 ≤ C_m`, linear `O(n₀)` V-cycle arithmetic work bounds (`IsGeometricCoarsening.vCycleWork_le`), and invariance under positive DOF-per-node scaling (`IsGeometricCoarsening.mul_const`).
3. **Nodal, surface-projected, and quadrature prolongation matrices**:
- `Matrix.nodalProjectionCoeff`, `Matrix.nodalProlongationMatrix`, `Matrix.projectedProlongationMatrix`, and `Matrix.quadratureProlongationMatrix` with action formulas (`*_mulVec`), identity specialization under Kronecker-delta bases, coincidence of projected and nodal prolongation on fixed nodes, and one-point quadrature specialization.
4. **Nontrivial witnesses**:
- Concrete `Fin 2` → `Fin 1` smoothed two-grid witness with `ν = 3`, `A = 1`, `P = (1, 1)ᵀ`, and `S = (1 / 2) • 1` proving `A`-self-adjointness and strict energy contraction with factor `(1 / 4) ^ 3 = 1 / 64`.
- Positive and negative witnesses for `Matrix.IsGeometricCoarsening`.

**Main declarations**

- `Matrix.twoGridErrorMatrix`, `Matrix.twoGridErrorMatrix_def`, `Matrix.twoGridErrorMatrix_zero`, `Matrix.twoGridErrorMatrix_one`, `Matrix.twoGridErrorMatrix_succ`.
- `Matrix.energyQuad`, `Matrix.energyQuad_def`, `Matrix.energyQuad_apply`, `Matrix.energyQuad_zero`, `Matrix.energyQuad_smul`, `Matrix.PosDef.energyQuad_nonneg`, `Matrix.PosDef.energyQuad_pos`, `Matrix.PosDef.energyQuad_amgErrorPropagation_le`.
- `Matrix.mul_one_sub_inv_transpose_mul`, `Matrix.mul_amgErrorPropagation_eq_transpose_mul`, `Matrix.mul_twoGridErrorMatrix_eq_transpose_mul`, `Matrix.isSymm_mul_twoGridErrorMatrix`.
- `Matrix.energyQuad_pow_mulVec_le`, `Matrix.energyQuad_twoGridErrorMatrix_le`, `Matrix.pow_le_of_log_div_log_le`, `Matrix.pow_le_of_ceil_log_le`, `Matrix.energyQuad_pow_le_tol`, `Matrix.energyQuad_pow_le_tol_inv`, `Matrix.energyQuad_twoGridErrorMatrix_pow_le_tol`.
- `Matrix.IsGeometricCoarsening`, `Matrix.isGeometricCoarsening_def`, `Matrix.isGeometricCoarsening_iff`, `Matrix.vCycleWork`, `Matrix.vCycleWork_def`, `Matrix.IsGeometricCoarsening.level_le`, `Matrix.IsGeometricCoarsening.sum_le_geom`, `Matrix.IsGeometricCoarsening.sum_lt_geom`, `Matrix.IsGeometricCoarsening.sum_le_two_mul`, `Matrix.IsGeometricCoarsening.vCycleWork_le`, `Matrix.IsGeometricCoarsening.vCycleWork_le_two_mul`, `Matrix.IsGeometricCoarsening.mul_const`.
- `Matrix.nodalProjectionCoeff`, `Matrix.nodalProlongationMatrix`, `Matrix.projectedProlongationMatrix`, `Matrix.quadratureProlongationMatrix`, `Matrix.nodalProlongationMatrix_mulVec`, `Matrix.projectedProlongationMatrix_eq_nodal`, `Matrix.nodalProlongationMatrix_eq_one`, `Matrix.quadratureProlongationMatrix_mulVec`.
- `Matrix.exists_twoGridErrorMatrix_contraction_fin_two`, `Matrix.exists_isGeometricCoarsening_and_not`.

**Literature-linked results**

- *theorem, exact match* — Symmetrized ν-step two-grid error propagator, A-energy quadratic form, geometric coarsening work recurrence, and finite-element prolongation matrices. (7 declarations; Vassilevski 2008; Falgout & Vassilevski 2004)
- *theorem, exact match* — A-self-adjointness and energy-norm contraction of symmetrized two-grid iterations, logarithmic iteration complexity, and agreement of nodal, projected, and quadrature prolongations. (6 declarations; Vassilevski 2008; Falgout & Vassilevski 2004)

**Sources**: [Vassilevski 2008](https://doi.org/10.1007/978-0-387-71564-3), *Multilevel Block Factorization Preconditioners*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Falgout & Vassilevski 2004](https://doi.org/10.1137/s0036142903429742), *On Generalizing the Algebraic Multigrid Framework*


### Abstract Multiplicative Schwarz Error Propagation and Energy Contraction

`PaperLib.NumericalAnalysis.LinearAlgebra.MultiplicativeSchwarz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/MultiplicativeSchwarz.lean) · 19 public theorems · 8 definitions · 993 lines

Abstract energy-form theory of multiplicative Schwarz subspace correction methods (Toselli–Widlund, Chapter 2, §2.3):

1. **Multiplicative Schwarz operators (`Matrix.multiplicativeSchwarzErrorOp`, `Matrix.multiplicativeSchwarzOp`)**: sequential composition $E_{\mathrm{mu}} = (I - R_{i_m} P_{i_m}) \cdots (I - R_{i_1} P_{i_1})$ along an ordered sweep `order : List ι` and preconditioner operator $P_{\mathrm{mu}} = I - E_{\mathrm{mu}}$.
2. **Single-step and telescoping energy dissipation**: exact quadratic expansion $a(v, v) - a((I - R_i P_i)v, (I - R_i P_i)v) \ge (2 - \omega)\, b_i(P_i v, P_i v)$ under local stability $a(R_i w, R_i w) \le \omega\, b_i(w, w)$, inductive telescoping along `order`, and unconditional energy non-expansiveness for $0 \le \omega \le 2$.
3. **Toselli–Widlund Theorem 2.9 energy contraction bound**: combining telescoping dissipation, strengthened Cauchy–Schwarz Schur-test bounds, and Lions' Lemma yields $$a(E_{\mathrm{mu}} u, E_{\mathrm{mu}} u) \le \Bigl(1 - \frac{2 - \omega}{C_0^2 (1 + \omega \rho_\varepsilon)^2}\Bigr) a(u, u)$$ with contraction factor strictly below $1$ for $0 < \omega < 2$, together with color-class product collapse and a two-level finite-coloring bound independent of the subdomain count.
4. **Nontrivial `Fin 2` positive and sharpness witnesses**: exact geometric energy contraction on `Fin 2 → ℝ` and sharpness of $\omega < 2$ when $\omega = 2$.

**Main declarations**

- `Matrix.multiplicativeSchwarzErrorOp`, `Matrix.multiplicativeSchwarzOp`, `Matrix.multiplicativeSchwarzStepError`.
- `Matrix.multiplicativeSchwarzErrorOp_eq_id_sub_sum_of_orth`, `Matrix.IsSchwarzProjection.single_step_energy_sub_le`, `Matrix.IsSchwarzProjection.multiplicativeSchwarzErrorOp_energy_sub_le`, `Matrix.IsSchwarzProjection.multiplicativeSchwarzErrorOp_energy_le_self`, `Matrix.IsSchwarzProjection.multiplicativeSchwarzErrorOp_energy_le`, `Matrix.multiplicativeSchwarz_contraction_factor_lt_one`, `Matrix.IsSchwarzProjection.multiplicativeSchwarzErrorOp_energy_le_of_twoLevel_coloring`.
- `Matrix.exists_twoLevel_multiplicativeSchwarz_witness_fin_two`, `Matrix.exists_not_contraction_multiplicativeSchwarz_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Sequential multiplicative Schwarz error propagation operator, induced preconditioner, and intermediate sweep errors. (3 declarations; Saad 2003; Vassilevski 2008)
- *theorem, exact match* — Single-step and telescoping energy dissipation, abstract multiplicative Schwarz energy contraction bound, and two-level finite-coloring contraction. (7 declarations; Saad 2003; Vassilevski 2008)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Vassilevski 2008](https://doi.org/10.1007/978-0-387-71564-3), *Multilevel Block Factorization Preconditioners*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*


### Multiterm Sylvester Operators, Frobenius Positive Definiteness, and Two-Sided Galerkin Projections

`PaperLib.NumericalAnalysis.LinearAlgebra.MultitermSylvester` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/MultitermSylvester.lean) · 70 public theorems · 7 definitions · 919 lines

Flags: 1 formalization caveat

Kronecker, Frobenius-inner-product, and variational Galerkin theory for finite multiterm Sylvester operators `X ↦ ∑ i, A i * X * B i` and two-sided Petrov–Galerkin projections on matrices.

**Main declarations**

- **Operator & Fredholm**: `Matrix.multitermSylvesterMap`, `Matrix.multitermSylvesterKronecker`, `Matrix.vec_multitermSylvesterMap`, `Matrix.conj_vecLinearEquiv_multitermSylvesterMap`, `Matrix.multitermSylvesterMap_bijective_tfae`.
- **Frobenius adjoint & symmetry**: `Matrix.frobenius_inner_mul_left`, `Matrix.frobenius_inner_mul_right`, `Matrix.frobenius_inner_eq_dotProduct_vec`, `Matrix.frobenius_inner_twoSided_mul`, `Matrix.frobenius_inner_multitermSylvesterMap_adjoint`, `Matrix.frobenius_inner_multitermSylvesterMap_selfAdjoint`, `Matrix.isSymm_multitermSylvesterKronecker`, `Matrix.isSymm_of_injective_map_isSymm`.
- **Frobenius SPD & solvability**: `Matrix.injective_of_frobenius_inner_pos`, `Matrix.existsUnique_of_frobenius_inner_pos`, `Matrix.posDef_kronecker_iff_frobenius_inner`, `Matrix.posDef_multitermSylvesterKronecker_iff`, `Matrix.posDef_multitermSylvesterKronecker_of_posSemidef`, `Matrix.existsUnique_multitermSylvester`, `Matrix.existsUnique_multitermSylvester_of_posSemidef`.
- **Energy norm, gradient & Galerkin**: `Matrix.opEnergyQuad`, `Matrix.opEnergyNorm`, `Matrix.symmQuadFunctional`, `Matrix.symmQuadFunctional_add_smul`, `Matrix.hasGradientAt_symmQuadFunctional`, `Matrix.symmQuadFunctional_sub_eq_opEnergyQuad`, `Matrix.opEnergyQuad_sub_eq_add_of_galerkin`, `Matrix.galerkin_minimization_tfae`, `Matrix.twoSidedProjOp`, `Matrix.twoSidedMul_injective`, `Matrix.twoSidedGalerkin_pythagorean`, `Matrix.twoSidedGalerkin_tfae`, `Matrix.existsUnique_twoSidedGalerkin_prod`, `Matrix.existsUnique_twoSidedGalerkin_coeff`.
- **Witnesses**: `Matrix.existsUnique_multitermSylvester_two_one_fin_two`, `Matrix.not_injective_twoSidedProjOp_rankOne_fin_two`, `Matrix.exists_multitermSylvester_fin_two_witnesses`.

**Literature-linked results**

- *theorem, exact match* — Multiterm Sylvester linear operator and Kronecker representation, operator energy quadratic form/norm, and two-sided Petrov-Galerkin projected operator. (6 declarations; Simoncini 2016; Horn & Johnson 1985)
- *theorem, exact match* — Kronecker vectorization equivalence, Frobenius self-adjointness and SPD solvability of multiterm Sylvester equations, and Pythagorean/variational characterization of two-sided Galerkin projections. (7 declarations; Simoncini 2016; Saad 2003)

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Simoncini 2016](https://doi.org/10.1137/130912839), *Computational Methods for Linear Matrix Equations*


### Van Loan–Pitsianis Rearrangement and Nearest Kronecker Product Approximation

`PaperLib.NumericalAnalysis.LinearAlgebra.NearestKronecker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/NearestKronecker.lean) · 32 public theorems · 6 definitions · 1,448 lines

This module develops the Frobenius-norm nearest Kronecker product approximation framework of Van Loan and Pitsianis (1993):

1. **Rearrangement equivalence (`Matrix.rearrangeEquiv`, `Matrix.rearrange`)**: the linear isomorphism sending `M : Matrix (n₁ × m₁) (n₂ × m₂) R` to `Matrix (n₂ × n₁) (m₂ × m₁) R` via `(j, i), (l, k) ↦ M (i, k) (j, l)`, mapping `Y ⊗ₖ Z` to the rank-one outer product `vecMulVec Y.vec Z.vec` and preserving the Frobenius inner product and Frobenius norm.
2. **Kronecker SVD approximation and Eckart–Young optimality**: via the ordered thin SVD of the rearranged matrix, `Matrix` admits an orthogonal Frobenius Kronecker expansion `M = ∑ k, σ k • (U k ⊗ₖ V k)` whose rank-`q` truncation achieves squared Frobenius error `∑_{k ≥ q} σ k ^ 2` and globally minimizes `‖M - ∑ s, Y s ⊗ₖ Z s‖_F` over all Kronecker rank-`≤ q` sums.
3. **Van Loan–Pitsianis structure preservation (Theorems 5.1, 5.3, and 5.8)**: block-bandedness (`Matrix.IsBlockBanded`) and blockwise bandedness (`Matrix.IsBlockwiseBanded`), together with constructive proofs that any entrywise nonnegative matrix admits an entrywise nonnegative nearest Kronecker product `(Y, Z)`, any entrywise nonnegative SPD matrix admits an entrywise nonnegative SPD nearest Kronecker product, and block-bandedness (with banded blocks) passes directly to `Y` (and `Z`), with a concrete `Fin 2 × Fin 3` witness showing block-bandedness alone does not bound the bandwidth of `Z`.

**Main declarations**

- `Matrix.rearrangeEquiv`, `Matrix.rearrange`, `Matrix.rearrange_kronecker`, `Matrix.rearrange_sum_kronecker`, `Matrix.frobenius_inner_rearrange`, `Matrix.frobenius_norm_rearrange`.
- `Matrix.exists_kroneckerSVD_approx`.
- `Matrix.IsBlockBanded`, `Matrix.IsBlockwiseBanded`, `Matrix.kronecker_isBlockBanded_of_hasRectBandwidth`, `Matrix.kronecker_isBlockwiseBanded_of_hasRectBandwidth`.
- `Matrix.exists_nonneg_nearestKronecker`, `Matrix.exists_nonneg_posDef_blockBanded_nearestKronecker`, `Matrix.exists_posDef_nearestKronecker`, `Matrix.exists_nonneg_posDef_banded_nearestKronecker`, `Matrix.exists_blockBanded_posDef_dense_nearestKronecker_fin_two_three`.

**Literature-linked results**

- *theorem, exact match* — Van Loan-Pitsianis rearrangement linear equivalence and block-banded / blockwise-banded structure predicates. (4 declarations; Van Loan & Pitsianis 1993; Golub & Van Loan 2013)
- *theorem, exact match* — Isometry of the rearrangement map, Eckart-Young optimality of Kronecker SVD truncation, and Van Loan-Pitsianis preservation of nonnegativity, positive definiteness, and block bandedness. (6 declarations; Van Loan & Pitsianis 1993; Golub & Van Loan 2013)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Van Loan & Pitsianis 1993](https://doi.org/10.1007/978-94-015-8196-7_17), *Approximation with Kronecker Products*


### Coupled Newton–Schulz Iteration for the Matrix Square Root

`PaperLib.NumericalAnalysis.LinearAlgebra.NewtonSchulzSqrt.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/NewtonSchulzSqrt/Basic.lean) · 34 public theorems · 8 definitions · 1,097 lines

This module develops the coupled Newton–Schulz (Denman–Beavers / Higham) iteration for computing the principal square root `CFC.sqrt A` of a positive-semidefinite matrix `A : Matrix n n 𝕜` over `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`):

1. **Frobenius matrix norm (`Matrix.entryFrobeniusNorm`)**: unambiguous wrapper around Mathlib's `Matrix.frobeniusNormedAddCommGroup` together with entrywise sum-of-squares, diagonal, unitary-conjugation invariance, and Euclidean operator norm dominance `‖A‖ ≤ A.entryFrobeniusNorm`.
2. **Coupled Newton–Schulz step and sequence (`Matrix.newtonSchulzSqrtStep`, `Matrix.newtonSchulzSqrtPair`, `Matrix.newtonSchulzSqrtY`, `Matrix.newtonSchulzSqrtZ`, `Matrix.newtonSchulzSqrtApprox`)**: the coupled recurrence `Y_{k+1} = (1 / 2) • Y_k * (3 • 1 - Z_k * Y_k)`, `Z_{k+1} = (1 / 2) • (3 • 1 - Z_k * Y_k) * Z_k` initialized from `Y_0 = (A.entryFrobeniusNorm⁻¹ : 𝕜) • A` and `Z_0 = 1`, with scaled square-root approximant `newtonSchulzSqrtApprox A k = (Real.sqrt A.entryFrobeniusNorm : 𝕜) • newtonSchulzSqrtY A k`.
3. **Algebraic invariances and scalar residual contraction**: zero-matrix vanishing, unitary conjugation equivariance, diagonal reduction, the scalar product recurrence `1 - p_{k+1} = (1 / 4) * (1 - p_k) ^ 2 * (4 - p_k)`, the linear invariant `y_k = μ * z_k`, and the sharp coordinatewise bound `0 ≤ √μ - y_k ≤ √μ * (1 - μ) ^ (2 ^ k)` for `0 ≤ μ ≤ 1`.
4. **Doubly-exponential error bounds and quadratic convergence**: for any positive-semidefinite matrix `A : Matrix n n 𝕜`, `newtonSchulzSqrtApprox A k` converges quadratically to `CFC.sqrt A` as `k → ∞` in both the Euclidean spectral operator norm and the Frobenius norm, with explicit doubly-exponential `q ^ (2 ^ k)` bounds (`0 ≤ q < 1` when `A ≠ 0`) as well as `O(2 ^ (-k))` bounds for both `newtonSchulzSqrtApprox A k` and its matrix powers `(newtonSchulzSqrtApprox A k) ^ p`.
5. **Concrete `Fin 2` and `Fin 1` witnesses**: a positive non-diagonal `2 × 2` real SPD witness verifying exact spectral contraction and convergence, and a negative definite `1 × 1` witness showing failure of convergence outside the positive-semidefinite cone.

**Main declarations**

- `Matrix.entryFrobeniusNorm`, `Matrix.entryFrobeniusNorm_def`, `Matrix.entryFrobeniusNorm_nonneg`, `Matrix.entryFrobeniusNorm_eq_zero_iff`, `Matrix.entryFrobeniusNorm_diagonal`, `Matrix.entryFrobeniusNorm_unitary_conj`, `Matrix.l2_opNorm_le_entryFrobeniusNorm`.
- `Matrix.newtonSchulzSqrtStep`, `Matrix.newtonSchulzSqrtStep_def`, `Matrix.newtonSchulzSqrtPair`, `Matrix.newtonSchulzSqrtPair_zero`, `Matrix.newtonSchulzSqrtPair_succ`, `Matrix.newtonSchulzSqrtY`, `Matrix.newtonSchulzSqrtZ`, `Matrix.newtonSchulzSqrtApprox`, `Matrix.newtonSchulzSqrtApprox_def`, `Matrix.scalarNewtonSchulzStep`, `Matrix.scalarNewtonSchulzPair`.
- `Matrix.newtonSchulzSqrtY_zero`, `Matrix.newtonSchulzSqrtApprox_zero`, `Matrix.newtonSchulzSqrtStep_unitary_conj`, `Matrix.newtonSchulzSqrtApprox_diagonal`, `Matrix.PosSemidef.newtonSchulzSqrtApprox_eq_conj`, `Matrix.PosSemidef.sqrt_eq_conj_diagonal`.
- `Matrix.PosSemidef.l2_opNorm_newtonSchulzSqrtApprox_sub_sqrt_le`, `Matrix.PosSemidef.entryFrobeniusNorm_newtonSchulzSqrtApprox_sub_sqrt_le`, `Matrix.PosSemidef.tendsto_newtonSchulzSqrtApprox`, `Matrix.PosSemidef.tendsto_newtonSchulzSqrtApprox_entryFrobenius`, `Matrix.PosSemidef.exists_l2_opNorm_newtonSchulzSqrtApprox_sub_le`, `Matrix.PosSemidef.exists_l2_opNorm_newtonSchulzSqrtApprox_pow_sub_le`, `Matrix.PosSemidef.exists_spectral_newtonSchulzSqrtApprox_sub_le`.
- `Matrix.newtonSchulzSqrtApprox_fin_two_witness`, `Matrix.newtonSchulzSqrtApprox_neg_one_witness`.

**Sources**: [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Higham 1997](https://doi.org/10.1023/a:1019150005407), *Stable iterations for the matrix square root*; [Denman & Beavers 1976](https://doi.org/10.1016/0096-3003(76)90020-5), *The matrix sign function and computations in systems*


### Numerical Rank, Two-Sided Low-Rank Approximation, and Factored Generalized Eigenproblems

`PaperLib.NumericalAnalysis.LinearAlgebra.NumericalRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/NumericalRank.lean) · 90 public theorems · 5 definitions · 1,164 lines

Flags: 1 formalization caveat

This module develops four interconnected topics in numerical linear algebra inside `namespace Matrix`:

1. **Numerical $\varepsilon$-rank (`Matrix.numericalRank`)**: for `A : Matrix m n 𝕜` (`[RCLike 𝕜]`) and `ε : ℝ`, `A.numericalRank ε := sInf {k : ℕ | ∃ Q, Q.rank ≤ k ∧ ‖A - Q‖ ≤ ε}` in the Euclidean spectral operator norm (`Matrix.Norms.L2Operator`). We prove the spectral Mirsky–Eckart–Young lower bound, exact characterization via `Matrix.truncatedSVD`, explicit negative-tolerance guard (`sInf ∅ = 0`), antitonicity on `[0, ∞)`, `A.numericalRank 0 = A.rank`, the singular-value counting formula `#{j | ε < σ_j(A)}`, diagonal specialization, and concrete `Fin 2` witnesses on `diag(2, 1)`.
2. **Factored Moore–Penrose pseudoinverse**: over any star-ordered field `R`, we connect column linear independence `LinearIndependent R Lᵀ`, `Function.Injective L.mulVec`, and Gram invertibility `IsUnit (Lᴴ * L)`; prove the universal rank-free Gram pseudoinverse identities `(Zᴴ * Z).pinv = Z.pinv * Z.pinvᴴ`, `(Z * Zᴴ).pinv = Z.pinvᴴ * Z.pinv`, and `Z * (Zᴴ * Z).pinv * Zᴴ = Z * Z.pinv`; and establish the triple-product reverse-order law `(L * S * R₀).pinv = R₀.pinv * S⁻¹ * L.pinv` together with its spectral factorization corollary `(Wᴴ * P * W).pinv = (Uᴴ * W).pinv * (diagonal s)⁻¹ * (Wᴴ * U).pinv`.
3. **Two-sided low-rank approximation (`Matrix.twoSidedApprox`, `Matrix.sketchNystromApprox`, `Matrix.gramCore`, `Matrix.gramLowRankApprox`)**: the ansatz `Z * B * Zᴴ`, the sketched Nyström approximant `Z * (Wᴴ * Z).pinv * Zᴴ` (named `sketchNystromApprox` to complement the column-submatrix `Matrix.nystromApprox` in `PaperLib.LinearAlgebra.Matrix.CrossApproximation`), and the Gram-projected approximant `Z * ((Zᴴ * Z).pinv * (Zᴴ * P * Z) * (Zᴴ * Z).pinv) * Zᴴ = (Z * Z.pinv) * P * (Z * Z.pinv)`. We establish compressed reproduction, cyclic trace formulas, exact Frobenius Pythagorean orthogonality and global optimality of `gramLowRankApprox P Z`, and exact recovery for both approximants under full column rank of `Wᴴ * U`.
4. **Factored generalized eigenvalue and trace correspondence**: for `P = U * diagonal s * Uᴴ` with `Uᴴ * U = 1`, we prove forward existence at `C = (Uᴴ * W).pinv`, quadratic/linear reduction, converse permutation recovery under `IsUnit (Uᴴ * W * C)` via the Leibniz determinant expansion, trace equality `(diagonal ξ).trace = (diagonal s).trace = P.trace`, the factored pseudoinverse trace identity `((Wᴴ * P * W).pinv * (Wᴴ * P ^ 2 * W)).trace = P.trace`, and a sharpness counterexample (`exists_rank_deficient_generalizedEigenvalue_ne`).

**Main declarations**

- `Matrix.numericalRank`, `Matrix.singularValues_le_l2_opNorm_sub_of_rank_le`, `Matrix.numericalRank_of_neg`, `Matrix.numericalRank_zero`, `Matrix.numericalRank_anti`, `Matrix.numericalRank_eq_card_singularValues_gt`, `Matrix.numericalRank_diagonal_of_antitone`.
- `Matrix.linearIndependent_transpose_iff_mulVec_injective`, `Matrix.isUnit_conjTranspose_mul_self_iff_linearIndependent_transpose`, `Matrix.pinv_conjTranspose_mul_self`, `Matrix.mul_pinv_conjTranspose_mul_self_mul_conjTranspose`, `Matrix.pinv_mul_mul_of_full_rank`, `Matrix.pinv_conjTranspose_mul_diagonal_mul_of_isUnit`.
- `Matrix.twoSidedApprox`, `Matrix.sketchNystromApprox`, `Matrix.gramCore`, `Matrix.gramLowRankApprox`, `Matrix.gramLowRankApprox_eq_rangeProj_mul`, `Matrix.frobenius_inner_sub_gramLowRankApprox_twoSidedApprox`, `Matrix.frobenius_norm_sq_sub_twoSidedApprox`, `Matrix.frobenius_norm_sub_gramLowRankApprox_le`, `Matrix.sketchNystromApprox_eq_of_isUnit`, `Matrix.gramLowRankApprox_eq_of_isUnit`.
- `Matrix.generalizedEigenvalue_pinv_of_isUnit`, `Matrix.diagonal_mul_eq_of_generalizedEigenvalue`, `Matrix.exists_perm_eq_of_diagonal_mul_eq_mul_diagonal`, `Matrix.exists_perm_generalizedEigenvalue_eq_of_isUnit`, `Matrix.trace_diagonal_eq_trace_of_generalizedEigenvalue`, `Matrix.trace_pinv_conjTranspose_mul_sq_eq_trace`, `Matrix.exists_rank_deficient_generalizedEigenvalue_ne`.

**Literature-linked results**

- *theorem, exact match* — Spectral-norm numerical ε-rank, two-sided low-rank projection approximation, generalized Nyström approximation, and Gram-core low-rank factorization. (5 declarations; Golub & Van Loan 2013; Halko, Martinsson & Tropp 2011)
- *theorem, exact match* — Mirsky-Eckart-Young spectral lower bound, singular-value threshold formula for numerical ε-rank, factored Gram pseudoinverse identities, and generalized eigenvalue trace identities. (7 declarations; Golub & Van Loan 2013; Eckart & Young 1936; Mirsky 1960)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Hansen 1998](https://doi.org/10.1137/1.9780898719697), *Rank-Deficient and Discrete Ill-Posed Problems*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Halko, Martinsson & Tropp 2011](https://doi.org/10.1137/090771806), *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*; [Eckart & Young 1936](https://doi.org/10.1007/bf02288367), *The Approximation of One Matrix by Another of Lower Rank*; [Mirsky 1960](https://doi.org/10.1093/qmath/11.1.50), *Symmetric Gauge Functions and Unitarily Invariant Norms*


### Geometric Mean Spectral Balancing for Subspace-Embedded Matrices

`PaperLib.NumericalAnalysis.LinearAlgebra.ObliviousSketch.Balancing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ObliviousSketch/Balancing.lean) · 32 public theorems · 4 definitions · 1,039 lines

Flags: 2 formalization caveats

This module develops the deterministic spectral balancing operator in the sketch space over `ℝ`:

1. **Geometric mean (`Matrix.geomMean`)**: defines `(∏ i, σ i) ^ (r⁻¹)` on `Fin r → ℝ`, with positivity, scalar homogeneity, monotonicity, and extreme-value / condition-number sandwiches.
2. **Rank-`r` prefix SVD extraction (`Matrix.CompactSVD.prefixCols`)**: extracts the leading `r` columns of a compact SVD and builds a canonical strictly positive rank-`A.rank` compact SVD from `Matrix.canonicalThinSVD`.
3. **Geometric balancing operator (`Matrix.CompactSVD.balancingLeftMatrix`, `Matrix.balancingMatrix`)**: defines $W = \tilde{U}\,\mathrm{diag}(\tilde{g}/\tilde{\sigma}_i)\,\tilde{U}^T + (I_s - \tilde{U}\tilde{U}^T)$ and proves that $W B$ collapses all `r` nonzero singular values of $B$ to $\tilde{g}$, enforces `(W * B).rankCondNumber = 1`, and satisfies $\|W\|_{2 \to 2} \le \kappa_r(B)$.
4. **Constructive balancing theorem & structured perturbation stability**: proves that whenever $\Phi$ is an $\varepsilon$-norm subspace embedding for $\mathrm{range}(A)$, the balanced sketch $S = W \Phi$ (for any ordered rank-`r` thin SVD of $B = \Phi A$, and canonically for `B.balancingMatrix * Φ`) achieves constant-factor singular-value bounds `((1 - ε) / κ₀) * σ_i(A) ≤ σ_i(S A) ≤ (1 + ε) * κ₀ * σ_i(A)`, perfect conditioning `(S A).rankCondNumber = 1`, Weyl stability under `E = U Δ Vᵀ`, and probabilistic transfer for any `(r, ε, δ)`-oblivious subspace embedding `μ`.

**Main declarations**

- `Matrix.geomMean`, `Matrix.geomMean_def`, `Matrix.geomMean_zero_dim`, `Matrix.geomMean_const`, `Matrix.geomMean_nonneg`, `Matrix.geomMean_pos`, `Matrix.geomMean_mul_const`, `Matrix.geomMean_mono`, `Matrix.le_geomMean`, `Matrix.geomMean_le`.
- `Matrix.CompactSVD.prefixCols`, `Matrix.CompactSVD.IsOrderedThinSVD.isCompactSVD_prefixCols_rank`, `Matrix.exists_compactSVD_rank`.
- `Matrix.CompactSVD.balancingLeftMatrix`, `Matrix.CompactSVD.balancingLeftMatrix_def`, `Matrix.CompactSVD.balancingLeftMatrix_zero_rank`, `Matrix.balancingMatrix`, `Matrix.balancingMatrix_def`, `Matrix.balancingMatrix_zero`, `Matrix.CompactSVD.IsCompactSVD.balancingLeftMatrix_mul_eq`, `Matrix.CompactSVD.IsCompactSVD.singularValues_balancingLeftMatrix_mul`, `Matrix.CompactSVD.IsCompactSVD.rankCondNumber_balancingLeftMatrix_mul_eq_one`, `Matrix.CompactSVD.IsCompactSVD.l2_opNorm_balancingLeftMatrix_le`.
- `Matrix.IsNormSubspaceEmbedding.singularValues_mul_le`, `Matrix.IsNormSubspaceEmbedding.rank_mul_eq`, `Matrix.IsNormSubspaceEmbedding.rankCondNumber_mul_le`, `Matrix.CompactSVD.IsCompactSVD.balancing_spectral_and_perturbation`, `Matrix.IsNormSubspaceEmbedding.balancing_spectral_and_perturbation`, `Matrix.IsObliviousSubspaceEmbedding.prob_balancing_spectral_and_perturbation`, `Matrix.exists_balancing_spectral_and_perturbation_fin_three_two`.

**Literature-linked results**

- *theorem, exact match* — Defines the geometric mean of singular values, rank-r compact SVD prefix extraction, and the geometric spectral balancing left-multiplier W = U diag(g/σ_i) Uᵀ + (I - U Uᵀ). (4 declarations; Mango & Katende 2025; Woodruff 2014)
- *theorem, exact match* — Proves exact singular-value collapse, unit rank-relative conditioning, operator-norm bound ‖W‖ ≤ κ_r(B), structured Weyl perturbation stability, and probabilistic transfer for oblivious subspace embeddings. (10 declarations; Mango & Katende 2025; Woodruff 2014)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Mango & Katende 2025](https://doi.org/10.48550/arxiv.2511.12802), *Preserving Extreme Singular Values with One Oblivious Sketch*; [Woodruff 2014](https://doi.org/10.1561/0400000060), *Sketching as a Tool for Numerical Linear Algebra*


### Single-Sketch Extreme-Values Conjecture (Mango–Katende)

`PaperLib.NumericalAnalysis.LinearAlgebra.ObliviousSketch.Conjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ObliviousSketch/Conjecture.lean) · 5 public theorems · 1 definitions · 225 lines

This module formalizes the open Single-Sketch Extreme-Values Conjecture of J. M. Mango and R. Katende (2025, `arXiv:2511.12802v1`) as a canonical `Prop` predicate `Matrix.SingleSketchExtremeValuesConjecture` and proves unconditional structural consequences in standard Lean axioms:

1. **Conjecture predicate (`Matrix.SingleSketchExtremeValuesConjecture`)**: existence of universal positive constants $C, c_1, C_1, c_2, C_2$ and failure probability $0 < \delta < 1/3$ such that whenever $1 \le r \le \min(m, n)$ and $s \ge C r \log(r + 1)$, there exists an oblivious probability distribution $\mu$ on `Matrix (Fin s) (Fin m) ℝ` preserving both the top singular value $\sigma_0(A)$ and the $r$-th singular value $\sigma_{r-1}(A) = \sigma_{\min}^+(A)$ up to multiplicative constants $(c_1, C_1)$ and $(c_2, C_2)$ with probability at least $1 - \delta$ for every `A : Matrix (Fin m) (Fin n) ℝ` of rank `r`.
2. **Rank and minimum-positive singular value preservation (`Matrix.SingleSketchExtremeValuesConjecture.exists_rank_and_minPosSingularValue_preserving`)**: on the conjecture's good event, the sketched matrix `S * A` preserves exact rank `r` and hence $\sigma_{r-1}(S A) = \sigma_{\min}^+(S A)$.
3. **Rank-relative condition number preservation (`Matrix.SingleSketchExtremeValuesConjecture.exists_rankCondNumber_sandwich`, `Matrix.SingleSketchExtremeValuesConjecture.exists_rankCondNumber_le`)**: on the same event, $(c_1 / C_2)\,\kappa_r(A) \le \kappa_r(S A) \le (C_1 / c_2)\,\kappa_r(A)$, and in particular $\kappa_r(S A) \le (C_1 / c_2)\,\kappa_r(A)$ with probability at least $1 - \delta$.

**Main declarations**

- `Matrix.SingleSketchExtremeValuesConjecture`, `Matrix.singleSketchExtremeValuesConjecture_def`, `Matrix.singleSketchExtremeValuesConjecture_iff`.
- `Matrix.SingleSketchExtremeValuesConjecture.exists_rank_and_minPosSingularValue_preserving`, `Matrix.SingleSketchExtremeValuesConjecture.exists_rankCondNumber_sandwich`, `Matrix.SingleSketchExtremeValuesConjecture.exists_rankCondNumber_le`.

**Literature-linked results**

- *theorem, exact match* — Formalizes the open Single-Sketch Extreme-Values Conjecture of Mango and Katende (2025): existence of an oblivious sketch distribution at s ≥ C r log(r + 1) preserving both σ_0(A) and σ_{r-1}(A) up to universal multiplicative constants. (1 declaration; Mango & Katende 2025)
- *theorem, exact match* — Proves unconditional structural consequences of SingleSketchExtremeValuesConjecture: rank and minimum positive singular value preservation, and two-sided rank-relative condition-number preservation. (3 declarations; Mango & Katende 2025; Woodruff 2014)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Mango & Katende 2025](https://doi.org/10.48550/arxiv.2511.12802), *Preserving Extreme Singular Values with One Oblivious Sketch*; [Woodruff 2014](https://doi.org/10.1561/0400000060), *Sketching as a Tool for Numerical Linear Algebra*


### CountSketch Oblivious Subspace Embedding Theorem

`PaperLib.NumericalAnalysis.LinearAlgebra.ObliviousSketch.CountSketchOSE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ObliviousSketch/CountSketchOSE.lean) · 4 public theorems · 0 definitions · 152 lines

This module bridges the CountSketch squared-norm subspace embedding bound from `PaperLib.Probability.Concentration.CountSketch` (`Matrix.probReal_countSketch_subspaceEmbedding`) to the canonical norm-form oblivious subspace embedding interface `Matrix.IsObliviousSubspaceEmbedding` in `PaperLib.NumericalAnalysis.LinearAlgebra.ObliviousSketch.Defs`, unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Norm-form subspace embedding for CountSketch (`PaperLib.Matrix.probReal_countSketchMatrixMeasure_isNormSubspaceEmbedding`)**: for any `s > 0`, `A : Matrix (Fin m) (Fin d) ℝ`, `0 < ε < 1`, `0 < δ`, and `2 * d ^ 2 / (ε ^ 2 * δ) ≤ s`, `Matrix.countSketchMatrixMeasure s m hs` produces a norm-form `ε`-subspace embedding of `LinearMap.range A.toEuclideanLin` with probability at least `1 - δ`.
2. **Rank-zero base case (`PaperLib.Matrix.isObliviousSubspaceEmbedding_countSketchMatrixMeasure_zero`)**: at `r = 0`, `Matrix.countSketchMatrixMeasure s m hs` is a `(0, ε, δ)`-oblivious subspace embedding for all `s > 0`, `m : ℕ`, `0 ≤ ε < 1`, and `0 ≤ δ ≤ 1`.
3. **CountSketch oblivious subspace embedding theorem (`PaperLib.Matrix.isObliviousSubspaceEmbedding_countSketchMatrixMeasure`)**: for all `s, m, r : ℕ` with `0 < s`, `0 < ε < 1`, `0 < δ ≤ 1`, and `2 * r ^ 2 / (ε ^ 2 * δ) ≤ s`, `Matrix.countSketchMatrixMeasure s m hs` is an `(r, ε, δ)`-oblivious subspace embedding.
4. **Rank-two impossibility theorem (`PaperLib.Matrix.not_isObliviousSubspaceEmbedding_countSketch_rank_two`)**: at `s = 1`, `m = 2`, `r = 2`, `ε = 1 / 2`, and `δ = 1 / 2`, `Matrix.countSketchMatrixMeasure 1 2` is not a `(2, 1 / 2, 1 / 2)`-oblivious subspace embedding because every `1 × 2` realization has rank at most `1 < 2`.

**Main results**

- `PaperLib.Matrix.probReal_countSketchMatrixMeasure_isNormSubspaceEmbedding`
- `PaperLib.Matrix.isObliviousSubspaceEmbedding_countSketchMatrixMeasure_zero`
- `PaperLib.Matrix.isObliviousSubspaceEmbedding_countSketchMatrixMeasure`
- `PaperLib.Matrix.not_isObliviousSubspaceEmbedding_countSketch_rank_two`

**Literature-linked results**

- *theorem, exact match* — Proves the CountSketch oblivious subspace embedding theorem at sketch dimension s ≥ 2 r² / (ε² δ), together with the rank-two impossibility bound. (4 declarations; Clarkson & Woodruff 2012; Meng & Mahoney 2012; Nelson & Nguyên 2013; Woodruff 2014)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Clarkson & Woodruff 2012](https://doi.org/10.48550/arxiv.1207.6365), *Low Rank Approximation and Regression in Input Sparsity Time*; [Meng & Mahoney 2012](https://doi.org/10.48550/arxiv.1210.3135), *Low-distortion Subspace Embeddings in Input-sparsity Time and Applications to Robust Linear Regression*; [Nelson & Nguyên 2013](https://doi.org/10.1109/focs.2013.21), *OSNAP: Faster Numerical Linear Algebra Algorithms via Sparser Subspace Embeddings*; [Woodruff 2014](https://doi.org/10.1561/0400000060), *Sketching as a Tool for Numerical Linear Algebra*


### Rank-Relative Condition Number, Norm Subspace Embeddings, and Oblivious Subspace Embeddings

`PaperLib.NumericalAnalysis.LinearAlgebra.ObliviousSketch.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ObliviousSketch/Defs.lean) · 42 public theorems · 3 definitions · 760 lines

Flags: 1 formalization caveat

This module introduces the rank-relative Euclidean condition number `Matrix.rankCondNumber`, norm-form subspace embeddings `Matrix.IsNormSubspaceEmbedding`, and oblivious subspace embeddings `Matrix.IsObliviousSubspaceEmbedding` over real and complex finite-dimensional Euclidean spaces:

1. **Rank-relative condition number (`Matrix.rankCondNumber`)**: defined as $\kappa_r(A) = \|A\|_{2 \to 2} / \sigma_{\min}^+(A)$ (`‖A‖ / A.minPosSingularValue`) under `Matrix.Norms.L2Operator`. For nonzero matrices, $1 \le \kappa_r(A)$, and for nonsingular square matrices $\kappa_r(A) = \kappa_2(A)$ (`Matrix.l2CondNumber`). Includes concrete `Fin 2` witnesses for both nonsingular and rank-1 matrices.
2. **Norm subspace embeddings (`Matrix.IsNormSubspaceEmbedding`)**: two-sided linear-norm distortion bounds $(1 - \varepsilon)\|y\|_2 \le \|\Theta y\|_2 \le (1 + \varepsilon)\|y\|_2$ for $0 \le \varepsilon < 1$ and $y \in Y$, squared-norm bounds, monotonicity, injectivity, bidirectional conversion with squared-norm subspace embeddings (`Matrix.IsSubspaceEmbedding`), orthonormal-column singular-value characterization, closedness, and Borel measurability on `Matrix (Fin s) (Fin m) ℝ`.
3. **Oblivious subspace embeddings (`Matrix.IsObliviousSubspaceEmbedding`)**: probability measures $\mu$ on `Matrix (Fin s) (Fin m) ℝ` guaranteeing `IsNormSubspaceEmbedding W ε` with probability at least $1 - \delta$ for every $r$-dimensional subspace `W` of `EuclideanSpace ℝ (Fin m)`, monotonicity in `ε`, `δ`, and rank `r' ≤ r ≤ m`, orthonormal-column basis characterization for `r ≤ m`, and concrete `Fin 2` witnesses.

**Main declarations**

- `Matrix.rankCondNumber`, `Matrix.rankCondNumber_def`, `Matrix.rankCondNumber_zero`, `Matrix.rankCondNumber_nonneg`, `Matrix.one_le_rankCondNumber_of_ne_zero`, `Matrix.rankCondNumber_eq_div_singularValues`, `Matrix.rankCondNumber_eq_l2CondNumber_of_isUnit`, `Matrix.rankCondNumber_diagonal_three_one_fin_two`, `Matrix.rankCondNumber_rank_one_fin_two`.
- `Matrix.IsNormSubspaceEmbedding`, `Matrix.isNormSubspaceEmbedding_def`, `Matrix.isNormSubspaceEmbedding_iff`, `Matrix.IsNormSubspaceEmbedding.nonneg`, `Matrix.IsNormSubspaceEmbedding.lt_one`, `Matrix.IsNormSubspaceEmbedding.one_sub_pos`, `Matrix.IsNormSubspaceEmbedding.le_norm`, `Matrix.IsNormSubspaceEmbedding.norm_le`, `Matrix.IsNormSubspaceEmbedding.le_norm_sq`, `Matrix.IsNormSubspaceEmbedding.norm_sq_le`, `Matrix.IsNormSubspaceEmbedding.mono`, `Matrix.IsNormSubspaceEmbedding.mono_eps`, `Matrix.IsNormSubspaceEmbedding.eq_zero_of_apply_eq_zero`, `Matrix.IsNormSubspaceEmbedding.injOn`, `Matrix.isNormSubspaceEmbedding_one`, `Matrix.IsSubspaceEmbedding.to_isNormSubspaceEmbedding`, `Matrix.IsNormSubspaceEmbedding.to_isSubspaceEmbedding_of_lt`, `Matrix.isNormSubspaceEmbedding_range_iff_singularValues`, `Matrix.isClosed_setOf_isNormSubspaceEmbedding`, `Matrix.measurableSet_setOf_isNormSubspaceEmbedding`.
- `Matrix.IsObliviousSubspaceEmbedding`, `Matrix.isObliviousSubspaceEmbedding_def`, `Matrix.isObliviousSubspaceEmbedding_iff`, `Matrix.IsObliviousSubspaceEmbedding.isProbabilityMeasure`, `Matrix.IsObliviousSubspaceEmbedding.eps_nonneg`, `Matrix.IsObliviousSubspaceEmbedding.eps_lt_one`, `Matrix.IsObliviousSubspaceEmbedding.delta_nonneg`, `Matrix.IsObliviousSubspaceEmbedding.delta_le_one`, `Matrix.IsObliviousSubspaceEmbedding.prob_subspace_ge`, `Matrix.IsObliviousSubspaceEmbedding.mono_eps`, `Matrix.IsObliviousSubspaceEmbedding.mono_delta`, `Matrix.IsObliviousSubspaceEmbedding.mono_rank`, `Matrix.isObliviousSubspaceEmbedding_iff_orthonormal_cols`, `Matrix.exists_isNormSubspaceEmbedding_fin_two`, `Matrix.not_isNormSubspaceEmbedding_fin_two_proj`, `Matrix.isObliviousSubspaceEmbedding_dirac_one_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Defines the rank-relative Euclidean condition number κ_r(A), norm-form ε-subspace embeddings, and (r, ε, δ)-oblivious subspace embeddings. (3 declarations; Woodruff 2014; Nelson & Nguyên 2013; Cohen 2016)
- *theorem, exact match* — Proves singular-value characterizations, equivalence between norm-form and squared-norm subspace embeddings, closedness and Borel measurability, and the orthonormal-column OSE reduction. (9 declarations; Woodruff 2014; Cohen 2016; Halko, Martinsson & Tropp 2011)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Woodruff 2014](https://doi.org/10.1561/0400000060), *Sketching as a Tool for Numerical Linear Algebra*; [Nelson & Nguyên 2013](https://doi.org/10.1109/focs.2013.21), *OSNAP: Faster Numerical Linear Algebra Algorithms via Sparser Subspace Embeddings*; [Cohen 2016](https://doi.org/10.5555/2884435.2884456), *Nearly tight oblivious subspace embeddings by trace inequalities*; [Halko, Martinsson & Tropp 2011](https://doi.org/10.1137/090771806), *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*


### Failure-Probability Lower Bound for Oblivious Subspace Embeddings

`PaperLib.NumericalAnalysis.LinearAlgebra.ObliviousSketch.DeltaLowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ObliviousSketch/DeltaLowerBound.lean) · 3 public theorems · 1 definitions · 883 lines

This module establishes the failure-probability lower bound `s ≥ c · min(m, log(1 / δ) / ε²)` for oblivious subspace embeddings on `ℝ^m` via a radial Gaussian dilation argument along the kernel of a fixed sketching matrix. All results are proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.stdGaussian_smul_ge_of_forall_mem`: Gaussian mass lower bound under radial dilation `A ↦ c • A` (`c ≥ 1`) for measurable sets contained in a ball `‖x‖² ≤ R`.
- `Matrix.stdGaussian_not_norm_mem_ge_of_mul_le`: fixed-matrix Gaussian anti-concentration bound showing that any `s × m` matrix with `200 * s ≤ m` and `1000 ≤ m` must distort a non-negligible standard Gaussian fraction of vectors in `ℝ^m`.
- `Matrix.IsObliviousSubspaceEmbedding.log_inv_delta_div_eps_sq_le`: lower bound `(1 / 10 ^ 13) * min m (log (1 / δ) / ε²) ≤ s` for any `(r, ε, δ)`-oblivious subspace embedding with `1 ≤ r ≤ m`, `0 < ε < 1 / 2`, and `0 < δ < 1 / 3`.

**Literature-linked results**

- *theorem, exact match* — Proves the failure-probability row-dimension lower bound s ≥ c min(m, log(1/δ)/ε²) for oblivious subspace embeddings via radial Gaussian dilation anti-concentration. (3 declarations; Nelson & Nguyên 2013; Woodruff 2014)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Nelson & Nguyên 2013](https://doi.org/10.48550/arxiv.1308.3280), *Lower bounds for oblivious subspace embeddings*; [Woodruff 2014](https://doi.org/10.1561/0400000060), *Sketching as a Tool for Numerical Linear Algebra*


### Gaussian Oblivious Subspace Embeddings via $\varepsilon$-Net Concentration

`PaperLib.NumericalAnalysis.LinearAlgebra.ObliviousSketch.GaussianOSE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ObliviousSketch/GaussianOSE.lean) · 12 public theorems · 2 definitions · 468 lines

Flags: 1 formalization caveat

This module constructs the canonical scaled Gaussian sketch distribution `Matrix.scaledGaussianMatrixMeasure s m` on `Matrix (Fin s) (Fin m) ℝ` (entries i.i.d. $\mathcal{N}(0, 1/s)$) and proves under standard Lean axioms that it is an `(r, ε, δ)`-oblivious subspace embedding (`Matrix.IsObliviousSubspaceEmbedding`) whenever `1 ≤ r`, `0 < ε < 1`, `0 < δ < 1 / 10`, and `96 * ε⁻¹ ^ 2 * r * log (r / δ) ≤ s`:

1. **Scaled Gaussian matrix distribution (`Matrix.gaussianScaledMatrix`, `Matrix.scaledGaussianMatrixMeasure`)**: defines `(1 / √s) • Matrix.of G`, establishes continuity, measurability, probability-measure status, and exact agreement of `(gaussianScaledMatrix s m G).toEuclideanLin` with `ProbabilityTheory.gaussianProjectionLinearMap`.
2. **Net-to-subspace-embedding bridge (`Matrix.l2_opNorm_sub_one_le_of_net`, `Matrix.isNormSubspaceEmbedding_of_l2_opNorm_sub_one_le`, `Matrix.exists_unitSphere_quarter_net`)**: proves via the Hermitian spectral theorem for `H = Mᵀ * M - 1` that `|‖M u‖² - 1| ≤ ε / 2` on a `(1 / 4)`-net of the Euclidean unit sphere `S^{r-1}` implies `‖Mᵀ * M - 1‖ ≤ ε`, which implies `IsNormSubspaceEmbedding`, and extracts a `(1 / 4)`-net of cardinality at most `10 ^ r` from `Metric.euclidean_packing_bound`.
3. **Gaussian OSE theorem (`Matrix.isObliviousSubspaceEmbedding_scaledGaussianMatrixMeasure`, `Matrix.isObliviousSubspaceEmbedding_scaledGaussianMatrixMeasure_zero`)**: combines the chi-squared projection tail bound `ProbabilityTheory.measureReal_norm_sq_gaussianProjectionLinearMap_two_sided_le` with a union bound over the `10 ^ r`-point net, plus the `r = 0` base case and a concrete dimension-reducing non-vacuity witness (`m = 2`, `r = 1`, `s = 11000`, `ε = 1 / 4`, `δ = 1 / 100`).

**Main declarations**

- `Matrix.gaussianScaledMatrix`, `Matrix.gaussianScaledMatrix_def`, `Matrix.gaussianScaledMatrix_apply`, `Matrix.continuous_gaussianScaledMatrix`, `Matrix.measurable_gaussianScaledMatrix`, `Matrix.gaussianScaledMatrix_toEuclideanLin_eq`, `Matrix.scaledGaussianMatrixMeasure`, `Matrix.scaledGaussianMatrixMeasure_def`, `Matrix.isProbabilityMeasure_scaledGaussianMatrixMeasure`.
- `Matrix.exists_unitSphere_quarter_net`, `Matrix.l2_opNorm_sub_one_le_of_net`, `Matrix.isNormSubspaceEmbedding_of_l2_opNorm_sub_one_le`.
- `Matrix.isObliviousSubspaceEmbedding_scaledGaussianMatrixMeasure_zero`, `Matrix.isObliviousSubspaceEmbedding_scaledGaussianMatrixMeasure`, `Matrix.exists_scaledGaussian_obliviousSubspaceEmbedding_witness`.

**Literature-linked results**

- *theorem, exact match* — Defines the scaled Gaussian sketching matrix (1/√s) G and its pushforward probability measure on Matrix (Fin s) (Fin m) ℝ. (2 declarations; Woodruff 2014; Vershynin 2018)
- *theorem, exact match* — Proves the Gaussian oblivious subspace embedding theorem via a (1/4)-net on the unit sphere and chi-squared tail concentration. (6 declarations; Woodruff 2014; Vershynin 2018; Halko, Martinsson & Tropp 2011)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Woodruff 2014](https://doi.org/10.1561/0400000060), *Sketching as a Tool for Numerical Linear Algebra*; [Halko, Martinsson & Tropp 2011](https://doi.org/10.1137/090771806), *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*


### Nelson–Nguyên Oblivious Subspace Embedding Lower Bound

`PaperLib.NumericalAnalysis.LinearAlgebra.ObliviousSketch.LowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ObliviousSketch/LowerBound.lean) · 7 public theorems · 0 definitions · 302 lines

This module proves the Nelson–Nguyên oblivious subspace embedding (OSE) row-dimension lower bound, derives its sub-ambient corollary, and establishes structural bounds and hypothesis-sharpness witnesses:

1. **Rank-distortion lower bound for all `r ≥ 1` (`Matrix.IsObliviousSubspaceEmbedding.rank_div_eps_sq_le`)**: For `1 ≤ r ≤ m`, `0 < ε < 1 / 2`, `0 < δ < 1 / 3`, and every `(r, ε, δ)`-oblivious subspace embedding `μ` on `Matrix (Fin s) (Fin m) ℝ`, `(1 / 10 ^ 13) * min m (r / ε ^ 2) ≤ s`, combining `Matrix.IsObliviousSubspaceEmbedding.log_inv_delta_div_eps_sq_le` (`r = 1`) with `Matrix.IsObliviousSubspaceEmbedding.rank_div_eps_sq_le_of_two_le` (`2 ≤ r`).
2. **Nelson–Nguyên lower bound (`Matrix.nelsonNguyen_obliviousSubspaceEmbedding_lowerBound`)**: There exists an absolute constant `c₀ > 0` (explicitly `c₀ = 1 / (2 * 10 ^ 13)`) such that every `(r, ε, δ)`-oblivious subspace embedding `μ` on `Matrix (Fin s) (Fin m) ℝ` (`1 ≤ r ≤ m`, `0 < ε < 1 / 2`, `0 < δ < 1 / 3`) requires sketch dimension `s ≥ c₀ * min m ((r + log (1 / δ)) / ε ^ 2)`. The ambient cap `min m ...` is mathematically essential because the deterministic identity embedding `1 : Matrix (Fin m) (Fin m) ℝ` satisfies `IsObliviousSubspaceEmbedding` at `s = m` for arbitrarily small `ε > 0`.
3. **Sub-ambient corollary (`Matrix.nelsonNguyen_obliviousSubspaceEmbedding_lowerBound_of_le_dim`)**: Specializes the lower bound to `(r + log (1 / δ)) / ε ^ 2 ≤ m`.
4. **Structural bounds and sharpness witnesses**:
- `Matrix.IsObliviousSubspaceEmbedding.rank_le`: `r ≤ s` whenever `r ≤ m` and `δ < 1`.
- `Matrix.IsObliviousSubspaceEmbedding.base_lowerBound_of_ge_one_fourth`: explicit constant `1 / 80` for `1 / 4 ≤ ε < 1 / 2` and `1 / 10 ≤ δ < 1 / 3`.
- `Matrix.exists_isObliviousSubspaceEmbedding_not_div_eps_sq`: refutes dropping `min m ...` via `Measure.dirac (1 : Matrix (Fin 2) (Fin 2) ℝ)`.
- `Matrix.exists_isObliviousSubspaceEmbedding_zero_rank_lt`: refutes dropping `1 ≤ r` via `Measure.dirac (0 : Matrix (Fin 0) (Fin 2) ℝ)`.

**Main declarations**

- `Matrix.IsObliviousSubspaceEmbedding.rank_div_eps_sq_le`, `Matrix.nelsonNguyen_obliviousSubspaceEmbedding_lowerBound`, `Matrix.nelsonNguyen_obliviousSubspaceEmbedding_lowerBound_of_le_dim`, `Matrix.IsObliviousSubspaceEmbedding.rank_le`, `Matrix.IsObliviousSubspaceEmbedding.base_lowerBound_of_ge_one_fourth`, `Matrix.exists_isObliviousSubspaceEmbedding_not_div_eps_sq`, `Matrix.exists_isObliviousSubspaceEmbedding_zero_rank_lt`.

**Literature-linked results**

- *theorem, exact match* — Proves the Nelson–Nguyên oblivious subspace embedding row-dimension lower bound s ≥ c₀ min(m, (r + log(1/δ))/ε²) and its sub-ambient corollary. (5 declarations; Nelson & Nguyên 2013; Woodruff 2014)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Nelson & Nguyên 2013](https://doi.org/10.48550/arxiv.1308.3280), *Lower bounds for oblivious subspace embeddings*; [Woodruff 2014](https://doi.org/10.1561/0400000060), *Sketching as a Tool for Numerical Linear Algebra*


### Column-Submatrix Restriction and Rank-Distortion Lower Bound for Oblivious Subspace Embeddings

`PaperLib.NumericalAnalysis.LinearAlgebra.ObliviousSketch.RankLowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ObliviousSketch/RankLowerBound.lean) · 2 public theorems · 0 definitions · 1,278 lines

This module proves under standard Lean axioms that oblivious subspace embeddings are closed under column-submatrix restriction and satisfy an explicit rank-distortion row-dimension lower bound `(1 / 10 ^ 9) * min m (r / ε ^ 2) ≤ s` for `2 ≤ r ≤ m`, `0 < ε < 1 / 2`, and `0 < δ < 1 / 3`:

1. **Column-submatrix restriction (`Matrix.IsObliviousSubspaceEmbedding.submatrix_cols`)**: pushing forward an `(r, ε, δ)`-oblivious subspace embedding `μ` on `Matrix (Fin s) (Fin m) ℝ` along extraction of the leading `m₀ ≤ m` columns produces an `(r, ε, δ)`-oblivious subspace embedding on `Matrix (Fin s) (Fin m₀) ℝ`.
2. **Rank-distortion lower bound (`Matrix.IsObliviousSubspaceEmbedding.rank_div_eps_sq_le_of_two_le`)**: combines column-submatrix restriction to an intermediate ambient dimension `m₀`, polymorphic standard Gaussian Gram concentration via a `(1 / 4)`-net and chi-squared tail bounds, Fubini extraction of a deterministic sketch matrix `S`, orthogonal decomposition along a kernel subspace `K ≤ ker S.toEuclideanLin`, bilinear polarization of the norm-preservation inequalities, and shifted orthonormal inner-product anti-concentration on `stdGaussian K`.

**Main declarations**

- `Matrix.IsObliviousSubspaceEmbedding.submatrix_cols`
- `Matrix.IsObliviousSubspaceEmbedding.rank_div_eps_sq_le_of_two_le`

**Literature-linked results**

- *theorem, exact match* — Proves closure of oblivious subspace embeddings under column-submatrix restriction and the rank-distortion lower bound s ≥ c min(m, r/ε²) for r ≥ 2. (2 declarations; Nelson & Nguyên 2013; Woodruff 2014)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Nelson & Nguyên 2013](https://doi.org/10.48550/arxiv.1308.3280), *Lower bounds for oblivious subspace embeddings*; [Woodruff 2014](https://doi.org/10.1561/0400000060), *Sketching as a Tool for Numerical Linear Algebra*


### Falgout–Vassilevski–Zikatanov Two-Grid Identity and Optimal AMG Interpolation

`PaperLib.NumericalAnalysis.LinearAlgebra.OptimalAMG` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/OptimalAMG.lean) · 44 public theorems · 5 definitions · 1,459 lines

Flags: 1 formalization caveat

For Hermitian positive-definite matrices $A, \widetilde{M} \in M_{I \times I}(\mathbb{K})$ over `[RCLike 𝕜]`, this module defines the $A$-energy operator norm $\|E\|_A$, the two-metric algebraic multigrid (AMG) approximation measure $\kappa(A, \widetilde{M}, P, v)$ and its supremum $K(P)$, and the normalized pencil matrix $H_{\mathrm{pen}}(A, \widetilde{M}) = \widetilde{M}^{-1/2} A \widetilde{M}^{-1/2}$. It establishes the $C^*$-adjoint symmetrized smoother identities, the exact Falgout–Vassilevski–Zikatanov identity $\|E_c(P^*, A, P)(I - \widetilde{M}^{-1} A)E_c(P^*, A, P)\|_A = 1 - K(P)^{-1}$, the Brannick–Courant–Fischer lower bound $K(P) \ge \lambda_{n_c + 1}^{-1}$ with sharp attainment on minimal generalized eigenspaces, and a concrete $2 \times 1$ optimal-versus-suboptimal witness.

**Main declarations**

- `Matrix.energyOpNorm`, `Matrix.amgApproxMeasure`, `Matrix.amgApproxSup`, `Matrix.amgPencilMatrix`, `Matrix.isHermitian_amgPencilMatrix`, `Matrix.posDef_amgPencilMatrix`, `Matrix.amgOptimalProlongation`.
- `Matrix.energyNorm_toEuclideanLin_le_energyOpNorm_mul`, `Matrix.energyOpNorm_mul_le`, `Matrix.bddAbove_energyNorm_div`, `Matrix.energyOpNorm_eq_sSup`, `Matrix.energyOpNorm_twoGrid_eq_sq`, `Matrix.energyOpNorm_twoGrid_eq_consolidated`, `Matrix.energyOpNorm_twoGrid_sq_eq_consolidated`, `Matrix.bddAbove_amgApproxMeasure`, `Matrix.nonempty_amgApproxMeasure`, `Matrix.one_le_amgApproxSup`, `Matrix.energyOpNorm_amgErrorPropagation_mul_one_sub_mul_eq`.
- `Matrix.eigenvaluesInc_amgPencilMatrix_pos`, `Matrix.eigenvaluesInc_amgPencilMatrix_le_one`, `Matrix.exists_generalized_eigenbasis_of_isHermitian_posDef`, `Matrix.eq_eigenvaluesInc_amgPencilMatrix_of_conjTranspose_mul`, `Matrix.eq_eigenvaluesInc_amgPencilMatrix_of_mul_eq`, `Matrix.inv_eigenvaluesInc_amgPencilMatrix_le_amgApproxSup`, `Matrix.mulVec_amgOptimalProlongation_injective`, `Matrix.range_mulVecLin_amgOptimalProlongation`, `Matrix.amgApproxSup_eq_inv_of_range_eq`, `Matrix.isLeast_amgApproxSup`, `Matrix.sInf_amgApproxSup_eq`, `Matrix.energyOpNorm_optimal_amg_le`, `Matrix.energyOpNorm_optimal_amg_eq`, `Matrix.energyOpNorm_optimal_amg_mul_one_sub_eq`, `Matrix.exists_optimal_vs_suboptimal_amg_fin_two`.

**Literature-linked results**

- *theorem, exact match* — A-energy operator norm, two-metric AMG approximation measure and supremum K(P), normalized pencil matrix, and optimal generalized-eigenvector prolongation. (5 declarations; Falgout, Vassilevski & Zikatanov 2005; Brannick, Cao, Kahl et al. 2018; Vassilevski 2008)
- *theorem, exact match* — Falgout-Vassilevski-Zikatanov two-grid energy-norm identity, Courant-Fischer lower bound on K(P), and optimality of the minimal generalized-eigenspace prolongation. (6 declarations; Falgout, Vassilevski & Zikatanov 2005; Brannick, Cao, Kahl et al. 2018)

**Sources**: [Vassilevski 2008](https://doi.org/10.1007/978-0-387-71564-3), *Multilevel Block Factorization Preconditioners*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Falgout, Vassilevski & Zikatanov 2005](https://doi.org/10.1002/nla.437), *On two-grid convergence estimates*; [Brannick, Cao, Kahl et al. 2018](https://doi.org/10.1137/17m1123456), *Optimal Interpolation and Compatible Relaxation in Classical Algebraic Multigrid*


### Orthogonal-Conjugate Diagonal Preconditioners and Reflexive DCT-II Diagonalization

`PaperLib.NumericalAnalysis.LinearAlgebra.OrthogonalDiagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/OrthogonalDiagonal.lean) · 91 public theorems · 7 definitions · 1,006 lines

Frobenius and Euclidean operator-norm theory of orthogonal-conjugate diagonal preconditioners `Cᵀ * diagonal (orthDiagEigenvalues C A) * C` for arbitrary real matrices `A`, the Ng–Chan–Tang two-dimensional Neumann DCT-II spectral decomposition and double stochasticity of doubly symmetric reflexive convolution operators, and the unit spectral norm of doubly stochastic matrices on nonempty finite index sets together with concrete `Fin 2` and `Fin 2 × Fin 2` witnesses.

**Main declarations**

- **Off-diagonal part**: `Matrix.offDiagPart_eq_sub_diagonal_diag`, `Matrix.offDiagPart_zero`, `Matrix.offDiagPart_diagonal`, `Matrix.diagonal_diag_add_offDiagPart`, `Matrix.offDiagPart_eq_zero_iff`, `Matrix.offDiagPart_eq_zero_iff_forall_ne`, `Matrix.isSymm_offDiagPart`.
- **Orthogonal-conjugate diagonal preconditioner**: `Matrix.orthDiagEigenvalues`, `Matrix.orthDiagEigenvalues_apply`, `Matrix.orthDiagEigenvalues_conj_diagonal`, `Matrix.orthDiagApprox`, `Matrix.isSymm_orthDiagApprox`, `Matrix.orthDiagApprox_conj_diagonal`, `Matrix.orthDiagApprox_idem`, `Matrix.orthDiagApprox_eq_self_iff`, `Matrix.orthDiagApprox_eq_self_iff_isSymm_and_offDiagPart`.
- **Frobenius & spectral norms**: `Matrix.frobenius_norm_mul_mul_transpose`, `Matrix.frobenius_norm_transpose_mul_mul`, `Matrix.frobenius_norm_orthDiagApprox_sub_eq_offDiagPart`, `Matrix.frobenius_norm_sq_orthDiagApprox_sub_eq_offDiagPart`, `Matrix.frobenius_norm_sq_conj_diagonal_sub`, `Matrix.frobenius_norm_orthDiagApprox_sub_le`, `Matrix.frobenius_norm_conj_diagonal_sub_eq_iff`, `Matrix.frobenius_norm_sq_orthDiagApprox_sub_eq_symm_skew`, `Matrix.l2_opNorm_transpose_mul_mul`, `Matrix.l2_opNorm_mul_mul_transpose`, `Matrix.l2_opNorm_diagonal_eq_sup'`, `Matrix.l2_opNorm_orthDiagApprox_sub`, `Matrix.l2_opNorm_orthDiagApprox_sub_eq_sup'`.
- **Neumann DCT-II & Ng–Chan–Tang diagonalization**: `Matrix.dct2Matrix`, `Matrix.dct2Matrix2D`, `Matrix.dct2Matrix_mem_unitaryGroup`, `Matrix.dct2Matrix2D_mem_unitaryGroup`, `Matrix.dct2Matrix_origin_pos`, `Matrix.dct2Matrix2D_origin_pos`, `Matrix.dct2Matrix_eigenvalue_eq_div_origin`, `Matrix.dct2Matrix2D_eigenvalue_eq_div_origin`, `Matrix.reflIdx`, `Matrix.reflIdx_coe`, `Matrix.cos_reflIdx`, `Matrix.reflConvMatrix2D`, `Matrix.reflConvMatrix2D_mulVec`, `Matrix.reflConvEigenvalues`, `Matrix.reflConvMatrix2D_eq_dct2Matrix2D_conj_diagonal`, `Matrix.isSymm_reflConvMatrix2D`, `Matrix.orthDiagEigenvalues_dct2Matrix2D_reflConvMatrix2D`, `Matrix.orthDiagApprox_dct2Matrix2D_reflConvMatrix2D`, `Matrix.reflConvMatrix2D_mem_doublyStochastic`.
- **Doubly stochastic spectral norm & witnesses**: `Matrix.l2_opNorm_reflConvMatrix2D_eq_one`, `Matrix.exists_orthDiagApprox_eq_self_fin_two`, `Matrix.exists_orthDiagApprox_ne_self_fin_two`, `Matrix.exists_reflConvMatrix2D_doublyStochastic_fin_two`, `Matrix.exists_reflConvMatrix2D_not_isSymm_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Orthogonal-conjugate diagonal preconditioner, 1D/2D Type-II discrete cosine transform matrices, and 2D reflexive Neumann convolution operator and eigenvalues. (7 declarations; Ng, Chan & Tang 1999)
- *theorem, exact match* — Orthogonality of 1D/2D DCT-II matrices, Ng-Chan-Tang spectral diagonalization of 2D symmetric reflexive boundary convolutions, double stochasticity, and unit spectral norm. (6 declarations; Ng, Chan & Tang 1999; Berman & Plemmons 1994)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Ng, Chan & Tang 1999](https://doi.org/10.1137/s1064827598341384), *A Fast Algorithm for Deblurring Models with Neumann Boundary Conditions*


### Smallest Singular Values, Inverse Operator Norms, and Orthonormal Submatrix Preliminaries

`PaperLib.NumericalAnalysis.LinearAlgebra.OrthonormalSubmatrix.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/OrthonormalSubmatrix/Basic.lean) · 20 public theorems · 0 definitions · 402 lines

For real square matrices `Q : Matrix (Fin k) (Fin k) ℝ`, this module develops general interfaces connecting the smallest singular value `matrixSingularValue Q (k - 1)`, invertibility, the inverse Euclidean `ℓ²` operator norm `‖Q⁻¹‖`, and the smallest Gram eigenvalue `IsHermitian.minEigenvalue`, together with orthogonal/row-permutation invariance, supermultiplicative product and nonnegative diagonal formulas for the smallest singular value, `2 × 2` Gram eigenvalue trace–determinant characterizations, and a `Fin 2` strict product witness.

**Main results**

- `PaperLib.Matrix.isUnit_iff_pos_matrixSingularValue_last`, `PaperLib.Matrix.l2_opNorm_inv_eq_inv_matrixSingularValue_last`, `PaperLib.Matrix.isUnit_and_l2_opNorm_inv_le_iff_le_matrixSingularValue_last`, `PaperLib.Matrix.matrixSingularValue_last_sq_eq_minEigenvalue_conjTranspose_mul_self`, `PaperLib.Matrix.matrixSingularValue_last_sq_eq_minEigenvalue_mul_conjTranspose_self`, `PaperLib.Matrix.isUnit_and_l2_opNorm_inv_le_sqrt_iff_inv_le_minEigenvalue`, `PaperLib.Matrix.minEigenvalue_mul_transpose_self_eq`: smallest singular value, inverse Euclidean operator norm, and Gram minimum eigenvalue equivalences.
- `PaperLib.Matrix.minEigenvalue_mul_conjTranspose_self_fin_two`, `PaperLib.Matrix.det_sq_div_trace_le_minEigenvalue_mul_conjTranspose_self`, `PaperLib.Matrix.minEigenvalue_mul_conjTranspose_self_le_two_mul_det_sq_div_trace`: `2 × 2` real Gram minimum-eigenvalue formula and trace–determinant sandwiches.
- `PaperLib.Matrix.submatrix_comp_perm_eq_permMatrix_mul`, `PaperLib.Matrix.isUnit_orthogonal_mul_iff`, `PaperLib.Matrix.isUnit_mul_orthogonal_iff`, `PaperLib.Matrix.l2_opNorm_inv_orthogonal_mul`, `PaperLib.Matrix.l2_opNorm_inv_mul_orthogonal`, `PaperLib.Matrix.isUnit_and_l2_opNorm_inv_le_submatrix_comp_perm_iff`: orthogonal and row-permutation invariance of invertibility and inverse Euclidean operator norm.
- `PaperLib.Matrix.matrixSingularValue_last_mul_ge`, `PaperLib.Matrix.matrixSingularValue_diagonal_last_of_nonneg`, `PaperLib.Matrix.matrixSingularValue_diagonal_fin_two`, `PaperLib.Matrix.exists_fin_two_matrixSingularValue_last_mul_strict_gt`: smallest singular values of products and nonnegative diagonals, and a concrete `Fin 2` strict product witness.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Goreinov, Tyrtyshnikov & Zamarashkin 1997](https://doi.org/10.1016/s0024-3795(96)00301-1), *A theory of pseudoskeleton approximations*; [Gu & Eisenstat 1996](https://doi.org/10.1137/0917055), *Efficient Algorithms for Computing a Strong Rank-Revealing QR Factorization*


### The Goreinov–Tyrtyshnikov–Zamarashkin Orthonormal Submatrix Conjecture

`PaperLib.NumericalAnalysis.LinearAlgebra.OrthonormalSubmatrix.Conjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/OrthonormalSubmatrix/Conjecture.lean) · 10 public theorems · 2 definitions · 296 lines

Flags: states conjecture(s)

This module defines the open Goreinov–Tyrtyshnikov–Zamarashkin (1997) conjecture on well-conditioned `k × k` submatrices of real `n × k` orthonormal-column matrices, together with its fixed-dimension predicate `PaperLib.Matrix.GoreinovTyrtyshnikovZamarashkinFor`, singular-value, unordered-injective, and smallest-Gram-eigenvalue reformulations, unconditional base cases (`k = n` and `k = 1`), and explicit `k = 1` (`n ≥ 1`) strict-inequality sharpness counterexamples showing that the `√n` bound cannot be tightened uniformly.

**Main definitions**

- `PaperLib.Matrix.GoreinovTyrtyshnikovZamarashkinFor`: fixed-dimension `(n, k)` predicate asserting that every `A : Matrix (Fin n) (Fin k) ℝ` with `Aᵀ * A = 1` admits an order-preserving `k`-row selection `r : Fin k ↪o Fin n` such that `IsUnit (A.submatrix r id)` and `‖(A.submatrix r id)⁻¹‖ ≤ Real.sqrt n`.
- `PaperLib.Matrix.GoreinovTyrtyshnikovZamarashkinConjecture`: universal open conjecture for all `1 < k < n`.

**Main results**

- `PaperLib.Matrix.goreinovTyrtyshnikovZamarashkinFor_def`, `PaperLib.Matrix.goreinovTyrtyshnikovZamarashkinConjecture_def`, `PaperLib.Matrix.goreinovTyrtyshnikovZamarashkinConjecture_iff`: definitional and logical unfoldings.
- `PaperLib.Matrix.goreinovTyrtyshnikovZamarashkinFor_iff_singularValue`, `PaperLib.Matrix.goreinovTyrtyshnikovZamarashkinFor_iff_injective`, `PaperLib.Matrix.goreinovTyrtyshnikovZamarashkinFor_iff_minEigenvalue`: equivalent formulations via the smallest singular value, arbitrary injective row maps, and the smallest Gram eigenvalue.
- `PaperLib.Matrix.goreinovTyrtyshnikovZamarashkinFor_self`, `PaperLib.Matrix.goreinovTyrtyshnikovZamarashkinFor_one`, `PaperLib.Matrix.not_goreinovTyrtyshnikovZamarashkinFor_strict_one`, `PaperLib.Matrix.not_goreinovTyrtyshnikovZamarashkinFor_strict_two_one`: unconditional base cases for `k = n` and `k = 1`, and `k = 1` (`n ≥ 1`) strict-bound counterexamples.

**Literature-linked results**

- *conjecture, exact match* — Formalizes the Goreinov–Tyrtyshnikov–Zamarashkin conjecture on the minimum singular value of square submatrices extracted from row-orthonormal matrices. (1 declaration; Goreinov, Tyrtyshnikov & Zamarashkin 1997)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Goreinov, Tyrtyshnikov & Zamarashkin 1997](https://doi.org/10.1016/s0024-3795(96)00301-1), *A theory of pseudoskeleton approximations*


### Paige Householder Reflections and Backward-Error Orthogonalizations

`PaperLib.NumericalAnalysis.LinearAlgebra.PaigeUnitary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/PaigeUnitary.lean) · 22 public theorems · 2 definitions · 718 lines

This module develops Paige's augmented Householder reflections, row-stacked matrix–vector compatibility for `Fin.append`, and Paige's backward-error orthogonalization theorem relating a block-orthogonal factorization with residual perturbations to an exact orthonormal-column factorization inside `namespace Matrix`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Matrix.paigeReflectVec`: augmented Householder reflection vector `v(i, u) = Fin.append (-eᵢ) u`.
- `Matrix.paigeReflect`: augmented Householder reflection matrix `P(i, u) = 1 - v(i, u) v(i, u)ᵀ`.

**Main results**

- `Matrix.stackRows_mulVec`: compatibility of `Matrix.stackRows A B` multiplication with `Fin.append`.
- `Matrix.dotProduct_paigeReflectVec_self`, `Matrix.norm_paigeReflectVec`, `Matrix.paigeReflect_transpose`, `Matrix.paigeReflect_mul_self`, `Matrix.paigeReflect_mem_orthogonalGroup`, `Matrix.paigeReflect_mulVec`, `Matrix.paigeReflect_mulVec_self`, `Matrix.paigeReflect_mulVec_top_single_eq`, `Matrix.paigeReflect_mulVec_top_single_ne`, `Matrix.paigeReflect_mulVec_bot`: symmetry, unit-vector orthogonality and involution, and block coordinate actions of `Matrix.paigeReflect`.
- `Matrix.exists_orthonormalCols_add_mul_transpose_mul`: Paige's orthogonalization decomposition `P₂₁ + M * (P₁₁ᵀ * P₁₁) = U_bar` with `U_bar.IsOrthonormalCols`, `spectralNorm M ≤ 1`, `1 / 2 ≤ spectralNorm M` (when `0 < n`), and `spectralNorm (M * P₁₁ᵀ) ≤ 1`.
- `Matrix.exists_paige_backward_error`, `Matrix.exists_paige_backward_error_of_mem_orthogonalGroup`: `√2`-bounded backward-error orthogonalization theorems for block-orthogonal and full orthogonal-group factorizations.
- `Matrix.exists_paige_decomp_fin_two`, `Matrix.exists_paigeReflect_fin_two`: concrete `n = m = 2` non-diagonal witnesses establishing non-vacuity and sharpness of the bounds.

**Literature-linked results**

- *theorem, exact match* — Paige's augmented Householder reflection vector and orthogonal reflection matrix. (2 declarations; Paige 2009; Barlow 2019)
- *theorem, exact match* — Symmetry, involutivity, and orthogonality of Paige's augmented reflections, and Paige's backward-error orthogonalization theorem. (7 declarations; Paige 2009; Barlow 2019)

**Sources**: [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Paige 2009](https://doi.org/10.1137/080725167), *A Useful Form of Unitary Matrix Obtained from Any Sequence of Unit 2-Norm n-Vectors*; [Barlow 2019](https://doi.org/10.1137/18m1197400), *Block Modified Gram-Schmidt Algorithms and Their Analysis*


### Anti-Triangular Schur Decomposition and Reciprocal Eigenvalue Ordering

`PaperLib.NumericalAnalysis.LinearAlgebra.PalindromicPencil.AntiTriangularSchur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/PalindromicPencil/AntiTriangularSchur.lean) · 30 public theorems · 5 definitions · 1,342 lines

This module establishes the anti-triangular Schur normal form for transpose-palindromic linear matrix pencils $(M, M^\top)$ over $\mathbb{C}$ together with the algebraic determinant factorization and reciprocal eigenvalue pairing for arbitrary anti-triangular pencils over commutative rings and fields:

1. **Anti-triangular matrices (`Matrix`)**: `Matrix.IsAntiTriangular`, algebraic closure properties (transposition, entrywise maps, zero, addition, negation, subtraction, scalar multiplication), base cases $N \le 1$, and exact border-and-interior decomposition on `Fin (m + 2)`.
2. **Unitary anti-triangular transpose-congruence over $\mathbb{C}$ (`Matrix`)**: `Matrix.exists_unitary_transpose_mul_isAntiTriangular`, proving that every square complex matrix $M \in M_{N \times N}(\mathbb{C})$ admits a unitary matrix $U \in U(N)$ such that $U^\top M U$ is anti-triangular (strictly zero above the main anti-diagonal $i + j = N - 1$).
3. **Anti-diagonal determinant factorization and reciprocal eigenvalue ordering (`Matrix`)**: `Matrix.addPencilDet_of_isAntiTriangular`, `Matrix.antiTriangularEigenvalue`, `Matrix.antiTriangularEigenvalue_rev`, `Matrix.addPencilSpectrum_eq_of_isAntiTriangular`, and `Matrix.exists_unitary_addPencilSpectrum_eq_antiTriangularEigenvalue`.
4. **Non-degenerate `Fin 2` positive and negative witnesses (`Matrix`)**: `Matrix.antiTriangularWitness`, `Matrix.singularAntiTriangularWitness`, and verification of their regularity, spectral, and non-anti-triangular properties.

**Main declarations**

- `Matrix.IsAntiTriangular`, `Matrix.isAntiTriangular_transpose_iff`, `Matrix.isAntiTriangular_succ_succ_iff`.
- `Matrix.exists_unitary_transpose_mul_isAntiTriangular`.
- `Matrix.addPencilDet_of_isAntiTriangular`, `Matrix.antiTriangularEigenvalue`, `Matrix.antiTriangularEigenvalue_rev`, `Matrix.addPencilSpectrum_eq_of_isAntiTriangular`, `Matrix.exists_unitary_addPencilSpectrum_eq_antiTriangularEigenvalue`.
- `Matrix.antiTriangularWitness`, `Matrix.isAntiTriangular_antiTriangularWitness`, `Matrix.addPencilSpectrum_antiTriangularWitness`, `Matrix.not_isAntiTriangular_one_fin_two`, `Matrix.singularAntiTriangularWitness`, `Matrix.isAntiTriangular_singularAntiTriangularWitness_and_not_regular`.

**Literature-linked results**

- *theorem, exact match* — Defines anti-triangular matrices, anti-diagonal reciprocal pencil eigenvalues, and regular/singular benchmark witnesses. (4 declarations; Mackey, Mackey, Mehl & Mehrmann 2008; Mackey, Mackey, Mehl & Mehrmann 2006)
- *theorem, exact match* — Proves existence of the unitary anti-triangular transpose-congruence Schur form Uᵀ M U over ℂ and the resulting determinant factorization and reciprocal eigenvalue pairing. (5 declarations; Mackey, Mackey, Mehl & Mehrmann 2008; Mackey, Mackey, Mehl & Mehrmann 2006)

**Sources**: [Kressner 2005](https://doi.org/10.1007/3-540-28502-4), *Numerical Methods for General and Structured Eigenvalue Problems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Mackey, Mackey, Mehl & Mehrmann 2008](https://doi.org/10.1002/nla.612), *Numerical methods for palindromic eigenvalue problems: Computing the anti-triangular Schur form*; [Mackey, Mackey, Mehl & Mehrmann 2006](https://doi.org/10.1137/050628362), *Structured Polynomial Eigenvalue Problems: Good Vibrations from Good Linearizations*


### Projective Reciprocal Involution and Additive Palindromic Matrix Pencils

`PaperLib.NumericalAnalysis.LinearAlgebra.PalindromicPencil.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/PalindromicPencil/Basic.lean) · 138 public theorems · 16 definitions · 1,395 lines

Flags: 2 formalization caveats

This module develops the projective reciprocal calculus on `OnePoint K` and the algebraic and spectral theory of additive linear matrix pencils $L(z) = A + z B$ and transpose-palindromic pencils $(M, M^\top)$:

1. **Projective reciprocal involution and unit-disk regions (`OnePoint`)**: `OnePoint.reciprocal`, fixed points $\{1, -1\}$ over fields, functoriality under injective monoid-with-zero homomorphisms and field homomorphisms, `OnePoint.conjOnePoint`, `OnePoint.IsReciprocalFree`, `OnePoint.IsReciprocalFreeMultiset`, and the Riemann-sphere partition `OnePoint.openUnitDisk`, `OnePoint.unitCircle`, `OnePoint.extUnitDisk`.
2. **Additive matrix pencils, degree-$|n|$ reflection, and extended spectrum (`Matrix`)**: `Matrix.addPencilDet`, degree bound $|n|$, endpoint coefficients $\det(A)$ and $\det(B)$, exact degree-$|n|$ reflection `Matrix.reflect_addPencilDet`, `Matrix.IsRegularAddPencil`, `Matrix.IsTPalindromicPencil`, `Matrix.IsAddPencilEigenvalue`, `Matrix.addPencilMult`, `Matrix.addPencilSpectrum`, reciprocal multiplicity and multiset symmetries, real conjugation invariance, and concrete `Fin 2` positive and negative benchmark witnesses.

**Main declarations**

- `OnePoint.reciprocal`, `OnePoint.conjOnePoint`, `OnePoint.IsReciprocalFree`, `OnePoint.IsReciprocalFreeMultiset`, `OnePoint.openUnitDisk`, `OnePoint.unitCircle`, `OnePoint.extUnitDisk`.
- `Matrix.addPencilDet`, `Matrix.reflect_addPencilDet`, `Matrix.reflect_addPencilDet_tPalindromic`, `Matrix.IsRegularAddPencil`, `Matrix.IsTPalindromicPencil`.
- `Matrix.IsAddPencilEigenvalue`, `Matrix.addPencilMult`, `Matrix.IsRegularAddPencil.addPencilMult_eq_swap_reciprocal`, `Matrix.addPencilMult_tPalindromic_reciprocal`, `Matrix.addPencilSpectrum`, `Matrix.IsRegularAddPencil.card_addPencilSpectrum`, `Matrix.count_addPencilSpectrum`, `Matrix.map_reciprocal_addPencilSpectrum`, `Matrix.map_conjOnePoint_addPencilSpectrum_ofReal`.
- `Matrix.palindromicZeroInftyWitness`, `Matrix.palindromicSingularWitness`, `Matrix.isRegularAddPencil_palindromicZeroInftyWitness`, `Matrix.addPencilSpectrum_palindromicZeroInftyWitness`, `Matrix.not_isRegularAddPencil_palindromicSingularWitness`.

**Literature-linked results**

- *theorem, exact match* — Defines the projective reciprocal involution on OnePoint K, unit-disk spectral regions, additive linear matrix pencils, T-palindromic pencils, and extended multiplicities and spectra. (13 declarations; Mackey, Mackey, Mehl & Mehrmann 2006; Mackey, Mackey, Mehl & Mehrmann 2006; Chu, Hwang, Lin & Wu 2007)
- *theorem, exact match* — Proves degree-reflection identities for T-palindromic pencil determinants, reciprocal eigenvalue-multiplicity pairing, and real conjugation spectral symmetry. (7 declarations; Mackey, Mackey, Mehl & Mehrmann 2006; Chu, Hwang, Lin & Wu 2007)

**Sources**: [Kressner 2005](https://doi.org/10.1007/3-540-28502-4), *Numerical Methods for General and Structured Eigenvalue Problems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Mackey, Mackey, Mehl & Mehrmann 2006](https://doi.org/10.1137/050628362), *Structured Polynomial Eigenvalue Problems: Good Vibrations from Good Linearizations*; [Mackey, Mackey, Mehl & Mehrmann 2006](https://doi.org/10.1137/050628350), *Vector Spaces of Linearizations for Matrix Polynomials*; [Chu, Hwang, Lin & Wu 2007](https://doi.org/10.1016/j.cam.2007.07.016), *Vibration of fast trains, palindromic eigenvalue problems and structure-preserving doubling algorithms*


### Deflating Subspaces, Spectral Uniqueness, and Isotropy for Palindromic Pencils

`PaperLib.NumericalAnalysis.LinearAlgebra.PalindromicPencil.DeflatingSubspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/PalindromicPencil/DeflatingSubspace.lean) · 37 public theorems · 7 definitions · 1,452 lines

This module develops the theory of deflating subspaces, graph subspaces, disjoint-spectrum uniqueness, palindromic multiplicity parity at $\pm 1$, unit-disk eigenvalue splitting, and reciprocal-free isotropy for additive linear matrix pencils $(A, B)$ and transpose-palindromic pencils $(M, M^\top)$:

1. **Isotropy, deflating bases/subspaces, and graph subspaces (`Matrix`)**: `Matrix.IsMatrixIsotropic`, `Matrix.IsDeflatingBasis`, `Matrix.IsDeflatingSubspace`, automatic pencil regularity and spectrum inclusion `addPencilSpectrum A' B' ≤ addPencilSpectrum A B` over infinite fields, and the characterization `Matrix.IsGraphSubspace` on $n \oplus n$.
2. **Disjoint-complementary-spectrum uniqueness over $\mathbb{C}$ (`Matrix`)**: `Matrix.range_le_of_deflating_disjoint_addPencilSpectrum` and `Matrix.range_eq_of_deflating_disjoint_addPencilSpectrum`.
3. **Palindromic multiplicity parity, unit-disk splitting, and reciprocal-free isotropy (`Matrix`)**: `Matrix.even_addPencilMult_one`, `Matrix.even_addPencilMult_neg_one`, `Matrix.card_filter_openUnitDisk_addPencilSpectrum`, `Matrix.card_filter_extUnitDisk_addPencilSpectrum`, and `Matrix.isMatrixIsotropic_of_deflating_isReciprocalFree`.
4. **Non-degenerate `Fin 2` and `Fin 4` positive and negative witnesses (`Matrix`)**: explicit benchmark pencils, deflating bases, graph subspaces, and non-isotropic counter-witnesses.

**Main declarations**

- `Matrix.IsMatrixIsotropic`, `Matrix.IsDeflatingBasis`, `Matrix.IsDeflatingSubspace`, `Matrix.IsDeflatingBasis.injective_mulVec_right`, `Matrix.IsDeflatingBasis.isRegularAddPencil`, `Matrix.IsDeflatingBasis.isDeflatingSubspace`, `Matrix.IsDeflatingBasis.addPencilSpectrum_le`, `Matrix.IsGraphSubspace`, `Matrix.isGraphSubspace_iff`.
- `Matrix.range_le_of_deflating_disjoint_addPencilSpectrum`, `Matrix.range_eq_of_deflating_disjoint_addPencilSpectrum`.
- `Matrix.even_addPencilMult_one`, `Matrix.even_addPencilMult_neg_one`, `Matrix.card_filter_openUnitDisk_addPencilSpectrum`, `Matrix.card_filter_extUnitDisk_addPencilSpectrum`, `Matrix.isMatrixIsotropic_of_deflating_isReciprocalFree`.
- `Matrix.palindromicBlockSplitWitness`, `Matrix.isRegularAddPencil_palindromicBlockSplitWitness`, `Matrix.card_filter_openUnitDisk_palindromicBlockSplitWitness`, `Matrix.isMatrixIsotropic_palindromicZeroInftyWitness_vec`, `Matrix.not_isMatrixIsotropic_one_finTwo_vec`.

**Literature-linked results**

- *theorem, exact match* — Defines M-isotropic matrices, deflating bases and deflating subspaces for additive matrix pencils, and graph subspaces. (4 declarations; Mackey, Mackey, Mehl & Mehrmann 2006; Mackey, Mackey, Mehl & Mehrmann 2008; Huang, Lin & Qian 2009)
- *theorem, exact match* — Proves disjoint-spectrum deflating-subspace uniqueness, even multiplicity parity at ±1 for T-palindromic pencils, unit-disk eigenvalue splitting, and reciprocal-free isotropy. (8 declarations; Mackey, Mackey, Mehl & Mehrmann 2006; Mackey, Mackey, Mehl & Mehrmann 2008; Huang, Lin & Qian 2009)

**Sources**: [Kressner 2005](https://doi.org/10.1007/3-540-28502-4), *Numerical Methods for General and Structured Eigenvalue Problems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Mackey, Mackey, Mehl & Mehrmann 2006](https://doi.org/10.1137/050628362), *Structured Polynomial Eigenvalue Problems: Good Vibrations from Good Linearizations*; [Mackey, Mackey, Mehl & Mehrmann 2008](https://doi.org/10.1002/nla.612), *Numerical methods for palindromic eigenvalue problems: Computing the anti-triangular Schur form*; [Huang, Lin & Qian 2009](https://doi.org/10.1137/080713550), *Structure-Preserving Algorithms for Palindromic Quadratic Eigenvalue Problems Arising from Vibration of Fast Trains*


### Algebraic Invariants and R-Quadratic Convergence of Standard-Form Doubling

`PaperLib.NumericalAnalysis.LinearAlgebra.PalindromicPencil.DoublingConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/PalindromicPencil/DoublingConvergence.lean) · 39 public theorems · 13 definitions · 1,450 lines

This module formalizes the structure-preserving doubling iteration (SDA) in standard form over arbitrary rings and establishes its exact algebraic invariants and R-quadratic convergence over $\mathbb{R}$ and $\mathbb{C}$ under arbitrary seminorms:

1. **Standard-form doubling step and sequence (`Matrix`)**: `Matrix.IsDoublingStep` and `Matrix.IsDoublingSequence` over any ring $R$, together with commutativity specializations (`Matrix.isDoublingStep_iff_inv`), symmetry under swapping $(E, G) \leftrightarrow (F, P)$ (`Matrix.IsDoublingStep.swap`), and functoriality under ring homomorphisms (`Matrix.IsDoublingStep.map`).
2. **Exact noncommutative ring algebraic invariants**: `Matrix.doubling_left_invariants`, `Matrix.doubling_right_invariants`, and the coupled bilinear residual identity `Matrix.doubling_coupled_eq`, proved purely in the noncommutative matrix ring $M_{n \times n}(R)$ without commutativity assumptions.
3. **R-quadratic convergence over $\mathbb{C}$ and $\mathbb{R}$**: `Matrix.doubling_tendsto_and_limsup_pow_le_complex` and `Matrix.doubling_tendsto_and_limsup_pow_le_real` show that when $\rho(W) \le \tau < 1$ and $\rho(V) \le \tau < 1$, we have $P_l \to X$, $G_l \to Y$, $E_l \to 0$, $F_l \to 0$ with $\limsup_{l \to \infty} p(P_l - X)^{1/2^l} \le \tau^2$, $\limsup_{l \to \infty} p(G_l - Y)^{1/2^l} \le \tau^2$, $\limsup_{l \to \infty} p(E_l)^{1/2^l} \le \tau$, and $\limsup_{l \to \infty} p(F_l)^{1/2^l} \le \tau$ for every seminorm $p$. `Matrix.doubling_tendsto_left_of_bdd_complex` and `Matrix.doubling_tendsto_left_of_bdd_real` establish convergence $P_l \to X$ with $\limsup_{l \to \infty} p(P_l - X)^{1/2^l} \le \tau$ under left invariants and boundedness of $(F_l)$ alone.
4. **Concrete $2 \times 2$ closed-form doubling witness**: With definitional formulas `doublingWitness₂E_def`, `doublingWitness₂F_def`, `doublingWitness₂G_def`, `doublingWitness₂P_def`, `doublingWitness₂X_def`, `doublingWitness₂Y_def`, `doublingWitness₂W_def`, and `doublingWitness₂V_def`, `Matrix.doublingWitness₂E`, `Matrix.doublingWitness₂F`, `Matrix.doublingWitness₂G`, and `Matrix.doublingWitness₂P` exhibit an explicit non-constant $2 \times 2$ real doubling sequence with contraction rate $\tau = 1/2$.

**Main declarations**

- `Matrix.IsDoublingStep`, `Matrix.isDoublingStep_def`, `Matrix.isDoublingStep_iff`, `Matrix.isDoublingStep_iff_inv`, `Matrix.IsDoublingStep.swap`, `Matrix.IsDoublingStep.map`.
- `Matrix.IsDoublingSequence`, `Matrix.isDoublingSequence_def`, `Matrix.isDoublingSequence_iff`, `Matrix.isDoublingSequence_iff_inv`, `Matrix.IsDoublingSequence.swap`, `Matrix.IsDoublingSequence.map`.
- `Matrix.doubling_left_invariants`, `Matrix.doubling_right_invariants`, `Matrix.doubling_coupled_eq`.
- `Matrix.doubling_tendsto_and_limsup_pow_le_complex`, `Matrix.doubling_tendsto_and_limsup_pow_le_real`, `Matrix.doubling_tendsto_left_of_bdd_complex`, `Matrix.doubling_tendsto_left_of_bdd_real`.
- `Matrix.doublingWitness₂E`, `Matrix.doublingWitness₂F`, `Matrix.doublingWitness₂G`, `Matrix.doublingWitness₂P`, `Matrix.doublingWitness₂X`, `Matrix.doublingWitness₂Y`, `Matrix.doublingWitness₂W`, `Matrix.doublingWitness₂V`, `Matrix.isDoublingSequence_doublingWitness₂`, `Matrix.doublingWitness₂_tendsto_and_limsup`.

**Literature-linked results**

- *theorem, exact match* — Defines standard-form structure-preserving doubling algorithm (SDA) steps and sequences over arbitrary rings. (2 declarations; Lin & Xu 2006; Chu, Fan & Lin 2004; Chu, Hwang, Lin & Wu 2007)
- *theorem, exact match* — Proves exact algebraic SDA invariants over noncommutative matrix rings and R-quadratic convergence under spectral-radius contractions over ℂ and ℝ. (9 declarations; Lin & Xu 2006; Chu, Fan & Lin 2004; Huang, Lin & Qian 2009)

**Sources**: [Kressner 2005](https://doi.org/10.1007/3-540-28502-4), *Numerical Methods for General and Structured Eigenvalue Problems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Lin & Xu 2006](https://doi.org/10.1137/040617650), *Convergence Analysis of Structure-Preserving Doubling Algorithms for Riccati-Type Matrix Equations*; [Chu, Fan & Lin 2004](https://doi.org/10.1016/j.laa.2004.10.010), *A structure-preserving doubling algorithm for continuous-time algebraic Riccati equations*; [Chu, Hwang, Lin & Wu 2007](https://doi.org/10.1016/j.cam.2007.07.016), *Vibration of fast trains, palindromic eigenvalue problems and structure-preserving doubling algorithms*; [Huang, Lin & Qian 2009](https://doi.org/10.1137/080713550), *Structure-Preserving Algorithms for Palindromic Quadratic Eigenvalue Problems Arising from Vibration of Fast Trains*


### Generalized Eigendecomposition of SPD Matrix Pencils and Fast Diagonalization

`PaperLib.NumericalAnalysis.LinearAlgebra.PencilFastDiag` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/PencilFastDiag.lean) · 24 public theorems · 7 definitions · 749 lines

Reusable spectral and Kronecker-product infrastructure for symmetric positive definite (SPD) generalized eigenvalue problems and Fast Diagonalization direct solvers on tensor-product grids, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Generalized eigendecomposition of matrix pencils**: `NumericalAnalysis.IsGeneralizedEigenDecomp` expressing simultaneous congruence `Uᵀ * K * U = Matrix.diagonal d` and `Uᵀ * M * U = 1`, together with invertibility of `U` and `Uᵀ`, the generalized eigenvector equation `K * U = M * U * Matrix.diagonal d`, and the inverse factorization `M⁻¹ = U * Uᵀ`.
2. **Existence for Hermitian–SPD pencils**: `NumericalAnalysis.exists_spd_generalizedEigenDecomp` constructing an `M`-orthonormal eigenbasis `U` and real eigenvalues `d` via the inverse symmetric square root `M⁻¹ᐟ² = Q_M * diagonal (λ_M⁻¹ᐟ²) * Q_Mᵀ` and the spectral theorem on `M⁻¹ᐟ² * K * M⁻¹ᐟ²`, with positivity `0 < d i` whenever `K` is positive definite.
3. **Condition number identity**: `NumericalAnalysis.opNorm_mul_inv_eq_sqrt_of_transpose_mul_self` proving `‖U‖ * ‖U⁻¹‖ = Real.sqrt (‖M‖ * ‖M⁻¹‖)` in the `L²` matrix operator norm whenever `Uᵀ * M * U = 1`.
4. **Multi-dimensional Kronecker pencil diagonalization**: `NumericalAnalysis.fdKronProd`, `NumericalAnalysis.fdKronSum`, and `NumericalAnalysis.fdKronProd_generalizedEigenDecomp` showing that tensor products of 1D `M`-orthonormal eigenbases simultaneously diagonalize the Kronecker mass matrix `M_s`, Kronecker stiffness sum `K_s`, and squared operator `K_s * M_s⁻¹ * K_s`.
5. **Block-diagonal Fast Diagonalization factorization and solver**: `NumericalAnalysis.fastDiagOperator`, `NumericalAnalysis.fastDiagBlock`, `NumericalAnalysis.fastDiagBlockDiag`, `NumericalAnalysis.fastDiagonalization_factorization`, `NumericalAnalysis.fastDiagSolve`, and `NumericalAnalysis.fastDiagOperator_mulVec_fastDiagSolve` factoring fourth-order tensor-product operators into decoupled block-diagonal systems and solving them exactly.

**Main definitions**

- `NumericalAnalysis.IsGeneralizedEigenDecomp`: simultaneous congruence diagonalization `Uᵀ * K * U = Matrix.diagonal d` and `Uᵀ * M * U = 1` of a matrix pencil `(K, M)`.
- `NumericalAnalysis.fdKronProd`, `NumericalAnalysis.fdKronSum`: `d`-fold Kronecker product and Kronecker sum of finite families of square matrices.
- `NumericalAnalysis.fastDiagOperator`: fourth-order tensor-product operator `((U_sᵀ)⁻¹ * U_s⁻¹) ⊗ₖ A₀ + ((U_sᵀ)⁻¹ * diagonal lam * U_s⁻¹) ⊗ₖ A₁ +` `((U_sᵀ)⁻¹ * diagonal (lam^2) * U_s⁻¹) ⊗ₖ A₂`.
- `NumericalAnalysis.fastDiagBlock`, `NumericalAnalysis.fastDiagBlockDiag`: decoupled `i`-th mode block `A₀ + lam_i • A₁ + (lam_i ^ 2) • A₂` and its reindexed block-diagonal matrix.
- `NumericalAnalysis.fastDiagSolve`: exact Fast Diagonalization linear solver.

**Main results**

- `NumericalAnalysis.IsGeneralizedEigenDecomp.isUnit_left`, `NumericalAnalysis.IsGeneralizedEigenDecomp.isUnit_transpose`, `NumericalAnalysis.IsGeneralizedEigenDecomp.mul_eq_mul_diagonal`, `NumericalAnalysis.IsGeneralizedEigenDecomp.inv_eq_mul_transpose`, `NumericalAnalysis.IsGeneralizedEigenDecomp.self_eq_transpose_inv_mul_inv`, `NumericalAnalysis.IsGeneralizedEigenDecomp.eigenvalues_pos_of_posDef`: algebraic properties and eigenvalue positivity for generalized eigendecompositions.
- `NumericalAnalysis.exists_spd_generalizedEigenDecomp`: existence of an `M`-orthonormal generalized eigendecomposition for real Hermitian–SPD pencils `(K, M)`.
- `NumericalAnalysis.opNorm_mul_inv_eq_sqrt_of_transpose_mul_self`: `L²` operator-norm condition number identity `‖U‖ * ‖U⁻¹‖ = Real.sqrt (‖M‖ * ‖M⁻¹‖)`.
- `NumericalAnalysis.fdKronProd_generalizedEigenDecomp`: multi-dimensional Kronecker pencil diagonalization.
- `NumericalAnalysis.fastDiagonalization_factorization`, `NumericalAnalysis.fastDiagOperator_mulVec_fastDiagSolve`: block-diagonal factorization and exactness of the Fast Diagonalization solver.
- `NumericalAnalysis.exists_spd_generalizedEigenDecomp_witness`: concrete `2 × 2` SPD pencil witness.

**Literature-linked results**

- *theorem, exact match* — Simultaneous congruence generalized eigendecomposition predicate, Kronecker product/sum pencils, and Fast Diagonalization operator and direct solver. (7 declarations; Lynch, Rice & Thomas 1964; Parlett 1998)
- *theorem, exact match* — Existence and positivity of SPD generalized eigendecompositions, eigenvector condition-number identity, Kronecker pencil diagonalization, and exactness of the Lynch-Rice-Thomas Fast Diagonalization solver. (7 declarations; Lynch, Rice & Thomas 1964; Golub & Van Loan 2013)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Parlett 1998](https://doi.org/10.1137/1.9781611971163), *The Symmetric Eigenvalue Problem*; [Lynch, Rice & Thomas 1964](https://doi.org/10.1007/bf01386067), *Direct solution of partial difference equations by tensor product methods*


### Oblique Orthogonal Projections, Restricted Riesz Inverses, and GenEO Thresholds

`PaperLib.NumericalAnalysis.LinearAlgebra.PencilThreshold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/PencilThreshold.lean) · 53 public theorems · 10 definitions · 1,114 lines

Flags: 1 formalization caveat

Finite-dimensional subspace-projection and generalized matrix-pencil spectral truncation theory for local symmetric positive-definite matrices `B : Matrix m m ℝ` and symmetric matrices `M : Matrix m m ℝ`:

1. **`B`-orthogonal subspace complements, oblique projections, and restricted Riesz inverses**: right `B`-orthogonal complement `bilinOrthogonal B G = {u | ∀ v ∈ G, u ⬝ᵥ (B *ᵥ v) = 0}`, direct-sum complementarity `IsCompl G (bilinOrthogonal B G)`, oblique projection matrix `bilinOrthProj hB G` (`ξ₀² = ξ₀`, `B * ξ₀ = ξ₀ᵀ * B`, `B`-Pythagorean identity, `B`-energy contractions, and full-column-rank basis representation `Z * (Zᵀ * B * Z)⁻¹ * Zᵀ * B`), restricted Euclidean Riesz isomorphism `restrictedBilinEquiv hB G : G^{\perp_B} ≃ₗ[ℝ] G^{\perp_B}`, and explicit projected inverse `restrictedBilinPinv hB G = (1 - ξ₀) * B⁻¹`.
2. **Guarded pencil Rayleigh maximum (`Matrix.pencilMaxRayleigh`)**: guarded supremum over `v ≠ 0` handling both empty and nonempty index sets, nonnegativity and universal quadratic upper bound for `M.PosSemidef`, exact `sSup (Set.range d)` identification and unit-`B`-norm eigenpair attainment on `[Nonempty m]` for `M.IsSymm`.
3. **Basis-free spectral threshold subspaces and GenEO projector**: canonical subspaces `pencilUpperSubspace M B τ` and `pencilLowerSubspace M B τ`, independence of the choice of `B`-orthonormal pencil eigenbasis `(V, d)`, `B`-orthogonality identity `W_τ = V_τ^{\perp_B}`, direct-sum complementarity, oblique spectral projector `pencilThresholdProj hB hM τ` with outer-product expansion `∑_{τ < d_k} v_k (B v_k)ᵀ`, Dolean–Jolivet–Nataf spectral truncation bound `((1 - π_τ) u)ᵀ M ((1 - π_τ) u) ≤ τ (uᵀ B u)` for `τ ≥ 0`, and non-diagonal `Fin 2` witnesses plus negative-threshold (`τ < 0`) sharpness counterexamples.

**Main declarations**

- **`B`-orthogonal complements, oblique projections, & restricted Riesz inverses**: `Matrix.bilinOrthogonal`, `Matrix.disjoint_bilinOrthogonal`, `Matrix.isCompl_bilinOrthogonal`, `Matrix.bilinOrthProj`, `Matrix.bilinOrthProj_mulVec_mem`, `Matrix.one_sub_bilinOrthProj_mulVec_mem`, `Matrix.bilinOrthProj_mulVec_of_mem`, `Matrix.bilinOrthProj_mulVec_eq_zero_iff`, `Matrix.bilinOrthProj_mul_self`, `Matrix.mul_bilinOrthProj_eq_transpose_mul`, `Matrix.one_sub_bilinOrthProj_transpose_mul`, `Matrix.bilinOrthProj_pythagorean`, `Matrix.bilinOrthProj_energy_le`, `Matrix.one_sub_bilinOrthProj_energy_le`, `Matrix.bilinOrthProj_eq_basis_formula`, `Matrix.restrictedBilinEquiv`, `Matrix.restrictedBilinEquiv_dotProduct`, `Matrix.eq_restrictedBilinEquiv_of_dotProduct`, `Matrix.restrictedBilinPinv`, `Matrix.restrictedBilinPinv_mulVec_mem`, `Matrix.restrictedBilinEquiv_restrictedBilinPinv`, `Matrix.restrictedBilinEquiv_symm_apply`.
- **Guarded pencil Rayleigh maximum & basis-free threshold projector**: `Matrix.pencilMaxRayleigh`, `Matrix.pencilMaxRayleigh_nonneg_of_posSemidef`, `Matrix.dotProduct_mulVec_le_pencilMaxRayleigh_of_posSemidef`, `Matrix.IsPencilEigenbasis.pencilMaxRayleigh_eq_sSup_range`, `Matrix.dotProduct_mulVec_le_pencilMaxRayleigh`, `Matrix.exists_isPencilEigenpair_pencilMaxRayleigh`, `Matrix.pencilUpperSubspace`, `Matrix.pencilLowerSubspace`, `Matrix.IsPencilEigenbasis.pencilUpperSubspace_eq_span`, `Matrix.IsPencilEigenbasis.pencilLowerSubspace_eq_span`, `Matrix.pencilLowerSubspace_eq_bilinOrthogonal`, `Matrix.isCompl_pencilUpperSubspace_pencilLowerSubspace`, `Matrix.pencilThresholdProj`, `Matrix.pencilThresholdProj_eq_bilinOrthProj`, `Matrix.IsPencilEigenbasis.pencilThresholdProj_eq_sum_vecMulVec`, `Matrix.dotProduct_one_sub_pencilThresholdProj_mulVec_le`, `Matrix.exists_bilinOrthProj_and_pencilThreshold_nondiag_fin_two`, `Matrix.exists_not_pencilThreshold_bound_of_neg`.

**Literature-linked results**

- *theorem, exact match* — B-orthogonal complements, oblique projections, restricted Riesz inverses, guarded pencil Rayleigh maximum, and GenEO spectral threshold subspaces and projector. (8 declarations; Spillane, Dolean, Hauret et al. 2013; Szyld 2006)
- *theorem, exact match* — Direct-sum complementarity and B-self-adjointness of oblique projections, pencil Rayleigh maximum identification, and GenEO spectral truncation energy inequality. (7 declarations; Spillane, Dolean, Hauret et al. 2013; Szyld 2006)

**Sources**: [Parlett 1998](https://doi.org/10.1137/1.9781611971163), *The Symmetric Eigenvalue Problem*; [Vassilevski 2008](https://doi.org/10.1007/978-0-387-71564-3), *Multilevel Block Factorization Preconditioners*; [Spillane, Dolean, Hauret et al. 2013](https://doi.org/10.1007/s00211-013-0576-y), *Abstract robust coarse spaces for systems of PDEs via generalized eigenproblems in the overlaps*; [Szyld 2006](https://doi.org/10.1007/s11075-006-9046-2), *The many proofs of an identity on the norm of oblique projections*


### Perturbed Truncated Singular Value Regularization

`PaperLib.NumericalAnalysis.LinearAlgebra.PerturbedTSVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/PerturbedTSVD.lean) · 35 public theorems · 1 definitions · 1,177 lines

This module develops the perturbation and regularization theory of rank-`k` (`Matrix.truncatedSVD`) and tolerance-`ε` (`Matrix.truncSvdTol`, `Matrix.truncSvdPinv`) truncated singular value decomposition (TSVD) solvers for linear systems `A x ≈ b` over `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`) and arbitrary finite index types `m` and `n` (with no aspect-ratio restriction between `Fintype.card m` and `Fintype.card n`):

1. **Orthogonal tail annihilation, exact pseudoinverse spectral norm, and unperturbed TSVD**: singular-vector representation of `(B.truncatedSVD k).pinv`, two-sided orthogonal tail annihilation `(B.truncatedSVD k).pinv * (B - B.truncatedSVD k) = 0` and `(B - B.truncatedSVD k) * (B.truncatedSVD k).pinv = 0`, exact spectral norm `‖(B.truncatedSVD k).pinv‖ = ((toEuclideanLin B).singularValues (k - 1))⁻¹` when `1 ≤ k` and `0 < (toEuclideanLin B).singularValues (k - 1)`, and consistent-system least-squares optimality, minimum-norm shrinkage `‖(A.truncatedSVD k).pinv.toEuclideanLin b‖ ≤ ‖x‖`, exact residual identity `b - A (A_k⁺ b) = (A - A_k) x`, and tail bound `‖A (A_k⁺ b) - b‖ ≤ σ_k(A) * ‖x‖`.
2. **Perturbed rank-`k` TSVD regularization (sharp parametric and threshold-bracketed bounds)**: for `A.toEuclideanLin x = b` and `x_hat = ((A + E).truncatedSVD k).pinv.toEuclideanLin (b + e)`, sharp gap-free parametric bounds in terms of `σ̂_{k - 1} = σ_{k - 1}(A + E)` and `σ̂_k = σ_k(A + E)`, together with threshold-bracketed corollaries under `σ̂_k ≤ ε ≤ σ̂_{k - 1}` and `‖E‖ ≤ ε / 2` yielding both the sharp constants `((ε / 2) * ‖x‖ + ‖e‖) / σ̂_{k - 1} + ‖x‖` and `(9 / 4) * ε * ‖x‖ + (3 / 2) * ‖e‖` and the classical constants `(2 * ε * ‖x‖ + ‖e‖) / σ̂_{k - 1} + ‖x‖` and `5 * ε * ‖x‖ + (3 / 2) * ‖e‖`.
3. **Gap-free perturbed tolerance-TSVD (`Matrix.truncSvdPinv`) regularization**: two-sided orthogonal tail annihilation for `(B.truncSvdTol ε, B.truncSvdPinv ε)` and perturbation bounds for `x_tol = ((A + E).truncSvdPinv ε).toEuclideanLin (b + e)` valid for every `0 < ε` with zero spectral-gap or rank-index assumption: `‖x_tol‖ ≤ ‖x‖ + (‖E‖ * ‖x‖ + ‖e‖) / ε` (hence `≤ (3 / 2) * ‖x‖ + ‖e‖ / ε` when `‖E‖ ≤ ε / 2`) and `‖A x_tol - b‖ ≤ (9 / 4) * ε * ‖x‖ + (3 / 2) * ‖e‖` when `‖E‖ ≤ ε / 2`.
4. **Concrete `Fin 2` non-vacuity and unregularized blow-up sharpness witnesses**: an active ill-conditioned `2 × 2` system over `ℝ` with `b ≠ 0`, `E ≠ 0`, `e ≠ 0`, and a family of `2 × 2` witnesses showing that for every `M > 0` and `0 < ε`, unregularized pseudoinversion satisfies `‖(A + E).pinv (b + e)‖ > M` under `‖e‖ ≤ ε` and `E = 0` while the rank-`1` TSVD solution maintains `‖((A + E).truncatedSVD 1).pinv (b + e)‖ ≤ 2`.

**Main results**

- `Matrix.toEuclideanLin_truncatedSVD_pinv_apply`, `Matrix.truncatedSVD_pinv_mul_sub_self`, `Matrix.sub_truncatedSVD_mul_pinv`, `Matrix.truncatedSVD_pinv_mul_self`, `Matrix.mul_truncatedSVD_pinv`, `Matrix.mul_truncatedSVD_pinv_mul_self`, `Matrix.truncatedSVD_conjTranspose_mul_sub_self`, `Matrix.sub_truncatedSVD_mul_conjTranspose`, `Matrix.l2_opNorm_truncatedSVD_pinv_eq`, `Matrix.l2_opNorm_truncatedSVD_pinv_le`, `Matrix.norm_truncatedSVD_pinv_toEuclideanLin_le_inv_mul`, `Matrix.isLeastSquaresSol_truncatedSVD_of_toEuclideanLin_eq`, `Matrix.norm_truncatedSVD_pinv_toEuclideanLin_le`, `Matrix.toEuclideanLin_truncatedSVD_pinv_sub_eq`, `Matrix.norm_toEuclideanLin_truncatedSVD_pinv_sub_le`: singular-vector representation, tail annihilation, spectral norm, and unperturbed rank-`k` TSVD bounds.
- `Matrix.norm_add_toEuclideanLin_truncatedSVD_pinv_add_sub_le`, `Matrix.norm_truncatedSVD_pinv_add_le`, `Matrix.norm_toEuclideanLin_truncatedSVD_pinv_add_sub_le`, `Matrix.norm_truncatedSVD_pinv_add_le_of_l2_opNorm_le_half`, `Matrix.norm_truncatedSVD_pinv_add_le_two_mul`, `Matrix.norm_toEuclideanLin_truncatedSVD_pinv_add_sub_le_nine_fourths`, `Matrix.norm_toEuclideanLin_truncatedSVD_pinv_add_sub_le_five`, `Matrix.perturbed_truncatedSVD_sharp_bounds`, `Matrix.perturbed_truncatedSVD_bounds`: parametric and threshold-bracketed perturbed rank-`k` TSVD regularization bounds.
- `Matrix.truncSvdPinv_mul_sub_truncSvdTol`, `Matrix.sub_truncSvdTol_mul_truncSvdPinv`, `Matrix.mul_truncSvdPinv_eq_truncSvdTol_mul`, `Matrix.norm_truncSvdPinv_add_le`, `Matrix.norm_toEuclideanLin_truncSvdPinv_add_sub_le`, `Matrix.norm_truncSvdPinv_add_le_of_l2_opNorm_le_half`, `Matrix.norm_toEuclideanLin_truncSvdPinv_add_sub_le_nine_fourths`, `Matrix.norm_toEuclideanLin_truncSvdPinv_add_sub_le_five`, `Matrix.perturbed_truncSvdPinv_bounds`: gap-free tolerance-TSVD annihilation and perturbation bounds.
- `Matrix.exists_perturbed_truncatedSVD_active_witness_fin_two`, `Matrix.exists_pinv_gt_and_truncatedSVD_le_two_fin_two`: concrete `Fin 2` non-vacuity and blow-up sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Orthogonal tail annihilation, exact spectral norm of the truncated SVD pseudoinverse, minimum-norm shrinkage, and perturbation bounds for rank-k and tolerance-ε TSVD linear solvers. (8 declarations; Hansen 1998; Björck 1996)

**Sources**: [Hansen 1998](https://doi.org/10.1137/1.9780898719697), *Rank-Deficient and Discrete Ill-Posed Problems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*


### Pivoted Partial Cholesky Factorization and Schur Complement Equivalence

`PaperLib.NumericalAnalysis.LinearAlgebra.PivotedPartialCholesky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/PivotedPartialCholesky.lean) · 42 public theorems · 12 definitions · 1,218 lines

Flags: 2 formalization caveats

Paper-independent numerical linear algebra foundations for rank-1 Schur-complement pivoted partial Cholesky factorizations `G = G_k + L_k * L_kᴴ` on positive semidefinite Hermitian matrices over an `RCLike` scalar field `𝕜` (`ℝ` or `ℂ`):

1. **Rank-One Partial Cholesky Step**: column normalization `ℓ_p(i) = G_k[i, p] / √(Re(G_k[p, p]))`, residual update `G_{k+1} = G_k - ℓ_p * ℓ_pᴴ`, annihilation of the `p`-th row and column, preservation of positive semidefiniteness, and the exact real trace reduction formula.
2. **Multi-Step Factorization, Nyström Equivalence, and Greedy Diagonal Pivoting**: inductive decomposition `G_k + L_k * L_kᴴ = G`, invertibility of `G[I_k, I_k]`, equality `L_k * L_kᴴ = G.nystromApprox I_k`, incremental Schur-complement diagonal update identity, and breakdown-free strict positivity of greedy diagonal pivots whenever `G_k ≠ 0`.
3. **Diagonal-Weighted Pivot Sampling and Expected Trace Contraction**: the canonical probability mass function `ℙ(i_{k+1} = j) = Re(G_k[j, j]) / Re(tr(G_k))`, exact one-step expected trace identity `𝔼[Re(tr(G_{k+1}))] = Re(tr(G_k)) - ‖G_k‖_F² / Re(tr(G_k))`, one-step contraction `≤ (1 - 1 / M) Re(tr(G_k))`, and `S`-step contraction `≤ (1 - 1 / M)^S Re(tr(G))`.
4. **Non-Degenerate `2 × 2` Witness**: explicit positive definite `2 × 2` verification of greedy pivoting, two-step Nyström reconstruction, and expected trace reduction.

**Main declarations**

- `Matrix.partialCholeskyCol`, `Matrix.partialCholeskyStep`, `Matrix.partialCholeskyStep_posSemidef`, `Matrix.partialCholeskyStep_trace_re`.
- `Matrix.prefixPivots`, `Matrix.partialCholeskyState`, `Matrix.partialCholeskyResidual`, `Matrix.partialCholeskyFactor`, `Matrix.partialCholeskyResidual_add_factor_mul_conjTranspose`, `Matrix.partialCholeskyState_posSemidef_and_pivot_zero`, `Matrix.partialCholesky_mul_conjTranspose_eq_nystromApprox`.
- `Matrix.exists_pos_diag_pivot_of_posSemidef_ne_zero`, `Matrix.schur_diag_update_eq`, `Matrix.greedy_schur_pivot_iff`.
- `Matrix.diagWeightedPivotProb`, `Matrix.diagWeightedPivotPMF`, `Matrix.diagWeightedPivot_expected_trace_residual`, `Matrix.diagWeightedPivot_expected_trace_le`, `Matrix.diagWeightedPivot_multistep_expected_trace_le`.
- `Matrix.exists_pivotedPartialCholesky_fin_two_witness`.

**Literature-linked results**

- *theorem, exact match* — Rank-one pivoted partial Cholesky step, multi-step residual/factor state, and diagonal-weighted randomized pivot probability distributions (RPCholesky). (8 declarations; Chen, Epperly, Tropp & Webber 2024; Martinsson & Tropp 2020)
- *theorem, exact match* — PSD preservation, Schur-complement/Nyström equivalence of pivoted partial Cholesky, and exact one-step and multi-step expected trace contraction for randomly pivoted Cholesky. (7 declarations; Chen, Epperly, Tropp & Webber 2024; Martinsson & Tropp 2020)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Chen, Epperly, Tropp & Webber 2024](https://doi.org/10.1002/cpa.22234), *Randomly pivoted Cholesky: Practical approximation of a kernel matrix with few entry evaluations*; [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*


### Column-Pivoted QR Factorizations, Subset Selection, and D-Optimal Design

`PaperLib.NumericalAnalysis.LinearAlgebra.PivotedQR` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/PivotedQR.lean) · 58 public theorems · 5 definitions · 983 lines

This module develops Golub–Businger column-pivoted QR factorizations over `ℝ` and `ℂ` (`[RCLike 𝕜]`), transpose column-pivoted QR row-subset selection on candidate design matrices, and the D-optimal information determinant `det (M_{σ,:}ᵀ * M_{σ,:})` inside `namespace Matrix`:

1. **Golub column-pivoted QR factorization** (`Matrix.IsColPivotedQR`, `Matrix.exists_colPivoted_qr`, `Matrix.exists_thin_colPivoted_qr`): permutation-matrix bridge `A.submatrix id π = A * (π⁻¹).permMatrix R`, dominant-tail column inequality `∑_{r ≥ i} ‖R r k‖² ≤ ‖R i j‖²`, descending pivot magnitudes, rank preservation `A.rank = R.rank` and exact rank revelation (`R r r = 0 → A.rank ≤ r`), square determinant-product identities, and constructive existence by Householder column pivoting.
2. **Transpose pivoted QR for row subset selection** (`Matrix.pivotedRowEmbed`, `Matrix.IsColPivotedQR.mul_colSelectMatrix_pivotedRowEmbed`, `Matrix.exists_subset_colPivoted_qr`): prefix row embedding `σ = (Fin.castLEEmb hq).trans π`, selected-column factorization `Mᵀ * colSelectMatrix (Fin n_s) σ = Q * R_a` (`(P_a * M)ᵀ = Q * R_a`), descending nonnegative pivots of `R_a`, square `r × r` determinant and Gram-determinant product identities, and nested prefix compatibility (`q ≤ q_a ≤ n_s`).
3. **D-optimal information determinant** (`Matrix.gramDetRowSubmatrix`, `Matrix.exists_dOptimal_rowSelect`, `Matrix.exists_pos_gramDetRowSubmatrix_of_rank_eq`): selection-matrix formula, universal nonnegativity, `q_a < r` vanishing, square `det²` specialization, left-permutation invariance versus signed `det` equivariance, global attainment on `Fin q_a ↪ Fin n_s`, and strict positivity under full column rank `M.rank = r`.
4. **Explicit separation and optimality witnesses** (`Matrix.colPivotedQR_separation_fin_two`, `Matrix.dOptimal_rowSelect_witness_fin_three`): `2 × 2` separation between unpivoted QR and `Matrix.IsColPivotedQR`, and `3 × 2` D-optimal row-selection separation.

**Main declarations**

- `Matrix.submatrix_id_perm_eq_mul_permMatrix`, `Matrix.submatrix_id_perm_eq_mul_transpose_permMatrix`, `Matrix.IsColPivotedQR`, `Matrix.isColPivotedQR_def`, `Matrix.isColPivotedQR_iff`, `Matrix.IsColPivotedQR.norm_entry_le_diag`, `Matrix.IsColPivotedQR.norm_diag_antitone`, `Matrix.IsColPivotedQR.abs_diag_antitone`, `Matrix.IsColPivotedQR.real_diag_antitone`, `Matrix.IsColPivotedQR.rank_eq`, `Matrix.IsColPivotedQR.eq_zero_of_diag_eq_zero`, `Matrix.IsColPivotedQR.rank_le_of_diag_eq_zero`, `Matrix.IsColPivotedQR.diag_pos_of_lt_rank`, `Matrix.IsColPivotedQR.norm_det_eq_prod_diag`, `Matrix.IsColPivotedQR.abs_det_eq_prod_diag_real`, `Matrix.IsColPivotedQR.det_transpose_mul_self_eq_prod_sq`, `Matrix.exists_colPivoted_qr`, `Matrix.exists_thin_colPivoted_qr`.
- `Matrix.pivotedRowEmbed`, `Matrix.pivotedRowEmbed_prefix`, `Matrix.rowSubmatrix_pivotedRowEmbed_prefix`, `Matrix.IsColPivotedQR.mul_colSelectMatrix_pivotedRowEmbed`, `Matrix.IsColPivotedQR.transpose_mul_colSelectMatrix_pivotedRowEmbed`, `Matrix.IsColPivotedQR.abs_det_colSelect_mul_eq_prod_diag`, `Matrix.IsColPivotedQR.det_gram_colSelect_mul_eq_prod_sq`, `Matrix.exists_subset_colPivoted_qr`.
- `Matrix.gramDetRowSubmatrix`, `Matrix.gramDetRowSubmatrix_eq_colSelect`, `Matrix.gramDetRowSubmatrix_nonneg`, `Matrix.gramDetRowSubmatrix_eq_zero_of_lt`, `Matrix.gramDetRowSubmatrix_eq_sq_det`, `Matrix.gramDetRowSubmatrix_perm_left`, `Matrix.det_rowSubmatrix_perm_left`, `Matrix.exists_dOptimal_rowSelect`, `Matrix.IsColPivotedQR.gramDetRowSubmatrix_pivotedRowEmbed_pos_of_rank_eq`, `Matrix.exists_pos_gramDetRowSubmatrix_of_rank_eq`.
- `Matrix.colPivotedQR_separation_fin_two`, `Matrix.dOptimal_rowSelect_witness_fin_three`.

**Literature-linked results**

- *theorem, exact match* — Golub-Businger column-pivoted QR predicate, pivoted row-subset embedding, and Gram information determinant for D-optimal row selection. (3 declarations; Businger & Golub 1965; Golub & Van Loan 2013)
- *theorem, exact match* — Constructive existence of column-pivoted QR, dominant-tail pivot inequalities, rank preservation, subset selection factorization, and positivity/existence of D-optimal row submatrices. (7 declarations; Businger & Golub 1965; Golub & Van Loan 2013)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Businger & Golub 1965](https://doi.org/10.1007/bf01436084), *Linear least squares solutions by Householder transformations*


### Normalized Power Iteration and Hermitian Top-Eigenvector Perturbation

`PaperLib.NumericalAnalysis.LinearAlgebra.PowerIteration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/PowerIteration.lean) · 37 public theorems · 4 definitions · 997 lines

Flags: 1 formalization caveat

This module develops normalized power iteration ray dynamics, quantitative convergence bounds for symmetric positive-semidefinite leading eigenvector computation (following Blum, Hopcroft, and Kannan, *Foundations of Data Science*), and one-dimensional Hermitian top-eigenvector perturbation theory (following Davis and Kahan, *SIAM J. Numer. Anal.* 1970, and Yu, Wang, and Samworth, *Biometrika* 2015):

1. **Normalized power iteration ray dynamics** (`Matrix.normalizedPowerStep`, `Matrix.normalizedPowerIter`): single-step Euclidean normalization `v ↦ ‖A v‖⁻¹ • A v`, iterated ray dynamics, and the exact ray-power identity `A.normalizedPowerIter τ v₀ = ‖(A ^ τ) v₀‖⁻¹ • (A ^ τ) v₀` whenever `(A ^ τ) v₀ ≠ 0`.
2. **Symmetric power iteration convergence**: orthogonal-complement contraction bridge for positive-semidefinite matrices (`Matrix.PosSemidef.norm_toEuclideanLin_le_of_orth_eigenvector`), exact operator-norm identification (`Matrix.IsHermitian.spectralNorm_eq_of_contract_orth`), geometric inner-product, Euclidean distance, and Rayleigh-norm convergence bounds at rate `((lam - Δ) / lam) ^ τ / δ`, logarithmic iteration complexity bounds, and unoriented sign alignment corollaries under `δ ≤ |⟪u, v₀⟫_ℝ|`.
3. **One-dimensional Hermitian eigenvector perturbation**: canonical leading eigenindex and unit top eigenvector (`Matrix.IsHermitian.topEigenIndex`, `Matrix.IsHermitian.topEigenvector`), exact spectral gap formula `λ₀ - λ₁`, residual-to-vector `√2` perturbation bounds, Weyl `spectralNorm` eigenvalue stability, and the `2 √2 ‖A - B‖₂ / Δ` top-eigenvector perturbation bound.
4. **Perturbation sharpness**: a concrete `Fin 2` sharpness example on `Matrix.diagonal ![4, 1]` exhibiting exact attainment of the `√2` factor in the residual-to-eigenvector distance bound.

**Main declarations**

- `Matrix.normalizedPowerStep`, `Matrix.normalizedPowerIter`, `Matrix.normalizedPowerIter_eq_normalize_pow`, `Matrix.norm_normalizedPowerIter`, `Matrix.normalizedPowerIter_eq_normalize_pow_of_norm_eq_one`, `Matrix.norm_normalizedPowerIter_of_norm_eq_one`.
- `Matrix.abs_norm_toEuclideanLin_sub_le_spectralNorm_mul`, `Matrix.PosSemidef.norm_toEuclideanLin_le_of_orth_eigenvector`, `Matrix.IsHermitian.spectralNorm_eq_of_contract_orth`, `Matrix.IsHermitian.pow_toEuclideanLin_ne_zero_of_inner_pos`, `Matrix.IsHermitian.one_sub_le_inner_normalizedPowerIter`, `Matrix.IsHermitian.norm_normalizedPowerIter_sub_le`, `Matrix.IsHermitian.abs_norm_toEuclideanLin_normalizedPowerIter_sub_le`, `Matrix.IsHermitian.inner_normalizedPowerIter_ge_of_log_le`, `Matrix.IsHermitian.norm_normalizedPowerIter_sub_le_of_log_le`, `Matrix.IsHermitian.abs_norm_toEuclideanLin_normalizedPowerIter_sub_le_of_log_le`, `Matrix.IsHermitian.exists_sign_normalizedPowerIter_of_abs_inner_ge`, `Matrix.IsHermitian.exists_sign_normalizedPowerIter_of_log_le`.
- `Matrix.IsHermitian.topEigenIndex`, `Matrix.IsHermitian.topEigenvector`, `Matrix.IsHermitian.eigengap_topEigenIndex`, `Matrix.IsHermitian.exists_sign_eigenvector_sub_le_of_gap`, `Matrix.IsHermitian.exists_sign_eigenvector_sub_le_of_residual`, `Matrix.IsHermitian.abs_eigenvalues₀_sub_le_spectralNorm`, `Matrix.IsHermitian.abs_maxEigenvalue_sub_le_spectralNorm`, `Matrix.IsHermitian.exists_sign_topEigenvector_sub_le`, `Matrix.IsHermitian.exists_sign_topEigenvector_sub_le_of_eigengap`.
- `Matrix.IsHermitian.residual_perturbation_sharp_finTwo`.

**Literature-linked results**

- *theorem, exact match* — Normalized power iteration step and trajectory together with canonical leading eigenindex and unit top eigenvector of a Hermitian matrix. (4 declarations; Golub & Van Loan 2013; Parlett 1998)
- *theorem, exact match* — Ray-power identity, geometric and logarithmic convergence bounds for symmetric power iteration, Weyl eigenvalue perturbation, and Davis-Kahan-type top-eigenvector perturbation bounds. (7 declarations; Davis & Kahan 1970; Parlett 1998; Saad 2011)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Parlett 1998](https://doi.org/10.1137/1.9781611971163), *The Symmetric Eigenvalue Problem*; [Saad 2011](https://doi.org/10.1137/1.9781611970739), *Numerical Methods for Large Eigenvalue Problems*; [Davis & Kahan 1970](https://doi.org/10.1137/0707001), *The Rotation of Eigenvectors by a Perturbation. III*


### Linear System Preconditioning, No-Fill ILU(0), and Two-Grid AMG Correction

`PaperLib.NumericalAnalysis.LinearAlgebra.Preconditioning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Preconditioning.lean) · 66 public theorems · 4 definitions · 845 lines

Algebraic, spectral, Euclidean-residual, and energy-projection foundations for preconditioned linear systems $A x = b$:

1. **Left, right, and symmetric (split) preconditioning**: exact solution equivalences, Euclidean residual distortion bounds and two-sided conditioning sandwiches for left preconditioning $M^{-1} A x = M^{-1} b$ (with a concrete scaling separation witness), exact Euclidean residual invariance for right preconditioning $(A M^{-1}) y = b$ with $x = M^{-1} y$, similarity, unconditional characteristic polynomial / trace / determinant equality, spectrum invariance, order-$k$ Krylov subspace intertwining, and Hermitian/symmetric/positive-definite preservation for split preconditioning $L^{-1} A L^{-*} (L^* x) = L^{-1} b$.
2. **Incomplete LU factorization with zero fill-in (`Matrix.IsNoFillILU`)**: triangular structure, zero-entry preservation, nonzero-entry exactness, defect $A - L U$ characterization, determinant and unit criteria via diagonal pivots $\prod_i U_{ii}$, zero-diagonal singularity, and concrete `Fin 2` / `Fin 3` witnesses (including nonzero fill-in defect).
3. **Two-grid Algebraic Multigrid (AMG) Galerkin / Petrov–Galerkin correction**: coarse operator `Matrix.amgCoarseMatrix`, coarse-grid correction `Matrix.amgCoarseCorrection`, and error propagation operator `Matrix.amgErrorPropagation`, establishing Hermitian and positive-definite inheritance, coarse-space annihilation, projection idempotence, Petrov–Galerkin residual orthogonality, Galerkin $A$-orthogonal energy Pythagorean identity and contraction, and a nontrivial `Fin 2` → `Fin 1` witness.
4. **Stationary splitting preconditioning bridge**: residual-preconditioning identity `splittingStep M N b x = x + M⁻¹ *ᵥ (b - A *ᵥ x)` specializing to Jacobi, Gauss–Seidel, and SOR, together with an invertible zero-diagonal `2 × 2` counterexample where Jacobi, Gauss–Seidel, and SOR preconditioners are all singular.

**Main declarations**

- `Matrix.leftPrecond_mulVec_eq_iff`, `Matrix.rightPrecond_mulVec_eq_iff`, `Matrix.rightPrecond_mulVec_mul_eq_iff`, `Matrix.leftPrecond_conj_eq_rightPrecond`, `Matrix.charpoly_leftPrecond_eq_rightPrecond`, `Matrix.trace_leftPrecond_eq_rightPrecond`, `Matrix.det_leftPrecond_eq_rightPrecond`, `Matrix.spectrum_leftPrecond_eq_rightPrecond`, `Matrix.map_krylovSubspace_rightPrecond_mulVecLin`.
- `Matrix.leftPrecond_toEuclideanLin_eq_iff`, `Matrix.rightPrecond_toEuclideanLin_eq_iff`, `Matrix.rightPrecond_toEuclideanLin_mul_eq_iff`, `Matrix.linearResidual_leftPrecond`, `Matrix.norm_linearResidual_leftPrecond_le`, `Matrix.norm_linearResidual_leftPrecond_sandwich`, `Matrix.exists_norm_linearResidual_leftPrecond_ne`, `Matrix.linearResidual_rightPrecond`, `Matrix.norm_linearResidual_rightPrecond`, `Matrix.map_krylovSubspace_rightPrecond_toEuclideanLin`.
- `Matrix.isHermitian_symmPrecond`, `Matrix.isSymm_symmPrecond`, `Matrix.posDef_symmPrecond`, `Matrix.symmPrecond_mulVec_eq_iff`, `Matrix.symmPrecond_transpose_mulVec_eq_iff`, `Matrix.symmPrecond_toEuclideanLin_eq_iff`, `Matrix.linearResidual_symmPrecond`, `Matrix.norm_linearResidual_symmPrecond_le`.
- `Matrix.IsNoFillILU`, `Matrix.IsNoFillILU.sub_mul_apply_eq_zero`, `Matrix.IsNoFillILU.sub_mul_eq_zero_iff`, `Matrix.IsNoFillILU.det_mul`, `Matrix.IsNoFillILU.isUnit_mul_iff`, `Matrix.IsNoFillILU.det_mul_eq_zero_of_diag_eq_zero`, `Matrix.exists_isNoFillILU_and_not_fin_two`, `Matrix.exists_isNoFillILU_zero_diag_fin_two`, `Matrix.exists_isNoFillILU_ne_mul_fin_three`.
- `Matrix.amgCoarseMatrix`, `Matrix.amgCoarseCorrection`, `Matrix.amgErrorPropagation`, `Matrix.isHermitian_amgCoarseMatrix`, `Matrix.posDef_amgCoarseMatrix`, `Matrix.amgErrorPropagation_mul_prolongation`, `Matrix.amgErrorPropagation_mul_self`, `Matrix.restriction_mul_mul_amgErrorPropagation`, `Matrix.amgErrorPropagation_energy_pythagorean`, `Matrix.amgErrorPropagation_energy_le`, `Matrix.exists_amgTwoGrid_nontrivial_fin_two`.
- `Matrix.splittingStep_eq_add_inv_mulVec_sub`, `Matrix.splittingStep_jacobi`, `Matrix.splittingStep_gaussSeidel`, `Matrix.splittingStep_sor`, `Matrix.exists_isUnit_zero_diag_not_isUnit_splitting_preconditioners`.

**Literature-linked results**

- *theorem, exact match* — No-fill incomplete LU factorization predicate ILU(0) and two-grid AMG Galerkin/Petrov-Galerkin coarse operator, correction, and error propagator. (4 declarations; Saad 2003; Benzi 2002)
- *theorem, exact match* — Solution equivalence, spectral invariance, Krylov intertwining, residual distortion bounds for preconditioning, and A-energy Pythagorean contraction of AMG coarse-grid correction. (7 declarations; Saad 2003; Benzi 2002; Vassilevski 2008)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Vassilevski 2008](https://doi.org/10.1007/978-0-387-71564-3), *Multilevel Block Factorization Preconditioners*; [Benzi 2002](https://doi.org/10.1006/jcph.2002.7176), *Preconditioning Techniques for Large Linear Systems: A Survey*


### QR Angle–Length Filtering and Pollock–Rebholz Triangular Inverse Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.QRFiltering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/QRFiltering.lean) · 74 public theorems · 7 definitions · 1,432 lines

Deterministic column-conditioning and QR angle–length filtering theory for real matrices `F, E : Matrix (Fin N) (Fin m) ℝ`, including the entrywise and columnwise upper bounds on `R⁻¹` due to Pollock and Rebholz (2023):

1. **Prefix column spans, orthogonal components, and sine-gap predicate**: `Matrix.colSpanPrefix`, `Matrix.qrOrthComponent`, and `Matrix.HasSineGap`, with orthogonal projection identities, Pythagorean splitting, monotone submatrix transfer, and `Matrix.abs_inner_le_sqrt_one_sub_sq_of_hasSineGap`.
2. **Thin QR bounds and Pollock–Rebholz `R⁻¹` estimates**: `R i i = ‖qrOrthComponent F i‖`, `HasSineGap F c_s → F.rank = m` (`m ≤ N`), off-diagonal entry bounds on `R`, `Matrix.abs_inv_upperTriangular_le_of_hasSineGap`, and `Matrix.col_norm_sq_inv_upperTriangular_le` in terms of `Matrix.invUpperColBound`.
3. **Permutation invariance and angle–length filtering**: invariance of `‖R⁻¹‖_F`, `‖R⁻¹‖_{2→2}`, and `‖E * P‖_F` under column permutations (`Fin.revPerm` included), greedy QR angle filtering `Matrix.angleFilterCols`, prefix length filtering `Matrix.lengthFilterPrefix` and `Matrix.nonemptyLengthFilterPrefix`, and `Matrix.frobenius_norm_mul_inv_upperTriangular_le_of_lengthFilter`.
4. **Concrete positive and sharpness witnesses**: a `Fin 2 × Fin 2` witness and a `Fin 2 × Fin 1` sharpness witness where `nonemptyLengthFilterPrefix` violates `‖E_sub‖_F * ‖R_sub⁻¹‖_F ≤ kappaBar`.

**Main declarations**

- `Matrix.colSpanPrefix`, `Matrix.qrOrthComponent`, `Matrix.HasSineGap`, `Matrix.abs_inner_le_sqrt_one_sub_sq_of_hasSineGap`.
- `Matrix.HasSineGap.mulVec_injective`, `Matrix.HasSineGap.rank_eq`, `Matrix.HasSineGap.le_height`, `Matrix.HasSineGap.exists_thin_qr`, `Matrix.thin_qr_diag_eq_norm_qrOrthComponent`, `Matrix.thin_qr_diag_zero_eq_norm_col`, `Matrix.le_thin_qr_diag_of_hasSineGap`, `Matrix.abs_thin_qr_entry_le_of_hasSineGap`, `Matrix.invUpperColBound`, `Matrix.abs_inv_upperTriangular_le_of_hasSineGap`, `Matrix.col_norm_sq_inv_upperTriangular_le`, `Matrix.frobenius_norm_sq_inv_upperTriangular_le`.
- `Matrix.frobenius_norm_inv_upperTriangular_perm_eq`, `Matrix.frobenius_norm_inv_upperTriangular_rev_eq`, `Matrix.angleFilterCols`, `Matrix.hasSineGap_submatrix_angleFilterCols`, `Matrix.lengthFilterPrefix`, `Matrix.nonemptyLengthFilterPrefix`, `Matrix.frobenius_norm_mul_inv_upperTriangular_le_of_lengthFilter`, `Matrix.exists_thin_qr_norm_mul_inv_le_of_lengthFilter`.
- `Matrix.fin_two_hasSineGap_and_lengthFilter_witness`, `Matrix.nonemptyLengthFilterPrefix_sharp_fin_two_fin_one`, `Matrix.exists_nonemptyLengthFilterPrefix_fails_fin_two_fin_one`.

**Literature-linked results**

- *theorem, exact match* — Prefix column spans, orthogonal QR components, sine-gap conditioning predicate, Pollock-Rebholz upper-triangular inverse column bound, and angle/length column filters. (7 declarations; Pollock & Rebholz 2023; Pollock & Rebholz 2020)
- *theorem, exact match* — Full rank under sine gap, Pollock-Rebholz entrywise and Frobenius bounds on R⁻¹ and E R⁻¹, permutation invariance, and guarantees for angle and length filtering. (7 declarations; Pollock & Rebholz 2023; Pollock & Rebholz 2020)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Pollock & Rebholz 2023](https://doi.org/10.1137/22m1536741), *Filtering for Anderson Acceleration*; [Pollock & Rebholz 2020](https://doi.org/10.1093/imanum/draa095), *Anderson acceleration for contractive and noncontractive operators*


### QR Updating, Givens Column-Deletion Downdating, and Block Singular-Value Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.QRUpdating` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/QRUpdating.lean) · 68 public theorems · 13 definitions · 1,417 lines

This module develops structural updating and downdating algorithms for rectangular QR factorizations over `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`), together with quantitative lower bounds on the smallest singular value of block upper-triangular matrices:

1. **Matrix reindexing, column concatenation, and block unitary lifting**: `Matrix.appendCols`, `Matrix.diagUnitUnitary`, and invariance of `LinearMap.singularValues`, `Matrix.minSingularValue`, and the Euclidean spectral norm under index-equivalence reindexing.
2. **Block Householder / rectangular QR column-append updating and column sign-flip preservation**: updating `A = Q * R` upon appending `B` via unitary block lifting of the QR factorization of the bottom `(m - n) × k` block `C` of `Qᴴ * B` (`Matrix.qrAppendQ`, `Matrix.qrAppendR`, `Matrix.exists_qr_append_update`), plus general `Type*` column sign-flip QR preservation (`Matrix.colSignFlip_eq_mul_colSignFlip`, `Matrix.updateCol_neg_eq_mul_updateCol_neg`).
3. **Givens rotation QR column-deletion downdating**: single-step subdiagonal annihilation `Matrix.givensStepLeft`, column-major bottom-up Givens sweep (`Matrix.givensAdjStep`, `Matrix.givensColBottomUp`, `Matrix.givensSubdiagSweep`, `Matrix.givensSubdiagG`), single-column deletion `Matrix.exists_qr_deleteCol`, and multi-column deletion `Matrix.exists_qr_deleteCols` along any strictly monotone column map.
4. **Block upper-triangular smallest singular value lower bound**: exact sum-of-squares algebraic identity `Matrix.block_upperTriangular_quadratic_identity`, scalar bound `Matrix.block_upperTriangular_quadratic_bound`, rectangular and `Fin (r + s)` block lower bounds `Matrix.minSingularValue_fromBlocks_upperTriangular`, `Matrix.minSingularValue_fromBlocks_upperTriangular_of_opNorm`, and `Matrix.minSingularValue_reindex_fromBlocks_upperTriangular`, and QR-append coupling `Matrix.minSingularValue_appendCols_ge_of_qr`.
5. **Non-vacuity and sharpness witnesses**: concrete `Fin 2` and `Fin 3` witnesses over `ℝ`.

**Public declarations** (extracted from source; the module docstring lists none)

`appendCols`, `appendCols_def`, `appendCols_apply_castAdd`, `appendCols_apply_natAdd`, `appendCols_eq_reindex_fromCols`, `mul_appendCols`, `diagUnitUnitary`, `diagUnitUnitary_def`, `diagUnitUnitary_one`, `diagUnitUnitary_apply_castLE_castLE`, `diagUnitUnitary_apply_castLE_natAdd`, `diagUnitUnitary_apply_natAdd_castLE`, `diagUnitUnitary_apply_natAdd_natAdd`, `diagUnitUnitary_mul`, `conjTranspose_diagUnitUnitary`, `diagUnitUnitary_mem_unitaryGroup_iff`, `minSingularValue_reindex`, `minSingularValue_submatrix_equiv`, `l2_opNorm_reindex_equiv`, `qrBottomBlock`, `qrBottomBlock_def`, `qrBottomBlock_apply`, `qrAppendSubQ`, `qrAppendSubR`, `qrAppendSub_spec`, `qrAppendQ`, `qrAppendQ_def`, `qrAppendQ_of_le`, `qrAppendQ_of_lt`, `qrAppendR`, `qrAppendR_def`, `qrAppendR_of_le`, `qrAppendR_of_lt`, `qrAppendQ_mem_unitaryGroup`, `qrAppendR_submatrix_topLeft`, `qrAppendR_submatrix_topRight`, `qrAppendR_submatrix_bottomLeft`, `qrAppendR_submatrix_bottomRight`, `qrAppendR_isUpperTrapezoidal`, `qrAppendR_diag_nonneg` …

**Literature-linked results**

- *theorem, exact match* — Column-append QR updating blocks, column sign-flip operators, and bottom-up Givens subdiagonal annihilation sweeps for column deletion. (9 declarations; Golub & Van Loan 2013; Björck 1996)
- *theorem, exact match* — Existence of block-lifted column-append QR updates and lower bounds on the minimum singular value of block upper-triangular and column-appended matrices. (5 declarations; Golub & Van Loan 2013; Björck 1996)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*


### Continuous Quasimatrices, Hilbert-Space Range Projectors, and Exact `Hutch++` Trace Splitting

`PaperLib.NumericalAnalysis.LinearAlgebra.Quasimatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Quasimatrix.lean) · 59 public theorems · 6 definitions · 817 lines

This module develops finite-column Hilbert-space quasimatrices, orthogonal range projectors, reduced quasimatrix QR factorizations, exact Hilbert-space `Hutch++` trace splitting, and Hilbert–Schmidt residual contraction:

1. **Hilbert-space quasimatrices and range projectors** (`HilbertQuasimatrix`): for a finite column family `B : ι → H` in a real Hilbert space `H`, the Gram matrix `gramMatrix B := Matrix.of fun i j ↦ ⟪B i, B j⟫_ℝ`, synthesis operator `synthesisCLM B : EuclideanSpace ℝ ι →L[ℝ] H`, adjoint analysis operator `analysisCLM B`, column span `colSpan B`, orthogonal range projector `rangeProj B := (colSpan B).starProjection`, complementary projector `complRangeProj B := id - rangeProj B`, operator-quasimatrix composition API, and reduced quasimatrix QR decomposition via Gram–Schmidt.
2. **Exact Hilbert-space `Hutch++` trace splitting and residual contraction**: for any positive trace-class operator `F : H →L[ℝ] H` and orthogonal projection `P : H →L[ℝ] H` (`P.IsSymmetric`, `P ∘L P = P`), both `P ∘L F ∘L P` and `(1 - P) ∘L F ∘L (1 - P)` are positive trace-class, `F.operatorTrace` splits as `(P ∘L F ∘L P).operatorTrace + ((1 - P) ∘L F ∘L (1 - P)).operatorTrace`, `(P ∘L F ∘L P).operatorTrace = ∑ i, ⟪Q i, F (Q i)⟫_ℝ` for orthonormal `Q` spanning `P`, and the Hilbert–Schmidt residual contracts: `((1 - P) ∘L F ∘L (1 - P)).hilbertSchmidtNorm ≤ ((1 - P) ∘L F).hilbertSchmidtNorm`.
3. **Concrete `[Nontrivial]` witnesses on `EuclideanSpace ℝ (Fin 2)`**: explicit positive and negative quasimatrix, QR, and Hilbert-space `Hutch++` trace-splitting witnesses.

**Main declarations**

- `HilbertQuasimatrix.gramMatrix`, `HilbertQuasimatrix.synthesisCLM`, `HilbertQuasimatrix.analysisCLM`, `HilbertQuasimatrix.colSpan`, `HilbertQuasimatrix.rangeProj`, `HilbertQuasimatrix.complRangeProj`, `HilbertQuasimatrix.exists_orthonormal_colSpan_eq`, `HilbertQuasimatrix.exists_qr_of_linearIndependent`, `HilbertQuasimatrix.exists_orthonormal_colSpan_le_of_le_rank`.
- `ContinuousLinearMap.operatorTrace_comp_proj_add_compl`, `ContinuousLinearMap.operatorTrace_comp_proj_eq_sum_of_orthonormal`, `ContinuousLinearMap.operatorTrace_comp_proj_eq_matrix_trace_of_orthonormal`, `ContinuousLinearMap.hilbertSchmidtEnergy_compl_comp_compl_le`, `ContinuousLinearMap.hilbertSchmidtNorm_compl_comp_compl_le`, `ContinuousLinearMap.IsHilbertSchmidt.hilbertSchmidtNorm_compl_comp_compl_le`.
- `HilbertQuasimatrix.exists_quasimatrix_hutchPP_witness_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Finite-column Hilbert-space quasimatrix Gram matrix, synthesis and analysis continuous linear operators, column span, and orthogonal range/complementary projectors. (6 declarations; Townsend & Trefethen 2015; Meyer, Musco, Musco & Woodruff 2021)
- *theorem, exact match* — Quasimatrix Gram characterization and reduced QR factorization, exact Hilbert-space Hutch++ trace splitting for positive trace-class operators, and Hilbert-Schmidt residual contraction. (6 declarations; Townsend & Trefethen 2015; Meyer, Musco, Musco & Woodruff 2021)

**Sources**: [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*; Rudin 1991, *Functional Analysis*; [Townsend & Trefethen 2015](https://doi.org/10.1098/rspa.2014.0585), *Continuous analogues of matrix factorizations*; [Meyer, Musco, Musco & Woodruff 2021](https://doi.org/10.1137/1.9781611976496.16), *Hutch++: Optimal Stochastic Trace Estimation*


### Compact Singular Value Decomposition of Hilbert Quasimatrices

`PaperLib.NumericalAnalysis.LinearAlgebra.QuasimatrixSVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/QuasimatrixSVD.lean) · 52 public theorems · 8 definitions · 663 lines

This module develops diagonal operators on finite-dimensional Euclidean spaces, compact singular value decompositions (SVDs) of finite-column Hilbert-space quasimatrices, canonical sorted compact SVDs, and explicit Moore–Penrose pseudoinverse formulas, all proved under standard Lean axioms:

1. **Diagonal continuous linear operators on `EuclideanSpace ℝ (Fin p)`**: `HilbertQuasimatrix.diagEuclideanCLM` with coordinate action, basis-vector action, self-adjointness, composition, and left/right inverses for nonvanishing diagonals.
2. **Compact SVD structure and operator calculus (`HilbertQuasimatrix.CompactSVD`)**: factorization `synthesisCLM x = synthesisCLM leftVec ∘L diagEuclideanCLM singularVal ∘L analysisCLM rightVec` indexed by `Fin (Module.finrank ℝ (colSpan x))` with orthonormal left and right singular vectors, `leftVec k ∈ colSpan x`, and strictly positive singular values; operator API (`leftCLM`, `diagCLM`, `invDiagCLM`, `rightCLM`), isometry and range-projector identities (`U_n ∘L U_n^* = rangeProj x`, `Ξ ∘L Ξ* = rangeProj S.rightVec`), kernel and orthogonal-complement characterization (`ker_synthesisCLM`, `colSpan_rightVec_eq_ker_orthogonal`), and isometric coordinate representation on `colSpan x`.
3. **Canonical sorted compact SVD (`HilbertQuasimatrix.canonicalCompactSVD`)**: corestriction `synthesisOntoColSpan x : EuclideanSpace ℝ (Fin n) →ₗ[ℝ] colSpan x`, dimension bound `finrank_colSpan_le_finrank_euclidean`, canonical realization with `Antitone` singular values (`antitone_singularVal_canonicalCompactSVD`), and `Inhabited (CompactSVD x)`.
4. **Compact-SVD Moore–Penrose pseudoinverse formulas**: closed range of `synthesisCLM x` and `synthesisCLM x ∘L (synthesisCLM x).adjoint`, explicit pseudoinverses `X_n^\dagger = Ξ Λ⁻¹ U_n^*` (`CompactSVD.moorePenrose_synthesisCLM`), `(X_n X_n^*)^\dagger = U_n Λ⁻² U_n^*` (`CompactSVD.moorePenrose_synthesisCLM_comp_adjoint`), and normal-equation identity `X_n^\dagger = X_n^* (X_n X_n^*)^\dagger` (`moorePenrose_synthesisCLM_eq_adjoint_comp_moorePenrose`).

**Main declarations**

- `HilbertQuasimatrix.diagEuclideanCLM`, `HilbertQuasimatrix.diagEuclideanCLM_def`, `HilbertQuasimatrix.diagEuclideanCLM_apply`, `HilbertQuasimatrix.diagEuclideanCLM_single`, `HilbertQuasimatrix.adjoint_diagEuclideanCLM`, `HilbertQuasimatrix.diagEuclideanCLM_comp_diagEuclideanCLM`, `HilbertQuasimatrix.diagEuclideanCLM_one`, `HilbertQuasimatrix.diagEuclideanCLM_comp_inv`, `HilbertQuasimatrix.inv_comp_diagEuclideanCLM`.
- `HilbertQuasimatrix.CompactSVD`, `HilbertQuasimatrix.CompactSVD.leftCLM`, `HilbertQuasimatrix.CompactSVD.diagCLM`, `HilbertQuasimatrix.CompactSVD.invDiagCLM`, `HilbertQuasimatrix.CompactSVD.rightCLM`, `HilbertQuasimatrix.CompactSVD.colSpan_leftVec`, `HilbertQuasimatrix.CompactSVD.decomp_clm`, `HilbertQuasimatrix.CompactSVD.rightCLM_comp_adjoint_rightCLM`, `HilbertQuasimatrix.CompactSVD.leftCLM_comp_adjoint_leftCLM`, `HilbertQuasimatrix.CompactSVD.adjoint_synthesisCLM_eq`, `HilbertQuasimatrix.CompactSVD.ker_synthesisCLM`, `HilbertQuasimatrix.CompactSVD.colSpan_rightVec_eq_ker_orthogonal`, `HilbertQuasimatrix.CompactSVD.exists_eq_leftCLM_of_mem`.
- `HilbertQuasimatrix.synthesisOntoColSpan`, `HilbertQuasimatrix.finrank_colSpan_le_finrank_euclidean`, `HilbertQuasimatrix.canonicalCompactSVD`, `HilbertQuasimatrix.canonicalCompactSVD_singularVal_def`, `HilbertQuasimatrix.antitone_singularVal_canonicalCompactSVD`, `HilbertQuasimatrix.instInhabitedCompactSVD`.
- `HilbertQuasimatrix.isClosed_range_synthesisCLM`, `HilbertQuasimatrix.CompactSVD.moorePenrose_synthesisCLM`, `HilbertQuasimatrix.isClosed_range_synthesisCLM_comp_adjoint`, `HilbertQuasimatrix.CompactSVD.moorePenrose_synthesisCLM_comp_adjoint`, `HilbertQuasimatrix.moorePenrose_synthesisCLM_eq_adjoint_comp_moorePenrose`.

**Literature-linked results**

- *theorem, exact match* — Compact singular value decomposition structure, factor continuous linear maps, and canonical sorted compact SVD for Hilbert-space quasimatrices. (7 declarations; Townsend & Trefethen 2015)
- *theorem, exact match* — Monotonicity of canonical quasimatrix singular values, closed range of synthesis operators, and explicit compact-SVD formulas for Moore-Penrose pseudoinverses. (6 declarations; Townsend & Trefethen 2015; Rudin 1991)

**Sources**: [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*; Rudin 1991, *Functional Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Townsend & Trefethen 2015](https://doi.org/10.1098/rspa.2014.0585), *Continuous analogues of matrix factorizations*


### Randomized, Noisy, and Averaged Block Kaczmarz Iterations

`PaperLib.NumericalAnalysis.LinearAlgebra.RandomizedKaczmarz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RandomizedKaczmarz.lean) · 46 public theorems · 11 definitions · 778 lines

Flags: 2 formalization caveats

For linear systems `A x ≈ b` (`A : Matrix m n ℝ`, `b : m → ℝ`) over finite-dimensional Euclidean spaces, this module develops single-row randomized Kaczmarz convergence in consistent and noisy regimes together with Necoara's randomized averaged block Kaczmarz method under standard Lean axioms:

1. **Single-row Kaczmarz, Strohmer–Vershynin, and Needell noisy randomized Kaczmarz** (`Matrix.kaczmarzRowStep`, `Matrix.rowNormIndexPMF`, `Matrix.kaczmarzStepPMF`, `Matrix.kaczmarzIterPMF`, `Matrix.expected_sq_error_kaczmarzIterPMF_le`, `Matrix.expected_sq_error_noisy_kaczmarzIterPMF_le`, `Matrix.expected_sq_error_noisy_kaczmarzIterPMF_linfty_le`): noisy and noiseless Pythagorean identities, exponential `1 - σ_min(A)^2 / ‖A‖_F^2` convergence, and `ℓ^2` / `ℓ^∞` noise horizons.
2. **Necoara's randomized averaged block Kaczmarz method** (`Matrix.averagedBlockKaczmarzStep`, `Matrix.averagedBlockKaczmarzIterPMF`, `Matrix.blockSketchMaxSingularValueSq`, `Matrix.uniformRowFinsetPMF`, `Matrix.expected_sq_error_averagedBlockKaczmarzIterPMF_le`, `Matrix.expected_sq_error_averagedBlockKaczmarz_uniformRowFinsetPMF_le`): unit-row reduction, `1 ≤ β_max(A, D) ≤ min(s, ‖A‖^2)`, geometric contraction under uniform row-inclusion marginals, the unconditional uniform `s`-subset corollary, and a `Fin 2` marginal-sharpness counterexample.

**Main declarations**

- `Matrix.kaczmarzRowStep`, `Matrix.norm_kaczmarzRowStep_sub_sq_of_add`, `Matrix.norm_kaczmarzRowStep_sub_sq_of_eq`, `Matrix.rowNormIndexPMF`, `Matrix.kaczmarzStepPMF`, `Matrix.kaczmarzIterPMF`, `Matrix.expected_sq_error_kaczmarzIterPMF_le`, `Matrix.expected_sq_error_noisy_kaczmarzIterPMF_le`, `Matrix.expected_sq_error_noisy_kaczmarzIterPMF_linfty_le`.
- `Matrix.averagedBlockKaczmarzWeightedStep`, `Matrix.averagedBlockKaczmarzStep`, `Matrix.averagedBlockKaczmarzUnitStep`, `Matrix.averagedBlockKaczmarzIterPMF`, `Matrix.blockSketchMaxSingularValueSq`, `Matrix.uniformRowFinsetPMF`, `Matrix.measureReal_mem_uniformRowFinsetPMF`, `Matrix.expected_sq_error_averagedBlockKaczmarzIterPMF_le`, `Matrix.expected_sq_error_averagedBlockKaczmarz_uniformRowFinsetPMF_le`, `Matrix.not_expected_sq_error_averagedBlockKaczmarz_nonuniform_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Single-row Kaczmarz step, squared-row-norm sampling distribution, and Necoara's randomized averaged block Kaczmarz iteration. (8 declarations; Strohmer & Vershynin 2008; Necoara 2019)
- *theorem, exact match* — Strohmer-Vershynin exponential convergence of randomized Kaczmarz, Needell's noisy error horizon, and Necoara's geometric convergence bounds for averaged block Kaczmarz. (6 declarations; Strohmer & Vershynin 2008; Needell 2010; Necoara 2019)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Strohmer & Vershynin 2008](https://doi.org/10.1007/s00041-008-9030-4), *A Randomized Kaczmarz Algorithm with Exponential Convergence*; [Necoara 2019](https://doi.org/10.1137/19m1251643), *Faster Randomized Block Kaczmarz Algorithms*; [Needell 2010](https://doi.org/10.1007/s10543-010-0265-5), *Randomized Kaczmarz solver for noisy linear systems*


### Randomized Nyström Approximation and Spectral Error Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.RandomizedNystrom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RandomizedNystrom.lean) · 36 public theorems · 2 definitions · 1,245 lines

Flags: 1 formalization caveat

This module develops deterministic positive-semidefinite Nyström algebra, Loewner sandwich and shifted preconditioner comparison bounds, tail stable rank, and non-asymptotic Gaussian spectral-norm expectation bounds inside `namespace Matrix`:

1. **Symmetric and positive-semidefinite Nyström algebra**: reduction of `Matrix.genNystromApprox A Ω Ω` for symmetric `A` to `(A * Ω) * (Ωᵀ * A * Ω)⁺ * (A * Ω)ᵀ` and `Matrix.sketchNystromApprox Ω (A * Ω)`, congruence equivariance under arbitrary rectangular factors `U * D * Uᵀ`, and square-root orthogonal range-projector factorizations `genNystromApprox A Ω Ω = A^{1/2} P_{A^{1/2} Ω} A^{1/2}` and `A - genNystromApprox A Ω Ω = A^{1/2} (1 - P_{A^{1/2} Ω}) A^{1/2}`.
2. **Loewner sandwich, squared range-finder identity, and shifted preconditioner bounds**: positive semidefiniteness of `genNystromApprox A Ω Ω` and `A - genNystromApprox A Ω Ω`, the two-sided Loewner sandwich `0 ≤ genNystromApprox A Ω Ω ≤ A`, the squared range-finder identity `spectralNorm (A - genNystromApprox A Ω Ω) = spectralNorm ((A^{1/2} Ω).complRangeProjector * A^{1/2}) ^ 2 ≤ spectralNorm A`, the isotropic residual bound `R ≤ η • 1` from `spectralNorm R ≤ η`, and the shifted Loewner sandwiches bounding `genNystromApprox A Ω Ω - (2 * η) • 1` between `A - (3 * η) • 1` and `A - η • 1` (and `genNystromApprox A Ω Ω - η • 1` between `A - (2 * η) • 1` and `A - η • 1`).
3. **Tail eigenvalue sum and tail stable rank**: `Matrix.PosSemidef.tailEigenvalueSum` and `Matrix.PosSemidef.stableRankAt`, nonnegativity, `1 ≤ stableRankAt` when `0 < λ_idx`, exact product cancellation `stableRankAt * λ_idx = tailEigenvalueSum`, and rank-cutoff vanishing when `λ_idx = 0`.
4. **Gaussian Nyström spectral-norm expectation bounds**: Borel measurability and unconditional integrability of `spectralNorm (A - genNystromApprox A Ω Ω)` under `TauCeti.Probability.stdGaussianMatrix`, the general `(k, p)` Gaussian Nyström expectation bound for all `p ≥ 2` and `k < n` (Halko–Martinsson–Tropp / Tropp–Yurtsever–Udell–Cevher / Martinsson–Tropp §14), and the Frangella–Tropp–Udell `2 * p - 1` expectation bounds in both additive tail-trace and unconditional tail-stable-rank forms.
5. **Concrete finite-dimensional witnesses**: an explicit non-diagonal `3 × 3` positive-semidefinite matrix (`p = 2`, `2 * p - 1 = 3`) and a strictly rectangular `4 × 3` witness (`n = 4`, `p = 2`).

**Main declarations**

- `Matrix.IsSymm.genNystromApprox_self_eq`, `Matrix.IsSymm.genNystromApprox_self_eq_sketchNystromApprox`, `Matrix.IsSymm.isSymm_genNystromApprox`, `Matrix.genNystromApprox_mul_mul_transpose_self`, `Matrix.IsSymm.genNystromApprox_mul_self_eq_mul_rangeProjector_mul`, `Matrix.IsSymm.mul_self_sub_genNystromApprox_eq_mul_complRangeProjector_mul`, `Matrix.PosSemidef.genNystromApprox_eq_sqrt_rangeProjector_sqrt`, `Matrix.PosSemidef.sub_genNystromApprox_eq_sqrt_complRangeProjector_sqrt`.
- `Matrix.PosSemidef.posSemidef_genNystromApprox`, `Matrix.PosSemidef.isSymm_genNystromApprox`, `Matrix.PosSemidef.posSemidef_sub_genNystromApprox`, `Matrix.PosSemidef.nonneg_and_genNystromApprox_le`, `Matrix.PosSemidef.spectralNorm_sub_genNystromApprox_eq_sq`, `Matrix.PosSemidef.spectralNorm_sub_genNystromApprox_le`, `Matrix.PosSemidef.le_smul_one_of_spectralNorm_le`, `Matrix.PosSemidef.sub_genNystromApprox_le_smul_one`, `Matrix.PosSemidef.shifted_genNystromApprox_loewner_bounds`, `Matrix.PosSemidef.shifted_genNystromApprox_two_loewner_bounds`.
- `Matrix.PosSemidef.tailEigenvalueSum`, `Matrix.PosSemidef.tailEigenvalueSum_def`, `Matrix.PosSemidef.tailEigenvalueSum_nonneg`, `Matrix.PosSemidef.eigenvalues₀_le_tailEigenvalueSum`, `Matrix.PosSemidef.tailEigenvalueSum_eq_zero_of_eigenvalues₀_eq_zero`, `Matrix.PosSemidef.tailEigenvalueSum_eq_zero_iff`, `Matrix.PosSemidef.stableRankAt`, `Matrix.PosSemidef.stableRankAt_def`, `Matrix.PosSemidef.stableRankAt_nonneg`, `Matrix.PosSemidef.stableRankAt_eq_zero_of_eigenvalues₀_eq_zero`, `Matrix.PosSemidef.one_le_stableRankAt`, `Matrix.PosSemidef.stableRankAt_mul_eigenvalues₀_eq`.
- `Matrix.measurable_genNystromApprox_self`, `Matrix.measurable_spectralNorm_sub_genNystromApprox`, `Matrix.PosSemidef.integrable_spectralNorm_sub_genNystromApprox`, `Matrix.PosSemidef.integral_spectralNorm_sub_genNystromApprox_le`, `Matrix.PosSemidef.integral_spectralNorm_sub_genNystromApprox_two_mul_sub_one_le`, `Matrix.PosSemidef.integral_spectralNorm_sub_genNystromApprox_le_stableRankAt`.
- `Matrix.exists_randomizedNystrom_witness_fin_three`, `Matrix.exists_randomizedNystrom_witness_fin_four`.

**Literature-linked results**

- *theorem, exact match* — PSD tail eigenvalue sum and tail stable rank controlling randomized Nyström spectral error. (2 declarations; Frangella, Tropp & Udell 2023; Gittens & Mahoney 2016; Martinsson & Tropp 2020)
- *theorem, exact match* — Square-root range-projector factorization, two-sided Loewner sandwich 0 ≤ Â ≤ A, shifted preconditioner comparison bounds, and expected Gaussian spectral-norm error bounds. (7 declarations; Frangella, Tropp & Udell 2023; Gittens & Mahoney 2016; Halko, Martinsson & Tropp 2011)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Frangella, Tropp & Udell 2023](https://doi.org/10.1137/21m1466244), *Randomized Nyström Preconditioning*; [Gittens & Mahoney 2016](https://doi.org/10.5555/2946645.3007070), *Revisiting the Nyström method for improved large-scale machine learning*; [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*; [Halko, Martinsson & Tropp 2011](https://doi.org/10.1137/090771806), *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*


### Gaussian Randomized Range Finder Frobenius and Weighted Inverse-Wishart Tail Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.RandomizedRangeFinder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RandomizedRangeFinder.lean) · 8 public theorems · 1 definitions · 1,339 lines

Universal non-asymptotic Frobenius approximation error bounds for the Halko–Martinsson–Tropp Gaussian randomized range finder (`(A * Ω).complRangeProjector * A` for `Ω ~ stdGaussianMatrix n (k + p)`), weighted inverse-Wishart trace tail bounds, and positive semidefinite trace-rate concentration:

1. **Weighted inverse-Wishart trace tail**: for any positive-definite weight matrix `M : Matrix (Fin k) (Fin k) ℝ`, `1 ≤ k`, `4 ≤ p`, and `1 ≤ t`, orthogonal diagonalization of `M⁻¹`, invariance of `stdGaussianMatrix k (k + p)`, and convex `(p / 2)`-th moment bounds yield a Borel measurable good event with complement probability at most `t ^ (-p)`.
2. **Gaussian randomized range finder Frobenius tails**: full real SVD reduction, orthogonal invariance of `stdGaussianMatrix`, block complementary projector Loewner bounds, and a Weierstrass product MGF bound for Gaussian quadratic forms establish the universal `t ^ (-p) + exp (-s ^ 2)` Frobenius tail bounds for `1 ≤ k`, `4 ≤ p`, `1 ≤ t`, and `1 ≤ s`, with no upper bound on `k + p` relative to `n`.
3. **Positive semidefinite trace-rate specialization**: for real positive semidefinite `A`, the singular values sum to `A.trace`, `‖A - A.truncatedSVD k‖_F ^ 2 ≤ A.trace ^ 2 / k`, and the sub-gamma Kronecker quadratic-form bound gives `‖(A * Ω).complRangeProjector * A‖_F ≤ 11 * A.trace / √k` with probability at least `1 - δ / 2` whenever `k ≥ log(4 / δ)` and `p ≥ max k 4`.

**Main declarations**

- `Matrix.measureReal_weighted_wishart_trace_inv_gt_le`.
- `Matrix.measureReal_frobenius_complRangeProjector_mul_gt_le_hmt`, `Matrix.measureReal_frobenius_complRangeProjector_mul_gt_le_hmt_exp`, `Matrix.measureReal_frobenius_complRangeProjector_mul_gt_le_hmt_linear`.
- `Matrix.PosSemidef.sum_singularValues_eq_trace`, `Matrix.PosSemidef.frobenius_norm_sub_truncatedSVD_sq_le_trace_sq_div`, `Matrix.PosSemidef.measureReal_frobenius_complRangeProjector_mul_gt_le_trace_div_sqrt`, `Matrix.PosSemidef.measureReal_frobenius_complRangeProjector_mul_le_ge_trace_div_sqrt`.

**Literature-linked results**

- *theorem, exact match* — Weighted inverse-Wishart trace tail bound, Halko-Martinsson-Tropp non-asymptotic Frobenius deviation bounds for the Gaussian randomized range finder, and PSD trace-rate concentration. (6 declarations; Halko, Martinsson & Tropp 2011; Martinsson & Tropp 2020)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Halko, Martinsson & Tropp 2011](https://doi.org/10.1137/090771806), *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*; [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*


### Rectangular Singular Values and Normalized Randomized Matrix Sketching

`PaperLib.NumericalAnalysis.LinearAlgebra.RandomizedSketching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/RandomizedSketching.lean) · 51 public theorems · 5 definitions · 801 lines

Flags: 1 formalization caveat

For rectangular matrices over `RCLike` scalar fields (`ℝ` and `ℂ`) and randomized matrix sketching laws over `ℝ`, this module develops:

1. **Finite-support `PMF` series and Bochner expectation bridges (`PMF`)**: unconditionally summable and Bochner-integrable expectations for any `D : PMF α` with `D.support.Finite`, equating `∑' a, (D a).toReal • f a` and `∫ a, f a ∂D.toMeasure` with the finite sum over `hfin.toFinset`.
2. **Rectangular minimum singular values** (`Matrix.minSingularValue`, `Matrix.minPosSingularValue`): domain-minimum singular value `σ_{|n|}(A) = σ_{|n|-1}(A)` with global Euclidean coercivity and injectivity characterization, and smallest positive singular value `σ_min⁺(A) = σ_{rank(A)-1}(A)` with `IsLeast` characterization, full-column-rank agreement, and coercivity on `(ker A)ᗮ`.
3. **Admissible randomized sketch laws, normalized sketch Gram operator, and Rayleigh sandwich (`Matrix.IsSketchLaw`, `Matrix.sketchGramMatrix`, `Matrix.sketchRayleighMin`)**: positive definiteness of `H = E[‖Aᵀ S‖_{2 → 2}⁻² S Sᵀ]`, exact quadratic expectation identity and kernel invariance for `H^{1/2} A`, smallest-eigenvalue identity for the normalized `ℓ × ℓ` inner Gram matrix, two-sided Rayleigh energy bounds `0 < Λ_min(A, D) ≤ 1`, unit specialization at `|ℓ| = 1`, and concrete positive and negative `[Nontrivial]` witnesses on `Matrix (Fin 2) (Fin 2) ℝ`.

**Main declarations**

- `PMF.summable_smul_of_support_finite`, `PMF.tsum_smul_eq_sum_of_support_finite`, `PMF.integrable_toMeasure_of_support_finite`, `PMF.integral_toMeasure_eq_tsum_of_support_finite`, `PMF.integral_toMeasure_eq_sum_of_support_finite`.
- `Matrix.minSingularValue`, `Matrix.minSingularValue_pos_iff`, `Matrix.minSingularValue_mul_norm_le`, `Matrix.sq_minSingularValue_mul_norm_sq_le`.
- `Matrix.minPosSingularValue`, `Matrix.minPosSingularValue_pos_iff`, `Matrix.isLeast_minPosSingularValue`, `Matrix.minPosSingularValue_eq_minSingularValue_of_injective`, `Matrix.minPosSingularValue_mul_norm_le_of_mem_orthogonal_ker`, `Matrix.sq_minPosSingularValue_mul_norm_sq_le_of_mem_orthogonal_ker`.
- `Matrix.IsSketchLaw`, `Matrix.sketchGramMatrix`, `Matrix.IsSketchLaw.posDef_sketchGramMatrix`, `Matrix.IsSketchLaw.norm_sqrt_sketchGramMatrix_mul_sq`, `Matrix.IsSketchLaw.norm_sqrt_sketchGramMatrix_mul_sq_eq_integral`, `Matrix.IsSketchLaw.ker_sqrt_sketchGramMatrix_mul`, `Matrix.IsSketchLaw.injective_sqrt_sketchGramMatrix_mul_iff`, `Matrix.IsSketchLaw.sqrt_sketchGramMatrix_mul_ne_zero_iff`.
- `Matrix.sketchRayleighMin`, `Matrix.eigenvalues₀_normalizedInnerGram_last`, `Matrix.isLeast_spectrum_normalizedInnerGram`, `Matrix.IsSketchLaw.sketchRayleighMin_pos`, `Matrix.IsSketchLaw.sketchRayleighMin_le_one`, `Matrix.IsSketchLaw.sketchRayleighMin_mul_norm_sq_le`, `Matrix.div_opNorm_sq_le_norm_sq`, `Matrix.IsSketchLaw.sketchRayleighMin_eq_one_of_card_eq_one`, `Matrix.isSketchLaw_one_pure_one_fin_two`, `Matrix.not_isSketchLaw_zero_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Rectangular minimum and smallest positive singular values, admissible randomized sketch law predicate, normalized sketch Gram operator, and minimum Rayleigh constant. (5 declarations; Gower & Richtárik 2015; Woodruff 2014)
- *theorem, exact match* — Finite-support PMF expectation bridge, coercivity characterizations of minSingularValue and minPosSingularValue, and two-sided Rayleigh bounds 0 &lt; Λ_min(A, D) ≤ 1 for randomized sketch laws. (6 declarations; Gower & Richtárik 2015; Martinsson & Tropp 2020)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Gower & Richtárik 2015](https://doi.org/10.1137/15m1025487), *Randomized Iterative Methods for Linear Systems*; [Woodruff 2014](https://doi.org/10.1561/0400000060), *Sketching as a Tool for Numerical Linear Algebra*; [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*


