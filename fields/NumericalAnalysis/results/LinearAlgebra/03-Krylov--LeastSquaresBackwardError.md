# Linear Algebra — Krylov – LeastSquaresBackwardError

Area `PaperLib.NumericalAnalysis.LinearAlgebra` of DeepMind's PaperLib: 363 modules, 17,073 public theorems, 2,651 definitions. This file is part 3 of 6 (71 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Krylov/Arnoldi` | 68 | Constructive Modified Gram–Schmidt Arnoldi Iteration and Unreduced Hessenberg Eigenvectors |
| `Krylov/ArnoldiProjection` | 25 | Krylov Grade and Minimal-Norm Arnoldi Projections |
| `Krylov/Basic` | 31 | Finite Krylov Subspaces, Residual Polynomials, and Arnoldi Relations |
| `Krylov/BiCGSTAB` | 67 | Hilbert-Space BiCGSTAB Iteration and Preconditioned Krylov Stabilization |
| `Krylov/BiLanczos` | 78 | Non-Symmetric Bi-Lanczos Decompositions, Rectangular Arnoldi, QMR, and BiCGSTAB Stabilization |
| `Krylov/BidiagLanczos` | 49 | Nonsymmetric Bi-Lanczos, Tridiagonal Symmetrization, Coupled QMR, Golub–Kahan, MINRES, and CGS |
| `Krylov/BlockGolubKahan` | 56 | Block Golub–Kahan Bidiagonalization and Local Orthogonality Bounds |
| `Krylov/CappedCG` | 20 | Capped Conjugate Gradient for Indefinite Symmetric Linear Systems |
| `Krylov/ClusteredCG` | 30 | Clustered-Eigenvalue Conjugate Gradients, Matrix Energy Norm, and Low-Rank Termination |
| `Krylov/ConditionBound` | 28 | Euclidean Conjugate Gradient Convergence and Normal-Equations Conditioning |
| `Krylov/ConjugateDirections` | 79 | Power-Weighted Quadratic Conjugate Direction Methods |
| `Krylov/ConjugateGradient` | 21 | Conjugate Gradient Energy Optimality and Chebyshev Convergence |
| `Krylov/ConjugateGradientRate` | 59 | Conjugate Gradient Energy Geometry, Hestenes–Stiefel Recurrence, and Convergence Rate |
| `Krylov/ConjugateResidual` | 43 | Unreduced Conjugate Residual Method, MINRES Equivalence, and LPC Certificates |
| `Krylov/CoupledHessenberg/Basic` | 24 | Coupled Orthogonal Hessenberg Reductions |
| `Krylov/CoupledHessenberg/BlockArnoldi` | 48 | Paige Interleaving, Block-Arnoldi Equivalence, and Krylov Containment |
| `Krylov/CoupledHessenberg/GivensQR` | 16 | Four-Step Signed Givens Elimination and Coupled Block-Hessenberg QR |
| `Krylov/EnergyDecomposition` | 33 | Hestenes–Stiefel Energy Decomposition for Conjugate Gradients and SPD Loewner Inversion |
| `Krylov/FcgConvergence` | 34 | Flexible Conjugate Gradients and Notay Convergence Theory |
| `Krylov/FlexArnoldi` | 29 | Constructive Flexible Arnoldi Iteration and Smoothness in Parameters |
| `Krylov/FlexibleGMRES` | 42 | Flexible Arnoldi Decompositions and Flexible GMRES (FGMRES) |
| `Krylov/GMRES` | 11 | GMRES Minimal Residual Optimality, Bauer--Fike Bounds, and Elman Contraction |
| `Krylov/GeneralizedGolubKahan` | 66 | Generalized Golub–Kahan Bidiagonalization, Hybrid Regularization, and Woodbury Updates |
| `Krylov/GlobalArnoldi` | 83 | Global Arnoldi Decompositions and Modified Gram–Schmidt for Matrix Operators |
| `Krylov/GlobalGMRES` | 29 | Variational Global GMRES, Hessenberg QR Reduction, and Restarted Cycles |
| `Krylov/GolubKahan` | 40 | Golub–Kahan Lower Bidiagonalization and Craig's Method |
| `Krylov/HarmonicRitz` | 48 | Harmonic Ritz Values and Local GMRES Convergence |
| `Krylov/HarmonicRitzNodal` | 60 | Harmonic Ritz Values, GMRES Minimizing Polynomials, and Eigenpair Conditioning |
| `Krylov/Hessenberg` | 74 | Pivoted Hessenberg Decompositions, Pseudoinverse Conditioning, and CMRH |
| `Krylov/HessenbergGivens` | 42 | Hessenberg Givens QR Sweeps and FGMRES Principal-Sine Residual Formulas |
| `Krylov/HestenesStiefel` | 66 | Hestenes–Stiefel Preconditioned Conjugate Gradient Recurrence and Variational Equivalence |
| `Krylov/IncompleteOrthogonalization` | 64 | Incomplete Orthogonalization Method and Saad–Sidje Augmented-Hessenberg $\varphi$-Evaluations |
| `Krylov/InexactGMRES` | 49 | Inexact Arnoldi Decompositions and Adaptive Inexact GMRES |
| `Krylov/InexactGolubKahan` | 76 | Inexact Golub–Kahan Bidiagonalization, Hybrid Krylov Projection, and Relaxation Bounds |
| `Krylov/KanielPaigeSaad` | 6 | Kaniel–Paige–Saad Chebyshev Convergence Theory for Hermitian Lanczos |
| `Krylov/Kantorovich` | 19 | Symmetric Preconditioning Similarity and Perturbed Kantorovich Inequalities |
| `Krylov/LSQR` | 29 | LSQR Least-Squares Krylov Method and Golub--Kahan Equivalence |
| `Krylov/Lanczos` | 76 | Hermitian Three-Term Lanczos Tridiagonalization and Krylov Polynomial Exactness |
| `Krylov/LogIterationBound` | 6 | Logarithmic Iteration Complexity Bounds for Conjugate Gradient and LSQR |
| `Krylov/MINRES` | 58 | Minimal Residual Method (MINRES) for Symmetric Indefinite Operators |
| `Krylov/MetricLanczos` | 44 | Metric-Orthogonal Lanczos Decompositions (`K`-Self-Adjoint and `K`-Positive Definite) |
| `Krylov/MetricLanczosQuadrature` | 9 | Metric Lanczos Krylov Exactness and Gauss--Lanczos Quadrature |
| `Krylov/OperatorGKB` | 59 | Operator Golub–Kahan Bidiagonalization on Finite-Dimensional Real Hilbert Spaces |
| `Krylov/OperatorLSQR` | 22 | Operator Bidiagonal Least Squares and the Paige–Saunders LSQR Recurrence |
| `Krylov/PreconditionedCG` | 14 | Split vs. One-Sided Equivalence and Spectral Termination for Preconditioned Conjugate Gradients |
| `Krylov/PreconditionedGCR` | 73 | Variable-Preconditioned GCR / GMRESR and Economical Upper-Triangular Implementation |
| `Krylov/PrescribedGMRES` | 3 | Prescribed GMRES Convergence and Greenbaum--Pták--Strakoš Realization |
| `Krylov/ProjectedConjugateResidual` | 16 | Projected Conjugate Residual Method and Range-Restricted Chebyshev Convergence |
| `Krylov/RandomizedLanczos` | 59 | Randomized Lanczos Extremal Eigenvalue and Rayleigh-Quotient Estimation |
| `Krylov/RangeRestricted` | 56 | Range-Restricted Krylov Subspaces, Successive QR Shifting, and Spectral Regularization |
| `Krylov/Recycling` | 70 | Krylov Subspace Recycling, GCRO-DR Deflation, and Petrov–Galerkin Harmonic Ritz Pairs |
| `Krylov/RestartedArnoldi` | 54 | Restarted Arnoldi Projection Polynomials, Grade Preservation, and Cluster Limits |
| `Krylov/RestartedGMRES` | 58 | Restarted GMRES($m$), Low-Rank Identity Termination, and Perturbation Contraction |
| `Krylov/ShiftedGMRES` | 69 | Multipreconditioned GMRES for Shifted Linear Systems (MPGMRES-Sh) |
| `Krylov/SingularKrylov` | 16 | Singular Positive Semidefinite Quadratic Subproblems and CG Breakdown Dichotomy |
| `Krylov/Spectral` | 64 | Krylov Grade, Gram Matrix Characterization, and Hermitian Spectral Resolution |
| `Krylov/SpectralTermination` | 18 | Distinct Eigenvalue Counts, Spectral Multiplicities, and Exact CG Termination |
| `Krylov/SymmetricLanczos` | 107 | Symmetric Lanczos Tridiagonalization and Planar Reflections |
| `Krylov/ThreeTermCG` | 52 | Hestenes--Stiefel Conjugate Gradient Algorithm and Krylov Equivalence |
| `Krylov/TruncatedArnoldi` | 27 | Constructive Truncated Arnoldi Iteration (`Arnoldi(t)` / `IOM(t)`) |
| `Krylov/WeightedGMRES` | 51 | Weighted GMRES, Nested Residual Bases, and Block Upper-Triangular Change of Basis |
| `KrylovChebyshev/ChebyshevClusterBounds` | 25 | Shifted Chebyshev Minimax Polynomials and Conjugate Gradient Cluster Bounds |
| `KrylovChebyshev/MINRESElmanGMRES` | 19 | Symmetric Indefinite MINRES and Non-Normal GMRES / Elman Convergence Bounds |
| `LQFactorization` | 51 | Lower-Trapezoidal LQ Factorizations and Equality-Constrained Minimum-Norm Quadratic Steps |
| `Landweber` | 43 | Landweber and Tikhonov-Damped Landweber Iteration for Matrices |
| `LeastSquares` | 48 | Linear Least Squares, Tikhonov Regularization, and Frobenius Low-Rank Approximation |
| `LeastSquaresBackwardError/Basic` | 52 | Variational Theory of Linear Least-Squares Backward Error |
| `LeastSquaresBackwardError/KarlsonWalden` | 22 | Karlson–Waldén Estimators for Linear Least-Squares Backward Error |
| `LeastSquaresBackwardError/SketchedKarlsonWalden` | 6 | Sketched Karlson–Waldén Estimators and Subspace-Embedding Bounds |
| `LeastSquaresBackwardError/Spectral` | 18 | Spectral Theory and Continuity of Linear Least-Squares Binary Backward Error |
| `LeastSquaresBackwardError/Witnesses` | 5 | Concrete `Fin 2` Sharpness Witnesses for Least-Squares Backward Error |

### Constructive Modified Gram–Schmidt Arnoldi Iteration and Unreduced Hessenberg Eigenvectors

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.Arnoldi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/Arnoldi.lean) · 68 public theorems · 9 definitions · 1,278 lines

Reusable numerical linear algebra infrastructure for the sequential Modified Gram–Schmidt (MGS) orthogonalization sweep on general inner product spaces, the constructive MGS Arnoldi iteration on `EuclideanSpace 𝕜 I`, and eigenvector nonvanishing for unreduced upper-Hessenberg matrices:

1. **Sequential Modified Gram–Schmidt Sweep (`InnerProductSpace.mgsRes`, `InnerProductSpace.mgsCoeff`, `InnerProductSpace.mgsFinalRes`)**: finite sequential sweep of a target vector `w : E` against `q : Fin j → E`, prefix restriction recurrences, exact linear expansion `w = ∑ i, mgsCoeff 𝕜 q w i • q i + mgsFinalRes 𝕜 q w`, coincidence with classical Gram–Schmidt inner products `⟨q i, w⟩` under pairwise orthogonality, and residual orthogonality together with the exact Pythagorean identity under `Orthonormal 𝕜 q`.
2. **Constructive MGS Arnoldi Iteration (`Matrix.arnoldiVec`, `Matrix.arnoldiColCoeff`, `Matrix.arnoldiRes`, `Matrix.arnoldiSubdiag`, `Matrix.arnoldiQ`, `Matrix.arnoldiH`)**: iterative Krylov basis and upper-Hessenberg compression matrices, leading-block recurrence for `arnoldiH A v (j + 1)`, unconditional upper-Hessenberg structure and step decomposition, the four-way non-breakdown equivalence (Krylov `finrank`, Krylov iterate linear independence, and nonvanishing/positivity of prior subdiagonal norms), exact coincidence with `InnerProductSpace.gramSchmidtNormed`, column orthonormality and Krylov span identities, realization of `Matrix.IsArnoldiDecomp`, and the continuation versus invariant-subspace breakdown dichotomy (Saad 2011, Section 6.2).
3. **Unreduced Upper-Hessenberg Eigenvectors (`Matrix.IsUpperHessenberg.eigenvector_last_ne_zero`, `Matrix.arnoldiH_eigenvector_last_ne_zero`)**: over any field `K`, every nonzero eigenvector of an unreduced `j × j` upper-Hessenberg matrix has a nonzero final `(j - 1)`-th coordinate, with concrete `Fin 2` and `Fin 3` continuation, invariant-breakdown, and reducibility-sharpness witnesses.

**Main declarations**

- `InnerProductSpace.mgsRes`, `InnerProductSpace.mgsCoeff`, `InnerProductSpace.mgsFinalRes`, `InnerProductSpace.eq_sum_mgsCoeff_smul_add_mgsFinalRes`, `InnerProductSpace.mgsCoeff_eq_inner_of_pairwise_orthogonal`, `InnerProductSpace.inner_mgsFinalRes_eq_zero`, `InnerProductSpace.norm_sq_eq_sum_norm_mgsCoeff_sq_add_norm_mgsFinalRes_sq`.
- `Matrix.arnoldiVec`, `Matrix.arnoldiColCoeff`, `Matrix.arnoldiRes`, `Matrix.arnoldiSubdiag`, `Matrix.arnoldiQ`, `Matrix.arnoldiH`, `Matrix.arnoldiH_succ`, `Matrix.isUpperHessenberg_arnoldiH`, `Matrix.mul_arnoldiQ_eq`.
- `Matrix.arnoldi_nonbreakdown_tfae`, `Matrix.finrank_krylovSubspace_eq_iff_linearIndependent`, `Matrix.finrank_krylovSubspace_eq_iff_arnoldiSubdiag_ne_zero`, `Matrix.finrank_krylovSubspace_eq_iff_arnoldiSubdiag_pos`, `Matrix.linearIndependent_krylov_iff_arnoldiSubdiag_ne_zero`.
- `Matrix.orthonormal_arnoldiVec`, `Matrix.conjTranspose_arnoldiQ_mul_self`, `Matrix.span_arnoldiVec_eq_krylovSubspace`, `Matrix.span_col_arnoldiQ_eq_krylovSubspace`, `Matrix.arnoldiVec_eq_gramSchmidtNormed`, `Matrix.arnoldiSubdiag_pos_of_lt`, `Matrix.isArnoldiDecomp_arnoldi`, `Matrix.conjTranspose_arnoldiQ_mul_mul`.
- `Matrix.arnoldiSubdiag_pos_of_krylovSubspace_lt`, `Matrix.norm_arnoldiVec_eq_one_of_krylovSubspace_lt`, `Matrix.orthonormal_arnoldiVec_succ_of_krylovSubspace_lt`, `Matrix.arnoldi_breakdown_tfae`, `Matrix.krylovSubspace_succ_eq_self_iff_arnoldiSubdiag_eq_zero`, `Matrix.krylovSubspace_succ_eq_self_iff_arnoldiRes_eq_zero`, `Matrix.krylovSubspace_succ_eq_self_iff_mul_arnoldiQ_eq`, `Matrix.arnoldiSubdiag_eq_zero_iff_mul_arnoldiQ_eq`, `Matrix.arnoldi_step_dichotomy`.
- `Matrix.IsUpperHessenberg.eigenvector_last_ne_zero`, `Matrix.arnoldiH_eigenvector_last_ne_zero`, `Matrix.exists_arnoldi_continuation_and_breakdown_fin_two`, `Matrix.exists_isUpperHessenberg_eigenvector_last_eq_zero_fin_three`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Saad 2011](https://doi.org/10.1137/1.9781611970739), *Numerical Methods for Large Eigenvalue Problems*; [Arnoldi 1951](https://doi.org/10.1090/qam/42792), *The principle of minimized iterations in the solution of the matrix eigenvalue problem*


### Krylov Grade and Minimal-Norm Arnoldi Projections

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.ArnoldiProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/ArnoldiProjection.lean) · 25 public theorems · 2 definitions · 498 lines

The Krylov grade $d(f, v) = \dim_K \mathcal{K}(f, v)$ of a vector $v$ with respect to an endomorphism $f$, its characterization via monic annihilating polynomials and linear independence of Krylov iterates, and the $s$-step Arnoldi orthogonal residual $w \in A^s v + \mathcal{K}_s(A, v)$ with $w \perp \mathcal{K}_s(A, v)$, together with its monic polynomial optimality and unitary equivariance.

**Main declarations**

- `Module.End.krylovGrade`, `Module.End.krylovGrade_def`, `Module.End.krylovGrade_zero`, `Module.End.krylovGrade_eq_zero_iff`, `Module.End.krylovGrade_pos_iff`, `Module.End.krylovGrade_le_finrank`, `Module.End.krylovGrade_le_natDegree_minpoly`, `Module.End.krylovSubspace_eq_krylovSubmodule_of_krylovGrade_le`, `Module.End.pow_apply_mem_krylovSubspace_iff_krylovGrade_le`, `Module.End.exists_monic_aeval_eq_zero_iff_krylovGrade_le`, `Module.End.linearIndependent_pow_apply_of_le_krylovGrade`, `Module.End.krylovGrade_conj`.
- `Matrix.arnoldiProj`, `Matrix.arnoldiProj_def`, `Matrix.arnoldiProj_zero_steps`, `Matrix.arnoldiProj_zero_right`, `Matrix.arnoldiProj_sub_pow_mem_krylovSubspace`, `Matrix.arnoldiProj_orthog_krylovSubspace`, `Matrix.eq_arnoldiProj_iff`, `Matrix.norm_arnoldiProj_sq_add_sq_eq`, `Matrix.norm_arnoldiProj_le_norm_aeval_monic`, `Matrix.exists_monic_aeval_eq_arnoldiProj`, `Matrix.norm_arnoldiProj_eq_sInf_monic`, `Matrix.arnoldiProj_eq_zero_iff`, `Matrix.existsUnique_monic_aeval_eq_arnoldiProj`, `Matrix.arnoldiProj_one_eq_sub_rayleigh`, `Matrix.arnoldiProj_conj_unitary`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Liesen & Strakos 2012](https://doi.org/10.1093/acprof:oso/9780199655410.001.0001), *Krylov Subspace Methods: Principles and Analysis*; [Arnoldi 1951](https://doi.org/10.1090/qam/42792), *The principle of minimized iterations in the solution of the matrix eigenvalue problem*


### Finite Krylov Subspaces, Residual Polynomials, and Arnoldi Relations

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/Basic.lean) · 31 public theorems · 3 definitions · 465 lines

Order-$k$ Krylov subspaces over modules and their finite-dimensional stabilization, unit-normalized degree-$k$ residual polynomials $\mathcal{P}_k^{(1)}(R)$, $k$-step Arnoldi decompositions with Galerkin compression and polynomial exactness, and matrix-polynomial evaluation identities.

**Main declarations**

- `Module.End.krylovSubspace`, `Module.End.krylovSubspace_eq_map_degreeLT`, `Module.End.iSup_krylovSubspace_eq_krylovSubmodule`, `Module.End.krylovSubspace_succ_eq_self_iff`, `Module.End.krylovSubspace_eq_of_succ_eq`, `Module.End.krylovSubspace_finrank_eq_krylovSubmodule`, `Module.End.symm_apply_mem_krylovSubspace_finrank`, `Module.End.exists_apply_eq_self_mem_krylovSubspace_finrank`.
- `Polynomial.residualPolySet`, `Polynomial.one_mem_residualPolySet`, `Polynomial.exists_mem_and_not_mem_residualPolySet`, `Polynomial.mem_residualPolySet_iff_exists_degreeLT`.
- `Matrix.IsArnoldiDecomp`, `Matrix.IsArnoldiDecomp.conjTranspose_mul_mul`, `Matrix.IsArnoldiDecomp.mul_eq_of_eq_zero`, `Matrix.IsArnoldiDecomp.aeval_mul_of_eq_zero`, `Matrix.IsArnoldiDecomp.pow_mulVec_single_zero`, `Matrix.IsArnoldiDecomp.aeval_mulVec_single_zero`, `Matrix.IsArnoldiDecomp.conjTranspose_mulVec_aeval_mulVec_single_zero`, `Matrix.exists_isArnoldiDecomp_and_not_fin_two`.
- `Matrix.aeval_conj_diagonal`, `Matrix.aeval_toEuclideanLin_eq`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Liesen & Strakos 2012](https://doi.org/10.1093/acprof:oso/9780199655410.001.0001), *Krylov Subspace Methods: Principles and Analysis*


### Hilbert-Space BiCGSTAB Iteration and Preconditioned Krylov Stabilization

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.BiCGSTAB` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/BiCGSTAB.lean) · 67 public theorems · 23 definitions · 1,493 lines

Biconjugate Gradient Stabilized (BiCGSTAB) iteration and shadow-restarted BiCGSTAB over arbitrary real inner product and Hilbert spaces `H`: state/transition operators (`BiCGSTABState`, `bicgstabStep`, `bicgstabRestartedStep`, `bicgstabIterate`, `bicgstabRestartedIterate`, `bicgstabDualKrylovSubspace`), unconditional residual invariance and zero-residual fixed points, 1D steepest-descent orthogonality and optimality, Krylov containment, Sonneveld--van der Vorst polynomial factorization, Petrov--Galerkin biorthogonality, finite termination on unipotent perturbations `(A - I)^N = 0`, perturbation and coercivity contraction bounds, and infinite-dimensional `lp 2` witnesses.

**Main declarations**

- `NumericalAnalysis.BiCGSTABState`, `NumericalAnalysis.bicgstabAlpha`, `NumericalAnalysis.bicgstabHalfVec`, `NumericalAnalysis.bicgstabOmega`, `NumericalAnalysis.bicgstabNextIterate`, `NumericalAnalysis.bicgstabNextResidual`, `NumericalAnalysis.bicgstabBeta`, `NumericalAnalysis.bicgstabNextDir`, `NumericalAnalysis.bicgstabStep`, `NumericalAnalysis.bicgstabRestartedStep`, `NumericalAnalysis.bicgstabInit`, `NumericalAnalysis.bicgstabIterate`, `NumericalAnalysis.bicgstabRestartedIterate`, `NumericalAnalysis.bicgstabDualKrylovSubspace`, `NumericalAnalysis.bicgstabStep_residual_invariant`, `NumericalAnalysis.bicgstabRestartedStep_residual_invariant`, `NumericalAnalysis.bicgstabRestartedIterate_residual_eq`, `NumericalAnalysis.bicgstabRestartedStep_eq_self_of_r_eq_zero`, `NumericalAnalysis.inner_bicgstabNextResidual_eq_zero`, `NumericalAnalysis.norm_bicgstabNextResidual_sq`, `NumericalAnalysis.norm_bicgstabNextResidual_le`, `NumericalAnalysis.bicgstabIterate_mem_krylovSubspace`, `NumericalAnalysis.bicgstabRestartedIterate_mem_krylovSubspace`, `NumericalAnalysis.exists_bicgstabIterate_residual_poly`, `NumericalAnalysis.krylovSubspace_eq_of_sub_id_pow_eq_zero`, `NumericalAnalysis.bicgstabRestartedIterate_id_one`, `NumericalAnalysis.bicgstabPoly_biorthogonal`, `NumericalAnalysis.bicgstabResidualPoly_mem_orthogonal_dualKrylovSubspace`, `NumericalAnalysis.bicgstabIterate_exact_of_nilpotent_sub_id`, `NumericalAnalysis.bicgstabIterate_r_eq_zero_of_nilpotent_sub_id`, `NumericalAnalysis.bicgstabRestartedStep_norm_le_of_norm_sub_id_le`, `NumericalAnalysis.norm_bicgstabNextResidual_le_of_coercive`, `NumericalAnalysis.not_finiteDimensional_l2Nat`, `NumericalAnalysis.l2RightShift`, `NumericalAnalysis.exists_bicgstab_l2_contraction_witness`, `NumericalAnalysis.exists_bicgstab_l2_sharpness_witness`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [van der Vorst 2003](https://doi.org/10.1017/cbo9780511615115), *Iterative Krylov Methods for Large Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [van der Vorst 1992](https://doi.org/10.1137/0913035), *Bi-CGSTAB: A Fast and Smoothly Converging Variant of Bi-CG for the Solution of Nonsymmetric Linear Systems*


### Non-Symmetric Bi-Lanczos Decompositions, Rectangular Arnoldi, QMR, and BiCGSTAB Stabilization

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.BiLanczos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/BiLanczos.lean) · 78 public theorems · 10 definitions · 837 lines

Algebraic and Euclidean foundations for non-symmetric Krylov solvers: multiplicative and squaring closure of $\mathcal{P}_k^{(1)}(R)$ and BiCGSTAB stabilizing polynomials (`Polynomial`); rectangular Hessenberg/tridiagonal blocks (`Matrix.firstCols`, `Matrix.topSquare`, `Matrix.IsRectUpperHessenberg`, `Matrix.IsRectTridiagonal`, `Matrix.rectTridiagonal`); biorthogonal pairs and bi-Lanczos decompositions with Petrov–Galerkin compression, dual similarity, Hermitian reduction, and breakdown obstruction; rectangular Arnoldi with two-way bridge to `Matrix.IsArnoldiDecomp` and GMRES Hessenberg least squares; QMR `Wᴴ`-pseudonorm reduction; BiCG/BiCGSTAB Petrov–Galerkin orthogonality; and exact 1D steepest-descent stabilization.

**Main declarations**

- `Polynomial.residualPolySet_mul`, `Polynomial.residualPolySet_sq`, `Polynomial.stabilizingPoly`, `Polynomial.stabilizingPoly_mem_residualPolySet`, `Polynomial.exists_stabilizingPoly_ne_one`.
- `Matrix.firstCols`, `Matrix.topSquare`, `Matrix.IsRectUpperHessenberg`, `Matrix.IsRectTridiagonal`, `Matrix.rectTridiagonal`.
- `Matrix.IsBiorthogonalPair`, `Matrix.isBiorthogonalPair_comm`, `Matrix.isBiorthogonalPair_self_iff_isUnitaryCols`, `Matrix.IsBiorthogonalPair.mulVec_injective`, `Matrix.IsBiorthogonalPair.inv_mul_conjTranspose_mul`, `Matrix.IsBiLanczosDecomp`, `Matrix.IsBiLanczosDecomp.conjTranspose_mul_mul`, `Matrix.IsBiLanczosDecomp.isHermitian_topSquare_and_isUnitaryCols`, `Matrix.dotProduct_star_smul_ne_one_of_eq_zero`.
- `Matrix.IsRectArnoldi`, `Matrix.IsRectArnoldi.isArnoldiDecomp`, `Matrix.IsArnoldiDecomp.exists_isRectArnoldi`, `Matrix.IsRectArnoldi.linearResidual_eq`, `Matrix.IsRectArnoldi.norm_linearResidual_eq`, `Matrix.IsRectArnoldi.forall_norm_linearResidual_le_iff_isLeastSquaresSol`.
- `Matrix.qmrPseudoNorm`, `Matrix.IsBiLanczosDecomp.linearResidual_eq`, `Matrix.IsBiLanczosDecomp.qmrPseudoNorm_linearResidual_eq`, `Matrix.IsBiLanczosDecomp.forall_qmrPseudoNorm_linearResidual_le_iff_isLeastSquaresSol`, `Matrix.IsBiLanczosDecomp.conjTranspose_firstCols_toEuclideanLin_linearResidual_eq_zero_iff`, `Matrix.isLeast_norm_sub_smul_bicgstab`, `Matrix.norm_sub_smul_eq_bicgstab_iff`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [van der Vorst 2003](https://doi.org/10.1017/cbo9780511615115), *Iterative Krylov Methods for Large Linear Systems*; [Lanczos 1950](https://doi.org/10.6028/jres.045.026), *An iteration method for the solution of the eigenvalue problem of linear differential and integral operators*; [Freund & Nachtigal 1991](https://doi.org/10.1007/bf01385726), *QMR: a quasi-minimal residual method for non-Hermitian linear systems*; [van der Vorst 1992](https://doi.org/10.1137/0913035), *Bi-CGSTAB: A Fast and Smoothly Converging Variant of Bi-CG for the Solution of Nonsymmetric Linear Systems*


### Nonsymmetric Bi-Lanczos, Tridiagonal Symmetrization, Coupled QMR, Golub–Kahan, MINRES, and CGS

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.BidiagLanczos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/BidiagLanczos.lean) · 49 public theorems · 19 definitions · 1,118 lines

Paper-independent numerical linear algebra infrastructure proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **MINRES iterate, finite termination, and happy breakdown (`Matrix.minresIterate`)**: minimal-residual optimality, finite termination in at most `Fintype.card I` steps, nonsingularity of `T` at happy breakdown `β_sub = 0`, and exact solution recovery `x₀ + Q * T⁻¹ *ᵥ (β e₀) = A⁻¹ b` with `b - A.toEuclideanLin (A.minresIterate b x₀ k) = 0`.
2. **Tridiagonal symmetrization and coupled QMR LU (`Matrix.tridiagSymmScale`, `Matrix.upperUnitBidiag`)**: diagonal similarity `F * T * F⁻¹ = Tᵀ` for `Matrix.tridiagonalMatrix`, coupled two-term LU factorization `T = L * H`, dual bidiagonal similarity `F⁻¹ * Hᵀ * F = L * D_ℓ⁻¹`, and coupled QMR orthogonality `Zᵀ * A * Q = F * D_ℓ`.
3. **Biorthonormal linear independence and constructive Bi-Lanczos (`Matrix.BiLanczosStepState`, `Matrix.biLanczosSeq`)**: column linear independence of biorthogonal pairs, completeness annihilation `Wᵀ *ᵥ r = 0 → r = 0`, and inductive biorthonormality (`Matrix.biLanczos_biorthonormal`).
4. **Golub–Kahan bidiagonalization positivity, happy breakdown, and normal equations**: rank-injectivity positivity of `α₀` and `αₘ` for nonsingular `A`, happy-breakdown solution recovery, and normal-equations projection `(Aᵀ * A) * V = V * (Lᵀ * L)`.
5. **Sonneveld CGS polynomial-squaring recurrences (`Polynomial.bicgPhi`, `Polynomial.bicgPsi`, `Polynomial.cgsPhi`, `Polynomial.cgsPsi`, `Polynomial.cgsOmega`, `Polynomial.cgsGamma`)**: `Φᵢ = φᵢ ^ 2`, `Ψᵢ = ψᵢ ^ 2`, `Ωᵢ = φᵢ * ψᵢ`, and `Γᵢ = φᵢ * ψᵢ₊₁`.
6. **Non-vacuity witnesses**: `Matrix.exists_tridiagSymmScale_fin_two`, `Matrix.exists_biLanczos_biorthonormal_fin_two`, and `Polynomial.exists_cgs_poly_identity_fin`.

**Main definitions**

- `Matrix.minresIterate`: $k$-th MINRES iterate on `EuclideanSpace 𝕜 I`, defined via `Matrix.gmresIterate`.
- `Matrix.tridiagSymmScale`: diagonal symmetrizing weights `f₀ = 1`, `fᵢ₊₁ = fᵢ * (βᵢ / αᵢ)`.
- `Matrix.upperUnitBidiag`: unit upper bidiagonal matrix with `1`s on the diagonal and `φᵢ` on the superdiagonal.
- `Matrix.BiLanczosStepState`, `Matrix.biLanczosStep`, `Matrix.biLanczosSeq`, `Matrix.biLanczosU`, `Matrix.biLanczosW`, `Matrix.biLanczosDiag`, `Matrix.biLanczosTildeU`, `Matrix.biLanczosTildeW`: constructive nonsymmetric Bi-Lanczos three-term recurrence state and iterates.
- `Polynomial.bicgPair`, `Polynomial.bicgPhi`, `Polynomial.bicgPsi`: coupled BiCG residual and direction polynomial sequences.
- `Polynomial.cgsTriple`, `Polynomial.cgsPhi`, `Polynomial.cgsPsi`, `Polynomial.cgsGamma`, `Polynomial.cgsOmega`: Sonneveld CGS squared and mixed polynomial sequences.

**Main results**

- **MINRES**: `Matrix.minresIterate_def`, `Matrix.minresIterate_zero`, `Matrix.isLeast_norm_sub_minresIterate`, `Matrix.minresIterate_eq_zero_residual_of_card_le`, `Matrix.isLanczosDecomp_happy_breakdown_solve`.
- **Tridiagonal symmetrization & coupled QMR**: `Matrix.tridiagSymmScale_def`, `Matrix.tridiagSymmScale_zero`, `Matrix.tridiagSymmScale_succ`, `Matrix.tridiagSymmScale_ne_zero`, `Matrix.diagonal_tridiagSymmScale_mul_tridiagonalMatrix_mul_inv`, `Matrix.isUnit_upperUnitBidiag`, `Matrix.tridiagonalMatrix_eq_lowerBidiag_mul_upperUnitBidiag`, `Matrix.inv_symmScale_mul_upperUnitBidiag_transpose_mul_symmScale`, `Matrix.coupledQMR_dual_orthog`.
- **Biorthonormality & Bi-Lanczos**: `Matrix.IsBiorthogonalPair.linearIndependent_cols`, `Matrix.dotProduct_eq_zero_of_biorthogonal_span`, `Matrix.biLanczosStep_def`, `Matrix.biLanczosU_zero`, `Matrix.biLanczosW_zero`, `Matrix.biLanczosU_succ`, `Matrix.biLanczosW_succ`, `Matrix.biLanczos_biorthonormal`.
- **Golub–Kahan**: `Matrix.golubKahan_alpha_pos_of_step`, `Matrix.golubKahan_alpha_zero_pos`, `Matrix.golubKahan_alpha_succ_pos`, `Matrix.golubKahan_happy_breakdown_eq_sol`, `Matrix.golubKahan_happy_breakdown_inv_eq_sol`, `Matrix.golubKahan_transpose_mul_self_eq`.
- **CGS polynomial squaring**: `Polynomial.bicgPhi_zero`, `Polynomial.bicgPsi_zero`, `Polynomial.bicgPsi_one`, `Polynomial.bicgPhi_succ`, `Polynomial.bicgPsi_succ_succ`, `Polynomial.cgsPhi_zero`, `Polynomial.cgsPsi_zero`, `Polynomial.cgsPsi_one`, `Polynomial.cgsOmega_zero`, `Polynomial.cgsGamma_zero`, `Polynomial.cgsOmega_succ`, `Polynomial.cgsPhi_succ`, `Polynomial.cgsGamma_succ`, `Polynomial.cgsPsi_succ_succ`, `Polynomial.cgsPhi_eq_bicgPhi_sq`, `Polynomial.cgsPsi_eq_bicgPsi_sq`, `Polynomial.cgsOmega_eq_bicgPhi_mul_bicgPsi`, `Polynomial.cgsGamma_eq_bicgPhi_mul_bicgPsi_succ`.
- **Witnesses**: `Matrix.exists_tridiagSymmScale_fin_two`, `Matrix.exists_biLanczos_biorthonormal_fin_two`, `Polynomial.exists_cgs_poly_identity_fin`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [van der Vorst 2003](https://doi.org/10.1017/cbo9780511615115), *Iterative Krylov Methods for Large Linear Systems*; [Lanczos 1950](https://doi.org/10.6028/jres.045.026), *An iteration method for the solution of the eigenvalue problem of linear differential and integral operators*; [Freund & Nachtigal 1991](https://doi.org/10.1007/bf01385726), *QMR: a quasi-minimal residual method for non-Hermitian linear systems*; [Sonneveld 1989](https://doi.org/10.1137/0910004), *CGS, A Fast Lanczos-Type Solver for Nonsymmetric Linear systems*; [Paige & Saunders 1975](https://doi.org/10.1137/0712047), *Solution of Sparse Indefinite Systems of Linear Equations*; [Golub & Kahan 1965](https://doi.org/10.1137/0702016), *Calculating the Singular Values and Pseudo-Inverse of a Matrix*


### Block Golub–Kahan Bidiagonalization and Local Orthogonality Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.BlockGolubKahan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/BlockGolubKahan.lean) · 56 public theorems · 10 definitions · 1,388 lines

Algebraic and Frobenius–spectral theory for block-partitioned matrices, conformal block upper bidiagonal matrices, local loss of orthogonality, and $k$-step block Golub–Kahan bidiagonalization:

1. **Mixed spectral–Frobenius trace bounds and orthogonal projection identity**: Frobenius trace Cauchy–Schwarz, bilinear bound `‖(Xᴴ * E * Y).trace‖ ≤ ‖E‖_{2→2} * ‖X‖_F * ‖Y‖_F`, right unitary-column Frobenius invariance and contraction, and the orthogonal-projection Frobenius error identity `‖A - Q * (Qᴴ * A)‖_F^2 = ‖A‖_F^2 - ‖Qᴴ * A‖_F^2`.
2. **Block-partitioned and block upper bidiagonal matrices**: horizontal block concatenation `Matrix.blockCols`, block extraction (`Matrix.blockEntry`, `Matrix.blockCol`, `Matrix.firstBlockCols`), conformal block upper bidiagonal predicate and constructor (`Matrix.IsBlockUpperBidiag`, `Matrix.blockUpperBidiag`), and block-column Frobenius sums.
3. **Local loss of orthogonality (`Matrix.localOrthLoss`)**: exact distortion bound `|‖U_{(k)} B‖_F^2 - ‖B‖_F^2| ≤ 2 * ε_k * ‖B‖_F^2` for any conformal block upper bidiagonal matrix `B`, together with `(1 ± 2 * ε_k)` bounds and prefix monotonicity.
4. **$k$-step block Golub–Kahan bidiagonalization (`Matrix.IsBlockGolubKahan`)**: projection identity `U_{(k)} B V_{(k+1)}ᵀ = U_{(k)} U_{(k)}ᵀ A`, exact Frobenius error identity `‖A - U_{(k)} B V_{(k+1)}ᵀ‖_F^2 = ‖A‖_F^2 - ‖B‖_F^2`, prefix restriction, block Krylov subspaces, and `Fin 2` / `Fin 3` witnesses (including ghost loss of global orthogonality with zero local loss).

**Main declarations**

- `Matrix.norm_trace_mul_le_frobenius`, `Matrix.abs_trace_mul_le_frobenius`, `Matrix.norm_trace_conjTranspose_mul_mul_le`, `Matrix.abs_trace_transpose_mul_mul_le`, `Matrix.IsUnitaryCols.frobenius_norm_mul_conjTranspose_right`, `Matrix.IsUnitaryCols.opNorm_toEuclideanCLM_le_one`, `Matrix.IsUnitaryCols.frobenius_norm_mul_right_le`, `Matrix.IsUnitaryCols.frobenius_norm_sq_sub_mul_conjTranspose_mul`, `Matrix.IsOrthonormalCols.frobenius_norm_sq_sub_mul_transpose_mul`.
- `Matrix.blockCols`, `Matrix.blockEntry`, `Matrix.blockCol`, `Matrix.firstBlockCols`, `Matrix.IsBlockUpperBidiag`, `Matrix.blockUpperBidiag`, `Matrix.frobenius_norm_sq_eq_sum_blockCol`, `Matrix.frobenius_norm_sq_blockCols`, `Matrix.range_mulVecLin_blockCols`.
- `Matrix.localOrthLoss`, `Matrix.IsBlockUpperBidiag.abs_frobenius_norm_sq_blockCols_mul_sub_le`, `Matrix.IsBlockUpperBidiag.exists_frobenius_norm_sq_blockCols_mul_eq`.
- `Matrix.IsBlockGolubKahan`, `Matrix.IsBlockGolubKahan.mul_mul_transpose_eq`, `Matrix.IsBlockGolubKahan.frobenius_norm_sq_sub_eq`, `Matrix.IsBlockGolubKahan.prefix`, `Matrix.IsBlockGolubKahan.range_pow_mul_le`, `Matrix.IsBlockGolubKahan.range_eq_krylov`, `Matrix.exists_localOrthLoss_zero_ghost_fin_three`, `Matrix.exists_isBlockGolubKahan_and_not_fin_two`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Golub & Kahan 1965](https://doi.org/10.1137/0702016), *Calculating the Singular Values and Pseudo-Inverse of a Matrix*; [Meurant & Strakoš 2006](https://doi.org/10.1017/s096249290626001x), *The Lanczos and conjugate gradient algorithms in finite precision arithmetic*


### Capped Conjugate Gradient for Indefinite Symmetric Linear Systems

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.CappedCG` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/CappedCG.lean) · 20 public theorems · 24 definitions · 1,279 lines

