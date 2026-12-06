# Numerical Differentiation

Area `PaperLib.NumericalAnalysis.NumericalDifferentiation` of DeepMind's PaperLib: 6 modules, 372 public theorems, 49 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AutomaticDifferentiation/Coloring` | 39 | Curtis–Powell–Reid Graph Coloring and Compressed Derivative Recovery |
| `AutomaticDifferentiation/VecDual` | 38 | Vector Dual Numbers, Forward-Mode AD, and Forward-over-Reverse Second-Order Adjoints |
| `FornbergComplexStep` | 29 | Richardson Extrapolation, Fornberg Stencils, and Complex-Step Differentiation |
| `FornbergRichardson` | 65 | Fornberg Stencils, Richardson Extrapolation, Optimal Step Size, and Complex-Step Differentiation |
| `SavitzkyGolay` | 102 | Savitzky–Golay Local Polynomial Differentiation and Discrete Gaussian Smoothing |
| `TotalVariation` | 99 | Discrete Finite Differences, Quadrature Inversion, and Total Variation Regularization |

### Curtis–Powell–Reid Graph Coloring and Compressed Derivative Recovery

`PaperLib.NumericalAnalysis.NumericalDifferentiation.AutomaticDifferentiation.Coloring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NumericalDifferentiation/AutomaticDifferentiation/Coloring.lean) · 39 public theorems · 10 definitions · 447 lines

This module develops the Curtis–Powell–Reid column conflict graph of a matrix sparsity pattern, compressed tangent seed matrices, exact entrywise and full-matrix recovery theorems for sparse Jacobians and symmetric Hessians, and concrete positive and sharpness witnesses on `Fin 2 × Fin 3` inside `namespace PaperLib.Matrix`, proved under standard Lean axioms.

**Main declarations**

- **Column conflict graph, symmetric patterns, and seed matrices**: `PaperLib.Matrix.colConflictGraph`, `PaperLib.Matrix.colConflictGraph_def`, `PaperLib.Matrix.colConflictGraph_adj`, `PaperLib.Matrix.colConflictGraph_mono`, `PaperLib.Matrix.colConflictGraph_empty`, `PaperLib.Matrix.colConflictGraph_diagSparsity`, `PaperLib.Matrix.colConflictGraph_adj_iff_not_disjoint_colSparsity`, `PaperLib.Matrix.IsSymmPattern`, `PaperLib.Matrix.isSymmPattern_def`, `PaperLib.Matrix.IsSymmPattern.mem_symm`, `PaperLib.Matrix.isSymmPattern_diagSparsity`, `PaperLib.Matrix.isSymmPattern_blockDiagSparsity`, `PaperLib.Matrix.isSymmPattern_supportPattern_of_isSymm`, `PaperLib.Matrix.seedMatrix`, `PaperLib.Matrix.seedMatrix_def`, `PaperLib.Matrix.seedMatrix_apply`, `PaperLib.Matrix.seedMatrix_id`, `PaperLib.Matrix.mul_seedMatrix_apply`, `PaperLib.Matrix.recoverColCompressed`, `PaperLib.Matrix.recoverColCompressed_def`, `PaperLib.Matrix.recoverColCompressed_apply`, `PaperLib.Matrix.recoverColCompressed_mem_sparsitySubmodule`.
- **Exact Curtis–Powell–Reid recovery**: `PaperLib.Matrix.eq_of_mem_colConflictGraph_coloring_eq`, `PaperLib.Matrix.entry_eq_zero_of_not_mem_of_supportPattern_subset`, `PaperLib.Matrix.mul_seedMatrix_apply_of_supportPattern_subset`, `PaperLib.Matrix.mul_seedMatrix_apply_of_mem_sparsitySubmodule`, `PaperLib.Matrix.symm_mul_seedMatrix_apply_of_supportPattern_subset`, `PaperLib.Matrix.symm_mul_seedMatrix_apply_swap_of_isSymmPattern`, `PaperLib.Matrix.recoverColCompressed_mul_seedMatrix_eq_self`, `PaperLib.Matrix.recoverColCompressed_mul_seedMatrix_eq_self_of_mem_sparsitySubmodule`.
- **Concrete `Fin 2 × Fin 3` positive and sharpness witnesses**: `PaperLib.Matrix.colConflictGraph_adj_zero_one_of_mem`, `PaperLib.Matrix.coloring_zero_ne_one_of_mem`, `PaperLib.Matrix.not_colorable_one_of_mem_zero_one`, `PaperLib.Matrix.cprWitnessPattern`, `PaperLib.Matrix.mem_cprWitnessPattern_iff`, `PaperLib.Matrix.instDecidableMemCprWitnessPattern`, `PaperLib.Matrix.cprWitnessColorFun`, `PaperLib.Matrix.cprWitnessColoring`, `PaperLib.Matrix.cprWitnessColoring_apply`, `PaperLib.Matrix.colConflictGraph_cprWitnessPattern_chromaticNumber`, `PaperLib.Matrix.cprWitnessMatrix`, `PaperLib.Matrix.cprWitnessMatrix_supportPattern_subset`, `PaperLib.Matrix.cprWitnessMatrix_mul_seedMatrix`, `PaperLib.Matrix.recoverColCompressed_cprWitness_eq_self`, `PaperLib.Matrix.recoverColCompressed_cprWitnessMatrix_eq_self`, `PaperLib.Matrix.cprBadColorFun`, `PaperLib.Matrix.cprCollisionMatrix`, `PaperLib.Matrix.cprCollisionMatrix_supportPattern_subset`, `PaperLib.Matrix.cprCollisionMatrix_mul_seedMatrix_ne`, `PaperLib.Matrix.recoverColCompressed_cprCollisionMatrix_ne`.

**Sources**: [Curtis, Powell & Reid 1974](https://doi.org/10.1093/imamat/13.1.117), *On the Estimation of Sparse Jacobian Matrices*; [Gebremedhin, Manne & Pothen 2005](https://doi.org/10.1137/s0036144504444711), *What Color Is Your Jacobian? Graph Coloring for Computing Derivatives*; [Griewank & Walther 2008](https://doi.org/10.1137/1.9780898717761), *Evaluating Derivatives*


### Vector Dual Numbers, Forward-Mode AD, and Forward-over-Reverse Second-Order Adjoints

`PaperLib.NumericalAnalysis.NumericalDifferentiation.AutomaticDifferentiation.VecDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NumericalDifferentiation/AutomaticDifferentiation/VecDual.lean) · 38 public theorems · 9 definitions · 733 lines

