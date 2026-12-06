# Linear Algebra — AdditiveSchwarz – GaussianElimination

Area `PaperLib.NumericalAnalysis.LinearAlgebra` of DeepMind's PaperLib: 363 modules, 17,073 public theorems, 2,651 definitions. This file is part 1 of 6 (72 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdditiveSchwarz` | 58 | Abstract and Matrix Additive Schwarz Preconditioning |
| `AdditiveSubspaceCorrection/Basic` | 31 | Oswald Additive Subspace Correction, Splitting Preconditioners, and Weighted Nodal Riesz Maps |
| `AdditiveSubspaceCorrection/PreconditionedCG` | 18 | Dual-Riesz Residual Stopping Criteria and Preconditioned Conjugate Gradient Convergence |
| `Aggregation` | 42 | Aggregation-Based Algebraic Multigrid Coarsening |
| `AitkenSchwarz` | 57 | Restricted Additive and Multiplicative Schwarz Iterations and Aitken Acceleration |
| `AugmentedHouseholder` | 62 | Orthogonality Levels, Augmented Householder Representations, and Polar Perturbation |
| `AugmentedKrylov/ArnoldiProcess` | 3 | Constructive Arnoldi Process, Krylov Span Bridges, and FOM/GMRES Hessenberg Reductions |
| `AugmentedKrylov/ObliqueProjection` | 39 | Oblique Projectors and Abstract Petrov–Galerkin Projection |
| `AugmentedKrylov/SubspaceDecoupling` | 37 | Two-Space Augmented Petrov–Galerkin Decoupling and Extended Arnoldi Relation |
| `BalancedSchwarz` | 100 | Weighted, Deflated, and Balanced Two-Level Schwarz Preconditioners |
| `BandedInverseDecay` | 28 | Exponential Off-Diagonal Decay for Inverses of Stage-Banded Matrices |
| `BandedSylvester` | 49 | Banded Truncation, Periodic Corner Wrap-Around, and Woodbury-Decoupled Sylvester Solvers |
| `BenIsrael` | 28 | Ben-Israel–Cohen Newton–Schulz Iteration for the Moore–Penrose Pseudoinverse |
| `BernsteinDecay` | 59 | Bernstein-Ellipse Off-Diagonal Decay for Banded Matrix Functions and Closed-Form CARE |
| `Bidiagonal` | 85 | Bidiagonal Matrices, Golub–Kahan Tridiagonalization, and Relative Perturbation |
| `BidiagonalDecomposition/Basic` | 81 | Bidiagonal Minors, Total Nonnegativity, and Singularity-Free Bidiagonal Decomposition |
| `BidiagonalDecomposition/RationalIdentity` | 43 | Multivariate Rational-Function Identities and Matrix Entry Extension from Real Open Simplices |
| `BidiagonalFactorization` | 88 | Bidiagonal Factorizations, Iterated Products, and Normalized LDU Decompositions |
| `BlockBidiagonal` | 56 | One-Level and Two-Level Block Lower-Bidiagonal Inversion |
| `BlockCholesky` | 51 | Block-Tiled Left-Looking Cholesky Factorization |
| `BlockKaczmarz` | 47 | Regularized Block Kaczmarz Iteration and Accumulated-Error Theory |
| `BlockKrylov` | 99 | Block Krylov Subspaces, Block Arnoldi Decompositions, and Block FOM Projections |
| `BlockSVDCompression` | 64 | Block-Stacked SVD Compression and Subspace Pairing Symmetry |
| `BlockSketching` | 107 | Coordinate Block Partitions and Randomized Row-Block Sketch Ensembles |
| `BlockSplitting` | 89 | Block Matrix Splittings, Block Jacobi / Gauss–Seidel / SGS Preconditioners, and Two-Pass Identity |
| `BlockThomas` | 55 | Block-Tridiagonal Linear Systems and Block-Thomas Elimination |
| `BlockTridiagonal/InverseBlockRank` | 29 | Inverse Block Rank, Vertex-Separator Schur Bounds, and Generalized Nyström Recovery |
| `BlockTridiagonal/Sweeping` | 44 | Block-Tridiagonal Matrices, Sweeping Schur Complements, and the Block Thomas Solver |
| `BochnerMatrix` | 128 | Matrices over Inner Product Spaces, Thin SVD, and Pseudoinverse Cross Interpolation |
| `BrandSVDUpdate` | 14 | Brand's Incremental Singular Value Decomposition Update |
| `ButterflyFactorization` | 58 | Butterfly Matrix Factorization and Complementary Low-Rank Oscillatory Kernels |
| `ChebyshevInverse` | 67 | Chebyshev Matrix Inverse Approximation and Axelsson Spectral-Norm Bounds |
| `ChebyshevSmoother` | 41 | Polynomial Smoothers, Horner/Richardson Recursions, and Shifted Chebyshev Residuals |
| `CholeskyQR/Basic` | 22 | Randomized Cholesky QR and Distributed Block-Row Orthogonalization |
| `CirculantPreconditioner` | 84 | Optimal Frobenius Circulant Preconditioners |
| `ClusterTree` | 100 | Spatial Hypercubes, Abstract Cluster Trees, and Dyadic Bisection Trees |
| `CoarseFrobeniusSketch` | 9 | Coarse Frobenius-Norm Sketching Bounds for Two-Column Gaussian Sketches |
| `ColleagueMatrix` | 42 | Colleague Matrices and Chebyshev Polynomial Linearizations |
| `ColumnPermutedQR` | 49 | Column-Permuted QR Factorization and Adjacent-Swap Givens Reflections |
| `ColumnSamplingSVD` | 64 | Randomized Column-Sampling SVD and Drineas–Kannan–Mahoney Bounds |
| `CommutingSplitting` | 94 | Nonstationary Commuting Operator Splittings and Peaceman–Rachford ADI Calculus |
| `CompressedSparseCol` | 49 | Compressed Sparse Column (CSC), ELLPACK, and Compressed Diagonal (CDS) Storage |
| `CompressedSparseRow` | 84 | Rectangular Matrix Bandwidth, Structural Rank, and Compressed Sparse Row (CSR) Storage |
| `Conditioning` | 45 | Linear System Conditioning, Forward Sensitivity, and Rigal–Gaches Normwise Backward Error |
| `Conditioning/BauerFikeHouseholder` | 46 | Linear System Conditioning, Bauer–Fike Eigenvalue Perturbation, and Householder QR |
| `ConstrainedPseudoinverse/Basic` | 60 | Constrained Generalized Pseudoinverses |
| `ContinuousRangeFinder/CovarianceHelpers` | 24 | Gaussian Covariance Trace-Class API, Separable Concentration, and Schur-Complement Splitting |
| `ContinuousRangeFinder/TailBound` | 3 | Boullé–Townsend Continuous Randomized Range Finder Frobenius Tail Bounds |
| `CoupledSylvester` | 60 | Matrix Pencil Determinants, Coupled Sylvester Operators, and Field-of-Values Solvability |
| `CrossValidation` | 70 | Squared-Parameter Tikhonov Regularization, Tall SVDs, and Generalized Cross-Validation |
| `DampedStochastic` | 64 | Damped Stochastic Matrices, Stationary Distributions, and Truncated Power Series |
| `Deflation` | 75 | Deflation Projectors, Adapted Deflation Preconditioning, and ORAS |
| `DeimCur` | 49 | Deterministic DEIM Selection, Basis Invariance, and CUR Error Bounds |
| `DiagonalSparsity/Bandwidth` | 134 | Matrix Bandwidth, Clamped Bandwidth, Real Bandwidth, and $\varepsilon$-Bandwidth |
| `DiagonalSparsity/Diagonals` | 105 | Diagonal Sparsity Patterns, Banded and Toeplitz Matrices, Convolution, and Bit Propagation |
| `DiagonalSparsity/SparsityGraph` | 62 | Directed Matrix Sparsity Graphs, Geodesic Distance, and Probing Recovery |
| `EigenPerturbation/BauerFikeBrauerOstrowski` | 26 | Bauer–Fike Perturbation, Brauer Ovals, Ostrowski Discs, and Hoffman–Wielandt Bridge |
| `EigenPerturbation/PseudospectraKreiss` | 30 | Complex Matrix Pseudospectra, Numerical-Range Inclusion, and Kreiss Matrix Theorem |
| `EigenPerturbation/SpijkerArcLength` | 3 | Spijker's Arc-Length Lemma and Annular Circle-Integral Invariance |
| `EnergyOperatorNorm` | 46 | Energy-Induced Operator Norms and Energy-Symmetric Spectral Radius Theory |
| `ExactSchwarz` | 60 | Exact Additive Subspace-Correction Spectral Identity and Variational Constants |
| `ExpGammaBounds` | 7 | Elementary Exponential and Incomplete-Gamma Inequalities |
| `ExpTail` | 59 | Truncated Exponential Remainders and Matrix-Weighted Gram Tail Bounds |
| `FastDiagonalization` | 80 | Three-Dimensional Fast Diagonalization, Lexicographical Tensor Indexing, and Conditioning |
| `FastMultipole/Quadtree` | 122 | Planar Dyadic Quadtrees, Morton Z-Order Indexing, and Multiscale Interaction Lists |
| `FictitiousSpace` | 59 | Fictitious Space Preconditioning and Matrix Interaction Multiplicities |
| `FrobeniusSVD` | 63 | Two-Sided Orthogonal Projections, Range Orthonormalization, and Frobenius-Tail SVD Truncation |
| `GapBound` | 22 | Hermitian Eigenpair Gap Bounds and Automatic Orthogonality |
| `GaussianElimination/Basic` | 147 | Gaussian Elimination, Schur Complements, LU Factorization, and Growth Factor |
| `GaussianElimination/Conjectures` | 29 | Complete-Pivoting Growth Factor Conjectures and Small-Dimensional Bounds |
| `GaussianElimination/Pivoting` | 105 | Gaussian Elimination Pivoting Classes, Partial-Pivoting Sharpness, and Compact Attainment |
| `GaussianElimination/Wilkinson` | 19 | Hadamard's Inequality, Wilkinson's Complete-Pivoting Bound, and Real q-Pochhammer Bounds |

### Abstract and Matrix Additive Schwarz Preconditioning

`PaperLib.NumericalAnalysis.LinearAlgebra.AdditiveSchwarz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/AdditiveSchwarz.lean) · 58 public theorems · 6 definitions · 1,028 lines

Abstract energy-form and finite-dimensional matrix theory of additive Schwarz domain-decomposition preconditioners (Toselli–Widlund, Chapter 2): variational Schwarz projections (`Matrix.IsSchwarzProjection`, `Matrix.additiveSchwarzOp`), Lions' Lemma and stable-decomposition lower bounds, strengthened Cauchy–Schwarz and one- and two-level finite-coloring upper bounds, matrix operators (`Matrix.additiveSchwarzPrecondInv`, `Matrix.additiveSchwarzMatrix`, `Matrix.additiveSchwarzSymmMatrix`) with `B`-self-adjointness, spectral similarity, positive definiteness, condition number bounds (`κ₂(S_ad) ≤ C₀² (n_c + 1)`), and sharp `Fin 2` witnesses.

**Main declarations**

- **Abstract Schwarz (Part 1)**: `IsSchwarzProjection` (+ `energy_identity`, `symm`, `energy_self`, `energy_nonneg`, `energy_le_of_local_stability`), `additiveSchwarzOp` (+ `additiveSchwarzOp_symm`, `additiveSchwarzOp_energy`, `additiveSchwarzOp_energy_nonneg`), Lions' Lemma (`sq_energy_le_sum_mul_additiveSchwarzOp`), stable-decomposition lower bounds (`energy_le_of_stable_decomposition`, `inv_sq_mul_energy_le_additiveSchwarzOp`), strengthened Cauchy–Schwarz (`energy_sum_le_of_scs`, `additiveSchwarzOp_energy_le_of_scs`), and one- and two-level finite coloring (`energy_sum_le_of_coloring`, `additiveSchwarzOp_energy_le_of_coloring`, `additiveSchwarzOp_energy_le_of_twoLevel_coloring`, `additiveSchwarzOp_energy_le_of_twoLevel_coloring_exact`).
- **Matrix Schwarz & spectral conditioning (Part 2)**: `additiveSchwarzPrecondInv`, `additiveSchwarzMatrix`, `additiveSchwarzSymmMatrix`, symmetry/PSD/SPD results, `mul_additiveSchwarzMatrix_eq_transpose_mul`, `sqrt_mul_additiveSchwarzMatrix`, `conj_sqrt_additiveSchwarzMatrix`, `charpoly_additiveSchwarzMatrix_eq_symm`, `spectrum_additiveSchwarzMatrix_eq_symm`, `le_minEigenvalue_additiveSchwarzSymmMatrix`, `maxEigenvalue_additiveSchwarzSymmMatrix_le`, `spectralCond_additiveSchwarzSymmMatrix_le`, `eigenvalue_mem_Icc_additiveSchwarzMatrix`.
- **Abstract-to-matrix bridge & witnesses (Parts 3–4)**: `isSchwarzProjection_matrix`, `additiveSchwarzOp_matrix_eq_mulVec`, `posDef_galerkinLocalMatrix`, `inv_sq_mul_dotProduct_le_additiveSchwarzMatrix`, `dotProduct_additiveSchwarzMatrix_le_of_twoLevel_coloring`, `spectralCond_additiveSchwarzSymmMatrix_le_of_twoLevel_coloring`, `spectralCond_additiveSchwarzSymmMatrix_galerkin_le_of_twoLevel_coloring`, `exists_twoLevel_additiveSchwarz_witness_fin_two`, `exists_not_isSchwarzProjection_and_not_posDef_additiveSchwarz_fin_two`.

**Sources**: [Xu 1992](https://doi.org/10.1137/1034116), *Iterative Methods by Space Decomposition and Subspace Correction*; [Griebel & Oswald 1995](https://doi.org/10.1007/s002110050115), *On the abstract theory of additive and multiplicative Schwarz algorithms*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Axelsson 1994](https://doi.org/10.1017/cbo9780511624100), *Iterative Solution Methods*


### Oswald Additive Subspace Correction, Splitting Preconditioners, and Weighted Nodal Riesz Maps

`PaperLib.NumericalAnalysis.LinearAlgebra.AdditiveSubspaceCorrection.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/AdditiveSubspaceCorrection/Basic.lean) · 31 public theorems · 7 definitions · 922 lines

Flags: 1 formalization caveat

Hilbert-space additive subspace correction (Oswald's lemma), splitting preconditioners, and weighted nodal diagonal Riesz operators:

1. **Oswald additive subspace correction**: for bounded linear maps $E_i : U_i \to U$ with surjective sum and coercive symmetric Riesz maps $R_i : U_i' \xrightarrow{\sim} U_i$, $G = \sum_i E_i R_i E_i'$ is a topological isomorphism $U' \xrightarrow{\sim} U$ satisfying $(G^{-1} u)(u) = \inf_{\sum_i E_i u_i = u} \sum_i (R_i^{-1} u_i)(u_i)$ with unique minimizer $u_i = R_i (E_i' G^{-1} u)$, Rayleigh spectral sandwich, and sharpness counterexamples.
2. **Splitting preconditioners**: spectral equivalence preservation with constants $(\min_j \alpha_j) / c_2$ and $(\max_j \beta_j) / c_1$, plus two-component specialization.
3. **Weighted diagonal / nodal Riesz operator**: $\psi \mapsto \sum_k w_k^{-1} \psi(b_k) b_k$ with exact inverse energy $\sum_k w_k (b^{\mathrm{repr}}(u)_k)^2$.

**Main declarations**

- `InnerProductSpace.additiveSubspaceOp`, `InnerProductSpace.additiveSubspaceEquiv`, `InnerProductSpace.subspaceDecompInf`, `InnerProductSpace.subspaceDecomp_pythagorean`, `InnerProductSpace.isLeast_subspaceDecomp`, `InnerProductSpace.additiveSubspaceEquiv_symm_apply_eq_subspaceDecompInf`, `InnerProductSpace.existsUnique_subspaceDecomp_minimizer`, `InnerProductSpace.additiveSubspaceEquiv_spectral_sandwich`, `InnerProductSpace.additiveSubspace_partialSum_tendsto_atTop_nat`, `InnerProductSpace.exists_surjective_sum_union_range_ne_univ`.
- `InnerProductSpace.splittingPreconditioner_bounds`, `InnerProductSpace.splittingPreconditioner_two_bounds`.
- `InnerProductSpace.weightedNodalRiesz`, `InnerProductSpace.weightedNodalRieszInv`, `InnerProductSpace.weightedNodalRieszEquiv`, `InnerProductSpace.weightedNodalRieszEquiv_symm_apply_self`, `InnerProductSpace.exists_weightedNodalRiesz_fin_two`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Xu 1992](https://doi.org/10.1137/1034116), *Iterative Methods by Space Decomposition and Subspace Correction*


### Dual-Riesz Residual Stopping Criteria and Preconditioned Conjugate Gradient Convergence

`PaperLib.NumericalAnalysis.LinearAlgebra.AdditiveSubspaceCorrection.PreconditionedCG` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/AdditiveSubspaceCorrection/PreconditionedCG.lean) · 18 public theorems · 2 definitions · 677 lines

Computable dual-Riesz preconditioned residual stopping criteria, inexact-solver quasi-optimality, and split-preconditioned Conjugate Gradient (PCG) Chebyshev convergence:

1. **Dual Riesz norm & preconditioned residual stopping criterion**: $r(K r) = (A e)(K A e)$, dual supremum $\sup_{v \ne 0} g(v)^2 / (K^{-1} v)(v) = g(K g)$, two-sided error-residual equivalence $L^{-1} r(K r) \le (A e)(e) \le \mu^{-1} r(K r)$, and inexact-solver quasi-optimality.
2. **Preconditioned Conjugate Gradient and sharp Chebyshev convergence**: $\|e_k\|_A \le \frac{2 q^k}{1 + q^{2k}} \|e_0\|_A \le 2 q^k \|e_0\|_A$ via $K^{1/2} A K^{1/2}$, plus explicit $2 \times 2$ counterexamples refuting $(2 \kappa^k)/(1 + \kappa^{2k})$ and proving exact sharpness at $k = 1$.

**Main declarations**

- `InnerProductSpace.precondResidual_eq_apply_error`, `InnerProductSpace.dualRieszNorm_sq_eq_sSup`, `InnerProductSpace.precondResidual_energy_equiv`, `InnerProductSpace.stoppingCriterion_residual_error_equiv`, `InnerProductSpace.quasiOptimality_of_algebraicError_le_half`.
- `Matrix.pcgPrecondMatrix`, `Matrix.pcgIterate`, `Matrix.energyNorm_cgIterate_sub_le_chebyshev_sharp`, `Matrix.eigenvalues_pcgPrecondMatrix_mem_Icc`, `Matrix.energyNorm_pcgIterate_sub_le_chebyshev_sharp`, `Matrix.energyNorm_pcgIterate_sub_le_chebyshev`, `Matrix.exists_pcg_erratum_counterexample_fin_two`, `Matrix.exists_pcg_erratum_counterexample_two_one`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Liesen & Strakos 2012](https://doi.org/10.1093/acprof:oso/9780199655410.001.0001), *Krylov Subspace Methods: Principles and Analysis*; [Xu 1992](https://doi.org/10.1137/1034116), *Iterative Methods by Space Decomposition and Subspace Correction*; [Vuik, Segal & Meijerink 1999](https://doi.org/10.1006/jcph.1999.6255), *An Efficient Preconditioned CG Method for the Solution of a Class of Layered Problems with Extreme Contrasts in the Coefficients*


### Aggregation-Based Algebraic Multigrid Coarsening

`PaperLib.NumericalAnalysis.LinearAlgebra.Aggregation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Aggregation.lean) · 42 public theorems · 7 definitions · 807 lines

Piecewise-constant unsmoothed-aggregation algebraic multigrid (AMG) coarsening (Notay 2010), built directly on `Matrix.amgCoarseMatrix`, `Matrix.amgCoarseCorrection`, `Matrix.amgErrorPropagation`, and `Matrix.energyQuad`:

1. **Aggregation prolongation and aggregate families**:
- Piecewise-constant Boolean prolongation matrix `Matrix.aggProlongation G` with entry `(aggProlongation G) i j = if i ∈ G j then 1 else 0`, together with general prolongation and restriction action formulas `aggProlongation_mulVec` and `aggProlongation_transpose_mulVec`.
- Pairwise-disjoint aggregate families (`Matrix.IsAggregateFamily`) and full aggregate partitions (`Matrix.IsAggregatePartition`), with `_def` and `_iff` characterizations.
2. **Row sparsity, constant preservation, Gram matrix, and column rank**:
- Under `IsAggregateFamily G`, every fine row of `aggProlongation G` has at most one nonzero entry (`card_filter_aggProlongation_ne_zero_le_one`), `aggProlongation_mulVec_of_mem` / `aggProlongation_mulVec_of_forall_notMem` evaluate `P *ᵥ u` directly, and row sums are `1` on aggregated indices and `0` on unaggregated indices.
- Under `IsAggregatePartition G`, every fine index belongs to a unique aggregate, every row sum is `1` (`aggProlongation_mulVec_const_one`), and `aggProlongation G` preserves every constant vector (`aggProlongation_mulVec_const`).
- Diagonal Gram matrix `transpose_mul_aggProlongation` (`(aggProlongation G)ᵀ * aggProlongation G = Matrix.diagonal (fun j ↦ ((G j).card : R))`) and unconditional semiring injectivity `IsAggregateFamily.aggProlongation_mulVec_injective` whenever every aggregate is nonempty.
3. **Exact direct Galerkin coarse-grid matrix, inheritance, and accretive invertibility**:
- Exact entrywise block-sum formula `amgCoarseMatrix_aggProlongation_apply`: `amgCoarseMatrix (aggProlongation G)ᵀ A (aggProlongation G) i j = ∑ k ∈ G i, ∑ l ∈ G j, A k l`.
- Conservation of total matrix entry sum under `IsAggregatePartition G` (`sum_amgCoarseMatrix_aggProlongation`).
- Quadratic form identity (`dotProduct_amgCoarseMatrix_aggProlongation_mulVec`), symmetry inheritance (`isSymm_amgCoarseMatrix_aggProlongation`), positive-definite inheritance (`posDef_amgCoarseMatrix_aggProlongation`), real coercivity inheritance (`IsAggregateFamily.coercive_amgCoarseMatrix_aggProlongation`), non-symmetric strictly accretive coarse-grid invertibility (`IsAggregateFamily.isUnit_amgCoarseMatrix_aggProlongation_of_pos`), and coarse-space annihilation and projection idempotence (`IsAggregateFamily.amgErrorPropagation_aggProlongation_mul_prolongation`, `IsAggregateFamily.amgErrorPropagation_aggProlongation_mul_self`).
4. **Concrete `Fin 4 → Fin 2` witnesses and sharpness**:
- Partitioning aggregates (`exists_isAggregatePartition_fin_four`), unaggregated fine variable with zero row (`exists_isAggregateFamily_unaggregated_fin_four`), non-symmetric strictly accretive fine matrix yielding a non-symmetric invertible coarse matrix (`exists_nonSymm_accretive_amgCoarseMatrix_fin_four`), and negative sharpness witnesses for overlapping aggregates and empty aggregates (`exists_not_isAggregateFamily_fin_four`, `exists_isAggregateFamily_not_injective_fin_four`).

**Main declarations**

- `Matrix.aggProlongation`, `Matrix.aggProlongation_def`, `Matrix.aggProlongation_apply`, `Matrix.aggProlongation_apply_of_mem`, `Matrix.aggProlongation_apply_of_not_mem`, `Matrix.aggProlongation_mulVec`, `Matrix.aggProlongation_transpose_mulVec`.
- `Matrix.IsAggregateFamily`, `Matrix.isAggregateFamily_def`, `Matrix.isAggregateFamily_iff`, `Matrix.IsAggregatePartition`, `Matrix.isAggregatePartition_def`, `Matrix.isAggregatePartition_iff`.
- `Matrix.IsAggregateFamily.card_filter_aggProlongation_ne_zero_le_one`, `Matrix.IsAggregateFamily.aggProlongation_mulVec_of_mem`, `Matrix.IsAggregateFamily.aggProlongation_mulVec_of_forall_notMem`, `Matrix.IsAggregateFamily.rowSum_aggProlongation_of_mem`, `Matrix.IsAggregateFamily.rowSum_aggProlongation_of_forall_notMem`, `Matrix.IsAggregatePartition.existsUnique_mem`, `Matrix.IsAggregatePartition.aggProlongation_mulVec_const_one`, `Matrix.IsAggregatePartition.aggProlongation_mulVec_const`.
- `Matrix.IsAggregateFamily.transpose_mul_aggProlongation`, `Matrix.IsAggregateFamily.aggProlongation_mulVec_injective`.
- `Matrix.amgCoarseMatrix_aggProlongation_apply`, `Matrix.IsAggregatePartition.sum_amgCoarseMatrix_aggProlongation`, `Matrix.dotProduct_amgCoarseMatrix_aggProlongation_mulVec`, `Matrix.energyQuad_amgCoarseMatrix_aggProlongation`, `Matrix.isSymm_amgCoarseMatrix_aggProlongation`, `Matrix.posDef_amgCoarseMatrix_aggProlongation`, `Matrix.IsAggregateFamily.posDef_amgCoarseMatrix_aggProlongation`, `Matrix.IsAggregateFamily.coercive_amgCoarseMatrix_aggProlongation`, `Matrix.IsAggregateFamily.dotProduct_amgCoarseMatrix_aggProlongation_pos`, `Matrix.IsAggregateFamily.isUnit_amgCoarseMatrix_aggProlongation_of_pos`, `Matrix.IsAggregateFamily.amgErrorPropagation_aggProlongation_mul_prolongation`, `Matrix.IsAggregateFamily.amgErrorPropagation_aggProlongation_mul_self`.
- `Matrix.exists_isAggregatePartition_fin_four`, `Matrix.exists_isAggregateFamily_unaggregated_fin_four`, `Matrix.exists_nonSymm_accretive_amgCoarseMatrix_fin_four`, `Matrix.exists_not_isAggregateFamily_fin_four`, `Matrix.exists_isAggregateFamily_not_injective_fin_four`.

**Sources**: [Notay 2012](https://doi.org/10.1137/110835347), *Aggregation-Based Algebraic Multigrid for Convection-Diffusion Equations*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Axelsson 1994](https://doi.org/10.1017/cbo9780511624100), *Iterative Solution Methods*


### Restricted Additive and Multiplicative Schwarz Iterations and Aitken Acceleration

`PaperLib.NumericalAnalysis.LinearAlgebra.AitkenSchwarz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/AitkenSchwarz.lean) · 57 public theorems · 12 definitions · 1,052 lines

Finite-dimensional matrix algebra for non-overlapping and overlapping restricted additive Schwarz (RAS) and two-subdomain restricted multiplicative Schwarz (RMS) iterations, pure linear error propagation, exact one-step Aitken acceleration of convergent or divergent stationary iterations, and lower-bidiagonal block multi-step systems with forward-substitution Duhamel inverses. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Matrix.aitkenAccel`: one-step Aitken linear acceleration `(1 - P)⁻¹ *ᵥ (x₁ - P *ᵥ x₀)`.
- `Matrix.indexRestrict`, `Matrix.pouRestrict`, `Matrix.coordProj`: index restriction, partition-of-unity restriction, and coordinate projection matrices.
- `Matrix.subdomainMatrix`, `Matrix.couplingMatrix`: local subdomain and external-coupling blocks.
- `Matrix.rasSubdomainOp`, `Matrix.rasErrorOp`, `Matrix.rasStep`: RAS subdomain and global iteration operators.
- `Matrix.rmsErrorOp`, `Matrix.rmsStep`: two-subdomain RMS error operator and iteration step.
- `Matrix.blockLowerBidiag`: `(m + 1) × (m + 1)` lower-bidiagonal multi-step block matrix.

**Main results**

- **Aitken acceleration & pure linear error law**: `Matrix.affineStep_iterate_sub_fixed`, `Matrix.aitkenAccel_eq_fixed`, `Matrix.aitkenAccel_iterate_eq_fixed`.
- **Two-subdomain RAS/RMS theory**: `Matrix.rasStep_fixed`, `Matrix.rasStep_sub_fixed`, `Matrix.rasSubdomainOp_sq_eq_zero`, `Matrix.rmsErrorOp_eq_add_mul`, `Matrix.rasErrorOp_sq_eq_add`, `Matrix.rmsErrorOp_pow_succ`, `Matrix.rmsStep_fixed`, `Matrix.rmsStep_sub_fixed`, `Matrix.rasErrorOp_eigenvalue_sq_rmsErrorOp`, `Matrix.rmsErrorOp_eigenvalue_of_mul`, `Matrix.rasErrorOp_eigenvalue_of_sq_mul`.
- **Block lower-bidiagonal multi-step systems**: `Matrix.blockLowerBidiag_mulVec_zero`, `Matrix.blockLowerBidiag_mulVec_succ`, `Matrix.det_blockLowerBidiag`, `Matrix.isUnit_blockLowerBidiag_iff`, `Matrix.blockLowerBidiag_duhamel`.
- **Divergent iteration example**: `Matrix.exists_aitkenAccel_divergent_fin_two`.

**Sources**: [Cai & Sarkis 1999](https://doi.org/10.1137/s106482759732678x), *A Restricted Additive Schwarz Preconditioner for General Sparse Linear Systems*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*


### Orthogonality Levels, Augmented Householder Representations, and Polar Perturbation

`PaperLib.NumericalAnalysis.LinearAlgebra.AugmentedHouseholder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/AugmentedHouseholder.lean) · 62 public theorems · 11 definitions · 1,493 lines

Reusable backward-error tools for orthogonalization and least-squares inside `namespace Matrix`:

1. **Strictly upper triangular part (`Matrix.strictUpperPart`)**: extraction, algebraic/submatrix APIs, unitriangular invertibility of `1 + strictUpperPart A`, and symmetric unit-diagonal splitting `G = 1 + strictUpperPart G + (strictUpperPart G)ᵀ`.
2. **Orthogonality level (`Matrix.orthogonalityLevel`) and Barlow (2013) bounds**: Euclidean norm `‖strictUpperPart (Qᵀ * Q)‖`, prefix/tail monotonicity, orthonormality iff zero, inner-product bounds, and singular-value / Gram-inverse bounds for `orthogonalityLevel Q < 1 / 2`.
3. **Björck–Paige (1992) / Paige (2009) augmented Householder WY representation**: reflectors `Matrix.augHouseholder`, leading products `Matrix.augHouseholderProd`, `Matrix.paigeOrthMatrix`, `Matrix.augHouseholderProd_eq_fromBlocks`, Paige's norm bounds, and QR embedding.
4. **Polar-factor perturbation theorems** and concrete `Fin 2` witnesses.

**Main declarations**

- `Matrix.strictUpperPart`, `Matrix.isUpperUnitriangular_one_add_strictUpperPart`, `Matrix.isUnit_one_add_strictUpperPart`, `Matrix.eq_one_add_strictUpperPart_add_transpose`.
- `Matrix.orthogonalityLevel`, `Matrix.l2_opNorm_submatrix_castLE_le`, `Matrix.l2_opNorm_submatrix_castLE_sq_le`, `Matrix.l2_opNorm_le_sqrt_card_mul_max_col`, `Matrix.orthogonalityLevel_submatrix_castLE_le`, `Matrix.orthogonalityLevel_eq_submatrix_castLE_of_orthonormal_tail`, `Matrix.orthogonalityLevel_eq_zero_iff`, `Matrix.abs_dotProduct_col_le_orthogonalityLevel`, `Matrix.norm_prefix_transpose_mulVec_col_le_orthogonalityLevel`, `Matrix.norm_transpose_mulVec_col_last_sub_single_le`, `Matrix.orthogonalityLevel_le_card_mul_of_abs_dotProduct_col_le`, `Matrix.l2_opNorm_le_sqrt_one_add_two_mul_orthogonalityLevel`, `Matrix.l2_opNorm_le_one_add_orthogonalityLevel`, `Matrix.singularValues_le_one_add_orthogonalityLevel`, `Matrix.sqrt_one_sub_two_mul_orthogonalityLevel_mul_le_norm`, `Matrix.sqrt_one_sub_two_mul_orthogonalityLevel_le_singularValues`, `Matrix.isUnit_gram_of_orthogonalityLevel_lt_half`, `Matrix.l2_opNorm_gram_inv_le_of_orthogonalityLevel_lt_half`, `Matrix.norm_le_inv_sqrt_mul_norm_toEuclideanLin`.
- `Matrix.augHouseholderVec`, `Matrix.augHouseholder`, `Matrix.augHouseholderProd`, `Matrix.paigeOrthMatrix`, `Matrix.augHouseholderProd_eq_fromBlocks`, `Matrix.l2_opNorm_paigeOrthMatrix_le_one`, `Matrix.paigeOrthMatrix_mulVec_single_zero`, `Matrix.div_orthogonalityLevel_le_l2_opNorm_paigeOrthMatrix`, `Matrix.l2_opNorm_paigeOrthMatrix_le_two_mul_orthogonalityLevel`, `Matrix.augHouseholderProd_mulVec_inl_zero_of_orthonormal`, `Matrix.augHouseholderProd_mul_fromRows_eq_of_orthonormal`.
- `Matrix.exists_isOrthonormalCols_polar_of_orthogonal_blocks`, `Matrix.exists_orthogonal_sub_le_of_orthogonalityLevel_lt_half`, `Matrix.augHouseholderWitnessFinTwo`, `Matrix.exists_augHouseholder_witness_fin_two`.

**Sources**: [Paige, Rozložník & Strakoš 2006](https://doi.org/10.1137/050630416), *Modified Gram-Schmidt (MGS), Least Squares, and Backward Stability of MGS-GMRES*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*


### Constructive Arnoldi Process, Krylov Span Bridges, and FOM/GMRES Hessenberg Reductions

`PaperLib.NumericalAnalysis.LinearAlgebra.AugmentedKrylov.ArnoldiProcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/AugmentedKrylov/ArnoldiProcess.lean) · 3 public theorems · 4 definitions · 1,043 lines

Constructive Gram--Schmidt Arnoldi orthogonalization (`Matrix.arnoldiBasisVec`, `Matrix.arnoldiRawVec`, `Matrix.arnoldiMatrix`, `Matrix.arnoldiHessenberg`) inside `namespace Matrix`, together with Krylov column-span and Galerkin bridges for `Matrix.IsRectArnoldi`, breakdown-free Arnoldi existence up to `Matrix.krylovBreakdownIdx`, happy-breakdown invariant-subspace termination (`h_sub = 0`, `q_next = 0`), and exact FOM and GMRES Hessenberg reductions.

**Main declarations**

- `Matrix.IsRectArnoldi.conjTranspose_firstCols_mul_mul`, `Matrix.IsRectArnoldi.krylovSubspace_le_range_firstCols`, `Matrix.IsRectArnoldi.range_firstCols_eq_krylovSubspace_of_le`: Galerkin compression and Krylov span bridges for rectangular Arnoldi decompositions.
- `Matrix.arnoldiBasisVec`, `Matrix.arnoldiRawVec`, `Matrix.arnoldiMatrix`, `Matrix.arnoldiHessenberg`, `Matrix.arnoldiBasisVec_col_zero`, `Matrix.arnoldiBasisVec_orthonormal_of_le_krylovBreakdownIdx`, `Matrix.isRectArnoldi_arnoldiMatrix`, `Matrix.range_arnoldiMatrix_firstCols_eq_krylovSubspace`, `Matrix.isArnoldiDecomp_arnoldiMatrix_breakdown`: constructive Gram--Schmidt Arnoldi process, orthonormal Krylov basis generation, rectangular Arnoldi correctness before breakdown, and happy-breakdown termination at `Matrix.krylovBreakdownIdx`.
- `Matrix.IsRectArnoldi.conjTranspose_firstCols_linearResidual_eq`, `Matrix.IsRectArnoldi.fom_eq_iff`, `Matrix.IsRectArnoldi.fom_eq_inv_of_isUnit`, `Matrix.IsRectArnoldi.gmresIterate_eq_of_range_eq`: FOM Galerkin orthogonality and GMRES iterate identification via Hessenberg reductions.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Arnoldi 1951](https://doi.org/10.1090/qam/42792), *The principle of minimized iterations in the solution of the matrix eigenvalue problem*; [Saad & Schultz 1986](https://doi.org/10.1137/0907058), *GMRES: A Generalized Minimal Residual Algorithm for Solving Nonsymmetric Linear Systems*


### Oblique Projectors and Abstract Petrov–Galerkin Projection

`PaperLib.NumericalAnalysis.LinearAlgebra.AugmentedKrylov.ObliqueProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/AugmentedKrylov/ObliqueProjection.lean) · 39 public theorems · 2 definitions · 742 lines

General algebraic oblique projectors $P_{V, W} = V (W^* V)^{-1} W^*$ over commutative star rings, Euclidean adjoint, range, kernel, complementarity, and orthogonal-projection specializations over `RCLike` fields, coordinate-free and matrix Petrov–Galerkin linear system solutions, and the abstract projected-versus-unprojected equivalence relating `Q * A` against `W` to `A` against `W.map Qᴴ.toEuclideanLin`.

**Main declarations**