Given a real symmetric matrix $H \in M_{I \times I}(\mathbb{R})$, a nonzero vector $g \in \mathbb{R}^I$, $\varepsilon > 0$, and $\zeta \in (0, 1)$, the Capped Conjugate Gradient method (Royer, O'Neill, and Wright, *Mathematical Programming* 180:451--488, 2020) applies Conjugate Gradient to $(H + 2\varepsilon I) d = -g$ while monitoring curvature and residual-decay thresholds via a running norm bound $U$. All declarations are proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`CappedCGDirType`, `CappedCGOutput`, `cappedCGKappa`, `cappedCGKappa_def`, `cappedCGKappa_apply`, `cappedCGZetaHat`, `cappedCGZetaHat_def`, `cappedCGZetaHat_apply`, `cappedCGTau`, `cappedCGTau_def`, `cappedCGTau_apply`, `cappedCGT`, `cappedCGT_def`, `cappedCGT_apply`, `cappedCGPsi`, `cappedCGPsi_def`, `cappedCGPsi_apply`, `cappedCGIterBound`, `cappedCGIterBound_def`, `cappedCGIterBound_apply`, `cappedCGPsi_mono`, `cappedCGIterBound_mono_norm`, `cappedCG`, `cappedCG_spec`, `exists_cappedCG_sol_and_nc_fin_two`, `measurable_cappedCG_d`, `measurable_cappedCG_dtype`, `measurable_cappedCG_iters`, `measurable_cappedCG_uOut`

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Royer, O’Neill & Wright 2019](https://doi.org/10.1007/s10107-019-01362-7), *A Newton-CG algorithm with complexity guarantees for smooth unconstrained optimization*


### Clustered-Eigenvalue Conjugate Gradients, Matrix Energy Norm, and Low-Rank Termination

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.ClusteredCG` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/ClusteredCG.lean) · 30 public theorems · 2 definitions · 911 lines

Extends `PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.ConjugateGradient` and `PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.RestartedGMRES` with the matrix energy norm $\|E\|_A$, columnwise matrix Conjugate Gradient iterates $X_r^{\mathrm{CG}}(A, B, X_0)$, minimal-polynomial and low-rank identity-perturbation finite termination, asymptotic convergence as $r \to \infty$, outlier-deflated / clustered-eigenvalue CG convergence bounds (both for arbitrary outlier sets $\sigma_0$ and ordered decreasing eigenvalues $\lambda_k(A)$), matrix-valued Chebyshev and clustered convergence bounds, and a concrete `Fin 3` speedup witness on `diagonal ![100, 1, 1]`.

**Main declarations**

- **Matrix energy norm & columnwise CG**: `Matrix.matrixEnergyNorm`, `Matrix.matrixEnergyNorm_def`, `Matrix.matrixEnergyNorm_sq_eq_sum`, `Matrix.matrixEnergyNorm_nonneg`, `Matrix.matrixEnergyNorm_zero_right`, `Matrix.matrixEnergyNorm_zero_left`, `Matrix.matrixEnergyNorm_neg`, `Matrix.matrixEnergyNorm_smul`, `Matrix.matrixEnergyNorm_add_le`, `Matrix.matrixEnergyNorm_eq_zero_iff`, `Matrix.matrixEnergyNorm_fin_one`, `Matrix.cgMatrixIterate`, `Matrix.cgMatrixIterate_def`, `Matrix.cgMatrixIterate_zero`, `Matrix.cgMatrixIterate_apply`, `Matrix.cgMatrixIterate_col`, `Matrix.cgMatrixIterate_eq_of_finrank_le`, `Matrix.cgMatrixIterate_eq_of_card_le`.
- **Low-rank termination & asymptotic convergence**: `Matrix.cgIterate_eq_of_natDegree_minpoly_le`, `Matrix.cgIterate_eq_of_rank_sub_smul_add_one_le`, `Matrix.cgIterate_eq_of_rank_sub_one_add_one_le`, `Matrix.cgIterate_one_add_mul_conjTranspose_eq_of_le`, `Matrix.cgMatrixIterate_eq_of_rank_sub_one_add_one_le`, `Matrix.tendsto_energyNorm_cgIterate_sub_atTop`, `Matrix.tendsto_cgIterate_atTop`, `Matrix.tendsto_cgMatrixIterate_atTop`.
- **Clustered-eigenvalue convergence & witnesses**: `Matrix.energyNorm_cgIterate_sub_le_clustered`, `Matrix.energyNorm_cgIterate_sub_le_clustered_ordered`, `Matrix.matrixEnergyNorm_cgMatrixIterate_sub_le_chebyshev`, `Matrix.matrixEnergyNorm_cgMatrixIterate_sub_le_clustered`, `Matrix.matrixEnergyNorm_cgMatrixIterate_sub_le_clustered_ordered`, `Matrix.exists_clustered_cg_speedup_fin_three`.

**Sources**: [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Liesen & Strakos 2012](https://doi.org/10.1093/acprof:oso/9780199655410.001.0001), *Krylov Subspace Methods: Principles and Analysis*; [Vuik, Segal & Meijerink 1999](https://doi.org/10.1006/jcph.1999.6255), *An Efficient Preconditioned CG Method for the Solution of a Class of Layered Problems with Extreme Contrasts in the Coefficients*


### Euclidean Conjugate Gradient Convergence and Normal-Equations Conditioning

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.ConditionBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/ConditionBound.lean) · 28 public theorems · 0 definitions · 674 lines

For Hermitian positive definite matrices $A > 0$ over `[RCLike 𝕜]` (`ℝ` and `ℂ`), this module bridges the $A$-energy convergence theory of `Matrix.cgIterate` to Euclidean $\ell^2$ relative error bounds and logarithmic iteration complexity (Greenbaum), and develops full-column-rank normal-equations conditioning and pseudoinverse operator-norm formulas for rectangular matrices $L \in M_{m \times n}(\mathbb{K})$:

1. **Rational-to-exponential contraction inequality**: `Real.sub_one_div_add_one_le_exp_neg_two_div` and `Real.sub_one_div_add_one_pow_le_exp` establishing $((x - 1)/(x + 1))^i \le \exp(-2i/x)$ for all $x \ge 1$ and $i \in \mathbb{N}$.
2. **Energy-norm to Euclidean-norm equivalence and spectral condition number**: two-sided quadratic and linear norm equivalences between `A.energyNorm` and `‖·‖` via `hA.isHermitian.minEigenvalue` and `hA.isHermitian.maxEigenvalue`, Rayleigh-quotient eigenvalue bounds over `[RCLike 𝕜]`, `A.l2CondNumber = λ_max(A) / λ_min(A)`, `1 ≤ A.l2CondNumber`, and the ratio comparison `‖v‖ / (√κ₂(A) * ‖w‖) ≤ ‖v‖_A / ‖w‖_A`.
3. **Euclidean relative error chain and iteration complexity for Conjugate Gradients**: the four-term Greenbaum relative-error chain for general initial guess `x₀` and zero start `x₀ = 0`, together with the explicit logarithmic iteration complexity bound `(√κ₂(A) / 2) * log(2 √κ₂(A) / ε) ≤ i → ‖xᵢ - x_*‖ / ‖x_*‖ ≤ ε`.
4. **Normal-equations positive definiteness, pseudoinverse norm, and Gram conditioning**: equivalence of `(Lᴴ * L).PosDef` with injectivity of `L.toEuclideanLin` and full column rank `L.rank = Fintype.card n`, unique closed-form least-squares characterization, the exact Euclidean operator-norm identity `‖(Lᴴ * L)⁻¹ * Lᴴ‖ = (√λ_min(Lᴴ * L))⁻¹`, and spectral condition-number bounds for `Lᴴ * L` including the `κ₂ ≤ 3` and `κ₂ = 1` specializations.
5. **Sharpness and non-vacuity witnesses**: concrete `[Nontrivial]` `Fin 2` witnesses verifying exact attainment on `A = diagonal ![4, 1]`, exact `κ₂(Lᴴ * L) = 3` on a full-column-rank rectangular `4 × 2` matrix, and rank-deficient failure of positive definiteness.

**Main declarations**

- `Real.sub_one_div_add_one_le_exp_neg_two_div`, `Real.sub_one_div_add_one_pow_le_exp`.
- `Matrix.IsHermitian.le_minEigenvalue_of_forall_le_re_inner`, `Matrix.IsHermitian.maxEigenvalue_le_of_forall_re_inner_le`.
- `Matrix.PosDef.minEigenvalue_mul_norm_sq_le_energyNorm_sq`, `Matrix.PosDef.energyNorm_sq_le_maxEigenvalue_mul_norm_sq`, `Matrix.PosDef.sqrt_minEigenvalue_mul_norm_le_energyNorm`, `Matrix.PosDef.energyNorm_le_sqrt_maxEigenvalue_mul_norm`, `Matrix.PosDef.l2CondNumber_eq_div_eigenvalues`, `Matrix.PosDef.one_le_l2CondNumber`, `Matrix.PosDef.l2CondNumber_le_of_bounds`, `Matrix.PosDef.div_sqrt_l2CondNumber_mul_norm_le_div_energyNorm`, `Matrix.PosDef.energyNorm_div_eq_sqrt_re_inner_div`.
- `Matrix.cgIterate_l2_rel_error_chain`, `Matrix.cgIterate_zero_l2_rel_error_chain`, `Matrix.cgIterate_zero_l2_rel_error_le_exp`, `Matrix.cgIterate_zero_l2_rel_error_le_of_log`.
- `Matrix.posDef_conjTranspose_mul_self_iff_injective`, `Matrix.posDef_conjTranspose_mul_self_iff_rank_eq`, `Matrix.isLeastSquaresSol_iff_eq_inv_conjTranspose_mul_self`, `Matrix.l2_opNorm_inv_conjTranspose_mul_self_mul_conjTranspose_sq`, `Matrix.l2_opNorm_inv_conjTranspose_mul_self_mul_conjTranspose`, `Matrix.l2CondNumber_conjTranspose_mul_self_le`, `Matrix.l2CondNumber_conjTranspose_mul_self_le_three`, `Matrix.l2CondNumber_conjTranspose_mul_self_eq_one_of_eq_smul_one`.
- `Matrix.exists_energyNorm_equiv_and_cg_l2_sharp_fin_two`, `Matrix.exists_fullRank_gram_cond_three_fin_two`, `Matrix.exists_rank_deficient_not_posDef_gram_fin_two`.

**Sources**: [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Hestenes & Stiefel 1952](https://doi.org/10.6028/jres.049.044), *Methods of conjugate gradients for solving linear systems*


### Power-Weighted Quadratic Conjugate Direction Methods

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.ConjugateDirections` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/ConjugateDirections.lean) · 79 public theorems · 15 definitions · 1,259 lines

Unifies classical Conjugate Gradients ($s = 0$), Conjugate Residuals ($s = 1$), Conjugate $A$-Residuals ($s = 3$), and arbitrary power-weighted quadratic conjugate direction methods ($s \in \mathbb{N}$) for real symmetric positive-definite linear systems $A x = b$ on `EuclideanSpace ℝ I`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Matrix.powQuadObj`, `PaperLib.Matrix.quadGrad`: power-weighted quadratic objective $\phi_s(x) = \frac{1}{2}\langle x, A^{s+1} x \rangle - \langle A^s b, x \rangle$ and its gradient $\nabla \phi_s(x) = -A^s(b - A x)$.
- `PaperLib.Matrix.ConjDirState`, `PaperLib.Matrix.conjDirInit`: coupled state `(x, r, p)` and zero-initial-guess initialization `(0, b, b)`.
- `PaperLib.Matrix.conjDirRho`, `PaperLib.Matrix.conjDirAlpha`, `PaperLib.Matrix.conjDirBeta`: residual energy $\rho_s(r) = \langle r, A^s r \rangle$, step size $\alpha$, and conjugation scalar $\beta$.
- `PaperLib.Matrix.conjDirStep`, `PaperLib.Matrix.conjDirIter`, `PaperLib.Matrix.conjDirX`, `PaperLib.Matrix.conjDirR`, `PaperLib.Matrix.conjDirP`, `PaperLib.Matrix.conjDirStepAlpha`, `PaperLib.Matrix.conjDirStepBeta`, `PaperLib.Matrix.conjDirStepRho`: step operator, iterate sequence, and sequence projections.

**Main results**

- `PaperLib.Matrix.PosDef.pow`, `PaperLib.Matrix.PosDef.inner_pow_pos`, `PaperLib.Matrix.PosDef.inner_pow_nonneg`: positive definiteness and quadratic-form bounds for natural powers $A^m$ of positive-definite matrices.
- `PaperLib.Matrix.powQuadObj_add_smul`, `PaperLib.Matrix.toEuclideanLin_quadGrad`, `PaperLib.Matrix.powQuadObj_zero`, `PaperLib.Matrix.powQuadObj_odd`, `PaperLib.Matrix.powQuadObj_one`, `PaperLib.Matrix.powQuadObj_three`, `PaperLib.Matrix.powQuadObj_linesearch_le`, `PaperLib.Matrix.eq_of_isMin_powQuadObj_line`, `PaperLib.Matrix.isMinOn_powQuadObj_submodule_iff`, `PaperLib.Matrix.eq_of_isMinOn_powQuadObj_submodule`: quadratic Taylor expansion, odd-power residual norm identities, exact line search, and subspace optimality characterization.
- `PaperLib.Matrix.conjDirIter_r_eq`, `PaperLib.Matrix.conjDirIter_eq_of_r_eq_zero`, `PaperLib.Matrix.conjDirIter_rho_nonneg`, `PaperLib.Matrix.conjDirIter_alpha_nonneg`, `PaperLib.Matrix.conjDirIter_beta_nonneg`, `PaperLib.Matrix.conjDirIter_inner_p_pow_eq_zero`, `PaperLib.Matrix.conjDirIter_inner_r_pow_p_eq_zero`, `PaperLib.Matrix.conjDirIter_inner_r_pow_r_eq_zero`, `PaperLib.Matrix.conjDirIter_p_ne_zero_of_r_ne_zero`, `PaperLib.Matrix.conjDirIter_x_mem_krylovSubspace`, `PaperLib.Matrix.conjDirIter_span_p_eq_krylovSubspace`, `PaperLib.Matrix.conjDirIter_span_r_eq_krylovSubspace`, `PaperLib.Matrix.conjDirIter_x_eq_sum_p`, `PaperLib.Matrix.conjDirIter_r_sub_eq_sum`: invariants, $A^{s+1}$-conjugacy, $A^s$-orthogonality, non-breakdown, and Krylov basis theorems.
- `PaperLib.Matrix.conjDirIter_alpha_eq_linesearch`, `PaperLib.Matrix.conjDirIter_beta_eq_conjugation`, `PaperLib.Matrix.conjDirIter_inner_p_pow_r_succ_eq_zero`: exact line-search and conjugation step formulas.
- `PaperLib.Matrix.conjDirIter_isMinOn_krylovSubspace`, `PaperLib.Matrix.conjDirIter_eq_of_isMinOn_krylovSubspace`, `PaperLib.Matrix.exists_conjDirIter_r_eq_zero`, `PaperLib.Matrix.conjDirIter_span_p_eq_krylovSubmodule`, `PaperLib.Matrix.conjDirIter_map_span_p_eq_self`: global Krylov optimality, uniqueness, exact finite termination, and $A$-invariance.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Liesen & Strakos 2012](https://doi.org/10.1093/acprof:oso/9780199655410.001.0001), *Krylov Subspace Methods: Principles and Analysis*; [Hestenes & Stiefel 1952](https://doi.org/10.6028/jres.049.044), *Methods of conjugate gradients for solving linear systems*; [Stiefel 1955](https://doi.org/10.1007/bf02564277), *Relaxationsmethoden bester Strategie zur Lösung linearer Gleichungssysteme*


### Conjugate Gradient Energy Optimality and Chebyshev Convergence

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.ConjugateGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/ConjugateGradient.lean) · 21 public theorems · 2 definitions · 626 lines

For Hermitian positive definite matrices $A > 0$, this module defines the $A$-energy norm $\|v\|_A = \sqrt{\mathrm{Re}\langle v, A v \rangle}$ and the $k$-th Conjugate Gradient iterate $x_k \in x_0 + \mathcal{K}_k(A, b - A x_0)$, establishes its residual-polynomial parameterization, Petrov--Galerkin orthogonality, uniqueness, finite termination, and proves the Chebyshev $\frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1}$ and $\kappa_2(A)$ convergence rates.

**Main declarations**

- `Matrix.energyNorm`, `Matrix.energyNorm_nonneg`, `Matrix.energyNorm_smul`, `Matrix.energyNorm_add_le`, `Matrix.energyNorm_eq_zero_iff`.
- `Matrix.cgError_affineKrylov_eq_image_residualPolySet`, `Matrix.cgIterate`, `Matrix.cgIterate_sub_mem_krylovSubspace`, `Matrix.cgIterate_orthog`, `Matrix.existsUnique_cgIterate_orthog`, `Matrix.isLeast_energyNorm_cgIterate_sub`, `Matrix.energyNorm_cgIterate_sub_eq_sInf_residualPolySet`, `Matrix.cgIterate_eq_of_finrank_le`, `Matrix.cgIterate_eq_of_card_le`, `Matrix.energyNorm_cgIterate_sub_le_chebyshev`, `Matrix.energyNorm_cgIterate_sub_le_l2CondNumber`, `Matrix.exists_energyNorm_cgIterate_fin_two`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Hestenes & Stiefel 1952](https://doi.org/10.6028/jres.049.044), *Methods of conjugate gradients for solving linear systems*


### Conjugate Gradient Energy Geometry, Hestenes–Stiefel Recurrence, and Convergence Rate

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.ConjugateGradientRate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/ConjugateGradientRate.lean) · 59 public theorems · 8 definitions · 971 lines

Symmetric positive definite (SPD) energy inner product and energy norm on `EuclideanSpace ℝ I`, Krylov subspaces and the classical linear-system Hestenes–Stiefel Conjugate Gradient (CG) recurrence for $A x = b$, residual orthogonality and $A$-conjugacy, Krylov polynomial energy optimality, exact finite termination in at most $|\mathrm{spec}(A)| \le |I|$ steps, sharp Chebyshev and exponential convergence bounds, and concrete finite-dimensional witnesses. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.NumericalAnalysis.LinearAlgebra.spdEnergyInner`, `PaperLib.NumericalAnalysis.LinearAlgebra.spdEnergyNorm`: $A$-energy bilinear pairing and energy norm on `EuclideanSpace ℝ I`.
- `PaperLib.NumericalAnalysis.LinearAlgebra.krylovSubspace`: order-$k$ Krylov subspace $\mathcal{K}_k(A, r_0)$ on `EuclideanSpace ℝ I`.
- `PaperLib.NumericalAnalysis.LinearAlgebra.hsCGIterate`, `PaperLib.NumericalAnalysis.LinearAlgebra.hsCGResidual`, `PaperLib.NumericalAnalysis.LinearAlgebra.hsCGDir`, `PaperLib.NumericalAnalysis.LinearAlgebra.hsCGAlpha`, `PaperLib.NumericalAnalysis.LinearAlgebra.hsCGBeta`: Hestenes–Stiefel CG iterates, residuals, search directions, step lengths, and conjugation scalars.

**Main results**

- `PaperLib.NumericalAnalysis.LinearAlgebra.spdEnergyInner_symm`, `PaperLib.NumericalAnalysis.LinearAlgebra.spdEnergyInner_self_pos`, `PaperLib.NumericalAnalysis.LinearAlgebra.abs_spdEnergyInner_le_mul_spdEnergyNorm_of_posSemidef`, `PaperLib.NumericalAnalysis.LinearAlgebra.abs_spdEnergyInner_le_mul_spdEnergyNorm`, `PaperLib.NumericalAnalysis.LinearAlgebra.spdEnergyNorm_add_sq_of_orthog`, `PaperLib.NumericalAnalysis.LinearAlgebra.spdEnergyNorm_parallelogram`, `PaperLib.NumericalAnalysis.LinearAlgebra.spdEnergyNorm_sandwich_of_eigenvalues_mem_Icc`: $A$-energy geometry and two-sided spectral equivalence with the Euclidean norm.
- `PaperLib.NumericalAnalysis.LinearAlgebra.hsCGIterate_succ`, `PaperLib.NumericalAnalysis.LinearAlgebra.hsCGResidual_succ`, `PaperLib.NumericalAnalysis.LinearAlgebra.hsCGDir_succ`, `PaperLib.NumericalAnalysis.LinearAlgebra.hsCGDir_conjugate`, `PaperLib.NumericalAnalysis.LinearAlgebra.hsCGResidual_orthogonal`, `PaperLib.NumericalAnalysis.LinearAlgebra.span_hsCGDir_eq_krylovSubspace`: Hestenes–Stiefel recurrence laws, $A$-conjugacy, residual orthogonality, and Krylov span identification.
- `PaperLib.NumericalAnalysis.LinearAlgebra.hsCG_krylov_energy_isLeast`, `PaperLib.NumericalAnalysis.LinearAlgebra.cg_finite_termination`, `PaperLib.NumericalAnalysis.LinearAlgebra.cg_chebyshev_error_bound`, `PaperLib.NumericalAnalysis.LinearAlgebra.cg_chebyshev_error_bound_condNum`, `PaperLib.NumericalAnalysis.LinearAlgebra.cg_exponential_error_bound`, `PaperLib.NumericalAnalysis.LinearAlgebra.cg_exponential_error_bound_condNum`: Krylov polynomial energy optimality, finite termination in $|\mathrm{spec}(A)| \le |I|$ steps, and Chebyshev/exponential convergence bounds.
- `PaperLib.NumericalAnalysis.LinearAlgebra.exists_cg_spectrum_termination_fin_three`, `PaperLib.NumericalAnalysis.LinearAlgebra.exists_nondiag_spd_cg_orthogonality_fin_two`: concrete `Fin 3` and `Fin 2` non-vacuity and sharpness witnesses.

**Sources**: [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*


### Unreduced Conjugate Residual Method, MINRES Equivalence, and LPC Certificates

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.ConjugateResidual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/ConjugateResidual.lean) · 43 public theorems · 5 definitions · 1,198 lines

This module develops the real symmetric Conjugate Residual (CR) iteration for solving or approximately solving $H d = -g$ with $H \in \mathbb{R}^{I \times I}$ symmetric (`H.IsHermitian`):

1. **CR recurrence (`Matrix.CRState`, `Matrix.crStep`, `Matrix.crState`)**: initialization $d^{(0)} = 0$, $r^{(0)} = y^{(0)} = -g$, step scalars $\zeta_t$ and $\beta_t$, unconditional residual identity $r^{(t)} = -(H d^{(t)} + g)$, and Krylov subspace containment.
2. **Orthogonality and MINRES equivalence**: whenever $\langle r^{(i)}, H r^{(i)} \rangle \neq 0$ for all $i < t$, the search directions $\{H y^{(i)}\}_{i < t}$ are orthogonal and linearly independent, the Krylov subspaces coincide with the spans of $\{y^{(i)}\}_{i < t}$ and $\{r^{(i)}\}_{i < t}$, $d^{(t)}$ uniquely minimizes $\|H d + g\|_2$ over $\mathcal{K}_t(H, g)$ (MINRES equivalence), and $\langle r^{(t)}, g \rangle = -\|r^{(t)}\|_2^2$.
3. **Positive-curvature monotonicity, descent, and PSD bounds**: when $\langle r^{(i)}, H r^{(i)} \rangle > 0$ for all $i < t$, all step sizes are positive, $\|d^{(s)}\|_2 \le \|d^{(t)}\|_2$ for $s \le t$, and $\langle g, d^{(s)} \rangle + \langle d^{(s)}, H d^{(s)} \rangle \le 0$. For positive semidefinite $H$ and $g \in \mathrm{range}(H)$, CR terminates in at most $|I|$ steps at $-H^+ g$, yielding the universal norm bound $\|d^{(t)}\|_2 \le \|H^+ g\|_2$.
4. **Limited Positive Curvature (LPC) certificate**: if $\langle r^{(i)}, H r^{(i)} \rangle > M \sigma \|r^{(i)}\|_2^2$ for $i \le t$ with $t + 1 \le M$ and $\sigma > 0$, then $H$ is $\sigma$-strongly positive definite on $\mathcal{K}_{t+1}(H, g)$.
5. **Concrete `Fin 2` and `Fin 3` witnesses**: positive-definite exact termination witness, indefinite LPC-triggered negative-curvature witness, and lucky-breakdown witness.

**Main declarations**

- `Matrix.CRState`, `Matrix.crStep`, `Matrix.crState`, `Matrix.crZeta`, `Matrix.crBeta`.
- `Matrix.crState_r_eq`, `Matrix.crState_d_mem_krylovSubspace`, `Matrix.crState_r_mem_krylovSubspace`, `Matrix.crState_y_mem_krylovSubspace`.
- `Matrix.crState_Hy_ne_zero`, `Matrix.crState_zeta_ne_zero`, `Matrix.inner_crState_r_Hy_eq_zero`, `Matrix.inner_crState_r_Hr_eq_zero`, `Matrix.inner_crState_Hy_Hy_eq_zero`, `Matrix.inner_crState_r_Hy_eq_self`.
- `Matrix.krylovSubspace_eq_span_crState_r`, `Matrix.krylovSubspace_eq_span_crState_y`, `Matrix.linearIndependent_crState_Hy`, `Matrix.isLeast_norm_linearResidual_crState`, `Matrix.inner_crState_r_g_eq_neg_norm_sq`.
- `Matrix.crState_norm_d_mono`, `Matrix.crState_inner_g_d_add_quad_nonpos`, `Matrix.PosSemidef.crState_eq_pinv_of_inner_eq_zero`, `Matrix.PosSemidef.norm_crState_d_le_pinv`, `Matrix.crState_strongPosDef_on_krylovSubspace`.
- `Matrix.exists_crState_posDef_fin2_witness`, `Matrix.exists_crState_indef_lpc_fin2_witness`, `Matrix.exists_crState_psd_breakdown_fin3_witness`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Stiefel 1955](https://doi.org/10.1007/bf02564277), *Relaxationsmethoden bester Strategie zur Lösung linearer Gleichungssysteme*; [Paige & Saunders 1975](https://doi.org/10.1137/0712047), *Solution of Sparse Indefinite Systems of Linear Equations*; [Royer, O’Neill & Wright 2019](https://doi.org/10.1007/s10107-019-01362-7), *A Newton-CG algorithm with complexity guarantees for smooth unconstrained optimization*


### Coupled Orthogonal Hessenberg Reductions

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.CoupledHessenberg.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/CoupledHessenberg/Basic.lean) · 24 public theorems · 2 definitions · 1,074 lines

This module develops the foundational coupled orthogonal Hessenberg reduction theory for rectangular matrix pairs $(A, B)$ with $A \in \mathbb{K}^{I \times J}$ and $B \in \mathbb{K}^{J \times I}$:

1. **Predicates & bridges (`Matrix.IsCoupledHessenberg`, `Matrix.IsRectCoupledHessenberg`)**: coupled Arnoldi-type recurrences $A U = V H + h_{\mathrm{next}} v_{\mathrm{next}} e_{k-1}^*$ and $B V = U F + f_{\mathrm{next}} u_{\mathrm{next}} e_{k-1}^*$, rectangular $(k + 1) \times k$ form $A U_k = V_{k+1} H_{k+1,k}$ and $B V_k = U_{k+1} F_{k+1,k}$, Galerkin projections $V^* A U = H$ and $U^* B V = F$, and two-way bridges between square and rectangular forms.
2. **Prefix restriction & adjoint tridiagonalization**: leading-$j$ prefix restrictions (`IsCoupledHessenberg.prefix`, `IsRectCoupledHessenberg.prefix`) and the Saunders–Simon–Yip adjoint specialization $B = A^* \implies F = H^*$ with tridiagonal $H$ and $F$.
3. **Constructive `RCLike` existence**: constructive inductive existence from arbitrary prescribed unit starting vectors (`exists_isCoupledHessenberg_of_unit`, `exists_isRectCoupledHessenberg_of_unit`, `exists_coupled_hessenberg`), handling arbitrary breakdowns, together with active non-adjoint and adjoint `[Nontrivial]` witnesses.

**Main declarations**

- `Matrix.IsCoupledHessenberg`, `Matrix.isCoupledHessenberg_def`, `Matrix.isCoupledHessenberg_iff`, `Matrix.IsRectCoupledHessenberg`, `Matrix.isRectCoupledHessenberg_def`, `Matrix.isRectCoupledHessenberg_iff`.
- `Matrix.IsCoupledHessenberg.conjTranspose_V_mul_A_mul_U`, `Matrix.IsCoupledHessenberg.conjTranspose_U_mul_B_mul_V`, `Matrix.IsCoupledHessenberg.mul_U_eq_of_eq_zero`, `Matrix.IsCoupledHessenberg.mul_V_eq_of_eq_zero`, `Matrix.IsRectCoupledHessenberg.conjTranspose_V_mul_A_mul_U`, `Matrix.IsRectCoupledHessenberg.conjTranspose_U_mul_B_mul_V`, `Matrix.IsRectCoupledHessenberg.conjTranspose_firstCols_V_mul_A_mul_U`, `Matrix.IsRectCoupledHessenberg.conjTranspose_firstCols_U_mul_B_mul_V`.
- `Matrix.IsRectCoupledHessenberg.isCoupledHessenberg`, `Matrix.IsCoupledHessenberg.exists_isRectCoupledHessenberg`, `Matrix.IsCoupledHessenberg.prefix`, `Matrix.IsRectCoupledHessenberg.prefix`, `Matrix.IsCoupledHessenberg.eq_conjTranspose_and_isTridiagonal_of_eq_conjTranspose`, `Matrix.IsRectCoupledHessenberg.topSquare_eq_conjTranspose_and_isTridiagonal`.
- `Matrix.exists_isCoupledHessenberg_of_unit`, `Matrix.exists_coupled_hessenberg`, `Matrix.exists_isRectCoupledHessenberg_of_unit`.
- `Matrix.exists_isCoupledHessenberg_and_not_fin_three`, `Matrix.exists_isRectCoupledHessenberg_and_not_fin_two`, `Matrix.exists_isCoupledHessenberg_conjTranspose_tridiagonal_fin_three`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Golub & Kahan 1965](https://doi.org/10.1137/0702016), *Calculating the Singular Values and Pseudo-Inverse of a Matrix*


### Paige Interleaving, Block-Arnoldi Equivalence, and Krylov Containment

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.CoupledHessenberg.BlockArnoldi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/CoupledHessenberg/BlockArnoldi.lean) · 48 public theorems · 8 definitions · 1,129 lines

This module develops Paige interleaving and the equivalence between coupled orthogonal Hessenberg reductions of `(A, B)` and regularized `2`-block Arnoldi decompositions of the saddle-point/ augmented matrix `[[lam • 1, A], [B, mu • 1]]`:

1. **Paige interleaving & block-matrix algebra (`Matrix.paigeEquiv`, `Matrix.paigePerm`, `Matrix.paigeMatrix`, `Matrix.interleaveMat`, `Matrix.blockHessenberg`, `Matrix.blockRegShift`)**: explicit bijection `Fin k ⊕ Fin k ≃ Fin (2 * k)`, unitary permutation matrix `P_k`, interleaving factorization `diag(V, U) P_k = W_k`, and conjugation of off-diagonal and regularized block matrices into `2 × 2` block upper-Hessenberg form.
2. **Block-Arnoldi equivalence, residual reduction, & Krylov containment (`Matrix.IsBlockUpperHessenberg`, `Matrix.IsBlockArnoldi`)**: two-way equivalence between `IsRectCoupledHessenberg A B V U H F` and `IsBlockArnoldi 2 [[lam • 1, A], [B, mu • 1]]`, automatic checkerboard sparsity of interleaved projections, Euclidean residual norm transfer, Krylov subspace inclusion `K_k(K, (b, c)) ≤ range W_k`, and residual domination over single-vector GMRES, together with `[Nontrivial]` witnesses.

**Main declarations**

