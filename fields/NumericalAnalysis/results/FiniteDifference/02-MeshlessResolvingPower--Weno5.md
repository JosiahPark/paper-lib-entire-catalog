# Finite Difference — MeshlessResolvingPower – Weno5

Area `PaperLib.NumericalAnalysis.FiniteDifference` of DeepMind's PaperLib: 118 modules, 6,322 public theorems, 1,004 definitions. This file is part 2 of 2 (49 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `MeshlessResolvingPower/Optimization` | 31 | Quadratic $L^2$ Resolving Power Optimisation, Exponential Independence, and Filter Systems |
| `MeshlessResolvingPower/Symbol` | 78 | Collocated Difference Operators, Effective Wavenumber Symbols, and Polynomial Consistency |
| `MidpointFlux` | 77 | Midpoint-Flux Stencils, Variable-Coefficient Cancellation, and Spectral Symbols |
| `MixedLaplacian2D` | 34 | Mixed Dirichlet–Neumann Finite-Difference Laplacians in 1D and 2D |
| `MobilityDiffusion` | 84 | Discrete $h$-Weighted Inner Products and Variable-Mobility Diffusion Operators |
| `MultidimLaplacian` | 39 | Anisotropic Multidimensional Dirichlet Laplacians and Tensor-Product Sine Diagonalization |
| `NeumannLaplacian` | 44 | Discrete Neumann Laplacian and Orthonormal DCT-II Diagonalization |
| `NeumannLaplacian2D` | 47 | Two-Dimensional Discrete Neumann Laplacian and Tensor DCT-II Diagonalization |
| `NeumannLaplacian2D/Basic` | 118 | Two-Dimensional Cell-Centered Staggered Neumann Laplacian: Operators, IBP, and M-Matrices |
| `NeumannLaplacian2D/Consistency` | 5 | Two-Dimensional Cell-Centered Staggered Neumann Laplacian: Truncation Consistency |
| `NonuniformForward` | 10 | Non-Uniform Forward Finite-Difference Approximations |
| `NonuniformThreePoint` | 13 | Non-Uniform Three-Point Finite-Difference Approximations |
| `OneSidedDifference` | 99 | Centered and One-Sided Second-Order Finite-Difference Operators |
| `OuterMultiscale` | 17 | Flux-Form Advection-Diffusion Operator and Outer Multiscale Expansion |
| `PeriodicAdvection` | 46 | Periodic Cyclic Shift and Three-Point Advection-Diffusion Difference Operators |
| `PeriodicGrid` | 100 | Multidimensional Periodic Finite-Difference Grid Operators |
| `PeriodicGridExt` | 77 | Periodic Cartesian Finite-Difference Operators and Summation-by-Parts Identities |
| `PeriodicLaplacian` | 59 | Periodic Discrete Laplacians, Finite-Volume Dirichlet Operators, and Cyclic Spectral Theory |
| `PeriodicLaplacian2D` | 49 | Two-Dimensional Periodic Finite-Difference Operators and Kronecker Laplacian |
| `PeriodicMaxPrinciple` | 20 | Discrete Maximum Principle, Green Identities, and Resolvent Bounds on the 2D Periodic Torus |
| `Propagator` | 76 | Matrix Exponential Propagators, Polynomial Cauchy Evolution, and Canonical Stencils |
| `RectNeumannLaplacian` | 30 | Two-Dimensional Kronecker Neumann Laplacian, 2D DCT-II, and Normal-Equation Solvers |
| `RieszDerivative` | 37 | Two-Sided Riesz Fractional Derivative on Compact Intervals |
| `RieszKernel` | 40 | Centered Fractional Riesz Difference Weights and Sinc Frequency Response |
| `SemiLagrangian/Consistency` | 4 | First-Order Consistency of the Semi-Lagrangian Continuation Operator |
| `SemiLagrangian/DiscreteQVI` | 36 | Discrete Semi-Lagrangian Quasi-Variational Inequality Operator and Contraction |
| `SemiLagrangian/TensorInterp` | 27 | Euclidean $\mathbb{Q}_1$ Tensor-Product Interpolation and $C^1$ Consistency |
| `ShiftingWindow` | 63 | Shifting-Window Parallel Parareal Iteration and Planar Oscillator Instantiation |
| `SimplexDividedDiff` | 26 | Simplex Divided-Difference Identities and Vandermonde Determinant Ratios |
| `StaggeredBlock` | 97 | Staggered 1D Finite-Difference Operators, Augmented Saddle Elimination, and Velocity SBP |
| `StaggeredFourthOrder` | 49 | Staggered Fourth-Order Finite-Difference Operators (1D and 2D Periodic Grids) |
| `StaggeredLeapfrog` | 24 | Staggered Leapfrog Time-Integration, Energy Conservation, and CFL Stability |
| `StaggeredMesh/Basic` | 61 | Staggered Half-Grid Operators, Smoothness, Product Rules, and Uniform Nodes |
| `StaggeredMesh/SummationByParts` | 39 | Primal–Dual Finite Grids, Regularity, and Discrete Summation by Parts |
| `StaggeredMesh/Taylor` | 14 | Integral Taylor Remainders and Arbitrary-Order Consistency of Staggered Operators |
| `StaggeredPade` | 28 | Staggered Fourth-Order Padé Preconditioners and Block-Curl Estimates |
| `StaggeredUniformStencil` | 16 | Symmetric Uniform Staggered-Grid Finite-Difference Weights |
| `Stencil` | 45 | Finite-Difference Stencils, Lagrange Interpolation, and Fornberg Differentiation Matrices |
| `StreamVorticity` | 96 | Streamfunction-Vorticity Calculus and Rectangular Dirichlet Sine Eigenmodes |
| `UniformStencil` | 79 | Off-Node Fornberg Formulas, Symmetric-Pair Stencils, and Interpolatory Cell Quadrature |
| `VandermondeStencil` | 22 | Shifted Vandermonde Stencils, Polynomial Exactness, and Local Truncation Errors |
| `VonNeumann` | 91 | Periodic Finite-Difference Stencils, Modified Wavenumbers, and Von Neumann Stability |
| `WaveDispersion` | 70 | Symmetric Wave Time-Stepping, Dispersion Adjustment, and Fractional Quadrature |
| `Weno` | 122 | Third-Order WENO Reconstruction, HJ-WENO3 Derivatives, and TVDRK3 Time Stepping |
| `Weno5` | 44 | Fifth-Order WENO Taylor Consistency, Sufficient Accuracy Conditions, and Periodic Operators |
| `Weno5/Basic` | 36 | Fifth-Order WENO5-JS Taylor Remainder, Exactness, and Lax–Friedrichs Operators |
| `Weno5/CentralOrder4` | 41 | Five-Point Fourth-Order Central Spatial Difference Operators (1D and Multi-D) |
| `Weno5/SharedWeight` | 121 | Fifth-Order Jiang–Shu WENO5 Reconstruction, Interface-Shared Lax–Friedrichs, and Well-Balancing |
| `Weno5/Smoothness` | 125 | Fifth-Order WENO Substencil Polynomials, Smoothness Indicators, and Nonlinear Weights |

### Quadratic $L^2$ Resolving Power Optimisation, Exponential Independence, and Filter Systems

`PaperLib.NumericalAnalysis.FiniteDifference.MeshlessResolvingPower.Optimization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/MeshlessResolvingPower/Optimization.lean) · 31 public theorems · 10 definitions · 982 lines

Quadratic $L^2(\mu)$ multi-kernel blending optimisation, Fourier exponential linear independence and strict convexity on Euclidean wavenumber balls, and closed-form two-wavenumber multi-kernel filter systems for explicit collocated meshless differential operators:

1. **Quadratic $L^2$ resolving power functional (`resolvingError`, `optimalBlendCoeff`)**: the affine-combination squared $L^2(\mu)$ resolving error functional $E_{\mu}(T, S_1, S_2; c)$, its exact quadratic expansion $A c^2 - 2 B c + C$, strict global minimality and uniqueness at $c^* = B / A$ when $A > 0$, and comparison against single-kernel errors at $c = 0$ and $c = 1$.
2. **Exponential linear independence and strict convexity on wavenumber balls**: $\mathbb{C}$-linear independence of $\boldsymbol{k} \mapsto e^{i\langle \boldsymbol{k}, x_j - x_0 \rangle} - 1$ on any nonempty open wavenumber ball $B(0, k_M) \subset \mathbb{R}^d$ ($d \ge 1$) for injective stencils avoiding $x_0$, symbol separation for distinct weights $w_1 \ne w_2$, positivity of $A = \|S_1 - S_2\|_{L^2(\overline{B}(0, k_M))}^2 > 0$, and unique global minimizers of the $L^2$ resolving power error for continuous gradient and Laplacian targets.
3. **Two-wavenumber multi-kernel filter system (`IsMKFilterResponse`, `mkFilterKappa`, `mkFilterBlend`)**: closed-form Cramer solution and uniqueness for the coupled scaling and blending system $\kappa (c \hat{H}_r + (1 - c) \overline{H}_r) = \lambda_r$ ($r = 1, 2$).
4. **Non-vacuity and sharpness witnesses (private)**: an explicit two-node stencil in $\mathbb{R}^2$ on $\overline{B}(0, 1)$ exhibiting $A > 0$, $c^* \in (0, 1)$, and strict error reduction over both single kernels, together with an explicit asymmetric two-wavenumber filter system witness.

**Main declarations**

- **Quadratic $L^2$ optimization**: `PaperLib.NumericalAnalysis.resolvingError`, `PaperLib.NumericalAnalysis.resolvingError_def`, `PaperLib.NumericalAnalysis.resolvingError_nonneg`, `PaperLib.NumericalAnalysis.resolvingError_zero`, `PaperLib.NumericalAnalysis.resolvingError_one`, `PaperLib.NumericalAnalysis.resolvingQuadA`, `PaperLib.NumericalAnalysis.resolvingQuadB`, `PaperLib.NumericalAnalysis.resolvingQuadC`, `PaperLib.NumericalAnalysis.optimalBlendCoeff`, `PaperLib.NumericalAnalysis.resolvingError_eq_quadratic`, `PaperLib.NumericalAnalysis.resolvingError_optimalBlendCoeff_lt`, `PaperLib.NumericalAnalysis.existsUnique_isMinOn_resolvingError`, `PaperLib.NumericalAnalysis.resolvingError_optimalBlendCoeff_le_min`.
- **Exponential independence & strict convexity**: `PaperLib.NumericalAnalysis.cexp_inner_sub_one_linearIndependent`, `PaperLib.NumericalAnalysis.gradSymbol_ne_on_ball`, `PaperLib.NumericalAnalysis.lapSymbol_ne_on_ball`, `PaperLib.NumericalAnalysis.continuous_gradSymbol`, `PaperLib.NumericalAnalysis.continuous_lapSymbol`, `PaperLib.NumericalAnalysis.resolvingQuadA_gradSymbol_pos`, `PaperLib.NumericalAnalysis.resolvingQuadA_lapSymbol_pos`, `PaperLib.NumericalAnalysis.existsUnique_min_resolvingError_gradSymbol`, `PaperLib.NumericalAnalysis.existsUnique_min_resolvingError_lapSymbol`.
- **Two-wavenumber filter system**: `PaperLib.NumericalAnalysis.IsMKFilterResponse`, `PaperLib.NumericalAnalysis.isMKFilterResponse_def`, `PaperLib.NumericalAnalysis.isMKFilterResponse_iff`, `PaperLib.NumericalAnalysis.mkFilterDet`, `PaperLib.NumericalAnalysis.mkFilterSum`, `PaperLib.NumericalAnalysis.mkFilterKappa`, `PaperLib.NumericalAnalysis.mkFilterBlend`, `PaperLib.NumericalAnalysis.isMKFilterResponse_mkFilter`, `PaperLib.NumericalAnalysis.existsUnique_isMKFilterResponse`.

**Literature-linked results**

- *theorem, exact match* — Proves exact quadratic expansion and unique global optimality at c* = B/A, proves strict positivity of A on Euclidean wavenumber balls for gradient and Laplacian symbols, and proves existence and uniqueness of the two-wavenumber multi-kernel filter. (9 declarations; Lele 1992)

**Sources**: [Lele 1992](https://doi.org/10.1016/0021-9991(92)90324-r), *Compact finite difference schemes with spectral-like resolution*; [Fasshauer 2007](https://doi.org/10.1142/6437), *Meshfree Approximation Methods with Matlab*


### Collocated Difference Operators, Effective Wavenumber Symbols, and Polynomial Consistency

`PaperLib.NumericalAnalysis.FiniteDifference.MeshlessResolvingPower.Symbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/MeshlessResolvingPower/Symbol.lean) · 78 public theorems · 5 definitions · 984 lines

Fourier resolving power symbol calculus, multivariate polynomial consistency, rank-nullity weight non-uniqueness, and sharp first-order Taylor truncation bounds for explicit collocated meshless difference operators on scattered stencils:

1. **Collocated difference operators (`collocatedDiffOp`, `collocatedDiffOpC`)**: real/complex nodal difference operators, constant annihilation, weight/function linearity, affine weight combinations, and real-to-complex coercion compatibility.
2. **Effective wavenumber symbols (`gradSymbol`, `lapSymbol`)**: gradient and Laplacian effective wavenumber symbols on real inner-product spaces, exact plane-wave action identities, wavenumber inversion and 2D reflection symmetries, orthogonal invariance, and symmetric/antisymmetric imaginary-part cancellation.
3. **Polynomial consistency and Taylor error bounds (`IsCollocatedPolyConsistent`)**: order-$m$ consistency on `RadialBasis.euclideanPolySubspace d m`, affine-combination invariance, the 2D constraint count $\binom{2 + m}{m} - 1 = (m^2 + 3m) / 2$, weight non-uniqueness when $|I| > \binom{d + m}{m} - 1$, first-moment characterization, sharp quadratic Taylor bounds, and an explicit scattered three-node witness in $\mathbb{R}^2$ with $\Theta(s)$ truncation error.

**Main declarations**

- **Operators**: `PaperLib.NumericalAnalysis.collocatedDiffOp`, `PaperLib.NumericalAnalysis.collocatedDiffOp_def`, `PaperLib.NumericalAnalysis.collocatedDiffOpC`, `PaperLib.NumericalAnalysis.collocatedDiffOpC_def`, `PaperLib.NumericalAnalysis.collocatedDiffOp_const`, `PaperLib.NumericalAnalysis.collocatedDiffOpC_const`, `PaperLib.NumericalAnalysis.collocatedDiffOp_affineComb`, `PaperLib.NumericalAnalysis.collocatedDiffOpC_affineComb`, `PaperLib.NumericalAnalysis.collocatedDiffOpC_ofReal`.
- **Symbols**: `PaperLib.NumericalAnalysis.gradSymbol`, `PaperLib.NumericalAnalysis.gradSymbol_def`, `PaperLib.NumericalAnalysis.lapSymbol`, `PaperLib.NumericalAnalysis.lapSymbol_def`, `PaperLib.NumericalAnalysis.gradSymbol_eq_cexp_sum`, `PaperLib.NumericalAnalysis.lapSymbol_eq_cexp_sum`, `PaperLib.NumericalAnalysis.collocatedDiffOpC_cexp_eq_gradSymbol`, `PaperLib.NumericalAnalysis.collocatedDiffOpC_cexp_eq_lapSymbol`, `PaperLib.NumericalAnalysis.gradSymbol_neg`, `PaperLib.NumericalAnalysis.lapSymbol_neg`, `PaperLib.NumericalAnalysis.gradSymbol_re_neg_fst_snd`, `PaperLib.NumericalAnalysis.gradSymbol_im_neg_fst_snd`, `PaperLib.NumericalAnalysis.lapSymbol_re_neg_fst_snd`, `PaperLib.NumericalAnalysis.lapSymbol_im_neg_fst_snd`, `PaperLib.NumericalAnalysis.gradSymbol_re_neg_fst`, `PaperLib.NumericalAnalysis.gradSymbol_im_neg_fst`, `PaperLib.NumericalAnalysis.lapSymbol_re_neg_fst`, `PaperLib.NumericalAnalysis.lapSymbol_im_neg_fst`, `PaperLib.NumericalAnalysis.gradSymbol_eq_of_ortho`, `PaperLib.NumericalAnalysis.lapSymbol_eq_of_ortho`, `PaperLib.NumericalAnalysis.gradSymbol_im_eq_zero_of_symm`, `PaperLib.NumericalAnalysis.lapSymbol_im_eq_zero_of_symm`.
- **Consistency & Taylor bounds**: `PaperLib.NumericalAnalysis.IsCollocatedPolyConsistent`, `PaperLib.NumericalAnalysis.isCollocatedPolyConsistent_def`, `PaperLib.NumericalAnalysis.isCollocatedPolyConsistent_iff`, `PaperLib.NumericalAnalysis.IsCollocatedPolyConsistent.affineComb`, `PaperLib.NumericalAnalysis.two_dim_nonconst_poly_dim`, `PaperLib.NumericalAnalysis.exists_ne_weights_of_isCollocatedPolyConsistent`, `PaperLib.NumericalAnalysis.isCollocatedPolyConsistent_one_fderiv_iff`, `PaperLib.NumericalAnalysis.abs_collocatedDiffOp_sub_fderiv_le_of_contDiffOn`, `PaperLib.NumericalAnalysis.abs_collocatedDiffOp_sub_fderiv_le`, `PaperLib.NumericalAnalysis.scatteredFin3_polyConsistent_and_sharp_error`.

**Literature-linked results**

- *theorem, exact match* — Proves vanishing imaginary parts of symbols under symmetry, affine closure and rank-nullity non-uniqueness of consistent weights, equivalence of order-1 consistency with Fréchet derivative exactness, and sharp Taylor truncation bounds. (8 declarations; LeVeque 2007)

**Sources**: [Lele 1992](https://doi.org/10.1016/0021-9991(92)90324-r), *Compact finite difference schemes with spectral-like resolution*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*


### Midpoint-Flux Stencils, Variable-Coefficient Cancellation, and Spectral Symbols

`PaperLib.NumericalAnalysis.FiniteDifference.MidpointFlux` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/MidpointFlux.lean) · 77 public theorems · 15 definitions · 1,470 lines

General finite-difference theory for shifted midpoint stencils, conservative flux differences, variable-coefficient reflection cancellation in 1D and 2D, discrete periodic conservation on `ZMod N`, and Fourier spectral stability analysis:

1. **General 1D stencils & shifted Taylor**: `stencilApply`, `stencilMoment`, `stencilApply_shifted_taylor_isBigO`, `IsMidpointDiffStencil`, `IsMidpointInterpStencil`, `IsOuterFluxWeights`, `midpointDiff_taylor_isBigO`, `midpointDiff_leading_taylor_isBigO`, `midpointInterp_taylor_isBigO`, `midpointInterp_leading_taylor_isBigO`.
2. **Conservative fluxes & 1D variable-coefficient cancellation**: `outerFluxApply`, `outerFluxApply_taylor_isBigO`, `varCoeffMidpointFluxOp`, `varCoeffMidpointFluxOp_taylor_isBigO`.
3. **2D Cartesian mixed variable-coefficient consistency**: `varCoeffMixedMidpointOp`, `varCoeffMixedMidpointOp_taylor_isBigO`, `varCoeffMixedMidpointOp_const_one_taylor_isBigO`.
4. **Discrete periodic conservation (`ZMod N`)**: `periodicMidpointFluxDiv`, `periodicMidpointFluxDiv_sum_eq_zero`.
5. **Fourier symbols, spectral viscosity, & Von Neumann stability**: `symmStencilApply`, `symmStencilSymbol`, `symmStencilApply_exp`, `spectralViscosity`, `mul_symmStencilSymbol_eq_spectralViscosity`, `equivalentReynolds`, `IsNyquistNonzero`, `eulerAmplificationFactor`, `abs_eulerAmplificationFactor_le_one`.
6. **Non-vacuity & sharpness witnesses**: Nyquist non-vanishing separation, sharp Euler CFL, and 1D/2D staggered second-order midpoint schemes with a 6-point antisymmetric $x$-filter.

**Public declarations** (extracted from source; the module docstring lists none)

`stencilApply`, `stencilApply_def`, `stencilApply_zero`, `stencilApply_zero_step`, `stencilApply_add`, `stencilApply_neg`, `stencilApply_sub`, `stencilApply_smul`, `stencilApply_const`, `stencilMoment`, `stencilMoment_def`, `stencilMoment_zero`, `stencilMoment_neg_nodes`, `stencilApply_shifted_taylor_isBigO`, `IsMidpointDiffStencil`, `isMidpointDiffStencil_def`, `isMidpointDiffStencil_iff`, `IsMidpointInterpStencil`, `isMidpointInterpStencil_def`, `isMidpointInterpStencil_iff`, `IsOuterFluxWeights`, `isOuterFluxWeights_def`, `isOuterFluxWeights_iff`, `midpointDiff_leading_taylor_isBigO`, `midpointDiff_taylor_isBigO`, `midpointInterp_leading_taylor_isBigO`, `midpointInterp_taylor_isBigO`, `outerFluxApply`, `outerFluxApply_def`, `outerFluxApply_zero`, `outerFluxApply_add`, `outerFluxApply_neg`, `outerFluxApply_sub`, `outerFluxApply_smul`, `outerFluxApply_const`, `outerFluxApply_taylor_isBigO`, `varCoeffMidpointFluxOp`, `varCoeffMidpointFluxOp_def`, `varCoeffMidpointFluxOp_zero_coeff`, `varCoeffMidpointFluxOp_zero_fun` …

**Literature-linked results**

- *theorem, close match* — Proves shifted Taylor expansions, variable-coefficient reflection cancellation in 1D and 2D, exact Fourier symbol and spectral viscosity relations, explicit Euler CFL stability, and Nyquist mode witnesses. (10 declarations; Morinishi, Lund, Vasilyev & Moin 1998)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Vichnevetsky & Bowles 1982](https://doi.org/10.1137/1.9781611970876), *Fourier Analysis of Numerical Approximations of Hyperbolic Equations*; [Morinishi, Lund, Vasilyev & Moin 1998](https://doi.org/10.1006/jcph.1998.5962), *Fully Conservative Higher Order Finite Difference Schemes for Incompressible Flow*


### Mixed Dirichlet–Neumann Finite-Difference Laplacians in 1D and 2D

`PaperLib.NumericalAnalysis.FiniteDifference.MixedLaplacian2D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/MixedLaplacian2D.lean) · 34 public theorems · 4 definitions · 683 lines

This module develops one- and two-dimensional finite-difference Laplacian operators with mixed Dirichlet and homogeneous Neumann boundary conditions over `ℝ`, proved under standard Lean axioms:

1. **1D mixed Dirichlet–Neumann Laplacian (`Fin N`)**: the backward-difference matrix `PaperLib.NumericalAnalysis.dirichletNeumannDiff N` (Dirichlet zero-extension on the left) and the symmetric tridiagonal stiffness matrix `PaperLib.NumericalAnalysis.dirichletNeumann1D N =` `(dirichletNeumannDiff N)ᵀ * dirichletNeumannDiff N` (homogeneous Neumann at `N - 1`), with its stencil action, exact Dirichlet energy identity, unconditional positive definiteness, Z-matrix, Stieltjes, nonsingular M-matrix, and `(1, 1)`-bandedness properties.
2. **2D rectangular mixed Dirichlet–Neumann 5-point Laplacian (`Fin N₂ × Fin N₁`)**: `PaperLib.NumericalAnalysis.mixedDirichletNeumann2D N₁ N₂ d`, combining horizontal mixed Dirichlet–Neumann diffusion, vertical Neumann diffusion, and an arbitrary diagonal weight `d : Fin N₂ × Fin N₁ → ℝ` (modeling boundary Dirichlet masks, Robin boundary weights, or diagonal potentials). We establish its 5-point stencil action, symmetry, energy identity and coercivity (`0 ≤ d p`), positive definiteness (`0 ≤ d p`), Z-matrix property, Stieltjes and nonsingular M-matrix properties (`0 ≤ d p`), block-tridiagonal structure via `Equiv.sigmaEquivProd` and `PaperLib.NumericalAnalysis.mixedDirichletNeumann2DBlocks` (whose diagonal blocks are symmetric `(1, 1)`-banded Stieltjes matrices when `0 ≤ d p` and off-diagonal blocks are `-1`), and 5-point sparsity bounds `nnz ≤ 5 * (N₁ * N₂)` (strict `<` for `1 ≤ N₁`, `1 ≤ N₂`).

**Main declarations**

- `PaperLib.NumericalAnalysis.dirichletNeumannDiff`, `PaperLib.NumericalAnalysis.dirichletNeumannDiff_def`, `PaperLib.NumericalAnalysis.dirichletNeumannDiff_apply`, `PaperLib.NumericalAnalysis.dirichletNeumannDiff_mulVec_apply`, `PaperLib.NumericalAnalysis.dirichletNeumann1D`, `PaperLib.NumericalAnalysis.dirichletNeumann1D_def`, `PaperLib.NumericalAnalysis.dirichletNeumann1D_apply`, `PaperLib.NumericalAnalysis.dirichletNeumann1D_eq_diff_transpose_mul_diff`, `PaperLib.NumericalAnalysis.isSymm_dirichletNeumann1D`, `PaperLib.NumericalAnalysis.dotProduct_dirichletNeumann1D_mulVec`, `PaperLib.NumericalAnalysis.posDef_dirichletNeumann1D`, `PaperLib.NumericalAnalysis.isZMatrix_dirichletNeumann1D`, `PaperLib.NumericalAnalysis.isStieltjes_dirichletNeumann1D`, `PaperLib.NumericalAnalysis.isNonsingularMMatrix_dirichletNeumann1D`, `PaperLib.NumericalAnalysis.isBanded_dirichletNeumann1D`, `PaperLib.NumericalAnalysis.dirichletNeumann1D_mulVec_apply`.
- `PaperLib.NumericalAnalysis.mixedDirichletNeumann2D`, `PaperLib.NumericalAnalysis.mixedDirichletNeumann2D_def`, `PaperLib.NumericalAnalysis.mixedDirichletNeumann2D_eq_add_kronecker`, `PaperLib.NumericalAnalysis.mixedDirichletNeumann2D_apply`, `PaperLib.NumericalAnalysis.mixedDirichletNeumann2D_mulVec_apply`, `PaperLib.NumericalAnalysis.isSymm_mixedDirichletNeumann2D`, `PaperLib.NumericalAnalysis.dotProduct_mixedDirichletNeumann2D_mulVec`, `PaperLib.NumericalAnalysis.dotProduct_mixedDirichletNeumann2D_mulVec_ge`, `PaperLib.NumericalAnalysis.posDef_mixedDirichletNeumann2D`, `PaperLib.NumericalAnalysis.isZMatrix_mixedDirichletNeumann2D`, `PaperLib.NumericalAnalysis.isStieltjes_mixedDirichletNeumann2D`, `PaperLib.NumericalAnalysis.isNonsingularMMatrix_mixedDirichletNeumann2D`, `PaperLib.NumericalAnalysis.mixedDirichletNeumann2DBlocks`, `PaperLib.NumericalAnalysis.mixedDirichletNeumann2DBlocks_def`, `PaperLib.NumericalAnalysis.mixedDirichletNeumann2DBlocks_apply`, `PaperLib.NumericalAnalysis.isBlockTridiagonal_mixedDirichletNeumann2DBlocks`, `PaperLib.NumericalAnalysis.isSymm_blockDiagExtract_mixedDirichletNeumann2DBlocks`, `PaperLib.NumericalAnalysis.isBanded_blockDiagExtract_mixedDirichletNeumann2DBlocks`, `PaperLib.NumericalAnalysis.isStieltjes_blockDiagExtract_mixedDirichletNeumann2DBlocks`, `PaperLib.NumericalAnalysis.mixedDirichletNeumann2DBlocks_offDiag_block`, `PaperLib.NumericalAnalysis.nnz_mixedDirichletNeumann2D_le`, `PaperLib.NumericalAnalysis.nnz_mixedDirichletNeumann2D_lt`.

**Literature-linked results**

- *theorem, exact match* — Proves D^T D factorization, symmetry, positive definiteness, Z-matrix, Stieltjes, nonsingular M-matrix, block-tridiagonal structure, and 5-point sparsity bounds for 1D/2D mixed Dirichlet-Neumann Laplacians. (9 declarations; Varga 2000)

**Sources**: [Varga 2000](https://doi.org/10.1007/978-3-642-05156-2), *Matrix Iterative Analysis*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*


### Discrete $h$-Weighted Inner Products and Variable-Mobility Diffusion Operators

`PaperLib.NumericalAnalysis.FiniteDifference.MobilityDiffusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/MobilityDiffusion.lean) · 84 public theorems · 12 definitions · 1,394 lines

This module develops discrete mesh-weighted $L^2$ inner products and variable-mobility one-dimensional finite-difference diffusion operators under periodic and homogeneous Neumann boundary conditions, together with exact summation-by-parts identities, spectral upper bounds, variational gradient-energy differences, skew-adjoint centered differences, and explicit witnesses:

1. **Discrete $h$-weighted inner product and norm** (`discreteInner`, `discreteNormSq`) on an arbitrary finite index type `[Fintype ι]`, with bilinearity, symmetry, nonnegativity for $0 \le \Delta x$, and the discrete Cauchy–Schwarz inequalities.
2. **Periodic 1D operators on `ZMod N`** (`[NeZero N]`): forward, backward, and centered difference quotients `periodicForwardDiff`, `periodicBackwardDiff`, `periodicCenteredDiff`, the nodal squared-gradient average `periodicGradSqAvg`, the symmetric variable-mobility diffusion matrix `periodicMobilityDiffOp N dx M`, unit-mobility recovery of `Matrix.periodicLaplacian`, exact summation by parts without any spurious factor of $1/2$, symmetry, positive semidefiniteness, operator Cauchy–Schwarz, discrete mass conservation, constant kernel, $L^2$-to-energy bound with constant $4 M_{\max} / \Delta x^2$, discrete variational identity for `periodicGradSqAvg`, and skew-adjointness of `periodicCenteredDiff`.
3. **Neumann 1D operators on `Fin N`**: forward face difference `neumannForwardDiff`, ghost-reflected squared-gradient average `neumannGradSqAvg` with exact face-energy identity, symmetric variable-mobility diffusion matrix `neumannMobilityDiffOp N dx M` recovering `Matrix.neumannLaplacian1D`, exact summation by parts, symmetry, positive semidefiniteness, operator Cauchy–Schwarz, mass conservation, constant kernel, $4 M_{\max} / \Delta x^2$ energy bound, discrete variational identity for `neumannGradSqAvg`, and dual even/odd ghost-reflected centered differences `neumannCenteredDiffEven` and `neumannCenteredDiffOdd`.
4. **Non-vacuity and sharpness witnesses** on `ZMod 3` and `Fin 3` verifying exact summation by parts and refuting a spurious $1/2$ factor (`LHS = 2 * RHS ≠ RHS`).