This module develops the algebraic and analytic theory of vector forward-mode automatic differentiation and forward-over-reverse second-order adjoints in `namespace PaperLib.NumericalDifferentiation`, proved under standard Lean axioms:

1. **Vector dual rings (`VecDual`)**: `VecDual R ρ := TrivSqZeroExt R (ρ → R)`, primal and tangent projections (`vecDualSeed`, `vecDualExtract`), coordinate projection algebra homomorphisms `vecDualCoordHom : VecDual R ρ →ₐ[R] DualNumber R`, and exact matrix-vector propagation across `L.map TrivSqZeroExt.inl` (`mulVec_map_inl_vecDualSeed_extract`).
2. **Exact polynomial vector dual evaluation**: evaluating `p : ι → MvPolynomial σ R` at `vecDualSeed v D` yields primal values `MvPolynomial.eval v (p i)` and extracted tangents `TauCeti.jacobiMatrixAt p v * D` (`aeval_vecDualSeed_extract`).
3. **Smooth vector forward-mode AD and chain rule**: coordinate Jacobian matrix `coordJacobian`, vector forward-mode operator `forwardAD`, primal and tangent extraction (`vecDualExtract_forwardAD`), and exact composition (`forwardAD_comp`).
4. **Reverse-mode adjoint and forward-over-reverse second-order derivatives**: `reverseAdjoint`, `forwardOverReverseAD`, and the exact second-order formula `forwardOverReverseAD_apply` recovering weighted Hessian-vector products `∑ i, y i * fderiv ℝ (fderiv ℝ (fun z ↦ f z i)) x (Pi.single j 1) dx` and Hessian-matrix products (`forwardOverReverseAD_matrix`).
5. **Concrete `Fin 2` witnesses**: explicit quadratic maps on `Fin 2 → ℝ` realizing both forward-mode Jacobian-matrix multiplication (`forwardAD_quadWitness_extract`) and forward-over-reverse Hessian-vector contraction (`forwardOverReverseAD_quadWitness_matrix`).

