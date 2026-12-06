# Linear Algebra — TensorTrain – WeightedPinv

Area `PaperLib.NumericalAnalysis.LinearAlgebra` of DeepMind's PaperLib: 363 modules, 17,073 public theorems, 2,651 definitions. This file is part 6 of 6 (44 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `TensorTrain/AlternatingLeastSquares` | 35 | Single-Core Linearization and Regularized Alternating Least Squares for Tensor Trains |
| `TensorTrain/CPCompression` | 20 | Entrywise Tensor-Train Compression of Canonical Polyadic Tensors |
| `TensorTrain/Contraction` | 26 | Tensor-Train Contractions, Hadamard Products, and Single-Core Frame Projections |
| `TensorTrain/FastGradient` | 30 | Bidirectional Sweep Fast Gradient Evaluation for Functional Tensor Trains |
| `TensorTrain/Functional` | 52 | Functional Tensor-Train Representations, Three-Way Kronecker Pencils, and `maxvol` Normalization |
| `TensorTrain/MinimalRank` | 15 | Constructive Minimal Tensor-Train Rank Existence Over Arbitrary Fields |
| `TensorTrain/MixedSobolev` | 10 | Mixed-Sobolev Parseval Identities and Uniform Gradient Bounds for Functional Tensor Trains |
| `TensorTrain/Operator` | 55 | Matrix Product Operators, Composite Tensor-Product Bridges, and Mixed-Canonical Schmidt Spectra |
| `TensorTrain/OrthogonalSVD` | 48 | Tensor Trains, Uniform-Mode Unfoldings, and TT-SVD Orthogonal Decompositions |
| `TensorTrain/Rank` | 34 | Exact Tensor-Train Rank and Fixed-Rank TT Manifold |
| `TensorTrain/SketchEstimation` | 29 | Tensor-Train Sketching for Discrete Density Estimation |
| `TensorTrain/SketchStability` | 10 | Stability and Sample Complexity of Tensor-Train Sketching |
| `TensorTrain/Truncation` | 73 | Tensor-Train Truncation, Adaptive Quasi-Optimality, and Additive Quantum-Number Sectors |
| `TikhonovExpansion` | 32 | Tikhonov Norm-Squared Expansion, Strict Monotonicity, and Spectral Forms |
| `TikhonovInfluence` | 54 | Generalized Cross-Validation and Linear Regularizing Operators |
| `ToeplitzConvolution` | 27 | Doubly Block-Toeplitz Representation of Valid 2D Convolution |
| `TotalLeastSquares/Basic` | 46 | Ordinary, Data, and Total Least Squares for Euclidean Linear Systems |
| `TotalLeastSquares/Rayleigh` | 44 | One-Dimensional Inner-Product Ordinary, Data, and Total Least Squares |
| `TotalLeastSquares/SingularValueSolution` | 38 | Singular Value Characterization and Solution of Total Least Squares |
| `TreeTensorNetwork/Barrier` | 46 | Node Log-Barrier Hessians, Sharp Convexity Dichotomy, Slice Decoupling, and Matricization |
| `TreeTensorNetwork/Basic` | 64 | Tree Tensor Network Partitions, Contractions, and Orthonormal Functional Evaluations |
| `TreeTensorNetwork/BranchContraction` | 43 | Tree Tensor Network Branch Partitions, Recursive Contractions, and Rank Separation Witnesses |
| `TreeTensorNetwork/Gauge` | 61 | Tree Tensor Network Edge Gauges, Frobenius Norm Preservation, and Weighted Procrustes |
| `TreeTensorNetwork/Messages` | 35 | Mode Matricization, Branch Gram Messages, and Kronecker Inner-Product Reductions |
| `TreeTensorNetwork/NodeCore` | 54 | Tree Tensor Network Unified Node Cores, Balanced Norm Scaling, and Partition Sums |
| `TreeTensorNetwork/Recovery` | 35 | Sketched Core Recovery, Point-Query Interpolation, and Gauge Invariance for Tree Tensor Networks |
| `TriangularJacobi` | 103 | Jacobi Iteration and Sparse Approximate Inverses for Triangular Matrices |
| `Tridiagonal` | 65 | General Tridiagonal Matrices, the Thomas Algorithm, and Diagonal-Dominant Stability |
| `TropicalScaling` | 104 | Tropical Roots, Dominance Regions, and Midpoint Scaling |
| `TruncatedSVD` | 60 | Tolerance-Truncated Singular Value Decomposition, Kronecker Factorization, and Block Decoupling |
| `UnitaryGramPinv` | 19 | Truncated Singular Values, Gram Inversion, and Unitary Pseudoinverses |
| `UnitaryProcrustes` | 68 | Frobenius Matrix Least Squares, Diagonal Weighting, and Unitary Procrustes |
| `Uzawa/BlockGradient` | 17 | One-Step Block-Gradient Double Ritz Convergence |
| `Uzawa/Defs` | 71 | Uzawa Operators, Mixed Residual Saddle-Point Systems, and Double Ritz Energies |
| `Uzawa/Exact` | 42 | Exact Uzawa Iteration and Convergence |
| `Uzawa/Inexact` | 16 | Doubly-Inexact Uzawa Iteration and Operator-Norm Contraction |
| `Uzawa/Witnesses` | 19 | Uzawa and Double Ritz Non-Vacuity and Sharpness Witnesses |
| `WeightedEnergy` | 33 | Weighted Minimum Energy, Sensitivity Bounds, and Rank-1 Schur Augmentation |
| `WeightedExpBound` | 11 | Small-Ball Upper Bound for Weighted Sums of Independent Exponential Variables |
| `WeightedExpConvolution` | 18 | Convolution Densities and Unimodality of Weighted Exponential Sums |
| `WeightedExpIntegral` | 10 | Integral Representations and Continuity of Weighted Exponential Sums |
| `WeightedExpVariational` | 4 | Variational Structure of Weighted Exponential Small-Ball Probabilities |
| `WeightedMinNorm` | 35 | Weighted Minimum-Norm Solves, Gram Pseudoinverses, and KKT Saddle-Point Systems |
| `WeightedPinv` | 47 | Orthogonal Range Projectors, Joint Gram Matrices, and Eldén's Weighted Pseudoinverse |

### Single-Core Linearization and Regularized Alternating Least Squares for Tensor Trains

`PaperLib.NumericalAnalysis.LinearAlgebra.TensorTrain.AlternatingLeastSquares` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TensorTrain/AlternatingLeastSquares.lean) · 35 public theorems · 7 definitions · 548 lines

Single-core replacement (`updateCore`), environment-contracted core feature tensors (`fttCoreFeature`), core-Frobenius regularized empirical least-squares risk (`fttEmpiricalRisk`), coercive single-core ridge subproblem solvability, and multi-core alternating least squares (ALS) sweep monotonicity (`alsStep`, `alsSweep`) for functional tensor trains under standard Lean axioms.

**Main declarations**

- `TensorTrain.updateCore`, `TensorTrain.fttCoreFeature`, `TensorTrain.fttCoreFeature_updateCore_self`, `TensorTrain.fttEval_eq_sum_cores_mul_fttCoreFeature`, `TensorTrain.fttEval_updateCore`.
- `TensorTrain.fttEmpiricalRisk`, `TensorTrain.fttEmpiricalRisk_nonneg`, `TensorTrain.fttCoreObjective`, `TensorTrain.fttEmpiricalRisk_updateCore_eq`, `TensorTrain.fttEmpiricalRisk_updateCore_sub_self`, `TensorTrain.fttEmpiricalRisk_updateCore_le`, `TensorTrain.exists_minimizer_fttCoreObjective`, `TensorTrain.alsOptimalCore`, `TensorTrain.alsStep`, `TensorTrain.alsSweep`, `TensorTrain.fttEmpiricalRisk_alsSweep_le`, `TensorTrain.antitone_fttEmpiricalRisk_iterate_alsSweep`, `TensorTrain.exists_strict_descent_fttEmpiricalRisk_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Defines single-core replacement, environment-contracted core features, Frobenius-regularized empirical risk, and alternating least squares (ALS) steps and sweeps for functional tensor trains. (7 declarations; Holtz, Rohwedder & Schneider 2012; Bigoni, Engsig-Karup & Marzouk 2016; Gorodetsky, Karaman & Marzouk 2019)
- *theorem, exact match* — Proves single-core multilinear factorization, solvability of regularized core ridge subproblems, and monotone descent of regularized empirical risk across ALS steps and sweeps. (8 declarations; Holtz, Rohwedder & Schneider 2012; Oseledets 2011; Gorodetsky, Karaman & Marzouk 2019)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Holtz, Rohwedder & Schneider 2012](https://doi.org/10.1137/100818893), *The Alternating Linear Scheme for Tensor Optimization in the Tensor Train Format*; [Bigoni, Engsig-Karup & Marzouk 2016](https://doi.org/10.1137/15m1036919), *Spectral Tensor-Train Decomposition*; [Gorodetsky, Karaman & Marzouk 2019](https://doi.org/10.1016/j.cma.2018.12.015), *A continuous analogue of the tensor-train decomposition*; [Oseledets 2011](https://doi.org/10.1137/090752286), *Tensor-Train Decomposition*


### Entrywise Tensor-Train Compression of Canonical Polyadic Tensors

`PaperLib.NumericalAnalysis.LinearAlgebra.TensorTrain.CPCompression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TensorTrain/CPCompression.lean) · 20 public theorems · 7 definitions · 1,057 lines

Flags: 1 formalization caveat

This module formalizes canonical polyadic (CP) tensor factorizations, bounded tensor-train (TT) rank predicates, and Budzinskiy's probabilistic entrywise low-rank TT approximation theorem for CP tensors via sequential Gaussian random embeddings:

1. **CP tensors**: `TensorTrain.cpTensor` evaluates the length-$m$ CP contraction $\sum_{\alpha=1}^m \prod_{p=0}^{d-1} A_p(i_p, \alpha)$ with outer-product and scaling identities.
2. **Bounded TT rank and compression rank**: `TensorTrain.AdmitsTTRankLe` asserts a TT decomposition with all bond dimensions at most $r$ (equivalently uniform interior bond rank $r$ for $r \ge 1$), and `TensorTrain.cpCompressionRank` specifies $\lceil (c_d / \varepsilon^2) \log(2 e \prod_p n_p) \rceil$ with $c_d = 9 \max(d, 1)^2 9^d$.
3. **Entrywise TT compression of CP tensors**: `TensorTrain.exists_admitsTTRankLe_norm_cpTensor_sub_le` proves that every CP tensor on nonempty finite modes admits a TT approximation $G$ of bond rank at most `cpCompressionRank n ε` with $\| \llbracket A_0, \dots, A_{d-1} \rrbracket - G \|_\infty \le \varepsilon \prod_p \|A_p\|_{2,\infty}$, paired with a concrete $3$-mode strict rank-compression example.

**Main declarations**

- `TensorTrain.cpTensor`, `TensorTrain.cpTensor_eq_sum_outerProd`, `TensorTrain.cpTensor_smul_factor`
- `TensorTrain.AdmitsTTRankLe`, `TensorTrain.admitsTTRankLe_iff`, `TensorTrain.admitsTTRankLe_mono`, `TensorTrain.admitsTTRankLe_zero`, `TensorTrain.admitsTTRankLe_smul`, `TensorTrain.rank_prefixUnfolding_le_of_admitsTTRankLe`, `TensorTrain.le_of_hasTTRank_of_admitsTTRankLe`
- `TensorTrain.cpCompressionConst`, `TensorTrain.cpCompressionRank`, `TensorTrain.one_le_cpCompressionRank`
- `TensorTrain.exists_admitsTTRankLe_norm_cpTensor_sub_le`, `TensorTrain.exists_strict_ttRank_lt_cpCompression_witness`

**Literature-linked results**

- *theorem, close match* — Defines canonical polyadic (CP) tensor contractions, bounded tensor-train rank predicates, and the logarithmic entrywise compression-rank threshold. (4 declarations; Kolda & Bader 2009; Oseledets 2011; Hackbusch 2012)
- *theorem, close match* — Proves probabilistic entrywise low-rank tensor-train compression of CP tensors in the max norm via sequential Gaussian embeddings, plus a 3-mode strict rank-compression witness. (5 declarations; Oseledets 2011; Kolda & Bader 2009; Vershynin 2018)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*; [Oseledets 2011](https://doi.org/10.1137/090752286), *Tensor-Train Decomposition*


### Tensor-Train Contractions, Hadamard Products, and Single-Core Frame Projections

`PaperLib.NumericalAnalysis.LinearAlgebra.TensorTrain.Contraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TensorTrain/Contraction.lean) · 26 public theorems · 13 definitions · 641 lines

Contraction, Hadamard-product, and single-core Galerkin-frame algebra for finite tensor-train (`TTDecomposition`) representations on multiway arrays `((p : Fin d) → Fin (n p)) → R`:

- Unimodal sum contraction (`modeSumSlice`, `prefixSumMat`, `sumEval`, `sum_eval`) collapsing an exponential multi-index sum `∑ i, T.eval i` into a chain of `r_p × r_{p+1}` matrix products;
- Hadamard product of tensor trains (`hadamardRank`, `hadamard`, `eval_hadamard`, `sum_eval_mul`) and inner-product contraction `∑ i, T₁.eval i * T₂.eval i`;
- Single-core linear frame matrices (`coreVec`, `frameMatrix`, `eval_eq_frameMatrix_mulVec`) and Galerkin variational optimality for alternating linear schemes (`frameMatrix_galerkin_eq`, `frameMatrix_galerkin_optimality`).

**Main declarations**

- `TensorTrain.TTDecomposition.modeSumSlice`, `TensorTrain.TTDecomposition.prefixSumMat`, `TensorTrain.TTDecomposition.sumEval`, `TensorTrain.TTDecomposition.sum_eval`, `TensorTrain.TTDecomposition.sum_mul_outerProd`.
- `TensorTrain.TTDecomposition.hadamardRank`, `TensorTrain.TTDecomposition.hadamard`, `TensorTrain.TTDecomposition.eval_hadamard`, `TensorTrain.admitsTTWithRanks_mul`, `TensorTrain.TTDecomposition.sum_eval_mul`.
- `TensorTrain.TTDecomposition.coreVec`, `TensorTrain.TTDecomposition.frameMatrix`, `TensorTrain.TTDecomposition.eval_eq_frameMatrix_mulVec`, `TensorTrain.TTDecomposition.frameMatrix_galerkin_eq`, `TensorTrain.TTDecomposition.frameMatrix_galerkin_optimality`.
- `TensorTrain.exists_sumEval_rank_two_fin_two`, `TensorTrain.exists_rank_two_sumEval_ne_prod_entry_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Defines unimodal tensor-train sum contractions, Hadamard products of TT decompositions, and single-core linear Galerkin frame matrices. (8 declarations; Oseledets 2011; Holtz, Rohwedder & Schneider 2012)
- *theorem, exact match* — Proves exact sum-contraction and Hadamard-product evaluation formulas, TT inner-product contraction, and Galerkin variational optimality for single-core alternating linear schemes. (7 declarations; Oseledets 2011; Holtz, Rohwedder & Schneider 2012)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Oseledets 2011](https://doi.org/10.1137/090752286), *Tensor-Train Decomposition*; [Holtz, Rohwedder & Schneider 2012](https://doi.org/10.1137/100818893), *The Alternating Linear Scheme for Tensor Optimization in the Tensor Train Format*


### Bidirectional Sweep Fast Gradient Evaluation for Functional Tensor Trains

`PaperLib.NumericalAnalysis.LinearAlgebra.TensorTrain.FastGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TensorTrain/FastGradient.lean) · 30 public theorems · 6 definitions · 462 lines

Bidirectional prefix/suffix vector-sweep fast gradient evaluation (`fttFastGrad`) for functional tensor trains, establishing upward/downward vector-matrix sweep recurrences, univariate coordinate partial-derivative exactness over nontrivially normed fields, `C^m` smoothness and Euclidean Fréchet gradient bridges on `EuclideanSpace ℝ (Fin d)`, and linear `(3 * d - 2) * m * r ^ 2` vs. naive `d ^ 2 * m * r ^ 2` scalar core-contraction complexity bounds.

**Main declarations**

- `TensorTrain.fttDerivCoreSlice`, `TensorTrain.fttPrefixVec`, `TensorTrain.fttSuffixVec`, `TensorTrain.fttFastGrad`.
- `TensorTrain.fttPrefixVec_zero`, `TensorTrain.fttPrefixVec_succ`, `TensorTrain.fttSuffixVec_last`, `TensorTrain.fttSuffixVec_of_lt`, `TensorTrain.fttEval_eq_fttPrefixVec_dotProduct_fttSuffixVec`.
- `TensorTrain.hasDerivAt_fttEval_update_fttFastGrad`, `TensorTrain.fttFastGrad_eq_deriv_update`, `TensorTrain.differentiableAt_fttEval_euclidean`, `TensorTrain.contDiff_fttEval_euclidean`, `TensorTrain.gradient_fttEval_euclidean_of_differentiableAt`, `TensorTrain.hasFDerivAt_fttEval_euclidean_of_differentiableAt`, `TensorTrain.hasFDerivAt_fttEval_euclidean`, `TensorTrain.gradient_fttEval_euclidean`.
- `TensorTrain.fttSweepCoreContractions`, `TensorTrain.fttNaiveCoreContractions`, `TensorTrain.fttSweepCoreContractions_eq_add_of_one_le`, `TensorTrain.fttSweepCoreContractions_le_mul`, `TensorTrain.fttSweepCoreContractions_lt_fttNaiveCoreContractions_of_three_le`, `TensorTrain.fttSweepCoreContractions_lt_fttNaiveCoreContractions`.
- `TensorTrain.exists_fttFastGrad_and_gradient_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Defines bidirectional prefix/suffix vector sweeps for fast gradient evaluation of functional tensor trains and their scalar contraction counts. (6 declarations; Gorodetsky, Karaman & Marzouk 2019; Bigoni, Engsig-Karup & Marzouk 2016)
- *theorem, exact match* — Proves exactness of bidirectional prefix/suffix sweep gradients for functional tensor trains, C^m smoothness and Fréchet gradient bridges, and linear-in-dimension contraction complexity. (7 declarations; Gorodetsky, Karaman & Marzouk 2019; Bigoni, Engsig-Karup & Marzouk 2016; Oseledets 2011)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Gorodetsky, Karaman & Marzouk 2019](https://doi.org/10.1016/j.cma.2018.12.015), *A continuous analogue of the tensor-train decomposition*; [Bigoni, Engsig-Karup & Marzouk 2016](https://doi.org/10.1137/15m1036919), *Spectral Tensor-Train Decomposition*; [Oseledets 2011](https://doi.org/10.1137/090752286), *Tensor-Train Decomposition*


### Functional Tensor-Train Representations, Three-Way Kronecker Pencils, and `maxvol` Normalization

`PaperLib.NumericalAnalysis.LinearAlgebra.TensorTrain.Functional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TensorTrain/Functional.lean) · 52 public theorems · 8 definitions · 964 lines

Flags: 1 formalization caveat

General Layer 3 infrastructure for functional tensor-train (FTT) function representations (`fttCoreSlice`, `fttPrefixMat`, `fttSuffixMat`, `fttEval`, unconditional Cartesian expansion, Vandermonde/Lagrange collocation, tensor-product quadrature factorization, exact univariate partial derivatives, and recursive prefix updates), three-way Kronecker generalized-diagonalization normal equations over commutative rings, and maximum-volume (`maxvol`) submatrix row-swap calculus.

**Main declarations**

- `TensorTrain.fttCoreSlice`, `TensorTrain.fttPrefixMat`, `TensorTrain.fttSuffixMat`, `TensorTrain.fttEval`, `TensorTrain.fttQuadPrefixMat`, `TensorTrain.fttEval_eq_sum_eval_mul_prod`, `TensorTrain.fttCoreSlice_eq_slice_mapCore`, `TensorTrain.fttCoreSlice_pts_of_lagrange`, `TensorTrain.fttEval_pts_of_lagrange`, `TensorTrain.sum_prod_mul_fttEval_eq_fttQuadPrefixMat`.
- `TensorTrain.fttPrefixMat_succ_eq_of_eq_lt`, `TensorTrain.hasDerivAt_fttCoreSlice_apply`, `TensorTrain.deriv_fttCoreSlice_apply`, `TensorTrain.hasDerivAt_fttEval_update`, `TensorTrain.deriv_fttEval_update`, `TensorTrain.hasDerivAt_fttPrefixMat_succ_of_lt`, `TensorTrain.deriv_fttPrefixMat_succ_of_lt`, `TensorTrain.hasDerivAt_fttPrefixMat_succ_self`, `TensorTrain.deriv_fttPrefixMat_succ_self`.
- `Matrix.transpose_kronecker3`, `Matrix.mul_kronecker3_mul`, `Matrix.kronecker3_mulVec_mul`, `Matrix.kronecker3_sum_diagonal`, `Matrix.kronecker3_generalized_diag_eq`, `Matrix.kronecker3_generalized_diag_eq'`, `Matrix.kronecker3_normal_eq_iff`, `Matrix.existsUnique_kronecker3_normal_eq`.
- `Matrix.maxvolCoeff`, `Matrix.maxvolCoeff_submatrix_eq_one`, `Matrix.maxvolCoeff_mul_submatrix`, `Matrix.maxvolCoeff_mul_right`, `Matrix.det_submatrix_update_eq_maxvolCoeff_mul`, `Matrix.abs_det_submatrix_update_eq`, `Matrix.forall_abs_det_submatrix_update_le_iff`, `Matrix.forall_abs_det_submatrix_update_le_mul_iff`.
- `Matrix.exists_kronecker3_generalized_diag_fin_two`, `Matrix.exists_kronecker3_generalized_diag_ne_of_not_congr_one_fin_two`, `Matrix.exists_maxvolCoeff_abs_le_one_fin_two`, `Matrix.exists_maxvolCoeff_abs_gt_one_fin_two`, `TensorTrain.exists_fttEval_and_hasDerivAt_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Defines functional tensor-train (FTT) core slices, prefix/suffix contractions, quadrature factorizations, and maxvol row-swap coefficient matrices. (6 declarations; Bigoni, Engsig-Karup & Marzouk 2016; Gorodetsky, Karaman & Marzouk 2019; Goreinov, Oseledets, Savostyanov et al. 2010; Oseledets & Tyrtyshnikov 2010)
- *theorem, exact match* — Proves FTT Cartesian basis expansion, Lagrange collocation, tensor-product quadrature factorization, univariate partial differentiation, 3-way Kronecker normal equations, and maxvol row-swap determinant identities. (9 declarations; Bigoni, Engsig-Karup & Marzouk 2016; Gorodetsky, Karaman & Marzouk 2019; Goreinov, Oseledets, Savostyanov et al. 2010; Oseledets & Tyrtyshnikov 2010)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Bigoni, Engsig-Karup & Marzouk 2016](https://doi.org/10.1137/15m1036919), *Spectral Tensor-Train Decomposition*; [Gorodetsky, Karaman & Marzouk 2019](https://doi.org/10.1016/j.cma.2018.12.015), *A continuous analogue of the tensor-train decomposition*; [Goreinov, Oseledets, Savostyanov et al. 2010](https://doi.org/10.1142/9789812836021_0015), *How to Find a Good Submatrix*; [Oseledets & Tyrtyshnikov 2010](https://doi.org/10.1016/j.laa.2009.07.024), *TT-cross approximation for multidimensional arrays*


### Constructive Minimal Tensor-Train Rank Existence Over Arbitrary Fields

`PaperLib.NumericalAnalysis.LinearAlgebra.TensorTrain.MinimalRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TensorTrain/MinimalRank.lean) · 15 public theorems · 3 definitions · 335 lines