- `Matrix.paigeEquiv`, `Matrix.paigeEquiv_def`, `Matrix.paigePerm`, `Matrix.paigePerm_def`, `Matrix.paigePerm_apply_lt`, `Matrix.paigePerm_apply_ge`, `Matrix.paigePerm_symm_two_mul`, `Matrix.paigePerm_symm_two_mul_add_one`, `Matrix.paigeMatrix`, `Matrix.paigeMatrix_def`, `Matrix.paigeMatrix_isUnitaryCols`, `Matrix.interleaveMat`, `Matrix.interleaveMat_def`, `Matrix.interleaveMat_isUnitaryCols`, `Matrix.isUnitaryCols_of_interleaveMat`, `Matrix.blockHessenberg`, `Matrix.blockHessenberg_def`, `Matrix.blockRegShift`, `Matrix.blockRegShift_def`, `Matrix.fromBlocks_mul_paigeMatrix`, `Matrix.paigeMatrix_conjTranspose_mul_fromBlocks_offDiag`, `Matrix.paigeMatrix_conjTranspose_mul_fromBlocks_reg`, `Matrix.paigeMatrix_conjTranspose_mul_fromBlocks_rectReg`.
- `Matrix.IsBlockUpperHessenberg`, `Matrix.isBlockUpperHessenberg_def`, `Matrix.isBlockUpperHessenberg_two_blockHessenberg_add`, `Matrix.IsBlockArnoldi`, `Matrix.isBlockArnoldi_def`, `Matrix.IsBlockArnoldi.conjTranspose_mul_mul`, `Matrix.IsRectCoupledHessenberg.isBlockArnoldi`, `Matrix.isBlockArnoldi_interleaveMat_iff_isRectCoupledHessenberg`, `Matrix.sparsity_of_mul_interleaveMat_eq`, `Matrix.IsBlockArnoldi.linearResidual_eq`, `Matrix.IsBlockArnoldi.norm_linearResidual_eq`, `Matrix.IsBlockArnoldi.forall_norm_linearResidual_le_iff_isLeastSquaresSol`, `Matrix.IsCoupledHessenberg.krylovSubspace_le_range_interleaveMat`, `Matrix.IsUnitaryCols.norm_toLp_mulVec`, `Matrix.IsRectCoupledHessenberg.norm_linearResidual_le_of_mem_krylovSubspace`, `Matrix.IsRectCoupledHessenberg.norm_linearResidual_le_norm_sub_gmresIterate`.
- `Matrix.exists_isBlockUpperHessenberg_and_not_fin_four`, `Matrix.exists_isBlockArnoldi_and_not_fin_two`, `Matrix.exists_blockArnoldi_strict_krylov_containment_fin_two`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Arnoldi 1951](https://doi.org/10.1090/qam/42792), *The principle of minimized iterations in the solution of the matrix eigenvalue problem*


### Four-Step Signed Givens Elimination and Coupled Block-Hessenberg QR

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.CoupledHessenberg.GivensQR` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/CoupledHessenberg/GivensQR.lean) · 16 public theorems · 6 definitions · 887 lines

This module develops four-step signed planar Givens QR elimination for coupled block-Hessenberg matrices over any `RCLike` scalar field (`ℝ` or `ℂ`):

1. **Signed planar Givens transformations (`Matrix.givensReflection`)**: determinant-`-1` unitary `2 × 2` Givens transformations with real nonnegative target entry (genuine orthogonal reflections over `ℝ`).
2. **Four-step Givens elimination (`Matrix.fourGivensElim`)**: elimination of the coupled `4 × 2` block-Hessenberg column pair `[[r₁₁, r₁₂], [r₂₁, r₂₂], [0, h], [f, 0]]` into upper-trapezoidal form with nonnegative real diagonal entries using four determinant-`-1` unitary Givens steps on rows `(0, 1)`, `(0, 3)`, `(1, 2)`, `(1, 3)`, together with exact diagonal norm bounds (`‖f‖ ≤ RCLike.re (R 0 0)` and `‖h‖ ≤ RCLike.re (R 1 1)`).
3. **Inductive coupled block-Hessenberg QR (`Matrix.IsCoupledBlockHessenberg`)**: inductive QR factorization `M = Q * R` of `(2 * (k + 1)) × (2 * k)` coupled block-Hessenberg matrices (including `blockHessenberg H F + blockRegShift (k + 1) k lam mu`) and residual norm preservation `‖z - M y‖₂ = ‖Qᴴ z - R y‖₂`.

**Main declarations**

- `Matrix.givensReflection`, `Matrix.givensReflection_def`, `Matrix.givensReflection_mem_unitaryGroup`, `Matrix.det_givensReflection`, `Matrix.givensReflection_mulVec`, `Matrix.givensReflection_mul`.
- `Matrix.fourGivensElim`, `Matrix.fourGivensElim_def`, `Matrix.fourGivensElim_fst_mem_unitaryGroup`, `Matrix.fourGivensElim_mul`, `Matrix.fourGivensElim_snd_isUpperTrapezoidal`, `Matrix.fourGivensElim_snd_diag_bounds`.
- `Matrix.IsCoupledBlockHessenberg`, `Matrix.isCoupledBlockHessenberg_def`, `Matrix.isCoupledBlockHessenberg_iff`, `Matrix.isCoupledBlockHessenberg_blockHessenberg_add`, `Matrix.exists_qr_of_isCoupledBlockHessenberg`, `Matrix.norm_sub_eq_of_qr_factorization`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*


### Hestenes–Stiefel Energy Decomposition for Conjugate Gradients and SPD Loewner Inversion

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.EnergyDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/EnergyDecomposition.lean) · 33 public theorems · 2 definitions · 506 lines

For a Hermitian positive definite matrix $A \in M_{I \times I}(\mathbb{K})$ over `[RCLike 𝕜]`, the Conjugate Gradient (CG) and Preconditioned Conjugate Gradient (PCG) methods satisfy the Hestenes–Stiefel Pythagorean energy decomposition (Hestenes & Stiefel 1952; Golub & Meurant; Strakoš & Tichý): each step increment $x_{m+1} - x_m$ is $A$-orthogonal to the updated error $A^{-1} b - x_{m+1}$, so $\|A^{-1} b - x_0\|_A^2$ telescopes into the cumulative squared step norms plus $\|A^{-1} b - x_i\|_A^2$. For $x_0 = 0$, the cumulative step-norm sum equals $\mathrm{Re}\langle b, x_i \rangle = \|x_i\|_A^2$ and monotonically underestimates $\mathrm{Re}\langle b, A^{-1} b \rangle = \|A^{-1} b\|_A^2$. We also prove Loewner-order quadratic-form inversion for Hermitian positive definite operators via operator square roots.

**Main declarations**

- `Matrix.cgEnergyStepSum`, `Matrix.pcgEnergyStepSum`, `Matrix.pcgEnergyStepSum_eq_cgEnergyStepSum_pcgPrecondMatrix`.
- `Matrix.inner_mul_cgIterate_step_sub_eq_zero`, `Matrix.energyNorm_cgIterate_sub_sq_eq_add`, `Matrix.energyNorm_cgIterate_telescoping`, `Matrix.energyNorm_inv_eq_cgEnergyStepSum_add`, `Matrix.cgEnergyStepSum_le_energyNorm_sq`, `Matrix.re_inner_inv_eq_energyNorm_sq`, `Matrix.re_inner_cgIterate_zero_eq_energyNorm_sq`, `Matrix.re_inner_cgIterate_zero_eq_cgEnergyStepSum`, `Matrix.cgEnergyStepSum_eq_energyNorm_sq_of_card_le`.
- `Matrix.energyNorm_pcgIterate_telescoping`, `Matrix.energyNorm_inv_eq_pcgEnergyStepSum_add`, `Matrix.pcgEnergyStepSum_le_energyNorm_sq`, `Matrix.pcgIterate_eq_of_card_le`, `Matrix.re_inner_pcgIterate_zero_eq_energyNorm_sq`, `Matrix.re_inner_pcgIterate_zero_eq_pcgEnergyStepSum`, `Matrix.pcgEnergyStepSum_eq_energyNorm_sq_of_card_le`.
- `Matrix.PosDef.inner_inv_le_of_inner_le`, `Matrix.PosDef.inner_inv_bounds_of_inner_bounds`, `Matrix.PosDef.dotProduct_inv_mulVec_le`, `Matrix.PosDef.dotProduct_inv_mulVec_bounds`.
- `Matrix.exists_cgIterate_strict_underestimate_fin_two`.

**Sources**: [Golub & Meurant 2009](https://doi.org/10.1515/9781400833887), *Matrices, Moments and Quadrature with Applications*; [Liesen & Strakos 2012](https://doi.org/10.1093/acprof:oso/9780199655410.001.0001), *Krylov Subspace Methods: Principles and Analysis*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Hestenes & Stiefel 1952](https://doi.org/10.6028/jres.049.044), *Methods of conjugate gradients for solving linear systems*; [Meurant & Strakoš 2006](https://doi.org/10.1017/s096249290626001x), *The Lanczos and conjugate gradient algorithms in finite precision arithmetic*


### Flexible Conjugate Gradients and Notay Convergence Theory

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.FcgConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/FcgConvergence.lean) · 34 public theorems · 6 definitions · 1,384 lines

For a finite real symmetric positive definite matrix $A \in M_{I \times I}(\mathbb{R})$, a general (possibly nonlinear) preconditioner $\mathcal{P} : \ell^2(I, \mathbb{R}) \to \ell^2(I, \mathbb{R})$, and a truncation window schedule $m : \mathbb{N} \to \mathbb{N}$, this module develops:

1. **Flexible Conjugate Gradient (FCG) recurrence and truncation schedule**: the cyclic window schedule `Matrix.fcgTruncWindow` and the FCG iterates `Matrix.fcgIterate`, residuals `Matrix.fcgResidual`, preconditioned directions `Matrix.fcgPrecondDir`, and $A$-reorthogonalized search directions `Matrix.fcgDir`.
2. **Unconditional orthogonality and energy descent (`m 0 = 0`, `m (k + 1) ≤ m k + 1`)**: local $A$-conjugacy $\langle p_j, A p_k \rangle = 0$ and residual orthogonality $\langle p_j, r_k \rangle = 0$ for $j \in [k - m_k, k)$, the inner-product identity $\langle p_i, r_i \rangle = \langle w_i, r_i \rangle$, direction energy bound $\|p_i\|_A \le \|w_i\|_A$, and monotone descent of $\|u_k - u_*\|_A$.
3. **Notay's (2000) FCG convergence theorem**: whenever $\|w_i - B^{-1} r_i\|_B \le \varepsilon_i \|B^{-1} r_i\|_B$ ($0 \le \varepsilon_i < 1$) for an SPD reference preconditioner $B > 0$, combining orthogonality with the perturbed Kantorovich inequality yields explicit energy-norm contraction bounds with $\kappa_2(B^{-1/2} A B^{-1/2})\gamma_{\mathrm{sharp}}(\varepsilon_i)$, $\kappa_2(B^{-1/2} A B^{-1/2})\gamma(\varepsilon_i)$, and $\kappa_2(B^{-1} A)\gamma(\varepsilon_i)$, including specialization to `Matrix.fcgTruncWindow`.
4. **Equivalence with standard Conjugate Gradients (`P = id`, `m k = k`)**: `Matrix.fcgIterate_id_eq_cgIterate`.
5. **Non-vacuity and window-nesting counterexample witnesses**: a nonlinear non-additive preconditioner witness on `Fin 2` and a `Fin 3` witness showing that dropping `m (k + 1) ≤ m k + 1` violates Notay's contraction bound.

**Main declarations**

- `Matrix.fcgTruncWindow`, `Matrix.fcgTruncWindow_def`, `Matrix.fcgTruncWindow_zero`, `Matrix.fcgTruncWindow_le`, `Matrix.fcgTruncWindow_succ_le`, `Matrix.fcgTruncWindow_eq_self`.
- `Matrix.fcgIterate`, `Matrix.fcgResidual`, `Matrix.fcgPrecondDir`, `Matrix.fcgDir`, `Matrix.fcgIterate_def`, `Matrix.fcgResidual_def`, `Matrix.fcgPrecondDir_def`, `Matrix.fcgDir_def`, `Matrix.fcgIterate_zero`, `Matrix.fcgResidual_zero`, `Matrix.fcgResidual_eq`, `Matrix.fcgPrecondDir_eq`, `Matrix.fcgDir_eq`, `Matrix.fcgIterate_succ`, `Matrix.fcgResidual_succ`, `Matrix.fcgIterate_add_const`.
- `Matrix.fcgResidual_eq_sub`, `Matrix.fcgResidual_eq_mulVec_sub`, `Matrix.inner_fcgDir_toEuclideanLin_fcgDir_eq_zero`, `Matrix.inner_fcgDir_fcgResidual_eq_zero`, `Matrix.inner_fcgDir_fcgResidual_eq`, `Matrix.energyNorm_fcgDir_le`, `Matrix.sq_energyNorm_fcgIterate_sub_succ`, `Matrix.energyNorm_fcgIterate_sub_antitone`.
- `Matrix.fcg_energyNorm_sub_le`, `Matrix.fcg_energyNorm_sub_le_notay`, `Matrix.fcg_energyNorm_ratio_le_notay`, `Matrix.fcg_energyNorm_sub_le_l2CondNumber`, `Matrix.fcg_trunc_energyNorm_sub_le_notay`.
- `Matrix.fcgIterate_sub_mem_krylovSubspace`, `Matrix.fcgIterate_id_eq_cgIterate`.
- `Matrix.exists_fcg_nonlinear_convergence_fin_two`, `Matrix.exists_fcg_unconstrained_window_counterexample_fin_three`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [van der Vorst 2003](https://doi.org/10.1017/cbo9780511615115), *Iterative Krylov Methods for Large Linear Systems*; [Notay 2000](https://doi.org/10.1137/s1064827599362314), *Flexible Conjugate Gradients*


### Constructive Flexible Arnoldi Iteration and Smoothness in Parameters

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.FlexArnoldi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/FlexArnoldi.lean) · 29 public theorems · 8 definitions · 1,001 lines

Develops the constructive nonlinear-preconditioner Modified Gram–Schmidt flexible Arnoldi iteration on `EuclideanSpace 𝕜 I`, non-breakdown realization, reduction to right-preconditioned standard Arnoldi, `ContDiffAt ℝ n` smoothness of the flexible Arnoldi factors and Givens sines under non-breakdown alone, and concrete `Fin 3` benchmark and sharpness witnesses:

1. **Constructive flexible MGS Arnoldi (`PaperLib.Matrix.flexArnoldiVec`, `PaperLib.Matrix.flexArnoldiColCoeff`, `PaperLib.Matrix.flexArnoldiRes`, `PaperLib.Matrix.flexArnoldiSubdiag`, `PaperLib.Matrix.flexArnoldiZ`, `PaperLib.Matrix.flexArnoldiV`, `PaperLib.Matrix.flexArnoldiH`, `PaperLib.Matrix.arnoldiGivensSines`)**: unconditional upper-Hessenberg structure, `A * Z = V * H`, initial vector alignment `r₀ = ‖r₀‖ • V e₀`, nonnegative real Arnoldi–Givens sines, orthonormal columns and realization of `Matrix.IsFlexibleArnoldi` together with `IsUnit (hessenbergGivensR H).topSquare` and strictly positive Givens sines under non-breakdown, and exact reduction to `arnoldiVec (A * M)` for fixed linear right preconditioners `N = M.toEuclideanLin`.
2. **Smoothness in parameters (`PaperLib.Matrix.contDiffAt_flexArnoldi`, `PaperLib.Matrix.contDiffAt_arnoldiGivensSines`, `PaperLib.Matrix.contDiffAt_norm_arnoldiGivensSines`)**: over `ℝ`, for any `ContDiffAt ℝ n` parameter-dependent nonlinear preconditioner family `N`, non-breakdown at `θ₀` (`∀ j < m, flexArnoldiSubdiag A (N θ₀) r₀ j ≠ 0`) implies `ContDiffAt ℝ n` regularity of `V`, `Z`, `H` (entrywise and under `Matrix.Norms.L2Operator`) as well as of `arnoldiGivensSines` and `‖arnoldiGivensSines‖`.
3. **Witnesses (`PaperLib.Matrix.exists_smooth_nonlinear_flexArnoldi_fin_three`, `PaperLib.Matrix.exists_qrRatio_breakdown_counterexample`)**: `C^∞` nonlinear flexible Arnoldi benchmark on `Fin 3` with exact Givens sines `1 / √2` and `√(2 / 3)`, and sharpness counterexample for vanishing prefix bottom-first-column entry in `norm_hessenbergGivensQ_last_zero_div`.

**Main definitions**

- `PaperLib.Matrix.flexArnoldiVec`, `PaperLib.Matrix.flexArnoldiColCoeff`, `PaperLib.Matrix.flexArnoldiRes`, `PaperLib.Matrix.flexArnoldiSubdiag`, `PaperLib.Matrix.flexArnoldiZ`, `PaperLib.Matrix.flexArnoldiV`, `PaperLib.Matrix.flexArnoldiH`, `PaperLib.Matrix.arnoldiGivensSines`: constructive MGS flexible Arnoldi sequence, matrices, and Arnoldi–Givens sines.

**Main results**

- `PaperLib.Matrix.isRectUpperHessenberg_flexArnoldiH`, `PaperLib.Matrix.mul_flexArnoldiZ_eq`, `PaperLib.Matrix.smul_flexArnoldiV_single_zero`, `PaperLib.Matrix.arnoldiGivensSines_nonneg`, `PaperLib.Matrix.orthonormal_flexArnoldiVec`, `PaperLib.Matrix.isFlexibleArnoldi_flexArnoldi`, `PaperLib.Matrix.isUnit_hessenbergGivensR_flexArnoldiH`, `PaperLib.Matrix.arnoldiGivensSines_pos`, `PaperLib.Matrix.flexArnoldi_linear_eq_arnoldi`: algebraic structure, non-breakdown realization, and linear right-preconditioner reduction.
- `PaperLib.Matrix.contDiffAt_flexArnoldi`, `PaperLib.Matrix.contDiffAt_arnoldiGivensSines`, `PaperLib.Matrix.contDiffAt_norm_arnoldiGivensSines`: `C^n` parameter smoothness under non-breakdown alone.
- `PaperLib.Matrix.exists_smooth_nonlinear_flexArnoldi_fin_three`, `PaperLib.Matrix.exists_qrRatio_breakdown_counterexample`: `Fin 3` nonlinear benchmark and QR ratio breakdown sharpness.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [van der Vorst 2003](https://doi.org/10.1017/cbo9780511615115), *Iterative Krylov Methods for Large Linear Systems*; [Saad 1993](https://doi.org/10.1137/0914028), *A Flexible Inner-Outer Preconditioned GMRES Algorithm*


### Flexible Arnoldi Decompositions and Flexible GMRES (FGMRES)

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.FlexibleGMRES` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/FlexibleGMRES.lean) · 42 public theorems · 4 definitions · 650 lines

Algebraic and Euclidean foundations for Saad's (1993) Flexible GMRES (FGMRES) method with iteration-dependent right preconditioning:

1. **Variable-preconditioned search-direction basis and flexible Arnoldi decompositions (`Matrix.varPrecondBasis`, `Matrix.IsFlexibleArnoldi`)**: columnwise preconditioned search directions $Z = [B_0 v_0, \dots, B_{m-1} v_{m-1}]$, flexible Arnoldi relation $A Z = V H$ with orthonormal columns $V^* V = I_{m+1}$ and rectangular upper Hessenberg $H$, exact bridges from unpreconditioned (`Matrix.IsRectArnoldi`) and fixed right-preconditioned Arnoldi decompositions, Galerkin Hessenberg compression $V^* (A Z) = H$, and leading-prefix closure.
2. **Exact residual factorization, least-squares optimality, and canonical FGMRES iterate (`Matrix.fgmresCoeff`, `Matrix.fgmresUpdate`)**: exact Euclidean residual reduction $\|b - A(x_0 + Z y)\|_2 = \|\beta e_0 - H y\|_2$, equivalence between residual minimization over $x_0 + \mathrm{range}(Z)$ and the $(m+1) \times m$ Hessenberg least-squares problem, minimum-norm pseudoinverse coefficients $y_{\star} = H^+(\beta e_0)$, global optimality over all search coefficients, and inner-step monotonicity across prefixes $k \le m$.
3. **Exactness, lucky breakdown, normalized restarts, and multi-cycle monotonicity**: necessary and sufficient solvability criterion for exact convergence, Saad's lucky-breakdown theorem when $H_{[m]}$ is nonsingular and the trailing subdiagonal entry $h_{m, m-1}$ vanishes, unit-norm restart normalization of nonzero residuals, two-stage and arbitrary-cycle residual monotonicity, and concrete nontrivial witnesses with genuinely varying preconditioners $B_0 \ne B_1$.

**Main declarations**

- `Matrix.varPrecondBasis`, `Matrix.varPrecondBasis_const`, `Matrix.varPrecondBasis_one`, `Matrix.submatrix_varPrecondBasis`.
- `Matrix.IsFlexibleArnoldi`, `Matrix.isFlexibleArnoldi_firstCols_iff_isRectArnoldi`, `Matrix.IsRectArnoldi.isFlexibleArnoldi`, `Matrix.IsFlexibleArnoldi.of_rightPrecond`, `Matrix.IsFlexibleArnoldi.of_varPrecond`, `Matrix.IsFlexibleArnoldi.conjTranspose_mul_mul`, `Matrix.IsFlexibleArnoldi.prefix`, `Matrix.exists_isFlexibleArnoldi_and_not_fin_two`.
- `Matrix.IsFlexibleArnoldi.linearResidual_eq`, `Matrix.IsFlexibleArnoldi.norm_linearResidual_eq`, `Matrix.IsFlexibleArnoldi.norm_linearResidual_initial`, `Matrix.IsFlexibleArnoldi.forall_norm_linearResidual_le_iff_isLeastSquaresSol`, `Matrix.IsFlexibleArnoldi.forall_norm_linearResidual_le_iff_normal_eq`.
- `Matrix.fgmresCoeff`, `Matrix.isLeastSquaresSol_fgmresCoeff`, `Matrix.norm_fgmresCoeff_le`, `Matrix.fgmresUpdate`, `Matrix.IsFlexibleArnoldi.norm_linearResidual_fgmresUpdate_le`, `Matrix.IsFlexibleArnoldi.isLeast_norm_linearResidual_fgmresUpdate`, `Matrix.IsFlexibleArnoldi.norm_linearResidual_fgmresUpdate_le_initial`, `Matrix.IsFlexibleArnoldi.norm_linearResidual_fgmresUpdate_le_prefix`.
- `Matrix.IsFlexibleArnoldi.linearResidual_fgmresUpdate_eq_zero_iff`, `Matrix.IsFlexibleArnoldi.linearResidual_fgmresUpdate_eq_zero_of_exists`, `Matrix.IsFlexibleArnoldi.linearResidual_fgmresUpdate_eq_zero_of_isUnit_topSquare`, `Matrix.IsFlexibleArnoldi.linearResidual_fgmresUpdate_eq_zero_of_subdiag_eq_zero`, `Matrix.norm_inv_norm_smul_linearResidual_and_eq`, `Matrix.sub_toEuclideanLin_eq_norm_linearResidual_smul`, `Matrix.IsFlexibleArnoldi.norm_linearResidual_fgmresUpdate_two_stage`, `Matrix.antitone_norm_linearResidual_of_fgmresUpdate_step`, `Matrix.exists_isFlexibleArnoldi_varPrecond_and_not_fin_two`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [van der Vorst 2003](https://doi.org/10.1017/cbo9780511615115), *Iterative Krylov Methods for Large Linear Systems*; [Saad 1993](https://doi.org/10.1137/0914028), *A Flexible Inner-Outer Preconditioned GMRES Algorithm*


### GMRES Minimal Residual Optimality, Bauer--Fike Bounds, and Elman Contraction

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.GMRES` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/GMRES.lean) · 11 public theorems · 1 definitions · 345 lines

For nonsingular matrices $A$, this module defines the $k$-th GMRES iterate $x_k \in x_0 + \mathcal{K}_k(A, b - A x_0)$, establishes minimal residual optimality over affine Krylov spaces and unit-normalized residual polynomials $\mathcal{P}_k^{(1)}(\mathbb{K})$, finite termination in at most $|I|$ steps, the diagonalizable Bauer--Fike residual bound, and Elman's accretive contraction estimate.

**Main declarations**

- `Matrix.gmresIterate`, `Matrix.gmresIterate_sub_mem_krylovSubspace`, `Matrix.isLeast_norm_sub_gmresIterate`, `Matrix.isLeast_residualPolySet_norm_sub_gmresIterate`, `Matrix.norm_sub_gmresIterate_eq_sInf_residualPolySet`, `Matrix.sub_toEuclideanLin_gmresIterate_eq_zero_of_card_le`, `Matrix.norm_sub_gmresIterate_le_l2CondNumber_mul_sSup`, `Matrix.le_opNorm_and_norm_sub_gmresIterate_le_of_re_inner_ge`, `Matrix.norm_sub_gmresIterate_le_rpow_of_re_inner_ge`, `Matrix.exists_gmresIterate_fin_two`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Saad & Schultz 1986](https://doi.org/10.1137/0907058), *GMRES: A Generalized Minimal Residual Algorithm for Solving Nonsymmetric Linear Systems*; [Eisenstat, Elman & Schultz 1983](https://doi.org/10.1137/0720023), *Variational Iterative Methods for Nonsymmetric Systems of Linear Equations*; [Bauer & Fike 1960](https://doi.org/10.1007/bf01386217), *Norms and exclusion theorems*


### Generalized Golub–Kahan Bidiagonalization, Hybrid Regularization, and Woodbury Updates

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.GeneralizedGolubKahan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/GeneralizedGolubKahan.lean) · 66 public theorems · 5 definitions · 958 lines

Algebraic, variational, and covariance-update theory for Generalized Golub–Kahan (`GenGK`) lower bidiagonalization, Generalized Hybrid Regularization (`GenHyBR`), and low-rank Woodbury posterior covariance approximation over `ℝ`: rectangular `(k + 1) × k` lower bidiagonal matrices (`Matrix.rectLowerBidiag`), `k`-step `R`- and `Q`-weighted decompositions (`Matrix.IsGenGolubKahan`) with prefix restriction, three-term recurrences, normal-operator Lanczos tridiagonalization, and `Module.End.krylovSubspace` containment, exact `GenHyBR` Tikhonov objective reduction and strict unique minimization (`Matrix.genHybrCoeff`, `Matrix.genHybrApprox`), and low-rank `GenGK`–Woodbury posterior covariance identity and diagonal variance reduction (`Matrix.woodburyFilterDiag`).

**Main declarations**

- `Matrix.rectLowerBidiag`, `Matrix.isLowerBidiagonal_rectLowerBidiag`, `Matrix.rectLowerBidiag_transpose`, `Matrix.rectLowerBidiag_last_row`, `Matrix.rectLowerBidiag_submatrix_prefix`.
- `Matrix.IsGenGolubKahan`, `Matrix.IsGenGolubKahan.prefix`, `Matrix.IsGenGolubKahan.compression_eq`, `Matrix.IsGenGolubKahan.lanczos_tridiag`, `Matrix.IsGenGolubKahan.col_V_mem_krylovSubspace`.
- `Matrix.genHybrCoeff`, `Matrix.genHybrApprox`, `Matrix.IsGenGolubKahan.tikhonov_objective_eq`, `Matrix.projected_tikhonov_genHybrCoeff_lt_of_ne`, `Matrix.IsGenGolubKahan.isLeast_genHybrApprox`, `Matrix.IsGenGolubKahan.genHybrApprox_objective_lt_of_ne`.
- `Matrix.woodburyFilterDiag`, `Matrix.woodbury_posterior_cov_eq`, `Matrix.posDef_woodbury_posterior_cov`, `Matrix.woodbury_posterior_cov_diag_pos`, `Matrix.woodbury_posterior_cov_diag_le`, `Matrix.exists_isGenGolubKahan_and_not_fin_two`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Chung & Saibaba 2017](https://doi.org/10.1137/16m1081968), *Generalized Hybrid Iterative Methods for Large-Scale Bayesian Inverse Problems*; [Golub & Kahan 1965](https://doi.org/10.1137/0702016), *Calculating the Singular Values and Pseudo-Inverse of a Matrix*


### Global Arnoldi Decompositions and Modified Gram–Schmidt for Matrix Operators

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.GlobalArnoldi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/GlobalArnoldi.lean) · 83 public theorems · 15 definitions · 1,450 lines

Paper-independent foundations for Global Arnoldi methods (Jbilou–Messaoudi–Sadok 1999) on matrix linear operators `L : Module.End 𝕜 (Matrix I J 𝕜)` equipped with the Frobenius inner product `⟪A, B⟫_𝕜 = (Aᴴ * B).trace` and Frobenius norm `‖A‖`:

1. **Frobenius vectorization isometry and Kronecker representation**: `Matrix.vecEuclideanEquiv` (`Matrix I J 𝕜 ≃ₗᵢ[𝕜] EuclideanSpace 𝕜 (J × I)`), columnwise Frobenius inner-product identities (`Matrix.frobenius_inner_eq_sum_cols`, `Matrix.frobenius_real_inner_eq_sum_cols_dotProduct`), and the matrix representation `Matrix.kroneckerRep` with `IsUnit` equivalence and specializations to `Matrix.mulLeftLinearMap` (`1 ⊗ₖ A`) and `Matrix.sylvesterAddLinearMap` (`kroneckerSum B A`).
2. **Frobenius-orthonormal matrix families and Global Arnoldi decompositions**: `Matrix.IsFrobeniusOrthonormal`, Pythagorean norm identities, horizontal block stacking `Matrix.blockHorizontal` and vector column stacking `Matrix.colStack`, square and rectangular Global Arnoldi decompositions (`Matrix.IsGlobalArnoldiDecomp`, `Matrix.IsGlobalRectArnoldi`), the Kronecker Block-Arnoldi identity for left multiplication, and the exact isomorphism bridge to `Matrix.IsArnoldiDecomp` and `Matrix.IsRectArnoldi` of `Matrix.kroneckerRep L`.
3. **Constructive Modified Gram–Schmidt (MGS) and projection preservation**: elementary MGS step `Matrix.mgsStep`, sweep `Matrix.mgsSweep`, coefficients `Matrix.mgsCoeff`, inductive MGS Arnoldi sequence `Matrix.arnoldiMGSSeq` / `Matrix.arnoldiMGSHess` / `Matrix.globalMGSStep`, variational `starProjection` identification, isometry invariance between Frobenius matrix MGS and vectorized Euclidean MGS, and Global Arnoldi construction by induction on the step index.

**Main declarations**

- `Matrix.vecEuclideanEquiv`, `Matrix.frobenius_inner_eq_sum_cols`, `Matrix.frobenius_real_inner_eq_sum_cols_dotProduct`, `Matrix.kroneckerRep`, `Matrix.vec_apply_eq_kroneckerRep_mulVec`, `Matrix.vecEuclideanEquiv_apply`, `Matrix.vecEuclideanEquiv_ringInverse_apply`, `Matrix.isUnit_kroneckerRep_iff`, `Matrix.kroneckerRep_mulLeftLinearMap`, `Matrix.kroneckerRep_sylvesterAddLinearMap`, `Matrix.isUnit_mulLeftLinearMap`.
- `Matrix.IsFrobeniusOrthonormal`, `Matrix.IsFrobeniusOrthonormal.norm_sq_sum_smul`, `Matrix.IsFrobeniusOrthonormal.norm_sum_smul`, `Matrix.blockHorizontal`, `Matrix.colStack`, `Matrix.colStack_conjTranspose_mul_colStack`, `Matrix.isUnitaryCols_colStack_iff`, `Matrix.IsGlobalArnoldiDecomp`, `Matrix.IsGlobalRectArnoldi`, `Matrix.IsGlobalArnoldiDecomp.mul_blockHorizontal`, `Matrix.IsGlobalRectArnoldi.mul_blockHorizontal`, `Matrix.isGlobalArnoldiDecomp_iff_isArnoldiDecomp_kroneckerRep`, `Matrix.isGlobalRectArnoldi_iff_isRectArnoldi_kroneckerRep`.
- `Matrix.mgsStep`, `Matrix.mgsSweep`, `Matrix.mgsCoeff`, `Matrix.arnoldiMGSSeq`, `Matrix.arnoldiMGSHess`, `Matrix.sub_mgsSweep_mem_span`, `Matrix.mgsSweep_inner_eq_zero_of_mem_span`, `Matrix.mgsSweep_eq_sub_starProjection`, `Matrix.arnoldiMGSSeq_orthonormal`, `Matrix.arnoldiMGSSeq_orthonormal_and_span`, `Matrix.map_arnoldiMGSSeq_and_hess`, `Matrix.globalMGSStep`, `Matrix.sub_globalMGSStep_mem_krylovSubspace`, `Matrix.globalMGSStep_inner_eq_zero_of_mem_krylovSubspace`, `Matrix.vecEuclideanEquiv_globalMGSStep_eq_sub_starProjection`, `Matrix.vecEuclideanEquiv_arnoldiMGSSeq`, `Matrix.arnoldiMGSHess_kroneckerRep`, `Matrix.isFrobeniusOrthonormal_arnoldiMGSSeq`, `Matrix.isGlobalArnoldiDecomp_arnoldiMGSSeq`, `Matrix.isGlobalRectArnoldi_arnoldiMGSSeq`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Jbilou, Messaoudi & Sadok 1999](https://doi.org/10.1016/s0168-9274(98)00094-4), *Global FOM and GMRES algorithms for matrix equations*; [Arnoldi 1951](https://doi.org/10.1090/qam/42792), *The principle of minimized iterations in the solution of the matrix eigenvalue problem*


### Variational Global GMRES, Hessenberg QR Reduction, and Restarted Cycles

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.GlobalGMRES` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/GlobalGMRES.lean) · 29 public theorems · 3 definitions · 559 lines

Domain-agnostic theory of Global GMRES (Jbilou--Messaoudi--Sadok 1999) for invertible matrix linear operators `L : Module.End 𝕜 (Matrix I J 𝕜)` equipped with the Frobenius inner product `⟪A, B⟫_𝕜 = (Aᴴ * B).trace` and Frobenius norm `‖A‖`:

1. **Variational Global GMRES iterates (`Matrix.globalGmresIterate`)**: orthogonal projection onto the mapped Krylov image `W = (L.krylovSubspace (B - L X₀) m).map L`, Krylov-affine membership, orthogonal-projection characterization, and `IsLeast` residual minimization over `X₀ + L.krylovSubspace (B - L X₀) m`.
2. **Vectorization equivalence and finite termination**: exact isometric equivalence under `Matrix.vecEuclideanEquiv 𝕜 I J` with vectorized Euclidean GMRES `Matrix.gmresIterate` for `Matrix.kroneckerRep L`, finite termination at `Module.finrank 𝕜 (L.krylovSubmodule (B - L X₀))` and `Fintype.card I * Fintype.card J`, and exact solution recovery `Ring.inverse L B`.
3. **Rectangular Global Arnoldi Hessenberg least-squares and QR reduction**: exact residual norm identity `‖B - L (X₀ + ∑ j, c j • V j.castSucc)‖ = ‖β e₀ - H c‖`, equivalence with `Matrix.IsLeastSquaresSol`, Householder QR reduction `H = Q * R`, bottom-row annihilation optimality attaining `‖(Qᴴ (β e₀)) (Fin.last k)‖`, residual monotonicity, and outer restarted Global GMRES(`m`) cycles (`Matrix.restartedGlobalGmresIterate`).

**Main declarations**

- `Matrix.globalGmresIterate`, `Matrix.exists_globalGmresIterate_proj`, `Matrix.globalGmresIterate_zero`, `Matrix.globalGmresIterate_eq_of_sub_eq_zero`, `Matrix.globalGmresIterate_zero_op`, `Matrix.globalGmresIterate_sub_mem_krylovSubspace`, `Matrix.isLeast_norm_sub_globalGmresIterate`, `Matrix.norm_sub_globalGmresIterate_le`, `Matrix.antitone_norm_sub_globalGmresIterate`, `Matrix.norm_sub_globalGmresIterate_le_initial`.
- `Matrix.vecEuclideanEquiv_globalGmresIterate`, `Matrix.sub_globalGmresIterate_eq_zero_of_finrank_krylovSubmodule_le`, `Matrix.sub_globalGmresIterate_eq_zero_of_finrank_le`, `Matrix.sub_globalGmresIterate_eq_zero_of_card_le`, `Matrix.globalGmresIterate_eq_ringInverse_of_card_le`.
- `Matrix.IsGlobalRectArnoldi.sub_sum_smul_eq`, `Matrix.IsGlobalRectArnoldi.norm_sub_eq`, `Matrix.IsGlobalRectArnoldi.forall_norm_sub_le_iff_isLeastSquaresSol`, `Matrix.IsGlobalRectArnoldi.norm_sub_eq_qr`, `Matrix.IsGlobalRectArnoldi.forall_norm_sub_le_iff_qr`, `Matrix.IsGlobalRectArnoldi.isLeastSquaresSol_of_qr_topSquare`, `Matrix.IsGlobalRectArnoldi.exists_qr_solve`.
- `Matrix.restartedGlobalGmresIterate`, `Matrix.restartedGlobalGmresIterate_def`, `Matrix.restartedGlobalGmresIterate_zero`, `Matrix.restartedGlobalGmresIterate_succ`, `Matrix.restartedGlobalGmresIterate_one`, `Matrix.restartedGlobalGmresIterate_zero_restart`, `Matrix.restartedGlobalGmresIterate_add`, `Matrix.antitone_norm_sub_restartedGlobalGmresIterate`, `Matrix.norm_sub_restartedGlobalGmresIterate_le_initial`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Jbilou, Messaoudi & Sadok 1999](https://doi.org/10.1016/s0168-9274(98)00094-4), *Global FOM and GMRES algorithms for matrix equations*; [Saad & Schultz 1986](https://doi.org/10.1137/0907058), *GMRES: A Generalized Minimal Residual Algorithm for Solving Nonsymmetric Linear Systems*


### Golub–Kahan Lower Bidiagonalization and Craig's Method

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.GolubKahan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/GolubKahan.lean) · 40 public theorems · 4 definitions · 682 lines

Algebraic foundations for Golub–Kahan lower bidiagonalization and Craig's method for rectangular and square linear systems:

1. **Square lower bidiagonal matrices (`Matrix.lowerBidiag`)**: entrywise constructor with main diagonal `α : Fin k → R` and first subdiagonal `β : Fin (k - 1) → R`, transpose duality with `Matrix.upperBidiag`, lower bidiagonality (`Matrix.IsLowerBidiagonal`), determinant and unit characterizations, and eigenaction of `lowerBidiag α β` and `(lowerBidiag α β)⁻¹` on the last standard basis vector `Pi.single ⟨k - 1, Nat.sub_one_lt_of_lt hk⟩ 1`.
2. **Craig's forward-substitution coefficients (`Matrix.craigCoeff`)**: recursive solver for `lowerBidiag α β *ᵥ z = β₁ • Pi.single ⟨0, hk⟩ 1` over a field, nonvanishing under nonzero inputs, restriction compatibility across leading prefixes, and unique solution characterization.
3. **Golub–Kahan lower bidiagonalization (`Matrix.IsGolubKahanBidiag`)**: canonical `Prop` predicate for `k`-step orthonormal lower bidiagonalization of `A : Matrix (Fin m) (Fin n) ℝ` starting from `r₀`, together with projection lemmas and restriction to any leading `j ≤ k` steps.
4. **Craig's method iterates, residual factorization, and projected normal-equation step (`Matrix.craigIterate`)**: rank-1 iterate recurrence, exact residual factorization `b - A *ᵥ x_k = -(ζ_{k-1} * βNext) • uNext`, Petrov–Galerkin residual orthogonality `Uᵀ *ᵥ (b - A *ᵥ x_k) = 0`, Gram matrix factorization and invertibility, equivalence of the Craig rank-1 step with the `U`-projected minimum-error normal-equation update from the `(k - 1)`-th residual, basis-scaling invariance under nonsingular `S = U * D`, and `Fin 2` witnesses.

**Main declarations**

- `Matrix.lowerBidiag`, `Matrix.lowerBidiag_transpose`, `Matrix.isLowerBidiagonal_lowerBidiag`, `Matrix.det_lowerBidiag`, `Matrix.isUnit_lowerBidiag_iff`, `Matrix.lowerBidiag_mulVec_single_last`, `Matrix.lowerBidiag_inv_mulVec_single_last`.
- `Matrix.craigCoeff`, `Matrix.craigCoeff_zero`, `Matrix.craigCoeff_succ`, `Matrix.craigCoeff_ne_zero`, `Matrix.craigCoeff_prefix`, `Matrix.lowerBidiag_mulVec_craigCoeff`, `Matrix.eq_craigCoeff_iff_lowerBidiag_mulVec`.
- `Matrix.IsGolubKahanBidiag`, `Matrix.IsGolubKahanBidiag.prefix`, `Matrix.exists_isGolubKahanBidiag_and_not_fin_two`.
- `Matrix.craigIterate`, `Matrix.craigIterate_succ_prefix`, `Matrix.craigIterate_residual`, `Matrix.transpose_U_mulVec_craigIterate_residual`, `Matrix.IsGolubKahanBidiag.gram_eq`, `Matrix.IsGolubKahanBidiag.isUnit_gram`, `Matrix.craigIterate_prefix_residual_pred`, `Matrix.craigStep_eq_projected_update`, `Matrix.projected_update_mul_right_of_isUnit`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Golub & Kahan 1965](https://doi.org/10.1137/0702016), *Calculating the Singular Values and Pseudo-Inverse of a Matrix*; [Paige & Saunders 1982](https://doi.org/10.1145/355984.355989), *LSQR: An Algorithm for Sparse Linear Equations and Sparse Least Squares*


### Harmonic Ritz Values and Local GMRES Convergence

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.HarmonicRitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/HarmonicRitz.lean) · 48 public theorems · 6 definitions · 1,226 lines