**Main declarations**

- **Vector dual algebra**: `PaperLib.NumericalDifferentiation.VecDual`, `PaperLib.NumericalDifferentiation.vecDualSeed`, `PaperLib.NumericalDifferentiation.vecDualSeed_def`, `PaperLib.NumericalDifferentiation.vecDualSeed_apply`, `PaperLib.NumericalDifferentiation.vecDualExtract`, `PaperLib.NumericalDifferentiation.vecDualExtract_def`, `PaperLib.NumericalDifferentiation.vecDualExtract_apply`, `PaperLib.NumericalDifferentiation.vecDualExtract_vecDualSeed`, `PaperLib.NumericalDifferentiation.vecDualCoordHom`, `PaperLib.NumericalDifferentiation.vecDualCoordHom_apply`, `PaperLib.NumericalDifferentiation.vecDualCoordHom_vecDualSeed`, `PaperLib.NumericalDifferentiation.fst_mulVec_map_inl`, `PaperLib.NumericalDifferentiation.vecDualExtract_mulVec_map_inl`, `PaperLib.NumericalDifferentiation.mulVec_map_inl_vecDualSeed_extract`, `PaperLib.NumericalDifferentiation.map_inl_mul_vecDual`, `PaperLib.NumericalDifferentiation.fst_aeval_vecDualSeed`, `PaperLib.NumericalDifferentiation.aeval_vecDualSeed_snd`, `PaperLib.NumericalDifferentiation.aeval_vecDualSeed_extract`.
- **Smooth forward-mode AD & chain rule**: `PaperLib.NumericalDifferentiation.coordJacobian`, `PaperLib.NumericalDifferentiation.coordJacobian_def`, `PaperLib.NumericalDifferentiation.coordJacobian_apply`, `PaperLib.NumericalDifferentiation.coordJacobian_comp`, `PaperLib.NumericalDifferentiation.forwardAD`, `PaperLib.NumericalDifferentiation.forwardAD_def`, `PaperLib.NumericalDifferentiation.forwardAD_apply`, `PaperLib.NumericalDifferentiation.fst_forwardAD`, `PaperLib.NumericalDifferentiation.vecDualExtract_forwardAD`, `PaperLib.NumericalDifferentiation.forwardAD_comp`.
- **Forward-over-reverse second-order AD**: `PaperLib.NumericalDifferentiation.reverseAdjoint`, `PaperLib.NumericalDifferentiation.reverseAdjoint_def`, `PaperLib.NumericalDifferentiation.reverseAdjoint_apply`, `PaperLib.NumericalDifferentiation.reverseAdjoint_eq_transpose_mulVec`, `PaperLib.NumericalDifferentiation.forwardOverReverseAD`, `PaperLib.NumericalDifferentiation.forwardOverReverseAD_def`, `PaperLib.NumericalDifferentiation.differentiableAt_reverseAdjoint`, `PaperLib.NumericalDifferentiation.forwardOverReverseAD_apply`, `PaperLib.NumericalDifferentiation.forwardOverReverseAD_zero_right`, `PaperLib.NumericalDifferentiation.forwardOverReverseAD_matrix`.
- **Concrete `Fin 2` witnesses**: `PaperLib.NumericalDifferentiation.quadWitnessMap`, `PaperLib.NumericalDifferentiation.quadWitnessMap_coordJacobian`, `PaperLib.NumericalDifferentiation.forwardAD_quadWitness_extract`, `PaperLib.NumericalDifferentiation.forwardOverReverseAD_quadWitness_matrix`.