Constructive existence of exact minimal-rank tensor-train (TT) decompositions over arbitrary fields (Holtz–Rohwedder–Schneider) under standard Lean axioms, together with the characterization of exact prefix-unfolding rank (`HasTTRank`) as the unique pointwise minimum (`IsLeast`) among all admissible TT bond-rank profiles and sharpness at `d = 0`.

**Main declarations**

- `TensorTrain.canonicalTTRank`, `TensorTrain.canonicalTTRank_def`, `TensorTrain.canonicalTTRank_apply`, `TensorTrain.canonicalTTRank_zero_of_ne_zero`, `TensorTrain.canonicalTTRank_last_of_ne_zero`, `TensorTrain.neZero_canonicalTTRank_zero_of_ne_zero`, `TensorTrain.neZero_canonicalTTRank_last_of_ne_zero`.
- `TensorTrain.hasTTRank_canonicalTTRank_of_ne_zero`, `TensorTrain.exists_ttDecomposition_canonicalTTRank_of_ne_zero`, `TensorTrain.exists_ttDecomposition_canonicalTTRank`, `TensorTrain.admitsTTWithRanks_canonicalTTRank_of_ne_zero`, `TensorTrain.admitsTTWithRanks_of_hasTTRank`, `TensorTrain.isLeast_admitsTTWithRanks_of_hasTTRank`, `TensorTrain.hasTTRank_iff_isLeast_admitsTTWithRanks`.
- `TensorTrain.exists_canonicalTTRank_identity_fin_two`, `TensorTrain.exists_not_admitsTTWithRanks_zero_modes`.

**Literature-linked results**

- *theorem, exact match* — Defines the canonical TT bond-rank profile given by the matrix ranks of prefix unfoldings. (1 declaration; Holtz, Rohwedder & Schneider 2012; Oseledets 2011)
- *theorem, exact match* — Proves constructive existence of minimal-rank TT decompositions over arbitrary fields and characterizes HasTTRank as the unique pointwise least admissible TT bond-rank profile. (6 declarations; Holtz, Rohwedder & Schneider 2012; Oseledets 2011; Hackbusch 2012)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Holtz, Rohwedder & Schneider 2012](https://doi.org/10.1007/s00211-011-0419-7), *On manifolds of tensors of fixed TT-rank*; [Oseledets 2011](https://doi.org/10.1137/090752286), *Tensor-Train Decomposition*


### Mixed-Sobolev Parseval Identities and Uniform Gradient Bounds for Functional Tensor Trains

`PaperLib.NumericalAnalysis.LinearAlgebra.TensorTrain.MixedSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TensorTrain/MixedSobolev.lean) · 10 public theorems · 0 definitions · 248 lines

Mixed partial differentiation of functional tensor trains (`TensorTrain.fttEval`), exact Parseval isometries between the multivariate dominating mixed-smoothness norm `H^2_mix([a, b]^d)` and the discrete Euclidean `ℓ^2` norm of the underlying tensor train under univariate `H^2([a, b])`- orthonormal bases, uniform `L^∞([a, b]^d)` and coordinate/Euclidean gradient bounds via `H^2_mix([a, b]^d)`, and an explicit bivariate rank-`2` witness on `[0, 1]^2`, proved under standard Lean axioms.

**Main declarations**

- `TensorTrain.mixedPartial_fttEval`, `TensorTrain.mixedH2NormSq_fttEval_eq_sum_eval_sq`, `TensorTrain.mixedH2NormSq_fttEval_sub_eq_sum_sub_sq`.
- `TensorTrain.sq_fttEval_le_mixedH2NormSq`, `TensorTrain.sq_deriv_fttEval_le_mixedH2NormSq`, `TensorTrain.sum_sq_deriv_fttEval_le_mixedH2NormSq`, `TensorTrain.sq_fttEval_sub_le_mixedH2NormSq`, `TensorTrain.sq_deriv_fttEval_sub_le_mixedH2NormSq`, `TensorTrain.sum_sq_deriv_fttEval_sub_le_mixedH2NormSq`.
- `TensorTrain.exists_fttEval_mixedH2NormSq_and_deriv_le_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Proves mixed-Sobolev H²_mix Parseval isometries between functional tensor trains and discrete ℓ² core norms, together with uniform L^∞ and gradient error bounds. (9 declarations; Bigoni, Engsig-Karup & Marzouk 2016; Schneider & Uschmajew 2014; Bachmayr 2023)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Bigoni, Engsig-Karup & Marzouk 2016](https://doi.org/10.1137/15m1036919), *Spectral Tensor-Train Decomposition*; [Schneider & Uschmajew 2014](https://doi.org/10.1016/j.jco.2013.10.001), *Approximation rates for the hierarchical tensor format in periodic Sobolev spaces*; [Bachmayr 2023](https://doi.org/10.1017/s0962492922000125), *Low-rank tensor methods for partial differential equations*


### Matrix Product Operators, Composite Tensor-Product Bridges, and Mixed-Canonical Schmidt Spectra

`PaperLib.NumericalAnalysis.LinearAlgebra.TensorTrain.Operator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TensorTrain/Operator.lean) · 55 public theorems · 31 definitions · 983 lines

Finite-dimensional matrix product operators (`TTOperator`), composite `PiTensorProduct` state-space isomorphisms, MPO-to-TT Kronecker contractions, algebraic and spatial concatenation laws, canonical core forms, and mixed-canonical Frobenius and Schmidt singular-value invariance.

**Main declarations**

- `TensorTrain.piTensorKet`, `TensorTrain.piTensorEquiv`, `TensorTrain.TTOperator`, `TensorTrain.TTOperator.eval`, `TensorTrain.TTOperator.toLinearMap`, `TensorTrain.TTOperator.toPiTensorLinearMap`, `TensorTrain.TTOperator.applyTT`, `TensorTrain.TTOperator.idOp`, `TensorTrain.TTOperator.smul`, `TensorTrain.TTOperator.add`, `TensorTrain.TTOperator.comp`, `TensorTrain.appendMode`, `TensorTrain.splitModeEquiv`, `TensorTrain.appendRank`, `TensorTrain.TTDecomposition.append`, `TensorTrain.TTOperator.append`.
- `TensorTrain.TTDecomposition.IsLeftCanonicalAt`, `TensorTrain.TTDecomposition.IsRightCanonicalAt`, `TensorTrain.TTDecomposition.leftBlockMat`, `TensorTrain.TTDecomposition.rightBlockMat`, `TensorTrain.sum_sq_mul_center_mul_eq`, `TensorTrain.posSingularValueSet_mul_center_mul`.

**Literature-linked results**

- *theorem, exact match* — Defines finite-dimensional matrix product operators (TTOperator), PiTensorProduct bridges, algebraic/spatial concatenation operations, and left/right canonical core forms. (17 declarations; Oseledets 2010; Schollwöck 2011; Chan, Keselman, Nakatani et al. 2016)
- *theorem, exact match* — Proves MPO-to-TT contraction, operator addition and composition, spatial concatenation laws, and mixed-canonical Frobenius and Schmidt singular-value invariance. (10 declarations; Oseledets 2010; Schollwöck 2011; Chan, Keselman, Nakatani et al. 2016)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Oseledets 2010](https://doi.org/10.1137/090757861), *Approximation of 2^d × 2^d Matrices Using Tensor Decomposition*; [Schollwöck 2011](https://doi.org/10.1016/j.aop.2010.09.012), *The density-matrix renormalization group in the age of matrix product states*; [Chan, Keselman, Nakatani et al. 2016](https://doi.org/10.1063/1.4955108), *Matrix product operators, matrix product states, and ab initio density matrix renormalization group algorithms*


### Tensor Trains, Uniform-Mode Unfoldings, and TT-SVD Orthogonal Decompositions

`PaperLib.NumericalAnalysis.LinearAlgebra.TensorTrain.OrthogonalSVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TensorTrain/OrthogonalSVD.lean) · 48 public theorems · 16 definitions · 821 lines

This module develops the finite-dimensional tensor-train (TT) format and its orthogonal projection geometry on uniform-mode real tensors `T : (Fin d → Fin n) → ℝ`, compatible with `PaperLib.LinearAlgebra.TensorProduct.OuterProduct`, `PaperLib.LinearAlgebra.TensorProduct.ModeProduct`, and `PaperLib.LinearAlgebra.Matrix.MatrixSpectral`:

1. **Canonical index splittings and `k`-th unfoldings**: `TensorTrain.finSplitEquiv`, `TensorTrain.finPrefixStepEquiv`, `TensorTrain.finSuffixStepEquiv`, and `TensorTrain.unfolding`, together with Frobenius-norm preservation (`TensorTrain.frobNormSq_unfolding`, `TensorTrain.frobNorm_unfolding`), linearity (`unfolding_add`, `unfolding_sub`, `unfolding_smul`), and rank-one outer-product factorization (`unfolding_outerProd`).
2. **Tensor Train representation and prefix contractions**: `TensorTrain`, `TensorTrain.eval`, `TensorTrain.prefixMat`, `TensorTrain.stepMat`, `TensorTrain.prefixProj`, `TensorTrain.stepProj`, Kronecker step recurrence (`TensorTrain.prefixMat_succ_eq_kronecker_mul`), full-prefix evaluation (`TensorTrain.eval_eq_prefixMat_last`), and projected last-core reconstruction (`TensorTrain.unfolding_eval_last_eq`).
3. **Left-orthogonality and TT-SVD Pythagorean error decompositions**: `TensorTrain.IsLeftOrthogonal`, preservation of orthonormal columns across all prefix matrices (`TensorTrain.isOrthonormalCols_prefixMat`), the single-step Kronecker-projector isometry and Pythagorean recursion (`TensorTrain.frobNormSq_stepProj_sub_eq`, `TensorTrain.frobNormSq_proj_sub_eq_add`, `TensorTrain.frobNormSq_prefixProj_sub_eq_sum`), and the final-core perturbation decomposition (`TensorTrain.frobNormSq_sub_eval_eq_add`).

**Main declarations**

- `TensorTrain.finSplitEquiv`, `TensorTrain.finPrefixStepEquiv`, `TensorTrain.finSuffixStepEquiv`, `TensorTrain.unfolding`, `TensorTrain.frobNormSq_unfolding`, `TensorTrain.frobNorm_unfolding`, `TensorTrain.unfolding_outerProd`.
- `TensorTrain`, `TensorTrain.eval`, `TensorTrain.prefixMat`, `TensorTrain.stepMat`, `TensorTrain.prefixProj`, `TensorTrain.stepProj`, `TensorTrain.prefixMat_succ_eq_kronecker_mul`, `TensorTrain.eval_eq_prefixMat_last`, `TensorTrain.unfolding_eval_last_eq`.
- `TensorTrain.IsLeftOrthogonal`, `TensorTrain.isOrthonormalCols_prefixMat`, `TensorTrain.frobNormSq_stepProj_sub_eq`, `TensorTrain.frobNormSq_proj_sub_eq_add`, `TensorTrain.frobNormSq_prefixProj_sub_eq_sum`, `TensorTrain.frobNormSq_sub_eval_eq_add`.
- `TensorTrain.witnessLeftOrthogonalFinTwo`, `TensorTrain.witnessNonOrthogonalFinTwo`.

**Literature-linked results**

- *theorem, exact match* — Defines uniform-mode tensor unfoldings, the TensorTrain carrier, prefix contractions, orthogonal projectors, and left-orthogonal TT cores. (8 declarations; Oseledets 2011; Holtz, Rohwedder & Schneider 2012; Lubich, Oseledets & Vandereycken 2015)
- *theorem, exact match* — Proves Frobenius-norm preservation of unfoldings, prefix orthonormality for left-orthogonal tensor trains, and the TT-SVD Pythagorean error decomposition. (9 declarations; Oseledets 2011; Holtz, Rohwedder & Schneider 2012; Lubich, Oseledets & Vandereycken 2015)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Oseledets 2011](https://doi.org/10.1137/090752286), *Tensor-Train Decomposition*; [Holtz, Rohwedder & Schneider 2012](https://doi.org/10.1007/s00211-011-0419-7), *On manifolds of tensors of fixed TT-rank*; [Lubich, Oseledets & Vandereycken 2015](https://doi.org/10.1137/140976546), *Time Integration of Tensor Trains*


### Exact Tensor-Train Rank and Fixed-Rank TT Manifold

`PaperLib.NumericalAnalysis.LinearAlgebra.TensorTrain.Rank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TensorTrain/Rank.lean) · 34 public theorems · 5 definitions · 420 lines

Prefix unfoldings (matricizations) of multiway tensors `((q : Fin d) → Fin (n q)) → R`, exact tensor-train (TT) unfolding rank profiles `HasTTRank`, and the fixed-rank TT manifold `lowRankTTManifold` over a field.

**Main declarations**

- `TensorTrain.spliceIdx`, `TensorTrain.spliceIdxEquiv`, `TensorTrain.prefixUnfolding`, `TensorTrain.prefixUnfolding_eq_zero_iff`.
- `TensorTrain.one_le_rank_prefixUnfolding_of_ne_zero`, `TensorTrain.rank_prefixUnfolding_zero_of_ne_zero`, `TensorTrain.rank_prefixUnfolding_last_of_ne_zero`, `TensorTrain.rank_prefixUnfolding_eq_zero_iff`.
- `TensorTrain.rank_prefixUnfolding_eval_le`, `TensorTrain.rank_prefixUnfolding_le_of_admitsTTWithRanks`, `TensorTrain.rank_prefixUnfolding_eval_eq_of_isUnit_contractions`.
- `TensorTrain.HasTTRank`, `TensorTrain.hasTTRank_def`, `TensorTrain.lowRankTTManifold`, `TensorTrain.lowRankTTManifold_def`, `TensorTrain.mem_lowRankTTManifold_iff`, `TensorTrain.hasTTRank_unique`, `TensorTrain.ne_zero_of_hasTTRank`, `TensorTrain.not_hasTTRank_zero`, `TensorTrain.zero_not_mem_lowRankTTManifold`, `TensorTrain.le_of_hasTTRank_of_admitsTTWithRanks`, `TensorTrain.hasTTRank_smul_iff`, `TensorTrain.hasTTRank_outerProd`, `TensorTrain.hasTTRank_eval_of_isUnit_contractions`, `TensorTrain.mem_lowRankTTManifold_eval_of_isUnit_contractions`.
- `TensorTrain.mem_lowRankTTManifold_identity_fin_two`, `TensorTrain.zero_not_mem_lowRankTTManifold_fin_two`, `TensorTrain.outerProd_ones_not_mem_lowRankTTManifold_fin_two`, `TensorTrain.exists_hasTTRank_fin_two`, `TensorTrain.exists_not_hasTTRank_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Defines prefix unfoldings (matricizations), exact tensor-train rank profiles HasTTRank, and the fixed-rank tensor-train manifold lowRankTTManifold. (5 declarations; Holtz, Rohwedder & Schneider 2012; Oseledets 2011; Hackbusch 2012)
- *theorem, exact match* — Proves unfolding-rank upper bounds for TT decompositions, uniqueness and minimality of exact TT rank, and exact rank attainment under invertible prefix/suffix contractions. (8 declarations; Holtz, Rohwedder & Schneider 2012; Oseledets 2011; Hackbusch 2012)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Holtz, Rohwedder & Schneider 2012](https://doi.org/10.1007/s00211-011-0419-7), *On manifolds of tensors of fixed TT-rank*; [Oseledets 2011](https://doi.org/10.1137/090752286), *Tensor-Train Decomposition*


### Tensor-Train Sketching for Discrete Density Estimation

`PaperLib.NumericalAnalysis.LinearAlgebra.TensorTrain.SketchEstimation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TensorTrain/SketchEstimation.lean) · 29 public theorems · 15 definitions · 745 lines

Linear sketch moment operators, SVD-projected Moore–Penrose gauge reconstruction, generalized two-sided sketch-CUR recovery, exact population recovery, and universal `{0, 1}` coordinate sketch existence for one-dimensional tensor-train sketching on discrete product state spaces, under standard Lean axioms.

**Main declarations**

- `TensorTrain.mul_sketch_eq_self_of_isInnerInverse`.
- `TensorTrain.PrefixIdx`, `TensorTrain.SuffixIdx`, `TensorTrain.ttSketchPopBond`, `TensorTrain.ttSketchPopCoreSlice`, `TensorTrain.ttSketchEmpiricalBond`, `TensorTrain.ttSketchEmpiricalCoreSlice`, `TensorTrain.ttSketchMomentCount`.
- `TensorTrain.ttSketchLeftBasis`, `TensorTrain.isTopLeftSingularBasis_ttSketchLeftBasis`, `TensorTrain.ttSketchRightFactor`, `TensorTrain.ttSketchBondPinv`, `TensorTrain.ttSketchFromMoments`, `TensorTrain.ttSketchEstimator`, `TensorTrain.ttSketchChainSuffix`, `TensorTrain.ttSketchFromMoments_eval_eq_chain`.
- `TensorTrain.ttSketchPopBlock`, `TensorTrain.ttSketchPopCoreSlice_submatrix_eq_popBlock`, `TensorTrain.ttSketchPopBlock_mul_pinv_block`, `TensorTrain.ttSketchBondPinv_pop_eq_pinv`, `TensorTrain.ttSketchChainSuffix_pop_eq_pinv_mul_block`, `TensorTrain.ttSketchFromMoments_pop_eval_eq`.
- `TensorTrain.exists_indicator_ttSketch_of_ne_zero`, `TensorTrain.ttSketchFromMoments_correlated_fin_two_eq`, `TensorTrain.ttSketchFromMoments_zero_sketch_fin_two_ne`.

**Literature-linked results**

- *theorem, exact match* — Defines sketched bond/core moment operators, SVD-projected Moore–Penrose gauge cores, and the discrete tensor-train sketching density estimator. (11 declarations; Hur, Hoskins, Lindsey et al. 2023; Tang, Hur, Khoo & Ying 2023)
- *theorem, exact match* — Proves generalized two-sided sketch-CUR recovery, exact population density recovery from sketched moments, and universal {0,1} coordinate sketch existence. (6 declarations; Hur, Hoskins, Lindsey et al. 2023; Tang, Hur, Khoo & Ying 2023)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Hur, Hoskins, Lindsey et al. 2023](https://doi.org/10.1016/j.acha.2023.101575), *Generative Modeling Via Tensor Train Sketching*; [Tang, Hur, Khoo & Ying 2023](https://doi.org/10.1007/s40687-023-00381-3), *Generative modeling via tree tensor network states*


### Stability and Sample Complexity of Tensor-Train Sketching

`PaperLib.NumericalAnalysis.LinearAlgebra.TensorTrain.SketchStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TensorTrain/SketchStability.lean) · 10 public theorems · 3 definitions · 940 lines

Flags: 2 formalization caveats

Acute equal-rank Moore–Penrose pseudoinverse perturbation bounds, dimension-free discrete Duhamel chain stability, and finite-sample Bernstein complexity for one-dimensional tensor-train sketching on discrete product state spaces, proved under standard Lean axioms.

**Main definitions**

- `TensorTrain.ttSketchAccuracyConst`: explicit dimension-free accuracy constant `c_0 > 0`.
- `TensorTrain.ttSketchSampleConst`: explicit dimension-free sample complexity constant `C_samp > 0`.

**Main results**

- `TensorTrain.spectralNorm_pinv_le_inv_singularValue`: spectral norm bound for the Moore–Penrose pseudoinverse in terms of the smallest nonzero singular value.
- `TensorTrain.spectralNorm_pinv_sub_le_of_rank_eq`, `TensorTrain.frobenius_norm_pinv_sub_le_of_rank_eq`: Wedin–Stewart acute equal-rank pseudoinverse perturbation bounds in spectral and Frobenius norms.
- `TensorTrain.abs_ttSketchFromMoments_eval_sub_le`: dimension-free discrete Duhamel chain perturbation theorem for tensor-train sketching.
- `TensorTrain.measureReal_ttSketchEstimator_sup_lt_ge`, `TensorTrain.measureReal_ttSketchEstimator_sup_lt_ge_of_le_one`: high-probability uniform density recovery sample complexity bounds via Bernstein concentration.

**Literature-linked results**