Develops GMRES residuals `Matrix.gmresResidual`, residual polynomials `Matrix.IsGmresResidualPoly` (existence, uniqueness before breakdown, exact degree under strict change, step-`1` orthogonality), harmonic Ritz value multisets `Matrix.harmonicRitzValues` over `ℂ` with normalized root-product and quotient factorizations, biorthogonal eigenbases `Matrix.IsBiorthogonalEigenbasis`, eigenvector condition numbers `Matrix.eigenvectorCond`, the Cao and Dolean--Marchand--Modave--Raynaud local harmonic Ritz GMRES convergence bounds, and four explicit matrix witnesses.

**Main declarations**

- `Matrix.gmresResidual*`, `Matrix.norm_gmresResidual_*`, `Matrix.gmresResidual_antitone`, `Matrix.gmresResidual_eq_zero_*`, `Matrix.IsGmresResidualPoly*`, `Matrix.exists_isGmresResidualPoly`, `Matrix.isGmresResidualPoly_one_of_orth`, `Matrix.IsGmresResidualPoly.{ne_zero,zero_notMem_roots,unique_of_le_krylovBreakdownIdx}`, `Matrix.IsGmresResidualPoly.natDegree_eq_of_gmresResidual_ne`.
- `Matrix.harmonicRitzValues*`, `Matrix.zero_notMem_harmonicRitzValues`, `Matrix.eq_prod_one_sub_inv_mul_X_of_eval_zero`, `Matrix.harmonicRitzValues_one_sub_C_mul_X`, `Matrix.eval_eq_prod_one_sub_div_harmonicRitzValues`, `Matrix.exists_quotient_poly_of_le_harmonicRitzValues`.
- `Matrix.eigenvectorCond*`, `Matrix.one_le_eigenvectorCond_of_inner_eq_one`, `Matrix.IsBiorthogonalEigenbasis*`, `Matrix.isBiorthogonalEigenbasis_of_*`, `Matrix.eigenvectorCond_conj_diagonal_le`, `Matrix.exists_isBiorthogonalEigenbasis_of_injective`, `Matrix.IsBiorthogonalEigenbasis.{spectral_expansion,inner_aeval_eq,aeval_eq_sum,eigval_ne_zero}`.
- `Matrix.harmonicRitzFilter*`, `Matrix.norm_gmresResidual_add_le_*`, `Matrix.div_norm_gmresResidual_add_le_harmonicRitz*`.
- `Matrix.exists_harmonicRitz_local_bound_fin_three`, `Matrix.exists_gmresResidual_stagnation_unitary_fin_three`, `Matrix.exists_harmonicRitzValue_mem_spectrum_diag_fin_four`, `Matrix.exists_harmonicRitz_repeated_eigenvalue_sharpness_fin_nine`.

**Sources**: [Saad 2011](https://doi.org/10.1137/1.9781611970739), *Numerical Methods for Large Eigenvalue Problems*; [Liesen & Strakos 2012](https://doi.org/10.1093/acprof:oso/9780199655410.001.0001), *Krylov Subspace Methods: Principles and Analysis*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Morgan 1991](https://doi.org/10.1016/0024-3795(91)90381-6), *Computing interior eigenvalues of large matrices*; [Paige, Parlett & van der Vorst 1995](https://doi.org/10.1002/nla.1680020205), *Approximate solutions and eigenvalue bounds from Krylov subspaces*; [Goossens & Roose 1999](https://doi.org/10.1002/(sici)1099-1506(199906)6:4<281::aid-nla158>3.0.co;2-b), *Ritz and harmonic Ritz values and the convergence of FOM and GMRES*; [Jia 2004](https://doi.org/10.1090/s0025-5718-04-01684-9), *The convergence of harmonic Ritz values, harmonic Ritz vectors and refined harmonic Ritz vectors*


### Harmonic Ritz Values, GMRES Minimizing Polynomials, and Eigenpair Conditioning

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.HarmonicRitzNodal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/HarmonicRitzNodal.lean) · 60 public theorems · 7 definitions · 1,212 lines

Develops the algebraic and spectral foundations of harmonic Ritz values, canonical GMRES minimizing polynomials, and rank-one eigenpair condition decompositions:

1. **Unit-normalized nodal residual polynomials (`Polynomial.nodalResidualPoly`)**: multiset nodal product $\pi_S(X) = \prod_{\nu \in S} (1 - \nu^{-1} X)$ over fields, evaluation and root recovery when $0 \notin S$, membership in $\mathcal{P}_k^{(1)}(K)$, and canonical factorization $p = \pi_{\mathrm{roots}(p)}$ with $|\mathrm{roots}(p)| = \deg_{\mathrm{nat}}(p)$ and submultiset splitting over algebraically closed fields.
2. **GMRES minimizing polynomial, uniqueness, and harmonic Ritz values (`Matrix.gmresPoly`, `Matrix.gmresHarmonicRitzValues`)**: GMRES residual monotonicity, equivalence between prior non-termination and full Krylov dimension, canonical residual polynomial realization, uniqueness prior to breakdown by Krylov injectivity and Hilbert-space strict convexity, exact degree characterization under strict residual decrease, explicit step-1 steepest-descent formula, complex nodal factorization, bridges to `Matrix.IsGmresResidualPoly` and `Matrix.harmonicRitzValues`, and Cao's singular-value lower bound $\sigma_{\min}(A) \le |\nu|$ (Cao 1997).
3. **Eigenpair condition numbers and rank-one spectral decompositions (`Matrix.eigenvectorRight`, `Matrix.eigenvectorLeft`, `Matrix.eigenpairCondNumber`, `Matrix.rankOneMatrix`)**: exact spectral norm $\|u w^*\|_{2 \to 2} = \|u\|_2 \|w\|_2$, left-right biorthogonality, condition bounds $1 \le \kappa_i(V) \le \kappa_2(V)$, bridge to `Matrix.eigenvectorCond`, unitary normality collapse, exact rank-one expansion of $V \mathrm{diag}(g) V^{-1}$ and $p(A)$, localized support operator-norm bounds (Trefethen and Embree, Section 52), and concrete `Fin 2` sharpness and non-normality witnesses.

**Main declarations**

- `Polynomial.nodalResidualPoly`, `Polynomial.eval_nodalResidualPoly`, `Polynomial.eval_nodalResidualPoly_eq_zero_of_mem`, `Polynomial.nodalResidualPoly_ne_zero`, `Polynomial.natDegree_nodalResidualPoly`, `Polynomial.mem_residualPolySet_nodalResidualPoly`, `Polynomial.roots_nodalResidualPoly`, `Polynomial.zero_notMem_roots_of_eval_zero_eq_one`, `Polynomial.eq_nodalResidualPoly_roots`, `Polynomial.eq_nodalResidualPoly_mul_sdiff_of_le_roots`.
- `Matrix.norm_sub_gmresIterate_le_of_le`, `Matrix.sub_gmresIterate_pred_ne_zero_iff_finrank_krylovSubspace_eq`, `Matrix.gmresPoly`, `Matrix.gmresPoly_mem_residualPolySet`, `Matrix.aeval_gmresPoly_eq_sub_gmresIterate`, `Matrix.isGmresResidualPoly_gmresPoly`, `Matrix.eq_gmresPoly_iff_aeval_eq`, `Matrix.eq_gmresPoly_iff_norm_le`, `Matrix.natDegree_gmresPoly_eq_iff`, `Matrix.gmresPoly_one`.
- `Matrix.gmresHarmonicRitzValues`, `Matrix.zero_notMem_gmresHarmonicRitzValues`, `Matrix.gmresHarmonicRitzValues_eq_harmonicRitzValues`, `Matrix.gmresPoly_eq_nodalResidualPoly_gmresHarmonicRitzValues`, `Matrix.card_gmresHarmonicRitzValues_eq_of_norm_lt`, `Matrix.minSingularValue_le_norm_of_mem_gmresHarmonicRitzValues`.
- `Matrix.eigenvectorRight`, `Matrix.eigenvectorLeft`, `Matrix.eigenpairCondNumber`, `Matrix.rankOneMatrix`, `Matrix.l2_opNorm_rankOneMatrix`, `Matrix.inner_eigenvectorLeft_eigenvectorRight`, `Matrix.one_le_eigenpairCondNumber`, `Matrix.eigenpairCondNumber_le_l2CondNumber`, `Matrix.eigenpairCondNumber_eq_eigenvectorCond`, `Matrix.eigenpairCondNumber_eq_one_of_conjTranspose_mul_self`, `Matrix.mul_diagonal_mul_inv_eq_sum_rankOneMatrix`, `Matrix.l2_opNorm_mul_diagonal_mul_inv_le_sum_of_support`, `Matrix.aeval_eq_sum_rankOneMatrix`, `Matrix.l2_opNorm_aeval_le_sum_of_support`, `Matrix.exists_gmresHarmonicRitzValues_norm_eq_minSingularValue_fin_two`, `Matrix.exists_nonnormal_eigenpairCondNumber_gt_one_fin_two`.

**Sources**: [Liesen & Strakos 2012](https://doi.org/10.1093/acprof:oso/9780199655410.001.0001), *Krylov Subspace Methods: Principles and Analysis*; [Saad 2011](https://doi.org/10.1137/1.9781611970739), *Numerical Methods for Large Eigenvalue Problems*; [Paige, Parlett & van der Vorst 1995](https://doi.org/10.1002/nla.1680020205), *Approximate solutions and eigenvalue bounds from Krylov subspaces*; [Goossens & Roose 1999](https://doi.org/10.1002/(sici)1099-1506(199906)6:4<281::aid-nla158>3.0.co;2-b), *Ritz and harmonic Ritz values and the convergence of FOM and GMRES*; [Jia 2004](https://doi.org/10.1090/s0025-5718-04-01684-9), *The convergence of harmonic Ritz values, harmonic Ritz vectors and refined harmonic Ritz vectors*


### Pivoted Hessenberg Decompositions, Pseudoinverse Conditioning, and CMRH

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.Hessenberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/Hessenberg.lean) · 74 public theorems · 7 definitions · 1,348 lines

Develops the rectangular Moore–Penrose spectral condition number, oblique pseudoinverse subspace residual conditioning, rectangular unit lower-triangular matrices, Krylov shift and LU-to-Hessenberg identities, pivoted Hessenberg decompositions, and the Changing Minimal Residual Method based on the Hessenberg process (CMRH) inside `namespace Matrix`:

1. **Rectangular Moore–Penrose spectral condition number (`Matrix.pinvCondNumber`)**: definition `‖A‖ * ‖A.pinv‖` under `Matrix.Norms.L2Operator`, involutive and nonsingular identities, lower bound `1 ≤ A.pinvCondNumber` for `A ≠ 0`, thin-QR invariance `(Q * R).pinvCondNumber = R.l2CondNumber`, block-diagonal pseudoinverse and spectral-norm formulas (`Matrix.fromBlocks_zero_pinv`, `Matrix.l2_opNorm_fromBlocks_zero`), and the general subspace oblique pseudoinverse residual sandwich (`Matrix.norm_sub_toEuclideanLin_sandwich_pinvCondNumber`).
2. **Rectangular unit lower-triangular matrices, Hessenberg closure, and Krylov matrices (`Matrix.IsRectUnitLowerTriangular`, `Matrix.shiftRowZero`, `Matrix.krylovMatrix`)**: prefix stability, full column rank under row permutations (`Function.Injective L.mulVec` and `L.pinv * L = 1`), left/right upper-triangular product closure of `Matrix.IsRectUpperHessenberg`, downward shift matrix `Matrix.shiftRowZero`, Krylov matrix shift and column-span bridges to `Module.End.krylovSubspace`, and the exact LU-to-Hessenberg formula `H = U_succ * shiftRowZero * U_k⁻¹`.
3. **Pivoted Hessenberg decompositions and CMRH (`Matrix.IsHessenbergDecomp`)**: prefix restriction, invertible upper-triangular equivalence between `L` / `L.firstCols` and `krylovMatrix`, constructive pivoted and unpivoted one-step extensions (`Matrix.hessenbergStepCoeff`, `Matrix.hessenbergStepResidual`) with breakdown-free pivot existence whenever the step residual is nonzero, exact CMRH pseudoinverse residual reduction, and the Sadok–Heyouni CMRH–GMRES residual comparison sandwich.
4. **Concrete low-dimensional witnesses**: `Fin 3 × Fin 2` and `Fin 3 × Fin 3` real positive and negative witnesses for `IsRectUnitLowerTriangular`, `IsHessenbergDecomp` (with nontrivial row pivoting), and `pinvCondNumber`.

**Main declarations**

- `Matrix.pinvCondNumber`, `Matrix.one_le_pinvCondNumber`, `Matrix.pinvCondNumber_eq_l2CondNumber`, `Matrix.IsUnitaryCols.pinv_mul_of_isUnit`, `Matrix.IsUnitaryCols.pinvCondNumber_mul_of_isUnit`, `Matrix.fromBlocks_zero_pinv`, `Matrix.mulVec_fromBlocks_zero_injective_iff`, `Matrix.l2_opNorm_fromBlocks_zero`, `Matrix.pinvCondNumber_fromBlocks_zero`, `Matrix.pinv_mul_self_of_mulVec_injective`, `Matrix.norm_sub_toEuclideanLin_sandwich_pinvCondNumber`, `Matrix.norm_sub_toEuclideanLin_sandwich_pinvCondNumber_zero`.
- `Matrix.IsRectUnitLowerTriangular`, `Matrix.IsRectUnitLowerTriangular.firstCols`, `Matrix.IsRectUnitLowerTriangular.mulVec_injective`, `Matrix.mulVec_injective_of_permMatrix_mul_isRectUnitLowerTriangular`, `Matrix.pinv_mul_self_of_permMatrix_mul_isRectUnitLowerTriangular`, `Matrix.IsUpperTriangular.mul_isRectUpperHessenberg`, `Matrix.IsRectUpperHessenberg.mul_isUpperTriangular`, `Matrix.shiftRowZero`, `Matrix.krylovMatrix`, `Matrix.krylovMatrix_mul_shiftRowZero`, `Matrix.range_mulVecLin_krylovMatrix`, `Matrix.range_toEuclideanLin_krylovMatrix`, `Matrix.eq_mul_shiftRowZero_mul_inv_of_krylovMatrix`.
- `Matrix.IsHessenbergDecomp`, `Matrix.IsHessenbergDecomp.prefix`, `Matrix.IsHessenbergDecomp.exists_krylovMatrix_eq_firstCols_mul`, `Matrix.IsHessenbergDecomp.range_firstCols_mulVecLin_eq_krylovSubspace`, `Matrix.hessenbergStepCoeff`, `Matrix.hessenbergStepResidual`, `Matrix.IsHessenbergDecomp.exists_step_pivoted`, `Matrix.IsHessenbergDecomp.exists_step_unpivoted`, `Matrix.IsHessenbergDecomp.linearResidual_eq`, `Matrix.IsHessenbergDecomp.pinv_toEuclideanLin_linearResidual_eq`, `Matrix.IsHessenbergDecomp.norm_pinv_toEuclideanLin_linearResidual_eq`, `Matrix.IsHessenbergDecomp.norm_linearResidual_sandwich_pinvCondNumber`.
- `Matrix.exists_isRectUnitLowerTriangular_and_not_fin_three_two`, `Matrix.exists_isHessenbergDecomp_and_not_fin_three`, `Matrix.exists_pinvCondNumber_gt_one_and_eq_one_fin_three_two`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Sadok 1999](https://doi.org/10.1023/a:1019164119887), *CMRH: A new method for solving nonsymmetric linear systems based on the Hessenberg reduction algorithm*; [Sadok & Szyld 2011](https://doi.org/10.1007/s10543-011-0365-x), *A new look at CMRH and its relation to GMRES*


### Hessenberg Givens QR Sweeps and FGMRES Principal-Sine Residual Formulas

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.HessenbergGivens` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/HessenbergGivens.lean) · 42 public theorems · 8 definitions · 1,038 lines

Develops the sequential Givens QR reduction on rectangular `(m + 1) × m` matrices together with exact residual-norm and principal-sine identifications for GMRES and Flexible GMRES:

1. **GMRES principal-sine recurrence (`Matrix.gmresResidual_eq_sub_starProjection`, `Matrix.norm_gmresResidual_succ_eq_vecSubspaceSin_mul`, `Matrix.norm_gmresResidual_eq_prod_vecSubspaceSin`)**: Eiermann–Ernst sine recurrence along `W j = A (K_j(A, r₀))` for `Matrix.gmresIterate`.
2. **Sequential Hessenberg Givens QR sweep (`Matrix.hessenbergGivensMat`, `Matrix.hessenbergGivensRot`, `Matrix.hessenbergGivensQ`, `Matrix.hessenbergGivensR`, `Matrix.hessenbergGivensCos`, `Matrix.hessenbergGivensSin`)**: unitarity and unit determinant, ordered product formula `Q = G_{m-1} * ... * G_0`, unconditional untouched-row invariance `M^(s) i l = H i l` for `s < i`, upper-trapezoidal reduction of `IsRectUpperHessenberg` matrices with real nonnegative diagonal `‖H_{j+1, j}‖ ≤ R_{j, j}`, nonsingularity equivalence `IsUnit R.topSquare ↔ Function.Injective H.mulVec`, prefix stability, exact first-column product `Q (Fin.last m) 0 = ∏ (-star s_j)` and QR entry ratio identity, general unitary-QR least-squares residual formula, and skew-Hermitian / real skew-symmetric extraction of Givens sines.
3. **FGMRES residual product and principal-sine bridge**: exact projection characterization of `Matrix.fgmresUpdate`, Givens-sine product residual formula, and exact equality `‖hessenbergGivensSin H (Fin.last k)‖ =` `(LinearMap.range (A * Z).toEuclideanLin).vecSubspaceSin r_k`.

**Main declarations**

- `Matrix.gmresResidual_eq_sub_starProjection`, `Matrix.norm_gmresResidual_succ_eq_vecSubspaceSin_mul`, `Matrix.norm_gmresResidual_eq_prod_vecSubspaceSin`.
- `Matrix.hessenbergGivensMat`, `Matrix.hessenbergGivensRot`, `Matrix.hessenbergGivensQ`, `Matrix.hessenbergGivensR`, `Matrix.hessenbergGivensCos`, `Matrix.hessenbergGivensSin`, `Matrix.hessenbergGivensRot_mem_unitaryGroup`, `Matrix.det_hessenbergGivensRot`, `Matrix.hessenbergGivensQ_mem_unitaryGroup`, `Matrix.det_hessenbergGivensQ`, `Matrix.hessenbergGivensQ_eq_finProd`, `Matrix.hessenbergGivensQ_mul_eq`, `Matrix.hessenbergGivensMat_of_gt`, `Matrix.hessenbergGivensR_isUpperTrapezoidal`, `Matrix.hessenbergGivensR_last_row_eq_zero`, `Matrix.hessenbergGivensR_topSquare_isUpperTriangular`, `Matrix.hessenbergGivensR_diag_eq`, `Matrix.hessenbergGivensR_diag_nonneg`, `Matrix.norm_subdiag_le_hessenbergGivensR_diag`, `Matrix.isUnit_hessenbergGivensR_topSquare_iff_mulVec_injective`, `Matrix.isUnit_hessenbergGivensR_topSquare_of_subdiag_ne_zero`, `Matrix.hessenbergGivensMat_prefix`, `Matrix.hessenbergGivensCos_prefix`, `Matrix.hessenbergGivensSin_prefix`, `Matrix.hessenbergGivensQ_last_zero_eq_prod`, `Matrix.norm_hessenbergGivensQ_last_zero_eq_prod`, `Matrix.hessenbergGivensQ_last_zero_succ`, `Matrix.norm_hessenbergGivensQ_last_zero_div`, `Matrix.norm_smul_single_sub_fgmresCoeff_eq_of_isUpperTrapezoidal`, `Matrix.skewHermitian_givensMatrix_apply_pq`, `Matrix.skewSymmetric_givensMatrix_apply_pq`.
- `Matrix.IsFlexibleArnoldi.linearResidual_fgmresUpdate_eq_sub_starProjection`, `Matrix.IsFlexibleArnoldi.norm_linearResidual_fgmresUpdate_eq_prod`, `Matrix.IsFlexibleArnoldi.norm_hessenbergGivensSin_last_eq_vecSubspaceSin`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Saad & Schultz 1986](https://doi.org/10.1137/0907058), *GMRES: A Generalized Minimal Residual Algorithm for Solving Nonsymmetric Linear Systems*; [Saad 1993](https://doi.org/10.1137/0914028), *A Flexible Inner-Outer Preconditioned GMRES Algorithm*


### Hestenes–Stiefel Preconditioned Conjugate Gradient Recurrence and Variational Equivalence

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.HestenesStiefel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/HestenesStiefel.lean) · 66 public theorems · 11 definitions · 1,066 lines

Three-term Hestenes–Stiefel Preconditioned Conjugate Gradient (PCG) and unpreconditioned CG recurrences for $C(y) = g^{\mathsf{T}} y + \tfrac{1}{2} y^{\mathsf{T}} H y$, active-curvature bi-orthogonality, Petrov–Galerkin Krylov equivalence, strict descent from $y_0 = 0$, and finite/low-rank termination.

**Main declarations**

- `Matrix.PCGState`, `Matrix.PCGState.alpha`, `Matrix.PCGState.cgAlpha`, `Matrix.pcgBeta`, `Matrix.cgBeta`, `Matrix.pcgInit`, `Matrix.cgInit`, `Matrix.pcgStep`, `Matrix.cgStep`, `Matrix.pcgRun`, `Matrix.cgRun`, `Matrix.pcgRun_one`, `Matrix.pcgRun_r_eq`, `Matrix.cgRun_r_eq`, `Matrix.pcgRun_stationary_of_r_eq_zero`, `Matrix.cgRun_stationary_of_r_eq_zero`.
- `Matrix.pcgRun_orthog_of_pos_curv`, `Matrix.cgRun_orthog_of_pos_curv`, `Matrix.pcgRun_orthog`, `Matrix.pcgRun_pos_of_r_ne_zero`, `Matrix.pcgRun_alpha_eq_neg_dotProduct_div`, `Matrix.qpObj_pcgRun_succ_lt_lineSearch`, `Matrix.existsUnique_isMinOn_qpObj_pcgRun_lineSearch`.
- `Matrix.span_pcgRun_p_eq_krylovSubspace`, `Matrix.span_cgRun_p_eq_krylovSubspace`, `Matrix.toLp_pcgRun_y_eq_pcgIterate`, `Matrix.toLp_cgRun_y_eq_cgIterate`, `Matrix.existsUnique_isMinOn_affineSpan_pcgRun`, `Matrix.qpObj_pcgRun_succ_eq`, `Matrix.qpObj_pcgRun_succ_lt_of_r_ne_zero`, `Matrix.antitone_qpObj_pcgRun`, `Matrix.pcgRun_dotProduct_grad_eq_neg_quad`, `Matrix.cgRun_dotProduct_grad_eq_neg_quad`, `Matrix.qpObj_pcgRun_zero_init_lt_zero`, `Matrix.pcgRun_dotProduct_grad_lt_neg_half_quad`, `Matrix.pcgRun_neg_half_quad_lt_zero`, `Matrix.pcgRun_dotProduct_grad_lt_zero`.
- `Matrix.pcgRun_eq_neg_inv_mulVec_of_card_le`, `Matrix.cgRun_eq_neg_inv_mulVec_of_card_le`, `Matrix.pcgRun_add_eq_of_rank_add_one_le`, `Matrix.pcgRun_add_diagInit_eq_of_rank_le`, `Matrix.exists_cgRun_strict_descent_fin_two`, `Matrix.exists_pcgRun_lowRank_sharpness_fin_three`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Hestenes & Stiefel 1952](https://doi.org/10.6028/jres.049.044), *Methods of conjugate gradients for solving linear systems*


### Incomplete Orthogonalization Method and Saad–Sidje Augmented-Hessenberg $\varphi$-Evaluations

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.IncompleteOrthogonalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/IncompleteOrthogonalization.lean) · 64 public theorems · 9 definitions · 934 lines

Reusable Krylov infrastructure for the incomplete orthogonalization method `IOM(q)` and Saad–Sidje augmented-Hessenberg simultaneous $\varphi_p$-evaluations inside `namespace Matrix`: orthogonality-free Arnoldi relations (`IsArnoldiRelation`), banded upper-Hessenberg matrices (`IsBandedUpperHessenberg`, equivalent to `IsTridiagonal` at $q = 2$), local-$q$ `IOM(q)` decompositions (`IsIOMDecomp`), inner-product complexity (`fullArnoldiInnerProdCount`, `iomInnerProdCount`), orthogonality-free Krylov polynomial and happy-breakdown $\varphi_k$-exactness, the $(m + p + 1) \times (m + p + 1)$ Saad–Sidje augmented Hessenberg matrix with exact block powers and simultaneous $\varphi$-extraction, rank-one corrected Krylov $\varphi_p$-approximations (`krylovPhiApprox`, `krylovPhiCorrectedApprox`, `krylovPhiErrorEst`) with the exact $\varphi_{p+1} \to \varphi_p$ lifting identity, and nontrivial `Fin 3` witnesses.

**Main declarations**

- `Matrix.IsArnoldiRelation`, `Matrix.IsArnoldiDecomp.isArnoldiRelation`, `Matrix.IsArnoldiRelation.mul_eq_of_eq_zero`, `Matrix.IsArnoldiRelation.aeval_mul_of_eq_zero`, `Matrix.IsArnoldiRelation.pow_mulVec_single_zero`, `Matrix.IsArnoldiRelation.aeval_mulVec_single_zero`, `Matrix.IsArnoldiRelation.phiSeries_mul_of_eq_zero`, `Matrix.IsArnoldiRelation.phiSeries_mulVec_of_eq_zero`.
- `Matrix.IsBandedUpperHessenberg`, `Matrix.isBandedUpperHessenberg_two_iff_tridiagonal`, `Matrix.IsIOMDecomp`, `Matrix.isIOMDecomp_iff_isArnoldiDecomp_of_le`, `Matrix.fullArnoldiInnerProdCount`, `Matrix.iomInnerProdCount`, `Matrix.iomInnerProdCount_two`, `Matrix.iomInnerProdCount_two_lt_full`.
- `Matrix.saadSidjeMatrix`, `Matrix.saadSidjeMatrix_pow`, `Matrix.exp_smul_saadSidjeMatrix_toBlocks₁₁`, `Matrix.exp_smul_saadSidjeMatrix_col_inr`, `Matrix.exp_smul_saadSidjeMatrix_simultaneous_phi`.
- `Matrix.krylovPhiApprox`, `Matrix.krylovPhiCorrectedApprox`, `Matrix.krylovPhiErrorEst`, `Matrix.norm_krylovPhiCorrectedApprox_sub_krylovPhiApprox`, `Matrix.euclideanNorm_krylovPhiCorrectedApprox_sub_krylovPhiApprox`, `Matrix.IsArnoldiRelation.krylovPhiApprox_lifting_eq_corrected`, `Matrix.IsArnoldiRelation.krylovPhiCorrectedApprox_eq_exact_of_eq_zero`.
- `Matrix.exists_isBandedUpperHessenberg_and_not_fin_three`, `Matrix.exists_isIOMDecomp_two_not_arnoldi_and_not_iom_fin_three`, `Matrix.exists_saadSidjeMatrix_and_krylovPhiCorrected_nontrivial_fin_three`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [van der Vorst 2003](https://doi.org/10.1017/cbo9780511615115), *Iterative Krylov Methods for Large Linear Systems*; [Saad 1981](https://doi.org/10.1090/s0025-5718-1981-0616364-6), *Krylov subspace methods for solving large unsymmetric linear systems*; [Saad 1992](https://doi.org/10.1137/0729014), *Analysis of Some Krylov Subspace Approximations to the Matrix Exponential Operator*; [Sidje 1998](https://doi.org/10.1145/285861.285868), *Expokit*


### Inexact Arnoldi Decompositions and Adaptive Inexact GMRES

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.InexactGMRES` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/InexactGMRES.lean) · 49 public theorems · 2 definitions · 1,040 lines

Algebraic, spectral, and Euclidean perturbation theory for Krylov solvers with inexact matrix-vector evaluations (`ℝ` and `ℂ` via `[RCLike 𝕜]`):

1. **Inexact Arnoldi decompositions and estimated GMRES residuals (`Matrix.IsInexactSquareArnoldi`, `Matrix.gmresEstResidual`)**: decompositions $A V_{[m]} + F = V H$, zero-error bridge to `Matrix.IsRectArnoldi`, Galerkin compression, prefix closure, perturbation-matrix and vector matvec bridges, rank-at-most-one realizations, and estimated Hessenberg residuals with inner-prefix monotonicity.
2. **Exact residual decomposition and Simoncini–Szyld bound**: exact Euclidean residual identity $b - A x_m = e_0 + V \tilde{r}(H, \beta) + F y_m$ and norm triangle bounds.
3. **Pseudoinverse spectral norm and Hessenberg prefix coefficient bounds**: universal coercivity $\sigma_{\min}^+(M) \|M^+ u\|_2 \le \|u\|_2$, exact spectral norm $\|M^+\|_{2 \to 2} = \sigma_{\min}^+(M)^{-1}$, upper-Hessenberg prefix coordinate identity, and unconditional product and guarded quotient coefficient bounds.
4. **Adaptive inexact GMRES accuracy, equal split, and singular-value safeguard**: adaptive tolerance budgets without division-by-zero degeneracies, equal three-way split $(1/3, 1/(3m), 1/3)$, on-the-fly singular-value safeguard at steps $i \le m$, and overestimate restart update $(x_0, s) \mapsto (x_i, \sigma_i(H_i))$.
5. **Non-vacuity, sharpness, static-tolerance failure, and overestimate witnesses**: nontrivial separation on `Fin 2`, rank-deficient $3 \times 2$ Hessenberg sharpness, static inner-tolerance (`τ / 10`) failure, and overestimate failure without restart.

**Main declarations**

- `Matrix.IsInexactSquareArnoldi`, `Matrix.isInexactSquareArnoldi_varPrecondBasis_iff`, `Matrix.IsInexactSquareArnoldi.of_inexactMatvec`, `Matrix.vecMulVec_star_spec`, `Matrix.gmresEstResidual`, `Matrix.IsRectUpperHessenberg.norm_gmresEstResidual_le_submatrix`.
- `Matrix.IsInexactSquareArnoldi.linearResidual_fgmresUpdate_eq`, `Matrix.IsInexactSquareArnoldi.norm_linearResidual_fgmresUpdate_le`, `Matrix.IsInexactSquareArnoldi.norm_linearResidual_varPrecondBasis_le`.
- `Matrix.minPosSingularValue_mul_norm_pinv_toEuclideanLin_le`, `Matrix.l2_opNorm_pinv_eq`, `Matrix.IsRectUpperHessenberg.fgmresCoeff_apply_eq_pinv_pad`, `Matrix.IsRectUpperHessenberg.minSingularValue_mul_norm_fgmresCoeff_le`, `Matrix.IsRectUpperHessenberg.norm_fgmresCoeff_le_div_minSingularValue`.
- `Matrix.IsInexactSquareArnoldi.norm_linearResidual_le_of_adaptive`, `Matrix.IsInexactSquareArnoldi.norm_linearResidual_varPrecond_le_of_bound`, `Matrix.IsInexactSquareArnoldi.norm_linearResidual_le_of_equalSplit`, `Matrix.IsInexactSquareArnoldi.norm_linearResidual_le_of_safeguard`, `Matrix.IsInexactSquareArnoldi.overestimate_restart_safeguard`.
- `Matrix.exists_isInexactSquareArnoldi_and_not_fin_two`, `Matrix.exists_isRectUpperHessenberg_minSingularValue_zero`, `Matrix.exists_isInexactSquareArnoldi_static_tol_gt_fin_two`, `Matrix.exists_isInexactSquareArnoldi_overestimate_gt_fin_two`.