- `Matrix.obliqueProjMat`, `Matrix.obliqueProjMat_def`, `Matrix.obliqueProjMat_zero_left`, `Matrix.obliqueProjMat_zero_right`, `Matrix.obliqueProjMat_one`, `Matrix.conjTranspose_obliqueProjMat`, `Matrix.obliqueProjMat_eq_mul_conjTranspose_of_isBiorthogonalPair`, `Matrix.obliqueProjMat_eq_mul_conjTranspose_of_isUnitaryCols`, `Matrix.obliqueProjMat_mul_left`, `Matrix.conjTranspose_mul_obliqueProjMat`, `Matrix.obliqueProjMat_mul_self`, `Matrix.one_sub_obliqueProjMat_mul_self`, `Matrix.one_sub_obliqueProjMat_mul_left`, `Matrix.conjTranspose_mul_one_sub_obliqueProjMat`, `Matrix.obliqueProjMat_mul_one_sub`, `Matrix.one_sub_obliqueProjMat_mul`.
- `Matrix.toEuclideanLin_obliqueProjMat_adjoint`, `Matrix.toEuclideanLin_one_sub_obliqueProjMat_adjoint`, `Matrix.range_toEuclideanLin_obliqueProjMat`, `Matrix.ker_toEuclideanLin_obliqueProjMat`, `Matrix.isCompl_range_orthogonal_of_isUnit`, `Matrix.toEuclideanLin_obliqueProjMat_eq_starProjection`.
- `Matrix.IsPetrovGalerkinSol`, `Matrix.isPetrovGalerkinSol_def`, `Matrix.isPetrovGalerkinSol_iff`, `Matrix.isPetrovGalerkinSol_iff_forall_inner_eq_zero`, `Matrix.isPetrovGalerkinSol_iff_linearResidual`, `Matrix.isPetrovGalerkinSol_range_iff`, `Matrix.isPetrovGalerkinSol_range_iff_mulVec`, `Matrix.isPetrovGalerkinSol_mul_iff_map_conjTranspose_of_init`, `Matrix.isPetrovGalerkinSol_mul_iff_map_conjTranspose`, `Matrix.isPetrovGalerkinSol_mul_sub_iff_map_conjTranspose`, `Matrix.isPetrovGalerkinSol_iff_eq_inv_of_isUnit`, `Matrix.isPetrovGalerkinSol_eq_inv_of_isUnit`, `Matrix.existsUnique_isPetrovGalerkinSol_of_isUnit`, `Matrix.isPetrovGalerkinSol_mul_iff_eq_inv_of_isUnit`, `Matrix.isPetrovGalerkinSol_mul_eq_inv_of_isUnit`, `Matrix.existsUnique_isPetrovGalerkinSol_mul_of_isUnit`.
- `Matrix.exists_obliqueProjMat_witness_fin_two`, `Matrix.exists_not_isUnit_obliqueProjMat_fin_two`, `Matrix.exists_isPetrovGalerkinSol_proj_unproj_witness_fin_two`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Afriat 1957](https://doi.org/10.1017/s0305004100032916), *Orthogonal and oblique projectors and the characteristics of pairs of vector spaces*; [Stewart 2011](https://doi.org/10.1137/100792093), *On the Numerical Analysis of Oblique Projectors*; [Gross & Trenkler 2000](https://doi.org/10.1137/s0895479897320277), *Nonsingularity of the Difference of Two Oblique Projectors*


### Two-Space Augmented Petrov–Galerkin Decoupling and Extended Arnoldi Relation

`PaperLib.NumericalAnalysis.LinearAlgebra.AugmentedKrylov.SubspaceDecoupling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/AugmentedKrylov/SubspaceDecoupling.lean) · 37 public theorems · 10 definitions · 796 lines

Reusable matrix and Euclidean framework for two-space augmented and deflated Petrov–Galerkin linear solvers over finite index sets `I`, `J`, and `K`:

1. **Block LU elimination and Schur complement**: coupled `(K ⊕ J) × (K ⊕ J)` Petrov–Galerkin block matrix `Matrix.coupledPetrovGalerkinMat`, decoupling matrix `Matrix.augDecouplingMat`, oblique deflation projector `Matrix.augDeflationProj`, deflated operator `Matrix.augDeflatedMat`, Schur complement `Matrix.augSchurMat`, unit lower-block-triangular Gauss factor `Matrix.augBlockElimMat`, exact block LU factorization, and invertibility equivalence.
2. **Coupled-versus-decoupled Petrov–Galerkin equivalences**: projected initial residual `Matrix.augProjResidual`, initial shift `Matrix.augInitGuess`, step-two correction `Matrix.augStepTwoCorr`, full augmented iterate `Matrix.augFullIterate`, exact residual identities, equivalences between the coupled Petrov–Galerkin problem on `range U ⊔ range V` against `range Utilde ⊔ range Vtilde`, the Schur-complement system, the projected step-one problem, and the unprojected step-one problem, and unique solvability when `Utildeᴴ * A * U` and `Matrix.augSchurMat` are units.
3. **Extended projected Arnoldi relation**: the extended Arnoldi identity `A * V = (A * U) * B + Vext * Hbar` and residual update for rectangular Arnoldi decompositions of `Matrix.augDeflatedMat`.

**Main definitions**

- `Matrix.coupledPetrovGalerkinMat`: coupled `(K ⊕ J) × (K ⊕ J)` Petrov–Galerkin block matrix.
- `Matrix.augDecouplingMat`: augmentation decoupling matrix `(Utildeᴴ * A * U)⁻¹ * (Utildeᴴ * A * V)`.
- `Matrix.augDeflationProj`: oblique deflation projector `obliqueProjMat (A * U) Utilde`.
- `Matrix.augDeflatedMat`: deflated operator `(1 - augDeflationProj A U Utilde) * A`.
- `Matrix.augSchurMat`: Schur complement `Vtildeᴴ * augDeflatedMat A U Utilde * V`.
- `Matrix.augBlockElimMat`: unit lower-block-triangular elimination matrix.
- `Matrix.augProjResidual`: projected residual `(1 - augDeflationProj A U Utilde) * r₀`.
- `Matrix.augInitGuess`: pre-projected initial guess `x₀ + U * (Utildeᴴ * A * U)⁻¹ * Utildeᴴ * r₀`.
- `Matrix.augStepTwoCorr`: step-two augmentation correction `(Utildeᴴ * A * U)⁻¹ * Utildeᴴ * r₀ - augDecouplingMat A U Utilde V * y`.
- `Matrix.augFullIterate`: full augmented iterate `x₀ + U * z(y) + V * y`.

**Main results**

- `Matrix.augBlockElimMat_mul_coupledPetrovGalerkinMat`, `Matrix.isUnit_coupledPetrovGalerkinMat_iff`: block LU factorization and invertibility equivalence between `Matrix.coupledPetrovGalerkinMat` and `Matrix.augSchurMat`.
- `Matrix.augFullIterate_eq_augInitGuess_add`, `Matrix.linearResidual_augInitGuess`, `Matrix.linearResidual_augFullIterate`: affine-shift and linear-residual identities.
- `Matrix.isPetrovGalerkinSol_sup_iff_coupled`, `Matrix.isPetrovGalerkinSol_sup_iff_decoupled`, `Matrix.isPetrovGalerkinSol_sup_iff_projected`, `Matrix.isPetrovGalerkinSol_sup_iff_unprojected`, `Matrix.isPetrovGalerkinSol_sup_iff_unprojected_add`, `Matrix.existsUnique_isPetrovGalerkinSol_sup_of_isUnit`: coupled, Schur-decoupled, projected, and unprojected Petrov–Galerkin equivalences and unique solvability.
- `Matrix.IsRectArnoldi.aug_mul_firstCols_eq`, `Matrix.IsRectArnoldi.linearResidual_augFullIterate_eq_of_isRectArnoldi`: extended projected Arnoldi relation and residual update.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Liesen & Strakos 2012](https://doi.org/10.1093/acprof:oso/9780199655410.001.0001), *Krylov Subspace Methods: Principles and Analysis*; [Parks, de Sturler, Mackey et al. 2006](https://doi.org/10.1137/040607277), *Recycling Krylov Subspaces for Sequences of Linear Systems*; [Stewart 2011](https://doi.org/10.1137/100792093), *On the Numerical Analysis of Oblique Projectors*


### Weighted, Deflated, and Balanced Two-Level Schwarz Preconditioners

`PaperLib.NumericalAnalysis.LinearAlgebra.BalancedSchwarz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/BalancedSchwarz.lean) · 100 public theorems · 14 definitions · 1,426 lines

Theory of weighted one-level additive Schwarz operators, algebraic partitions of unity, Nicolaides coarse spaces, deflated and Mandel balanced two-level Schwarz preconditioners, preconditioned damped Richardson energy contraction with optimal minimax damping, and symmetric congruence pre-scaling with energy-norm isometry under standard Lean axioms:

1. **Weighted one-level Schwarz & partitions of unity**: `Matrix.weightedAdditiveSchwarzPrecondInv` (recovering `Matrix.additiveSchwarzPrecondInv` at `D_i = 1`), `Matrix.IsAlgebraicPartitionOfUnity`, `Matrix.nicolaidesCoarseRestriction`, constant reproduction, scalar-weight symmetry/PSD/SPD, and `Fin 2` Galerkin non-symmetry, positive, and negative witnesses.
2. **Deflated & balanced two-level Schwarz**: `Matrix.galerkinCoarseInv` (`F`, bridging to `Matrix.amgCoarseCorrection`), `Matrix.coarseDeflationProj` (`G`, bridging `Gᵀ` to `Matrix.amgErrorPropagation`), `Matrix.twoLevelAdditiveSchwarzInv`, `Matrix.twoLevelDeflatedSchwarzInv`, and `Matrix.balancedSchwarzPrecondInv` (`Gᵀ M₁ G + F`), oblique projector identities, `A`-orthogonal splitting, quadratic decoupling, positivity, coarse unit eigenvalue, `ker(R₀ A)` invariance, and fine-scaling Rayleigh-ratio invariance.
3. **Preconditioned damped Richardson & congruence pre-scaling**: `Matrix.precondRichardsonStep`, `Matrix.precondRichardsonFactor`, `Matrix.optimalRichardsonDamping`, `Matrix.energyNorm` contraction, unique minimax optimal damping, congruence `PosDef`/system/energy equivalence, and Jacobi diagonal normalization `Matrix.diagPreScale`.

**Main declarations**

- `Matrix.weightedAdditiveSchwarzPrecondInv`, `Matrix.IsAlgebraicPartitionOfUnity`, `Matrix.nicolaidesCoarseRestriction`, `Matrix.IsAlgebraicPartitionOfUnity.nicolaidesCoarseRestriction_transpose_mulVec_one`, `Matrix.weightedAdditiveSchwarzPrecondInv_smul_one_weight`, `Matrix.isSymm_weightedAdditiveSchwarzPrecondInv_scalar`, `Matrix.posSemidef_weightedAdditiveSchwarzPrecondInv_scalar`, `Matrix.posDef_weightedAdditiveSchwarzPrecondInv_scalar`, `Matrix.exists_isAlgebraicPartitionOfUnity_not_isSymm_weightedAdditiveSchwarz_fin_two`, `Matrix.exists_isAlgebraicPartitionOfUnity_posDef_scalar_fin_two`, `Matrix.exists_not_isAlgebraicPartitionOfUnity_fin_two`.
- `Matrix.galerkinCoarseInv`, `Matrix.coarseDeflationProj`, `Matrix.twoLevelAdditiveSchwarzInv`, `Matrix.twoLevelDeflatedSchwarzInv`, `Matrix.balancedSchwarzPrecondInv`, `Matrix.galerkinCoarseInv_eq_amgCoarseCorrection`, `Matrix.coarseDeflationProj_transpose_eq_amgErrorPropagation`, `Matrix.isSymm_galerkinCoarseInv`, `Matrix.posSemidef_galerkinCoarseInv`, `Matrix.galerkinCoarseInv_mul_self`, `Matrix.coarseDeflationProj_mul_self`, `Matrix.coarseDeflationProj_transpose_mul_self`, `Matrix.restriction_mul_coarseDeflationProj`, `Matrix.coarseDeflationProj_transpose_mul_restriction_transpose`, `Matrix.coarseDeflationProj_mul_eq_mul_transpose`, `Matrix.coarseDeflationProj_mul_mul_restriction_transpose`, `Matrix.balancedSchwarz_orthogonal_splitting`, `Matrix.dotProduct_balancedSchwarzPrecondInv_mulVec`, `Matrix.isSymm_balancedSchwarzPrecondInv`, `Matrix.posSemidef_balancedSchwarzPrecondInv`, `Matrix.posDef_balancedSchwarzPrecondInv_of_ker`, `Matrix.posDef_balancedSchwarzPrecondInv`, `Matrix.balancedSchwarzPrecondInv_mul_mulVec_restriction_transpose`, `Matrix.balancedSchwarzPrecondInv_mul_mulVec_of_mem_ker`, `Matrix.precondRayleighQuotient`, `Matrix.balancedSchwarzPrecondInv_smul_rayleigh_bounds`, `Matrix.balancedSchwarzPrecondInv_smul_rayleigh_extremes_and_ratio`.
- `Matrix.precondRichardsonStep`, `Matrix.precondRichardsonFactor`, `Matrix.optimalRichardsonDamping`, `Matrix.dotProduct_precondRichardson_step_le`, `Matrix.energyNorm_pow_precondRichardson_le`, `Matrix.energyNorm_pow_precondRichardson_toEuclideanLin_le`, `Matrix.energyNorm_iterate_precondRichardsonStep_le`, `Matrix.precondRichardsonFactor_lt_one_iff`, `Matrix.precondRichardsonFactor_optimalRichardsonDamping`, `Matrix.precondRichardsonFactor_optimalRichardsonDamping_eq_cond`, `Matrix.optimalRichardsonDamping_le_precondRichardsonFactor`, `Matrix.precondRichardsonFactor_eq_optimal_iff`.
- `Matrix.posDef_transpose_mul_mul_iff`, `Matrix.congruence_mulVec_inv_eq_iff`, `Matrix.dotProduct_congruence_inv_sub`, `Matrix.energyNorm_congruence_inv_sub`, `Matrix.energyNorm_congruence_toEuclideanLin_sub`, `Matrix.diagPreScale`, `Matrix.isUnit_diagPreScale`, `Matrix.posDef_diagPreScale_congr`, `Matrix.diagPreScale_mul_apply_same`, `Matrix.diagPreScale_congr_apply_same`, `Matrix.exists_balancedSchwarz_richardson_witness_fin_two`.

**Sources**: [Mandel & Brezina 1996](https://doi.org/10.1090/s0025-5718-96-00757-0), *Balancing domain decomposition for problems with large jumps in coefficients*; [Nicolaides 1987](https://doi.org/10.1137/0724027), *Deflation of Conjugate Gradients with Applications to Boundary Value Problems*; [Xu 1992](https://doi.org/10.1137/1034116), *Iterative Methods by Space Decomposition and Subspace Correction*; [Axelsson 1994](https://doi.org/10.1017/cbo9780511624100), *Iterative Solution Methods*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*


### Exponential Off-Diagonal Decay for Inverses of Stage-Banded Matrices

`PaperLib.NumericalAnalysis.LinearAlgebra.BandedInverseDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/BandedInverseDecay.lean) · 28 public theorems · 4 definitions · 725 lines

This module develops Demko-type exponential off-diagonal decay estimates for inverses of stage-banded real matrices, following S. Demko (*Math. Comp.* 31(139), 1977, 756--765) and S. Demko, W. F. Moss, and P. W. Smith (*Math. Comp.* 43(168), 1984, 491--499).

**Main declarations**

- `Matrix.HasStageBandwidth`, `Matrix.hasStageBandwidth_def`, `Matrix.hasStageBandwidth_iff`, `Matrix.hasStageBandwidth_zero`, `Matrix.hasStageBandwidth_one`, `Matrix.HasStageBandwidth.mono`, `Matrix.HasStageBandwidth.add`, `Matrix.HasStageBandwidth.neg`, `Matrix.HasStageBandwidth.sub`, `Matrix.HasStageBandwidth.smul`, `Matrix.HasStageBandwidth.transpose`, `Matrix.HasStageBandwidth.mul`, `Matrix.HasStageBandwidth.pow`, `Matrix.HasStageBandwidth.finset_sum`.
- `Matrix.stageProj`, `Matrix.stageProj_def`, `Matrix.stageProj_apply_ofLp`, `Matrix.norm_stageProj_le`, `Matrix.stageProj_mulVec_eq_zero_of_support`, `Matrix.sum_stageProj_eq_self`, `Matrix.sum_norm_sq_stageProj_eq`.
- `Matrix.l2_opNorm_le_of_isSymm_abs_inner_le`, `Matrix.inv_sub_neumannSum`.
- `Matrix.norm_stageProj_inv_mulVec_le_of_posDef`.
- `Matrix.expDecayRate`, `Matrix.expDecayRate_def`, `Matrix.expDecayRate_pos`, `Matrix.expDecayRate_lt_one`, `Matrix.expDecayConst`, `Matrix.expDecayConst_def`, `Matrix.expDecayConst_pos`, `Matrix.norm_stageProj_inv_mulVec_le_of_isSymm`.

**Sources**: [Demko 1977](https://doi.org/10.1137/0714041), *Inverses of Band Matrices and Local Convergence of Spline Projections*; [Demko, Moss & Smith 1984](https://doi.org/10.1090/s0025-5718-1984-0758197-9), *Decay Rates for Inverses of Band Matrices*; [Golub & Meurant 2009](https://doi.org/10.1515/9781400833887), *Matrices, Moments and Quadrature with Applications*; [Mason & Handscomb 2002](https://doi.org/10.1201/9781420036114), *Chebyshev Polynomials*


### Banded Truncation, Periodic Corner Wrap-Around, and Woodbury-Decoupled Sylvester Solvers

`PaperLib.NumericalAnalysis.LinearAlgebra.BandedSylvester` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/BandedSylvester.lean) · 49 public theorems · 6 definitions · 707 lines

Reusable direct-solver infrastructure for banded and nearly banded real Sylvester equations `A * X + X * B = C`:

1. **Banded truncation & diagonal-scaling closure**: bridge `Matrix.isBanded_self_iff_natDist` for `Matrix.IsBanded` (`DiagonalSparsity.Diagonals`), symmetric `k`-band truncation `Matrix.bandedPart`, diagonal scaling and `λ • 1` shift closure, symmetry preservation, and `Fin 3` witnesses.
2. **Periodic wrap-around**: rank-2 splitting `A = bandedPart k A + U * Vᵀ` (`Matrix.periodicWrapU`, `Matrix.periodicWrapV`), vanishing when `A.IsBanded k k`, trailing-index support localization, and `Fin 4` non-vacuity witness.
3. **Spectral Sylvester decoupling**: orthogonal diagonalization of symmetric `B`, column decoupling `(A + λ_j • 1) *ᵥ y_j = c̃_j`, explicit `Matrix.sylvesterDiagSolve`, and uniqueness.
4. **Similarity-PSD shifts & Woodbury solver**: invertibility of `c • (M⁻¹ * K) + μ • 1`, eigenvalue nonnegativity of `M⁻¹ * K`, `Matrix.woodburyColSolve`, and `Matrix.sylvesterWoodburySolve` with capacitance invertibility and uniqueness.

**Main declarations**

- `Matrix.isBanded_self_iff_natDist`, `Matrix.bandedPart`, `Matrix.isBanded_bandedPart`, `Matrix.bandedPart_eq_self_of_isBanded`, `Matrix.IsBanded.diagonal`, `Matrix.IsBanded.diagonal_mul`, `Matrix.IsBanded.mul_diagonal`, `Matrix.IsBanded.add_smul_one`, `Matrix.bandedPart_diagonal_mul`, `Matrix.isSymm_bandedPart`, `Matrix.exists_isBanded_and_not_fin_three`.
- `Matrix.periodicWrapU`, `Matrix.periodicWrapV`, `Matrix.eq_bandedPart_add_periodicWrap`, `Matrix.periodicWrapU_zero_of_isBanded`, `Matrix.periodicWrapV_zero_of_isBanded`, `Matrix.periodicWrapU_mul_transpose_periodicWrapV_eq_zero_of_isBanded`, `Matrix.periodicWrapU_apply_one_eq_zero_of_lt_sub`, `Matrix.periodicWrapV_apply_zero_eq_zero_of_lt_sub`, `Matrix.exists_periodicWrap_decomp_fin_four`.
- `Matrix.transpose_eigenvectorUnitary_mul_self`, `Matrix.eigenvectorUnitary_mul_transpose_self`, `Matrix.isSymm_spectral_eq_mul_diagonal_mul_transpose`, `Matrix.isSymm_mul_eigenvectorUnitary_eq_mul_diagonal`, `Matrix.sylvester_eq_iff_diagonalized`, `Matrix.sylvester_eq_iff_decoupled_cols`, `Matrix.sylvesterDiagSolve`, `Matrix.sylvesterDiagSolve_spec`, `Matrix.eq_sylvesterDiagSolve_of_sylvester`, `Matrix.existsUnique_sylvester_of_isSymm_isUnit_shift`.
- `Matrix.isUnit_smul_inv_mul_add_smul_one`, `Matrix.nonneg_of_inv_mul_posSemidef_mulVec_eq_smul`, `Matrix.isUnit_capacitance_of_isUnit_add_mul_transpose`, `Matrix.woodbury_inv_add_mul_transpose_of_isUnit`, `Matrix.woodburyColSolve`, `Matrix.woodburyColSolve_eq_inv_mulVec`, `Matrix.add_mul_transpose_mulVec_woodburyColSolve`, `Matrix.sylvesterWoodburySolve`, `Matrix.isUnit_shifted_woodbury_of_posDef`, `Matrix.sylvesterWoodburySolve_eq_sylvesterDiagSolve`, `Matrix.sylvesterWoodburySolve_spec`, `Matrix.eq_sylvesterWoodburySolve_of_posDef`, `Matrix.existsUnique_sylvester_woodbury_of_posDef`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Bartels & Stewart 1972](https://doi.org/10.1145/361573.361582), *Algorithm 432 [C2]: Solution of the matrix equation AX + XB = C*; [Simoncini 2016](https://doi.org/10.1137/130912839), *Computational Methods for Linear Matrix Equations*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*


### Ben-Israel–Cohen Newton–Schulz Iteration for the Moore–Penrose Pseudoinverse

`PaperLib.NumericalAnalysis.LinearAlgebra.BenIsrael` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/BenIsrael.lean) · 28 public theorems · 2 definitions · 609 lines

This module develops the Ben-Israel–Cohen (Newton–Schulz) hyperpower iteration `X_{k+1} = X_k (2 I - A X_k)` for computing the Moore–Penrose pseudoinverse `A.pinv` of a rectangular matrix `A : Matrix m n 𝕜` over `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`):

1. **Iteration step and initialized sequence (`Matrix.benIsraelStep`, `Matrix.benIsraelIter`)**: the single Newton–Schulz step `X ↦ X * (2 • 1 - A * X)` over an arbitrary ring `R`, and the canonical scaled-adjoint initialization `X_0 = α • Aᴴ` over `[RCLike 𝕜]`.
2. **Exact algebraic recurrences and subspace invariants**: residual squaring `1 - A * benIsraelStep A X = (1 - A * X) ^ 2` and `1 - benIsraelStep A X * A = (1 - X * A) ^ 2`, doubly-exponential residual identities `1 - A * benIsraelIter A α k = (1 - α • (A * Aᴴ)) ^ (2 ^ k)` and `1 - benIsraelIter A α k * A = (1 - α • (Aᴴ * A)) ^ (2 ^ k)`, fixed-point characterization `benIsraelStep A X = X ↔ IsOuterInverse A X`, invariance under `A * A.pinv` and `A.pinv * A`, and the exact error formula `A.pinv - benIsraelIter A α k = A.pinv * (A * A.pinv - α • (A * Aᴴ)) ^ (2 ^ k)`.
3. **Spectral contraction and quadratic convergence**: under the exact step-size condition `0 < α` and `α * ‖A‖ ^ 2 < 2` (in the Euclidean spectral operator norm `Matrix.Norms.L2Operator`), the projected residual operator satisfies `‖A * A.pinv - α • (A * Aᴴ)‖ < 1`, yielding the doubly-exponential error bound `‖benIsraelIter A α k - A.pinv‖ ≤ ‖A.pinv‖ * ‖A * A.pinv - α • (A * Aᴴ)‖ ^ (2 ^ k)`, convergence `benIsraelIter A α → A.pinv` in `Matrix n m 𝕜`, and specialization to `A⁻¹` when `IsUnit A`.
4. **Concrete witnesses and step-size sharpness**: a positive rank-1 projection witness on `Fin 2 × Fin 2` with `α = 1 / 2`, a sharpness counterexample at the boundary `α = 2` for `A = (1 : Matrix (Fin 1) (Fin 1) ℝ)` where `benIsraelIter 1 2 (k + 1) = 0`, and a divergence witness at `α = 3`.

**Main declarations**

- `Matrix.benIsraelStep`, `Matrix.benIsraelIter`: Newton–Schulz step and Ben-Israel–Cohen iterates.
- `Matrix.one_sub_mul_benIsraelStep`, `Matrix.one_sub_benIsraelStep_mul`, `Matrix.one_sub_mul_benIsraelIter`, `Matrix.one_sub_benIsraelIter_mul`: exact residual squaring and doubly-exponential power recurrences.
- `Matrix.benIsraelStep_eq_self_iff`, `Matrix.benIsraelStep_pinv`, `Matrix.benIsraelIter_mul_self_mul_pinv`, `Matrix.pinv_mul_self_mul_benIsraelIter`, `Matrix.pinv_sub_benIsraelIter_eq_mul_pow`: fixed points, projector invariants, and exact error.
- `Matrix.l2_opNorm_rangeProj_sub_smul_mul_conjTranspose_lt_one`, `Matrix.l2_opNorm_benIsraelIter_sub_pinv_le`, `Matrix.tendsto_benIsraelIter_pinv`, `Matrix.tendsto_benIsraelIter_inv_of_isUnit`: spectral contraction and quadratic convergence.
- `Matrix.benIsraelIter_fin_two_proj_witness`, `Matrix.benIsraelIter_one_two_succ`, `Matrix.not_tendsto_benIsraelIter_one_two`, `Matrix.not_tendsto_benIsraelIter_one_three`: positive `Fin 2 × Fin 2` witness and boundary/divergence sharpness witnesses.

**Sources**: [Ben-Israel & Cohen 1966](https://doi.org/10.1137/0703035), *On Iterative Computation of Generalized Inverses and Associated Projections*; [Higham 2008](https://openalex.org/W171922849), *Functions of Matrices: Theory and Computation*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*


### Bernstein-Ellipse Off-Diagonal Decay for Banded Matrix Functions and Closed-Form CARE

`PaperLib.NumericalAnalysis.LinearAlgebra.BernsteinDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/BernsteinDecay.lean) · 59 public theorems · 8 definitions · 1,428 lines

This module proves exponential off-diagonal entry decay for analytic functions of banded Hermitian and real symmetric matrices via Chebyshev approximation on Bernstein ellipses, together with the closed-form symmetric scalar-cost continuous-time algebraic Riccati equation (CARE) solution and its exact Bernstein-ellipse decay bound:

1. **Closed Bernstein ellipses and complex Chebyshev truncation (`Complex`, `Polynomial.Chebyshev`)**: Cartesian characterization and compactness of `closure (Complex.bernsteinEllipse χ)` ($\chi > 1$), attainment of $M(\chi) = \sup_{z \in \overline{\mathcal{E}_\chi}} \|g(z)\|$, and the degree-$\le k$ polynomial `Polynomial.Chebyshev.complexBernsteinChebyshevPartialSum` with uniform error bound $2 M \chi^{-k} / (\chi - 1)$ on $[-1, 1]$.
2. **Benzi–Golub off-diagonal decay, diagonalizable bridge, and affine rescaling (`Matrix`)**: off-diagonal decay $\|(g(A))_{i, j}\| \le \frac{2 \chi M}{\chi - 1} (\chi^{-1 / p})^{|i - j|}$ for $(p, p)$-banded Hermitian complex and symmetric real matrices with spectrum in $[-1, 1]$, similarity diagonalization bridge for `cfc`, and affine shift `Matrix.affineShiftToUnit`.
3. **Closed-form scalar-cost CARE solution and exact Bernstein-ellipse decay (`Matrix`)**: `Matrix.closedFormCARE`, `cfc` representation, symmetry, positive definiteness, stabilizing CARE solvability and PSD uniqueness, Bernstein parameters (`Matrix.careDecayTheta`, `Matrix.careDecayChi`, `Matrix.careDecayRho`, `Matrix.careShiftedComplexFun`), exact maximum at $z = \sqrt{\theta + 1}$, and off-diagonal decay `Matrix.abs_closedFormCARE_apply_le`.
4. **Witnesses and sharpness (`Matrix`)**: `Fin 3` banded CARE witness and complex-symmetric counterexample `Matrix.not_benzi_golub_of_isSymm_complex`.

**Main declarations**

- `Complex.isCompact_closure_bernsteinEllipse`, `Polynomial.Chebyshev.complexBernsteinChebyshevPartialSum`, `Polynomial.Chebyshev.norm_sub_eval_complexBernsteinChebyshevPartialSum_le`.
- `Matrix.norm_cfc_apply_le_of_bernsteinEllipse`, `Matrix.abs_cfc_apply_le_of_bernsteinEllipse`, `Matrix.map_ofReal_cfc_eq_mul_diagonal_mul_inv`, `Matrix.affineShiftToUnit`, `Matrix.IsHermitian.cfc_eq_cfc_affineShiftToUnit`, `Matrix.IsSymm.cfc_eq_cfc_affineShiftToUnit`.
- `Matrix.closedFormCARE`, `Matrix.closedFormCARE_eq_cfc`, `Matrix.posDef_closedFormCARE`, `Matrix.isStabilizingCARE_closedFormCARE`, `Matrix.eq_closedFormCARE_of_posSemidef_isContinuousARE`, `Matrix.careDecayTheta`, `Matrix.careDecayChi`, `Matrix.careDecayRho`, `Matrix.careShiftedComplexFun`, `Matrix.sSup_norm_careShiftedComplexFun_eq`, `Matrix.abs_closedFormCARE_apply_le`, `Matrix.exists_closedFormCARE_banded_decay_fin_three`, `Matrix.not_benzi_golub_of_isSymm_complex`.

**Sources**: [Benzi & Golub 1999](https://doi.org/10.1023/a:1022362401426), *Bounds for the Entries of Matrix Functions with Applications to Preconditioning*; [Trefethen 2019](https://doi.org/10.1137/1.9781611975949), *Approximation Theory and Approximation Practice, Extended Edition*; [Mason & Handscomb 2002](https://doi.org/10.1201/9781420036114), *Chebyshev Polynomials*; [Higham 2008](https://openalex.org/W171922849), *Functions of Matrices: Theory and Computation*


### Bidiagonal Matrices, Golub–Kahan Tridiagonalization, and Relative Perturbation

`PaperLib.NumericalAnalysis.LinearAlgebra.Bidiagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Bidiagonal.lean) · 85 public theorems · 12 definitions · 1,033 lines

Structural, spectral, and relative perturbation theory for bidiagonal matrices and their even and odd Golub–Kahan tridiagonalizations: bidiagonal predicates/constructors, perfect-shuffle Golub–Kahan matrices and sign involution, exact SVD spectral decompositions and coupled residual identity over `ℝ`, bidiagonal Euclidean norm bound, and Demmel–Kahan relative perturbation bounds.

**Main declarations**

- `Matrix.IsUpperBidiagonal`, `Matrix.IsLowerBidiagonal`, `Matrix.upperBidiag`, `Matrix.rectUpperBidiag`, `Matrix.det_upperBidiag`
- `Matrix.perfectShuffleEquiv`, `Matrix.perfectShuffleMatrix`, `Matrix.golubKahanMatrix`, `Matrix.oddPerfectShuffleEquiv`, `Matrix.oddPerfectShuffleMatrix`, `Matrix.oddGolubKahanMatrix`, `Matrix.det_oddGolubKahanMatrix_eq_zero`, `Matrix.gkSignMatrix`
- `Matrix.golubKahan_coupled_residual_sq`, `Matrix.golubKahan_svd_spectral`, `Matrix.oddGolubKahanBasis`, `Matrix.oddGolubKahan_svd_spectral`
- `Matrix.IsUpperBidiagonal.norm_toEuclideanLin_mul_le`, `Matrix.exists_diag_mul_upperBidiag_mul_diag`, `Matrix.exists_diag_mul_rectUpperBidiag_mul_diag`, `Matrix.demmelKahan_singularValues_bounds`, `Matrix.demmelKahan_rect_singularValues_bounds`

**Sources**: [Golub & Kahan 1965](https://doi.org/10.1137/0702016), *Calculating the Singular Values and Pseudo-Inverse of a Matrix*; [Demmel & Kahan 1990](https://doi.org/10.1137/0911052), *Accurate Singular Values of Bidiagonal Matrices*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Parlett 1998](https://doi.org/10.1137/1.9781611971163), *The Symmetric Eigenvalue Problem*; [Demmel 1997](https://doi.org/10.1137/1.9781611971446), *Applied Numerical Linear Algebra*


### Bidiagonal Minors, Total Nonnegativity, and Singularity-Free Bidiagonal Decomposition

`PaperLib.NumericalAnalysis.LinearAlgebra.BidiagonalDecomposition.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/BidiagonalDecomposition/Basic.lean) · 81 public theorems · 13 definitions · 1,036 lines

Minor formulas and total nonnegativity for lower and upper bidiagonal matrices, ordinary bidiagonal decomposition (`BD`), singularity-free bidiagonal decomposition (`[B, C] = SBD(A)`), and unit bottom-right normalization of `SBD` factors via diagonal factor walking.

**Main definitions**

- Singularity-free and ordinary bidiagonal decomposition: `PaperLib.Matrix.sbdLowerFactor`, `PaperLib.Matrix.sbdUpperFactor`, `PaperLib.Matrix.sbdDiagFactor`, `PaperLib.Matrix.sbdProduct`, `PaperLib.Matrix.bdLowerFactor`, `PaperLib.Matrix.bdUpperFactor`, `PaperLib.Matrix.bdProduct`, `PaperLib.Matrix.IsSBD`, `PaperLib.Matrix.IsBD`.
- Bottom-right unit normalization: `PaperLib.Matrix.sbdLowerBottomProd`, `PaperLib.Matrix.sbdUpperBottomProd`, `PaperLib.Matrix.sbdUnitBottomRightB`, `PaperLib.Matrix.sbdUnitBottomRightC`.

**Main results**

- Bidiagonal minors and total nonnegativity: `PaperLib.Matrix.det_submatrix_eq_prod_of_isLowerBidiagonal`, `PaperLib.Matrix.det_submatrix_eq_prod_of_isUpperBidiagonal`, `PaperLib.Matrix.IsLowerBidiagonal.isTotallyNonnegRect`, `PaperLib.Matrix.IsLowerBidiagonal.isTotallyNonneg`, `PaperLib.Matrix.IsUpperBidiagonal.isTotallyNonnegRect`, `PaperLib.Matrix.IsUpperBidiagonal.isTotallyNonneg`, `PaperLib.Matrix.isTotallyNonneg_diagonal`, `PaperLib.Matrix.isTotallyNonneg_one`, `PaperLib.Matrix.isTotallyNonneg_list_prod`.
- Singularity-free and ordinary bidiagonal decomposition properties: `PaperLib.Matrix.isLowerBidiagonal_sbdLowerFactor`, `PaperLib.Matrix.isUpperBidiagonal_sbdUpperFactor`, `PaperLib.Matrix.isTotallyNonneg_sbdProduct`, `PaperLib.Matrix.isTotallyNonneg_sbdProduct_of_nonneg`, `PaperLib.Matrix.isTotallyNonneg_bdProduct`, `PaperLib.Matrix.IsSBD.eq`, `PaperLib.Matrix.IsBD.eq`, `PaperLib.Matrix.IsSBD.isTotallyNonneg`, `PaperLib.Matrix.IsBD.isTotallyNonneg`.
- Bottom-right unit normalization: `PaperLib.Matrix.mul_isLowerBidiagonal_unitBottomRight`, `PaperLib.Matrix.isUpperBidiagonal_mul_unitBottomRight`, `PaperLib.Matrix.sbdLowerBottomProd_def`, `PaperLib.Matrix.sbdUpperBottomProd_def`, `PaperLib.Matrix.sbd_unitBottomRight`, `PaperLib.Matrix.sbd_unitBottomRight_nonneg`.
- Concrete `Fin 3` witnesses: `PaperLib.Matrix.exists_isTotallyNonneg_lowerBidiag_finThree`, `PaperLib.Matrix.exists_isSBD_unitBottomRight_finThree`.

**Literature-linked results**

- *theorem, exact match* — Closed-form minor products for lower and upper bidiagonal matrices, total nonnegativity preservation under BD and SBD products, and diagonal factor-walking unit bottom-right normalization. (81 declarations; Koev 2007; Demmel & Koev 2005; Gasca & Peña 1992; Barreras & Peña 2012)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Koev 2007](https://doi.org/10.1137/04061903x), *Accurate Computations with Totally Nonnegative Matrices*; [Demmel & Koev 2005](https://doi.org/10.1137/s0895479804440335), *The Accurate and Efficient Solution of a Totally Positive Generalized Vandermonde Linear System*; [Gasca & Peña 1992](https://doi.org/10.1016/0024-3795(92)90226-z), *Total positivity and Neville elimination*; [Barreras & Peña 2012](https://doi.org/10.1002/nla.1832), *Accurate computations of matrices with bidiagonal decomposition using methods for totally positive matrices*


### Multivariate Rational-Function Identities and Matrix Entry Extension from Real Open Simplices

`PaperLib.NumericalAnalysis.LinearAlgebra.BidiagonalDecomposition.RationalIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/BidiagonalDecomposition/RationalIdentity.lean) · 43 public theorems · 2 definitions · 806 lines

Reusable algebraic extension theorems showing that multivariate complex polynomials and rational matrix expressions agreeing on the real open strictly-increasing simplex in `(a, b)^n` agree globally on the nonvanishing Zariski open locus in `ℂ^n`:

1. **Multivariate polynomial vanishing on real open boxes and strictly increasing simplices**:
- `PaperLib.NumericalAnalysis.mvPolynomial_eq_zero_of_eval_ofReal_box`: a polynomial `P : MvPolynomial (Fin n) ℂ` vanishing at `Complex.ofReal ∘ x` on a nonempty real open box `∏ i, (l i, u i)` (`∀ i, l i < u i`) is identically zero.
- `PaperLib.NumericalAnalysis.mvPolynomial_eq_zero_of_eval_ofReal_increasing_Ioo`: specialization to strictly increasing tuples `x : Fin n → ℝ` inside `(a, b)` (`a < b`) via disjoint interval subdivision.
2. **Rational-function identity extension**:
- `PaperLib.NumericalAnalysis.mvPolynomial_cross_mul_eq_of_increasing_Ioo` and `PaperLib.NumericalAnalysis.mvPolynomial_div_eq_of_increasing_Ioo`: equality of two rational expressions `num₁ / den₁ = num₂ / den₂` (`den₁ ≠ 0`, `den₂ ≠ 0`) on strictly increasing tuples in `(a, b)` where denominators are nonzero implies `num₁ * den₂ = num₂ * den₁` and extends to all `z : Fin n → ℂ` with `eval z den₁ ≠ 0` and `eval z den₂ ≠ 0`.
3. **Closure of rational functions and rational matrices (`IsRatFamily`, `IsRatMatrix`)**:
- `PaperLib.NumericalAnalysis.IsRatFamily`: scalar functions `(Fin n → ℂ) → ℂ` represented on the nonvanishing locus of a denominator family `S : Finset (MvPolynomial (Fin n) ℂ)` by a rational quotient `num / den` (`den ≠ 0`), closed under constants, coordinates, reciprocals of nonzero members of `S`, `+`, `-`, `*`, `/`, finite sums/products, and determinants.
- `PaperLib.NumericalAnalysis.IsRatMatrix`: matrix functions `(Fin n → ℂ) → Matrix (Fin m) (Fin k) ℂ` with `IsRatFamily S` entries, closed under `0`, `1`, constants, `+`, `-`, scalar and matrix multiplication, transpose, submatrices, diagonals, and `List.prod`, together with `PaperLib.NumericalAnalysis.isRatMatrix_eq_of_increasing_Ioo`.
4. **Concrete non-vacuous benchmark and sharpness witnesses**:
- A `2 × 2` symbolic elimination factorization `L(z) * U(z)` with `S = {X 0}` extending from `0 < x₀ < x₁ < x₂ < 1` to all `z : Fin 3 → ℂ` with `z 0 ≠ 0` (proven in the `example` in section 4).
- `PaperLib.NumericalAnalysis.mvPolynomial_eq_zero_box_sharp_fin_one`: sharpness showing `l i < u i` cannot be weakened to `l i ≤ u i`.

**Main definitions**

- `PaperLib.NumericalAnalysis.IsRatFamily`: scalar functions `(Fin n → ℂ) → ℂ` represented by a multivariate rational quotient on the common nonvanishing locus of `S`.
- `PaperLib.NumericalAnalysis.IsRatMatrix`: matrix-valued functions whose entries belong to `PaperLib.NumericalAnalysis.IsRatFamily S`.

**Main results**

- `PaperLib.NumericalAnalysis.mvPolynomial_eq_zero_of_eval_ofReal_box`, `PaperLib.NumericalAnalysis.mvPolynomial_eq_zero_of_eval_ofReal_increasing_Ioo`, `PaperLib.NumericalAnalysis.mvPolynomial_cross_mul_eq_of_increasing_Ioo`, `PaperLib.NumericalAnalysis.mvPolynomial_div_eq_of_increasing_Ioo`.
- `PaperLib.NumericalAnalysis.isRatFamily_def`, `PaperLib.NumericalAnalysis.isRatFamily_iff`, `PaperLib.NumericalAnalysis.IsRatFamily.mono`, `PaperLib.NumericalAnalysis.IsRatFamily.congr`, `PaperLib.NumericalAnalysis.isRatFamily_const`, `PaperLib.NumericalAnalysis.isRatFamily_coord`, `PaperLib.NumericalAnalysis.isRatFamily_eval`, `PaperLib.NumericalAnalysis.isRatFamily_of_mem`, `PaperLib.NumericalAnalysis.IsRatFamily.neg`, `PaperLib.NumericalAnalysis.IsRatFamily.add`, `PaperLib.NumericalAnalysis.IsRatFamily.sub`, `PaperLib.NumericalAnalysis.IsRatFamily.mul`, `PaperLib.NumericalAnalysis.IsRatFamily.pow`, `PaperLib.NumericalAnalysis.isRatFamily_sum`, `PaperLib.NumericalAnalysis.isRatFamily_prod`, `PaperLib.NumericalAnalysis.IsRatFamily.inv`, `PaperLib.NumericalAnalysis.IsRatFamily.div`, `PaperLib.NumericalAnalysis.IsRatFamily.eq_of_increasing_Ioo`.
- `PaperLib.NumericalAnalysis.isRatMatrix_def`, `PaperLib.NumericalAnalysis.isRatMatrix_iff`, `PaperLib.NumericalAnalysis.IsRatMatrix.mono`, `PaperLib.NumericalAnalysis.IsRatMatrix.congr`, `PaperLib.NumericalAnalysis.isRatMatrix_const`, `PaperLib.NumericalAnalysis.isRatMatrix_zero`, `PaperLib.NumericalAnalysis.isRatMatrix_one`, `PaperLib.NumericalAnalysis.IsRatMatrix.neg`, `PaperLib.NumericalAnalysis.IsRatMatrix.add`, `PaperLib.NumericalAnalysis.IsRatMatrix.sub`, `PaperLib.NumericalAnalysis.IsRatMatrix.smul`, `PaperLib.NumericalAnalysis.IsRatMatrix.mul`, `PaperLib.NumericalAnalysis.IsRatMatrix.pow`, `PaperLib.NumericalAnalysis.IsRatMatrix.transpose`, `PaperLib.NumericalAnalysis.IsRatMatrix.submatrix`, `PaperLib.NumericalAnalysis.isRatMatrix_diagonal`, `PaperLib.NumericalAnalysis.IsRatMatrix.det`, `PaperLib.NumericalAnalysis.isRatMatrix_list_prod`, `PaperLib.NumericalAnalysis.isRatMatrix_ofFn_prod`, `PaperLib.NumericalAnalysis.isRatMatrix_eq_of_increasing_Ioo`.
- `PaperLib.NumericalAnalysis.mvPolynomial_eq_zero_box_sharp_fin_one`.

**Literature-linked results**

- *theorem, close match* — Identity theorems for multivariate complex polynomials and rational matrix products vanishing or agreeing on strictly increasing real tuples in (a, b)^n. (43 declarations; Koev 2007; Demmel & Koev 2005; Marco, Martínez & Peña 2016)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*; [Koev 2007](https://doi.org/10.1137/04061903x), *Accurate Computations with Totally Nonnegative Matrices*; [Marco, Martínez & Peña 2016](https://doi.org/10.1016/j.laa.2016.12.003), *Accurate bidiagonal decomposition of totally positive Cauchy–Vandermonde matrices and applications*; [Demmel & Koev 2005](https://doi.org/10.1137/s0895479804440335), *The Accurate and Efficient Solution of a Totally Positive Generalized Vandermonde Linear System*


### Bidiagonal Factorizations, Iterated Products, and Normalized LDU Decompositions

`PaperLib.NumericalAnalysis.LinearAlgebra.BidiagonalFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/BidiagonalFactorization.lean) · 88 public theorems · 18 definitions · 866 lines