- *theorem, exact match* — Defines explicit perturbation-accuracy and finite-sample complexity constants for discrete tensor-train sketching. (2 declarations; Hur, Hoskins, Lindsey et al. 2023; Tang, Hur, Khoo & Ying 2023)
- *theorem, exact match* — Proves Wedin/Stewart acute equal-rank pseudoinverse perturbation bounds, dimension-free discrete Duhamel chain stability, and finite-sample Bernstein complexity for TT sketching. (6 declarations; Hur, Hoskins, Lindsey et al. 2023; Tang, Hur, Khoo & Ying 2023; Wedin 1973; Stewart 1977)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Hur, Hoskins, Lindsey et al. 2023](https://doi.org/10.1016/j.acha.2023.101575), *Generative Modeling Via Tensor Train Sketching*; [Tang, Hur, Khoo & Ying 2023](https://doi.org/10.1007/s40687-023-00381-3), *Generative modeling via tree tensor network states*; [Wedin 1973](https://doi.org/10.1007/bf01933494), *Perturbation theory for pseudo-inverses*; [Stewart 1977](https://doi.org/10.1137/1019104), *On the Perturbation of Pseudo-Inverses, Projections and Linear Least Squares Problems*; [Tropp 2012](https://doi.org/10.1007/s10208-011-9099-z), *User-Friendly Tail Bounds for Sums of Random Matrices*


### Tensor-Train Truncation, Adaptive Quasi-Optimality, and Additive Quantum-Number Sectors

`PaperLib.NumericalAnalysis.LinearAlgebra.TensorTrain.Truncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TensorTrain/Truncation.lean) · 73 public theorems · 34 definitions · 1,410 lines

Flags: 2 formalization caveats

Rank-prescribed and tolerance-prescribed sequential TT-SVD truncation on uniform-mode real tensors `X : (Fin d → Fin n) → ℝ`, Euclidean and operator-weighted quasi-optimality, simultaneous per-bond adaptive rank optimality, and block-diagonal truncation preserving additive `U(1)` sectors.

**Main declarations**

- `TensorTrain.tensorEuclideanEquiv`, `TensorTrain.ttRankVec`, `TensorTrain.suffixMat`, `TensorTrain.unfolding_eval_eq_prefixMat_mul_suffixMat`, `TensorTrain.maxTTRank`.
- `TensorTrain.InQuantumSector`, `TensorTrain.IsSectorGradedTT`, `TensorTrain.sectorTTTruncRanks`, `TensorTrain.sectorTTTruncTol`, `TensorTrain.isSectorGradedTT_sectorTTTruncRanksTT`, `TensorTrain.norm_sub_sectorTTTruncRanks_le`, `TensorTrain.norm_sub_sectorTTTruncTol_le`, `TensorTrain.ttRankVec_sectorTTTruncTol_le_of_dist_le`.
- `TensorTrain.ttTruncRanksTT`, `TensorTrain.ttTruncRanks`, `TensorTrain.sq_norm_sub_ttTruncRanks_le_sum_singularValues`, `TensorTrain.norm_sub_ttTruncRanks_le`, `TensorTrain.ttTruncRanks_eq_self_of_ttRankVec_le`, `TensorTrain.exists_leftOrthogonal_eval_eq_and_rank_eq`, `TensorTrain.sqrt_inner_sub_ttTruncRanks_le`.
- `TensorTrain.ttTruncTolTT`, `TensorTrain.ttTruncTol`, `TensorTrain.norm_sub_ttTruncTol_le`, `TensorTrain.ttRankVec_ttTruncTol_le_of_dist_le`, `TensorTrain.maxTTRank_ttTruncTol_le_of_dist_le`.
- `TensorTrain.ghzWeighted3`, `TensorTrain.norm_sub_ttTruncRanks_one_ghzWeighted3_bounds`, `TensorTrain.wState3`, `TensorTrain.maxTTRank_wState3`, `TensorTrain.sectorTTTruncRanks_one_wState3_spec`.

**Literature-linked results**

- *theorem, exact match* — Defines rank-prescribed and tolerance-prescribed sequential TT-SVD truncation operators and additive U(1) quantum-number sector-graded TT truncations. (14 declarations; Oseledets 2011; Bachmayr 2023; Singh, Pfeifer & Vidal 2011)
- *theorem, exact match* — Proves Oseledets–Bachmayr √(d-1) Euclidean quasi-optimality, adaptive per-bond rank optimality for tolerance-based TT-SVD truncation, and symmetry-preserving U(1) sector-graded truncation bounds. (12 declarations; Oseledets 2011; Bachmayr 2023; Singh, Pfeifer & Vidal 2011; Schollwöck 2011)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Oseledets 2011](https://doi.org/10.1137/090752286), *Tensor-Train Decomposition*; [Bachmayr 2023](https://doi.org/10.1017/s0962492922000125), *Low-rank tensor methods for partial differential equations*; [Singh, Pfeifer & Vidal 2011](https://doi.org/10.1103/physrevb.83.115125), *Tensor network states and algorithms in the presence of a global U(1) symmetry*; [Schollwöck 2011](https://doi.org/10.1016/j.aop.2010.09.012), *The density-matrix renormalization group in the age of matrix product states*


### Tikhonov Norm-Squared Expansion, Strict Monotonicity, and Spectral Forms

`PaperLib.NumericalAnalysis.LinearAlgebra.TikhonovExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TikhonovExpansion.lean) · 32 public theorems · 0 definitions · 847 lines

Exact norm-squared, monotonicity, continuity, and spectral identities for Tikhonov regularization `A.tikhonovMatrix lam = (Aᴴ * A + (lam : 𝕜) • 1)⁻¹ * Aᴴ` over `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`) and real full singular value decompositions `Matrix.FullSVD`.

**Main declarations**

- `Matrix.norm_sq_tikhonovMatrix_toEuclideanLin_eq_sub`, `Matrix.norm_sq_pinv_sub_two_mul_le_norm_sq_tikhonovMatrix`, `Matrix.mul_norm_sq_sub_norm_sq_tikhonovMatrix_eq`, `Matrix.norm_tikhonovMatrix_toEuclideanLin_strictAntiOn`, `Matrix.continuousOn_tikhonovMatrix`, `Matrix.existsUnique_tikhonovMatrix_norm_eq`, `Matrix.inv_conjTranspose_mul_self_add_smul_one_toEuclideanLin_of_ker`, `Matrix.re_inner_inv_conjTranspose_mul_self_add_smul_one_le`, `Matrix.re_inner_inv_conjTranspose_mul_self_add_smul_one_eq_sum_singularValues`, `Matrix.re_inner_inv_conjTranspose_mul_self_add_smul_one_eq_sum_rightSingularBasis`, `Matrix.tikhonovExpansion_fin_one_two_witness`, `Matrix.re_inner_inv_conjTranspose_mul_self_add_smul_one_sharp_fin_one_two`.

**Literature-linked results**

- *theorem, exact match* — Exact Tikhonov norm-squared expansion, strict antitonicity and continuity of λ ↦ ‖x_λ‖₂, unique Morozov/trust-region parameter selection, and full-SVD spectral filter-factor formulas. (7 declarations; Hansen 1998; Björck 1996)

**Sources**: [Hansen 1998](https://doi.org/10.1137/1.9780898719697), *Rank-Deficient and Discrete Ill-Posed Problems*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Generalized Cross-Validation and Linear Regularizing Operators

`PaperLib.NumericalAnalysis.LinearAlgebra.TikhonovInfluence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TikhonovInfluence.lean) · 54 public theorems · 5 definitions · 838 lines

Flags: 1 formalization caveat

This module develops the algebraic, variational, and spectral theory of Golub–Heath–Wahba Generalized Cross-Validation (GCV), linear regularizing influence and residual operators, and general-form Tikhonov regularizing matrices over `ℝ`:

1. **Influence matrix, residual operator, effective residual DoF, and GCV score**: `Matrix.influenceMatrix`, `Matrix.residualMatrix`, `Matrix.residualDoF`, and `Matrix.gcvScore`, together with entrywise, matrix-vector, trace, nonnegativity, and homogeneity identities.
2. **Orthogonal conjugation invariance and constant-diagonal leave-one-out reduction**: conjugation covariance of `Matrix.influenceMatrix` and `Matrix.residualMatrix`, orthogonal invariance of `Matrix.residualDoF` and `Matrix.gcvScore`, and reduction of the sum of squared diagonal-weighted leave-one-out residuals to `(Fintype.card m : ℝ) ^ 2 * gcvScore K KSharp g` whenever `Matrix.residualMatrix` has constant nonzero diagonal.
3. **General-form Tikhonov regularizing operator, Loewner positivity, and residual-DoF kernel characterization**: `Matrix.genTikhonovRegMatrix`, variational equivalence with `Matrix.genTikhonovSol` and unique global minimization of `vecL2NormSq (K *ᵥ x - g) + α * vecL2NormSq (Ω *ᵥ x)`, specialization to `Matrix.tikhonovMatrix` at `Ω = 1`, symmetry and positive semidefiniteness of the influence and residual matrices, trace bounds `0 ≤ residualDoF ≤ Fintype.card m`, and exact kernel and dimension characterizations of strict residual-DoF positivity.
4. **Compact SVD spectral formula and dimension-`2` witnesses**: compact singular-value spectral filter representation of `genTikhonovRegMatrix` and `residualDoF` at `Ω = 1`, together with concrete `Fin 2` positive and sharpness witnesses.

**Main declarations**

- `Matrix.influenceMatrix`, `Matrix.residualMatrix`, `Matrix.residualDoF`, `Matrix.gcvScore`: linear regularizing influence/hat operator, residual operator, effective residual degrees of freedom, and GCV score functional.
- `Matrix.influenceMatrix_orthogonal_conj`, `Matrix.residualMatrix_orthogonal_conj`, `Matrix.residualDoF_orthogonal_conj`, `Matrix.gcvScore_orthogonal_conj`, `Matrix.sum_div_diag_residualMatrix_sq_eq_card_sq_mul_gcvScore`: orthogonal conjugation invariance and constant-diagonal leave-one-out identity.
- `Matrix.genTikhonovRegMatrix`, `Matrix.genTikhonovRegMatrix_mulVec_eq_genTikhonovSol`, `Matrix.isMinOn_tikhonovPenalty_iff_eq_genTikhonovRegMatrix_mulVec`, `Matrix.existsUnique_isMinOn_tikhonovPenalty`, `Matrix.hasJointTrivialKernel_one_right`, `Matrix.genTikhonovRegMatrix_one_right_eq_tikhonovMatrix`: general-form Tikhonov regularizing matrix, variational minimization, and standard Tikhonov bridge.
- `Matrix.isSymm_influenceMatrix_genTikhonovRegMatrix`, `Matrix.isSymm_residualMatrix_genTikhonovRegMatrix`, `Matrix.dotProduct_influenceMatrix_genTikhonovRegMatrix_mulVec`, `Matrix.dotProduct_residualMatrix_genTikhonovRegMatrix_mulVec`, `Matrix.posSemidef_influenceMatrix_genTikhonovRegMatrix`, `Matrix.posSemidef_residualMatrix_genTikhonovRegMatrix`, `Matrix.residualDoF_genTikhonovRegMatrix_nonneg`, `Matrix.residualDoF_genTikhonovRegMatrix_le_card`: symmetry, quadratic form identities, positive semidefiniteness, and residual trace bounds.
- `Matrix.residualMatrix_genTikhonovRegMatrix_mulVec_eq_zero_iff`, `Matrix.residualDoF_genTikhonovRegMatrix_pos_iff`, `Matrix.residualDoF_genTikhonovRegMatrix_one_pos`, `Matrix.residualDoF_genTikhonovRegMatrix_pos_of_finrank_ker_lt`: exact kernel and dimension criteria for strict residual-DoF positivity.
- `Matrix.CompactSVD.IsCompactSVD.genTikhonovRegMatrix_one_eq`, `Matrix.CompactSVD.IsCompactSVD.influenceMatrix_genTikhonovRegMatrix_one_eq`, `Matrix.CompactSVD.IsCompactSVD.residualDoF_genTikhonovRegMatrix_one`, `Matrix.residualDoF_eval_genTikhonovRegMatrix_one`, `Matrix.exists_gcvScore_pos_fin_two`, `Matrix.residualDoF_genTikhonovRegMatrix_zero_omega_eq_zero_fin_two`: compact SVD spectral filter formulas and `Fin 2` witnesses.

**Literature-linked results**

- *theorem, exact match* — Influence/hat matrix, residual matrix, effective residual degrees of freedom, Golub-Heath-Wahba GCV score, and general-form Tikhonov regularizing matrix. (5 declarations; Golub, Heath & Wahba 1979; Golub & von Matt 1997; Li 1987)
- *theorem, exact match* — Rotation invariance of GCV, leave-one-out weighted average identity, unique variational characterization of general-form Tikhonov regularization, and SVD filter-factor formula for residual DoF. (6 declarations; Golub, Heath & Wahba 1979; Golub & von Matt 1997; Hansen 1998)

**Sources**: [Hansen 1998](https://doi.org/10.1137/1.9780898719697), *Rank-Deficient and Discrete Ill-Posed Problems*; [Golub & Meurant 2009](https://doi.org/10.1515/9781400833887), *Matrices, Moments and Quadrature with Applications*; [Golub, Heath & Wahba 1979](https://doi.org/10.1080/00401706.1979.10489751), *Generalized Cross-Validation as a Method for Choosing a Good Ridge Parameter*; [Golub & von Matt 1997](https://doi.org/10.1080/10618600.1997.10474725), *Generalized Cross-Validation for Large-Scale Problems*; [Li 1987](https://doi.org/10.1214/aos/1176350486), *Asymptotic Optimality for $C_p, C_L$, Cross-Validation and Generalized Cross-Validation: Discrete Index Set*


### Doubly Block-Toeplitz Representation of Valid 2D Convolution

`PaperLib.NumericalAnalysis.LinearAlgebra.ToeplitzConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/ToeplitzConvolution.lean) · 27 public theorems · 5 definitions · 551 lines

This module develops the matrix-algebraic theory of valid two-dimensional convolution and its exact equivalence with doubly block-Toeplitz matrix multiplication and affine neural network layers.

**Main definitions**

- `PaperLib.Matrix.conv2dValid`: valid-mode 2D cross-correlation `(X * K)_{i, j} = ∑_{p, q} K_{p, q} X_{i + p, j + q}` over an arbitrary semiring `R` (for `0 < mK ≤ mX`, `0 < nK ≤ nX`).
- `PaperLib.Matrix.toep2d`: the `((mX - mK + 1) * (nX - nK + 1)) × (mX * nX)` doubly block-Toeplitz convolution matrix associated with a 2D kernel `K`.
- `PaperLib.NeuralNetwork.conv2dAsLayer`: packaging of a 2D kernel matrix as a single-channel, zero-bias `PaperLib.NeuralNetwork.Conv2DLayer`.
- `PaperLib.NeuralNetwork.convFilterAffineLayer`: single-filter 2D convolutional layer with spatial bias realized as an `AffineLayer`.
- `PaperLib.NeuralNetwork.multiFilterConvAffineLayer`: multi-filter 2D convolutional layer with spatial bias matrices stacked vertically into a single `AffineLayer`.

**Main results**

- `PaperLib.Matrix.vecFin_transpose_finProdFinEquiv`, `PaperLib.Matrix.vecFin_transpose_apply`: row-major matrix vectorization helpers expressing flattening of `X` as `Matrix.vecFin Xᵀ`.
- `PaperLib.Matrix.conv2dValid_add_left`, `PaperLib.Matrix.conv2dValid_add_right`, `PaperLib.Matrix.conv2dValid_smul_left`, `PaperLib.Matrix.conv2dValid_smul_right`: bilinearity of valid 2D convolution.
- `PaperLib.Matrix.toep2d_shift_invariant`: simultaneous spatial translation invariance of the doubly block-Toeplitz matrix `toep2d`.
- `PaperLib.Matrix.vecRow_conv2dValid_eq_toep2d_mulVec`: exact matrix-vector identity `Matrix.vecFin (conv2dValid ... X K)ᵀ = (toep2d ... K).mulVec (Matrix.vecFin Xᵀ)`.
- `PaperLib.NeuralNetwork.conv2dValid_eq_conv2DLayer_validEval`: entrywise agreement between `PaperLib.Matrix.conv2dValid` and `PaperLib.NeuralNetwork.Conv2DLayer.validEval`.
- `PaperLib.NeuralNetwork.convFilterAffineLayer_eval`, `PaperLib.NeuralNetwork.multiFilterConvAffineLayer_eval_block`: evaluation identities for single-filter and multi-filter convolutional affine layers.

**Literature-linked results**

- *theorem, exact match* — Valid 2D discrete convolution, doubly block-Toeplitz matrix representation, and equivalent affine neural-network convolutional layer encodings. (5 declarations; Golub & Van Loan 2013; Ng, Chan & Tang 1999)
- *theorem, exact match* — Block shift invariance of toep2d and exact equivalence between valid 2D convolution, doubly block-Toeplitz matrix-vector multiplication, and multi-filter affine layers. (5 declarations; Golub & Van Loan 2013; Ng, Chan & Tang 1999)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Ng, Chan & Tang 1999](https://doi.org/10.1137/s1064827598341384), *A Fast Algorithm for Deblurring Models with Neumann Boundary Conditions*


### Ordinary, Data, and Total Least Squares for Euclidean Linear Systems

`PaperLib.NumericalAnalysis.LinearAlgebra.TotalLeastSquares.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TotalLeastSquares/Basic.lean) · 46 public theorems · 6 definitions · 848 lines

Flags: 1 formalization caveat

Variational backward-error characterizations of ordinary least squares (OLS), data least squares (DLS, DeGroat–Dowling 1993), and total least squares (TLS, Golub–Van Loan 1980) for rectangular real linear systems $A x \approx b$ over `Matrix m n ℝ`, `EuclideanSpace ℝ m`, and `EuclideanSpace ℝ n` under the Frobenius matrix norm (`Matrix.Norms.Frobenius`), proved under standard Lean axioms:

1. **Constructive rank-at-most-one perturbations**: `PaperLib.Matrix.olsPerturbation`, `PaperLib.Matrix.dlsPerturbation`, `PaperLib.Matrix.tlsPerturbationMatrix`, `PaperLib.Matrix.tlsPerturbationVec`, and the augmented perturbation matrix `PaperLib.Matrix.tlsAugmentedPerturbation` (`[E | -r]`) with `‖[E | -r]‖_F^2 = ‖E‖_F^2 + ‖r‖_2^2`.
2. **Fixed-`x` variational reductions**: Cauchy–Schwarz lower bounds and exact `IsLeast` attainment for OLS (unconditional), DLS (`x ≠ 0`), and TLS (unconditional for all `x`).
3. **Global infimum equivalences & one-column specialization**: global `sInf`/`iInf` identities for OLS (attained via `A.pinv.toEuclideanLin b`), DLS (`b ≠ 0` and `x ≠ 0` forms), and TLS (unconditional), together with the one-column specialization `Matrix.replicateCol (Fin 1) y.ofLp` for systems $y \alpha \approx b$.
4. **Separation and sharpness witnesses**: an explicit `2 × 1` overdetermined system separating $\mathrm{TLS} < \mathrm{DLS} < \mathrm{OLS}$, and a `b = 0` DLS counterexample showing sharpness of the `b ≠ 0` (or `x ≠ 0`) condition.

**Main definitions**

- `PaperLib.Matrix.tlsAugmentedPerturbation`, `PaperLib.Matrix.olsPerturbation`, `PaperLib.Matrix.dlsPerturbation`, `PaperLib.Matrix.tlsPerturbationMatrix`, `PaperLib.Matrix.tlsPerturbationVec`, `PaperLib.Matrix.euclideanFinOneEquiv`.

**Main results**

- `PaperLib.Matrix.olsPerturbation_unique`, `PaperLib.Matrix.toEuclideanLin_add_dlsPerturbation`, `PaperLib.Matrix.toEuclideanLin_add_tlsPerturbation`, `PaperLib.Matrix.frobenius_norm_sq_tlsAugmentedPerturbation`, `PaperLib.Matrix.frobenius_norm_sq_dlsPerturbation`, `PaperLib.Matrix.frobenius_norm_sq_add_tlsPerturbation`.
- `PaperLib.Matrix.isLeast_ols_fixed`, `PaperLib.Matrix.sq_norm_sub_le_frobenius_sq_mul_sq_of_add_eq`, `PaperLib.Matrix.isLeast_dls_fixed`, `PaperLib.Matrix.sq_norm_sub_le_frobenius_sq_add_norm_sq`, `PaperLib.Matrix.isLeast_tls_fixed`.
- `PaperLib.Matrix.sInf_ols_eq_sInf_range`, `PaperLib.Matrix.isLeast_ols_pinv`, `PaperLib.Matrix.sInf_dls_ne_zero_eq_sInf_ne_zero`, `PaperLib.Matrix.sInf_dls_eq_sInf_ne_zero_of_ne_zero`, `PaperLib.Matrix.sInf_tls_eq_sInf_range`, `PaperLib.Matrix.sInf_tls_eq_iInf`.
- `PaperLib.Matrix.toEuclideanLin_replicateCol_finOne`, `PaperLib.Matrix.ols_replicateCol_finOne_eq`, `PaperLib.Matrix.dls_replicateCol_finOne_eq`, `PaperLib.Matrix.tls_replicateCol_finOne_eq`, `PaperLib.Matrix.sInf_ols_replicateCol_finOne`, `PaperLib.Matrix.sInf_dls_replicateCol_finOne`, `PaperLib.Matrix.sInf_tls_replicateCol_finOne`.
- `PaperLib.Matrix.exists_ols_dls_tls_fin_two_by_one`, `PaperLib.Matrix.exists_dls_zero_rhs_gap_fin_two_by_one`.

**Sources**: [Van Huffel & Vandewalle 1991](https://doi.org/10.1137/1.9781611971002), *The Total Least Squares Problem*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [DeGroat & Dowling 1993](https://doi.org/10.1109/tsp.1993.193165), *The Data Least Squares Problem and Channel Equalization*; [Golub & Van Loan 1980](https://doi.org/10.1137/0717073), *An Analysis of the Total Least Squares Problem*


### One-Dimensional Inner-Product Ordinary, Data, and Total Least Squares

`PaperLib.NumericalAnalysis.LinearAlgebra.TotalLeastSquares.Rayleigh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TotalLeastSquares/Rayleigh.lean) · 44 public theorems · 4 definitions · 627 lines

Flags: 1 formalization caveat

Hilbert-space variational theory for one-dimensional linear approximations $s \approx \alpha y$ in an arbitrary real inner product space $E$ (`[NormedAddCommGroup E] [InnerProductSpace ℝ E]`), proved under standard Lean axioms:

1. **One-dimensional TLS objective, closed-form step, and Rayleigh bounds**: `PaperLib.InnerProductSpace.tlsRatio`, `PaperLib.InnerProductSpace.tlsStep`, `PaperLib.InnerProductSpace.tlsMinVal`, and `PaperLib.InnerProductSpace.tlsMaxVal` with complete `@[simp]` and scaling APIs.
2. **Exact algebraic excess-square identity and strict uniqueness**: for every $s, y \in E$ with $\langle s, y \rangle \ne 0$, the exact factorization `‖α • y - s‖^2 - tlsMinVal s y * (α^2 + 1) = (‖y‖^2 - tlsMinVal s y) * (α - tlsStep s y)^2`, proving `IsLeast` and strict uniqueness of `tlsStep s y` over all of $\mathbb{R}$, without finite-dimensionality assumptions.
3. **Inverse quasi-Newton TLS duality & 1D OLS/DLS reductions**: reciprocal invariance `tlsRatio s y α = tlsRatio y s α⁻¹`, `tlsStep y s = (tlsStep s y)⁻¹`, exact 1D OLS and DLS unique-minimizer characterizations bridged to `InnerProductSpace.bb2Stepsize` and `InnerProductSpace.bb1Stepsize`, and a direct bridge to the one-column matrix TLS problem from `PaperLib.NumericalAnalysis.LinearAlgebra.TotalLeastSquares.Basic`.
4. **Orthogonal boundary and `Fin 2` witnesses**: attainment at `0` when $\langle s, y \rangle = 0$ and $\|s\| \le \|y\|$, unattained infimum witness when $\|y\| < \|s\|$, and a strict minimizer witness on `EuclideanSpace ℝ (Fin 2)`.