**Sources**: [Liesen & Strakos 2012](https://doi.org/10.1093/acprof:oso/9780199655410.001.0001), *Krylov Subspace Methods: Principles and Analysis*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Simoncini & Szyld 2003](https://doi.org/10.1137/s1064827502406415), *Theory of Inexact Krylov Subspace Methods and Applications to Scientific Computing*; [van den Eshof & Sleijpen 2004](https://doi.org/10.1137/s0895479802403459), *Inexact Krylov Subspace Methods for Linear Systems*


### Inexact Golub–Kahan Bidiagonalization, Hybrid Krylov Projection, and Relaxation Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.InexactGolubKahan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/InexactGolubKahan.lean) · 76 public theorems · 10 definitions · 1,171 lines

Algebraic, variational, and spectral perturbation theory for inexact Golub–Kahan decompositions and projected Krylov solvers over `ℝ`: right/left rank-1 perturbation operators, inexact Golub–Kahan prefix closure and exact Golub–Kahan bridge, induced inexact Lanczos and right-only inexact Arnoldi relations, projected inexact LSQR / CGLS / hybrid Tikhonov solvers with shift invariance, Simoncini–Szyld componentwise and relaxation bounds, and `Fin 2` witnesses.

**Main declarations**

- `Matrix.inexactPerturbRight`, `Matrix.inexactPerturbLeft`, `Matrix.transpose_inexactPerturbLeft`, `Matrix.inexactPerturbRight_mulVec_col`, `Matrix.add_inexactPerturbRight_mulVec_col`, `Matrix.inexactPerturbRight_mulVec_mulVec`, `Matrix.norm_inexactPerturbRight_toEuclideanLin_le`, `Matrix.transpose_inexactPerturbLeft_mulVec_col`, `Matrix.transpose_add_inexactPerturbLeft_mulVec_col`.
- `Matrix.IsInexactGolubKahan`, `Matrix.IsInexactGolubKahan.prefix`, `Matrix.IsGolubKahanBidiag.isInexactGolubKahan`, `Matrix.inexactNormalPerturb`, `Matrix.transpose_mul_self_add_inexactNormalPerturb`, `Matrix.topSquare_transpose_mul`, `Matrix.IsInexactGolubKahan.isRectUpperHessenberg_transpose_L_mul_M`, `Matrix.IsInexactGolubKahan.inexactNormal_mul_firstCols`, `Matrix.IsInexactGolubKahan.mul_transpose_L_mul_M_eq`, `Matrix.IsInexactGolubKahan.inexactNormalPerturb_mulVec_col`, `Matrix.IsInexactGolubKahan.norm_inexactNormalPerturb_mulVec_col_le`, `Matrix.inexactArnoldiPerturb`, `Matrix.IsInexactArnoldi`, `Matrix.inexactNormalPerturb_zero_eq_inexactArnoldiPerturb`, `Matrix.IsInexactGolubKahan.isInexactArnoldi_zero`.
- `Matrix.hybridIlsqrCoeff`, `Matrix.isLeast_tikhonovObjective_hybridIlsqrCoeff`, `Matrix.tikhonovObjective_eq_hybridIlsqrCoeff_iff`, `Matrix.augResNorm`, `Matrix.IsInexactGolubKahan.norm_ilsqr_residual_eq_U`, `Matrix.IsInexactGolubKahan.norm_ilsqr_residual_eq`, `Matrix.isLeastSquaresSol_M_iff_normal_mulVec`, `Matrix.IsInexactGolubKahan.icgls_gram_compression`, `Matrix.IsInexactGolubKahan.icgls_rhs_compression`, `Matrix.IsInexactGolubKahan.icgls_petrovGalerkin_iff`, `Matrix.IsInexactGolubKahan.hybrid_ilsqr_objective_eq`, `Matrix.IsInexactGolubKahan.hybrid_icgls_gram_compression`, `Matrix.IsInexactGolubKahan.inexactNormal_shift_mul_firstCols`, `Matrix.IsInexactGolubKahan.inexactNormal_diag_shift_mul_firstCols`.
- `Matrix.minSingularValue_mul_abs_le_prefix_residual`, `Matrix.sum_opNorm_mul_abs_le_of_prefix_residual`, `Matrix.sum_opNorm_mul_abs_le_of_div_prefix_residual`, `Matrix.sq_le_minSingularValue_gram_add_sq`, `Matrix.minSingularValue_gram_add_sq_pos`, `Matrix.augResNorm_pos_of_beta_ne_zero`, `Matrix.sqrt_minSingularValue_gram_mul_abs_le_augResNorm`, `Matrix.sum_opNorm_mul_abs_le_and_sq_le_of_augResNorm`.
- `Matrix.exists_isInexactGolubKahan_and_not_fin_two`, `Matrix.exists_isInexactArnoldi_and_not_fin_two`.

**Sources**: [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Simoncini & Szyld 2003](https://doi.org/10.1137/s1064827502406415), *Theory of Inexact Krylov Subspace Methods and Applications to Scientific Computing*; [van den Eshof & Sleijpen 2004](https://doi.org/10.1137/s0895479802403459), *Inexact Krylov Subspace Methods for Linear Systems*; [Golub & Kahan 1965](https://doi.org/10.1137/0702016), *Calculating the Singular Values and Pseudo-Inverse of a Matrix*


### Kaniel–Paige–Saad Chebyshev Convergence Theory for Hermitian Lanczos

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.KanielPaigeSaad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/KanielPaigeSaad.lean) · 6 public theorems · 0 definitions · 966 lines

Paper-independent numerical linear algebra infrastructure establishing the Kaniel–Paige–Saad convergence theorem for Ritz values of the real Hermitian three-term Lanczos iteration (`Matrix.lanczosT`) under standard Lean axioms, building on Mathlib's Chebyshev estimates (`Mathlib.Analysis.SpecialFunctions.Trigonometric.Chebyshev.RootsExtrema`):

1. **Lanczos Ritz-value interlacing (`Matrix.IsHermitian.eigenvalues₀_lanczosT_le`)**: for a real Hermitian matrix $A$ and non-breakdown Krylov subspace of dimension $k$, every sorted Ritz value satisfies $\nu_i \le \mu_i$.
2. **Kaniel–Paige–Saad Chebyshev convergence theorem**: sharp rational bound `sub_eigenvalues₀_lanczosT_le_chebyshev_frac`, squared bound `sub_eigenvalues₀_lanczosT_le_chebyshev`, and linear corollary `sub_eigenvalues₀_lanczosT_le_chebyshev_linear`.
3. **Non-vacuity and sharpness witnesses**: explicit `Fin 2` and `Fin 3` real symmetric witnesses (`Matrix.exists_kanielPaigeSaad_fin_two` and `Matrix.exists_kanielPaigeSaad_fin_three`).

**Main declarations**

- `Matrix.IsHermitian.eigenvalues₀_lanczosT_le`, `Matrix.IsHermitian.sub_eigenvalues₀_lanczosT_le_chebyshev_frac`, `Matrix.IsHermitian.sub_eigenvalues₀_lanczosT_le_chebyshev`, `Matrix.IsHermitian.sub_eigenvalues₀_lanczosT_le_chebyshev_linear`.
- `Matrix.exists_kanielPaigeSaad_fin_two`, `Matrix.exists_kanielPaigeSaad_fin_three`.

**Sources**: [Parlett 1998](https://doi.org/10.1137/1.9781611971163), *The Symmetric Eigenvalue Problem*; [Saad 2011](https://doi.org/10.1137/1.9781611970739), *Numerical Methods for Large Eigenvalue Problems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Kaniel 1966](https://doi.org/10.1090/s0025-5718-1966-0234618-4), *Estimates for some computational techniques in linear algebra*; [Saad 1980](https://doi.org/10.1137/0717059), *On the Rates of Convergence of the Lanczos and the Block-Lanczos Methods*


### Symmetric Preconditioning Similarity and Perturbed Kantorovich Inequalities

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.Kantorovich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/Kantorovich.lean) · 19 public theorems · 3 definitions · 1,025 lines

For finite positive-definite matrices over `[RCLike 𝕜]` and `ℝ`, this module develops:

1. **Symmetric preconditioning congruence (`Matrix.precondSymm`)**: $B^{-1/2} A B^{-1/2}$, positive definiteness inheritance, similarity with $B^{-1} A$, reduction to $I$ when $B = A$, and the spectral-to-$\ell^2$ condition-number bound $\kappa_2(B^{-1/2} A B^{-1/2}) \le \kappa_2(B^{-1} A)$.
2. **Kantorovich inequality (`Matrix.PosDef.kantorovich_inner_mul_inv_le`)**: for $M > 0$ with spectrum in $[m, L]$ ($0 < m \le L$), $\mathrm{Re}\langle x, M x\rangle\,\mathrm{Re}\langle x, M^{-1} x\rangle \le \frac{(m + L)^2}{4 m L}\|x\|_2^4$, with specialization to $\kappa_2(M)$.
3. **Perturbed two-vector Kantorovich inequality and Notay distortion factors (`Matrix.notayGammaSharp`, `Matrix.notayGamma`, `Matrix.PosDef.perturbed_kantorovich_inner_mul_inv_le`)**: for $M > 0$ on $\mathbb{R}$ and $\|w - z\|_2 \le \varepsilon \|z\|_2$ ($0 \le \varepsilon < 1$, $z \ne 0$), positivity $\langle w, z \rangle > 0$, exact rank-2 metric dilation bounding $\langle w, M w \rangle \langle z, M^{-1} z \rangle$ via effective condition number $\kappa\,\frac{1+\varepsilon}{1-\varepsilon}$, and the contraction ratio bound $\sqrt{1 - \langle w, z \rangle^2 / (\langle w, M w \rangle \langle z, M^{-1} z \rangle)} \le \frac{\kappa_2(M)\gamma - 1}{\kappa_2(M)\gamma + 1}$.
4. **Sharpness and non-vacuity witnesses (`Matrix.exists_kantorovich_and_perturbed_fin_two`)**.

**Main declarations**

- `Matrix.precondSymm`, `Matrix.precondSymm_def`, `Matrix.PosDef.precondSymm`, `Matrix.PosDef.inv_mul_eq_conj_precondSymm`, `Matrix.PosDef.precondSymm_self`, `Matrix.PosDef.l2CondNumber_precondSymm_self`, `Matrix.PosDef.l2CondNumber_precondSymm_le_l2CondNumber_inv_mul`.
- `Matrix.PosDef.kantorovich_inner_mul_inv_le`, `Matrix.PosDef.kantorovich_l2CondNumber_mul_inv_le`.
- `Matrix.notayGammaSharp`, `Matrix.notayGammaSharp_def`, `Matrix.notayGamma`, `Matrix.notayGamma_def`, `Matrix.one_le_notayGammaSharp`, `Matrix.notayGammaSharp_le_notayGamma`, `Matrix.one_le_notayGamma`, `Matrix.PosDef.perturbed_kantorovich_inner_mul_inv_le`, `Matrix.PosDef.one_sub_perturbed_kantorovich_le`, `Matrix.PosDef.one_sub_perturbed_kantorovich_le_notay`.
- `Matrix.exists_kantorovich_and_perturbed_fin_two`.

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Notay 2000](https://doi.org/10.1137/s1064827599362314), *Flexible Conjugate Gradients*


### LSQR Least-Squares Krylov Method and Golub--Kahan Equivalence

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.LSQR` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/LSQR.lean) · 29 public theorems · 3 definitions · 857 lines

For rectangular matrices $A \in M_{m \times n}(\mathbb{K})$ over `RCLike` scalar fields $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$ with full column rank ($A^* A > 0$), this module formalizes the LSQR iterative least-squares method (`Matrix.lsqrIterate`) as Conjugate Gradients on the normal equations $A^* A x = A^* b$, establishes its variational Euclidean residual minimization over the affine normal-equations Krylov subspace, finite termination at the Moore--Penrose solution $A^+ b$, and Chebyshev / $\kappa_2(A^* A)$ convergence rates, proves the Paige--Saunders Golub--Kahan lower-bidiagonal equivalence over $\mathbb{R}$, and exhibits concrete $3 \times 2$ positive and rank-deficient negative witnesses.

**Main declarations**

- **Generic `[RCLike 𝕜]` LSQR theory**: `Matrix.posDef_conjTranspose_mul_self_iff_injective_mulVec`, `Matrix.lsqrIterate`, `Matrix.lsqrIterate_def`, `Matrix.lsqrIterate_zero`, `Matrix.lsqrIterate_eq_cgIterate`, `Matrix.lsqrIterate_zero_matrix`, `Matrix.lsqrIterate_sub_mem_krylovSubspace`, `Matrix.lsqrIterate_normal_orthog`, `Matrix.lsqrIterate_residual_orthog`, `Matrix.toEuclideanLin_lsqrIterate_sub_eq_starProjection`, `Matrix.isLeast_norm_sub_lsqrIterate`, `Matrix.existsUnique_lsqrIterate_norm_sub`, `Matrix.lsqrIterate_eq_pinv_of_finrank_le`, `Matrix.lsqrIterate_eq_pinv_of_card_le`, `Matrix.isLeastSquaresSol_lsqrIterate_of_card_le`, `Matrix.normal_eq_lsqrIterate_of_card_le`, `Matrix.norm_toEuclideanLin_lsqrIterate_sub_le_chebyshev`, `Matrix.norm_toEuclideanLin_lsqrIterate_sub_le_l2CondNumber`.
- **Paige--Saunders Golub--Kahan bidiagonal equivalence**: `Matrix.lsqrBidiagMatrix`, `Matrix.lsqrBidiagRHS`, `Matrix.IsGolubKahanBidiag.range_toEuclideanLin_V_eq_krylovSubspace`, `Matrix.IsGolubKahanBidiag.norm_sub_eq_lsqrBidiag`, `Matrix.IsGolubKahanBidiag.eq_lsqrIterate_iff_isLeastSquaresSol_bidiag`.
- **Tall `Fin 3 × Fin 2` witnesses**: `Matrix.exists_lsqrIterate_fin_three_two`.

**Sources**: [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Paige & Saunders 1982](https://doi.org/10.1145/355984.355989), *LSQR: An Algorithm for Sparse Linear Equations and Sparse Least Squares*; [Golub & Kahan 1965](https://doi.org/10.1137/0702016), *Calculating the Singular Values and Pseudo-Inverse of a Matrix*


### Hermitian Three-Term Lanczos Tridiagonalization and Krylov Polynomial Exactness

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.Lanczos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/Lanczos.lean) · 76 public theorems · 9 definitions · 1,188 lines

Paper-independent numerical linear algebra infrastructure for symmetric and Hermitian tridiagonal matrices, abstract $k$-step Lanczos decompositions, the constructive three-term Lanczos iteration on `EuclideanSpace 𝕜 I`, unconditional Krylov polynomial exactness, coincidence with full Modified Gram–Schmidt Arnoldi under Hermitian non-breakdown, prefix truncation invariance, and degree-bound sharpness under standard Lean axioms:

1. **Symmetric and Hermitian Tridiagonal Matrices (`Matrix.symTridiagonal`)**: canonical $k \times k$ constructor from a main diagonal $\alpha : \mathbb{N} \to R$ and subdiagonal $\beta : \mathbb{N} \to R$ with conjugate superdiagonal $\beta_i^*$, entrywise simplification, tridiagonality, upper-Hessenberg structure, Hermitian and symmetric criteria, leading principal submatrix truncation, and tridiagonality of every Hermitian upper-Hessenberg matrix (`Matrix.IsUpperHessenberg.isTridiagonal_of_isHermitian`).
2. **Abstract $k$-Step Lanczos Decompositions (`Matrix.IsLanczosDecomp`)**: orthonormal Krylov basis factorization $A Q = Q T + \beta_{\mathrm{sub}} q_{\mathrm{next}} e_{k-1}^*$ with Hermitian tridiagonal $T$, two-way equivalence with `Matrix.IsArnoldiDecomp` when $A$ is Hermitian, Galerkin compression $Q^* A Q = T$, happy-breakdown polynomial intertwining, and Krylov polynomial exactness.
3. **Constructive Three-Term Lanczos Iteration (`Matrix.lanczosVec`, `Matrix.lanczosDiag`, `Matrix.lanczosRes`, `Matrix.lanczosSubdiag`, `Matrix.lanczosQ`, `Matrix.lanczosT`)**: standard three-term recurrence (Lanczos 1950; Saad 2011; Golub–Van Loan 2013), unconditional Rayleigh quotient identity $\alpha_r = \langle q_r, A q_r \rangle$, unconditional vector and matrix three-term relations (`Matrix.toEuclideanLin_lanczosVec_eq`, `Matrix.mul_lanczosQ_eq`, `Matrix.isArnoldiRelation_lanczos`), and unconditional monomial and polynomial Krylov exactness $p(A) v = \|v\| Q_k p(T_k) e_0$ for all $\deg(p) < k$ without non-breakdown or Hermiticity hypotheses (`Matrix.lanczos_pow_mulVec_eq`, `Matrix.lanczos_aeval_mulVec_eq`).
4. **Coincidence with Full Arnoldi and Orthonormality under Hermitian Non-Breakdown**: when $A = A^*$ and $\dim_{\mathbb{K}} \mathcal{K}_k(A, v) = k$, the three-term Lanczos vectors, residuals, diagonal and subdiagonal entries, basis matrix $Q_k$, and tridiagonal compression $T_k$ coincide identically with Modified Gram–Schmidt Arnoldi (`Matrix.lanczosQ_eq_arnoldiQ`, `Matrix.lanczosT_eq_arnoldiH`), yielding non-breakdown equivalence in terms of `Matrix.lanczosSubdiag`, column orthonormality, Krylov span equality, and constructive realization of `Matrix.IsLanczosDecomp`.
5. **Prefix Truncation Invariance and `Fin 3` Sharpness**: leading $k' \le k$ submatrix stability of `Matrix.lanczosQ` and `Matrix.lanczosT` with exact prefix agreement of polynomial Krylov approximations for $\deg(p) < k'$, together with an explicit $3 \times 3$ real symmetric tridiagonal witness showing exactness at degree $1 < 2$ and inexactness at degree $2 = k$.

**Main declarations**

- `Matrix.symTridiagonal`, `Matrix.isTridiagonal_symTridiagonal`, `Matrix.isUpperHessenberg_symTridiagonal`, `Matrix.isHermitian_symTridiagonal`, `Matrix.isSymm_symTridiagonal`, `Matrix.symTridiagonal_submatrix_castLE`, `Matrix.IsUpperHessenberg.isTridiagonal_of_isHermitian`.
- `Matrix.IsLanczosDecomp`, `Matrix.IsLanczosDecomp.isArnoldiDecomp`, `Matrix.IsArnoldiDecomp.isHermitian_of_isHermitian`, `Matrix.IsArnoldiDecomp.isTridiagonal_of_isHermitian`, `Matrix.IsArnoldiDecomp.isLanczosDecomp`, `Matrix.isLanczosDecomp_iff_isArnoldiDecomp`, `Matrix.IsLanczosDecomp.conjTranspose_mul_mul`, `Matrix.IsLanczosDecomp.pow_mulVec_single_zero`, `Matrix.IsLanczosDecomp.aeval_mulVec_single_zero`, `Matrix.IsLanczosDecomp.aeval_mulVec_eq_smul`.
- `Matrix.lanczosVec`, `Matrix.lanczosDiag`, `Matrix.lanczosRes`, `Matrix.lanczosSubdiag`, `Matrix.lanczosQ`, `Matrix.lanczosT`, `Matrix.lanczosDiag_eq_inner`, `Matrix.isHermitian_lanczosT`, `Matrix.toEuclideanLin_lanczosVec_eq`, `Matrix.mul_lanczosQ_eq`, `Matrix.isArnoldiRelation_lanczos`, `Matrix.lanczos_pow_mulVec_eq`, `Matrix.lanczos_aeval_mulVec_eq`, `Matrix.lanczos_aeval_mulVec_eq_of_natDegree_lt`.
- `Matrix.lanczosVec_eq_arnoldiVec`, `Matrix.lanczosDiag_eq_arnoldiColCoeff`, `Matrix.lanczosRes_eq_arnoldiRes`, `Matrix.lanczosSubdiag_eq_arnoldiSubdiag`, `Matrix.lanczosQ_eq_arnoldiQ`, `Matrix.lanczosT_eq_arnoldiH`, `Matrix.finrank_krylovSubspace_eq_iff_lanczosSubdiag_ne_zero`, `Matrix.finrank_krylovSubspace_eq_iff_lanczosSubdiag_pos`, `Matrix.orthonormal_lanczosVec`, `Matrix.conjTranspose_lanczosQ_mul_self`, `Matrix.span_lanczosVec_eq_krylovSubspace`, `Matrix.span_col_lanczosQ_eq_krylovSubspace`, `Matrix.isLanczosDecomp_lanczos`, `Matrix.conjTranspose_lanczosQ_mul_mul`.
- `Matrix.lanczosQ_submatrix_castLE`, `Matrix.lanczosT_submatrix_castLE`, `Matrix.lanczos_aeval_prefix_eq`, `Matrix.lanczos_norm_smul_aeval_prefix_eq`, `Matrix.exists_lanczos_exact_and_inexact_fin_three`.

**Sources**: [Parlett 1998](https://doi.org/10.1137/1.9781611971163), *The Symmetric Eigenvalue Problem*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Golub & Meurant 2009](https://doi.org/10.1515/9781400833887), *Matrices, Moments and Quadrature with Applications*; [Lanczos 1950](https://doi.org/10.6028/jres.045.026), *An iteration method for the solution of the eigenvalue problem of linear differential and integral operators*; [Meurant & Strakoš 2006](https://doi.org/10.1017/s096249290626001x), *The Lanczos and conjugate gradient algorithms in finite precision arithmetic*


### Logarithmic Iteration Complexity Bounds for Conjugate Gradient and LSQR

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.LogIterationBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/LogIterationBound.lean) · 6 public theorems · 0 definitions · 271 lines

For Hermitian positive definite matrices $A > 0$ and full-column-rank rectangular matrices $A \in M_{m \times n}(\mathbb{K})$ ($A^* A > 0$) over `[RCLike 𝕜]` ($\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$), this module establishes monotone condition-number upper-bound variants and explicit $\lceil \cdot \rceil \le 1 + \frac{\sqrt{\kappa}}{2} \log(\cdot)$ iteration complexity guarantees for `Matrix.cgIterate` and `Matrix.lsqrIterate` under standard Lean axioms:

1. **Condition-number upper-bound Chebyshev error bounds**: `PaperLib.Matrix.cgIterate_energyNorm_rel_error_le_of_cond_le` (for `A.l2CondNumber ≤ κ`) and `PaperLib.Matrix.lsqrIterate_norm_rel_error_le_of_cond_le` (for `(Aᴴ * A).l2CondNumber ≤ κ`).
2. **Explicit logarithmic iteration complexity bounds**:
- `PaperLib.Matrix.cgIterate_energyNorm_le_of_log_of_cond_le` and `PaperLib.Matrix.cgIterate_energyNorm_le_of_log_add_one`: threshold-iteration (`∀ k`) and `∃ k` (`(k : ℝ) ≤ 1 + (Real.sqrt κ / 2) * Real.log (2 / ε_tol)`) $A$-energy error bounds.
- `PaperLib.Matrix.lsqrIterate_norm_le_of_log_of_cond_le` and `PaperLib.Matrix.lsqrIterate_norm_le_of_log_add_one`: threshold-iteration (`∀ k`) and `∃ k` residual-range error bounds `‖A (x_k - x_⋆)‖ ≤ ε_tol * ‖A (x_0 - x_⋆)‖`.
- `PaperLib.Matrix.cgIterate_zero_l2_rel_error_le_of_log_of_cond_le` and `PaperLib.Matrix.cgIterate_zero_l2_rel_error_le_of_log_add_one`: threshold-iteration (`∀ k`) and `∃ k` (`(k : ℝ) ≤ 1 + (Real.sqrt κ / 2) * Real.log (2 * Real.sqrt κ / ε_tol)`) zero-start Euclidean relative error bounds `‖x_k - x_⋆‖ / ‖x_⋆‖ ≤ ε_tol`.
3. **Concrete `Fin 2` example**: `PaperLib.Matrix.exists_cgIterate_energyNorm_log_add_one_fin_two` on `A = Matrix.diagonal ![4, 1]` and `b = WithLp.toLp 2 ![4, 1]`.

**Main results**

- `PaperLib.Matrix.cgIterate_energyNorm_rel_error_le_of_cond_le`
- `PaperLib.Matrix.lsqrIterate_norm_rel_error_le_of_cond_le`
- `PaperLib.Matrix.cgIterate_energyNorm_le_of_log_of_cond_le`
- `PaperLib.Matrix.cgIterate_energyNorm_le_of_log_add_one`
- `PaperLib.Matrix.lsqrIterate_norm_le_of_log_of_cond_le`
- `PaperLib.Matrix.lsqrIterate_norm_le_of_log_add_one`
- `PaperLib.Matrix.cgIterate_zero_l2_rel_error_le_of_log_of_cond_le`
- `PaperLib.Matrix.cgIterate_zero_l2_rel_error_le_of_log_add_one`
- `PaperLib.Matrix.exists_cgIterate_energyNorm_log_add_one_fin_two`

**Sources**: [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Hestenes & Stiefel 1952](https://doi.org/10.6028/jres.049.044), *Methods of conjugate gradients for solving linear systems*; [Paige & Saunders 1982](https://doi.org/10.1145/355984.355989), *LSQR: An Algorithm for Sparse Linear Equations and Sparse Least Squares*


### Minimal Residual Method (MINRES) for Symmetric Indefinite Operators

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.MINRES` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/MINRES.lean) · 58 public theorems · 9 definitions · 1,043 lines

Operator condition numbers on normed spaces, MINRES iterates and variational/residual-polynomial optimality on finite-dimensional real inner-product spaces, two-interval symmetric Chebyshev approximation, self-adjoint spectral MINRES convergence (Mardal--Winther 2011, Theorem 2.2; Greenbaum 1997, Theorem 3.1.1; Elman--Silvester--Wathen 2014), $B^{-1}$-inner-product preconditioned MINRES for SPD Riesz preconditioners $B : X^* \to X$ and symmetric isomorphisms $A : X \xrightarrow{\sim} X^*$, and dimension-$2$ sharpness and non-vacuity witnesses.

**Main declarations**

- `Polynomial.exists_residualPoly_abs_eval_le_symm_chebyshev`; `ContinuousLinearEquiv.condNumber`.
- `ContinuousLinearEquiv.minresIterate`, `isLeast_norm_sub_minresIterate`, `isLeast_residualPolySet_norm_sub_minresIterate`, `norm_aeval_le_of_isSymmetric`, `norm_sub_minresIterate_le_chebyshev`, `norm_sub_minresIterate_le_condNumber`, `norm_sub_minresIterate_le_of_bounds`, `exists_indefinite_minresIterate_one_eq`.
- `ContinuousLinearMap.WithRieszInner`, `IsRieszPreconditioner.precondMinresIterate`, `isLeast_rieszDualNorm_sub_precondMinres`, `sqrt_sub_precondMinres_le_condNumber`, `sqrt_sub_precondMinres_le_of_condNumber_le`, `exists_precondMinres_fin_two`.

**Sources**: [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Liesen & Strakos 2012](https://doi.org/10.1093/acprof:oso/9780199655410.001.0001), *Krylov Subspace Methods: Principles and Analysis*; [Paige & Saunders 1975](https://doi.org/10.1137/0712047), *Solution of Sparse Indefinite Systems of Linear Equations*


### Metric-Orthogonal Lanczos Decompositions (`K`-Self-Adjoint and `K`-Positive Definite)

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.MetricLanczos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/MetricLanczos.lean) · 44 public theorems · 5 definitions · 1,019 lines

Domain-agnostic numerical linear algebra for $K$-orthogonal Lanczos reductions of $K$-self-adjoint and $K$-positive definite matrices $A \in \mathbb{R}^{n \times n}$ with respect to a symmetric positive definite metric matrix $K \in \mathbb{R}^{n \times n}$:

1. **Metric self-adjointness and metric positive definiteness (`Matrix.IsMetricSelfAdjoint`, `Matrix.IsMetricPosDef`)**: definitions $K A = A^{\mathsf{T}} K$ and $\langle x, A x \rangle_K > 0$ ($x \ne 0$), bilinear symmetry and polynomial closure under `Polynomial.aeval`, and preconditioned symmetric-product realizations (`Matrix.isMetricSelfAdjoint_mul_of_isSymm`, `Matrix.isMetricPosDef_mul_of_posDef`).
2. **Square and rectangular metric Lanczos decompositions (`Matrix.IsMetricLanczosDecomp`, `Matrix.IsRectMetricLanczosDecomp`)**: $K$-orthonormal Lanczos bases $Q$, symmetric tridiagonal compressions $T$, $K$-orthogonal residual vectors $f$, rectangular $(m + 1) \times m$ reductions with forward bridge `Matrix.IsRectMetricLanczosDecomp.isMetricLanczosDecomp`, Galerkin projection `Qᵀ * K * A * Q = T`, symmetry (`isSymm_tridiag`), positive definiteness (`posDef_tridiag`), and positivity of Ritz values (`ritzValues_pos`, `ritzValues₀_pos`).
3. **Ritz vectors, happy breakdown, full eigendecomposition, and constructive existence (`Matrix.ritzVectors`)**: $K$-orthonormality of Ritz vectors (`isQOrthonormal_ritzVectors`), invariant-subspace eigenrelation (`mul_ritzVectors_of_residual_eq_zero`), automatic vanishing of the residual at full dimension $m = |n|$ (`residual_eq_zero_of_card_eq`), complete $K$-orthonormal eigendecomposition and inverse metric factorization $K^{-1} = Z Z^{\mathsf{T}}$ (`full_eigendecomp_of_card_eq`, `full_eigendecomp_fin`), and unconditional existence via $K^{1/2}$-similarity (`Matrix.PosDef.exists_isMetricLanczosDecomp`).

**Main declarations**

- `Matrix.IsMetricSelfAdjoint`, `Matrix.isMetricSelfAdjoint_def`, `Matrix.isMetricSelfAdjoint_iff`, `Matrix.IsMetricPosDef`, `Matrix.isMetricPosDef_def`, `Matrix.isMetricPosDef_iff`, `Matrix.isMetricSelfAdjoint_mul_of_isSymm`, `Matrix.isMetricPosDef_mul_of_posDef`.
- `Matrix.IsMetricLanczosDecomp`, `Matrix.isMetricLanczosDecomp_def`, `Matrix.isMetricLanczosDecomp_iff`, `Matrix.IsRectMetricLanczosDecomp`, `Matrix.isRectMetricLanczosDecomp_def`, `Matrix.isRectMetricLanczosDecomp_iff`, `Matrix.IsRectMetricLanczosDecomp.isMetricLanczosDecomp`.
- `Matrix.IsMetricLanczosDecomp.galerkin_eq`, `Matrix.IsMetricLanczosDecomp.isSymm_tridiag`, `Matrix.IsMetricLanczosDecomp.posDef_tridiag`, `Matrix.IsMetricLanczosDecomp.ritzValues_pos`, `Matrix.IsMetricLanczosDecomp.ritzValues₀_pos`.
- `Matrix.ritzVectors`, `Matrix.ritzVectors_def`, `Matrix.IsMetricLanczosDecomp.isQOrthonormal_ritzVectors`, `Matrix.IsMetricLanczosDecomp.mul_ritzVectors_of_residual_eq_zero`, `Matrix.IsMetricLanczosDecomp.residual_eq_zero_of_card_eq`, `Matrix.IsMetricLanczosDecomp.full_eigendecomp_of_card_eq`, `Matrix.IsMetricLanczosDecomp.full_eigendecomp_fin`, `Matrix.PosDef.exists_isMetricLanczosDecomp`.

**Sources**: [Saad 2011](https://doi.org/10.1137/1.9781611970739), *Numerical Methods for Large Eigenvalue Problems*; [Parlett 1998](https://doi.org/10.1137/1.9781611971163), *The Symmetric Eigenvalue Problem*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Lanczos 1950](https://doi.org/10.6028/jres.045.026), *An iteration method for the solution of the eigenvalue problem of linear differential and integral operators*


### Metric Lanczos Krylov Exactness and Gauss--Lanczos Quadrature

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.MetricLanczosQuadrature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/MetricLanczosQuadrature.lean) · 9 public theorems · 0 definitions · 537 lines

Krylov polynomial exactness and Gauss--Lanczos quadrature identities for $K$-metric Lanczos decompositions $A Q = Q T + f e_{m-1}^{\mathsf{T}}$ with $K$-self-adjoint $A$. All results are proved unconditionally under standard Lean axioms:

1. **Krylov polynomial exactness**: for any polynomial $p \in \mathbb{R}[X]$ with $\deg(p) < m$ ($m \ge 1$), $p(A) q_0 = Q (p(T) e_0)$ and $w^{\mathsf{T}} p(A) q_0 = (Q^{\mathsf{T}} w)^{\mathsf{T}} p(T) e_0$, where $q_0 = Q e_0$ is the initial $K$-normalized Lanczos vector.
2. **Gauss--Lanczos Quadrature Theorem**: when $K A = A^{\mathsf{T}} K$ and $m \ge 1$, the $m$-point metric Lanczos quadrature rule is exact for all polynomials $p \in \mathbb{R}[X]$ of degree at most $2m - 1$: \[ \langle q_0, p(A) q_0 \rangle_K = e_0^{\mathsf{T}} p(T) e_0 = \sum_{j=0}^{m-1} (e_0^{\mathsf{T}} y_j)^2\, p(\theta_j) \] for any orthonormal spectral factorization $T = Y \mathrm{diag}(\theta) Y^{\mathsf{T}}$, and in particular at the Ritz spectral decomposition of $T$.

**Main results**

- `PaperLib.Matrix.isTridiagonal_pow_single_zero_eq_zero`, `PaperLib.Matrix.IsMetricLanczosDecomp.pow_mulVec_col_zero`, `PaperLib.Matrix.IsMetricLanczosDecomp.aeval_mulVec_col_zero`, `PaperLib.Matrix.IsMetricLanczosDecomp.dotProduct_aeval_mulVec`: tridiagonal lower-band sparsity and monomial, polynomial, and linear-functional Krylov exactness for $\deg(p) < m$.
- `PaperLib.Matrix.IsMetricLanczosDecomp.qInner_pow_eq_dotProduct`, `PaperLib.Matrix.IsMetricLanczosDecomp.qInner_aeval_eq_dotProduct`, `PaperLib.Matrix.IsMetricLanczosDecomp.qInner_aeval_eq_sum`, `PaperLib.Matrix.IsMetricLanczosDecomp.qInner_aeval_eq_quadrature`, `PaperLib.Matrix.IsMetricLanczosDecomp.qInner_aeval_eq_sum_ritzValues`: Gauss--Lanczos quadrature exactness for $\deg(p) \le 2m - 1$ in tridiagonal, general orthogonal spectral, and canonical Ritz spectral forms.

**Sources**: [Golub & Meurant 2009](https://doi.org/10.1515/9781400833887), *Matrices, Moments and Quadrature with Applications*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*


### Operator Golub–Kahan Bidiagonalization on Finite-Dimensional Real Hilbert Spaces

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.OperatorGKB` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/OperatorGKB.lean) · 59 public theorems · 9 definitions · 775 lines

Operator-form Golub–Kahan lower bidiagonalization (GKB) for linear maps `T : X →ₗ[ℝ] Y` between finite-dimensional real inner product spaces, proved under standard Lean axioms:

1. **Transpose of rectangular `k × (k + 1)` upper bidiagonal matrices (`(Matrix.rectUpperBidiag γ δSub)ᵀ`)**: off-band vanishing, lower bidiagonality, top `k × k` restriction to `Matrix.lowerBidiag`, and injectivity of `(rectUpperBidiag γ δSub)ᵀ.toEuclideanLin` whenever every main-diagonal entry `γ j` is nonzero.
2. **Operator Golub–Kahan bidiagonalization (`LinearMap.gkbState`, `LinearMap.gkbU`, `LinearMap.gkbV`, `LinearMap.gkbDelta`, `LinearMap.gkbGamma`)**: 0-indexed operator-adjoint recurrence starting from `b : Y`, unconditional unnormalized two-term identities, and isometric equivariance under `eX : X' ≃ₗᵢ[ℝ] X` and `eY : Y' ≃ₗᵢ[ℝ] Y`.
3. **Orthonormality, Krylov subspaces, and finite termination (`LinearMap.gkbTerminateStep`)**: orthonormality of `gkbU` and `gkbV` prior to breakdown, span equalities and `OrthonormalBasis` constructors for the normal-operator Krylov subspaces, termination in at most `min (Module.finrank ℝ X) (Module.finrank ℝ Y)` steps with `gkbTerminateStep_eq_zero_iff`, and a concrete two-step rank-`2` witness on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `Matrix.transpose_rectUpperBidiag_apply_of_ne`, `Matrix.isLowerBidiagonal_transpose_rectUpperBidiag`, `Matrix.transpose_rectUpperBidiag_submatrix_castSucc`, `Matrix.injective_mulVec_transpose_rectUpperBidiag`, `Matrix.injective_toEuclideanLin_transpose_rectUpperBidiag`.
- `LinearMap.gkbState`, `LinearMap.gkbU`, `LinearMap.gkbV`, `LinearMap.gkbDelta`, `LinearMap.gkbGamma`, `LinearMap.gkbDelta_succ_smul_gkbU_succ`, `LinearMap.gkbGamma_succ_smul_gkbV_succ`.
- `LinearMap.gkbDelta_comp_linearIsometryEquiv`, `LinearMap.gkbGamma_comp_linearIsometryEquiv`, `LinearMap.map_gkbU_comp_linearIsometryEquiv`, `LinearMap.map_gkbV_comp_linearIsometryEquiv`.
- `LinearMap.orthonormal_gkbV`, `LinearMap.orthonormal_gkbU`, `LinearMap.span_gkbV_eq_krylovSubspace`, `LinearMap.span_gkbU_eq_krylovSubspace`, `LinearMap.gkbVOrthonormalBasis`, `LinearMap.gkbUOrthonormalBasis`, `LinearMap.exists_gkbGamma_mul_gkbDelta_eq_zero`, `LinearMap.gkbTerminateStep`, `LinearMap.gkbTerminateStep_eq_zero_iff`, `LinearMap.exists_gkb_orthonormal_fin_two`.

**Sources**: [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Golub & Kahan 1965](https://doi.org/10.1137/0702016), *Calculating the Singular Values and Pseudo-Inverse of a Matrix*; [Paige & Saunders 1982](https://doi.org/10.1145/355984.355989), *LSQR: An Algorithm for Sparse Linear Equations and Sparse Least Squares*


### Operator Bidiagonal Least Squares and the Paige–Saunders LSQR Recurrence

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.OperatorLSQR` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/OperatorLSQR.lean) · 22 public theorems · 14 definitions · 768 lines

Projected Golub–Kahan bidiagonal least-squares approximations and the Paige–Saunders LSQR Givens QR update for linear maps `T : X →ₗ[ℝ] Y` between finite-dimensional real inner product spaces, proved under standard Lean axioms:

1. **Operator Moore–Penrose characterization (`LinearMap.eq_moorePenroseInverse_apply_iff`)**: normal-equation and kernel-orthogonality characterization `x = A.moorePenroseInverse y ↔ A.adjoint (A x - y) = 0 ∧ x ∈ (LinearMap.ker A)ᗮ`.
2. **Bidiagonal least-squares subproblem and exact termination (`LinearMap.gkbBidiag`, `LinearMap.gkbCoeff`, `LinearMap.gkbApprox`)**: unconditional forward and adjoint bidiagonal expansions, isometric residual reduction, Krylov variational minimization, normal residual `‖T.adjoint (T (T.gkbApprox b k) - b)‖ = γ_k δ_k |y_{k-1}|`, and unconditional recovery `T.gkbApprox b (T.gkbTerminateStep b) = T.moorePenroseInverse b`.
3. **Paige–Saunders Givens QR update (`LinearMap.lsqrState`, `LinearMap.lsqrIterate`)**: streaming QR update matching `T.gkbApprox b k` for all `k ≤ T.gkbTerminateStep b`, exact recovery of `T.moorePenroseInverse b` at termination, and a concrete two-step witness on `EuclideanSpace ℝ (Fin 2)` separating `T.lsqrIterate b 1 ≠ T.moorePenroseInverse b` prior to termination.

**Main declarations**

- `LinearMap.eq_moorePenroseInverse_apply_iff`.
- `LinearMap.gkbBidiag`, `LinearMap.gkbCoeff`, `LinearMap.gkbApprox`, `LinearMap.apply_sum_gkbV_sub_eq`, `LinearMap.adjoint_sum_gkbU_eq`, `LinearMap.norm_apply_sum_gkbV_sub_eq`, `LinearMap.norm_apply_gkbApprox_sub_le`, `LinearMap.adjoint_residual_gkbApprox`, `LinearMap.norm_adjoint_residual_gkbApprox`, `LinearMap.gkbApprox_gkbTerminateStep`.
- `LinearMap.lsqrState`, `LinearMap.lsqrIterate`, `LinearMap.lsqrIterate_eq_gkbApprox_of_gkbGamma_ne_zero`, `LinearMap.lsqrIterate_eq_gkbApprox`, `LinearMap.lsqrIterate_gkbTerminateStep`, `LinearMap.exists_gkbTerminateStep_eq_two`.

**Sources**: [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Paige & Saunders 1982](https://doi.org/10.1145/355984.355989), *LSQR: An Algorithm for Sparse Linear Equations and Sparse Least Squares*; [Golub & Kahan 1965](https://doi.org/10.1137/0702016), *Calculating the Singular Values and Pseudo-Inverse of a Matrix*


### Split vs. One-Sided Equivalence and Spectral Termination for Preconditioned Conjugate Gradients

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.PreconditionedCG` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/PreconditionedCG.lean) · 14 public theorems · 0 definitions · 492 lines

This module establishes the exact algebraic, spectral, Krylov, and variational equivalence between split preconditioning ($P^{-1/2} A P^{-1/2}$) and one-sided left preconditioning ($P^{-1} A$) for Preconditioned Conjugate Gradients (PCG), together with exact finite-termination theorems under standard Lean axioms:

1. **Split vs. one-sided similarity and shifted rank**: for SPD $P$, we prove `CFC.sqrt P⁻¹ = (CFC.sqrt P)⁻¹` and similarity of $P^{-1} A$ and $P^{-1/2} A P^{-1/2}$ preserving characteristic polynomial, spectrum, minimal polynomial, and shifted rank $\mathrm{rank}(P^{-1/2} A P^{-1/2} - I) = \mathrm{rank}(A - P)$.
2. **One-sided Krylov and variational equivalence (Saad 2003, §9.2)**: for SPD $A$ and SPD preconditioner $P$ (with inverse preconditioner $K = P^{-1}$), we establish Krylov-subspace membership, Galerkin residual orthogonality, and energy-norm variational optimality of PCG over the one-sided affine Krylov space $x_0 + \mathcal{K}_k(P^{-1} A, P^{-1}(b - A x_0))$.
3. **Exact PCG termination and `[Nontrivial]` witness**: exact PCG convergence in at most the distinct eigenvalue count of $K^{1/2} A K^{1/2}$, the minimal polynomial degree of $P^{-1} A$, $\mathrm{rank}(K^{1/2} A K^{1/2} - I) + 1$, or $\mathrm{rank}(A - P) + 1$ steps, plus a concrete `Fin 3` SPD witness $(A, P)$ with $P \ne I$ where step `1` is strictly inexact and step `2` attains $A^{-1} b$.

**Main declarations**

- `Matrix.cfc_sqrt_inv_eq_inv_cfc_sqrt`, `Matrix.leftPrecond_eq_conj_pcgPrecondMatrix`, `Matrix.charpoly_leftPrecond_eq_pcgPrecondMatrix`, `Matrix.spectrum_leftPrecond_eq_pcgPrecondMatrix`, `Matrix.minpoly_leftPrecond_eq_pcgPrecondMatrix`, `Matrix.rank_pcgPrecondMatrix_inv_sub_one_eq_rank_sub`.
- `Matrix.pcgIterate_sub_mem_krylovSubspace_leftPrecond`, `Matrix.pcgIterate_orthog_leftPrecond`, `Matrix.isLeast_energyNorm_pcgIterate_sub_leftPrecond`.
- `Matrix.pcgIterate_eq_of_distinctEigenvalueCount_le`, `Matrix.pcgIterate_eq_of_natDegree_minpoly_leftPrecond_le`, `Matrix.pcgIterate_eq_of_rank_sub_one_add_one_le`, `Matrix.pcgIterate_inv_eq_of_rank_sub_add_one_le`.
- `Matrix.exists_pcg_distinctEigenvalue_termination_fin_three`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Vuik, Segal & Meijerink 1999](https://doi.org/10.1006/jcph.1999.6255), *An Efficient Preconditioned CG Method for the Solution of a Class of Layered Problems with Extreme Contrasts in the Coefficients*


### Variable-Preconditioned GCR / GMRESR and Economical Upper-Triangular Implementation

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.PreconditionedGCR` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/PreconditionedGCR.lean) · 73 public theorems · 11 definitions · 1,232 lines