**Main declarations**

- `NumericalAnalysis.DiscreteVariational.discreteInner`, `NumericalAnalysis.DiscreteVariational.discreteNormSq`, `NumericalAnalysis.DiscreteVariational.discreteInner_sq_le`, `NumericalAnalysis.DiscreteVariational.abs_discreteInner_le`.
- `NumericalAnalysis.DiscreteVariational.periodicForwardDiff`, `NumericalAnalysis.DiscreteVariational.periodicBackwardDiff`, `NumericalAnalysis.DiscreteVariational.periodicCenteredDiff`, `NumericalAnalysis.DiscreteVariational.periodicGradSqAvg`, `NumericalAnalysis.DiscreteVariational.periodicMobilityDiffOp`, `NumericalAnalysis.DiscreteVariational.periodicMobilityDiffOp_mulVec`, `NumericalAnalysis.DiscreteVariational.periodicMobilityDiffOp_one`, `NumericalAnalysis.DiscreteVariational.discreteInner_periodicMobilityDiffOp_mulVec`, `NumericalAnalysis.DiscreteVariational.isSymm_periodicMobilityDiffOp`, `NumericalAnalysis.DiscreteVariational.posSemidef_periodicMobilityDiffOp`, `NumericalAnalysis.DiscreteVariational.discreteInner_periodicMobilityDiffOp_nonneg`, `NumericalAnalysis.DiscreteVariational.abs_discreteInner_periodicMobilityDiffOp_le`, `NumericalAnalysis.DiscreteVariational.sum_periodicMobilityDiffOp_mulVec`, `NumericalAnalysis.DiscreteVariational.periodicMobilityDiffOp_mulVec_const`, `NumericalAnalysis.DiscreteVariational.discreteInner_periodicMobilityDiffOp_self_le`, `NumericalAnalysis.DiscreteVariational.discreteInner_periodicGradSqAvg_sub`, `NumericalAnalysis.DiscreteVariational.half_sum_periodicGradSqAvg_sub`, `NumericalAnalysis.DiscreteVariational.discreteInner_periodicCenteredDiff_add_comm`, `NumericalAnalysis.DiscreteVariational.discreteInner_periodicCenteredDiff_eq_zero`.
- `NumericalAnalysis.DiscreteVariational.neumannForwardDiff`, `NumericalAnalysis.DiscreteVariational.neumannGradSqAvg`, `NumericalAnalysis.DiscreteVariational.sum_neumannGradSqAvg_mul_eq`, `NumericalAnalysis.DiscreteVariational.neumannMobilityDiffOp`, `NumericalAnalysis.DiscreteVariational.neumannCenteredDiffEven`, `NumericalAnalysis.DiscreteVariational.neumannCenteredDiffOdd`, `NumericalAnalysis.DiscreteVariational.neumannMobilityDiffOp_mulVec`, `NumericalAnalysis.DiscreteVariational.neumannMobilityDiffOp_one`, `NumericalAnalysis.DiscreteVariational.discreteInner_neumannMobilityDiffOp_mulVec`, `NumericalAnalysis.DiscreteVariational.isSymm_neumannMobilityDiffOp`, `NumericalAnalysis.DiscreteVariational.posSemidef_neumannMobilityDiffOp`, `NumericalAnalysis.DiscreteVariational.discreteInner_neumannMobilityDiffOp_nonneg`, `NumericalAnalysis.DiscreteVariational.abs_discreteInner_neumannMobilityDiffOp_le`, `NumericalAnalysis.DiscreteVariational.sum_neumannMobilityDiffOp_mulVec`, `NumericalAnalysis.DiscreteVariational.neumannMobilityDiffOp_mulVec_const`, `NumericalAnalysis.DiscreteVariational.discreteInner_neumannMobilityDiffOp_self_le`, `NumericalAnalysis.DiscreteVariational.discreteInner_neumannGradSqAvg_sub`, `NumericalAnalysis.DiscreteVariational.half_sum_neumannGradSqAvg_sub`, `NumericalAnalysis.DiscreteVariational.discreteInner_neumannCenteredDiff_add_comm`, `NumericalAnalysis.DiscreteVariational.discreteInner_neumannCenteredDiff_eq_zero`.

**Literature-linked results**

- *theorem, close match* — Proves discrete Cauchy-Schwarz, exact periodic and Neumann summation-by-parts identities, symmetry, positive semidefiniteness, mass conservation, spectral energy upper bounds, and skew-adjointness of centered differences. (10 declarations; Mattsson & Nordström 2004)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Quarteroni & Valli 1994](https://doi.org/10.1007/978-3-540-85268-1), *Numerical Approximation of Partial Differential Equations*; [Mattsson & Nordström 2004](https://doi.org/10.1016/j.jcp.2004.03.001), *Summation by parts operators for finite difference approximations of second derivatives*


### Anisotropic Multidimensional Dirichlet Laplacians and Tensor-Product Sine Diagonalization

`PaperLib.NumericalAnalysis.FiniteDifference.MultidimLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/MultidimLaplacian.lean) · 39 public theorems · 4 definitions · 752 lines

This module develops the anisotropic `d`-dimensional finite-difference Dirichlet Laplacian on the tensor-product interior grid `∀ j : Fin d, Fin (m j)` with directional mesh spacings `h : Fin d → ℝ`, its exact orthonormal tensor-product Discrete Sine Transform Type I (DST-I) spectral diagonalization, general reaction-shift conditioning monotonicity for real symmetric positive definite matrices, and the anisotropic `(m₀, 1, …, 1)` dimension reduction to a reaction- shifted one-dimensional Dirichlet Laplacian under standard Lean axioms.

**Main declarations**

- `Matrix.multidimDirichletLaplacian`, `Matrix.multidimDirichletLaplacian_apply_same`, `Matrix.multidimDirichletLaplacian_mulVec`: anisotropic `d`-dimensional finite-difference Dirichlet Laplacian, diagonal entry formula `∑ k, 2 / (h k) ^ 2`, and coordinate-line stencil action.
- `Matrix.multidimDstOne`, `Matrix.multidimDirichletEig`, `Matrix.isSymm_multidimDstOne`, `Matrix.multidimDstOne_mul_self`, `Matrix.multidimDstOne_mem_orthogonalGroup`, `Matrix.multidimDirichletLaplacian_mulVec_multidimDstOne`, `Matrix.multidimDirichletLaplacian_eq_multidimDstOne_mul_diagonal`, `Matrix.isSymm_multidimDirichletLaplacian`, `Matrix.multidimDirichletEig_pos`, `Matrix.posDef_multidimDirichletLaplacian`: tensor-product DST-I orthogonal involution, exact eigenpairs and diagonalization, unconditional symmetry, and positive definiteness for `1 ≤ d` with positive mesh spacings.
- `Matrix.IsSymm.minEigenvalue_submatrix_equiv`, `Matrix.IsSymm.maxEigenvalue_submatrix_equiv`, `Matrix.PosDef.spectralCond_submatrix_equiv`, `Matrix.PosDef.add_smul_one`, `Matrix.IsSymm.minEigenvalue_add_smul_one`, `Matrix.IsSymm.maxEigenvalue_add_smul_one`, `Matrix.PosDef.minEigenvalue_add_smul_one`, `Matrix.PosDef.maxEigenvalue_add_smul_one`, `Matrix.PosDef.spectralCond_add_smul_one_le`, `Matrix.PosDef.spectralCond_add_smul_one_lt`: bijective reindexing invariance and reaction-shift conditioning monotonicity (`≤` and strict `<`) for real symmetric positive definite matrices.
- `Matrix.anisoOneGridEquiv`, `Matrix.multidimDirichletLaplacian_submatrix_anisoOneGridEquiv_cons`, `Matrix.multidimDirichletLaplacian_submatrix_anisoOneGridEquiv`, `Matrix.spectralCond_multidimDirichletLaplacian_anisoOne_cons_le`, `Matrix.spectralCond_multidimDirichletLaplacian_anisoOne_le`, `Matrix.spectralCond_multidimDirichletLaplacian_anisoOne_lt`: anisotropic `(m₀, 1, …, 1)` grid equivalence, reaction-shifted 1D submatrix reduction (`L_{m₀,h₀} + (8 * d) • 1` at transverse spacing `1 / 2`), and spectral conditioning improvement.
- `Matrix.not_posDef_multidimDirichletLaplacian_zero`, `Matrix.not_posDef_multidimDirichletLaplacian_of_forall_eq_zero`, `Matrix.posDef_multidimDirichletLaplacian_two_witness`, `Matrix.not_posDef_multidimDirichletLaplacian_two_zero`: sharpness and concrete `d = 2` witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves tensor-product DST-I orthogonality, exact spectral diagonalization, positive definiteness, reaction-shift condition-number monotonicity, and anisotropic spectral condition bounds. (6 declarations; Hackbusch 2012)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*


### Discrete Neumann Laplacian and Orthonormal DCT-II Diagonalization

`PaperLib.NumericalAnalysis.FiniteDifference.NeumannLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/NeumannLaplacian.lean) · 44 public theorems · 5 definitions · 699 lines

This module develops the one-dimensional finite-difference Neumann Laplacian (the tridiagonal stiffness matrix of the `N`-node path graph), its forward-difference incidence factorization `L_N = D_Nᵀ * D_N`, its exact discrete cosine (DCT-II) eigenpairs, the orthonormal DCT-II eigenvector matrix `C_N ∈ O(N)` with exact boundary-entry formulas, and concrete non-vacuity and sharpness witnesses on `Fin 1`, `Fin 2`, and `Fin 3`.

**Main declarations**

- `Matrix.neumannDiffMatrix`, `Matrix.neumannDiffMatrix_mulVec`, `Matrix.neumannLaplacian1D`, `Matrix.neumannLaplacian1D_eq_diff_transpose_mul_diff`, `Matrix.isSymm_neumannLaplacian1D`, `Matrix.dotProduct_neumannLaplacian1D_mulVec`, `Matrix.posSemidef_neumannLaplacian1D`, `Matrix.neumannLaplacian1D_mulVec_const_eq_zero`, `Matrix.neumannLaplacian1D_mulVec_eq_zero_iff_const`, `Matrix.neumannLaplacian1D_mulVec_apply`, `Matrix.isZMatrix_neumannLaplacian1D`: forward-difference incidence matrix, 1D discrete Neumann Laplacian, Gram factorization `L_N = D_Nᵀ * D_N`, Dirichlet energy identity, positive semidefiniteness, exact constant kernel characterization, explicit Neumann-reflection stencil action, and Z-matrix property.
- `Matrix.neumannLaplacian1DEig`, `Matrix.neumannLaplacian1DEig_eq_two_sub_two_cos`, `Matrix.neumannLaplacian1DEig_zero`, `Matrix.neumannLaplacian1DEig_nonneg`, `Matrix.neumannLaplacian1DEig_pos_of_ne_zero`, `Matrix.strictMono_neumannLaplacian1DEig`, `Matrix.neumannLaplacian1DEig_lt_four`: exact eigenvalues `4 sin²(k π / (2 N))`, strict monotonicity, positivity for nonzero modes, and sharp upper bound `< 4`.
- `Matrix.discreteCosineMode`, `Matrix.discreteCosineMode_zero`, `Matrix.mulVec_neumannLaplacian1D_discreteCosineMode`, `Matrix.dotProduct_discreteCosineMode_self`, `Matrix.dotProduct_discreteCosineMode_eq_zero`: unnormalized DCT-II cosine modes, exact eigenpair law, exact squared Euclidean norms, and mutual orthogonality.
- `Matrix.dctTwoMatrix`, `Matrix.dctTwoMatrix_transpose_mul_self`, `Matrix.dctTwoMatrix_mul_transpose`, `Matrix.dctTwoMatrix_mem_orthogonalGroup`, `Matrix.isUnit_dctTwoMatrix`, `Matrix.dctTwoMatrix_inv`, `Matrix.neumannLaplacian1D_mul_dctTwoMatrix`, `Matrix.neumannLaplacian1D_eq_dctTwoMatrix_mul_diagonal`, `Matrix.dctTwoMatrix_zero_sq`, `Matrix.dctTwoMatrix_last_eq`: orthonormal DCT-II matrix `C_N ∈ O(N)`, spectral diagonalization `L_N = C_N * diagonal λ * C_Nᵀ`, and exact boundary-entry formulas.
- `Matrix.neumannLaplacian1D_one`, `Matrix.neumannLaplacian1D_two_mulVec_const`, `Matrix.not_posDef_neumannLaplacian1D_two`, `Matrix.neumannLaplacian1D_two_mulVec_alt`, `Matrix.neumannLaplacian1DEig_two_one`, `Matrix.neumannLaplacian1D_three_diag`, `Matrix.neumannLaplacian1D_three_eigenpairs`: concrete non-vacuity and sharpness witnesses on `Fin 1`, `Fin 2`, and `Fin 3`.

**Literature-linked results**

- *theorem, exact match* — Proves the incidence factorization L_N = D_N^T D_N, positive semidefiniteness, explicit Neumann-reflection stencil action, Z-matrix property, strict eigenvalue monotonicity, orthogonality of DCT-II, and exact orthogonal diagonalization of the 1D Neumann Laplacian. (8 declarations; Strang 1999)

**Sources**: [Plonka, Potts, Steidl & Tasche 2018](https://doi.org/10.1007/978-3-030-04306-3), *Numerical Fourier Analysis*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Strang 1999](https://doi.org/10.1137/s0036144598336745), *The Discrete Cosine Transform*


### Two-Dimensional Discrete Neumann Laplacian and Tensor DCT-II Diagonalization

`PaperLib.NumericalAnalysis.FiniteDifference.NeumannLaplacian2D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/NeumannLaplacian2D.lean) · 47 public theorems · 5 definitions · 678 lines

This module develops two-dimensional finite-difference Neumann operators on the rectangular grid `Fin N × Fin N` uniformly for all `N : ℕ`, built from Kronecker products of the one-dimensional path-graph forward-difference matrix `Matrix.neumannDiffMatrix N`, the 1D Neumann Laplacian `Matrix.neumannLaplacian1D N`, and the orthonormal DCT-II matrix `Matrix.dctTwoMatrix N`:

1. **2D Neumann forward-difference incidence matrices** (`N : ℕ`): `Matrix.neumannDiffX N = 1 ⊗ₖ D_N` on `Fin N × Fin (N - 1)` and `Matrix.neumannDiffY N = D_N ⊗ₖ 1` on `Fin (N - 1) × Fin N`, together with their entrywise formulas and stencil actions `(D_x *ᵥ u) (i, j) = u (i, j + 1) - u (i, j)` and `(D_y *ᵥ u) (i, j) = u (i + 1, j) - u (i, j)`.
2. **2D discrete Neumann Laplacian on `Fin N × Fin N`**: `Matrix.neumannLaplacian2D N = D_xᵀ * D_x + D_yᵀ * D_y`, its Kronecker-sum representation `1 ⊗ₖ L_N + L_N ⊗ₖ 1`, explicit diagonal entries (`0` for `N ≤ 1`, `2` at corners, `3` on boundary edges, `4` in the interior for `N ≥ 2`), off-diagonal entries (`-1` at Manhattan distance `1`, `0` otherwise), symmetry, positive semidefiniteness, Dirichlet energy identity, zero-sum conservation law, exact constant kernel, and positive definiteness and coercivity of the implicit shifts `1 + α • L_{2D}` and `1 + α • L_{2D} ^ 2` for `0 ≤ α`.
3. **Energy bound and 2D DCT-II spectral theory**: sharp discrete gradient bounds `∑ p, (D_x *ᵥ u) p ^ 2 ≤ 4 * ∑ q, u q ^ 2` and `∑ p, (D_y *ᵥ u) p ^ 2 ≤ 4 * ∑ q, u q ^ 2`, quadratic-form bound `u ⬝ᵥ (L_{2D} *ᵥ u) ≤ 8 * (u ⬝ᵥ u)`, 2D Neumann eigenvalues `Matrix.neumannLaplacian2DEig N k = λ_{k₁}(L_N) + λ_{k₂}(L_N) ∈ [0, 8)`, and exact orthogonal diagonalization `L_{2D} = C_{2D} * diagonal λ * C_{2D}ᵀ` via the 2D tensor DCT-II matrix `Matrix.dctTwoMatrix2D N = C_N ⊗ₖ C_N ∈ O(N²)`.
4. **Non-vacuity and sharpness witnesses** on `Fin 1 × Fin 1`, `Fin 2 × Fin 2`, and `Fin 3 × Fin 3`: degeneracy at `N = 1`, non-positive-definiteness of `L_{2D}` vs. positive definiteness of `1 + (1 / 4) • L_{2D} ^ 2` at `N = 2`, corner/edge/interior diagonal values `(2, 3, 4)` at `N = 3`, and explicit integer spectrum `{0, 1, 2, 3, 4, 6}` at `N = 3`.

**Main declarations**

- `Matrix.neumannDiffX`, `Matrix.neumannDiffX_def`, `Matrix.neumannDiffX_apply`, `Matrix.neumannDiffX_mulVec`, `Matrix.neumannDiffY`, `Matrix.neumannDiffY_def`, `Matrix.neumannDiffY_apply`, `Matrix.neumannDiffY_mulVec`.
- `Matrix.neumannLaplacian2D`, `Matrix.neumannLaplacian2D_def`, `Matrix.neumannLaplacian2D_eq_kroneckerSum`, `Matrix.neumannLaplacian2D_apply`, `Matrix.neumannLaplacian2D_diag_of_le_one`, `Matrix.neumannLaplacian2D_diag_corner`, `Matrix.neumannLaplacian2D_diag_edge`, `Matrix.neumannLaplacian2D_diag_interior`, `Matrix.neumannLaplacian2D_apply_eq_neg_one`, `Matrix.neumannLaplacian2D_apply_eq_zero`, `Matrix.isSymm_neumannLaplacian2D`, `Matrix.posSemidef_neumannLaplacian2D`, `Matrix.dotProduct_neumannLaplacian2D_mulVec`, `Matrix.sum_neumannLaplacian2D_mulVec`, `Matrix.neumannLaplacian2D_mulVec_const`, `Matrix.neumannLaplacian2D_mulVec_eq_zero_iff`, `Matrix.posDef_one_add_smul_neumannLaplacian2D`, `Matrix.posDef_one_add_smul_neumannLaplacian2D_sq`, `Matrix.dotProduct_one_add_smul_neumannLaplacian2D_ge`.
- `Matrix.sum_sq_neumannDiffX_mulVec_le`, `Matrix.sum_sq_neumannDiffY_mulVec_le`, `Matrix.dotProduct_neumannLaplacian2D_mulVec_le`, `Matrix.neumannLaplacian2DEig`, `Matrix.neumannLaplacian2DEig_def`, `Matrix.neumannLaplacian2DEig_zero`, `Matrix.neumannLaplacian2DEig_nonneg`, `Matrix.neumannLaplacian2DEig_lt_eight`, `Matrix.neumannLaplacian2DEig_pos`, `Matrix.neumannLaplacian2DEig_eq_zero_iff`, `Matrix.dctTwoMatrix2D`, `Matrix.dctTwoMatrix2D_def`, `Matrix.dctTwoMatrix2D_apply`, `Matrix.dctTwoMatrix2D_transpose_mul_self`, `Matrix.dctTwoMatrix2D_mul_transpose`, `Matrix.dctTwoMatrix2D_mem_orthogonalGroup`, `Matrix.isUnit_dctTwoMatrix2D`, `Matrix.dctTwoMatrix2D_inv`, `Matrix.neumannLaplacian2D_mul_dctTwoMatrix2D`, `Matrix.neumannLaplacian2D_eq_dctTwoMatrix2D_mul_diagonal`.
- `Matrix.neumannLaplacian2D_one_eq_zero`, `Matrix.not_posDef_neumannLaplacian2D_two`, `Matrix.posDef_one_add_quarter_neumannLaplacian2D_sq_two`, `Matrix.neumannLaplacian2D_three_diag`, `Matrix.neumannLaplacian2DEig_three_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves Kronecker-sum assembly, symmetry, positive semidefiniteness, zero row sums, positive definiteness of 1 + s L and 1 + s L^2, 2D DCT-II orthogonality, and exact spectral diagonalization. (7 declarations; Strang 1999)

**Sources**: [Plonka, Potts, Steidl & Tasche 2018](https://doi.org/10.1007/978-3-030-04306-3), *Numerical Fourier Analysis*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Strang 1999](https://doi.org/10.1137/s0036144598336745), *The Discrete Cosine Transform*


### Two-Dimensional Cell-Centered Staggered Neumann Laplacian: Operators, IBP, and M-Matrices

`PaperLib.NumericalAnalysis.FiniteDifference.NeumannLaplacian2D.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/NeumannLaplacian2D/Basic.lean) · 118 public theorems · 17 definitions · 1,208 lines

Two-dimensional cell-centered staggered finite-difference calculus on uniform Cartesian grids with homogeneous Neumann boundary conditions:

1. **Staggered 2D cell-centered Neumann grid and operators**: `neumannCellCoord`, `neumannEdgeCoord`, `staggeredGradX`, `staggeredGradY`, `staggeredDiv`, `neumannLaplacian2DApply`, `neumannLaplacian2DMatrix`, Kronecker-sum matrix equivalence, symmetry, zero row sums, diagonal bounds `[-4 / h^2, 0]`, and nonnegative off-diagonals.
2. **Discrete inner products, norms, and summation by parts**: `cellInner`, `edgeAvgX`, `edgeAvgY`, `edgeInnerX`, `edgeInnerY`, `gradInner`, `cellNormSq`, `gradNormSq`, `discreteH1NormSq`, `gridLinftyNorm`, $L^2_h$-stability of cell-to-edge averaging, Cauchy–Schwarz and area bounds, and discrete integration by parts (`cellInner_neg_neumannLaplacian2DApply_eq_gradInner`, `cellInner_neumannLaplacian2DApply_sub_eq`, `cellInner_neumannLaplacian2DApply_self_sub_eq`).
3. **Diagonally dominant M-matrix $\ell^\infty$ coercivity and discrete Grönwall inequalities**: `linfty_norm_le_of_sub_diagDom`, `isUnit_sub_of_diagDom`, `neumannLaplacian2DMatrix_diagDom`, `linfty_norm_le_of_sub_neumannLaplacian2DMatrix`, `isUnit_sub_neumannLaplacian2DMatrix`, `discrete_gronwall_sum_le`, `discrete_gronwall_const_sum_le`, `discrete_gronwall_step_le`, `discrete_gronwall_const_step_le`.
4. **Non-vacuity and sharpness witnesses** for the `2 × 2` staggered grid, discrete IBP, and diagonally dominant M-matrices.

**Public declarations** (extracted from source; the module docstring lists none)

`neumannCellCoord`, `neumannCellCoord_def`, `neumannCellCoord_apply`, `neumannEdgeCoord`, `neumannEdgeCoord_def`, `neumannEdgeCoord_apply`, `neumannCellCoord_mem_Ioo`, `staggeredGradX`, `staggeredGradX_def`, `staggeredGradX_apply`, `staggeredGradX_add`, `staggeredGradX_sub`, `staggeredGradX_smul`, `staggeredGradX_const`, `staggeredGradY`, `staggeredGradY_def`, `staggeredGradY_apply`, `staggeredGradY_add`, `staggeredGradY_sub`, `staggeredGradY_smul`, `staggeredGradY_const`, `staggeredDiv`, `staggeredDiv_def`, `staggeredDiv_apply`, `staggeredDiv_add`, `staggeredDiv_sub`, `staggeredDiv_smul`, `staggeredDiv_const`, `neumannLaplacian2DApply`, `neumannLaplacian2DApply_def`, `neumannLaplacian2DApply_apply`, `neumannLaplacian2DApply_add`, `neumannLaplacian2DApply_sub`, `neumannLaplacian2DApply_smul`, `neumannLaplacian2DApply_const`, `neumannLaplacian2DMatrix`, `neumannLaplacian2DMatrix_def`, `neumannLaplacian2DMatrix_apply`, `neumannLaplacian2DMatrix_mulVec_eq`, `neumannLaplacian2DMatrix_isSymm` …

**Literature-linked results**

- *theorem, close match* — Proves discrete integration by parts, symmetry and zero row sums of the 2D staggered Neumann Laplacian, diagonal-dominance M-matrix invertibility and L-infinity bounds, and discrete Gronwall inequalities. (10 declarations; Varga 2000)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Quarteroni & Valli 1994](https://doi.org/10.1007/978-3-540-85268-1), *Numerical Approximation of Partial Differential Equations*; [Perot & Subramanian 2007](https://doi.org/10.1016/j.jcp.2006.12.022), *Discrete calculus methods for diffusion*; [Varga 2000](https://doi.org/10.1007/978-3-642-05156-2), *Matrix Iterative Analysis*


### Two-Dimensional Cell-Centered Staggered Neumann Laplacian: Truncation Consistency

`PaperLib.NumericalAnalysis.FiniteDifference.NeumannLaplacian2D.Consistency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/NeumannLaplacian2D/Consistency.lean) · 5 public theorems · 2 definitions · 838 lines

Second-order $\mathcal{O}(h^2)$ truncation consistency and uniform $C^2$ stencil bounds for the 2D cell-centered staggered Neumann Laplacian `NumericalAnalysis.neumannLaplacian2DApply` on `[0, LΩ]^2`:

1. **Even reflection across homogeneous Neumann boundaries**: `evenReflectZero` and `evenReflectDouble`, preserving $C^4$ regularity across `x = 0` and `x = L` when first and third normal derivatives vanish.
2. **Second-order Neumann consistency**: `neumannLaplacian2DApply_consistency` and `neumannLaplacian2DApply_consistency_within`, proving uniform truncation error `(M₄ / 6) * h^2` up to boundary cells.
3. **Uniform $C^2$ stencil bound**: `neumannLaplacian2DApply_abs_le_of_contDiffOn_two` and `gridLinftyNorm_neumannLaplacian2DApply_le`, proving `‖Δ_h U‖_∞ ≤ 2 * (Mx₂ + My₂)` for $C^2$ functions satisfying homogeneous Neumann boundary conditions.
4. **Cosine Neumann mode consistency witness**: `neumannLaplacian2DApply_consistency_cos_witness` on `u(x, y) = cos(π x) * cos(π y)`.

**Public declarations** (extracted from source; the module docstring lists none)

`neumannLaplacian2DApply_consistency`, `neumannLaplacian2DApply_consistency_within`, `neumannLaplacian2DApply_abs_le_of_contDiffOn_two`, `gridLinftyNorm_neumannLaplacian2DApply_le`, `neumannLaplacian2DApply_consistency_cos_witness`

**Literature-linked results**

- *theorem, exact match* — Proves global and within-domain O(h^2) truncation consistency and uniform C^2 stencil bounds for the 2D cell-centered staggered Neumann Laplacian on [0, L]^2. (5 declarations; LeVeque 2007)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Morton & Mayers 2005](https://doi.org/10.1017/cbo9780511812248), *Numerical Solution of Partial Differential Equations*


### Non-Uniform Forward Finite-Difference Approximations

`PaperLib.NumericalAnalysis.FiniteDifference.NonuniformForward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/NonuniformForward.lean) · 10 public theorems · 2 definitions · 268 lines

First-order and second-order forward finite-difference derivative approximations on arbitrary (possibly non-uniform) grids, algebraic denominator factorization, polynomial exactness on affine and quadratic functions, specialization to uniform step sizes, and quantitative Taylor truncation error bounds.

**Main declarations**

- `NumericalAnalysis.fwdDiff1`: first-order forward finite difference `(t₁ - t₀)⁻¹ • (x t₁ - x t₀)`.
- `NumericalAnalysis.fwdDiff2`: second-order three-point forward finite difference on nodes `(t₀, t₁, t₂)`.
- `NumericalAnalysis.fwdDiff2_denom_eq`: algebraic factorization of the three-point denominator as `(t₁ - t₀) * (t₂ - t₁) * (t₂ - t₀)`.
- `NumericalAnalysis.fwdDiff1_affine`: exactness of `fwdDiff1` on affine curves.
- `NumericalAnalysis.fwdDiff2_quadratic`: exactness of `fwdDiff2` on quadratic curves.
- `NumericalAnalysis.fwdDiff2_uniform`: reduction of `fwdDiff2` on uniform nodes `t₀, t₀ + h, t₀ + 2h` to `(-(x (t₀ + 2h)) + 4 • x (t₀ + h) - 3 • x t₀) / (2h)`.
- `NumericalAnalysis.abs_fwdDiff1_sub_deriv_le`: `O(|t₁ - t₀|)` truncation bound for `C²` functions.
- `NumericalAnalysis.abs_fwdDiff2_sub_deriv_le`: `O(|t₁ - t₀| * |t₂ - t₀|)` truncation bound for `C³` functions.

**Literature-linked results**

- *theorem, exact match* — Proves affine and quadratic exactness, uniform-grid reduction to the standard 3-point stencil, and quantitative Taylor truncation error bounds. (6 declarations; Fornberg 1988)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Süli & Mayers 2003](https://doi.org/10.1017/cbo9780511801181), *An Introduction to Numerical Analysis*; [Fornberg 1988](https://doi.org/10.1090/s0025-5718-1988-0935077-0), *Generation of Finite Difference Formulas on Arbitrarily Spaced Grids*


### Non-Uniform Three-Point Finite-Difference Approximations

`PaperLib.NumericalAnalysis.FiniteDifference.NonuniformThreePoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/NonuniformThreePoint.lean) · 13 public theorems · 2 definitions · 349 lines

Three-point finite-difference approximations `NumericalAnalysis.FiniteDifference.nonUniformFD1` and `NumericalAnalysis.FiniteDifference.nonUniformFD2` for the first and second derivatives of a real-valued function $f : \mathbb{R} \to \mathbb{R}$ at $x_0$ on an arbitrary non-uniform stencil $(x_0 - h_-, x_0, x_0 + h_+)$, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, and `Quot.sound`):