**Main definitions**

- `PaperLib.InnerProductSpace.tlsRatio`, `PaperLib.InnerProductSpace.tlsStep`, `PaperLib.InnerProductSpace.tlsMinVal`, `PaperLib.InnerProductSpace.tlsMaxVal`.

**Main results**

- `PaperLib.InnerProductSpace.tlsMinVal_nonneg`, `PaperLib.InnerProductSpace.tlsMinVal_lt_norm_sq_of_inner_ne_zero`, `PaperLib.InnerProductSpace.norm_sq_sub_tlsMinVal_mul_eq`, `PaperLib.InnerProductSpace.tlsRatio_tlsStep_eq_tlsMinVal`, `PaperLib.InnerProductSpace.isLeast_tlsRatio_tlsStep`, `PaperLib.InnerProductSpace.tlsRatio_le_tlsRatio_tlsStep_iff`, `PaperLib.InnerProductSpace.tlsRatio_tlsStep_lt`.
- `PaperLib.InnerProductSpace.tlsRatio_inv`, `PaperLib.InnerProductSpace.tlsStep_mul_symm`, `PaperLib.InnerProductSpace.tlsStep_symm_inv`, `PaperLib.InnerProductSpace.isLeast_olsRatio_bb2Stepsize`, `PaperLib.InnerProductSpace.olsRatio_le_iff`, `PaperLib.InnerProductSpace.isLeast_dlsRatio_bb1Stepsize`, `PaperLib.InnerProductSpace.dlsRatio_le_iff`.
- `PaperLib.Matrix.sInf_tls_replicateCol_finOne_eq_tlsMinVal`, `PaperLib.InnerProductSpace.isLeast_tlsRatio_zero_of_inner_eq_zero_of_le`, `PaperLib.InnerProductSpace.exists_tlsRatio_strict_min_finTwo`, `PaperLib.InnerProductSpace.exists_not_attained_tlsRatio_of_inner_eq_zero`.

**Sources**: [Van Huffel & Vandewalle 1991](https://doi.org/10.1137/1.9781611971002), *The Total Least Squares Problem*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Golub & Van Loan 1980](https://doi.org/10.1137/0717073), *An Analysis of the Total Least Squares Problem*; [Markovsky & Van Huffel 2007](https://doi.org/10.1016/j.sigpro.2007.04.004), *Overview of total least-squares methods*


### Singular Value Characterization and Solution of Total Least Squares

`PaperLib.NumericalAnalysis.LinearAlgebra.TotalLeastSquares.SingularValueSolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TotalLeastSquares/SingularValueSolution.lean) · 38 public theorems · 7 definitions · 861 lines

Flags: 1 formalization caveat

Closed-form singular value theory for finite-dimensional real total least-squares (TLS) problems $A x \approx b$ over `Matrix (Fin m) (Fin n) ℝ` and `EuclideanSpace ℝ (Fin n)` (Golub and Van Loan 1980; Markovsky and Van Huffel 2007), proved under standard Lean axioms:

1. **Augmented data matrix and right-singular-vector extraction**: `PaperLib.Matrix.tlsAugmentedMatrix`, `PaperLib.Matrix.FullSVD.tlsUpperRightVec`, `PaperLib.Matrix.FullSVD.tlsBottomRightScalar`, `PaperLib.Matrix.FullSVD.tlsLastSingularValue`, `PaperLib.Matrix.FullSVD.tlsSolution`, `PaperLib.Matrix.FullSVD.tlsEuclideanSolution`, and `PaperLib.Matrix.tlsSvdSolution`.
2. **Universal Rayleigh lower bound and attainment (`V_{n+1, n+1} ≠ 0`)**: universal lower bounds `FullSVD.tlsLastSingularValue D ^ 2 ≤ ‖A x - b‖₂² / (‖x‖₂² + 1)` and global `IsLeast` attainment at `FullSVD.tlsEuclideanSolution D` whenever `FullSVD.tlsBottomRightScalar D ≠ 0`.
3. **Golub–Van Loan strict singular-value gap, uniqueness, and perturbation bounds**: nonvanishing of `FullSVD.tlsBottomRightScalar D`, strict singular separation when `n < m`, global uniqueness and full-SVD invariance, exact noiseless recovery, and errors-in-variables forward-error bounds.
4. **Recovery and non-attainment witnesses**: an injective `3 × 2` recovery witness and the `2 × 1` Golub–Van Loan sharpness witness where `V_{2,2} = 0` and the TLS infimum is unattained.

**Main definitions**

- `PaperLib.Matrix.tlsAugmentedMatrix`, `PaperLib.Matrix.FullSVD.tlsUpperRightVec`, `PaperLib.Matrix.FullSVD.tlsBottomRightScalar`, `PaperLib.Matrix.FullSVD.tlsLastSingularValue`, `PaperLib.Matrix.FullSVD.tlsSolution`, `PaperLib.Matrix.FullSVD.tlsEuclideanSolution`, `PaperLib.Matrix.tlsSvdSolution`.

**Main results**

- `PaperLib.Matrix.FullSVD.IsFullSVD.tlsLastSingularValue_sq_mul_sum_sq_le`, `PaperLib.Matrix.FullSVD.IsFullSVD.sum_sq_mulVec_last_col_V`, `PaperLib.Matrix.FullSVD.IsFullSVD.tlsLastSingularValue_sq_le_tls_ratio`, `PaperLib.Matrix.FullSVD.IsFullSVD.tlsLastSingularValue_sq_le_sInf_tls`, `PaperLib.Matrix.FullSVD.IsFullSVD.tls_ratio_tlsEuclideanSolution`, `PaperLib.Matrix.FullSVD.IsFullSVD.isLeast_tls_of_tlsBottomRightScalar_ne_zero`.
- `PaperLib.Matrix.FullSVD.IsFullSVD.tlsBottomRightScalar_ne_zero_of_gap`, `PaperLib.Matrix.FullSVD.IsFullSVD.lt_singularValue_of_gap`, `PaperLib.Matrix.FullSVD.IsFullSVD.eq_tlsEuclideanSolution_of_tls_ratio_le_of_gap`, `PaperLib.Matrix.FullSVD.IsFullSVD.tlsSolution_unique_of_gap`, `PaperLib.Matrix.FullSVD.IsFullSVD.tlsSolution_eq_tlsSvdSolution_of_gap`, `PaperLib.Matrix.FullSVD.IsFullSVD.tlsSolution_eq_of_mulVec_eq`, `PaperLib.Matrix.tlsSvdSolution_eq_of_mulVec_eq`, `PaperLib.Matrix.FullSVD.IsFullSVD.tlsLastSingularValue_sq_le_of_perturbed_eq`, `PaperLib.Matrix.FullSVD.IsFullSVD.norm_tlsEuclideanSolution_sub_le_of_perturbed_eq`.
- `PaperLib.Matrix.exists_tlsSvdSolution_recovery_fin_three_by_two`, `PaperLib.Matrix.exists_tlsBottomRightScalar_eq_zero_fin_two_by_one`.

**Sources**: [Van Huffel & Vandewalle 1991](https://doi.org/10.1137/1.9781611971002), *The Total Least Squares Problem*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Golub & Van Loan 1980](https://doi.org/10.1137/0717073), *An Analysis of the Total Least Squares Problem*; [Markovsky & Van Huffel 2007](https://doi.org/10.1016/j.sigpro.2007.04.004), *Overview of total least-squares methods*; [Golub, Hansen & O'Leary 1999](https://doi.org/10.1137/s0895479897326432), *Tikhonov Regularization and Total Least Squares*


### Node Log-Barrier Hessians, Sharp Convexity Dichotomy, Slice Decoupling, and Matricization

`PaperLib.NumericalAnalysis.LinearAlgebra.TreeTensorNetwork.Barrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TreeTensorNetwork/Barrier.lean) · 46 public theorems · 13 definitions · 1,064 lines

Flags: 4 formalization caveats

Local node optimization infrastructure for tree tensor networks (`TreeTensorNetwork`):

1. **Node mode spaces and quadratic-plus-log-barrier calculus**: `NodeMode`, `nodeLiftMat`, `nodeQuadratic`, `logBarrier`, `nodeBarrierLoss`, `nodeBarrierGrad`, `nodeHessOp`, `nodeHessMatrix`, single-core squared residual reduction (`TreeTensor.frobeniusNorm_sq_sub_eq_nodeQuadratic`), exact Fréchet gradients/Hessians (`hasGradientAt_nodeBarrierLoss`, `hasFDerivAt_nodeBarrierGrad`), and positive definiteness of the barrier Hessian (`nodeHessMatrix_posDef`).
2. **Sharp convexity vs. strong convexity dichotomy**: strict convexity of `nodeBarrierLoss` on the positive orthant (`strictConvexOn_nodeBarrierLoss`), critical-point uniqueness (`subsingleton_critical_nodeBarrierLoss`), bounded-box strong convexity with quantitative modulus `μ / C ^ 2` (`strongConvexOn_nodeBarrierLoss_box`), global orthant strong convexity under `PosDef` mode matrices (`strongConvexOn_nodeBarrierLoss_of_posDef`), and failure of global strong convexity on `{x | ∀ idx, 0 < x idx}` whenever `multilinearContract M` has a nonzero kernel (`not_strongConvexOn_nodeBarrierLoss_of_ker`).
3. **Physical-slice decoupling and selected-bond matricization**: `sliceBarrierLoss`, `nodeBarrierLoss_eq_sum_slices`, `nodeBarrierGrad_slice`, `kronRestMatrix`, and `modeMatricize_multilinearContract`, plus concrete `Fin 2` positive and singular witnesses.

**Main declarations**

- `TreeTensorNetwork.NodeMode`, `TreeTensorNetwork.nodeModeEquivProd`, `TreeTensorNetwork.nodeTensorOfSlices`, `TreeTensorNetwork.nodeSlice`, `TreeTensorNetwork.nodeLiftMat`, `TreeTensorNetwork.logBarrier`, `TreeTensorNetwork.nodeHessMatrix`, `TreeTensorNetwork.nodeQuadratic`, `TreeTensorNetwork.nodeBarrierLoss`, `TreeTensorNetwork.nodeBarrierGrad`, `TreeTensorNetwork.nodeHessOp`, `TreeTensorNetwork.TreeTensor.frobeniusNorm_sq_sub_eq_nodeQuadratic`.
- `TreeTensorNetwork.nodeHessMatrix_isSymm`, `TreeTensorNetwork.nodeHessMatrix_toEuclideanLin`, `TreeTensorNetwork.nodeHessMatrix_posDef`, `TreeTensorNetwork.hasGradientAt_nodeQuadratic`, `TreeTensorNetwork.hasGradientAt_logBarrier`, `TreeTensorNetwork.hasGradientAt_nodeBarrierLoss`, `TreeTensorNetwork.hasFDerivAt_nodeBarrierGrad`.
- `TreeTensorNetwork.convexOn_nodeQuadratic`, `TreeTensorNetwork.strictConvexOn_logBarrier`, `TreeTensorNetwork.strictConvexOn_nodeBarrierLoss`, `TreeTensorNetwork.subsingleton_critical_nodeBarrierLoss`, `TreeTensorNetwork.strongConvexOn_nodeBarrierLoss_box`, `TreeTensorNetwork.not_strongConvexOn_nodeBarrierLoss_of_ker`, `TreeTensorNetwork.strongConvexOn_nodeBarrierLoss_of_posDef`.
- `TreeTensorNetwork.sliceBarrierLoss`, `TreeTensorNetwork.nodeBarrierLoss_eq_sum_slices`, `TreeTensorNetwork.nodeBarrierGrad_slice`, `TreeTensorNetwork.kronRestMatrix`, `TreeTensorNetwork.modeMatricize_multilinearContract`.
- `TreeTensorNetwork.posDef_barrier_witness_fin_two`, `TreeTensorNetwork.singular_barrier_witness_fin_two`.

**Literature-linked results**

- *theorem, close match* — Defines local node quadratic-plus-log-barrier objectives, barrier gradients, Hessian operators/matrices, physical-slice losses, and Kronecker mode matricizations for tree tensor networks. (10 declarations; Boyd & Vandenberghe 2004; Nesterov & Nemirovskii 1994; Hackbusch 2012)
- *theorem, close match* — Proves positive definiteness of node log-barrier Hessians, strict convexity and critical-point uniqueness, bounded-box and positive-definite strong convexity versus kernel counterexamples, and slice decoupling. (11 declarations; Boyd & Vandenberghe 2004; Nesterov & Nemirovskii 1994)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*


### Tree Tensor Network Partitions, Contractions, and Orthonormal Functional Evaluations

`PaperLib.NumericalAnalysis.LinearAlgebra.TreeTensorNetwork.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TreeTensorNetwork/Basic.lean) · 64 public theorems · 28 definitions · 1,119 lines

Core tree-graph and tensor-network infrastructure over an arbitrary finite tree `T : SimpleGraph V` with external physical vertices `Vext : Finset V` and internal vertices `V \ Vext`:

1. **Symmetric edge-rank transport and canonical tree partitions**: `edgeOfAdj`, `edgeRank`, `adjEdgeCast`, `castEdgeMat`, `castEdgeCols`, `sideEdges`, `sideExt`, `sideInt`, edge-cut equivalences (`edgeCutEquiv`, `vertCutEquiv`, `extCutEquiv`), star partitions (`starVertEquiv`, `starEdgeEquiv`, `starBondEquiv`, `starPiEquiv`), and restriction/splicing maps (`restrictSide`, `spliceSide`, `spliceStarExt`, `spliceStarInt`).
2. **Tree tensor networks and functional tree tensor networks**: `TreeTensor`, `restrictBond`, `TreeTensor.eval`, `TreeTensor.evalFun`, Cartesian basis expansion (`evalFun_eq_sum_eval_mul_prod`), discrete weighted orthonormal contraction (`sum_prod_mul_evalFun_mul_evalFun`), and product-measure $L^2$ expectation contraction (`integral_evalFun_mul_evalFun`, `integral_evalFun_mul_evalFun_of_memLp`).
3. **Subtree contractions, edge-cut factorization, and core-determining equations**: `restrictSubtreeBond`, `TreeTensor.subtreeEval`, edge-cut factorization (`eval_eq_sum_subtreeEval`), and external/internal core-determining equations (`eval_eq_sum_extCore_prod_subtreeEval`, `eval_eq_sum_intCore_prod_subtreeEval`).

**Main declarations**

- `TreeTensorNetwork.edgeOfAdj`, `TreeTensorNetwork.edgeRank`, `TreeTensorNetwork.adjEdgeCast`, `TreeTensorNetwork.castEdgeMat`, `TreeTensorNetwork.castEdgeCols`, `TreeTensorNetwork.sideEdges`, `TreeTensorNetwork.sideExt`, `TreeTensorNetwork.sideInt`, `TreeTensorNetwork.edgeCutEquiv`, `TreeTensorNetwork.vertCutEquiv`, `TreeTensorNetwork.extCutEquiv`, `TreeTensorNetwork.starVertEquiv`, `TreeTensorNetwork.starEdgeEquiv`, `TreeTensorNetwork.starBondEquiv`, `TreeTensorNetwork.starPiEquiv`, `TreeTensorNetwork.restrictSide`, `TreeTensorNetwork.spliceSide`, `TreeTensorNetwork.spliceStarExt`, `TreeTensorNetwork.spliceStarInt`.
- `TreeTensorNetwork.TreeTensor`, `TreeTensorNetwork.restrictBond`, `TreeTensorNetwork.TreeTensor.eval`, `TreeTensorNetwork.TreeTensor.evalFun`, `TreeTensorNetwork.TreeTensor.evalFun_eq_sum_eval_mul_prod`, `TreeTensorNetwork.TreeTensor.sum_prod_mul_evalFun_mul_evalFun`, `TreeTensorNetwork.TreeTensor.integral_evalFun_mul_evalFun`, `TreeTensorNetwork.TreeTensor.integral_evalFun_mul_evalFun_of_memLp`.
- `TreeTensorNetwork.restrictSubtreeBond`, `TreeTensorNetwork.TreeTensor.subtreeEval`, `TreeTensorNetwork.TreeTensor.eval_eq_sum_subtreeEval`, `TreeTensorNetwork.TreeTensor.eval_eq_sum_extCore_prod_subtreeEval`, `TreeTensorNetwork.TreeTensor.eval_eq_sum_intCore_prod_subtreeEval`.

**Literature-linked results**

- *theorem, exact match* — Defines finite tree tensor networks (TreeTensor), edge-cut and star partitions, discrete and functional TTN evaluations, and subtree contractions. (12 declarations; Hackbusch & Kühn 2009; Grasedyck 2010; Shi, Duan & Vidal 2006; Hackbusch 2012)
- *theorem, exact match* — Proves orthonormal functional L² contraction identities, edge-cut subtree factorizations, and external/internal core-determining equations for tree tensor networks. (6 declarations; Hackbusch & Kühn 2009; Grasedyck 2010; Shi, Duan & Vidal 2006)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Hackbusch & Kühn 2009](https://doi.org/10.1007/s00041-009-9094-9), *A New Scheme for the Tensor Representation*; [Grasedyck 2010](https://doi.org/10.1137/090764189), *Hierarchical Singular Value Decomposition of Tensors*; [Shi, Duan & Vidal 2006](https://doi.org/10.1103/physreva.74.022320), *Classical simulation of quantum many-body systems with a tree tensor network*


### Tree Tensor Network Branch Partitions, Recursive Contractions, and Rank Separation Witnesses

`PaperLib.NumericalAnalysis.LinearAlgebra.TreeTensorNetwork.BranchContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TreeTensorNetwork/BranchContraction.lean) · 43 public theorems · 17 definitions · 1,021 lines

Bridge from `SimpleGraph.edgeSide` / `Basic.sideEdges` / `Basic.sideExt` to `TreeGluing.splitSide`, directed child-branch partition equivalences (`sideEdgesSideEquiv`, `sideExtSideEquiv`), post-order branch recursion and vertex-centered factorizations for `TreeTensor.subtreeEval`, rank-1 edge-cut `2 × 2` minor identities, and concrete rank-separation and positivity witnesses on `pathGraph 2`, `clawGraph 3`, and `quartetTree` for the canonical `TreeTensorNetwork.TreeTensor` carrier.

**Main declarations**

- **Branch combinatorics & child partitions (`TreeTensorNetwork`)**: `TreeTensorNetwork.coe_edgeSide_eq_splitSide`, `TreeTensorNetwork.mem_edgeSide_iff_mem_splitSide`, `TreeTensorNetwork.notMem_edgeSide_of_adj`, `TreeTensorNetwork.mem_edgeSide_of_adj_ne`, `TreeTensorNetwork.edgeSide_subset_of_adj`, `TreeTensorNetwork.existsUnique_child_edgeSide_of_ne`, `TreeTensorNetwork.mem_sideEdges_of_inc_ne`, `TreeTensorNetwork.sideEdges_subset_of_adj`, `TreeTensorNetwork.existsUnique_child_sideEdges`, `TreeTensorNetwork.eq_bridge_of_notMem_sideEdges`, `TreeTensorNetwork.sideEdgesSideEquiv`, `TreeTensorNetwork.sideExtSideEquiv`.
- **Subtree branch contractions & factorizations (`TreeTensorNetwork`)**: `TreeTensorNetwork.restrictSideNodePhys`, `TreeTensorNetwork.restrictSideNodePhys_restrictSide`, `TreeTensorNetwork.leafIncidenceBond`, `TreeTensorNetwork.glueIncidenceBond`, `TreeTensorNetwork.TreeTensor.subtreeEval_eq_of_core_eqOn`, `TreeTensorNetwork.TreeTensor.subtreeEval_eq_sum_prod`, `TreeTensorNetwork.TreeTensor.subtreeEval_of_degree_eq_one`, `TreeTensorNetwork.TreeTensor.eval_eq_sum_node_prod_subtreeEval_neighbor`, `TreeTensorNetwork.TreeTensor.eval_eq_sum_node_prod_subtreeEval`, `TreeTensorNetwork.TreeTensor.eval_mul_eval_eq_of_rank_eq_one`.
- **Concrete non-vacuity & rank-separation witnesses (`TreeTensorNetwork`)**: `TreeTensorNetwork.pathTwoIdTTN`, `TreeTensorNetwork.eval_pathTwoIdTTN`, `TreeTensorNetwork.not_exists_rank_one_pathGraph_two_identity`, `TreeTensorNetwork.clawThreeExt`, `TreeTensorNetwork.clawThreeExt_eq_leaves`, `TreeTensorNetwork.clawThreeWitness`, `TreeTensorNetwork.eval_clawThreeWitness_pos`, `TreeTensorNetwork.quartetExt`, `TreeTensorNetwork.quartetExt_eq_leaves`, `TreeTensorNetwork.quartetWitness`, `TreeTensorNetwork.eval_quartetWitness_pos`, `TreeTensorNetwork.eval_quartetWitness`, `TreeTensorNetwork.not_exists_rank_one_quartetWitness`.

**Literature-linked results**