Algebraic and Euclidean optimality theory for variable-preconditioned Generalized Conjugate Residual (GCR) / GMRESR (Eisenstat–Elman–Schultz 1983, van der Vorst–Vuik 1994) and its economical upper-triangular implementation (Jiránek–Rozložník–Gutknecht 2008, Notay 2010). All results are proved unconditionally under standard Lean axioms:

1. **Upper-triangular GCR factorizations (`Matrix.IsGCRFactorization`)**: relation $A Z = C \Gamma$ with orthonormal columns $C^{\top} C = I_m$ (`Matrix.IsUnitaryCols`) and upper triangular $\Gamma \in M_{m \times m}(\mathbb{R})$ (`Matrix.IsUpperTriangular`) having strictly positive diagonal entries, determinant positivity $\det(\Gamma) = \prod_j \Gamma_{j, j} > 0$, invertibility and upper triangularity of $\Gamma^{-1}$, compression $C^{\top} (A Z) = \Gamma$, columnwise constructor, and leading-prefix closure.
2. **Modified Gram–Schmidt orthogonalization and stepwise residual recursion (`Matrix.gcrOrthogStep`, `Matrix.gcrOrthogCoeff`, `Matrix.gcrResStep`)**: exact expansion and orthogonality of the sequential Modified Gram–Schmidt loop, identity with classical Gram–Schmidt coefficients $C^{\top} w$, one-step extension of a GCR factorization by a new search direction, equivalence of stepwise residuals with the projected residual $\mathbf{r}_0 - C (C^{\top} \mathbf{r}_0)$, Pythagorean stepwise and cumulative norm-drop identities $\|\mathbf{r}_{t+1}\|_2^2 = \|\mathbf{r}_t\|_2^2 - \alpha_t^2$, and monotonic residual decrease.
3. **Economical GCR update, Euclidean minimal-residual optimality, and exactness (`Matrix.gcrCoeff`, `Matrix.gcrResidual`, `Matrix.gcrEconUpdate`)**: exact residual identity $\mathbf{b} - A \mathbf{u}_m = \mathbf{r}_0 - C \mathbf{a}$ (specializing at $\mathbf{u}_0 = 0$ to $\mathbf{u}_m = Z (\Gamma^{-1} \mathbf{a})$), Galerkin orthogonality $C^{\top} \mathbf{r}_m = 0$ and $(A Z)^{\top} \mathbf{r}_m = 0$, Pythagorean residual expansion over $\mathbf{u}_0 + \mathrm{range}(Z)$, unique global minimal-residual optimality (`IsLeast`), necessary and sufficient exactness $\mathbf{r}_m = 0 \iff \mathbf{r}_0 \in \mathrm{range}(A Z)$, and full-dimension termination at $m = |I|$.
4. **Equivalence with standard recursive GCR / GMRESR (`Matrix.gcrStandardDir`, `Matrix.gcrStandardDirMatrix`, `Matrix.gcrStandardUpdate`)**: recursive search directions $\mathbf{p}_j = \Gamma_{j, j}^{-1}(\mathbf{z}_j - \sum_{i < j} \Gamma_{i, j} \mathbf{p}_i)$ satisfying $P \Gamma = Z$, $P = Z \Gamma^{-1}$, $A P = C$, stepwise residual tracking, and exact equality of final iterates and residuals between the economical and standard GCR updates.
5. **Concrete `Fin 3` witnesses**: 2-step variable-preconditioned GCR on a non-symmetric matrix $A$ with $\Gamma_{0, 1} \ne 0$, both $\mathbf{u}_0 = 0$ and $\mathbf{u}_0 \ne 0$, strict residual drop, exact residual match, and a negative witness failing `Matrix.IsGCRFactorization`.

**Main definitions**

- `Matrix.IsGCRFactorization`: predicate for an $m$-step GCR factorization $A Z = C \Gamma$ with orthonormal columns `C.IsUnitaryCols` and upper-triangular `Γ` having positive diagonal.
- `Matrix.gcrCoeff`, `Matrix.gcrResidual`, `Matrix.gcrEconUpdate`: GCR projection coefficients $C^{\top} \mathbf{r}_0$, projected residual $\mathbf{r}_0 - C (C^{\top} \mathbf{r}_0)$, and economical update $\mathbf{u}_0 + Z (\Gamma^{-1} C^{\top} \mathbf{r}_0)$.
- `Matrix.gcrOrthogStep`, `Matrix.gcrOrthogCoeff`, `Matrix.gcrResStep`: sequential Modified Gram–Schmidt orthogonalization loop, MGS coefficients, and stepwise residual recursion.
- `Matrix.gcrStandardDir`, `Matrix.gcrStandardDirMatrix`, `Matrix.gcrStandardUpdate`: standard recursive GCR / GMRESR search directions and iterates.

**Main results**

- `Matrix.IsGCRFactorization.det_gamma_pos`, `Matrix.IsGCRFactorization.isUnit_gamma`, `Matrix.IsGCRFactorization.isUpperTriangular_inv`, `Matrix.IsGCRFactorization.transpose_mul_mul`, `Matrix.IsGCRFactorization.of_cols`, `Matrix.IsGCRFactorization.prefix`: algebraic structure, triangular invertibility, compression, and leading-prefix closure.
- `Matrix.gcrOrthogStep_expansion`, `Matrix.IsUnitaryCols.gcrOrthogCoeff_eq_transpose_mulVec`, `Matrix.IsUnitaryCols.transpose_mulVec_gcrOrthogStep`, `Matrix.IsGCRFactorization.extend_mgs`, `Matrix.IsUnitaryCols.norm_sq_gcrResStep_succ`, `Matrix.IsUnitaryCols.norm_sq_gcrResidual_eq`, `Matrix.IsUnitaryCols.antitone_norm_gcrResStep`, `Matrix.IsGCRFactorization.gcrStep_recursive_eq`: Modified Gram–Schmidt extension, Pythagorean residual norm drop, and monotone residual descent.
- `Matrix.IsGCRFactorization.residual_gcrEconUpdate_eq`, `Matrix.IsGCRFactorization.transpose_mulVec_residual_gcrEconUpdate`, `Matrix.IsGCRFactorization.transpose_mul_mulVec_residual_gcrEconUpdate`, `Matrix.IsGCRFactorization.norm_sq_residual_add_mulVec`, `Matrix.IsGCRFactorization.isLeast_norm_residual_gcrEconUpdate`, `Matrix.IsGCRFactorization.isLeast_norm_linearResidual_gcrEconUpdate`, `Matrix.IsGCRFactorization.eq_gcrEconUpdate_of_norm_residual_eq`, `Matrix.IsGCRFactorization.residual_gcrEconUpdate_eq_zero_iff`, `Matrix.IsGCRFactorization.residual_gcrEconUpdate_eq_zero_of_card_eq`: exact residual identity, Galerkin orthogonality, global minimal-residual optimality, uniqueness, and exact termination.
- `Matrix.IsGCRFactorization.gcrStandardDirMatrix_mul_gamma`, `Matrix.IsGCRFactorization.gcrStandardDirMatrix_eq_mul_inv`, `Matrix.IsGCRFactorization.mul_gcrStandardDirMatrix`, `Matrix.IsGCRFactorization.residual_gcrStandardUpdate_eq`, `Matrix.IsGCRFactorization.gcrEconUpdate_eq_standardGCR`: equivalence with standard recursive GCR.
- `Matrix.exists_isGCRFactorization_and_not_fin_three`: concrete 3-dimensional positive and negative witnesses.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [van der Vorst 2003](https://doi.org/10.1017/cbo9780511615115), *Iterative Krylov Methods for Large Linear Systems*; [Eisenstat, Elman & Schultz 1983](https://doi.org/10.1137/0720023), *Variational Iterative Methods for Nonsymmetric Systems of Linear Equations*; [Van der Vorst & Vuik 1994](https://doi.org/10.1002/nla.1680010404), *GMRESR: a family of nested GMRES methods*


### Prescribed GMRES Convergence and Greenbaum--Pták--Strakoš Realization

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.PrescribedGMRES` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/PrescribedGMRES.lean) · 3 public theorems · 2 definitions · 585 lines

Constructive realization of arbitrary prescribed GMRES residual-norm histories and nonzero eigenvalues for any given unitary residual basis (Greenbaum--Pták--Strakoš 1996 / Duintjer Tebbens--Meurant 2014).

**Main declarations**

- `Matrix.exists_matrix_charpoly_eq_and_isNestedResidualBasis`
- `Matrix.exists_matrix_charpoly_eq_and_sq_norm_sub_gmresIterate_eq_sum`
- `Matrix.exists_prescribedGmres_fin_two`

**Sources**: [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Liesen & Strakos 2012](https://doi.org/10.1093/acprof:oso/9780199655410.001.0001), *Krylov Subspace Methods: Principles and Analysis*; [Greenbaum, Pták & Strakoš 1996](https://doi.org/10.1137/s0895479894275030), *Any Nonincreasing Convergence Curve is Possible for GMRES*; [Tebbens & Meurant 2012](https://doi.org/10.1137/110843666), *Any Ritz Value Behavior Is Possible for Arnoldi and for GMRES*


### Projected Conjugate Residual Method and Range-Restricted Chebyshev Convergence

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.ProjectedConjugateResidual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/ProjectedConjugateResidual.lean) · 16 public theorems · 5 definitions · 979 lines

This module develops projected Conjugate Residual (CR) theory on an orthogonal subspace $P = Z Z^\top$ ($Z^\top Z = I_k$), connecting the matrix-free primitive-vector implementation with reduced-space CR (`Matrix.crState`), proving projected-CR descent and step-length bounds under positive curvature (SOL) and Limited Positive Curvature (LPC), and proving range-restricted Chebyshev geometric convergence for $J^\top J$ on $\mathrm{range}(J^\top)$. All results are proved unconditionally under standard Lean axioms:

1. **Matrix-free primitive-vector projected CR (`Matrix.ProjCRFlag`, `Matrix.ProjCRPrimState`, `Matrix.projCRPrimStep`, `Matrix.projCRPrimState`)**: ambient primitive vectors $(\tilde{d}, \tilde{r}, \tilde{y}, \tilde{H}_r, \tilde{H}_y)$ updated using only $H \cdot$ and $P \cdot$, and exact algebraic equivalence $Z^\top \tilde{x}^{(t)} = x_{\mathrm{red}}^{(t)}$ with reduced CR `crState (Zᵀ H Z) (Zᵀ g) t`.
2. **Reduced-operator norm and step-length bounds (`Matrix.l2_opNorm_projected_le`, `Matrix.projectedCR_sol_properties`, `Matrix.projectedCR_lpc_properties`)**: $\|Z^\top H Z\|_2 \le \|H\|_2$, together with both the $\mathrm{SOL}$ branch $\langle g, d^{(s)} \rangle \le -\langle d^{(s)}, H d^{(s)} \rangle \le -\sigma \|d^{(s)}\|_2^2$, $\|d^{(s)}\|_2 \ge (\sigma / \kappa^2) \|Z^\top g\|_2$ and the $\mathrm{LPC}$ branch $\langle g, r^{(t)} \rangle = -\|r^{(t)}\|_2^2$, $\|r^{(t)}\|_2 \ge (\tau / \sqrt{\tau^2 + \kappa^2}) \|Z^\top g\|_2$.
3. **Range-restricted Chebyshev convergence (`Matrix.eigenvalues_conjTranspose_mul_self_mem_Icc`, `Matrix.norm_sub_starProjection_krylovSubspace_le_chebyshev`, `Matrix.norm_mul_sub_starProjection_krylovSubspace_le_chebyshev`)**: for $J \in \mathbb{R}^{c \times d}$ whose smallest positive and largest singular values lie in $[\sigma_c, \sigma_1]$ ($0 < \sigma_c \le \sigma_1$), orthogonal projection of $g$ onto $\mathcal{K}_t(J^\top J, J^\top J g)$ achieves $$\|J (I - \Pi_t) g\|_2 \le 2 \sigma_1 \left(\frac{\sigma_1 / \sigma_c - 1} {\sigma_1 / \sigma_c + 1}\right)^t \|P_{\mathrm{range}(J^\top)} g\|_2.$$
4. **Concrete `Fin 3 → Fin 2` witness (`Matrix.exists_projectedCR_fin3_witness`)**: explicit rank-2 subspace projection $Z \in \mathbb{R}^{3 \times 2}$ confirming primitive-vs-reduced CR equivalence and projected descent bounds.

**Main definitions**

- `Matrix.ProjCRFlag`: termination flag (`SOL` or `LPC`) for projected CR.
- `Matrix.ProjCRPrimState`: ambient primitive-vector state $(\tilde{d}, \tilde{r}, \tilde{y}, \tilde{H}_r, \tilde{H}_y)$.
- `Matrix.projCRPrimInit`, `Matrix.projCRPrimStep`, `Matrix.projCRPrimState`: matrix-free primitive projected CR initialization, step, and `t`-th state.

**Main results**

- `Matrix.projCRPrimInit_def`, `Matrix.projCRPrimStep_def`, `Matrix.projCRPrimState_zero`, `Matrix.projCRPrimState_succ`: definitional and recursive equations for `projCRPrimState`.
- `Matrix.isHermitian_projected`, `Matrix.norm_toEuclideanLin_of_orth`, `Matrix.l2_opNorm_le_one_of_orth`, `Matrix.l2_opNorm_transpose_le_one_of_orth`, `Matrix.l2_opNorm_projected_le`: symmetry, isometric lifting, and spectral norm compression.
- `Matrix.projCRPrimState_eq_crState`: exact algebraic equivalence with reduced CR.
- `Matrix.projectedCR_sol_properties`, `Matrix.projectedCR_lpc_properties`: descent and step-length lower bounds in the SOL and LPC regimes.
- `Matrix.eigenvalues_conjTranspose_mul_self_mem_Icc`, `Matrix.norm_sub_starProjection_krylovSubspace_le_chebyshev`, `Matrix.norm_mul_sub_starProjection_krylovSubspace_le_chebyshev`: range-restricted Chebyshev convergence bounds for $J^\top J$.
- `Matrix.exists_projectedCR_fin3_witness`: concrete `Fin 3 → Fin 2` projected CR witness.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Stiefel 1955](https://doi.org/10.1007/bf02564277), *Relaxationsmethoden bester Strategie zur Lösung linearer Gleichungssysteme*; [Paige & Saunders 1975](https://doi.org/10.1137/0712047), *Solution of Sparse Indefinite Systems of Linear Equations*


### Randomized Lanczos Extremal Eigenvalue and Rayleigh-Quotient Estimation

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.RandomizedLanczos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/RandomizedLanczos.lean) · 59 public theorems · 12 definitions · 1,499 lines

Krylov shift invariance, spherical tail bounds, Rayleigh-quotient predicates, minimum Ritz values, Kuczyński–Woźniakowski bounds, negative-curvature oracles, and Vandermonde sharpness.

**Main definitions**

- `PaperLib.Matrix.lanczosRelIterBound`, `PaperLib.Matrix.lanczosMinEigIterBound`, `PaperLib.Matrix.HasKrylovRayleighLe`, `PaperLib.Matrix.krylovMinRayleigh`, `PaperLib.Matrix.HasKrylovNegCurvDir`, `PaperLib.Matrix.krylovRayleighOracle`, `PaperLib.Matrix.lanczosMinEigOracle`

**Main results**

- `PaperLib.Module.End.krylovSubspace_add_smul_one`, `PaperLib.ProbabilityTheory.uniformSphereMeasure_real_abs_inner_le_div_sinh`, `PaperLib.Matrix.krylovRayleighLe_compl_prob_le_div_sinh`, `PaperLib.Matrix.krylovMinRayleigh_relError_prob_le`, `PaperLib.Matrix.lanczosMinEigOracle_spec_prob_ge`, `PaperLib.Matrix.hasKrylovRayleighLe_compl_measure_pos_of_diagonal`

**Sources**: [Parlett 1998](https://doi.org/10.1137/1.9781611971163), *The Symmetric Eigenvalue Problem*; [Saad 2011](https://doi.org/10.1137/1.9781611970739), *Numerical Methods for Large Eigenvalue Problems*; [Kuczyński & Woźniakowski 1992](https://doi.org/10.1137/0613066), *Estimating the Largest Eigenvalue by the Power and Lanczos Algorithms with a Random Start*; [Royer, O’Neill & Wright 2019](https://doi.org/10.1007/s10107-019-01362-7), *A Newton-CG algorithm with complexity guarantees for smooth unconstrained optimization*


### Range-Restricted Krylov Subspaces, Successive QR Shifting, and Spectral Regularization

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.RangeRestricted` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/RangeRestricted.lean) · 56 public theorems · 7 definitions · 1,146 lines

Algebraic and Euclidean foundations for range-restricted (shifted) Krylov subspace methods, successive QR shifting of rectangular Arnoldi and bi-Lanczos decompositions, QR singular-value invariance, SVD inverted-noise / TSVD bias–variance splitting, and Morozov's discrepancy principle:

1. **Shifted Krylov subspaces (`Module.End`)**: equivariance `(f.krylovSubspace v m).map (f ^ l) = f.krylovSubspace ((f ^ l) v) m`, range containment, nesting in `f.krylovSubspace v (m + l)`, shift composition, and polynomial characterization.
2. **Prefix restriction of rectangular upper-Hessenberg relations (`Matrix`)**: leading-column and leading-block prefix matrices `Matrix.prefixCols` and `Matrix.rectPrefix`, prefix restriction for any rectangular upper-Hessenberg Krylov relation `A * V.firstCols = V * M`, and specializations to `Matrix.IsRectArnoldi` and `Matrix.IsBiLanczosDecomp`.
3. **Successive thin/full QR shifting (`Matrix.IsSuccessiveQRChain`, `Matrix.shiftedBasis`)**: unconditional existence via `Matrix.exists_thin_qr_factorization` and `Matrix.exists_qr_factorization`, shifted recurrence `A * W^{(s)} = W^{(s+1)} * R^{(s+1)}`, inductive power identity `A ^ s * V_{[m]} = W^{(s)} * P_s`, inverse-factor recurrence and column-space identification `range(W^{(l)}) = krylovSubspace A (A^l b) m`, and unitary-column preservation under Arnoldi.
4. **Reduced least-squares equivalence and QR singular-value invariance**: exact residual factorization `A * W^{(l)} y - b = V * Q_full * (R_full y - β Q_fullᴴ e₀)`, exact Euclidean least-squares reduction for range-restricted GMRES, exact `qmrPseudoNorm` reduction and two-sided Euclidean spectral-norm sandwich for range-restricted QMR, and QR singular-value invariance `(toEuclideanLin (Q * R)).singularValues = (toEuclideanLin R).singularValues`.
5. **SVD inverted-noise expansion, TSVD bias–variance splitting, and discrepancy principle**: exact SVD formula for `A⁻¹ b = A⁻¹ b_exact + A⁻¹ e`, two-sided inverted-noise amplification bounds, rank-`k` TSVD orthogonal bias–variance error decomposition `Matrix.tsvdApprox`, and Morozov discrepancy principle bounds (`Matrix.IsDiscrepancyAdmissible`), together with concrete `Fin 2` separation witnesses.

**Main declarations**

- `Module.End.map_pow_krylovSubspace`, `Module.End.map_krylovSubspace`, `Module.End.krylovSubspace_pow_le_range_pow`, `Module.End.krylovSubspace_pow_le_add`, `Module.End.map_pow_krylovSubspace_pow`, `Module.End.mem_krylovSubspace_pow_iff_exists_degreeLT`.
- `Matrix.prefixCols`, `Matrix.rectPrefix`, `Matrix.IsRectUpperHessenberg.mul_prefixCols_eq`, `Matrix.IsRectArnoldi.prefix`, `Matrix.IsBiLanczosDecomp.prefix`.
- `Matrix.IsSuccessiveQRChain`, `Matrix.shiftedBasis`, `Matrix.shiftedBasis_self`, `Matrix.exists_isSuccessiveQRChain`, `Matrix.IsSuccessiveQRChain.mul_shiftedBasis`, `Matrix.IsSuccessiveQRChain.pow_mul_prefixCols`, `Matrix.IsSuccessiveQRChain.shiftedBasis_succ_eq_mul_inv`, `Matrix.IsSuccessiveQRChain.range_toEuclideanLin_shiftedBasis`, `Matrix.IsSuccessiveQRChain.range_toEuclideanLin_shiftedBasis_eq_krylovSubspace`, `Matrix.IsSuccessiveQRChain.isUnitaryCols_shiftedBasis`.
- `Matrix.shiftedResidual_eq`, `Matrix.norm_shiftedResidual_eq_of_isUnitaryCols`, `Matrix.forall_norm_shiftedResidual_le_iff_isLeastSquaresSol`, `Matrix.qmrPseudoNorm_shiftedResidual_eq_of_isBiorthogonalPair`, `Matrix.forall_qmrPseudoNorm_shiftedResidual_le_iff_isLeastSquaresSol`, `Matrix.norm_shiftedResidual_sandwich_of_isBiorthogonalPair`, `Matrix.singularValues_mul_of_isUnitaryCols`.
- `Matrix.tsvdApprox`, `Matrix.svd_inv_toEuclideanLin_add`, `Matrix.norm_sq_svd_inv_toEuclideanLin`, `Matrix.norm_svd_inv_toEuclideanLin_sandwich`, `Matrix.norm_sq_sub_tsvdApprox`, `Matrix.IsDiscrepancyAdmissible`, `Matrix.IsDiscrepancyAdmissible.of_toEuclideanLin_eq`, `Matrix.IsDiscrepancyAdmissible.norm_toEuclideanLin_sub_exact_le`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Calvetti & Reichel 2003](https://doi.org/10.1023/a:1026083619097), *Tikhonov Regularization of Large Linear Problems*


### Krylov Subspace Recycling, GCRO-DR Deflation, and Petrov–Galerkin Harmonic Ritz Pairs

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.Recycling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/Recycling.lean) · 70 public theorems · 8 definitions · 977 lines

Algebraic, variational, and spectral foundations for Krylov subspace recycling and deflated restarting over real or complex Euclidean spaces (`[RCLike 𝕜]`):

1. **Recycled basis pairs, minimum-residual updates, and oblique deflation (`Matrix.IsRecycledPair`, `Matrix.recycledUpdate`, `Matrix.recycledResidual`, `Matrix.deflatedOperator`)**: recycled search/image pairs $(U, C)$ satisfying $A U = C$ and $C^* C = I_J$, affine minimum-residual update $x_1 = x_0 + U C^* r_0$, projected residual $r_1 = r_0 - C C^* r_0$, orthogonal complementarity $C^* r_1 = 0$, exact Pythagorean residual and least-squares excess identities, Hermitian idempotence and spectral norm contractivity of $I - C C^*$, kernel and residual annihilation on $\mathrm{ran}(U)$ and $\mathrm{ran}(A U)$, and constructive realization from thin QR factorizations $A \widetilde{Y} = Q R$.
2. **GCRO-DR augmented search/test bases and block Hessenberg compression (`Matrix.gcrodrVHat`, `Matrix.gcrodrWHat`, `Matrix.gcrodrGHat`)**: Parks–de Sturler–Mackey– Johnson–Maiti (2006) augmented factorization $A \widehat{V} = \widehat{W} \underline{G}$, column orthonormality $\widehat{W}^* \widehat{W} = I$, cross-Gram block formula for $\widehat{W}^* \widehat{V}$, Pythagorean residual splitting and isometric compression onto $\underline{G}$, and cycle-end thin-QR subspace updates.
3. **Petrov–Galerkin harmonic Ritz pairs (`Matrix.IsHarmonicRitzPair`)**: nonvanishing $\theta \ne 0$ and inverted Galerkin Ritz duality for nonsingular $A$, exact equivalence on $\mathrm{ran}(\widehat{V})$ with the GCRO-DR generalized eigenvalue pencil $\underline{G}^* \underline{G} z = \theta\, \underline{G}^* \widehat{W}^* \widehat{V} z$, Morgan's rank-one perturbation characterization for standard Arnoldi decompositions, and concrete `Fin 2` and `Fin 3` benchmark and separation witnesses.

**Main declarations**

- `Matrix.IsRecycledPair`, `Matrix.recycledUpdate`, `Matrix.recycledResidual`, `Matrix.deflatedOperator`, `Matrix.IsRecycledPair.linearResidual_recycledUpdate`, `Matrix.IsUnitaryCols.conjTranspose_toEuclideanLin_recycledResidual`, `Matrix.IsUnitaryCols.inner_recycledResidual_eq_zero`, `Matrix.IsUnitaryCols.norm_recycledResidual_sq_add`, `Matrix.IsUnitaryCols.norm_recycledResidual_le`, `Matrix.IsRecycledPair.conjTranspose_toEuclideanLin_recycledResidual`, `Matrix.IsRecycledPair.inner_recycledResidual_eq_zero`, `Matrix.IsRecycledPair.norm_recycledResidual_sq_add`, `Matrix.IsRecycledPair.norm_recycledResidual_le`, `Matrix.IsRecycledPair.norm_linearResidual_add_sq_eq`, `Matrix.IsRecycledPair.norm_linearResidual_recycledUpdate_le`, `Matrix.IsRecycledPair.isLeast_norm_linearResidual_recycledUpdate`, `Matrix.IsRecycledPair.deflatedOperator_mul_eq_zero`, `Matrix.isHermitian_one_sub_mul_conjTranspose`, `Matrix.IsUnitaryCols.one_sub_mul_conjTranspose_mul_self`, `Matrix.IsUnitaryCols.l2_opNorm_one_sub_mul_conjTranspose_le_one`, `Matrix.IsRecycledPair.recycledResidual_add_mul_toEuclideanLin`, `Matrix.IsRecycledPair.recycledResidual_toEuclideanLin_eq_zero`, `Matrix.isRecycledPair_of_qr`, `Matrix.range_mul_inv_toEuclideanLin`, `Matrix.isRecycledPair_and_range_eq_of_qr`.
- `Matrix.gcrodrVHat`, `Matrix.gcrodrWHat`, `Matrix.gcrodrGHat`, `Matrix.mul_gcrodrVHat_eq`, `Matrix.IsRecycledPair.mul_gcrodrVHat_eq`, `Matrix.isUnitaryCols_gcrodrWHat`, `Matrix.conjTranspose_gcrodrWHat_mul_gcrodrVHat`, `Matrix.norm_gcrodr_residual_sq_eq`, `Matrix.norm_gcrodr_residual_eq_compressed`, `Matrix.forall_norm_gcrodr_residual_le_iff_isLeastSquaresSol`, `Matrix.isRecycledPair_gcrodr_qr_update`.
- `Matrix.IsHarmonicRitzPair`, `Matrix.IsHarmonicRitzPair.theta_ne_zero`, `Matrix.IsHarmonicRitzPair.inner_inv_toEuclideanLin_sub_inv_smul`, `Matrix.isHarmonicRitzPair_range_iff_pencil`, `Matrix.isHarmonicRitzPair_arnoldi_iff_rankOne`, `Matrix.exists_isRecycledPair_fin_two`, `Matrix.exists_not_isRecycledPair_fin_two`, `Matrix.exists_isHarmonicRitzPair_fin_two`, `Matrix.exists_gcrodr_augmented_fin_two`, `Matrix.exists_gcrodr_augmented_fin_three`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Liesen & Strakos 2012](https://doi.org/10.1093/acprof:oso/9780199655410.001.0001), *Krylov Subspace Methods: Principles and Analysis*; [Parks, de Sturler, Mackey et al. 2006](https://doi.org/10.1137/040607277), *Recycling Krylov Subspaces for Sequences of Linear Systems*; [Morgan 1991](https://doi.org/10.1016/0024-3795(91)90381-6), *Computing interior eigenvalues of large matrices*; [Paige, Parlett & van der Vorst 1995](https://doi.org/10.1002/nla.1680020205), *Approximate solutions and eigenvalue bounds from Krylov subspaces*


### Restarted Arnoldi Projection Polynomials, Grade Preservation, and Cluster Limits

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.RestartedArnoldi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/RestartedArnoldi.lean) · 54 public theorems · 7 definitions · 1,383 lines

Develops the monic Arnoldi projection polynomial $P_s(X; v)$, normalized Arnoldi map $T_A(v) = \|P_s(A; v) v\|_2^{-1} P_s(A; v) v$, local continuity and Gram normal equations, grade preservation under real symmetric matrices, and the Faber--Liesen--Tichý structural facts (F1), (F2), and (F3) for the iterated restarted Arnoldi sequence $v_{k+1} = T_A(v_k)$:

1. **Arnoldi projection polynomial and map**: `Matrix.arnoldiResidualVec`, `Matrix.arnoldiPoly`, `Matrix.arnoldiMap`, and `Matrix.arnoldiDoublePoly`, with monicity, exact degree $s$, minimal-norm optimality over monic degree-$s$ polynomials, Gram normal equations, local continuity on $\{v : s \le m(A, v)\}$ (and continuity of `arnoldiMap` on $\{v : s + 1 \le m(A, v)\}$), and grade preservation for real symmetric $A$ ($s + 1 \le m(A, T_A(v))$ and $m(A, T_A(v)) \le m(A, v)$).
2. **Iterated restarted Arnoldi sequence and Facts (F1)--(F3)**: `Matrix.restartedArnoldiSeq`, `Matrix.restartedArnoldiPoly`, and `Matrix.restartedArnoldiResidualSq`, establishing positivity, monotonicity, and convergence $H_k \uparrow H > 0$ (F1); period-two locking when $H_{k+1} = H_k$ (F2); and for parity subsequences $(v_{2j+r})_j$, the inner-product identity $\langle v_{k+2}, v_k \rangle = \sqrt{H_k / H_{k+1}}$, vanishing step distance $d(v_{k+2}, v_k) \to 0$, compactness and connectedness of the parity cluster sets, the cluster point invariants $T_A^2(v_*) = v_*$, $(Q_{2s}(A; v_*) - H I) v_* = 0$, and $s + 1 \le m(A, v_*) \le 2 s$ (F3), plus odd-subsequence convergence from even-subsequence convergence.
3. **Concrete `Fin 3` witnesses**: explicit $3 \times 3$ diagonal witnesses separating genuine period-two oscillation at $s = 2$ with grade $3$ from immediate collapse at grade $2 < 3$.

**Main declarations**

- `Matrix.arnoldiResidualVec`, `Matrix.arnoldiResidualVec_def`, `Matrix.arnoldiResidualVec_zero_step`, `Matrix.arnoldiResidualVec_zero_vec`, `Matrix.arnoldiPoly`, `Matrix.arnoldiPoly_monic`, `Matrix.arnoldiPoly_natDegree`, `Matrix.arnoldiPoly_zero_step`, `Matrix.arnoldiPoly_zero_vec`, `Matrix.aeval_arnoldiPoly_eq_arnoldiResidualVec`, `Matrix.inner_aeval_arnoldiPoly_eq_zero`, `Matrix.arnoldiPoly_orthog_degreeLT`, `Matrix.arnoldiPoly_eq_of_orthog`, `Matrix.norm_arnoldiResidualVec_le_of_monic`, `Matrix.norm_arnoldiResidualVec_le_opNorm_pow`, `Matrix.arnoldiResidualVec_ne_zero_of_succ_le`, `Matrix.arnoldiPoly_coeff_gram_eq`, `Matrix.continuousAt_arnoldiPoly_coeff`, `Matrix.continuousAt_arnoldiPoly_eval`, `Matrix.continuousAt_aeval_arnoldiPoly`, `Matrix.continuousAt_arnoldiResidualVec`, `Matrix.arnoldiMap`, `Matrix.arnoldiMap_def`, `Matrix.arnoldiMap_zero`, `Matrix.arnoldiMap_eq_smul_aeval`, `Matrix.norm_arnoldiMap_eq_one_of_succ_le`, `Matrix.continuousAt_arnoldiMap`, `Matrix.IsHermitian.succ_le_krylovBreakdownIdx_arnoldiMap`, `Matrix.IsHermitian.krylovBreakdownIdx_arnoldiMap_le`, `Matrix.arnoldiDoublePoly`, `Matrix.arnoldiDoublePoly_def`, `Matrix.arnoldiDoublePoly_monic`, `Matrix.arnoldiDoublePoly_natDegree`.
- `Matrix.restartedArnoldiSeq`, `Matrix.restartedArnoldiSeq_def`, `Matrix.restartedArnoldiSeq_zero`, `Matrix.restartedArnoldiSeq_succ`, `Matrix.restartedArnoldiSeq_succ_eq_smul`, `Matrix.restartedArnoldiPoly`, `Matrix.restartedArnoldiPoly_def`, `Matrix.restartedArnoldiResidualSq`, `Matrix.restartedArnoldiResidualSq_def`, `Matrix.restartedArnoldiResidualSq_eq_krylovPolyInner`, `Matrix.IsHermitian.succ_le_krylovBreakdownIdx_restartedArnoldiSeq`, `Matrix.IsHermitian.norm_restartedArnoldiSeq_eq_one`, `Matrix.IsHermitian.restartedArnoldiResidualSq_pos`, `Matrix.IsHermitian.restartedArnoldiResidualSq_le_succ`, `Matrix.IsHermitian.restartedArnoldiResidualSq_mono`, `Matrix.IsHermitian.restartedArnoldiResidualSq_le_opNorm_pow`, `Matrix.IsHermitian.exists_tendsto_restartedArnoldiResidualSq`, `Matrix.IsHermitian.restartedArnoldiSeq_add_two_eq_of_residualSq_eq`, `Matrix.IsHermitian.restartedArnoldiSeq_periodic_of_residualSq_eq`, `Matrix.IsHermitian.tendsto_restartedArnoldiSeq_of_residualSq_eq`, `Matrix.IsHermitian.inner_restartedArnoldiSeq_add_two_eq`, `Matrix.IsHermitian.tendsto_dist_restartedArnoldiSeq_add_two`, `Matrix.IsHermitian.isConnected_mapClusterPt_even_restartedArnoldiSeq`, `Matrix.IsHermitian.isConnected_mapClusterPt_odd_restartedArnoldiSeq`, `Matrix.IsHermitian.isCompact_mapClusterPt_restartedArnoldiSeq`, `Matrix.IsHermitian.restartedArnoldi_clusterPt_spec`, `Matrix.IsHermitian.tendsto_odd_of_tendsto_even_restartedArnoldiSeq`.
- `Matrix.exists_restartedArnoldi_fin_three_witness`.