**Sources**: [Griewank & Walther 2008](https://doi.org/10.1137/1.9780898717761), *Evaluating Derivatives*


### Richardson Extrapolation, Fornberg Stencils, and Complex-Step Differentiation

`PaperLib.NumericalAnalysis.NumericalDifferentiation.FornbergComplexStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NumericalDifferentiation/FornbergComplexStep.lean) · 29 public theorems · 3 definitions · 780 lines

Unified analytical results for high-order numerical differentiation and convergence acceleration under standard Lean axioms, built directly over `NumericalAnalysis.richardsonTableau`, `PaperLib.NumericalDifferentiation.fornbergStencilWeights`, `PaperLib.NumericalDifferentiation.fornbergStencilEval`, `PaperLib.NumericalDifferentiation.totalDifferentiationError`, `PaperLib.NumericalDifferentiation.optimalStepSize`, and `PaperLib.NumericalDifferentiation.complexStepDeriv`:

1. **General Neville–Richardson & Romberg Extrapolation Tableaux**: index-shift equivariance (`PaperLib.NumericalDifferentiation.richardsonTableau_shift`), coarse-level Bauer–Rutishauser–Stiefel remainder stability (`PaperLib.NumericalDifferentiation.norm_richardsonTableau_sub_le_coarse`), the bundled order-elimination / remainder / perturbation stability theorem (`PaperLib.NumericalDifferentiation.richardsonTableau_eliminates_errorOrders`), and the Romberg staircase (`PaperLib.NumericalDifferentiation.rombergExtrapolation`, Simpson `R(1, 1)`, Boole `R(2, 2)`, even-order elimination, and central-difference lifting from 3-point to 5-point `O(h ^ 4)` stencils).
2. **Fornberg Stencils, Optimal Step-Size Balancing, and Centered Equivalences**: arbitrary-index (`Fintype ι`) Taylor truncation error bound (`PaperLib.NumericalDifferentiation.fornbergStencilEval_taylorError_bound`), bundled exactness / Taylor error / optimal step-size uniqueness (`PaperLib.NumericalDifferentiation.fornbergFiniteDiff_exactOptimalOrder`), exposed canonical symmetric nodes `PaperLib.NumericalDifferentiation.centered3Nodes` and `PaperLib.NumericalDifferentiation.centered5Nodes` with coordinate and injectivity APIs, and exact equivalence between one Romberg step of 3-point centered Fornberg stencils and 5-point centered Fornberg stencils.
3. **Squire–Trapp Complex-Step Differentiation**: cancellation-free relative evaluation stability independent of `1 / h` (`PaperLib.NumericalDifferentiation.complexStepDeriv_relative_stability`) and the bundled second-order / fourth-order / relative-stability theorem (`PaperLib.NumericalDifferentiation.complexStepDeriv_secondOrder_noSubtraction`).

**Main definitions**

- `PaperLib.NumericalDifferentiation.rombergExtrapolation`
- `PaperLib.NumericalDifferentiation.centered3Nodes`
- `PaperLib.NumericalDifferentiation.centered5Nodes`

**Main results**

- `PaperLib.NumericalDifferentiation.richardsonTableau_shift`
- `PaperLib.NumericalDifferentiation.norm_richardsonTableau_sub_le_coarse`
- `PaperLib.NumericalDifferentiation.richardsonTableau_eliminates_errorOrders`
- `PaperLib.NumericalDifferentiation.rombergExtrapolation_succ_succ`
- `PaperLib.NumericalDifferentiation.rombergExtrapolation_simpson`
- `PaperLib.NumericalDifferentiation.rombergExtrapolation_boole`
- `PaperLib.NumericalDifferentiation.rombergExtrapolation_eliminates_evenOrders`
- `PaperLib.NumericalDifferentiation.fornbergStencilEval_taylorError_bound`
- `PaperLib.NumericalDifferentiation.fornbergFiniteDiff_exactOptimalOrder`
- `PaperLib.NumericalDifferentiation.rombergExtrapolation_fornberg_centered3_eq_centered5_deriv1`
- `PaperLib.NumericalDifferentiation.rombergExtrapolation_fornberg_centered3_eq_centered5_deriv2`
- `PaperLib.NumericalDifferentiation.complexStepDeriv_relative_stability`
- `PaperLib.NumericalDifferentiation.complexStepDeriv_secondOrder_noSubtraction`

**Sources**: [Griewank & Walther 2008](https://doi.org/10.1137/1.9780898717761), *Evaluating Derivatives*; [Fornberg 1988](https://doi.org/10.1090/s0025-5718-1988-0935077-0), *Generation of Finite Difference Formulas on Arbitrarily Spaced Grids*; [Squire & Trapp 1998](https://doi.org/10.1137/s003614459631241x), *Using Complex Variables to Estimate Derivatives of Real Functions*; [Lyness & Moler 1967](https://doi.org/10.1137/0704019), *Numerical Differentiation of Analytic Functions*


### Fornberg Stencils, Richardson Extrapolation, Optimal Step Size, and Complex-Step Differentiation

`PaperLib.NumericalAnalysis.NumericalDifferentiation.FornbergRichardson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NumericalDifferentiation/FornbergRichardson.lean) · 65 public theorems · 6 definitions · 1,424 lines