- *theorem, exact match* — Defines directed child-branch partition equivalences and incidence-bond gluing maps for recursive tree tensor network contraction. (5 declarations; Hackbusch & Kühn 2009; Grasedyck 2010; Hackbusch 2012)
- *theorem, exact match* — Proves post-order recursive branch contractions, rank-1 edge-cut 2×2 minor identities, and rank-separation witnesses on path and quartet trees. (6 declarations; Hackbusch & Kühn 2009; Grasedyck 2010; Landsberg 2012)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Hackbusch & Kühn 2009](https://doi.org/10.1007/s00041-009-9094-9), *A New Scheme for the Tensor Representation*; [Grasedyck 2010](https://doi.org/10.1137/090764189), *Hierarchical Singular Value Decomposition of Tensors*


### Tree Tensor Network Edge Gauges, Frobenius Norm Preservation, and Weighted Procrustes

`PaperLib.NumericalAnalysis.LinearAlgebra.TreeTensorNetwork.Gauge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TreeTensorNetwork/Gauge.lean) · 61 public theorems · 16 definitions · 1,490 lines

Directed invertible and symmetric orthogonal edge-gauge transformations for finite tree tensor networks (`TreeTensorNetwork.TreeTensor`), bridge to neighbor-indexed `TreeTensor.gaugeTransform`, single-edge and all-edge contraction invariance, subtree branch covariance (`TreeTensor.subtreeEval`), local core Frobenius-norm preservation, Cholesky-weighted orthogonal Procrustes expansion and SVD optimality, rotated-frame multilinear conjugation preserving symmetry and positive semidefiniteness, and concrete `quartetWitness` / `Fin 2` witnesses.

**Main declarations**

- **Edge-gauge transformations (`TreeTensorNetwork`)**: `TreeTensorNetwork.edgeGaugeMatrixAlongAdj`, `TreeTensorNetwork.edgeGaugeMatrixByDir`, `TreeTensorNetwork.edgeGaugeMatrixByDir_apply`, `TreeTensorNetwork.TreeTensor.edgeGaugeApply`, `TreeTensorNetwork.TreeTensor.edgeGaugeApply_one`, `TreeTensorNetwork.TreeTensor.edgeGaugeApply_edgeGaugeApply`, `TreeTensorNetwork.TreeTensor.gaugeAlongAdj`, `TreeTensorNetwork.TreeTensor.gaugeByDir`, `TreeTensorNetwork.TreeTensor.gaugeByDir_eq_gaugeTransform`, `TreeTensorNetwork.TreeTensor.orthogonalGauge`, `TreeTensorNetwork.TreeTensor.orthogonalGauge_eq_gaugeByDir`.
- **Gauge invariance, norm preservation & branch covariance (`TreeTensorNetwork`)**: `TreeTensorNetwork.TreeTensor.subtreeEval_gaugeAlongAdj_right`, `TreeTensorNetwork.TreeTensor.subtreeEval_gaugeAlongAdj_left`, `TreeTensorNetwork.TreeTensor.eval_gaugeAlongAdj_eq`, `TreeTensorNetwork.TreeTensor.eval_gaugeByDir_eq`, `TreeTensorNetwork.TreeTensor.eval_orthogonalGauge_eq`, `TreeTensorNetwork.instDecidableEqNodeAxis`, `TreeTensorNetwork.TreeTensor.frobeniusNorm_coreTensor_orthogonalGauge`, `TreeTensorNetwork.TreeTensor.orthogonalGauge_inv`, `TreeTensorNetwork.TreeTensor.orthogonalGauge_transpose_inv`, `TreeTensorNetwork.TreeTensor.subtreeEval_gaugeByDir`, `TreeTensorNetwork.TreeTensor.subtreeEval_orthogonalGauge`.
- **Weighted Procrustes, SVD optimality & Cholesky absorption (`Matrix`, `TreeTensorNetwork`)**: `Matrix.weightedProcrustesObjective`, `Matrix.weightedProcrustesObjective_eq`, `Matrix.weightedProcrustesObjective_reindex`, `Matrix.weightedProcrustesObjective_one_eq`, `Matrix.weightedProcrustesObjective_one_eq_frobenius_sq`, `Matrix.isLeast_procrustes_orthogonal`, `Matrix.procrustes_svd_minimizer`, `Matrix.frobeniusInner_modeEndo_eq_trace_matricize`, `Matrix.inactiveModeMap`, `Matrix.frobeniusInner_multilinearContract_eq_weightedProcrustes`, `Matrix.exists_isUpperTriangular_cholesky_family`, `Matrix.exists_cholesky_weightedProcrustesObjective`, `TreeTensorNetwork.TreeTensor.exists_cholesky_weightedProcrustes_coreTensor`.
- **Rotated-frame conjugation (`Matrix`)**: `Matrix.rotatedModeMatrix`, `Matrix.isSymm_rotatedModeMatrix`, `Matrix.posSemidef_rotatedModeMatrix`, `Matrix.multilinearContract_conjugated`, `Matrix.multilinearContract_conjugated_posSemidef`.
- **Concrete non-vacuity witnesses (`TreeTensorNetwork`)**: `TreeTensorNetwork.quartetGivensGauge`, `TreeTensorNetwork.eval_quartetWitness_givens`, `TreeTensorNetwork.frobeniusNorm_coreTensor_quartetWitness_givens`, `TreeTensorNetwork.core_quartetWitness_givens_ne`, `TreeTensorNetwork.procrustesWitnessX`, `TreeTensorNetwork.procrustesWitnessZ`, `TreeTensorNetwork.isLeast_procrustes_witness_fin_two`, `TreeTensorNetwork.procrustes_witness_givens_lt_one`.

**Literature-linked results**

- *theorem, exact match* — Defines directed invertible and orthogonal edge-gauge transformations on tree tensor networks and the weighted orthogonal Procrustes objective. (8 declarations; Grasedyck 2010; Uschmajew & Vandereycken 2013; Schönemann 1966)
- *theorem, exact match* — Proves contraction invariance under edge gauges, local core Frobenius-norm preservation under orthogonal gauges, Schönemann's SVD solution to the orthogonal Procrustes problem, and Cholesky-weighted Procrustes reductions. (9 declarations; Grasedyck 2010; Uschmajew & Vandereycken 2013; Schönemann 1966; Golub & Van Loan 2013)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Grasedyck 2010](https://doi.org/10.1137/090764189), *Hierarchical Singular Value Decomposition of Tensors*; [Uschmajew & Vandereycken 2013](https://doi.org/10.1016/j.laa.2013.03.016), *The geometry of algorithms using hierarchical tensors*; [Schönemann 1966](https://doi.org/10.1007/bf02289451), *A Generalized Solution of the Orthogonal Procrustes Problem*


### Mode Matricization, Branch Gram Messages, and Kronecker Inner-Product Reductions

`PaperLib.NumericalAnalysis.LinearAlgebra.TreeTensorNetwork.Messages` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TreeTensorNetwork/Messages.lean) · 35 public theorems · 8 definitions · 696 lines

Mode-$k_0$ matricization (`Matrix.modeMatricize`), general Kronecker (`Matrix.multilinearContract`) positivity and Loewner coercivity lemmas, recursive $O(d)$ self/cross Gram messages on canonical `Basic.sideExt` and `TreeTensor.subtreeEval` (`TreeTensor.selfMsg`, `TreeTensor.crossMsg`, `TreeTensor.incidentSelfMsgs`, `TreeTensor.incidentCrossMsgs`), single-core replacement invariance (`TreeTensor.replaceCore`, `TreeTensor.subtreeEval_replaceCore_eq`), global Frobenius inner-product reductions (`TreeTensor.frobeniusInner_eval_eq`, `TreeTensor.frobeniusInner_eval_self_eq`), and concrete `pathGraph 2` message witnesses for `TreeTensorNetwork.TreeTensor`.

**Main declarations**

- `Matrix.modeMatricize`, `Matrix.modeMatricize_def`, `Matrix.modeMatricize_apply`, `Matrix.modeMatricize_sub`, `Matrix.frobeniusInner_multilinearContract_self_symm`, `Matrix.frobeniusInner_multilinearContract_nonneg`, `Matrix.exists_pos_smul_one_le_of_posDef`, `Matrix.frobeniusInner_multilinearContract_le_of_posSemidef`, `Matrix.exists_pos_mul_frobeniusInner_le_multilinearContract`, `Matrix.frobeniusInner_multilinearContract_pos`.
- `TreeTensorNetwork.TreeTensor.crossMsg`, `TreeTensorNetwork.TreeTensor.selfMsg`, `TreeTensorNetwork.TreeTensor.selfMsg_posSemidef`, `TreeTensorNetwork.TreeTensor.selfMsg_isSymm`, `TreeTensorNetwork.TreeTensor.crossMsg_eq_sum`, `TreeTensorNetwork.TreeTensor.crossMsg_of_degree_eq_one`, `TreeTensorNetwork.TreeTensor.selfMsg_eq_sum`, `TreeTensorNetwork.TreeTensor.selfMsg_of_degree_eq_one`, `TreeTensorNetwork.TreeTensor.incidentCrossMsgs`, `TreeTensorNetwork.TreeTensor.incidentSelfMsgs`, `TreeTensorNetwork.TreeTensor.incidentSelfMsgs_posSemidef`, `TreeTensorNetwork.TreeTensor.incidentSelfMsgs_isSymm`.
- `TreeTensorNetwork.TreeTensor.replaceCore`, `TreeTensorNetwork.TreeTensor.frobeniusInner_eval_eq`, `TreeTensorNetwork.TreeTensor.frobeniusInner_eval_self_eq`, `TreeTensorNetwork.TreeTensor.subtreeEval_replaceCore_eq`, `TreeTensorNetwork.TreeTensor.incidentCrossMsgs_replaceCore_eq`, `TreeTensorNetwork.TreeTensor.incidentSelfMsgs_replaceCore_eq`.
- `TreeTensorNetwork.localIdTTN`, `TreeTensorNetwork.selfMsg_localIdTTN_zero_one`, `TreeTensorNetwork.frobeniusInner_eval_pathTwoIdTTN`.

**Literature-linked results**

- *theorem, exact match* — Defines mode-k matricization, recursive self and cross branch Gram messages on tree tensor networks, and single-core replacement. (6 declarations; Kolda & Bader 2009; Grasedyck 2010; Hackbusch 2012)
- *theorem, exact match* — Proves Kronecker positivity, positive semidefiniteness and recursive tree equations for Gram messages, and global Frobenius inner-product reductions. (8 declarations; Grasedyck 2010; Hackbusch 2012; Kolda & Bader 2009)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*; [Grasedyck 2010](https://doi.org/10.1137/090764189), *Hierarchical Singular Value Decomposition of Tensors*


### Tree Tensor Network Unified Node Cores, Balanced Norm Scaling, and Partition Sums

`PaperLib.NumericalAnalysis.LinearAlgebra.TreeTensorNetwork.NodeCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TreeTensorNetwork/NodeCore.lean) · 54 public theorems · 23 definitions · 667 lines

Unified vertex-indexed core API, positivity and scalar rescaling, balanced unit-norm scaling, partition-sum contraction, and parameter storage bounds on the canonical `TreeTensorNetwork.TreeTensor` carrier over a finite simple tree `T : SimpleGraph V` with external vertices `ext : Finset V`, physical mode sizes `n : ext → ℕ`, and edge bond ranks `rank : T.edgeSet → ℕ`.

**Main declarations**

- **Incidence-neighbor bridges (`TreeTensorNetwork`)**: `TreeTensorNetwork.incidentEdge`, `TreeTensorNetwork.otherVertex`, `TreeTensorNetwork.incidenceEquivNeighbor`, `TreeTensorNetwork.incidentEdge_otherVertex`, `TreeTensorNetwork.otherVertex_incidentEdge`.
- **Unified node physical spaces & core views (`TreeTensorNetwork`)**: `TreeTensorNetwork.NodePhys`, `TreeTensorNetwork.nodePhysEquivOfMem`, `TreeTensorNetwork.nodePhysEquivOfNotMem`, `TreeTensorNetwork.restrictNodePhys`, `TreeTensorNetwork.extPiEquivNodePhysPi`, `TreeTensorNetwork.TreeTensor.core`, `TreeTensorNetwork.TreeTensor.ofCore`, `TreeTensorNetwork.TreeTensor.core_ext`, `TreeTensorNetwork.TreeTensor.ofExtInt`, `TreeTensorNetwork.TreeTensor.extSlice`, `TreeTensorNetwork.TreeTensor.intSlice`, `TreeTensorNetwork.TreeTensor.nodeCoreEval`, `TreeTensorNetwork.TreeTensor.nodeFactor`, `TreeTensorNetwork.TreeTensor.eval_eq_sum_prod_nodeFactor`, `TreeTensorNetwork.TreeTensor.eval_eq_sum_prod_ext_int`.
- **Positivity, node/global scaling & balanced unit-norm scaling (`TreeTensorNetwork`)**: `TreeTensorNetwork.TreeTensor.eval_nonneg`, `TreeTensorNetwork.TreeTensor.eval_pos`, `TreeTensorNetwork.TreeTensor.smulNode`, `TreeTensorNetwork.TreeTensor.eval_smulNode`, `TreeTensorNetwork.TreeTensor.smulAll`, `TreeTensorNetwork.TreeTensor.eval_smulAll`, `TreeTensorNetwork.NodeAxis`, `TreeTensorNetwork.TreeTensor.coreTensor`, `TreeTensorNetwork.TreeTensor.exists_balanced_unit_norm_scaling`.
- **Partition sums & storage bounds (`TreeTensorNetwork`)**: `TreeTensorNetwork.TreeTensor.summedBondCore`, `TreeTensorNetwork.bondContract`, `TreeTensorNetwork.TreeTensor.sum_eval_eq_bondContract`, `TreeTensorNetwork.bondContract_eq_eval_empty`, `TreeTensorNetwork.storageCount`, `TreeTensorNetwork.storageCount_le_split`, `TreeTensorNetwork.storageCount_le`.

**Literature-linked results**

- *theorem, exact match* — Defines unified vertex-indexed cores, node/global rescaling, bond-summed partition contractions, and storage parameter counts for tree tensor networks. (10 declarations; Hackbusch & Kühn 2009; Grasedyck 2010; Shi, Duan & Vidal 2006)
- *theorem, exact match* — Proves unified vertex-factor evaluation, existence of balanced unit-norm core scaling, partition-sum bond contraction, and tree tensor network parameter storage bounds. (6 declarations; Hackbusch & Kühn 2009; Grasedyck 2010; Shi, Duan & Vidal 2006)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Hackbusch & Kühn 2009](https://doi.org/10.1007/s00041-009-9094-9), *A New Scheme for the Tensor Representation*; [Grasedyck 2010](https://doi.org/10.1137/090764189), *Hierarchical Singular Value Decomposition of Tensors*; [Shi, Duan & Vidal 2006](https://doi.org/10.1103/physreva.74.022320), *Classical simulation of quantum many-body systems with a tree tensor network*


### Sketched Core Recovery, Point-Query Interpolation, and Gauge Invariance for Tree Tensor Networks

`PaperLib.NumericalAnalysis.LinearAlgebra.TreeTensorNetwork.Recovery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TreeTensorNetwork/Recovery.lean) · 35 public theorems · 15 definitions · 1,278 lines

Sketching, interpolation, gauge invariance, and exact recovery theory for tree tensor networks (TTNs) and functional tree tensor networks (FTNs), building on `PaperLib.NumericalAnalysis.LinearAlgebra.TreeTensorNetwork.Basic`:

1. **Sketched subtree factors, linear systems, and point-query interpolation**: `pointSketchTensor`, `nodeSketchMatrix`, `TreeTensor.sketchedFactor`, `TreeTensor.sketchedExtRHS`, `TreeTensor.sketchedIntRHS`, `TreeTensor.sketchedEdgeMatrix`, core-equation reductions (`sketchedExtRHS_eq_multilinearContract`, `sketchedIntRHS_eq_multilinearContract`), edge-matrix low-rank factorization and rank bound (`sketchedEdgeMatrix_eq_mul_transpose`, `rank_sketchedEdgeMatrix_le`), and point-query interpolation identities (`nodeSketchMatrix_mulVec_sketchedExtRHS`, `sketchedIntRHS_pointSketch`, `sketchedEdgeMatrix_pointSketch`).
2. **Moore–Penrose least-squares recovery**: left-inverse identity (`pinv_mul_self_of_mulVec_injective`), pseudoinverse recovery (`sketchedExtRHS_eq_pinv_mulVec`), and unique Euclidean least-squares characterization (`isLeastSquaresSol_sketchedExtRHS`, `isLeastSquaresSol_sketchedExtRHS_iff`).
3. **Gauge invariance, Kronecker injectivity, and exact recovery**: `TreeTensor.gaugeTransform`, `TreeTensor.eval_gaugeTransform`, `TreeTensor.evalFun_gaugeTransform`, `multilinearContract_injective`, `exists_left_inv_of_mulVec_injective`, `existsUnique_gauge_of_factor_mul_transpose_eq`, `TreeTensor.existsUnique_core_of_gauge_sketched`, and the end-to-end exact recovery theorem `TreeTensor.existsUnique_exactRecovery_of_sketchedEdgeMatrix`.
4. **Nontrivial concrete witnesses on `pathGraph 3` (`0 — 1 — 2`)**: `pathThreeVext`, `witnessTreeTensor`, `witnessTreeTensor_eval_apply`, positive exact-recovery / shear-gauge witness (`exists_pathTreeThree_exactRecovery`), and negative rank-deficient sharpness witnesses (`exists_nonUnique_of_rankDeficient_nodeSketch`, `exists_nonUnique_core_of_rankDeficient_edgeSketch`).

**Main declarations**

- `TreeTensorNetwork.pointSketchTensor`, `TreeTensorNetwork.nodeSketchMatrix`, `TreeTensorNetwork.TreeTensor.sketchedFactor`, `TreeTensorNetwork.TreeTensor.sketchedExtRHS`, `TreeTensorNetwork.TreeTensor.sketchedIntRHS`, `TreeTensorNetwork.TreeTensor.sketchedEdgeMatrix`, `TreeTensorNetwork.TreeTensor.sketchedExtRHS_eq_multilinearContract`, `TreeTensorNetwork.TreeTensor.sketchedIntRHS_eq_multilinearContract`, `TreeTensorNetwork.TreeTensor.sketchedEdgeMatrix_eq_mul_transpose`, `TreeTensorNetwork.TreeTensor.rank_sketchedEdgeMatrix_le`, `TreeTensorNetwork.TreeTensor.nodeSketchMatrix_mulVec_sketchedExtRHS`, `TreeTensorNetwork.TreeTensor.sketchedIntRHS_pointSketch`, `TreeTensorNetwork.TreeTensor.sketchedEdgeMatrix_pointSketch`.
- `TreeTensorNetwork.pinv_mul_self_of_mulVec_injective`, `TreeTensorNetwork.TreeTensor.sketchedExtRHS_eq_pinv_mulVec`, `TreeTensorNetwork.TreeTensor.isLeastSquaresSol_sketchedExtRHS`, `TreeTensorNetwork.TreeTensor.isLeastSquaresSol_sketchedExtRHS_iff`.
- `TreeTensorNetwork.TreeTensor.gaugeTransform`, `TreeTensorNetwork.TreeTensor.eval_gaugeTransform`, `TreeTensorNetwork.TreeTensor.evalFun_gaugeTransform`, `TreeTensorNetwork.multilinearContract_injective`, `TreeTensorNetwork.exists_left_inv_of_mulVec_injective`, `TreeTensorNetwork.existsUnique_gauge_of_factor_mul_transpose_eq`, `TreeTensorNetwork.TreeTensor.existsUnique_core_of_gauge_sketched`, `TreeTensorNetwork.TreeTensor.existsUnique_exactRecovery_of_sketchedEdgeMatrix`.
- `TreeTensorNetwork.pathThreeVext`, `TreeTensorNetwork.witnessTreeTensor`, `TreeTensorNetwork.witnessTreeTensor_eval_apply`, `TreeTensorNetwork.exists_pathTreeThree_exactRecovery`, `TreeTensorNetwork.exists_nonUnique_of_rankDeficient_nodeSketch`, `TreeTensorNetwork.exists_nonUnique_core_of_rankDeficient_edgeSketch`.

**Literature-linked results**

- *theorem, exact match* — Defines point-query sketches, sketched subtree factors, core-determining linear systems, sketched edge matrices, and neighbor-indexed gauge transforms for tree tensor networks. (7 declarations; Tang, Hur, Khoo & Ying 2023; Peng, Chen, Stoudenmire & Khoo 2026; Hur, Hoskins, Lindsey et al. 2023)
- *theorem, exact match* — Proves sketched core-equation reductions, point-query interpolation, Moore–Penrose least-squares recovery, gauge invariance, and unique exact recovery up to edge gauge for tree tensor networks. (11 declarations; Tang, Hur, Khoo & Ying 2023; Peng, Chen, Stoudenmire & Khoo 2026; Hur, Hoskins, Lindsey et al. 2023)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Tang, Hur, Khoo & Ying 2023](https://doi.org/10.1007/s40687-023-00381-3), *Generative modeling via tree tensor network states*; [Peng, Chen, Stoudenmire & Khoo 2026](https://doi.org/10.1016/j.cam.2026.118056), *Generative modeling via hierarchical tensor sketching*; [Hur, Hoskins, Lindsey et al. 2023](https://doi.org/10.1016/j.acha.2023.101575), *Generative Modeling Via Tensor Train Sketching*


### Jacobi Iteration and Sparse Approximate Inverses for Triangular Matrices

`PaperLib.NumericalAnalysis.LinearAlgebra.TriangularJacobi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TriangularJacobi.lean) · 103 public theorems · 8 definitions · 1,085 lines

Paper-independent algebraic and iterative theory for triangular linear systems `T *ᵥ x = b`, Jacobi iteration `T₀ = 1 - D⁻¹ T`, finite-series triangular inversion `T⁻¹ = ∑_{i<n} T₀^i D⁻¹`, Horner / Qin Jiushao nested evaluation, and general dropping-based sparse approximate inverses for triangular matrices:

1. **Triangular and strictly triangular matrices**: unified upper/lower predicates `Matrix.IsTriangular` and `Matrix.IsStrictlyTriangular`, transpose closure, nilpotency `T ^ Fintype.card ι = 0`, forward and backward substitution characterizations `Matrix.mulVec_eq_iff_forwardSubst` and `Matrix.mulVec_eq_iff_backwardSubst`, and invertibility of unit lower-triangular matrices `Matrix.isUnit_of_isUnitLowerTriangular`.
2. **Jacobi splitting and finite-series exact inverse**: `Matrix.jacobiIterMatrix` (`1 - T.diagPart⁻¹ * T`), `Matrix.jacobiStep`, `Matrix.jacobiApproxInv`, strict triangularity and nilpotency of `jacobiIterMatrix T`, Horner recurrence `Matrix.jacobiApproxInv_succ_horner`, exact truncation remainder identities, and finite-step exact inversion `Matrix.inv_eq_jacobiApproxInv` at `k = Fintype.card ι`.
3. **Horner / Qin Jiushao SAIT recurrence and dropping preservation**: `Matrix.saitStep`, `Matrix.saitBasicCore`, `Matrix.saitBasic`, equivalence `saitBasic T id m = jacobiApproxInv T (m + 1)` without dropping, and preservation of upper/lower triangularity, diagonal reciprocals `(T i i)⁻¹`, and invertibility (`IsUnit`) under any unit-triangularity-preserving dropping operator.