**Sources**: [Saad 2011](https://doi.org/10.1137/1.9781611970739), *Numerical Methods for Large Eigenvalue Problems*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Arnoldi 1951](https://doi.org/10.1090/qam/42792), *The principle of minimized iterations in the solution of the matrix eigenvalue problem*; [Liesen & Strakos 2012](https://doi.org/10.1093/acprof:oso/9780199655410.001.0001), *Krylov Subspace Methods: Principles and Analysis*


### Restarted GMRES($m$), Low-Rank Identity Termination, and Perturbation Contraction

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.RestartedGMRES` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/RestartedGMRES.lean) · 58 public theorems · 4 definitions · 824 lines

Extends `PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.GMRES` with concrete restarted GMRES($m$) iterates, abstract minimal-residual sequence predicates, low-rank identity termination, restarted Elman contraction (including the real symmetric-part eigenvalue bridge), identity-perturbation contraction bounds for $\|A - I\|_{2 \to 2} \le \delta < 1$, and `Fin 2` non-vacuity, non-tautology, and sharpness witnesses.

**Main declarations**

- **Restarted iterates & predicates**: `Matrix.gmresCycleIterate`, `Matrix.restartedGmresIterate`, `Matrix.restartedGmresIterate_eq_gmresIterate_of_lt`, `Matrix.restartedGmresIterate_eq_gmresIterate_of_le`, `Matrix.restartedGmresIterate_mul_eq_cycle`, `Matrix.restartedGmresIterate_add_mul`, `Matrix.IsGMRESSeq`, `Matrix.IsRestartedGMRESSeq`, `Matrix.isGMRESSeq_gmresIterate`, `Matrix.isRestartedGMRESSeq_restartedGmresIterate`, `Matrix.IsGMRESSeq.norm_residual_eq_gmresIterate`, `Matrix.IsRestartedGMRESSeq.norm_residual_add_mul_eq_gmresIterate`, `Matrix.IsRestartedGMRESSeq.norm_residual_cycle_le`, `Matrix.IsRestartedGMRESSeq.norm_residual_le`, `Matrix.IsRestartedGMRESSeq.norm_residual_le_initial`.
- **Low-rank identity termination**: `Matrix.natDegree_minpoly_le_rank_sub_smul_add_one`, `Matrix.natDegree_minpoly_le_rank_sub_one_add_one`, `Matrix.eval_zero_minpoly_ne_zero_of_isUnit`, `Matrix.sub_toEuclideanLin_gmresIterate_eq_zero_of_natDegree_minpoly_le`, `Matrix.sub_toEuclideanLin_gmresIterate_eq_zero_of_rank_sub_one_add_one_le`, `Matrix.IsGMRESSeq.sub_toEuclideanLin_eq_zero_of_natDegree_minpoly_le`, `Matrix.IsGMRESSeq.sub_toEuclideanLin_eq_zero_of_rank_sub_one_add_one_le`.
- **Elman contraction & symmetric-part bridge**: `Matrix.isStrictlyAccretive_of_re_inner_ge`, `Matrix.isUnit_of_re_inner_ge`, `Matrix.IsGMRESSeq.norm_residual_le_of_re_inner_ge`, `Matrix.IsRestartedGMRESSeq.norm_residual_le_of_re_inner_ge`, `Matrix.IsRestartedGMRESSeq.norm_residual_le_rpow_of_re_inner_ge`, `Matrix.norm_sub_restartedGmresIterate_le_of_re_inner_ge`, `Matrix.norm_sub_restartedGmresIterate_le_rpow_of_re_inner_ge`, `Matrix.symmPart_minEigenvalue_mul_norm_sq_le`, `Matrix.isUnit_of_posDef_symmPart`, `Matrix.IsGMRESSeq.norm_residual_le_of_posDef_symmPart`, `Matrix.IsRestartedGMRESSeq.norm_residual_le_of_posDef_symmPart`, `Matrix.norm_sub_gmresIterate_le_of_posDef_symmPart`, `Matrix.norm_sub_restartedGmresIterate_le_of_posDef_symmPart`.
- **Identity-perturbation contraction & witnesses**: `Matrix.sqrt_one_sub_sq_div_sq_eq`, `Matrix.two_mul_sqrt_div_one_add_lt_one`, `Matrix.sqrt_one_sub_div_le_two_mul_sqrt_div`, `Matrix.one_sub_mul_sq_le_re_inner_of_l2_opNorm_sub_one_le`, `Matrix.isUnit_of_l2_opNorm_sub_one_lt_one`, `Matrix.l2_opNorm_le_one_add_of_sub_one_le`, `Matrix.IsGMRESSeq.norm_residual_le_of_l2_opNorm_sub_one_le`, `Matrix.IsRestartedGMRESSeq.norm_residual_le_of_l2_opNorm_sub_one_le`, `Matrix.norm_sub_gmresIterate_le_of_l2_opNorm_sub_one_le`, `Matrix.norm_sub_restartedGmresIterate_le_of_l2_opNorm_sub_one_le`, `Matrix.exists_restartedGmres_identity_perturbation_fin_two`, `Matrix.exists_isGMRESSeq_and_not_fin_two`, `Matrix.exists_l2_opNorm_sub_one_eq_one_not_isUnit_fin_two`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Liesen & Strakos 2012](https://doi.org/10.1093/acprof:oso/9780199655410.001.0001), *Krylov Subspace Methods: Principles and Analysis*; [Saad & Schultz 1986](https://doi.org/10.1137/0907058), *GMRES: A Generalized Minimal Residual Algorithm for Solving Nonsymmetric Linear Systems*


### Multipreconditioned GMRES for Shifted Linear Systems (MPGMRES-Sh)

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.ShiftedGMRES` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/ShiftedGMRES.lean) · 69 public theorems · 12 definitions · 916 lines

Algebraic and Euclidean theory of Bakhos, Saibaba, Szyld, Bitan, and Kitanidis's (2017) Multipreconditioned GMRES method for shifted linear systems (`MPGMRES-Sh`) solving families of shifted real linear systems $(A_1 + \sigma A_2) x(\sigma) = d$ across arbitrary shifts $\sigma \in \mathbb{R}$ from a single shift-independent search basis $Z$:

1. **Shifted matrix pencils, row zero-padding, and shifted Hessenberg compression (`Matrix.shiftedPencil`, `Matrix.padBottomZeroRows`, `Matrix.shiftedMPHessenberg`)**: affine pencil $A_1 + \sigma A_2$ and shift-splitting identities for right preconditioners, bottom-row zero-padding $\tilde{E} = \bigl[\begin{smallmatrix} E \\ 0 \end{smallmatrix}\bigr]$ satisfying $V_{[r]} E = V \tilde{E}$, and shifted multipreconditioned Hessenberg matrix $\bar{H}(\sigma; T) = \tilde{E} + \bar{H}(\sigma I - T)$ with rectangular upper Hessenberg preservation under diagonal $T$.
2. **Selective and complete MPGMRES-Sh block constructors (`Matrix.selectiveShiftDiag`, `Matrix.selectiveOnesSelector`, `Matrix.selectivePrecondStep`, `Matrix.completeShiftDiag`, `Matrix.completeOnesSelector`, `Matrix.completePrecondStep`)**: concrete $m$-step selective MPGMRES-Sh shift-diagonal, all-ones block selector, and preconditioned search-direction basis satisfying $A_1 Z + A_2 Z T_m = V_{[m]} E_m$, together with single-step complete MPGMRES-Sh Kronecker blocks $T^{(k)} \cong \mathrm{diag}(\tau) \otimes I_{n_p^{k-1}}$ and $E^{(k)} \cong \mathbf{1}_{n_p}^{\mathsf{T}} \otimes I_{n_p^{k-1}}$ satisfying $A_1 Z^{(k)} + A_2 Z^{(k)} T^{(k)} = V^{(k)} E^{(k)}$.
3. **Shifted multipreconditioned Arnoldi decomposition and Euclidean residual isometry (`Matrix.IsShiftedMPArnoldi`)**: shift-independent Arnoldi relation $(A_1 + \sigma A_2) Z = V \bar{H}(\sigma; T)$ valid simultaneously for all $\sigma \in \mathbb{R}$, Galerkin compression $V^{\mathsf{T}} (A_1 + \sigma A_2) Z = \bar{H}(\sigma; T)$, bridge to `Matrix.IsFlexibleArnoldi`, and exact Euclidean residual reduction $\|d - (A_1 + \sigma A_2) Z y\|_2 = \|\|d\|_2 e_0 - \bar{H}(\sigma; T) y\|_2$.
4. **MPGMRES-Sh minimum-norm least-squares iterate and exact $1$-step convergence at preconditioner shifts (`Matrix.shiftedMpgmresCoeff`, `Matrix.shiftedMpgmresApprox`)**: minimum-norm pseudoinverse coefficients $y(\sigma) = \bar{H}(\sigma; T)^+ (\|d\|_2 e_0)$, global residual minimization over $\mathrm{range}(Z)$ and residual bound $\le \|d\|_2$ for all $\sigma \in \mathbb{R}$, exact $1$-step zero residual at every preconditioner shift $\sigma = \tau_j$ in selective MPGMRES-Sh, and concrete `Fin 2` separation witnesses with two distinct preconditioner shifts $\tau_0 \ne \tau_1$.

**Main declarations**

- `Matrix.shiftedPencil`, `Matrix.shiftedPencil_sub_shiftedPencil`, `Matrix.shiftedPencil_mul_of_mul_eq_one`, `Matrix.padBottomZeroRows`, `Matrix.firstCols_mul_eq_mul_padBottomZeroRows`, `Matrix.shiftedMPHessenberg`, `Matrix.shiftedMPHessenberg_sub_shiftedMPHessenberg`, `Matrix.isRectUpperHessenberg_shiftedMPHessenberg_diagonal`.
- `Matrix.selectiveShiftDiag`, `Matrix.selectiveOnesSelector`, `Matrix.selectivePrecondStep`, `Matrix.mul_selectivePrecondStep_add_mul_selectiveShiftDiag`, `Matrix.mul_selectivePrecondStep_add_mul_selectiveShiftDiag_firstCols`, `Matrix.completeShiftDiag`, `Matrix.completeShiftDiag_eq_submatrix_kronecker`, `Matrix.completeOnesSelector`, `Matrix.completeOnesSelector_eq_submatrix_kronecker`, `Matrix.completePrecondStep`, `Matrix.mul_completePrecondStep_add_mul_completeShiftDiag`.
- `Matrix.IsShiftedMPArnoldi`, `Matrix.IsShiftedMPArnoldi.of_selectivePrecondStep`, `Matrix.IsShiftedMPArnoldi.shifted_arnoldi_eq`, `Matrix.IsShiftedMPArnoldi.transpose_mul_shifted_mul`, `Matrix.IsShiftedMPArnoldi.isFlexibleArnoldi_shiftedPencil`, `Matrix.IsShiftedMPArnoldi.sub_toEuclideanLin_eq`, `Matrix.IsShiftedMPArnoldi.norm_sub_toEuclideanLin_eq`, `Matrix.IsShiftedMPArnoldi.forall_norm_sub_le_iff_isLeastSquaresSol`.
- `Matrix.shiftedMpgmresCoeff`, `Matrix.shiftedMpgmresCoeff_eq_fgmresCoeff`, `Matrix.shiftedMpgmresApprox`, `Matrix.shiftedMpgmresApprox_eq_fgmresUpdate`, `Matrix.IsShiftedMPArnoldi.norm_sub_shiftedMpgmresApprox_le`, `Matrix.IsShiftedMPArnoldi.isLeast_norm_sub_shiftedMpgmresApprox`, `Matrix.IsShiftedMPArnoldi.norm_sub_shiftedMpgmresApprox_le_norm`, `Matrix.IsShiftedMPArnoldi.sub_shiftedMpgmresApprox_eq_zero_iff`, `Matrix.selectivePrecondStep_exact_coord_at_shift`, `Matrix.exists_mulVec_selectivePrecondStep_eq_at_shift`, `Matrix.IsShiftedMPArnoldi.sub_shiftedMpgmresApprox_eq_zero_at_precond_shift`, `Matrix.exists_isShiftedMPArnoldi_and_not_fin_two`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Bakhos, Kitanidis, Ladenheim et al. 2017](https://doi.org/10.1137/16m1068694), *Multipreconditioned GMRES for Shifted Systems*; [Saad 1993](https://doi.org/10.1137/0914028), *A Flexible Inner-Outer Preconditioned GMRES Algorithm*


### Singular Positive Semidefinite Quadratic Subproblems and CG Breakdown Dichotomy

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.SingularKrylov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/SingularKrylov.lean) · 16 public theorems · 0 definitions · 737 lines

Theory of singular positive semidefinite quadratic minimization $C(y) = g^{\mathsf{T}} y + \tfrac{1}{2} y^{\mathsf{T}} H y$ ($H \succeq 0$, $\det H = 0$) and the unpreconditioned Hestenes–Stiefel conjugate gradient recurrence `Matrix.cgRun` initialized at $y_0 = 0$. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Isotropic kernel & range–kernel orthogonal decomposition**: for symmetric PSD $H$, $y^{\mathsf{T}} H y = 0 \iff H y = 0$, $\mathrm{range}(H) = (\ker H)^{\perp}$ via dot product, $\mathrm{range}(H) \cap \ker(H) = \{0\}$, and $\det H = 0 \implies \mathrm{Nonempty}\, I$ and $1 \le \dim \ker(H) = |I| - \mathrm{rank}(H)$.
2. **Variational solvability vs. unboundedness dichotomy**: either $g \in \mathrm{range}(H)$ (in which case `Optimization.qpObj H g` is bounded below on `Set.univ` and its global minimizer set is the infinite affine subspace $y_* + \ker H$) or $g \notin \mathrm{range}(H)$ (in which case a nullvector $d \in \ker H$ with $g^{\mathsf{T}} d < 0$ witnesses unboundedness below and no global minimizer exists).
3. **Algorithmic CG convergence vs. zero-curvature breakdown dichotomy**: for `H.cgRun g 0`:
- if $g \in \mathrm{range}(H)$, all iterates $(y_j, r_j, p_j)$ stay in $\mathrm{range}(H)$, active steps satisfy $p_j^{\mathsf{T}} H p_j > 0$, $(H.\mathrm{cgRun}\, g\, 0\, H.\mathrm{rank}).r = 0$ ($k \le \mathrm{rank}(H) = |I| - \dim \ker H$), and $y_k$ is the unique minimum-Euclidean-norm global minimizer of `qpObj H g`;
- if $g \notin \mathrm{range}(H)$, $r_j \ne 0$ for all $j$ and there is a least step $k \le \mathrm{rank}(H)$ with $p_k^{\mathsf{T}} H p_k = 0$, where $H p_k = 0$, $r_k^{\mathsf{T}} p_k = -\|r_k\|_2^2 < 0$, $C(y_k + \alpha p_k) = C(y_k) - \alpha \|r_k\|_2^2$, and $g^{\mathsf{T}} (y_k + \alpha p_k) < 0$ for every $\alpha > 0$.
4. **Concrete `Fin 2` witnesses**: consistent minimum-norm convergence and step-$1$ inconsistent zero-curvature breakdown for $H = \mathrm{diag}(2, 0)$.

**Main results**

- `Matrix.PosSemidef.dotProduct_mulVec_eq_zero_iff`, `Matrix.PosSemidef.mem_range_mulVecLin_iff_dotProduct_eq_zero`, `Matrix.PosSemidef.range_inf_ker_mulVecLin_eq_bot`, `Matrix.finrank_ker_mulVecLin_pos_of_det_eq_zero`: isotropic kernel characterization and range–kernel orthogonal decomposition for singular PSD matrices.
- `Matrix.PosSemidef.singular_qp_consistent_dichotomy`, `Matrix.PosSemidef.singular_qp_inconsistent_dichotomy`, `Matrix.PosSemidef.singular_qp_dichotomy`: variational solvability vs. unboundedness dichotomy.
- `Matrix.PosSemidef.cgRun_mem_range_mulVecLin`, `Matrix.PosSemidef.cgRun_pos_curv_of_mem_range`, `Matrix.PosSemidef.cgRun_r_rank_eq_zero_of_mem_range`, `Matrix.PosSemidef.cgRun_eq_minNorm_of_mem_range`, `Matrix.PosSemidef.cgRun_r_ne_zero_of_not_mem_range`, `Matrix.PosSemidef.cgRun_breakdown_of_not_mem_range`, `Matrix.PosSemidef.singular_cg_dichotomy`: algorithmic CG convergence vs. nullspace breakdown dichotomy.
- `Matrix.exists_singular_cg_consistent_witness_fin_two`, `Matrix.exists_singular_cg_inconsistent_witness_fin_two`: concrete `Fin 2` consistent and inconsistent breakdown witnesses.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Liesen & Strakos 2012](https://doi.org/10.1093/acprof:oso/9780199655410.001.0001), *Krylov Subspace Methods: Principles and Analysis*; [Hestenes & Stiefel 1952](https://doi.org/10.6028/jres.049.044), *Methods of conjugate gradients for solving linear systems*


### Krylov Grade, Gram Matrix Characterization, and Hermitian Spectral Resolution

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.Spectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/Spectral.lean) · 64 public theorems · 6 definitions · 889 lines

Develops structural, Gram-matrix, and spectral characterizations of the Krylov breakdown index (Krylov grade) $m(A, v) = \dim_{\mathbb{K}} K_A(v)$ (`Matrix.krylovBreakdownIdx`) and the real symmetric spectral resolution of Krylov iterates:

1. **Krylov grade and Gram matrix characterizations**: scale invariance of `Matrix.krylovBreakdownIdx`, linear-independence and polynomial annihilator-free equivalences for $k \le m(A, v)$, degree upper bounds from polynomial annihilation, the Krylov Gram matrix `Matrix.krylovGram` with its Hermitian/PSD/quadratic-form/positive-definiteness/continuity properties, and the Krylov polynomial inner product `Matrix.krylovPolyInner`.
2. **Real symmetric spectral expansion and active eigenvalues**: polynomial adjoint symmetry of `Matrix.krylovPolyInner` for real symmetric $A$, the distinct eigenvalue finset `Matrix.IsHermitian.spectrumFinset`, orthogonal spectral projections `Matrix.IsHermitian.eigenProjection`, the spectral expansion of `aeval A.toEuclideanLin p`, the active eigenvalue support `Matrix.IsHermitian.activeEigenvalues`, canonical unit active eigenvectors `Matrix.IsHermitian.activeUnitEigenvector`, the exact grade theorem `m(A, v) = |activeEigenvalues(A, v)|`, and upper semicontinuity of active supports at cluster points (`Matrix.IsHermitian.activeEigenvalues_mapClusterPt_subset`).
3. **Concrete `Fin 3` witnesses**: explicit diagonal `3 × 3` matrices separating full Krylov grade `3` (with positive definite `krylovGram 3`) from degenerate-spectrum grade `2` (with singular `krylovGram 3`).

**Main declarations**

- `Matrix.krylovBreakdownIdx_smul_of_ne_zero`, `Matrix.le_krylovBreakdownIdx_iff_linearIndependent`, `Matrix.le_krylovBreakdownIdx_iff_forall_aeval_ne_zero`, `Matrix.krylovBreakdownIdx_le_of_aeval_eq_zero`, `Matrix.krylovGram`, `Matrix.krylovGram_def`, `Matrix.krylovGram_apply`, `Matrix.isHermitian_krylovGram`, `Matrix.posSemidef_krylovGram`, `Matrix.dotProduct_mulVec_krylovGram`, `Matrix.posDef_krylovGram_iff_le_krylovBreakdownIdx`, `Matrix.continuous_krylovGram`, `Matrix.krylovPolyInner`, `Matrix.krylovPolyInner_def`, `Matrix.krylovPolyInner_self_eq_norm_sq`.
- `Matrix.IsHermitian.krylovPolyInner_symm`, `Matrix.IsHermitian.krylovPolyInner_mul_left`, `Matrix.IsHermitian.krylovPolyInner_mul_right`, `Matrix.IsHermitian.krylovPolyInner_mul_one`, `Matrix.IsHermitian.spectrumFinset`, `Matrix.IsHermitian.eigenProjection`, `Matrix.IsHermitian.sum_eigenProjection`, `Matrix.IsHermitian.aeval_toEuclideanLin_eq_sum_eigenProjection`, `Matrix.IsHermitian.inner_aeval_toEuclideanLin_eq_sum`, `Matrix.IsHermitian.norm_sq_aeval_toEuclideanLin_eq_sum`, `Matrix.IsHermitian.norm_sq_aeval_le_sup_eval_sq_mul_norm_sq`, `Matrix.IsHermitian.activeEigenvalues`, `Matrix.IsHermitian.activeUnitEigenvector`, `Matrix.IsHermitian.sum_inner_activeUnitEigenvector`, `Matrix.IsHermitian.krylovBreakdownIdx_eq_card_activeEigenvalues`, `Matrix.IsHermitian.activeEigenvalues_mapClusterPt_subset`.
- `Matrix.exists_krylovBreakdownIdx_fin_three_witness`.

**Sources**: [Liesen & Strakos 2012](https://doi.org/10.1093/acprof:oso/9780199655410.001.0001), *Krylov Subspace Methods: Principles and Analysis*; [Parlett 1998](https://doi.org/10.1137/1.9781611971163), *The Symmetric Eigenvalue Problem*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*


### Distinct Eigenvalue Counts, Spectral Multiplicities, and Exact CG Termination

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.SpectralTermination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/SpectralTermination.lean) · 18 public theorems · 1 definitions · 408 lines

This module develops domain-agnostic spectral termination theory for Conjugate Gradients (CG) and rank-perturbation eigenvalue multiplicity formulas for Hermitian matrices under standard Lean axioms:

1. **Distinct eigenvalue count, minimal polynomial degree, and rank-perturbation multiplicities**: for a Hermitian matrix $A \in M_{I \times I}(\mathbb{K})$ over `[RCLike 𝕜]`, we define `Matrix.IsHermitian.distinctEigenvalueCount` as the cardinality of the image of its eigenvalues, prove that $\deg(\mu_A)$ equals this distinct eigenvalue count, relate the rank of $A - c I$ to the eigenvalue multiplicities at and away from $c$, establish shift identities for the eigenvalue multisets of $I + X$ and $I - Y$, and tie `A.charpoly.rootMultiplicity 1` to the eigenvalue-`1` multiplicity.
2. **Exact CG finite termination**: we prove that Conjugate Gradients reaches $A^{-1} b$ in at most `k` iterations whenever `A` is annihilated by a polynomial `p` of degree `≤ k` with `p(0) ≠ 0`, and derive termination in at most `distinctEigenvalueCount` steps from minimal-polynomial CG termination (`Matrix.cgIterate_eq_of_natDegree_minpoly_le`).
3. **Concrete `[Nontrivial]` witnesses**: explicit `Fin 2` witnesses separating distinct eigenvalue counts `1` vs `2`.

**Main declarations**

- `Matrix.IsHermitian.distinctEigenvalueCount`, `Matrix.IsHermitian.distinctEigenvalueCount_def`, `Matrix.IsHermitian.distinctEigenvalueCount_congr_eq`, `Matrix.IsHermitian.distinctEigenvalueCount_le_card`, `Matrix.IsHermitian.distinctEigenvalueCount_pos`, `Matrix.IsHermitian.distinctEigenvalueCount_one`, `Matrix.IsHermitian.distinctEigenvalueCount_eq_zero_of_isEmpty`.
- `Matrix.IsHermitian.aeval_prod_distinct_eigenvalues_eq_zero`, `Matrix.IsHermitian.natDegree_minpoly_eq_distinctEigenvalueCount`, `Matrix.IsHermitian.card_eigenvalues_ne_eq_rank_sub_smul`, `Matrix.IsHermitian.card_eigenvalues_eq_sub_rank_sub_smul`, `Matrix.IsHermitian.distinctEigenvalueCount_le_rank_sub_smul_add_one`, `Matrix.IsHermitian.card_eigenvalues_eq_one_ge_of_rank_sub_one_le`, `Matrix.IsHermitian.multiset_eigenvalues_one_add`, `Matrix.IsHermitian.multiset_eigenvalues_one_sub`, `Matrix.IsHermitian.rootMultiplicity_charpoly_one_eq_card_eigenvalues_eq_one`.
- `Matrix.cgIterate_eq_of_aeval_eq_zero`, `Matrix.cgIterate_eq_of_distinctEigenvalueCount_le`.
- `Matrix.exists_distinctEigenvalueCount_one_and_two_fin_two`.

**Sources**: [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Hestenes & Stiefel 1952](https://doi.org/10.6028/jres.049.044), *Methods of conjugate gradients for solving linear systems*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Symmetric Lanczos Tridiagonalization and Planar Reflections

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.SymmetricLanczos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/SymmetricLanczos.lean) · 107 public theorems · 18 definitions · 1,438 lines

Flags: 1 formalization caveat

This module develops two reusable Euclidean linear-algebra foundations for symmetric Krylov solvers (such as MINRES, SYMMLQ, and MINARES) in `namespace Matrix`:

1. **Planar symmetric Householder reflections (`Matrix.symReflect`) and constructive annihilation parameters (`Matrix.symOrthoRadius`, `Matrix.symOrthoCos`, `Matrix.symOrthoSin`)**: real symmetric involutory reflections agreeing with the identity outside a $2 \times 2$ principal block $\begin{bmatrix} c & s \\ s & -c \end{bmatrix}$ ($\det = -1$), together with unitary group membership, Euclidean norm preservation, coordinatewise vector/matrix action formulas, and constructive annihilation parameters $(c, s, r)$ satisfying $c^2 + s^2 = 1$, $c a + s b = r = \sqrt{a^2 + b^2}$, and $s a - c b = 0$.
2. **Constructive symmetric Lanczos tridiagonalization (`Matrix.LanczosState`, `Matrix.lanczosInit`, `Matrix.lanczosStep`, `Matrix.lanczosIter`, `Matrix.lanczosV`, `Matrix.lanczosAlpha`, `Matrix.lanczosBeta`, `Matrix.lanczosBasis`, `Matrix.lanczosTridiag`, `Matrix.lanczosRectTridiag`, `Matrix.lanczosGrade`)**: explicit three-term recurrence for real symmetric matrices $A \in M_{I \times I}(\mathbb{R})$ starting from $b \in \ell^2(I, \mathbb{R}) \setminus \{0\}$, exact-arithmetic orthonormality and Krylov-subspace span before breakdown, finite termination at the Lanczos grade $1 \le \ell \le |I|$, rectangular and square Lanczos relations, bridges to `Matrix.IsBiLanczosDecomp` and `Matrix.IsRectArnoldi`, full column rank of the rectangular tridiagonal matrices, rank dichotomy $\mathrm{rank}(T_\ell) \in \{\ell, \ell - 1\}$, consistency equivalence $\mathrm{IsUnit}(T_\ell) \iff b \in \mathrm{range}(A)$, and concrete `Fin 3` consistent and inconsistent witnesses.

**Main declarations**

- `Matrix.symReflect`, `Matrix.isSymm_symReflect`, `Matrix.symReflect_mul_self`, `Matrix.symReflect_mem_unitaryGroup`, `Matrix.det_symReflect`, `Matrix.norm_symReflect_toEuclideanLin`.
- `Matrix.symOrthoRadius`, `Matrix.symOrthoCos`, `Matrix.symOrthoSin`, `Matrix.symOrthoCos_sq_add_symOrthoSin_sq`, `Matrix.symOrthoCos_mul_add_symOrthoSin_mul`, `Matrix.symOrthoSin_mul_sub_symOrthoCos_mul`.
- `Matrix.LanczosState`, `Matrix.lanczosInit`, `Matrix.lanczosStepQ`, `Matrix.lanczosStepAlpha`, `Matrix.lanczosStepW`, `Matrix.lanczosStep`, `Matrix.lanczosIter`, `Matrix.lanczosV`, `Matrix.lanczosBeta`, `Matrix.lanczosAlpha`, `Matrix.lanczosBasis`, `Matrix.lanczosTridiag`, `Matrix.lanczosRectTridiag`, `Matrix.lanczosGrade`.
- `Matrix.lanczosV_norm_eq_one`, `Matrix.lanczosV_inner_eq_zero`, `Matrix.span_lanczosV_eq_krylovSubspace`, `Matrix.toEuclideanLin_lanczosV`, `Matrix.exists_lanczosBeta_eq_zero`, `Matrix.lanczosGrade_pos`, `Matrix.lanczosGrade_le_card`, `Matrix.lanczosBeta_pos_of_lt_grade`, `Matrix.lanczosBeta_grade`.
- `Matrix.lanczosV_orthonormal`, `Matrix.isUnitaryCols_lanczosBasis`, `Matrix.norm_lanczosBasis_toEuclideanLin`, `Matrix.mul_lanczosBasis_eq_rect`, `Matrix.isBiLanczosDecomp_lanczosBasis`, `Matrix.isRectArnoldi_lanczosBasis`, `Matrix.mul_lanczosBasis_grade`, `Matrix.range_lanczosBasis_toEuclideanLin`, `Matrix.krylovSubspace_lanczosGrade_eq_krylovSubmodule`, `Matrix.toEuclideanLin_b_eq_lanczosBasis`.
- `Matrix.lanczosRectTridiag_mulVec_injective`, `Matrix.rank_lanczosRectTridiag`, `Matrix.rank_lanczosTridiag_grade_ge`, `Matrix.rank_lanczosTridiag_grade_eq`, `Matrix.lanczosTridiag_grade_mulVec_eq_zero_first_ne_zero`, `Matrix.isUnit_lanczosTridiag_grade_iff_mem_range`, `Matrix.isUnit_lanczosTridiag_grade_iff_exists_eq`, `Matrix.exists_lanczos_consistent_and_inconsistent_fin_three`.

**Sources**: [Parlett 1998](https://doi.org/10.1137/1.9781611971163), *The Symmetric Eigenvalue Problem*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Lanczos 1950](https://doi.org/10.6028/jres.045.026), *An iteration method for the solution of the eigenvalue problem of linear differential and integral operators*; [Paige & Saunders 1975](https://doi.org/10.1137/0712047), *Solution of Sparse Indefinite Systems of Linear Equations*


### Hestenes--Stiefel Conjugate Gradient Algorithm and Krylov Equivalence

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.ThreeTermCG` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/ThreeTermCG.lean) · 52 public theorems · 7 definitions · 782 lines

For a real symmetric positive definite system $A x = b$ on $\ell^2(I, \mathbb{R})$, while `Matrix.cgIterate` defines the $k$-th Conjugate Gradient iterate variationally via $A$-energy projection, practical computation executes the coupled three-vector recurrence of Hestenes and Stiefel (1952) updating $(x_k, r_k, p_k)$ with one matrix-vector product per step.

**Main declarations**

- `Matrix.HestenesStiefelIter`, `Matrix.hestenesStiefelInit`, `Matrix.hestenesStiefelStep`, `Matrix.hestenesStiefelIter`, `Matrix.hestenesStiefelIter_eq_iterate`, `Matrix.hestenesStiefelIter_r_eq`, `Matrix.hestenesStiefelIter_stationary_of_r_eq_zero`, `Matrix.hestenesStiefelIter_mem_krylovSubspace`, `Matrix.hestenesStiefelIter_x_sub_mem_krylovSubspace`.
- `Matrix.hestenesStiefelIter_inner_p_r`, `Matrix.hestenesStiefelIter_inner_p_r_succ`, `Matrix.hestenesStiefelIter_pos_of_r_ne_zero`, `Matrix.hestenesStiefelIter_orthog_and_conj_lt`, `Matrix.hestenesStiefelIter_inner_r_eq_zero`, `Matrix.hestenesStiefelIter_inner_p_mul_eq_zero`, `Matrix.hestenesStiefelIter_krylovSubspace_eq_span`, `Matrix.hestenesStiefelIter_orthog`.
- `Matrix.hestenesStiefelIter_x_eq_cgIterate`, `Matrix.isLeast_energyNorm_hestenesStiefelIter_x_sub`, `Matrix.energyNorm_hestenesStiefelIter_x_sub_le_l2CondNumber`, `Matrix.hestenesStiefelIter_x_eq_inv_of_finrank_le`, `Matrix.hestenesStiefelIter_x_eq_inv_of_card_le`, `Matrix.hestenesStiefelIter_r_eq_zero_of_card_le`, `Matrix.hestenesStiefelIter_p_eq_zero_of_card_le`, `Matrix.mulVec_hestenesStiefelIter_x_of_card_le`.
- `Matrix.hestenesStiefelNegResInit`, `Matrix.hestenesStiefelNegResStep`, `Matrix.hestenesStiefelNegResIter`, `Matrix.hestenesStiefelNegResIter_eq`, `Matrix.hestenesStiefelIter_of_negRes_rec`, `Matrix.hestenesStiefelIter_of_negRes_mulVec_rec`, `Matrix.exists_hestenesStiefelIter_nondiag_fin_two`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Hestenes & Stiefel 1952](https://doi.org/10.6028/jres.049.044), *Methods of conjugate gradients for solving linear systems*


### Constructive Truncated Arnoldi Iteration (`Arnoldi(t)` / `IOM(t)`)

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.TruncatedArnoldi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/TruncatedArnoldi.lean) · 27 public theorems · 8 definitions · 1,037 lines

Reusable numerical linear algebra infrastructure for the truncated Gram--Schmidt orthogonalization sweep (`InnerProductSpace.truncatedArnoldiGS`) and the constructive `Arnoldi(t)` iteration (`IOM(t)`) on `EuclideanSpace 𝕜 I`:

1. **Truncated Gram--Schmidt Sweep (`InnerProductSpace.truncatedArnoldiGS`)**: sequential orthogonalization of a target vector `w : E` against the trailing `t` basis vectors `v_i` (`i ≤ j` with `j < i + t`), vanishing identically at `t = 0`, exact linear decomposition `w = ∑ i, coeffs i • v i + rem`, and remainder orthogonality against the active trailing window under local orthonormality.
2. **Constructive `Arnoldi(t)` Basis and Banded Hessenberg Matrices (`Matrix.truncatedArnoldiVec`, `Matrix.truncatedArnoldiRem`, `Matrix.truncatedArnoldiBasis`, `Matrix.truncatedArnoldiHessMat`, `Matrix.truncatedArnoldiSubdiag`, `Matrix.truncatedArnoldiNext`)**: iterative Krylov basis vectors, unnormalized remainders, matrix basis columns, banded upper-Hessenberg projection matrices with leading-block recurrence, and trailing subdiagonal scalars.
3. **Realization of `Matrix.IsIOMDecomp`, Krylov Span, and `t = 0` Power-Basis Reduction (`Matrix.isIOMDecomp_truncatedArnoldi`, `Matrix.range_truncatedArnoldiBasis_eq_krylovSubspace`, `Matrix.truncatedArnoldiVec_zero_trunc`, `Matrix.exists_truncatedArnoldi_fin_three`)**: exact verification that non-breakdown `Arnoldi(t)` produces an `IOM(t)` decomposition spanning the `k`-th Krylov subspace `Module.End.krylovSubspace A.toEuclideanLin v₀ k`, reduction at `t = 0` to the normalized power basis, and a concrete `Fin 3` positive and separation witness.

**Main declarations**

- `InnerProductSpace.truncatedArnoldiGS`, `InnerProductSpace.truncatedArnoldiGS_def`, `InnerProductSpace.truncatedArnoldiGS_zero`, `InnerProductSpace.eq_sum_truncatedArnoldiGS`, `InnerProductSpace.inner_truncatedArnoldiGS_snd_eq_zero`.
- `Matrix.truncatedArnoldiVec`, `Matrix.truncatedArnoldiRem`, `Matrix.truncatedArnoldiRem_def`, `Matrix.truncatedArnoldiVec_zero`, `Matrix.truncatedArnoldiVec_succ`, `Matrix.truncatedArnoldiRem_zero_trunc`.
- `Matrix.truncatedArnoldiBasis`, `Matrix.truncatedArnoldiBasis_def`, `Matrix.truncatedArnoldiBasis_apply`, `Matrix.truncatedArnoldiBasis_castSucc`, `Matrix.truncatedArnoldiBasis_last`.
- `Matrix.truncatedArnoldiHessMat`, `Matrix.truncatedArnoldiHessMat_def`, `Matrix.truncatedArnoldiHessMat_apply`, `Matrix.truncatedArnoldiHessMat_castSucc_castSucc`, `Matrix.truncatedArnoldiHessMat_last_castSucc`, `Matrix.truncatedArnoldiHessMat_last_right`.
- `Matrix.truncatedArnoldiSubdiag`, `Matrix.truncatedArnoldiSubdiag_def`, `Matrix.truncatedArnoldiSubdiag_zero`, `Matrix.truncatedArnoldiSubdiag_succ`, `Matrix.truncatedArnoldiNext`, `Matrix.truncatedArnoldiNext_def`, `Matrix.truncatedArnoldiNext_zero`, `Matrix.truncatedArnoldiNext_succ`.
- `Matrix.isIOMDecomp_truncatedArnoldi`, `Matrix.range_truncatedArnoldiBasis_eq_krylovSubspace`, `Matrix.truncatedArnoldiVec_zero_trunc`, `Matrix.exists_truncatedArnoldi_fin_three`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [van der Vorst 2003](https://doi.org/10.1017/cbo9780511615115), *Iterative Krylov Methods for Large Linear Systems*; [Saad 1981](https://doi.org/10.1090/s0025-5718-1981-0616364-6), *Krylov subspace methods for solving large unsymmetric linear systems*


### Weighted GMRES, Nested Residual Bases, and Block Upper-Triangular Change of Basis

`PaperLib.NumericalAnalysis.LinearAlgebra.Krylov.WeightedGMRES` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Krylov/WeightedGMRES.lean) · 51 public theorems · 6 definitions · 1,112 lines

Develops $M$-weighted inner products $\langle u, v \rangle_M = \langle u, M v \rangle$, $M$-orthonormal columns $W^* M W = I$, $M$-weighted GMRES iterates `Matrix.weightedGmresIterate`, the Krylov breakdown index `Matrix.krylovBreakdownIdx`, nested $M$-orthonormal residual bases and Pythagorean formulas, and the block upper-triangular change-of-basis characterization (with the Greenbaum--Pták--Strakoš realization theorem in `PrescribedGMRES`).

**Main declarations**

- `Matrix.weightedInner`, `Matrix.weightedInner_self_eq_energyNorm_sq`, `Matrix.weightedInner_eq_inner_conjTranspose_mul_self`, `Matrix.energyNorm_one`, `Matrix.energyNorm_conjTranspose_mul_self`, `Matrix.IsWeightedOrthonormalCols`, `Matrix.isWeightedOrthonormalCols_iff_weightedInner`.
- `Matrix.weightedGmresIterate`, `Matrix.weightedGmresIterate_sub_mem_krylovSubspace`, `Matrix.isLeast_energyNorm_sub_weightedGmresIterate`, `Matrix.energyNorm_sub_weightedGmresIterate_eq_norm_sub_gmresIterate_conj`, `Matrix.isWeightedOrthogonal_residual_weightedGmresIterate`, `Matrix.energyNorm_sub_weightedGmresIterate_antitone`, `Matrix.weightedGmresIterate_eq_of_finrank_le`.
- `Matrix.krylovBreakdownIdx`, `Matrix.notMem_map_krylovSubspace_of_lt`, `Matrix.IsNestedResidualBasis`, `Matrix.exists_isNestedResidualBasis_weightedOrthonormal`, `Matrix.exists_isNestedResidualBasis_weightedOrthonormal_nonneg`, `Matrix.eq_smul_of_isNestedResidualBasis_weightedOrthonormal`, `Matrix.weightedGmresIterate_residual_eq_sub_sum`, `Matrix.sq_energyNorm_sub_weightedGmresIterate_eq_sum`, `Matrix.sq_energyNorm_sub_weightedGmresIterate_sub_succ`.
- `Matrix.IsBlockUpperTriangular`, `Matrix.isNestedResidualBasis_iff_exists_isBlockUpperTriangular`.
- `Matrix.exists_weightedGmresIterate_fin_two`, `Matrix.exists_isBlockUpperTriangular_fin_two`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Liesen & Strakos 2012](https://doi.org/10.1093/acprof:oso/9780199655410.001.0001), *Krylov Subspace Methods: Principles and Analysis*; [Essai 1998](https://doi.org/10.1023/a:1019177600806), *Weighted FOM and GMRES for solving nonsymmetric linear systems*; [Saad & Schultz 1986](https://doi.org/10.1137/0907058), *GMRES: A Generalized Minimal Residual Algorithm for Solving Nonsymmetric Linear Systems*


### Shifted Chebyshev Minimax Polynomials and Conjugate Gradient Cluster Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.KrylovChebyshev.ChebyshevClusterBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/KrylovChebyshev/ChebyshevClusterBounds.lean) · 25 public theorems · 2 definitions · 786 lines

For $0 < a \le b$, this module constructs the unit-normalized shifted Chebyshev polynomial $p_k(t) = T_k\bigl((b + a - 2t)/(b - a)\bigr) / T_k\bigl((b + a)/(b - a)\bigr)$ (with the degenerate limit $(1 - t/a)^k$ when $a = b$), establishes its unit normalization $p_k(0) = 1$, explicit equioscillation at the $k + 1$ shifted Chebyshev nodes on $[a, b]$, exact supremum formula $1 / T_k((b+a)/(b-a)) = 2 \gamma^k / (1 + \gamma^{2k})$ with $\gamma = (\sqrt{b/a} - 1) / (\sqrt{b/a} + 1)$, sharp geometric upper bound $2 \gamma^k$, and equioscillation minimax optimality over all real polynomials of degree at most $k$ satisfying $p(0) = 1$.

**Main declarations**

- `NumericalAnalysis.KrylovChebyshev.shiftedChebyshevUnitPoly`, `NumericalAnalysis.KrylovChebyshev.shiftedChebyshevUnitPoly_def`, `NumericalAnalysis.KrylovChebyshev.shiftedChebyshevUnitPoly_zero`, `NumericalAnalysis.KrylovChebyshev.shiftedChebyshev_eval_zero_eq_one`, `NumericalAnalysis.KrylovChebyshev.shiftedChebyshevUnitPoly_degree_le`, `NumericalAnalysis.KrylovChebyshev.shiftedChebyshevUnitPoly_mem_residualPolySet`.
- `NumericalAnalysis.KrylovChebyshev.chebyshevIntervalNode`, `NumericalAnalysis.KrylovChebyshev.chebyshevIntervalNode_mem_Icc`, `NumericalAnalysis.KrylovChebyshev.shiftedChebyshev_eval_node`, `NumericalAnalysis.KrylovChebyshev.shiftedChebyshev_sup_Icc_eq`, `NumericalAnalysis.KrylovChebyshev.shiftedChebyshev_inv_T_eq_geom`, `NumericalAnalysis.KrylovChebyshev.abs_eval_shiftedChebyshevUnitPoly_le`, `NumericalAnalysis.KrylovChebyshev.shiftedChebyshev_sup_Icc_le`, `NumericalAnalysis.KrylovChebyshev.shiftedChebyshev_isMinimax_on_Icc`, `NumericalAnalysis.KrylovChebyshev.isLeast_sup_Icc_shiftedChebyshev`.
- `NumericalAnalysis.KrylovChebyshev.cg_energyNorm_shiftedChebyshev_sharp`, `NumericalAnalysis.KrylovChebyshev.cg_energyNorm_chebyshev_rate`, `NumericalAnalysis.KrylovChebyshev.cg_outlierCluster_deflation_rate`, `NumericalAnalysis.KrylovChebyshev.cg_largeOutlier_deflation_rate`, `NumericalAnalysis.KrylovChebyshev.cg_finiteTermination_of_eigenvalues_subset`, `NumericalAnalysis.KrylovChebyshev.cg_finiteTermination_distinctEigenvalues`, `NumericalAnalysis.KrylovChebyshev.cgIterate_lanczos_petrovGalerkin`, `NumericalAnalysis.KrylovChebyshev.exists_chebyshev_cg_cluster_witness`.

**Sources**: [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*


### Symmetric Indefinite MINRES and Non-Normal GMRES / Elman Convergence Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.KrylovChebyshev.MINRESElmanGMRES` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/KrylovChebyshev/MINRESElmanGMRES.lean) · 19 public theorems · 1 definitions · 763 lines