Flags: 1 formalization caveat

Algebraic infrastructure for explicit unit and general bidiagonal matrices, finite and semi-infinite iterated matrix products, normalized LDU factorizations, canonical Gauss–Borel factor triples, and alternating-sign triangular inverses over universe-polymorphic scalar rings and fields:

1. **Bidiagonal constructors and finite leading sections**: `Matrix.unitLowerBidiag`, `Matrix.unitUpperBidiag`, `Matrix.upperBidiagSeq`, `Matrix.upperLinearBidiag`, `Matrix.finUnitLowerBidiag`, and `Matrix.finUnitUpperBidiag`, with diagonal, subdiagonal, superdiagonal, and off-band APIs.
2. **Triangularity, boundedness, and bandedness API**: triangularity, row/column boundedness, and `(p, q)`-bandedness for bidiagonal constructors, finite leading sections, identity/diagonal matrices, and semi-infinite products (`Matrix.isInfBanded_infMul`).
3. **Iterated finite and semi-infinite matrix products**: `Matrix.infProd`, `Matrix.infRevProd`, `Matrix.finProd`, and `Matrix.finRevProd`, their unitriangularity, bandedness, leading principal section compatibility, and boundary entry evaluations on bidiagonal products.
4. **Normalized LDU and canonical Gauss–Borel factor triples**: `Matrix.IsFinNormalizedLDU`, `Matrix.IsInfNormalizedLDU`, `Matrix.normFactorTriple`, `Matrix.normFactorL`, `Matrix.normFactorD`, `Matrix.normFactorU`, and uniqueness of normalized LDU decompositions via `Matrix.HasGaussBorel`.
5. **Alternating-sign infinite diagonal and signed triangular inverse**: `Matrix.altSignInf` (together with its leading principal matrix) and `Matrix.signedInv`.
6. **Non-vacuity witnesses**: explicit non-diagonal finite `2 × 2` and semi-infinite constant normalized LDU factorizations.

**Main declarations**

- `Matrix.unitLowerBidiag`, `Matrix.unitUpperBidiag`, `Matrix.upperBidiagSeq`, `Matrix.upperLinearBidiag`, `Matrix.finUnitLowerBidiag`, `Matrix.finUnitUpperBidiag`
- `Matrix.isInfBanded_isInfRowBounded`, `Matrix.isInfBanded_isInfColBounded`, `Matrix.isInfBanded_mono`, `Matrix.isInfBanded_infDiag`, `Matrix.isInfBanded_infOne`, `Matrix.isInfBanded_infMul`
- `Matrix.infProd`, `Matrix.infRevProd`, `Matrix.finProd`, `Matrix.finRevProd`, `Matrix.leadingPrincipal_infOne`, `Matrix.leadingPrincipal_infDiag`, `Matrix.leadingPrincipal_infProd_of_lower`, `Matrix.leadingPrincipal_infRevProd_of_upper`, `Matrix.infRevProd_apply_zero_of_lt`, `Matrix.infRevProd_apply_zero_diag`, `Matrix.infProd_apply_zero_of_gt`, `Matrix.infProd_apply_diag_zero`
- `Matrix.IsFinNormalizedLDU`, `Matrix.IsInfNormalizedLDU`, `Matrix.normFactorTriple`, `Matrix.normFactorL`, `Matrix.normFactorD`, `Matrix.normFactorU`, `Matrix.normFactorTriple_spec`, `Matrix.normFactorTriple_eq_of_hasGaussBorel`, `Matrix.hasGaussBorel_of_isInfNormalizedLDU`, `Matrix.normFactor_eq_of_isInfNormalizedLDU`, `Matrix.isInfNormalizedLDU_unique`
- `Matrix.altSignInf`, `Matrix.leadingPrincipal_altSignInf`, `Matrix.signedInv`
- `Matrix.exists_isFinNormalizedLDU_finTwo`, `Matrix.exists_isInfNormalizedLDU_const`

**Sources**: [Vandebril, Van Barel & Mastronardi 2008](https://doi.org/10.1353/book.3417), *Matrix Computations and Semiseparable Matrices: Linear Systems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### One-Level and Two-Level Block Lower-Bidiagonal Inversion

`PaperLib.NumericalAnalysis.LinearAlgebra.BlockBidiagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/BlockBidiagonal.lean) · 56 public theorems · 11 definitions · 625 lines

This module formalizes one-level and two-level hierarchical block lower-bidiagonal matrices over an arbitrary unital ring `A` together with their explicit lower-triangular and factored inverses expressed via descending matrix products `Matrix.descProd`.

**Main declarations**

- `Matrix.descProd`: descending product $F_{q+d} F_{q+d-1} \cdots F_{q+1}$ of subdiagonal blocks.
- `Matrix.blockBidiag`, `Matrix.blockBidiagInv`: unit-diagonal lower-bidiagonal matrix and its explicit lower-triangular inverse, satisfying `Matrix.blockBidiag_mul_blockBidiagInv` and `Matrix.blockBidiagInv_mul_blockBidiag`.
- `Matrix.blockBidiagNeg`, `Matrix.blockBidiagPosInv`: sign-absorbed lower-bidiagonal matrix and its positive lower-triangular inverse, satisfying `Matrix.blockBidiagNeg_mul_blockBidiagPosInv` and `Matrix.blockBidiagPosInv_mul_blockBidiagNeg`.
- `Matrix.twoLevelSubdiagQ`, `Matrix.twoLevelLambdaBlock`, `Matrix.twoLevelLambda`, `Matrix.twoLevelPhi`, `Matrix.twoLevelBlockBidiag`, `Matrix.twoLevelBlockBidiagInv`: two-level block lower-bidiagonal operator and its factored inverse, satisfying `Matrix.twoLevelBlockBidiag_mul_inv` and `Matrix.twoLevelBlockBidiagInv_mul_self`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Vandebril, Van Barel & Mastronardi 2008](https://doi.org/10.1353/book.3417), *Matrix Computations and Semiseparable Matrices: Linear Systems*


### Block-Tiled Left-Looking Cholesky Factorization

`PaperLib.NumericalAnalysis.LinearAlgebra.BlockCholesky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/BlockCholesky.lean) · 51 public theorems · 9 definitions · 860 lines

This module develops the unique positive-diagonal outer Cholesky factorization (`L * Lᵀ = A`) on arbitrary finite linear orders, a block-tile reindexing calculus on `Fin nb × Fin m`, and the exact left-looking block Cholesky algorithm (`alg:left_cholesky`) together with its recursive Schur-complement characterization, uniqueness, low-rank tile update factorization identity, and concrete `2 × 2`-block (`4 × 4`) positive and negative witnesses.

**Main declarations**

- **Unique positive-diagonal outer Cholesky factor**:
- `Matrix.PosDef.choleskyFactor`, `Matrix.PosDef.choleskyFactor_def`, `Matrix.PosDef.isLowerTriangular_choleskyFactor`, `Matrix.PosDef.choleskyFactor_diag_pos`, `Matrix.PosDef.choleskyFactor_mul_transpose`, `Matrix.PosDef.isUnit_choleskyFactor`, `Matrix.PosDef.isUnit_choleskyFactor_transpose`, `Matrix.eq_of_isLowerTriangular_mul_transpose_eq`, `Matrix.PosDef.eq_choleskyFactor_of_isLowerTriangular`.
- **Block-tile reindexing on `Fin nb × Fin m`**:
- `Matrix.tile`, `Matrix.tile_def`, `Matrix.tile_apply`, `Matrix.ofTiles`, `Matrix.ofTiles_def`, `Matrix.ofTiles_apply`, `Matrix.tile_ofTiles`, `Matrix.ofTiles_tile`, `Matrix.tile_zero`, `Matrix.tile_one`, `Matrix.tile_add`, `Matrix.tile_sub`, `Matrix.tile_neg`, `Matrix.tile_transpose`, `Matrix.tile_mul`, `Matrix.ofTiles_transpose`, `Matrix.ofTiles_mul`, `Matrix.isLowerTriangular_reindex_toLex_ofTiles_iff`, `Matrix.isLowerTriangular_reindex_toLex_iff`.
- **Left-looking block Cholesky algorithm**:
- `Matrix.PosDef.reindex_toLex`, `Matrix.PosDef.leftLookingCholesky`, `Matrix.PosDef.leftLookingCholesky_def`, `Matrix.PosDef.leftLookingCholeskyTile`, `Matrix.PosDef.leftLookingCholeskyTile_def`, `Matrix.PosDef.leftLookingSchur`, `Matrix.PosDef.leftLookingSchur_def`, `Matrix.PosDef.leftLookingCholesky_mul_transpose`, `Matrix.PosDef.leftLookingCholesky_reindex_toLex_isLowerTriangular`, `Matrix.PosDef.leftLookingCholesky_diag_pos`, `Matrix.PosDef.leftLookingCholeskyTile_eq_zero_of_lt`, `Matrix.PosDef.leftLookingCholeskyTile_diag_isLowerTriangular`, `Matrix.PosDef.leftLookingCholeskyTile_diag_pos`, `Matrix.PosDef.isUnit_leftLookingCholeskyTile_diag`, `Matrix.PosDef.leftLookingSchur_eq_tile_mul_transpose`, `Matrix.PosDef.leftLookingSchur_posDef`, `Matrix.PosDef.leftLookingCholeskyTile_diag`, `Matrix.PosDef.leftLookingCholeskyTile_subdiag`, `Matrix.PosDef.eq_leftLookingCholeskyTile_of_recurrence`, `Matrix.lowRankUpdate_eq`.
- **Concrete `2 × 2`-block (`4 × 4`) witnesses**:
- `Matrix.blockCholeskyWitnessL`, `Matrix.blockCholeskyWitnessL_def`, `Matrix.blockCholeskyWitnessL_apply`, `Matrix.blockCholeskyWitnessA`, `Matrix.blockCholeskyWitnessA_def`, `Matrix.blockCholeskyWitnessA_apply`, `Matrix.blockCholeskyWitnessA_posDef`, `Matrix.blockCholeskyWitness_leftLookingCholesky`, `Matrix.blockCholeskyIndefiniteA`, `Matrix.blockCholeskyIndefiniteA_def`, `Matrix.blockCholeskyIndefiniteA_apply`, `Matrix.blockCholeskyIndefinite_witness`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Demmel 1997](https://doi.org/10.1137/1.9781611971446), *Applied Numerical Linear Algebra*


### Regularized Block Kaczmarz Iteration and Accumulated-Error Theory

`PaperLib.NumericalAnalysis.LinearAlgebra.BlockKaczmarz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/BlockKaczmarz.lean) · 47 public theorems · 13 definitions · 1,417 lines

Over `RCLike` scalar fields (`ℝ` and `ℂ`), this module develops the block-row regularized Kaczmarz iterative solver for consistent or noisy block linear systems `blocks j *ᵥ q = p j` (`j : ι`, with finite linearly ordered block index `ι`):

1. **Block-row regularized Kaczmarz iteration (`Matrix.kaczmarzStack`, `Matrix.kaczmarzBlockStep`, `Matrix.kaczmarzCycleSweep`, `Matrix.kaczmarzIter`)**: stacks the block equations into `A : Matrix (Σ j, m j) n 𝕜`, defines the per-block Tikhonov-regularized projection update `q ↦ q + A_jᴴ *ᵥ ((γ I + A_j A_jᴴ)⁻¹ *ᵥ (p_j - A_j *ᵥ q))`, and bundles full cyclic sweeps in sorted `ι`-order (specializing to `Fin.foldl` over `Fin M`).
2. **Preconditioned splitting representation (`Matrix.kaczmarzDiag`, `Matrix.kaczmarzStrictLower`, `Matrix.kaczmarzPrecondInv`, `Matrix.kaczmarzStepMat`, `Matrix.kaczmarzErrorOp`, `Matrix.kaczmarzCycleSweep_eq`)**: decomposes `(γ : 𝕜) • 1 + A * Aᴴ = D_γ + L + Lᴴ`, proves positive definiteness of `D_γ` and invertibility of `D_γ + L` for `0 < γ`, and establishes the fixed-point affine equivalence `kaczmarzCycleSweep blocks γ p q₀ = B_γ *ᵥ q₀ + Aᴴ *ᵥ (M_γ *ᵥ p)`.
3. **Contractivity on `range Aᴴ` and accumulated data-error bounds (`Matrix.kaczmarzRangeProj`, `Matrix.kaczmarzProjErrorOp`, `Matrix.kaczmarzNormOp`)**: proves `B_γᴴ * B_γ = 1 - R_γᴴ * R_γ` for `R_γ = D_{2γ}^{1/2} * M_γ * A`, shows `0 ≤ σ_γ ≤ 1` and exact projected operator norm `‖B̃_γ‖ = √(1 - σ_γ^2)` when `A ≠ 0` (where `σ_γ = R_γ.minPosSingularValue`), and derives the geometric-sum accumulated perturbation bound on `e^k = q̃_γ^k - q_γ^k` together with linear (`2 ≤ k ≤ 2 σ_γ⁻²`) and saturated (`0 < σ_γ`) regimes.
4. **Domain-authentic and hypothesis-sharpness witnesses**: constructs a two-block full-row-rank non-diagonal system over `ℝ` (`m = 2`, distinct non-orthogonal rows) witnessing `0 < σ_γ < 1` and `‖B̃_γ‖ = √(1 - σ_γ^2) ∈ (0, 1)`, alongside negative witnesses showing failure of invertibility at `γ = 0` and breakdown of `‖B̃_γ‖ = √(1 - σ_γ^2)` when `A = 0`.

**Main declarations**

- `Matrix.kaczmarzStack`, `Matrix.kaczmarzBlockStep`, `Matrix.kaczmarzListSweep`, `Matrix.kaczmarzCycleSweep`, `Matrix.kaczmarzIter`: block stacking and regularized Kaczmarz updates.
- `Matrix.kaczmarzDiag`, `Matrix.kaczmarzStrictLower`, `Matrix.kaczmarzPrecondInv`, `Matrix.kaczmarzStepMat`, `Matrix.kaczmarzErrorOp`, `Matrix.kaczmarzRangeProj`, `Matrix.kaczmarzProjErrorOp`, `Matrix.kaczmarzNormOp`: splitting operators and projected error propagator.
- `Matrix.posDef_kaczmarzDiag`, `Matrix.isUnit_kaczmarzDiag_add_kaczmarzStrictLower`, `Matrix.kaczmarzCycleSweep_eq`, `Matrix.kaczmarzIter_sub_eq`: well-posedness and affine iteration equivalence.
- `Matrix.minPosSingularValue_kaczmarzNormOp_le_one`, `Matrix.l2_opNorm_kaczmarzProjErrorOp_eq`, `Matrix.norm_kaczmarzIter_sub_le`, `Matrix.norm_kaczmarzIter_sub_le_saturating`, `Matrix.norm_kaczmarzIter_sub_le_linear`: spectral norm equality and accumulated-error bounds.
- `Matrix.exists_kaczmarz_two_block_contraction_fin_two`, `Matrix.not_isUnit_kaczmarz_zero_gamma`, `Matrix.l2_opNorm_kaczmarzProjErrorOp_zero_stack`: non-vacuity and sharpness witnesses.

**Sources**: [Elfving 1980](https://doi.org/10.1007/bf01396365), *Block-iterative methods for consistent and inconsistent linear equations*; [Needell & Tropp 2013](https://doi.org/10.1016/j.laa.2012.12.022), *Paved with good intentions: Analysis of a randomized block Kaczmarz method*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*


### Block Krylov Subspaces, Block Arnoldi Decompositions, and Block FOM Projections

`PaperLib.NumericalAnalysis.LinearAlgebra.BlockKrylov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/BlockKrylov.lean) · 99 public theorems · 15 definitions · 1,247 lines

Block Krylov subspaces $\mathcal{K}_m(A, V_1)$, shift and affine invariance over commutative rings, block coordinate selectors and padded block matrix calculus, block upper-Hessenberg and $m$-step $p$-block Arnoldi decompositions, thick-restarted (deflated) block Arnoldi invariance on invariant subspaces, block Full Orthogonalization Method (FOM) Galerkin orthogonality and Frobenius residual norm identities, and concrete `Fin 2 × Fin 2` witnesses over `[RCLike 𝕜]`:

1. **Block Krylov subspaces & shift invariance (`Matrix.blockKrylovSubspace`)**: span of columns of $A^k V_1$ for $k < m$, step monotonicity, inductive step decomposition, shift invariance $\mathcal{K}_m(A - \tau I, V_1) = \mathcal{K}_m(A, V_1)$, and affine scaling invariance $\mathcal{K}_m(I - \tau A, V_1) = \mathcal{K}_m(A, V_1)$ for units $\tau$.
2. **Block coordinate selectors & padded block matrices**: canonical block selectors `Matrix.blockColProj`, `Matrix.firstBlockProj`, `Matrix.lastBlockProj`, column-block concatenation `Matrix.blockAppendCol`, top/bottom padding `Matrix.blockPadTop`, `Matrix.blockPadBottom`, `Matrix.blockEyePad`, and block extraction `Matrix.blockTopPart`, `Matrix.blockBottomPart` with `@[simp, grind =]` evaluation and multiplication identities.
3. **Block upper-Hessenberg & block Arnoldi decompositions (`Matrix.IsBlockHessenberg`, `Matrix.IsBlockArnoldiDecomp`)**: block upper-Hessenberg predicate, rectangular Hessenberg extension `Matrix.blockExtendHessenberg`, Galerkin compression $V^* A V = H$, shifted recurrence $(A - \tau I) V = [V, V_{\mathrm{next}}](\widetilde{H} - \tau \widetilde{I})$, and preconditioned recurrence $(I - \tau A) V = [V, V_{\mathrm{next}}](\widetilde{I} - \tau \widetilde{H})$.
4. **Thick-restarted block Arnoldi invariance & block FOM**: preservation of orthonormality and $A V_k^{\mathrm{new}} = V_{k+p}^{\mathrm{new}} \widetilde{H}_k^{\mathrm{new}}$ under $H$-invariant orthonormal subspaces $P$, general block FOM Galerkin orthogonality equivalence, residual collinearity and Frobenius norm identity, and concrete `Fin 2 × Fin 2` witnesses.

**Main declarations**

- `Matrix.blockKrylovSubspace`, `Matrix.blockKrylovSubspace_add_smul_one`, `Matrix.blockKrylovSubspace_sub_smul_one`, `Matrix.blockKrylovSubspace_one_sub_smul_le`, `Matrix.blockKrylovSubspace_one_sub_smul_of_isUnit`.
- `Matrix.blockColProj`, `Matrix.firstBlockProj`, `Matrix.lastBlockProj`, `Matrix.blockAppendCol`, `Matrix.blockPadTop`, `Matrix.blockPadBottom`, `Matrix.blockEyePad`, `Matrix.blockTopPart`, `Matrix.blockBottomPart`, `Matrix.blockExtendHessenberg`.
- `Matrix.IsBlockHessenberg`, `Matrix.IsBlockArnoldiDecomp`, `Matrix.IsBlockArnoldiDecomp.isUnitaryCols_append`, `Matrix.IsBlockArnoldiDecomp.mul_eq_append`, `Matrix.IsBlockArnoldiDecomp.conjTranspose_mul_mul`, `Matrix.IsBlockArnoldiDecomp.shift`, `Matrix.IsBlockArnoldiDecomp.shift_mul_eq_append`, `Matrix.IsBlockArnoldiDecomp.one_sub_smul_mul_eq_append`, `Matrix.blockRestartExt`, `Matrix.IsBlockArnoldiDecomp.deflatedRestart`.
- `Matrix.IsBlockFOMSol`, `Matrix.isBlockFOMSol_iff_projected`, `Matrix.blockFOM_residual_eq`, `Matrix.blockFOM_residual_frobenius_norm`, `Matrix.exists_isBlockArnoldiDecomp_and_not_fin_four`.

**Sources**: [O'Leary 1980](https://doi.org/10.1016/0024-3795(80)90247-5), *The block conjugate gradient algorithm and related methods*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Stewart 2002](https://doi.org/10.1137/s0895479800371529), *A Krylov-Schur Algorithm for Large Eigenproblems*; [Saad 2011](https://doi.org/10.1137/1.9781611970739), *Numerical Methods for Large Eigenvalue Problems*


### Block-Stacked SVD Compression and Subspace Pairing Symmetry

`PaperLib.NumericalAnalysis.LinearAlgebra.BlockSVDCompression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/BlockSVDCompression.lean) · 64 public theorems · 3 definitions · 966 lines

Reusable matrix-analytic theory for stacked block-row and block-column SVD compression over `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`) inside `namespace PaperLib.Matrix`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Matrix.elemNorm`: elementwise supremum norm `max_{i, j} ‖A i j‖` extracted from `Matrix.seminormedAddCommGroup` for simultaneous use with `Matrix.Norms.L2Operator`.
- `PaperLib.Matrix.blockRowMat`: horizontal concatenation `[K i₁ | K i₂ | ...]` of a matrix family `K : ι → Matrix m n α`.
- `PaperLib.Matrix.blockColMat`: vertical concatenation `[K i₁ ; K i₂ ; ...]` of a matrix family `K : ι → Matrix m n α`.

**Main results**

- `PaperLib.Matrix.l2_opNorm_sandwich_elemNorm`, `PaperLib.Matrix.l2_opNorm_sandwich_maxNorm`, `PaperLib.Matrix.l2_opNorm_sandwich_sharp_upper_fin_two`, `PaperLib.Matrix.l2_opNorm_sandwich_sharp_lower_fin_two`: elementwise max-norm vs spectral operator-norm sandwich and `Fin 2 × Fin 2` sharpness.
- `PaperLib.Matrix.elemNorm_blockRowMat_le_iff`, `PaperLib.Matrix.elemNorm_blockColMat_le_iff`, `PaperLib.Matrix.l2_opNorm_le_l2_opNorm_blockRowMat`, `PaperLib.Matrix.l2_opNorm_le_l2_opNorm_blockColMat`, `PaperLib.Matrix.l2_opNorm_mul_le_l2_opNorm_mul_blockRowMat`, `PaperLib.Matrix.l2_opNorm_mul_le_l2_opNorm_blockColMat_mul`: block stacking norm bounds and spectral residual dominance.
- `PaperLib.Matrix.singularValues_blockColMat_eq_blockRowMat_of_conjTranspose_equiv`, `PaperLib.Matrix.l2_opNorm_blockColMat_eq_blockRowMat_of_conjTranspose_equiv`, `PaperLib.Matrix.singularValues_blockColMat_eq_blockRowMat_of_transpose_equiv`, `PaperLib.Matrix.l2_opNorm_blockColMat_eq_blockRowMat_of_transpose_equiv`, `PaperLib.Matrix.exists_l2_opNorm_blockRowMat_ne_blockColMat_fin_two`: pairing symmetry and separation witness.
- `PaperLib.Matrix.coupled_svd_eq_of_factorization`, `PaperLib.Matrix.coupled_svd_eq_of_block_factorization`, `PaperLib.Matrix.l2_opNorm_isometry_le_one`, `PaperLib.Matrix.l2_opNorm_proj_le_one`, `PaperLib.Matrix.l2_opNorm_one_sub_proj_le_one`, `PaperLib.Matrix.sub_twoSided_compress_eq`, `PaperLib.Matrix.l2_opNorm_sub_twoSided_compress_le`, `PaperLib.Matrix.l2_opNorm_one_sub_proj_mul_le_of_svd_split`, `PaperLib.Matrix.l2_opNorm_one_sub_truncSvdProj_mul_blockRowMat_le`, `PaperLib.Matrix.l2_opNorm_blockColMat_mul_one_sub_truncSvdProj_le`, `PaperLib.Matrix.l2_opNorm_one_sub_proj_mul_blockRowMat_le_of_isUnitaryFullSVD`, `PaperLib.Matrix.l2_opNorm_blockColMat_mul_one_sub_proj_le_of_isUnitaryFullSVD`, `PaperLib.Matrix.l2_opNorm_truncSvdTol_sub_le`: coupled SVD identities, two-sided subspace compression bounds, and spectral truncation corollaries.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Hackbusch 2015](https://doi.org/10.1007/978-3-662-47324-5), *Hierarchical Matrices: Algorithms and Analysis*


### Coordinate Block Partitions and Randomized Row-Block Sketch Ensembles

`PaperLib.NumericalAnalysis.LinearAlgebra.BlockSketching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/BlockSketching.lean) · 107 public theorems · 20 definitions · 1,244 lines

For `A : Matrix m n ℝ` and embeddings `ι : ℓ ↪ m`, this module develops coordinate selection matrices, row submatrices, diagonal coordinate projectors, permuted contiguous row-block partitions, and canonical discrete `PMF` sketch ensembles realizing `Matrix.IsSketchLaw`:

1. **Coordinate selection matrices, row submatrices, and block projectors** (`Matrix.colSelectMatrix`, `Matrix.rowSubmatrix`, `Matrix.rowBlockProj`): isometry `I_{:,I}ᵀ I_{:,I} = 1`, injectivity of `colSelectMatrix`, projector `P_I = I_{:,I} I_{:,I}ᵀ`, positive definiteness of covering sums, and injectivity/rank/independence equivalences.
2. **Permuted contiguous row-block partitions of `Fin m`** (`Matrix.rowBlockCount`, `Matrix.permRowBlockSet`, `Matrix.permRowBlockNormSq`, `Matrix.permRowBlockWeight`): partition of `Fin m` into `⌈m / ℓ⌉` pairwise disjoint nonempty blocks of size `≤ ℓ`, subset-extension linear independence, and positive definiteness of spectral-norm-squared block-projector sums.
3. **Canonical `PMF` sketch laws** (`Matrix.weightedRowSketchPMF`, `Matrix.uniformRowSketchPMF`, `Matrix.rowNormSketchPMF`, `Matrix.uniformSubsetSketchPMF`, `Matrix.equalBlockEmbed`, `Matrix.fixedBlockSketchPMF`, `Matrix.fixedUniformBlockSketchPMF`, `Matrix.fixedNormBlockSketchPMF`, `Matrix.randomPermUniformBlockSketchPMF`, `Matrix.randomPermNormBlockSketchPMF`): admissibility (`Matrix.IsSketchLaw`), exact second-moment projector identities, unit Rayleigh constant `Λ_min = 1` for single-row Kaczmarz laws, and `[Nontrivial]` `2 × 2` witnesses.

**Main declarations**

- `Matrix.colSelectMatrix`, `Matrix.transpose_colSelectMatrix_mul_self`, `Matrix.norm_colSelectMatrix_toEuclideanLin`, `Matrix.colSelectMatrix_injective`, `Matrix.range_eq_of_colSelectMatrix_eq`, `Matrix.colSelectMatrix_inj_of_strictMono`, `Matrix.rowSubmatrix`, `Matrix.transpose_colSelectMatrix_mul`, `Matrix.mul_colSelectMatrix_transpose`, `Matrix.norm_transpose_mul_colSelectMatrix`, `Matrix.injective_transpose_mul_colSelectMatrix_iff_linearIndependent`, `Matrix.injective_transpose_mul_colSelectMatrix_iff_rank`, `Matrix.rowBlockProj`, `Matrix.colSelectMatrix_mul_transpose`, `Matrix.posDef_sum_smul_rowBlockProj`, `Matrix.posDef_sum_smul_colSelectMatrix_mul_transpose`.
- `Matrix.rowBlockCount`, `Matrix.permRowBlockSet`, `Matrix.existsUnique_mem_permRowBlockSet`, `Matrix.sum_rowBlockProj_permRowBlockSet`, `Matrix.linearIndependent_orderEmbOfFin_of_card_le`, `Matrix.permRowBlockNormSq`, `Matrix.permRowBlockWeight`, `Matrix.posDef_sum_permRowBlockWeight_smul_rowBlockProj`, `Matrix.posDef_avg_permRowBlockWeight_smul_rowBlockProj`.
- `Matrix.singleRowEmbed`, `Matrix.weightedRowSketchPMF`, `Matrix.uniformRowSketchPMF`, `Matrix.rowNormSketchPMF`, `Matrix.isSketchLaw_weightedRowSketchPMF`, `Matrix.isSketchLaw_uniformRowSketchPMF`, `Matrix.sketchRayleighMin_uniformRowSketchPMF`, `Matrix.uniformSubsetSketchPMF`, `Matrix.weighted_sum_uniformSubsetSketchPMF`, `Matrix.isSketchLaw_uniformSubsetSketchPMF`, `Matrix.equalBlockEmbed`, `Matrix.fixedBlockSketchPMF`, `Matrix.fixedUniformBlockSketchPMF`, `Matrix.equalBlockNormSq`, `Matrix.equalBlockNormPMF`, `Matrix.fixedNormBlockSketchPMF`, `Matrix.randomPermUniformBlockSketchPMF`, `Matrix.randomPermNormBlockSketchPMF`, `Matrix.isSketchLaw_fixedBlockSketchPMF`, `Matrix.isSketchLaw_fixedUniformBlockSketchPMF`, `Matrix.isSketchLaw_fixedNormBlockSketchPMF`, `Matrix.isSketchLaw_randomPermUniformBlockSketchPMF`, `Matrix.isSketchLaw_randomPermNormBlockSketchPMF`.

**Sources**: [Gower & Richtárik 2015](https://doi.org/10.1137/15m1025487), *Randomized Iterative Methods for Linear Systems*; [Needell & Tropp 2013](https://doi.org/10.1016/j.laa.2012.12.022), *Paved with good intentions: Analysis of a randomized block Kaczmarz method*; [Strohmer & Vershynin 2008](https://doi.org/10.1007/s00041-008-9030-4), *A Randomized Kaczmarz Algorithm with Exponential Convergence*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*


### Block Matrix Splittings, Block Jacobi / Gauss–Seidel / SGS Preconditioners, and Two-Pass Identity

`PaperLib.NumericalAnalysis.LinearAlgebra.BlockSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/BlockSplitting.lean) · 89 public theorems · 14 definitions · 963 lines

Algebraic, determinant, invertibility, symmetry, two-pass product, and block-tridiagonal theory for stationary block matrix splittings on dependently typed block index spaces `Σ p : P, ι p`:

1. **Diagonal block extraction & `D - L - U` block decomposition**: `Matrix.blockDiagExtract`, `Matrix.blockDiagPart'` (via `Matrix.blockDiagonal'`), `Matrix.blockStrictLowerNegPart`, `Matrix.blockStrictUpperNegPart`, block triangularity (`Matrix.BlockTriangular`), and the exact trichotomy identity `A = A.blockDiagPart' - A.blockStrictLowerNegPart - A.blockStrictUpperNegPart`.
2. **Block preconditioners, determinants, units, and SGS symmetry**: `Matrix.blockJacobiPrecond`, `Matrix.blockFGSPrecond`, `Matrix.blockBGSPrecond`, and `Matrix.blockSGSPrecond`, exact block determinant product formulas over any commutative ring `R`, characterization of `IsUnit` via blockwise invertibility `∀ p, IsUnit (A.blockDiagExtract p)`, explicit closed-form inverse `A.blockSGSPrecond⁻¹ = A.blockBGSPrecond⁻¹ * A.blockDiagPart' * A.blockFGSPrecond⁻¹`, and unconditional symmetry preservation `Matrix.isSymm_blockSGSPrecond`.
3. **Nonsingular block splittings & Two-Pass theorem**: `Matrix.isMatrixSplitting_blockJacobi`, `Matrix.isMatrixSplitting_blockFGS`, `Matrix.isMatrixSplitting_blockBGS`, `Matrix.blockSGSPrecond_sub_eq`, `Matrix.isMatrixSplitting_blockSGS`, the iteration-operator factorization `Matrix.one_sub_blockBGS_mul_one_sub_blockFGS` (`(1 - M_B⁻¹ * A) * (1 - M_F⁻¹ * A) = 1 - M_SGS⁻¹ * A`), and the vector sweep identity `Matrix.splittingStep_blockBGS_blockFGS`.
4. **Block-tridiagonal matrices & dependent-block witnesses**: `Matrix.IsBlockTridiagonal` with closure under transpose, addition, negation, and scalar multiplication, together with concrete non-vacuity and sharpness witnesses on `Fin 2 → Type` with blocks `Fin 2` and `Fin 1` (and `Fin 3` for block-tridiagonal separation).

**Main declarations**