**Main declarations**

- `Matrix.IsTriangular`, `Matrix.IsStrictlyTriangular`, `Matrix.mulVec_eq_iff_forwardSubst`, `Matrix.mulVec_eq_iff_backwardSubst`, `Matrix.isUnit_of_isUnitLowerTriangular`.
- `Matrix.jacobiIterMatrix`, `Matrix.jacobiStep`, `Matrix.jacobiApproxInv`, `Matrix.isStrictlyTriangular_jacobiIterMatrix`, `Matrix.jacobiIterMatrix_pow_card_eq_zero`, `Matrix.inv_eq_jacobiApproxInv`, `Matrix.jacobiStep_iterate_eq_inv_mulVec`.
- `Matrix.saitStep`, `Matrix.saitBasicCore`, `Matrix.saitBasic`, `Matrix.saitBasic_id_eq_jacobiApproxInv`, `Matrix.saitBasic_id_eq_inv`, `Matrix.saitBasic_isTriangular`, `Matrix.isUnit_saitBasic_of_isTriangular`.

**Literature-linked results**

- *theorem, exact match* — Unified triangular predicates, triangular Jacobi iteration and finite Neumann-series inverse, and dropping-based sparse approximate inverses for triangular matrices (SAIT). (8 declarations; Chow & Saad 1998; Benzi 2002; Saad 2003)
- *theorem, exact match* — Horner nested evaluation, finite-step exact inversion of nilpotent triangular Jacobi series, exactness without dropping, and preserved triangularity/invertibility under arbitrary off-diagonal dropping. (6 declarations; Chow & Saad 1998; Benzi 2002; Saad 2003)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Varga 2000](https://doi.org/10.1007/978-3-642-05156-2), *Matrix Iterative Analysis*; [Chow & Saad 1998](https://doi.org/10.1137/s1064827594270415), *Approximate Inverse Preconditioners via Sparse-Sparse Iterations*; [Benzi 2002](https://doi.org/10.1006/jcph.2002.7176), *Preconditioning Techniques for Large Linear Systems: A Survey*


### General Tridiagonal Matrices, the Thomas Algorithm, and Diagonal-Dominant Stability

`PaperLib.NumericalAnalysis.LinearAlgebra.Tridiagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Tridiagonal.lean) · 65 public theorems · 11 definitions · 839 lines

General (nonsymmetric) `n × n` tridiagonal matrices, row diagonal-dominance criteria, the Thomas `LU` algorithm, pivot non-breakdown and positivity under strict row diagonal dominance, Varah's `ℓ_∞` stability bound, `O(n)` flop count, and `3 × 3` witnesses inside `namespace Matrix`.

**Main declarations**

- `Matrix.tridiag`, `Matrix.tridiag_def`, `Matrix.tridiag_apply_self`, `Matrix.tridiag_subdiag`, `Matrix.tridiag_superdiag`, `Matrix.tridiag_eq_zero_of_dist_gt_one`, `Matrix.tridiag_transpose`, `Matrix.isTridiagonal_tridiag`, `Matrix.isTridiagonal_iff_exists_tridiag`, `Matrix.isSymm_tridiag_self`, `Matrix.mulVec_tridiag_apply`.
- `Matrix.offDiagRowSum_tridiag`, `Matrix.rowDomMargin_tridiag`, `Matrix.isRowDiagDominant_tridiag_iff`, `Matrix.isStrictlyRowDiagDominant_tridiag_iff`, `Matrix.isStrictlyRowDiagDominant_tridiag_of_bounds`, `Matrix.thomasPivotAux`, `Matrix.thomasPivots`, `Matrix.thomasForwardRhs`, `Matrix.thomasBackSubst`, `Matrix.thomasSolve`, `Matrix.thomasLowerFactor`, `Matrix.thomasUpperFactor`, `Matrix.thomasFlopCount`, `Matrix.thomasFlopCount_le`.
- `Matrix.thomasLowerFactor_isUnitLowerTriangular`, `Matrix.thomasUpperFactor_isUpperTriangular`, `Matrix.thomasLowerFactor_mul_thomasUpperFactor`, `Matrix.det_tridiag_eq_prod_thomasPivots`, `Matrix.tridiag_mulVec_thomasSolve`.
- `Matrix.norm_lt_norm_thomasPivots_of_isStrictlyRowDiagDominant`, `Matrix.norm_thomasPivots_pos_of_isStrictlyRowDiagDominant`, `Matrix.thomasPivots_ne_zero_of_isStrictlyRowDiagDominant`, `Matrix.thomasPivots_pos_of_isStrictlyRowDiagDominant`, `Matrix.abs_lt_thomasPivots_of_isStrictlyRowDiagDominant`, `Matrix.det_tridiag_pos_of_isStrictlyRowDiagDominant`, `Matrix.tridiag_mulVec_thomasSolve_of_isStrictlyRowDiagDominant`, `Matrix.thomasSolve_eq_inv_mulVec_of_isStrictlyRowDiagDominant`, `Matrix.norm_thomasSolve_le_of_pos_le_rowDomMargin`.
- `Matrix.exists_thomasPivots_zero_of_not_strictlyDiagDominant`, `Matrix.exists_isUnit_tridiag_thomasPivots_zero`.

**Literature-linked results**

- *theorem, exact match* — General nonsymmetric tridiagonal matrices, Thomas LU factorization and forward/back-substitution recurrences, and linear flop counter. (8 declarations; Higham 2002; Golub & Van Loan 2013)
- *theorem, exact match* — O(n) flop bound, exact Thomas LU factorization, pivot non-breakdown and positivity under strict row diagonal dominance, and Varah's ℓ∞ stability bound. (7 declarations; Higham 2002; Varah 1975)

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; Isaacson & Keller 1994, *Analysis of Numerical Methods*; [Varah 1975](https://doi.org/10.1016/0024-3795(75)90112-3), *A lower bound for the smallest singular value of a matrix*


### Tropical Roots, Dominance Regions, and Midpoint Scaling

`PaperLib.NumericalAnalysis.LinearAlgebra.TropicalScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TropicalScaling.lean) · 104 public theorems · 21 definitions · 1,431 lines

Flags: 6 formalization caveats

For $a : \mathrm{Fin}(d + 1) \to \mathbb{R}$, this module develops the tropical polynomial $T_a(r) = \max_{0 \le k \le d} a_k r^k$, coefficient weight sum $S_a(r) = \sum_{k=0}^d a_k r^k$, upper convex hull chain of $(k, \log a_k)$, tropical roots and multiplicities, reversal symmetry, dominance intervals, midpoint scaling with geometric coefficient decay, single-root normalization, and a concrete degree-five witness.

**Public declarations** (extracted from source; the module docstring lists none)

`tropicalPoly`, `tropicalPoly_def`, `le_tropicalPoly`, `tropicalPoly_le_iff`, `exists_eq_tropicalPoly`, `tropicalPoly_nonneg`, `tropicalPoly_pos`, `coeffWeightSum`, `coeffWeightSum_def`, `coeffWeightSum_nonneg`, `coeffWeightSum_pos`, `tropicalPoly_le_coeffWeightSum`, `coeffWeightSum_le_mul_tropicalPoly`, `logTropicalPoly`, `logTropicalPoly_def`, `log_add_mul_le_logTropicalPoly`, `logTropicalPoly_eq_sup'_pos`, `revSeq`, `revSeq_def`, `revSeq_apply`, `revSeq_revSeq`, `tropicalPoly_revSeq`, `coeffWeightSum_revSeq`, `scaleSeq`, `scaleSeq_def`, `scaleSeq_apply`, `tropicalPoly_scaleSeq`, `coeffWeightSum_scaleSeq`, `tropicalRootRatio`, `tropicalRootRatio_def`, `tropicalRootRatio_pos`, `hullSlope`, `hullSlope_def`, `exp_neg_hullSlope`, `log_tropicalRootRatio`, `mul_pow_tropicalRootRatio_eq`, `mul_pow_le_mul_pow_iff_tropicalRootRatio_le`, `mul_pow_le_mul_pow_iff_le_tropicalRootRatio`, `tropicalRootRatio_lt_iff_hullSlope_lt`, `mul_pow_tropicalRootRatio_le_iff_log_le` …

**Literature-linked results**

- *theorem, exact match* — Max-times tropical polynomial, upper convex hull chain, tropical roots/multiplicities, dominance intervals, and Gaubert-Sharify midpoint scaling. (13 declarations; Gaubert & Sharify 2009)
- *theorem, exact match* — Existence and uniqueness of the upper convex hull chain, strict monotonicity and reversal symmetry of tropical roots, and two-sided weight bounds under midpoint and single-root scaling. (7 declarations; Gaubert & Sharify 2009)

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Gaubert & Sharify 2009](https://doi.org/10.1007/978-3-642-02894-6_28), *Tropical Scaling of Polynomial Matrices*


### Tolerance-Truncated Singular Value Decomposition, Kronecker Factorization, and Block Decoupling

`PaperLib.NumericalAnalysis.LinearAlgebra.TruncatedSVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/TruncatedSVD.lean) · 60 public theorems · 4 definitions · 968 lines

Intrinsic, basis-free theory of tolerance-truncated singular value decomposition (TSVD) regularization over `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`) via the Hermitian continuous functional calculus of the source Gram matrix `Aᴴ * A`:

1. **Intrinsic TSVD operators and positive singular-value set** (`Matrix.truncSvdProj`, `Matrix.truncSvdTol`, `Matrix.truncSvdPinv`, `Matrix.posSingularValueSet`): right-singular spectral projector, tolerance-truncated operator `A * A.truncSvdProj tol`, regularized pseudoinverse, and positive singular-value set characterized via `spectrum ℝ (Aᴴ * A)`.
2. **Moore–Penrose optimality, spectral-norm bounds, and boundary regimes**: all four Penrose equations, `A.truncSvdPinv tol = (A.truncSvdTol tol).pinv`, unique minimum-norm least-squares optimality, stability bound `‖A.truncSvdPinv tol‖ ≤ tol⁻¹` (`0 < tol`), tail error bound `‖A - A.truncSvdTol tol‖ ≤ max tol 0`, and no-truncation / complete-truncation regimes.
3. **Decomposition-independent SVD agreement and rank-`k` bridge**: exact agreement with any compact orthonormal SVD `A = U * diagonal σ * Vᴴ` (`Uᴴ * U = 1`, `Vᴴ * V = 1`, `0 ≤ σ`), diagonal specialization, unitary invariance of `posSingularValueSet`, and equality with `Matrix.truncatedSVD A k` across any strict spectral gap.
4. **Kronecker identity-lift factorization and two-block tolerance decoupling**: commutation with `1 ⊗ₖ D`, vectorized action `((1 ⊗ₖ D).truncSvdPinv tol) *ᵥ F.vec = (D.truncSvdPinv tol * F).vec` and `Matrix.vecLinearEquiv` recovery, and block-diagonal decoupling of `fromBlocks A 0 0 B`.
5. **Concrete `Fin 2` witnesses and two-block tolerance separation**: explicit evaluations on `diagonal ![2, 1]`, equal-tolerance collapse, and strict separation of independent two-block tolerances from coupled single-tolerance TSVD.

**Public declarations** (extracted from source; the module docstring lists none)

`truncSvdProj`, `truncSvdProj_def`, `truncSvdTol`, `truncSvdTol_def`, `truncSvdPinv`, `truncSvdPinv_def`, `posSingularValueSet`, `posSingularValueSet_def`, `mem_posSingularValueSet_iff`, `truncSvdProj_zero`, `truncSvdTol_zero`, `truncSvdPinv_zero`, `posSingularValueSet_zero`, `mem_posSingularValueSet_iff_sq_mem_spectrum`, `isHermitian_truncSvdProj`, `truncSvdProj_mul_self`, `truncSvdPinv_mul_self`, `truncSvdPinv_mul_truncSvdTol`, `isMoorePenroseInverse_truncSvdTol_truncSvdPinv`, `truncSvdPinv_eq_pinv_truncSvdTol`, `isLeastSquaresSol_truncSvdPinv`, `existsUnique_isLeastSquaresSol_truncSvdTol`, `l2_opNorm_truncSvdPinv_le`, `norm_truncSvdPinv_toEuclideanLin_le_inv_mul`, `l2_opNorm_sub_truncSvdTol_le`, `truncSvdTol_eq_self_of_forall_ge`, `truncSvdPinv_eq_pinv_of_forall_ge`, `truncSvdTol_eq_self_of_nonpos`, `truncSvdPinv_eq_pinv_of_nonpos`, `truncSvdProj_eq_zero_of_forall_lt`, `truncSvdTol_eq_zero_of_forall_lt`, `truncSvdPinv_eq_zero_of_forall_lt`, `truncSvdProj_eq_of_svd`, `truncSvdTol_eq_of_svd`, `truncSvdPinv_eq_of_svd`, `posSingularValueSet_eq_of_svd`, `truncSvdTol_diagonal_ofReal`, `truncSvdPinv_diagonal_ofReal`, `posSingularValueSet_diagonal_ofReal`, `posSingularValueSet_unitary_mul` …

**Literature-linked results**

- *theorem, exact match* — Basis-free tolerance-truncated SVD projector, truncated operator, regularized pseudoinverse via Hermitian CFC on Aᴴ A, and positive singular-value set. (4 declarations; Hansen 1998; Golub & Van Loan 2013)
- *theorem, exact match* — Least-squares optimality, spectral-norm truncation error ≤ tol, coincidence with Moore-Penrose pinv for tol ≤ 0, SVD identification, Kronecker factorization, and block-diagonal decoupling. (6 declarations; Hansen 1998; Golub & Van Loan 2013)

**Sources**: [Hansen 1998](https://doi.org/10.1137/1.9780898719697), *Rank-Deficient and Discrete Ill-Posed Problems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*


### Truncated Singular Values, Gram Inversion, and Unitary Pseudoinverses

`PaperLib.NumericalAnalysis.LinearAlgebra.UnitaryGramPinv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/UnitaryGramPinv.lean) · 19 public theorems · 1 definitions · 769 lines

Numerical linear algebra results extending `PaperLib.NumericalAnalysis.LinearAlgebra.RankReduction.UnitarySVD`, `PaperLib.NumericalAnalysis.LinearAlgebra.LeastSquares`, and `PaperLib.NumericalAnalysis.LinearAlgebra.TruncatedSVD` inside `namespace PaperLib.Matrix`. The truncated-SVD, positive-definite Gram inversion, and unitary pseudoinverse equivariance results hold over `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`), while the coordinate least-squares bridge (`isLeastSquaresSol_mulVec_pinv` through `existsUnique_isLeastSquaresSol_mulVec`) is over `ℝ`.

**Main definitions**

- `PaperLib.Matrix.truncSingularValues`: leading `r × r` diagonal matrix of the first `r` singular values of `W`.

**Main results**

- `PaperLib.Matrix.truncSingularValues_self`, `PaperLib.Matrix.IsUnitaryFullSVD.submatrix_min_mul_truncSingularValues_mul_conjTranspose`, `PaperLib.Matrix.IsUnitaryFullSVD.submatrix_mul_truncSingularValues_mul_conjTranspose`: leading-column submatrix SVD bridge to `Matrix.truncatedSVD`.
- `PaperLib.Matrix.IsUnitaryFullSVD.singularValues_pos_of_posDef_mul_conjTranspose`, `PaperLib.Matrix.IsUnitaryFullSVD.isUnit_truncSingularValues_sq`, `PaperLib.Matrix.IsUnitaryFullSVD.inv_truncSingularValues_sq`, `PaperLib.Matrix.IsUnitaryFullSVD.inv_mul_conjTranspose_eq`: positive-definite square Gram inversion via full unitary SVD.
- `PaperLib.Matrix.IsUnitaryCols.pinv_mul`, `PaperLib.Matrix.pinv_mul_of_mul_conjTranspose_eq_one`, `PaperLib.Matrix.pinv_of_mem_unitaryGroup`: left and right unitary equivariance of `Matrix.pinv`.
- `PaperLib.Matrix.isLeastSquaresSol_mulVec_pinv`, `PaperLib.Matrix.norm_toLp_pinv_mulVec_le`, `PaperLib.Matrix.pinv_mulVec_eq_of_isLeastSquaresSol_minNorm`, `PaperLib.Matrix.existsUnique_isLeastSquaresSol_mulVec`: real coordinate minimum-norm least-squares optimality of `A.pinv *ᵥ b`.

**Literature-linked results**