Flags: 2 formalization caveats

Unified analytical foundations for high-order numerical differentiation under standard Lean axioms: arbitrary-node Fornberg finite-difference stencils (`PaperLib.NumericalDifferentiation.fornbergStencilWeights`, `PaperLib.NumericalDifferentiation.fornbergStencilEval`) with polynomial exactness and uniqueness; general `O(h ^ (n + 1 - m))` Taylor truncation bounds together with sharp Peano constants for centered 3-point (`1/6`, `1/12`) and 5-point (`1/30`, `1/90`) stencils; general `k`-level recursive Richardson extrapolation (`PaperLib.NumericalDifferentiation.richardsonTableau`) eliminating `k` asymptotic error orders and bridging to `NumericalAnalysis.richardsonTableau`; global minimization and uniqueness of the truncation–roundoff step size (`PaperLib.NumericalDifferentiation.optimalStepSize`); and Squire–Trapp holomorphic complex-step differentiation (`PaperLib.NumericalDifferentiation.complexStepDeriv`) at second and fourth order with sharpness witnesses and a non-holomorphic counterexample.

**Main definitions**

- `PaperLib.NumericalDifferentiation.fornbergStencilWeights`
- `PaperLib.NumericalDifferentiation.fornbergStencilEval`
- `PaperLib.NumericalDifferentiation.richardsonTableau`
- `PaperLib.NumericalDifferentiation.totalDifferentiationError`
- `PaperLib.NumericalDifferentiation.optimalStepSize`
- `PaperLib.NumericalDifferentiation.complexStepDeriv`

**Main results**