- `Matrix.blockDiagExtract`, `Matrix.blockDiagPart'`, `Matrix.blockStrictLowerNegPart`, `Matrix.blockStrictUpperNegPart`, `Matrix.eq_blockDiagPart'_sub_blockStrictLowerNegPart_sub_blockStrictUpperNegPart`, `Matrix.blockDiagPart'_sub_self_eq_add`.
- `Matrix.blockJacobiPrecond`, `Matrix.blockFGSPrecond`, `Matrix.blockBGSPrecond`, `Matrix.blockSGSPrecond`, `Matrix.det_blockDiagPart'`, `Matrix.det_blockFGSPrecond`, `Matrix.det_blockBGSPrecond`, `Matrix.isUnit_blockDiagPart'_iff`, `Matrix.isUnit_blockFGSPrecond_iff`, `Matrix.isUnit_blockBGSPrecond_iff`, `Matrix.det_blockSGSPrecond_of_forall_isUnit`, `Matrix.isUnit_blockSGSPrecond_iff`, `Matrix.blockDiagPart'_inv`, `Matrix.blockSGSPrecond_inv`, `Matrix.isSymm_blockSGSPrecond`, `Matrix.isHermitian_blockSGSPrecond`.
- `Matrix.isMatrixSplitting_blockJacobi`, `Matrix.isMatrixSplitting_blockFGS`, `Matrix.isMatrixSplitting_blockBGS`, `Matrix.blockSGSPrecond_sub_eq`, `Matrix.isMatrixSplitting_blockSGS`, `Matrix.one_sub_blockBGS_mul_one_sub_blockFGS`, `Matrix.splittingStep_blockBGS_blockFGS`.
- `Matrix.IsBlockTridiagonal`, `Matrix.IsBlockTridiagonal.transpose`, `Matrix.IsBlockTridiagonal.add`, `Matrix.IsBlockTridiagonal.neg`, `Matrix.IsBlockTridiagonal.smul`.
- `Matrix.exists_blockSplitting_twoPass_witness`, `Matrix.exists_isUnit_not_isUnit_blockPreconds_witness`, `Matrix.exists_isBlockTridiagonal_and_not_witness`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Varga 2000](https://doi.org/10.1007/978-3-642-05156-2), *Matrix Iterative Analysis*; [Young 1971](https://doi.org/10.1016/c2013-0-11733-3), *Iterative Solution of Large Linear Systems*; [Axelsson 1994](https://doi.org/10.1017/cbo9780511624100), *Iterative Solution Methods*


### Block-Tridiagonal Linear Systems and Block-Thomas Elimination

`PaperLib.NumericalAnalysis.LinearAlgebra.BlockThomas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/BlockThomas.lean) · 55 public theorems · 9 definitions · 1,148 lines

Reusable theory of block-tridiagonal linear systems of `M + 1` blocks of size `ι × ι` over an arbitrary commutative ring `R`, together with the Block-Thomas (block tridiagonal matrix algorithm) forward sweep, backward substitution, reduced-system equivalence, unique solvability under unit pivots, full block-matrix invertibility equivalence, and concrete `Fin 2` active and singular-pivot sharpness witnesses. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Matrix.blockTridiagMatrix`: assembled `(M + 1) × (M + 1)` block-tridiagonal matrix of `ι × ι` blocks over `R`.
- `Matrix.IsBlockTridiagSol`: predicate characterizing a block vector solving the `(M + 1)`-block tridiagonal system with blocks `B`, `A`, `C` and right-hand side `d`.
- `Matrix.blockThomasPivot`, `Matrix.blockThomasR`, `Matrix.blockThomasY`: forward-sweep Schur pivots `P_m`, elimination multipliers `R_m = -P_m⁻¹ * C_m`, and modified right-hand sides `y_m`.
- `Matrix.blockThomasBack`, `Matrix.blockThomasSolve`: backward substitution from a terminal block and the complete Block-Thomas solver.

**Main results**

- **Matrix realization & linearity**: `Matrix.isBlockTridiagSol_iff_blockTridiagMatrix_mulVec`, `Matrix.isBlockTridiagSol_congr`, `Matrix.isBlockTridiagSol_zero`, `Matrix.IsBlockTridiagSol.add`, `Matrix.IsBlockTridiagSol.smul`, `Matrix.IsBlockTridiagSol.neg`, `Matrix.IsBlockTridiagSol.sub`.
- **Sweep recurrences & linearity**: `Matrix.blockThomasPivot_zero`, `Matrix.blockThomasPivot_succ`, `Matrix.blockThomasPivot_of_pos`, `Matrix.blockThomasR_zero_right`, `Matrix.blockThomasY_eq_zero_of_eq_zero`, `Matrix.blockThomasY_add_rhs`, `Matrix.blockThomasY_smul_rhs`, `Matrix.blockThomasY_neg_rhs`, `Matrix.blockThomasY_sub_rhs`, `Matrix.blockThomasBack_add`, `Matrix.blockThomasBack_smul`, `Matrix.blockThomasSolve_zero_rhs`, `Matrix.blockThomasSolve_add_rhs`, `Matrix.blockThomasSolve_smul_rhs`, `Matrix.blockThomasSolve_sub_rhs`, `Matrix.eq_blockThomasBack_iff_reduced`.
- **Equivalence, uniqueness & invertibility**: `Matrix.isBlockTridiagSol_iff_back_and_reduced`, `Matrix.isBlockTridiagSol_zero_iff_reduced`, `Matrix.isBlockTridiagSol_iff_eq_blockThomasSolve`, `Matrix.isBlockTridiagSol_blockThomasSolve`, `Matrix.eq_blockThomasSolve_of_isBlockTridiagSol`, `Matrix.existsUnique_isBlockTridiagSol_of_isUnit`, `Matrix.existsUnique_isBlockTridiagSol_fin_of_isUnit`, `Matrix.isUnit_blockTridiagMatrix_iff`, `Matrix.isUnit_blockTridiagMatrix_of_isUnit`.
- **Concrete `Fin 2` witnesses**: `Matrix.blockThomas_fin_two_active_witness`, `Matrix.blockThomas_singular_pivot_sharpness_witness`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Watkins 2002](https://doi.org/10.1002/0471249718), *Fundamentals of Matrix Computations*


### Inverse Block Rank, Vertex-Separator Schur Bounds, and Generalized Nyström Recovery

`PaperLib.NumericalAnalysis.LinearAlgebra.BlockTridiagonal.InverseBlockRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/BlockTridiagonal/InverseBlockRank.lean) · 29 public theorems · 0 definitions · 703 lines

This module develops four algebraic and rank-structural pillars underlying fast direct and randomized solvers for sparse partitioned and block-tridiagonal linear systems inside `namespace PaperLib.Matrix`:

1. **Fiedler–Markham and Gustafson–Robinson inverse block rank identities**: for an invertible `2 × 2` partitioned matrix `M = fromBlocks A B C D` over a field `K` with conformal inverse blocks `(W, X, Y, Z)`, the off-diagonal blocks conserve rank (`X.rank = B.rank`, `Y.rank = C.rank`), the opposite diagonal blocks obey exact rank-balance (complementary nullity) laws (`Fintype.card m + Z.rank = A.rank + Fintype.card n` and `W.rank + Fintype.card n = Fintype.card m + D.rank`), `Z` is invertible iff `A` is invertible, `W` is invertible iff `D` is invertible, and reindexing by `Equiv.sumCompl P` yields the complementary subset formulations for `(M⁻¹)_{P, Pᶜ}`, `(M⁻¹)_{Pᶜ, P}`, `(M⁻¹)_{Pᶜ, Pᶜ}`, and `(M⁻¹)_{P, P}`.
2. **Column/row support rank bounds and vertex-separator Schur-complement rank bounds**: clean finset column-support and row-support rank bounds (`rank_le_card_of_col_support_subset`, `rank_le_card_of_row_support_subset`), exact restriction of `L * N * R` to `(N)_{P, Pᶜ}` under separated coupling, and the vertex-separator off-diagonal Schur rank theorems (`rank_mul_inv_mul_le_card_col_separator`, `rank_mul_inv_mul_le_card_row_separator`) bounding `(L * M⁻¹ * R).rank ≤ Γ.card`.
3. **Matrix-free factored Schur-complement actions and exact generalized Nyström recovery**: forward and transpose matrix-free evaluations of `(D - B * M⁻¹ * C)` on sketch matrices via a factorization `M = L * U` (`sub_mul_inv_mul_of_eq_mul`, `transpose_sub_mul_inv_mul_of_eq_mul`, and their cascaded linear-solve forms), together with exact generalized Nyström recovery `(G * Ω) * (Ψᵀ * (G * Ω))⁻¹ * (Gᵀ * Ψ)ᵀ = G` over arbitrary commutative rings for factorized matrices `G = U * V` whenever `IsUnit (Ψᵀ * G * Ω)` (`generalized_nystrom_eq_of_eq_mul`) and over fields under `G.rank ≤ Fintype.card r` (`generalized_nystrom_eq_of_rank_le`).
4. **Concrete positive and sharpness witnesses over `ℚ`**: a `3 × 3` symmetric tridiagonal matrix over `ℚ` whose inverse has all nine entries strictly positive yet rank-`1` off-diagonal block on `{0}` vs `{1, 2}`, and a rank-`1` `2 × 2` matrix over `ℚ` with singular sketch `Ω = 0` where generalized Nyström recovery fails.

**Main results**

- `PaperLib.Matrix.rank_toBlocks₁₂_inv`, `PaperLib.Matrix.rank_toBlocks₂₁_inv`, `PaperLib.Matrix.rank_toBlocks₂₂_inv_add_card`, `PaperLib.Matrix.rank_toBlocks₁₁_inv_add_card`, `PaperLib.Matrix.finrank_ker_toBlocks₂₂_inv_eq`, `PaperLib.Matrix.finrank_ker_toBlocks₁₁_inv_eq`, `PaperLib.Matrix.isUnit_toBlocks₂₂_inv_iff`, `PaperLib.Matrix.isUnit_toBlocks₁₁_inv_iff`: Fiedler–Markham / Gustafson–Robinson `2 × 2` inverse block rank, nullity, and complementary invertibility theorems.
- `PaperLib.Matrix.rank_submatrix_inv_compl_right`, `PaperLib.Matrix.rank_submatrix_inv_compl_left`, `PaperLib.Matrix.rank_submatrix_inv_compl_compl_add_card`, `PaperLib.Matrix.rank_submatrix_inv_self_add_card`: complementary subset rank conservation and diagonal balance for `M⁻¹`.
- `PaperLib.Matrix.rank_le_card_of_col_support_subset`, `PaperLib.Matrix.rank_le_card_of_row_support_subset`, `PaperLib.Matrix.mul_mul_eq_submatrix_compl_mul`, `PaperLib.Matrix.rank_mul_inv_mul_le_rank_submatrix_compl`, `PaperLib.Matrix.rank_mul_inv_mul_le_card_col_separator`, `PaperLib.Matrix.rank_mul_inv_mul_le_card_row_separator`: support bounds and vertex-separator rank bounds for off-diagonal Schur-complement products `L * M⁻¹ * R`.
- `PaperLib.Matrix.sub_mul_inv_mul_of_eq_mul`, `PaperLib.Matrix.transpose_sub_mul_inv_mul_of_eq_mul`, `PaperLib.Matrix.sub_mul_inv_mul_eq_of_eq_mul_isUnit`, `PaperLib.Matrix.transpose_sub_mul_inv_mul_eq_of_eq_mul_isUnit`, `PaperLib.Matrix.isUnit_transpose_mul_of_isUnit_sketch`, `PaperLib.Matrix.isUnit_mul_of_isUnit_sketch`, `PaperLib.Matrix.generalized_nystrom_eq_of_eq_mul`, `PaperLib.Matrix.rank_eq_card_of_rank_le_of_isUnit_sketch`, `PaperLib.Matrix.generalized_nystrom_eq_of_rank_le`: matrix-free factored Schur actions and exact generalized Nyström sketch recovery.
- `PaperLib.Matrix.exists_tridiag_fin_three_inv_dense_offDiag_rank_one`, `PaperLib.Matrix.exists_singular_sketch_nystrom_ne`: concrete positive and sharpness witnesses over `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Fiedler-Markham off-diagonal inverse rank conservation and complementary diagonal rank balance, separator Schur rank bounds, matrix-free cascaded Schur actions, and exact generalized Nystrom recovery. (29 declarations; Fiedler & Markham 1986; Meurant 1992; Halko, Martinsson & Tropp 2011; Nakatsukasa 2020)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Fiedler & Markham 1986](https://doi.org/10.1016/0024-3795(86)90125-4), *Completing a matrix when certain entries of its inverse are specified*; [Meurant 1992](https://doi.org/10.1137/0613045), *A Review on the Inverse of Symmetric Tridiagonal and Block Tridiagonal Matrices*; [Halko, Martinsson & Tropp 2011](https://doi.org/10.1137/090771806), *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*; [Nakatsukasa 2020](https://doi.org/10.48550/arxiv.2009.11392), *Fast and stable randomized low-rank matrix approximation*


### Block-Tridiagonal Matrices, Sweeping Schur Complements, and the Block Thomas Solver

`PaperLib.NumericalAnalysis.LinearAlgebra.BlockTridiagonal.Sweeping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/BlockTridiagonal/Sweeping.lean) · 44 public theorems · 10 definitions · 1,446 lines

Flags: 1 formalization caveat

Heterogeneous `(m + 1)`-block tridiagonal matrices indexed by the dependent sigma type `Σ k : Fin (m + 1), ν k` (`ν : Fin (m + 1) → Type*`), their algebraic and structural properties, sweeping Schur-complement pivots, exact block LDU factorization, forward/backward block Thomas elimination, and positive-definiteness inheritance along the Schur sweep inside `namespace PaperLib.Matrix`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Matrix.blockTridiag`: `(m + 1)`-block tridiagonal matrix from diagonal blocks `D`, subdiagonal blocks `L`, and superdiagonal blocks `U`.
- `PaperLib.Matrix.blockTridiagSchur`: forward-sweeping Schur-complement pivot sequence.
- `PaperLib.Matrix.blockTridiagForward`, `PaperLib.Matrix.blockTridiagBackward`, `PaperLib.Matrix.blockTridiagSolve`: forward sweep, backward substitution, and combined block Thomas direct solver.
- `PaperLib.Matrix.blockTridiagUnitLower`, `PaperLib.Matrix.blockTridiagUnitUpper`: unit block lower and upper bidiagonal factors of the block LDU decomposition.

**Main results**

- `PaperLib.Matrix.blockTridiag_def`, `PaperLib.Matrix.blockTridiag_apply_same`, `PaperLib.Matrix.blockTridiag_apply_succ_castSucc`, `PaperLib.Matrix.blockTridiag_apply_castSucc_succ`, `PaperLib.Matrix.blockTridiag_apply_eq_zero`: blockwise entry evaluation API.
- `PaperLib.Matrix.transpose_blockTridiag`, `PaperLib.Matrix.conjTranspose_blockTridiag`, `PaperLib.Matrix.isSymm_blockTridiag_iff`, `PaperLib.Matrix.isHermitian_blockTridiag_iff`: transpose, conjugate transpose, symmetry, and Hermitian characterizations.
- `PaperLib.Matrix.blockTridiag_mulVec_zero_blocks`, `PaperLib.Matrix.blockTridiag_mulVec_zero`, `PaperLib.Matrix.blockTridiag_mulVec_castSucc_succ`, `PaperLib.Matrix.blockTridiag_mulVec_last`: blockwise matrix-vector product identities.
- `PaperLib.Matrix.blockTridiag_eq_mul_blockDiagonal'_mul`, `PaperLib.Matrix.inv_blockDiagonal'_blockTridiagSchur`, `PaperLib.Matrix.blockTridiagUnitLower_mul_blockDiagonal'_mulVec_eq_iff`, `PaperLib.Matrix.blockTridiagUnitUpper_mulVec_eq_iff`: exact unit-lower / block-diagonal / unit-upper factorization, block-diagonal pivot inverse, and bidiagonal sweep equivalences.
- `PaperLib.Matrix.det_blockTridiag_eq_prod_schur`, `PaperLib.Matrix.isUnit_blockTridiag_of_isUnit_schur`, `PaperLib.Matrix.blockTridiag_mulVec_eq_iff`, `PaperLib.Matrix.blockTridiag_mulVec_blockTridiagSolve`, `PaperLib.Matrix.blockTridiagSolve_mulVec`, `PaperLib.Matrix.inv_blockTridiag_mulVec`: determinant product formula, nonsingularity, and two-sided inverse/solvability identities under invertible Schur pivots.
- `PaperLib.Matrix.posDef_blockTridiagSchur`, `PaperLib.Matrix.blockTridiag_mulVec_eq_iff_of_posDef`, `PaperLib.Matrix.det_blockTridiag_pos_and_eq_prod_of_posDef`: every sweeping Schur pivot of a positive-definite block-tridiagonal matrix is positive definite, giving unconditional solvability and positive determinant product.

**Literature-linked results**

- *theorem, exact match* — Block LDU factorization, determinant pivot-product formula, unique solvability equivalence for block Thomas elimination, and positive-definiteness inheritance along the Schur sweep. (44 declarations; Meurant 1992; Heller 1976; Rossi & Toivanen 1999; Golub & Van Loan 2013)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Meurant 1992](https://doi.org/10.1137/0613045), *A Review on the Inverse of Symmetric Tridiagonal and Block Tridiagonal Matrices*; [Heller 1976](https://doi.org/10.1137/0713042), *Some Aspects of the Cyclic Reduction Algorithm for Block Tridiagonal Linear Systems*; [Rossi & Toivanen 1999](https://doi.org/10.1137/s1064827597317016), *A Parallel Fast Direct Solver for Block Tridiagonal Systems with Separable Matrices of Arbitrary Dimension*


### Matrices over Inner Product Spaces, Thin SVD, and Pseudoinverse Cross Interpolation

`PaperLib.NumericalAnalysis.LinearAlgebra.BochnerMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/BochnerMatrix.lean) · 128 public theorems · 19 definitions · 1,442 lines

Linear algebra, $\ell_2(H)$ Frobenius geometry, thin SVD, canonical Moore–Penrose pseudoinverse, one-sided cross interpolation, and Eckart–Young–Mirsky optimality for `Matrix m n H` over an arbitrary (possibly infinite-dimensional, not necessarily complete) inner product space `H`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Matrix.bochnerLeftMul`, `Matrix.bochnerRightMul`, `Matrix.rowSelectMatrix`, `Matrix.bochnerVecInner`, `Matrix.bochnerNorm`, `Matrix.bochnerAdjointVec`, `Matrix.bochnerAdjointMul`, `Matrix.IsBochnerOrthonormalCols`, `Matrix.bochnerColSpan`, `Matrix.bochnerColRank`, `Matrix.bochnerRowRank`.
- `Matrix.BochnerThinSVD`, `Matrix.canonicalBochnerThinSVD`, `Matrix.bochnerSingularValues`, `Matrix.bochnerPinv`, `Matrix.bochnerPinvMul`, `Matrix.BochnerThinSVD.trunc`, `Matrix.bochnerLpWitness`.

**Main results**

- `Matrix.bochnerLeftMul_mul`, `Matrix.bochnerRightMul_mul`, `Matrix.bochnerRightMul_bochnerLeftMul`, `Matrix.bochnerLeftMul_rowSelectMatrix`, `Matrix.bochnerRightMul_transpose_rowSelectMatrix`, `Matrix.bochnerNorm_eq_frobenius_norm`, `Matrix.posSemidef_bochnerAdjointMul_self`, `Matrix.IsBochnerOrthonormalCols.bochnerNorm_bochnerRightMul`, `Matrix.sq_bochnerNorm_sub_bochnerRightMul_proj`.
- `Matrix.nonempty_bochnerThinSVD`, `Matrix.BochnerThinSVD.σ_eq_bochnerSingularValues`, `Matrix.BochnerThinSVD.bochnerPinvMul_eq`, `Matrix.bochnerRightMul_bochnerPinvMul_self`, `Matrix.bochnerAdjointMul_sub_bochnerRightMul_bochnerPinvMul`, `Matrix.bochnerPinvMul_eq_pinv_mul`.
- `Matrix.exists_finset_bochnerRightMul_eq`, `Matrix.exists_fin_colSelect_bochnerRightMul_eq`, `Matrix.bochnerColRank_bochnerLeftMul_bochnerRightMul_le`, `Matrix.bochnerColRank_submatrix_le`, `PaperLib.Matrix.bochnerColRank_bochnerRightMul_le_rank`, `PaperLib.Matrix.bochnerColRank_trunc_eq_min`, `Matrix.eq_bochnerRightMul_bochnerPinvMul_submatrix_iff`, `Matrix.sum_sq_bochnerSingularValues_le_sq_bochnerNorm_sub_of_colRank_le`.
- `Matrix.bochnerColRank_bochnerLpWitness`, `Matrix.bochnerRowRank_bochnerLpWitness`, `Matrix.bochnerColRank_ne_bochnerRowRank_bochnerLpWitness`, `Matrix.exists_bochnerColRank_ne_bochnerRowRank_lp`, `Matrix.bochnerLpWitness_cross_eq`, `Matrix.bochnerLpWitness_cross_ne`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Brand's Incremental Singular Value Decomposition Update

`PaperLib.NumericalAnalysis.LinearAlgebra.BrandSVDUpdate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/BrandSVDUpdate.lean) · 14 public theorems · 2 definitions · 303 lines

This module formalizes Brand's algebraic and numerical rank-`n` update for real compact singular value decompositions `X + A * Bᵀ` inside `namespace Matrix`, built on top of `Matrix.CompactSVD` (`PaperLib.Analysis.Matrix.CompactSVD`), block concatenation and orthogonal-complement APIs (`Matrix.colAppend`, `Matrix.diagAppend`, `Matrix.orthComplCols`, `Matrix.IsOrthonormalCols.colAppend`) from `PaperLib.NumericalAnalysis.LinearAlgebra.IncrementalSVD`, and thin QR / orthogonal-complement APIs from `PaperLib.NumericalAnalysis.LinearAlgebra.Householder`, `PaperLib.LinearAlgebra.TensorProduct.Rank`, and `PaperLib.Analysis.Matrix.SingularSubspacePerturbation`.

**Main declarations**

- `Matrix.orthComplCols_eq_one_sub_mul`: bridges `Matrix.orthComplCols U A` from `IncrementalSVD` to `(1 - U * Uᵀ) * A`.
- `Matrix.exists_orth_compl_thin_qr`: existence of an orthonormal QR factorization `(1 - U * Uᵀ) * A = Q_A * R_A` with `Uᵀ * Q_A = 0` and nonnegative upper-triangular diagonal on `R_A` whenever `r + n ≤ m` (reusing `Matrix.isUnitaryCols_real_iff_isOrthonormalCols` from `PaperLib.LinearAlgebra.TensorProduct.Rank`; complementary to the rank-adaptive unconditional `Matrix.exists_orthComplCols_factor` in `IncrementalSVD`).
- `Matrix.brandUpperFactor`, `Matrix.brandUpperFactor_def`, `Matrix.brandUpperFactor_apply_castAdd_castAdd`, `Matrix.brandUpperFactor_apply_castAdd_natAdd`, `Matrix.brandUpperFactor_apply_natAdd_castAdd`, `Matrix.brandUpperFactor_apply_natAdd_natAdd`, `Matrix.colAppend_mul_brandUpperFactor`, `Matrix.brandMiddleMatrix`, `Matrix.brandMiddleMatrix_def`: Brand upper-triangular block factor `K_A = [[1, Uᵀ * A], [0, R_A]]` and `(r + n) × (r + n)` middle update matrix `M_S = K_A * diagAppend (diagonal D) 1 * K_Bᵀ`.
- `Matrix.brand_add_mul_transpose_eq`, `Matrix.brand_compactSVD_update`, `Matrix.exists_brand_svd_update`: exact Brand rank-`n` decomposition identity, updated `CompactSVD` construction, and constructive existence of an ordered rank-`(r + n)` compact SVD of `X + A * Bᵀ` using `Matrix.colAppend`.
- `Matrix.symmetric_brandMiddleMatrix_isSymm`, `Matrix.symmetric_brandMiddleMatrix_posSemidef`: symmetry and positive semidefiniteness of `brandMiddleMatrix` under symmetric PSD updates.

**Sources**: [Brand 2005](https://doi.org/10.1016/j.laa.2005.07.021), *Fast low-rank modifications of the thin singular value decomposition*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*


### Butterfly Matrix Factorization and Complementary Low-Rank Oscillatory Kernels

`PaperLib.NumericalAnalysis.LinearAlgebra.ButterflyFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ButterflyFactorization.lean) · 58 public theorems · 27 definitions · 1,051 lines

Algebraic, analytic, and complexity foundations for multilevel butterfly matrix factorizations and complementary low-rank oscillatory kernel approximations: contiguous block-diagonal assembly `Matrix.blockDiagonalFin`, two-step MVT mixed-partial bounds and rank-`≤ r` Taylor-separated approximations `separablePhaseApprox`, and multilevel butterfly factorizations `Matrix.ButterflyFactors` (`toMatrix`, `leftFactorAt`, `rightFactorAt`, telescoping identity `toMatrix_eq_mid`, middle-block rank-`≤ r` bound, `Asymptotics.IsBigO` complexity, and `Fin 4` witnesses).

**Main declarations**

- `Matrix.blockDiagonalFin`, `Matrix.blockDiagonalFin_def`, `Matrix.blockDiagonalFin_apply`, `Matrix.blockDiagonalFin_apply_finProd`, `Matrix.blockDiagonalFin_zero`, `Matrix.blockDiagonalFin_one`, `Matrix.blockDiagonalFin_add`, `Matrix.blockDiagonalFin_mul`, `Matrix.blockDiagonalFin_conjTranspose`, `Matrix.blockDiagonalFin_transpose`, `Matrix.blockDiagonalFin_mulVec`, `Matrix.blockDiagonalFin_mulVec_finProd`, `Matrix.phaseSliceLeft`, `Matrix.phaseSliceRight`, `Matrix.phaseRemainder`, `Matrix.abs_phaseRemainder_le`, `Matrix.norm_cexp_sub_separable_le`, `Matrix.separablePhaseApprox`, `Matrix.rank_separablePhaseApprox_le`, `Matrix.norm_cexp_sub_separablePhaseApprox_le`, `Matrix.ButterflyFactors`, `Matrix.ButterflyFactors.transferLeftMat`, `Matrix.ButterflyFactors.transferRightMat`, `Matrix.ButterflyFactors.switchMat`, `Matrix.ButterflyFactors.toMatrix`, `Matrix.ButterflyFactors.leftBlockAt`, `Matrix.ButterflyFactors.rightBlockAt`, `Matrix.ButterflyFactors.leftFactorAt`, `Matrix.ButterflyFactors.rightFactorAt`, `Matrix.ButterflyFactors.leftFactorAt_eq_succ_mul`, `Matrix.ButterflyFactors.rightFactorAt_eq_succ_mul`, `Matrix.ButterflyFactors.toMatrix_eq_mid`, `Matrix.midBlock`, `Matrix.ButterflyFactors.midBlock_toMatrix`, `Matrix.ButterflyFactors.rank_midBlock_toMatrix_le`, `Matrix.ButterflyFactors.ParamIndex`, `Matrix.ButterflyFactors.coordEquiv`, `Matrix.butterflyDim`, `Matrix.butterflyParamCount`, `Matrix.ButterflyFactors.card_paramIndex_eq`, `Matrix.butterflyMatVecFlops`, `Matrix.butterflyMatMatFlops`, `Matrix.butterflyParamCount_le`, `Matrix.butterflyParamCount_isBigO`, `Matrix.butterflyMatVecFlops_isBigO`, `Matrix.butterflyMatMatFlops_isBigO`, `Matrix.exists_butterflyFactors_ne_zero_fin_four`, `Matrix.not_exists_butterflyFactors_one_fin_four`.

**Sources**: [Candès, Demanet & Ying 2009](https://doi.org/10.1137/080734339), *A Fast Butterfly Algorithm for the Computation of Fourier Integral Operators*; [Hackbusch 2015](https://doi.org/10.1007/978-3-662-47324-5), *Hierarchical Matrices: Algorithms and Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Chebyshev Matrix Inverse Approximation and Axelsson Spectral-Norm Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.ChebyshevInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ChebyshevInverse.lean) · 67 public theorems · 8 definitions · 1,445 lines

Shifted Chebyshev polynomial approximations to the inverse $X^{-1}$ of a real symmetric positive definite matrix $X$ whose spectrum lies in $[\mu', \ell']$ ($0 < \mu' \le \ell'$), together with the rescaled approximation on general $[\mu, \ell]$, the matrix-vector product evaluator via the Chebyshev three-term recurrence, Axelsson's geometric spectral-norm error bound, and sharp `Fin 2` non-vacuity and boundary-violation witnesses.

**Main declarations**

- `Matrix.chebyshevInvCoeff`, `Matrix.chebyshevInvCoeff_zero`, `Matrix.chebyshevInvCoeff_succ`, `Matrix.chebyshevInvCoeff_scaled`: Chebyshev series coefficients $c_k(\mu', \ell')$ for $\lambda^{-1}$ on $[\mu', \ell']$.
- `Matrix.chebyshevInvPoly`, `Matrix.chebyshevInvPoly_eval`, `Matrix.natDegree_chebyshevInvPoly_le`: shifted Chebyshev inverse polynomial of degree at most `K`.
- `Matrix.chebyshev_T_geom_partialSum_eq`, `Matrix.hasSum_chebyshevInvCoeff_mul_T`, `Matrix.abs_inv_sub_chebyshevInvPoly_eval_le`, `Matrix.abs_inv_sub_chebyshevInv_eval_le`: finite telescoping identity, infinite Chebyshev expansion of $\lambda^{-1}$, and Axelsson's uniform scalar error bound on $[\mu', \ell']$.
- `Matrix.chebyshevAffineMat`, `Matrix.chebyshevInvApprox`, `Matrix.chebyshevInvApproxScaled`, `Matrix.chebyshevInvApprox_eq_aeval`, `Matrix.chebyshevInvApproxScaled_eq_chebyshevInvApprox`: shifted matrix Chebyshev inverse approximant and its rescaled counterpart on $[\mu, \ell]$.
- `Matrix.chebyshevVecIter`, `Matrix.chebyshevInvMulVec`, `Matrix.chebyshevInvMulVecScaled`, `Matrix.chebyshevInvMulVec_eq_mulVec`, `Matrix.chebyshevInvMulVecScaled_eq_mulVec`: matrix-vector product evaluators via the Chebyshev three-term recurrence and their exact equivalence with matrix-vector multiplication.
- `Matrix.IsHermitian.smul_one_le_iff_le_eigenvalues`, `Matrix.IsHermitian.le_smul_one_iff_eigenvalues_le`, `Matrix.IsHermitian.smul_one_le_iff_le_minEigenvalue`, `Matrix.IsHermitian.le_smul_one_iff_maxEigenvalue_le`, `Matrix.IsHermitian.l2_opNorm_inv_le_of_smul_one_le`, `Matrix.l2_opNorm_inv_sub_chebyshevInvApprox_le_of_eigenvalues`, `Matrix.l2_opNorm_inv_sub_chebyshevInvApprox_le`, `Matrix.l2_opNorm_inv_sub_chebyshevInvApprox_le_of_extremeEigenvalues`, `Matrix.l2_opNorm_inv_sub_chebyshevInvApproxScaled_le`, `Matrix.l2_opNorm_inv_sub_chebyshevInvApproxScaled_le_div`: Loewner-order spectral bridges and Axelsson's matrix spectral-norm bounds.
- `Matrix.chebyshevInvApprox_fin_two_diag_witness`, `Matrix.chebyshevInvApprox_fin_two_nondiag_witness`, `Matrix.chebyshevInvApprox_fin_two_sharpness_witness`: concrete `Fin 2` equality-attaining non-vacuity witnesses (`diagonal ![1, 4]` at `K = 0, 1, 2` and a non-diagonal symmetric witness) and hypothesis-violation sharpness counterexamples.

**Sources**: [Axelsson 1994](https://doi.org/10.1017/cbo9780511624100), *Iterative Solution Methods*; [Mason & Handscomb 2002](https://doi.org/10.1201/9781420036114), *Chebyshev Polynomials*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*


### Polynomial Smoothers, Horner/Richardson Recursions, and Shifted Chebyshev Residuals

`PaperLib.NumericalAnalysis.LinearAlgebra.ChebyshevSmoother` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ChebyshevSmoother.lean) · 41 public theorems · 8 definitions · 680 lines

General theory of fixed polynomial smoothers $p(M^{-1} A) M^{-1} b$, their Horner and non-stationary preconditioned Richardson evaluations, weighted Jacobi specialization, and shifted Chebyshev residual polynomials on $[\alpha, \beta]$ ($0 < \alpha < \beta$) with their exact nodal product factorization and uniform minimax bound.

**Main declarations**

- `Matrix.polySmootherApply`, `Matrix.sub_polySmootherApply_eq_residualPoly`, `Matrix.inv_mulVec_sub_polySmootherApply`.
- `Matrix.hornerSmootherIter`, `Matrix.hornerSmootherIter_eq_sum`, `Matrix.hornerSmootherIter_eq_aeval`.
- `Matrix.richardsonSmootherIter`, `Matrix.richardsonCorrectionPoly`, `Matrix.richardsonCorrectionPoly_mem_degreeLT`, `Matrix.one_sub_X_mul_richardsonCorrectionPoly`, `Matrix.richardsonSmootherIter_eq_polySmootherApply`, `Matrix.sub_richardsonSmootherIter_eq_aeval_prod`, `Matrix.sub_richardsonSmootherIter_eq_noncommProd`, `Matrix.sub_richardsonSmootherIter_const`.
- `Polynomial.chebyshevAffineMap`, `Polynomial.chebyshevResidualPoly`, `Polynomial.chebyshevRoot`, `Polynomial.chebyshevWeight`, `Polynomial.one_lt_chebyshev_T_eval_ratio`, `Polynomial.chebyshevResidualPoly_eval_zero`, `Polynomial.natDegree_chebyshevResidualPoly`, `Polynomial.chebyshevResidualPoly_mem_residualPolySet`, `Polynomial.chebyshevRoot_mem_Ioo`, `Polynomial.chebyshevRoot_pos`, `Polynomial.chebyshevRoot_injOn`, `Polynomial.chebyshevResidualPoly_eval_chebyshevRoot`, `Polynomial.chebyshevResidualPoly_eq_prod`, `Polynomial.chebyshevResidualPoly_ratio_eq_prod`, `Polynomial.abs_eval_chebyshevResidualPoly_le`.
- `Polynomial.chebyshevResidualPoly_deg_two_witness`, `Matrix.chebyshev_richardson_smoother_fin_two_witness`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Axelsson 1994](https://doi.org/10.1017/cbo9780511624100), *Iterative Solution Methods*; [Mason & Handscomb 2002](https://doi.org/10.1201/9781420036114), *Chebyshev Polynomials*


### Randomized Cholesky QR and Distributed Block-Row Orthogonalization

`PaperLib.NumericalAnalysis.LinearAlgebra.CholeskyQR.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/CholeskyQR/Basic.lean) · 22 public theorems · 3 definitions · 547 lines

For real matrices, this module develops:

- **Gated thin QR factorization (`PaperLib.Matrix.thinQR`)**: canonical choice of `(Q₁, R₁)` for `A : Matrix (Fin m) (Fin n) ℝ` (`n ≤ m`) with `Q₁.IsUnitaryCols`, `R₁.IsUpperTriangular`, `0 ≤ R₁ j j`, `Q₁ * R₁ = A`, strict diagonal positivity and invertibility when `A.rank = n`, and positive-diagonal uniqueness (`PaperLib.Matrix.thinQR_eq_of_factorization`).
- **Gated upper-triangular Cholesky factorization (`PaperLib.Matrix.choleskyUpper`)**: transpose of the minimal Cholesky factor `hH.minimalCholeskyᵀ` for `hH : H.PosSemidef`, with upper triangularity, nonnegative diagonal, Gram reconstruction `(choleskyUpper hH)ᵀ * choleskyUpper hH = H`, and diagonal positivity and invertibility when `H.PosDef`.
- **Randomized Cholesky QR (`PaperLib.Matrix.randomizedCholeskyQR`)**: two-stage preconditioned Cholesky QR procedure `Pbar = (P * R₁⁻¹) * R₂⁻¹` using a sketch `S : Matrix (Fin k) (Fin m) ℝ` (`r ≤ k`), proving column orthonormality (`PaperLib.Matrix.isUnitaryCols_randomizedCholeskyQR`) and exact agreement with thin QR (`PaperLib.Matrix.randomizedCholeskyQR_eq_thinQR_Q`) whenever `(S * P).mulVec` is injective, entrywise equivalence with two-pass distributed block-row all-reduce orthogonalization (`PaperLib.Matrix.randomizedCholeskyQR_blockRow_eq`), and explicit full-rank and rank-deficient witnesses.

**Main definitions**

- `PaperLib.Matrix.thinQR`
- `PaperLib.Matrix.choleskyUpper`
- `PaperLib.Matrix.randomizedCholeskyQR`

**Main results**

- `PaperLib.Matrix.thinQR_def`, `PaperLib.Matrix.thinQR_Q_isUnitaryCols`, `PaperLib.Matrix.thinQR_R_isUpperTriangular`, `PaperLib.Matrix.thinQR_R_diag_nonneg`, `PaperLib.Matrix.thinQR_mul`, `PaperLib.Matrix.thinQR_R_diag_pos`, `PaperLib.Matrix.thinQR_R_isUnit`, `PaperLib.Matrix.thinQR_eq_of_factorization`.
- `PaperLib.Matrix.choleskyUpper_def`, `PaperLib.Matrix.choleskyUpper_isUpperTriangular`, `PaperLib.Matrix.choleskyUpper_diag_nonneg`, `PaperLib.Matrix.transpose_choleskyUpper_mul_self`, `PaperLib.Matrix.choleskyUpper_diag_pos_of_posDef`, `PaperLib.Matrix.choleskyUpper_isUnit_of_posDef`, `PaperLib.Matrix.choleskyUpper_congr`.
- `PaperLib.Matrix.randomizedCholeskyQR_def`, `PaperLib.Matrix.randomizedCholeskyQR_congr`, `PaperLib.Matrix.isUnitaryCols_randomizedCholeskyQR`, `PaperLib.Matrix.randomizedCholeskyQR_eq_thinQR_Q`, `PaperLib.Matrix.randomizedCholeskyQR_blockRow_eq`, `PaperLib.Matrix.randomizedCholeskyQR_fin_three_by_two_eq`, `PaperLib.Matrix.exists_randomizedCholeskyQR_not_isUnitaryCols_of_rankDeficient`.

**Literature-linked results**

- *theorem, exact match* — Uniqueness of positive-diagonal thin QR, Gram Cholesky reconstruction, column orthonormality and canonical thin-QR agreement of randomizedCholeskyQR under injective sketching, and distributed block-row equivalence. (22 declarations; Fukaya, Kannan, Nakatsukasa et al. 2020; Halko, Martinsson & Tropp 2011; Golub & Van Loan 2013; Trefethen & Bau 1997)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Fukaya, Kannan, Nakatsukasa et al. 2020](https://doi.org/10.1137/18m1218212), *Shifted Cholesky QR for Computing the QR Factorization of Ill-Conditioned Matrices*; [Halko, Martinsson & Tropp 2011](https://doi.org/10.1137/090771806), *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*


### Optimal Frobenius Circulant Preconditioners

`PaperLib.NumericalAnalysis.LinearAlgebra.CirculantPreconditioner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/CirculantPreconditioner.lean) · 84 public theorems · 7 definitions · 964 lines

Flags: 2 formalization caveats

This module develops Tony F. Chan's (1988) optimal Frobenius-norm circulant preconditioner $c(A)$ for square matrices `Matrix (Fin n) (Fin n) K`: the circulant submodule and its explicit linear parameterization, algebraic equivariance and normality of Chan's cyclic-diagonal-averaging operator, Frobenius orthogonal projection and unique global optimality over `RCLike` fields, Chan's two-term Toeplitz formula, Loewner and positive-definiteness preservation via unitary cyclic shift averaging, and Tikhonov-damped normal circulant preconditioning. All public declarations live in `namespace PaperLib` (`PaperLib.Matrix.*`) and all results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Matrix.circulantLinearMap`: `R`-linear parameterization `(Fin n → R) →ₗ[R] Matrix (Fin n) (Fin n) R` sending `v ↦ Matrix.circulant v`.
- `PaperLib.Matrix.circulantSubmodule`: `R`-submodule of column-circulant `n × n` matrices.
- `PaperLib.Matrix.circulantLinearEquiv`: `R`-linear equivalence `(Fin n → R) ≃ₗ[R] circulantSubmodule R n` with zeroth-column inverse.
- `PaperLib.Matrix.chanCirculantVec`, `PaperLib.Matrix.chanCirculant`: Chan's cyclic-diagonal average vector and optimal circulant preconditioner `c(A)`.
- `PaperLib.Matrix.chanCirculantLinearMap`: `K`-linear endomorphism bundling `chanCirculant`.
- `PaperLib.Matrix.cyclicShiftMatrix`: cyclic down-shift permutation matrix `P_s`.

**Main results**