- *theorem, exact match* — Truncated singular-value diagonal matrix bridging full unitary SVD and Matrix.truncatedSVD. (1 declaration; Golub & Van Loan 2013; Björck 1996)
- *theorem, exact match* — Unitary SVD truncation identity, Gram inverse factorization, unitary pseudoinverse equivariance, and unique minimum-norm least-squares characterization of A⁺ b. (8 declarations; Golub & Van Loan 2013; Björck 1996; Lawson & Hanson 1995)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Lawson & Hanson 1995](https://doi.org/10.1137/1.9781611971217), *Solving Least Squares Problems*


### Frobenius Matrix Least Squares, Diagonal Weighting, and Unitary Procrustes

`PaperLib.NumericalAnalysis.LinearAlgebra.UnitaryProcrustes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/UnitaryProcrustes.lean) · 68 public theorems · 3 definitions · 1,253 lines

Scalar scaling and Gram normal-equation identities for the Moore–Penrose pseudoinverse, Frobenius matrix least squares (left- and right-multiplication forms, diagonal nonnegative weighting, and minimum-norm uniqueness), and unitary and $G$-unitary Procrustes optimal approximation over `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`):

1. **Scalar pseudoinverse and Gram normal-equation scaling**: homogeneity `(c • A).pinv = c⁻¹ • A.pinv` over star-ordered fields (`R`) and real scalars (`c : ℝ`) over `[RCLike 𝕜]`, together with `B * A.pinv = (B * Aᴴ) * (A * Aᴴ).pinv` and scalar-invariant Birkhoff-style Gram identities `B * A.pinv = (c • (B * Aᴴ)) * (c • (A * Aᴴ)).pinv` and `A.pinv * B = (c • (Aᴴ * A)).pinv * (c • (Aᴴ * B))`.
2. **Frobenius matrix least squares and diagonal weighting (`Matrix.Norms.Frobenius`)**: left-multiplication `Matrix.IsFrobeniusLeastSquares` and right-multiplication `Matrix.IsRightFrobeniusLeastSquares`, Pythagorean residual splitting, normal-equation and range-projection equivalences, minimum Frobenius norm uniqueness at `A.pinv * B` and `B * A.pinv`, diagonal nonnegative row and column weighting `Wsqrt = diagonal (√dᵢ)`, and diagonally weighted Frobenius least-squares optimality.
3. **Unitary and $G$-unitary Procrustes theorems**: Frobenius trace expansion `‖M - U‖ ^ 2 = ‖M‖ ^ 2 + |ι| - 2 * RCLike.re (Uᴴ * M).trace` for `U ∈ unitaryGroup ι 𝕜`, the trace-maximization and Frobenius Procrustes optimality of `U₁ * U₂ᴴ` from an SVD `M = U₁ * diagonal σ * U₂ᴴ`, unconditional attainment via `Matrix.exists_unitary_mul_diagonal_mul_unitary`, the $G$-unitary predicate `Matrix.IsGramUnitary` (`Kᴴ * G * K = G`), equivalence with `B * K * B⁻¹ ∈ unitaryGroup ι 𝕜` when `G = Bᴴ * B` with `IsUnit B`, complex $G$-orthonormal spectral diagonalization with unit-circle eigenvalues (`Metric.sphere (0 : ℂ) 1`), and $G$-unitary Procrustes optimality.
4. **Concrete `Fin 2` witnesses**: positive and negative `Fin 2` witnesses for `Matrix.IsFrobeniusLeastSquares`, `Matrix.IsRightFrobeniusLeastSquares`, `Matrix.IsGramUnitary` (including strict separation from `unitaryGroup`), and Unitary Procrustes attainment.

**Main declarations**

- **Scalar pseudoinverse & Gram scaling**: `Matrix.pinv_smul`, `Matrix.pinv_real_smul`, `Matrix.conjTranspose_mul_pinv_self_mul_conjTranspose`, `Matrix.mul_pinv_eq_mul_conjTranspose_pinv`, `Matrix.pinv_mul_eq_conjTranspose_pinv_mul`, `Matrix.mul_pinv_eq_smul_mul_conjTranspose_pinv`, `Matrix.pinv_mul_eq_smul_conjTranspose_pinv_mul`.
- **Frobenius least squares & diagonal weighting**: `Matrix.IsFrobeniusLeastSquares`, `Matrix.isFrobeniusLeastSquares_def`, `Matrix.isFrobeniusLeastSquares_iff`, `Matrix.frobenius_norm_mul_sub_sq_eq_pinv`, `Matrix.isFrobeniusLeastSquares_iff_mul_eq_mul_pinv_mul`, `Matrix.isFrobeniusLeastSquares_iff_normal_eq`, `Matrix.isFrobeniusLeastSquares_iff_conjTranspose_mul_eq`, `Matrix.isFrobeniusLeastSquares_iff_forall_col`, `Matrix.isFrobeniusLeastSquares_tfae`, `Matrix.isFrobeniusLeastSquares_pinv_mul`, `Matrix.frobenius_norm_sq_eq_norm_pinv_mul_sq_add`, `Matrix.norm_pinv_mul_le`, `Matrix.norm_eq_norm_pinv_mul_iff_eq`, `Matrix.existsUnique_isFrobeniusLeastSquares_norm_eq`, `Matrix.IsRightFrobeniusLeastSquares`, `Matrix.isRightFrobeniusLeastSquares_def`, `Matrix.isRightFrobeniusLeastSquares_iff`, `Matrix.frobenius_norm_sub_mul_sq_eq_pinv`, `Matrix.isRightFrobeniusLeastSquares_iff_normal_eq`, `Matrix.isRightFrobeniusLeastSquares_mul_pinv`, `Matrix.norm_mul_pinv_le`, `Matrix.existsUnique_isRightFrobeniusLeastSquares_norm_eq`, `Matrix.diagonal_sqrt_mul_self`, `Matrix.frobenius_norm_diagonal_sqrt_mul_sq`, `Matrix.frobenius_norm_mul_diagonal_sqrt_sq`, `Matrix.isFrobeniusLeastSquares_diagonal_sqrt_mul`, `Matrix.diagonal_weighted_frobenius_norm_sq_le`, `Matrix.existsUnique_diagonal_weighted_frobenius_norm_eq`, `Matrix.isRightFrobeniusLeastSquares_mul_diagonal_sqrt`, `Matrix.right_diagonal_weighted_frobenius_norm_sq_le`, `Matrix.existsUnique_right_diagonal_weighted_frobenius_norm_eq`.
- **Unitary & $G$-unitary Procrustes**: `Matrix.frobenius_norm_sub_unitary_sq`, `Matrix.re_trace_unitary_conjTranspose_mul_le_of_svd`, `Matrix.frobenius_norm_sub_svd_unitary_le`, `Matrix.isLeast_frobenius_norm_sub_svd_unitary`, `Matrix.exists_unitaryGroup_isLeast_frobenius_norm_sub`, `Matrix.IsGramUnitary`, `Matrix.isGramUnitary_def`, `Matrix.isGramUnitary_iff`, `Matrix.posDef_conjTranspose_mul_self_of_isUnit`, `Matrix.isGramUnitary_iff_mul_unitaryGroup`, `Matrix.IsGramUnitary.exists_diagonal_sphere_of_conjTranspose_mul_self`, `Matrix.isGramUnitary_conj_unitary`, `Matrix.frobenius_norm_conj_sub_svd_le_of_isGramUnitary`, `Matrix.isLeast_frobenius_norm_conj_sub_svd_of_isGramUnitary`, `Matrix.exists_isGramUnitary_isLeast_frobenius_norm_conj_sub`.
- **Concrete `Fin 2` witnesses**: `Matrix.exists_isFrobeniusLeastSquares_fin_two`, `Matrix.exists_not_isFrobeniusLeastSquares_fin_two`, `Matrix.exists_isRightFrobeniusLeastSquares_fin_two`, `Matrix.exists_not_isRightFrobeniusLeastSquares_fin_two`, `Matrix.exists_isGramUnitary_fin_two`, `Matrix.exists_not_isGramUnitary_fin_two`, `Matrix.exists_unitary_procrustes_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Left and right Frobenius matrix least-squares solution predicates and G-unitary matrix predicate. (3 declarations; Schönemann 1966; Golub & Van Loan 2013)
- *theorem, exact match* — Normal-equation characterizations of left/right/weighted Frobenius least squares, von Neumann trace bound, and Schönemann's SVD solution of the unitary and G-unitary Procrustes problems. (6 declarations; Schönemann 1966; Golub & Van Loan 2013)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Schönemann 1966](https://doi.org/10.1007/bf02289451), *A Generalized Solution of the Orthogonal Procrustes Problem*


### One-Step Block-Gradient Double Ritz Convergence

`PaperLib.NumericalAnalysis.LinearAlgebra.Uzawa.BlockGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Uzawa/BlockGradient.lean) · 17 public theorems · 2 definitions · 920 lines

Flags: 1 formalization caveat

Convergence analysis for the coupled one-step block-gradient Double Ritz iteration solving minimal-residual mixed saddle-point systems in real Hilbert spaces:

1. **Resolvent decay criterion on real Hilbert spaces**: a bounded operator `T : E →L[ℝ] E` whose complexification `T.complexifyL2` has invertible resolvent `lam • 1 - T.complexifyL2` for every `1 ≤ ‖lam‖` obeys exponential power decay `‖T ^ k‖ ≤ C * η ^ k` for some `C > 0` and `η ∈ (0, 1)`, hence `‖T ^ k‖ → 0` and `(T ^ k) x → 0` for every `x : E`.
2. **Coupled block-gradient operator and error recurrence**: `uzawaBlockOp b α ω τ` on `WithLp 2 (V × U)` with `τTilde := τ * ω / (1 + ω)` governs the coupled error pairs `WithLp.toLp 2 (r k - rStar, u (k + 1) - uStar) = (b.uzawaBlockOp α ω τ ^ k) e₀`.
3. **Spectral localization and Aitken–Schur unit criterion**: the complexified normal Gram operator `b.uzawaGram.complexifyL2` has real quadratic form valued in `[m ^ 2, M ^ 2]` on unit vectors under `b.IsInfSupBounded m M`, making `b.uzawaGram.complexifyL2 - μ • 1` invertible off `Complex.ofReal '' Set.Icc (m ^ 2) (M ^ 2)`. Conjugating `(b.uzawaBlockOp α ω τ).complexifyL2` by `complexificationProdEquiv V U`, the Aitken lower-right Schur complement reduces invertibility of `lam • 1 - (b.uzawaBlockOp α ω τ).complexifyL2` for `1 ≤ ‖lam‖` to a quadratic Jury / Schur–Cohn check.
4. **Global geometric convergence and realizability witnesses**: `exists_norm_pow_le_uzawaBlockOp`, `tendsto_of_blockGradientUzawa`, recurrence realizability `exists_blockGradientUzawa_seq`, and a concrete `[Nontrivial]` witness using `diagInfSupWitness`.

**Main definitions**

- `PaperLib.ContinuousLinearMap.uzawaBlockOp`, `PaperLib.ContinuousLinearMap.complexificationProdEquiv`.

**Main results**

- `PaperLib.ContinuousLinearMap.exists_norm_pow_le_of_isUnit_sub_complexifyL2`, `PaperLib.ContinuousLinearMap.tendsto_opNorm_pow_zero_of_isUnit_sub_complexifyL2`, `PaperLib.ContinuousLinearMap.tendsto_pow_apply_zero_of_isUnit_sub_complexifyL2`.
- `PaperLib.ContinuousLinearMap.uzawaBlockOp_def`, `PaperLib.ContinuousLinearMap.uzawaBlockOp_apply`, `PaperLib.ContinuousLinearMap.uzawaBlockOp_error_step`, `PaperLib.ContinuousLinearMap.uzawaBlockOp_pow_error`.
- `PaperLib.ContinuousLinearMap.re_inner_uzawaGram_complexifyL2`, `PaperLib.ContinuousLinearMap.im_inner_uzawaGram_complexifyL2`, `PaperLib.ContinuousLinearMap.isUnit_uzawaGram_complexifyL2_sub_smul`, `PaperLib.ContinuousLinearMap.complexificationProdEquiv_apply`, `PaperLib.ContinuousLinearMap.complexificationProdEquiv_symm_apply`, `PaperLib.ContinuousLinearMap.conjStarAlgEquiv_complexificationProdEquiv_complexifyL2_blockOp`, `PaperLib.ContinuousLinearMap.isUnit_sub_uzawaBlockOp_complexifyL2`.
- `PaperLib.ContinuousLinearMap.exists_norm_pow_le_uzawaBlockOp`, `PaperLib.ContinuousLinearMap.tendsto_of_blockGradientUzawa`, `PaperLib.ContinuousLinearMap.exists_blockGradientUzawa_seq`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Elman & Golub 1994](https://doi.org/10.1137/0731085), *Inexact and Preconditioned Uzawa Algorithms for Saddle Point Problems*; [Bramble, Pasciak & Vassilev 1997](https://doi.org/10.1137/s0036142994273343), *Analysis of the Inexact Uzawa Algorithm for Saddle Point Problems*; Rudin 1991, *Functional Analysis*


### Uzawa Operators, Mixed Residual Saddle-Point Systems, and Double Ritz Energies

`PaperLib.NumericalAnalysis.LinearAlgebra.Uzawa.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Uzawa/Defs.lean) · 71 public theorems · 9 definitions · 848 lines

Foundational Hilbert-space theory for minimal-residual mixed saddle-point systems and their Double Ritz variational reformulations:

1. **Riesz-transported Uzawa operators**: the forward operator `uzawaForward`, its Hilbert-space adjoint `uzawaAdjoint` (characterized via `b.flip`), and the self-adjoint positive-definite normal Gram operator `uzawaGram`.
2. **Two-sided bilinear bounds, energies, and saddle-point predicate**: `IsInfSupBounded`, `minResEnergy`, `IsMixedResidualSaddlePoint`, `residualRitzEnergy`, and `primalRitzEnergy` with unfolding, `@[simp, grind =]`, projection, and norm/inner-product APIs.
3. **Existence, uniqueness, and Double Ritz equivalence**: minimal-residual variational equivalence and unique solvability (reusing `MinimalResidual` and `SaddlePoint.Basic`), vanishing of the residual multiplier under `IsAdjointNondegenerate`, and global quadratic characterizations of the residual and primal Ritz minimizers.

**Main definitions**

- `PaperLib.ContinuousLinearMap.IsInfSupBounded`, `PaperLib.ContinuousLinearMap.minResEnergy`, `PaperLib.ContinuousLinearMap.residualRitzEnergy`, `PaperLib.ContinuousLinearMap.IsMixedResidualSaddlePoint`, `PaperLib.ContinuousLinearMap.uzawaForward`, `PaperLib.ContinuousLinearMap.primalRitzEnergy`, `PaperLib.ContinuousLinearMap.uzawaAdjoint`, `PaperLib.ContinuousLinearMap.uzawaGram`, `PaperLib.ContinuousLinearMap.diagInfSupWitness`.

**Main results**

- `PaperLib.ContinuousLinearMap.uzawaAdjoint_eq_toDual_symm_flip`, `PaperLib.ContinuousLinearMap.isSelfAdjoint_uzawaGram`.
- `PaperLib.ContinuousLinearMap.isMixedResidualSaddlePoint_iff_isMin_minResEnergy`, `PaperLib.ContinuousLinearMap.existsUnique_isMixedResidualSaddlePoint`, `PaperLib.ContinuousLinearMap.isMixedResidualSaddlePoint_fst_eq_zero_of_isAdjointNondegenerate`, `PaperLib.ContinuousLinearMap.residualRitzEnergy_isMin_iff`, `PaperLib.ContinuousLinearMap.residualRitzEnergy_isMin_iff_eq`, `PaperLib.ContinuousLinearMap.existsUnique_min_residualRitzEnergy`, `PaperLib.ContinuousLinearMap.primalRitzEnergy_isMin_iff`, `PaperLib.ContinuousLinearMap.primalRitzEnergy_isMin_iff_eq`, `PaperLib.ContinuousLinearMap.existsUnique_min_primalRitzEnergy`.
- `PaperLib.ContinuousLinearMap.diagInfSupWitness_isInfSupBounded`, `PaperLib.ContinuousLinearMap.diagInfSupWitness_isAdjointNondegenerate`, `PaperLib.ContinuousLinearMap.not_isInfSupBounded_degenerateInfSupWitness`, `PaperLib.ContinuousLinearMap.exists_isMixedResidualSaddlePoint_fst_ne_zero`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; Rudin 1991, *Functional Analysis*; [Bramble, Pasciak & Vassilev 1997](https://doi.org/10.1137/s0036142994273343), *Analysis of the Inexact Uzawa Algorithm for Saddle Point Problems*; [Elman & Golub 1994](https://doi.org/10.1137/0731085), *Inexact and Preconditioned Uzawa Algorithms for Saddle Point Problems*


### Exact Uzawa Iteration and Convergence

`PaperLib.NumericalAnalysis.LinearAlgebra.Uzawa.Exact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Uzawa/Exact.lean) · 42 public theorems · 4 definitions · 736 lines

Operator, variational, and Double Ritz formulations of the exact Uzawa iteration in real Hilbert spaces together with global geometric convergence under two-sided inf–sup and continuity bounds:

1. **Exact Uzawa operators and iteration**: `exactUzawaResidual`, `exactUzawaPrimal`, `exactUzawaStep`, and `exactUzawaSeq` with `_def`, `@[simp, grind =] *_apply`, variational characterizations, Double Ritz minimization equivalences, and the fixed-point equivalence with `IsMixedResidualSaddlePoint`.
2. **Exact Uzawa convergence**: stepwise energy identity and inequality, contraction constant bounds on `0 < τ < 2 / M ^ 2`, geometric error decay (`norm_sub_le_of_exactUzawa`, `norm_residual_sub_le_of_exactUzawa`), and convergence in `U` and `V` (`tendsto_of_exactUzawa`, `tendsto_exactUzawaSeq`, `existsUnique_limit_exactUzawaSeq`).

**Main definitions**

- `PaperLib.ContinuousLinearMap.exactUzawaResidual`, `PaperLib.ContinuousLinearMap.exactUzawaPrimal`, `PaperLib.ContinuousLinearMap.exactUzawaStep`, `PaperLib.ContinuousLinearMap.exactUzawaSeq`.

**Main results**

- `PaperLib.ContinuousLinearMap.exactUzawaResidual_iff_variational`, `PaperLib.ContinuousLinearMap.exactUzawaPrimal_iff_variational`, `PaperLib.ContinuousLinearMap.exactUzawaStep_iff_variational`, `PaperLib.ContinuousLinearMap.exactUzawaResidual_iff_isMin_residualRitzEnergy`, `PaperLib.ContinuousLinearMap.exactUzawaPrimal_iff_isMin_primalRitzEnergy`, `PaperLib.ContinuousLinearMap.exactUzawaStep_iff_isMin_doubleRitz`, `PaperLib.ContinuousLinearMap.isMixedResidualSaddlePoint_iff_exactUzawa`, `PaperLib.ContinuousLinearMap.isMixedResidualSaddlePoint_iff_exactUzawaStep`.
- `PaperLib.ContinuousLinearMap.norm_exactUzawaPrimal_sub_sq_eq`, `PaperLib.ContinuousLinearMap.norm_exactUzawaPrimal_sub_sq_le`, `PaperLib.ContinuousLinearMap.two_mul_sub_sq_mul_sq_pos`, `PaperLib.ContinuousLinearMap.exactUzawa_contractionSq_bounds`, `PaperLib.ContinuousLinearMap.exactUzawa_contraction_bounds`, `PaperLib.ContinuousLinearMap.norm_sub_sq_le_of_exactUzawa_step`, `PaperLib.ContinuousLinearMap.norm_sub_sq_le_contraction_of_exactUzawa_step`, `PaperLib.ContinuousLinearMap.norm_sub_sq_le_of_exactUzawa`, `PaperLib.ContinuousLinearMap.norm_sub_le_of_exactUzawa`, `PaperLib.ContinuousLinearMap.norm_residual_sub_le_of_exactUzawa`, `PaperLib.ContinuousLinearMap.tendsto_of_exactUzawa`, `PaperLib.ContinuousLinearMap.norm_exactUzawaSeq_sub_le`, `PaperLib.ContinuousLinearMap.norm_exactUzawaResidual_sub_le`, `PaperLib.ContinuousLinearMap.tendsto_exactUzawaSeq`, `PaperLib.ContinuousLinearMap.existsUnique_limit_exactUzawaSeq`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Bramble, Pasciak & Vassilev 1997](https://doi.org/10.1137/s0036142994273343), *Analysis of the Inexact Uzawa Algorithm for Saddle Point Problems*; [Elman & Golub 1994](https://doi.org/10.1137/0731085), *Inexact and Preconditioned Uzawa Algorithms for Saddle Point Problems*


### Doubly-Inexact Uzawa Iteration and Operator-Norm Contraction

`PaperLib.NumericalAnalysis.LinearAlgebra.Uzawa.Inexact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Uzawa/Inexact.lean) · 16 public theorems · 1 definitions · 567 lines

Convergence and spectral contraction analysis for the doubly-inexact Uzawa method on real Hilbert spaces:

1. **Uzawa error operator**: `ContinuousLinearMap.uzawaErrorOp b τ = id - τ • b.uzawaGram`, with unfolding, `@[simp, grind =]` evaluation, adjoint invariance, and self-adjointness.
2. **Operator-norm contraction bound**: sharp quadratic-form and operator-norm estimate `‖b.uzawaErrorOp τ‖ ≤ max |1 - τ * m ^ 2| |1 - τ * M ^ 2|` via polarization and the parallelogram law, together with the contraction step-size equivalence `max |1 - τ * m ^ 2| |1 - τ * M ^ 2| < 1 ↔ 0 < τ ∧ τ < 2 / M ^ 2`.
3. **Doubly-inexact Uzawa convergence**: one-step error recurrence, geometric error decay, and primal-residual convergence under controlled relative tolerances on both Riesz inversions, including step-size and `rStar = 0` / `IsAdjointNondegenerate` specializations.
4. **Domain-authentic non-vacuity and sharpness witnesses**: concrete doubly-inexact iteration on `diagInfSupWitness` (`EuclideanSpace ℝ (Fin 2)` with `m = 1 < 2 = M`, `τ = 2 / 5`, `δ = ε = 1 / 10`) and boundary step-size sharpness at `τ = 2 / M ^ 2`.

**Main definitions**

- `PaperLib.ContinuousLinearMap.uzawaErrorOp`.

**Main results**

- `PaperLib.ContinuousLinearMap.uzawaErrorOp_def`, `PaperLib.ContinuousLinearMap.uzawaErrorOp_apply`, `PaperLib.ContinuousLinearMap.inner_uzawaErrorOp_comm`, `PaperLib.ContinuousLinearMap.adjoint_uzawaErrorOp`, `PaperLib.ContinuousLinearMap.isSelfAdjoint_uzawaErrorOp`.
- `PaperLib.ContinuousLinearMap.abs_inner_uzawaErrorOp_le`, `PaperLib.ContinuousLinearMap.norm_uzawaErrorOp_le`, `PaperLib.ContinuousLinearMap.max_abs_one_sub_lt_one_iff`.
- `PaperLib.ContinuousLinearMap.norm_sub_le_of_inexactUzawa_step`, `PaperLib.ContinuousLinearMap.norm_sub_le_of_inexactUzawa`, `PaperLib.ContinuousLinearMap.tendsto_of_inexactUzawa`, `PaperLib.ContinuousLinearMap.tendsto_of_inexactUzawa_of_stepSize`, `PaperLib.ContinuousLinearMap.tendsto_of_inexactUzawa_of_residual_eq_zero`, `PaperLib.ContinuousLinearMap.tendsto_of_inexactUzawa_of_isAdjointNondegenerate`.
- `PaperLib.ContinuousLinearMap.exists_inexactUzawa_diagInfSupWitness`, `PaperLib.ContinuousLinearMap.not_max_abs_one_sub_lt_one_at_two_div_sq`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Bramble, Pasciak & Vassilev 1997](https://doi.org/10.1137/s0036142994273343), *Analysis of the Inexact Uzawa Algorithm for Saddle Point Problems*; [Elman & Golub 1994](https://doi.org/10.1137/0731085), *Inexact and Preconditioned Uzawa Algorithms for Saddle Point Problems*


### Uzawa and Double Ritz Non-Vacuity and Sharpness Witnesses

`PaperLib.NumericalAnalysis.LinearAlgebra.Uzawa.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Uzawa/Witnesses.lean) · 19 public theorems · 2 definitions · 762 lines

Domain-authentic positive and negative witnesses for minimal-residual mixed saddle-point systems and the exact, doubly-inexact, and one-step block-gradient Double Ritz iterative methods:

1. **Coupled non-symmetric Petrov–Galerkin witness**: `coupledInfSupWitness` on `EuclideanSpace ℝ (Fin 2)` given by `(x, y) ↦ x 0 * y 0 + x 0 * y 1 + 2 * (x 1 * y 1)`, with explicit asymmetry (`coupledInfSupWitness_not_symm`), two-sided bounds `m = 1 / 2 < 3 = M` (`coupledInfSupWitness_isInfSupBounded`), adjoint nondegeneracy (`coupledInfSupWitness_isAdjointNondegenerate`), and joint non-vacuity convergence theorems showing `exactUzawaSeq`, `inexactUzawa`, and `blockGradientUzawa` converge to a nonzero solution `uStar`.
2. **Non-surjective mixed-residual witness (`rStar ≠ 0`)**: `nonSurjectiveInfSupWitness` on `U = ℝ`, `V = EuclideanSpace ℝ (Fin 2)` given by `(u, v) ↦ u * v 0` with `ℓ v = v 1` (pairing with `exists_isMixedResidualSaddlePoint_fst_ne_zero`), positive convergence of exact Uzawa and one-step block-gradient Double Ritz to `(rStar, uStar) = (e₁, 0)` with `rStar ≠ 0`, and the sharp negative witness `exists_not_tendsto_inexactUzawa_of_unshifted_residual_bound` showing that replacing `‖rExact k - rStar‖` by `‖rExact k‖` in doubly-inexact Uzawa fails when `rStar ≠ 0` (`uApprox k = 1 / 8 ≠ 0` for `k ≥ 1` despite `‖b.uzawaErrorOp 1‖ = 0` and `δ + ε * (1 + δ) = 9 / 16 < 1`).
3. **Boundary step-size sharpness witness at `τ = 2 / M ^ 2`**: on `diagInfSupWitness` (`m = 1`, `M = 2`, `τ = 2 / M ^ 2 = 1 / 2`, `ℓ = 0`, `u₀ = e₁`), closed-form oscillation `diagInfSupWitness.exactUzawaSeq 0 (1 / 2) e₁ k = ((-1 : ℝ) ^ k) • e₁`, constant unit error norm `1`, and non-convergence `¬ Filter.Tendsto ... (nhds 0)`.

**Main definitions**

- `PaperLib.ContinuousLinearMap.coupledInfSupWitness`, `PaperLib.ContinuousLinearMap.nonSurjectiveInfSupWitness`.

**Main results**

- `PaperLib.ContinuousLinearMap.coupledInfSupWitness_def`, `PaperLib.ContinuousLinearMap.coupledInfSupWitness_apply`, `PaperLib.ContinuousLinearMap.coupledInfSupWitness_not_symm`, `PaperLib.ContinuousLinearMap.coupledInfSupWitness_isInfSupBounded`, `PaperLib.ContinuousLinearMap.coupledInfSupWitness_isAdjointNondegenerate`, `PaperLib.ContinuousLinearMap.exactUzawa_coupledInfSupWitness_conv`, `PaperLib.ContinuousLinearMap.exists_inexactUzawa_coupledInfSupWitness`, `PaperLib.ContinuousLinearMap.exists_blockGradientUzawa_coupledInfSupWitness`, `PaperLib.ContinuousLinearMap.exists_coupledInfSupWitness_joint_conv`.
- `PaperLib.ContinuousLinearMap.nonSurjectiveInfSupWitness_def`, `PaperLib.ContinuousLinearMap.nonSurjectiveInfSupWitness_apply`, `PaperLib.ContinuousLinearMap.nonSurjectiveInfSupWitness_isInfSupBounded`, `PaperLib.ContinuousLinearMap.nonSurjectiveInfSupWitness_not_isAdjointNondegenerate`, `PaperLib.ContinuousLinearMap.exactUzawa_nonSurjectiveInfSupWitness_conv`, `PaperLib.ContinuousLinearMap.exists_blockGradientUzawa_nonSurjectiveInfSupWitness`, `PaperLib.ContinuousLinearMap.exists_not_tendsto_inexactUzawa_of_unshifted_residual_bound`.
- `PaperLib.ContinuousLinearMap.diagInfSupWitness_exactUzawaSeq_two_div_sq`, `PaperLib.ContinuousLinearMap.norm_diagInfSupWitness_exactUzawaSeq_two_div_sq_sub_zero`, `PaperLib.ContinuousLinearMap.not_tendsto_diagInfSupWitness_exactUzawaSeq_two_div_sq`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Bramble, Pasciak & Vassilev 1997](https://doi.org/10.1137/s0036142994273343), *Analysis of the Inexact Uzawa Algorithm for Saddle Point Problems*; [Elman & Golub 1994](https://doi.org/10.1137/0731085), *Inexact and Preconditioned Uzawa Algorithms for Saddle Point Problems*


### Weighted Minimum Energy, Sensitivity Bounds, and Rank-1 Schur Augmentation

`PaperLib.NumericalAnalysis.LinearAlgebra.WeightedEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/WeightedEnergy.lean) · 33 public theorems · 4 definitions · 775 lines