Flags: 1 formalization caveat

This module develops spectral and field-of-values convergence theory for minimal residual Krylov methods (Paige--Saunders MINRES for Hermitian matrices, including symmetric indefinite systems, and general non-normal GMRES):

- Exact spectral Parseval representation of `‖p(A) v‖_2` for Hermitian matrices and the resulting unit-normalized residual-polynomial infimum identity for MINRES (`minres_residual_eq_inf_unitPoly`), spectral supremum upper bound, and exact finite termination in at most the number of distinct eigenvalues.
- SPD MINRES Chebyshev convergence rate on `[a, b]` (`minres_spd_chebyshev_rate`) and Greenbaum's two-interval symmetric-indefinite MINRES convergence rate `2 ((sqrt(b d) - sqrt(a c)) / (sqrt(b d) + sqrt(a c))) ^ (k / 2)` for spectra contained in `[-b, -a] ∪ [c, d]` of equal length `b - a = d - c` (`minres_symmetricIndefinite_twoInterval_rate`), together with the general unequal-length enlargement and symmetric-interval specializations.
- Eisenstat--Elman--Schultz / Bauer--Fike diagonalizable GMRES spectral minimax bound (`gmres_diagonalizable_spectral_bound`) and its shifted-disk specialization (`gmres_diagonalizable_disk_rate`).
- Field-of-values coercivity constant `fieldOfValuesMinRe A = inf_{z ∈ W(A)} Re z` bridged to `ContinuousLinearMap.numericalRange`, automatic nonsingularity when `fieldOfValuesMinRe A > 0`, and Elman's field-of-values contraction bound `‖r_k‖_2 ≤ (1 - μ^2 / ‖A‖_2^2)^(k/2) ‖r_0‖_2` (`gmres_elman_fieldOfValues_rate`).

**Main declarations**

- `NumericalAnalysis.KrylovChebyshev.norm_aeval_toEuclideanLin_eq_sqrt_sum_eigenvalues`, `NumericalAnalysis.KrylovChebyshev.minres_residual_eq_inf_unitPoly`, `NumericalAnalysis.KrylovChebyshev.minres_residual_le_eval_sup`, `NumericalAnalysis.KrylovChebyshev.minres_residual_le_inf_spectral_sup`, `NumericalAnalysis.KrylovChebyshev.minres_finiteTermination_distinctEigenvalues`.
- `NumericalAnalysis.KrylovChebyshev.minres_spd_chebyshev_rate`, `NumericalAnalysis.KrylovChebyshev.minres_symmetricIndefinite_twoInterval_rate`, `NumericalAnalysis.KrylovChebyshev.minres_symmetricIndefinite_twoInterval_general_rate`, `NumericalAnalysis.KrylovChebyshev.minres_symmetricIndefinite_symmetricInterval_rate`.
- `NumericalAnalysis.KrylovChebyshev.gmres_diagonalizable_spectral_bound`, `NumericalAnalysis.KrylovChebyshev.gmres_diagonalizable_disk_rate`.
- `NumericalAnalysis.KrylovChebyshev.fieldOfValuesMinRe`, `NumericalAnalysis.KrylovChebyshev.fieldOfValuesMinRe_def`, `NumericalAnalysis.KrylovChebyshev.exists_unit_re_inner_eq_fieldOfValuesMinRe`, `NumericalAnalysis.KrylovChebyshev.fieldOfValuesMinRe_le_re_inner`, `NumericalAnalysis.KrylovChebyshev.isUnit_of_fieldOfValuesMinRe_pos`, `NumericalAnalysis.KrylovChebyshev.fieldOfValuesMinRe_le_opNorm`, `NumericalAnalysis.KrylovChebyshev.gmres_elman_fieldOfValues_rate`, `NumericalAnalysis.KrylovChebyshev.gmres_elman_fieldOfValues_rate_of_le`, `NumericalAnalysis.KrylovChebyshev.exists_minres_indefinite_and_elman_witness`.

**Sources**: [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Liesen & Strakos 2012](https://doi.org/10.1093/acprof:oso/9780199655410.001.0001), *Krylov Subspace Methods: Principles and Analysis*; [Paige & Saunders 1975](https://doi.org/10.1137/0712047), *Solution of Sparse Indefinite Systems of Linear Equations*; [Eisenstat, Elman & Schultz 1983](https://doi.org/10.1137/0720023), *Variational Iterative Methods for Nonsymmetric Systems of Linear Equations*


### Lower-Trapezoidal LQ Factorizations and Equality-Constrained Minimum-Norm Quadratic Steps

`PaperLib.NumericalAnalysis.LinearAlgebra.LQFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/LQFactorization.lean) · 51 public theorems · 6 definitions · 917 lines

This module develops rectangular lower-trapezoidal and unitary-row matrix predicates, full and full-row-rank LQ factorizations derived from Householder QR (`Matrix.exists_qr_factorization`), normal-equation and economy LQ formulas for equality-constrained strongly convex quadratic-linear minimization via `Optimization.IsEqKKTPoint`, and single-hyperplane constrained quadratic programming.

**Main declarations**

- `Matrix.IsLowerTrapezoidal`, `Matrix.isLowerTrapezoidal_def`, `Matrix.isLowerTrapezoidal_iff`, `Matrix.isLowerTrapezoidal_iff_isLowerTriangular`, `Matrix.isLowerTrapezoidal_conjTranspose_iff`, `Matrix.IsUnitaryRows`, `Matrix.isUnitaryRows_def`, `Matrix.isUnitaryRows_iff`, `Matrix.isUnitaryRows_iff_conjTranspose_isUnitaryCols`, `Matrix.IsUnitaryRows.norm_toLp_conjTranspose_mulVec`: rectangular lower-trapezoidal and unitary-row predicates, duality with upper-trapezoidal and unitary-column matrices, and Euclidean norm preservation.
- `Matrix.exists_lq_factorization`, `Matrix.exists_full_row_rank_lq_factorization`: rectangular LQ factorization `A = L * Q` with `L` lower trapezoidal and nonnegative diagonal, and full row-rank LQ factorization `A = L₁ * Q₁` with invertible positive-diagonal lower-triangular `L₁` and complementary orthonormal row blocks `Q₁`, `Q₂` spanning `(ker A)ᗮ` and `ker A`.
- `Optimization.posDef_mul_transpose_of_rank_eq`, `Optimization.isUnit_mul_transpose_of_rank_eq`, `Optimization.normalEqMinNormStep`, `Optimization.normalEqMinNormStep_def`, `Optimization.normalEqNullProjStep`, `Optimization.normalEqNullProjStep_def`, `Optimization.inner_normalEqMinNormStep_normalEqNullProjStep`, `Optimization.toEuclideanLin_normalEqNullProjStep`, `Optimization.strongConvexOn_quadLinear`, `Optimization.isEqKKTPoint_quadLinear`, `Optimization.existsUnique_isEqKKTPoint_quadLinear`, `Optimization.isMinOn_quadLinear_eqFeasibleSet_iff`: Gram positive definiteness, orthogonal decomposition into normal-equation minimum-norm and nullspace-projected steps, and unique KKT and global minimization characterization.
- `Optimization.mul_transpose_eq_of_eq_mul_isUnitaryRows`, `Optimization.normalEqMinNormStep_eq_lq`, `Optimization.normalEqNullProjStep_eq_lq`: economy LQ simplifications of the normal-equation minimum-norm and nullspace-projected steps.
- `Optimization.hyperplaneMinNormStep`, `Optimization.hyperplaneMinNormStep_def`, `Optimization.hyperplaneNullProjStep`, `Optimization.hyperplaneNullProjStep_def`, `Optimization.inner_hyperplaneMinNormStep_hyperplaneNullProjStep`, `Optimization.isEqKKTPoint_quadLinear_hyperplane`, `Optimization.existsUnique_isEqKKTPoint_quadLinear_hyperplane`, `Optimization.isMinOn_quadLinear_hyperplane_iff`: single-hyperplane constrained quadratic minimization solver and orthogonality.
- `Optimization.exists_full_row_rank_lq_kkt_fin_two_three_witness`, `Optimization.rank_deficient_lq_kkt_fin_two_three_witness`, `Optimization.hyperplane_qp_fin_three_witness`: explicit `2 × 3` full-row-rank LQ + KKT witness, rank-deficient negative witness, and `Fin 3` hyperplane positive/negative witnesses.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Landweber and Tikhonov-Damped Landweber Iteration for Matrices

`PaperLib.NumericalAnalysis.LinearAlgebra.Landweber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/Landweber.lean) · 43 public theorems · 6 definitions · 993 lines

This module develops finite-dimensional Landweber steepest-descent and Tikhonov-damped Landweber regularization for real and complex linear systems `T x ≈ g` (`T : Matrix m n 𝕜`, `[RCLike 𝕜]`) with arbitrary step size `β : ℝ` and Tikhonov damping parameter `ε : ℝ`:

1. **Damped and undamped matrix Landweber operators (`Matrix.landweberDampedStep`, `Matrix.landweberDampedIter`, `Matrix.landweberStep`, `Matrix.landweberIter`, `Matrix.landweberErrorMatrix`)**: coordinate-level affine updates `(1 - β ε) f + β Tᴴ (g - T f)` and `(1 - β ε) I - β Tᴴ T`, fixed-point characterizations via normal equations and Tikhonov stationary equations, exact error propagation formulas, and algebraic null-space persistence (`ε = 0`) versus exponential damping `(1 - β ε)^k` (`ε > 0`).
2. **Spectral contraction and geometric convergence**: unitary diagonalization of `Tᴴ * T`, explicit geometric operator-norm contraction for `0 < ε` and `0 < β < 2 / (‖Tᴴ * T‖ + ε)` toward `T.tikhonovMatrix ε *ᵥ g` (which lies in `(ker T)ᗮ` and minimizes `T.tikhonovObjective`), and convergence for `ε = 0`, `0 < β`, `β * ‖Tᴴ * T‖ < 2` to `T.pinv *ᵥ g + P_{ker T}(f₀)`.
3. **Bridge to Hilbert-space Landweber regularization and concrete witnesses**: exact equality at `𝕜 = ℝ`, `β = 1`, `ε = 0` with `ContinuousLinearMap.landweberStep` and `ContinuousLinearMap.landweberIter`, alongside rank-deficient `Fin 2` convergence and step-size sharpness divergence witnesses.

**Main declarations**

- **Operators and fixed points**: `Matrix.landweberDampedStep`, `Matrix.landweberDampedIter`, `Matrix.landweberStep`, `Matrix.landweberIter`, `Matrix.landweberErrorMatrix`, `Matrix.landweberDampedStep_eq_self_iff`, `Matrix.landweberStep_eq_self_iff`, `Matrix.landweberDampedIter_sub_tikhonovMatrix`, `Matrix.landweberIter_sub_pinv`.
- **Null-space persistence vs. Tikhonov suppression**: `Matrix.landweberIter_add_of_mulVec_eq_zero`, `Matrix.landweberDampedIter_add_of_mulVec_eq_zero`, `Matrix.starProjection_ker_toEuclideanLin_landweberIter`, `Matrix.starProjection_ker_toEuclideanLin_landweberDampedIter`, `Matrix.starProjection_ker_toEuclideanLin_tikhonovMatrix_mulVec`.
- **Spectral contraction and convergence**: `Matrix.l2_opNorm_landweberErrorMatrix_le`, `Matrix.norm_landweberDampedIter_sub_tikhonovMatrix_le`, `Matrix.tendsto_landweberDampedIter`, `Matrix.tendsto_landweberDampedIter_of_lt_div`, `Matrix.tendsto_toLp_landweberIter`, `Matrix.tendsto_landweberIter`, `Matrix.tendsto_landweberIter_eq_pinv_of_mem_orthogonal`, `Matrix.tendsto_landweberIter_of_mulVec_eq`.
- **Hilbert-space bridge and witnesses**: `Matrix.toLp_landweberStep_one_eq`, `Matrix.toLp_landweberIter_one_eq`, `Matrix.landweber_fin_two_rank_one_witness`, `Matrix.landweber_fin_two_step_sharpness`.

**Sources**: [Landweber 1951](https://doi.org/10.2307/2372313), *An Iteration Formula for Fredholm Integral Equations of the First Kind*; [Engl, Hanke & Neubauer 1996](https://doi.org/10.1007/978-94-009-1740-8), *Regularization of Inverse Problems*; [Hansen 1998](https://doi.org/10.1137/1.9780898719697), *Rank-Deficient and Discrete Ill-Posed Problems*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*


### Linear Least Squares, Tikhonov Regularization, and Frobenius Low-Rank Approximation

`PaperLib.NumericalAnalysis.LinearAlgebra.LeastSquares` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/LeastSquares.lean) · 48 public theorems · 4 definitions · 916 lines

This module develops the variational, spectral, and perturbation theory of overdetermined and rank-deficient Euclidean linear systems `A x ≈ b` over `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`):

1. **Euclidean least-squares minimizers and Tikhonov regularization (`Matrix.IsLeastSquaresSol`, `Matrix.tikhonovObjective`, `Matrix.tikhonovMatrix`)**: variational characterization of least-squares solutions on `EuclideanSpace 𝕜 n`, concrete positive and negative separation witnesses on `EuclideanSpace ℝ (Fin 2)`, and the quadratic Tikhonov objective and damped operator `(Aᴴ * A + (lam : 𝕜) • 1)⁻¹ * Aᴴ`.
2. **Normal equations and unique minimum-norm characterization of `A.pinv.toEuclideanLin b`**: Pythagorean residual splitting via the orthogonal range projector `A * A.pinv`, three-way equivalence (`List.TFAE`) between least-squares minimization, the normal equations `Aᴴ * A *ᵥ x = Aᴴ *ᵥ b`, and range projection `A x = A A⁺ b`, together with Pythagorean minimum-norm decomposition and uniqueness of `A.pinv.toEuclideanLin b`.
3. **Tikhonov well-posedness, push-through duality, spectral-norm bounds, and zero-damping limit**: positive definiteness and invertibility of `Aᴴ * A + (lam : 𝕜) • 1` and `A * Aᴴ + (lam : 𝕜) • 1` for `0 < lam`, the push-through identity `A.tikhonovMatrix lam = Aᴴ * (A * Aᴴ + (lam : 𝕜) • 1)⁻¹`, spectral bounds `‖(Aᴴ * A + (lam : 𝕜) • 1)⁻¹ * (Aᴴ * A)‖ ≤ 1` and `‖A.tikhonovMatrix lam‖ ≤ 1 / (2 * √lam)`, the exact quadratic excess identity and global uniqueness of `x_lam`, norm monotonicity in the damping parameter, and `O(lam)` convergence to `A.pinv` as `lam → 0⁺`.
4. **Mirsky–Eckart–Young Frobenius and spectral low-rank approximation (`Matrix.truncatedSVD`)**: universal Frobenius tail lower bound over all matrices of rank at most `k` via the rectangular singular-value Hoffman–Wielandt inequality, and constructive truncated singular-value approximation simultaneously attaining both the Frobenius tail error and the `k`-th singular value in the Euclidean spectral operator norm.

**Main declarations**

- `Matrix.IsLeastSquaresSol`, `Matrix.tikhonovObjective`, `Matrix.tikhonovMatrix`: least-squares minimizers, Tikhonov quadratic objective, and Tikhonov regularized operator.
- `Matrix.norm_toEuclideanLin_sub_sq_eq_pinv`, `Matrix.isLeastSquaresSol_tfae`, `Matrix.isLeastSquaresSol_pinv`, `Matrix.norm_sq_eq_norm_pinv_sq_add_norm_sub_sq`, `Matrix.existsUnique_isLeastSquaresSol_norm_eq`: normal equations and minimum-norm `A⁺ b`.
- `Matrix.posDef_conjTranspose_mul_self_add_smul_one`, `Matrix.tikhonovMatrix_eq_conjTranspose_mul_inv`, `Matrix.l2_opNorm_tikhonovMatrix_le`, `Matrix.tikhonovObjective_sub_tikhonovMatrix`, `Matrix.isLeast_tikhonovObjective`, `Matrix.norm_tikhonovMatrix_toEuclideanLin_anti`, `Matrix.norm_tikhonovMatrix_toEuclideanLin_le_pinv`, `Matrix.l2_opNorm_tikhonovMatrix_sub_pinv_le`, `Matrix.tendsto_tikhonovMatrix_nhdsWithin_zero`: Tikhonov regularization and zero-damping limit.
- `Matrix.sum_sq_singularValues_le_frobenius_norm_sub_sq_of_rank_le`, `Matrix.truncatedSVD`, `Matrix.rank_truncatedSVD_le`, `Matrix.frobenius_norm_sub_truncatedSVD_sq`, `Matrix.l2_opNorm_sub_truncatedSVD`, `Matrix.norm_toEuclideanCLM_sub_truncatedSVD`: Mirsky–Eckart–Young low-rank approximation and simultaneous Frobenius/spectral attainment.

**Sources**: [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Hansen 1998](https://doi.org/10.1137/1.9780898719697), *Rank-Deficient and Discrete Ill-Posed Problems*; [Golub, Hansen & O'Leary 1999](https://doi.org/10.1137/s0895479897326432), *Tikhonov Regularization and Total Least Squares*


### Variational Theory of Linear Least-Squares Backward Error

`PaperLib.NumericalAnalysis.LinearAlgebra.LeastSquaresBackwardError.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/LeastSquaresBackwardError/Basic.lean) · 52 public theorems · 6 definitions · 977 lines

Variational characterization of the Frobenius-norm backward error for linear least-squares problems `A * X ≈ B` over `ℝ` (`Matrix m n ℝ`, `Matrix m d ℝ`, `Matrix n d ℝ` with `open scoped Matrix.Norms.Frobenius`):

1. **Consistent perturbation matrix (`Matrix.lsConsistentR`)**: for residual `R = B - A * X` and damping parameter `τ : ℝ` (`τ = θ⁻¹` for `θ > 0` and `τ = 0` for `θ = ∞`), the minimum-Frobenius-norm consistent perturbation `R_τ = (B - A * X) * (Matrix.fromRows X (-τ • 1)).pinv`, range consistency conditions (`τ ≠ 0` or `Function.Injective X.mulVec`), variational optimality over all `[E | F_tilde]` solving `(A + E) * X = B + τ • F_tilde`, and the Gram identity `R_τ * R_τᵀ = (B - A * X) * (τ ^ 2 • 1 + Xᵀ * X)⁻¹ * (B - A * X)ᵀ` for `τ ≠ 0`.
2. **Original least-squares backward error (`Matrix.lsBackwardErrorSq`, `Matrix.lsBackwardErrorInftySq`, `Matrix.lsBackwardError`)**: infimum of `‖Matrix.fromCols E (θ • F)‖ ^ 2` subject to the perturbed normal equations `(A + E)ᵀ * (A + E) * X = (A + E)ᵀ * (B + F)` (and the `θ = ∞` limit with `F = 0`).
3. **Binary backward error (`Matrix.lsBinaryBackwardError`)**: the symmetric binary function `μ(A, R) = √(inf_Y (‖Y * Y.pinv * A‖ ^ 2 + ‖(1 - Y * Y.pinv) * R‖ ^ 2))`, reformulations over arbitrary rectangular `Y : Matrix m (Fin k) ℝ` and orthogonal projectors `P` (`P.IsSymm` and `P * P = P`), symmetry `μ(A, R) = μ(R, A)`, zero identities, and Frobenius upper bounds.
4. **Sun's variational equivalence theorem**: exact equality `lsBackwardErrorSq A B X θ = lsBinaryBackwardError A (lsConsistentR A B X θ⁻¹) ^ 2` for `0 < θ` and `lsBackwardErrorInftySq A B X = lsBinaryBackwardError A (lsConsistentR A B X 0) ^ 2` under the range condition `LinearMap.range (B - A * X)ᵀ.mulVecLin ≤ LinearMap.range (Matrix.fromRows X (-τ • 1))ᵀ.mulVecLin`.

**Main declarations**

- `Matrix.frobenius_norm_sq_eq_trace_mul_transpose`, `Matrix.frobenius_norm_sq_eq_trace_transpose_mul`, `Matrix.frobenius_norm_fromCols_sq`, `Matrix.frobenius_norm_fromRows_sq`, `Matrix.frobenius_norm_sq_eq_proj_add_compl`, `Matrix.frobenius_norm_sq_eq_mul_proj_add_compl`, `Matrix.isSymm_mul_pinv`, `Matrix.pinv_eq_self_of_isSymm_of_mul_self`.
- `Matrix.lsConsistentR`, `Matrix.lsConsistentR_def`, `Matrix.lsConsistentR_self`, `Matrix.lsConsistentR_zero_left`, `Matrix.range_transpose_mulVecLin_le_fromRows_of_ne_zero`, `Matrix.range_transpose_mulVecLin_le_fromRows_of_injective`, `Matrix.lsConsistentR_mul_fromRows_eq`, `Matrix.add_lsConsistentR_toCols₁_mul`, `Matrix.frobenius_norm_lsConsistentR_sq_eq_add`, `Matrix.isLeast_frobenius_norm_lsConsistentR_sq`, `Matrix.lsConsistentR_mul_transpose`.
- `Matrix.lsBackwardErrorSq`, `Matrix.lsBackwardErrorSq_def`, `Matrix.lsBackwardErrorSq_nonneg`, `Matrix.lsBackwardError`, `Matrix.lsBackwardError_def`, `Matrix.lsBackwardError_nonneg`, `Matrix.lsBackwardError_sq`, `Matrix.lsBackwardErrorInftySq`, `Matrix.lsBackwardErrorInftySq_def`, `Matrix.lsBackwardErrorInftySq_nonneg`, `Matrix.lsBackwardErrorInfty`, `Matrix.lsBackwardErrorInfty_def`, `Matrix.lsBackwardErrorInfty_nonneg`, `Matrix.lsBackwardErrorInfty_sq`.
- `Matrix.lsBinaryBackwardError`, `Matrix.lsBinaryBackwardError_def`, `Matrix.lsBinaryBackwardError_nonneg`, `Matrix.lsBinaryBackwardError_sq`, `Matrix.lsBinaryBackwardError_eq_sInf_general`, `Matrix.lsBinaryBackwardError_eq_sInf_proj`, `Matrix.lsBinaryBackwardError_comm`, `Matrix.lsBinaryBackwardError_zero_left`, `Matrix.lsBinaryBackwardError_zero_right`, `Matrix.lsBinaryBackwardError_le_frobenius`.
- `Matrix.lsBackwardErrorSq_eq_lsBinaryBackwardError_sq`, `Matrix.lsBackwardErrorSq_eq_lsBinaryBackwardError_sq_of_pos`, `Matrix.lsBackwardErrorInftySq_eq_lsBinaryBackwardError_sq`, `Matrix.lsBackwardErrorInftySq_eq_lsBinaryBackwardError_sq_of_injective`.

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Waldén, Karlson & Sun 1995](https://doi.org/10.1002/nla.1680020308), *Optimal backward perturbation bounds for the linear least squares problem*


### Karlson–Waldén Estimators for Linear Least-Squares Backward Error

`PaperLib.NumericalAnalysis.LinearAlgebra.LeastSquaresBackwardError.KarlsonWalden` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/LeastSquaresBackwardError/KarlsonWalden.lean) · 22 public theorems · 2 definitions · 1,423 lines

Flags: 1 formalization caveat

Single- and multiple-right-hand-side Karlson–Waldén backward-error estimators over `ℝ`:

1. **Single-right-hand-side Karlson–Waldén estimator (`Matrix.karlsonWaldenVec`)**: Rayleigh-quotient supremum `ν(A, r) = sup_{‖p‖₂ = 1} |p ⬝ᵥ (Aᵀ *ᵥ r)| / √(‖A *ᵥ p‖₂ ^ 2 + ‖r‖₂ ^ 2)` and closed-form `CFC.sqrt` equivalence `Matrix.karlsonWaldenVec_eq_cfcSqrt`.
2. **Multiple-right-hand-side Karlson–Waldén estimator (`Matrix.karlsonWalden`)**: definition via right singular vectors of `R`, equivalence with `TauCeti`'s `LinearMap.rightSingularBasis` (`Matrix.karlsonWalden_eq_rightSingularBasis`), variational characterization `Matrix.karlsonWalden_eq_sInf`, symmetry `Matrix.karlsonWalden_comm`, and the two-sided sharp equivalence `karlsonWalden A R ≤ lsBinaryBackwardError A R ≤ √2 * karlsonWalden A R` (`Matrix.karlsonWalden_le_lsBinaryBackwardError`, `Matrix.lsBinaryBackwardError_le_sqrt_two_mul_karlsonWalden`).

**Main declarations**

- `Matrix.karlsonWaldenVec`, `Matrix.karlsonWaldenVec_def`, `Matrix.karlsonWaldenVec_nonneg`, `Matrix.karlsonWaldenVec_zero_rhs`, `Matrix.karlsonWaldenVec_zero_left`, `Matrix.karlsonWaldenVec_neg_rhs`, `Matrix.karlsonWaldenVec_eq_cfcSqrt`, `Matrix.karlsonWaldenVec_sq_eq_dotProduct`.
- `Matrix.isHermitian_transpose_mul_self`, `Matrix.karlsonWalden`, `Matrix.karlsonWalden_def`, `Matrix.karlsonWalden_nonneg`, `Matrix.karlsonWalden_sq`, `Matrix.karlsonWalden_eq_rightSingularBasis`, `Matrix.karlsonWalden_eq_sInf`, `Matrix.karlsonWalden_comm`, `Matrix.karlsonWalden_mul_right_of_mul_transpose_eq_one`, `Matrix.karlsonWalden_mul_left_of_mul_transpose_eq_one`, `Matrix.karlsonWalden_le_lsBinaryBackwardError`, `Matrix.lsBinaryBackwardError_le_sqrt_two_mul_karlsonWalden`, `Matrix.karlsonWalden_replicateCol`, `Matrix.karlsonWaldenVec_le_lsBinaryBackwardError`, `Matrix.lsBinaryBackwardError_replicateCol_le_sqrt_two_mul_karlsonWaldenVec`.

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Karlson & Waldén 1997](https://doi.org/10.1007/bf02510356), *Estimation of optimal backward perturbation bounds for the linear least squares problem*; [Waldén, Karlson & Sun 1995](https://doi.org/10.1002/nla.1680020308), *Optimal backward perturbation bounds for the linear least squares problem*


### Sketched Karlson–Waldén Estimators and Subspace-Embedding Bounds

`PaperLib.NumericalAnalysis.LinearAlgebra.LeastSquaresBackwardError.SketchedKarlsonWalden` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/LeastSquaresBackwardError/SketchedKarlsonWalden.lean) · 6 public theorems · 1 definitions · 233 lines

Flags: 1 formalization caveat

Sketched single-right-hand-side Karlson–Waldén backward-error estimator `Matrix.sketchedKarlsonWaldenVec`, its variational Rayleigh-quotient characterization `Matrix.sketchedKarlsonWaldenVec_eq_sSup`, and multiplicative `(1 ± η)⁻¹` comparison bounds under `η`-subspace embeddings (`Matrix.sketchedKarlsonWaldenVec_bounds_of_embedding`).

**Main definitions**

- `Matrix.sketchedKarlsonWaldenVec`: sketched single-right-hand-side Karlson–Waldén backward-error estimator `‖(CFC.sqrt ((S * A)ᵀ * (S * A) + ‖r‖₂² • 1))⁻¹ *ᵥ (Aᵀ *ᵥ r)‖₂`.

**Main results**

- `Matrix.sketchedKarlsonWaldenVec_def`, `Matrix.sketchedKarlsonWaldenVec_nonneg`: definitional identity and nonnegativity.
- `Matrix.sketchedKarlsonWaldenVec_one`, `Matrix.sketchedKarlsonWaldenVec_zero_rhs`: identity sketch specialization to `Matrix.karlsonWaldenVec` and vanishing at `r = 0`.
- `Matrix.sketchedKarlsonWaldenVec_eq_sSup`: variational Rayleigh-quotient formula.
- `Matrix.sketchedKarlsonWaldenVec_bounds_of_embedding`: two-sided `(1 ± η)⁻¹` comparison bounds under an `η`-subspace embedding for `A`.

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Karlson & Waldén 1997](https://doi.org/10.1007/bf02510356), *Estimation of optimal backward perturbation bounds for the linear least squares problem*; [Halko, Martinsson & Tropp 2011](https://doi.org/10.1137/090771806), *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*


### Spectral Theory and Continuity of Linear Least-Squares Binary Backward Error

`PaperLib.NumericalAnalysis.LinearAlgebra.LeastSquaresBackwardError.Spectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/LeastSquaresBackwardError/Spectral.lean) · 18 public theorems · 1 definitions · 635 lines

Spectral characterization, orthogonal invariance, classical upper bounds, and continuity under full-column-rank augmentation for the binary backward error `Matrix.lsBinaryBackwardError` over `ℝ`:

1. **Spectral trace-negative formula (`lsBinaryBackwardError_sq_eq_frobenius_add_negEigSum`)**: `lsBinaryBackwardError A R ^ 2 =` `‖R‖ ^ 2 + ∑ i, min ((isHermitian_sub_mul_transpose A R).eigenvalues i) 0`, explicit attainment by the orthogonal projector `Matrix.negEigProjector` onto the negative eigenspace of `A * Aᵀ - R * Rᵀ` (`Matrix.isLeast_lsBinaryBackwardError_negEigProjector`), right-orthonormal invariance (`Matrix.lsBinaryBackwardError_mul_right_of_mul_transpose_eq_one`, `Matrix.lsBinaryBackwardError_mul_left_of_mul_transpose_eq_one`), and the classical upper bounds (`‖R‖`, `‖A‖`, `√(‖A‖ ^ 2 + ‖(1 - A * A.pinv) * R‖ ^ 2)`, `‖R * R.pinv * A‖`, and `‖WithLp.toLp 2 (Aᵀ *ᵥ r)‖ / ‖WithLp.toLp 2 r‖`).
2. **Continuity under augmentation (`Matrix.tendsto_lsBinaryBackwardError_perturb`)**: row-padding invariance `Matrix.lsBinaryBackwardError_fromRows_zero`, full-column-rank injectivity `Matrix.mulVec_fromCols_fromRows_perturb_injective` for `[A_ε | R_ε]` at `ε ≠ 0`, and convergence `lsBinaryBackwardError A_ε R_ε → lsBinaryBackwardError A R` as `ε → 0`.
3. **Concrete `Fin 2` witnesses (in `LeastSquaresBackwardError.Witnesses`)**: non-vacuity of Sun's equivalence, range-condition sharpness at `θ = ∞`, negative-eigenvalue attainment, counterexample to `μ(A, R) ≤ ‖(1 - A * A.pinv) * R‖`, and strict `1 < √2` separation between `karlsonWalden` and `lsBinaryBackwardError`.

**Main declarations**

- `Matrix.isHermitian_sub_mul_transpose`, `Matrix.negEigProjector`, `Matrix.negEigProjector_def`, `Matrix.negEigProjector_isSymm`, `Matrix.negEigProjector_mul_self`, `Matrix.frobenius_norm_sq_add_compl_eq_trace`, `Matrix.frobenius_norm_sq_add_negEigSum_le`, `Matrix.frobenius_norm_negEigProjector_sq`, `Matrix.isLeast_lsBinaryBackwardError_negEigProjector`, `Matrix.lsBinaryBackwardError_sq_eq_frobenius_add_negEigSum`, `Matrix.lsBinaryBackwardError_mul_right_of_mul_transpose_eq_one`, `Matrix.lsBinaryBackwardError_mul_left_of_mul_transpose_eq_one`, `Matrix.lsBinaryBackwardError_le_frobenius_right`, `Matrix.lsBinaryBackwardError_le_sqrt_frobenius_sq_add_compl_pinv`, `Matrix.lsBinaryBackwardError_le_pinv_mul`, `Matrix.lsBinaryBackwardError_replicateCol_le_div`.
- `Matrix.lsBinaryBackwardError_fromRows_zero`, `Matrix.mulVec_fromCols_fromRows_perturb_injective`, `Matrix.tendsto_lsBinaryBackwardError_perturb`.

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Waldén, Karlson & Sun 1995](https://doi.org/10.1002/nla.1680020308), *Optimal backward perturbation bounds for the linear least squares problem*; [Karlson & Waldén 1997](https://doi.org/10.1007/bf02510356), *Estimation of optimal backward perturbation bounds for the linear least squares problem*


### Concrete `Fin 2` Sharpness Witnesses for Least-Squares Backward Error

`PaperLib.NumericalAnalysis.LinearAlgebra.LeastSquaresBackwardError.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/LeastSquaresBackwardError/Witnesses.lean) · 5 public theorems · 0 definitions · 347 lines

Existential `2 × 2` witnesses over `ℝ` (`Matrix (Fin 2) (Fin 2) ℝ`) across the variational, spectral, and Karlson–Waldén backward-error theory:

1. `Matrix.exists_lsConsistentR_and_lsBackwardError_fin_two`: non-vacuity and strict positivity of `lsBackwardErrorSq A B X 1 = lsBinaryBackwardError A (lsConsistentR A B X 1) ^ 2`.
2. `Matrix.exists_lsBackwardErrorInftySq_range_gap_fin_two`: sharpness of the range hypothesis in Sun's `θ = ∞` theorem, exhibiting `A, B, X` where the range condition fails while `lsBackwardErrorInftySq A B X = 2` and `lsBinaryBackwardError A (lsConsistentR A B X 0) ^ 2 = 0`.
3. `Matrix.exists_lsBinaryBackwardError_negEig_fin_two`: existence of `A, R` with `lsBinaryBackwardError A R ^ 2 = 2` and `lsBinaryBackwardError A R = Real.sqrt 2`.
4. `Matrix.exists_not_lsBinaryBackwardError_le_compl_pinv_fin_two`: necessity of the `‖A‖ ^ 2` term in `lsBinaryBackwardError_le_sqrt_frobenius_sq_add_compl_pinv`.
5. `Matrix.exists_karlsonWalden_lt_lsBinaryBackwardError_fin_two`: strict `1 < √2` separation attaining equality in `lsBinaryBackwardError_le_sqrt_two_mul_karlsonWalden`.

**Main declarations**

- `Matrix.exists_lsConsistentR_and_lsBackwardError_fin_two`
- `Matrix.exists_lsBackwardErrorInftySq_range_gap_fin_two`
- `Matrix.exists_lsBinaryBackwardError_negEig_fin_two`
- `Matrix.exists_not_lsBinaryBackwardError_le_compl_pinv_fin_two`
- `Matrix.exists_karlsonWalden_lt_lsBinaryBackwardError_fin_two`

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Waldén, Karlson & Sun 1995](https://doi.org/10.1002/nla.1680020308), *Optimal backward perturbation bounds for the linear least squares problem*; [Karlson & Waldén 1997](https://doi.org/10.1007/bf02510356), *Estimation of optimal backward perturbation bounds for the linear least squares problem*