- **Circulant subspace**: `PaperLib.Matrix.circulantLinearMap_injective`, `PaperLib.Matrix.mem_circulantSubmodule_iff_circulant_col_zero`, `PaperLib.Matrix.finrank_circulantSubmodule`, `PaperLib.Matrix.one_mem_circulantSubmodule`, `PaperLib.Matrix.mul_mem_circulantSubmodule`, `PaperLib.Matrix.transpose_mem_circulantSubmodule`, `PaperLib.Matrix.conjTranspose_mem_circulantSubmodule`, `PaperLib.Matrix.mul_comm_of_mem_circulantSubmodule`, `PaperLib.Matrix.isToeplitz_circulant`, `PaperLib.Matrix.isToeplitz_of_mem_circulantSubmodule`.
- **Chan's circulant operator**: `PaperLib.Matrix.chanCirculant_circulant`, `PaperLib.Matrix.chanCirculant_idem`, `PaperLib.Matrix.chanCirculant_eq_self_iff`, `PaperLib.Matrix.chanCirculant_diagonal`, `PaperLib.Matrix.chanCirculant_one`, `PaperLib.Matrix.trace_chanCirculant`, `PaperLib.Matrix.transpose_chanCirculant`, `PaperLib.Matrix.IsSymm.chanCirculant`, `PaperLib.Matrix.conjTranspose_chanCirculant`, `PaperLib.Matrix.IsHermitian.chanCirculant`, `PaperLib.Matrix.chanCirculant_mul_comm`, `PaperLib.Matrix.conjTranspose_chanCirculant_mul_self`.
- **Frobenius optimality**: `PaperLib.Matrix.frobenius_inner_circulant`, `PaperLib.Matrix.frobenius_norm_sq_circulant`, `PaperLib.Matrix.frobenius_inner_chanCirculant_circulant`, `PaperLib.Matrix.frobenius_inner_sub_chanCirculant_circulant`, `PaperLib.Matrix.frobenius_norm_sub_sq_of_mem_circulantSubmodule`, `PaperLib.Matrix.frobenius_norm_sub_circulant_sq`, `PaperLib.Matrix.frobenius_norm_sq_eq_chanCirculant_add_sub`, `PaperLib.Matrix.frobenius_norm_chanCirculant_le`, `PaperLib.Matrix.frobenius_norm_chanCirculant_eq_iff`, `PaperLib.Matrix.frobenius_norm_sub_chanCirculant_le_of_mem`, `PaperLib.Matrix.isLeast_frobenius_norm_sub_chanCirculant`, `PaperLib.Matrix.frobenius_norm_sub_le_chanCirculant_iff`, `PaperLib.Matrix.frobenius_norm_sub_eq_chanCirculant_iff`.
- **Toeplitz, positivity & Tikhonov**: `PaperLib.Matrix.chanCirculantVec_toeplitz`, `PaperLib.Matrix.chanCirculantVec_toeplitz_zero`, `PaperLib.Matrix.chanCirculant_toeplitz_diag`, `PaperLib.Matrix.chanCirculant_eq_smul_sum_cyclicShiftMatrix`, `PaperLib.Matrix.PosSemidef.chanCirculant`, `PaperLib.Matrix.chanCirculant_mono`, `PaperLib.Matrix.PosDef.chanCirculant`, `PaperLib.Matrix.PosDef.isUnit_chanCirculant`, `PaperLib.Matrix.chanCirculant_gram_add_smul_one_mem_circulantSubmodule`, `PaperLib.Matrix.posDef_conjTranspose_chanCirculant_mul_self_add_sq_smul_one`, `PaperLib.Matrix.isUnit_conjTranspose_chanCirculant_mul_self_add_sq_smul_one`.

**Literature-linked results**

- *theorem, exact match* — Proves the cyclic-shift averaging representation, global Frobenius optimality, positive-semidefiniteness/Loewner/positive-definiteness preservation, and invertibility of Chan's optimal circulant preconditioner. (7 declarations; Chan 1988; Ng 2004)

**Sources**: [Chan 1988](https://doi.org/10.1137/0909051), *An Optimal Circulant Preconditioner for Toeplitz Systems*; [Ng 2004](https://doi.org/10.1093/oso/9780198504207.001.0001), *Iterative Methods for Toeplitz Systems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Spatial Hypercubes, Abstract Cluster Trees, and Dyadic Bisection Trees

`PaperLib.NumericalAnalysis.LinearAlgebra.ClusterTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ClusterTree.lean) · 100 public theorems · 27 definitions · 1,419 lines

Foundational geometric and combinatorial infrastructure for hierarchical ($\mathcal{H}$-matrix and multipole) cluster trees on point clouds in `EuclideanSpace ℝ (Fin d)`:

1. **Hypercubes, admissibility, and spatial bisection (`ClusterTree.Box`, `ClusterTree.gridCoord`)**:
- Axis-aligned closed hyperboxes `Box d` with lower/upper corners `lo hi : Fin d → ℝ`, set realization `Box.toSet`, Euclidean diameter `Box.diam`, inter-box distance `Box.dist`, uniform hypercubes `Box.cube`, and $\eta$-admissibility `Box.IsAdmissible`.
- Exact metric bridges (`norm_sub_le_diam_of_mem`, `dist_le_norm_sub_of_mem`, `exists_mem_dist_eq`, `exists_mem_norm_sub_eq_diam`), symmetry/self-non-admissibility lemmas, and recursive $2^d$-ary spatial bisection (`Box.bisectChild`, `Box.bisectMem`, `Box.iterBisect`, `Box.iterBisectMem`) with exact partition uniqueness, diameter halving, explicit dyadic grid coordinates `gridCoord`, and injectivity.
2. **Abstract cluster trees (`ClusterTree.Tree`)**:
- Finite rooted tree structure `ClusterTree.Tree ι Node` with parent/children relations, levels, disjoint child index sets, and hierarchical index-set union axioms, together with `ClusterTree.Tree.leaves`, `ClusterTree.Tree.disjoint_indexSet_of_same_level`, and `ClusterTree.Tree.sum_card_indexSet_at_level`.
3. **Concrete spatial bisection cluster tree (`ClusterTree.DyadicNode`, `ClusterTree.bisectClusterTree`)**:
- Bounded-depth dyadic tree nodes `DyadicNode d lmax` with `Fintype`, `DecidableEq`, and `ancestor` API, realizing `bisectClusterTree lmax X B` as a `ClusterTree.Tree` with exact level and leaf counts, full-level cardinality conservation, and point-in-box containment `mem_boxOf_of_mem_indexSet`.
4. **Nontrivial 2D witnesses**:
- Positive and negative witnesses on `d = 2, n = 4, lmax = 1` in `[0, 1]^2` verifying exact quadrant partitioning, leaf counts, admissibility separation, touching-box non-admissibility, and boundary-point sharpness.

**Main declarations**

- `ClusterTree.Box`, `ClusterTree.Box.toSet`, `ClusterTree.Box.diam`, `ClusterTree.Box.dist`, `ClusterTree.Box.cube`, `ClusterTree.Box.IsAdmissible`, `ClusterTree.Box.norm_sub_le_diam_of_mem`, `ClusterTree.Box.dist_le_norm_sub_of_mem`, `ClusterTree.Box.exists_mem_dist_eq`, `ClusterTree.Box.exists_mem_norm_sub_eq_diam`, `ClusterTree.Box.isAdmissible_comm`, `ClusterTree.Box.not_isAdmissible_self_of_diam_pos`.
- `ClusterTree.Box.bisectChild`, `ClusterTree.Box.bisectMem`, `ClusterTree.Box.iterBisect`, `ClusterTree.Box.iterBisectMem`, `ClusterTree.Box.existsUnique_iterBisectMem`, `ClusterTree.Box.iterBisectMem_implies_mem_toSet`, `ClusterTree.Box.diam_iterBisect`, `ClusterTree.gridCoord`, `ClusterTree.gridCoord_lt`, `ClusterTree.gridCoord_injective`, `ClusterTree.Box.iterBisect_cube_lo`, `ClusterTree.Box.iterBisect_cube_hi`.
- `ClusterTree.Tree`, `ClusterTree.Tree.leaves`, `ClusterTree.Tree.mem_leaves_iff`, `ClusterTree.Tree.disjoint_indexSet_of_same_level`, `ClusterTree.Tree.sum_card_indexSet_at_level`.
- `ClusterTree.DyadicNode`, `ClusterTree.DyadicNode.ancestor`, `ClusterTree.DyadicNode.boxOf`, `ClusterTree.bisectParent`, `ClusterTree.bisectChildren`, `ClusterTree.bisectIndexSet`, `ClusterTree.bisectClusterTree`, `ClusterTree.card_dyadicNode_at_level`, `ClusterTree.card_dyadicNode`, `ClusterTree.leaves_bisectClusterTree`, `ClusterTree.card_leaves_bisectClusterTree`, `ClusterTree.sum_card_indexSet_at_level_bisectClusterTree`, `ClusterTree.mem_boxOf_of_mem_indexSet`.

**Sources**: [Hackbusch 2015](https://doi.org/10.1007/978-3-662-47324-5), *Hierarchical Matrices: Algorithms and Analysis*; [Börm 2010](https://doi.org/10.4171/091), *Efficient Numerical Methods for Non-local Operators: H2-Matrix Compression, Algorithms and Analysis*; [Börm, Grasedyck & Hackbusch 2003](https://doi.org/10.1016/s0955-7997(02)00152-2), *Introduction to hierarchical matrices with applications*


### Coarse Frobenius-Norm Sketching Bounds for Two-Column Gaussian Sketches

`PaperLib.NumericalAnalysis.LinearAlgebra.CoarseFrobeniusSketch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/CoarseFrobeniusSketch.lean) · 9 public theorems · 0 definitions · 488 lines

Under standard Lean axioms, this module proves the coarse Frobenius-norm sketching bounds for scaled real Gaussian sketch matrices `TauCeti.Probability.scaledGaussianMatrix n k (√(k : ℝ))⁻¹`, building on `PaperLib.NumericalAnalysis.LinearAlgebra.WeightedExpBound` and `PaperLib.Probability.RandomMatrix.GaussianComparison`:

1. **Second-moment unbiasedness and Markov upper tail (`MomentsAndUpperTail`)**: for every matrix `C : Matrix ι (Fin n) ℝ` and positive column count `0 < k`, `𝔼[‖C * Π‖_F ^ 2] = ‖C‖_F ^ 2` and `P(√(2 / δ) * ‖C‖_F < ‖C * Π‖_F) ≤ δ / 2` for `0 < δ`, both for the canonical measure and for any random matrix with that law (`HasLaw`).
2. **Coarse lower-tail small-ball and two-sided Frobenius bounds (`LowerTailAndTwoSided`)**: for `k = 2` (`Π ~ scaledGaussianMatrix n 2 (√(2 : ℝ))⁻¹`) and `0 < α ≤ 1 / 2`, orthogonal invariance along the right singular basis of `C.toEuclideanLin` reduces `‖C * Π‖_F ^ 2` to a convex combination of `n` independent `expMeasure 1` random variables weighted by normalized squared singular values `σ_i ^ 2 / ‖C‖_F ^ 2`, yielding `P(‖C * Π‖_F < √α * ‖C‖_F) ≤ 1 - Real.exp (-α) ≤ α` via `ProbabilityTheory.iIndepFun.measureReal_sum_weighted_exp_lt_le`. Combining the lower tail at `α = δ / 2` with the Markov upper tail gives the two-sided `(1 - δ)` coarse Frobenius-norm preservation guarantee for `0 < δ ≤ 1` in both canonical-measure and `HasLaw` forms.

**Main declarations**

- `Matrix.integral_frobeniusNorm_sq_mul_scaledGaussianMatrix`, `Matrix.integral_frobeniusNorm_sq_mul_scaledGaussianMatrix_of_hasLaw`, `Matrix.measureReal_frobeniusNorm_mul_gaussian_gt_le`, `Matrix.measureReal_frobeniusNorm_mul_gaussian_gt_le_of_hasLaw`.
- `Matrix.measureReal_frobeniusNorm_mul_gaussian_lt_le`, `Matrix.measureReal_frobeniusNorm_mul_gaussian_lt_le_self`, `Matrix.measureReal_frobeniusNorm_mul_gaussian_lt_le_of_hasLaw`, `Matrix.measureReal_frobeniusNorm_mul_gaussian_two_sided_ge`, `Matrix.measureReal_frobeniusNorm_mul_gaussian_two_sided_ge_of_hasLaw`.

**Sources**: [Woodruff 2014](https://doi.org/10.1561/0400000060), *Sketching as a Tool for Numerical Linear Algebra*; [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*; [Halko, Martinsson & Tropp 2011](https://doi.org/10.1137/090771806), *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*


### Colleague Matrices and Chebyshev Polynomial Linearizations

`PaperLib.NumericalAnalysis.LinearAlgebra.ColleagueMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ColleagueMatrix.lean) · 42 public theorems · 7 definitions · 773 lines

This module develops lower Hessenberg transpose/adjoint characterizations, finite Chebyshev polynomial expansions of the first kind, Good's symmetric Chebyshev–Jacobi operator `colleagueJacobi`, rank-one colleague matrices `colleagueMatrix`, and Good's linearization theorem (Good, *Q. J. Math.* 12 (1961), 61–68; Trefethen, *Approximation Theory and Approximation Practice*, SIAM, 2013, Chapter 18).

**Main declarations**

- **Lower Hessenberg**: `Matrix.isLowerHessenberg_fin_iff`, `Matrix.isLowerHessenberg_transpose`, `Matrix.isUpperHessenberg_transpose_iff`, `Matrix.isLowerHessenberg_conjTranspose`.
- **Chebyshev expansions**: `Polynomial.Chebyshev.chebyshevCombo`, `Polynomial.Chebyshev.monicChebyshevCombo`, `Polynomial.Chebyshev.eval_T_half_add_inv`, `Polynomial.Chebyshev.one_lt_abs_eval_T_of_one_lt_abs`, `Polynomial.Chebyshev.abs_le_one_of_eval_T_eq_zero`, `Polynomial.Chebyshev.existsUnique_monicChebyshevCombo`.
- **Colleague linearization**: `Matrix.colleagueJacobi`, `Matrix.colleagueVec`, `Matrix.colleagueMatrix`, `Matrix.colleagueChebyshevVec`, `Matrix.sub_colleagueMatrix_mulVec_colleagueChebyshevVec`, `Matrix.det_sub_colleagueMatrix`, `Matrix.charpoly_colleagueMatrix`, `Matrix.adjugate_sub_colleagueJacobi_mulVec_last`, `Matrix.abs_eigenvalues_colleagueJacobi_le_one`.

**Sources**: [Good 1961](https://doi.org/10.1093/qmath/12.1.61), *The Colleague Matrix, a Chebyshev Analogue of the Companion Matrix*; [Trefethen 2019](https://doi.org/10.1137/1.9781611975949), *Approximation Theory and Approximation Practice, Extended Edition*; [Mason & Handscomb 2002](https://doi.org/10.1201/9781420036114), *Chebyshev Polynomials*; [Golub & Meurant 2009](https://doi.org/10.1515/9781400833887), *Matrices, Moments and Quadrature with Applications*


### Column-Permuted QR Factorization and Adjacent-Swap Givens Reflections

`PaperLib.NumericalAnalysis.LinearAlgebra.ColumnPermutedQR` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ColumnPermutedQR.lean) · 49 public theorems · 5 definitions · 696 lines

This module develops positive-diagonal column-permuted QR factorizations `R * P_σ = Q * R'` over `ℝ` and planar Givens reflections preserving strict diagonal positivity under adjacent column swaps, together with the three LLL adjacent-swap identities and local diagonal spread bounds inside `namespace Matrix`.

**Main declarations**

- `Matrix.IsUpperTriangularPosDiag`: upper-triangular real square matrices with strictly positive diagonal (`det_pos`, `isUnit_det`, `rank_eq`, `inv`).
- `Matrix.mul_permMatrixHom_apply`, `Matrix.transpose_permMatrixHom_mulVec`, `Matrix.permMatrixHom_mulVec`, `Matrix.permMatrixHom_mem_unitaryGroup`: column-permutation API.
- `Matrix.qrPermOrth`, `Matrix.qrPermFactor`, `Matrix.mul_permMatrixHom_eq_qrPermOrth_mul`, `Matrix.qrPermFactor_unique`, `Matrix.qrPermFactor_refl`, `Matrix.qrPermFactor_mul`, `Matrix.prod_diag_qrPermFactor`: canonical positive-diagonal column-permuted QR factorization.
- `Matrix.givensReflect`, `Matrix.qrPermFactor_adjSwap_eq_givensReflect_mul`, `Matrix.qrPermFactor_adjSwap_diag_left`, `Matrix.qrPermFactor_adjSwap_diag_right`, `Matrix.qrPermFactor_adjSwap_sq_left`, `Matrix.qrPermFactor_adjSwap_sq_sum_right`, `Matrix.qrPermFactor_adjSwap_diag_mul`, `Matrix.min_diag_adjSwap_le`, `Matrix.max_diag_adjSwap_le`: planar Givens reflections and adjacent-swap LLL identities.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Lenstra, Lenstra & Lovász 1982](https://doi.org/10.1007/bf01457454), *Factoring polynomials with rational coefficients*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*


### Randomized Column-Sampling SVD and Drineas–Kannan–Mahoney Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.ColumnSamplingSVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ColumnSamplingSVD.lean) · 64 public theorems · 5 definitions · 976 lines

Deterministic perturbation theory and discrete sampling analysis of the Drineas–Kannan–Mahoney (2006) column-sampling low-rank approximation algorithm (`LinearTimeSVD`) for real matrices `A : Matrix m n ℝ` over general `[Fintype m] [Fintype n]`.

**Main declarations**

- Frames & projection: `colSampleMatrix`, `colSampleLeftFrame`, `colSampleApprox`, `colSampleMatrix_mul_transpose`, `transpose_colSampleLeftFrame_mul_self`, `trace_colSampleLeftFrame_gram`, `colSampleApprox_eq_svd_form`, `rank_colSampleApprox_le`, `frobenius_norm_sub_proj_sq`.
- Perturbation bounds: `trace_transpose_mul_gram_mul_le_sum_sq_singularValues` (Ky Fan), `frobenius_norm_sub_proj_sq_le_add_two_sqrt`, `frobenius_norm_sub_proj_sq_le_truncatedSVD*`, `frobenius_norm_sub_proj_sq_le_of_rank_le`, `l2OpNorm_sub_proj_sq_le_add`, `sq_singularValues_le_add_l2OpNorm_gram_sub` (Weyl), `l2OpNorm_sub_proj_sq_le`.
- Sampling expectation & variance: `colSampleWeight`, `colSampleExpect`, `sum_colSampleWeight`, `colSampleExpect_gram_entry`, `colSampleExpect_gram_err_sq*`, `colSampleExpect_sqrt_le`, `exists_le_colSampleExpect`, `colSampleExpect_markov`, `exists_colSampleMatrix_gram_err_le_of_length_sq`.
- Witnesses: `colSample_witness_fin_two`, `colSampleExpect_gram_err_sq_id_fin_two`, `exists_colSampleLeftFrame_not_orthonormal_of_zero_sigma`.

**Sources**: [Mahoney 2011](https://doi.org/10.1561/2200000035), *Randomized Algorithms for Matrices and Data*; [Halko, Martinsson & Tropp 2011](https://doi.org/10.1137/090771806), *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*; [Martinsson & Tropp 2020](https://doi.org/10.1017/s0962492920000021), *Randomized numerical linear algebra: Foundations and algorithms*; [Drineas, Mahoney & Muthukrishnan 2008](https://doi.org/10.1137/07070471x), *Relative-Error CUR Matrix Decompositions*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*


### Nonstationary Commuting Operator Splittings and Peaceman–Rachford ADI Calculus

`PaperLib.NumericalAnalysis.LinearAlgebra.CommutingSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/CommutingSplitting.lean) · 94 public theorems · 17 definitions · 1,398 lines

Operator-theoretic framework in `namespace PaperLib.Module.End` for nonstationary and commuting linear splittings `A = M_k - N_k` in `Module.End R V`, Peaceman–Rachford ADI operator calculus over fields `K`, and two-step preservation of maximal totally real subspaces over `ℂ` via `TauCeti.IsMaximalTotallyReal`.

**Main definitions**

- `PaperLib.Module.End.IsOperatorSplitting`, `PaperLib.Module.End.IsCommutingSplitting`, `PaperLib.Module.End.splittingIterOp`, `PaperLib.Module.End.splittingStep`: single-step splitting predicates, iteration operator `M⁻¹ * N`, and step map `x ↦ M⁻¹ (N x + b)`.
- `PaperLib.Module.End.nonstationaryIter`, `PaperLib.Module.End.opResidual`, `PaperLib.Module.End.splittingIncrement`: nonstationary iteration sequences, operator residuals `A x - b`, and splitting increments `-M⁻¹ r`.
- `PaperLib.Module.End.IsFullyCommutingSplitting`, `PaperLib.Module.End.splittingSchedule`: pairwise-commuting splitting families and list-based schedule execution.
- `PaperLib.Module.End.adiHPlus`, `PaperLib.Module.End.adiVPlus`, `PaperLib.Module.End.adiHMinus`, `PaperLib.Module.End.adiVMinus`, `PaperLib.Module.End.adiSplitM`, `PaperLib.Module.End.adiSplitN`: Peaceman–Rachford ADI shifted operators and splitting pair `(M_ADI, N_ADI)`.

**Main results**

- `PaperLib.Module.End.apply_splittingStep`, `PaperLib.Module.End.eq_splittingStep_iff`, `PaperLib.Module.End.splittingStep_eq_self_iff`, `PaperLib.Module.End.splittingStep_eq_sub_inv_apply`, `PaperLib.Module.End.splittingStep_sub_eq_splittingIterOp_sub`, `PaperLib.Module.End.commute_inv_of_commute`, `PaperLib.Module.End.commute_sub_inv_of_commute`, `PaperLib.Module.End.commute_sub_splittingIterOp_of_commute`: single-step normal forms, error recurrence, and inverse commutation.
- `PaperLib.Module.End.nonstationaryIter_succ_eq_add_increment`, `PaperLib.Module.End.nonstationaryIter_eq_add_sum_increment`, `PaperLib.Module.End.opResidual_nonstationaryIter_succ_eq_neg_apply_increment`, `PaperLib.Module.End.apply_splittingIncrement_succ`, `PaperLib.Module.End.opResidual_nonstationaryIter_succ`, `PaperLib.Module.End.apply_opResidual_nonstationaryIter_succ`: nonstationary telescoping, increment-to-increment, and commuting residual recursions.
- `PaperLib.Module.End.commute_splittingIterOp_of_commute`, `PaperLib.Module.End.splittingStep_comm_of_commute`, `PaperLib.Module.End.IsFullyCommutingSplitting.splittingSchedule_perm`, `PaperLib.Module.End.IsFullyCommutingSplitting.nonstationaryIter_perm_fin`, `PaperLib.Module.End.IsFullyCommutingSplitting.opResidual_nonstationaryIter_perm_fin`, `PaperLib.Module.End.splittingSchedule_sub_eq_prod_sub`, `PaperLib.Module.End.nonstationaryIter_sub_eq_prod_sub`: permutation invariance and multi-step error formulas without inverting `A`.
- `PaperLib.Module.End.adiSplitM_sub_adiSplitN`, `PaperLib.Module.End.isOperatorSplitting_adiSplit`, `PaperLib.Module.End.adiSplit_two_half_step`, `PaperLib.Module.End.adiSplit_two_half_step_iff`, `PaperLib.Module.End.isFullyCommutingSplitting_adiSplit`, `PaperLib.Module.End.smul_adiSplitM_mul`, `PaperLib.Module.End.smul_adiSplitN_mul`, `PaperLib.Module.End.smul_adiSplitM_add_adiSplitN`, `PaperLib.Module.End.mul_add_splittingIncrement_eq_neg_add_mul_opResidual`, `PaperLib.Module.End.mapsTo_inv_of_mapsTo`, `PaperLib.Module.End.adi_real_double_step`, `PaperLib.Module.End.adi_real_double_step_nonstationaryIter`, `PaperLib.Module.End.adi_real_double_step_conj`: ADI consistency, half-step equivalence, double-step polynomial identities, and real-subspace preservation.
- `PaperLib.Module.End.exists_adi_nonScalar_nonReal_mid_real_double_step_fin_two`, `PaperLib.Module.End.exists_noncommuting_splitting_failure_fin_two`: concrete `Fin 2 → ℂ` non-scalar ADI return and non-commuting failure witnesses.

**Sources**: [Peaceman & Rachford 1955](https://doi.org/10.1137/0103003), *The Numerical Solution of Parabolic and Elliptic Differential Equations*; [Varga 2000](https://doi.org/10.1007/978-3-642-05156-2), *Matrix Iterative Analysis*; [Young 1971](https://doi.org/10.1016/c2013-0-11733-3), *Iterative Solution of Large Linear Systems*; [Simoncini 2016](https://doi.org/10.1137/130912839), *Computational Methods for Linear Matrix Equations*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*


### Compressed Sparse Column (CSC), ELLPACK, and Compressed Diagonal (CDS) Storage

`PaperLib.NumericalAnalysis.LinearAlgebra.CompressedSparseCol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/CompressedSparseCol.lean) · 49 public theorems · 21 definitions · 742 lines

Reusable numerical linear algebra infrastructure for column-oriented and fixed-width sparse matrix storage formats together with algebraic Sparse Matrix-Vector Multiplication (SpMV). All results are proved unconditionally under standard Lean axioms:

1. **Compressed Sparse Column (`Matrix.CSC`)**: monotone column pointers `colptr : Fin (n + 1) → ℕ`, column-wise duplicate-free row indices `rowids : Fin nnz → Fin m`, values `values : Fin nnz → R`, column slices `colSlice`, owning column `colOfIdx`, matrix reconstruction `toMatrix`, transpose duality `CSC.transposeCSR : CSC m n nnz R ≃ CSR n m nnz R`, nonzero bound `nnz_toMatrix_le`, and column-scatter SpMV `CSC.mulVec` (`mulVec_eq_toMatrix_mulVec`).
2. **Row-Compressed ELLPACK (`Matrix.EllpackRow`)**: fixed row-width `vals` and `colids` with duplicate-free active column indices `colids_nodup_active`, matrix reconstruction `toMatrix`, row-wise SpMV `mulVec`, and trailing zero-slot column-index repetition `padColids`.
3. **Column-Compressed ELLPACK (`Matrix.EllpackCol`)**: fixed column-width `vals` and `rowids` with duplicate-free active row indices `rowids_nodup_active`, duality `transposeEllpackRow`, matrix reconstruction `toMatrix`, column-scatter SpMV `mulVec`, and trailing zero-slot row-index repetition `padRowids`.
4. **Compressed Diagonal (`Matrix.CompressedDiag`)**: injective diagonal offsets `offsets : Fin k → ℤ`, diagonal entries `vals : Matrix (Fin n) (Fin k) R`, clipped loop bounds `diagStartNat` and `diagEndNat`, reconstruction `toMatrix`, and clipped-loop `mulVec`.
5. **Non-Vacuity & Sharpness Witnesses (`Matrix.exists_ellpack_cds_witnesses`)**: positive `3 × 3` witnesses across CSC, ELLPACK (with padding), and CDS, plus negative width/diagonal bounds.

**Main definitions**

- `Matrix.CSC`, `Matrix.CSC.transposeCSR`, `Matrix.CSC.colSlice`, `Matrix.CSC.colOfIdx`, `Matrix.CSC.toMatrix`, `Matrix.CSC.mulVec`: CSC representation, CSR transpose duality, column slices, dense reconstruction, and column-scatter SpMV.
- `Matrix.EllpackRow`, `Matrix.EllpackRow.toMatrix`, `Matrix.EllpackRow.mulVec`, `Matrix.EllpackRow.padColids`: row-compressed ELLPACK representation, reconstruction, row-wise SpMV, and trailing-zero column-index padding.
- `Matrix.EllpackCol`, `Matrix.EllpackCol.transposeEllpackRow`, `Matrix.EllpackCol.toMatrix`, `Matrix.EllpackCol.mulVec`, `Matrix.EllpackCol.padRowids`: column-compressed ELLPACK representation, row-ELLPACK transpose duality, reconstruction, column-scatter SpMV, and trailing-zero row-index padding.
- `Matrix.CompressedDiag`, `Matrix.CompressedDiag.toMatrix`, `Matrix.CompressedDiag.diagStartNat`, `Matrix.CompressedDiag.diagEndNat`, `Matrix.CompressedDiag.mulVec`: Compressed Diagonal Storage (CDS / DIA), clipped row-loop bounds, reconstruction, and diagonal-wise SpMV.

**Main results**

- `Matrix.CSC.toMatrix_transposeCSR`, `Matrix.CSC.nnz_toMatrix_le`, `Matrix.CSC.mulVec_eq_toMatrix_mulVec`: transpose duality, entry-count sparsity bound, and CSC SpMV correctness over arbitrary semirings.
- `Matrix.EllpackRow.toMatrix_apply_colids`, `Matrix.EllpackRow.mulVec_eq_toMatrix_mulVec`, `Matrix.EllpackRow.padColids_toMatrix`, `Matrix.EllpackRow.padColids_mulVec`: active-slot recovery, SpMV correctness, and padding invariance for row-compressed ELLPACK.
- `Matrix.EllpackCol.toMatrix_transposeEllpackRow`, `Matrix.EllpackCol.toMatrix_apply_rowids`, `Matrix.EllpackCol.mulVec_eq_toMatrix_mulVec`, `Matrix.EllpackCol.padRowids_toMatrix`, `Matrix.EllpackCol.padRowids_mulVec`: transpose duality, SpMV correctness, and padding invariance for column-compressed ELLPACK.
- `Matrix.CompressedDiag.toMatrix_apply_add`, `Matrix.CompressedDiag.mem_Ico_diagStartNat_diagEndNat_iff`, `Matrix.CompressedDiag.mulVec_eq_toMatrix_mulVec`: diagonal recovery, clipped-loop interval characterization, and CDS SpMV correctness.
- `Matrix.exists_ellpack_cds_witnesses`: `Fin 3` positive and negative sharpness witnesses.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Davis 2006](https://doi.org/10.1137/1.9780898718881), *Direct Methods for Sparse Linear Systems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Rectangular Matrix Bandwidth, Structural Rank, and Compressed Sparse Row (CSR) Storage

`PaperLib.NumericalAnalysis.LinearAlgebra.CompressedSparseRow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/CompressedSparseRow.lean) · 84 public theorems · 20 definitions · 1,351 lines

Flags: 1 formalization caveat

Layer 3 reusable numerical linear algebra infrastructure for matrix bandwidth on rectangular and square matrices, structural rank and permutation reindexing, and Compressed Sparse Row (CSR) storage with algebraic Sparse Matrix-Vector Multiplication (SpMV):

1. **Rectangular Matrix Bandwidth (`Matrix.HasRectBandwidth`, `Matrix.rectBandwidth`)**: entrywise rectangular half-bandwidth predicates, exact rectangular bandwidth `rectBandwidth A`, attainment on nonzero matrices, dimensional upper bounds, closure under transposition, addition, negation, subtraction, and scalar multiplication, and exact square equivalences with `Matrix.HasBandwidth`, `Matrix.IsBanded bw bw`, and `Matrix.nonzeroDiagSet`.
2. **Structural Rank & Permutation Reindexing (`Matrix.HasFullStructuralRank`)**: zero-free transversals `∃ σ : Equiv.Perm n, ∀ i, A i (σ i) ≠ 0`, bijective invariance of `Matrix.nnz` (`Matrix.nnz_submatrix_equiv`), invariance of `HasFullStructuralRank` under transposition and row/column reindexings, symmetric permutation covariance of linear systems over arbitrary semirings, Leibniz determinant and unit bridges, strict separation from nonsingularity, and strict bandwidth reduction via symmetric permutations.
3. **Compressed Sparse Row Storage & SpMV (`Matrix.CSR`, `Matrix.StrictCSR`)**: general CSR storage (`rowptr`, `colids`, `values`, monotonicity, and row-wise duplicate-free column indices), disjoint row-slice partition `rowSlice`, computable owning row map `rowOfIdx`, matrix reconstruction `toMatrix`, strictness characterization `isStrict_iff_nnz_toMatrix_eq`, direct CSR bandwidth formula `CSR.IsStrict.rectBandwidth_toMatrix`, canonical strict row-sorted CSR representation `StrictCSR` with explicit equivalence `StrictCSR.equivMatrix : StrictCSR m n R ≃ Matrix (Fin m) (Fin n) R`, exact SpMV identities `CSR.mulVec_eq_toMatrix_mulVec` and `CSR.spmv_eq` over arbitrary (not necessarily commutative) semirings, and a `3 × 4` benchmark witness with an empty middle row.

**Main declarations**

- **Rectangular bandwidth**: `Matrix.HasRectBandwidth`, `Matrix.hasRectBandwidth_def`, `Matrix.hasRectBandwidth_iff`, `Matrix.HasRectBandwidth.mono`, `Matrix.hasRectBandwidth_zero`, `Matrix.HasRectBandwidth.add`, `Matrix.HasRectBandwidth.neg`, `Matrix.HasRectBandwidth.sub`, `Matrix.HasRectBandwidth.smul`, `Matrix.hasRectBandwidth_transpose_iff`, `Matrix.rectBandwidth`, `Matrix.rectBandwidth_def`, `Matrix.hasRectBandwidth_iff_rectBandwidth_le`, `Matrix.hasRectBandwidth_rectBandwidth`, `Matrix.natAbs_sub_le_rectBandwidth_of_ne_zero`, `Matrix.abs_sub_le_rectBandwidth_of_ne_zero`, `Matrix.sub_mem_Icc_rectBandwidth_of_ne_zero`, `Matrix.apply_eq_zero_of_rectBandwidth_lt`, `Matrix.exists_ne_zero_natAbs_sub_eq_rectBandwidth`, `Matrix.rectBandwidth_zero`, `Matrix.rectBandwidth_diagonal`, `Matrix.rectBandwidth_one`, `Matrix.rectBandwidth_transpose`, `Matrix.rectBandwidth_neg`, `Matrix.rectBandwidth_add_le`, `Matrix.rectBandwidth_smul_le`, `Matrix.rectBandwidth_smul`, `Matrix.rectBandwidth_le_max_pred`, `Matrix.rectBandwidth_lt_max_of_ne_zero`, `Matrix.hasRectBandwidth_iff_hasBandwidth`, `Matrix.hasBandwidth_iff_rectBandwidth_le`, `Matrix.hasBandwidth_rectBandwidth`, `Matrix.isBanded_symm_iff_rectBandwidth_le`, `Matrix.isBanded_rectBandwidth`, `Matrix.nonzeroDiagSet_subset_Icc_rectBandwidth`.
- **Structural rank & permutation reindexing**: `Matrix.HasFullStructuralRank`, `Matrix.hasFullStructuralRank_def`, `Matrix.HasFullStructuralRank.transpose`, `Matrix.hasFullStructuralRank_transpose_iff`, `Matrix.hasFullStructuralRank_submatrix_equiv_iff`, `Matrix.hasFullStructuralRank_submatrix_perm_iff`, `Matrix.nnz_submatrix_equiv`, `Matrix.submatrix_perm_mulVec`, `Matrix.submatrix_perm_mulVec_eq_iff`, `Matrix.hasFullStructuralRank_of_det_ne_zero`, `Matrix.IsUnit.hasFullStructuralRank`, `Matrix.exists_hasFullStructuralRank_not_isUnit_fin_two`, `Matrix.exists_perm_rectBandwidth_lt_fin_four`.
- **Compressed Sparse Row & SpMV**: `Matrix.CSR`, `Matrix.CSR.ext`, `Matrix.CSR.rowptr_le_nnz`, `Matrix.CSR.rowptr_castSucc_le_succ`, `Matrix.CSR.rowptr_lt_nnz_iff`, `Matrix.CSR.rowSlice`, `Matrix.CSR.rowOfIdx`, `Matrix.CSR.toMatrix`, `Matrix.CSR.nnz_toMatrix_le`, `Matrix.CSR.IsStrict`, `Matrix.CSR.IsRowSorted`, `Matrix.CSR.isStrict_iff_nnz_toMatrix_eq`, `Matrix.CSR.IsStrict.rectBandwidth_toMatrix`, `Matrix.StrictCSR`, `Matrix.StrictCSR.toMatrix`, `Matrix.StrictCSR.toMatrix_injective`, `Matrix.toStrictCSR`, `Matrix.StrictCSR.equivMatrix`, `Matrix.CSR.mulVec`, `Matrix.CSR.mulVec_eq_toMatrix_mulVec`, `Matrix.CSR.spmv`, `Matrix.CSR.spmv_eq`, `Matrix.exists_csr_witness_three_four`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Barrett, Berry, Chan et al. 1994](https://doi.org/10.1137/1.9781611971538), *Templates for the Solution of Linear Systems: Building Blocks for Iterative Methods*


### Linear System Conditioning, Forward Sensitivity, and Rigal–Gaches Normwise Backward Error

`PaperLib.NumericalAnalysis.LinearAlgebra.Conditioning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Conditioning.lean) · 45 public theorems · 4 definitions · 830 lines

Flags: 2 formalization caveats

For linear systems $A x = b$ over `RCLike` fields (`ℝ` and `ℂ`), this module develops Euclidean residuals, Rigal–Gaches normwise backward error, two-sided conditioning sandwiches, forward perturbation sensitivity, rank-at-most-one backward error attainment, singular-value formulas for $\kappa_2(A)$, and Frobenius–spectral rank bounds.

**Main declarations**

- `Matrix.linearResidual`, `Matrix.normwiseBackwardError`, `Matrix.rigalGachesDeltaA`, `Matrix.rigalGachesDeltaB`.
- `Matrix.norm_linearResidual_mul_norm_le_l2CondNumber_mul`, `Matrix.norm_sub_mul_norm_le_l2CondNumber_mul_norm_linearResidual`, `Matrix.div_norm_sub_sandwich_l2CondNumber`, `Matrix.residual_conditioning_sharp_fin_two`.
- `Matrix.existsUnique_add_perturbation_and_norm_le`, `Matrix.norm_perturbation_le_of_add_toEuclideanLin_eq`, `Matrix.div_norm_perturbation_le_l2CondNumber`.
- `Matrix.normwiseBackwardError_le_of_add_toEuclideanLin_eq`, `Matrix.rigalGachesDeltaA_DeltaB_spec`, `Matrix.exists_rank_le_one_add_toEuclideanLin_eq_and_norm_eq`, `Matrix.isLeast_normwiseBackwardError`.
- `Matrix.opNorm_toEuclideanLin_le_frobenius_norm`, `Matrix.frobenius_norm_le_sqrt_rank_mul_opNorm_toEuclideanLin`, `Matrix.frobenius_norm_sandwich_opNorm_toEuclideanCLM`, `Matrix.l2_opNorm_and_l2CondNumber_eq_singularValues`.

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Arioli, Demmel & Duff 1989](https://doi.org/10.1137/0610013), *Solving Sparse Linear Systems with Sparse Backward Error*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*


### Linear System Conditioning, Bauer–Fike Eigenvalue Perturbation, and Householder QR

`PaperLib.NumericalAnalysis.LinearAlgebra.Conditioning.BauerFikeHouseholder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Conditioning/BauerFikeHouseholder.lean) · 46 public theorems · 6 definitions · 1,066 lines

Flags: 1 formalization caveat

This module develops spectral-norm matrix conditioning, Neumann-series resolvent expansions, the Gastinel–Kahan–Eckart–Young reciprocal distance to singularity, simultaneous `(ΔA, Δb)` linear-system forward sensitivity, the Bauer–Fike eigenvalue perturbation theorem (including the Hermitian unitary-diagonalization specialization), and constructive Householder reflections and full rectangular QR factorization over `RCLike` fields (`ℝ` and `ℂ`), all in `namespace PaperLib.NumericalAnalysis.LinearAlgebra` and proved unconditionally under standard Lean axioms.

**Main definitions**

- `matrixCondNum`: the spectral-norm ($\ell_2$ operator norm) condition number $\kappa_2(A) = \|A\|_2 \|A^{-1}\|_2$ on `Matrix n n 𝕜`.
- `distToSingular`: the spectral-norm distance $\inf\{\|E\|_2 : \det(A + E) = 0\}$ from `A : Matrix n n 𝕜` to singular matrices.
- `householderReflector`: the unitary Hermitian Householder reflector $H(v) = I - \frac{2}{\|v\|_2^2} v v^*$ on `EuclideanSpace 𝕜 I`.
- `householderQR`: constructive recursive Householder QR factorization of rectangular matrices `A : Matrix (Fin m) (Fin n) 𝕜`.

**Main results**

- `matrixCondNum_eq_one_iff`, `matrixCondNum_unitary_mul_mul`: unitary invariance and characterization of perfectly conditioned matrices as positive scalar multiples of unitaries.
- `neumann_series_inv_add`, `norm_inv_add_sub_inv_le`: Neumann-series convergence and resolvent perturbation bounds when `‖A⁻¹‖ * ‖ΔA‖ < 1`.
- `isLeast_distToSingular`, `eckart_young_gastinel_distToSingular`, `distToSingular_div_norm_eq_inv_matrixCondNum`, `exists_rank_le_one_distToSingular`: exact rank-one attainment and reciprocal condition-number identity for the distance to singularity.
- `linearSystem_perturbation_bound`, `linearSystem_perturbation_existsUnique`, `linearSystem_perturbation_rhs_only`: simultaneous `(ΔA, Δb)` and right-hand-side linear-system forward perturbation bounds.
- `bauer_fike_eigenvalue`, `bauer_fike_eigenvalue_exists`, `bauer_fike_eigenvalue_exists_of_mulVec`, `bauer_fike_eigenvalue_of_isHermitian`: Bauer–Fike eigenvalue perturbation bounds for diagonalizable and Hermitian matrices.
- `householderReflector_elim_toEuclideanLin`, `householderReflector_real_target`, `householderQR_Q_mem_unitaryGroup`, `householderQR_R_isUpperTrapezoidal`, `householderQR_R_diag_nonneg`, `householderQR_mul_eq`, `householderQR_matrixCondNum_R`: Householder coordinate elimination, full constructive QR factorization, and condition-number preservation.

**Sources**: [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Demmel 1997](https://doi.org/10.1137/1.9781611971446), *Applied Numerical Linear Algebra*; [Bauer & Fike 1960](https://doi.org/10.1007/bf01386217), *Norms and exclusion theorems*


### Constrained Generalized Pseudoinverses

`PaperLib.NumericalAnalysis.LinearAlgebra.ConstrainedPseudoinverse.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ConstrainedPseudoinverse/Basic.lean) · 60 public theorems · 3 definitions · 943 lines