1. **Stencil definitions and uniform-grid specialization**: `nonUniformFD1` and `nonUniformFD2`, definitional expansions `nonUniformFD1_def` and `nonUniformFD2_def`, and uniform-grid reductions `nonUniformFD1_uniform` and `nonUniformFD2_uniform` to centered differences.
2. **Polynomial exactness and cubic truncation residuals**: exactness `nonUniformFD1_quadratic` and `nonUniformFD2_quadratic` on arbitrary quadratics $a x^2 + b x + c$, exact cubic truncation identities `nonUniformFD1_cube` ($h_- h_+$) and `nonUniformFD2_cube` ($2(h_+ - h_-)$), and `nonUniformFD2_cube_sub_deriv2` on $x^3$.
3. **Quantitative Taylor convergence bounds and cubic sharpness witnesses**: second-order bound `nonUniformFD1_error_le` (`(M / 6) * (hMinus * hPlus)`) and first-order bound `nonUniformFD2_error_le` (`(M / 3) * max hMinus hPlus`) for $C^3$ functions with $|f'''| \le M$, together with explicit cubic sharpness and non-vacuity witnesses `nonUniformFD1_cubic_sharp_witness` and `nonUniformFD2_cubic_sharp_witness`.

**Main definitions**

- `NumericalAnalysis.FiniteDifference.nonUniformFD1`: non-uniform three-point finite-difference approximation of `deriv f x₀` on `(x₀ - hMinus, x₀, x₀ + hPlus)`.
- `NumericalAnalysis.FiniteDifference.nonUniformFD2`: non-uniform three-point finite-difference approximation of `deriv (deriv f) x₀` on `(x₀ - hMinus, x₀, x₀ + hPlus)`.

**Main results**

- `NumericalAnalysis.FiniteDifference.nonUniformFD1_def`, `NumericalAnalysis.FiniteDifference.nonUniformFD2_def`: definitional formulas for the stencil operators.
- `NumericalAnalysis.FiniteDifference.nonUniformFD1_uniform`, `NumericalAnalysis.FiniteDifference.nonUniformFD2_uniform`: specialization to centered uniform-grid difference quotients when `hMinus = hPlus = h ≠ 0`.
- `NumericalAnalysis.FiniteDifference.nonUniformFD1_quadratic`, `NumericalAnalysis.FiniteDifference.nonUniformFD2_quadratic`: exact reproduction of first and second derivatives on quadratic polynomials.
- `NumericalAnalysis.FiniteDifference.nonUniformFD1_cube`, `NumericalAnalysis.FiniteDifference.nonUniformFD2_cube`, `NumericalAnalysis.FiniteDifference.nonUniformFD2_cube_sub_deriv2`: exact cubic truncation identities isolating leading $O(h_- h_+)$ and $O(h_+ - h_-)$ error terms.
- `NumericalAnalysis.FiniteDifference.nonUniformFD1_error_le`, `NumericalAnalysis.FiniteDifference.nonUniformFD2_error_le`: quantitative Taylor truncation bounds for $C^3$ functions on `[x₀ - hMinus, x₀ + hPlus]`.
- `NumericalAnalysis.FiniteDifference.nonUniformFD1_cubic_sharp_witness`, `NumericalAnalysis.FiniteDifference.nonUniformFD2_cubic_sharp_witness`: explicit cubic non-vacuity and sharpness witnesses.

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; Isaacson & Keller 1994, *Analysis of Numerical Methods*


### Centered and One-Sided Second-Order Finite-Difference Operators

`PaperLib.NumericalAnalysis.FiniteDifference.OneSidedDifference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/OneSidedDifference.lean) · 99 public theorems · 6 definitions · 1,490 lines

This module develops the algebraic and analytic theory of one-dimensional and directional second-order finite-difference approximations to first derivatives:

1. **1D finite-difference operators and algebraic identities**: `centeredFirstDiff`, `forwardSecondOrderDiff`, and `backwardSecondOrderDiff` on arbitrary real vector spaces, with complete `_def`, `_apply`, `_const`, `_zero_step`, `_add`, `_sub`, `_smul`, `_fun_neg`, `_neg`, `_shift`, and stencil-congruence `_congr` APIs, plus the step-reflection identity `backwardSecondOrderDiff_eq_forwardSecondOrderDiff_neg`.
2. **Exactness on affine and quadratic polynomials**: exact derivative recovery for `h ≠ 0` on vector-valued and scalar affine and quadratic functions.
3. **Localized `C³` and `C²` Taylor error bounds and `IsBigO` rates**: sharp Peano integral remainder bounds on Banach spaces `[CompleteSpace E]`, giving `(M₃ / 6) * h ^ 2` for `centeredFirstDiff`, `(M₃ / 3) * s ^ 2` for `forwardSecondOrderDiff` and `backwardSecondOrderDiff` (both `derivWithin` and `deriv`), `C²` bounds `M₂ * (h / 2 + d)` for shifted centered differences, and asymptotic `=O[𝓝[>] 0]` rates.
4. **Directional Euclidean specializations**: `dirCenteredFirstDiff`, `dirForwardSecondOrderDiff`, and `dirBackwardSecondOrderDiff` on `EuclideanSpace ℝ (Fin d)`, gradient identification, and `C³` error bounds along coordinate segments.
5. **Non-vacuity and sharpness witnesses**: exact attainment of `(6 / 3) * h ^ 2` on `t ↦ t ^ 3`, quadratic exactness at `t = 2`, and `h = 0` totalized degeneracy.

**Main declarations**

- `NumericalAnalysis.centeredFirstDiff`, `NumericalAnalysis.forwardSecondOrderDiff`, `NumericalAnalysis.backwardSecondOrderDiff`, `NumericalAnalysis.backwardSecondOrderDiff_eq_forwardSecondOrderDiff_neg`.
- `NumericalAnalysis.centeredFirstDiff_affine`, `NumericalAnalysis.forwardSecondOrderDiff_affine`, `NumericalAnalysis.backwardSecondOrderDiff_affine`, `NumericalAnalysis.centeredFirstDiff_quadratic`, `NumericalAnalysis.forwardSecondOrderDiff_quadratic`, `NumericalAnalysis.backwardSecondOrderDiff_quadratic`.
- `NumericalAnalysis.norm_centeredFirstDiff_sub_deriv_le`, `NumericalAnalysis.norm_forwardSecondOrderDiff_sub_derivWithin_le`, `NumericalAnalysis.norm_forwardSecondOrderDiff_sub_deriv_le`, `NumericalAnalysis.norm_backwardSecondOrderDiff_sub_derivWithin_le`, `NumericalAnalysis.norm_backwardSecondOrderDiff_sub_deriv_le`, `NumericalAnalysis.norm_centeredFirstDiff_sub_deriv_le_of_contDiffOn_two`, `NumericalAnalysis.norm_shiftedCenteredFirstDiff_sub_derivWithin_le`, `NumericalAnalysis.norm_shiftedCenteredFirstDiff_sub_deriv_le`.
- `NumericalAnalysis.centeredFirstDiff_sub_deriv_isBigO`, `NumericalAnalysis.forwardSecondOrderDiff_sub_deriv_isBigO`, `NumericalAnalysis.backwardSecondOrderDiff_sub_deriv_isBigO`, `NumericalAnalysis.shiftedCenteredFirstDiff_sub_deriv_isBigO`.
- `NumericalAnalysis.dirCenteredFirstDiff`, `NumericalAnalysis.dirForwardSecondOrderDiff`, `NumericalAnalysis.dirBackwardSecondOrderDiff`, `NumericalAnalysis.deriv_line_eq_gradient_coord`, `NumericalAnalysis.abs_dirCenteredFirstDiff_sub_gradient_le`, `NumericalAnalysis.abs_dirForwardSecondOrderDiff_sub_gradient_le`, `NumericalAnalysis.abs_dirBackwardSecondOrderDiff_sub_gradient_le`.
- `NumericalAnalysis.forwardSecondOrderDiff_cube_zero`, `NumericalAnalysis.forwardSecondOrderDiff_quadratic_exact_witness`, `NumericalAnalysis.forwardSecondOrderDiff_zero_step_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves quadratic polynomial exactness, sharp localized C^3 Taylor/Peano bounds, and O(h^2) convergence rates for 1D and directional centered and one-sided second-order difference operators. (11 declarations; LeVeque 2007)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Fornberg 1996](https://doi.org/10.1017/cbo9780511626357), *A Practical Guide to Pseudospectral Methods*


### Flux-Form Advection-Diffusion Operator and Outer Multiscale Expansion

`PaperLib.NumericalAnalysis.FiniteDifference.OuterMultiscale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/OuterMultiscale.lean) · 17 public theorems · 2 definitions · 462 lines

This module develops the flux-form discrete advection-diffusion difference operator `fluxAdvDiffOp` and the two-scale outer asymptotic expansion `outerMultiscaleAnsatz` on `ℝ`:

1. **Flux-form discrete advection-diffusion operator (`fluxAdvDiffOp`)**: defines `ε⁻¹ * (kPlus (s - ε) * uPrev (s - ε) - kPlus s * uCurr s) +` `ε⁻¹ * (kMinus (s + ε) * uNext (s + ε) - kMinus s * uCurr s) - beta s * uCurr s` together with its `@[simp, grind =]` zero-step, linearity, and constant-coefficient API.
2. **Two-scale outer asymptotic ansatz (`outerMultiscaleAnsatz`)**: defines `ε * u y + ε ^ 2 * u₁ m y` with its `@[simp, grind =]` linearity API.
3. **Outer multiscale remainder estimates and linear-rate witness**: proves `fluxAdvDiffOp_outer_remainder_le` (`O(ε²)` unscaled remainder) and `inv_mul_fluxAdvDiffOp_outer_remainder_le` (`O(ε)` rescaled remainder), isolating the leading-order short-scale difference stencil, the macroscale conservative advection derivative `∂_s((kMinus - kPlus) * u)`, and the linear sink `-beta * u`, together with the non-vacuous quadratic-profile linear-rate witness `outerMultiscale_linearRates_witness`.

**Main declarations**

- `NumericalAnalysis.fluxAdvDiffOp`, `NumericalAnalysis.fluxAdvDiffOp_def`, `NumericalAnalysis.fluxAdvDiffOp_zero_step`, `NumericalAnalysis.fluxAdvDiffOp_zero`, `NumericalAnalysis.fluxAdvDiffOp_neg`, `NumericalAnalysis.fluxAdvDiffOp_add`, `NumericalAnalysis.fluxAdvDiffOp_sub`, `NumericalAnalysis.fluxAdvDiffOp_const_mul`, `NumericalAnalysis.fluxAdvDiffOp_const_coeff`.
- `NumericalAnalysis.outerMultiscaleAnsatz`, `NumericalAnalysis.outerMultiscaleAnsatz_def`, `NumericalAnalysis.outerMultiscaleAnsatz_zero_step`, `NumericalAnalysis.outerMultiscaleAnsatz_zero`, `NumericalAnalysis.outerMultiscaleAnsatz_neg`, `NumericalAnalysis.outerMultiscaleAnsatz_add`, `NumericalAnalysis.outerMultiscaleAnsatz_const_mul`.
- `NumericalAnalysis.fluxAdvDiffOp_outer_remainder_le`, `NumericalAnalysis.inv_mul_fluxAdvDiffOp_outer_remainder_le`, `NumericalAnalysis.outerMultiscale_linearRates_witness`.

**Literature-linked results**

- *theorem, close match* — Proves O(eps^2) unscaled and O(eps) scaled outer asymptotic remainder bounds for the flux-form discrete advection-diffusion operator. (4 declarations; Holmes 2012)

**Sources**: [Holmes 2012](https://doi.org/10.1007/978-1-4614-5477-9), *Introduction to Perturbation Methods*; [Bender & Orszag 1999](https://doi.org/10.1007/978-1-4757-3069-2), *Advanced Mathematical Methods for Scientists and Engineers I*


### Periodic Cyclic Shift and Three-Point Advection-Diffusion Difference Operators

`PaperLib.NumericalAnalysis.FiniteDifference.PeriodicAdvection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/PeriodicAdvection.lean) · 46 public theorems · 6 definitions · 691 lines

This module develops periodic and unrestricted two-sided three-point advection-diffusion difference operators:

1. **Periodic cyclic shift and three-point operator on `EuclideanSpace K (Fin p)`**: for `[RCLike K]` and `[NeZero p]`, defines constant vectors (`periodicConst`), the isometric cyclic shift equivalence (`periodicShiftIsometry`) and continuous linear operator (`periodicShift`), the three-point periodic operator (`periodicAdvDiffOp`), and its Hilbert-space adjoint (`adjoint_periodicAdvDiffOp`). Establishes the periodic Fredholm alternative: when `kPlus ≠ 0`, `kMinus ≠ 0`, and `(star kMinus / star kPlus) ^ p ≠ 1`, the adjoint kernel is spanned by `periodicConst K p 1` (`mem_ker_adjoint_periodicAdvDiffOp_iff_const`, `ker_adjoint_periodicAdvDiffOp_eq_span`), `LinearMap.range (periodicAdvDiffOp kPlus kMinus)` equals the orthogonal complement of the adjoint kernel (`mem_range_periodicAdvDiffOp_iff_inner`), and `periodicConst K p h` lies in the range if and only if `h = 0` (`periodicConst_mem_range_periodicAdvDiffOp_iff`, `periodicConst_mem_range_periodicAdvDiffOp_real_iff`).
2. **Unrestricted integer-sequence difference operators (`ℤ → F`)**: over any commutative ring `[CommRing F]`, defines the primal and formal adjoint three-point operators (`seqAdvDiffOp`, `seqAdvDiffAdjoint`) and their linearity API; over any field `[Field F]`, characterizes their kernels via geometric progressions (`seqAdvDiffOp_eq_zero_iff_zpow`, `seqAdvDiffAdjoint_eq_zero_iff_zpow`), proves non-vanishing of `seqAdvDiffAdjoint` on the primal geometric mode when `kPlus + kMinus ≠ 0` (`seqAdvDiffAdjoint_zpow_ne_zero`), characterizes the equal-rate and degenerate kernels (`seqAdvDiffOp_same_eq_zero_iff_affine`, `seqAdvDiffOp_zero_left_eq_zero_iff`, `seqAdvDiffAdjoint_zero_right_eq_zero_iff`), and deduces Liouville boundedness elimination over `ℝ` (`eq_const_of_seqAdvDiffOp_eq_zero_of_bdd`, `eq_const_of_seqAdvDiffOp_same_eq_zero_of_bdd`).
3. **Benchmark witnesses**: concrete real realizations on `EuclideanSpace ℝ (Fin 3)` and `ℤ → ℝ` (`periodicAdvDiffOp_witness_real`, `seqAdvDiffOp_witness_real`), plus sharpness counterexamples for the zero-rate and zero-sum hypotheses.

**Main declarations**

- `NumericalAnalysis.periodicConst`, `NumericalAnalysis.periodicShiftIsometry`, `NumericalAnalysis.periodicShift`, `NumericalAnalysis.adjoint_periodicShift`, `NumericalAnalysis.periodicAdvDiffOp`, `NumericalAnalysis.adjoint_periodicAdvDiffOp`, `NumericalAnalysis.mem_ker_adjoint_periodicAdvDiffOp_iff_const`, `NumericalAnalysis.ker_adjoint_periodicAdvDiffOp_eq_span`, `NumericalAnalysis.mem_range_periodicAdvDiffOp_iff_inner`, `NumericalAnalysis.mem_range_periodicAdvDiffOp_iff_sum_eq_zero`, `NumericalAnalysis.periodicConst_mem_range_periodicAdvDiffOp_iff`, `NumericalAnalysis.periodicConst_mem_range_periodicAdvDiffOp_real_iff`.
- `NumericalAnalysis.seqAdvDiffOp`, `NumericalAnalysis.seqAdvDiffAdjoint`, `NumericalAnalysis.seqAdvDiffOp_eq_zero_iff_zpow`, `NumericalAnalysis.seqAdvDiffAdjoint_eq_zero_iff_zpow`, `NumericalAnalysis.seqAdvDiffAdjoint_zpow_ne_zero`, `NumericalAnalysis.seqAdvDiffOp_same_eq_zero_iff_affine`, `NumericalAnalysis.eq_const_of_seqAdvDiffOp_eq_zero_of_bdd`, `NumericalAnalysis.eq_const_of_seqAdvDiffOp_same_eq_zero_of_bdd`.
- `NumericalAnalysis.periodicAdvDiffOp_witness_real`, `NumericalAnalysis.seqAdvDiffOp_witness_real`.

**Literature-linked results**

- *theorem, close match* — Proves Hilbert-space adjoint formulas, periodic Fredholm alternative solvability condition, geometric-sequence kernel characterization on Z, and Liouville constancy for bounded solutions. (8 declarations; Strikwerda 2004)

**Sources**: [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Strikwerda 2004](https://doi.org/10.1137/1.9780898717938), *Finite Difference Schemes and Partial Differential Equations*


### Multidimensional Periodic Finite-Difference Grid Operators

`PaperLib.NumericalAnalysis.FiniteDifference.PeriodicGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/PeriodicGrid.lean) · 100 public theorems · 9 definitions · 1,114 lines

Multidimensional periodic finite-difference operators on `(Fin d → ZMod M) → ℝ` (`[NeZero M]`) embedded in `EuclideanSpace ℝ (Fin d)` with step `h`, proved unconditionally under standard Lean axioms: grid coordinates and periodic sampling, discrete `L²`/`L∞` norms, summation by parts, Backward Euler and Crank–Nicolson energy laws, 1D/2D matrix bridges, discrete maximum principle, unique solvability of `shiftedGridLaplacianLM`, quantitative `O(h²)` Taylor consistency against `Laplacian.laplacian`, and `ZMod 2`/`ZMod 3` sharpness witnesses.

**Main definitions**

- `NumericalAnalysis.PeriodicGrid.gridPoint`, `NumericalAnalysis.PeriodicGrid.sampleGrid`: Euclidean grid coordinates and nodal sampling on `(Fin d → ZMod M) → ℝ`.
- `NumericalAnalysis.PeriodicGrid.gridInner`, `NumericalAnalysis.PeriodicGrid.gridL2Norm`, `NumericalAnalysis.PeriodicGrid.gridSupNorm`: volume-weighted discrete `L²` inner product, `L²` norm, and `L∞` supremum norm.
- `NumericalAnalysis.PeriodicGrid.gridFwdDiff`, `NumericalAnalysis.PeriodicGrid.gridBwdDiff`, `NumericalAnalysis.PeriodicGrid.gridLaplacian`: directional forward/backward finite differences and the centered `2d`-point periodic discrete Laplacian.
- `NumericalAnalysis.PeriodicGrid.shiftedGridLaplacianLM`: spatially weighted implicit periodic elliptic linear map `u ↦ fun i ↦ a i * u i - c i * gridLaplacian h u i`.

**Main results**

- `NumericalAnalysis.PeriodicGrid.sampleGrid_add_single`, `NumericalAnalysis.PeriodicGrid.sampleGrid_sub_single`: forward and backward `L`-periodic sampling shift identities along axis `r`.
- `NumericalAnalysis.PeriodicGrid.abs_gridInner_le`, `NumericalAnalysis.PeriodicGrid.gridL2Norm_add_le`, `NumericalAnalysis.PeriodicGrid.gridL2Norm_smul`, `NumericalAnalysis.PeriodicGrid.gridL2Norm_le_mul_gridSupNorm`, `NumericalAnalysis.PeriodicGrid.gridInner_weighted_nonneg`, `NumericalAnalysis.PeriodicGrid.gridInner_weighted_le`, `NumericalAnalysis.PeriodicGrid.gridSupNorm_le_iff`: discrete Cauchy–Schwarz, `L²`/`L∞` norm inequalities, and weighted pairing bounds.
- `NumericalAnalysis.PeriodicGrid.gridLaplacian_eq_sum_bwd_fwd`, `NumericalAnalysis.PeriodicGrid.sum_gridLaplacian`, `NumericalAnalysis.PeriodicGrid.gridInner_gridLaplacian_eq`, `NumericalAnalysis.PeriodicGrid.gridInner_gridLaplacian_comm`, `NumericalAnalysis.PeriodicGrid.gridInner_gridLaplacian_self_nonpos`, `NumericalAnalysis.PeriodicGrid.backwardEuler_gridLaplacian_energy_le`, `NumericalAnalysis.PeriodicGrid.crankNicolson_gridLaplacian_energy_eq`, `NumericalAnalysis.PeriodicGrid.gridLaplacian_one_eq_neg_periodicLaplacian_mulVec`, `NumericalAnalysis.PeriodicGrid.gridLaplacian_two_eq_neg_periodicLaplacian2D_mulVec`: factorization, conservation, summation by parts, energy laws, and 1D/2D matrix bridges.
- `NumericalAnalysis.PeriodicGrid.exists_isMax_grid`, `NumericalAnalysis.PeriodicGrid.exists_isMin_grid`, `NumericalAnalysis.PeriodicGrid.gridLaplacian_le_zero_of_isMax`, `NumericalAnalysis.PeriodicGrid.zero_le_gridLaplacian_of_isMin`, `NumericalAnalysis.PeriodicGrid.neighbor_bound_le_gridLaplacian`, `NumericalAnalysis.PeriodicGrid.gridLaplacian_le_neighbor_bound`, `NumericalAnalysis.PeriodicGrid.shiftedGridLaplacianLM_injective`, `NumericalAnalysis.PeriodicGrid.existsUnique_shiftedGridLaplacian`: discrete maximum principles, two-sided neighbor bounds, and unique solvability.
- `NumericalAnalysis.PeriodicGrid.abs_centeredSecondDiff_sub_iteratedDeriv_two_le`, `NumericalAnalysis.PeriodicGrid.abs_gridLaplacian_sampleGrid_sub_laplacian_le`: quantitative `O(h²)` Taylor consistency against `Laplacian.laplacian`.

**Literature-linked results**

- *theorem, close match* — Proves periodic summation by parts, negative semidefiniteness, Backward Euler energy decay, Crank-Nicolson energy balance, discrete maximum principle, unique solvability of shifted Laplacians, and O(h^2) consistency. (7 declarations; Crank & Nicolson 1947)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Morton & Mayers 2005](https://doi.org/10.1017/cbo9780511812248), *Numerical Solution of Partial Differential Equations*; [Crank & Nicolson 1947](https://doi.org/10.1017/s0305004100023197), *A practical method for numerical evaluation of solutions of partial differential equations of the heat-conduction type*


### Periodic Cartesian Finite-Difference Operators and Summation-by-Parts Identities

`PaperLib.NumericalAnalysis.FiniteDifference.PeriodicGridExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/PeriodicGridExt.lean) · 77 public theorems · 20 definitions · 969 lines

This module develops multi-dimensional periodic finite-difference operators on the uniform discrete torus `(Fin d → ZMod N)` with step size `Δx > 0`, together with the canonical discrete $L^2_\Delta$ inner products, $L^\infty_\Delta$ norms, summation-by-parts (SBP) identities, and discrete inverse estimates:

1. **Grid geometry and operators (`PeriodicDiffGrid`)**: Unit coordinate shifts `gridShiftIdx`, forward/backward directional difference operators `diffFwd`, `diffBwd`, discrete forward/backward gradients `gradFwd`, `gradBwd`, discrete backward divergence `divBwd`, and five-point / $(2d+1)$-point scalar and vector discrete Laplacians `laplacian` and `vecLaplacian`.
2. **Discrete inner products and norms**: Weighted discrete $L^2_\Delta$ scalar and Euclidean-vector inner products `discreteInner`, `discreteVecInner`, squared norms `discreteNormSq`, `discreteVecNormSq`, `discreteGradNormSq`, `discreteVecGradNormSq`, and discrete $L^\infty_\Delta$ norm `discreteLinftyNorm`.
3. **Summation-by-parts and inverse estimates**: Exact adjointness `discreteInner_gradFwd_eq_neg_divBwd`, Laplacian energy identities `discreteInner_laplacian_self` and `discreteVecInner_laplacian_self`, divergence-gradient Cauchy-Schwarz bound `discreteNormSq_divBwd_le` (factor `d`, as well as the sharp factor-`1` periodic bound), and discrete inverse estimates `discreteNormSq_laplacian_le` and `discreteVecNormSq_laplacian_le` with constant $C_d = 4d$.
4. **Matrix representations and definiteness**: The periodic discrete Laplacian matrix `laplacianMatrix` on `(Fin d → ZMod N)`, symmetry, negative semidefiniteness `posSemidef_neg_laplacianMatrix`, and positive definiteness of shifted implicit operators `posDef_one_sub_smul_laplacianMatrix`.
5. **Non-vacuity and sharpness witnesses** on $d = 1, 2$ and $N = 2$.

**Main declarations**

- `NumericalAnalysis.PeriodicDiffGrid`, `NumericalAnalysis.gridShiftIdx`, `NumericalAnalysis.diffFwd`, `NumericalAnalysis.diffBwd`, `NumericalAnalysis.gradFwd`, `NumericalAnalysis.gradBwd`, `NumericalAnalysis.divBwd`, `NumericalAnalysis.laplacian`, `NumericalAnalysis.vecLaplacian`.
- `NumericalAnalysis.discreteInner`, `NumericalAnalysis.discreteVecInner`, `NumericalAnalysis.discreteNormSq`, `NumericalAnalysis.discreteVecNormSq`, `NumericalAnalysis.discreteGradNormSq`, `NumericalAnalysis.discreteVecGradNormSq`, `NumericalAnalysis.discreteLinftyNorm`.
- `NumericalAnalysis.discreteInner_gradFwd_eq_neg_divBwd`, `NumericalAnalysis.discreteInner_divBwd_eq_neg_gradFwd`, `NumericalAnalysis.discreteInner_laplacian_self`, `NumericalAnalysis.discreteVecInner_laplacian_self`, `NumericalAnalysis.discreteNormSq_divBwd_le`, `NumericalAnalysis.discreteNormSq_divBwd_le_sharp`, `NumericalAnalysis.discreteNormSq_laplacian_le`, `NumericalAnalysis.discreteVecNormSq_laplacian_le`.
- `NumericalAnalysis.laplacianMatrix`, `NumericalAnalysis.laplacianMatrix_isSymm`, `NumericalAnalysis.posSemidef_neg_laplacianMatrix`, `NumericalAnalysis.posDef_one_sub_smul_laplacianMatrix`.

**Literature-linked results**

- *theorem, close match* — Proves exact multidimensional periodic summation-by-parts adjointness between forward gradient and backward divergence, sharp discrete inverse estimates for divergence and Laplacian, and positive definiteness of implicit shifts. (10 declarations; Mattsson & Nordström 2004)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Quarteroni & Valli 1994](https://doi.org/10.1007/978-3-540-85268-1), *Numerical Approximation of Partial Differential Equations*; [Mattsson & Nordström 2004](https://doi.org/10.1016/j.jcp.2004.03.001), *Summation by parts operators for finite difference approximations of second derivatives*


### Periodic Discrete Laplacians, Finite-Volume Dirichlet Operators, and Cyclic Spectral Theory

`PaperLib.NumericalAnalysis.FiniteDifference.PeriodicLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/PeriodicLaplacian.lean) · 59 public theorems · 7 definitions · 900 lines

This module develops two canonical one-dimensional discrete Laplacian operators:

1. **Periodic gradient, Laplacian, and zero-mean projection on `ZMod N`**: `Matrix.periodicDiffMatrix N` ($(D_N x)_i = x_{i+1} - x_i$), the symmetric positive semidefinite `Matrix.periodicLaplacian N = (periodicDiffMatrix N)ᵀ * periodicDiffMatrix N` ($(L_N x)_i = 2 x_i - x_{i+1} - x_{i-1}$), conservation, exact constant kernel, zero-mean coercivity, and the orthogonal projection `Matrix.zeroMeanProj N = I - N⁻¹ J`.
2. **Cyclic DFT spectral diagonalization**: `Matrix.periodicLaplacianEig N k = 4 sin²(π k / N)`, exact diagonalization under `ZMod.dft` (complex and real), and the Plancherel Dirichlet-energy identity.
3. **Cell-centered 1D finite-volume Dirichlet Laplacian on `Fin N`**: the weighted incidence matrix `Matrix.fvDirichletDiffMatrix N` ($\pm\sqrt{2}$ on boundary faces) uniformly for all $N \in \mathbb{N}$, the symmetric positive definite `Matrix.fvDirichletLaplacian N = B_N B_Nᵀ`, boundary and interior stencils, boundary flux `Matrix.fvDirichletBoundaryFlux N T_L T_R`, and exact affine-profile reproduction.
4. **Non-vacuity and sharpness witnesses** on `ZMod 2`, `ZMod 3`, `ZMod 4`, `Fin 1`, `Fin 2`, and `Fin 3`.

**Main declarations**

- `Matrix.periodicDiffMatrix`, `Matrix.periodicDiffMatrix_mulVec`, `Matrix.periodicLaplacian`, `Matrix.periodicLaplacian_apply`, `Matrix.periodicLaplacian_mulVec`, `Matrix.isSymm_periodicLaplacian`, `Matrix.posSemidef_periodicLaplacian`, `Matrix.sum_periodicLaplacian_mulVec`, `Matrix.periodicLaplacian_mulVec_const`, `Matrix.dotProduct_periodicLaplacian_mulVec`, `Matrix.periodicLaplacian_mulVec_eq_zero_iff`, `Matrix.dotProduct_periodicLaplacian_mulVec_pos`.
- `Matrix.zeroMeanProj`, `Matrix.isSymm_zeroMeanProj`, `Matrix.zeroMeanProj_mulVec`, `Matrix.sum_zeroMeanProj_mulVec`, `Matrix.zeroMeanProj_mul_self`, `Matrix.periodicLaplacian_mul_zeroMeanProj`, `Matrix.zeroMeanProj_mul_periodicLaplacian`, `Matrix.zeroMeanProj_mulVec_eq_self_iff`.
- `Matrix.periodicLaplacianEig`, `Matrix.periodicLaplacianEig_eq_two_sub_two_cos`, `Matrix.periodicLaplacianEig_zero`, `Matrix.periodicLaplacianEig_pos`, `Matrix.periodicLaplacianEig_eq_zero_iff`, `Matrix.periodicLaplacianEig_nonneg`, `Matrix.periodicLaplacianEig_le_four`, `Matrix.dft_periodicLaplacian_map_mulVec`, `Matrix.dft_periodicLaplacian_mulVec`, `Matrix.dotProduct_periodicLaplacian_mulVec_eq_sum_dft`.
- `Matrix.fvDirichletDiffMatrix`, `Matrix.fvDirichletLaplacian`, `Matrix.fvDirichletDiffMatrix_transpose_mulVec_injective`, `Matrix.isSymm_fvDirichletLaplacian`, `Matrix.posDef_fvDirichletLaplacian`, `Matrix.fvDirichletLaplacian_apply`, `Matrix.fvDirichletLaplacian_one`, `Matrix.fvDirichletLaplacian_mulVec_zero`, `Matrix.fvDirichletLaplacian_mulVec_last`, `Matrix.fvDirichletLaplacian_mulVec_interior`, `Matrix.fvDirichletBoundaryFlux`, `Matrix.fvDirichletBoundaryFlux_eq_single_add_single`, `Matrix.fvDirichletLaplacian_mulVec_linearProfile`, `Matrix.fvDirichletLaplacian_mulVec_linearProfile_sub_eq_zero`.

**Literature-linked results**

- *theorem, exact match* — Proves symmetry, positive semidefiniteness, zero-mean projection commutation, exact cyclic DFT diagonalization with eigenvalues 2 - 2 cos(2 pi k / N), and positive definiteness of the 1D finite-volume Dirichlet Laplacian. (10 declarations; Strikwerda 2004)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Trefethen 2000](https://doi.org/10.1137/1.9780898719598), *Spectral Methods in MATLAB*; [Strikwerda 2004](https://doi.org/10.1137/1.9780898717938), *Finite Difference Schemes and Partial Differential Equations*


### Two-Dimensional Periodic Finite-Difference Operators and Kronecker Laplacian

`PaperLib.NumericalAnalysis.FiniteDifference.PeriodicLaplacian2D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/PeriodicLaplacian2D.lean) · 49 public theorems · 6 definitions · 672 lines

This module develops two-dimensional periodic finite-difference operators on the discrete torus `ZMod N × ZMod N` constructed via Kronecker products of the one-dimensional periodic forward difference matrix `Matrix.periodicDiffMatrix N` and the identity matrix:

1. **Forward and backward 2D periodic finite-difference matrices** (uniform for all `N : ℕ`): `Matrix.periodicDiffX N = 1 ⊗ₖ D_N`, `Matrix.periodicDiffY N = D_N ⊗ₖ 1`, `Matrix.periodicBackwardDiffX N = 1 ⊗ₖ (-D_Nᵀ)`, and `Matrix.periodicBackwardDiffY N = (-D_Nᵀ) ⊗ₖ 1`, together with their entrywise formulas, matrix-vector stencil actions, transpose relations, and pairwise commutativity.
2. **2D periodic discrete Laplacian on `ZMod N × ZMod N`** (`[NeZero N]`): `Matrix.periodicLaplacian2D N = D_xᵀ * D_x + D_yᵀ * D_y`, its Kronecker-sum representation `1 ⊗ₖ L_N + L_N ⊗ₖ 1`, negative backward-forward factorization `-(D_x⁻ D_x⁺ + D_y⁻ D_y⁺)`, five-point stencil, symmetry, positive semidefiniteness, discrete Dirichlet energy identity, conservation law, exact constant kernel, and positive definiteness and coercivity of the implicit shifted operator `1 + α • L_{2D}` for `0 ≤ α`.
3. **Energy and spectral upper bounds**: the sharp discrete gradient bounds `∑ p, (D *ᵥ u) p ^ 2 ≤ 4 * ∑ p, u p ^ 2` for all four 2D difference operators, the Laplacian quadratic-form bound `u ⬝ᵥ (L_{2D} *ᵥ u) ≤ 8 * (u ⬝ᵥ u)`, and the 2D Fourier eigenvalues `Matrix.periodicLaplacian2DEig N k = λ_{k₁}(L_N) + λ_{k₂}(L_N)` with sharp bounds `0 ≤ λ_k(L_{2D}) ≤ 8` and zero-mode characterization `λ_k(L_{2D}) = 0 ↔ k = 0`.
4. **Non-vacuity and sharpness witnesses** on `ZMod 2 × ZMod 2`: singularity and non-positive-definiteness of `L_{2D}`, positive definiteness of `1 + (1 / 4) • L_{2D}`, singularity and sign-sharpness failure of the wrong-sign operator `1 + (1 / 4) • (D_x⁻ D_x⁺ + D_y⁻ D_y⁺)`, and attainment of the spectral upper bound `8`.

**Main declarations**

- `Matrix.periodicDiffX`, `Matrix.periodicDiffY`, `Matrix.periodicBackwardDiffX`, `Matrix.periodicBackwardDiffY`, `Matrix.periodicDiffX_mulVec`, `Matrix.periodicDiffY_mulVec`, `Matrix.periodicBackwardDiffX_mulVec`, `Matrix.periodicBackwardDiffY_mulVec`, `Matrix.periodicBackwardDiffX_eq_neg_transpose`, `Matrix.periodicBackwardDiffY_eq_neg_transpose`, `Matrix.periodicDiffX_mul_periodicDiffY_comm`, `Matrix.periodicBackwardDiffX_mul_periodicBackwardDiffY_comm`, `Matrix.periodicDiffX_mul_periodicBackwardDiffY_comm`, `Matrix.periodicBackwardDiffX_mul_periodicDiffY_comm`, `Matrix.periodicDiffX_mul_periodicBackwardDiffX_comm`, `Matrix.periodicDiffY_mul_periodicBackwardDiffY_comm`.
- `Matrix.periodicLaplacian2D`, `Matrix.periodicLaplacian2D_eq_kroneckerSum`, `Matrix.periodicLaplacian2D_eq_neg_backward_forward`, `Matrix.periodicLaplacian2D_apply`, `Matrix.periodicLaplacian2D_mulVec`, `Matrix.isSymm_periodicLaplacian2D`, `Matrix.posSemidef_periodicLaplacian2D`, `Matrix.dotProduct_periodicLaplacian2D_mulVec`, `Matrix.sum_periodicLaplacian2D_mulVec`, `Matrix.periodicLaplacian2D_mulVec_const`, `Matrix.periodicLaplacian2D_mulVec_eq_zero_iff`, `Matrix.posDef_one_add_smul_periodicLaplacian2D`, `Matrix.posDef_one_sub_smul_backward_forward`, `Matrix.dotProduct_one_add_smul_periodicLaplacian2D_ge`.
- `Matrix.sum_sq_periodicDiffX_mulVec_le`, `Matrix.sum_sq_periodicDiffY_mulVec_le`, `Matrix.sum_sq_periodicBackwardDiffX_mulVec_le`, `Matrix.sum_sq_periodicBackwardDiffY_mulVec_le`, `Matrix.dotProduct_periodicLaplacian2D_mulVec_le`, `Matrix.periodicLaplacian2DEig`, `Matrix.periodicLaplacian2DEig_zero`, `Matrix.periodicLaplacian2DEig_nonneg`, `Matrix.periodicLaplacian2DEig_le_eight`, `Matrix.periodicLaplacian2DEig_pos`, `Matrix.periodicLaplacian2DEig_eq_zero_iff`.
- `Matrix.not_posDef_periodicLaplacian2D_two`, `Matrix.posDef_one_add_quarter_periodicLaplacian2D_two`, `Matrix.not_posDef_one_add_quarter_wrong_sign_two`, `Matrix.periodicLaplacian2DEig_two_one_one`.

**Literature-linked results**

- *theorem, exact match* — Proves adjointness and pairwise commutativity of 2D periodic difference matrices, Kronecker-sum decomposition, positive semidefiniteness, implicit-shift coercivity, L2 gradient bounds, and eigenvalue range [0, 8]. (8 declarations; LeVeque 2007)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Strikwerda 2004](https://doi.org/10.1137/1.9780898717938), *Finite Difference Schemes and Partial Differential Equations*


### Discrete Maximum Principle, Green Identities, and Resolvent Bounds on the 2D Periodic Torus

`PaperLib.NumericalAnalysis.FiniteDifference.PeriodicMaxPrinciple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/PeriodicMaxPrinciple.lean) · 20 public theorems · 4 definitions · 591 lines

This module develops mesh-scaled discrete calculus, discrete Green and weighted Dirichlet energy identities, and sharp $\ell^\infty$ discrete maximum principles and resolvent contraction estimates for the five-point periodic discrete Laplacian on `ZMod M × ZMod M` (`[NeZero M]`), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Mesh-scaled 2D periodic Laplacian and discrete inner products / seminorms**: `Matrix.periodicLaplacian2DMatrix M h = (-1 / h ^ 2) • periodicLaplacian2D M` (the standard second-order finite-difference approximation to $\Delta = \partial_x^2 + \partial_y^2$), together with the quadrature-weighted inner product `Matrix.periodicInner M h u v = h ^ 2 * (u ⬝ᵥ v)`, squared norm `Matrix.periodicNormSq M h u = periodicInner M h u u`, and discrete $H^1$ seminorm squared `Matrix.periodicGradNormSq M h u`.
2. **Discrete Green's identity and weighted Dirichlet energy identity**: for `h ≠ 0`, `-periodicInner M h (Δ_h *ᵥ u) v = (D_x *ᵥ u) ⬝ᵥ (D_x *ᵥ v) + (D_y *ᵥ u) ⬝ᵥ (D_y *ᵥ v)`, its self-pairing `-periodicInner M h (Δ_h *ᵥ u) u = periodicGradNormSq M h u`, and the exact $\sigma$-weighted midpoint identity for `-periodicInner M h (Δ_h *ᵥ ((1 - σ) • u + σ • v)) (u - v)`.
3. **Implicit resolvent invertibility and $\ell^\infty$ discrete maximum principle**: for `0 < λ`, `0 ≤ c`, and `h ≠ 0`, the shifted operator `λ • 1 - c • Δ_h` is symmetric positive definite and invertible, satisfies `λ * |u p| ≤ sup_q |((λ • 1 - c • Δ_h) *ᵥ u) q|` for all `0 ≤ λ`, and satisfies the sharp resolvent contraction bound `|(A⁻¹ *ᵥ g) p| ≤ (1 / λ) * sup_q |g q|`.
4. **Explicit CFL positivity preservation and $\ell^\infty$ bound**: for `0 ≤ η`, `h ≠ 0`, and `4 * η / h ^ 2 ≤ μ`, the explicit operator `μ • 1 + η • Δ_h` preserves nonnegativity and satisfies `|((μ • 1 + η • Δ_h) *ᵥ v) p| ≤ μ * sup_q |v q|`.
5. **Non-vacuity and sharpness witnesses** on `ZMod 2 × ZMod 2`: concrete resolvent contraction on oscillatory modes, and sharp breakdown of both positivity preservation and the $\ell^\infty$ bound whenever `4 * η / h ^ 2 > μ`.

**Main definitions**

- `Matrix.periodicLaplacian2DMatrix`: mesh-scaled five-point periodic Laplacian on `ZMod M × ZMod M` (`(-1 / h ^ 2) • periodicLaplacian2D M`).
- `Matrix.periodicInner`: quadrature-weighted discrete `L²` inner product `h ^ 2 * (u ⬝ᵥ v)`.
- `Matrix.periodicNormSq`: quadrature-weighted discrete `L²` squared norm.
- `Matrix.periodicGradNormSq`: discrete `H¹` seminorm squared (Dirichlet energy).

**Main results**

- `Matrix.periodicLaplacian2DMatrix_def`, `Matrix.periodicLaplacian2DMatrix_apply`, `Matrix.periodicLaplacian2DMatrix_mulVec`, `Matrix.periodicInner_def`, `Matrix.periodicInner_comm`, `Matrix.periodicNormSq_def`, `Matrix.periodicNormSq_nonneg`, `Matrix.periodicGradNormSq_def`, `Matrix.periodicGradNormSq_nonneg`: basic stencil, symmetry, and nonnegativity properties.
- `Matrix.neg_periodicInner_periodicLaplacian2DMatrix`, `Matrix.neg_periodicInner_periodicLaplacian2DMatrix_self`, `Matrix.neg_periodicInner_periodicLaplacian2DMatrix_weighted`: discrete Green's first identity, Dirichlet energy identity, and $\sigma$-weighted midpoint identity.
- `Matrix.posDef_scalar_sub_smul_periodicLaplacian2DMatrix`, `Matrix.isUnit_scalar_sub_smul_periodicLaplacian2DMatrix`, `Matrix.mul_abs_le_sup_norm_scalar_sub_smul_periodicLaplacian2DMatrix`, `Matrix.abs_inv_mulVec_scalar_sub_smul_periodicLaplacian2DMatrix_le`: implicit positive definiteness, invertibility, discrete maximum principle, and $\ell^\infty$ resolvent contraction.
- `Matrix.scalar_add_smul_periodicLaplacian2DMatrix_mulVec_nonneg`, `Matrix.abs_scalar_add_smul_periodicLaplacian2DMatrix_mulVec_le`: explicit CFL positivity preservation and $\ell^\infty$ contractivity.
- `Matrix.resolvent_contraction_witness_two`, `Matrix.cfl_positivity_and_sup_norm_failure_witness_two`: non-vacuity and sharpness witnesses on `ZMod 2 × ZMod 2`.

**Literature-linked results**

- *theorem, exact match* — Proves discrete Green and weighted Dirichlet energy identities, positive definiteness and L-infinity resolvent contraction of (a - b L_h)^{-1}, explicit positivity and sup-norm contractivity under CFL, and CFL failure witnesses. (8 declarations; Faragó & Horváth 2006)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Morton & Mayers 2005](https://doi.org/10.1017/cbo9780511812248), *Numerical Solution of Partial Differential Equations*; [Ciarlet 1970](https://doi.org/10.1007/bf01844166), *Discrete maximum principle for finite-difference operators*; [Faragó & Horváth 2006](https://doi.org/10.1137/050627241), *Discrete Maximum Principle and Adequate Discretizations of Linear Parabolic Problems*


### Matrix Exponential Propagators, Polynomial Cauchy Evolution, and Canonical Stencils

`PaperLib.NumericalAnalysis.FiniteDifference.Propagator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/Propagator.lean) · 76 public theorems · 14 definitions · 1,293 lines

This module develops the exponential propagator theory built on Fornberg finite-difference differentiation matrices (`PaperLib.NumericalAnalysis.FiniteDifference.Stencil`), establishing the advective matrix-exponential / Lagrange-weight isomorphism, polynomial exactness and exact operator-splitting factorization for arbitrary constant-coefficient linear differential operators, and closed-form nilpotent propagators on canonical uniform three-node and five-node stencils.

**Main declarations**

- `NumericalAnalysis.exp_smul_fornbergDiffMatrix_one_eq_sum`: finite Taylor-polynomial expansion of `NormedSpace.exp (Δ • fornbergDiffMatrix x 1)` on an injective stencil over an `RCLike` field.
- `NumericalAnalysis.exp_smul_fornbergDiffMatrix_one_mulVec_eval`: exact polynomial shift property of the advective matrix exponential on polynomials of degree `< Fintype.card ι`.
- `NumericalAnalysis.exp_smul_fornbergDiffMatrix_one_apply`: entrywise isomorphism identifying the `(i, j)` entry of `NormedSpace.exp (Δ • fornbergDiffMatrix x 1)` with the shifted Lagrange basis weight `(Lagrange.basis Finset.univ x j).eval (x i + Δ)`.
- `NumericalAnalysis.exp_smul_fornbergDiffMatrix_one_mulVec`: semi-Lagrangian evaluation of the advective propagator on arbitrary nodal data via `lagrangeInterpLinearMap`.
- `NumericalAnalysis.exp_smul_fornbergDiffMatrix_one_row_sum` and `NumericalAnalysis.exp_smul_fornbergDiffMatrix_one_apply_shift`: partition-of-unity and Kronecker-delta node-shift laws for the advective propagator.
- `NumericalAnalysis.pureConstCoeffDiffOp`, `NumericalAnalysis.constCoeffDiffOp`, `NumericalAnalysis.constCoeffDiffLinearMap`, and `NumericalAnalysis.discreteConstCoeffMatrix`: constant-coefficient differential operators on polynomials and their discrete Fornberg matrices, together with polynomial intertwining (`discreteConstCoeffMatrix_mulVec_eval`, `discreteConstCoeffMatrix_mulVec_polyEval`), pairwise commutativity (`discreteConstCoeffMatrix_commute`), and nilpotency without zeroth-order reaction (`isNilpotent_discreteConstCoeffMatrix_of_zero`).
- `NumericalAnalysis.monomialDerivMatrix`, `NumericalAnalysis.constCoeffPolyMatrix`, `NumericalAnalysis.polyOfCoeffVec`, `NumericalAnalysis.coeffVecOfPoly`, and `NumericalAnalysis.polyCauchyEvolution`: stencil-independent canonical polynomial Cauchy flow satisfying the semigroup law (`polyCauchyEvolution_zero`, `polyCauchyEvolution_add`), pointwise PDE evolution (`hasDerivAt_polyCauchyEvolution_eval`), and uniqueness among bounded-degree polynomial trajectories (`eq_polyCauchyEvolution_of_hasDerivAt`).
- `NumericalAnalysis.exp_discreteConstCoeffMatrix_mulVec_eval`, `NumericalAnalysis.exp_discreteConstCoeffMatrix_mulVec_polyCauchyEvolution`, and `NumericalAnalysis.exp_discreteConstCoeffMatrix_add`: general polynomial exactness at arbitrary initial time and exact splitting factorization for sums of constant-coefficient operators.
- `NumericalAnalysis.uniform3Nodes`, `NumericalAnalysis.uniform3Diff1Matrix`, `NumericalAnalysis.uniform3Diff2Matrix`, `NumericalAnalysis.fornbergDiffMatrix_uniform3_one`, `NumericalAnalysis.fornbergDiffMatrix_uniform3_two`, `NumericalAnalysis.exp_advection_uniform3_row1`, `NumericalAnalysis.exp_advection_uniform3_row2`, `NumericalAnalysis.exp_advection_uniform3_row0`, and `NumericalAnalysis.exp_diffusion_uniform3`: closed-form 3-node Fornberg matrices recovering the Lax–Wendroff, Beam–Warming, downwind, and FTCS schemes.
- `NumericalAnalysis.uniform5Nodes`, `NumericalAnalysis.uniform5Diff2Matrix`, `NumericalAnalysis.fornbergDiffMatrix_uniform5_two`, and `NumericalAnalysis.exp_diffusion_uniform5_row2`: closed-form 5-node second-derivative Fornberg matrix and its nilpotent diffusive propagator weights on the centered row.

**Literature-linked results**

- *theorem, exact match* — Proves finite Taylor-series expansion and shifted-Lagrange-basis isomorphism for exp(Delta D_1), commutativity and exact polynomial Cauchy evolution for exp(L_h), and closed-form nilpotent propagators on 3-node and 5-node stencils. (9 declarations; Fornberg 1998)

**Sources**: [Fornberg 1996](https://doi.org/10.1017/cbo9780511626357), *A Practical Guide to Pseudospectral Methods*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Fornberg 1988](https://doi.org/10.1090/s0025-5718-1988-0935077-0), *Generation of Finite Difference Formulas on Arbitrarily Spaced Grids*; [Fornberg 1998](https://doi.org/10.1137/s0036144596322507), *Classroom Note: Calculation of Weights in Finite Difference Formulas*


### Two-Dimensional Kronecker Neumann Laplacian, 2D DCT-II, and Normal-Equation Solvers

`PaperLib.NumericalAnalysis.FiniteDifference.RectNeumannLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/RectNeumannLaplacian.lean) · 30 public theorems · 4 definitions · 441 lines

This module develops the two-dimensional finite-difference Neumann Laplacian on rectangular grids `Fin m × Fin n`, its orthonormal two-dimensional Discrete Cosine Transform Type II (DCT-II) spectral diagonalization, and the closed-form spectral solver for regularized normal equations `1 + η • (L₂ᵀ * L₂)` uniformly across all grid dimensions `m n : ℕ`:

1. **2D Kronecker Neumann Laplacian**: `Matrix.rectNeumannLaplacian2D m n = kroneckerSum (neumannLaplacian1D m) (neumannLaplacian1D n)`, symmetry, positive semidefiniteness, and vanishing on constant grid vectors.
2. **2D orthonormal DCT-II eigenvector matrix and spectral diagonalization**: `Matrix.rectDctTwoMatrix2D m n = dctTwoMatrix m ⊗ₖ dctTwoMatrix n ∈ O(m n)`, additive eigenvalues `Matrix.rectNeumannLaplacian2DEig m n k = λ_{k₁}(L_m) + λ_{k₂}(L_n) ∈ [0, 8)`, and exact diagonalization `L_{m,n} = C_{m,n} * diagonal (rectNeumannLaplacian2DEig m n) * C_{m,n}ᵀ`.
3. **Regularized normal operator and closed-form DCT-II solver**: `Matrix.rectNeumannNormalOp m n η = 1 + η • (L_{m,n}ᵀ * L_{m,n})`, positive definiteness and invertibility for all `0 ≤ η`, and closed-form solution `rectNeumannNormalOp m n η *ᵥ x = b ↔` `x = C_{m,n} *ᵥ (fun k ↦ (1 + η * λ_k^2)⁻¹ * (C_{m,n}ᵀ *ᵥ b) k)`.
4. **Concrete non-vacuity and sharpness witnesses**: explicit `Fin 2` matrix forms for `neumannLaplacian1D 2` and `dctTwoMatrix 2`, non-positivity of `rectNeumannLaplacian2D 2 2`, positive definiteness of `rectNeumannNormalOp 2 2 1` and `rectNeumannNormalOp 2 1 1`, and sharpness failure of `0 ≤ η` at `η = -1` on `Fin 2 × Fin 1`.

**Main declarations**

- `Matrix.rectNeumannLaplacian2D`, `Matrix.rectNeumannLaplacian2D_def`, `Matrix.rectNeumannLaplacian2D_apply`, `Matrix.isSymm_rectNeumannLaplacian2D`, `Matrix.rectNeumannLaplacian2D_mulVec_const_eq_zero`: 2D Kronecker Neumann Laplacian, symmetry, and constant-mode annihilation.
- `Matrix.rectDctTwoMatrix2D`, `Matrix.rectDctTwoMatrix2D_def`, `Matrix.rectDctTwoMatrix2D_apply`, `Matrix.rectDctTwoMatrix2D_mul_transpose`, `Matrix.rectDctTwoMatrix2D_transpose_mul_self`, `Matrix.rectDctTwoMatrix2D_mem_orthogonalGroup`, `Matrix.isUnit_rectDctTwoMatrix2D`, `Matrix.rectDctTwoMatrix2D_inv`, `Matrix.rectNeumannLaplacian2DEig`, `Matrix.rectNeumannLaplacian2DEig_zero`, `Matrix.rectNeumannLaplacian2DEig_nonneg`, `Matrix.rectNeumannLaplacian2DEig_lt_eight`, `Matrix.rectNeumannLaplacian2D_eq_rectDctTwoMatrix2D_mul_diagonal`, `Matrix.posSemidef_rectNeumannLaplacian2D`: 2D DCT-II matrix, eigenvalues, spectral diagonalization, and positive semidefiniteness.
- `Matrix.rectNeumannNormalOp`, `Matrix.rectNeumannNormalOp_def`, `Matrix.rectNeumannNormalOp_apply`, `Matrix.rectNeumannNormalOp_eq_rectDctTwoMatrix2D_mul_diagonal`, `Matrix.posDef_rectNeumannNormalOp`, `Matrix.isUnit_rectNeumannNormalOp`, `Matrix.rectNeumannNormalOp_mulVec_solve`: regularized normal operator, spectral factorization, positive definiteness, and closed-form solver.
- `Matrix.neumannLaplacian1D_two`, `Matrix.dctTwoMatrix_two`, `Matrix.not_posDef_rectNeumannLaplacian2D_two`, `Matrix.posDef_rectNeumannNormalOp_two`, `Matrix.posDef_rectNeumannNormalOp_two_one`, `Matrix.not_posSemidef_rectNeumannNormalOp_neg_witness`, `Matrix.not_posDef_rectNeumannNormalOp_neg_witness`: concrete `Fin 2`, `Fin 2 × Fin 2`, and `Fin 2 × Fin 1` non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves rectangular 2D DCT-II orthogonality, exact spectral diagonalization of the rectangular Neumann Laplacian and regularized normal operator, unconditional SPD for eta >= 0, and closed-form spectral inversion. (6 declarations; Strang 1999)

**Sources**: [Plonka, Potts, Steidl & Tasche 2018](https://doi.org/10.1007/978-3-030-04306-3), *Numerical Fourier Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Strang 1999](https://doi.org/10.1137/s0036144598336745), *The Discrete Cosine Transform*


### Two-Sided Riesz Fractional Derivative on Compact Intervals

`PaperLib.NumericalAnalysis.FiniteDifference.RieszDerivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/RieszDerivative.lean) · 37 public theorems · 2 definitions · 1,465 lines

Flags: 1 formalization caveat

Develops the two-sided Riesz fractional derivative on $[a, b]$ in normed and Banach spaces over $\mathbb{R}$, built upon the higher-order left- and right-sided Riemann–Liouville fractional derivatives of `PaperLib.Analysis.SpecialFunctions.FractionalDerivative`:

- Riesz normalization constant $C_\alpha = -(2 \cos(\pi \alpha / 2))^{-1}$ and interval-restricted two-sided Riesz fractional derivative $(\mathcal{R}_{a, b}^\alpha f)(x) = C_\alpha \bigl((D_{a^+}^{\lceil\alpha\rceil, \alpha} f)(x) + (D_{b^-}^{\lceil\alpha\rceil, \alpha} f)(x)\bigr)$ for $x \in (a, b)$ (vanishing outside $(a, b)$), with full algebraic, locality, and reflection symmetry API;
- right-sided shifted power rules, two-sided shifted and natural power evaluations, constant-function evaluation, and the concrete midpoint witness $(\mathcal{R}_{0, 1}^{1/2} (t \mapsto t(1 - t)))(1 / 2) = -2 / (3\sqrt{\pi})$;
- Fourier multiplier symbol $-|\xi|^\alpha$ for $C^2$ functions compactly supported in $(a, b)$, both for the globally supported two-sided operator on $\mathbb{R}$ and with explicit exterior fractional-tail boundary terms for the interval-restricted operator $\mathcal{R}_{a, b}^\alpha$.

**Main declarations**

- `MeasureTheory.rieszConstant`, `MeasureTheory.rieszDeriv`: Riesz normalization constant and two-sided Riesz fractional derivative on $(a, b)$.
- `MeasureTheory.rieszDeriv_zero_fun`, `MeasureTheory.rieszDeriv_neg`, `MeasureTheory.rieszDeriv_smul`, `MeasureTheory.rieszDeriv_add`, `MeasureTheory.rieszDeriv_sub`, `MeasureTheory.rieszDeriv_sum`, `MeasureTheory.rieszDeriv_congr`, `MeasureTheory.rieszDeriv_comp_sub`: linearity, locality, and reflection symmetry on $[a, b]$.
- `MeasureTheory.rieszDeriv_sub_rpow`, `MeasureTheory.rieszDeriv_rpow_sub`, `MeasureTheory.rieszDeriv_sub_pow`, `MeasureTheory.rieszDeriv_pow_sub`, `MeasureTheory.rieszDeriv_const`, `MeasureTheory.rieszDeriv_quadratic_midpoint`: power, polynomial, constant, and midpoint quadratic evaluations.
- `MeasureTheory.fourierIntegral_riesz_twoSided`, `MeasureTheory.fourierIntegral_rieszDeriv`: Fourier multiplier symbol $-|\xi|^\alpha$ on $\mathbb{R}$ and interval-restricted identity.

**Literature-linked results**

- *theorem, exact match* — Proves sign properties of C_alpha, exact power-function and quadratic-midpoint Riesz derivative formulas, and Fourier integral transform identities for left/right Riemann-Liouville and two-sided Riesz fractional derivatives. (8 declarations; Kilbas, Srivastava & Trujillo 2006)

**Sources**: [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Podlubny 1999](https://doi.org/10.1016/s0076-5392(99)x8001-5), *Fractional Differential Equations*


### Centered Fractional Riesz Difference Weights and Sinc Frequency Response

`PaperLib.NumericalAnalysis.FiniteDifference.RieszKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/RieszKernel.lean) · 40 public theorems · 3 definitions · 1,294 lines

Domain-agnostic theory of the Ortigueira--Çelik--Duman centered fractional binomial weights and scaled spatial finite-difference Riesz kernels for the one-dimensional fractional Laplacian $(-\Delta)^{\alpha/2}$ on uniform lattices:

1. **Centered fractional weights and scaled kernels**: `rieszCentralWeight` and `rieszCentralKernel`, reflection symmetry (`w (-n) = w n`), diagonal evaluation at `n = 0`, and exact reduction to the identity stencil at $\alpha = 0$ and the classical three-point discrete negative Laplacian $(-1, 2, -1) / h^2$ at $\alpha = 2$.
2. **Three-term recurrence, sign structure, and polynomial decay**: unconditional recurrence identities `rieszCentralWeight_succ` and `rieszCentralWeight_int_recurrence`, strict diagonal positivity `rieszCentralWeight_zero_pos`, strict off-diagonal negativity `rieszCentralWeight_neg_of_pos` throughout $0 < \alpha < 2$, $O(|n|^{-1-\alpha})$ polynomial decay `abs_rieszCentralWeight_le` and $\ell^1(\mathbb{Z})$ summability `summable_rieszCentralWeight` for all $\alpha > 0$, and the zero-mean conservation law `tsum_rieszCentralWeight_eq_zero`.
3. **Fourier generating identity and scaled sinc symbol**: Fourier coefficient identification `rieszCentralWeight_eq_fourierCoeff` on $\mathrm{AddCircle}(2\pi)$ via Euler's beta integral and Legendre's duplication formula, pointwise Fourier series convergence `hasSum_rieszCentralWeight_fourier` to $|2\sin(\theta/2)|^\alpha$, and scaled mesh symbol `hasSum_rieszCentralKernel_fourier` converging to $|\omega\,\mathrm{sinc}(\omega h / 2)|^\alpha$.
4. **Exact half-Laplacian evaluations and sign-sharpness witnesses**: closed-form weights $w_0^{(1)} = 4/\pi$ and $w_1^{(1)} = -4/(3\pi)$ at $\alpha = 1$, and strict positivity $w_2^{(4)} = 1 > 0$ demonstrating sharpness of $\alpha < 2$ for off-diagonal negativity.

**Main declarations**

- `NumericalAnalysis.rieszCentralWeight`, `NumericalAnalysis.rieszCentralWeight_def`, `NumericalAnalysis.rieszCentralKernel`, `NumericalAnalysis.rieszCentralKernel_def`, `NumericalAnalysis.rieszCentralWeight_neg`, `NumericalAnalysis.rieszCentralKernel_neg`, `NumericalAnalysis.rieszCentralWeight_zero`, `NumericalAnalysis.rieszCentralKernel_zero`, `NumericalAnalysis.rieszCentralKernel_one`, `NumericalAnalysis.rieszCentralWeight_zero_order`, `NumericalAnalysis.rieszCentralWeight_two_order`.
- `NumericalAnalysis.rieszCentralWeight_succ`, `NumericalAnalysis.rieszCentralWeight_int_recurrence`, `NumericalAnalysis.rieszCentralWeight_zero_pos`, `NumericalAnalysis.rieszCentralWeight_neg_of_pos`, `NumericalAnalysis.abs_rieszCentralWeight_le`, `NumericalAnalysis.summable_rieszCentralWeight`, `NumericalAnalysis.summable_norm_rieszCentralWeight`, `NumericalAnalysis.summable_rieszCentralKernel`, `NumericalAnalysis.tsum_rieszCentralWeight_eq_zero`, `NumericalAnalysis.tsum_rieszCentralKernel_eq_zero`.
- `NumericalAnalysis.rieszCentralWeight_eq_fourierCoeff`, `NumericalAnalysis.hasSum_rieszCentralWeight_fourier`, `NumericalAnalysis.tsum_rieszCentralWeight_fourier`, `NumericalAnalysis.hasSum_rieszCentralWeight_cos`, `NumericalAnalysis.hasSum_rieszCentralKernel_fourier`, `NumericalAnalysis.tsum_rieszCentralKernel_fourier`, `NumericalAnalysis.hasSum_rieszCentralKernel_cos`.
- `NumericalAnalysis.rieszCentralWeight_one_zero`, `NumericalAnalysis.rieszCentralWeight_one_one`, `NumericalAnalysis.rieszCentralWeight_four_two`, `NumericalAnalysis.rieszCentralWeight_four_two_pos`.

**Literature-linked results**

- *theorem, exact match* — Proves symmetry, integer recurrence, classical 3-point Laplacian recovery at alpha = 2, positivity at k = 0 and negativity for k != 0 on (1, 2], summability, zero sum, and exact Fourier/cosine series recovery of (2 |sin(theta/2)|)^alpha. (9 declarations; Çelik & Duman 2011)

**Sources**: [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Ortigueira 2006](https://doi.org/10.1155/ijmms/2006/48391), *Riesz potential operators and inverses via fractional centred derivatives*; [Çelik & Duman 2011](https://doi.org/10.1016/j.jcp.2011.11.008), *Crank–Nicolson method for the fractional diffusion equation with the Riesz fractional derivative*


### First-Order Consistency of the Semi-Lagrangian Continuation Operator

`PaperLib.NumericalAnalysis.FiniteDifference.SemiLagrangian.Consistency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/SemiLagrangian/Consistency.lean) · 4 public theorems · 1 definitions · 717 lines

This module proves first-order consistency of the multidimensional semi-Lagrangian continuation operator `PaperLib.NumericalAnalysis.slContStep` against the continuous Hamilton–Jacobi–Bellman operator along any mesh ratio $\Delta x \le M_r h$ for $C^1$ test functions, proves non-degeneracy of the consistency filter when $M_r > 0$, and includes private parabolic-scaling sharpness counterexamples ($h = \Delta x^2$) showing that the mesh-ratio condition cannot be dropped, under standard Lean axioms.

**Main definitions**

- `PaperLib.NumericalAnalysis.slConsistencyFilter`: filter along `(h, Δx, z, c)` sending `(h, Δx, euclidGridNode Δx z, c) → (0⁺, 0⁺, x₀, 0)` subject to the mesh ratio `Δx ≤ M_r * h`.

**Main results**

- `PaperLib.NumericalAnalysis.slConsistencyFilter_def`: definitional expansion of `slConsistencyFilter`.
- `PaperLib.NumericalAnalysis.neBot_slConsistencyFilter`: non-degeneracy (`NeBot`) of `slConsistencyFilter x₀ M_r` whenever `0 < M_r`.
- `PaperLib.NumericalAnalysis.exists_slContStep_consistency_le`: explicit $(\varepsilon, \delta)$-consistency bound for `slContStep` on $C^1$ test functions along `Δx ≤ M_r * h`.
- `PaperLib.NumericalAnalysis.tendsto_slContStep_consistency`: filter convergence of the semi-Lagrangian continuation residual to the continuous Hamilton–Jacobi–Bellman operator.

**Literature-linked results**

- *theorem, exact match* — Proves non-degeneracy of slConsistencyFilter, establishes first-order consistency of the multidimensional semi-Lagrangian continuation operator for C¹ test functions under Δx ≤ M_r h, and proves inconsistency under parabolic scaling h = Δx². (3 declarations; Falcone & Ferretti 2013)

**Sources**: [Falcone & Ferretti 2013](https://doi.org/10.1137/1.9781611973051), *Semi-Lagrangian Approximation Schemes for Linear and Hamilton-Jacobi Equations*; [Barles & Souganidis 1991](https://doi.org/10.3233/asy-1991-4305), *Convergence of approximation schemes for fully nonlinear second order equations*


### Discrete Semi-Lagrangian Quasi-Variational Inequality Operator and Contraction

`PaperLib.NumericalAnalysis.FiniteDifference.SemiLagrangian.DiscreteQVI` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/SemiLagrangian/DiscreteQVI.lean) · 36 public theorems · 5 definitions · 1,097 lines

Reusable discrete multidimensional semi-Lagrangian Bellman and quasi-variational inequality (QVI) operators on `EuclideanSpace ℝ (Fin d)` over a finite mode space `Q` under standard Lean axioms:

- Continuation operator `PaperLib.NumericalAnalysis.slContStep` built on multilinear $\mathbb{Q}_1$ tensor-product interpolation `PaperLib.NumericalAnalysis.euclidGridInterp`, with constant/shift equivariance, global and open-ball monotonicity, and $\ell^\infty$ contraction factor $e^{-\lambda h}$.
- Discrete switching cost `PaperLib.NumericalAnalysis.slSwitchCost` in `WithTop ℝ` (`⊤` when `P q = ∅`), pointwise QVI operator `PaperLib.NumericalAnalysis.slQVIApply`, and bundled operator `PaperLib.NumericalAnalysis.slQVIStep` on `((Fin d → ℤ) × Q) →ᵇ ℝ`.
- Invariant box $[0, M_\ell (1 / \lambda + h)]$, global $1$-Lipschitz nonexpansivity, $(K + 1)$-step contraction under an acyclic mode rank `rk : Q → ℕ`, Banach fixed-point existence and uniqueness (`PaperLib.NumericalAnalysis.slQVIFixedPt`), and geometric convergence of value iteration.

**Main definitions**

- `PaperLib.NumericalAnalysis.slContStep`: one-step semi-Lagrangian continuation operator.
- `PaperLib.NumericalAnalysis.slSwitchCost`: discrete switching cost in `WithTop ℝ`.
- `PaperLib.NumericalAnalysis.slQVIApply`: pointwise discrete semi-Lagrangian QVI operator.
- `PaperLib.NumericalAnalysis.slQVIStep`: bundled discrete QVI operator on `((Fin d → ℤ) × Q) →ᵇ ℝ`.
- `PaperLib.NumericalAnalysis.slQVIFixedPt`: unique fixed point of `slQVIStep` under an acyclic mode rank.

**Main results**

- **Continuation step**: `PaperLib.NumericalAnalysis.slContStep_def`, `PaperLib.NumericalAnalysis.slContStep_const`, `PaperLib.NumericalAnalysis.slContStep_add_const`, `PaperLib.NumericalAnalysis.slContStep_mono`, `PaperLib.NumericalAnalysis.slContStep_mono_of_ball`, `PaperLib.NumericalAnalysis.abs_slContStep_sub_le`.
- **Switching & QVI operator**: `PaperLib.NumericalAnalysis.slSwitchCost_def`, `PaperLib.NumericalAnalysis.slSwitchCost_eq_top_iff`, `PaperLib.NumericalAnalysis.slSwitchCost_le_coe`, `PaperLib.NumericalAnalysis.le_slSwitchCost_iff`, `PaperLib.NumericalAnalysis.slSwitchCost_mono`, `PaperLib.NumericalAnalysis.min_cont_switch_ne_top`, `PaperLib.NumericalAnalysis.slQVIApply_def`, `PaperLib.NumericalAnalysis.slQVIApply_of_mem_dirichlet`, `PaperLib.NumericalAnalysis.slQVIApply_of_not_mem_empty`, `PaperLib.NumericalAnalysis.slQVIApply_le_slContStep`, `PaperLib.NumericalAnalysis.slQVIApply_le_switch`, `PaperLib.NumericalAnalysis.le_slQVIApply_of_not_mem`, `PaperLib.NumericalAnalysis.slQVIApply_mono`, `PaperLib.NumericalAnalysis.abs_slQVIApply_sub_le`, `PaperLib.NumericalAnalysis.slQVIApply_bounded`, `PaperLib.NumericalAnalysis.slQVIStep_def`, `PaperLib.NumericalAnalysis.slQVIStep_apply`.
- **Order, box & contraction**: `PaperLib.NumericalAnalysis.slQVIStep_mono`, `PaperLib.NumericalAnalysis.slQVIStep_mem_box`, `PaperLib.NumericalAnalysis.lipschitzWith_one_slQVIStep`, `PaperLib.NumericalAnalysis.lipschitzWith_one_iterate_slQVIStep`, `PaperLib.NumericalAnalysis.iterate_slQVIStep_sub_le_of_rk`, `PaperLib.NumericalAnalysis.contractingWith_iterate_slQVIStep`, `PaperLib.NumericalAnalysis.slQVIFixedPt_def`, `PaperLib.NumericalAnalysis.slQVIFixedPt_isFixedPt`, `PaperLib.NumericalAnalysis.slQVIFixedPt_unique`, `PaperLib.NumericalAnalysis.existsUnique_isFixedPt_slQVIStep`, `PaperLib.NumericalAnalysis.dist_iterate_slQVIStep_fixedPt_le`, `PaperLib.NumericalAnalysis.tendsto_iterate_slQVIStep_fixedPt`, `PaperLib.NumericalAnalysis.slQVIFixedPt_mem_box`.

**Literature-linked results**

- *theorem, exact match* — Proves monotonicity and l^∞ contraction of slContStep, box invariance and 1-Lipschitz nonexpansivity of slQVIStep, (K + 1)-step contraction under an acyclic mode rank, unique existence of slQVIFixedPt, and geometric convergence of value iteration. (9 declarations; Falcone & Ferretti 2013)

**Sources**: [Falcone & Ferretti 2013](https://doi.org/10.1137/1.9781611973051), *Semi-Lagrangian Approximation Schemes for Linear and Hamilton-Jacobi Equations*; [Barles & Souganidis 1991](https://doi.org/10.3233/asy-1991-4305), *Convergence of approximation schemes for fully nonlinear second order equations*


### Euclidean $\mathbb{Q}_1$ Tensor-Product Interpolation and $C^1$ Consistency

`PaperLib.NumericalAnalysis.FiniteDifference.SemiLagrangian.TensorInterp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/SemiLagrangian/TensorInterp.lean) · 27 public theorems · 2 definitions · 432 lines

This module lifts regular-grid multilinear $\mathbb{Q}_1$ tensor-product hat interpolation from `PaperLib.NumericalAnalysis.Interpolation.TensorHat` (`Fin d → ℝ`, $\ell^\infty$ metric) to `EuclideanSpace ℝ (Fin d)` ($\ell^2$ inner-product metric) in namespace `PaperLib.NumericalAnalysis`, establishing exact affine reproduction for inner-product functionals and first-order $o(\Delta x)$ Taylor consistency for $C^1$ functions under standard Lean axioms.

**Main definitions**

- `PaperLib.NumericalAnalysis.euclidGridNode`: regular lattice node embedded in `EuclideanSpace ℝ (Fin d)`.
- `PaperLib.NumericalAnalysis.euclidGridInterp`: multilinear $\mathbb{Q}_1$ tensor-product regular-grid interpolant on `EuclideanSpace ℝ (Fin d)`.

**Main results**

- `PaperLib.NumericalAnalysis.euclidGridNode_def`, `PaperLib.NumericalAnalysis.euclidGridNode_apply`, `PaperLib.NumericalAnalysis.ofLp_euclidGridNode`, `PaperLib.NumericalAnalysis.euclidGridNode_zero`, `PaperLib.NumericalAnalysis.euclidGridNode_add`, `PaperLib.NumericalAnalysis.euclidGridNode_injective`: Euclidean lattice node API and injectivity for nonzero step size.
- `PaperLib.NumericalAnalysis.euclidGridInterp_def`, `PaperLib.NumericalAnalysis.euclidGridInterp_zero`, `PaperLib.NumericalAnalysis.euclidGridInterp_const`, `PaperLib.NumericalAnalysis.euclidGridInterp_gridNode`, `PaperLib.NumericalAnalysis.euclidGridInterp_add`, `PaperLib.NumericalAnalysis.euclidGridInterp_sub`, `PaperLib.NumericalAnalysis.euclidGridInterp_smul`, `PaperLib.NumericalAnalysis.euclidGridInterp_add_const`: algebraic linearity, nodality, and constant/shift equivariance.
- `PaperLib.NumericalAnalysis.dist_euclidGridNode_le_of_mem_activeGridCell`, `PaperLib.NumericalAnalysis.euclidGridInterp_mono`, `PaperLib.NumericalAnalysis.euclidGridInterp_le_of_le`, `PaperLib.NumericalAnalysis.euclidGridInterp_mono_of_ball`, `PaperLib.NumericalAnalysis.euclidGridInterp_mono_of_closedBall`, `PaperLib.NumericalAnalysis.euclidGridInterp_mem_Icc`, `PaperLib.NumericalAnalysis.abs_euclidGridInterp_sub_le`, `PaperLib.NumericalAnalysis.abs_euclidGridInterp_sub_le_of_forall`, `PaperLib.NumericalAnalysis.continuous_euclidGridInterp`, `PaperLib.NumericalAnalysis.abs_euclidGridInterp_sub_le_of_lip`: Euclidean cell bounds, monotonicity, discrete maximum principle, $\ell^\infty$ nonexpansivity, continuity, and global $O(\sqrt{d}\,\Delta x)$ Lipschitz error.
- `PaperLib.NumericalAnalysis.euclidGridInterp_affine_clm`, `PaperLib.NumericalAnalysis.euclidGridInterp_affine`, `PaperLib.NumericalAnalysis.exists_euclidGridInterp_sub_le_mul_of_contDiffAt`: exact affine reproduction and first-order $o(\Delta x)$ Taylor consistency for $C^1$ functions.

**Literature-linked results**

- *theorem, exact match* — Proves nodal interpolation, monotonicity, l^∞ stability, continuity, exact reproduction of affine functions, and first-order o(Δx) consistency for C¹ functions. (6 declarations; Falcone & Ferretti 2013)

**Sources**: [Falcone & Ferretti 2013](https://doi.org/10.1137/1.9781611973051), *Semi-Lagrangian Approximation Schemes for Linear and Hamilton-Jacobi Equations*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*


### Shifting-Window Parallel Parareal Iteration and Planar Oscillator Instantiation

`PaperLib.NumericalAnalysis.FiniteDifference.ShiftingWindow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/ShiftingWindow.lean) · 63 public theorems · 9 definitions · 678 lines

This module develops the discrete shifting-window (sliding-window) parallel parareal iteration over finite horizons and instantiates both global parareal and shifting-window multiple shooting on the two-dimensional harmonic oscillator:

1. **Window states and exact prefix invariant (`HasExactPrefix`, `leadingFineConv`)**: window states modeled directly on the canonical product type `ℕ × (ℕ → X)` (`s.1` for the anchor slice index and `s.2` for the trajectory sequence, with extensionality `Prod.ext`), the exact prefix invariant up to `s.1`, existence and `[Nontrivial]` non-tautology witnesses, and the recursive leading fine convergence counter with its maximal converged prefix characterization.
2. **Shifting-window rollout, sequence update, step operator, and convergence (`windowLocalRollout`, `windowUpdateSeq`, `windowConvCount`, `windowStep`, `windowIter`)**: local shifted parareal rollout, active-window sequence update on `(r, min(r + P, N)]`, reduction to `pararealStep` when `r = 0` and `N ≤ P`, unconditional leading-slice exactness, invariant preservation across steps and iterates, strict anchor progress whenever `1 ≤ P` and `r < N`, stationarity past `N`, and exact termination in at most `N` window steps.
3. **Planar harmonic oscillator separation (`planarCoarseEuler`, `planarFineSympEuler`)**: explicit unit-step forward-Euler and symplectic-Euler propagators on `ℝ × ℝ` witnessing non-triviality of `IsSeqTrajOn`, `IsPararealFixedPointOn`, and `HasExactPrefix`, sharpness of two-sweep parareal convergence, and strict partial window shifting `1 < P` at `N = P = 2`.

**Main declarations**

- `HasExactPrefix`, `leadingFineConv`: exact prefix invariant for window states `s : ℕ × (ℕ → X)` and recursive leading fine convergence counter.
- `windowLocalRollout`, `windowUpdateSeq`, `windowConvCount`, `windowStep`, `windowIter`: local window rollout, active-window trajectory update, clamped active-window convergence count, shifting-window step operator on `ℕ × (ℕ → X)`, and multi-step iterate rollout.
- `HasExactPrefix.windowStep`, `HasExactPrefix.windowIter`, `one_le_windowConvCount`, `fst_lt_windowStep_fst`, `min_add_le_windowIter_fst`, `windowIter_zero_snd_eq_seqTraj`, `isSeqTrajOn_windowIter`: prefix invariant preservation, strict anchor progress before horizon completion, linear lower bound on the anchor, and unconditional `N`-step exact convergence to `seqTraj`.
- `planarCoarseEuler`, `planarFineSympEuler`, `not_isSeqTrajOn_planarCoarseEuler`, `not_isPararealFixedPointOn_planarCoarseEuler`, `not_hasExactPrefix_planarCoarse_at_one`, `pararealIter_one_planar_ne_seqTraj`, `isPararealFixedPointOn_pararealIter_two_planar`, `windowConvCount_planar_eq_one`, `windowIter_two_planar_eq_seqTraj`: planar harmonic oscillator propagators and separation/sharpness theorems on `ℝ × ℝ`.

**Literature-linked results**

- *theorem, close match* — Proves prefix invariance, strict monotone anchor advancement by at least one slice per sweep, finite-horizon exact convergence to the sequential fine trajectory, and two-sweep sharpness on the planar harmonic oscillator. (10 declarations; Gander & Vandewalle 2007)
- *theorem, close match* — Proves equivalence of local window rollout at step 0 with the global parareal predictor-corrector sweep and exact horizon termination. (2 declarations; Gander 2015)

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Lions, Maday & Turinici 2001](https://doi.org/10.1016/s0764-4442(00)01793-6), *Résolution d'EDP par un schéma en temps « pararéel »*; [Gander & Vandewalle 2007](https://doi.org/10.1137/05064607x), *Analysis of the Parareal Time-Parallel Time-Integration Method*; [Gander 2015](https://doi.org/10.1007/978-3-319-23321-5_3), *50 Years of Time Parallel Time Integration*


### Simplex Divided-Difference Identities and Vandermonde Determinant Ratios

`PaperLib.NumericalAnalysis.FiniteDifference.SimplexDividedDiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/SimplexDividedDiff.lean) · 26 public theorems · 5 definitions · 818 lines

This module develops simplex partial-sum node configurations, tuple-indexed mixed forward differences via `TauCeti.fwdDiffList`, the Vandermonde / function-augmented determinant ratio representation of Newton divided differences, and the Gilányi–Páles permutation-sum identity:

1. **Simplex partial-sum nodes (`simplexNodes`)**: for a base point `x : K` and an `n`-tuple of steps `h : Fin n → K`, the `(n + 1)`-node configuration `simplexNodes x h j = x + ∑ i < j, h i`. We establish its boundary evaluations at `0` and `Fin.last n`, step and shift recursions (`simplexNodes_succ`, `simplexNodes_comp_succ`, `simplexNodes_comp_castSucc`), constant-step evaluation (`simplexNodes_const`), and strict monotonicity for positive steps (`simplexNodes_strictMono`).
2. **Tuple-step mixed forward differences**: connecting `TauCeti.fwdDiffList (List.ofFn h) f` to permutation invariance (`fwdDiffList_ofFn_comp_perm`), single-step extraction along `Fin.succAbove` (`fwdDiff_fwdDiffList_ofFn_succAbove`), constant-step iteration (`fwdDiffList_ofFn_const`), and the alternating subset-sum formula (`fwdDiffList_ofFn_eq_sum_powerset`).
3. **Vandermonde determinant ratio (`vandermondeTranspose`, `vandermondeAugmented`)**: over a field `K`, the column-power Vandermonde matrix `vandermondeTranspose x` (`(i, j) ↦ x j ^ i`) and the function-augmented matrix `vandermondeAugmented x f` replacing the top-degree row `Fin.last n` by `j ↦ f (x j)`, together with determinant nonvanishing, strict positivity for strictly increasing nodes over a strictly ordered field, and the Laplace-expansion identity `(vandermondeAugmented x f).det = (vandermondeTranspose x).det * dividedDiff Finset.univ x f`.
4. **Gilányi–Páles simplex divided-difference identity (`sum_perm_dividedDiff_simplexNodes`)**: over a strictly ordered field `K`, for strictly positive steps `h : Fin n → K`, summing the divided difference of `f` over all `n!` permuted simplex node tuples `simplexNodes x (h ∘ σ)` equals `TauCeti.fwdDiffList (List.ofFn h) f x / ∏ i, h i`, specializing for uniform steps to `(fwdDiff h₀)^[n] f x / ((Nat.factorial n : K) * h₀ ^ n)` (`dividedDiff_uniform_eq_fwdDiff_iter`).
5. **Non-vacuity and sharpness witnesses**: concrete witnesses on `ℚ` for `n = 2` with distinct positive steps `![1, 2]` and `f t = t ^ 3`, and a counterexample with `h = ![1, -1]` (`∑ i, h i = 0`) showing that positivity of the steps cannot be weakened to `h i ≠ 0`.

**Main declarations**

- `FiniteDifference.simplexNodes`, `FiniteDifference.simplexNodes_def`, `FiniteDifference.simplexNodes_zero`, `FiniteDifference.simplexNodes_last`, `FiniteDifference.simplexNodes_succ`, `FiniteDifference.simplexNodes_comp_succ`, `FiniteDifference.simplexNodes_comp_castSucc`, `FiniteDifference.simplexNodes_const`, `FiniteDifference.simplexNodes_strictMono`: simplex partial-sum nodes and their algebraic and monotonicity API.
- `FiniteDifference.fwdDiffList_ofFn_comp_perm`, `FiniteDifference.fwdDiff_fwdDiffList_ofFn_succAbove`, `FiniteDifference.fwdDiffList_ofFn_const`, `FiniteDifference.fwdDiffList_ofFn_eq_sum_powerset`: permutation symmetry, `Fin.succAbove` step extraction, constant-tuple iteration, and powerset expansion for `TauCeti.fwdDiffList`.
- `FiniteDifference.vandermondeTranspose`, `FiniteDifference.vandermondeTranspose_def`, `FiniteDifference.vandermondeTranspose_apply`, `FiniteDifference.vandermonde_transpose_eq`, `FiniteDifference.vandermondeAugmented`, `FiniteDifference.vandermondeAugmented_def`, `FiniteDifference.vandermondeAugmented_apply`, `FiniteDifference.det_vandermondeTranspose`, `FiniteDifference.det_vandermondeTranspose_ne_zero`, `FiniteDifference.det_vandermondeTranspose_pos`, `FiniteDifference.det_vandermondeAugmented_eq_mul_dividedDiff`, `FiniteDifference.det_vandermondeAugmented_div_det_eq_dividedDiff`: transposed and function-augmented Vandermonde matrices and determinant-ratio formulas for `dividedDiff`.
- `FiniteDifference.sum_perm_dividedDiff_simplexNodes`, `FiniteDifference.dividedDiff_uniform_eq_fwdDiff_iter`: Gilányi–Páles simplex divided-difference permutation sum identity and uniform-step specialization.
- `FiniteDifference.exists_sum_perm_dividedDiff_simplexNodes_rat`, `FiniteDifference.exists_sum_perm_dividedDiff_simplexNodes_ne_rat`: active non-vacuity and step-positivity sharpness witnesses on `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Proves permutation symmetry of mixed forward differences, Vandermonde determinant-ratio formula for Newton divided differences, the Gilanyi-Pales permutation-sum identity on simplex nodes, and uniform-grid reduction. (6 declarations; Gilányi & Páles 2008)

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Gilányi & Páles 2008](https://doi.org/10.7153/mia-11-19), *On convex functions of higher order*


### Staggered 1D Finite-Difference Operators, Augmented Saddle Elimination, and Velocity SBP

`PaperLib.NumericalAnalysis.FiniteDifference.StaggeredBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/StaggeredBlock.lean) · 97 public theorems · 16 definitions · 1,375 lines

This module develops four reusable discrete numerical-analysis building blocks:

1. **Staggered 1D periodic finite-difference operators on `ZMod N`**: forward staggered gradient `NumericalAnalysis.staggeredGrad`, backward staggered divergence `NumericalAnalysis.staggeredDiv1D`, staggered Laplacian `NumericalAnalysis.staggeredLaplacian`, face average `NumericalAnalysis.faceAvg`, and variable-coefficient elliptic operator `NumericalAnalysis.varCoeffEllipticOp`, together with linearity, discrete conservation, summation by parts, matrix realizations (`staggeredGradMatrix`, `staggeredDivMatrix`, `staggeredLaplacianMatrix`, `varCoeffEllipticMatrix`), bridging to `Matrix.periodicLaplacian`, symmetry, positive semidefiniteness, and exact constant-kernel characterization.
2. **Exact `3 × 3 ↔ 2 × 2` augmented block elimination and uniform non-degeneracy**: `NumericalAnalysis.augmentedBlock3x3` and `NumericalAnalysis.reducedBlock2x2` over any finite index type `ι`, exact Schur-style elimination valid uniformly for all `(M, dt, T0, eta, lam)`, uniform invertibility (`IsUnit`) for positive-definite `-Δ` and `-A` across `M ∈ [-1, 1]` and `lam ∈ ℝ` (including the singular limit `(M, lam) = (0, 0)`), the unconditional incompressible-quasineutral `(M, lam) = (0, 0)` specialization requiring no condition on `T0` or `dt`, and periodic zero-mean uniqueness on `ZMod N`.
3. **Discrete trapezoidal quadrature and 1D Lax–Friedrichs velocity summation by parts**: `NumericalAnalysis.velNode`, `NumericalAnalysis.trapWeight`, `NumericalAnalysis.trapQuad`, `NumericalAnalysis.lfVelFlux`, and `NumericalAnalysis.lfVelDiv` on `Fin (N + 2)`, with exact linearity, stability bound, zeroth-moment boundary-flux conservation, and exact first-moment summation-by-parts identity recovering `-E * trapQuad dv g` plus telescoping dissipation and boundary fluxes.
4. **Concrete non-vacuity and sharpness witnesses** on `ZMod 3`, `Fin 2`, and `Fin 4`.

**Main declarations**

- `NumericalAnalysis.staggeredGrad`, `NumericalAnalysis.staggeredDiv1D`, `NumericalAnalysis.staggeredLaplacian`, `NumericalAnalysis.faceAvg`, `NumericalAnalysis.varCoeffEllipticOp`: 1D periodic staggered difference operators and variable-coefficient elliptic operator on `ZMod N`.
- `NumericalAnalysis.sum_staggeredDiv_eq_zero`, `NumericalAnalysis.sum_staggeredLaplacian_eq_zero`, `NumericalAnalysis.sum_varCoeffEllipticOp_eq_zero`, `NumericalAnalysis.dotProduct_staggeredDiv_eq_neg_dotProduct_staggeredGrad`: discrete conservation and integration by parts.
- `NumericalAnalysis.staggeredGradMatrix`, `NumericalAnalysis.staggeredDivMatrix`, `NumericalAnalysis.staggeredLaplacianMatrix`, `NumericalAnalysis.varCoeffEllipticMatrix`, `NumericalAnalysis.staggeredDivMatrix_eq_neg_transpose_staggeredGradMatrix`, `NumericalAnalysis.staggeredLaplacianMatrix_eq_mul`, `NumericalAnalysis.staggeredLaplacianMatrix_eq_neg_inv_sq_smul_periodicLaplacian`, `NumericalAnalysis.varCoeffEllipticMatrix_eq_mul`, `NumericalAnalysis.isSymm_varCoeffEllipticMatrix`, `NumericalAnalysis.dotProduct_neg_varCoeffEllipticMatrix_mulVec`, `NumericalAnalysis.posSemidef_neg_varCoeffEllipticMatrix`, `NumericalAnalysis.neg_varCoeffEllipticMatrix_mulVec_eq_zero_iff`: matrix factorizations, Dirichlet-energy identity, positive semidefiniteness, and constant-kernel theorem.
- `NumericalAnalysis.augmentedBlock3x3`, `NumericalAnalysis.reducedBlock2x2`, `NumericalAnalysis.augmentedBlock3x3_mulVec_iff`, `NumericalAnalysis.reducedBlock2x2_mulVec_iff`, `NumericalAnalysis.augmentedBlock3x3_iff_reducedBlock2x2`, `NumericalAnalysis.isUnit_reducedBlock2x2_of_posDef`, `NumericalAnalysis.isUnit_augmentedBlock3x3_of_posDef`, `NumericalAnalysis.isUnit_reducedBlock2x2_zero`, `NumericalAnalysis.isUnit_augmentedBlock3x3_zero`, `NumericalAnalysis.augmentedBlock3x3_periodic_zeroMean_unique`: exact block elimination and uniform non-degeneracy across low-Mach and quasineutral parameters.
- `NumericalAnalysis.velNode`, `NumericalAnalysis.trapWeight`, `NumericalAnalysis.trapQuad`, `NumericalAnalysis.lfVelFlux`, `NumericalAnalysis.lfVelDiv`, `NumericalAnalysis.abs_trapQuad_le`, `NumericalAnalysis.trapQuad_lfVelDiv`, `NumericalAnalysis.trapQuad_vel_mul_lfVelDiv`: discrete trapezoidal quadrature and exact Lax–Friedrichs velocity-space summation by parts.

**Literature-linked results**

- *theorem, close match* — Proves exact staggered adjointness div = -grad^T, negative semidefiniteness of variable-coefficient staggered elliptic matrices, exact 3x3 &lt;-> 2x2 augmented saddle-block equivalence and invertibility, and discrete Lax-Friedrichs velocity SBP. (9 declarations; Strand 1994)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Nicolaides 1992](https://doi.org/10.1137/0729003), *Direct Discretization of Planar Div-Curl Problems*; [Strand 1994](https://doi.org/10.1006/jcph.1994.1005), *Summation by Parts for Finite Difference Approximations for d/dx*


### Staggered Fourth-Order Finite-Difference Operators (1D and 2D Periodic Grids)

`PaperLib.NumericalAnalysis.FiniteDifference.StaggeredFourthOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/StaggeredFourthOrder.lean) · 49 public theorems · 7 definitions · 972 lines

This module develops staggered fourth-order finite-difference operators in continuous, one-dimensional periodic, and two-dimensional periodic Kronecker-product settings, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, and `Quot.sound`):

1. **Continuous staggered fourth-order stencil (`PaperLib.Matrix.staggered4Stencil`)**: the canonical four-point staggered weights `1/24`, `-9/8`, `9/8`, `-1/24` at half-integer offsets `x - 3h/2`, `x - h/2`, `x + h/2`, `x + 3h/2`; linearity, polynomial exactness on affine and cubic functions, fifth-order Taylor remainder error bound `|staggered4Stencil f h x - deriv f x| ≤ (3 / 512) * M₅ * h^4`, and leading-order sharpness on `t ↦ t^5`.
2. **One-dimensional periodic staggered fourth-order differentiation matrices** on `ZMod N`: `PaperLib.Matrix.staggered4DiffPlus N h` (forward half-cell shift `i + 1/2`) and `PaperLib.Matrix.staggered4DiffMinus N h` (backward half-cell shift `i - 1/2`), defined uniformly for all `N : ℕ`; exact matrix-vector stencil actions, skew-adjointness `staggered4DiffMinus N h = -(staggered4DiffPlus N h)ᵀ` uniformly for all `N` and `h`, commutativity, constant-vector annihilation, and $\ell^2$ operator-norm bounds `∑ i, (D *ᵥ u) i ^ 2 ≤ (7 / 3 * |h⁻¹|) ^ 2 * ∑ i, u i ^ 2`.
3. **Two-dimensional periodic rectangular staggered operators** on `ZMod Nx × ZMod Ny`: `PaperLib.Matrix.staggered4DiffPlusX`, `PaperLib.Matrix.staggered4DiffPlusY`, `PaperLib.Matrix.staggered4DiffMinusX`, and `PaperLib.Matrix.staggered4DiffMinusY` via Kronecker products with `1`, directional stencil actions, negative-transpose relations, full pairwise commutativity, constant-vector annihilation, and $\ell^2$ energy bounds.

**Main definitions**

- `PaperLib.Matrix.staggered4Stencil`: continuous four-point staggered fourth-order difference stencil.
- `PaperLib.Matrix.staggered4DiffPlus`, `PaperLib.Matrix.staggered4DiffMinus`: 1D periodic forward and backward staggered fourth-order differentiation matrices on `ZMod N`.
- `PaperLib.Matrix.staggered4DiffPlusX`, `PaperLib.Matrix.staggered4DiffPlusY`, `PaperLib.Matrix.staggered4DiffMinusX`, `PaperLib.Matrix.staggered4DiffMinusY`: 2D periodic directional staggered fourth-order differentiation matrices on `ZMod Nx × ZMod Ny`.

**Main results**

- `PaperLib.Matrix.staggered4Stencil_add`, `PaperLib.Matrix.staggered4Stencil_smul`, `PaperLib.Matrix.staggered4Stencil_const`, `PaperLib.Matrix.staggered4Stencil_affine`, `PaperLib.Matrix.staggered4Stencil_cubic`: linearity and cubic polynomial exactness of the continuous stencil.
- `PaperLib.Matrix.abs_staggered4Stencil_sub_deriv_le`: fourth-order Taylor truncation error bound for $C^5$ functions.
- `PaperLib.Matrix.staggered4DiffMinus_eq_neg_transpose`, `PaperLib.Matrix.staggered4DiffPlus_mulVec`, `PaperLib.Matrix.staggered4DiffMinus_mulVec`, `PaperLib.Matrix.staggered4DiffPlus_mul_staggered4DiffMinus_comm`, `PaperLib.Matrix.sum_sq_staggered4DiffPlus_mulVec_le`, `PaperLib.Matrix.sum_sq_staggered4DiffMinus_mulVec_le`: 1D periodic skew-adjointness, stencil actions, commutativity, and sharp $\ell^2$ bounds.
- `PaperLib.Matrix.staggered4DiffMinusX_eq_neg_transpose`, `PaperLib.Matrix.staggered4DiffMinusY_eq_neg_transpose`, `PaperLib.Matrix.staggered4DiffPlusX_mulVec`, `PaperLib.Matrix.staggered4DiffPlusY_mulVec`, `PaperLib.Matrix.staggered4DiffMinusX_mulVec`, `PaperLib.Matrix.staggered4DiffMinusY_mulVec`, `PaperLib.Matrix.staggered4DiffPlusX_mul_staggered4DiffPlusY_comm`, `PaperLib.Matrix.sum_sq_staggered4DiffPlusX_mulVec_le`, `PaperLib.Matrix.sum_sq_staggered4DiffPlusY_mulVec_le`, `PaperLib.Matrix.sum_sq_staggered4DiffMinusX_mulVec_le`, `PaperLib.Matrix.sum_sq_staggered4DiffMinusY_mulVec_le`: 2D periodic Kronecker identities, skew-adjointness, full pairwise commutativity, and $\ell^2$ energy bounds.

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*


### Staggered Leapfrog Time-Integration, Energy Conservation, and CFL Stability

`PaperLib.NumericalAnalysis.FiniteDifference.StaggeredLeapfrog` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/StaggeredLeapfrog.lean) · 24 public theorems · 9 definitions · 787 lines

Domain-agnostic matrix theory for staggered leapfrog (Yee / Virieux / Verlet-style) hyperbolic time-stepping on finite index sets `ι₁` (velocity-like degrees of freedom) and `ι₂` (pressure/stress-like degrees of freedom) coupled by a matrix `G : Matrix ι₁ ι₂ ℝ` with symmetric mass matrices `Mv : Matrix ι₁ ι₁ ℝ` and `Mp : Matrix ι₂ ι₂ ℝ`, formalized unconditionally under standard Lean axioms:

1. **Single-step and trajectory predicates (`PaperLib.NumericalAnalysis.IsStaggeredLeapfrogStep`, `PaperLib.NumericalAnalysis.IsStaggeredLeapfrogTrajectory`)**: the implicit/explicit mass-matrix leapfrog relation `Mv *ᵥ (vNext - vPrev) = dt • (G *ᵥ pCur)` and `Mp *ᵥ (pNext - pCur) = dt • (-(Gᵀ *ᵥ vNext) + s)`, together with explicit diagonal-weight stepping `PaperLib.NumericalAnalysis.staggeredLeapfrogStep` and proof that it satisfies the predicate whenever all diagonal entries are nonzero.
2. **Staggered discrete energy and exact forcing balance**: `PaperLib.NumericalAnalysis.staggeredLeapfrogEnergy Mv Mp v pCur pNext` defined as `(1/2) * (v ⬝ᵥ (Mv *ᵥ v) + pCur ⬝ᵥ (Mp *ᵥ pNext))`, proving the exact step-change identity `2 * (E_{n+1/2} - E_{n-1/2}) = dt * p_n ⬝ᵥ (s_n + s_{n-1})` for general symmetric `Mv, Mp` (`PaperLib.NumericalAnalysis.staggeredLeapfrogEnergy_step_eq`) and exact unforced conservation `E_{n+1/2} = E_{0+1/2}` (`PaperLib.NumericalAnalysis.staggeredLeapfrogEnergy_conserved`).
3. **Symmetric midpoint quadratic-form identity and CFL positive definiteness**: expressing `staggeredLeapfrogEnergy` identically as a quadratic form in `v_{n+1/2}` and `pMid = (1/2) • (p_n + p_{n+1})` via the Schur-complement matrix `Mv - (dt^2 / 4) • (G * MpInv * Gᵀ)` (`PaperLib.NumericalAnalysis.staggeredLeapfrogEnergy_eq_midpoint_form`), proving strict energy positivity and nonnegativity under the CFL condition `(Mv - (dt^2 / 4) • (G * MpInv * Gᵀ)).PosDef` and `Mp.PosDef`.
4. **In-place vs out-of-place update equivalence**: explicit proof (`PaperLib.NumericalAnalysis.staggeredLeapfrog_inPlace_eq_rhs`) that computing intermediate right-hand side arrays `(Rv, Rp)` versus updating `v` in place and then using the updated `v` to update `p` produces identical trajectories.

**Main definitions**

- `PaperLib.NumericalAnalysis.IsStaggeredLeapfrogStep`: single-step staggered leapfrog relation.
- `PaperLib.NumericalAnalysis.IsStaggeredLeapfrogTrajectory`: multi-step staggered leapfrog trajectory predicate.
- `PaperLib.NumericalAnalysis.staggeredLeapfrogStepV`, `PaperLib.NumericalAnalysis.staggeredLeapfrogStepP`, `PaperLib.NumericalAnalysis.staggeredLeapfrogStep`, `PaperLib.NumericalAnalysis.staggeredLeapfrogTraj`: explicit diagonal-mass staggered leapfrog updates and trajectories.
- `PaperLib.NumericalAnalysis.staggeredLeapfrogEnergy`: staggered discrete energy functional.
- `PaperLib.NumericalAnalysis.staggeredLeapfrogRhsStep`, `PaperLib.NumericalAnalysis.staggeredLeapfrogRhsTraj`: out-of-place temporary-RHS updates and trajectories.

**Main results**

- `PaperLib.NumericalAnalysis.isStaggeredLeapfrogStep_staggeredLeapfrogStep`, `PaperLib.NumericalAnalysis.isStaggeredLeapfrogTrajectory_staggeredLeapfrogTraj`: diagonal explicit schemes realize the abstract leapfrog step and trajectory predicates.
- `PaperLib.NumericalAnalysis.staggeredLeapfrogEnergy_step_eq`, `PaperLib.NumericalAnalysis.staggeredLeapfrogEnergy_step_eq_of_traj`, `PaperLib.NumericalAnalysis.staggeredLeapfrogEnergy_conserved`: exact forced energy balance and unforced discrete energy conservation.
- `PaperLib.NumericalAnalysis.staggeredLeapfrogEnergy_eq_midpoint_form`, `PaperLib.NumericalAnalysis.staggeredLeapfrogEnergy_eq_midpoint_form_of_traj`, `PaperLib.NumericalAnalysis.staggeredLeapfrogEnergy_nonneg_of_cfl`, `PaperLib.NumericalAnalysis.staggeredLeapfrogEnergy_pos_of_cfl`: midpoint Schur-complement identity and CFL energy nonnegativity / strict positivity.
- `PaperLib.NumericalAnalysis.staggeredLeapfrog_inPlace_eq_rhs`, `PaperLib.NumericalAnalysis.staggeredLeapfrog_inPlace_traj_eq`: equivalence between in-place and temporary-RHS updates.

**Literature-linked results**

- *theorem, exact match* — Proves exact discrete leapfrog energy conservation, midpoint-form identity, energy nonnegativity and positive definiteness under the sharp CFL condition, and equivalence with RHS-form updates. (6 declarations; Cohen 2002)

**Sources**: [Cohen 2002](https://doi.org/10.1007/978-3-662-04823-8), *Higher-Order Numerical Methods for Transient Wave Equations*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*


### Staggered Half-Grid Operators, Smoothness, Product Rules, and Uniform Nodes

`PaperLib.NumericalAnalysis.FiniteDifference.StaggeredMesh.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/StaggeredMesh/Basic.lean) · 61 public theorems · 10 definitions · 417 lines

This module defines the fundamental 1D staggered half-grid operators on `ℝ → ℝ` at uniform step size `h`:

1. Half-step coordinate shifts `halfShiftPos`, `halfShiftNeg` and translation operators `staggeredShiftPos`, `staggeredShiftNeg`.
2. Staggered midpoint average `staggeredAvg` ($A_h u(x) = \frac{1}{2}(u(x+h/2)+u(x-h/2))$) and central divided difference `staggeredDiff` ($D_h u(x) = (u(x+h/2)-u(x-h/2))/h$).
3. Linearity (`add`, `sub`, `const_mul`, `const` and iterated linearity), commutation, `ContDiff` and `iteratedDeriv` commutation, product rules (`staggeredAvg_mul`, `staggeredDiff_mul`, `staggeredDiff_mul_shiftNeg`, `staggeredDiff_mul_shiftPos`), quadratic identities, double-average vs. second-difference identity, and pointwise Jensen square inequality `sq_staggeredAvg_le`.
4. Uniform primal nodes `uniformStaggeredNode`, dual midpoints `uniformStaggeredMid`, and finite uniform grid sets `uniformStaggeredPrimal` and `uniformStaggeredDual`.

**Main declarations**

- `NumericalAnalysis.halfShiftPos`, `NumericalAnalysis.halfShiftNeg`, `NumericalAnalysis.staggeredShiftPos`, `NumericalAnalysis.staggeredShiftNeg`, `NumericalAnalysis.staggeredAvg`, `NumericalAnalysis.staggeredDiff`.
- `NumericalAnalysis.staggeredAvg_mul`, `NumericalAnalysis.staggeredDiff_mul`, `NumericalAnalysis.staggeredAvg_sq_sub_staggeredDiff_sq`, `NumericalAnalysis.sq_staggeredAvg_le`, `NumericalAnalysis.staggeredDiff_mul_shiftNeg`, `NumericalAnalysis.staggeredDiff_mul_shiftPos`, `NumericalAnalysis.two_mul_staggeredShiftPos_mul_staggeredDiff`, `NumericalAnalysis.two_mul_staggeredShiftNeg_mul_staggeredDiff`.
- `NumericalAnalysis.uniformStaggeredNode`, `NumericalAnalysis.uniformStaggeredMid`, `NumericalAnalysis.uniformStaggeredPrimal`, `NumericalAnalysis.uniformStaggeredDual`.

**Literature-linked results**

- *theorem, exact match* — Proves operator commutation, smoothness and derivative commutation, discrete Leibniz product rules for A_h and D_h, quadratic identities, and pointwise Jensen square inequality. (9 declarations; Morinishi, Lund, Vasilyev & Moin 1998)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Gustafsson, Kreiss & Oliger 2013](https://doi.org/10.1002/9781118548448), *Time-Dependent Problems and Difference Methods*; [Morinishi, Lund, Vasilyev & Moin 1998](https://doi.org/10.1006/jcph.1998.5962), *Fully Conservative Higher Order Finite Difference Schemes for Incompressible Flow*


### Primal–Dual Finite Grids, Regularity, and Discrete Summation by Parts

`PaperLib.NumericalAnalysis.FiniteDifference.StaggeredMesh.SummationByParts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/StaggeredMesh/SummationByParts.lean) · 39 public theorems · 8 definitions · 1,024 lines

This module develops primal–dual staggered grid geometry and discrete summation-by-parts (SBP) identities in space and time, proved unconditionally under standard Lean axioms:

1. **Primal–dual mesh geometry and regularity** (`gridDualStar`, `gridDualPrime`, `gridClosure`, `gridInteriorDual`, `gridBoundary`, `IsRegularGrid`, `staggeredNormal`, `staggeredTrace`): characterization of regular grids $\widetilde{\overline{W}} = W$, boundary normals, and traces.
2. **Spatial SBP with explicit boundary defects and gap counterexamples**: `sum_mul_staggeredAvg_defect`, `sum_mul_staggeredDiff_defect`, regular spatial SBP theorems `sum_mul_staggeredAvg` and `sum_mul_staggeredDiff`, specialization to uniform interval grids `uniformStaggeredPrimal` / `uniformStaggeredDual`, and sharp counterexamples `not_isRegularGrid_gapTwo`, `sum_mul_staggeredAvg_gapTwo_ne`, `sum_mul_staggeredDiff_gapTwo_ne`.
3. **Uniform-grid discrete time SBP**: all five staggered time summation-by-parts identities across primal nodes $\tau_n$ and dual midpoints $\tau_{k+1/2}$.

**Main definitions**

- `NumericalAnalysis.gridDualStar`, `NumericalAnalysis.gridDualPrime`: dual star mesh $W^* = s_-(W) \cup s_+(W)$ and dual prime mesh $W' = s_-(W) \cap s_+(W)$.
- `NumericalAnalysis.gridClosure`, `NumericalAnalysis.gridInteriorDual`, `NumericalAnalysis.gridBoundary`: primal closure $\overline{W} = (W^*)^*$, dual interior $\widetilde{W} = (W')'$, and mesh boundary $\partial W = \overline{W} \setminus W$.
- `NumericalAnalysis.IsRegularGrid`: regularity predicate $\widetilde{\overline{W}} = W$.
- `NumericalAnalysis.staggeredNormal`, `NumericalAnalysis.staggeredTrace`: outward unit normal and boundary trace relative to $W^*$.

**Main results**

- `NumericalAnalysis.sum_mul_staggeredAvg_defect`, `NumericalAnalysis.sum_mul_staggeredAvg`, `NumericalAnalysis.sum_mul_staggeredDiff_defect`, `NumericalAnalysis.sum_mul_staggeredDiff`: defect-explicit and regular-mesh spatial SBP identities for `staggeredAvg` and `staggeredDiff`.
- `NumericalAnalysis.gridInteriorDual_uniformStaggeredPrimal`, `NumericalAnalysis.gridDualStar_uniformStaggeredPrimal`, `NumericalAnalysis.gridClosure_uniformStaggeredPrimal`, `NumericalAnalysis.gridBoundary_uniformStaggeredPrimal`, `NumericalAnalysis.isRegularGrid_uniformStaggeredPrimal`, `NumericalAnalysis.staggeredNormal_uniformStaggeredPrimal_left`, `NumericalAnalysis.staggeredNormal_uniformStaggeredPrimal_right`, `NumericalAnalysis.staggeredTrace_uniformStaggeredPrimal_left`, `NumericalAnalysis.staggeredTrace_uniformStaggeredPrimal_right`: uniform interval grid regularity, boundary normals, and boundary traces.
- `NumericalAnalysis.not_isRegularGrid_gapTwo`, `NumericalAnalysis.sum_mul_staggeredAvg_gapTwo_ne`, `NumericalAnalysis.sum_mul_staggeredDiff_gapTwo_ne`: sharp gapped-mesh counterexamples showing regularity is necessary for unregularized spatial SBP.
- `NumericalAnalysis.sum_mul_staggeredShiftNeg_uniform`, `NumericalAnalysis.sum_mul_staggeredShiftPos_uniform`, `NumericalAnalysis.sum_mul_staggeredDiff_uniform`, `NumericalAnalysis.sum_staggeredShiftNeg_mul_staggeredDiff_uniform`, `NumericalAnalysis.sum_staggeredShiftPos_mul_staggeredDiff_dual_uniform`: uniform-grid discrete temporal SBP identities.

**Literature-linked results**

- *theorem, close match* — Proves spatial staggered summation-by-parts identities with boundary traces for regular grids, explicit defect formulas and gap counterexamples, and all five uniform-grid discrete time SBP identities. (11 declarations; Kreiss & Scherer 1974)

**Sources**: [Gustafsson, Kreiss & Oliger 2013](https://doi.org/10.1002/9781118548448), *Time-Dependent Problems and Difference Methods*; [Gustafsson 2007](https://doi.org/10.1007/978-3-540-74993-6), *High Order Difference Methods for Time Dependent PDE*; [Strand 1994](https://doi.org/10.1006/jcph.1994.1005), *Summation by Parts for Finite Difference Approximations for d/dx*; [Kreiss & Scherer 1974](https://doi.org/10.1016/b978-0-12-208350-1.50012-1), *Finite Element and Finite Difference Methods for Hyperbolic Partial Differential Equations*


### Integral Taylor Remainders and Arbitrary-Order Consistency of Staggered Operators

`PaperLib.NumericalAnalysis.FiniteDifference.StaggeredMesh.Taylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/StaggeredMesh/Taylor.lean) · 14 public theorems · 0 definitions · 528 lines

This module establishes explicit interval-integral remainder formulas and sharp $O(h^2)$ pointwise consistency estimates under standard Lean axioms for staggered averages, staggered central differences, and arbitrary iterated compositions $(A_h)^m (D_h)^n u$:

1. **Integral Taylor remainders** (`PaperLib.NumericalAnalysis.staggeredDiff_eq_intervalIntegral`, `PaperLib.NumericalAnalysis.staggeredAvg_sub_eq_intervalIntegral`, `PaperLib.NumericalAnalysis.staggeredDiff_sub_deriv_eq_intervalIntegral`).
2. **One-step stability and error bounds** (`PaperLib.NumericalAnalysis.abs_staggeredAvg_le`, `PaperLib.NumericalAnalysis.abs_staggeredDiff_le`, `PaperLib.NumericalAnalysis.abs_staggeredAvg_sub_le`, `PaperLib.NumericalAnalysis.abs_staggeredDiff_sub_deriv_le`) with sharp constants $1/8$ and $1/24$, attained on $y \mapsto y^2$ and $y \mapsto y^3$.
3. **Arbitrary-order iterated bounds and consistency**: `PaperLib.NumericalAnalysis.abs_staggeredAvg_iterate_le`, `PaperLib.NumericalAnalysis.abs_staggeredDiff_iterate_le`, `PaperLib.NumericalAnalysis.abs_staggeredAvg_iterate_sub_le`, `PaperLib.NumericalAnalysis.abs_staggeredDiff_iterate_sub_iteratedDeriv_le`, `PaperLib.NumericalAnalysis.abs_staggeredAvg_iterate_staggeredDiff_iterate_sub_iteratedDeriv_le`

**Main results**

- `PaperLib.NumericalAnalysis.staggeredDiff_eq_intervalIntegral`, `PaperLib.NumericalAnalysis.staggeredAvg_sub_eq_intervalIntegral`, `PaperLib.NumericalAnalysis.staggeredDiff_sub_deriv_eq_intervalIntegral`.
- `PaperLib.NumericalAnalysis.abs_staggeredAvg_le`, `PaperLib.NumericalAnalysis.abs_staggeredDiff_le`, `PaperLib.NumericalAnalysis.abs_staggeredAvg_sub_le`, `PaperLib.NumericalAnalysis.abs_staggeredDiff_sub_deriv_le`.
- `PaperLib.NumericalAnalysis.abs_staggeredAvg_iterate_le`, `PaperLib.NumericalAnalysis.abs_staggeredDiff_iterate_le`, `PaperLib.NumericalAnalysis.abs_staggeredAvg_iterate_sub_le`, `PaperLib.NumericalAnalysis.abs_staggeredDiff_iterate_sub_iteratedDeriv_le`, `PaperLib.NumericalAnalysis.abs_staggeredAvg_iterate_staggeredDiff_iterate_sub_iteratedDeriv_le`
- `PaperLib.NumericalAnalysis.staggeredAvg_sq_zero`, `PaperLib.NumericalAnalysis.staggeredDiff_cube_zero`.

**Literature-linked results**

- *theorem, exact match* — Proves explicit interval-integral Taylor remainders and sharp O(h^2) pointwise consistency bounds for staggered averages, staggered central differences, and arbitrary iterated compositions A_h^m D_h^n. (8 declarations; LeVeque 2007)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Gustafsson, Kreiss & Oliger 2013](https://doi.org/10.1002/9781118548448), *Time-Dependent Problems and Difference Methods*


### Staggered Fourth-Order Padé Preconditioners and Block-Curl Estimates

`PaperLib.NumericalAnalysis.FiniteDifference.StaggeredPade` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/StaggeredPade.lean) · 28 public theorems · 4 definitions · 809 lines

This module develops reusable finite-difference matrix infrastructure on top of `PaperLib.NumericalAnalysis.FiniteDifference.DirichletLaplacian` and `PaperLib.NumericalAnalysis.FiniteDifference.PeriodicLaplacian` (all results are proved unconditionally under standard Lean axioms):

1. **Symmetric and periodic fourth-order staggered Padé operators**: `Matrix.staggeredPadeSymm` on `Fin m` and `Matrix.periodicStaggeredPade` on `ZMod N`, their unconditional positive definiteness, Rayleigh quotient coercivity `5 / 6 ≤ λ_min`, and uniform inverse operator-norm bound `‖A⁻¹‖ ≤ 6 / 5` (strict `< 6 / 5` for Dirichlet, exact `= 6 / 5` on `ZMod 2`).
2. **Staggered forward differences, Kronecker `ℓ²` norms, and block-curl operator norm**: `Matrix.staggeredForwardDiff` with `‖D₁‖ ≤ 2 / |h|`, rectangular Kronecker `ℓ²` norm bounds `‖A ⊗ₖ 1‖ ≤ ‖A‖` and `‖1 ⊗ₖ B‖ ≤ ‖B‖`, `Matrix.blockCurlMatrix`, the discrete Lagrange identity equating `‖curl u‖₂² + ‖div* u‖₂²` under commutation `X * Yᵀ = Yᵀ * X`, etc., and the universal bound `‖blockCurlMatrix X Y Z‖ ≤ √(‖X‖² + ‖Y‖² + ‖Z‖²)`.
3. **Sharpness and counterexample witnesses**: Nyquist attainment `‖(periodicStaggeredPade 2)⁻¹‖ = 6 / 5`, strict Dirichlet bound on `Fin 2`, and a `Fin 2` non-commuting block-curl counterexample showing the commutation hypothesis is essential.

**Main definitions**

- `Matrix.staggeredPadeSymm`: symmetric tridiagonal fourth-order staggered Padé operator `(1 / 24) * tridiag(1, 22, 1)` on `Fin m`.
- `Matrix.periodicStaggeredPade`: periodic fourth-order staggered Padé operator `(1 / 24) • (24 • 1 - periodicLaplacian N)` on `ZMod N`.
- `Matrix.staggeredForwardDiff`: rectangular `(m - 1) × m` staggered forward finite-difference matrix `D₁`.
- `Matrix.blockCurlMatrix`: three-component discrete block curl matrix on `Fin 3 × ι`.

**Main results**

- `Matrix.isSymm_staggeredPadeSymm`, `Matrix.staggeredPadeSymm_eq_dstOneMatrix_mul_diagonal`, `Matrix.posDef_staggeredPadeSymm`, `Matrix.l2_opNorm_staggeredPadeSymm_inv_le`, `Matrix.l2_opNorm_staggeredPadeSymm_inv_lt`: DST-I spectral diagonalization, positive definiteness, and uniform inverse spectral bound `< 6 / 5` for `Matrix.staggeredPadeSymm`.
- `Matrix.isSymm_periodicStaggeredPade`, `Matrix.rayleigh_bounds_periodicStaggeredPade`, `Matrix.posDef_periodicStaggeredPade`, `Matrix.l2_opNorm_periodicStaggeredPade_inv_le`: Rayleigh coercivity `5 / 6` and inverse spectral norm `≤ 6 / 5` for `Matrix.periodicStaggeredPade`.
- `Matrix.staggeredForwardDiff_mulVec`, `Matrix.l2_opNorm_staggeredForwardDiff_le`, `Matrix.l2_opNorm_kronecker_one_le`, `Matrix.l2_opNorm_one_kronecker_le`: staggered forward difference and rectangular Kronecker `ℓ²` operator norm bounds.
- `Matrix.blockCurlMatrix_mulVec`, `Matrix.dotProduct_blockCurlMatrix_add_div_eq`, `Matrix.l2_opNorm_blockCurlMatrix_le`, `Matrix.l2_opNorm_blockCurlMatrix_kronecker_le`: discrete curl–divergence Lagrange identity and block-curl spectral norm bounds.
- `Matrix.l2_opNorm_periodicStaggeredPade_inv_two`, `Matrix.l2_opNorm_staggeredPadeSymm_inv_two_lt`, `Matrix.not_l2_opNorm_blockCurlMatrix_le_of_noncomm`: sharpness and counterexample witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves DST-I diagonalization, unconditional positive definiteness, Rayleigh coercivity >= 5/6, uniform inverse L2 norm bound &lt;= 6/5 (strict &lt; 6/5 for Dirichlet), and block-curl L2 operator-norm bounds. (10 declarations; Tyliszczak 2014)

**Sources**: [Gustafsson 2007](https://doi.org/10.1007/978-3-540-74993-6), *High Order Difference Methods for Time Dependent PDE*; [Nagarajan, Lele & Ferziger 2003](https://doi.org/10.1016/s0021-9991(03)00322-x), *A robust high-order compact method for large eddy simulation*; [Tyliszczak 2014](https://doi.org/10.1016/j.jcp.2014.07.043), *A high-order compact difference algorithm for half-staggered grids for laminar and turbulent incompressible flows*


### Symmetric Uniform Staggered-Grid Finite-Difference Weights

`PaperLib.NumericalAnalysis.FiniteDifference.StaggeredUniformStencil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/StaggeredUniformStencil.lean) · 16 public theorems · 4 definitions · 447 lines

This module develops the reduced odd-square Vandermonde system for symmetric uniform staggered-grid first-derivative stencils of arbitrary order `2L`, proves equivalence with the full `2L`-node shifted Vandermonde weight matrix, and derives closed-form benchmark weights for `L = 1, 2, 3`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.NumericalAnalysis.oddSqNode`: odd-square nodes `(2i + 1)^2` for `i : Fin L`.
- `PaperLib.NumericalAnalysis.staggeredUniformWeights`: reduced weight vector `b : Fin L → K` solving `(Matrix.vandermonde (oddSqNode L))ᵀ *ᵥ b = Pi.single ⟨0, hL⟩ 1`.
- `PaperLib.NumericalAnalysis.uniformStaggeredNodes`: symmetric `2L`-node uniform staggered grid `±(i + 1 / 2) Δx` centered at `0`.

**Main results**

- `PaperLib.NumericalAnalysis.oddSqNode_injective`, `PaperLib.NumericalAnalysis.isUnit_oddSqVandermondeTranspose`: injectivity of odd-square nodes and invertibility of the reduced `L × L` transposed Vandermonde system in characteristic zero.
- `PaperLib.NumericalAnalysis.sum_staggeredUniformWeights_mul_pow`, `PaperLib.NumericalAnalysis.staggeredUniformWeights_eq_of_moments`, `PaperLib.NumericalAnalysis.staggeredUniformWeights_eq_iff`, `PaperLib.NumericalAnalysis.sum_staggeredUniformWeights`: odd-square moment equations, uniqueness characterization, and unit weight sum.
- `PaperLib.NumericalAnalysis.uniformStaggeredNodes_pos`, `PaperLib.NumericalAnalysis.uniformStaggeredNodes_neg`, `PaperLib.NumericalAnalysis.uniformStaggeredNodes_rev`, `PaperLib.NumericalAnalysis.uniformStaggeredNodes_injective`: half-stencil evaluation, antisymmetry under index reversal, and injectivity for `Δx ≠ 0`.
- `PaperLib.NumericalAnalysis.vandermondeWeights_uniformStaggered_eq`: equivalence between the first-derivative row of the full `2L`-node Vandermonde weight matrix and the reduced odd-square weights `±b_i / ((2i + 1) Δx)`.
- `PaperLib.NumericalAnalysis.staggeredUniformWeights_one`, `PaperLib.NumericalAnalysis.staggeredUniformWeights_two`, `PaperLib.NumericalAnalysis.staggeredUniformWeights_three`: closed-form weights for `L = 1` (`1`), `L = 2` (`9/8, -1/8`), and `L = 3` (`75/64, -25/128, 3/128`).

**Literature-linked results**

- *theorem, exact match* — Proves invertibility of the reduced odd-square Vandermonde matrix, moment characterization, equivalence with the full 2L-node Vandermonde weight matrix, and explicit closed-form weights for L = 1, 2, 3. (8 declarations; Fornberg 1990)

**Sources**: [Fornberg 1996](https://doi.org/10.1017/cbo9780511626357), *A Practical Guide to Pseudospectral Methods*; [Fornberg 1990](https://doi.org/10.1137/0727052), *High-Order Finite Differences and the Pseudospectral Method on Staggered Grids*


### Finite-Difference Stencils, Lagrange Interpolation, and Fornberg Differentiation Matrices

`PaperLib.NumericalAnalysis.FiniteDifference.Stencil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/Stencil.lean) · 45 public theorems · 5 definitions · 778 lines

This module develops the algebraic and analytic theory of nodal polynomial interpolation, bounded-degree polynomial differentiation, finite Taylor shifts, and Fornberg arbitrary-order finite-difference differentiation matrices on an arbitrary finite stencil of pairwise distinct nodes `x : ι → K`.

**Main declarations**

- `NumericalAnalysis.polyEvalLinearMap`: nodal evaluation linear map from `Polynomial.degreeLT K (Fintype.card ι)` to `ι → K`.
- `NumericalAnalysis.lagrangeInterpLinearMap`: Lagrange interpolation linear map from `ι → K` to `Polynomial.degreeLT K (Fintype.card ι)`, backed by `NumericalAnalysis.degree_lagrange_interpolate_lt`.
- `NumericalAnalysis.polyEvalLinearEquiv`: the `K`-linear isomorphism between `Polynomial.degreeLT K (Fintype.card ι)` and `ι → K` on any injective stencil.
- `NumericalAnalysis.lagrangeInterpLinearMap_eval_node`, `NumericalAnalysis.lagrangeInterpLinearMap_polyEval`, `NumericalAnalysis.polyEvalLinearMap_lagrangeInterp`, `NumericalAnalysis.lagrangeInterpLinearMap_eq_sum_basis`, and `NumericalAnalysis.lagrangeInterpLinearMap_derivative_iterate_eval`: fundamental interpolation and basis-differentiation identities.
- `NumericalAnalysis.polyDerivLinearMap`, `NumericalAnalysis.polyDerivLinearMap_pow_apply`, `NumericalAnalysis.polyDerivLinearMap_pow_eq_zero`, and `NumericalAnalysis.isNilpotent_polyDerivLinearMap`: the nilpotent differentiation endomorphism on `Polynomial.degreeLT K n`.
- `NumericalAnalysis.iteratedDeriv_polynomial_eval`: analytic-algebraic bridge equating `iteratedDeriv k` of polynomial evaluation over a nontrivially normed field with iterated formal polynomial differentiation.
- `NumericalAnalysis.polynomial_eval_add_eq_sum_derivative`: exact finite Taylor shift formula for polynomials of degree `< n` over a characteristic-zero field.
- `NumericalAnalysis.fornbergDiffMatrix`: the `k`-th order Fornberg finite-difference differentiation matrix `D_x^{(k)}` with `(i, j)`-entry `(Polynomial.derivative^[k] (Lagrange.basis Finset.univ x j)).eval (x i)`.
- `NumericalAnalysis.fornbergDiffMatrix_mulVec_eval`, `NumericalAnalysis.fornbergDiffMatrix_mulVec_polyEval`, `NumericalAnalysis.toLin'_fornbergDiffMatrix`, and `NumericalAnalysis.eq_fornbergDiffMatrix_of_mulVec_pow`: polynomial exactness, conjugacy with `polyDerivLinearMap`, and uniqueness via monomial exactness.
- `NumericalAnalysis.fornbergDiffMatrix_zero`, `NumericalAnalysis.fornbergDiffMatrix_one_pow`, `NumericalAnalysis.fornbergDiffMatrix_mul`, `NumericalAnalysis.fornbergDiffMatrix_commute`, `NumericalAnalysis.fornbergDiffMatrix_eq_zero_of_card_le`, `NumericalAnalysis.isNilpotent_fornbergDiffMatrix_one`, `NumericalAnalysis.fornbergDiffMatrix_row_sum_zero`, `NumericalAnalysis.fornbergDiffMatrix_row_sum_pos`, `NumericalAnalysis.fornbergDiffMatrix_smul`, `NumericalAnalysis.fornbergDiffMatrix_add_const`, and `NumericalAnalysis.fornbergDiffMatrix_comp_equiv`: complete algebraic, nilpotency, row-sum, affine-covariance, and reindexing laws.
- `NumericalAnalysis.fornbergDiffMatrix_fin3_one_ne_zero`, `NumericalAnalysis.fornbergDiffMatrix_fin3_two_ne_zero`, and `NumericalAnalysis.fornbergDiffMatrix_fin3_three_eq_zero`: nontriviality witnesses on `Fin 3`.

**Literature-linked results**

- *theorem, exact match* — Proves exact polynomial differentiation on bounded-degree spaces, matrix power identity D_k = D_1^k, commutativity, nilpotency of order n, zero row sums, and uniqueness from monomial moments. (7 declarations; Fornberg 1998)

**Sources**: [Fornberg 1996](https://doi.org/10.1017/cbo9780511626357), *A Practical Guide to Pseudospectral Methods*; [Trefethen 2000](https://doi.org/10.1137/1.9780898719598), *Spectral Methods in MATLAB*; [Fornberg 1988](https://doi.org/10.1090/s0025-5718-1988-0935077-0), *Generation of Finite Difference Formulas on Arbitrarily Spaced Grids*; [Fornberg 1998](https://doi.org/10.1137/s0036144596322507), *Classroom Note: Calculation of Weights in Finite Difference Formulas*


### Streamfunction-Vorticity Calculus and Rectangular Dirichlet Sine Eigenmodes

`PaperLib.NumericalAnalysis.FiniteDifference.StreamVorticity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/StreamVorticity.lean) · 96 public theorems · 15 definitions · 878 lines

This module develops two-dimensional curried differential operators, the streamfunction-temperature Jacobian advection bracket $J(\psi, \theta)$, Darcy-Boussinesq curl pressure elimination from the first-order momentum balance to the vorticity-streamfunction Poisson equation $-\Delta \psi = r_p\,\partial_x \theta$, impermeable rectangular boundary constancy, and homogeneous Dirichlet Fourier sine eigenmodes and modal Poisson inversion on rectangular cavities.

**Main declarations**

- `curriedPartialX`, `curriedPartialY`, `curriedDiv2D`, `curriedLaplacian2D`, `curriedConvectiveDeriv2D`, `curriedScalarCurl2D`: curried 2D partial differential operators and isotropic scaling rules.
- `streamVelU`, `streamVelV`, `streamJacobian`, `convectiveDeriv2D_streamVel_eq_streamJacobian`, `div2D_streamVel_eq_zero_of_comm`, `scalarCurl2D_streamVel_eq_neg_laplacian2D`, `darcy_curl_pressure_elimination`, `darcy_streamfunction_vorticity_poisson`, `streamFunction_zero_on_boundary`: streamfunction velocity representation, Jacobian bracket, differentiated first-order Darcy-Boussinesq pressure elimination, and impermeable rectangular boundary gauge.
- `sineMode2D`, `sineEigenvalue2D`, `curriedPartialXX_sineMode2D`, `curriedPartialYY_sineMode2D`, `neg_laplacian2D_sineMode2D`, `neg_laplacian2D_const_mul_sineMode2D_div_eigenvalue`: 2D Dirichlet Fourier sine eigenmodes and modal Poisson inversion.

**Literature-linked results**

- *theorem, exact match* — Proves divergence-free streamfunction velocity, scalar curl equals -Delta psi, convective derivative equals Jacobian bracket, Darcy-Boussinesq curl pressure elimination to -Delta psi = r_p d_x theta, boundary vanishing, and modal sine Poisson inversion. (8 declarations; Calhoun 2002)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Morton & Mayers 2005](https://doi.org/10.1017/cbo9780511812248), *Numerical Solution of Partial Differential Equations*; [Arakawa 1966](https://doi.org/10.1016/0021-9991(66)90015-5), *Computational design for long-term numerical integration of the equations of fluid motion: Two-dimensional incompressible flow. Part I*; [Calhoun 2002](https://doi.org/10.1006/jcph.2001.6970), *A Cartesian Grid Method for Solving the Two-Dimensional Streamfunction-Vorticity Equations in Irregular Regions*


### Off-Node Fornberg Formulas, Symmetric-Pair Stencils, and Interpolatory Cell Quadrature

`PaperLib.NumericalAnalysis.FiniteDifference.UniformStencil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/UniformStencil.lean) · 79 public theorems · 8 definitions · 991 lines

This module extends `PaperLib.NumericalAnalysis.FiniteDifference.Stencil` and `PaperLib.NumericalAnalysis.Quadrature.LagrangeInterpolation` with:

1. **Off-node Fornberg weights and operators**: evaluation of the `k`-th derivative of the nodal Lagrange interpolant at an arbitrary evaluation point `y : K` (not necessarily a stencil node), polynomial exactness for degrees `< Fintype.card ι`, uniqueness by polynomial exactness, row-sum identities, and affine covariance in `(x, y)`.
2. **Symmetric-pair uniform stencils**: the `2 * p`-node stencil `{-p + 1, ..., p}` indexed by `Fin (2 * p)`, with uniform weights `uniformDiffWeight p k q j` (`\gamma^{k,q}_{p,j}`), the step-scaled difference operator `uniformDiffOp`, explicit weights for `p = 1`, and the exact top-order `(2 * p - 1)` binomial/forward-difference identity.
3. **Interpolatory subcell quadrature on symmetric-pair stencils**: shift- and step-independent weights `uniformCellQuadWeight p j l` integrating Lagrange basis polynomials over cell `[j - 1, j]`, bridging to `Quadrature.interpolatoryUnitRule`, polynomial exactness on `[x₀ + (j - 1) h, x₀ + j h]`, and closed-form rational weights for `p = 1` (trapezoidal) and `p = 2` (fourth-order subcell rules).
4. **Nontriviality and sharpness witnesses**: separation at degree `2 * p` and explicit `p = 1, 2` witnesses.

**Main declarations**

- `NumericalAnalysis.fornbergWeight`, `NumericalAnalysis.fornbergEval`, `NumericalAnalysis.fornbergEval_linearMap`, `NumericalAnalysis.eq_fornbergWeight_of_eval_poly`, `NumericalAnalysis.fornbergEval_poly`, `NumericalAnalysis.sum_fornbergWeight_zero`, `NumericalAnalysis.sum_fornbergWeight_pos`, `NumericalAnalysis.fornbergWeight_affine`.
- `NumericalAnalysis.symmStencilOffset`, `NumericalAnalysis.symmStencilNodes`, `NumericalAnalysis.uniformDiffWeight`, `NumericalAnalysis.uniformDiffOp`, `NumericalAnalysis.uniformDiffOp_poly`, `NumericalAnalysis.uniformDiffWeight_one_zero_half`, `NumericalAnalysis.uniformDiffWeight_one_one`, `NumericalAnalysis.uniformDiffWeight_topOrder`, `NumericalAnalysis.uniformDiffOp_topOrder_eq_fwdDiff_iter`.
- `NumericalAnalysis.uniformCellQuadWeight`, `NumericalAnalysis.uniformCellQuadOp`, `NumericalAnalysis.uniformCellQuadWeight_eq_interpolatoryUnitRule`, `NumericalAnalysis.sum_uniformCellQuadWeight`, `NumericalAnalysis.uniformCellQuadOp_poly`, `NumericalAnalysis.uniformCellQuadWeight_one_one`, `NumericalAnalysis.uniformCellQuadWeight_two_zero`, `NumericalAnalysis.uniformCellQuadWeight_two_one`, `NumericalAnalysis.uniformCellQuadWeight_two_two`.

**Literature-linked results**

- *theorem, exact match* — Proves exact differentiation of Lagrange interpolants at arbitrary off-node evaluation points, affine covariance, top-order reduction to iterated forward differences, and polynomial exactness of interpolatory cell quadrature. (8 declarations; Fornberg 1998)

**Sources**: [Fornberg 1996](https://doi.org/10.1017/cbo9780511626357), *A Practical Guide to Pseudospectral Methods*; [Davis & Rabinowitz 1984](https://doi.org/10.1016/c2013-0-10566-1), *Methods of Numerical Integration*; [Fornberg 1988](https://doi.org/10.1090/s0025-5718-1988-0935077-0), *Generation of Finite Difference Formulas on Arbitrarily Spaced Grids*; [Fornberg 1998](https://doi.org/10.1137/s0036144596322507), *Classroom Note: Calculation of Weights in Finite Difference Formulas*


### Shifted Vandermonde Stencils, Polynomial Exactness, and Local Truncation Errors

`PaperLib.NumericalAnalysis.FiniteDifference.VandermondeStencil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/VandermondeStencil.lean) · 22 public theorems · 2 definitions · 553 lines

This module develops the shifted Vandermonde formulation of arbitrary-order finite-difference weights on arbitrary finite stencils `x : Fin n → K`, proves polynomial exactness, bridges the Vandermonde weight matrix directly to Lagrange basis derivatives and Fornberg differentiation matrices, establishes affine covariance laws, and derives analytic local truncation error bounds including `O(h^{2L})` superconvergence on symmetric stencils.

**Main declarations**

- `NumericalAnalysis.shiftedVandermonde`, `NumericalAnalysis.det_shiftedVandermonde_ne_zero`, `NumericalAnalysis.isUnit_shiftedVandermonde`, `NumericalAnalysis.vandermondeWeights`, `NumericalAnalysis.vandermondeWeights_mul_shiftedVandermonde`, `NumericalAnalysis.shiftedVandermonde_mul_vandermondeWeights`, `NumericalAnalysis.vandermondeWeights_mulVec_sub_pow`: shifted Vandermonde matrix, invertibility, weight matrix, and monomial moment identities.
- `NumericalAnalysis.vandermondeWeights_mulVec_eval_eq_hasseDeriv`, `NumericalAnalysis.vandermondeWeights_mulVec_eval_eq_deriv`, `NumericalAnalysis.vandermondeWeights_eq_lagrange_deriv`, `NumericalAnalysis.vandermondeWeights_zero_eq_lagrange`, `NumericalAnalysis.vandermondeWeights_zero_at_node`, `NumericalAnalysis.vandermondeWeights_at_node_eq_fornbergDiffMatrix`: polynomial exactness and bridges to Lagrange basis derivatives and `fornbergDiffMatrix`.
- `NumericalAnalysis.vandermondeWeights_add_const`, `NumericalAnalysis.vandermondeWeights_smul`, `NumericalAnalysis.vandermondeWeights_affine_firstDeriv`: affine covariance laws.
- `NumericalAnalysis.abs_vandermonde_deriv_sub_iteratedDeriv_le`, `NumericalAnalysis.abs_vandermonde_deriv_scaled_le`, `NumericalAnalysis.vandermondeWeights_symm_rev`, `NumericalAnalysis.sum_vandermondeWeights_symm_even_pow_eq_zero`, `NumericalAnalysis.abs_vandermonde_firstDeriv_symm_scaled_le`: analytic local truncation error bounds and `O(h^{2L})` symmetric-stencil superconvergence.

**Literature-linked results**

- *theorem, exact match* — Proves invertibility of the shifted Vandermonde matrix, exact polynomial and Hasse-derivative reproduction, equivalence with Lagrange basis derivatives and Fornberg matrices, affine covariance, symmetric-stencil superconvergence, and quantitative Taylor error bounds. (8 declarations; Fornberg 1988)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Fornberg 1996](https://doi.org/10.1017/cbo9780511626357), *A Practical Guide to Pseudospectral Methods*; [Fornberg 1988](https://doi.org/10.1090/s0025-5718-1988-0935077-0), *Generation of Finite Difference Formulas on Arbitrarily Spaced Grids*


### Periodic Finite-Difference Stencils, Modified Wavenumbers, and Von Neumann Stability

`PaperLib.NumericalAnalysis.FiniteDifference.VonNeumann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/VonNeumann.lean) · 91 public theorems · 11 definitions · 1,255 lines

This module develops the domain-agnostic theory of finitely supported finite-difference derivative stencils on $\mathbb{R}$, periodic cyclic grids $\mathbb{Z}/N\mathbb{Z}$, and two-dimensional periodic grids $\mathbb{Z}/N_x\mathbb{Z} \times \mathbb{Z}/N_y\mathbb{Z}$:

1. **1D finite-difference stencils, modified wavenumber, and Taylor order accuracy**: `contStencilDeriv`, `contStencilDerivReal`, `stencilSymbol`, `modifiedWavenumber`, the exact plane-wave differentiation identity, the moment-condition predicate `IsStencilDerivativeOrder`, exact differentiation of polynomials of degree $\le p$, quantitative $\mathcal{O}(|h|^p)$ Taylor truncation error bounds (`abs_contStencilDerivReal_sub_deriv_le_of_contDiffOn`, `abs_contStencilDerivReal_sub_deriv_le`), and asymptotic `IsBigO` consistency (`contStencilDerivReal_sub_deriv_isBigO`).
2. **Periodic 1D stencil operators, DFT diagonalization, explicit RK multipliers, and Von Neumann $\ell^2$ stability**: `periodicStencilOp`, its exact diagonalization under `ZMod.dft` (`dft_periodicStencilOp`), `explicitStepLinearMap` and exact spectral amplification polynomials for explicit `ButcherTableau` time integrators (`dft_explicitStep_diagonal`, `dft_explicitStep_linearAutonomousOrder`), and the Plancherel--Von Neumann $\ell^2$-stability equivalence on `EuclideanSpace ℂ (ZMod N)` (`norm_diagonalOp_le_iff`, `norm_iterate_diagonalOp_le`, `exists_norm_iterate_unbounded_of_one_lt`).
3. **2D periodic tensor stencil operators and `ZMod.dft2D` diagonalization**: `periodicStencilOp2DX`, `periodicStencilOp2DY`, their commutation and exact 2D DFT diagonalization (`dft2D_periodicStencilOp2DX`, `dft2D_periodicStencilOp2DY`), and the 2D Plancherel--Von Neumann $\ell^2$-stability equivalence on `EuclideanSpace ℂ (ZMod Nx × ZMod Ny)` (`norm_diagonalOp2D_le_iff`, `norm_iterate_diagonalOp2D_le`, `exists_norm_iterate_unbounded2D_of_one_lt`).
4. **Nontrivial positive and negative witnesses**: order-2 accuracy and imaginary symbol of `centeredTwoPointStencil`, strict order-1 vs.\ order-2 separation for `backwardTwoPointStencil`, and concrete $\mathbb{Z}/4\mathbb{Z}$ stability and instability witnesses for explicit Euler time-stepping.

**Main declarations**

- `NumericalAnalysis.contStencilDeriv`, `NumericalAnalysis.contStencilDerivReal`, `NumericalAnalysis.stencilSymbol`, `NumericalAnalysis.modifiedWavenumber`, `NumericalAnalysis.contStencilDeriv_exp`.
- `NumericalAnalysis.IsStencilDerivativeOrder`, `NumericalAnalysis.IsStencilDerivativeOrder.mono`, `NumericalAnalysis.contStencilDerivReal_polynomial`, `NumericalAnalysis.abs_contStencilDerivReal_sub_deriv_le_of_contDiffOn`, `NumericalAnalysis.abs_contStencilDerivReal_sub_deriv_le`, `NumericalAnalysis.contStencilDerivReal_sub_deriv_isBigO`.
- `NumericalAnalysis.periodicStencilOp`, `NumericalAnalysis.dft_periodicStencilOp`, `NumericalAnalysis.explicitStepLinearMap`, `NumericalAnalysis.dft_explicitStep_diagonal`, `NumericalAnalysis.dft_explicitStep_linearAutonomousOrder`.
- `NumericalAnalysis.norm_diagonalOp_le_iff`, `NumericalAnalysis.norm_iterate_diagonalOp_le`, `NumericalAnalysis.exists_norm_iterate_unbounded_of_one_lt`.
- `NumericalAnalysis.periodicStencilOp2DX`, `NumericalAnalysis.periodicStencilOp2DY`, `NumericalAnalysis.periodicStencilOp2DX_comm_periodicStencilOp2DY`, `NumericalAnalysis.dft2D_periodicStencilOp2DX`, `NumericalAnalysis.dft2D_periodicStencilOp2DY`, `NumericalAnalysis.norm_diagonalOp2D_le_iff`, `NumericalAnalysis.norm_iterate_diagonalOp2D_le`, `NumericalAnalysis.exists_norm_iterate_unbounded2D_of_one_lt`.
- `NumericalAnalysis.centeredTwoPointStencil`, `NumericalAnalysis.backwardTwoPointStencil`, `NumericalAnalysis.isStencilDerivativeOrder_centeredTwoPointStencil`, `NumericalAnalysis.not_isStencilDerivativeOrder_centeredTwoPointStencil_three`, `NumericalAnalysis.stencilSymbol_centeredTwoPointStencil`, `NumericalAnalysis.isStencilDerivativeOrder_backwardTwoPointStencil_one`, `NumericalAnalysis.not_isStencilDerivativeOrder_backwardTwoPointStencil_two`, `NumericalAnalysis.euler_backwardTwoPoint_zmod4_stable`, `NumericalAnalysis.euler_backwardTwoPoint_zmod4_unstable`, `NumericalAnalysis.euler_centeredTwoPoint_zmod4_unstable`.

**Literature-linked results**

- *theorem, exact match* — Proves exact exponential eigenaction via modified wavenumber, polynomial exactness and O(h^p) Taylor consistency, 1D/2D DFT diagonalization of explicit step operators, von Neumann stability/instability dichotomy, and upwind vs centered Euler stability witnesses. (11 declarations; Strikwerda 2004)

**Sources**: [Strikwerda 2004](https://doi.org/10.1137/1.9780898717938), *Finite Difference Schemes and Partial Differential Equations*; [Vichnevetsky & Bowles 1982](https://doi.org/10.1137/1.9781611970876), *Fourier Analysis of Numerical Approximations of Hyperbolic Equations*; [Tam & Webb 1993](https://doi.org/10.1006/jcph.1993.1142), *Dispersion-Relation-Preserving Finite Difference Schemes for Computational Acoustics*


### Symmetric Wave Time-Stepping, Dispersion Adjustment, and Fractional Quadrature

`PaperLib.NumericalAnalysis.FiniteDifference.WaveDispersion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/WaveDispersion.lean) · 70 public theorems · 9 definitions · 963 lines

Domain-agnostic theory of symmetric three-level second-order wave time-stepping, dispersion-adjusted frequencies, exact standing-wave error removal, and fractional-endpoint composite trapezoidal quadrature:

1. Divided difference operators on time sequences (`ℤ → V`) over any real vector space `V`.
2. Symmetric three-level wave scheme `IsSymmetricWaveStep`, superposition, and ghost elimination.
3. Dispersion cosine symbol `waveDispersionCos`, adjusted frequency `adjustedWaveFreq`, implicit sub-Nyquist admissibility (`1 / 4 ≤ αI`), sharp explicit CFL (`|ω * dt| ≤ 2`), strict monotonicity, half-angle `Real.sinc` identity, and continuum limit as `dt → 0⁺`.
4. Exact standing-wave propagation via `waveForcingFactor` for solutions of `L u + ω ^ 2 • u = f`.
5. Fractional-endpoint composite trapezoidal weights `fractionalTrapWeight`, affine exactness, grid-endpoint reduction to `intervalIntegral.compositeTrapezoidal`, and sharp $O(\Delta t^2)$ error bounds for $C^2$ integrands.
6. Nontrivial positive, negative, CFL-sharpness, and quadrature-sharpness witnesses.

**Main declarations**

- `NumericalAnalysis.forwardDiff`, `NumericalAnalysis.backwardDiff`, `NumericalAnalysis.centralFirstDiff`, `NumericalAnalysis.centralSecondDiff`, `NumericalAnalysis.forwardDiff_backwardDiff_eq_centralSecondDiff`, `NumericalAnalysis.centralFirstDiff_eq_half_add`, `NumericalAnalysis.centralFirstDiff_eq_zero_iff`, `NumericalAnalysis.centralSecondDiff_cos_smul`.
- `NumericalAnalysis.IsSymmetricWaveStep`, `NumericalAnalysis.isSymmetricWaveStep_iff`, `NumericalAnalysis.IsSymmetricWaveStep.add`, `NumericalAnalysis.IsSymmetricWaveStep.smul`, `NumericalAnalysis.firstStep_eq_of_centralFirstDiff_zero`, `NumericalAnalysis.firstStep_linearMap_eq_of_centralFirstDiff_zero`, `NumericalAnalysis.isSymmetricWaveStep_zero_of_firstStep`, `NumericalAnalysis.isSymmetricWaveStep_zero_iff_firstStep`.
- `NumericalAnalysis.waveDispersionCos`, `NumericalAnalysis.adjustedWaveFreq`, `NumericalAnalysis.dispersion_denom_pos`, `NumericalAnalysis.abs_waveDispersionCos_le_one_of_quarter_le`, `NumericalAnalysis.neg_one_lt_waveDispersionCos_of_quarter_le`, `NumericalAnalysis.adjustedWaveFreq_mul_lt_pi_of_quarter_le`, `NumericalAnalysis.abs_waveDispersionCos_explicit_le_one_iff`, `NumericalAnalysis.cos_adjustedWaveFreq_mul`, `NumericalAnalysis.adjustedWaveFreq_strictMono_of_mem_Icc`, `NumericalAnalysis.strictMonoOn_adjustedWaveFreq_of_quarter_le`, `NumericalAnalysis.adjustedWaveFreq_mul_sinc_half_eq`, `NumericalAnalysis.tendsto_adjustedWaveFreq_nhdsWithin_zero`.
- `NumericalAnalysis.waveForcingFactor`, `NumericalAnalysis.waveForcingFactor_adjustedWaveFreq`, `NumericalAnalysis.isSymmetricWaveStep_cos_smul_of_helmholtz`, `NumericalAnalysis.isSymmetricWaveStep_cos_smul_zero_iff`.
- `NumericalAnalysis.fractionalTrapWeight`, `NumericalAnalysis.fractionalTrapWeight_eq_zero_of_gt`, `NumericalAnalysis.sum_fractionalTrapWeight_mul_eq`, `NumericalAnalysis.sum_fractionalTrapWeight_eq`, `NumericalAnalysis.sum_fractionalTrapWeight_mul_node_eq`, `NumericalAnalysis.sum_fractionalTrapWeight_affine`, `NumericalAnalysis.sum_fractionalTrapWeight_eq_compositeTrapezoidal`, `NumericalAnalysis.abs_integral_sub_fractionalTrap_le_sharp`, `NumericalAnalysis.abs_integral_sub_fractionalTrap_le`.

**Literature-linked results**

- *theorem, exact match* — Proves unconditional sub-Nyquist admissibility for implicit parameter alpha_I >= 1/4, sharp explicit CFL bound |omega * dt| &lt;= 2, strict monotonicity and sinc identity for adjusted frequencies, exact standing-wave propagation, and sharp O(dt^2) fractional-endpoint trapezoidal error bounds. (10 declarations; Courant, Friedrichs & Lewy 1967)

**Sources**: [Cohen 2002](https://doi.org/10.1007/978-3-662-04823-8), *Higher-Order Numerical Methods for Transient Wave Equations*; [Vichnevetsky & Bowles 1982](https://doi.org/10.1137/1.9781611970876), *Fourier Analysis of Numerical Approximations of Hyperbolic Equations*; [Davis & Rabinowitz 1984](https://doi.org/10.1016/c2013-0-10566-1), *Methods of Numerical Integration*; [Courant, Friedrichs & Lewy 1967](https://doi.org/10.1147/rd.112.0215), *On the Partial Difference Equations of Mathematical Physics*


### Third-Order WENO Reconstruction, HJ-WENO3 Derivatives, and TVDRK3 Time Stepping

`PaperLib.NumericalAnalysis.FiniteDifference.Weno` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/Weno.lean) · 122 public theorems · 30 definitions · 1,031 lines

Reusable finite-difference WENO3 infrastructure directly on `ℝ` and `EuclideanSpace ℝ (Fin d)`:

1. **WENO3 nonlinear weights** (Jiang–Shu / Liu–Osher–Chan): smoothness indicators `weno3Beta0`, `weno3Beta1`, unnormalized weights `weno3Alpha0`, `weno3Alpha1`, normalized weights `weno3Weight0`, `weno3Weight1`, positivity, partition of unity, `(0, 1)` bounds, shift invariance, and exact ideal `(1/3, 2/3)` weight recovery when `β₀ = β₁`.
2. **Conservative WENO3 reconstruction (1D and multi-D)**: `weno3ReconPos`, `weno3ReconNeg`, `weno3LinearPos`, `weno3LinearNeg`, constant/affine exactness, cell-average quadratic exactness, cubic derivative conservation, exact deviation `|weno3ReconPos - weno3LinearPos| = (1/2) * |ω₀ - 1/3| * |vL - 2 vC + vR|`, and the multi-dimensional Lax–Friedrichs conservative operator `weno3LFDivOp` (1D telescoping, multi-D periodic conservation, constant-state annihilation).
3. **HJ-WENO3 derivative reconstruction (1D and multi-D)** (Jiang–Peng): `hjWeno3Ratio`, `hjWeno3Weight`, `hjWeno3Left`, `hjWeno3Right`, exact equivalence with `weno3ReconPos`/`weno3ReconNeg`, 1D constant/linear/quadratic exactness, cubic exactness of `hjWeno3LinearDerivLeft`/`hjWeno3LinearDerivRight`, and multi-D upwind `hjWeno3AdvectionOp` exact on constants, affine, and general quadratics.
4. **TVDRK3 / SSP-RK3 bridge**: `tvdrk3Step` via `shuOsherStages shuOsherRK3Alpha shuOsherRK3Beta`, explicit 3-stage Shu–Osher and forward-Euler forms, constant-state preservation, convex-functional stability via `shuOsherRK3_strong_stability`, and convex-set / `Set.Icc` invariance.
5. **Discontinuity witnesses**: `weno3Weight0 (1/100) 0 0 1 > 99/100` and separation from linear.

**Main declarations**

- `NumericalAnalysis.weno3Beta0`, `weno3Beta1`, `weno3Alpha0`, `weno3Alpha1`, `weno3Weight0`, `weno3Weight1`, `weno3Weight0_add_weno3Weight1`, `weno3Weight0_mem_Ioo`, `weno3Weight1_mem_Ioo`, `weno3Weight0_eq_one_third_of_beta_eq`, `weno3Weight1_eq_two_thirds_of_beta_eq`.
- `NumericalAnalysis.weno3ReconPos`, `weno3ReconNeg`, `weno3LinearPos`, `weno3LinearNeg`, `weno3ReconPos_const`, `weno3ReconNeg_const`, `weno3ReconPos_affine`, `weno3ReconNeg_affine`, `weno3LinearPos_quadratic_cellAvg`, `weno3LinearPos_diff_cubic`, `weno3LinearNeg_diff_cubic`, `abs_weno3ReconPos_sub_weno3LinearPos`, `abs_weno3ReconNeg_sub_weno3LinearNeg`, `lfFluxPos`, `lfFluxNeg`, `weno3LFFlux`, `weno3LFDivOp`, `weno3LFDivOp_telescoping`, `weno3LFDivOp_sum_periodic_eq_zero`, `weno3LFDivOp_const`.
- `NumericalAnalysis.hjWeno3Ratio`, `hjWeno3Weight`, `hjWeno3Left`, `hjWeno3Right`, `hjWeno3LinearLeft`, `hjWeno3LinearRight`, `hjWeno3Weight_eq_weno3Weight0`, `hjWeno3Left_eq_weno3ReconPos`, `hjWeno3Right_eq_weno3ReconNeg`, `hjWeno3DerivLeft`, `hjWeno3DerivRight`, `hjWeno3LinearDerivLeft`, `hjWeno3LinearDerivRight`, `hjWeno3DerivLeft_quadratic`, `hjWeno3DerivRight_quadratic`, `hjWeno3LinearDerivLeft_cubic`, `hjWeno3LinearDerivRight_cubic`, `hjWeno3PartialLeft`, `hjWeno3PartialRight`, `hjWeno3AdvectionOp`, `hjWeno3AdvectionOp_const`, `hjWeno3AdvectionOp_affine`, `hjWeno3AdvectionOp_quadratic`.
- `NumericalAnalysis.tvdrk3Step`, `tvdrk3Step_eq_stages`, `tvdrk3Step_eq_forwardEuler`, `tvdrk3Step_const`, `tvdrk3Step_neg_weno3LFDivOp_const`, `tvdrk3Step_neg_hjWeno3AdvectionOp_const`, `tvdrk3Step_convex_stability`, `tvdrk3Step_mem_convex`, `tvdrk3Step_mem_Icc`, `weno3Weight0_step_gt`, `weno3Weight1_revStep_gt`, `weno3ReconPos_step_ne_linear`.

**Literature-linked results**

- *theorem, exact match* — Proves WENO3 weight positivity, partition of unity, affine exactness, cubic cell-average linear exactness, conservative telescoping, HJ-WENO3 equivalence and quadratic exactness, and discontinuity adaptation. (8 declarations; Jiang & Shu 1996)
- *theorem, exact match* — Proves Shu-Osher stage decomposition and convex-set/maximum-principle preservation of the TVDRK3 (SSP-RK3) time integrator. (3 declarations; Gottlieb, Shu & Tadmor 2001)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Liu, Osher & Chan 1994](https://doi.org/10.1006/jcph.1994.1187), *Weighted Essentially Non-oscillatory Schemes*; [Jiang & Peng 2000](https://doi.org/10.1137/s106482759732455x), *Weighted ENO Schemes for Hamilton--Jacobi Equations*; [Jiang & Shu 1996](https://doi.org/10.1006/jcph.1996.0130), *Efficient Implementation of Weighted ENO Schemes*; [Gottlieb, Shu & Tadmor 2001](https://doi.org/10.1137/s003614450036757x), *Strong Stability-Preserving High-Order Time Discretization Methods*


### Fifth-Order WENO Taylor Consistency, Sufficient Accuracy Conditions, and Periodic Operators

`PaperLib.NumericalAnalysis.FiniteDifference.Weno5` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/Weno5.lean) · 44 public theorems · 10 definitions · 1,050 lines

Flags: 1 formalization caveat

Unified fifth-order finite-difference WENO (WENO5) accuracy and periodic conservative divergence theory (re-exporting `PaperLib.NumericalAnalysis.FiniteDifference.Weno5.Smoothness`):

1. **Conservative fifth-order linear derivative operators and explicit Taylor bounds**: left- and right-biased conservative linear derivative operators `weno5LinearDerivPos` and `weno5LinearDerivNeg`, step-reversal reflection duality `weno5LinearDerivNeg_eq_pos_neg`, exact degree-`≤ 5` polynomial derivative consistency (`weno5LinearFlux_diff_poly` and `weno5LinearDerivNeg_poly`), exact sixth-degree monomial leading truncation errors `∓12 * dx ^ 5`, and explicit global Lagrange-remainder bounds `(1 / 16) * M * |dx| ^ 5` on `C^6` functions.
2. **Shu–Osher implicit flux, local Taylor asymptotics, and sufficient fifth-order conditions**: sliding cell averages `weno5CellAvg`, Shu–Osher Lemma 2.1 (`hasDerivAt_weno5CellAvg`), local `ContDiffAt` shift and cell-average Taylor expansions (`taylor_shift_isBigO`, `taylor_cellAvg_isBigO`), candidate and optimal linear flux cell-average Taylor expansions, fifth-order linear flux-difference accuracy on point values, and both branches of the Henrick–Aslam–Powers / Borges–Carmona–Costa–Don sufficient condition (`weno5_sufficient_cond_cube` and `weno5_sufficient_cond_sq_diff`).
3. **Lax–Friedrichs flux splitting and 1D / 2D periodic conservative WENO5 divergence operators**: Lax–Friedrichs split fluxes `weno5SplitPos` and `weno5SplitNeg` (consistency and wave-speed sign monotonicity), periodic interface numerical flux `weno5NodalFlux`, 1D nodal divergence `weno5NodalDiv1D`, 1D Lax–Friedrichs divergence `weno5LFPeriodicDiv1D`, and 2D nodal divergence `weno5NodalDiv2D` on `ZMod N₁ × ZMod N₂`, with exact discrete conservation, constant annihilation, `ContDiff ℝ ⊤` / `ContDiff ℝ n` smoothness, and compact-ball `LipschitzOnWith` continuity on finite-dimensional real normed spaces.

**Main declarations**

- `NumericalAnalysis.weno5LinearDerivPos`, `weno5LinearDerivNeg`, `weno5LinearDerivNeg_eq_pos_neg`, `weno5LinearDerivNeg_poly`, `weno5LinearDerivPos_pow6_sub_deriv`, `weno5LinearDerivNeg_pow6_sub_deriv`, `abs_weno5LinearDerivPos_sub_deriv_le`, `abs_weno5LinearDerivNeg_sub_deriv_le`.
- `NumericalAnalysis.weno5CellAvg`, `hasDerivAt_weno5CellAvg`, `taylor_shift_isBigO`, `taylor_cellAvg_isBigO`, `weno5FluxCand_cellAvg_taylor_isBigO`, `weno5LinearFlux_cellAvg_taylor_isBigO`, `weno5LinearFlux_cellAvg_taylor_shifted_isBigO`, `weno5LinearFlux_diff_taylor_isBigO`, `weno5_sufficient_cond_cube`, `weno5_sufficient_cond_sq_diff`.
- `NumericalAnalysis.weno5SplitPos`, `weno5SplitNeg`, `weno5SplitPos_add_weno5SplitNeg`, `deriv_weno5SplitPos_nonneg`, `deriv_weno5SplitNeg_nonpos`, `weno5NodalFlux`, `weno5NodalDiv1D`, `weno5LFPeriodicDiv1D`, `weno5NodalDiv2D`, `sum_weno5NodalDiv1D_eq_zero`, `sum_weno5LFPeriodicDiv1D_eq_zero`, `sum_weno5NodalDiv2D_eq_zero`, `weno5NodalDiv1D_const`, `weno5LFPeriodicDiv1D_const`, `weno5NodalDiv2D_const`, `contDiff_weno5NodalFlux`, `contDiff_weno5NodalDiv1D`, `contDiff_weno5LFPeriodicDiv1D`, `contDiff_weno5NodalDiv2D`, `exists_lipschitzOnWith_weno5NodalDiv2D`, `exists_lipschitzOnWith_weno5NodalDiv2D_grid`, `exists_lipschitzOnWith_weno5LFPeriodicDiv1D`.

**Literature-linked results**

- *theorem, exact match* — Proves Shu-Osher Lemma 2.1 for sliding cell averages, global fifth-order Lagrange remainder bounds, Lax-Friedrichs flux monotonicity, and C^infty smoothness and local Lipschitz continuity of 1D/2D WENO5 divergence operators. (7 declarations; Shu & Osher 1989)
- *theorem, exact match* — Proves the Henrick-Aslam-Powers / Borges-Carmona-Costa-Don sufficient nonlinear weight conditions for fifth-order conservative WENO5 accuracy. (2 declarations; Henrick, Aslam & Powers 2005)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Shu & Osher 1989](https://doi.org/10.1016/0021-9991(89)90222-2), *Efficient implementation of essentially non-oscillatory shock-capturing schemes, II*; [Henrick, Aslam & Powers 2005](https://doi.org/10.1016/j.jcp.2005.01.023), *Mapped weighted essentially non-oscillatory schemes: Achieving optimal order near critical points*


### Fifth-Order WENO5-JS Taylor Remainder, Exactness, and Lax–Friedrichs Operators

`PaperLib.NumericalAnalysis.FiniteDifference.Weno5.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/Weno5/Basic.lean) · 36 public theorems · 6 definitions · 707 lines

Multi-dimensional global Lax–Friedrichs WENO5 operators and shifted 1D Taylor/consistency tools extending `PaperLib.NumericalAnalysis.FiniteDifference.Weno5`:

1. **WENO5 algebraic weight and deviation extensions**: expanded `weno5LinearFluxNeg_eq_expanded`, uniform-indicator nodal recovery `weno5JSWeight_eq_of_beta_eq`, exact deviation `weno5ReconPos_sub_weno5LinearFlux`, and linear stencil recovery when `β₀ = β₁ = β₂`.
2. **Quartic cell-average exactness, quintic consistency, and shifted Taylor remainder**: `weno5LinearFlux_quartic_cellAvg`, `weno5LinearFluxNeg_quartic_cellAvg_left`, `weno5LinearFluxNeg_quartic_cellAvg`, `weno5LinearFlux_diff_quintic`, `weno5LinearFluxNeg_diff_quintic`, the general normed-space Taylor remainder bound `norm_sub_taylor_sum_le`, and the `(1 / 16) * B * |h| ^ 5` flux-difference consistency bounds `abs_weno5LinearFlux_diff_sub_deriv_le`, `abs_weno5LinearFluxNeg_diff_sub_deriv_le`, and `exists_weno5LinearDerivPos_sub_deriv_le`.
3. **Multi-dimensional Lax–Friedrichs WENO5 operators (scalar and vector systems)**: `weno5LFFlux`, `weno5LFDivOp`, vector-valued `weno5LFFluxVec`, `weno5LFDivOpVec` on `Fin m → ℝ` conservative states, constant-state annihilation, 1D telescoping, and exact multi-dimensional periodic discrete conservation.
4. **Discontinuity suppression and separation bounds**: step-function weight suppression at `ε = 1 / 100` and quartic/quintic and quintic/sextic separation bounds.

**Main declarations**

- `PaperLib.NumericalAnalysis.weno5LinearFluxNeg_eq_expanded`, `weno5JSWeight_eq_of_beta_eq`, `weno5ReconPos_sub_weno5LinearFlux`, `weno5ReconPos_eq_weno5LinearFlux_of_beta_eq`, `weno5ReconNeg_eq_weno5LinearFluxNeg_of_beta_eq`.
- `PaperLib.NumericalAnalysis.weno5LinearFlux_quartic_cellAvg`, `weno5LinearFluxNeg_quartic_cellAvg_left`, `weno5LinearFluxNeg_quartic_cellAvg`, `weno5LinearFlux_diff_quintic`, `weno5LinearFluxNeg_diff_quintic`, `norm_sub_taylor_sum_le`, `abs_weno5LinearFlux_diff_sub_deriv_le`, `abs_weno5LinearFluxNeg_diff_sub_deriv_le`, `exists_weno5LinearDerivPos_sub_deriv_le`.
- `PaperLib.NumericalAnalysis.weno5LFFlux`, `weno5LFDivOp`, `weno5LFDivOp_const`, `weno5LFDivOp_telescoping`, `weno5LFDivOp_sum_periodic_eq_zero`, `weno5LFFluxVec`, `weno5LFDivOpVec`, `weno5LFDivOpVec_const`, `weno5LFDivOpVec_telescoping`, `weno5LFDivOpVec_sum_periodic_eq_zero`.
- `PaperLib.NumericalAnalysis.weno5JSWeight_revStep_gt_and_lt`, `weno5ReconPos_step_lt_one_div_1000`, `weno5LinearFlux_quartic_vs_quintic_cellAvg`, `weno5LinearFlux_diff_quintic_vs_sextic`.

**Literature-linked results**

- *theorem, exact match* — Proves uniform-indicator recovery of the fifth-order linear flux, quartic cell-average and quintic flux-difference exactness, quantitative O(h^5) Taylor bounds, discrete telescoping conservation, and step-discontinuity weight suppression. (8 declarations; Jiang & Shu 1996)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Jiang & Shu 1996](https://doi.org/10.1006/jcph.1996.0130), *Efficient Implementation of Weighted ENO Schemes*


### Five-Point Fourth-Order Central Spatial Difference Operators (1D and Multi-D)

`PaperLib.NumericalAnalysis.FiniteDifference.Weno5.CentralOrder4` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/Weno5/CentralOrder4.lean) · 41 public theorems · 6 definitions · 1,031 lines

Reusable five-point fourth-order central finite-difference infrastructure on `ℝ`, normed real vector spaces `E`, and `EuclideanSpace ℝ (Fin d)`, verified under standard Lean axioms:

1. **Univariate and multi-D fourth-order operators**: `centralDiff1Order4`, `centralDiff2Order4`, `gridCentralDiff1Order4`, `gridCentralDiff2Order4`, `gridCentralDiffMixedOrder4`, and `gridDivOrder4`, with `gridShift` expansions, linearity, unconditional mixed commutativity `gridCentralDiffMixedOrder4_comm`, and polynomial exactness up to degree `4` (`centralDiff1Order4_poly4`) and degree `5` (`centralDiff2Order4_poly5`).
2. **Fourth-order $\mathcal{O}(h^4)$ consistency bounds**:
- `norm_centralDiff1Order4_sub_deriv_le` (`5 / 18 * B * h ^ 4` for `ContDiff ℝ 5`),
- `norm_centralDiff2Order4_sub_iteratedDeriv_two_le` (`1 / 9 * B * h ^ 4` for `ContDiff ℝ 6`),
- local un-bounded variants `exists_norm_centralDiff1Order4_sub_deriv_le` and `exists_norm_centralDiff2Order4_sub_iteratedDeriv_two_le`,
- directional/gradient/Hessian/divergence bounds `norm_gridCentralDiff1Order4_sub_le`, `abs_gridCentralDiff1Order4_sub_gradient_le`, `norm_gridGradOrder4_sub_gradient_le`, `norm_gridCentralDiff2Order4_sub_le`, `norm_gridCentralDiffMixedOrder4_sub_le`, `norm_gridCentralDiffMixedOrder4_sub_iteratedFDeriv_le`, `norm_gridDivOrder4_sub_le`, and `abs_gridDivOrder4_euclidean_sub_le`.
3. **Sharpness separation witnesses**: `centralDiff1Order4_poly4_vs_quintic` and `centralDiff2Order4_poly5_vs_sextic`.

**Main definitions**

- `PaperLib.NumericalAnalysis.centralDiff1Order4`, `PaperLib.NumericalAnalysis.centralDiff2Order4`: 1D five-point fourth-order central first- and second-derivative operators.
- `PaperLib.NumericalAnalysis.gridCentralDiff1Order4`, `PaperLib.NumericalAnalysis.gridCentralDiff2Order4`, `PaperLib.NumericalAnalysis.gridCentralDiffMixedOrder4`, `PaperLib.NumericalAnalysis.gridDivOrder4`: multi-dimensional Cartesian fourth-order coordinate, mixed-partial, and divergence finite-difference operators on `EuclideanSpace ℝ (Fin d)`.

**Main results**

- `PaperLib.NumericalAnalysis.centralDiff1Order4_poly4`, `PaperLib.NumericalAnalysis.centralDiff1Order4_monomial`, `PaperLib.NumericalAnalysis.centralDiff2Order4_poly5`, `PaperLib.NumericalAnalysis.centralDiff2Order4_monomial`: polynomial and monomial exactness.
- `PaperLib.NumericalAnalysis.gridCentralDiffMixedOrder4_comm`: unconditional mixed commutativity.
- `PaperLib.NumericalAnalysis.norm_centralDiff1Order4_sub_deriv_le`, `PaperLib.NumericalAnalysis.exists_norm_centralDiff1Order4_sub_deriv_le`, `PaperLib.NumericalAnalysis.norm_centralDiff2Order4_sub_iteratedDeriv_two_le`, `PaperLib.NumericalAnalysis.exists_norm_centralDiff2Order4_sub_iteratedDeriv_two_le`, `PaperLib.NumericalAnalysis.norm_gridCentralDiff1Order4_sub_le`, `PaperLib.NumericalAnalysis.abs_gridCentralDiff1Order4_sub_gradient_le`, `PaperLib.NumericalAnalysis.norm_gridGradOrder4_sub_gradient_le`, `PaperLib.NumericalAnalysis.norm_gridCentralDiff2Order4_sub_le`, `PaperLib.NumericalAnalysis.norm_gridCentralDiffMixedOrder4_sub_le`, `PaperLib.NumericalAnalysis.norm_gridCentralDiffMixedOrder4_sub_iteratedFDeriv_le`, `PaperLib.NumericalAnalysis.norm_gridDivOrder4_sub_le`, `PaperLib.NumericalAnalysis.abs_gridDivOrder4_euclidean_sub_le`: explicit $\mathcal{O}(h^4)$ consistency bounds in 1D and multiple dimensions.
- `PaperLib.NumericalAnalysis.centralDiff1Order4_poly4_vs_quintic`, `PaperLib.NumericalAnalysis.centralDiff2Order4_poly5_vs_sextic`: quartic/quintic sharpness separation theorems.

**Literature-linked results**

- *theorem, exact match* — Proves quartic/quintic polynomial exactness, explicit O(h^4) Taylor remainder bounds in 1D and multi-D for gradients, second derivatives, mixed partials, and divergences, and sharpness witnesses. (11 declarations; Fornberg 1988)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Gustafsson 2007](https://doi.org/10.1007/978-3-540-74993-6), *High Order Difference Methods for Time Dependent PDE*; [Fornberg 1988](https://doi.org/10.1090/s0025-5718-1988-0935077-0), *Generation of Finite Difference Formulas on Arbitrarily Spaced Grids*


### Fifth-Order Jiang–Shu WENO5 Reconstruction, Interface-Shared Lax–Friedrichs, and Well-Balancing

`PaperLib.NumericalAnalysis.FiniteDifference.Weno5.SharedWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/Weno5/SharedWeight.lean) · 121 public theorems · 28 definitions · 980 lines

Flags: 6 formalization caveats

Reusable finite-difference WENO5 infrastructure on `ℝ` and 2D periodic grids `ZMod Ny × ZMod Nx → ℝ`: candidate third-order interface polynomials, Jiang–Shu smoothness indicators and nonlinear weights, fifth-order polynomial exactness, interface-shared Lax–Friedrichs conservative 2D divergence, and Xing–Shu shared-weight well-balanced derivatives.

**Main definitions**

- `PaperLib.NumericalAnalysis.weno5Poly0`, `PaperLib.NumericalAnalysis.weno5Poly1`, `PaperLib.NumericalAnalysis.weno5Poly2`: candidate third-order interface polynomials.
- `PaperLib.NumericalAnalysis.weno5LinearPos`, `PaperLib.NumericalAnalysis.weno5LinearNeg`: ideal fifth-order linear left- and right-biased interface stencils.
- `PaperLib.NumericalAnalysis.weno5Beta0`, `PaperLib.NumericalAnalysis.weno5Beta1`, `PaperLib.NumericalAnalysis.weno5Beta2`: Jiang–Shu quadratic smoothness indicators.
- `PaperLib.NumericalAnalysis.weno5Alpha0`, `PaperLib.NumericalAnalysis.weno5Alpha1`, `PaperLib.NumericalAnalysis.weno5Alpha2`, `PaperLib.NumericalAnalysis.weno5Weight0`, `PaperLib.NumericalAnalysis.weno5Weight1`, `PaperLib.NumericalAnalysis.weno5Weight2`: unnormalized and normalized nonlinear WENO5 weights.
- `PaperLib.NumericalAnalysis.weno5WeightedRecon`, `PaperLib.NumericalAnalysis.weno5ReconPos'`, `PaperLib.NumericalAnalysis.weno5ReconNeg'`: weighted stencil blending and left- and right-biased fifth-order WENO5 interface reconstructions.
- `PaperLib.NumericalAnalysis.weno5LFInterfaceFluxX`, `PaperLib.NumericalAnalysis.weno5LFInterfaceFluxY`, `PaperLib.NumericalAnalysis.weno5LFDivOp2D`: 2D periodic interface-shared Lax–Friedrichs WENO5 numerical fluxes and discrete divergence.
- `PaperLib.NumericalAnalysis.weno5SharedReconPos`, `PaperLib.NumericalAnalysis.weno5SharedReconNeg`, `PaperLib.NumericalAnalysis.weno5SharedInterfaceX`, `PaperLib.NumericalAnalysis.weno5SharedInterfaceY`, `PaperLib.NumericalAnalysis.weno5SharedWeightDerivX`, `PaperLib.NumericalAnalysis.weno5SharedWeightDerivY`, `PaperLib.NumericalAnalysis.weno5ZeroViscDerivX`, `PaperLib.NumericalAnalysis.weno5ZeroViscDerivY`: shared-weight and zero-viscosity WENO5 derivatives for well-balanced discretizations.

**Main results**

- `PaperLib.NumericalAnalysis.weno5Weight_sum_eq_one`, `PaperLib.NumericalAnalysis.weno5Weight0_mem_Ioo`, `PaperLib.NumericalAnalysis.weno5Weight1_mem_Ioo`, `PaperLib.NumericalAnalysis.weno5Weight2_mem_Ioo`, `PaperLib.NumericalAnalysis.weno5ReconPos_eq_weno5LinearPos_of_beta_eq`: partition of unity, `(0, 1)` bounds, and recovery of ideal fifth-order linear weights when `β₀ = β₁ = β₂`.
- `PaperLib.NumericalAnalysis.weno5WeightedRecon_const`, `PaperLib.NumericalAnalysis.weno5WeightedRecon_affine`, `PaperLib.NumericalAnalysis.weno5ReconPos_const'`, `PaperLib.NumericalAnalysis.weno5ReconNeg_const'`, `PaperLib.NumericalAnalysis.weno5ReconPos_add_const'`, `PaperLib.NumericalAnalysis.weno5ReconNeg_add_const'`, `PaperLib.NumericalAnalysis.weno5ReconPos_affine'`, `PaperLib.NumericalAnalysis.weno5ReconNeg_affine'`: constant exactness, affine exactness, and shift equivariance.
- `PaperLib.NumericalAnalysis.weno5LinearPos_poly4_cellAvg`, `PaperLib.NumericalAnalysis.weno5LinearPos_diff_poly5`, `PaperLib.NumericalAnalysis.weno5LinearNeg_diff_poly5`: degree-4 cell-average exactness and degree-5 nodal derivative exactness.
- `PaperLib.NumericalAnalysis.weno5Weight0_step_gt`, `PaperLib.NumericalAnalysis.weno5Weight_smooth_step_gt`, `PaperLib.NumericalAnalysis.weno5ReconPos_step_ne_linear'`: quantitative discontinuity weight-suppression and linear-separation witnesses at `ε = 1 / 100`.
- `PaperLib.NumericalAnalysis.sum_weno5LFDivOp2D_eq_zero`, `PaperLib.NumericalAnalysis.weno5LFDivOp2D_const`, `PaperLib.NumericalAnalysis.weno5SharedWeightDerivX_add_const`, `PaperLib.NumericalAnalysis.weno5SharedWeightDerivX_smul`, `PaperLib.NumericalAnalysis.weno5SharedWeightDerivY_add_const`, `PaperLib.NumericalAnalysis.weno5SharedWeightDerivY_smul`, `PaperLib.NumericalAnalysis.weno5SharedWeightDerivX_const_add_smul`, `PaperLib.NumericalAnalysis.weno5SharedWeightDerivY_const_add_smul`, `PaperLib.NumericalAnalysis.weno5SharedWeightDerivX_wellBalanced`, `PaperLib.NumericalAnalysis.weno5SharedWeightDerivY_wellBalanced`, `PaperLib.NumericalAnalysis.weno5SharedWeight_wellBalanced`: exact periodic conservation, equilibrium cancellation for spatially varying viscosities, and exact Xing–Shu shared-weight source cancellation.

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Jiang & Shu 1996](https://doi.org/10.1006/jcph.1996.0130), *Efficient Implementation of Weighted ENO Schemes*; [Xing & Shu 2005](https://doi.org/10.1016/j.jcp.2005.02.006), *High order finite difference WENO schemes with the exact conservation property for the shallow water equations*


### Fifth-Order WENO Substencil Polynomials, Smoothness Indicators, and Nonlinear Weights

`PaperLib.NumericalAnalysis.FiniteDifference.Weno5.Smoothness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/Weno5/Smoothness.lean) · 125 public theorems · 17 definitions · 1,150 lines

Reusable finite-difference fifth-order WENO (WENO5) algebraic, polynomial, smoothness-indicator, and nonlinear-weight theory on `ℝ`, `Fin 3 → ℝ`, `Fin 5 → ℝ`, `ℤ → ℝ`, and `Polynomial ℝ`:

1. **Undivided differences (`undividedDiff`)**: recursive forward undivided differences on `ℤ → ℝ`, shift invariance, linearity, and vanishing on constants.
2. **Candidate stencils, quadratic reconstruction polynomials, and ideal weights**: `weno5LinearWeight` (`(1/10, 3/5, 3/10)`), quadratic cell-average reconstruction polynomials `weno5SubPoly` in `Polynomial ℝ` with exact `intervalIntegral` cell-average interpolation, candidate interface fluxes `weno5FluxCand` (with affine evaluation and `(10 / 3) * M` amplitude bound), left- and right-biased optimal fifth-order linear fluxes `weno5LinearFlux` and `weno5LinearFluxNeg`, generic nonlinear reconstruction `weno5Recon` (with constant reproduction, shift equivariance, affine exactness, algebraic deviation identity, and `(10 / 3) * M` stability bound), uniform 5-point stencil `weno5Stencil`, and degree-`≤ 5` polynomial derivative consistency `weno5LinearFlux_diff_poly`.
3. **Smoothness indicators**: Liu–Osher–Chan `weno5LocBeta` (with `undividedDiff` equivalence) and Jiang–Shu `weno5JSBeta` (with the exact $L^2$ derivative-integral identity on `weno5SubPoly`, nonnegativity, constant vanishing, shift invariance, stencil-reversal mirror symmetry, quadratic scalar homogeneity, affine uniformity, and exact constant-stencil vanishing characterizations).
4. **Nonlinear weight families, Jiang–Shu interface reconstructions, and discontinuity witnesses**: general power-weighted WENO-JS/WENO-LOC (`weno5PowerAlpha`, `weno5PowerWeight`), nodal quadratic Jiang–Shu weights `weno5JSWeight` and left/right interface reconstructions `weno5ReconPos`/`weno5ReconNeg` (constant reproduction, shift equivariance, affine exactness, `(10 / 3) * M` amplitude bounds, `ContDiff ℝ ⊤` smoothness, and unit-step discontinuity stencil-suppression witnesses), and generic WENO-Z weights (`weno5ZAlpha`, `weno5ZWeight`) with exact deviation identity, sharp perturbation bounds, and discontinuity ratio bounds.

**Main declarations**

- `NumericalAnalysis.undividedDiff`, `undividedDiff_zero`, `undividedDiff_one`, `undividedDiff_two`, `undividedDiff_add_const`, `undividedDiff_add`, `undividedDiff_smul`, `undividedDiff_const`.
- `NumericalAnalysis.weno5LinearWeight`, `weno5LinearWeight_pos`, `sum_weno5LinearWeight_eq_one`, `weno5SubPoly`, `intervalIntegral_weno5SubPoly`, `weno5FluxCand`, `weno5SubPoly_eval_half`, `weno5FluxCand_affine`, `abs_weno5FluxCand_le`, `weno5LinearFlux`, `weno5LinearFluxNeg`, `sum_weno5LinearWeight_mul_fluxCand`, `weno5Recon`, `weno5Recon_const`, `weno5Recon_add_const`, `weno5Recon_affine`, `weno5Recon_sub_linearFlux`, `abs_weno5Recon_le`, `weno5Stencil`, `weno5LinearFlux_diff_poly`.
- `NumericalAnalysis.weno5LocBeta`, `weno5LocBeta_eq_undividedDiff`, `weno5JSBeta`, `weno5JSBeta_eq_integral`, `weno5JSBeta_rev`, `weno5JSBeta_smul`, `weno5JSBeta_affine`, `weno5JSBeta_zero_eq_zero_iff`, `weno5JSBeta_one_eq_zero_iff`, `weno5JSBeta_two_eq_zero_iff`, `weno5JSBeta_eq_zero_iff`.
- `NumericalAnalysis.weno5PowerAlpha`, `weno5PowerWeight`, `weno5PowerWeight_mem_Ioo`, `sum_weno5PowerWeight_eq_one`, `weno5PowerWeight_of_const_beta_of_ne_zero`, `weno5PowerWeight_of_eq_beta`, `weno5JSWeight`, `sum_weno5JSWeight_eq_one`, `weno5JSWeight_const`, `weno5JSWeight_affine`, `weno5ReconPos`, `weno5ReconNeg`, `weno5ReconPos_const`, `weno5ReconPos_add_const`, `weno5ReconPos_affine`, `abs_weno5ReconPos_le`, `contDiff_weno5ReconPos_comp`, `contDiff_weno5ReconPos`, `weno5ZAlpha`, `weno5ZWeight`, `sum_weno5ZWeight_eq_one`, `weno5ZWeight_sub_linear`, `abs_weno5ZWeight_sub_linear_le_of_le`, `weno5ZAlpha_div_weno5ZAlpha`, `weno5ZWeight_le_div`.
- `NumericalAnalysis.weno5JSBeta_step_zero`, `weno5JSBeta_step_one`, `weno5JSBeta_step_two`, `weno5JSBeta_single_step_two`, `weno5JSWeight_step_zero_gt`, `weno5ReconPos_step_ne_linear`.

**Literature-linked results**

- *theorem, exact match* — Proves exact cell-average recovery, L2 derivative-integral equivalence of Jiang-Shu smoothness indicators, weight positivity, partition of unity, affine exactness, C^infty smoothness, and discontinuity suppression. (9 declarations; Jiang & Shu 1996)
- *theorem, exact match* — Proves positivity, partition of unity, uniform-indicator linear recovery, and sharp deviation bounds for WENO5-Z nonlinear weights. (4 declarations; Borges, Carmona, Costa & Don 2008)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Liu, Osher & Chan 1994](https://doi.org/10.1006/jcph.1994.1187), *Weighted Essentially Non-oscillatory Schemes*; [Jiang & Shu 1996](https://doi.org/10.1006/jcph.1996.0130), *Efficient Implementation of Weighted ENO Schemes*; [Borges, Carmona, Costa & Don 2008](https://doi.org/10.1016/j.jcp.2007.11.038), *An improved weighted essentially non-oscillatory scheme for hyperbolic conservation laws*