Flags: 1 formalization caveat

This module develops the weighted quadratic minimum energy functional `weightedMinEnergy A b r = sInf {∑ i, r i * x i ^ 2 | A *ᵥ x = b}` over finite-dimensional real linear systems `A *ᵥ x = b`, its characterization via `Matrix.weightedMinNormSolPinv`, monotonicity and scaling inequalities, an explicit sensitivity lower bound for weight changes (Christiano et al. 2011), and the exact rank-1 Schur-complement reduction for an augmented constraint system `appendRow A g *ᵥ Δ = Sum.elim (0 : m → ℝ) (fun _ ↦ τ)`.

**Main declarations**

- **Weighted minimum energy**: `Matrix.weightedMinEnergy`, `Matrix.weightedMinEnergy_def`, `Matrix.weightedMinEnergy_nonneg`, `Matrix.weightedMinEnergy_le_of_mulVec_eq`, `Matrix.weightedMinEnergy_zero_weights`, `Matrix.weightedMinEnergy_zero_rhs`, `Matrix.weightedMinEnergy_eq_weightedMinNormSolPinv`, `Matrix.weightedMinEnergy_mono`, `Matrix.weightedMinEnergy_smul`, `Matrix.weightedMinEnergy_add_smul_ge`.
- **Energy-increase lower bound**: `Matrix.weightedMinEnergy_sub_ge`.
- **Rank-1 Schur-complement reduction**: `Matrix.appendRow`, `Matrix.appendRow_def`, `Matrix.appendRow_inl`, `Matrix.appendRow_inr`, `Matrix.appendRow_mulVec`, `Matrix.appendRow_mulVec_iff`, `Matrix.schurAugmentedDir`, `Matrix.schurAugmentedDir_def`, `Matrix.schurAugmentedDir_apply`, `Matrix.schurAugmentedDir_eq_mul`, `Matrix.schurAugmentedDir_zero`, `Matrix.schurAugmentedDir_add`, `Matrix.schurAugmentedDir_smul`, `Matrix.schurAugmentedDenom`, `Matrix.schurAugmentedDenom_def`, `Matrix.mulVec_schurAugmentedDir_eq_zero`, `Matrix.schurAugmentedDenom_eq_sum`, `Matrix.schurAugmentedDenom_nonneg`, `Matrix.schurAugmentedDenom_eq_zero_iff`, `Matrix.exists_mulVec_appendRow_iff`, `Matrix.isLeast_schurAugmentedDir`, `Matrix.weightedMinNormSolPinv_appendRow_eq`, `Matrix.weightedMinEnergy_appendRow_eq`.
- **Concrete `Fin 2` witnesses**: `Matrix.weightedMinEnergy_sub_fin_two_witness`, `Matrix.schurAugmented_feasible_fin_two_witness`, `Matrix.schurAugmented_infeasible_fin_two_witness`.

**Literature-linked results**

- *theorem, exact match* — Weighted quadratic minimum electrical energy functional and rank-one row-augmentation Schur direction and denominator. (4 declarations; Christiano, Kelner, Mądry et al. 2011; Björck 1996)
- *theorem, exact match* — Pseudoinverse identification and monotonicity of weighted minimum energy, Christiano-Kelner-Mądry-Spielman-Teng weight-sensitivity lower bound, and exact rank-1 Schur row-augmentation update. (6 declarations; Christiano, Kelner, Mądry et al. 2011; Björck 1996)

**Sources**: [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Christiano, Kelner, Mądry et al. 2011](https://doi.org/10.1145/1993636.1993674), *Electrical flows, laplacian systems, and faster approximation of maximum flow in undirected graphs*


### Small-Ball Upper Bound for Weighted Sums of Independent Exponential Variables

`PaperLib.NumericalAnalysis.LinearAlgebra.WeightedExpBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/WeightedExpBound.lean) · 11 public theorems · 0 definitions · 1,068 lines

Under standard Lean axioms, this module proves the Székely–Bakirov small-ball probability bound for convex combinations of independent unit-rate exponential random variables `E_i ~ Exp(1)`: for every finite family `(E_i)_{i ∈ ι}` of mutually independent unit-rate exponential variables, nonnegative weights `w_i ≥ 0` summing to `1`, and threshold `0 < α ≤ 1 / 2`,

**Main declarations**

- `ProbabilityTheory.measureReal_sum_weighted_exp_le`, `ProbabilityTheory.measureReal_sum_weighted_exp_lt_le`, `ProbabilityTheory.iIndepFun.measureReal_sum_weighted_exp_le`, `ProbabilityTheory.iIndepFun.measureReal_sum_weighted_exp_lt_le`, `ProbabilityTheory.measureReal_sum_weighted_exp_le_self`, `ProbabilityTheory.measureReal_sum_weighted_exp_lt_le_self`, `ProbabilityTheory.iIndepFun.measureReal_sum_weighted_exp_le_self`, `ProbabilityTheory.iIndepFun.measureReal_sum_weighted_exp_lt_le_self`, `ProbabilityTheory.measureReal_weighted_exp_fin_one_eq`, `ProbabilityTheory.measureReal_weighted_exp_fin_two_uniform_lt`, `ProbabilityTheory.exists_weighted_exp_fin_two_uniform_gt_one_sub_exp`.

**Literature-linked results**

- *theorem, exact match* — Székely-Bakirov small-ball upper bound P(∑ w_i E_i ≤ α) ≤ 1 - e^{-α} for convex combinations of independent unit-rate exponential random variables on 0 &lt; α ≤ 1/2. (5 declarations; Székely & Bakirov 2003)

**Sources**: Rudin 1991, *Functional Analysis*; [Székely & Bakirov 2003](https://doi.org/10.1007/s00440-003-0262-6), *Extremal probabilities for Gaussian quadratic forms*


### Convolution Densities and Unimodality of Weighted Exponential Sums

`PaperLib.NumericalAnalysis.LinearAlgebra.WeightedExpConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/WeightedExpConvolution.lean) · 18 public theorems · 3 definitions · 805 lines

Flags: 3 formalization caveats

This module develops the one-dimensional convolution density calculus for positive weighted sums `∑ i, w i * E i` of independent unit-rate exponential random variables:

1. **Recursive convolution density `ProbabilityTheory.weightedExpPDF` and its `C¹` derivative**: the explicit smooth kernel recursion `ProbabilityTheory.expConvStep`, strict positivity on `(0, ∞)`, vanishing at `0` for `2 ≤ ws.length`, the derivative formula `ProbabilityTheory.hasDerivAt_weightedExpPDF`, and the ODE identity `p + w * p' = p_tail`.
2. **Distributional law, permutation invariance, and unimodality**: identification of the law of `∑ i, ws[i] * x i` under `Measure.pi (fun _ ↦ expMeasure 1)` with the `withDensity` measure of `weightedExpPDF ws`, permutation invariance of `weightedExpPDF` and `weightedExpPDFDeriv` on `[0, ∞)`, and weak unimodality (`weightedExpPDFDeriv` changes sign at most once from `≥ 0` to `≤ 0` on `(0, ∞)`).

**Main declarations**

- `ProbabilityTheory.expConvStep`, `ProbabilityTheory.weightedExpPDF`, `ProbabilityTheory.weightedExpPDFDeriv`.
- `ProbabilityTheory.continuous_weightedExpPDF`, `ProbabilityTheory.continuous_weightedExpPDFDeriv`, `ProbabilityTheory.weightedExpPDF_nonneg`, `ProbabilityTheory.weightedExpPDF_pos`, `ProbabilityTheory.weightedExpPDF_zero_of_two_le`, `ProbabilityTheory.hasDerivAt_weightedExpPDF`, `ProbabilityTheory.weightedExpPDF_add_mul_deriv`.
- `ProbabilityTheory.hasLaw_sum_weighted_exp_withDensity`, `ProbabilityTheory.weightedExpPDF_perm`, `ProbabilityTheory.weightedExpPDFDeriv_perm`, `ProbabilityTheory.weightedExpPDF_unimodal`.

**Literature-linked results**

- *theorem, exact match* — Recursive exponential convolution operator, explicit probability density function of weighted exponential sums, and its C¹ derivative. (3 declarations; Székely & Bakirov 2003)
- *theorem, exact match* — Continuity, strict positivity on (0, ∞), C¹ differentiability, distributional density identification, permutation invariance, and unimodality of weighted exponential convolution densities. (6 declarations; Székely & Bakirov 2003)

**Sources**: Rudin 1991, *Functional Analysis*; [Székely & Bakirov 2003](https://doi.org/10.1007/s00440-003-0262-6), *Extremal probabilities for Gaussian quadratic forms*


### Integral Representations and Continuity of Weighted Exponential Sums

`PaperLib.NumericalAnalysis.LinearAlgebra.WeightedExpIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/WeightedExpIntegral.lean) · 10 public theorems · 0 definitions · 731 lines

This module develops continuity on the probability simplex and recursive integral identities for the cumulative distribution function `w ↦ P(∑ i, w i * E_i ≤ α)` of weighted sums of independent unit-rate exponential random variables:

1. **Hyperplane nullness and simplex attainment**: nondegenerate weighted exponential sums assign zero probability to any hyperplane, yielding `ProbabilityTheory.continuousOn_measureReal_sum_weighted_exp_le` by dominated convergence and maximizer attainment `ProbabilityTheory.exists_isMaxOn_sum_weighted_exp_le`.
2. **Convolution integrals and two-weight closed forms**: one-step and two-step conditioning identities (`ProbabilityTheory.measureReal_sum_list_eq_add_conv`, `ProbabilityTheory.measureReal_sum_list_eq_split_head`, `ProbabilityTheory.measureReal_sum_list_eq_double_integral`, `ProbabilityTheory.measureReal_sum_list_eq_conv_two`), coordinate permutation invariance (`ProbabilityTheory.measureReal_sum_weighted_exp_comp_equiv`), and exact two-weight CDFs (`ProbabilityTheory.measureReal_two_exp_eq_self`, `ProbabilityTheory.measureReal_two_exp_eq_of_lt`).

**Main declarations**

- `ProbabilityTheory.measure_sum_weighted_exp_eq_zero`, `ProbabilityTheory.continuousOn_measureReal_sum_weighted_exp_le`, `ProbabilityTheory.exists_isMaxOn_sum_weighted_exp_le`, `ProbabilityTheory.measureReal_sum_list_eq_add_conv`, `ProbabilityTheory.measureReal_sum_list_eq_double_integral`, `ProbabilityTheory.measureReal_sum_list_eq_split_head`, `ProbabilityTheory.measureReal_two_exp_eq_self`, `ProbabilityTheory.measureReal_two_exp_eq_of_lt`, `ProbabilityTheory.measureReal_sum_weighted_exp_comp_equiv`, `ProbabilityTheory.measureReal_sum_list_eq_conv_two`.

**Literature-linked results**

- *theorem, exact match* — Hyperplane nullness, continuity and simplex maximum attainment of w ↦ P(∑ w_i E_i ≤ α), and recursive single- and two-weight convolution integral representations. (6 declarations; Székely & Bakirov 2003)

**Sources**: Rudin 1991, *Functional Analysis*; [Székely & Bakirov 2003](https://doi.org/10.1007/s00440-003-0262-6), *Extremal probabilities for Gaussian quadratic forms*


### Variational Structure of Weighted Exponential Small-Ball Probabilities

`PaperLib.NumericalAnalysis.LinearAlgebra.WeightedExpVariational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/WeightedExpVariational.lean) · 4 public theorems · 4 definitions · 1,386 lines

This module establishes the variational derivative characterization and two-value maximizer structure theorem for the cumulative distribution function `w ↦ P(∑ i, w i * E_i ≤ α)` on the standard probability simplex:

1. **Variational kernel and root bound**: computing the partial derivatives of the two-weight double integral representation `twoWeightK` along `w_i ↦ w_i + t, w_j ↦ w_j - t`, equating the directional derivatives to differences of the one-weight kernel `expKernelPhi`, and showing by Rolle's theorem and unimodality (`ProbabilityTheory.weightedExpPDF_unimodal`) that `expKernelPhi` attains any constant at most twice on `(0, ∞)`.
2. **Splitting inequality and two-value maximizer theorem**: proving the pointwise two-weight splitting strict inequality `p_2(b + ε, b - ε; t) > p_2(b, b; t)` for `t < 3(b - ε)` via three applications of the mean value theorem, ruling out repeated largest weights, and concluding `ProbabilityTheory.exists_two_val_maximizer_weighted_exp`.

**Main declarations**

- `ProbabilityTheory.expKernelPhi`, `ProbabilityTheory.expKernelPhi_def`, `ProbabilityTheory.expKernelPhi_eq_of_isMaxOn`, `ProbabilityTheory.expKernelPhi_at_most_two_roots`, `ProbabilityTheory.exists_two_val_maximizer_weighted_exp`.

**Literature-linked results**

- *theorem, exact match* — Variational derivative kernel arising from two-weight perturbations along the probability simplex. (1 declaration; Székely & Bakirov 2003)
- *theorem, exact match* — At-most-two-roots oscillation bound for the variational kernel, first-order optimality condition on the simplex, and Székely-Bakirov two-value maximizer structure theorem. (3 declarations; Székely & Bakirov 2003)

**Sources**: Rudin 1991, *Functional Analysis*; [Székely & Bakirov 2003](https://doi.org/10.1007/s00440-003-0262-6), *Extremal probabilities for Gaussian quadratic forms*


### Weighted Minimum-Norm Solves, Gram Pseudoinverses, and KKT Saddle-Point Systems

`PaperLib.NumericalAnalysis.LinearAlgebra.WeightedMinNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/WeightedMinNorm.lean) · 35 public theorems · 2 definitions · 747 lines

This module develops Moore–Penrose pseudoinverse identities for Gram and block-zero matrices, weighted minimum-norm constrained linear solves `(W * Cᵀ * (C * W * Cᵀ)⁻¹) *ᵥ d` and `(W * Cᵀ * (C * W * Cᵀ).pinv) *ᵥ d` for symmetric positive-definite weights `W > 0`, Pythagorean variational optimality over feasible affine subspaces `{p | C *ᵥ p = d}`, and the exact `2 × 2` block KKT saddle-point characterization.

**Main declarations**

- **Gram & block-zero pseudoinverse identities**: `Matrix.conjTranspose_mul_self_mul_pinv_mul_conjTranspose`, `Matrix.transpose_mul_self_mul_pinv_mul_transpose`, `Matrix.pinv_conjTranspose_mul_self_mul_conjTranspose`, `Matrix.pinv_transpose_mul_self_mul_transpose`, `Matrix.mul_pinv_conjTranspose_mul_self_mul_conjTranspose`, `Matrix.mul_pinv_conjTranspose_mul_self_mul_conjTranspose_eq_one`, `Matrix.mul_pinv_transpose_mul_self_mul_transpose`, `Matrix.mul_pinv_transpose_mul_self_mul_transpose_eq_one`, `Matrix.pinv_fromBlocks_zero`, `Matrix.mul_mul_pinv_mul_mulVec_of_mem_range`, `Matrix.mul_transpose_mul_pinv_mul_mulVec_eq_self_of_mulVec_injective`.
- **Weighted minimum-norm solves & variational optimality**: `Matrix.weightedMinNormSol`, `Matrix.weightedMinNormSolPinv`, `Matrix.weightedMinNormSolPinv_eq_weightedMinNormSol`, `Matrix.mulVec_weightedMinNormSol`, `Matrix.mulVec_weightedMinNormSolPinv`, `Matrix.weightedNormSq_eq_weightedNormSq_weightedMinNormSolPinv_add`, `Matrix.isLeast_weightedNormSq_weightedMinNormSolPinv`, `Matrix.eq_weightedMinNormSolPinv_iff_weightedNormSq_eq`, `Matrix.isLeast_half_norm_sq_weightedMinNormSolPinv`, `Matrix.eq_weightedMinNormSolPinv_iff_half_norm_sq_eq`.
- **KKT saddle-point equivalence**: `Matrix.isUnit_kktMatrix`, `Matrix.kkt_mulVec_iff`, `Matrix.existsUnique_kkt_mulVec`, `Matrix.kkt_primal_eq_weightedMinNormSol_of_zero`, `Matrix.kkt_primal_eq_weightedMinNormSol_iff`.
- **Concrete `Fin 2` witnesses**: `Matrix.kkt_primal_eq_weightedMinNormSol_fin_two_witness`, `Matrix.kkt_primal_ne_weightedMinNormSol_fin_two_witness`, `Matrix.weightedMinNormSolPinv_rank_deficient_fin_two_witness`.

**Literature-linked results**

- *theorem, exact match* — Weighted minimum-norm constrained linear solvers via exact inverse and Moore-Penrose pseudoinverse of C W Cᵀ. (2 declarations; Björck 1996; Lawson & Hanson 1995)
- *theorem, exact match* — Block-zero pseudoinverse formula, unique Pythagorean variational optimality over affine subspaces {p | C p = d}, and exact equivalence with the primal block of the 2×2 KKT saddle-point system. (7 declarations; Björck 1996; Golub & Van Loan 2013)

**Sources**: [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Lawson & Hanson 1995](https://doi.org/10.1137/1.9781611971217), *Solving Least Squares Problems*


### Orthogonal Range Projectors, Joint Gram Matrices, and Eldén's Weighted Pseudoinverse

`PaperLib.NumericalAnalysis.LinearAlgebra.WeightedPinv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/WeightedPinv.lean) · 47 public theorems · 3 definitions · 582 lines

This module develops orthogonal column-space projectors, joint Gram operators, and Eldén's weighted Moore–Penrose pseudoinverse over star-ordered fields and `RCLike` scalar fields under standard Lean axioms:

1. **Orthogonal column-space projector (`Matrix.rangeProj`)**: algebraic projector identities for `A.rangeProj = A * A.pinv` over star-ordered fields, Hermitian symmetry and positive semidefiniteness, duality `G.nullSpaceProj = 1 - G.rangeProj` for Hermitian `G`, and identification of `A.rangeProj.toEuclideanLin` with the orthogonal projection `(LinearMap.range A.toEuclideanLin).starProjection` along with its Euclidean range and kernel.
2. **Eldén's weighted pseudoinverse (`Matrix.weightedPinv`) and joint Gram matrix (`Matrix.jointGram`)**: closed-form matrix algebra of `K.weightedPinv L = (1 - (L * K.nullSpaceProj).pinv * L) * K.pinv` and `K.jointGram L = Kᴴ * K + Lᴴ * L`, reflexive `{1,2}`- and least-squares `{1,3}`-inverse properties, right-absorption of `(K.jointGram L).rangeProj` by `K` and `L`, joint-Gram null-space orthogonality `K.nullSpaceProj * K.jointGram L * K.weightedPinv L = 0`, Hermitian symmetry of `K.jointGram L * K.weightedPinv L * K`, and the Euclidean subspace identities `ker(Kᴴ K + Lᴴ L) = ker K ⊓ ker L`, `range(Kᴴ K + Lᴴ L) = (ker K ⊓ ker L)ᗮ`, and `range (K.weightedPinv L) ≤ range (K.jointGram L)`.
3. **Concrete `Fin 2` separation witnesses**: explicit `2 × 2` matrices witnessing strict separation `K.weightedPinv L ≠ K.pinv` over any star-ordered field and nonzero `K, L` over `[RCLike 𝕜]` whose joint Gram operator has a nontrivial kernel.

**Main declarations**

- `Matrix.rangeProj`, `Matrix.toEuclideanLin_rangeProj_eq_starProjection_range`, `Matrix.range_toEuclideanLin_rangeProj`, `Matrix.ker_toEuclideanLin_rangeProj`: orthogonal column-space projector `A * A.pinv` and its Euclidean `starProjection`, range, and kernel.
- `Matrix.weightedPinv`, `Matrix.mul_weightedPinv`, `Matrix.mul_weightedPinv_mul_self`, `Matrix.weightedPinv_mul_mul_weightedPinv`, `Matrix.isReflexiveInverse_weightedPinv`, `Matrix.isLeastSquaresInverse_weightedPinv`: Eldén's weighted pseudoinverse and generalized inverse identities.
- `Matrix.jointGram`, `Matrix.mul_rangeProj_jointGram_left`, `Matrix.mul_rangeProj_jointGram_right`, `Matrix.rangeProj_jointGram_mul_weightedPinv`, `Matrix.nullSpaceProj_mul_jointGram_mul_weightedPinv`, `Matrix.isHermitian_jointGram_mul_weightedPinv_mul`, `Matrix.ker_toEuclideanLin_jointGram`, `Matrix.range_toEuclideanLin_jointGram`, `Matrix.range_toEuclideanLin_weightedPinv_le`: joint Gram matrix algebra and Euclidean subspace calculus.
- `Matrix.exists_weightedPinv_ne_pinv_fin_two`, `Matrix.exists_ker_jointGram_ne_bot_fin_two`: concrete `Fin 2` separation and joint-kernel witnesses.

**Literature-linked results**

- *theorem, exact match* — Orthogonal column-space projector A A⁺, Eldén's weighted Moore-Penrose pseudoinverse, and joint Gram matrix. (3 declarations; Eldén 1982; Björck 1996)
- *theorem, exact match* — Projector identities for rangeProj, Eldén's least-squares reflexive inverse identities for weightedPinv, and kernel/range decompositions for the joint Gram operator. (7 declarations; Eldén 1982; Björck 1996)

**Sources**: [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Hansen 1998](https://doi.org/10.1137/1.9780898719697), *Rank-Deficient and Discrete Ill-Posed Problems*; [Eldén 1982](https://doi.org/10.1007/bf01934412), *A weighted pseudoinverse, generalized singular values, and constrained least squares problems*