- `PaperLib.NumericalDifferentiation.fornbergStencil_exact_on_polyDegLt`
- `PaperLib.NumericalDifferentiation.fornbergStencil_exact_on_polyNatDegreeLe`
- `PaperLib.NumericalDifferentiation.eq_fornbergStencilWeights_of_exact_polyDegLt`
- `PaperLib.NumericalDifferentiation.fornbergStencil_taylorError_bound`
- `PaperLib.NumericalDifferentiation.fornbergStencil_centered3_deriv1_error`
- `PaperLib.NumericalDifferentiation.fornbergStencil_centered3_deriv2_error`
- `PaperLib.NumericalDifferentiation.fornbergStencil_centered5_deriv1_error`
- `PaperLib.NumericalDifferentiation.fornbergStencil_centered5_deriv2_error`
- `PaperLib.NumericalDifferentiation.richardsonTableau_orderElimination`
- `PaperLib.NumericalDifferentiation.norm_richardsonTableau_sub_le_asymptotic`
- `PaperLib.NumericalDifferentiation.richardsonTableau_centered3_eq_centered5_deriv1`
- `PaperLib.NumericalDifferentiation.richardsonTableau_centered3_eq_centered5_deriv2`
- `PaperLib.NumericalDifferentiation.totalDifferentiationError_optimalStepSize`
- `PaperLib.NumericalDifferentiation.optimalStepSize_truncationRoundoff`
- `PaperLib.NumericalDifferentiation.optimalStepSize_strict_unique`
- `PaperLib.NumericalDifferentiation.complexStepDeriv_secondOrder_error`
- `PaperLib.NumericalDifferentiation.complexStepDeriv_fourthOrder_expansion`
- `PaperLib.NumericalDifferentiation.complexStepDeriv_poly_exact_of_natDegree_le_two`
- `PaperLib.NumericalDifferentiation.complexStepDeriv_nonholomorphic_counterexample`

**Sources**: [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Fornberg 1988](https://doi.org/10.1090/s0025-5718-1988-0935077-0), *Generation of Finite Difference Formulas on Arbitrarily Spaced Grids*; [Squire & Trapp 1998](https://doi.org/10.1137/s003614459631241x), *Using Complex Variables to Estimate Derivatives of Real Functions*; [Lyness & Moler 1967](https://doi.org/10.1137/0704019), *Numerical Differentiation of Analytic Functions*


### Savitzky–Golay Local Polynomial Differentiation and Discrete Gaussian Smoothing

`PaperLib.NumericalAnalysis.NumericalDifferentiation.SavitzkyGolay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NumericalDifferentiation/SavitzkyGolay.lean) · 102 public theorems · 13 definitions · 1,214 lines

Flags: 3 formalization caveats

Algebraic, variational, and total-variation theory of symmetric Savitzky–Golay local least-squares polynomial filters and normalized discrete Gaussian smoothers on uniform one-dimensional grids, verified under standard Lean axioms:

1. **Symmetric window offsets and nodes (`sgOffset`, `sgNode`)**: monotonicity, injectivity, reflection antisymmetry under `Fin.rev`, and zero-sum / quadratic-moment identities.
2. **Local Vandermonde and Gram matrices (`sgVandermonde`, `sgGram`, `sgPolyCoeff`)**: Vandermonde injectivity (`h ≠ 0`, `d ≤ 2 * w`), Gram positive definiteness, and unique least-squares fit.
3. **Savitzky–Golay FIR stencils (`sgStencilWeight`, `savitzkyGolaySlide`, `savitzkyGolayClamped`)**: interior agreement, exact `iteratedDeriv s P` reproduction (`s = 0`, `s = 1` `deriv P`), reflection parity, and closed-form linear-regression (`d = 1`) weights.
4. **Discrete Gaussian smoothing and `TVD` bounds (`gaussianKernelRaw`, `gaussianKernelWeight`, `gaussianSmoothSlide`, `gaussianSmoothClamped`)**: positivity, partition of unity, symmetry, `σ = 0` Kronecker delta, constant/affine preservation, monotonicity, and sliding/clamped `TVD` bounds.

**Main definitions**

- `PaperLib.NumericalDifferentiation.sgOffset`, `PaperLib.NumericalDifferentiation.sgNode`, `PaperLib.NumericalDifferentiation.sgVandermonde`, `PaperLib.NumericalDifferentiation.sgGram`, `PaperLib.NumericalDifferentiation.sgPolyCoeff`.
- `PaperLib.NumericalDifferentiation.sgStencilWeight`, `PaperLib.NumericalDifferentiation.savitzkyGolaySlide`, `PaperLib.NumericalDifferentiation.clampGridIndex`, `PaperLib.NumericalDifferentiation.savitzkyGolayClamped`.
- `PaperLib.NumericalDifferentiation.gaussianKernelRaw`, `PaperLib.NumericalDifferentiation.gaussianKernelWeight`, `PaperLib.NumericalDifferentiation.gaussianSmoothSlide`, `PaperLib.NumericalDifferentiation.gaussianSmoothClamped`.

**Main results**

- `PaperLib.NumericalDifferentiation.posDef_sgGram`, `PaperLib.NumericalDifferentiation.isUnit_det_sgGram`, `PaperLib.NumericalDifferentiation.sum_sq_sgVandermonde_mulVec_sub_eq`, `PaperLib.NumericalDifferentiation.existsUnique_sgPolyCoeff_minimizer`.
- `PaperLib.NumericalDifferentiation.savitzkyGolayClamped_eq_savitzkyGolaySlide`, `PaperLib.NumericalDifferentiation.savitzkyGolaySlide_eq_iteratedDeriv_of_poly`, `PaperLib.NumericalDifferentiation.sgStencilWeight_rev`, `PaperLib.NumericalDifferentiation.sgStencilWeight_one_zero`, `PaperLib.NumericalDifferentiation.sgStencilWeight_one_one`.
- `PaperLib.NumericalDifferentiation.totalVariation_gaussianSmoothSlide_le`, `PaperLib.NumericalDifferentiation.totalVariation_gaussianSmoothClamped_le`, `PaperLib.NumericalDifferentiation.sgStencilWeight_fin3_one_one`, `PaperLib.NumericalDifferentiation.savitzkyGolaySlide_quadratic_deriv`.

**Sources**: [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Savitzky & Golay 1964](https://doi.org/10.1021/ac60214a047), *Smoothing and Differentiation of Data by Simplified Least Squares Procedures.*


### Discrete Finite Differences, Quadrature Inversion, and Total Variation Regularization

`PaperLib.NumericalAnalysis.NumericalDifferentiation.TotalVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NumericalDifferentiation/TotalVariation.lean) · 99 public theorems · 8 definitions · 1,276 lines