This module develops the algebraic, rank-theoretic, module-theoretic, and bounded Hilbert-space operator theory of the **constrained generalized pseudoinverse** $$A^\ddagger = A^\dagger (I - \tilde{B} \tilde{B}^\bullet) + \tilde{X} \tilde{B}^\bullet,$$ updating a baseline generalized inverse or approximation `A_dag` so that `A‡ * B_til = X_til` on compatible pairs `(X_til, B_til)` with `A * X_til = B_til`, while preserving the Penrose inner `{1}`-inverse property of `A_dag` and strictly enhancing the rank of annihilating approximations `G` (`G * B_til = 0`).

**Main definitions**

- `PaperLib.Matrix.constrainedPinv`: matrix constrained generalized pseudoinverse over a ring.
- `PaperLib.LinearMap.constrainedPinv`: module-theoretic constrained generalized pseudoinverse on `LinearMap`.
- `PaperLib.ContinuousLinearMap.constrainedPinv`: bounded-operator constrained generalized pseudoinverse on `ContinuousLinearMap`.

**Main results**

- **Matrix**: `PaperLib.Matrix.constrainedPinv_def`, `PaperLib.Matrix.constrainedPinv_mulVec`, `PaperLib.Matrix.constrainedPinv_zero_*`, `PaperLib.Matrix.constrainedPinv_eq_self_of_mul`, `PaperLib.Matrix.mul_eq_one_of_isInnerInverse_of_mulVec_injective`, `PaperLib.Matrix.isOuterInverse_of_isInnerInverse_of_mulVec_injective`, `PaperLib.Matrix.isReflexiveInverse_of_isInnerInverse_of_mulVec_injective`, `PaperLib.Matrix.mul_eq_one_of_isInnerInverse_of_rank_eq`, `PaperLib.Matrix.isOuterInverse_mul_of_isInnerInverse`, `PaperLib.Matrix.not_isInnerInverse_mul_of_card_lt_rank`, `PaperLib.Matrix.mul_constrainedPinv`, `PaperLib.Matrix.isInnerInverse_constrainedPinv`, `PaperLib.Matrix.isLeastSquaresInverse_constrainedPinv`, `PaperLib.Matrix.mulVec_constrainedPinv_mulVec`, `PaperLib.Matrix.mulVec_constrainedPinv_eq_of_mem_range`, `PaperLib.Matrix.constrainedPinv_mul_eq_of_mul_eq_one`, `PaperLib.Matrix.constrainedPinv_mul_eq`, `PaperLib.Matrix.constrainedPinv_mulVec_mul_eq`, `PaperLib.Matrix.constrainedPinv_mulVec_col`, `PaperLib.Matrix.constrainedPinv_pinv`, `PaperLib.Matrix.rank_le_rank_constrainedPinv`, `PaperLib.Matrix.constrainedPinv_eq_add_of_mul_eq_zero`, `PaperLib.Matrix.constrainedPinv_mul_one_sub_eq_of_mul_eq_zero`, `PaperLib.Matrix.range_mulVecLin_constrainedPinv`, `PaperLib.Matrix.rank_constrainedPinv_eq_add`, `PaperLib.Matrix.rank_lt_rank_constrainedPinv`.
- **LinearMap**: `PaperLib.LinearMap.constrainedPinv_def`, `PaperLib.LinearMap.constrainedPinv_apply`, `PaperLib.LinearMap.constrainedPinv_zero_*`, `PaperLib.LinearMap.constrainedPinv_eq_self_of_comp`, `PaperLib.LinearMap.comp_constrainedPinv`, `PaperLib.LinearMap.isInnerInverse_constrainedPinv`, `PaperLib.LinearMap.isOuterInverse_comp_of_isInnerInverse`, `PaperLib.LinearMap.constrainedPinv_comp_eq_of_comp_eq_id`, `PaperLib.LinearMap.constrainedPinv_comp_eq`, `PaperLib.LinearMap.range_constrainedPinv_of_comp_eq_zero`.
- **ContinuousLinearMap**: `PaperLib.ContinuousLinearMap.constrainedPinv_def`, `PaperLib.ContinuousLinearMap.constrainedPinv_apply`, `PaperLib.ContinuousLinearMap.toLinearMap_constrainedPinv`, `PaperLib.ContinuousLinearMap.constrainedPinv_zero_*`, `PaperLib.ContinuousLinearMap.constrainedPinv_eq_self_of_comp`, `PaperLib.ContinuousLinearMap.comp_constrainedPinv`, `PaperLib.ContinuousLinearMap.isInnerInverse_constrainedPinv`, `PaperLib.ContinuousLinearMap.constrainedPinv_comp_eq_of_comp_eq_id`, `PaperLib.ContinuousLinearMap.constrainedPinv_comp_eq`, `PaperLib.ContinuousLinearMap.comp_constrainedPinv_moorePenrose`, `PaperLib.ContinuousLinearMap.constrainedPinv_moorePenrose_isLeastSquares`, `PaperLib.ContinuousLinearMap.constrainedPinv_moorePenrose`.
- **Concrete `Fin` separation and rank-enhancement examples**: `PaperLib.Matrix.isOuterInverse_mul_not_isInnerInverse_fin_two`, `PaperLib.Matrix.constrainedPinv_rank_enhancement_fin_two`.

**Literature-linked results**

- *theorem, close match* — Exact constraint satisfaction A^‡ B_tilde = X_tilde under inner-inverse hypotheses, preservation of baseline action on ker(B_tilde^•), inner/outer/reflexive generalized inverse characterizations, and Frobenius optimality. (60 declarations; Ben-Israel & Greville 2003; Golub & Van Loan 2013)

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*


### Gaussian Covariance Trace-Class API, Separable Concentration, and Schur-Complement Splitting

`PaperLib.NumericalAnalysis.LinearAlgebra.ContinuousRangeFinder.CovarianceHelpers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ContinuousRangeFinder/CovarianceHelpers.lean) · 24 public theorems · 4 definitions · 1,337 lines

This module supplies the Gaussian Hilbert-space covariance, concentration, and Schur-complement infrastructure underlying the Boullé–Townsend Continuous Randomized Range Finder tail bounds:

1. **Trace-class Gaussian covariance operators**: every Borel Gaussian measure `μ` on a separable complete real Hilbert space `H` has a positive trace-class uncentered covariance operator `K := covarianceOperator μ` with `K.operatorTrace = ∫ z, ‖z‖ ^ 2 ∂μ` and `‖K‖ ≤ K.operatorTrace`; whenever `K_V := (⟪V i, K (V j)⟫_ℝ)` is positive definite on an orthonormal family `V : Fin k → H` (`1 ≤ k`), `0 < ‖K‖`, `0 < K_V⁻¹.trace`, and `1 ≤ ‖K‖ * K_V⁻¹.trace`.
2. **Separable Gaussian Lipschitz concentration**: lifting finite-dimensional Gaussian Lipschitz concentration along a Karhunen–Loève eigenbasis of `centeredCovarianceOperator ν` yields `ν.real {x | ε ≤ f x - ∫ y, f y ∂ν} ≤ exp (-ε² / (2 * K² * ‖centeredCovarianceOperator ν‖))` for every `K`-Lipschitz `f : E → ℝ` on a separable real Hilbert space `E`.
3. **Positive-operator inequalities and Gaussian Schur-complement decomposition**: Cauchy–Schwarz and operator-norm bounds for positive bounded operators, Schur regression and residual operators `schurRegressionCLM` and `schurResidualCLM`, second-moment bounds under the Schur residual, whitening of `m` i.i.d. Gaussian samples into `stdGaussianMatrix k m`, independence from the Schur residual `schurResidualPiCLM`, and the centered covariance operator-norm contraction `‖centeredCovarianceOperator ν₂‖ ≤ ‖covarianceOperator μ‖`.

**Main declarations**

- `ProbabilityTheory.covarianceOperator_nuclearENorm_lt_top_and_operatorTrace_eq`, `ProbabilityTheory.covarianceOperator_nuclearENorm_lt_top`, `ProbabilityTheory.operatorTrace_covarianceOperator`, `ProbabilityTheory.opNorm_covarianceOperator_le_operatorTrace`, `ProbabilityTheory.opNorm_covarianceOperator_pos_of_posDef_gramMatrix`, `ProbabilityTheory.one_le_norm_mul_trace_inv_gramMatrix`.
- `ProbabilityTheory.measureReal_sub_integral_ge_le_of_lipschitzWith_isGaussian`.
- `ContinuousLinearMap.IsPositive.inner_sq_le`, `ContinuousLinearMap.IsPositive.opNorm_le_of_inner_le`, `ContinuousLinearMap.IsPositive.norm_apply_sq_le`.
- `ProbabilityTheory.schurRegressionCLM`, `ProbabilityTheory.schurResidualCLM`, `ProbabilityTheory.whitenedSketchMap`, `ProbabilityTheory.schurResidualPiCLM`, `ProbabilityTheory.integral_sq_inner_schurResidualCLM_le`, `ProbabilityTheory.integral_sq_norm_comp_schurResidualCLM_le`, `ProbabilityTheory.map_whitenedSketchMap_eq_stdGaussianMatrix`, `ProbabilityTheory.indepFun_whitenedSketchMap_schurResidualPiCLM`, `ProbabilityTheory.opNorm_centeredCovarianceOperator_map_schurResidualPiCLM_le`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Boullé & Townsend 2022](https://doi.org/10.1007/s10208-022-09556-w), *Learning Elliptic Partial Differential Equations with Randomized Linear Algebra*; [Halko, Martinsson & Tropp 2011](https://doi.org/10.1137/090771806), *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*


### Boullé–Townsend Continuous Randomized Range Finder Frobenius Tail Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.ContinuousRangeFinder.TailBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ContinuousRangeFinder/TailBound.lean) · 3 public theorems · 0 definitions · 1,231 lines

This module proves the Boullé–Townsend (2022) Frobenius tail bounds for the Continuous Randomized Range Finder applied to a Hilbert–Schmidt operator `F : H₁ →L[ℝ] H₂` sketched with `k + p` i.i.d. samples `g ~ μ^⊗(k+p)` from a centered Gaussian measure `μ` on a separable Hilbert space `H₁`:

1. **Deterministic structural Schur-complement bound**: on the full-row-rank event `(Ω₁ * Ω₁ᵀ).PosDef`, `‖complRangeProj (F ∘ g) ∘L F‖_HS² ≤ ‖F ∘L complRangeProj V‖_HS² + S(Ω₁, X₂)²`.
2. **Conditional Gaussian Lipschitz concentration**: for each good `Ω₁`, `S(Ω₁, ·)` is `‖T‖_HS √(tr(K_V⁻¹ (Ω₁ Ω₁ᵀ)⁻¹))`-Lipschitz with second moment bounded by `‖T‖_HS² α (1 + 3 t² / (p + 1))`, yielding conditional tail `≤ exp (-s ^ 2)`.
3. **General-subspace and SVD-optimal Frobenius tail bounds**: Tonelli integration and a union bound with the weighted inverse-Wishart tail yield probability at least `1 - t^(-p) - exp(-s²)` for any orthonormal `V` with `K_V.PosDef`, and Schmidt decomposition extracts top-`k` right singular vectors attaining `√(∑' n, (F.singularValue (n + k) : ℝ) ^ 2)`.

**Main declarations**

- `ProbabilityTheory.measureReal_hilbertSchmidtNorm_complRangeProj_comp_gt_le_of_orthonormal`
- `ProbabilityTheory.measureReal_hilbertSchmidtNorm_complRangeProj_comp_gt_le`
- `ProbabilityTheory.exists_top_rightSingularVectors_complRangeProj_tail`

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Boullé & Townsend 2022](https://doi.org/10.1007/s10208-022-09556-w), *Learning Elliptic Partial Differential Equations with Randomized Linear Algebra*; [Halko, Martinsson & Tropp 2011](https://doi.org/10.1137/090771806), *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*


### Matrix Pencil Determinants, Coupled Sylvester Operators, and Field-of-Values Solvability

`PaperLib.NumericalAnalysis.LinearAlgebra.CoupledSylvester` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/CoupledSylvester.lean) · 60 public theorems · 4 definitions · 1,167 lines

This module develops the algebraic and spectral theory of matrix pencil determinant polynomials, the coupled generalized Sylvester operator $(X, Y) \mapsto (A_1 X + Y A_2, E_1 X + Y E_2)$, and field-of-values (numerical-range) sufficient conditions for unique solvability over arbitrary commutative rings, algebraically closed fields, $\mathbb{C}$, and $\mathbb{R}$:

1. **Matrix pencil determinant polynomials & Sylvester–Rosenblum spectral criteria**: `Matrix.pencilDetPoly` ($\det(A - X E) \in R[X]$), evaluation, constant-term, identity, transposition, functoriality, and multiplicativity APIs, the nonsingular reduction $\det(A - X E) = (-1)^{|n|} \det(E)\,\chi_{E^{-1} A}(X)$, coprimality invariance under nonsingular left factors, rank-one Sylvester eigenmatrix identities via `Matrix.vecMulVec`, and exact disjoint-spectrum characterizations of `IsCoprime A.charpoly B.charpoly` and `Function.Bijective (Matrix.sylvesterMap A B)` over algebraically closed fields, $\mathbb{C}$, and $\mathbb{R}$.
2. **Coupled generalized Sylvester operator**: `Matrix.coupledSylvesterLinearMap` sending $(X, Y) \mapsto (A_1 X + Y A_2, E_1 X + Y E_2)$ over any commutative semiring, exact Gaussian block elimination to `Matrix.sylvesterMap (E₁⁻¹ * A₁) (E₂⁻¹ * A₂)` when `IsUnit E₁` and `IsUnit E₂` over any commutative ring, bijectivity and coprimality equivalences, a five-way `List.TFAE` over fields, complex and real spectral disjointness equivalences, and the explicit `R`-linear isomorphism `Matrix.coupledSylvesterEquivOfIsCoprimeCharpoly`.
3. **Field-of-values disjointness & real-to-complex numerical-range projection**: complex disjoint-numerical-range solvability for `Matrix.sylvesterMap` and `Matrix.coupledSylvesterLinearMap`, convexity of the real numerical range (`Matrix.convex_numericalRange_real`), exact real-part projection $\mathrm{Re}(W_{\mathbb{C}}(A)) = W_{\mathbb{R}}(A)$ for real matrices (`Matrix.image_re_numericalRange_ofReal_eq_numericalRange`), preservation of numerical-range disjointness under complexification, and real Sylvester and coupled Sylvester unique solvability criteria.
4. **Concrete `[Nontrivial]` witnesses on `Fin 2`**: closed-form positive unique-solvability witness, shared-eigenvalue non-injectivity witness, and sharpness witness ($A = E_{0,1}$, $B = \frac{1}{4} I_2$) showing that disjointness of complex numerical ranges is sufficient but not necessary for unique solvability of `Matrix.sylvesterMap` and `Matrix.coupledSylvesterLinearMap`.

**Main declarations**

- `Matrix.pencilDetPoly`, `Matrix.pencilDetPoly_def`, `Matrix.eval_pencilDetPoly`, `Matrix.coeff_zero_pencilDetPoly`, `Matrix.pencilDetPoly_one`, `Matrix.pencilDetPoly_mul_left`, `Matrix.pencilDetPoly_mul_right`, `Matrix.pencilDetPoly_eq_mul_charpoly`, `Matrix.isCoprime_pencilDetPoly_iff_isCoprime_charpoly`: matrix pencil determinant polynomial and nonsingular reduction to characteristic polynomials.
- `Matrix.sylvesterMap_vecMulVec`, `Matrix.sylvesterMap_vecMulVec_of_mulVec_eq_smul`, `Matrix.not_injective_sylvesterMap_of_mulVec_eq_smul`, `Matrix.mem_spectrum_complex_iff_isRoot_charpoly`, `Matrix.mem_spectrum_complex_iff_exists_mulVec_eq_smul`, `Matrix.isCoprime_charpoly_algClosed_iff_disjoint_spectrum`, `Matrix.isCoprime_charpoly_iff_disjoint_spectrum`, `Matrix.bijective_sylvesterMap_complex_iff_disjoint_spectrum`, `Matrix.isCoprime_charpoly_real_iff_disjoint_spectrum_complex`, `Matrix.bijective_sylvesterMap_real_iff_disjoint_spectrum_complex`: rank-one Sylvester eigenmatrices and exact spectral disjointness criteria.
- `Matrix.coupledSylvesterLinearMap`, `Matrix.coupledSylvesterLinearMap_def`, `Matrix.coupledSylvesterLinearMap_apply`, `Matrix.coupledSylvester_eq_iff_sylvester`, `Matrix.bijective_coupledSylvesterLinearMap_iff_bijective_sylvesterMap`, `Matrix.bijective_coupledSylvesterLinearMap_iff_isCoprime_charpoly`, `Matrix.bijective_coupledSylvesterLinearMap_iff_isCoprime_pencilDetPoly`, `Matrix.coupledSylvesterLinearMap_bijective_tfae`, `Matrix.coupledSylvesterLinearMap_bijective_complex_iff_disjoint_spectrum`, `Matrix.coupledSylvesterLinearMap_bijective_real_iff_disjoint_spectrum_complex`, `Matrix.coupledSylvesterEquivOfIsCoprimeCharpoly`, `Matrix.existsUnique_coupledSylvester_of_isCoprime_charpoly`, `Matrix.existsUnique_coupledSylvester_of_isCoprime_pencilDetPoly`: coupled generalized Sylvester operator, elimination equivalence, `List.TFAE`, and bundled linear isomorphism.
- `Matrix.bijective_sylvesterMap_of_disjoint_numericalRange`, `Matrix.convex_numericalRange_real`, `Matrix.ofReal_mem_numericalRange_map_ofReal`, `Matrix.image_re_numericalRange_ofReal_eq_numericalRange`, `Matrix.disjoint_numericalRange_ofReal_of_disjoint`, `Matrix.bijective_sylvesterMap_of_disjoint_numericalRange_complex`, `Matrix.bijective_sylvesterMap_of_disjoint_numericalRange_real`, `Matrix.bijective_coupledSylvesterLinearMap_of_disjoint_numericalRange`, `Matrix.bijective_coupledSylvesterLinearMap_of_disjoint_numericalRange_complex`, `Matrix.bijective_coupledSylvesterLinearMap_of_disjoint_numericalRange_real`, `Matrix.existsUnique_coupledSylvester_of_disjoint_numericalRange_complex`: field-of-values spectral disjointness, real numerical-range projection, and unique solvability.
- `Matrix.existsUnique_coupledSylvester_two_neg_one_fin_two`, `Matrix.not_injective_coupledSylvesterLinearMap_one_one_fin_two`, `Matrix.not_disjoint_numericalRange_single_quarter_fin_two`, `Matrix.bijective_coupledSylvesterLinearMap_single_quarter_fin_two`, `Matrix.exists_coupledSylvester_fin_two_witnesses`: positive, negative, and sharpness witnesses on `Fin 2`.

**Sources**: [Chu 1987](https://doi.org/10.1016/s0024-3795(87)90314-4), *The solution of the matrix equations AXB - CXD = E and (YA - DZ, YC - BZ) = (E, F)*; [Kressner 2005](https://doi.org/10.1007/3-540-28502-4), *Numerical Methods for General and Structured Eigenvalue Problems*; [Simoncini 2016](https://doi.org/10.1137/130912839), *Computational Methods for Linear Matrix Equations*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Squared-Parameter Tikhonov Regularization, Tall SVDs, and Generalized Cross-Validation

`PaperLib.NumericalAnalysis.LinearAlgebra.CrossValidation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/CrossValidation.lean) · 70 public theorems · 5 definitions · 1,001 lines

Flags: 2 formalization caveats

This module develops the variational, spectral, and trace-based theory of squared-parameter Tikhonov regularization and generalized cross-validation (GCV / weighted GCV) for overdetermined and projected `(k + 1) × k` rectangular linear systems:

1. **Squared-parameter damped Tikhonov operator (`Matrix.dampedTikhonovMatrix`)**: the operator `(Hᴴ * H + ((lam ^ 2 : ℝ) : 𝕜) • 1)⁻¹ * Hᴴ` over `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`), evenness in `lam`, collapse to `H.pinv` at `lam = 0` under full column rank (`Function.Injective H.mulVec`), push-through duality, unique minimization of `y ↦ ‖d - H.toEuclideanLin y‖ ^ 2 + lam ^ 2 * ‖y‖ ^ 2` for `lam ≠ 0`, unique minimization of `y ↦ ‖d - H.toEuclideanLin y‖ ^ 2` at `lam = 0` when `H.mulVec` is injective, and punctured-neighborhood convergence to `H.pinv` as `lam → 0`.
2. **Tall `(k + 1) × k` full singular value decomposition (`Matrix.tallDiag`, `Matrix.IsTallFullSVD`)**: rectangular `(k + 1) × k` diagonal matrices `tallDiag σ`, full orthogonal factorization `H = U * tallDiag σ * Vᵀ` (`U ∈ O(k + 1)`, `V ∈ O(k)`), universal existence `exists_isTallFullSVD`, and exact spectral filter-factor formulas for the damped Gram matrix, its inverse, `H.dampedTikhonovMatrix lam`, its vector action, residual norm squared (including `β • e_0`), and the weighted influence trace together with `1 ≤ Matrix.trace (...)` whenever `lam ≠ 0` and `ω ≤ 1`.
3. **Weighted and standard generalized cross-validation (`Matrix.weightedGCV`, `Matrix.standardGCV`)**: general rectangular GCV functionals, nonnegativity, evenness, quadratic scaling, exact `(k + 1) × k` SVD spectral closed forms for arbitrary `d` and for `β • EuclideanSpace.single 0 1`, and intrinsic strict positivity when `0 < k`, `d ≠ 0`, `lam ≠ 0`, and `ω ≤ 1`.

**Main declarations**

- `Matrix.dampedTikhonovMatrix`, `Matrix.isLeast_dampedTikhonovObjective`, `Matrix.dampedTikhonovObjective_eq_iff`, `Matrix.isLeast_norm_sub_sq_dampedTikhonovMatrix_zero`, `Matrix.norm_sub_sq_eq_dampedTikhonovMatrix_zero_iff`.
- `Matrix.tallDiag`, `Matrix.IsTallFullSVD`, `Matrix.exists_isTallFullSVD`, `Matrix.dampedTikhonovMatrix_eq_of_isTallFullSVD`, `Matrix.norm_one_sub_mul_dampedTikhonovMatrix_smul_single_zero_sq_of_isTallFullSVD`, `Matrix.trace_one_sub_smul_mul_dampedTikhonovMatrix_of_isTallFullSVD`, `Matrix.one_le_trace_one_sub_smul_mul_dampedTikhonovMatrix`.
- `Matrix.weightedGCV`, `Matrix.standardGCV`, `Matrix.weightedGCV_eq_of_isTallFullSVD`, `Matrix.weightedGCV_smul_single_zero_eq_of_isTallFullSVD`, `Matrix.weightedGCV_pos`, `Matrix.standardGCV_pos`.

**Sources**: [Golub, Heath & Wahba 1979](https://doi.org/10.1080/00401706.1979.10489751), *Generalized Cross-Validation as a Method for Choosing a Good Ridge Parameter*; [Golub & von Matt 1997](https://doi.org/10.1080/10618600.1997.10474725), *Generalized Cross-Validation for Large-Scale Problems*; [Hansen 1998](https://doi.org/10.1137/1.9780898719697), *Rank-Deficient and Discrete Ill-Posed Problems*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Engl, Hanke & Neubauer 1996](https://doi.org/10.1007/978-94-009-1740-8), *Regularization of Inverse Problems*


### Damped Stochastic Matrices, Stationary Distributions, and Truncated Power Series

`PaperLib.NumericalAnalysis.LinearAlgebra.DampedStochastic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/DampedStochastic.lean) · 64 public theorems · 8 definitions · 853 lines

Finite-dimensional `ℓ¹` contraction theory, damped resolvent invertibility, Nemirovski–Nesterov truncated damped power series, and positive-part quadratic perturbation bounds for column-stochastic matrices (`Matrix.colStochastic ℝ ι` from `Mathlib.LinearAlgebra.Matrix.Stochastic`).

**Main declarations**

- `Matrix.l1Norm`, `Matrix.l2Norm_le_l1Norm`, `Matrix.norm_toLp_two_le_l1Norm`, `Matrix.IsProbVec`, `Matrix.IsProbVec.mulVec_of_mem_colStochastic`, `Matrix.IsProbVec.vecMul_of_mem_rowStochastic`, `Matrix.IsProbVec.convexComb`, `Matrix.exists_isProbVec_fin_two`, `Matrix.exists_not_isProbVec_fin_two`.
- `Matrix.l1Norm_mulVec_le_of_mem_colStochastic`, `Matrix.l1Norm_mulVec_eq_of_mem_colStochastic_of_nonneg`, `Matrix.l1Norm_pow_mulVec_le_of_mem_colStochastic`, `Matrix.isUnit_one_sub_smul_of_mem_colStochastic`, `Matrix.dampedStationaryDist`, `Matrix.IsDampedStationary`, `Matrix.isDampedStationary_iff_eq_dampedStationaryDist`, `Matrix.isDampedStationary_dampedStationaryDist`, `Matrix.existsUnique_isDampedStationary`, `Matrix.isProbVec_dampedStationaryDist`, `Matrix.l1Norm_dampedStationaryDist_eq_one`, `Matrix.exists_dampedStationaryDist_fin_two_witness`, `Matrix.not_isUnit_one_sub_colStochastic_at_zero`.
- `Matrix.dampedPowerSum`, `Matrix.truncatedDampedSeries`, `Matrix.one_sub_smul_mulVec_dampedPowerSum`, `Matrix.dampedPowerSum_eq_dampedStationaryDist_sub`, `Matrix.isProbVec_truncatedDampedSeries`, `Matrix.l1Norm_truncatedDampedSeries_eq_one`, `Matrix.l1Norm_dampedPowerSum_sub_dampedStationaryDist_le`, `Matrix.l1Norm_truncatedDampedSeries_sub_dampedStationaryDist_le`, `Matrix.l1Norm_truncatedDampedSeries_sub_dampedStationaryDist_le_of_log_le`, `Matrix.l1Norm_truncatedDampedSeries_sub_dampedStationaryDist_le_of_log_le_nat`, `Matrix.tendsto_truncatedDampedSeries`.
- `Matrix.posPartVec`, `Matrix.posPartSqNorm`, `Matrix.abs_max_zero_sub_max_zero_le`, `Matrix.abs_posPartSqNorm_sub_le`, `Matrix.l2Norm_mulVec_le_of_row_sq_sum_le`, `Matrix.l2Norm_mulVec_le_l1Norm_of_row_sq_sum_le`.

**Sources**: [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Varga 2000](https://doi.org/10.1007/978-3-642-05156-2), *Matrix Iterative Analysis*


### Deflation Projectors, Adapted Deflation Preconditioning, and ORAS

`PaperLib.NumericalAnalysis.LinearAlgebra.Deflation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Deflation.lean) · 75 public theorems · 15 definitions · 1,168 lines

Algebraic and subspace-projection foundations for deflation preconditioning and one-level Optimized Restricted Additive Schwarz (ORAS) domain decomposition of non-Hermitian linear systems $A x = b$, proved unconditionally under standard Lean axioms:

1. **Deflation operators**: the deflation Gram matrix `Matrix.deflationGram` ($E = Z^* A Z$), deflation lift `Matrix.deflationLift` ($Q = Z E^{-1} Z^*$), left and right oblique deflation projectors `Matrix.leftDeflationProj` ($P_{\mathrm{def}} = I - A Q$) and `Matrix.rightDeflationProj` ($Q_{\mathrm{def}} = I - Q A$), and adapted deflation preconditioner `Matrix.adaptedDeflationPrecond` ($P_{\mathrm{adef}} = M_{\mathrm{inv}} P_{\mathrm{def}} + Q$).
2. **Gram nonsingularity, projector calculus, and eigenvector deflation**: exact equivalence `Matrix.isUnit_deflationGram_iff_ker_inf_range_eq_bot`, generalized-inverse, idempotence, intertwining (`P_def * A = A * Q_def`), and subspace-annihilation identities, exact kernel and range descriptions for `P_def` and `Q_def`, and automatic nonsingularity and eigenvalue shifting to `1` when deflating along eigenvectors (`A * Z = Z * diagonal lam`) over `RCLike` scalar fields.
3. **Adapted deflation nonsingularity (García Ramos–Kehl–Nabben)**: exact bidirectional kernel–range characterizations `Matrix.isUnit_adaptedDeflationPrecond_iff` and `Matrix.isUnit_mul_adaptedDeflationPrecond_iff` alongside right-preconditioned linear-system equivalence.
4. **One-level ORAS preconditioner**: real matrix partitions of unity `Matrix.IsPartitionOfUnity` and complex one-level ORAS inverse `Matrix.complexOrasInv` with partition-of-unity, reduction, and adapted-deflation compatibility theorems.
5. **Non-Hermitian complex witnesses**: an active `Fin 3` overlapping two-subdomain ORAS witness with full-rank eigenvector deflation and a `Fin 2` sharpness counterexample where `E` is invertible yet `ker Zᴴ ⊓ range (M * Z) ≠ ⊥` forces `P_adef` and `A * P_adef` to be singular.

**Main definitions**

- `Matrix.deflationGram`: coarse-grid deflation Gram matrix `Zᴴ * A * Z`.
- `Matrix.deflationLift`: deflation lift `Z * (deflationGram A Z)⁻¹ * Zᴴ`.
- `Matrix.leftDeflationProj`: left oblique deflation projector `1 - A * deflationLift A Z`.
- `Matrix.rightDeflationProj`: right oblique deflation projector `1 - deflationLift A Z * A`.
- `Matrix.adaptedDeflationPrecond`: adapted deflation preconditioner `M_inv * leftDeflationProj A Z + deflationLift A Z`.
- `Matrix.IsPartitionOfUnity`: matrix partition of unity for subdomain restrictions and diagonal weight matrices.
- `Matrix.complexOrasInv`: complex one-level ORAS preconditioner inverse.

**Main results**

- `Matrix.isUnit_deflationGram_iff_ker_inf_range_eq_bot`: characterization of Gram invertibility via `ker Zᴴ ⊓ range (A * Z) = ⊥`.
- `Matrix.leftDeflationProj_mul_self`, `Matrix.rightDeflationProj_mul_self`, `Matrix.leftDeflationProj_mul_eq_mul_rightDeflationProj`: idempotence and intertwining.
- `Matrix.range_mulVecLin_leftDeflationProj`, `Matrix.ker_mulVecLin_leftDeflationProj`, `Matrix.range_mulVecLin_rightDeflationProj`, `Matrix.ker_mulVecLin_rightDeflationProj`: exact range and kernel identities.
- `Matrix.isUnit_deflationGram_of_mul_eq_mul_diagonal`, `Matrix.mul_adaptedDeflationPrecond_mul_of_mul_eq_mul_diagonal`: eigenvector deflation Gram nonsingularity and eigenvalue shift to `1`.
- `Matrix.isUnit_adaptedDeflationPrecond_iff`, `Matrix.isUnit_mul_adaptedDeflationPrecond_iff`, `Matrix.mul_adaptedDeflationPrecond_mulVec_eq_iff`, `Matrix.mul_adaptedDeflationPrecond_mulVec_inv_mulVec_eq_iff`: García Ramos–Kehl–Nabben nonsingularity characterizations and right-preconditioned linear-system equivalence.
- `Matrix.complexOrasInv_one_of_isPartitionOfUnity`, `Matrix.isUnit_adaptedDeflationPrecond_complexOrasInv_iff`, `Matrix.isUnit_mul_adaptedDeflationPrecond_complexOrasInv_iff`: ORAS partition-of-unity and adapted-deflation compatibility theorems.
- `Matrix.exists_nonHermitian_oras_adaptedDeflation_witness`, `Matrix.exists_adaptedDeflationPrecond_singular_of_isUnit_deflationGram_fin_two`: concrete non-Hermitian overlapping ORAS eigenvector-deflation witness and `Fin 2` sharpness counterexample.

**Sources**: [Nicolaides 1987](https://doi.org/10.1137/0724027), *Deflation of Conjugate Gradients with Applications to Boundary Value Problems*; [Gander 2006](https://doi.org/10.1137/s0036142903425409), *Optimized Schwarz Methods*; [Cai & Sarkis 1999](https://doi.org/10.1137/s106482759732678x), *A Restricted Additive Schwarz Preconditioner for General Sparse Linear Systems*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*


### Deterministic DEIM Selection, Basis Invariance, and CUR Error Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.DeimCur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/DeimCur.lean) · 49 public theorems · 5 definitions · 1,388 lines

Deterministic smallest-index DEIM selection with diagonal column-scaling invariance, basis invariance and Euclidean spectral norm bridges for DEIM projectors, Frobenius and sequential spectral optimality of the Moore–Penrose CUR middle matrix `Matrix.curMiddleMatrix`, SVD subspace-angle truncation error bounds, Sorensen–Embree (2016) right and left DEIM-CUR spectral error upper and lower bounds, and explicit `Fin 2` non-vacuity and sharpness witnesses inside `namespace Matrix`.

**Main declarations**

- **Basis invariance and Euclidean norm bridges**: `Matrix.deimProj_eq_of_eq_mul`, `Matrix.deimProj_eq_of_isOrthonormalCols_of_range_eq`, `Matrix.qNorm_one_eq_norm_toLp`, `Matrix.qOpNormFromTo_one_eq_spectralNorm`, `Matrix.qOpNorm_one_eq_spectralNorm`, `Matrix.spectralNorm_deimProj_eq_spectralNorm_inv`, `Matrix.spectralNorm_one_sub_deimProj_eq_deimProj`, `Matrix.spectralNorm_one_sub_deimProj_eq`.
- **Deterministic smallest-index DEIM selection**: `Matrix.deimSmallestArgmax`, `Matrix.le_abs_deimSmallestArgmax`, `Matrix.deimSmallestArgmax_le_of_le`, `Matrix.deimSmallestArgmax_apply_ne_zero`, `Matrix.deimSmallestArgmax_smul`, `Matrix.deimDetGreedyStep`, `Matrix.deimDetIndicesPrefix`, `Matrix.deimDetIndices`, `Matrix.deimDetIndicesPrefix_injective_and_isUnit`, `Matrix.deimDetIndices_injective`, `Matrix.isUnit_transpose_deimSelectionMatrix_mul_deimDetIndices`, `Matrix.deimDetIndices_mul_diagonal`.
- **CUR middle matrix and Frobenius / spectral optimality**: `Matrix.curMiddleMatrix`, `Matrix.curMiddleMatrix_eq_gram_inv`, `Matrix.mul_deimSelectionMatrix_eq_submatrix`, `Matrix.curApprox_eq_pinvCurApprox`, `Matrix.frobenius_norm_sq_sub_curMiddleMatrix`, `Matrix.frobenius_norm_sub_curMiddleMatrix_le`, `Matrix.spectralNorm_one_sub_mul_pinv_mul_le`, `Matrix.spectralNorm_mul_one_sub_pinv_mul_le`.
- **SVD subspace-angle and DEIM-CUR error bounds**: `Matrix.sin_principalAngles_span_singleton_zero`, `Matrix.singularValue_sq_le_spectralNorm_mul_one_sub_sq`, `Matrix.spectralNorm_mul_one_sub_sq_le_add_sin_maxPrincipalAngle`, `Matrix.spectralNorm_mul_one_sub_sq_le_add_sum_sin_principalAngles`, `Matrix.spectralNorm_sub_mul_deimProj_transpose_le`, `Matrix.singularValue_mul_spectralNorm_inv_le_spectralNorm_sub_mul_deimProj`, `Matrix.spectralNorm_sub_deimProj_mul_le`, `Matrix.spectralNorm_one_sub_deimProj_mul_compl_eq`, `Matrix.spectralNorm_compl_mul_minSingularValue_le_spectralNorm_sub_deimProj`, `Matrix.spectralNorm_one_sub_mul_pinv_mul_le_sub_mul_deimProj`, `Matrix.spectralNorm_mul_one_sub_pinv_mul_le_sub_deimProj_mul`, `Matrix.spectralNorm_sub_curMiddleMatrix_le`, `Matrix.spectralNorm_sub_curMiddleMatrix_deim_le`.
- **Witnesses**: `Matrix.deimDetIndices_scale_invariance_witness_fin_two`, `Matrix.curMiddleMatrix_optimality_witness_fin_two`, `Matrix.deim_cur_spectral_bound_witness_fin_two`.

**Sources**: [Sorensen & Embree 2016](https://doi.org/10.1137/140978430), *A DEIM Induced CUR Factorization*; [Chaturantabut & Sorensen 2010](https://doi.org/10.1137/090766498), *Nonlinear Model Reduction via Discrete Empirical Interpolation*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*


### Matrix Bandwidth, Clamped Bandwidth, Real Bandwidth, and $\varepsilon$-Bandwidth

`PaperLib.NumericalAnalysis.LinearAlgebra.DiagonalSparsity.Bandwidth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/DiagonalSparsity/Bandwidth.lean) · 134 public theorems · 9 definitions · 1,065 lines