Flags: 2 formalization caveats

Discrete calculus of uniform-grid numerical differentiation on finite snapshot vectors, anti-differentiation by cumulative Euler and trapezoidal quadrature, discrete total variation seminorms, and Euclidean-fidelity discrete total variation regularization, proved under standard Lean axioms:

1. **First-order and iterated uniform-step forward differences** (`forwardDiff`, `iterForwardDiff`): linearity, explicit binomial stencils for orders `r = 0, 1, 2, 3`, annihilation of grid monomials of degree `< r`, exact `r!`-scaling of the degree-`r` grid monomial, exact discrete polynomial kernels for orders `1, 2, 3`, and unbiasedness with exact `2 σ² / h²` variance amplification under uncorrelated zero-mean `L²` observation noise.
2. **Discrete total variation seminorms** (`discreteTV`, `meanDiscreteTV`): nonnegativity, subadditivity, absolute homogeneity, shift invariance, convexity on `EuclideanSpace ℝ (Fin n)`, and exact constant-vector kernel characterizations.
3. **Cumulative Euler and trapezoidal grid integration** (`discreteEulerInt`, `discreteTrapzInt`): one-step recurrences, discrete fundamental theorem of calculus for Euler integration, midpoint-average forward difference of trapezoidal integration, exact 1D Nyquist alternating kernel `v_k = (-1)^k v_0`, and sharp composite Peano error bounds (`M₂ k h³ / 12` for `C²` integrands, `M₃ k h³ / 12` for `C³` trajectories, and `M₂ k h² / 4` for `C²` trajectories).
4. **Discrete total variation regularization** (`tvRegObj`): continuity, convexity, coercivity, global minimizer attainment on `EuclideanSpace ℝ (Fin (n + r))`, unique exact recovery at `γ = 0`, Pareto regularization monotonicity in `γ`, and four-point sawtooth benchmarks.