Flags: 2 formalization caveats

Reusable numerical linear algebra infrastructure on `Matrix (Fin n) (Fin n) R`, built on `Matrix.nonzeroDiagSet`, `Matrix.IsBanded`, and `Equiv.Perm.permMatrix`:

1. **Directed, total, and clamped bandwidths**: `Matrix.upperBandwidth` ($u(A)$), `Matrix.lowerBandwidth` ($l(A)$), `Matrix.totalBandwidth` ($b(A) = (u(A) + l(A))_+$ with `0 ≤ u(A) + l(A)`), and `Matrix.clampedBandwidth` ($b_+(A) = u(A)_+ + l(A)_+$), agreeing whenever $u(A), l(A) \ge 0$ (e.g., given a nonzero diagonal entry or `IsUnit A.det`).
2. **Permutation-minimized and perturbation-tolerant bandwidths**: `Matrix.realBandwidth` and `Matrix.realClampedBandwidth` (bridged to `P.permMatrix R * A * (P.permMatrix R)ᵀ = A.submatrix P P`), and `Matrix.epsBandwidth` / `Matrix.epsClampedBandwidth` over normwise perturbations `‖B‖ ≤ ε * ‖A‖`.
3. **Algebraic, product, and polynomial bounds**: zero, identity, diagonal, scaling, transpose, and conjugate-transpose identities; additive and multiplicative bounds (requiring $A + B \ne 0$ or $A B \ne 0$ for unclamped directed bounds vs. unconditional `totalBandwidth_mul_le`); unconditional `clampedBandwidth` / `realClampedBandwidth` polynomial bounds; and invertible-determinant / nonzero-diagonal polynomial bounds for `realBandwidth` and `epsBandwidth`.
4. **Concrete witnesses and sharpness**: `n × n` tridiagonal matrices ($b \ne 0$, $n \ge 2$) have `totalBandwidth = 2` and `realBandwidth = 2`; the `2 × 2` and `3 × 3` nilpotent Jordan blocks show that `IsUnit A.det` (or clamping) is essential and `p.coeff 0 = 0` alone does not suffice; plus concrete `Fin 2` `epsBandwidth` witnesses under elementwise and `ℓ²` operator norms.

**Main declarations**

- `Matrix.upperBandwidth`, `Matrix.lowerBandwidth`, `Matrix.totalBandwidth`, `Matrix.clampedBandwidth`, `Matrix.zero_le_upperBandwidth_add_lowerBandwidth`, `Matrix.coe_totalBandwidth`, `Matrix.totalBandwidth_le_clampedBandwidth`, `Matrix.totalBandwidth_eq_clampedBandwidth_of_isUnit_det`.
- `Matrix.permMatrix_mul_mul_transpose_permMatrix`, `Matrix.realBandwidth`, `Matrix.realClampedBandwidth`, `Matrix.epsBandwidth`, `Matrix.epsClampedBandwidth`.
- `Matrix.upperBandwidth_add_le`, `Matrix.lowerBandwidth_add_le`, `Matrix.upperBandwidth_mul_le`, `Matrix.lowerBandwidth_mul_le`, `Matrix.totalBandwidth_mul_le`, `Matrix.clampedBandwidth_aeval_le`, `Matrix.realClampedBandwidth_aeval_le`, `Matrix.realBandwidth_aeval_le_of_isUnit`, `Matrix.epsBandwidth_aeval_le_of_isUnit`.
- `Matrix.tridiagonal_totalBandwidth_eq_two`, `Matrix.tridiagonal_realBandwidth_eq_two`, `Matrix.nilpotent_two_realBandwidth_eq_zero_and_one_add_eq_one`, `Matrix.nilpotent_three_realBandwidth_eq_zero_and_add_sq_eq_one`, `Matrix.epsBandwidth_fin_two_witness`, `Matrix.epsBandwidth_aeval_fin_two_witness`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*


### Diagonal Sparsity Patterns, Banded and Toeplitz Matrices, Convolution, and Bit Propagation

`PaperLib.NumericalAnalysis.LinearAlgebra.DiagonalSparsity.Diagonals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/DiagonalSparsity/Diagonals.lean) · 105 public theorems · 16 definitions · 860 lines

Numerical linear algebra infrastructure for diagonal sparsity structures on square matrices `Matrix (Fin n) (Fin n) R`:

1. **Diagonal index sets and nonzero diagonal patterns**: `Matrix.diagIndices n` ($\mathcal{D}_n$) and `Matrix.nonzeroDiagSet A` ($\mathrm{ND}(A)$), with algebraic propagation under transpose, conjugate transpose, scaling, addition, multiplication, and powers.
2. **Banded and Toeplitz matrices**: `Matrix.IsBanded A l u` (closed under sums, products, powers, `Polynomial.aeval`, transposes) and `Matrix.IsToeplitz A` / `Matrix.toeplitz n c`.
3. **Order-preserving submatrices and clipping**: `Matrix.orderPos`, `Matrix.indSubmatrix`, `Matrix.prinSubmatrix`, and `Matrix.clipToFin`, including Hermitian/symmetric preservation and Toeplitz shift invariance (`Matrix.IsToeplitz.prinSubmatrix_shift`).
4. **Discrete integer convolution, Fourier transform, and bit propagation**: `Finsupp.intConv`, `Finsupp.intConvPow`, `Finsupp.intFourier` (`Finsupp.intFourier_intConv`), `Matrix.clippedSumsetIter`, and Boolean shift-OR-mask propagation `Matrix.bitPropagate`.
5. **Non-vacuity and separation witnesses** on `Fin 3`.

**Main declarations**

- `Matrix.diagIndices`, `Matrix.nonzeroDiagSet`, `Matrix.nonzeroDiagSet_mul_subset`, `Matrix.nonzeroDiagSet_pow_subset`.
- `Matrix.IsBanded`, `Matrix.isBanded_iff_nonzeroDiagSet_subset`, `Matrix.IsBanded.mul`, `Matrix.IsBanded.pow`, `Matrix.IsBanded.aeval`.
- `Matrix.IsToeplitz`, `Matrix.toeplitz`, `Matrix.isToeplitz_iff_exists_toeplitz`.
- `Matrix.orderPos`, `Matrix.indSubmatrix`, `Matrix.prinSubmatrix`, `Matrix.clipToFin`, `Matrix.IsHermitian.prinSubmatrix`, `Matrix.IsSymm.prinSubmatrix`, `Matrix.IsToeplitz.prinSubmatrix_shift`.
- `Finsupp.intConv`, `Finsupp.intConv_assoc`, `Finsupp.intConv_comm`, `Finsupp.support_intConv_subset`, `Finsupp.support_intConv_eq_of_nat`, `Finsupp.intConvPow`, `Finsupp.intFourier`, `Finsupp.intFourier_intConv`.
- `Matrix.clippedSumsetIter`, `Matrix.finsetIndicator`, `Matrix.bitShiftOrMask`, `Matrix.bitPropagate`, `Matrix.bitPropagate_eq_true_iff`, `Matrix.bitPropagate_eq_finsetIndicator`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Directed Matrix Sparsity Graphs, Geodesic Distance, and Probing Recovery

`PaperLib.NumericalAnalysis.LinearAlgebra.DiagonalSparsity.SparsityGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/DiagonalSparsity/SparsityGraph.lean) · 62 public theorems · 8 definitions · 721 lines

Numerical linear algebra infrastructure for directed sparsity graphs of square matrices `Matrix (Fin n) (Fin n) R` and graph-coloring probing estimators:

1. **Directed sparsity graph and geodesic distance**: `Matrix.sparsityAdj`, `Matrix.HasDirectedWalkOfLength`, and extended geodesic distance `Matrix.geodesicDist : ℕ∞`, satisfying reflexivity, the edge bound, the triangle inequality, symmetry under symmetric sparsity patterns (including `IsSymm` and `IsHermitian`), and exact vanishing of `(A ^ d) i j` and `(Polynomial.aeval A p) i j` below `A.geodesicDist i j`.
2. **Node and graph-distance partitions**: `Matrix.IsNodePartition` and `Matrix.IsGraphDistancePartition`, with unique part membership and sum/cardinality decomposition lemmas.
3. **Probing vectors, embedded probing vectors, and exact polynomial recovery**: `Matrix.probingVec`, `Matrix.embeddedProbingVec` (with exact quadratic-form compression `dotProduct_embeddedProbingVec_mulVec`), and `Matrix.probingMatrixApprox`, proving exact trace recovery (`IsGraphDistancePartition.sum_probingVec_aeval_eq_trace`) and exact pointwise and global polynomial matrix recovery (`probingMatrixApprox_aeval_apply_of_mem`, `IsGraphDistancePartition.probingMatrixApprox_aeval_eq`).
4. **Non-vacuity and sharpness witnesses** on `Fin 3`.

**Main declarations**

- `Matrix.sparsityAdj`, `Matrix.HasDirectedWalkOfLength`, `Matrix.geodesicDist`, `Matrix.geodesicDist_self`, `Matrix.geodesicDist_le_one_of_ne_zero`, `Matrix.geodesicDist_triangle`, `Matrix.geodesicDist_symm`.
- `Matrix.pow_apply_eq_zero_of_not_hasDirectedWalkOfLength`, `Matrix.pow_apply_eq_zero_of_lt_geodesicDist`, `Matrix.aeval_apply_eq_zero_of_natDegree_lt_geodesicDist`, `Matrix.aeval_apply_eq_zero_of_mem_degreeLE`.
- `Matrix.IsNodePartition`, `Matrix.IsGraphDistancePartition`.
- `Matrix.probingVec`, `Matrix.embeddedProbingVec`, `Matrix.dotProduct_embeddedProbingVec_mulVec`, `Matrix.probingMatrixApprox`, `Matrix.mulVec_probingVec_apply`, `Matrix.sum_probingVec_quadratic_eq_trace_of_disjoint`, `Matrix.IsGraphDistancePartition.sum_probingVec_aeval_eq_trace`, `Matrix.probingMatrixApprox_aeval_apply_of_mem`, `Matrix.IsGraphDistancePartition.probingMatrixApprox_aeval_eq`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Coleman & Moré 1983](https://doi.org/10.1137/0720013), *Estimation of Sparse Jacobian Matrices and Graph Coloring Problems*


### Bauer–Fike Perturbation, Brauer Ovals, Ostrowski Discs, and Hoffman–Wielandt Bridge

`PaperLib.NumericalAnalysis.LinearAlgebra.EigenPerturbation.BauerFikeBrauerOstrowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/EigenPerturbation/BauerFikeBrauerOstrowski.lean) · 26 public theorems · 3 definitions · 834 lines

This module establishes foundational matrix eigenvalue perturbation and localization theory in numerical linear algebra, building on the canonical induced $\ell^p$ matrix operator norm `Matrix.lpOpNorm` from `PaperLib.LinearAlgebra.Matrix.InducedLpNorm`:

1. **Induced $\ell^p$ operator norm extensions**: exact diagonal-matrix evaluation `Matrix.lpOpNorm p (diagonal d) = ‖d‖` for every `1 ≤ p ≤ ∞` over `[RCLike 𝕜]`, and agreement `Matrix.lpOpNorm 2 A = ‖A‖` with the Euclidean `ℓ²` operator norm over `[RCLike 𝕜]`.
2. **Bauer–Fike eigenvalue perturbation theorem**:
- `bauer_fike_diagonalizable`: for any diagonalizable matrix `A = V * diagonal d * V⁻¹` over `[RCLike 𝕜]` and any `1 ≤ p ≤ ∞`, every `μ ∈ spectrum 𝕜 (A + E)` lies within `Matrix.lpOpNorm p V * Matrix.lpOpNorm p V⁻¹ * Matrix.lpOpNorm p E` of some `λ ∈ spectrum 𝕜 A`.
- `bauer_fike_normal_l2`: unitary-diagonalization specialization for normal complex matrices `[IsStarNormal A]` with `κ₂(V) = 1`, giving `∃ λ ∈ spectrum ℂ A, ‖μ - λ‖ ≤ ‖E‖` and the metric-distance form `Metric.infDist μ (spectrum ℂ A) ≤ ‖E‖`.
- `bauer_fike_single_eigenvector_condition`: Wilkinson's first-order eigenvalue condition number `1 / ‖⟪y, x⟫_𝕜‖` for normalized right and left eigenvectors `(x, y)` with `⟪y, x⟫_𝕜 ≠ 0`, together with exact derivative evaluation `μ' = ⟪y, E x⟫_𝕜 / ⟪y, x⟫_𝕜` and a finite-perturbation Rayleigh-quotient error identity.
3. **Brauer's ovals of Cassini and Ostrowski's convex discs**:
- `brauerOval`, `spectrum_subset_iUnion_brauerOval`, strict refinement of Gershgorin row discs, and `levy_desplanques_brauer_isUnit` (doubly diagonally dominant invertibility).
- `ostrowskiDisc`, `spectrum_subset_iUnion_ostrowskiDisc`, endpoint identification with row (`α = 1`) and column (`α = 0`) Gershgorin discs, and Ostrowski invertibility.
4. **Hoffman–Wielandt Hermitian matrix bridge**:
- `hoffman_wielandt_matrix_bridge` and `hoffman_wielandt_matrix_perm`: optimal-matching `ℓ²` eigenvalue perturbation bound `∑ k, (λ_k(A) - λ_k(B)) ^ 2 ≤ ∑ i, ∑ j, ‖A i j - B i j‖ ^ 2` for Hermitian matrices over `[RCLike 𝕜]`, bridging `TauCeti.Analysis.InnerProductSpace.HoffmanWielandt.Basic`.

**Main declarations**

- `NumericalAnalysis.EigenPerturbation.lpOpNorm_diagonal`, `NumericalAnalysis.EigenPerturbation.lpOpNorm_two_eq_l2_opNorm`.
- `NumericalAnalysis.EigenPerturbation.bauer_fike_diagonalizable`, `NumericalAnalysis.EigenPerturbation.bauer_fike_normal_l2`, `NumericalAnalysis.EigenPerturbation.infDist_spectrum_le_l2_opNorm_of_isStarNormal`, `NumericalAnalysis.EigenPerturbation.eigConditionNumber`, `NumericalAnalysis.EigenPerturbation.bauer_fike_single_eigenvector_condition`.
- `NumericalAnalysis.EigenPerturbation.brauerOval`, `NumericalAnalysis.EigenPerturbation.spectrum_subset_iUnion_brauerOval`, `NumericalAnalysis.EigenPerturbation.levy_desplanques_brauer_isUnit`.
- `NumericalAnalysis.EigenPerturbation.ostrowskiDisc`, `NumericalAnalysis.EigenPerturbation.spectrum_subset_iUnion_ostrowskiDisc`, `NumericalAnalysis.EigenPerturbation.ostrowski_isUnit`.
- `NumericalAnalysis.EigenPerturbation.hoffman_wielandt_matrix_bridge`, `NumericalAnalysis.EigenPerturbation.hoffman_wielandt_matrix_perm`.

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Demmel 1997](https://doi.org/10.1137/1.9781611971446), *Applied Numerical Linear Algebra*; [Bauer & Fike 1960](https://doi.org/10.1007/bf01386217), *Norms and exclusion theorems*; [Brauer 1948](https://doi.org/10.1215/s0012-7094-48-01577-4), *Limits for the characteristic roots of a matrix. III*; [Brauer 1952](https://doi.org/10.1215/s0012-7094-52-01910-8), *Limits for the characteristic roots of a matrix. IV: Applications to stochastic matrices*; [Hoffman & Wielandt 1953](https://doi.org/10.1215/s0012-7094-53-02004-3), *The variation of the spectrum of a normal matrix*


### Complex Matrix Pseudospectra, Numerical-Range Inclusion, and Kreiss Matrix Theorem

`PaperLib.NumericalAnalysis.LinearAlgebra.EigenPerturbation.PseudospectraKreiss` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/EigenPerturbation/PseudospectraKreiss.lean) · 30 public theorems · 3 definitions · 1,302 lines

Flags: 2 formalization caveats

This module develops Trefethen–Embree $\varepsilon$-pseudospectra and discrete-time Kreiss stability theory for complex square matrices $A \in M_{\iota \times \iota}(\mathbb{C})$ under the Euclidean $\ell^2$ operator norm $\|\cdot\|_{2 \to 2}$:

1. **Open $\varepsilon$-pseudospectrum and 4-way equivalence**:
- `epsPseudospectrum A ε`: the open $\varepsilon$-pseudospectrum $\Lambda_\varepsilon(A)$.
- `mem_epsPseudospectrum_tfae`: equivalence on `[Nonempty ι]` for `ε > 0` of (a) `z ∈ epsPseudospectrum A ε`, (b) `z ∈ spectrum ℂ A ∨ ε⁻¹ < ‖(z • 1 - A)⁻¹‖`, (c) `∃ E, ‖E‖ < ε ∧ z ∈ spectrum ℂ (A + E)` (with explicit rank-at-most-one realization `exists_rank_le_one_mem_spectrum_of_mem_epsPseudospectrum`), (d) `∃ u, ‖u‖ = 1 ∧ ‖(z • 1 - A).toEuclideanLin u‖ < ε`, and (e) `(z • 1 - A).minSingularValue < ε`.
2. **Normal ball equality and numerical-range outer inclusion**:
- `epsPseudospectrum_eq_biUnion_ball_of_isStarNormal` and `epsPseudospectrum_eq_spectrum_add_ball_of_isStarNormal`: exact identity $\Lambda_\varepsilon(A) = \sigma(A) + B(0, \varepsilon)$ for normal matrices.
- `epsPseudospectrum_subset_numericalRange_thickening`: outer inclusion $\Lambda_\varepsilon(A) \subseteq W(A) + B(0, \varepsilon)$ bridging `PaperLib.Analysis.InnerProductSpace.NumericalRange`.
3. **Pseudospectral abscissa/radius transient-growth bounds and discrete Kreiss constant**:
- `continuous_pseudospectralAbscissa_div_le_of_forall_norm_exp_le`: continuous-time transient growth lower bound on $\sup_{t \ge 0} \|e^{t A}\|_2$.
- `epsPseudospectralRadius`, `kreissConstant`, `kreiss_lower_power_norm_bound`: Neumann-series discrete resolvent bound giving $\mathcal{K}(A) \le \sup_{k \ge 0} \|A^k\|_2$ and $(\rho_\varepsilon(A) - 1) / \varepsilon \le \mathcal{K}(A)$.
4. **Kreiss Matrix Theorem**:
- `kreiss_upper_spijker_power_bound` and `kreiss_matrix_theorem_sandwich`: combining Cauchy's integral formula, integration by parts on $|z| = 1 + 1/k$, and Spijker's lemma (`spijker_rational_arc_length_le`) to prove the full two-sided discrete-stability sandwich $\mathcal{K}(A) \le \sup_{k \ge 0} \|A^k\|_2 \le e \, |\iota| \, \mathcal{K}(A)$.

**Main declarations**

- `NumericalAnalysis.EigenPerturbation.epsPseudospectrum`, `NumericalAnalysis.EigenPerturbation.mem_epsPseudospectrum_tfae`, `NumericalAnalysis.EigenPerturbation.exists_rank_le_one_mem_spectrum_of_mem_epsPseudospectrum`.
- `NumericalAnalysis.EigenPerturbation.epsPseudospectrum_eq_biUnion_ball_of_isStarNormal`, `NumericalAnalysis.EigenPerturbation.epsPseudospectrum_eq_spectrum_add_ball_of_isStarNormal`, `NumericalAnalysis.EigenPerturbation.epsPseudospectrum_subset_numericalRange_thickening`.
- `NumericalAnalysis.EigenPerturbation.epsPseudospectralRadius`, `NumericalAnalysis.EigenPerturbation.kreissConstant`, `NumericalAnalysis.EigenPerturbation.kreiss_lower_power_norm_bound`, `NumericalAnalysis.EigenPerturbation.kreiss_upper_spijker_power_bound`, `NumericalAnalysis.EigenPerturbation.kreiss_matrix_theorem_sandwich`.

**Sources**: [Trefethen & Embree 2005](https://doi.org/10.1515/9780691213101), *Spectra and Pseudospectra*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Kreiss 1962](https://doi.org/10.1007/bf01957330), *Über Die Stabilitätsdefinition Für Differenzengleichungen Die Partielle Differentialgleichungen Approximieren*; [Spijker 1991](https://doi.org/10.1007/bf01933268), *On a conjecture by LeVeque and Trefethen related to the Kreiss matrix theorem*


### Spijker's Arc-Length Lemma and Annular Circle-Integral Invariance

`PaperLib.NumericalAnalysis.LinearAlgebra.EigenPerturbation.SpijkerArcLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/EigenPerturbation/SpijkerArcLength.lean) · 3 public theorems · 1 definitions · 1,135 lines

This module establishes two complex-analytic tools used in matrix perturbation and Kreiss resolvent theory:

1. **Spijker's Lemma (1991)**: for any complex polynomials `p, q : ℂ[X]` of degree at most `n` such that `q` has no zeros on the circle `|z| = r` (`0 < r`) and `‖p(z) / q(z)‖ ≤ M` on `|z| = r`, the arc length of the image curve `θ ↦ p(r e^{i θ}) / q(r e^{i θ})` over `[0, 2π]` satisfies `∫ θ in 0..2π, ‖(d/dθ)(p(r e^{i θ}) / q(r e^{i θ}))‖ ≤ 2 * π * n * M`. The proof is elementary under standard Lean axioms, using Cauchy–Crofton directional averaging, conjugated reciprocal polynomials on `|z| = r`, finite critical-point total variation, and Tonelli–Fubini interchange.
2. **Annular circle-integral invariance**: if `g : ℂ → E` is holomorphic on an open set `U` containing the closed annulus `r ≤ ‖z‖ ≤ R` (`0 < r ≤ R`), then `∮ z in C(0, r), g z = ∮ z in C(0, R), g z`, proved by differentiating under the integral sign in the radius parameter `ρ ∈ [r, R]`.

**Main declarations**

- `NumericalAnalysis.EigenPerturbation.spijker_rational_arc_length_le`: Spijker's (1991) sharp arc-length inequality for degree-`≤ n` complex rational functions on circles.
- `NumericalAnalysis.EigenPerturbation.circleIntegral_eq_of_differentiableOn_annulus`: invariance of circle integrals across concentric circles inside a holomorphic annulus.
- `NumericalAnalysis.EigenPerturbation.spijker_rational_arc_length_sharpness_witness`: sharpness witness `p(z) = z ^ n`, `q(z) = 1` on `|z| = 1`, attaining equality `2 * π * n`.

**Sources**: [Trefethen & Embree 2005](https://doi.org/10.1515/9780691213101), *Spectra and Pseudospectra*; [Spijker 1991](https://doi.org/10.1007/bf01933268), *On a conjecture by LeVeque and Trefethen related to the Kreiss matrix theorem*


### Energy-Induced Operator Norms and Energy-Symmetric Spectral Radius Theory

`PaperLib.NumericalAnalysis.LinearAlgebra.EnergyOperatorNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/EnergyOperatorNorm.lean) · 46 public theorems · 5 definitions · 819 lines

For Hermitian positive definite weight matrices $B > 0$ on $I$ and $A > 0$ on $J$, this module develops the $(B \to A)$-energy operator norm $\|M\|_{B \to A} = \|A^{1/2} M B^{-1/2}\|_{2 \to 2}$ on rectangular and square matrices $M \in M_{J \times I}(\mathbb{K})$ ($\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$), together with its variational characterization, Rayleigh quotient attainment, submultiplicativity, isometry and Galerkin prolongation properties, Euclidean norm comparison bounds, and exact spectral-radius equality for $A$-self-adjoint operators. All results are proved under standard Lean axioms.

**Main definitions**

- `Matrix.twoMetricEnergyOpNorm`: the $(B \to A)$-energy operator norm $\|A^{1/2} M (B^{1/2})^{-1}\|_{2 \to 2}$.
- `Matrix.IsEnergySelfAdjoint`: $A$-self-adjointness $A E = E^* A$ of a square matrix $E$.

**Main results**

- `Matrix.PosDef.energyNorm_mulVec_le_twoMetricEnergyOpNorm`, `Matrix.PosDef.twoMetricEnergyOpNorm_le_iff`, `Matrix.PosDef.exists_energyNorm_mulVec_eq_twoMetricEnergyOpNorm`, `Matrix.PosDef.isGreatest_energyNorm_div_energyNorm`: action bound, variational characterization, unit-energy-sphere attainment, and Rayleigh quotient maximum.
- `Matrix.PosDef.twoMetricEnergyOpNorm_mul_le`, `Matrix.PosDef.twoMetricEnergyOpNorm_pow_le`, `Matrix.PosDef.twoMetricEnergyOpNorm_le_of_isometry`, `Matrix.PosDef.twoMetricEnergyOpNorm_eq_of_isometry`, `Matrix.PosDef.twoMetricEnergyOpNorm_conjTranspose_mul_mul_le`, `Matrix.PosDef.twoMetricEnergyOpNorm_conjTranspose_mul_mul`: submultiplicativity, powers, energy isometries, and Galerkin prolongation contraction.
- `Matrix.PosDef.norm_toEuclideanLin_le_sqrt_l2_opNorm_mul_energyNorm`, `Matrix.PosDef.energyNorm_le_sqrt_l2_opNorm_inv_mul_norm`, `Matrix.PosDef.inv_sqrt_l2_opNorm_inv_mul_energyNorm_le_norm`: two-sided comparison bounds between `A.energyNorm v` and `‖A.toEuclideanLin v‖`.
- `Matrix.IsEnergySelfAdjoint.pow`, `Matrix.IsEnergySelfAdjoint.isHermitian_conj_cfcSqrt`, `Matrix.IsEnergySelfAdjoint.twoMetricEnergyOpNorm_eq_norm_eigenvalues`, `Matrix.IsEnergySelfAdjoint.isGreatest_norm_spectrum_twoMetricEnergyOpNorm`, `Matrix.PosDef.isGreatest_norm_spectrum_map_twoMetricEnergyOpNorm`, `Matrix.IsEnergySelfAdjoint.isGreatest_norm_spectrum_real`: Hermitian similarity reduction and exact spectral-radius equality over `ℂ` and `ℝ`.
- `Matrix.exists_twoMetricEnergyOpNorm_lt_l2OpNorm_fin_two`: concrete non-diagonal `Fin 2` separation witness.

**Sources**: [Axelsson 1994](https://doi.org/10.1017/cbo9780511624100), *Iterative Solution Methods*; [Varga 2000](https://doi.org/10.1007/978-3-642-05156-2), *Matrix Iterative Analysis*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*


### Exact Additive Subspace-Correction Spectral Identity and Variational Constants

`PaperLib.NumericalAnalysis.LinearAlgebra.ExactSchwarz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ExactSchwarz.lean) · 60 public theorems · 7 definitions · 1,115 lines

Flags: 3 formalization caveats

This module develops the exact finite-dimensional spectral identity for additive subspace-correction (additive Schwarz) preconditioners with exact Galerkin local solvers `A_i = I_iᵀ A I_i` and surjective subspace assembly `I = [I_1, ..., I_s]`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Matrix.subspaceAssembly`: block row concatenation `[I_1, ..., I_s]`.
- `PaperLib.Matrix.localOperator`: Galerkin local operator `A_i = I_iᵀ A I_i`.
- `PaperLib.Matrix.blockLocalOperator`: block-diagonal local operator `diag_i(A_i)`.
- `PaperLib.Matrix.subspaceDecompMinEnergy`: minimal decomposition energy `inf_{I w = v} wᵀ D w`.
- `PaperLib.Matrix.stableDecompConst`: optimal stable-decomposition constant `C_sd`.
- `PaperLib.Matrix.overlapConst`: optimal overlap constant `C_ov`.

**Main results**

- `PaperLib.Matrix.exactSchwarzPrecondInv_eq`, `PaperLib.Matrix.posDef_exactSchwarzPrecondInv`: block factorization `P_inv = I D⁻¹ Iᵀ` and positive definiteness.
- `PaperLib.Matrix.subspaceDecomp_pythagorean`, `PaperLib.Matrix.isLeast_subspaceDecompEnergy`, `PaperLib.Matrix.subspaceDecompMinEnergy_eq_dotProduct_inv`, `PaperLib.Matrix.exists_minimizer_subspaceDecompMinEnergy`: exact Pythagorean attainment of `subspaceDecompMinEnergy`.
- `PaperLib.Matrix.posDef_exactSchwarzSymm`, `PaperLib.Matrix.stableDecompConst_pos`, `PaperLib.Matrix.minEigenvalue_exactSchwarzSymm_eq_inv_stableDecompConst`, `PaperLib.Matrix.maxEigenvalue_exactSchwarzSymm_eq_overlapConst`, `PaperLib.Matrix.spectralCond_exactSchwarzSymm_eq_mul`, `PaperLib.Matrix.rayleigh_exactSchwarzMatrix`: exact spectral endpoints and condition number.
- `PaperLib.Matrix.one_le_overlapConst`, `PaperLib.Matrix.overlapConst_le_card`: universal overlap constant bounds `1 ≤ C_ov ≤ |ι|`.

**Sources**: [Xu 1992](https://doi.org/10.1137/1034116), *Iterative Methods by Space Decomposition and Subspace Correction*; [Griebel & Oswald 1995](https://doi.org/10.1007/s002110050115), *On the abstract theory of additive and multiplicative Schwarz algorithms*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Axelsson 1994](https://doi.org/10.1017/cbo9780511624100), *Iterative Solution Methods*


### Elementary Exponential and Incomplete-Gamma Inequalities

`PaperLib.NumericalAnalysis.LinearAlgebra.ExpGammaBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ExpGammaBounds.lean) · 7 public theorems · 0 definitions · 740 lines

This module collects self-contained scalar exponential inequalities and regularized incomplete-Gamma monotonicity bounds used in the analysis of weighted exponential small-ball probabilities:

1. **Scalar exponential inequalities (`Real`)**:
- `Real.exp_neg_ge_one_sub_add_half_sq`: two-sided quadratic Taylor remainder bounds `1 - x ≤ exp (-x) ≤ 1 - x + x ^ 2 / 2`.
- `Real.pow_five_alpha_exp_le_one_sub_exp`: `(α * exp (1 - α)) ^ 5 ≤ 1 - exp (-α)` on `(0, 1 / 2]`.
- `Real.exp_neg_half_mul_add_div_exp_le_one`: `exp (-z / 2) + z / exp 1 ≤ 1` on `[0, 1]`.
- `Real.div_sub_exp_div_le_one_sub_exp_div`: `(1 - exp (-α * r)) / r ≤ 1 - exp (-α / r)` for `0 < r < 1` and `0 < α ≤ 1 / 2`.
2. **Erlang / regularized incomplete-Gamma bounds (`ProbabilityTheory`)**:
- `ProbabilityTheory.regularizedGamma_natCast_self_add_one_lt`: strict decrease of `regularizedGamma m m` with `m ≥ 1`, giving `ProbabilityTheory.exp_neg_one_le_one_sub_regularizedGamma_natCast`.
- `ProbabilityTheory.regularizedGamma_natCast_mul_le`: `regularizedGamma m (m * y) ≤ 1 - exp (-y)` for all `m ≥ 2` and `y ∈ [0, 1]`.

**Main declarations**

- `Real.exp_neg_ge_one_sub_add_half_sq`, `Real.pow_five_alpha_exp_le_one_sub_exp`, `Real.exp_neg_half_mul_add_div_exp_le_one`, `Real.div_sub_exp_div_le_one_sub_exp_div`.
- `ProbabilityTheory.regularizedGamma_natCast_self_add_one_lt`, `ProbabilityTheory.exp_neg_one_le_one_sub_regularizedGamma_natCast`, `ProbabilityTheory.regularizedGamma_natCast_mul_le`.

**Sources**: [Higham 2008](https://openalex.org/W171922849), *Functions of Matrices: Theory and Computation*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Truncated Exponential Remainders and Matrix-Weighted Gram Tail Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.ExpTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ExpTail.lean) · 59 public theorems · 5 definitions · 868 lines

Flags: 1 formalization caveat

1. **Truncated Taylor remainders `NormedSpace.expTail`**: for $a$ in a topological ring $\mathbb{A}$ and $N \in \mathbb{N}$, $\mathrm{expTail}_N(a) = \exp(a) - \sum_{k=0}^{N-1} \frac{1}{k!} a^k$, satisfying $\mathrm{expTail}_0(a) = \exp(a)$, $\mathrm{expTail}_1(a) = \exp(a) - 1$, and $\mathrm{expTail}_N(a) = \sum_{k=0}^\infty \frac{1}{(k + N)!} a^{k+N} = a^N \varphi_N(a)$ via `NumericalAnalysis.phiSeries`, with scalar-parameter differentiation and norm-instance-free matrix and matrix-vector specializations.

**Main declarations**

- `Real.summable_pow_div_factorial_add`, `Real.tsum_pow_div_factorial_ge_le`, `Real.summable_pow_sq_div_factorial_sq_add`, `Real.tsum_pow_sq_div_factorial_sq_le_sq`, `Real.tsum_pow_sq_div_factorial_sq_ge_le`: scalar exponential tail bounds.
- `NormedSpace.expTail`, `NormedSpace.expTail_def`, `NormedSpace.expTail_eq_sub_sum`, `NormedSpace.expTail_zero`, `NormedSpace.expTail_succ`, `NormedSpace.expTail_apply_zero_succ`, `NormedSpace.expTail_zero_apply_zero`, `NormedSpace.commute_expTail`, `NormedSpace.hasSum_expTail`, `NormedSpace.expTail_eq_tsum`, `NormedSpace.expTail_eq_tsum_of_algebra`, `NormedSpace.expTail_eq_pow_mul_phiSeries`, `NormedSpace.expTail_eq_phiSeries_mul_pow`, `NormedSpace.norm_expTail_succ_le`: truncated exponential remainder, $\varphi$-series factorization, and norm bound.
- `NormedSpace.hasDerivAt_expTail_zero_smul`, `NormedSpace.hasDerivAt_expTail_succ_smul`, `NormedSpace.iteratedDeriv_exp_smul`, `NormedSpace.iteratedDeriv_exp_smul_zero`, `NormedSpace.iteratedDeriv_expTail_smul`, `NormedSpace.iteratedDeriv_expTail_smul_zero`: first and iterated scalar-parameter derivatives of $\theta \mapsto \mathrm{expTail}_N(\theta a)$.
- `NormedSpace.matrix_hasSum_expTail`, `NormedSpace.matrix_expTail_eq_pow_mul_phiSeries`, `NormedSpace.matrix_expTail_eq_phiSeries_mul_pow`, `NormedSpace.hasDerivAt_mulVec_expTail_zero_smul`, `NormedSpace.hasDerivAt_mulVec_expTail_succ_smul`, `NormedSpace.iteratedDeriv_mulVec_expTail_smul`, `NormedSpace.iteratedDeriv_mulVec_expTail_smul_zero`, `NormedSpace.iteratedDeriv_mulVec_exp_smul_zero`, `NormedSpace.hasDerivAt_mul_expTail_succ_smul_apply`, `NormedSpace.iteratedDeriv_mul_expTail_smul_apply_zero`: norm-instance-free matrix and matrix-vector specializations.
- `Matrix.gramExpTerm`, `Matrix.gramExpPartial`, `Matrix.gramExpTail`, `Matrix.gramExpPartial_eq_zero_of_lt`, `Matrix.posSemidef_gramExpTerm`, `Matrix.posSemidef_gramExpPartial`, `Matrix.summable_gramExpTerm`, `Matrix.posSemidef_gramExpTail`, `Matrix.gramExpTail_eq_gramExpPartial_add`, `Matrix.l2_opNorm_gramExpTerm_le`, `Matrix.l2_opNorm_gramExpTail_le`, `Matrix.norm_dotProduct_star_gramExpTail_mulVec_le`, `Matrix.norm_inner_gramExpTail_sub_gramExpPartial_le`: Gram exponential tail series, semidefiniteness, splitting, and Euclidean truncation bounds.
- `Matrix.exists_expTail_ne_zero_and_eq_zero_fin_two`, `Matrix.exists_gramExpTail_posSemidef_ne_zero_fin_two`: nontrivial `Fin 2` witnesses.

**Sources**: [Higham 2008](https://openalex.org/W171922849), *Functions of Matrices: Theory and Computation*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Three-Dimensional Fast Diagonalization, Lexicographical Tensor Indexing, and Conditioning

`PaperLib.NumericalAnalysis.LinearAlgebra.FastDiagonalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/FastDiagonalization.lean) · 80 public theorems · 4 definitions · 1,260 lines

This module develops the algebraic, indexing, positivity, and conditioning foundations for three-dimensional fast diagonalization of Kronecker sums on product index spaces `(m₁ × m₂) × m₃`:

1. **Directional 3-factor Kronecker operators**: `Matrix.kronLeft`, `Matrix.kronMiddle`, and `Matrix.kronRight`, together with entrywise evaluation, identity/zero/addition/scalar/product laws, transposition and conjugate transposition, pairwise commutation over commutative semirings, and coordinatewise `mulVec` action on `((m₁ × m₂) × m₃) → R`.
2. **Kronecker-sum and tensor-product factorizations**: decomposition of `Matrix.kroneckerSum3` into directional operators, factorization of `(C ⊗ₖ B) ⊗ₖ A`, invertibility and inversion of triple Kronecker products, spectral diagonalization of `Matrix.kroneckerSum3`, exact unit criteria, and the fast-diagonalization inverse formula over commutative rings and fields.
3. **3D lexicographical indexing equivalence**: `Matrix.lexIndex3Equiv` identifying `((Fin n₃ × Fin n₂) × Fin n₁)` with `Fin (n₃ * n₂ * n₁)` via an explicit `Nat.div`/`Nat.mod` inverse, the cubic stride identity `i + j * n + k * n ^ 2`, and exact flat-array `mulVec` coordinate formulas for `kronRight`, `kronMiddle`, and `kronLeft`.
4. **SPD, accretive invertibility, and small-`τ` conditioning limit**: positive definiteness of `kroneckerSum3 C B A` for positive semidefinite `C, B` and positive definite `A`, nonsingularity of strictly accretive matrices (`(M + Mᴴ).PosDef → IsUnit M`) and shifted skew-Hermitian Kronecker sums, and `lim_{τ → 0} κ₂((I + τ P_K)⁻¹ (a I + τ M_K)) = 1` for `a ≠ 0`.
5. **Concrete `Fin 2` witnesses**: an active 3D fast-diagonalization inverse witness with nontrivial similarity transforms and a resonance singularity witness where `A, B, C` are each invertible yet `λ_C 0 + λ_B 0 + λ_A 0 = 0` causes `¬ IsUnit (kroneckerSum3 C B A)`.

**Main declarations**

- `Matrix.kronLeft`, `Matrix.kronMiddle`, `Matrix.kronRight`, `Matrix.commute_kronLeft_kronMiddle`, `Matrix.commute_kronLeft_kronRight`, `Matrix.commute_kronMiddle_kronRight`, `Matrix.kronLeft_mulVec_apply`, `Matrix.kronMiddle_mulVec_apply`, `Matrix.kronRight_mulVec_apply`.
- `Matrix.kroneckerSum3_eq_add_kron`, `Matrix.kronecker_three_eq_mul`, `Matrix.isUnit_kronecker_three`, `Matrix.kronecker_three_inv`, `Matrix.kroneckerSum3_diagonal`, `Matrix.kroneckerSum3_eq_conj_diagonal`, `Matrix.isUnit_kroneckerSum3_of_eig_isUnit`, `Matrix.isUnit_kroneckerSum3_iff_eig_isUnit`, `Matrix.isUnit_kroneckerSum3_of_eig_ne_zero`, `Matrix.isUnit_kroneckerSum3_iff_eig_ne_zero`, `Matrix.kroneckerSum3_inv_eq_conj_diagonal`.
- `Matrix.lexIndex3Equiv`, `Matrix.val_lexIndex3Equiv`, `Matrix.lexIndex3Equiv_symm_apply`, `Matrix.val_lexIndex3Equiv_cube`, `Matrix.kronRight_mulVec_comp_lexIndex3Equiv`, `Matrix.kronMiddle_mulVec_comp_lexIndex3Equiv`, `Matrix.kronLeft_mulVec_comp_lexIndex3Equiv`, `Matrix.kronRight_mulVec_comp_lexIndex3Equiv_cube`, `Matrix.kronMiddle_mulVec_comp_lexIndex3Equiv_cube`, `Matrix.kronLeft_mulVec_comp_lexIndex3Equiv_cube`.
- `Matrix.PosDef.kroneckerSum3_of_posSemidef_left_posDef`, `Matrix.isUnit_of_posDef_add_conjTranspose`, `Matrix.isUnit_kroneckerSum3_one_add_skewHermitian`, `Matrix.tendsto_l2CondNumber_leftPrecond_zero`.
- `Matrix.fastDiag_fin_two_witness`, `Matrix.not_isUnit_kroneckerSum3_fin_two_witness`, `Matrix.exists_fastDiag_fin_two_witnesses`.

**Sources**: [Lynch, Rice & Thomas 1964](https://doi.org/10.1007/bf01386067), *Direct solution of partial difference equations by tensor product methods*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Planar Dyadic Quadtrees, Morton Z-Order Indexing, and Multiscale Interaction Lists

`PaperLib.NumericalAnalysis.LinearAlgebra.FastMultipole.Quadtree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/FastMultipole/Quadtree.lean) · 122 public theorems · 17 definitions · 972 lines

Combinatorial and index-theoretic foundations for planar uniform dyadic quadtrees (`Box l` at refinement level `l`), Morton Z-order bit-interleaving (`mortonEquiv` and `globalMortonIdx`), Moore near-field and far-field neighborhoods (`nearField`, `farField`), and multiscale fast multipole interaction lists (`interactionList`):

1. **Planar dyadic quadtree boxes (`PaperLib.Quadtree.Box`)**:
- Coordinate grid `Box l` (`row, col : Fin (2 ^ l)`), canonical product equivalence `equivProd l : Box l ≃ Fin (2 ^ l) × Fin (2 ^ l)`, `Fintype.card (Box l) = 4 ^ l`, unique coarse root `root : Box 0`, and canonical corner `origin l : Box l`.
- Dyadic `parent`, quadrant `child` (`q : Fin 4` with `row` offset `q % 2` and `col` offset `q / 2`), and `localDigit`, satisfying `parent_child`, `child_parent_localDigit`, `child_injective`, `card_childrenFinset = 4`, and `biUnion_univ_childrenFinset`.
2. **Morton Z-order bit-interleaving and cross-level indexing**:
- Bundled bijection `mortonEquiv l : Box l ≃ Fin (4 ^ l)` with quadrant recursion `4 * p + q`, division/modulo projections, and exact bit-interleaving (`testBit_mortonEquiv_even`, `testBit_mortonEquiv_odd`).
- Cross-level offset `levelOffset l = (4 ^ l - 4) / 3` and global Z-curve index `globalMortonIdx`, satisfying `globalMortonIdx (b.child q) = 4 * globalMortonIdx b + 4 + q`, parent recovery `(globalMortonIdx c - 4) / 4 = globalMortonIdx c.parent` on `Box (l + 2)`, level-wise injectivity, and strict cross-level monotonicity for `1 ≤ l₁ < l₂`.
3. **Moore neighborhoods, multiscale far-field partition, and sharp cardinality bounds**:
- `L^∞` adjacency `IsNeighbor`, `nearField`, `farField`, and `interactionList`, with symmetry, parent preservation `IsNeighbor.parent`, and the disjoint multiscale partition `farField b = interactionList b ∪ (farField b.parent).biUnion childrenFinset`.
- Sharp 1D interval neighborhood cardinalities (`coordNear`) and 2D product factorization `card_nearField_eq_mul`, yielding `4 ≤ (nearField b).card ≤ 9` for `1 ≤ l`, `interactionList b = farField b` with `7 ≤ (interactionList b).card ≤ 12` on `Box 2`, and the sharp universal bound `(interactionList b).card ≤ 27` across all levels `l + 1` (attained whenever `b.parent` is interior, in particular at `(2, 2) : Box 3` and `(4, 4) : Box 3`).

**Main declarations**

- `PaperLib.Quadtree.Box`, `PaperLib.Quadtree.equivProd`, `PaperLib.Quadtree.card_box`, `PaperLib.Quadtree.origin`, `PaperLib.Quadtree.root`, `PaperLib.Quadtree.Box.parent`, `PaperLib.Quadtree.Box.child`, `PaperLib.Quadtree.Box.localDigit`, `PaperLib.Quadtree.parent_child`, `PaperLib.Quadtree.child_parent_localDigit`, `PaperLib.Quadtree.child_injective`, `PaperLib.Quadtree.Box.childrenFinset`, `PaperLib.Quadtree.card_childrenFinset`, `PaperLib.Quadtree.mem_childrenFinset`, `PaperLib.Quadtree.disjoint_childrenFinset`, `PaperLib.Quadtree.biUnion_univ_childrenFinset`, `PaperLib.Quadtree.mortonEquiv`, `PaperLib.Quadtree.mortonEquiv_child`, `PaperLib.Quadtree.mortonEquiv_symm_child`, `PaperLib.Quadtree.testBit_mortonEquiv_even`, `PaperLib.Quadtree.testBit_mortonEquiv_odd`, `PaperLib.Quadtree.levelOffset`, `PaperLib.Quadtree.levelOffset_succ_eq_add_pow`, `PaperLib.Quadtree.levelOffset_succ_eq_four_mul_add_four`, `PaperLib.Quadtree.globalMortonIdx`, `PaperLib.Quadtree.globalMortonIdx_child`, `PaperLib.Quadtree.globalMortonIdx_sub_four_div_four`, `PaperLib.Quadtree.globalMortonIdx_injective`, `PaperLib.Quadtree.globalMortonIdx_lt_of_level_lt`, `PaperLib.Quadtree.IsNeighbor`, `PaperLib.Quadtree.IsNeighbor.parent`, `PaperLib.Quadtree.nearField`, `PaperLib.Quadtree.farField`, `PaperLib.Quadtree.coordNear`, `PaperLib.Quadtree.card_nearField_eq_mul`, `PaperLib.Quadtree.four_le_card_nearField`, `PaperLib.Quadtree.card_nearField_le_nine`, `PaperLib.Quadtree.card_nearField_corner`, `PaperLib.Quadtree.card_nearField_interior`, `PaperLib.Quadtree.interactionList`, `PaperLib.Quadtree.interactionList_eq_filter_farField`, `PaperLib.Quadtree.interactionList_eq_sdiff_nearField`, `PaperLib.Quadtree.disjoint_interactionList_biUnion_farField_parent`, `PaperLib.Quadtree.farField_eq_union_interactionList`, `PaperLib.Quadtree.interactionList_box_two`, `PaperLib.Quadtree.seven_le_card_interactionList_box_two`, `PaperLib.Quadtree.card_interactionList_box_two_le_twelve`, `PaperLib.Quadtree.card_interactionList_add_card_nearField`, `PaperLib.Quadtree.card_interactionList_le_twenty_seven`, `PaperLib.Quadtree.card_interactionList_of_parent_interior`, `PaperLib.Quadtree.card_interactionList_box_three_two_two`.

**Literature-linked results**

- *theorem, exact match* — Multiscale partition of the far field into ancestor interaction lists and Greengard–Rokhlin's exact 27-box interaction list cardinality bound. (3 declarations; Greengard & Rokhlin 1987; Beatson & Greengard 1997)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Greengard & Rokhlin 1987](https://doi.org/10.1016/0021-9991(87)90140-9), *A fast algorithm for particle simulations*; [Beatson & Greengard 1997](https://openalex.org/W1630643170), *A short course on fast multipole methods*


### Fictitious Space Preconditioning and Matrix Interaction Multiplicities

`PaperLib.NumericalAnalysis.LinearAlgebra.FictitiousSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/FictitiousSpace.lean) · 59 public theorems · 7 definitions · 1,289 lines

Infinite-dimensional Hilbert-space and finite-dimensional symmetric positive-definite matrix theory of the Griebel–Oswald Fictitious Space Lemma (Nepomnyaschikh 1991; Griebel–Oswald 1995) together with the Dolean–Jolivet–Nataf matrix interaction-multiplicity quadratic bound and partition-of-unity positivity:

1. **Hilbert-space Fictitious Space Lemma (`InnerProductSpace`)**: for real Hilbert spaces `H`, `HD` (with zero finite-dimensionality assumptions), operator `fictitiousSpaceOp A Binv R = R ∘L Binv ∘L R.adjoint ∘L A`, variational identity, `a`-self-adjointness, nonnegativity, continuity upper bounds, surjectivity and stable-decomposition lower bounds, two-sided Rayleigh and squared `a`-energy sandwiches, real eigenvalue containment in `[c_T, c_R]`, topological isomorphism `fictitiousSpaceEquiv : H ≃L[ℝ] H` via Lax–Milgram with inverse `a`-energy bounds, and canonical `IsCoercive.continuousLinearEquivOfBilin` specializations.
2. **SPD matrix Fictitious Space conditioning (`Matrix`)**: preconditioner inverse `fictitiousSpacePrecondInv R B = R * B⁻¹ * Rᵀ` and symmetrized operator `fictitiousSpaceSymmMatrix R B A = CFC.sqrt A * (R * B⁻¹ * Rᵀ) * CFC.sqrt A`, two-sided `A`-quadratic sandwich, positive definiteness, characteristic polynomial and real spectrum invariance, and spectral condition number identity and bound `sSup (spectrum ℝ (R * B⁻¹ * Rᵀ * A)) / sInf (spectrum ℝ (R * B⁻¹ * Rᵀ * A)) = κ₂(A^{1/2} R B⁻¹ Rᵀ A^{1/2}) ≤ c_T⁻¹ * c_R`.
3. **Matrix interaction multiplicity (`Matrix.interactionMultiplicity`)**: maximum block interaction count `sup_i #{j | Q_jᵀ A Q_i ≠ 0}`, quadratic sum estimate `(∑_i Q_i U_i)ᵀ A (∑_i Q_i U_i) ≤ k̃_0 ∑_i U_iᵀ (Q_iᵀ A Q_i) U_i`, automatic positivity `1 ≤ k_0` under an algebraic partition of unity `∑_i R_iᵀ D_i R_i = 1`, and `Fin 2` positive, attainment, and non-surjective rank-deficiency witnesses.

**Main declarations**

- **Hilbert-space Fictitious Space Lemma (`InnerProductSpace`)**: `InnerProductSpace.fictitiousSpaceOp`, `InnerProductSpace.fictitiousSpaceOp_self`, `InnerProductSpace.fictitiousSpaceOp_symm`, `InnerProductSpace.fictitiousSpaceOp_nonneg`, `InnerProductSpace.surjective_of_stable_decomposition`, `InnerProductSpace.fictitiousSpaceOp_upper_bound`, `InnerProductSpace.fictitiousSpaceOp_energy_sq_le`, `InnerProductSpace.fictitiousSpaceOp_lower_bound`, `InnerProductSpace.le_fictitiousSpaceOp_energy_sq`, `InnerProductSpace.fictitiousSpaceOp_spectral_sandwich`, `InnerProductSpace.fictitiousSpaceOp_energy_sq_sandwich`, `InnerProductSpace.fictitiousSpaceOp_eigenvalue_mem_Icc`, `InnerProductSpace.fictitiousSpaceEquiv`, `InnerProductSpace.fictitiousSpaceEquiv_symm_energy_le`, `InnerProductSpace.fictitiousSpaceEquiv_symm_energy_sandwich`, `InnerProductSpace.fictitiousSpaceOp_laxMilgram_sandwich`, `InnerProductSpace.fictitiousSpaceLaxMilgramEquiv`, `InnerProductSpace.fictitiousSpaceLaxMilgramEquiv_symm_energy_le`.
- **Matrix Fictitious Space & spectral conditioning (`Matrix`)**: `Matrix.fictitiousSpacePrecondInv`, `Matrix.fictitiousSpaceSymmMatrix`, `Matrix.isSymm_fictitiousSpacePrecondInv`, `Matrix.posSemidef_fictitiousSpacePrecondInv`, `Matrix.posDef_fictitiousSpacePrecondInv_of_surjective`, `Matrix.isSymm_fictitiousSpaceSymmMatrix`, `Matrix.posSemidef_fictitiousSpaceSymmMatrix`, `Matrix.sqrt_mul_fictitiousSpacePrecondInv_mul`, `Matrix.conj_sqrt_fictitiousSpacePrecondInv_mul`, `Matrix.charpoly_fictitiousSpacePrecondInv_mul_eq_symm`, `Matrix.spectrum_fictitiousSpacePrecondInv_mul_eq_symm`, `Matrix.fictitiousSpacePrecondInv_lower_bound`, `Matrix.fictitiousSpacePrecondInv_upper_bound`, `Matrix.fictitiousSpacePrecondInv_quadratic_sandwich`, `Matrix.posDef_fictitiousSpacePrecondInv`, `Matrix.posDef_fictitiousSpaceSymmMatrix`, `Matrix.eigenvalue_mem_Icc_fictitiousSpacePrecondInv_mul`, `Matrix.spectrum_nonempty_fictitiousSpacePrecondInv_mul`, `Matrix.le_sInf_spectrum_fictitiousSpacePrecondInv_mul`, `Matrix.sSup_spectrum_fictitiousSpacePrecondInv_mul_le`, `Matrix.sSup_div_sInf_spectrum_fictitiousSpacePrecondInv_mul_eq_spectralCond`, `Matrix.spectralCond_fictitiousSpaceSymmMatrix_le`, `Matrix.sSup_div_sInf_spectrum_fictitiousSpacePrecondInv_mul_le`.
- **Interaction multiplicity & witnesses (`Matrix`)**: `Matrix.interactionMultiplicity`, `Matrix.card_filter_le_interactionMultiplicity`, `Matrix.exists_card_filter_eq_interactionMultiplicity`, `Matrix.dotProduct_sum_mulVec_le_interactionMultiplicity`, `Matrix.PosDef.dotProduct_sum_mulVec_le_interactionMultiplicity`, `Matrix.one_le_interactionMultiplicity_of_partition_of_unity`, `Matrix.exists_fictitiousSpace_and_interactionMultiplicity_witness_fin_two`, `Matrix.exists_not_posDef_fictitiousSpacePrecondInv_of_not_surjective_fin_two`.

**Sources**: [Griebel & Oswald 1995](https://doi.org/10.1007/s002110050115), *On the abstract theory of additive and multiplicative Schwarz algorithms*; [Xu 1992](https://doi.org/10.1137/1034116), *Iterative Methods by Space Decomposition and Subspace Correction*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Axelsson 1994](https://doi.org/10.1017/cbo9780511624100), *Iterative Solution Methods*


### Two-Sided Orthogonal Projections, Range Orthonormalization, and Frobenius-Tail SVD Truncation

`PaperLib.NumericalAnalysis.LinearAlgebra.FrobeniusSVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/FrobeniusSVD.lean) · 63 public theorems · 3 definitions · 1,030 lines

Flags: 1 formalization caveat

This module develops two-sided Frobenius orthogonal geometry, unconditional orthonormal column extraction for arbitrary subspaces and rectangular matrices, and cumulative Frobenius-tail truncated singular value approximation inside `namespace Matrix`:

1. **Two-sided orthogonal projection and Pythagorean best approximation (`Matrix.twoSidedOuterProj`)**: Frobenius inner-product adjointness `⟪U * S * Vᴴ, A⟫_𝕜 = ⟪S, Uᴴ * A * V⟫_𝕜` over `[RCLike 𝕜]`, idempotence and orthogonal-projection optimality of `twoSidedOuterProj U V A = U * Uᴴ * A * V * Vᴴ` when `U.IsUnitaryCols` and `V.IsUnitaryCols`, Frobenius norm preservation `‖U * S * Vᴴ‖_F = ‖S‖_F`, contraction bounds, and subspace-inclusion reproduction when column and row spaces lie inside the ranges of `U` and `V`.
2. **Unconditional orthonormal range bases (`Matrix.exists_isUnitaryCols_of_submodule`, `Matrix.exists_isUnitaryCols_range_eq`)**: extraction of an orthonormal column basis `Q` (`Qᴴ * Q = 1`) of exact dimension `Module.finrank 𝕜 W` for any subspace `W ≤ (m → 𝕜)`, and rank-revealing thin factorization `A = Q * (Qᴴ * A)` with `Q : Matrix m (Fin A.rank) 𝕜` for arbitrary rectangular (including wide) matrices.
3. **Energy identity and two-sided singular-value equivariance**: `‖A‖_F^2 = ∑ σ_j(A)^2`, Pythagorean splitting `‖A‖_F^2 = ‖A.truncatedSVD k‖_F^2 + ‖A - A.truncatedSVD k‖_F^2`, contractions `‖A.truncatedSVD k‖_F ≤ ‖A‖_F` and `‖A - A.truncatedSVD k‖_F ≤ ‖A‖_F`, exact recovery `A.truncatedSVD k = A` for `A.rank ≤ k`, and singular-value/rank invariance under two-sided unitary-column multiplication `U * S * Vᴴ`.
4. **Frobenius-tail tolerance SVD (`Matrix.frobeniusTolRank`, `Matrix.frobeniusTolSVD`)**: minimal rank `sInf {k | ‖A - A.truncatedSVD k‖_F ≤ ε}`, negative-tolerance guard (`sInf ∅ = 0`), zero-tolerance equality with `A.rank`, Mirsky–Eckart–Young Frobenius optimality, two-sided unitary-column rank equivariance, and strict-gap matrix commutation `(U * S * Vᴴ).truncatedSVD k = U * S.truncatedSVD k * Vᴴ`.
5. **Concrete `Fin` separation and benchmark witnesses**: explicit Frobenius-tail ranks and truncations on `diagonal ![4, 3]` across tolerances (`0`, `3`, `5`, `-1`), a wide `2 × 3` orthonormal range-basis witness, and a two-sided projection witness.

**Main declarations**

- `Matrix.twoSidedOuterProj`, `Matrix.frobenius_inner_mul_conjTranspose_twoSided`, `Matrix.IsUnitaryCols.frobenius_norm_twoSided`, `Matrix.IsUnitaryCols.frobenius_norm_sq_sub_twoSided`, `Matrix.IsUnitaryCols.twoSidedOuterProj_eq_self`.
- `Matrix.exists_isUnitaryCols_of_submodule`, `Matrix.exists_isUnitaryCols_range_eq`.
- `Matrix.IsUnitaryCols.singularValues_mul_conjTranspose`, `Matrix.IsUnitaryCols.singularValues_twoSided`, `Matrix.IsUnitaryCols.rank_twoSided`, `Matrix.frobenius_norm_sq_eq_sum_singularValues_sq`, `Matrix.frobenius_norm_sq_truncatedSVD_add_sub`, `Matrix.frobenius_norm_truncatedSVD_le`, `Matrix.truncatedSVD_of_rank_le`.
- `Matrix.frobeniusTolRank`, `Matrix.frobeniusTolSVD`, `Matrix.frobeniusTolRank_of_neg`, `Matrix.frobeniusTolRank_zero`, `Matrix.frobeniusTolRank_le_iff`, `Matrix.frobenius_norm_sub_frobeniusTolSVD_le`, `Matrix.frobenius_norm_frobeniusTolSVD_le`, `Matrix.frobeniusTolRank_le_of_rank_le`, `Matrix.frobeniusTolRank_twoSided`, `Matrix.IsUnitaryCols.truncatedSVD_twoSided_of_gap`.
- `Matrix.frobeniusTolRank_diag_four_three_*`, `Matrix.frobeniusTolSVD_diag_four_three_three`, `Matrix.exists_isUnitaryCols_range_eq_wide_fin_two_three`, `Matrix.twoSidedOuterProj_witness_fin_two`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*


### Hermitian Eigenpair Gap Bounds and Automatic Orthogonality

`PaperLib.NumericalAnalysis.LinearAlgebra.GapBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/GapBound.lean) · 22 public theorems · 1 definitions · 618 lines

This module develops Parlett's Hermitian eigenpair $\sin\theta$ gap theorem and its consequences for approximate eigenvector orthogonality over `RCLike` fields (`ℝ` and `ℂ`):

1. **Spectral gap (`Matrix.IsHermitian.eigengap`)**: for a Hermitian matrix $T$ on a nontrivial finite index type `n`, a real shift $\mu$, and a target eigenindex $i \in n$, the gap $\mathrm{gap}_T(\mu, i) = \min_{j \neq i} |\mu - \lambda_j|$ with its nonnegativity, characterization lemmas (`eigengap_le`, `le_eigengap_iff`), positivity criterion (`eigengap_pos_iff`), and vanishing criterion (`eigengap_eq_zero_iff`).
2. **General orthonormal eigenbasis $\sin\theta$ gap bound**: for any matrix $T$ admitting an orthonormal basis of eigenvectors $b_j$ with real eigenvalues $\lambda_j$, any nonzero vector $v$, and any $\delta \le |\mu - \lambda_j|$ ($j \neq i$), $\delta \|v\| \sin\theta(v, b_i) \le \|T v - \mu v\|$, together with its unit-vector and divided forms (guarded by $0 < \delta$).
3. **Hermitian specialization and real angle bridge**: specialization to `hT.eigenvectorBasis` and `hT.eigengap`, together with the real-space bridge `Real.sin (InnerProductGeometry.angle x y) = Real.sin (Submodule.vecAngle ℝ x y)` and the resulting `InnerProductGeometry.angle` gap bounds for real symmetric matrices.
4. **Angle-to-orthogonality and relative-gap corollaries**: for unit vectors $w_1, w_2$ near orthonormal vectors $u_1, u_2$ in any `RCLike` inner product space, $\|\langle w_1, w_2 \rangle\| \le \sin\theta(w_1, u_1) + \cos\theta(w_1, u_1) \sin\theta(w_2, u_2) \le \sin\theta(w_1, u_1) + \sin\theta(w_2, u_2)$, yielding both absolute-gap and relative-gap automatic orthogonality bounds for approximate Hermitian eigenvectors.
5. **Sharpness and `[Nontrivial]` witnesses**: concrete witnesses on `EuclideanSpace ℝ (Fin 2)` with `Matrix.diagonal ![0, 1]` attaining exact equality in Parlett's bound with $\sin\theta = 1 / \sqrt{2} > 0$, as well as positive and vanishing eigengap witnesses.

**Main declarations**

- `Matrix.IsHermitian.eigengap`, `Matrix.IsHermitian.eigengap_def`, `Matrix.IsHermitian.eigengap_nonneg`, `Matrix.IsHermitian.eigengap_le`, `Matrix.IsHermitian.le_eigengap_iff`, `Matrix.IsHermitian.eigengap_pos_iff`, `Matrix.IsHermitian.eigengap_eq_zero_iff`.
- `Matrix.mul_norm_mul_sin_vecAngle_le_norm_sub_smul_of_orthonormal`, `Matrix.mul_sin_vecAngle_le_norm_sub_smul_of_orthonormal`, `Matrix.sin_vecAngle_le_norm_sub_smul_div_of_orthonormal`.
- `Matrix.IsHermitian.eigengap_mul_norm_mul_sin_vecAngle_le`, `Matrix.IsHermitian.eigengap_mul_sin_vecAngle_le`, `Matrix.IsHermitian.sin_vecAngle_le_norm_residual_div_eigengap`, `Submodule.sin_innerProductGeometry_angle_eq_sin_vecAngle`, `Matrix.IsHermitian.eigengap_mul_sin_angle_le`, `Matrix.IsHermitian.sin_angle_le_norm_residual_div_eigengap`.
- `Submodule.norm_inner_le_sin_vecAngle_add_cos_mul_sin`, `Submodule.norm_inner_le_sin_vecAngle_add`, `Matrix.IsHermitian.norm_inner_le_of_eigengap`, `Matrix.IsHermitian.sin_vecAngle_le_of_relGap`, `Matrix.IsHermitian.norm_inner_le_of_relGap`.
- `Matrix.IsHermitian.eigengap_mul_sin_vecAngle_sharp_finTwo`, `Matrix.IsHermitian.eigengap_pos_and_zero_finTwo`.

**Sources**: [Parlett 1998](https://doi.org/10.1137/1.9781611971163), *The Symmetric Eigenvalue Problem*; [Davis & Kahan 1970](https://doi.org/10.1137/0707001), *The Rotation of Eigenvectors by a Perturbation. III*; [Demmel 1997](https://doi.org/10.1137/1.9781611971446), *Applied Numerical Linear Algebra*; [Saad 2011](https://doi.org/10.1137/1.9781611970739), *Numerical Methods for Large Eigenvalue Problems*


### Gaussian Elimination, Schur Complements, LU Factorization, and Growth Factor

`PaperLib.NumericalAnalysis.LinearAlgebra.GaussianElimination.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/GaussianElimination/Basic.lean) · 147 public theorems · 12 definitions · 1,446 lines

Flags: 1 formalization caveat

Reusable numerical linear algebra infrastructure for unpivoted Gaussian elimination over arbitrary fields and normed fields:

1. **Gaussian elimination steps and iterates**: `Matrix.geStep` and `Matrix.geIter` freezing rows and columns `≤ k`, entry freezing invariants (`Matrix.geIter_eq_self_of_le`, `Matrix.geIter_eq_min`), and equivariance under field homomorphisms, scaling, negation, transpose, and conjugate transpose.
2. **Schur complements, principal submatrices, and Schur lifting**: `Matrix.schurComplement0`, leading principal and trailing Schur-complement commutativity (`Matrix.geIter_submatrix_succ`, `Matrix.geIter_submatrix_castLE`), reverse one-step Schur lift `Matrix.geLift` with its determinant formula `Matrix.det_geLift`, and block-diagonal unit embedding `Matrix.geBlockDiagOne`.
3. **Nonzero pivots, unpivoted LU factorization, determinant, and uniqueness**: `Matrix.HasNonzeroPivots`, `Matrix.geLower` (`Matrix.IsUnitLowerTriangular`), `Matrix.geUpper` (`Matrix.IsUpperTriangular`), exact factorization `Matrix.geLower_mul_geUpper_eq`, pivot-product determinant `Matrix.det_eq_prod_pivots`, diagonal-scaling uniqueness `Matrix.exists_diagonal_mul_eq_of_lu_eq`, unit-lower LU uniqueness `Matrix.eq_of_lu_eq_lu`, and the full equivalence `Matrix.hasNonzeroPivots_iff_exists_lu`.
4. **Entrywise max norms and Gaussian elimination growth factor**: `Matrix.geMaxNorm`, `Matrix.geTraceMaxNorm`, `Matrix.growthFactor`, and `Matrix.growthFactorSup`, active-submatrix supremum reduction `Matrix.growthFactor_num_eq_sup_ge`, lower bound `1 ≤ growthFactor A`, invariance under scaling, isometric field homomorphisms, and transpose, block-diagonal embedding bounds, and concrete `[Nontrivial]` witnesses on `Fin 2` over `ℝ`.

**Main declarations**

- `Matrix.geStep`, `Matrix.geStep_def`, `Matrix.geIter`, `Matrix.geIter_zero`, `Matrix.geIter_succ`, `Matrix.geIter_eq_self_of_le`, `Matrix.geIter_eq_min`, `Matrix.geIter_map`, `Matrix.geIter_smul`, `Matrix.geIter_neg`, `Matrix.geIter_transpose`, `Matrix.geIter_conjTranspose`.
- `Matrix.schurComplement0`, `Matrix.geIter_submatrix_succ`, `Matrix.geIter_submatrix_castLE`, `Matrix.geLift`, `Matrix.geIter_geLift_succ_submatrix`, `Matrix.det_geLift`, `Matrix.geBlockDiagOne`, `Matrix.geIter_geBlockDiagOne_succ`, `Matrix.det_geBlockDiagOne`, `Matrix.isUnit_geBlockDiagOne_iff`.
- `Matrix.HasNonzeroPivots`, `Matrix.geLower`, `Matrix.geUpper`, `Matrix.isUnitLowerTriangular_geLower`, `Matrix.isUpperTriangular_geUpper`, `Matrix.geLower_mul_geUpper_eq`, `Matrix.det_eq_prod_pivots`, `Matrix.isUnit_det_of_hasNonzeroPivots`, `Matrix.exists_diagonal_mul_eq_of_lu_eq`, `Matrix.eq_of_lu_eq_lu`, `Matrix.hasNonzeroPivots_of_lu_factorization`, `Matrix.hasNonzeroPivots_iff_exists_lu`.
- `Matrix.geMaxNorm`, `Matrix.geTraceMaxNorm`, `Matrix.growthFactor`, `Matrix.growthFactorSup`, `Matrix.growthFactor_num_eq_sup_ge`, `Matrix.le_growthFactor_of_entry`, `Matrix.one_le_growthFactor`, `Matrix.growthFactor_one`, `Matrix.growthFactor_smul`, `Matrix.growthFactor_map_isometry`, `Matrix.growthFactor_transpose`, `Matrix.growthFactor_geBlockDiagOne_le`, `Matrix.growthFactor_geBlockDiagOne`, `Matrix.growthFactor_submatrix_castLE_le`, `Matrix.le_growthFactorSup`, `Matrix.growthFactorSup_mono`.

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Ouellette 1981](https://doi.org/10.1016/0024-3795(81)90232-9), *Schur complements and statistics*; [Carlson 1986](https://doi.org/10.1016/0024-3795(86)90127-8), *What are Schur complements, anyway?*


### Complete-Pivoting Growth Factor Conjectures and Small-Dimensional Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.GaussianElimination.Conjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/GaussianElimination/Conjectures.lean) · 29 public theorems · 8 definitions · 798 lines

Canonical `Prop` formulations of the open complete-pivoting growth factor conjectures over `ℝ`, conditional implications, and unconditional small-dimensional exact evaluations, upper bounds, and real and complex witnesses proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Matrix.CryerCompletePivotingConjecture`: Cryer's / folklore complete-pivoting bound `g[CP_n(ℝ)] ≤ n` (valid for `n ≤ 4`, open for `5 ≤ n ≤ 10`, refuted for `n = 13` by Gould–Edelman and `n ≥ 11` by Edelman–Urschel).
- `Matrix.CompletePivotingThresholdConjecture`: Edelman–Urschel threshold conjecture `g[CP_n(ℝ)] > n ↔ n > 10`.
- `Matrix.CompletePivotingSuperlinearConjecture`: Edelman–Urschel superlinear growth conjecture `g[CP_n(ℝ)] / n → ∞`.
- `Matrix.dayPetersonMatrix`: `3 × 3` symmetric real witness attaining `9 / 4`.
- `Matrix.sylvesterHadamardFour`: `4 × 4` Sylvester Hadamard witness attaining `4`.
- `Matrix.tornheimComplexMatrix`: Tornheim's `3 × 3` complex matrix attaining `16 / (3 * √3) > 3`.

**Main results**

- `Matrix.growthFactorSup_completePivotedSet_le_of_threshold`, `Matrix.not_cryerCompletePivotingConjecture_of_superlinear`, `Matrix.exists_superlinear_growthFactorSup_of_superlinear`: conditional consequences of the open conjectures.
- `Matrix.growthFactorSup_completePivotedSet_one`, `Matrix.isGreatest_growthFactor_completePivotedSet_two`, `Matrix.growthFactorSup_completePivotedSet_two`: exact evaluations for `n = 1, 2` over `ℝ` and `ℂ`.
- `Matrix.det_abs_le_four_of_abs_le_one_fin_three`, `Matrix.growthFactorSup_completePivotedSet_three_le`, `Matrix.growthFactorSup_completePivotedSet_three_lt_three`, `Matrix.growthFactorSup_completePivotedSet_le_of_le_three`: `3 × 3` `[-1, 1]` determinant bound `|det B| ≤ 4`, Tornheim–Cryer `2 * √2 < 3` bound, and unconditional `g[CP_n(ℝ)] ≤ n` for `n ≤ 3`.
- `Matrix.dayPetersonMatrix_mem_completePivotedSet`, `Matrix.growthFactor_dayPetersonMatrix`, `Matrix.nine_div_four_le_growthFactorSup_completePivotedSet_three`: `3 × 3` Day–Peterson lower bound `9 / 4`.
- `Matrix.sylvesterHadamardFour_mem_completePivotedSet`, `Matrix.growthFactor_sylvesterHadamardFour`, `Matrix.four_le_growthFactorSup_completePivotedSet_four`: `4 × 4` Sylvester Hadamard lower bound `4`.
- `Matrix.tornheimComplexMatrix_mem_completePivotedSet`, `Matrix.growthFactor_tornheimComplexMatrix`, `Matrix.three_lt_growthFactor_tornheimComplexMatrix`, `Matrix.three_lt_growthFactorSup_completePivotedSet_complex_three`: Tornheim's complex `3 × 3` obstruction `16 / (3 * √3) > 3`.

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Cryer 1968](https://doi.org/10.1007/bf02162514), *Pivot size in gaussian elimination*; [Gould 1991](https://doi.org/10.1137/0612025), *On Growth in Gaussian Elimination with Complete Pivoting*; [Edelman & Mascarenhas 1995](https://doi.org/10.1080/03081089508818353), *On the complete pivoting conjecture for a hadamard matrix of order 12*; [Edelman & Urschel 2024](https://doi.org/10.1137/23m1571903), *Some New Results on the Maximum Growth Factor in Gaussian Elimination*; [Day & Peterson 1988](https://doi.org/10.1080/00029890.1988.11972038), *Growth in Gaussian Elimination*


### Gaussian Elimination Pivoting Classes, Partial-Pivoting Sharpness, and Compact Attainment

`PaperLib.NumericalAnalysis.LinearAlgebra.GaussianElimination.Pivoting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/GaussianElimination/Pivoting.lean) · 105 public theorems · 7 definitions · 1,485 lines

Pivoted Gaussian elimination over normed fields and `RCLike` fields (`ℝ`, `ℂ`): pivoting matrix classes (`PP`, `CP`, `RP`, `CP^ε`, `RP^ε`), inclusions, Schur determinant factorization, threshold rook growth bounds, `2 ^ (n - 1)` partial-pivoting sharpness, `CP` attainment, and `Fin 2`/`Fin 3` witnesses over `ℝ`.

**Main declarations**

- `Matrix.partialPivotedSet`, `Matrix.completePivotedSet`, `Matrix.rookPivotedSet`, `Matrix.thresholdCompletePivotedSet`, `Matrix.thresholdRookPivotedSet`.
- `Matrix.geMaxNorm_geIter_eq_pivot`, `Matrix.geTraceMaxNorm_eq_sup_pivots`, `Matrix.growthFactor_eq_sup_pivots_div`, `Matrix.growthFactorSup_completePivotedSet_complexOfReal`.
- `Matrix.det_eq_mul_det_schurComplement0`, `Matrix.hasNonzeroPivots_of_col_bound`, `Matrix.growthFactor_le_prod_of_mem_thresholdRookPivotedSet`, `Matrix.wilkinsonPivotMatrix`, `Matrix.det_wilkinsonPivotMatrix`, `Matrix.growthFactorSup_partialPivotedSet_eq_two_pow`.
- `Matrix.exists_optimal_mem_completePivotedSet`, `Matrix.isGreatest_growthFactor_completePivotedSet`, `Matrix.one_le_growthFactorSup_completePivotedSet`, `Matrix.two_le_growthFactorSup_completePivotedSet`.

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Wilkinson 1961](https://doi.org/10.1145/321075.321076), *Error Analysis of Direct Methods of Matrix Inversion*


### Hadamard's Inequality, Wilkinson's Complete-Pivoting Bound, and Real q-Pochhammer Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.GaussianElimination.Wilkinson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/GaussianElimination/Wilkinson.lean) · 19 public theorems · 2 definitions · 865 lines

This module establishes Hadamard's determinant inequality over `ℝ` and `ℂ`, Wilkinson's quasi-polynomial complete-pivoting growth bound `2 * √n * n ^ (log n / 4)`, and quantitative real monotonicity and positivity estimates for finite and infinite $q$-Pochhammer products.

**Main definitions**

- `Matrix.wilkinsonBound`: Wilkinson's exact complete-pivoting upper bound `√n * √(∏ m ∈ Finset.Icc 2 n, (m : ℝ) ^ (1 / ((m : ℝ) - 1)))`.

**Main results**

- `Matrix.norm_det_le_prod_col_euclidNorm`, `Matrix.norm_det_le_rpow_mul_pow`, `Matrix.norm_det_le_rpow_mul_geMaxNorm_pow`: Hadamard's determinant inequality over `RCLike` fields (`ℝ`, `ℂ`), both column-wise and in uniform entrywise max-norm form.
- `Matrix.wilkinsonBound_def`, `Matrix.wilkinsonBound_zero`, `Matrix.wilkinsonBound_one`, `Matrix.wilkinsonBound_pos`, `Matrix.wilkinsonBound_mono`: defining identity, boundary values, positivity, and monotonicity of `Matrix.wilkinsonBound`.
- `Matrix.norm_lastPivot_div_le_wilkinsonBound`, `Matrix.growthFactor_le_wilkinsonBound`, `Matrix.growthFactorSup_completePivotedSet_le_wilkinsonBound`, `Matrix.wilkinsonBound_le_two_mul_sqrt_mul_rpow`, `Matrix.growthFactorSup_completePivotedSet_le_wilkinson`: Wilkinson's bound on `Matrix.completePivotedSet` and its elementary quasi-polynomial enclosure `2 * Real.sqrt n * (n : ℝ) ^ (Real.log n / 4)`.
- `NumericalAnalysis.qPochhammer_pos_of_lt_one`, `NumericalAnalysis.qPochhammer_pos_of_nonneg_of_lt_one`, `NumericalAnalysis.qPochhammer_le_one_of_nonneg`, `NumericalAnalysis.qPochhammer_antitone_of_le_one`, `NumericalAnalysis.qPochhammer_two_mul_eps_four_bounds`, `NumericalAnalysis.qPochhammerInf_ge_exp_of_nonneg`, `NumericalAnalysis.qPochhammerInf_pos_of_nonneg`, `NumericalAnalysis.qPochhammerInf_le_qPochhammer`, `NumericalAnalysis.qPochhammerInf_div_one_sub_eq_shift`, `NumericalAnalysis.qPochhammerInf_inv_two_bounds`: real positivity, monotonicity, exponential lower bounds, and extrapolation bounds for finite and infinite real $q$-Pochhammer products.

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Wilkinson 1961](https://doi.org/10.1145/321075.321076), *Error Analysis of Direct Methods of Matrix Inversion*