**Main definitions**

- `PaperLib.NumericalDifferentiation.forwardDiff`, `PaperLib.NumericalDifferentiation.iterForwardDiff`
- `PaperLib.NumericalDifferentiation.discreteTV`, `PaperLib.NumericalDifferentiation.meanDiscreteTV`
- `PaperLib.NumericalDifferentiation.discreteEulerInt`, `PaperLib.NumericalDifferentiation.discreteTrapzInt`
- `PaperLib.NumericalDifferentiation.tvRegObj`, `PaperLib.NumericalDifferentiation.sawtoothFin4`

**Main results**

- `PaperLib.NumericalDifferentiation.forwardDiff_affine`, `PaperLib.NumericalDifferentiation.forwardDiff_eq_zero_iff`, `PaperLib.NumericalDifferentiation.integral_forwardDiff_add_noise`, `PaperLib.NumericalDifferentiation.variance_forwardDiff_add_noise`, `PaperLib.NumericalDifferentiation.integral_and_variance_forwardDiff_add_noise`
- `PaperLib.NumericalDifferentiation.iterForwardDiff_pow_eq_zero_of_lt`, `PaperLib.NumericalDifferentiation.iterForwardDiff_pow_self`, `PaperLib.NumericalDifferentiation.iterForwardDiff_one_eq_zero_iff`, `PaperLib.NumericalDifferentiation.iterForwardDiff_two_eq_zero_iff`, `PaperLib.NumericalDifferentiation.iterForwardDiff_three_eq_zero_iff`
- `PaperLib.NumericalDifferentiation.discreteTV_succ`, `PaperLib.NumericalDifferentiation.discreteTV_add_le`, `PaperLib.NumericalDifferentiation.discreteTV_smul`, `PaperLib.NumericalDifferentiation.convexOn_discreteTV`, `PaperLib.NumericalDifferentiation.convexOn_meanDiscreteTV`, `PaperLib.NumericalDifferentiation.discreteTV_eq_zero_iff`, `PaperLib.NumericalDifferentiation.meanDiscreteTV_eq_zero_iff`
- `PaperLib.NumericalDifferentiation.forwardDiff_discreteEulerInt`, `PaperLib.NumericalDifferentiation.discreteEulerInt_forwardDiff`, `PaperLib.NumericalDifferentiation.forwardDiff_discreteTrapzInt`, `PaperLib.NumericalDifferentiation.discreteTrapzInt_eq_zero_iff`, `PaperLib.NumericalDifferentiation.abs_discreteTrapzInt_sub_integral_le`, `PaperLib.NumericalDifferentiation.abs_add_discreteTrapzInt_deriv_sub_le_of_contDiff_three`, `PaperLib.NumericalDifferentiation.abs_add_discreteTrapzInt_deriv_sub_le_of_contDiff_two`
- `PaperLib.NumericalDifferentiation.convexOn_tvRegObj`, `PaperLib.NumericalDifferentiation.exists_isMinOn_tvRegObj`, `PaperLib.NumericalDifferentiation.isMinOn_tvRegObj_zero_iff`, `PaperLib.NumericalDifferentiation.meanDiscreteTV_le_and_norm_sub_le_of_isMinOn_tvRegObj`, `PaperLib.NumericalDifferentiation.exists_ne_and_meanDiscreteTV_lt_sawtoothFin4`

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Chartrand 2011](https://doi.org/10.5402/2011/164564), *Numerical Differentiation of Noisy, Nonsmooth Data*; [Rudin, Osher & Fatemi 1992](https://doi.org/10.1016/0167-2789(92)90242-f), *Nonlinear total variation based noise removal algorithms*


