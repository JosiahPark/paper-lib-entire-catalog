# Finite Difference — AdvectionDiffusion – LatticePotentialFourier

Area `PaperLib.NumericalAnalysis.FiniteDifference` of DeepMind's PaperLib: 118 modules, 6,322 public theorems, 1,004 definitions. This file is part 1 of 2 (69 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdvectionDiffusion` | 26 | Upwind Finite-Difference Advection-Diffusion Matrices and Symmetrization |
| `ArcLength` | 26 | Polynomial Graph Arc Length and Closed-Form Parabolic Arc-Length Primitives |
| `BoxNeumannLaplacian` | 36 | Scaled 1D and 3D Box Discrete Neumann Laplacians |
| `BoxNeumannSobolev` | 54 | Three-Dimensional Box Discrete Neumann Sobolev and Inverse Inequalities |
| `CenteredDivergence` | 38 | Centered No-Flux Divergence Operators and 2D DCT-II Spectral Diagonalization |
| `CenteredExpansion/Basic` | 56 | Higher-Order Centered Difference Operators (1D and 2D Cartesian Grids) |
| `CenteredExpansion/Taylor` | 32 | Hyperbolic `arsinh` Inversion Symbols, Subgrid Chebyshev Coefficients, and Taylor Consistency |
| `CenteredOperator` | 41 | Arbitrary-Order Centered Finite-Difference Operators and Conservation Form |
| `CenteredStencil` | 34 | Arbitrary-Order Centered Stencil Finite Differences and Uniform Taylor Remainders |
| `CenteredStencilOrder` | 67 | Centered Finite-Difference Stencils, Parity Superconvergence, and Banach-Space Accuracy Order |
| `CenteredTaylor` | 18 | Centered Finite-Difference Operators and Taylor Remainder Bounds |
| `CentralDifference` | 57 | Central Finite-Difference Taylor Remainders and Parametric Partial-Derivative Calculus |
| `CompactDiffusion` | 52 | Fourth-Order Central Differences and Compact Variable-Coefficient Diffusion Operators |
| `CompactHelmholtz` | 47 | Singer–Turkel Compact Modified Helmholtz Operators and 3D DST-I Spectral Theory |
| `CompactLaplacian` | 74 | Fourth-Order Compact Finite-Difference Laplacians, Peano Remainders, and Bilateral Inverse Norms |
| `CompactNonlinear/Hermite` | 125 | Uniform Three-Node Polynomial Hermite Interpolation and Midpoint Reconstruction |
| `CompactNonlinear/MidpointFlux` | 43 | Sliding-Average Flux Deconvolution and Conservative Divergence Operators |
| `CompactNonlinear/Weights` | 39 | Classical Jiang–Shu Nonlinear Weights and Stencil Blending |
| `CompartmentalChain` | 16 | Conservative Finite-Chain Advection-Diffusion-Removal Operators |
| `ComplexStepDerivative` | 87 | Complex-Step Numerical Differentiation |
| `ContinuousSBP/MultiBlock` | 109 | Multi-Block Continuous Summation-by-Parts Operators |
| `ContinuousSBP/SingleBlock` | 154 | Continuous Curvilinear Summation-by-Parts Operators on a Single Block |
| `ContinuousSBP/WaveStability` | 30 | SBP Constraint Projection Operators and Semi-Discrete Acoustic Wave Stability |
| `DelfourNLS` | 91 | Conservative Crank–Nicolson Finite-Difference Scheme for the 1D Cubic NLS |
| `DiffusionDamping` | 51 | Symmetric Difference Combinations, Fourier Diffusion Symbols, and $h$-Elliptic Damping |
| `Dirichlet2DSpectral` | 76 | Spectral Diagonalization, Conditioning, and Symmetry Degeneracy of 2D Dirichlet Laplacians |
| `DirichletInverseBound` | 16 | Discrete Green's Matrix and Operator Norm Bounds for 1D Dirichlet Stencils |
| `DirichletLaplacian` | 56 | Discrete Sine Transform, Dirichlet Laplacians, and Kronecker-Sum Exponentials |
| `DirichletLaplacian2D` | 58 | Two-Dimensional Rectangular Dirichlet Laplacian and Weighted Discrete $L_2$ Space |
| `DirichletLaplacian3D` | 21 | Three-Dimensional Finite-Difference Dirichlet Laplacian |
| `DiscreteCalculus/AbelSummation` | 66 | Abel Summation by Parts and Discrete Calculus |
| `DiscreteCalculus/DifferenceOperators` | 119 | Mesh-Stepped Finite Difference Operators and Discrete Calculus |
| `DiscreteCalculus/DividedDifference` | 37 | Recursive Newton Divided Differences and Interpolation Error |
| `DiscreteGreenConvergence` | 37 | Continuous and Five-Point Discrete Planar Dirichlet Green's Functions |
| `DiscreteHarmonicBarrier` | 5 | Discrete Exterior-Sphere Barriers and Five-Point Dirichlet Convergence |
| `DiscreteLattice/GridLaplacian` | 65 | Multi-Dimensional Grid Laplacians, Discrete Green's Identity, and Boundary Masks |
| `DiscreteLattice/SymmetryReduction` | 46 | Hyperoctahedral Reflection-Sorting Reductions on Cartesian Lattices |
| `DiscretePoincare` | 26 | Discrete Neumann and Periodic Poincaré Inequalities |
| `DiscreteRolle` | 46 | Generalized Zeros, Discrete Rolle's Lemma, and Sign-Structure Preorders |
| `DividedDiffMatrix` | 20 | Newton Basis Matrix and Zero-Node Divided-Difference Factorization |
| `DividedDifference` | 39 | Newton Divided Differences and Nodal Lagrange Weight Bounds |
| `DstTwoSpectral` | 36 | Orthonormal DST-II Spectral Diagonalization of the 1D and 2D Finite-Volume Dirichlet Laplacian |
| `Eikonal/Basic` | 71 | Multi-Dimensional Godunov Upwind Local Operator for the Eikonal Equation |
| `Eikonal/Continuous` | 87 | Continuous Eikonal Equation, Interface Normal Flow, and Spherical Crossing-Time Maps |
| `EntropyConservative` | 96 | Entropy-Conservative and Entropy-Dissipative Semi-Discrete Finite-Difference Schemes |
| `EquidistributedMesh/HarmonicMap` | 49 | Variable-Diffusion Harmonic Grid Generation and Separable Decoupling |
| `EquidistributedMesh/NonuniformStencil` | 58 | Variable-Step Three-Point Stencils and Weighted Dirichlet Operators |
| `EquidistributedMesh/OneDim` | 59 | One-Dimensional Equidistribution and Diffeomorphic Mesh Generation |
| `FourierSpectral` | 79 | Periodic Fourier Spectral Differentiation Matrices and Plancherel Norm Bounds |
| `FrechetDifference` | 24 | The Fréchet Difference Operator |
| `GeneralizedStencil` | 117 | Generalized Finite-Difference Stencils and Point-Based Taylor Reconstruction |
| `GeometricGrid` | 36 | Geometrically Stretched One-Dimensional Grids and Stretching Ratio Existence |
| `GeometricGridIteration` | 20 | Fixed-Point Iteration and Global Convergence for Geometric Grid Stretching |
| `GridFlux` | 80 | Multi-Dimensional Cartesian Finite-Difference Operators, Conservation Fluxes, and Upwind Schemes |
| `HermiteInterpolation` | 27 | Unbalanced Two-Set Hermite Polynomial Interpolation and Integer Stencil Derivatives |
| `HjWeno/CellAverage` | 84 | Fifth-Order Hamilton–Jacobi Cell-Average WENO Reconstruction and Lax–Friedrichs Hamiltonians |
| `HjWeno/Weights` | 34 | Arbitrary-Order WENO Weights, Derivative Stencils, and Balsara–Shu Indicators |
| `HjWeno/Weno5` | 78 | Fifth-Order Hamilton–Jacobi WENO5 Derivative Reconstruction |
| `HjWeno/Weno7` | 79 | Seventh-Order Hamilton–Jacobi WENO7 Derivative Reconstruction |
| `HjWeno/Weno9` | 77 | Ninth-Order Hamilton–Jacobi WENO9 Derivative Reconstruction |
| `HuangOberman/Consistency` | 22 | Discrete Fractional Laplacian and Consistency of the Huang–Oberman Scheme |
| `HuangOberman/Weights` | 46 | Huang–Oberman Quadrature Weights for the 1D Fractional Laplacian |
| `HybridVariable` | 31 | Hybrid-Variable Discrete Differential Operators, Truncation Error, and Fourier Symbols |
| `ImmersedInterface` | 101 | 1D Immersed Interface Method: One-Sided Jumps, Stencil Weights, and Consistency |
| `InnerMultiscale` | 9 | Moving-Frame Inner Multiscale Expansions for Flux-Form Difference Operators |
| `IteratedForwardDiff` | 89 | Iterated Forward Difference Operators, Subset Identities, and Integral Representations |
| `LaplacianSemigroup` | 73 | Finite-Difference Contraction Semigroups, Discrete Maximum Principles, and Multi-Dimensional Lifts |
| `LatticePotentialAsymptotics` | 5 | Logarithmic Asymptotics of the Two-Dimensional Lattice Potential Kernel |
| `LatticePotentialFourier` | 13 | Fourier Representation of the Two-Dimensional Lattice Potential Kernel |

### Upwind Finite-Difference Advection-Diffusion Matrices and Symmetrization

`PaperLib.NumericalAnalysis.FiniteDifference.AdvectionDiffusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/AdvectionDiffusion.lean) · 26 public theorems · 6 definitions · 1,026 lines

General theory of 1D and 2D upwind finite-difference discretizations of steady advection-diffusion equations $-\nu \Delta u + a \cdot \nabla u = f$ with mixed homogeneous Dirichlet (inflow/left/ bottom) and Neumann (outflow/right/top) boundary conditions:

1. **1D upwind advection-diffusion operator**: `Matrix.advDiff1D` on `Fin N` with spacing `h = 1/N`, viscosity `ν > 0`, and advection speed `a : ℝ`, supporting both `a ≥ 0` (backward upwind) and `a < 0` (forward upwind), together with strict row diagonal dominance (Levy–Desplanques / Taussky invertibility), nonvanishing diagonal entries, and exact Jacobi contraction/spectral radius bounds.
2. **Real-spectrum symmetrization for constant-sign 1D upwind matrices**: explicit positive diagonal similarity transform `Matrix.advDiff1DSymWeight` reducing `advDiff1D` (for `a ≥ 0`) and its Jacobi matrix `B_J` to real symmetric tridiagonal matrices, proving that all complex eigenvalues of `B_J` are strictly real and lie in `(-1, 1)` (in contrast to pseudospectra).
3. **2D tensor-product upwind advection-diffusion operator**: `Matrix.advDiff2D` constructed via the Kronecker sum `kroneckerSum (advDiff1D Nx ν ax) (advDiff1D Ny ν ay)`, proving exact pentadiagonal / Kronecker-sum entry formulas, nonsingularity, Taussky weak diagonal dominance, real-spectrum symmetrization via `D_x ⊗ₖ D_y`, and exact 2D Jacobi spectral inclusion.

**Main declarations**

- `Matrix.advDiff1D`, `Matrix.advDiff1D_def`, `Matrix.advDiff1D_apply`, `Matrix.diag_advDiff1D_pos`, `Matrix.diag_advDiff1D_ne_zero`, `Matrix.offDiagRowSum_advDiff1D`, `Matrix.isRowDiagDominant_advDiff1D`, `Matrix.offDiagRowSum_lt_diag_advDiff1D_zero`, `Matrix.isUnit_advDiff1D`.
- `Matrix.advDiff1DPeclet`, `Matrix.advDiff1DSymWeight`, `Matrix.advDiff1DJacobiWeight`, `Matrix.advDiff1DSymMatrix`, `Matrix.isSymm_advDiff1DSymMatrix`, `Matrix.jacobiMatrix_advDiff1D_conj_symm`, `Matrix.spectrum_jacobiMatrix_advDiff1D_real_and_lt_one`.
- `Matrix.advDiff2D`, `Matrix.advDiff2D_def`, `Matrix.diag_advDiff2D_pos`, `Matrix.advDiff2D_apply_interior`, `Matrix.isRowDiagDominant_advDiff2D`, `Matrix.isUnit_advDiff2D`, `Matrix.spectrum_jacobiMatrix_advDiff2D_real_and_lt_one`.
- `Matrix.advDiff1D_two_witness`, `Matrix.advDiff2D_two_by_two_witness`.

**Literature-linked results**

- *theorem, close match* — Proves strict row diagonal dominance, nonsingularity, diagonal similarity symmetrization, and real Jacobi spectral radius &lt; 1 for 1D and 2D upwind advection-diffusion matrices. (8 declarations; Varga 2000)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Roos, Stynes & Tobiska 2008](https://doi.org/10.1007/978-3-540-34467-4), *Robust Numerical Methods for Singularly Perturbed Differential Equations*; [Varga 2000](https://doi.org/10.1007/978-3-642-05156-2), *Matrix Iterative Analysis*


### Polynomial Graph Arc Length and Closed-Form Parabolic Arc-Length Primitives

`PaperLib.NumericalAnalysis.FiniteDifference.ArcLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/ArcLength.lean) · 26 public theorems · 2 definitions · 423 lines

This module develops the exact graph arc length of univariate real polynomials on intervals and the closed-form analytic antiderivative governing quadratic (parabolic) graph arc length, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Univariate polynomial graph arc length** (`NumericalAnalysis.polyArcLength`): $$\mathcal{L}_{[a, b]}(P) = \int_a^b \sqrt{1 + P'(x)^2}\,dx,$$ together with the global $1$-Lipschitz bound $|\sqrt{1 + u^2} - \sqrt{1 + v^2}| \le |u - v|$, interval-length lower bound $b - a \le \mathcal{L}_{[a, b]}(P)$, strict positivity for $a < b$, invariance under vertical shifts $P + C$, negation $-P$, and horizontal translations $P(X + s)$, exact evaluation on affine polynomials, and $L^1$-derivative stability $|\mathcal{L}_{[a, b]}(P) - \mathcal{L}_{[a, b]}(Q)| \le \int_a^b |P'(x) - Q'(x)|\,dx$.
2. **Closed-form parabolic arc-length primitive** (`NumericalAnalysis.quadArcLengthPrim`): $$\mathcal{I}[b, c, z] = \begin{cases} \sqrt{1 + b^2}\, z, & c = 0, \\ \dfrac{(b + 2 c z)\sqrt{(b + 2 c z)^2 + 1} + \mathrm{arsinh}(b + 2 c z)}{4 c}, & c \ne 0, \end{cases}$$ with everywhere differentiability $\partial_z \mathcal{I}[b, c, z] = \sqrt{1 + (b + 2 c z)^2}$, the fundamental theorem of calculus formula for $\int_{a_1}^{a_2} \sqrt{1 + (b + 2 c x)^2}\,dx$, closed-form evaluation of `polyArcLength` on general quadratic polynomials $a_0 + b X + c X^2$, shift covariance of differences, continuous flat-curvature limit as $c \to 0$, and concrete unit-diagonal and parabolic arc-length witnesses.

**Main definitions**

- `NumericalAnalysis.polyArcLength`: oriented graph arc length $\int_a^b \sqrt{1 + P'(x)^2}\,dx$ of a univariate real polynomial $P \in \mathbb{R}[X]$.
- `NumericalAnalysis.quadArcLengthPrim`: closed-form antiderivative $\mathcal{I}[b, c, z]$ of $z \mapsto \sqrt{1 + (b + 2 c z)^2}$ with removable flat-curvature value at $c = 0$.

**Main results**

- `NumericalAnalysis.abs_sqrt_one_add_sq_sub_le`, `NumericalAnalysis.polyArcLength_nonneg`, `NumericalAnalysis.polyArcLength_ge_sub`, `NumericalAnalysis.polyArcLength_pos`, `NumericalAnalysis.polyArcLength_same`, `NumericalAnalysis.polyArcLength_symm`, `NumericalAnalysis.polyArcLength_add_adjacent`, `NumericalAnalysis.polyArcLength_C`, `NumericalAnalysis.polyArcLength_zero`, `NumericalAnalysis.polyArcLength_add_C`, `NumericalAnalysis.polyArcLength_neg`, `NumericalAnalysis.polyArcLength_comp_add_C`, `NumericalAnalysis.polyArcLength_affine`, `NumericalAnalysis.abs_polyArcLength_sub_le`: $1$-Lipschitz square-root bound, positivity and interval-length lower bounds, interval additivity, affine/translation symmetries, and $L^1$-derivative stability.
- `NumericalAnalysis.hasDerivAt_quadArcLengthPrim`, `NumericalAnalysis.integral_sqrt_one_add_linear_sq`, `NumericalAnalysis.polyArcLength_quadratic`, `NumericalAnalysis.quadArcLengthPrim_sub_shift`, `NumericalAnalysis.tendsto_quadArcLengthPrim_sub_zero`: everywhere derivative identity, closed-form quadratic polynomial arc-length evaluation, horizontal shift covariance, and flat-limit continuity as $c \to 0$.
- `NumericalAnalysis.polyArcLength_X_zero_one`, `NumericalAnalysis.polyArcLength_X_sq_zero_half`: concrete non-vacuity witnesses for $P(X) = X$ on $[0, 1]$ and $P(X) = X^2$ on $[0, 1 / 2]$.

**Literature-linked results**

- *theorem, close match* — Proves nonnegativity, translation/shift invariance, L1-derivative stability, and exact closed-form parabolic arc-length evaluation. (8 declarations; Quarteroni, Sacco & Saleri 2006)

**Sources**: [Quarteroni, Sacco & Saleri 2006](https://doi.org/10.1007/b98885), *Numerical Mathematics*; [Süli & Mayers 2003](https://doi.org/10.1017/cbo9780511801181), *An Introduction to Numerical Analysis*


### Scaled 1D and 3D Box Discrete Neumann Laplacians

`PaperLib.NumericalAnalysis.FiniteDifference.BoxNeumannLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/BoxNeumannLaplacian.lean) · 36 public theorems · 5 definitions · 612 lines

This module develops the mesh-scaled one-dimensional discrete Neumann Laplacian and its three-dimensional tensor-product counterpart on a Cartesian box `Fin Nx × Fin Ny × Fin Nz` with anisotropic grid spacings `hx, hy, hz : ℝ` and homogeneous Neumann reflection boundary conditions:

1. **Scaled 1D discrete Neumann Laplacian and implicit shifts**: `Matrix.neumannLaplacian1DScaled N h = (1 / h ^ 2) • neumannLaplacian1D N`, its symmetry, unconditional positive semidefiniteness (even at `h = 0` via totalized `1 / 0 ^ 2 = 0`), scaled Dirichlet energy identity, and positive definiteness and invertibility (`IsUnit`) of the shifted implicit operators `1 + α • neumannLaplacian1D N` and `1 + α • neumannLaplacian1DScaled N h` for all `α ≥ 0`.
2. **3D directional forward-difference operators and box Neumann Laplacian**: the Kronecker-factored forward-difference matrices `Matrix.neumannDiffX3D`, `Matrix.neumannDiffY3D`, and `Matrix.neumannDiffZ3D`, the symmetric positive semidefinite box Neumann Laplacian `Matrix.neumannLaplacian3D Nx Ny Nz hx hy hz` factored as `(1 / hx ^ 2) • (D_xᵀ * D_x) + (1 / hy ^ 2) • (D_yᵀ * D_y) + (1 / hz ^ 2) • (D_zᵀ * D_z)`, its Kronecker-sum representation, exact 3D Dirichlet energy identity, constant kernel characterization under `hx ≠ 0`, `hy ≠ 0`, `hz ≠ 0`, positive definiteness, invertibility, and coercivity of `1 + α • neumannLaplacian3D Nx Ny Nz hx hy hz` for `α ≥ 0`, and its exact 7-point 3D finite-difference stencil with homogeneous Neumann reflection.
3. **Non-vacuity and sharpness witnesses** on `Fin 2 × Fin 2 × Fin 2`: singularity of `neumannLaplacian3D 2 2 2 1 1 1` on constants, positive definiteness and invertibility of `1 + (1 / 4) • neumannLaplacian3D 2 2 2 1 1 1`, exact eigenvalue `2` of the alternating `x`-mode `fun p ↦ if p.1 = 0 then 1 else -1`, sign-sharpness failure at `α = -1 / 2`, and kernel-sharpness failure at `hx = 0`.

**Main declarations**

- `Matrix.neumannLaplacian1DScaled`, `Matrix.neumannLaplacian1DScaled_def`, `Matrix.neumannLaplacian1DScaled_apply`, `Matrix.isSymm_neumannLaplacian1DScaled`, `Matrix.posSemidef_neumannLaplacian1DScaled`, `Matrix.dotProduct_neumannLaplacian1DScaled_mulVec`, `Matrix.posDef_one_add_smul_neumannLaplacian1D`, `Matrix.isUnit_one_add_smul_neumannLaplacian1D`, `Matrix.posDef_one_add_smul_neumannLaplacian1DScaled`, `Matrix.isUnit_one_add_smul_neumannLaplacian1DScaled`.
- `Matrix.neumannDiffX3D`, `Matrix.neumannDiffY3D`, `Matrix.neumannDiffZ3D`, `Matrix.neumannDiffX3D_def`, `Matrix.neumannDiffY3D_def`, `Matrix.neumannDiffZ3D_def`, `Matrix.neumannDiffX3D_apply`, `Matrix.neumannDiffY3D_apply`, `Matrix.neumannDiffZ3D_apply`, `Matrix.neumannDiffX3D_mulVec`, `Matrix.neumannDiffY3D_mulVec`, `Matrix.neumannDiffZ3D_mulVec`.
- `Matrix.neumannLaplacian3D`, `Matrix.neumannLaplacian3D_def`, `Matrix.neumannLaplacian3D_eq_kroneckerSum`, `Matrix.neumannLaplacian3D_apply`, `Matrix.isSymm_neumannLaplacian3D`, `Matrix.posSemidef_neumannLaplacian3D`, `Matrix.dotProduct_neumannLaplacian3D_mulVec`, `Matrix.neumannLaplacian3D_mulVec_const_eq_zero`, `Matrix.neumannLaplacian3D_mulVec_eq_zero_iff_const`, `Matrix.posDef_one_add_smul_neumannLaplacian3D`, `Matrix.isUnit_one_add_smul_neumannLaplacian3D`, `Matrix.dotProduct_one_add_smul_neumannLaplacian3D_ge`, `Matrix.neumannLaplacian3D_mulVec`.
- `Matrix.not_posDef_neumannLaplacian3D_two`, `Matrix.posDef_one_add_quarter_neumannLaplacian3D_two`, `Matrix.isUnit_one_add_quarter_neumannLaplacian3D_two`, `Matrix.neumannLaplacian3D_two_mulVec_alt`, `Matrix.not_posDef_one_sub_half_neumannLaplacian3D_two`, `Matrix.neumannLaplacian3D_two_degenerate_hx_mulVec_alt`.

**Literature-linked results**

- *theorem, exact match* — Proves symmetry, positive semidefiniteness, Kronecker-sum decomposition, constant-vector kernel characterization, and positive definiteness of implicit shifts 1 + s L. (9 declarations; LeVeque 2007)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Morton & Mayers 2005](https://doi.org/10.1017/cbo9780511812248), *Numerical Solution of Partial Differential Equations*


### Three-Dimensional Box Discrete Neumann Sobolev and Inverse Inequalities

`PaperLib.NumericalAnalysis.FiniteDifference.BoxNeumannSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/BoxNeumannSobolev.lean) · 54 public theorems · 15 definitions · 1,459 lines

Discrete inner products, $\ell^2$/$\ell^4$/$\ell^\infty$/$H_h^1$ norms, discrete integration by parts, inverse inequalities, and the discrete $\ell^4$ Sobolev inequality on three-dimensional cell-centered uniform Cartesian grids `Fin N × Fin N × Fin N` with homogeneous Neumann boundary conditions.

**Main declarations**

- `NumericalAnalysis.boxCellInner3D`, `NumericalAnalysis.boxCellNormSq3D`, `NumericalAnalysis.boxCellL2Norm3D`, `NumericalAnalysis.boxCellL4Pow3D`, `NumericalAnalysis.boxCellL4Norm3D`, `NumericalAnalysis.boxFwdDiffX3D`, `NumericalAnalysis.boxFwdDiffY3D`, `NumericalAnalysis.boxFwdDiffZ3D`, `NumericalAnalysis.boxGradNormSq3D`, `NumericalAnalysis.boxGradL2Norm3D`, `NumericalAnalysis.boxH1NormSq3D`, `NumericalAnalysis.boxH1Norm3D`: 3D discrete inner product, $\ell^2$, $\ell^4$, forward-difference gradient, and $H_h^1$ norms with `boxFwdDiff` vanishing on the outflow face.
- `NumericalAnalysis.boxCellInner3D_neumannLaplacian3D_self`, `NumericalAnalysis.boxCellInner3D_neumannLaplacian3D_comm`, `NumericalAnalysis.boxGradNormSq3D_eq_sum_diff`: exact 3D summation-by-parts identity and forward-difference factorization of `boxGradNormSq3D`.
- `NumericalAnalysis.gridLinftyNorm_le_inv_boxCellL2Norm3D`, `NumericalAnalysis.boxCellL4Norm3D_le_inv_boxCellL2Norm3D`: trivial 3D discrete inverse estimates $\|u\|_\infty \le h^{-3/2} \|u\|_2$ and $\|u\|_4 \le h^{-3/4} \|u\|_2$.
- `NumericalAnalysis.gridLinftyNorm_le_box_h1_inverse`, `NumericalAnalysis.boxCellL4Norm3D_le_sobolev`: 3D discrete Neumann $\ell^\infty$ inverse-Sobolev inequality $\|u\|_\infty \le 18 h^{-1/2} (L_\Omega^{-1}\|u\|_2 + \|\nabla_h u\|_2)$ and 3D discrete $\ell^4$ Sobolev inequality via even-reflected tent extension to $\mathbb{Z}^3$.
- `NumericalAnalysis.boxNeumannSobolev_two_const_witness`, `NumericalAnalysis.boxNeumannSobolev_two_alt_witness`, `NumericalAnalysis.boxNeumannSobolev_two_zero_h_witness`: non-vacuity and sharpness witnesses on `Fin 2 × Fin 2 × Fin 2`.

**Literature-linked results**

- *theorem, close match* — Proves 3D discrete integration by parts for the Neumann Laplacian, L-infinity and L4 inverse inequalities, and the discrete 3D L4 Sobolev embedding inequality. (7 declarations; Vohralík 2005)

**Sources**: [Quarteroni & Valli 1994](https://doi.org/10.1007/978-3-540-85268-1), *Numerical Approximation of Partial Differential Equations*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Vohralík 2005](https://doi.org/10.1080/01630560500444533), *On the Discrete Poincaré–Friedrichs Inequalities for Nonconforming Approximations of the Sobolev Space H 1*


### Centered No-Flux Divergence Operators and 2D DCT-II Spectral Diagonalization

`PaperLib.NumericalAnalysis.FiniteDifference.CenteredDivergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/CenteredDivergence.lean) · 38 public theorems · 5 definitions · 795 lines

This module develops two closely related finite-difference tools built on `PaperLib.NumericalAnalysis.FiniteDifference.NeumannLaplacian`:

1. **Two-dimensional anisotropic DCT-II diagonalization of the Neumann Laplacian**: tensor-product orthogonality `C_{Nx} ⊗ₖ C_{Ny} ∈ O(Fin Nx × Fin Ny)` and exact orthogonal diagonalization of `(dx ^ 2)⁻¹ • (L_{Nx} ⊗ₖ I) + (dy ^ 2)⁻¹ • (I ⊗ₖ L_{Ny})`, together with nonnegativity, strict positivity on nonzero modes, and symmetric positive semidefiniteness.
2. **One- and two-dimensional no-flux centered continuity divergence and `L_cont`**: the cell-centered divergence matrix `Matrix.centeredDivMatrix N` implementing `(D_N m)_i = (m_{i+1} - m_{i-1}) / 2` with odd no-flux ghost reflections `m_{-1} = -m_0` and `m_N = -m_{N-1}`, exact discrete mass conservation `∑ i, (D_N *ᵥ m) i = 0`, the symmetric positive semidefinite continuity Laplacian `Matrix.centeredContinuityLaplacian N = D_N * D_Nᵀ`, its exact DCT-II eigenvalues `sin²(k π / N) = (1 - cos(2 k π / N)) / 2` and diagonalization `L_{cont, N} = C_N * diagonal μ * C_Nᵀ`, 2D anisotropic Kronecker-sum diagonalization, positive definiteness of the shifted operator `1 + α • L_{cont}`, and concrete witnesses on `Fin 1`, `Fin 2`, `Fin 3`, and `Fin 2 × Fin 2`.

**Main definitions**

- `Matrix.centeredDivMatrix`: 1D `N × N` no-flux centered continuity divergence matrix.
- `Matrix.centeredContinuityLaplacian`: 1D continuity Laplacian `D_N * D_Nᵀ`.
- `Matrix.centeredContinuityLaplacianEig`: `k`-th eigenvalue `sin²(k π / N)` of `Matrix.centeredContinuityLaplacian N`.
- `Matrix.centeredDivX`, `Matrix.centeredDivY`: 2D no-flux centered divergence matrices in the `x` and `y` coordinates.

**Main results**

- `Matrix.dctTwoMatrix_kronecker_transpose_mul_self`, `Matrix.dctTwoMatrix_kronecker_mul_transpose`, `Matrix.dctTwoMatrix_kronecker_mem_orthogonalGroup`, `Matrix.neumannLaplacian1D_kroneckerSum_eq_dctTwoMatrix_mul_diagonal`, `Matrix.neumannLaplacian1D_kroneckerSum_eig_nonneg`, `Matrix.neumannLaplacian1D_kroneckerSum_eig_pos_of_ne_zero`, `Matrix.posSemidef_neumannLaplacian1D_kroneckerSum`: 2D Kronecker-sum DCT-II diagonalization and positive semidefiniteness of the anisotropic discrete Neumann Laplacian.
- `Matrix.centeredDivMatrix_def`, `Matrix.centeredDivMatrix_apply`, `Matrix.centeredDivMatrix_one`, `Matrix.centeredDivMatrix_mulVec_of_antisymm`, `Matrix.centeredDivMatrix_transpose_mulVec_of_reflect`, `Matrix.sum_centeredDivMatrix_mulVec`: ghost-reflection actions and discrete mass conservation.
- `Matrix.centeredContinuityLaplacian_def`, `Matrix.isSymm_centeredContinuityLaplacian`, `Matrix.posSemidef_centeredContinuityLaplacian`, `Matrix.centeredContinuityLaplacian_mulVec_const_eq_zero`, `Matrix.centeredContinuityLaplacianEig_def`, `Matrix.centeredContinuityLaplacianEig_eq_half_one_sub_cos`, `Matrix.centeredContinuityLaplacianEig_zero`, `Matrix.centeredContinuityLaplacianEig_nonneg`, `Matrix.centeredContinuityLaplacianEig_le_one`, `Matrix.mulVec_centeredContinuityLaplacian_discreteCosineMode`, `Matrix.centeredContinuityLaplacian_mul_dctTwoMatrix`, `Matrix.centeredContinuityLaplacian_eq_dctTwoMatrix_mul_diagonal`, `Matrix.posDef_one_add_smul_centeredContinuityLaplacian`: `L_{cont} = D * Dᵀ`, exact DCT-II spectral diagonalization, and shifted positive definiteness.
- `Matrix.centeredDivX_def`, `Matrix.centeredDivY_def`, `Matrix.centeredDivX_mul_transpose`, `Matrix.centeredDivY_mul_transpose`, `Matrix.centeredContinuityLaplacian_kroneckerSum_eq_dctTwoMatrix_mul_diagonal`, `Matrix.posSemidef_centeredContinuityLaplacian_kroneckerSum`, `Matrix.posDef_one_add_smul_centeredContinuityLaplacian_kroneckerSum`: 2D Kronecker-sum DCT-II diagonalization and shifted SPD property.
- `Matrix.centeredContinuityLaplacian_one`, `Matrix.centeredContinuityLaplacian_two_eigenpairs`, `Matrix.not_posDef_centeredContinuityLaplacian_two`, `Matrix.centeredContinuityLaplacian_three_eigenpairs`, `Matrix.posDef_one_add_centeredContinuityLaplacian_kroneckerSum_two_two`: concrete witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves tensor-product DCT-II orthogonality and exact orthogonal diagonalization of the 2D Neumann Laplacian and 1D/2D centered continuity Laplacians. (8 declarations; Strang 1999)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Plonka, Potts, Steidl & Tasche 2018](https://doi.org/10.1007/978-3-030-04306-3), *Numerical Fourier Analysis*; [Strang 1999](https://doi.org/10.1137/s0036144598336745), *The Discrete Cosine Transform*


### Higher-Order Centered Difference Operators (1D and 2D Cartesian Grids)

`PaperLib.NumericalAnalysis.FiniteDifference.CenteredExpansion.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/CenteredExpansion/Basic.lean) · 56 public theorems · 14 definitions · 585 lines

This module develops the algebraic theory of higher-order centered finite-difference operators on additive commutative groups, real vector spaces, and 2D Cartesian integer grids:

1. **1D centered difference operators**: `evenCenteredDiff` ($\delta^{2k}$), binomial closed form, explicit $k = 1, 2, 3, 4$ formulas, linearity, shift commutation, reflection symmetry, and $(2k+1)$-point stencil congruence; plus `oddAvgDiff` ($\mu\delta$), `oddMixedCenteredDiff` ($\mu\delta^{2k+1}$), `oddIteratedAvgDiff` ($(\mu\delta)^m$), and the 7-point identity $(\mu\delta)^3 = \mu\delta^3 + \frac{1}{4}\mu\delta^5$.
2. **2D Cartesian grid difference operators** on `ℤ × ℤ → ℝ`: `gridEvenDiffX`, `gridEvenDiffY`, `gridAxisEvenDiff`, `gridAvgDiffX`, `gridAvgDiffY`, `gridAvgDiffX3`, `gridAvgDiffY3`, `gridIterAvgDiffX3`, `gridIterAvgDiffY3`, and `gridAxisDot`.

**Main declarations**

- `NumericalAnalysis.evenCenteredDiff`, `NumericalAnalysis.evenCenteredDiff_eq_sum_choose`, `NumericalAnalysis.evenCenteredDiff_one`, `NumericalAnalysis.evenCenteredDiff_two`, `NumericalAnalysis.evenCenteredDiff_three`, `NumericalAnalysis.evenCenteredDiff_four`, `NumericalAnalysis.evenCenteredDiff_add`, `NumericalAnalysis.evenCenteredDiff_sub`, `NumericalAnalysis.evenCenteredDiff_smul`, `NumericalAnalysis.evenCenteredDiff_const`, `NumericalAnalysis.evenCenteredDiff_congr`, `NumericalAnalysis.evenCenteredDiff_shift`.
- `NumericalAnalysis.oddAvgDiff`, `NumericalAnalysis.oddMixedCenteredDiff`, `NumericalAnalysis.oddIteratedAvgDiff`, `NumericalAnalysis.oddIteratedAvgDiff_three_eq`.
- `NumericalAnalysis.gridEvenDiffX`, `NumericalAnalysis.gridEvenDiffY`, `NumericalAnalysis.gridAxisEvenDiff`, `NumericalAnalysis.gridAvgDiffX`, `NumericalAnalysis.gridAvgDiffY`, `NumericalAnalysis.gridAvgDiffX3`, `NumericalAnalysis.gridAvgDiffY3`, `NumericalAnalysis.gridIterAvgDiffX3`, `NumericalAnalysis.gridIterAvgDiffY3`, `NumericalAnalysis.gridAxisDot`.

**Literature-linked results**

- *theorem, close match* — Proves binomial closed forms, explicit 3/5/7/9-point centered difference formulas, shift commutation, and 2D iterated average-difference identities. (9 declarations; Fornberg 1988)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Collatz 1960](https://doi.org/10.1007/978-3-642-88434-4), *The Numerical Treatment of Differential Equations*; [Fornberg 1988](https://doi.org/10.1090/s0025-5718-1988-0935077-0), *Generation of Finite Difference Formulas on Arbitrarily Spaced Grids*


### Hyperbolic `arsinh` Inversion Symbols, Subgrid Chebyshev Coefficients, and Taylor Consistency

`PaperLib.NumericalAnalysis.FiniteDifference.CenteredExpansion.Taylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/CenteredExpansion/Taylor.lean) · 32 public theorems · 4 definitions · 902 lines

This module develops the hyperbolic `arsinh` inversion coefficients, discrete subgrid Chebyshev coefficients, arbitrary-order Taylor expansions of centered differences, and $\mathcal{O}(h^{2p})$ consistency with polynomial exactness and sharp leading-error witnesses:

1. **Hyperbolic `arsinh` inversion and subgrid Chebyshev coefficients**: `arsinhHalfSqCoeff`, `evenCenteredDiffPolyCoeff`, the all-orders combinatorial cancellation identity $\sum_{k=1}^{\min(p, m)} c_k \alpha_{k, m} = \delta_{m, 1}$ ($1 \le m \le p$), and `subgridDiffCoeff` converging to `arsinhHalfSqCoeff` as $n \to \infty$.
2. **Arbitrary-order Taylor expansions and $\mathcal{O}(h^{2p})$ consistency**: `evenCenteredDiff_taylor_isBigO`, low-order expansions, the $\mathcal{O}(h^{2p})$ consistency theorem for `truncatedArsinhLaplacian1D`, polynomial exactness on degree $< 2p + 2$, and a sharp non-vanishing leading-error witness on $t \mapsto t^{2p+2}$.

**Main declarations**

- `NumericalAnalysis.arsinhHalfSqCoeff`, `NumericalAnalysis.evenCenteredDiffPolyCoeff`, `NumericalAnalysis.sum_arsinhHalfSqCoeff_mul_evenCenteredDiffPolyCoeff`, `NumericalAnalysis.subgridDiffCoeff`, `NumericalAnalysis.tendsto_subgridDiffCoeff`.
- `NumericalAnalysis.evenCenteredDiff_taylor_isBigO`, `NumericalAnalysis.evenCenteredDiff_one_taylor_isBigO`, `NumericalAnalysis.evenCenteredDiff_two_taylor_isBigO`, `NumericalAnalysis.evenCenteredDiff_three_taylor_isBigO`, `NumericalAnalysis.oddAvgDiff_taylor_isBigO`, `NumericalAnalysis.oddMixedCenteredDiff_one_taylor_isBigO`.
- `NumericalAnalysis.truncatedArsinhLaplacian1D`, `NumericalAnalysis.truncatedArsinhLaplacian1D_sub_deriv2_isBigO`, `NumericalAnalysis.truncatedArsinhLaplacian1D_pow_eq_iteratedDeriv`, `NumericalAnalysis.truncatedArsinhLaplacian1D_pow_leading_error`.

**Literature-linked results**

- *theorem, exact match* — Proves the combinatorial cancellation identity for arsinh inversion, subgrid limit convergence, arbitrary-order Taylor expansions, O(h^{2p}) consistency, and exact polynomial reproduction. (8 declarations; Fornberg 1988)

**Sources**: [Fornberg 1996](https://doi.org/10.1017/cbo9780511626357), *A Practical Guide to Pseudospectral Methods*; [Collatz 1960](https://doi.org/10.1007/978-3-642-88434-4), *The Numerical Treatment of Differential Equations*; [Fornberg 1988](https://doi.org/10.1090/s0025-5718-1988-0935077-0), *Generation of Finite Difference Formulas on Arbitrarily Spaced Grids*


### Arbitrary-Order Centered Finite-Difference Operators and Conservation Form

`PaperLib.NumericalAnalysis.FiniteDifference.CenteredOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/CenteredOperator.lean) · 41 public theorems · 9 definitions · 1,120 lines

This module develops the general theory of arbitrary-order uniform centered finite-difference operators $\Delta_h^{p, q}$ approximating $p$-th derivatives to order $2q$ via the center row of the Fornberg differentiation matrix (`PaperLib.NumericalAnalysis.FiniteDifference.Stencil`), building on `centeredHalfWidth` from `PaperLib.NumericalAnalysis.FiniteDifference.CenteredStencil` and covering:

1. **Centered uniform stencils and field-polymorphic Fornberg weights**: `centeredDiffStencil`, `centeredFieldDiffWeights`, injectivity, parity reflection symmetry (`centeredFieldDiffWeights_rev`), zero row sum (`centeredFieldDiffWeights_sum_zero`), odd-parity moment cancellation (`centeredFieldDiffWeights_sum_pow_parity`), and exact monomial/polynomial moments up to degree $< p + 2q$ for both odd and even $p$.
2. **Function-valued centered difference operator and Taylor asymptotics**: `centeredFunDiffOp`, linearity and shift invariance, arbitrary-order polynomial exactness (`centeredFunDiffOp_poly_exact`), and the sharp $\mathcal{O}(h^{2q+2})$ Taylor expansion (`centeredFunDiffOp_taylor_isBigO`) with explicit leading error coefficient `centeredErrorCoeff`.
3. **Conservative flux-difference form for $p = 1$**: `centeredNumFlux`, telescoping flux-difference factorization (`centeredDiffStencil_one_eq_flux_diff`, `centeredFunDiffOp_one_eq_flux_diff`), and constant-state flux consistency (`centeredNumFlux_const`).
4. **Closed-form low-order formulas and sharpness witnesses**: `centeredFunDiffOp_one_one`, `centeredFunDiffOp_two_one`, `centeredNumFlux_one`, `centeredErrorCoeff_one_one`, `centeredErrorCoeff_two_one`, `centeredFunDiffOp_one_one_cubic_error`, and `centeredFunDiffOp_two_one_quartic_error`.

**Main declarations**

- `NumericalAnalysis.centeredHalfWidth_zero`, `NumericalAnalysis.centeredHalfWidth_one`, `NumericalAnalysis.centeredHalfWidth_two`, `NumericalAnalysis.centeredDiffStencil`, `NumericalAnalysis.centeredDiffStencil_injective`, `NumericalAnalysis.centeredFieldDiffWeights`, `NumericalAnalysis.centeredFieldDiffWeights_rev`, `NumericalAnalysis.centeredFieldDiffWeights_sum_zero`, `NumericalAnalysis.centeredFieldDiffWeights_sum_pow_parity`.
- `NumericalAnalysis.centeredFunDiffOp`, `NumericalAnalysis.centeredFunDiffOp_add`, `NumericalAnalysis.centeredFunDiffOp_sub`, `NumericalAnalysis.centeredFunDiffOp_smul`, `NumericalAnalysis.centeredFunDiffOp_const`, `NumericalAnalysis.centeredFunDiffOp_shift`, `NumericalAnalysis.centeredErrorCoeff`, `NumericalAnalysis.centeredFunDiffOp_poly_exact`, `NumericalAnalysis.centeredFunDiffOp_taylor_isBigO`.
- `NumericalAnalysis.centeredNumFlux`, `NumericalAnalysis.centeredDiffStencil_one_eq_flux_diff`, `NumericalAnalysis.centeredFunDiffOp_one_eq_flux_diff`, `NumericalAnalysis.centeredNumFlux_const`.
- `NumericalAnalysis.centeredFunDiffOp_one_one`, `NumericalAnalysis.centeredFunDiffOp_two_one`, `NumericalAnalysis.centeredErrorCoeff_one_one`, `NumericalAnalysis.centeredErrorCoeff_two_one`, `NumericalAnalysis.centeredNumFlux_one`, `NumericalAnalysis.centeredFunDiffOp_one_one_cubic_error`, `NumericalAnalysis.centeredFunDiffOp_two_one_quartic_error`.

**Literature-linked results**

- *theorem, exact match* — Proves weight reflection symmetry, polynomial exactness, O(h^{2q}) Taylor consistency, and conservative flux-difference equivalence for first derivatives. (8 declarations; Fornberg 1988)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Fornberg 1996](https://doi.org/10.1017/cbo9780511626357), *A Practical Guide to Pseudospectral Methods*; [Fornberg 1988](https://doi.org/10.1090/s0025-5718-1988-0935077-0), *Generation of Finite Difference Formulas on Arbitrarily Spaced Grids*


### Arbitrary-Order Centered Stencil Finite Differences and Uniform Taylor Remainders

`PaperLib.NumericalAnalysis.FiniteDifference.CenteredStencil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/CenteredStencil.lean) · 34 public theorems · 6 definitions · 823 lines

This module develops arbitrary-order centered finite-difference operators $\Delta_h^{p, q}$ of derivative order $p$ and accuracy order $2q$ on uniform one-dimensional grids $G_{a, h}(u)_i = u(a + i h)$ taking values in an arbitrary real normed space $E$.

**Main declarations**

- `NumericalAnalysis.gridSample`: uniform grid sampling operator $i \mapsto u(a + i h)$.
- `NumericalAnalysis.centeredHalfWidth`: centered stencil half-width $M(p, q) = \lfloor (p - 1) / 2 \rfloor + q$.
- `NumericalAnalysis.symmIntStencil`, `NumericalAnalysis.symmIntStencil_injective`, and `NumericalAnalysis.symmIntStencil_rev`: symmetric integer stencil $\{-M, \dots, 0, \dots, M\}$.
- `NumericalAnalysis.centeredDiffWeights`, `NumericalAnalysis.centeredDiffWeights_symm`, and `NumericalAnalysis.centeredDiffWeights_center_of_odd`: centered finite-difference weights extracted from the center row of `fornbergDiffMatrix`, parity symmetry under reversal, and vanishing center weight for odd derivative orders.
- `NumericalAnalysis.centeredDiffOp`, `NumericalAnalysis.centeredDiffOp_zero`, `NumericalAnalysis.centeredDiffOp_add`, `NumericalAnalysis.centeredDiffOp_sub`, and `NumericalAnalysis.centeredDiffOp_smul`: the centered finite-difference operator $\Delta_h^{p, q}$ on `ℤ → E` and its linearity laws.
- `NumericalAnalysis.centeredDiffErrorConst` and `NumericalAnalysis.centeredDiffErrorConst_nonneg`: explicit non-negative Taylor remainder constant.
- `NumericalAnalysis.centeredDiffWeights_one_one`, `NumericalAnalysis.centeredDiffWeights_two_one`, `NumericalAnalysis.centeredDiffOp_one_one`, and `NumericalAnalysis.centeredDiffOp_two_one`: closed-form three-point formulas at orders $(p, q) = (1, 1)$ and $(2, 1)$.
- `NumericalAnalysis.sum_centeredDiffWeights_mul_pow`, `NumericalAnalysis.centeredDiffOp_gridSample_taylorWithin`, and `NumericalAnalysis.centeredDiffOp_gridSample_taylor`: algebraic moment exactness up to degree $< p + 2q$ (including the superconvergence parity step at even $p$) and exactness on Taylor polynomials of degree $< p + 2q$.
- `NumericalAnalysis.norm_centeredDiffOp_gridSample_sub_le` and `NumericalAnalysis.centeredDiffOp_gridSample_sub_isBigO`: uniform quantitative $O(|h|^{2q})$ Taylor remainder bound on $C^{p + 2q}$ functions over arbitrary real normed spaces and local $\mathcal{O}(h^{2q})$ consistency under `ContDiffAt`.
- `NumericalAnalysis.centeredDiffOp_gridSample_polynomial`, `NumericalAnalysis.centeredDiffOp_gridSample_pow`, `NumericalAnalysis.centeredDiffOp_one_one_cubic_error`, and `NumericalAnalysis.centeredDiffOp_two_one_quartic_error`: polynomial exactness and sharp leading-error witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves stencil weight symmetry, moment equations, uniform Taylor remainder bounds, O(h^{2q}) convergence, and polynomial exactness. (7 declarations; Fornberg 1998)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Fornberg 1996](https://doi.org/10.1017/cbo9780511626357), *A Practical Guide to Pseudospectral Methods*; [Fornberg 1988](https://doi.org/10.1090/s0025-5718-1988-0935077-0), *Generation of Finite Difference Formulas on Arbitrarily Spaced Grids*; [Fornberg 1998](https://doi.org/10.1137/s0036144596322507), *Classroom Note: Calculation of Weights in Finite Difference Formulas*


### Centered Finite-Difference Stencils, Parity Superconvergence, and Banach-Space Accuracy Order

`PaperLib.NumericalAnalysis.FiniteDifference.CenteredStencilOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/CenteredStencilOrder.lean) · 67 public theorems · 6 definitions · 883 lines

This module develops the algebraic and analytic accuracy theory of uniform `(2p + 1)`-point centered finite-difference approximations to `k`-th order derivatives on real modules and Banach spaces, following classical finite-difference theory (Fornberg 1988; Zorío, Baeza, and Mulet 2017; Carrillo and Parés 2019).

**Main declarations**

- `NumericalAnalysis.centeredCenter` and `NumericalAnalysis.centeredNodes`: central index and uniform symmetric nodes `x_j = j - p ∈ {-p, ..., p}`, with `NumericalAnalysis.centeredNodes_rev` and `NumericalAnalysis.centeredNodes_injective`.
- `NumericalAnalysis.centeredDiffWeight`: `k`-th order centered Fornberg weights at the stencil center, with `NumericalAnalysis.centeredDiffWeight_eq_zero_of_lt`, `NumericalAnalysis.centeredDiffWeight_rev`, `NumericalAnalysis.sum_centeredDiffWeight_mul_pow`, and superconvergence `NumericalAnalysis.sum_centeredDiffWeight_mul_pow_two_mul_add_one`.
- `NumericalAnalysis.centeredAccuracyOrder`: formal accuracy order `ω(p, k) = 2 * p - 2 * ((k - 1) / 2)`, with `NumericalAnalysis.add_centeredAccuracyOrder_eq`, `NumericalAnalysis.one_le_centeredAccuracyOrder`, `NumericalAnalysis.two_mul_add_two_sub_le_add_one_centeredAccuracyOrder`, and unified exactness `NumericalAnalysis.sum_centeredDiffWeight_mul_pow_of_lt`.
- `NumericalAnalysis.centeredStencilDeriv` and `NumericalAnalysis.centeredStencilDerivLinearMap`: step-scaled `k`-th order centered stencil operator on `Fin (2 * p + 1) → E`, with reflection invariance `NumericalAnalysis.centeredStencilDeriv_neg_step`, norm bound `NumericalAnalysis.norm_centeredStencilDeriv_le`, and vector polynomial exactness `NumericalAnalysis.centeredStencilDeriv_eq_iteratedDeriv_sum_pow_smul`.
- `NumericalAnalysis.centeredStencilDeriv_sub_iteratedDeriv_sub_leading_isLittleO`, `NumericalAnalysis.centeredStencilDeriv_sub_iteratedDeriv_isBigO`, and `NumericalAnalysis.centeredStencilDeriv_sub_iteratedDeriv_isBigO_of_div_le`: Peano expansion and `O(h ^ centeredAccuracyOrder p k)` accuracy on Banach spaces.
- `NumericalAnalysis.centeredStencilDeriv_one_one`, `NumericalAnalysis.centeredStencilDeriv_one_two`, `NumericalAnalysis.centeredStencilDeriv_one_one_cubic_sub_iteratedDeriv`, and `NumericalAnalysis.not_centeredStencilDeriv_one_one_cubic_isLittleO`: three-node closed forms and optimal `O(h ^ 2)` sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves weight symmetry, parity superconvergence for centered stencils, accuracy order formulas, and Banach-space Peano/Taylor O(h^{omega}) asymptotics with sharpness witnesses. (9 declarations; Zorío, Baeza & Mulet 2016)

**Sources**: [Fornberg 1996](https://doi.org/10.1017/cbo9780511626357), *A Practical Guide to Pseudospectral Methods*; [Gustafsson 2007](https://doi.org/10.1007/978-3-540-74993-6), *High Order Difference Methods for Time Dependent PDE*; [Fornberg 1988](https://doi.org/10.1090/s0025-5718-1988-0935077-0), *Generation of Finite Difference Formulas on Arbitrarily Spaced Grids*; [Zorío, Baeza & Mulet 2016](https://doi.org/10.1007/s10915-016-0298-2), *An Approximate Lax–Wendroff-Type Procedure for High Order Accurate Schemes for Hyperbolic Conservation Laws*


### Centered Finite-Difference Operators and Taylor Remainder Bounds

`PaperLib.NumericalAnalysis.FiniteDifference.CenteredTaylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/CenteredTaylor.lean) · 18 public theorems · 1 definitions · 371 lines

This module develops centered second-order finite-difference quotients on `ℝ`, exact convergent power-series expansions of centered advection-diffusion combinations on balls of analyticity, and quantitative compact-interval Taylor remainder bounds:

1. **Centered second finite-difference operator (`centeredSecondDiff`)**: definition and `@[simp, grind =]` algebraic, shift, and polynomial evaluation API (complementing `NumericalAnalysis.centeredFirstDiff` in `OneSidedDifference`).
2. **Analytic power-series expansion**: `hasSum_centeredAdvDiff_of_hasFPowerSeriesOnBall` and `tsum_centeredAdvDiff_of_hasFPowerSeriesOnBall`, expanding `ε⁻¹ * (a * ((f (s + ε) - f (s - ε)) / 2) + b * (f (s + ε) - 2 * f s + f (s - ε)))` into odd-order advective and even-order diffusive Taylor derivatives on `Metric.eball s R`.
3. **Finite-order Taylor remainder bounds on compact intervals**: explicit bounds `abs_sub_taylor_order_zero_le`, `abs_sub_taylor_order_one_le`, `abs_sub_taylor_order_two_le`, and `abs_centeredSecondDiff_sub_deriv2_le` under `ContDiff` regularity and `Set.Icc (s - r) (s + r)` derivative bounds, plus an explicit witness on `Real.exp` (`hasSum_centeredAdvDiff_exp`).

**Main declarations**

- `NumericalAnalysis.centeredSecondDiff`, `NumericalAnalysis.centeredSecondDiff_def`.
- `NumericalAnalysis.hasSum_centeredAdvDiff_of_hasFPowerSeriesOnBall`, `NumericalAnalysis.tsum_centeredAdvDiff_of_hasFPowerSeriesOnBall`.
- `NumericalAnalysis.abs_sub_taylor_order_zero_le`, `NumericalAnalysis.abs_sub_taylor_order_one_le`, `NumericalAnalysis.abs_sub_taylor_order_two_le`, `NumericalAnalysis.abs_centeredSecondDiff_sub_deriv2_le`, `NumericalAnalysis.hasSum_centeredAdvDiff_exp`.

**Literature-linked results**

- *theorem, exact match* — Proves exact power-series expansions of centered advection-diffusion operators on balls of analyticity and quantitative Taylor remainder bounds for centeredSecondDiff. (6 declarations; LeVeque 2007)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Süli & Mayers 2003](https://doi.org/10.1017/cbo9780511801181), *An Introduction to Numerical Analysis*


### Central Finite-Difference Taylor Remainders and Parametric Partial-Derivative Calculus

`PaperLib.NumericalAnalysis.FiniteDifference.CentralDifference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/CentralDifference.lean) · 57 public theorems · 4 definitions · 952 lines

This module develops quantitative one-dimensional symmetric central finite-difference Taylor remainder bounds and two-variable parametric partial-derivative and periodic-strip utilities for real- and complex-valued functions:

1. **Symmetric Central Finite-Difference Quotients and Interior Mean-Value Bounds**: first- and second-order central difference quotients `CentralDifference.centralDiff1`, `CentralDifference.centralDiff1Rem`, and `CentralDifference.centralDiff2`, the endpoint-continuous interior mean-value bound `CentralDifference.norm_sub_le_of_continuousOn_hasDerivAt`, and quantitative $O(\delta^2)$ remainder estimates assuming only endpoint continuity on $[s - |\delta|, s + |\delta|]$ and interior differentiability on $(s - |\delta|, s + |\delta|)$.
2. **Recursive Bounded Interior Derivatives**: the inductive regularity predicate `CentralDifference.HasBoundedDerivsOn` on compact intervals $[a, b]$, its order/bound/domain monotonicity and algebraic closure under addition, negation, subtraction, scalar multiplication, complex conjugation, Leibniz multiplication, affine shifts, and oscillatory plane waves, plus non-constant positive and negative witnesses.
3. **$O(\delta^2)$ Taylor Remainder Bounds**: unified first- and second-order central difference, midpoint-average, and remainder bounds for both `CentralDifference.HasBoundedDerivsOn` (orders $1$–$4$) and global `ContDiff` functions.
4. **Parametric Partial Derivatives, Clairaut Symmetry, and Periodic Strip Bounds**: regularity of first-factor iterated partial derivatives on $\mathbb{R} \times E$, mixed-partial symmetry $\partial_x \partial_t f = \partial_t \partial_x f$ for $C^2$ fields, smoothness of squared complex modulus, and uniform bounds on $[t_1, t_2] \times \mathbb{R}$ for spatially periodic continuous fields.

**Main declarations**

- `CentralDifference.centralDiff1`, `CentralDifference.centralDiff1Rem`, `CentralDifference.centralDiff2`: first- and second-order symmetric central finite-difference quotients and first-order derivative remainder.
- `CentralDifference.norm_sub_le_of_continuousOn_hasDerivAt`, `CentralDifference.norm_centralDiff1_sub_le_of_interior`, `CentralDifference.norm_centralDiff2_sub_le_of_interior`: interior mean-value and symmetric central-difference Taylor remainder bounds.
- `CentralDifference.HasBoundedDerivsOn`, `CentralDifference.exists_hasBoundedDerivsOn`, `CentralDifference.exists_not_hasBoundedDerivsOn`: recursive bounded interior derivative predicate with algebraic closure and non-constant/negative witnesses.
- `CentralDifference.norm_centralDiff1_sub_of_order3`, `CentralDifference.norm_centralDiff2_sub_of_order4`, `CentralDifference.norm_centralDiff1Rem_le`, `CentralDifference.norm_centralDiff2_le`: quantitative central-difference bounds under `CentralDifference.HasBoundedDerivsOn` and `ContDiff`.
- `CentralDifference.contDiff_iteratedDeriv_fst_param`, `CentralDifference.deriv_snd_deriv_fst_eq`, `CentralDifference.exists_strip_bound_of_periodic_continuous`: parametric partial-derivative regularity, Clairaut mixed-partial symmetry, and periodic strip bounds.

**Literature-linked results**

- *theorem, exact match* — Proves quantitative O(h^2) central-difference Taylor error bounds from interior derivative bounds, parametric partial-derivative calculus, and periodic strip bounds. (7 declarations; LeVeque 2007)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Süli & Mayers 2003](https://doi.org/10.1017/cbo9780511801181), *An Introduction to Numerical Analysis*


### Fourth-Order Central Differences and Compact Variable-Coefficient Diffusion Operators

`PaperLib.NumericalAnalysis.FiniteDifference.CompactDiffusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/CompactDiffusion.lean) · 52 public theorems · 11 definitions · 1,432 lines

Flags: 3 formalization caveats

This module develops fourth-order central differentiation operators, compact second- and fourth-order variable-coefficient diffusion operators on 1D and 2D periodic grids, and sharp structural witnesses distinguishing variable-coefficient 2nd-order and 4th-order compact discretizations, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.NumericalAnalysis.centralDiff1Fourth`, `PaperLib.NumericalAnalysis.centralDiff2Fourth`, `PaperLib.NumericalAnalysis.centralMixedDiffFourth`: fourth-order central first, second, and mixed finite-difference operators on `ℝ`.
- `PaperLib.Matrix.compactDiff2Matrix`, `PaperLib.Matrix.compactDiff4Matrix`: the `3 × 3` second-order and `5 × 5` fourth-order compact variable-coefficient diffusion stencil matrices.
- `PaperLib.Matrix.compactDiff2Mat1D`, `PaperLib.Matrix.compactDiff4Mat1D`: 1D periodic second- and fourth-order compact variable-coefficient diffusion matrices on `ZMod N → ℝ`.
- `PaperLib.Matrix.varCoeffDiffusion2DSecond`, `PaperLib.Matrix.varCoeffDiffusion2DFourth`: 2D periodic second- and fourth-order compact variable-coefficient diffusion matrices on `(ZMod Ny × ZMod Nx) → ℝ`.

**Main results**

- `PaperLib.NumericalAnalysis.centralMixedDiffFourth_comm`, `PaperLib.NumericalAnalysis.centralDiff1Fourth_poly4`, `PaperLib.NumericalAnalysis.centralDiff2Fourth_poly5`, `PaperLib.NumericalAnalysis.centralMixedDiffFourth_bilinear`, `PaperLib.NumericalAnalysis.centralMixedDiffFourth_mul_poly4`, `PaperLib.NumericalAnalysis.abs_centralDiff1Fourth_sub_deriv_le`, `PaperLib.NumericalAnalysis.abs_centralDiff2Fourth_sub_iteratedDeriv_le`: polynomial exactness and sharp fourth-order Lagrange-remainder bounds `(1 / 18) * B * dx ^ 4` and `(1 / 54) * B * dx ^ 4`.
- `PaperLib.Matrix.compactDiff4_1D_poly5_exact`: fifth-order polynomial exactness for `deg a + deg q ≤ 5`.
- `PaperLib.Matrix.compactDiff2Mat1D_mulVec`, `PaperLib.Matrix.compactDiff4Mat1D_mulVec`, `PaperLib.Matrix.neg_compactDiff2Mat1D_eq`, `PaperLib.Matrix.isSymm_neg_compactDiff2Mat1D`, `PaperLib.Matrix.posSemidef_neg_compactDiff2Mat1D`, `PaperLib.Matrix.posDef_shift_sub_compactDiff2Mat1D`, `PaperLib.Matrix.varCoeffDiffusion2DSecond_mulVec`, `PaperLib.Matrix.varCoeffDiffusion2DFourth_mulVec`, `PaperLib.Matrix.neg_varCoeffDiffusion2DSecond_eq`, `PaperLib.Matrix.isSymm_neg_varCoeffDiffusion2DSecond`, `PaperLib.Matrix.dotProduct_neg_varCoeffDiffusion2DSecond_mulVec`, `PaperLib.Matrix.posSemidef_neg_varCoeffDiffusion2DSecond`, `PaperLib.Matrix.neg_varCoeffDiffusion2DSecond_mulVec_eq_zero_iff`, `PaperLib.Matrix.posDef_shift_sub_varCoeffDiffusion2DSecond`, `PaperLib.Matrix.sum_neg_varCoeffDiffusion2DSecond_mulVec`, `PaperLib.Matrix.bijective_neg_varCoeffDiffusion2DSecond_on_zeroMean`: exact discrete flux factorization, symmetry, positive semidefiniteness, exact constant kernel, shifted positive definiteness, and zero-mean bijectivity for `-PaperLib.Matrix.varCoeffDiffusion2DSecond`.
- `PaperLib.Matrix.neg_compactDiff4Mat1D_const`, `PaperLib.Matrix.neg_varCoeffDiffusion2DFourth_const_eq`, `PaperLib.Matrix.isSymm_neg_varCoeffDiffusion2DFourth_const`, `PaperLib.Matrix.posSemidef_neg_varCoeffDiffusion2DFourth_const`, `PaperLib.Matrix.neg_varCoeffDiffusion2DFourth_const_mulVec_eq_zero_iff`, `PaperLib.Matrix.posDef_shift_sub_varCoeffDiffusion2DFourth_const`: constant-coefficient `L + (1 / 12) * L ^ 2` factorization, symmetry, positive semidefiniteness, exact constant kernel, and shifted positive definiteness of `-PaperLib.Matrix.varCoeffDiffusion2DFourth`.
- `PaperLib.Matrix.not_isSymm_one_sub_compactDiff4Mat1D_six`, `PaperLib.Matrix.dotProduct_one_sub_compactDiff4Mat1D_six_lt_zero`, `PaperLib.Matrix.not_posDef_one_sub_compactDiff4Mat1D_six`, `PaperLib.Matrix.posDef_one_sub_compactDiff2Mat1D_six`: explicit variable-coefficient non-symmetry and indefiniteness witnesses on `ZMod 6` contrasted with second-order positive definiteness.

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Lele 1992](https://doi.org/10.1016/0021-9991(92)90324-r), *Compact finite difference schemes with spectral-like resolution*


### Singer–Turkel Compact Modified Helmholtz Operators and 3D DST-I Spectral Theory

`PaperLib.NumericalAnalysis.FiniteDifference.CompactHelmholtz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/CompactHelmholtz.lean) · 47 public theorems · 12 definitions · 894 lines

This module develops reusable three-dimensional finite-difference matrix infrastructure on top of `PaperLib.NumericalAnalysis.FiniteDifference.DirichletLaplacian`, verified under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Three-dimensional Kronecker Dirichlet operators and orthonormal DST-I diagonalization**: directional second-difference operators, the 3D 7-point Dirichlet discrete Laplacian, the Singer–Turkel fourth-order cross-derivative operator, and the orthonormal 3D DST-I matrix, together with pairwise commutativity and simultaneous DST-I spectral diagonalization.
2. **Singer–Turkel cubic symbol and compact Modified Helmholtz operators**: the multilinear symbol `S(a, b, c) = a + b + c - (ab + bc + ca) / 6`, its sharp bounds `0 ≤ S(a, b, c) ≤ 16 / 3` on `[0, 4]³` (strict positivity on `(0, 4]³`), and the compact 3D operators `P₁` (`Matrix.compactHelmholtzLeftOp`) and `P₂` (`Matrix.compactHelmholtzRightOp`), proving unconditional symmetric positive definiteness of `P₁` and `-P₂` for all `h ≠ 0` and `h_τ ≠ 0`, exact two-sided scaled `ℓ²` operator-norm estimates, and the unconditional contraction bound `‖P₁⁻¹ * P₂‖ ≤ 1`.
3. **Sharpness and attainment witnesses**: attainment of `S(4, 4, 0) = 16 / 3`, interior positivity at `(2, 2, 2)`, and a concrete `r = 2` CFL sharpness witness refuting `1 < 1 + 2 / r² - r² / 6` while maintaining `‖(h_τ² / 24) • P₁‖ ≥ 3 / 2`.

**Main definitions**

- `Matrix.dirichletSecondDiff1D`: negative scaled 1D Dirichlet second-difference operator `D₂ = -(1 / h²) • T_m`.
- `Matrix.dirichletSecondDiffX`, `Matrix.dirichletSecondDiffY`, `Matrix.dirichletSecondDiffZ`: three-dimensional Kronecker directional second-difference matrices.
- `Matrix.dirichletLaplacian3D`: 3D 7-point Dirichlet discrete Laplacian `Δ_h = Dₓₓ + Dᵧᵧ + D_zz`.
- `Matrix.dirichletCrossOp3D`: Singer–Turkel fourth-order cross-derivative operator `Υ_h = D_zz D_xx + D_yy D_zz + D_xx D_yy`.
- `Matrix.dstThreeMatrix`: orthonormal 3D DST-I matrix `Q₃ = Q_{nx} ⊗ₖ Q_{ny} ⊗ₖ Q_{nz}`.
- `Matrix.singerTurkelSymbol`: Singer–Turkel cubic symbol `S(a, b, c)`.
- `Matrix.compactHelmholtzLeftOp`, `Matrix.compactHelmholtzRightOp`: left and right Singer–Turkel compact Modified Helmholtz operators `P₁` and `P₂`.
- `Matrix.compactHelmholtzLeftEig`, `Matrix.compactHelmholtzRightEig`: exact 3D DST-I eigenvalues of `P₁` and `-P₂`.

**Main results**

- `Matrix.dstThreeMatrix_mul_self`, `Matrix.dstThreeMatrix_inv`, `Matrix.dirichletLaplacian3D_eq_dstThreeMatrix_mul_diagonal`, `Matrix.dirichletCrossOp3D_eq_dstThreeMatrix_mul_diagonal`: 3D DST-I involution and simultaneous spectral diagonalization of `Δ_h` and `Υ_h`.
- `Matrix.singerTurkelSymbol_nonneg`, `Matrix.singerTurkelSymbol_pos`, `Matrix.singerTurkelSymbol_le`: sharp bounds `0 ≤ S(a, b, c) ≤ 16 / 3` on `[0, 4]³`.
- `Matrix.posDef_compactHelmholtzLeftOp`, `Matrix.posDef_neg_compactHelmholtzRightOp`: unconditional symmetric positive definiteness of `P₁` and `-P₂` for all `h ≠ 0, h_τ ≠ 0`.
- `Matrix.l2_opNorm_compactHelmholtzRightOp_bounds`, `Matrix.l2_opNorm_compactHelmholtzLeftOp_bounds`, `Matrix.l2_opNorm_compactHelmholtzLeftOp_inv_mul_le`, `Matrix.l2_opNorm_compactHelmholtzLeftOp_inv_mul_ge`: two-sided scaled `ℓ²` operator-norm bounds and unconditional contraction `‖P₁⁻¹ * P₂‖ ≤ 1`.
- `Matrix.singerTurkelSymbol_four_four_zero`, `Matrix.compactHelmholtz_cfl_two_sharpness`: attainment and CFL threshold sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves 3D DST-I orthogonal diagonalization, positivity and bounds of the Singer-Turkel symbol, unconditional SPD of compact modified Helmholtz operators, and sharp L2 operator-norm bounds. (9 declarations; Singer & Turkel 2006)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Gustafsson 2007](https://doi.org/10.1007/978-3-540-74993-6), *High Order Difference Methods for Time Dependent PDE*; [Singer & Turkel 1998](https://doi.org/10.1016/s0045-7825(98)00023-1), *High-order finite difference methods for the Helmholtz equation*; [Singer & Turkel 2006](https://doi.org/10.1142/s0218396x06003050), *Sixth-order accurate finite difference schemes for the Helmholtz equation*


### Fourth-Order Compact Finite-Difference Laplacians, Peano Remainders, and Bilateral Inverse Norms

`PaperLib.NumericalAnalysis.FiniteDifference.CompactLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/CompactLaplacian.lean) · 74 public theorems · 10 definitions · 1,271 lines

This module develops the spectral, variational, approximation-theoretic, and operator-theoretic theory of fourth-order compact (Numerov) finite-difference discretizations of the 1D Laplacian under standard Lean axioms:

1. **Finite-grid 1D compact averaging and compact Dirichlet Laplacian (`namespace Matrix`)**: the Numerov tridiagonal stencil `Matrix.compactAvgMatrix m = 1 - (1 / 12) • T_m`, its exact DST-I eigenvalues `Matrix.compactAvgEig m k ∈ (2 / 3, 1)` and orthogonal diagonalization, Sun's spectral energy and `ℓ²` norm equivalences, and the fourth-order compact negative Dirichlet Laplacian `Matrix.compactNegLaplacian1D m h` together with its inverse factorization, sharp `h² / 6` coercivity bound, and Young interpolation inequality.
2. **Exact `C⁶` Peano-kernel remainder (`namespace NumericalAnalysis`)**: the nonnegative Numerov Peano kernel `NumericalAnalysis.compactSecondDiffWeight` of total mass `3 / 4`, the exact integral remainder identity for closed-interval `ContDiffOn` functions and global `ContDiff` functions, and the sharp `h⁴ / 240` truncation bound.
3. **Bilateral `ℓ²(ℤ)` compact averaging (`namespace lp`, `namespace NumericalAnalysis`)**: the isometric bilateral shift `lp.bilateralShift`, the bounded self-adjoint compact averaging operator `NumericalAnalysis.compactAvgBilateralCLM` and Banach-algebra topological linear equivalence `NumericalAnalysis.compactAvgBilateralEquiv`, and the exact inverse operator norm `‖(compactAvgBilateralEquiv.symm : ℓ²(ℤ) →L[ℝ] ℓ²(ℤ))‖ = 3 / 2`.

**Main declarations**

- `Matrix.compactAvgMatrix`, `Matrix.compactAvgEig`, `Matrix.compactAvgEig_eq_five_add_cos`, `Matrix.two_thirds_lt_compactAvgEig`, `Matrix.compactAvgEig_lt_one`, `Matrix.compactAvgMatrix_eq_dstOneMatrix_mul_diagonal`, `Matrix.posDef_compactAvgMatrix`, `Matrix.compactAvgMatrix_inv_eq_dstOneMatrix_mul_diagonal`.
- `Matrix.two_thirds_mul_dotProduct_dirichletLaplacian1D_le`, `Matrix.dotProduct_compactAvgMatrix_dirichletLaplacian1D_le`, `Matrix.four_ninths_mul_dotProduct_le_compactAvgMatrix`, `Matrix.one_third_mul_dotProduct_le_compactAvgMatrix`, `Matrix.dotProduct_compactAvgMatrix_mulVec_le`, `Matrix.dotProduct_compactAvgMatrix_inv_mulVec_le`.
- `Matrix.compactNegLaplacian1D`, `Matrix.compactLaplacian1D`, `Matrix.compactNegLaplacian1D_eq_dstOneMatrix_mul_diagonal`, `Matrix.posSemidef_compactNegLaplacian1D`, `Matrix.posDef_compactNegLaplacian1D`, `Matrix.compactNegLaplacian1D_inv_eq`, `Matrix.compactNegLaplacian1D_inv_eq_dstOneMatrix_mul_diagonal`, `Matrix.sq_div_six_mul_dotProduct_le_compactNegLaplacian1D_inv`, `Matrix.dotProduct_le_compactNegLaplacian1D_add_inv`.
- `NumericalAnalysis.compactSecondDiffWeight`, `NumericalAnalysis.compactSecondDiffWeight_nonneg`, `NumericalAnalysis.integral_compactSecondDiffWeight`, `NumericalAnalysis.compact_second_diff_peano_remainder_within`, `NumericalAnalysis.abs_compact_second_diff_error_within_le`, `NumericalAnalysis.compact_second_diff_peano_remainder`, `NumericalAnalysis.abs_compact_second_diff_error_le`.
- `lp.bilateralShift`, `NumericalAnalysis.compactAvgBilateralCLM`, `NumericalAnalysis.compactAvgBilateralEquiv`, `NumericalAnalysis.norm_compactAvgBilateralEquiv_symm`.

**Literature-linked results**

- *theorem, exact match* — Proves exact DST-I spectral diagonalization and (2/3, 1) eigenvalue bounds of the Numerov averaging matrix, h^2/6 inverse coercivity, exact C^6 Peano-kernel remainder (1/240) h^4, and bilateral l2 inverse norm 3/2. (11 declarations; Lele 1992)

**Sources**: [Collatz 1960](https://doi.org/10.1007/978-3-642-88434-4), *The Numerical Treatment of Differential Equations*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Lele 1992](https://doi.org/10.1016/0021-9991(92)90324-r), *Compact finite difference schemes with spectral-like resolution*


### Uniform Three-Node Polynomial Hermite Interpolation and Midpoint Reconstruction

`PaperLib.NumericalAnalysis.FiniteDifference.CompactNonlinear.Hermite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/CompactNonlinear/Hermite.lean) · 125 public theorems · 12 definitions · 1,472 lines

Algebraic interpolation theory, optimal convex sub-stencil midpoint reconstruction, sharpness witnesses, and quantitative Taylor truncation error bounds on uniform three-node stencils $\{x_0 - h, x_0, x_0 + h\}$ in $\mathbb{R}[X]$:

1. **Value-reconstruction Hermite polynomials**: `hermiteQuadLeft`, `hermiteQuadRight`, `lagrangeQuadThree`, `hermiteQuarticFull`; `natDegree` bounds, nodal/derivative interpolation, uniqueness, degree-4 non-uniqueness without derivative data, midpoint values at $x_0 \pm h/2$, central Taylor identities, unique optimal weights $(1/16, 9/16, 3/8)$ (mirror $(9/16, 1/16, 3/8)$), and midpoint-derivative impossibility.
2. **First-derivative-reconstruction Hermite polynomials**: `hermiteCubicLeft`, `hermiteCubicRight`, `hermiteCubicCenter`, `hermiteQuinticFull`; `natDegree` bounds, nodal/derivative interpolation, uniqueness in degrees $\le 3, 5$, midpoint derivatives at $x_0 \pm h/2$, central Taylor identities, unique optimal weights $(1/112, 15/16, 3/56)$ (mirror $(15/16, 1/112, 3/56)$), and quintic exactness separation witnesses.
3. **Taylor truncation error bounds**: explicit $O(h^3)$ and $O(h^5)$ bounds under $C^3$–$C^6$.

**Main declarations**

- Value interpolants: `PaperLib.NumericalAnalysis.hermiteQuadLeft`, `hermiteQuadRight`, `lagrangeQuadThree`, `hermiteQuarticFull`, `eq_hermiteQuadLeft_of_interp`, `eq_hermiteQuadRight_of_interp`, `eq_lagrangeQuadThree_of_interp`, `eq_hermiteQuarticFull_of_interp`, `exists_quartic_same_nodal_values_ne_midpoint`, `value_optimal_weights_sum`, `hermiteQuarticFull_eval_midpoint_right_eq_convex_comb`, `eq_value_optimal_weights_of_midpoint_right`, `not_exists_linear_comb_value_poly_deriv`.
- Derivative interpolants: `PaperLib.NumericalAnalysis.hermiteCubicLeft`, `hermiteCubicRight`, `hermiteCubicCenter`, `hermiteQuinticFull`, `eq_hermiteCubicLeft_of_interp`, `eq_hermiteCubicRight_of_interp`, `eq_hermiteCubicCenter_of_interp`, `eq_hermiteQuinticFull_of_interp`, `deriv_optimal_weights_sum`, `hermiteQuinticFull_derivative_eval_midpoint_right_eq_convex_comb`, `eq_deriv_optimal_weights_of_midpoint_right`, `hermiteQuarticFull_derivative_quintic_error`, `hermiteQuinticFull_derivative_quintic_error`, `value_weights_cubic_deriv_quintic_error`.
- Taylor error bounds: `PaperLib.NumericalAnalysis.abs_hermiteQuadLeft_eval_sub_le`, `abs_hermiteQuadRight_eval_sub_le`, `abs_lagrangeQuadThree_eval_sub_le`, `abs_hermiteQuarticFull_eval_sub_le`, `abs_hermiteQuarticFull_eval_left_sub_le`, `abs_hermiteCubicLeft_deriv_sub_le`, `abs_hermiteCubicRight_deriv_sub_le`, `abs_hermiteCubicCenter_deriv_sub_le`, `abs_hermiteQuinticFull_deriv_sub_le`, `abs_hermiteQuinticFull_deriv_left_sub_le`.

**Literature-linked results**

- *theorem, exact match* — Exact nodal/derivative interpolation conditions, unique optimal convex linear weights combining directional sub-stencils into fourth- and fifth-order full-stencil midpoint reconstructions, and explicit Taylor error bounds. (125 declarations; Deng & Zhang 2000; Nonomura & Fujii 2009)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*; [Deng & Zhang 2000](https://doi.org/10.1006/jcph.2000.6594), *Developing High-Order Weighted Compact Nonlinear Schemes*; [Nonomura & Fujii 2009](https://doi.org/10.1016/j.jcp.2009.02.018), *Effects of difference scheme type in high-order weighted compact nonlinear schemes*


### Sliding-Average Flux Deconvolution and Conservative Divergence Operators

`PaperLib.NumericalAnalysis.FiniteDifference.CompactNonlinear.MidpointFlux` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/CompactNonlinear/MidpointFlux.lean) · 43 public theorems · 6 definitions · 690 lines

Reusable numerical-analysis theory for sliding-average conservative finite-difference flux deconvolution (WCNS5) and discrete divergence operators:

1. **Sliding-average implicit flux** (`slidingCellAvg`): sliding-cell integral average $h^{-1} \int_{x - h/2}^{x + h/2} H(\xi)\,d\xi$ on normed real spaces, linearity, constant preservation, affine change of variables, and the Fundamental Theorem of Calculus.
2. **Five-point explicit WCNS midpoint-to-interface flux deconvolution** (`wcns5Flux`, `wcns5GridFlux`): reflection symmetry, linear-map equivariance, norm stability (`301 / 240`), exactness on degree `≤ 5` polynomials, exact sixth-degree residual `(225 / 448) * h ^ 6` and vanishing seventh-degree residual, quantitative `C^6` Taylor truncation bound, fifth-order perturbed interface bound, and 1D/2D conservative divergence operators (`wcns1DDivOp`, `wcns2DDivOp`) with rectangular telescoping and periodic zero-sum conservation.

**Main declarations**

- `PaperLib.NumericalAnalysis.slidingCellAvg`, `PaperLib.NumericalAnalysis.slidingCellAvg_const`, `PaperLib.NumericalAnalysis.slidingCellAvg_add`, `PaperLib.NumericalAnalysis.slidingCellAvg_smul`, `PaperLib.NumericalAnalysis.hasDerivAt_slidingCellAvg`, `PaperLib.NumericalAnalysis.deriv_slidingCellAvg`.
- `PaperLib.NumericalAnalysis.wcns5Flux`, `PaperLib.NumericalAnalysis.wcns5GridFlux`, `PaperLib.NumericalAnalysis.wcns5Flux_const`, `PaperLib.NumericalAnalysis.wcns5Flux_symm`, `PaperLib.NumericalAnalysis.wcns5Flux_map_linear`, `PaperLib.NumericalAnalysis.norm_wcns5Flux_le`, `PaperLib.NumericalAnalysis.wcns5Flux_slidingCellAvg_poly_eq`, `PaperLib.NumericalAnalysis.wcns5Flux_slidingCellAvg_sub_X_pow_six`, `PaperLib.NumericalAnalysis.wcns5Flux_slidingCellAvg_sub_X_pow_seven`, `PaperLib.NumericalAnalysis.abs_wcns5Flux_slidingCellAvg_sub_le`, `PaperLib.NumericalAnalysis.norm_wcns5Flux_perturbed_sub_le`.
- `PaperLib.NumericalAnalysis.wcns1DDivOp`, `PaperLib.NumericalAnalysis.wcns2DDivOp`, `PaperLib.NumericalAnalysis.sum_Icc_wcns1DDivOp`, `PaperLib.NumericalAnalysis.sum_Icc_wcns1DDivOp_eq_zero_of_periodic`, `PaperLib.NumericalAnalysis.sum_Icc_product_wcns2DDivOp`, `PaperLib.NumericalAnalysis.sum_Icc_product_wcns2DDivOp_eq_zero_of_periodic`.

**Literature-linked results**

- *theorem, exact match* — Fundamental-theorem identity h (d/dx slidingCellAvg(H)) = H(x + h/2) - H(x - h/2), telescoping conservation of wcns5GridFlux, exact fifth-degree polynomial derivative reproduction, and O(h^6) flux deconvolution accuracy. (43 declarations; Deng & Zhang 2000; Nonomura & Fujii 2009; LeVeque 2007)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Deng & Zhang 2000](https://doi.org/10.1006/jcph.2000.6594), *Developing High-Order Weighted Compact Nonlinear Schemes*; [Nonomura & Fujii 2009](https://doi.org/10.1016/j.jcp.2009.02.018), *Effects of difference scheme type in high-order weighted compact nonlinear schemes*


### Classical Jiang–Shu Nonlinear Weights and Stencil Blending

`PaperLib.NumericalAnalysis.FiniteDifference.CompactNonlinear.Weights` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/CompactNonlinear/Weights.lean) · 39 public theorems · 3 definitions · 582 lines

Reusable nonlinear weight and convex-blending infrastructure for classical Jiang–Shu weighted essentially non-oscillatory (WENO-JS) and weighted compact nonlinear schemes (WCNS) directly on canonical `Fin (m + 1) → ℝ` indexings and arbitrary real modules `[AddCommGroup E] [Module ℝ E]`:

1. **Definitions and basic evaluation API**: unnormalized weights `wenoJSAlpha p d β ε k = d k / (β k + ε) ^ p`, normalized simplex weights `wenoJSWeight p d β ε k = wenoJSAlpha p d β ε k / ∑ j, wenoJSAlpha p d β ε j`, and stencil blending `wenoJSBlend p d β ε v = ∑ k, wenoJSWeight p d β ε k • v k`, together with defining equations and `@[simp, grind =]` reduction lemmas.
2. **Positivity, simplex partition, scale invariance, and convexity**: strict positivity of `β k + ε` (`add_beta_pos`), nonnegativity and positivity of `wenoJSAlpha` and total weight sums (`wenoJSAlpha_nonneg`, `wenoJSAlpha_pos`, `sum_wenoJSAlpha_pos`), simplex bounds (`wenoJSWeight_nonneg`, `wenoJSWeight_pos`, `wenoJSWeight_le_one`, `wenoJSWeight_lt_one`, `wenoJSWeight_mem_Icc`, `wenoJSWeight_mem_Ioo`, `sum_wenoJSWeight_eq_one`), positive linear-weight scale invariance (`wenoJSWeight_scale_d`), constant reproduction (`wenoJSBlend_const`), linear-map commutation (`wenoJSBlend_map_linear`), and convex-set / closed-interval invariance (`wenoJSBlend_mem_convex`, `wenoJSBlend_mem_Icc`).
3. **Smooth recovery, perturbation bounds, and discontinuity suppression**: exact linear-weight recovery under constant smoothness indicators (`wenoJSWeight_of_const_beta`, `wenoJSBlend_of_const_beta`), exact centered deviation identity and normed error estimate (`wenoJSBlend_sub_linear`, `norm_wenoJSBlend_sub_linear_le`), exact weight ratio and discontinuity suppression bound (`wenoJSWeight_div_wenoJSWeight`, `wenoJSWeight_le_ratio`), and the sharp quadratic-exponent (`p = 2`) smooth-region perturbation bound `abs_wenoJSWeight_sub_linear_le`.
4. **Concrete three-stencil benchmark witnesses**: equal-indicator linear-weight recovery on `![1 / 16, 9 / 16, 3 / 8]` at `p = 2`, `ε = 10 ^ (-6 : ℤ)` (`wenoJSWeight_fin3_equal_witness`) and discontinuity suppression on `β = ![0, 1, 1]` at `ε = 1 / 1000` (`wenoJSWeight_fin3_jump_witness`).

**Main declarations**

- `PaperLib.NumericalAnalysis.wenoJSAlpha`, `PaperLib.NumericalAnalysis.wenoJSWeight`, `PaperLib.NumericalAnalysis.wenoJSBlend`, `PaperLib.NumericalAnalysis.wenoJSAlpha_def`, `PaperLib.NumericalAnalysis.wenoJSWeight_def`, `PaperLib.NumericalAnalysis.wenoJSBlend_def`, `PaperLib.NumericalAnalysis.wenoJSAlpha_zero_exp`, `PaperLib.NumericalAnalysis.wenoJSAlpha_zero_d`, `PaperLib.NumericalAnalysis.wenoJSWeight_zero_d`, `PaperLib.NumericalAnalysis.wenoJSWeight_zero_exp`, `PaperLib.NumericalAnalysis.wenoJSBlend_zero`, `PaperLib.NumericalAnalysis.wenoJSBlend_zero_d`, `PaperLib.NumericalAnalysis.wenoJSAlpha_scale_d`, `PaperLib.NumericalAnalysis.wenoJSBlend_add`, `PaperLib.NumericalAnalysis.wenoJSBlend_neg`, `PaperLib.NumericalAnalysis.wenoJSBlend_sub`, `PaperLib.NumericalAnalysis.wenoJSBlend_smul`.
- `PaperLib.NumericalAnalysis.add_beta_pos`, `PaperLib.NumericalAnalysis.wenoJSAlpha_nonneg`, `PaperLib.NumericalAnalysis.wenoJSAlpha_pos`, `PaperLib.NumericalAnalysis.sum_wenoJSAlpha_pos`, `PaperLib.NumericalAnalysis.wenoJSWeight_nonneg`, `PaperLib.NumericalAnalysis.wenoJSWeight_pos`, `PaperLib.NumericalAnalysis.wenoJSWeight_le_one`, `PaperLib.NumericalAnalysis.wenoJSWeight_lt_one`, `PaperLib.NumericalAnalysis.wenoJSWeight_mem_Icc`, `PaperLib.NumericalAnalysis.wenoJSWeight_mem_Ioo`, `PaperLib.NumericalAnalysis.sum_wenoJSWeight_eq_one`, `PaperLib.NumericalAnalysis.wenoJSWeight_scale_d`, `PaperLib.NumericalAnalysis.wenoJSBlend_const`, `PaperLib.NumericalAnalysis.wenoJSBlend_map_linear`, `PaperLib.NumericalAnalysis.wenoJSBlend_linear_conservation`, `PaperLib.NumericalAnalysis.wenoJSBlend_mem_convex`, `PaperLib.NumericalAnalysis.wenoJSBlend_mem_Icc`.
- `PaperLib.NumericalAnalysis.wenoJSWeight_of_const_beta`, `PaperLib.NumericalAnalysis.wenoJSBlend_of_const_beta`, `PaperLib.NumericalAnalysis.wenoJSBlend_sub_linear`, `PaperLib.NumericalAnalysis.norm_wenoJSBlend_sub_linear_le`, `PaperLib.NumericalAnalysis.norm_wenoJSBlend_sub_linear_le_of_beta_le`, `PaperLib.NumericalAnalysis.wenoJSWeight_div_wenoJSWeight`, `PaperLib.NumericalAnalysis.wenoJSWeight_le_ratio`, `PaperLib.NumericalAnalysis.abs_wenoJSWeight_sub_linear_le`.

**Literature-linked results**

- *theorem, exact match* — Strict positivity and unit-sum simplex properties of wenoJSWeight for positive linear weights and epsilon > 0, exact recovery of linear weights under equal smoothness indicators, and shock-stencil suppression as beta_k -> infinity. (39 declarations; Jiang & Shu 1996; Deng & Zhang 2000)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Jiang & Shu 1996](https://doi.org/10.1006/jcph.1996.0130), *Efficient Implementation of Weighted ENO Schemes*; [Deng & Zhang 2000](https://doi.org/10.1006/jcph.2000.6594), *Developing High-Order Weighted Compact Nonlinear Schemes*


### Conservative Finite-Chain Advection-Diffusion-Removal Operators

`PaperLib.NumericalAnalysis.FiniteDifference.CompartmentalChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/CompartmentalChain.lean) · 16 public theorems · 2 definitions · 355 lines

This module develops the discrete operator theory of conservative nearest-neighbor compartmental chains `Fin (N + 1) → ℝ` with forward transition rates `kPlus`, backward transition rates `kMinus`, and linear removal rates `beta`:

1. **Operator definition and boundary/interior evaluation (`chainAdvDiffOp`)**: defines the conservative finite-chain operator `chainAdvDiffOp`, its definitional expansion (`chainAdvDiffOp_def`), boundary/interior coordinate lemmas (`chainAdvDiffOp_zero_eq`, `chainAdvDiffOp_zero`, `chainAdvDiffOp_of_pos_of_lt`, `chainAdvDiffOp_last`), and linearity (`chainAdvDiffOp_add`, `chainAdvDiffOp_sub`, `chainAdvDiffOp_neg`, `chainAdvDiffOp_smul`).
2. **Telescoping conservation and column-diagonal dominance**: proves exact internal flux cancellation (`sum_chainAdvDiffOp`), the `ℓ¹` column-diagonal-dominance a priori estimate (`sum_mul_abs_le_sum_abs_chainAdvDiffOp`), and inverse-positivity / nonnegativity preservation (`nonneg_of_neg_chainAdvDiffOp_nonneg`).
3. **Steady-state solvability and `ℓ¹` residual stability**: establishes unique steady solvability under uniform positive removal `0 < βmin ≤ beta` (`existsUnique_chainAdvDiffOp_steady`), componentwise nonnegativity under nonnegative forcing (`nonneg_of_chainAdvDiffOp_add_eq_zero`), the `ℓ¹` residual stability inequality (`sum_abs_sub_le_of_chainAdvDiffOp_res`), and a 3-node benchmark witness (`chainAdvDiffOp_witness_real`).

**Main declarations**

- `NumericalAnalysis.chainAdvDiffOp`, `NumericalAnalysis.chainAdvDiffOp_def`, `NumericalAnalysis.chainAdvDiffOp_zero_eq`, `NumericalAnalysis.chainAdvDiffOp_zero`, `NumericalAnalysis.chainAdvDiffOp_of_pos_of_lt`, `NumericalAnalysis.chainAdvDiffOp_last`.
- `NumericalAnalysis.chainAdvDiffOp_add`, `NumericalAnalysis.chainAdvDiffOp_sub`, `NumericalAnalysis.chainAdvDiffOp_neg`, `NumericalAnalysis.chainAdvDiffOp_smul`.
- `NumericalAnalysis.sum_chainAdvDiffOp`, `NumericalAnalysis.sum_mul_abs_le_sum_abs_chainAdvDiffOp`, `NumericalAnalysis.nonneg_of_neg_chainAdvDiffOp_nonneg`, `NumericalAnalysis.existsUnique_chainAdvDiffOp_steady`, `NumericalAnalysis.nonneg_of_chainAdvDiffOp_add_eq_zero`, `NumericalAnalysis.sum_abs_sub_le_of_chainAdvDiffOp_res`, `NumericalAnalysis.chainAdvDiffOp_witness_real`.

**Literature-linked results**

- *theorem, close match* — Proves telescoping mass conservation, L1 column-diagonal dominance, discrete positivity/maximum principle, existence-uniqueness of steady states, and L1 residual stability. (5 declarations; Funderlic & Mankin 1981)

**Sources**: [Hundsdorfer & Verwer 2003](https://doi.org/10.1007/978-3-662-09017-6), *Numerical Solution of Time-Dependent Advection-Diffusion-Reaction Equations*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Funderlic & Mankin 1981](https://doi.org/10.1137/0902030), *Solution of Homogeneous Systems of Linear Equations Arising from Compartmental Models*


### Complex-Step Numerical Differentiation

`PaperLib.NumericalAnalysis.FiniteDifference.ComplexStepDerivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/ComplexStepDerivative.lean) · 87 public theorems · 6 definitions · 1,462 lines

This module develops the mathematical foundations of complex-step numerical differentiation (Squire--Trapp, Martins--Sturdza--Alonso) for scalar and multivariate holomorphic functions that take real values along the real axis.

**Main declarations**

- Scalar reality predicate and closure: `NumericalAnalysis.IsRealOnRealScalar`, `NumericalAnalysis.isRealOnRealScalar_def`, `NumericalAnalysis.isRealOnRealScalar_iff`, algebraic closure (`const`, `zero`, `one`, `id`, `neg`, `add`, `sub`, `mul`, `pow`, `inv`, `div`, `comp`), analytic/polynomial closure (`Complex.exp`, `Complex.sin`, `Complex.cos`, `Complex.sinh`, `Complex.cosh`, `Complex.tanh`, and real `Polynomial.eval`), and links to `Dynamics.IsRealOnReal` (`NumericalAnalysis.isRealOnRealScalar_iff_isRealOnReal`, `NumericalAnalysis.isRealOnReal_comp_apply`, `NumericalAnalysis.isRealOnRealScalar_update`).
- Scalar complex-step operator and polynomial exactness: `NumericalAnalysis.complexStepDiff`, `NumericalAnalysis.complexStepDiff_def`, `NumericalAnalysis.complexStepDiff_apply`, linearity and product rules (`complexStepDiff_const`, `complexStepDiff_id`, `complexStepDiff_neg`, `complexStepDiff_add`, `complexStepDiff_sub`, `complexStepDiff_const_mul`, `complexStepDiff_mul`), exact zero-truncation-error identity on quadratic polynomials (`NumericalAnalysis.complexStepDiff_quadratic_eq`), cubic error identity (`NumericalAnalysis.complexStepDiff_cubic_eq`), and general odd-derivative alternating series for real polynomials (`NumericalAnalysis.complexStepDiff_polynomial_eval_sum_range`, `NumericalAnalysis.complexStepDiff_polynomial_eval_of_natDegree_le_two`).
- Reality of higher derivatives on the real axis: `NumericalAnalysis.im_hasDerivAt_ofReal_eq_zero`, `NumericalAnalysis.im_deriv_ofReal_eq_zero`, `NumericalAnalysis.im_iteratedDeriv_ofReal_eq_zero`, and `NumericalAnalysis.im_iteratedDeriv_ofReal_eq_zero_of_analyticAt`.
- Convergence and second-order $O(h^2)$ Taylor remainder bounds: `NumericalAnalysis.tendsto_complexStepDiff_nhdsNE`, `NumericalAnalysis.tendsto_complexStepDiff_nhdsNE_of_differentiableAt`, `NumericalAnalysis.complexStepDiff_sub_eq_integral`, `NumericalAnalysis.abs_complexStepDiff_sub_le`, `NumericalAnalysis.complexStepDiff_sub_isBigO`, and `NumericalAnalysis.complexStepDiff_sub_isBigO_on_ball`.
- Multivariate partial derivatives, gradients, and Jacobians: `NumericalAnalysis.complexStepPartial`, `NumericalAnalysis.complexStepGrad`, `NumericalAnalysis.complexStepJac`, their convergence limits (`NumericalAnalysis.tendsto_complexStepPartial_nhdsNE`, `NumericalAnalysis.tendsto_complexStepGrad_nhdsNE`, `NumericalAnalysis.tendsto_complexStepJac_nhdsNE`), and $O(h^2)$ entrywise and norm error bounds (`NumericalAnalysis.abs_complexStepPartial_sub_le`, `NumericalAnalysis.complexStepPartial_sub_isBigO`, `NumericalAnalysis.abs_complexStepGrad_sub_le`, `NumericalAnalysis.norm_complexStepGrad_sub_le`, `NumericalAnalysis.complexStepGrad_sub_isBigO`, `NumericalAnalysis.abs_complexStepJac_sub_le`, `NumericalAnalysis.complexStepJac_entry_sub_isBigO`, `NumericalAnalysis.norm_complexStepJac_sub_le`, `NumericalAnalysis.complexStepJac_sub_isBigO`).
- Frozen-parameter (`boxed-control`) complex-step chain rule: `NumericalAnalysis.complexStepPartial_frozen_param`, `NumericalAnalysis.abs_complexStepPartial_frozen_param_sub_le`, `NumericalAnalysis.tendsto_complexStepPartial_frozen_param_nhdsNE`, `NumericalAnalysis.complexStepPartial_frozen_param_of_joint_contDiffAt`, `NumericalAnalysis.complexStepPartial_frozen_param_gradTheta`, and `NumericalAnalysis.complexStepPartial_frozen_param_stationary`.
- Non-holomorphic and piecewise switching sharpness counterexamples: `NumericalAnalysis.exists_not_differentiable_complexStepDiff_ne_deriv` and `NumericalAnalysis.exists_piecewise_switching_unboxed_ne_frozen`.

**Literature-linked results**

- *theorem, exact match* — Proves convergence, exact integral remainder representation, O(h^2) error bounds for scalar/gradient/Jacobian complex-step approximations, frozen-parameter differentiation, and non-holomorphic sharpness counterexamples. (10 declarations; Martins, Sturdza & Alonso 2003)
- *theorem, close match* — Connects real-on-real analytic Taylor coefficients to the complex-step derivative exactness on quadratic polynomials and imaginary-part vanishing of derivatives on the real axis. (2 declarations; Lyness & Moler 1967)

**Sources**: [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Süli & Mayers 2003](https://doi.org/10.1017/cbo9780511801181), *An Introduction to Numerical Analysis*; [Squire & Trapp 1998](https://doi.org/10.1137/s003614459631241x), *Using Complex Variables to Estimate Derivatives of Real Functions*; [Martins, Sturdza & Alonso 2003](https://doi.org/10.1145/838250.838251), *The complex-step derivative approximation*; [Lyness & Moler 1967](https://doi.org/10.1137/0704019), *Numerical Differentiation of Analytic Functions*


### Multi-Block Continuous Summation-by-Parts Operators

`PaperLib.NumericalAnalysis.FiniteDifference.ContinuousSBP.MultiBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/ContinuousSBP/MultiBlock.lean) · 109 public theorems · 42 definitions · 1,254 lines

Reusable infrastructure for multi-block continuous summation-by-parts (CSBP) operators on conforming curvilinear grids:

1. **Deduplication embedding and reduced norm** (`\label{def:csbp-embedding}`, `\label{lem:csbp-reduced-norm-posdef}`): `embeddingMatrix`, `reducedNorm`, `reducedNorm_embeddingMatrix_eq_diagonal`, `reducedNorm_posDef_of_surjective`.
2. **Interface quadrature matching** (`\label{lem:csbp-interface-quadrature}`): `faceNormEast_eq_faceNormWest`, `faceNormNorth_eq_faceNormSouth`.
3. **Reduced Laplacian and Green's first identity** (`\label{def:csbp-reduced-laplacian}`, `\label{thm:csbp-multiblock-greens-first}`): `reducedLaplacian`, `BlockFace`, `blockRestr`, `blockDiag`, `InterfacePair`, `MultiBlockGrid`, `IsConformingMultiBlock`, `multiBlockModifiedLaplacian`, `multiBlock_discrete_greens_first`, `subsetBdryExtract`, `subsetBdryNormalDeriv`, `subsetBdryNorm`.
4. **Non-vacuity and sharpness witnesses** (`\label{ex:csbp-benchmark-sharpness}`): two-block `P = 2` curved GLL `twoBlockCurvedGrid` (`twoBlockCurvedGrid_conforming`) and non-surjective `φ` counterexample.

**Main declarations**

- `PaperLib.NumericalAnalysis.SummationByParts`: `embeddingMatrix`, `reducedNorm`, `reducedNorm_embeddingMatrix_eq_diagonal`, `reducedNorm_posDef_of_surjective`, `faceNormEast_eq_faceNormWest`, `faceNormNorth_eq_faceNormSouth`, `reducedLaplacian`, `BlockFace`, `blockRestr`, `blockDiag`, `InterfacePair`, `MultiBlockGrid`, `IsConformingMultiBlock`, `multiBlockModifiedLaplacian`, `multiBlock_discrete_greens_first`, `subsetBdryExtract`, `subsetBdryNormalDeriv`, `subsetBdryNorm`, `multiBlock_discrete_greens_first_stacked`, `twoBlockCurvedGrid`.

**Literature-linked results**

- *theorem, close match* — Positive definiteness of reducedNorm, exact interface boundary-term cancellation across conforming shared faces, and global discrete Green's first identity and symmetry/nonpositivity of reducedLaplacian. (109 declarations; Svärd & Nordström 2014; Del Rey Fernández, Hicken & Zingg 2014; Hicken, Del Rey Fernández & Zingg 2016)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Svärd & Nordström 2014](https://doi.org/10.1016/j.jcp.2014.02.031), *Review of summation-by-parts schemes for initial–boundary-value problems*; [Del Rey Fernández, Hicken & Zingg 2014](https://doi.org/10.1016/j.compfluid.2014.02.016), *Review of summation-by-parts operators with simultaneous approximation terms for the numerical solution of partial differential equations*; [Hicken, Del Rey Fernández & Zingg 2016](https://doi.org/10.1137/15m1038360), *Multidimensional Summation-by-Parts Operators: General Theory and Application to Simplex Elements*


### Continuous Curvilinear Summation-by-Parts Operators on a Single Block

`PaperLib.NumericalAnalysis.FiniteDifference.ContinuousSBP.SingleBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/ContinuousSBP/SingleBlock.lean) · 154 public theorems · 45 definitions · 1,477 lines

Reusable mathematical infrastructure for continuous summation-by-parts (SBP) finite-difference and Gauss–Lobatto–Legendre (GLL) collocation operators on a single two-dimensional curvilinear quadrilateral block with index grid `Fin m × Fin m`:

1. **1D SBP operators and endpoint vectors** (`\label{def:csbp-1d-sbp}`): `IsFirstDerivSBP` (`H * D₁ + D₁ᵀ * H = sbpBoundaryOp m`), bridges from `IsFSBPOperator` and reference/physical GLL operators (`isFirstDerivSBP_gll`, `isFirstDerivSBP_gllPhys`), endpoint vectors `leftBoundaryVec` and `rightBoundaryVec`, and rank-two outer-product identity `sbpBoundaryOp_eq_outer`.
2. **2D Kronecker tensor-product operators** (`\label{def:csbp-2d-tensor}`): directional differentiation matrices `tensorDξ` (`tensorDξ_def`), `tensorDη` (`tensorDη_def`), directional quadrature norms `tensorHξ` (`tensorHξ_def`), `tensorHη` (`tensorHη_def`), `tensorHξ_mul_tensorHη`, explicit face extraction matrices `faceWest`, `faceEast`, `faceSouth`, `faceNorth` (with reindexed Kronecker-product characterizations), 2D SBP identities `tensorHξ_mul_tensorDξ_add_of_sbp` and `tensorHη_mul_tensorDη_add_of_sbp`, and transverse commutativity identities.
3. **Line-by-line variable-coefficient second derivatives** (`\label{lem:csbp-line-second-deriv}`): `lineSecondDerivXi` and `lineSecondDerivEta`, with exact factorizations `lineSecondDerivXi_eq` and `lineSecondDerivEta_eq`.
4. **Curvilinear metrics, physical operators, and discrete Green's first identity** (`\label{def:csbp-curvilinear-lapl}`, `\label{thm:csbp-single-block-greens-first}`): metric derivatives `metricXξ` (`metricXξ_def`), `metricXη` (`metricXη_def`), `metricYξ` (`metricYξ_def`), `metricYη` (`metricYη_def`), Jacobian `metricJacobian`, contravariant coefficients `metricAlpha1`, `metricBeta`, `metricAlpha2`, boundary scales `boundaryScale1`, `boundaryScale2`, physical derivatives `physDx`, `physDy`, curvilinear Laplacian `physLaplacian`, diagonal volume norm `physVolumeNorm` (`physVolumeNorm_posDef`), face quadrature norms `faceNormWest`–`faceNormNorth`, outward normal derivatives `normalDerivWest`–`normalDerivNorth`, pure-data bundle `CurvilinearBlock`, and the single-block discrete Green's first identity `curvilinear_discrete_greens_first`.
5. **Non-vacuity and sharpness witnesses**: non-affine `P = 2` (`m = 3`) GLL bilinear quadrilateral `(ξ, η) ↦ (ξ + (1/10) * ξ * η, η)` with positive Jacobian at all 9 nodes instantiating `curvilinear_discrete_greens_first`, plus a reflected-grid negative Jacobian counterexample failing `PosDef` and a zero-matrix `IsFirstDerivSBP` counterexample.

**Main declarations**

- `PaperLib.NumericalAnalysis.SummationByParts`: `IsFirstDerivSBP`, `IsFSBPOperator.isFirstDerivSBP`, `isFirstDerivSBP_gll`, `isFirstDerivSBP_gllPhys`, `isFirstDerivSBP_massMatrix1D_gllPhys`, `leftBoundaryVec`, `rightBoundaryVec`, `sbpBoundaryOp_eq_outer`, `tensorDξ`, `tensorDη`, `tensorHξ`, `tensorHη`, `faceWest`, `faceEast`, `faceSouth`, `faceNorth`, `tensorHξ_mul_tensorDξ_add_of_sbp`, `tensorHη_mul_tensorDη_add_of_sbp`, `lineSecondDerivXi`, `lineSecondDerivEta`, `lineSecondDerivXi_eq`, `lineSecondDerivEta_eq`, `metricXξ`, `metricXη`, `metricYξ`, `metricYη`, `metricJacobian`, `metricAlpha1`, `metricBeta`, `metricAlpha2`, `boundaryScale1`, `boundaryScale2`, `physDx`, `physDy`, `physLaplacian`, `physVolumeNorm`, `physVolumeNorm_posDef`, `faceNormWest`, `faceNormEast`, `faceNormSouth`, `faceNormNorth`, `normalDerivWest`, `normalDerivEast`, `normalDerivSouth`, `normalDerivNorth`, `CurvilinearBlock`, `curvilinear_discrete_greens_first`.

**Literature-linked results**

- *theorem, exact match* — GLL instantiation of IsFirstDerivSBP, 2D tensor-product SBP integration-by-parts identities on Fin m x Fin m, curvilinear metric conservation, and discrete Green's first identity with exact boundary flux. (154 declarations; Svärd & Nordström 2014; Del Rey Fernández, Hicken & Zingg 2014; Hicken, Del Rey Fernández & Zingg 2016)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Shen, Tang & Wang 2011](https://doi.org/10.1007/978-3-540-71041-7), *Spectral Methods: Algorithms, Analysis and Applications*; [Svärd & Nordström 2014](https://doi.org/10.1016/j.jcp.2014.02.031), *Review of summation-by-parts schemes for initial–boundary-value problems*; [Del Rey Fernández, Hicken & Zingg 2014](https://doi.org/10.1016/j.compfluid.2014.02.016), *Review of summation-by-parts operators with simultaneous approximation terms for the numerical solution of partial differential equations*; [Hicken, Del Rey Fernández & Zingg 2016](https://doi.org/10.1137/15m1038360), *Multidimensional Summation-by-Parts Operators: General Theory and Application to Simplex Elements*


### SBP Constraint Projection Operators and Semi-Discrete Acoustic Wave Stability

`PaperLib.NumericalAnalysis.FiniteDifference.ContinuousSBP.WaveStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/ContinuousSBP/WaveStability.lean) · 30 public theorems · 7 definitions · 525 lines

Theory of `H_Ω`-orthogonal boundary-constraint projections and semi-discrete energy stability for the continuous summation-by-parts acoustic wave equation:

1. **Constraint projection operators**: `weightedGram`, `sbpProjection`, `rowSelectionMatrix`, `injective_transpose_mulVec_of_rowInjective`, `posDef_weightedGram`, `weightedGram_mul_inv`, `mul_sbpProjection_eq_zero`, `mulVec_sbpProjection_ker`, `sbpProjection_mulVec_of_ker`, `sbpProjection_mul_self`, `sbpProjection_transpose_mul`, `sbpProjection_adjoint_dotProduct`, `mul_sbpProjection_mul_inv`.
2. **Semi-discrete acoustic wave operators and stability**: `semiDiscreteWaveA`, `semiDiscreteWaveB`, `mulVec_semiDiscreteWave_rhs_ker`, `semiDiscreteWaveEnergy`, `semiDiscreteWave_hasDerivAt_energy`, `semiDiscreteWave_energy_antitone`, `semiDiscreteWave_eq_zero_of_zero_init`, `MultiBlockGrid.wave_hasDerivAt_energy`.
3. **Concrete examples and counterexamples**: `twoBlockCurved_dirichlet_weightedGram_posDef`, `repeatedRowConstraint`, `not_injective_transpose_mulVec_repeatedRow`, `det_weightedGram_repeatedRow_eq_zero`.

**Main declarations**

- `PaperLib.NumericalAnalysis.SummationByParts`: `weightedGram`, `sbpProjection`, `rowSelectionMatrix`, `posDef_weightedGram`, `mul_sbpProjection_eq_zero`, `mulVec_sbpProjection_ker`, `sbpProjection_mulVec_of_ker`, `sbpProjection_mul_self`, `sbpProjection_transpose_mul`, `semiDiscreteWaveA`, `semiDiscreteWaveB`, `semiDiscreteWaveEnergy`, `semiDiscreteWave_hasDerivAt_energy`, `semiDiscreteWave_energy_antitone`, `semiDiscreteWave_eq_zero_of_zero_init`, `MultiBlockGrid.wave_hasDerivAt_energy`.

**Literature-linked results**

- *theorem, exact match* — Positive definiteness of weightedGram for full-row-rank constraints, H-self-adjointness, idempotence, and kernel projection of sbpProjection, and nonnegativity and conservation of semiDiscreteWaveEnergy. (30 declarations; Olsson 1995; Olsson 1995; Svärd & Nordström 2014)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Olsson 1995](https://doi.org/10.1090/s0025-5718-1995-1297474-x), *Summation by Parts, Projections, and Stability. I*; [Olsson 1995](https://doi.org/10.1090/s0025-5718-1995-1308459-9), *Summation by Parts, Projections, and Stability. II*; [Svärd & Nordström 2014](https://doi.org/10.1016/j.jcp.2014.02.031), *Review of summation-by-parts schemes for initial–boundary-value problems*


### Conservative Crank–Nicolson Finite-Difference Scheme for the 1D Cubic NLS

`PaperLib.NumericalAnalysis.FiniteDifference.DelfourNLS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/DelfourNLS.lean) · 91 public theorems · 24 definitions · 1,034 lines

Invariant-preserving 1D Crank–Nicolson finite-difference discretization of Delfour, Fortin, and Payre (1981) for the focusing cubic nonlinear Schrödinger equation with arbitrary real potential `V : ℝ → ℝ`: whole-line (`ℤ`) operators and invariants, multiplier identities, summation by parts, sharp `ℓ²(ℤ)` mass and energy conservation, homogeneous Dirichlet (`Fin K`) matrix formulation, Hermitian-shift invertibility, Cayley unitarity and norm preservation, Picard fixed-point equivalence, zero-extension stencil equivalence, finite-domain conservation, and witnesses.

**Main declarations**

- `NumericalAnalysis.delfourDiscreteLaplacian`, `NumericalAnalysis.ofReal_sq_eq_ofReal_abs_sq`, `NumericalAnalysis.delfourDiscreteGrad`, `NumericalAnalysis.IsDelfourNLSStep`, `NumericalAnalysis.IsDelfourNLSSolution`, `NumericalAnalysis.delfourMass`, `NumericalAnalysis.delfourKineticEnergy`, `NumericalAnalysis.delfourPotentialEnergy`, `NumericalAnalysis.delfourQuarticEnergy`, `NumericalAnalysis.delfourEnergy`.
- `NumericalAnalysis.im_delfourTimeDiff_mul_conj_add`, `NumericalAnalysis.delfourMassFlux`, `NumericalAnalysis.im_delfourPotNonlin_mul_conj_add`, `NumericalAnalysis.im_delfourDiscreteLaplacian_mul_conj`, `NumericalAnalysis.tsum_im_delfourDiscreteLaplacian_mul_conj_add`, `NumericalAnalysis.re_delfourTimeDiff_mul_conj_sub`, `NumericalAnalysis.re_delfourPotNonlin_mul_conj_sub`, `NumericalAnalysis.summable_norm_pow_four_of_summable_sq`, `NumericalAnalysis.summable_norm_delfourDiscreteGrad_sq`, `NumericalAnalysis.tsum_re_delfourDiscreteLaplacian_mul_conj_sub`.
- `NumericalAnalysis.tsum_norm_sq_eq_of_isDelfourNLSStep`, `NumericalAnalysis.delfourMass_step_eq`, `NumericalAnalysis.delfourMass_conserved`, `NumericalAnalysis.delfourEnergy_step_eq`, `NumericalAnalysis.delfourEnergy_conserved`, `NumericalAnalysis.delfourEnergy_step_eq_of_bdd`, `NumericalAnalysis.delfourEnergy_conserved_of_bdd`.
- `NumericalAnalysis.delfourDirichletLaplacian`, `NumericalAnalysis.delfourLinearLhs`, `NumericalAnalysis.delfourLinearRhs`, `NumericalAnalysis.delfourCubicNonlinearity`, `NumericalAnalysis.isUnit_I_div_smul_one_add_of_isHermitian`, `NumericalAnalysis.I_div_smul_one_add_inv_mul_sub_eq_cayley`, `NumericalAnalysis.I_div_smul_one_add_inv_mul_sub_mem_unitaryGroup`, `NumericalAnalysis.isUnit_delfourLinearLhs`, `NumericalAnalysis.delfourPicardStep`, `NumericalAnalysis.delfourPicardStep_fixedPoint_iff`, `NumericalAnalysis.zeroExtendDirichlet`, `NumericalAnalysis.sum_norm_sq_delfourLinearPropagator`, `NumericalAnalysis.delfourFiniteMass`, `NumericalAnalysis.delfourMatrixEq_iff_stencil`, `NumericalAnalysis.delfourFiniteEnergy`, `NumericalAnalysis.delfourFiniteMass_eq_of_matrixEq`, `NumericalAnalysis.delfourFiniteEnergy_eq_of_matrixEq`.

**Literature-linked results**

- *theorem, exact match* — Proves exact discrete l2(Z) mass and energy conservation, unitarity of the Cayley-transform linear propagator, and finite-grid Dirichlet mass/energy conservation. (10 declarations; Delfour, Fortin & Payre 1981)
- *theorem, close match* — Proves Cayley-unitary linear propagator norm conservation and well-posedness of the implicit Crank-Nicolson linear step for the cubic NLS. (2 declarations; Sanz-Serna 1984)

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Delfour, Fortin & Payre 1981](https://doi.org/10.1016/0021-9991(81)90052-8), *Finite-difference solutions of a non-linear Schrödinger equation*; [Sanz-Serna 1984](https://doi.org/10.1090/s0025-5718-1984-0744922-x), *Methods for the Numerical Solution of the Nonlinear Schroedinger Equation*


### Symmetric Difference Combinations, Fourier Diffusion Symbols, and $h$-Elliptic Damping

`PaperLib.NumericalAnalysis.FiniteDifference.DiffusionDamping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/DiffusionDamping.lean) · 51 public theorems · 5 definitions · 778 lines

This module develops the general theory of multi-stencil symmetric second-difference combinations on uniform 1D lattices (`ℤ → V`), their Fourier diffusion symbols, odd-even / 2-periodic grid decoupling criteria, $h$-ellipticity for high-frequency damping, the canonical 6th-order 7-point diffusion stencil (bridged to `truncatedArsinhLaplacian1D 3`), and the 2-grid-step central stencil witness showing that consistency near $\theta = 0$ does not imply $h$-ellipticity:

1. **Symmetric second-difference combinations and Fourier symbols**: `symmetricDiffComb` and `diffusionSymbol`, linearity, translation invariance, stencil locality, cosine reformulation, and exact complex Fourier mode action `symmetricDiffComb_fourierMode`.
2. **Two-periodic / odd-even decoupling and $h$-ellipticity**: `diffusionSymbol_pi`, `symmetricDiffComb_twoPeriodic`, `symmetricDiffComb_alternating`, `symmetricDiffComb_alternating_eq_zero_iff`, `diffusionSymbol_pi_eq_zero_iff`, `diffusionSymbol_pi_neg_of_odd_nonneg`, and `IsHEllipticSymbol`.
3. **Canonical 6th-order 7-point stencil**: `sixthDiffusionWeights`, 7-point stencil expansion, equivalence with `truncatedArsinhLaplacian1D 3`, $\mathcal{O}(h^6)$ consistency, exactness on degree $< 8$, sharp leading error $72 h^6$ on $t^8$, factored positive-damping Fourier symbol, strict negativity on $(0, 2\pi)$, and $h$-ellipticity (`diffusionSymbol_sixth_pi = -272/45`).
4. **Sharpness / non-$h$-ellipticity witness**: `twoDxCentralWeights`, exact symbol $-\sin^2\theta$, second-order consistency (fourth-order symbol error $\widehat{\sigma}(\theta) + \theta^2 = \mathcal{O}(\theta^4)$) near $\theta = 0$, vanishing Nyquist symbol, and checkerboard annihilation.

**Main declarations**

- `PaperLib.NumericalAnalysis.symmetricDiffComb`, `PaperLib.NumericalAnalysis.diffusionSymbol`, `PaperLib.NumericalAnalysis.symmetricDiffComb_fourierMode`.
- `PaperLib.NumericalAnalysis.diffusionSymbol_pi`, `PaperLib.NumericalAnalysis.symmetricDiffComb_twoPeriodic`, `PaperLib.NumericalAnalysis.symmetricDiffComb_alternating`, `PaperLib.NumericalAnalysis.symmetricDiffComb_alternating_eq_zero_iff`, `PaperLib.NumericalAnalysis.diffusionSymbol_pi_eq_zero_iff`, `PaperLib.NumericalAnalysis.diffusionSymbol_pi_neg_of_odd_nonneg`.
- `PaperLib.NumericalAnalysis.IsHEllipticSymbol`, `PaperLib.NumericalAnalysis.IsHEllipticSymbol.nyquist_neg`, `PaperLib.NumericalAnalysis.IsHEllipticSymbol.nyquist_ne_zero`.
- `PaperLib.NumericalAnalysis.sixthDiffusionWeights`, `PaperLib.NumericalAnalysis.symmetricDiffComb_sixth_apply`, `PaperLib.NumericalAnalysis.symmetricDiffComb_sixth_eq_truncatedArsinh`, `PaperLib.NumericalAnalysis.symmetricDiffComb_sixth_sub_iteratedDeriv_isBigO`, `PaperLib.NumericalAnalysis.symmetricDiffComb_sixth_pow_eq_iteratedDeriv`, `PaperLib.NumericalAnalysis.symmetricDiffComb_sixth_pow_leading_error`, `PaperLib.NumericalAnalysis.diffusionSymbol_sixth_eq`, `PaperLib.NumericalAnalysis.diffusionSymbol_sixth_le`, `PaperLib.NumericalAnalysis.diffusionSymbol_sixth_neg_of_mem_Ioo`, `PaperLib.NumericalAnalysis.diffusionSymbol_sixth_isHElliptic`, `PaperLib.NumericalAnalysis.diffusionSymbol_sixth_pi`.
- `PaperLib.NumericalAnalysis.twoDxCentralWeights`, `PaperLib.NumericalAnalysis.diffusionSymbol_twoDxCentral`, `PaperLib.NumericalAnalysis.diffusionSymbol_twoDxCentral_pi`, `PaperLib.NumericalAnalysis.not_isHEllipticSymbol_twoDxCentral`, `PaperLib.NumericalAnalysis.symmetricDiffComb_twoDxCentral_alternating`, `PaperLib.NumericalAnalysis.diffusionSymbol_twoDxCentral_taylor_isBigO`.

**Literature-linked results**

- *theorem, exact match* — Exactness and h-ellipticity of the sixth-order diffusion stencil versus failure of h-ellipticity (checkerboard decoupling at θ = π) for the 2Δx stencil. (4 declarations; LeVeque 2007; Brandt 1977)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Strikwerda 2004](https://doi.org/10.1137/1.9780898717938), *Finite Difference Schemes and Partial Differential Equations*; [Brandt 1977](https://doi.org/10.1090/s0025-5718-1977-0431719-x), *Multi-Level Adaptive Solutions to Boundary-Value Problems*


### Spectral Diagonalization, Conditioning, and Symmetry Degeneracy of 2D Dirichlet Laplacians

`PaperLib.NumericalAnalysis.FiniteDifference.Dirichlet2DSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/Dirichlet2DSpectral.lean) · 76 public theorems · 5 definitions · 1,090 lines

Flags: 1 formalization caveat

This module develops the complete orthonormal Discrete Sine Transform Type I (DST-I) spectral theory, conditioning and asymptotic scaling laws, and square-grid symmetry degeneracy for the 1D and 2D finite-difference Dirichlet Laplacians on top of `PaperLib.NumericalAnalysis.FiniteDifference.DirichletLaplacian` and `PaperLib.NumericalAnalysis.FiniteDifference.DirichletLaplacian2D`:

1. **Orthonormal 2D DST-I transform and exact spectral diagonalization**: the 2D DST-I matrix `NumericalAnalysis.dstTwoMatrix m₁ m₂ = Q_{m₁} ⊗ₖ Q_{m₂}` (symmetry, involution `Q₂D * Q₂D = 1`, orthogonality `Q₂D ∈ O(m₁ × m₂)`, invertibility), the exact 1D and 2D eigenvalues `dirichletLaplacian1DEig` and `dirichletLaplacian2DEig` with positivity under `h ≠ 0` (resp. `h₁ ≠ 0 ∨ h₂ ≠ 0`), exact diagonalization `dirichletLaplacian2DMatrix_eq_dstTwoMatrix_mul_diagonal`, orthonormal eigenbasis action on `dstTwoMatrix m₁ m₂ *ᵥ Pi.single jk 1`, and exact real spectrum characterizations `spectrum ℝ L = Set.range λ`.
2. **Strict monotonicity, condition numbers, normalized spectrum, and asymptotic scaling**: strict monotonicity of `Matrix.poissonTridiagEig` and `dirichletLaplacian1DEig`, exact extremal eigenvalues and spectral condition numbers `dirichletLaplacian1DCond` and `dirichletLaplacian2DCond`, the square-grid condition number identity `κ_2D(N) = κ_1D(N)`, normalized eigenvalues in `(0, 1]` with `λ_min / λ_max = 1 / κ`, and the asymptotic scaling law `κ_1D(N) / ((4 / π²) * (N + 1)²) → 1` as `N → ∞`.
3. **2D square-grid symmetry degeneracy and distinct eigenvalue count**: swap symmetry `λ_{(j, k)} = λ_{(k, j)}`, the upper-triangular distinct eigenvalue bound `#(spectrum) ≤ m * (m + 1) / 2`, and strict degeneracy `#(spectrum) < m * m` for `m ≥ 2` witnessed by the orthonormal degenerate pair `(0, 1)` and `(1, 0)`.
4. **Concrete non-vacuity and sharpness witnesses**: `m = 1` (`κ = 1`), `m = 2` (`κ = 3`, `(0, 1) ↔ (1, 0)` degeneracy, `h = 1 / 3` spectrum), `m = 4` (`≤ 10 < 16` distinct eigenvalues), and sharpness counterexamples at `N = 0`, vanishing spacing `h₁ = h₂ = 0`, anisotropic spacing `h₁ ≠ h₂`, and rectangular grids `N₁ ≠ N₂`.

**Main declarations**

- `NumericalAnalysis.dstTwoMatrix`, `NumericalAnalysis.isSymm_dstTwoMatrix`, `NumericalAnalysis.dstTwoMatrix_mul_self`, `NumericalAnalysis.dstTwoMatrix_mem_orthogonalGroup`, `NumericalAnalysis.isUnit_dstTwoMatrix`, `NumericalAnalysis.dstTwoMatrix_inv`.
- `NumericalAnalysis.dirichletLaplacian1DEig`, `NumericalAnalysis.dirichletLaplacian2DEig`, `NumericalAnalysis.dirichletLaplacian2DMatrix_eq_dstTwoMatrix_mul_diagonal`, `NumericalAnalysis.mulVec_dirichletLaplacian2DMatrix_dstTwoMatrix_single`, `NumericalAnalysis.spectrum_dirichletLaplacian1D`, `NumericalAnalysis.spectrum_dirichletLaplacian2DMatrix`.
- `NumericalAnalysis.strictMono_poissonTridiagEig`, `NumericalAnalysis.dirichletLaplacian1DCond`, `NumericalAnalysis.dirichletLaplacian2DCond`, `NumericalAnalysis.dirichletLaplacian2DCond_square`, `NumericalAnalysis.dirichletLaplacian2DEig_div_max_mem_Ioc`, `NumericalAnalysis.dirichletLaplacian2DEig_min_div_max_eq_inv_cond`, `NumericalAnalysis.tendsto_dirichletLaplacian1DCond_div`.
- `NumericalAnalysis.dirichletLaplacian2DEig_swap`, `NumericalAnalysis.card_image_dirichletLaplacian2DEig_le`, `NumericalAnalysis.card_image_dirichletLaplacian2DEig_lt_sq`.

**Literature-linked results**

- *theorem, exact match* — Proves 2D DST-I orthogonal diagonalization, exact spectrum, cot^2 condition number identity, asymptotic 4/pi^2 * N^2 scaling, and square-grid eigenvalue degeneracy. (11 declarations; LeVeque 2007)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Strang 1999](https://doi.org/10.1137/s0036144598336745), *The Discrete Cosine Transform*


### Discrete Green's Matrix and Operator Norm Bounds for 1D Dirichlet Stencils

`PaperLib.NumericalAnalysis.FiniteDifference.DirichletInverseBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/DirichletInverseBound.lean) · 16 public theorems · 2 definitions · 455 lines

This module defines the discrete Green's matrix `G_n` of the one-dimensional finite-difference Dirichlet Laplacian stencil `T_n` (`Matrix.poissonTridiag n`), proves the exact two-sided inverse identities `T_n * G_n = 1` and `G_n * T_n = 1`, establishes strict entrywise positivity of `(T_n)⁻¹` and entrywise nonnegativity of all powers `(T_n)⁻¹ ^ k`, derives the exact row-sum formula `∑ j, (G_n)_{i,j} = (i + 1)(n - i) / 2`, and proves the sharp `ℓ^∞` operator norm bounds `‖(T_n)⁻¹‖_∞ ≤ (n + 1)^2 / 8`, `‖(T_n)⁻¹ ^ k‖_∞ ≤ ((n + 1)^2 / 8)^k`, and `‖((-1)^k • T_n^k)⁻¹‖_∞ ≤ ((n + 1)^2 / 8)^k`, accompanied by base-case and sharpness witnesses.

**Main declarations**

- `Matrix.poissonTridiagGreen`, `Matrix.poissonTridiagGreen_def`, `Matrix.poissonTridiagGreen_apply`, `Matrix.isSymm_poissonTridiagGreen`, `Matrix.poissonTridiagGreen_pos`: discrete Green's matrix `G_n`, definitional and entry formulas, symmetry, and strict entrywise positivity.
- `Matrix.poissonTridiag_mul_green`, `Matrix.poissonTridiagGreen_mul_poissonTridiag`, `Matrix.inv_poissonTridiag_eq_green`, `Matrix.inv_poissonTridiag_pos`, `Matrix.inv_poissonTridiag_pow_nonneg`: exact two-sided inverse identities `T_n * G_n = 1` and `G_n * T_n = 1`, identification `(T_n)⁻¹ = G_n`, strict positivity of `(T_n)⁻¹`, and entrywise nonnegativity of `(T_n)⁻¹ ^ k`.
- `Matrix.sum_poissonTridiagGreen_row`, `Matrix.sum_poissonTridiagGreen_row_le`, `Matrix.linftyOpNorm_inv_poissonTridiag_le`, `Matrix.linftyOpNorm_inv_poissonTridiag_pow_le`, `Matrix.linftyOpNorm_inv_evenCenteredDirichlet_le`: exact row sums of `G_n`, the AM-GM row-sum bound `(n + 1)^2 / 8`, and `ℓ^∞` operator norm bounds for `(T_n)⁻¹`, `(T_n)⁻¹ ^ k`, and `((-1)^k • T_n^k)⁻¹`.
- `Matrix.poissonTridiagGreen_two`, `Matrix.linftyOpNorm_inv_poissonTridiag_one`: concrete `2 × 2` Green's matrix witness and `1 × 1` sharpness witness `‖(T_1)⁻¹‖_∞ = 1 / 2`.

**Literature-linked results**

- *theorem, exact match* — Proves exact two-sided inversion T_n * G_n = 1, entrywise positivity of (T_n)^{-1}, exact row sums (i+1)(n-i)/2, and sharp L-infinity operator norm bounds ((n+1)^2/8)^k. (11 declarations; Usmani 1994)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Varga 2000](https://doi.org/10.1007/978-3-642-05156-2), *Matrix Iterative Analysis*; [Usmani 1994](https://doi.org/10.1016/0024-3795(94)90414-6), *Inversion of a tridiagonal jacobi matrix*


### Discrete Sine Transform, Dirichlet Laplacians, and Kronecker-Sum Exponentials

`PaperLib.NumericalAnalysis.FiniteDifference.DirichletLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/DirichletLaplacian.lean) · 56 public theorems · 9 definitions · 857 lines

This module develops the orthonormal Discrete Sine Transform Type I (DST-I) spectral diagonalization of the 1D finite-difference Dirichlet Laplacian, the symmetric factored form `R * D * Rᵀ` of 1D variable-coefficient finite-difference diffusion operators, matrix exponential identities for Kronecker sums and 3-factor Kronecker sums, and Hackbusch exponential-sum preconditioners with sign-sharpness analysis.

**Main declarations**

- `Matrix.dstOneMatrix`, `Matrix.isSymm_dstOneMatrix`, `Matrix.dotProduct_discreteSineMode_self`, `Matrix.dotProduct_discreteSineMode_eq_zero`, `Matrix.dstOneMatrix_mul_self`, `Matrix.dstOneMatrix_mem_orthogonalGroup`, `Matrix.isUnit_dstOneMatrix`, `Matrix.dstOneMatrix_inv`: orthonormal DST-I matrix, exact mode norms and orthogonality, and involution/orthogonality laws.
- `Matrix.poissonTridiagEig`, `Matrix.poissonTridiagEig_eq_two_sub_two_cos`, `Matrix.poissonTridiagEig_pos`, `Matrix.poissonTridiag_eq_dstOneMatrix_mul_diagonal`, `Matrix.dirichletLaplacian1D`, `Matrix.isSymm_dirichletLaplacian1D`, `Matrix.posDef_dirichletLaplacian1D`, `Matrix.dirichletLaplacian1D_eq_dstOneMatrix_mul_diagonal`: exact eigenvalues and DST-I spectral diagonalization of `T_m` and the scaled 1D Dirichlet Laplacian `h⁻² T_m`.
- `Matrix.diffBidiagMatrix`, `Matrix.diffBidiagMatrix_mul_transpose`, `Matrix.diffBidiagMatrix_transpose_mulVec_injective`, `Matrix.isSymm_diffBidiag_mul_diagonal_mul_transpose`, `Matrix.posSemidef_diffBidiag_mul_diagonal_mul_transpose`, `Matrix.posDef_diffBidiag_mul_diagonal_mul_transpose`: bidiagonal finite-difference incidence factorization `R * Rᵀ = T_m` and variable-coefficient diffusion operators `R * D * Rᵀ`.
- `Matrix.exp_kronecker_one`, `Matrix.exp_one_kronecker`, `Matrix.exp_kroneckerSum`, `Matrix.exp_smul_kroneckerSum`, `Matrix.kroneckerSum3`, `Matrix.exp_kroneckerSum3`, `Matrix.exp_smul_kroneckerSum3`, `Matrix.exp_smul_dirichletLaplacian1D`: matrix exponentials of 2- and 3-factor Kronecker sums and the DST-I spectral exponential formula.
- `Matrix.expSumKronecker3`, `Matrix.expSumKronecker3_eq_sum_exp_kroneckerSum3`, `Matrix.isSymm_expSumKronecker3`, `Matrix.posDef_expSumKronecker3`, `Matrix.expSumKronecker3_dirichletLaplacian1D_eq_dstOneMatrix_mul_diagonal`, `Matrix.hackbuschQuadStep`, `Matrix.hackbuschQuadNode`, `Matrix.hackbuschQuadWeight`, `Matrix.one_div_lt_sum_hackbuschQuad_pos_exp`, `Matrix.hackbuschQuad_neg_exp_pos`, `Matrix.hackbuschQuad_neg_exp_lt_weight`: Hackbusch exponential-sum operators, DST-I spectral diagonalization, and sign-sharpness of positive vs. negative quadrature exponents.

**Literature-linked results**

- *theorem, exact match* — Proves DST-I orthogonality, exact diagonalization of the 1D Dirichlet Laplacian, and positive definiteness of variable-coefficient factored diffusion R D R^T. (5 declarations; Strang 1999)
- *theorem, exact match* — Proves Kronecker-sum matrix exponential factorization, spectral diagonalization of 3-factor exponential sums, and positivity/approximation bounds for Hackbusch quadrature. (7 declarations; Braess & Hackbusch 2005)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Strang 1999](https://doi.org/10.1137/s0036144598336745), *The Discrete Cosine Transform*; [Braess & Hackbusch 2005](https://doi.org/10.1093/imanum/dri015), *Approximation of 1/x by exponential sums in [1, ∞)*


### Two-Dimensional Rectangular Dirichlet Laplacian and Weighted Discrete $L_2$ Space

`PaperLib.NumericalAnalysis.FiniteDifference.DirichletLaplacian2D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/DirichletLaplacian2D.lean) · 58 public theorems · 8 definitions · 1,374 lines

This module develops the canonical weighted discrete $L_2$ Hilbert space on finite grids, the two-dimensional rectangular five-point finite-difference Dirichlet Laplacian on `Fin m₁ × Fin m₂` with step sizes `h₁, h₂`, and its spectral, positivity, and consistency theory:

1. **Weighted discrete $L_2$ space** (`NumericalAnalysis.DiscreteL2Space`): functions `ι → ℝ` equipped with `AddCommGroup` and `Module ℝ` for arbitrary weight `w : ℝ`, and under `[Fintype ι] [Fact (0 < w)]` with `NormedAddCommGroup`, `InnerProductSpace ℝ` (`⟪u, v⟫_ℝ = w * ∑ p : ι, u p * v p`, `‖u‖ ^ 2 = w * ∑ p : ι, u p ^ 2`), `CompleteSpace`, `FiniteDimensional ℝ`, and the scaling isometry `DiscreteL2Space.euclideanEquiv : DiscreteL2Space ι w ≃ₗᵢ[ℝ] EuclideanSpace ℝ ι`.
2. **2D rectangular Dirichlet Laplacian**: the Kronecker-sum matrix `dirichletLaplacian2DMatrix`, the explicit five-point zero-extended stencil `dirichletLaplacian2DApply`, the equivalence `mulVec_dirichletLaplacian2DMatrix_eq_dirichletLaplacian2DApply`, and the bounded Hilbert-space operator `dirichletLaplacian2DCLM` on `DiscreteL2Space (Fin m₁ × Fin m₂) (h₁ * h₂)`.
3. **Self-adjointness, exact coercivity, and strict positivity**: symmetry and self-adjointness, the sharp DST-I spectral coercivity lower bound `((4 / h₁ ^ 2) * sin(π / (2(m₁ + 1))) ^ 2 + (4 / h₂ ^ 2) * sin(π / (2(m₂ + 1))) ^ 2) * ‖u‖ ^ 2` `≤ ⟪L u, u⟫_ℝ`, `IsStrictlyPositive`, and the exact `Matrix.PosDef` characterization for `m₁, m₂ ≥ 1`.
4. **Second-order $\mathcal{O}(h_1^2 + h_2^2)$ truncation consistency on $[0, 1]^2$**: a 1D third-order Lagrange Taylor bound `centeredSecondDiff_sub_iteratedDeriv_two_le` and the 2D uniform error bound `(M₄ / 12) * (h₁ ^ 2 + h₂ ^ 2)` under homogeneous Dirichlet boundary conditions on $\partial([0, 1]^2)$.
5. **Non-vacuity and sharpness witnesses**: explicit `2 × 2` stencil evaluations, strict positivity for `m₁ = m₂ = 2, h₁ = h₂ = 1 / 3`, biquadratic exactness, and `h₁ = 0` / wrong-sign degeneracy checks.
6. **Unscaled 2D Dirichlet Poisson Kronecker matrix and five-point sparsity**: the general five-point grid sparsity bound `PaperLib.NumericalAnalysis.nnz_le_of_fivePoint_support`, the unscaled Kronecker-sum matrix `PaperLib.NumericalAnalysis.poissonKronecker2D`, its mesh-scaling relation with `NumericalAnalysis.dirichletLaplacian2DMatrix`, symmetry, positive definiteness, Z-matrix, Stieltjes, nonsingular M-matrix, and strict `< 5 * (m₁ * m₂)` sparsity properties.

**Main declarations**

- `NumericalAnalysis.DiscreteL2Space`, `NumericalAnalysis.DiscreteL2Space.euclideanEquiv`, `NumericalAnalysis.DiscreteL2Space.inner_eq_sum`, `NumericalAnalysis.DiscreteL2Space.norm_sq_eq_sum`.
- `Matrix.kroneckerSum_mulVec_apply`, `Matrix.dotProduct_kroneckerSum_mulVec`.
- `NumericalAnalysis.dirichletLaplacian2DMatrix`, `NumericalAnalysis.dirichletLaplacian2DApply`, `NumericalAnalysis.mulVec_dirichletLaplacian2DMatrix_eq_dirichletLaplacian2DApply`, `NumericalAnalysis.dirichletLaplacian2DCLM`.
- `NumericalAnalysis.isSymm_dirichletLaplacian2DMatrix`, `NumericalAnalysis.isSelfAdjoint_dirichletLaplacian2DCLM`, `NumericalAnalysis.dotProduct_dirichletLaplacian2DMatrix_ge`, `NumericalAnalysis.posDef_dirichletLaplacian2DMatrix_iff`, `NumericalAnalysis.inner_dirichletLaplacian2DCLM_ge`, `NumericalAnalysis.isStrictlyPositive_dirichletLaplacian2DCLM`.
- `NumericalAnalysis.centeredSecondDiff_sub_iteratedDeriv_two_le`, `NumericalAnalysis.dirichletLaplacian2DApply_consistency`.
- `NumericalAnalysis.dirichletLaplacian2DApply_two_unitImpulse`, `NumericalAnalysis.dirichletLaplacian2DApply_two_const`, `NumericalAnalysis.isStrictlyPositive_dirichletLaplacian2DCLM_two`, `NumericalAnalysis.dirichletLaplacian2DApply_biquadratic_exact`, `NumericalAnalysis.not_posDef_dirichletLaplacian2DMatrix_zero_zero`, `NumericalAnalysis.posDef_dirichletLaplacian2DMatrix_zero_one_and_degenerate_coupling`, `NumericalAnalysis.not_posDef_neg_dirichletLaplacian2DMatrix_one_one`.
- `PaperLib.NumericalAnalysis.nnz_le_of_fivePoint_support`, `PaperLib.NumericalAnalysis.poissonKronecker2D`, `PaperLib.NumericalAnalysis.poissonKronecker2D_def`, `PaperLib.NumericalAnalysis.poissonKronecker2D_apply`, `PaperLib.NumericalAnalysis.poissonKronecker2D_eq_add_kronecker`, `PaperLib.NumericalAnalysis.smul_dirichletLaplacian2DMatrix_eq_poissonKronecker2D`, `PaperLib.NumericalAnalysis.isSymm_poissonKronecker2D`, `PaperLib.NumericalAnalysis.posDef_poissonKronecker2D`, `PaperLib.NumericalAnalysis.isZMatrix_poissonKronecker2D`, `PaperLib.NumericalAnalysis.isStieltjes_poissonKronecker2D`, `PaperLib.NumericalAnalysis.isNonsingularMMatrix_poissonKronecker2D`, `PaperLib.NumericalAnalysis.nnz_poissonKronecker2D_lt`.

**Literature-linked results**

- *theorem, exact match* — Proves self-adjointness, strict positive definiteness, spectral coercivity, biquadratic exactness, and O(h^2) local truncation consistency of the 2D five-point Dirichlet Laplacian. (8 declarations; LeVeque 2007)
- *theorem, exact match* — Proves the Kronecker-product decomposition, Z-matrix, Stieltjes, nonsingular M-matrix, and strict five-point sparsity properties of the unscaled 2D Dirichlet Poisson matrix. (5 declarations; Varga 2000)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Hackbusch 1992](https://doi.org/10.1007/978-3-642-11490-8), *Elliptic Differential Equations*; [Varga 2000](https://doi.org/10.1007/978-3-642-05156-2), *Matrix Iterative Analysis*


### Three-Dimensional Finite-Difference Dirichlet Laplacian

`PaperLib.NumericalAnalysis.FiniteDifference.DirichletLaplacian3D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/DirichletLaplacian3D.lean) · 21 public theorems · 4 definitions · 356 lines

Spectral and finite-difference theory for the seven-point 3D Dirichlet Laplacian on an interior `(m × m) × m` uniform Cartesian grid:

1. **Discrete 3D Dirichlet Laplacian**: `Matrix.dirichletLaplacian3DCube` defined as the three-factor Kronecker sum `Matrix.kroneckerSum3` of `Matrix.dirichletLaplacian1D m h`, with entrywise seven-point stencil formulas, diagonal value `6 / h ^ 2`, axial off-diagonal values `-1 / h ^ 2`, symmetry, and positive definiteness (`Matrix.posDef_dirichletLaplacian3DCube`, proved via `Matrix.PosDef.kroneckerSum3_of_posSemidef_left_posDef`).
2. **Discrete and continuous 3D Dirichlet eigenpairs**: tensor sine eigenvectors `Matrix.dirichletLaplacian3DCubeMode`, eigenvalues `Matrix.dirichletLaplacian3DCubeEig`, exact eigenpair relation `Matrix.mulVec_dirichletLaplacian3DCube_mode`, Rayleigh quotient identity, continuous eigenfunctions `Matrix.dirichletEigenfunction3D`, boundary vanishing on `frontier (Set.Icc 0 1 ×ˢ Set.Icc 0 1 ×ˢ Set.Icc 0 1)`, continuous PDE eigenvalue equation `-Δ u = (k₁² + k₂² + k₃²) π² u`, and exact grid sampling equivalence.

**Main declarations**

- `Matrix.dirichletLaplacian3DCube`, `Matrix.dirichletLaplacian3DCube_def`, `Matrix.dirichletLaplacian3DCube_apply`, `Matrix.dirichletLaplacian3DCube_apply_diag`, `Matrix.dirichletLaplacian3DCube_apply_adj_fst`, `Matrix.isSymm_dirichletLaplacian3DCube`, `Matrix.posDef_dirichletLaplacian3DCube`, `Matrix.isUnit_dirichletLaplacian3DCube`.
- `Matrix.dirichletLaplacian3DCubeEig`, `Matrix.dirichletLaplacian3DCubeMode`, `Matrix.dirichletLaplacian3DCubeEig_pos`, `Matrix.dirichletLaplacian3DCubeMode_ne_zero`, `Matrix.mulVec_dirichletLaplacian3DCube_mode`, `Matrix.dirichletLaplacian3DCube_rayleighQuotient_mode`.
- `Matrix.dirichletEigenfunction3D`, `Matrix.dirichletEigenfunction3D_eq_zero_on_boundary`, `Matrix.dirichletEigenfunction3D_eq_zero_on_frontier`, `Matrix.neg_laplacian_dirichletEigenfunction3D`, `Matrix.dirichletEigenfunction3D_grid_eq_mode`.

**Literature-linked results**

- *theorem, exact match* — Proves 7-point stencil entries, symmetry, positive definiteness, exact discrete eigenpair and Rayleigh-quotient identities, and restriction of continuous sine eigenfunctions to discrete grid modes. (8 declarations; LeVeque 2007)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Hackbusch 1992](https://doi.org/10.1007/978-3-642-11490-8), *Elliptic Differential Equations*


### Abel Summation by Parts and Discrete Calculus

`PaperLib.NumericalAnalysis.FiniteDifference.DiscreteCalculus.AbelSummation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/DiscreteCalculus/AbelSummation.lean) · 66 public theorems · 3 definitions · 849 lines

Foundational discrete calculus for sequences indexed by `ℕ`, centered on unit-step forward and backward finite differences, discrete Leibniz product rules, iterated difference formulas (including the Gregory--Newton expansion and annihilation of lower-degree monomials), Abel summation by parts for rings and bilinear module actions, Abel's inequality for monotone weights, and the Dirichlet and Abel convergence criteria for partial sums in Banach spaces.

**Main declarations**

- `DiscreteCalculus.fwdDiff`, `DiscreteCalculus.bwdDiff`: unit-step forward and backward difference operators on sequences `ℕ → G`.
- `DiscreteCalculus.sum_range_fwdDiff`, `DiscreteCalculus.sum_Ico_fwdDiff`, `DiscreteCalculus.sum_Icc_bwdDiff`: discrete telescoping identities.
- `DiscreteCalculus.fwdDiff_mul`, `DiscreteCalculus.fwdDiff_mul_symm`, `DiscreteCalculus.bwdDiff_mul`, `DiscreteCalculus.fwdDiff_smul`, `DiscreteCalculus.fwdDiff_smul_symm`, `DiscreteCalculus.bwdDiff_smul`: discrete product rules.
- `DiscreteCalculus.fwdDiff_iterate_eq_sum`, `DiscreteCalculus.shift_eq_sum_fwdDiff_iterate`, `DiscreteCalculus.fwdDiff_iterate_pow_eq_zero_of_lt`, `DiscreteCalculus.fwdDiff_iterate_pow_eq_factorial`: iterated forward differences and Gregory--Newton expansion.
- `DiscreteCalculus.partialSum`: prefix sum `∑ k ∈ Finset.range n, b k`.
- `DiscreteCalculus.abel_sum_Ico_fwdDiff_smul`, `DiscreteCalculus.abel_sum_Ico_smul`, `DiscreteCalculus.abel_sum_Ico`, `DiscreteCalculus.abel_sum_Ico_tail_smul`, `DiscreteCalculus.abel_sum_Ico_tail`, `DiscreteCalculus.abel_sum_range_smul`, `DiscreteCalculus.abel_sum_range`, `DiscreteCalculus.abel_sum_range_succ_smul`, `DiscreteCalculus.abel_sum_range_succ`: Abel summation by parts identities.
- `DiscreteCalculus.dirichlet_bounded_partial_sum`, `DiscreteCalculus.dirichlet_bounded_partial_sum_of_range`, `DiscreteCalculus.abel_inequality_antitone`, `DiscreteCalculus.abel_inequality_monotone`: Abel's inequality for monotone and antitone real weights in real normed spaces.
- `DiscreteCalculus.dirichlet_test_cauchySeq`, `DiscreteCalculus.dirichlet_test_tendsto`, `DiscreteCalculus.abel_test_tendsto_of_antitone`, `DiscreteCalculus.abel_test_tendsto_of_monotone`: Dirichlet and Abel convergence tests in real Banach spaces.
- `DiscreteCalculus.alternating_harmonic_tendsto`, `DiscreteCalculus.fwdDiff_iterate_cube_witness`, `DiscreteCalculus.abel_sum_range_witness`: concrete non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves telescoping sums, discrete Leibniz product rules, Gregory-Newton iterated difference expansion, Abel summation by parts, Abel inequality, and Dirichlet/Abel series convergence tests. (12 declarations; Pólya & Szegö 1972)

**Sources**: [Pólya & Szegö 1972](https://doi.org/10.1007/978-1-4757-1640-5), *Problems and Theorems in Analysis*; [Collatz 1960](https://doi.org/10.1007/978-3-642-88434-4), *The Numerical Treatment of Differential Equations*


### Mesh-Stepped Finite Difference Operators and Discrete Calculus

`PaperLib.NumericalAnalysis.FiniteDifference.DiscreteCalculus.DifferenceOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/DiscreteCalculus/DifferenceOperators.lean) · 119 public theorems · 13 definitions · 1,259 lines

Foundational finite-difference calculus on uniform one-dimensional and `d`-dimensional grids, covering mesh-stepped forward, backward, central, and second-order difference operators, the discrete Laplacian, discrete Green / summation-by-parts identities, discrete `L^∞` Sobolev and Poincaré inequalities, discrete minimum, maximum, and comparison principles in one and arbitrary dimensions, sharp `O(h)` and `O(h²)` Taylor consistency error bounds, and sharpness witnesses.

**Main declarations**

- `DiscreteCalculus.stepFwdDiff`, `DiscreteCalculus.stepBwdDiff`, `DiscreteCalculus.stepCentralDiff`, `DiscreteCalculus.stepSecondDiff`: mesh-stepped 1D forward, backward, central, and second-order difference operators over any field `𝕜`.
- `DiscreteCalculus.stepFwdDiffCoord`, `DiscreteCalculus.stepBwdDiffCoord`, `DiscreteCalculus.stepCentralDiffCoord`, `DiscreteCalculus.stepSecondDiffCoord`, `DiscreteCalculus.stepLaplacian`: coordinate difference operators and discrete Laplacian on `Fin d → 𝕜`.
- `DiscreteCalculus.gridFwdDiff`, `DiscreteCalculus.gridSecondDiff`: 1D integer-indexed grid difference operators, sampled-grid bridges, and discrete Green identities (`DiscreteCalculus.discreteGreen_1d`, `DiscreteCalculus.discreteGreen_1d_weighted`, `DiscreteCalculus.discreteGreen_1d_dirichlet`, `DiscreteCalculus.discreteGreen_second_1d`, `DiscreteCalculus.discreteEnergy_nonneg`).
- `DiscreteCalculus.discreteSobolev_pointwise_1d`, `DiscreteCalculus.discreteSobolev_linfty_1d`, `DiscreteCalculus.discretePoincare_1d`, `DiscreteCalculus.discretePoincare_1d_domain`, `DiscreteCalculus.discretePoincare_1d_laplacian`: discrete `L^∞` Sobolev and Poincaré inequalities on 1D Dirichlet grids.
- `DiscreteCalculus.discreteMinPrinciple_1d`, `DiscreteCalculus.discreteMaxPrinciple_1d`, `DiscreteCalculus.discreteMaxPrinciple_1d_harmonic`, `DiscreteCalculus.discreteComparison_1d`, `DiscreteCalculus.gridLaplacian`, `DiscreteCalculus.discreteMinPrinciple_box`, `DiscreteCalculus.discreteMaxPrinciple_box`, `DiscreteCalculus.discreteComparison_box`: discrete minimum, maximum, and comparison principles in 1D and on `d`-dimensional boxes.
- `DiscreteCalculus.abs_stepFwdDiff_sub_deriv_le`, `DiscreteCalculus.abs_stepBwdDiff_sub_deriv_le`, `DiscreteCalculus.abs_stepCentralDiff_sub_deriv_le`, `DiscreteCalculus.abs_stepSecondDiff_sub_iteratedDeriv_two_le`: sharp quantitative Taylor consistency error bounds.
- `DiscreteCalculus.discretePoincare_1d_two_eq_witness`, `DiscreteCalculus.stepFwdDiff_quadratic_sharp_witness`, `DiscreteCalculus.stepCentralDiff_cubic_sharp_witness`, `DiscreteCalculus.stepSecondDiff_quartic_sharp_witness`, `DiscreteCalculus.discreteGreen_1d_witness`, `DiscreteCalculus.discreteMinPrinciple_box_witness`: sharpness and non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves discrete Green summation-by-parts identities, 1D discrete Sobolev and Poincare inequalities, discrete minimum/maximum/comparison principles on 1D intervals and d-dimensional boxes, and quantitative Taylor error bounds. (14 declarations; Ciarlet 1970)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Morton & Mayers 2005](https://doi.org/10.1017/cbo9780511812248), *Numerical Solution of Partial Differential Equations*; [Ciarlet 1970](https://doi.org/10.1007/bf01844166), *Discrete maximum principle for finite-difference operators*


### Recursive Newton Divided Differences and Interpolation Error

`PaperLib.NumericalAnalysis.FiniteDifference.DiscreteCalculus.DividedDifference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/DiscreteCalculus/DividedDifference.lean) · 37 public theorems · 2 definitions · 1,041 lines

This module develops list-indexed recursive Newton divided differences over an arbitrary field `K`, bridges them to the `Fin`-indexed partial-fraction divided differences of `PaperLib.Algebra.Polynomial.DividedDifference` and the Lagrange interpolation polynomial of `Mathlib.LinearAlgebra.Lagrange`, establishes permutation symmetry, the general endpoint recurrence, the Leibniz product rule, polynomial vanishing and leading-coefficient extraction, the Newton interpolation polynomial with its exact algebraic remainder formula, and the Genocchi--Hermite mean-value theorem and Cauchy interpolation remainder on open intervals for real `C^n` functions. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.DiscreteCalculus.dividedDiff`: recursive Newton divided difference on a node list `xs : List K`.
- `PaperLib.DiscreteCalculus.newtonInterpPoly`: Newton form of the interpolating polynomial.

**Main results**

- `PaperLib.DiscreteCalculus.dividedDiff_eq_sum`, `PaperLib.DiscreteCalculus.dividedDiff_eq_finset_sum`: explicit partial-fraction Lagrange sum formulas on duplicate-free node lists.
- `PaperLib.DiscreteCalculus.dividedDiff_ofFn`: equality with `Lagrange.dividedDiff` on injective tuples.
- `PaperLib.DiscreteCalculus.dividedDiff_perm`: permutation invariance on duplicate-free node lists.
- `PaperLib.DiscreteCalculus.dividedDiff_append_recurrence`: general endpoint recurrence on `x :: xs ++ [y]`.
- `PaperLib.DiscreteCalculus.dividedDiff_mul`: Leibniz product rule for divided differences.
- `PaperLib.DiscreteCalculus.dividedDiff_poly_eval_eq_coeff`, `PaperLib.DiscreteCalculus.dividedDiff_poly_eval_eq_zero`, `PaperLib.DiscreteCalculus.dividedDiff_pow_eq_zero`, `PaperLib.DiscreteCalculus.dividedDiff_pow_eq_one`: action on polynomials and monomials.
- `PaperLib.DiscreteCalculus.newtonInterpPoly_append_singleton`, `PaperLib.DiscreteCalculus.degree_newtonInterpPoly_lt`, `PaperLib.DiscreteCalculus.natDegree_newtonInterpPoly_le`, `PaperLib.DiscreteCalculus.eval_newtonInterpPoly_of_mem`, `PaperLib.DiscreteCalculus.newtonInterpPoly_eq_lagrange_interpolate`, `PaperLib.DiscreteCalculus.newtonInterpPoly_eval_eq_self`, `PaperLib.DiscreteCalculus.sub_eval_newtonInterpPoly`, `PaperLib.DiscreteCalculus.coeff_newtonInterpPoly_top`: structural, interpolation, uniqueness, leading-coefficient, and exact algebraic error formulas.
- `PaperLib.DiscreteCalculus.exists_iteratedDeriv_eq_dividedDiff_strictMono`, `PaperLib.DiscreteCalculus.exists_iteratedDeriv_eq_dividedDiff`, `PaperLib.DiscreteCalculus.exists_eval_newtonInterpPoly_error`: Genocchi--Hermite mean-value theorem and Cauchy remainder theorem on open intervals.

**Literature-linked results**

- *theorem, exact match* — Proves permutation symmetry, partial-fraction representation, Leibniz product rule, equivalence with Lagrange interpolation, Genocchi-Hermite/mean-value derivative theorem, and Newton interpolation error formula. (9 declarations; de Boor 2005)

**Sources**: [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Süli & Mayers 2003](https://doi.org/10.1017/cbo9780511801181), *An Introduction to Numerical Analysis*; [de Boor 2005](https://doi.org/10.48550/arxiv.math/0502036), *Divided Differences*


### Continuous and Five-Point Discrete Planar Dirichlet Green's Functions

`PaperLib.NumericalAnalysis.FiniteDifference.DiscreteGreenConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/DiscreteGreenConvergence.lean) · 37 public theorems · 12 definitions · 1,327 lines

Flags: 1 formalization caveat

This module develops the continuous planar Dirichlet Green's function on bounded open domains `U ⊆ ℂ` satisfying the exterior sphere condition (`0 ∈ U`), the five-point discrete Dirichlet Green's function on uniform square lattices `h ℤ × h ℤ`, base cases and sharpness witnesses, and the Duffin / Bramble–Hubbard / Thomée pointwise convergence theorem as `h → 0⁺`.

**Main definitions**

- `NumericalAnalysis.HasPlanarExteriorSphere`: exterior sphere regularity on `ℂ`.
- `NumericalAnalysis.planarDirichletCorrector`, `NumericalAnalysis.planarDirichletGreen`: canonical Perron harmonic corrector `g` and Dirichlet Green's function `G_U(z) = -(2π)⁻¹ log ‖z‖ + g(z)`.
- `NumericalAnalysis.gridPoint2D`, `NumericalAnalysis.gridSnap2D`, `NumericalAnalysis.discreteGridSupport`, `NumericalAnalysis.discreteLaplacian5`, `NumericalAnalysis.discretePlanarGreen`: five-point discrete Dirichlet Green's function.

**Main results**

- `NumericalAnalysis.planarDirichletCorrector_harmonicOnNhd`, `NumericalAnalysis.planarDirichletCorrector_continuousOn`, `NumericalAnalysis.planarDirichletCorrector_eqOn_frontier`, `NumericalAnalysis.planarDirichletCorrector_unique`, `NumericalAnalysis.planarDirichletCorrector_lipschitzOn_closedBall`, `NumericalAnalysis.planarDirichletGreen_harmonicOnNhd`, `NumericalAnalysis.planarDirichletGreen_nonneg`, `NumericalAnalysis.integral_normalDerivFlux_planarDirichletGreen_circleMap`, `NumericalAnalysis.integral_normalDerivFlux_planarDirichletGreen_cycle`: existence, uniqueness, interior Lipschitz bound on `g`, nonnegativity, and contour flux identity.
- `NumericalAnalysis.discretePlanarGreen_eq`, `NumericalAnalysis.discretePlanarGreen_eq_zero_of_notMem`, `NumericalAnalysis.discretePlanarGreen_unique`, `NumericalAnalysis.discretePlanarGreen_nonneg`, `NumericalAnalysis.discretePlanarGreen_zero_pos`: properties of the five-point discrete Dirichlet Green's function.
- `NumericalAnalysis.discretePlanarGreen_tendsto_planarDirichletGreen`, `NumericalAnalysis.scaledDiscretePoisson_tendsto_planarDirichletGreen`: Duffin / Bramble–Hubbard / Thomée pointwise convergence as `h → 0⁺`.

**Literature-linked results**

- *theorem, exact match* — Proves harmonicity, boundary regularity via exterior sphere barriers, uniqueness, nonnegativity, contour flux identity, and explicit disk formula for the continuous planar Dirichlet Green function. (7 declarations; Gilbarg & Trudinger 2001)
- *theorem, exact match* — Proves existence, uniqueness, nonnegativity, strict positivity at the origin, and scaled Poisson convergence corollary for the five-point discrete planar Dirichlet Green function. (6 declarations; Bramble & Hubbard 1962)
- *theorem, exact match* — Axiomatized as a PaperLib megatheorem: Duffin / Bramble-Hubbard / Thomee pointwise convergence of the five-point discrete planar Dirichlet Green function to the continuous planar Dirichlet Green function as h -> 0+. (1 declaration; Duffin 1953)
- *theorem, exact match* — Axiomatized as a PaperLib megatheorem: Bramble-Hubbard / Duffin / Thomee pointwise convergence of five-point discrete planar Green functions to the continuous Dirichlet Green function on bounded exterior-sphere domains. (1 declaration; Bramble & Hubbard 1962)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Hackbusch 1992](https://doi.org/10.1007/978-3-642-11490-8), *Elliptic Differential Equations*; [Duffin 1953](https://doi.org/10.1215/s0012-7094-53-02023-7), *Discrete potential theory*; [Bramble & Hubbard 1962](https://doi.org/10.1007/bf01386325), *On the formulation of finite difference analogues of the Dirichlet problem for Poisson's equation*


### Discrete Exterior-Sphere Barriers and Five-Point Dirichlet Convergence

`PaperLib.NumericalAnalysis.FiniteDifference.DiscreteHarmonicBarrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/DiscreteHarmonicBarrier.lean) · 5 public theorems · 3 definitions · 1,120 lines

On bounded open planar domains `U ⊆ ℂ` satisfying the exterior sphere condition, grid functions solving the five-point discrete Laplace equation on `{p : ℤ × ℤ | ⟨p.1 * h, p.2 * h⟩ ∈ U}` whose exterior-neighbor values approach a continuous harmonic trace `g` on `frontier U` converge uniformly on the interior grid to `g` as `h → 0⁺` (Courant, Friedrichs, and Lewy 1928; Bramble and Hubbard 1962; Thomée 1964).

**Main definitions**

- `PaperLib.NumericalAnalysis.planarRationalBarrier`: the exterior-sphere rational barrier `w_{y, R}(z) = 1 / R ^ 2 - 1 / ‖z - y‖ ^ 2` on `ℂ`.

**Main results**

- `PaperLib.NumericalAnalysis.planarRationalBarrier_fivePoint_pos`: exact algebraic discrete superharmonicity of `planarRationalBarrier y R` at every `z ∈ ℂ` with `0 < h < ‖z - y‖`.
- `PaperLib.NumericalAnalysis.abs_planarRationalBarrier_sub_le`: explicit `16 / R ^ 3` Lipschitz estimate on `{z : ℂ | R / 2 ≤ ‖z - y‖}`.
- `PaperLib.NumericalAnalysis.quadraticTorsion_fivePoint_eq`: exact identity `4 Ψ_R(z_{h,p}) - ∑_{±} (Ψ_R(z_{h,p} ± h) + Ψ_R(z_{h,p} ± i h)) = 4 * h ^ 2` for `Ψ_R(z) = R ^ 2 - ‖z‖ ^ 2`.
- `PaperLib.NumericalAnalysis.exists_frontier_mem_segment_of_mem_of_notMem`: segment boundary crossing witness between an interior point `z_in ∈ U` and an exterior point `z_out ∉ U`.
- `PaperLib.NumericalAnalysis.discreteHarmonic_uniform_tendsto_of_exteriorSphere`: uniform convergence of five-point discrete harmonic grid functions to continuous Dirichlet harmonic solutions under the exterior sphere condition.

**Sources**: [Bramble & Hubbard 1962](https://doi.org/10.1007/bf01386325), *On the formulation of finite difference analogues of the Dirichlet problem for Poisson's equation*


### Multi-Dimensional Grid Laplacians, Discrete Green's Identity, and Boundary Masks

`PaperLib.NumericalAnalysis.FiniteDifference.DiscreteLattice.GridLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/DiscreteLattice/GridLaplacian.lean) · 65 public theorems · 14 definitions · 948 lines

Reusable $d$-dimensional Cartesian finite-difference grid geometry on `Fin d → Fin n`, exact interior/boundary cardinality formulas (site-centered $2m - 1$ and bond-centered $2m$), the $d$-dimensional Dirichlet Laplacian operator and matrix, discrete Green's identity, strict negative definiteness for $d \ge 1$ (with $d = 0$ sharpness), coordinate-by-coordinate grid connectivity with Metzler irreducibility for Schrödinger perturbations, normalized grid coordinates, and the smooth multiplicative trigonometric boundary mask with universal interior representability.

**Main definitions**

- `PaperLib.NumericalAnalysis.GridPoint`, `PaperLib.NumericalAnalysis.IsGridInterior`, `PaperLib.NumericalAnalysis.IsGridBoundary`, `PaperLib.NumericalAnalysis.GridInterior`, `PaperLib.NumericalAnalysis.gridInteriorEquiv`.
- `PaperLib.NumericalAnalysis.gridStepUp`, `PaperLib.NumericalAnalysis.gridStepDown`, `PaperLib.NumericalAnalysis.gridLaplacian`.
- `PaperLib.NumericalAnalysis.gridAdj`, `PaperLib.NumericalAnalysis.gridInteriorLaplacianMatrix`, `PaperLib.NumericalAnalysis.extendDirichletZero`.
- `PaperLib.NumericalAnalysis.trigBoundaryMask`, `PaperLib.NumericalAnalysis.normalizeIndex`, `PaperLib.NumericalAnalysis.normalizeVec`.

**Main results**

- `PaperLib.NumericalAnalysis.isGridBoundary_iff_exists`, `PaperLib.NumericalAnalysis.card_gridPoint`, `PaperLib.NumericalAnalysis.card_gridInterior`, `PaperLib.NumericalAnalysis.card_gridInterior_zero_dim`, `PaperLib.NumericalAnalysis.card_gridInterior_siteCentered`, `PaperLib.NumericalAnalysis.card_gridInterior_bondCentered`, `PaperLib.NumericalAnalysis.isEmpty_gridInterior_of_le_two`, `PaperLib.NumericalAnalysis.nonempty_gridInterior_of_three_le`.
- `PaperLib.NumericalAnalysis.gridLaplacian_one_eq`, `PaperLib.NumericalAnalysis.gridLaplacian_two_eq`, `PaperLib.NumericalAnalysis.gridInteriorLaplacianMatrix_mulVec_eq_gridLaplacian`, `PaperLib.NumericalAnalysis.isSymm_gridInteriorLaplacianMatrix`, `PaperLib.NumericalAnalysis.neg_dotProduct_gridInteriorLaplacianMatrix_mulVec`, `PaperLib.NumericalAnalysis.posSemidef_neg_gridInteriorLaplacianMatrix`, `PaperLib.NumericalAnalysis.posDef_neg_gridInteriorLaplacianMatrix`, `PaperLib.NumericalAnalysis.not_posDef_neg_gridInteriorLaplacianMatrix_zero`, `PaperLib.NumericalAnalysis.isUnit_gridInteriorLaplacianMatrix`.
- `PaperLib.NumericalAnalysis.gridAdj_reflTransGen`, `PaperLib.NumericalAnalysis.offDiag_nonneg_smul_gridInteriorLaplacianMatrix_add_diagonal`, `PaperLib.NumericalAnalysis.reflTransGen_smul_gridInteriorLaplacianMatrix_add_diagonal`, `PaperLib.NumericalAnalysis.no_disconnecting_cut_smul_gridInteriorLaplacianMatrix_add_diagonal`, and the weighted maximum-principle uniqueness theorem `PaperLib.NumericalAnalysis.eq_smul_of_smul_gridInteriorLaplacianMatrix_add_diagonal_mulVec_eq_zero` for positive kernel vectors.
- `PaperLib.NumericalAnalysis.contDiff_trigBoundaryMask`, `PaperLib.NumericalAnalysis.trigBoundaryMask_nonneg_of_mem_Icc`, `PaperLib.NumericalAnalysis.trigBoundaryMask_eq_zero_iff_of_mem_Icc`, `PaperLib.NumericalAnalysis.trigBoundaryMask_pos_iff_of_mem_Icc`, `PaperLib.NumericalAnalysis.trigBoundaryMask_eq_zero_of_forall_int`, `PaperLib.NumericalAnalysis.normalizeIndex_mem_Icc`, `PaperLib.NumericalAnalysis.strictMono_normalizeIndex`, `PaperLib.NumericalAnalysis.normalizeIndex_mem_Ioo_iff`, `PaperLib.NumericalAnalysis.trigBoundaryMask_normalizeVec_pos`, `PaperLib.NumericalAnalysis.exists_contDiff_mul_trigBoundaryMask_eq`, `PaperLib.NumericalAnalysis.exists_mul_trigBoundaryMask_eq`.

**Literature-linked results**

- *theorem, exact match* — Discrete Green's identity and strict positive definiteness for the negative discrete Dirichlet Laplacian, and interior positivity of the trigonometric boundary mask. (3 declarations; LeVeque 2007)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Strikwerda 2004](https://doi.org/10.1137/1.9780898717938), *Finite Difference Schemes and Partial Differential Equations*


### Hyperoctahedral Reflection-Sorting Reductions on Cartesian Lattices

`PaperLib.NumericalAnalysis.FiniteDifference.DiscreteLattice.SymmetryReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/DiscreteLattice/SymmetryReduction.lean) · 46 public theorems · 6 definitions · 827 lines

Reusable reflection folding, hyperoctahedral ($B_d$) signed-permutation symmetry actions, and canonical reflection-sorting reductions on $[0, 1]^d$ and on $d$-dimensional finite Cartesian grids `GridPoint d n`:

1. **Normalized grid coordinates and midpoint reflection**: boundary characterizations (`= 0` and `= 1`) and the midpoint reflection identity `normalizeIndex (Fin.rev i) = 1 - normalizeIndex i` for `2 ≤ n` (with sharpness at `n = 1`).
2. **Reflection folding `foldHalf` and canonical fold-sort `canonicalFoldSort`**: piecewise-linear folding `1 / 2 - |x - 1 / 2|`, fiber characterization `foldHalf x = foldHalf y ↔ y = x ∨ y = 1 - x`, idempotence, monotonicity, `[0, 1 / 2]` range, explicit 2D `min`/`max` formulas, and hyperoctahedral invariance of `trigBoundaryMask`, `IsGridInterior`, and `gridLaplacian`.
3. **Exact hyperoctahedral orbit theorems & invariant factorization**: characterization of equal `canonicalFoldSort` outputs by existence of `(σ, s) : Equiv.Perm (Fin d) × (Fin d → Bool)` with `y = hyperoctAct σ s x` (and discrete specialization `j = gridHyperoctAct σ s i` for `2 ≤ n`), plus exact factorization of `gridHyperoctAct`-invariant grid functions through `canonicalFoldSort ∘ normalizeVec`.
4. **2D fundamental-domain cardinality**: exact orbit count `m * (m + 1) / 2` for both site-centered (`2 * m - 1`, `2 ≤ m`) and bond-centered (`2 * m`, `1 ≤ m`) 2D grids (and `(m - 1) * m / 2` on interior points).

**Main definitions**

- `PaperLib.NumericalAnalysis.foldHalf`, `PaperLib.NumericalAnalysis.hyperoctAct`, `PaperLib.NumericalAnalysis.gridHyperoctAct`, `PaperLib.NumericalAnalysis.canonicalFoldSort`, `PaperLib.NumericalAnalysis.IsGridHyperoctInvariant`, `PaperLib.NumericalAnalysis.fundDomain2D`.

**Main results**

- `PaperLib.NumericalAnalysis.normalizeIndex_eq_zero_iff`, `PaperLib.NumericalAnalysis.normalizeIndex_eq_one_iff`, `PaperLib.NumericalAnalysis.normalizeIndex_rev`, `PaperLib.NumericalAnalysis.not_normalizeIndex_rev_fin_one`.
- `PaperLib.NumericalAnalysis.foldHalf_eq_min`, `PaperLib.NumericalAnalysis.foldHalf_one_sub`, `PaperLib.NumericalAnalysis.foldHalf_mem_Icc`, `PaperLib.NumericalAnalysis.foldHalf_eq_iff`, `PaperLib.NumericalAnalysis.foldHalf_foldHalf`.
- `PaperLib.NumericalAnalysis.hyperoctAct_one_false`, `PaperLib.NumericalAnalysis.hyperoctAct_mul`, `PaperLib.NumericalAnalysis.hyperoctAct_mem_Icc`, `PaperLib.NumericalAnalysis.trigBoundaryMask_hyperoctAct`, `PaperLib.NumericalAnalysis.gridHyperoctAct_one_false`, `PaperLib.NumericalAnalysis.normalizeVec_gridHyperoctAct`, `PaperLib.NumericalAnalysis.isGridInterior_gridHyperoctAct_iff`, `PaperLib.NumericalAnalysis.gridLaplacian_comp_gridHyperoctAct`.
- `PaperLib.NumericalAnalysis.monotone_canonicalFoldSort`, `PaperLib.NumericalAnalysis.canonicalFoldSort_mem_Icc`, `PaperLib.NumericalAnalysis.canonicalFoldSort_idem`, `PaperLib.NumericalAnalysis.canonicalFoldSort_two_zero`, `PaperLib.NumericalAnalysis.canonicalFoldSort_two_one`, `PaperLib.NumericalAnalysis.canonicalFoldSort_two_chain`, `PaperLib.NumericalAnalysis.canonicalFoldSort_eq_iff`, `PaperLib.NumericalAnalysis.canonicalFoldSort_normalizeVec_eq_iff`, `PaperLib.NumericalAnalysis.isGridHyperoctInvariant_iff_exists_factor`, `PaperLib.NumericalAnalysis.exists_factor_of_isGridHyperoctInvariant`.
- `PaperLib.NumericalAnalysis.card_fundDomain2D`, `PaperLib.NumericalAnalysis.card_image_canonicalFoldSort_siteCentered`, `PaperLib.NumericalAnalysis.card_image_canonicalFoldSort_bondCentered`, `PaperLib.NumericalAnalysis.card_image_canonicalFoldSort_interior_siteCentered`, `PaperLib.NumericalAnalysis.card_image_canonicalFoldSort_interior_bondCentered`.

**Literature-linked results**

- *theorem, close match* — Orbit-equivalence characterization via canonical fold-sort, factorization of B_d-invariant grid functions, and fundamental-domain cardinality. (3 declarations; Humphreys 1990)

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*


### Discrete Neumann and Periodic Poincaré Inequalities

`PaperLib.NumericalAnalysis.FiniteDifference.DiscretePoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/DiscretePoincare.lean) · 26 public theorems · 2 definitions · 576 lines

This module develops sharp discrete Poincaré inequalities in one dimension for both homogeneous Neumann boundary conditions on `Fin N` and periodic boundary conditions on `ZMod N`, using the exact DCT-II spectral diagonalization of `Matrix.neumannLaplacian1D` and the cyclic DFT Plancherel diagonalization of `Matrix.periodicLaplacian`.

**Main definitions**

- `PaperLib.Matrix.discreteMean`: arithmetic mean `(∑ j : Fin N, v j) / N` of a real vector on `Fin N` (totalized to `0` at `N = 0`).
- `PaperLib.Matrix.zmodMean`: arithmetic mean `(∑ j : ZMod N, x j) / N` of a real vector on `ZMod N` for `[NeZero N]`.

**Main results**

- `PaperLib.Matrix.discreteMean_one`, `PaperLib.Matrix.discreteMean_const`, `PaperLib.Matrix.discreteMean_add`, `PaperLib.Matrix.discreteMean_sub`, `PaperLib.Matrix.discreteMean_smul`, `PaperLib.Matrix.sum_sub_discreteMean_eq_zero`, `PaperLib.Matrix.discreteMean_sub_discreteMean`: algebraic and centering identities for `PaperLib.Matrix.discreteMean`.
- `PaperLib.Matrix.zmodMean_one`, `PaperLib.Matrix.zmodMean_const`, `PaperLib.Matrix.zmodMean_add`, `PaperLib.Matrix.zmodMean_sub`, `PaperLib.Matrix.zmodMean_smul`, `PaperLib.Matrix.sum_sub_zmodMean_eq_zero`, `PaperLib.Matrix.zmodMean_sub_zmodMean`, `PaperLib.Matrix.zeroMeanProj_mulVec_eq_sub_zmodMean`: algebraic and centering identities for `PaperLib.Matrix.zmodMean` and `Matrix.zeroMeanProj`.
- `PaperLib.Matrix.dotProduct_sub_const_neumannLaplacian1D_mulVec`, `PaperLib.Matrix.dotProduct_sub_discreteMean_neumannLaplacian1D_mulVec`, `PaperLib.Matrix.dotProduct_neumannLaplacian1D_mulVec_eq_sum_dct`, `PaperLib.Matrix.four_mul_sin_sq_pi_div_two_mul_le_neumann_energy`, `PaperLib.Matrix.four_div_sq_mul_sin_sq_le_weighted_neumann_energy`: invariance of the Neumann Dirichlet energy under mean subtraction, the DCT-II Parseval energy formula, the sharp discrete Neumann Poincaré inequality with optimal spectral gap `4 sin²(π / (2 N))`, and its grid-scaled formulation with cell width `dv > 0`.
- `PaperLib.Matrix.dotProduct_sub_const_periodicLaplacian_mulVec`, `PaperLib.Matrix.dotProduct_sub_zmodMean_periodicLaplacian_mulVec`, `PaperLib.Matrix.four_mul_sin_sq_pi_div_le_periodicLaplacianEig`, `PaperLib.Matrix.four_mul_sin_sq_pi_div_le_periodic_energy`: invariance of the periodic Dirichlet energy under mean subtraction, the sharp nonzero-mode spectral gap `4 sin²(π / N) ≤ λ_k(L_N)`, and the sharp discrete periodic Poincaré inequality on `ZMod N`.

**Literature-linked results**

- *theorem, exact match* — Proves sharp 1D discrete Neumann and periodic Poincare inequalities with exact spectral gaps 4 sin^2(pi/(2N)) and 4 sin^2(pi/N) via DCT-II and cyclic DFT. (5 declarations; Strang 1999)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Plonka, Potts, Steidl & Tasche 2018](https://doi.org/10.1007/978-3-030-04306-3), *Numerical Fourier Analysis*; [Strang 1999](https://doi.org/10.1137/s0036144598336745), *The Discrete Cosine Transform*


### Generalized Zeros, Discrete Rolle's Lemma, and Sign-Structure Preorders

`PaperLib.NumericalAnalysis.FiniteDifference.DiscreteRolle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/DiscreteRolle.lean) · 46 public theorems · 2 definitions · 695 lines

This module develops reusable finite-difference analysis infrastructure for sequences indexed by `ℤ` (or arbitrary index sets for sign-structure comparison) taking values in ordered commutative rings (`[CommRing R] [LinearOrder R] [IsStrictOrderedRing R]`, covering `ℤ`, `ℚ`, and `ℝ`), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Generalized zeros (`IsGeneralizedZero`)**: an integer `μ : ℤ` is a generalized zero of `a : ℤ → R` when `a μ = 0`, or `a μ ≠ 0` and `a μ * a (μ + 1) < 0`. We establish the algebraic invariance API (negation, nonzero scalar multiplication, index translation), sign constancy on bounded and unbounded intervals avoiding generalized zeros, and sign forcing on left rays `(-∞, k₁]` from monotonicity of `backwardDiff 1 a`.
2. **Discrete Rolle's lemma and interlacing**: between any two generalized zeros `μ < ν` of `a`, the backward difference `backwardDiff 1 a` admits a generalized zero `j ∈ (μ, ν]`. Iterating across `m + 1` strictly ordered generalized zeros yields `m` strictly ordered interlacing generalized zeros of `backwardDiff 1 a`, with cardinality lower bounds on finite sets, exact enumeration when `backwardDiff 1 a` has at most `m` generalized zeros, and the at-most-one generalized zero principle for strictly monotone or antitone sequences on rays.
3. **Sign-structure preorder (`FollowsSignStructure`)**: a sequence `b : ι → R` follows the sign structure of `a : ι → R` over `S : Set ι` when `0 ≤ a n * b n` and `a n = 0 → b n = 0` for all `n ∈ S`. We prove reflexivity, transitivity, convex-cone closure, subset monotonicity, and the triangle-equality identity `∑ j ∈ t, |A j k| = |∑ j ∈ t, A j k|` for families following a common sign structure.

**Main definitions**

- `IsGeneralizedZero`: predicate characterizing generalized zeros of a two-sided sequence `a : ℤ → R` (`a μ = 0`, or `a μ ≠ 0` and `a μ * a (μ + 1) < 0`).
- `FollowsSignStructure`: sign-structure preorder comparing `b a : ι → R` over `S : Set ι`.

**Main results**

- `isGeneralizedZero_iff_eq_zero_or_mul_neg`, `isGeneralizedZero_of_eq_zero`, `isGeneralizedZero_of_mul_neg`, `IsGeneralizedZero.mul_nonpos`, `isGeneralizedZero_neg_iff`, `isGeneralizedZero_smul_iff`, `isGeneralizedZero_comp_add_iff`, `isGeneralizedZero_zero_fun`: characterizations and algebraic invariance API for generalized zeros.
- `nonneg_of_pos_of_no_isGeneralizedZero`, `nonpos_of_neg_of_no_isGeneralizedZero`, `pos_of_pos_of_no_isGeneralizedZero`, `neg_of_neg_of_no_isGeneralizedZero`, `nonneg_on_Ioc_of_no_isGeneralizedZero`, `nonpos_on_Ioc_of_no_isGeneralizedZero`, `pos_on_Ioi_of_no_isGeneralizedZero`, `neg_on_Ioi_of_no_isGeneralizedZero`, `nonneg_on_Ioi_of_no_isGeneralizedZero`, `nonpos_on_Ioi_of_no_isGeneralizedZero`, `nonneg_on_Iic_of_antitone_of_isGeneralizedZero`, `nonpos_on_Iic_of_monotone_of_isGeneralizedZero`: sign constancy between generalized zeros and monotonicity sign forcing on left rays.
- `exists_isGeneralizedZero_backwardDiff`, `exists_strictMono_isGeneralizedZero_backwardDiff`, `exists_finset_isGeneralizedZero_backwardDiff`, `exists_unique_interlacing_isGeneralizedZero_backwardDiff`: Discrete Rolle's lemma and its multi-zero cardinality and unique-interlacing consequences.
- `not_isGeneralizedZero_of_strictMonoOn_Ici`, `not_isGeneralizedZero_of_strictAntiOn_Ici`, `not_isGeneralizedZero_of_strictMonoOn_Iic`, `not_isGeneralizedZero_of_strictAntiOn_Iic`: strictly monotone or antitone sequences on rays have at most one generalized zero.
- `followsSignStructure_refl`, `followsSignStructure_trans`, `followsSignStructure_zero_left`, `followsSignStructure_add`, `followsSignStructure_sum`, `followsSignStructure_smul_nonneg`, `followsSignStructure_convex`, `followsSignStructure_mono`: preorder and convex-cone closure for `FollowsSignStructure`.
- `sum_abs_eq_abs_sum_of_followsSignStructure`, `sum_abs_eq_abs_of_followsSignStructure_of_sum_eq`: exact cancellation-free triangle-equality criteria under a common sign structure.
- `exists_isGeneralizedZero_int`, `exists_not_isGeneralizedZero_mul_eq_zero_int`, `exists_followsSignStructure_int`, `exists_followsSignStructure_not_symm_int`: concrete non-vacuity, sharpness, and non-symmetry results on `ℤ`.

**Literature-linked results**

- *theorem, exact match* — Proves sign constancy between generalized zeros, discrete Rolle lemma for backward differences, strict interlacing of generalized zeros, and convex/additivity properties of the sign-structure preorder. (8 declarations; Gantmacher & Krein 2002)

**Sources**: [Gantmacher & Krein 2002](https://doi.org/10.1090/chel/345), *Oscillation Matrices and Kernels and Small Vibrations of Mechanical Systems*; [Pólya & Szegö 1972](https://doi.org/10.1007/978-1-4757-1640-5), *Problems and Theorems in Analysis*


### Newton Basis Matrix and Zero-Node Divided-Difference Factorization

`PaperLib.NumericalAnalysis.FiniteDifference.DividedDiffMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/DividedDiffMatrix.lean) · 20 public theorems · 4 definitions · 730 lines

This module develops the lower-triangular Newton basis matrix, its determinant and vector factorization of Newton divided differences, and the zero-node divided-difference derivative limit and norm-squared factorization identities, all proved unconditionally under standard Lean axioms:

1. **Newton basis matrix (`dividedDiffMatrix`)**: the `k × k` lower-triangular matrix with `(i, j)`-entry `∏ l < j, (x i - x l)`, its lower-triangularity and diagonal formulas, and its determinant `∏ i, ∏ l < i, (x i - x l)` (as well as the pair-product form over `p.1 < p.2`).
2. **Newton vector identity (`dividedDiffPrefix`, `mulVec_dividedDiffMatrix_dividedDiffPrefix`)**: for injective nodes `x : Fin k → K` over a field `K`, multiplying `dividedDiffMatrix x` by the prefix divided-difference vector `j ↦ dividedDiff (Finset.Iic j) x f` recovers `i ↦ f (x i)`.
3. **Zero-node divided-difference insert and derivative limit (`dividedDiffInsert`, `zeroNodeDividedDiffDeriv`)**: when `f` vanishes on all `k` base nodes `x i` and `w ∉ range x`, `dividedDiffInsert x w f = f w / ∏ i, (w - x i)`. Over a nontrivially normed field `𝕜`, if `x` is injective and `f` is differentiable at `x q`, then `dividedDiffInsert x w f` tends along `𝓝[≠] (x q)` to `f' (x q) / ∏ i ≠ q, (x q - x i)`, and the product of `‖f' (x q)‖ ^ 2` factors as `‖(dividedDiffMatrix x).det‖ ^ 4 * ∏ q, ‖zeroNodeDividedDiffDeriv x f' q‖ ^ 2`.
4. **Symmetric cluster-block double-product identity (`prod_norm_sq_sub_sq_eq_prod_ne`)**: for any symmetric relation `r : Fin k → Fin k → Prop` and points `x : Fin k → E` in a seminormed additive commutative group, the square of the upper-triangular `i < j ∧ r i j` norm-squared product equals the full off-diagonal `p ≠ q ∧ r q p` double product.
5. **Non-vacuity and sharpness witnesses**: concrete active witnesses on `ℚ` and `ℂ` together with counterexamples refuting the matrix identity, norm-squared factorization, and cluster-block identity when injectivity or symmetry is omitted.

**Main definitions**

- `FiniteDifference.dividedDiffMatrix`: the `k × k` lower-triangular Newton basis matrix with `(i, j)`-entry `∏ l < j, (x i - x l)`.
- `FiniteDifference.dividedDiffPrefix`: the prefix divided-difference vector `j ↦ dividedDiff (Finset.Iic j) x f`.
- `FiniteDifference.dividedDiffInsert`: divided difference of `f` on the `(k + 1)`-node tuple `Fin.snoc x w`.
- `FiniteDifference.zeroNodeDividedDiffDeriv`: derivative limit value `f' (x q) / ∏ i ≠ q, (x q - x i)` for `dividedDiffInsert x w f` as `w → x q`.

**Main results**

- `FiniteDifference.dividedDiffMatrix_def`, `FiniteDifference.dividedDiffMatrix_apply`, `FiniteDifference.dividedDiffMatrix_eq_zero_of_lt`, `FiniteDifference.dividedDiffMatrix_isLowerTriangular`, `FiniteDifference.dividedDiffMatrix_diag`, `FiniteDifference.det_dividedDiffMatrix`, `FiniteDifference.det_dividedDiffMatrix_eq_prod_lt`: definitional formulas, lower-triangularity, and determinant identities for the Newton basis matrix.
- `FiniteDifference.dividedDiffPrefix_def`, `FiniteDifference.mulVec_dividedDiffMatrix_dividedDiffPrefix`: Newton vector identity.
- `FiniteDifference.dividedDiffInsert_def`, `FiniteDifference.dividedDiffInsert_eq_div_of_vanish`, `FiniteDifference.zeroNodeDividedDiffDeriv_def`, `FiniteDifference.tendsto_dividedDiffInsert_of_vanish`, `FiniteDifference.prod_norm_sq_deriv_eq_det_pow_four_mul`: zero-node divided-difference insert, derivative limit, and determinant norm-fourth factorization.
- `FiniteDifference.prod_norm_sq_sub_sq_eq_prod_ne`: symmetric cluster-block double-product identity.
- `FiniteDifference.exists_dividedDiffMatrix_mulVec_rat`, `FiniteDifference.exists_tendsto_dividedDiffInsert_complex`, `FiniteDifference.exists_mulVec_dividedDiffMatrix_ne_of_not_injective_rat`, `FiniteDifference.exists_prod_norm_sq_deriv_ne_of_not_injective_complex`, `FiniteDifference.exists_prod_norm_sq_sub_sq_ne_of_not_symmetric_complex`: non-vacuity and sharpness witnesses on `ℚ` and `ℂ`.

**Literature-linked results**

- *theorem, exact match* — Proves lower triangularity, Vandermonde-product determinant formula, Newton vector factorization M * d = f, zero-node limit convergence, and norm-squared determinant factorization. (6 declarations; de Boor 2005)

**Sources**: [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [de Boor 2005](https://doi.org/10.48550/arxiv.math/0502036), *Divided Differences*


### Newton Divided Differences and Nodal Lagrange Weight Bounds

`PaperLib.NumericalAnalysis.FiniteDifference.DividedDifference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/DividedDifference.lean) · 39 public theorems · 2 definitions · 925 lines

Flags: 1 formalization caveat

This module develops the algebraic and order-theoretic theory of nodal Lagrange weights and Newton divided differences on finite sets of distinct nodes over fields and strictly ordered fields:

1. **Nodal Lagrange weights (`nodalWeight`)**: for a finite index set `s : Finset ι`, nodes `x : ι → K`, and an index `k : ι`, the nodal weight is `∏ i ∈ s.erase k, (x k - x i)⁻¹`. We establish its definitional, singleton, inversion, nonvanishing, congruence, and node-erasure API.
2. **Newton divided differences (`dividedDiff`)**: defined by `∑ k ∈ s, f (x k) * nodalWeight s x k`, together with its evaluation on empty, singleton, and pair sets, linearity, the fundamental two-node recurrence (`dividedDiff_recurrence`), and the Leibniz product rule on integer intervals (`dividedDiff_mul`).
3. **Monomials, shifted reciprocals, and positivity**: exact vanishing and normalization for monomials `t ^ d` when `d + 1 < s.card` or `d + 1 = s.card`, exact product evaluation for shifted reciprocals `(c - t)⁻¹`, and nonnegativity of divided differences of `t ^ d * ∏ c ∈ T, (c - t)⁻¹` on nonnegative nodes strictly below `T`.
4. **Partial-sum nodal-weight bounds**: over a strictly ordered field, for strictly increasing nodes on `Finset.Icc 1 n`, the sign-exact partial-sum inequality `|∑ k ∈ Finset.Icc 1 l, x k ^ d * nodalWeight (Finset.Icc 1 n) x k| ≤` `x l ^ d * |nodalWeight (Finset.Icc 1 n) x l|` (for nonnegative nodes) and its reciprocal-node dual `|∑ k ∈ Finset.Icc l n, nodalWeight (Finset.Icc 1 n) x k / x k ^ (d + 1)| ≤` `|nodalWeight (Finset.Icc 1 n) x l / x l ^ (d + 1)|` (for positive nodes).
5. **Operator-level Lagrange/Vieta decomposition**: the polynomial partition-of-unity evaluation `∑ k ∈ s, nodalWeight s x k * ∏ i ∈ s.erase k, (y - x i) = 1` and its module-valued Vieta expansion `sum_nodalWeight_smul_powerset_eq`.
6. **Non-vacuity and sharpness witnesses**: concrete witnesses on `ℚ` exhibiting nonvanishing at `d = n - 1`, active realization of the ordered-field bounds, and sharpness of the node nonnegativity hypothesis.

**Main declarations**

- `FiniteDifference.nodalWeight`, `FiniteDifference.nodalWeight_def`, `FiniteDifference.nodalWeight_empty`, `FiniteDifference.nodalWeight_singleton`, `FiniteDifference.nodalWeight_eq_inv_prod`, `FiniteDifference.nodalWeight_ne_zero`, `FiniteDifference.nodalWeight_congr`, `FiniteDifference.nodalWeight_eq_inv_mul_erase`, `FiniteDifference.nodalWeight_erase_mul_of_ne`, `FiniteDifference.nodalWeight_erase_mul`: nodal Lagrange weights and their core algebraic API.
- `FiniteDifference.dividedDiff`, `FiniteDifference.dividedDiff_def`, `FiniteDifference.dividedDiff_empty`, `FiniteDifference.dividedDiff_singleton`, `FiniteDifference.dividedDiff_pair`, `FiniteDifference.dividedDiff_congr`, `FiniteDifference.dividedDiff_zero`, `FiniteDifference.dividedDiff_add`, `FiniteDifference.dividedDiff_sub`, `FiniteDifference.dividedDiff_neg`, `FiniteDifference.dividedDiff_const_mul`, `FiniteDifference.dividedDiff_mul_const`, `FiniteDifference.dividedDiff_sum`: Newton divided differences and linearity.
- `FiniteDifference.dividedDiff_recurrence`, `FiniteDifference.dividedDiff_mul`: fundamental divided-difference recurrence and Leibniz product rule.
- `FiniteDifference.dividedDiff_pow_eq_zero`, `FiniteDifference.dividedDiff_pow_eq_one`, `FiniteDifference.dividedDiff_pow_nonneg`, `FiniteDifference.dividedDiff_inv_sub`, `FiniteDifference.dividedDiff_inv_sub_pos`, `FiniteDifference.dividedDiff_inv_sub_nonneg`, `FiniteDifference.dividedDiff_pow_mul_prod_inv_sub_nonneg`: evaluations and positivity for monomials and shifted-reciprocal products.
- `FiniteDifference.sum_pow_mul_nodalWeight_eq_zero`, `FiniteDifference.neg_one_pow_mul_sum_pow_mul_nodalWeight_nonneg`, `FiniteDifference.abs_sum_pow_mul_nodalWeight_le`, `FiniteDifference.abs_sum_nodalWeight_div_pow_le`: partial-sum nodal-weight bounds.
- `FiniteDifference.sum_nodalWeight_mul_prod_sub_eq_one`, `FiniteDifference.sum_nodalWeight_smul_powerset_eq`: Lagrange/Vieta decomposition identities.
- `FiniteDifference.exists_dividedDiff_pow_ne_zero_rat`, `FiniteDifference.exists_abs_sum_pow_mul_nodalWeight_gt_rat`, `FiniteDifference.exists_strictMono_pos_nodalWeight_rat`: non-vacuity and sharpness witnesses on `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Proves nodal-weight erasure identities, two-node divided-difference recurrence, Leibniz product rule, positivity/alternating-sign bounds for monomials and shifted reciprocals, and partition-of-unity decompositions. (9 declarations; de Boor 2005)

**Sources**: [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Quarteroni, Sacco & Saleri 2006](https://doi.org/10.1007/b98885), *Numerical Mathematics*; [Berrut & Trefethen 2004](https://doi.org/10.1137/s0036144502417715), *Barycentric Lagrange Interpolation*; [de Boor 2005](https://doi.org/10.48550/arxiv.math/0502036), *Divided Differences*


### Orthonormal DST-II Spectral Diagonalization of the 1D and 2D Finite-Volume Dirichlet Laplacian

`PaperLib.NumericalAnalysis.FiniteDifference.DstTwoSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/DstTwoSpectral.lean) · 36 public theorems · 3 definitions · 691 lines

This module develops the complete orthonormal Discrete Sine Transform Type II (DST-II) spectral theory of the one-dimensional cell-centered finite-volume Dirichlet Laplacian `Matrix.fvDirichletLaplacian N` (defined in `PaperLib.NumericalAnalysis.FiniteDifference.PeriodicLaplacian`), together with its two-dimensional anisotropic Kronecker-sum diagonalization and positive definiteness corollary, and concrete spectral witnesses on `Fin 1`, `Fin 2`, and `Fin 3`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Matrix.fvDirichletLaplacianEig`: exact `k`-th eigenvalue `4 sin²(((k + 1) π) / (2 N))` of `Matrix.fvDirichletLaplacian N`.
- `PaperLib.Matrix.discreteSineTwoMode`: unnormalized `k`-th discrete sine (DST-II) mode `j ↦ sin(((2 j + 1) (k + 1) π) / (2 N))`.
- `PaperLib.Matrix.dstTwoMatrix`: orthonormal `N × N` DST-II eigenvector matrix `S_N ∈ O(N)`.

**Main results**

- `PaperLib.Matrix.fvDirichletLaplacianEig_eq_two_sub_two_cos`, `PaperLib.Matrix.fvDirichletLaplacianEig_pos`, `PaperLib.Matrix.fvDirichletLaplacianEig_le_four`, `PaperLib.Matrix.fvDirichletLaplacianEig_last`, `PaperLib.Matrix.strictMono_fvDirichletLaplacianEig`: cosine identity `2 - 2 cos(((k + 1) π) / N)`, strict positivity, sharp upper bound `≤ 4` attained at `k = N - 1`, and strict monotonicity.
- `PaperLib.Matrix.discreteSineTwoMode_last_mode`, `PaperLib.Matrix.mulVec_fvDirichletLaplacian_discreteSineTwoMode`, `PaperLib.Matrix.dotProduct_discreteSineTwoMode_self`, `PaperLib.Matrix.dotProduct_discreteSineTwoMode_eq_zero`: alternating Nyquist mode, exact eigenpair relation via ghost-cell antisymmetry, exact squared Euclidean norms (`N` at `k = N - 1` and `N / 2` otherwise), and mutual orthogonality.
- `PaperLib.Matrix.dstTwoMatrix_transpose_mul_self`, `PaperLib.Matrix.dstTwoMatrix_mul_transpose`, `PaperLib.Matrix.dstTwoMatrix_mem_orthogonalGroup`, `PaperLib.Matrix.isUnit_dstTwoMatrix`, `PaperLib.Matrix.dstTwoMatrix_inv`, `PaperLib.Matrix.fvDirichletLaplacian_mul_dstTwoMatrix`, `PaperLib.Matrix.fvDirichletLaplacian_eq_dstTwoMatrix_mul_diagonal`, `PaperLib.Matrix.dstTwoMatrix_zero_sq`, `PaperLib.Matrix.dstTwoMatrix_last_eq`: orthogonality `S_N ∈ O(N)`, exact spectral diagonalization `L_N = S_N * diagonal λ * S_Nᵀ`, and boundary-entry formulas.
- `PaperLib.Matrix.dstTwoMatrix_kronecker_transpose_mul_self`, `PaperLib.Matrix.dstTwoMatrix_kronecker_mul_transpose`, `PaperLib.Matrix.dstTwoMatrix_kronecker_mem_orthogonalGroup`, `PaperLib.Matrix.fvDirichletLaplacian_kroneckerSum_eq_dstTwoMatrix_mul_diagonal`, `PaperLib.Matrix.fvDirichletLaplacian_kroneckerSum_eig_pos`, `PaperLib.Matrix.posDef_fvDirichletLaplacian_kroneckerSum`: 2D anisotropic Kronecker-sum orthogonal diagonalization by `S_{Nx} ⊗ₖ S_{Ny}`, strict positivity of 2D eigenvalues, and symmetric positive definiteness.
- `PaperLib.Matrix.fvDirichletLaplacianEig_one_zero`, `PaperLib.Matrix.dstTwoMatrix_one`, `PaperLib.Matrix.fvDirichletLaplacianEig_two`, `PaperLib.Matrix.fvDirichletLaplacian_two_eigenpairs`, `PaperLib.Matrix.fvDirichletLaplacianEig_three`, `PaperLib.Matrix.fvDirichletLaplacian_three_eigenpairs`, `PaperLib.Matrix.posDef_fvDirichletLaplacian_kroneckerSum_two_two`: concrete non-vacuity and sharpness witnesses on `Fin 1`, `Fin 2`, `Fin 3`, and `Fin 2 × Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Proves strict monotonicity and positivity of eigenvalues, DST-II orthogonality in 1D and 2D, and exact orthogonal diagonalization and positive definiteness of the 1D and 2D finite-volume Dirichlet Laplacians. (7 declarations; Strang 1999)

**Sources**: [Plonka, Potts, Steidl & Tasche 2018](https://doi.org/10.1007/978-3-030-04306-3), *Numerical Fourier Analysis*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Strang 1999](https://doi.org/10.1137/s0036144598336745), *The Discrete Cosine Transform*


### Multi-Dimensional Godunov Upwind Local Operator for the Eikonal Equation

`PaperLib.NumericalAnalysis.FiniteDifference.Eikonal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/Eikonal/Basic.lean) · 71 public theorems · 4 definitions · 840 lines

This module develops the multi-dimensional Rouy–Tourin / Godunov upwind local operator for the isotropic Eikonal equation $|\nabla u(x)| = 1 / f(x)$ on an orthogonal grid with axial spacings $\Delta \in (0, \infty)^d$ and local propagation speed $f > 0$. Neighbor values lie in `WithTop ℝ` ($\mathbb{R} \cup \{+\infty\}$), modeling unreached or exterior grid nodes by `⊤`.

**Main declarations**

- `PaperLib.NumericalAnalysis.withTopPosDiff`, `PaperLib.NumericalAnalysis.withTopPosDiff_def`, `PaperLib.NumericalAnalysis.withTopPosDiff_top`, `PaperLib.NumericalAnalysis.withTopPosDiff_coe`, `PaperLib.NumericalAnalysis.withTopPosDiff_nonneg`, `PaperLib.NumericalAnalysis.withTopPosDiff_eq_zero_iff`, `PaperLib.NumericalAnalysis.withTopPosDiff_pos_iff`, `PaperLib.NumericalAnalysis.withTopPosDiff_antitone_left`, `PaperLib.NumericalAnalysis.withTopPosDiff_mono_right`, `PaperLib.NumericalAnalysis.continuous_withTopPosDiff`.
- `PaperLib.NumericalAnalysis.godunovUpwindSum`, `PaperLib.NumericalAnalysis.godunovUpwindSum_def`, `PaperLib.NumericalAnalysis.godunovUpwindSum_const_top`, `PaperLib.NumericalAnalysis.godunovUpwindSum_nonneg`, `PaperLib.NumericalAnalysis.godunovUpwindSum_eq_zero_iff`, `PaperLib.NumericalAnalysis.godunovUpwindSum_pos_iff`, `PaperLib.NumericalAnalysis.continuous_godunovUpwindSum`, `PaperLib.NumericalAnalysis.godunovUpwindSum_mono_right`, `PaperLib.NumericalAnalysis.godunovUpwindSum_antitone_m`, `PaperLib.NumericalAnalysis.godunovUpwindSum_comp_equiv`, `PaperLib.NumericalAnalysis.godunovUpwindSum_strictMono_of_lt`.
- `PaperLib.NumericalAnalysis.IsGodunovLocalRoot`, `PaperLib.NumericalAnalysis.isGodunovLocalRoot_def`, `PaperLib.NumericalAnalysis.isGodunovLocalRoot_iff`, `PaperLib.NumericalAnalysis.isGodunovLocalRoot_iff_sum_eq`, `PaperLib.NumericalAnalysis.IsGodunovLocalRoot.unique`, `PaperLib.NumericalAnalysis.existsUnique_isGodunovLocalRoot`.
- `PaperLib.NumericalAnalysis.godunovLocal`, `PaperLib.NumericalAnalysis.godunovLocal_def`, `PaperLib.NumericalAnalysis.godunovLocal_const_top`, `PaperLib.NumericalAnalysis.godunovLocal_eq_top_iff`, `PaperLib.NumericalAnalysis.godunovLocal_ne_top_iff`, `PaperLib.NumericalAnalysis.godunovLocal_eq_coe_iff`, `PaperLib.NumericalAnalysis.godunovLocal_eq_coe_iff_sum`, `PaperLib.NumericalAnalysis.godunovLocal_le_coe_iff`, `PaperLib.NumericalAnalysis.coe_le_godunovLocal_iff`, `PaperLib.NumericalAnalysis.exists_lt_godunovLocal`, `PaperLib.NumericalAnalysis.inf_lt_godunovLocal`, `PaperLib.NumericalAnalysis.godunovLocal_le_add_step`, `PaperLib.NumericalAnalysis.godunovLocal_mono`, `PaperLib.NumericalAnalysis.godunovLocal_antitone_speed`, `PaperLib.NumericalAnalysis.godunovLocal_comp_equiv`, `PaperLib.NumericalAnalysis.godunovLocal_add_const`, `PaperLib.NumericalAnalysis.godunovLocal_eq_of_eq_on_lt`, `PaperLib.NumericalAnalysis.godunovLocal_eq_of_ge_and_eq_on_lt`, `PaperLib.NumericalAnalysis.godunovLocal_fin1`.

**Literature-linked results**

- *theorem, exact match* — Monotonicity, speed antitonicity, constant-shift equivariance, and strict upwind causality of the Godunov Eikonal update. (5 declarations; Rouy & Tourin 1992; Sethian 1996)

**Sources**: [Sethian 1999](https://openalex.org/W2998023265), *Level Set Methods and Fast Marching Methods*; [Rouy & Tourin 1992](https://doi.org/10.1137/0729053), *A Viscosity Solutions Approach to Shape-From-Shading*; [Sethian 1996](https://doi.org/10.1073/pnas.93.4.1591), *A fast marching level set method for monotonically advancing fronts*


### Continuous Eikonal Equation, Interface Normal Flow, and Spherical Crossing-Time Maps

`PaperLib.NumericalAnalysis.FiniteDifference.Eikonal.Continuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/Eikonal/Continuous.lean) · 87 public theorems · 8 definitions · 880 lines

This module develops the continuous geometric and analytic foundations of level-set interface propagation and stationary eikonal equations on real inner product and Hilbert spaces, proved under standard Lean axioms:

1. **Normal and tangential velocity decomposition**: orthogonal splitting $v = v_{\mathrm{n}} + v_{\mathrm{t}}$ of $v \in E$ along $n \in E$ via `normalVel` and `tangentialVel`, with linearity, orientation invariance, idempotence, and the Pythagorean identity $\|v\|^2 = \|v_{\mathrm{n}}\|^2 + \|v_{\mathrm{t}}\|^2$ when $\|n\| = 1$.
2. **Crossing-time interface flow and stationary eikonal equation**: the normalized gradient direction `unitGradNormal`, the stationary eikonal predicate `IsStationaryEikonalOn` requiring pointwise differentiability and $\|\nabla \varphi(x)\| = 1 / F(x)$, and the chain-rule derivation along $\dot{x}(t) = F(x(t), t) \, \widehat{\nabla \varphi}(x(t))$ with $\frac{d}{dt}(\varphi \circ x)(t) = 1$ proving $\nabla \varphi(x(t)) \neq 0$, $\|\widehat{\nabla \varphi}(x(t))\| = 1$, $F(x(t), t) > 0$, and $\|\nabla \varphi(x(t))\| = 1 / F(x(t), t)$.
3. **Radial crossing-time solutions, spherical isocontours, and multi-source envelopes**: closed-form crossing-time maps `radialCrossingTime` and `unitRadialCrossingTime`, sphere isocontour identities (and empty-isocontour sharpness when $R + F t < 0$), radial gradient formulas away from the source center, non-differentiability at the center on nontrivial spaces, normal-ray ODE trajectories `radialRay`, and two-source minimum envelopes `twoSourceCrossingTime` with concrete planar examples on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- **Normal and tangential velocity decomposition**: `PaperLib.NumericalAnalysis.normalVel`, `PaperLib.NumericalAnalysis.tangentialVel`, `PaperLib.NumericalAnalysis.normalVel_add_tangentialVel`, `PaperLib.NumericalAnalysis.norm_normalVel_unit`, `PaperLib.NumericalAnalysis.inner_tangentialVel_unit`, `PaperLib.NumericalAnalysis.inner_normalVel_tangentialVel_eq_zero`, `PaperLib.NumericalAnalysis.norm_sq_eq_norm_sq_normalVel_add_tangentialVel`, `PaperLib.NumericalAnalysis.normalVel_eq_zero_iff`, `PaperLib.NumericalAnalysis.tangentialVel_eq_self_iff_normalVel_eq_zero`.
- **Crossing-time flow and stationary eikonal equation**: `PaperLib.NumericalAnalysis.unitGradNormal`, `PaperLib.NumericalAnalysis.norm_unitGradNormal`, `PaperLib.NumericalAnalysis.norm_smul_unitGradNormal`, `PaperLib.NumericalAnalysis.IsStationaryEikonalOn`, `PaperLib.NumericalAnalysis.IsStationaryEikonalOn.mul_norm_gradient_eq_one`, `PaperLib.NumericalAnalysis.hasDerivAt_comp_unitGradNormal`, `PaperLib.NumericalAnalysis.gradient_ne_zero_of_crossingTime`, `PaperLib.NumericalAnalysis.norm_unitGradNormal_eq_one_of_crossingTime`, `PaperLib.NumericalAnalysis.mul_norm_gradient_eq_one_of_crossingTime`, `PaperLib.NumericalAnalysis.speed_pos_of_crossingTime`, `PaperLib.NumericalAnalysis.norm_gradient_eq_inv_of_crossingTime`, `PaperLib.NumericalAnalysis.norm_gradient_eq_inv_of_eventuallyEq_crossingTime`.
- **Radial crossing-time maps and two-source envelopes**: `PaperLib.NumericalAnalysis.radialCrossingTime`, `PaperLib.NumericalAnalysis.unitRadialCrossingTime`, `PaperLib.NumericalAnalysis.radialCrossingTime_one_eq_unitRadialCrossingTime`, `PaperLib.NumericalAnalysis.isocontour_radialCrossingTime_eq_sphere`, `PaperLib.NumericalAnalysis.isocontour_unitRadialCrossingTime_eq_sphere`, `PaperLib.NumericalAnalysis.isocontour_radialCrossingTime_eq_empty`, `PaperLib.NumericalAnalysis.differentiableAt_radialCrossingTime`, `PaperLib.NumericalAnalysis.gradient_radialCrossingTime`, `PaperLib.NumericalAnalysis.gradient_unitRadialCrossingTime`, `PaperLib.NumericalAnalysis.isStationaryEikonalOn_radialCrossingTime`, `PaperLib.NumericalAnalysis.isStationaryEikonalOn_unitRadialCrossingTime`, `PaperLib.NumericalAnalysis.not_differentiableAt_unitRadialCrossingTime_center`, `PaperLib.NumericalAnalysis.radialRay`, `PaperLib.NumericalAnalysis.hasDerivAt_radialRay_unitGradNormal`, `PaperLib.NumericalAnalysis.twoSourceCrossingTime`, `PaperLib.NumericalAnalysis.isStationaryEikonalOn_twoSourceCrossingTime`, `PaperLib.NumericalAnalysis.isStationaryEikonalOn_twoSource_unitRadialCrossingTime`, `PaperLib.NumericalAnalysis.not_differentiableAt_twoSource_unitRadialCrossingTime_fin2`.

**Literature-linked results**

- *theorem, exact match* — Eikonal satisfaction away from sources/equidistant locus, characteristic ray ODE, and non-differentiability along the two-source shock. (4 declarations; Sethian 1999; Evans 2010)

**Sources**: [Sethian 1999](https://openalex.org/W2998023265), *Level Set Methods and Fast Marching Methods*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Entropy-Conservative and Entropy-Dissipative Semi-Discrete Finite-Difference Schemes

`PaperLib.NumericalAnalysis.FiniteDifference.EntropyConservative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/EntropyConservative.lean) · 96 public theorems · 13 definitions · 1,455 lines

Reusable infrastructure for Tadmor's entropy-conservative (EC) and entropy-stable (ES) semi-discrete conservative finite-difference schemes, two-state discrete jump and logarithmic-mean calculus, the Ismail–Roe sixth-order inverse logarithmic mean approximation, LeFloch–Mercier–Rohde fourth-order EC stencil fluxes, and Fjordholm–Mishra–Tadmor high-order ES fluxes with Barth-scaled Roe matrix diffusion and sign-preserving reconstructed entropy-variable jumps.

**Main declarations**

- **Two-state jump, arithmetic mean, and discrete jump calculus**: `stateJump`, `stateAvg`, `stateJump_mul`, `stateJump_sq`, `stateJump_inv`, `stateJump_pow_inv`, `stateJump_div_sq`, `stateJump_div_eq`, `stateJump_log_eq_div_logMean`, `stateJump_log_abs_of_neg`.
- **Ismail–Roe sixth-order inverse logarithmic mean approximation**: `ismailRoeZeta`, `ismailRoeInvLogMean`, `ismailRoeInvLogMean_self`, `ismailRoeInvLogMean_comm`, `ismailRoeInvLogMean_pos`, `abs_ismailRoeZeta_lt_one`, `inv_logMean_eq_div_stateAvg`, `ismailRoeInvLogMean_le_inv_logMean`, `abs_inv_logMean_sub_ismailRoeInvLogMean_le`.
- **Tadmor semi-discrete conservative finite-difference schemes**: `fdConsRHS`, `tadmorNumEntropyFlux`, `tadmorNumEntropyFlux_self`, `tadmorNumEntropyFlux_comm`, `dotProduct_sub_eq_tadmorNumEntropyFlux_sub`, `hasDerivAt_entropy_fdCons_of_tadmor`, `hasDerivAt_entropy_fdCons_ec`, `deriv_entropy_fdCons_ec_add_eq_zero`, `deriv_entropy_fdCons_es_le`, `deriv_entropy_fdCons_entropyStableFlux_eq`, `hasDerivAt_sum_fdCons_periodic`, `hasDerivAt_sum_entropy_fdCons_ec_periodic`, `deriv_sum_entropy_fdCons_es_periodic_nonpos`, `hasDerivAt_sum_entropy_fdCons_entropyStableFlux_periodic`.
- **LeFloch–Mercier–Rohde fourth-order EC flux and Barth-scaled reconstructed high-order ES flux**: `leFlochFourthOrderFlux`, `leFlochFourthOrderEntropyFlux`, `leFlochFourthOrderFlux_const`, `leFlochFourthOrderEntropyFlux_const`, `leFlochFourthOrderFlux_sub_prev`, `leFlochFourthOrderEntropyFlux_sub_prev`, `hasDerivAt_entropy_leFlochFourthOrder_of_tadmor`, `hasDerivAt_entropy_leFlochFourthOrder_ec`, `hasDerivAt_sum_entropy_leFlochFourthOrder_ec_periodic`, `roeEntropyDiffusion`, `isSymm_roeEntropyDiffusion`, `posSemidef_roeEntropyDiffusion`, `posDef_roeEntropyDiffusion`, `dotProduct_roeEntropyDiffusion_reconstructed_nonneg`, `highOrderESFlux`, `highOrderESEntropyFlux`, `hasDerivAt_entropy_highOrderES_leFloch`, `deriv_entropy_highOrderES_leFloch_le`, `deriv_sum_entropy_highOrderES_leFloch_periodic_nonpos`.
- **Inviscid Burgers and Ismail–Roe sharpness witnesses**: `ismailRoeInvLogMean_one_three`, `abs_inv_logMean_sub_ismailRoeInvLogMean_one_three_le`, `tadmorNumEntropyFlux_burgersECFlux`, `burgersPeriodic4`, `leFlochFourthOrderFlux_burgers_ne_twoPoint`, `leFlochFourthOrderRHS_burgers_ne_zero`, `hasDerivAt_sum_entropy_burgers_leFloch_periodic`, `deriv_sum_entropy_burgers_highOrderES_neg`, `deriv_sum_entropy_burgers_highOrderES_signViol_pos`.

**Literature-linked results**

- *theorem, exact match* — Proves semi-discrete entropy balance, periodic total-entropy conservation for Tadmor EC fluxes, and periodic entropy dissipation for ES fluxes. (6 declarations; Tadmor 2003)
- *theorem, exact match* — Proves positivity, symmetry, lower-bound, and sixth-order error estimates for the Ismail-Roe inverse logarithmic mean approximation. (3 declarations; Ismail & Roe 2009)
- *theorem, exact match* — Proves fourth-order semi-discrete entropy balance and exact periodic total-entropy conservation for the LeFloch-Mercier-Rohde flux. (2 declarations; LeFloch, Mercier & Rohde 2002)
- *theorem, exact match* — Proves positive semidefiniteness of Roe entropy diffusion and total-entropy dissipation of high-order ES schemes under sign-preserving reconstruction. (4 declarations; Fjordholm, Mishra & Tadmor 2012)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Gustafsson 2007](https://doi.org/10.1007/978-3-540-74993-6), *High Order Difference Methods for Time Dependent PDE*; [Tadmor 1987](https://doi.org/10.1090/s0025-5718-1987-0890255-3), *The Numerical Viscosity of Entropy Stable Schemes for Systems of Conservation Laws. I*; [Ismail & Roe 2009](https://doi.org/10.1016/j.jcp.2009.04.021), *Affordable, entropy-consistent Euler flux functions II: Entropy production at shocks*; [LeFloch, Mercier & Rohde 2002](https://doi.org/10.1137/s003614290240069x), *Fully Discrete, Entropy Conservative Schemes of Arbitrary Order*; [Fjordholm, Mishra & Tadmor 2012](https://doi.org/10.1137/110836961), *Arbitrarily High-order Accurate Entropy Stable Essentially Nonoscillatory Schemes for Systems of Conservation Laws*; [Tadmor 2003](https://doi.org/10.1017/s0962492902000156), *Entropy stability theory for difference approximations of nonlinear conservation laws and related time-dependent problems*


### Variable-Diffusion Harmonic Grid Generation and Separable Decoupling

`PaperLib.NumericalAnalysis.FiniteDifference.EquidistributedMesh.HarmonicMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/EquidistributedMesh/HarmonicMap.lean) · 49 public theorems · 10 definitions · 879 lines

This module develops the multidimensional variable-diffusion (harmonic / Winslow-type) grid generation operator $\nabla_{\boldsymbol{\xi}} \cdot (\mathbf{P}_g(\mathbf{x}) \nabla_{\boldsymbol{\xi}} \mathbf{x}) = \mathbf{0}$ with scalar inverse-weight diffusion tensor $\mathbf{P}_g(\mathbf{x}) = g(\mathbf{x})^{-1} I_n$:

1. **Scalar inverse-weight diffusion tensor and harmonic grid operator** (`\label{def:equidist-harmonic-pde}`): `invWeightTensor`, coordinate directional derivative `coordLineDeriv`, `harmonicGridResidual`, agreement with `Curvilinear.divergence` on differentiable fluxes, separable weights/maps (`separableWeight`, `separableMap`), product boxes (`closedBox`, `openBox`), and the multidimensional `separableEquidistMap` and `separableEquidistCoord`.
2. **One-dimensional ODE reduction** (`\label{thm:equidist-1d-ode-reduction}`): for `n = 1`, `harmonicGridResidual` and the `invWeightTensor` divergence coincide identically with `(d/dξ)((g ∘ x)⁻¹ dx/dξ)`, vanishing on `(0, 1)` for `equidistPhysMap`.
3. **Separable decoupling and multidimensional $C^1$ diffeomorphisms** (`\label{thm:equidist-separable-decoupling}`): off-diagonal partial derivatives vanish, `harmonicGridResidual` factors as `(∏_{m ≠ k} (gs m (φ m (ξ m)))⁻¹)` times the 1D harmonic residual, and `separableEquidistMap` maps `[0, 1]^n ↔ ∏ [a_i, b_i]` and `(0, 1)^n ↔ ∏ (a_i, b_i)` bijectively, is $C^1$ with $C^1$ inverse on `(0, 1)^n`, solves the harmonic grid system everywhere on `(0, 1)^n`, and has diagonal Jacobian matrix with strictly positive determinant.
4. **Non-vacuity and non-separable harmonic sharpness witnesses**: 2D polynomial-weight separable equidistribution map on `[0, 1]^2` and the smooth harmonic map `H(ξ₁, ξ₂) = ((ξ₁ - 1/2)² - (ξ₂ - 1/2)², 2(ξ₁ - 1/2)(ξ₂ - 1/2))` solving the constant-weight harmonic system everywhere while failing injectivity on `(0, 1)^2`.

**Main declarations**

- `PaperLib.NumericalAnalysis.invWeightTensor`, `PaperLib.NumericalAnalysis.coordLineDeriv`, `PaperLib.NumericalAnalysis.harmonicGridResidual`, `PaperLib.NumericalAnalysis.harmonicGridResidual_eq_curvilinear_divergence`.
- `PaperLib.NumericalAnalysis.separableWeight`, `PaperLib.NumericalAnalysis.separableMap`, `PaperLib.NumericalAnalysis.closedBox`, `PaperLib.NumericalAnalysis.openBox`, `PaperLib.NumericalAnalysis.separableEquidistMap`, `PaperLib.NumericalAnalysis.separableEquidistCoord`.
- `PaperLib.NumericalAnalysis.harmonicGridResidual_fin1`, `PaperLib.NumericalAnalysis.harmonicGridResidual_equidistPhysMap_fin1`.
- `PaperLib.NumericalAnalysis.harmonicGridResidual_separable`, `PaperLib.NumericalAnalysis.harmonicGridResidual_separable_eq_zero_iff`, `PaperLib.NumericalAnalysis.bijOn_separableEquidistMap_closedBox`, `PaperLib.NumericalAnalysis.bijOn_separableEquidistMap_openBox`, `PaperLib.NumericalAnalysis.contDiffAt_separableEquidistMap`, `PaperLib.NumericalAnalysis.contDiffAt_separableEquidistCoord`, `PaperLib.NumericalAnalysis.harmonicGridResidual_separableEquidistMap`, `PaperLib.NumericalAnalysis.jacobianMatrix_separableEquidistMap`, `PaperLib.NumericalAnalysis.jacobianDet_separableEquidistMap`, `PaperLib.NumericalAnalysis.jacobianDet_separableEquidistMap_pos`.
- `PaperLib.NumericalAnalysis.separableEquidistMap_one_add_sq_2d`, `PaperLib.NumericalAnalysis.planarFoldHarmonicMap`, `PaperLib.NumericalAnalysis.harmonic_and_not_injOn_planarFoldHarmonicMap`.

**Literature-linked results**

- *theorem, exact match* — Bijectivity, zero harmonic residual, and positivity of Jacobian for separable equidistributed maps versus folding of non-convex harmonic maps. (4 declarations; Huang & Russell 2010; Winslow 1966)

**Sources**: [Huang & Russell 2010](https://doi.org/10.1007/978-1-4419-7916-2), *Adaptive Moving Mesh Methods*; [Winslow 1966](https://doi.org/10.1016/0021-9991(66)90001-5), *Numerical solution of the quasilinear Poisson equation in a nonuniform triangle mesh*


### Variable-Step Three-Point Stencils and Weighted Dirichlet Operators

`PaperLib.NumericalAnalysis.FiniteDifference.EquidistributedMesh.NonuniformStencil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/EquidistributedMesh/NonuniformStencil.lean) · 58 public theorems · 19 definitions · 1,368 lines

This module develops the variable-step three-point central finite-difference stencils on arbitrary nonuniform spacings `hL, hR > 0`, their Fornberg identification, sharp Taylor truncation error bounds, and the weighted symmetric positive definite factorization of 1D and 2D variable-grid interior Dirichlet operators:

1. **Three-point uneven stencil weights and operators** (`\label{def:equidist-var-stencil}`, `\label{thm:equidist-stencil-moments}`): `varDiff1Left`, `varDiff1Center`, `varDiff1Right`, `varDiff2Left`, `varDiff2Center`, `varDiff2Right`, `varCentralDiff1`, `varCentralDiff2`, multidimensional coordinate variants `varCoordDiff1`, `varCoordDiff2`, exact Taylor moment uniqueness, middle-row identification with `NumericalAnalysis.fornbergDiffMatrix`, quadratic polynomial exactness, and uniform specialization (`hL = hR = h`).
2. **Sharp Taylor truncation error estimates** (`\label{thm:equidist-truncation}`): `O(hL * hR)` first-derivative error bound for `C³` functions, `O(max hL hR)` second-derivative bound for `C³` functions, `C⁴` skew-expanded bound isolating the `(hR - hL) / 3 * f'''(x)` leading term, and multidimensional partial-derivative error bounds via `Curvilinear.partialDeriv`.
3. **1D and 2D variable-grid Dirichlet matrices & weighted positivity** (`\label{def:equidist-dirichlet-matrix}`, `\label{thm:equidist-dirichlet-posdef}`): `gridStepVec`, `varGridWeight`, `varGridDiff1Matrix`, `varGridDiff2Matrix`, `varGridStiffnessMatrix`, exact bidiagonal factorization `-W_x * D_{2,x} = R_m * diagonal (h⁻¹) * R_mᵀ`, `Matrix.PosDef` of `varGridStiffnessMatrix` and its symmetrization `W_x^{1/2} (-D_{2,x}) W_x^{-1/2}`, 2D Kronecker-sum Laplacian `varGridLaplacian2D`, weighted `PosDef` and eigenvalue positivity of `α (-L_{2D}) + diag V` (`V ≥ 0`), and a concrete 4-node nonuniform non-symmetry witness.

**Main declarations**

- `PaperLib.NumericalAnalysis.varDiff1Left`, `PaperLib.NumericalAnalysis.varDiff1Center`, `PaperLib.NumericalAnalysis.varDiff1Right`, `PaperLib.NumericalAnalysis.varDiff2Left`, `PaperLib.NumericalAnalysis.varDiff2Center`, `PaperLib.NumericalAnalysis.varDiff2Right`, `PaperLib.NumericalAnalysis.varCentralDiff1`, `PaperLib.NumericalAnalysis.varCentralDiff2`, `PaperLib.NumericalAnalysis.varCoordDiff1`, `PaperLib.NumericalAnalysis.varCoordDiff2`.
- `PaperLib.NumericalAnalysis.eq_varDiff1Weights_of_moments`, `PaperLib.NumericalAnalysis.eq_varDiff2Weights_of_moments`, `PaperLib.NumericalAnalysis.fornbergDiffMatrix_nonuniform3_one_row1`, `PaperLib.NumericalAnalysis.fornbergDiffMatrix_nonuniform3_two_row1`, `PaperLib.NumericalAnalysis.varCentralDiff1_polynomial`, `PaperLib.NumericalAnalysis.varCentralDiff2_polynomial`, `PaperLib.NumericalAnalysis.varCentralDiff1_uniform`, `PaperLib.NumericalAnalysis.varCentralDiff2_uniform`.
- `PaperLib.NumericalAnalysis.abs_varCentralDiff1_sub_deriv_le`, `PaperLib.NumericalAnalysis.abs_varCentralDiff2_sub_deriv2_le_three`, `PaperLib.NumericalAnalysis.abs_varCentralDiff2_sub_deriv2_sub_skew_le`, `PaperLib.NumericalAnalysis.abs_varCoordDiff1_sub_partialDeriv_le`, `PaperLib.NumericalAnalysis.abs_varCoordDiff2_sub_partialDeriv_le`.
- `PaperLib.NumericalAnalysis.gridStepVec`, `PaperLib.NumericalAnalysis.varGridWeight`, `PaperLib.NumericalAnalysis.varGridDiff1Matrix`, `PaperLib.NumericalAnalysis.varGridDiff2Matrix`, `PaperLib.NumericalAnalysis.varGridStiffnessMatrix`, `PaperLib.NumericalAnalysis.varGridStiffnessMatrix_eq_bidiag`, `PaperLib.NumericalAnalysis.posDef_varGridStiffnessMatrix`, `PaperLib.NumericalAnalysis.posDef_varGridSymmNegDiff2`, `PaperLib.NumericalAnalysis.eigenvalue_pos_of_neg_varGridDiff2Matrix`, `PaperLib.NumericalAnalysis.varGridLaplacian2D`, `PaperLib.NumericalAnalysis.varGridWeight2D`, `PaperLib.NumericalAnalysis.posDef_varGridSchrodinger2D`, `PaperLib.NumericalAnalysis.eigenvalue_pos_of_varGridSchrodinger2D`.
- `PaperLib.NumericalAnalysis.varDiff1Center_one_two_ne_zero`, `PaperLib.NumericalAnalysis.not_isSymm_neg_varGridDiff2Matrix_fin4`.

**Literature-linked results**

- *theorem, exact match* — SPD symmetrization and strict positivity of eigenvalues of the nonsymmetric nonuniform-grid negative second-difference matrix. (5 declarations; Fornberg 1988; LeVeque 2007)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Huang & Russell 2010](https://doi.org/10.1007/978-1-4419-7916-2), *Adaptive Moving Mesh Methods*; [Fornberg 1988](https://doi.org/10.1090/s0025-5718-1988-0935077-0), *Generation of Finite Difference Formulas on Arbitrarily Spaced Grids*


### One-Dimensional Equidistribution and Diffeomorphic Mesh Generation

`PaperLib.NumericalAnalysis.FiniteDifference.EquidistributedMesh.OneDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/EquidistributedMesh/OneDim.lean) · 59 public theorems · 7 definitions · 846 lines

This module develops the one-dimensional equidistribution formalism for constructing nonuniform grids from positive weight functions `g : ℝ → ℝ`:

1. **Cumulative equidistribution map and normalized coordinate** (`\label{def:equidist-1d-cdf}`, `\label{thm:equidist-1d-bijection}`): `equidistCumul`, `equidistTotal`, `equidistCoord`, scaling invariance under positive scalar rescalings, constant-weight uniform specialization, strict monotonicity and continuity for positive weights with integrable reciprocals, and the inverse physical coordinate map `equidistPhysMap` inducing bijections `[0, 1] ↔ [a, b]` and `(0, 1) ↔ (a, b)`.
2. **$C^1$ diffeomorphism and 1D harmonic ODE** (`\label{thm:equidist-1d-diffeomorph}`): FTC differentiation formulas for `equidistCumul` and `equidistCoord`, inverse derivative `deriv (equidistPhysMap g a b) ξ = equidistTotal g a b * g (equidistPhysMap g a b ξ)`, satisfaction and uniqueness of the 1D harmonic grid ODE `(d/dξ)((g ∘ x)⁻¹ dx/dξ) = 0`, and higher $C^{m+1}$ regularity.
3. **Discrete equidistributed grids** (`\label{def:equidist-1d-grid}`, `\label{thm:equidist-1d-grid}`): `uniformCompNode`, `equidistNode`, `equidistStep`, endpoint and strict ordering properties, exact integral equidistribution over each subinterval, uniform grid recovery, local step-size bounds from bounds on `g`, and reflection symmetry.
4. **Non-vacuity and sharpness witnesses**: concrete smooth non-constant weight `1 + x²` on `[0, 1]` and an explicit bounded positive integrable weight `g₀` (`g₀(0) = 1`, `g₀(x) = x`) whose reciprocal fails to be interval-integrable on `[0, 1]`.

**Main declarations**

- `PaperLib.NumericalAnalysis.equidistCumul`, `PaperLib.NumericalAnalysis.equidistTotal`, `PaperLib.NumericalAnalysis.equidistCoord`, `PaperLib.NumericalAnalysis.equidistPhysMap`.
- `PaperLib.NumericalAnalysis.equidistCoord_smul`, `PaperLib.NumericalAnalysis.equidistCoord_const`, `PaperLib.NumericalAnalysis.equidistTotal_pos`, `PaperLib.NumericalAnalysis.strictMonoOn_equidistCumul`, `PaperLib.NumericalAnalysis.strictMonoOn_equidistCoord`, `PaperLib.NumericalAnalysis.bijOn_equidistCoord_Icc`, `PaperLib.NumericalAnalysis.bijOn_equidistCoord_Ioo`, `PaperLib.NumericalAnalysis.continuousOn_equidistPhysMap`, `PaperLib.NumericalAnalysis.equidistPhysMap_const`.
- `PaperLib.NumericalAnalysis.hasDerivAt_equidistCumul`, `PaperLib.NumericalAnalysis.hasDerivAt_equidistCoord`, `PaperLib.NumericalAnalysis.hasDerivAt_equidistPhysMap`, `PaperLib.NumericalAnalysis.hasDerivAt_inv_weight_mul_deriv_equidistPhysMap`, `PaperLib.NumericalAnalysis.eq_equidistPhysMap_of_hasDerivAt_ode`, `PaperLib.NumericalAnalysis.contDiff_equidistCumul`.
- `PaperLib.NumericalAnalysis.uniformCompNode`, `PaperLib.NumericalAnalysis.equidistNode`, `PaperLib.NumericalAnalysis.equidistStep`, `PaperLib.NumericalAnalysis.strictMono_equidistNode`, `PaperLib.NumericalAnalysis.integral_inv_equidistNode`, `PaperLib.NumericalAnalysis.equidistNode_const`, `PaperLib.NumericalAnalysis.equidistStep_bounds`, `PaperLib.NumericalAnalysis.equidistNode_rev_symm`.
- `PaperLib.NumericalAnalysis.equidistTotal_one_add_sq`.

**Literature-linked results**

- *theorem, exact match* — Strict monotonicity, exact equal-weight subinterval integral identity, step bounds, and symmetry of 1D equidistributed meshes. (4 declarations; de Boor 1974; Huang & Russell 2010)

**Sources**: [Huang & Russell 2010](https://doi.org/10.1007/978-1-4419-7916-2), *Adaptive Moving Mesh Methods*; [de Boor 1974](https://doi.org/10.1007/bfb0069121), *Good approximation by splines with variable knots. II*


### Periodic Fourier Spectral Differentiation Matrices and Plancherel Norm Bounds

`PaperLib.NumericalAnalysis.FiniteDifference.FourierSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/FourierSpectral.lean) · 79 public theorems · 11 definitions · 936 lines

Periodic pseudospectral differentiation operators on `ZMod N` uniformly for `N : ℕ` with `[NeZero N]`, built on `ZMod.dft`, `ZMod.stdAddChar`, and the cyclic Parseval–Plancherel theory in `PaperLib.Analysis.Fourier.CyclicPlancherel`:

1. **Centered Fourier wavenumbers (`Matrix.fourierSignedFreq1`, `Matrix.fourierSignedFreq2`)**: parity laws, `≤ N / 2` bounds, and exact integer-mode recovery.
2. **Physical-space Fourier multiplier matrices (`Matrix.fourierMultiplierMatrix`, `Matrix.realFourierMultiplierMatrix`)**: exact `ZMod.dft` diagonalization, multiplicative law, transpose/adjoint laws, conjugate-symmetry reality, and Plancherel `ℓ²` operator-norm bounds.
3. **Canonical spectral differentiation matrices (`Matrix.fourierDiffMatrix1`, `Matrix.fourierDiffMatrix2`)**: real DFT diagonalization, skew-symmetry of $D_x$, symmetry, negative semidefiniteness, Plancherel energy, and constant kernel of $D_{xx}$, odd-$N$ squaring $D_x^2 = D_{xx}$, and exact differentiation of `Matrix.gridCos` and `Matrix.gridSin`.
4. **Euclidean operators, dissipativity, spectral norms, and witnesses**: `Matrix.fourierDiffCLM1`, `Matrix.fourierDiffCLM2`, dissipativity, Plancherel norm bounds (`≤ N / 2`, `≤ (N / 2)^2`), exact even-`N` Nyquist attainment via `Matrix.nyquistVec`, and concrete `N = 2, 3, 4` witnesses.

**Main declarations**

- `Matrix.fourierSignedFreq1`, `Matrix.fourierSignedFreq1_neg`, `Matrix.abs_fourierSignedFreq1_le`, `Matrix.fourierSignedFreq1_intCast`, `Matrix.fourierSignedFreq2`, `Matrix.sq_fourierSignedFreq2_neg`, `Matrix.abs_fourierSignedFreq2_le`, `Matrix.sq_fourierSignedFreq2_intCast`, `Matrix.fourierMultiplierMatrix`, `Matrix.dft_fourierMultiplierMatrix_mulVec`, `Matrix.fourierMultiplierMatrix_mul`, `Matrix.fourierMultiplierMatrix_im_eq_zero`, `Matrix.realFourierMultiplierMatrix`, `Matrix.realFourierMultiplierMatrix_map_ofReal`, `Matrix.dft_realFourierMultiplierMatrix_mulVec`, `Matrix.norm_toEuclideanCLM_realFourierMultiplierMatrix_le`.
- `Matrix.fourierDiffMatrix1`, `Matrix.fourierDiffMatrix2`, `Matrix.dft_fourierDiffMatrix1_mulVec`, `Matrix.dft_fourierDiffMatrix2_mulVec`, `Matrix.transpose_fourierDiffMatrix1`, `Matrix.dotProduct_fourierDiffMatrix1_mulVec`, `Matrix.isSymm_fourierDiffMatrix2`, `Matrix.dotProduct_fourierDiffMatrix2_mulVec_eq_sum_dft`, `Matrix.dotProduct_fourierDiffMatrix2_mulVec_nonpos`, `Matrix.posSemidef_neg_fourierDiffMatrix2`, `Matrix.fourierDiffMatrix2_mulVec_eq_zero_iff`, `Matrix.gridCos`, `Matrix.gridSin`, `Matrix.fourierDiffMatrix1_mulVec_gridSin`, `Matrix.fourierDiffMatrix1_mulVec_gridCos`, `Matrix.fourierDiffMatrix2_mulVec_gridCos`, `Matrix.fourierDiffMatrix2_mulVec_gridSin`.
- `Matrix.fourierDiffCLM1`, `Matrix.fourierDiffCLM2`, `Matrix.inner_neg_fourierDiffCLM1_self`, `Matrix.inner_fourierDiffCLM2_self_nonpos`, `Matrix.norm_fourierDiffCLM1_le`, `Matrix.norm_fourierDiffCLM2_le`, `Matrix.nyquistVec`, `Matrix.fourierDiffMatrix2_mulVec_nyquistVec`, `Matrix.le_norm_fourierDiffCLM2_of_even`, `Matrix.norm_fourierDiffCLM2_of_even`, `Matrix.fourierSpectral_two_witness`, `Matrix.fourierSpectral_three_witness`, `Matrix.fourierSpectral_four_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves DFT diagonalization, skew-adjointness of D1, negative semidefiniteness of D2, exact differentiation of grid cosines/sines, odd-N D1^2 = D2 identity, Plancherel L2 operator-norm bounds, and exact even-N Nyquist norm attainment. (14 declarations; Trefethen 2000)

**Sources**: [Trefethen 2000](https://doi.org/10.1137/1.9780898719598), *Spectral Methods in MATLAB*; [Fornberg 1996](https://doi.org/10.1017/cbo9780511626357), *A Practical Guide to Pseudospectral Methods*


### The Fréchet Difference Operator

`PaperLib.NumericalAnalysis.FiniteDifference.FrechetDifference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/FrechetDifference.lean) · 24 public theorems · 1 definitions · 660 lines

This module develops the general algebraic and topological theory of the multivariate Fréchet-type difference operator `frechetDiff` on functions `f : V → W` from an additive commutative monoid `V` into an additive commutative group `W`: $$ E_n f(x_0, \dots, x_n) = \sum_{\emptyset \ne I \subseteq \{0, \dots, n\}} (-1)^{|I| + 1 + n}\, f\!\left(\sum_{i \in I} x_i\right). $$

**Main declarations**

- `FiniteDifference.frechetDiff`, `FiniteDifference.frechetDiff_def`, `FiniteDifference.frechetDiff_eq_sum_zpow`: definition of the Fréchet difference operator `E_n` and its real-scalar integer-power form.
- `FiniteDifference.frechetDiff_zero`, `FiniteDifference.frechetDiff_one`, `FiniteDifference.frechetDiff_two`: explicit evaluations at orders `0`, `1`, and `2`.
- `FiniteDifference.frechetDiff_zero_fun`, `FiniteDifference.frechetDiff_zero_pi`, `FiniteDifference.frechetDiff_add`, `FiniteDifference.frechetDiff_sub`, `FiniteDifference.frechetDiff_neg`, `FiniteDifference.frechetDiff_smul`, `FiniteDifference.frechetDiff_zsmul`, `FiniteDifference.frechetDiff_sum`, `FiniteDifference.frechetDiff_const`: linearity in `f` and evaluation on constant functions.
- `FiniteDifference.frechetDiff_comp_smul`, `FiniteDifference.frechetDiff_comp_addMonoidHom`: compatibility with scalar scaling and additive monoid homomorphisms on the domain.
- `FiniteDifference.frechetDiff_comp_equiv`: full permutation symmetry in the `n + 1` arguments.
- `FiniteDifference.frechetDiff_succ`: unconditional step recursion reducing order `n + 1` to order `n` via the increment difference `y ↦ f (y + x_{n+1}) - f y - f (x_{n+1})`.
- `FiniteDifference.frechetDiff_eq_zero_of_exists_eq_zero`: vanishing when `f 0 = 0` and at least one coordinate is `0`.
- `FiniteDifference.frechetDiff_pow_eq_zero`, `FiniteDifference.frechetDiff_polynomial_eval_eq_zero`: vanishing on monomials `t ↦ t ^ d` (`1 ≤ d ≤ n`) and polynomials of degree `≤ n` with zero constant term over any commutative ring.
- `FiniteDifference.frechetDiff_repeat_snoc`, `FiniteDifference.frechetDiff_cons_repeat`: binomial expansions on `(u, …, u, v)` and `(v, u, …, u)`.
- `FiniteDifference.tendsto_frechetDiff`: preservation of pointwise limits along a filter.
- `FiniteDifference.frechetDiff_one_sq_real`, `FiniteDifference.frechetDiff_one_sq_real_ne_zero`, `FiniteDifference.frechetDiff_one_const_real_zero_coord`, `FiniteDifference.frechetDiff_one_const_real_zero_coord_ne_zero`: explicit evaluations over `ℝ` illustrating sharpness of the degree bound and the `f 0 = 0` hypothesis.

**Literature-linked results**

- *theorem, exact match* — Proves the alternating-sum representation, additivity, step recurrence, repeated-argument reduction, and topological continuity of the Frechet difference operator. (8 declarations; Mazur & Orlicz 1934)

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Mazur & Orlicz 1934](https://doi.org/10.4064/sm-5-1-50-68), *Grundlegende Eigenschaften der polynomischen Operationen. Erste Mitteilung*


### Generalized Finite-Difference Stencils and Point-Based Taylor Reconstruction

`PaperLib.NumericalAnalysis.FiniteDifference.GeneralizedStencil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/GeneralizedStencil.lean) · 117 public theorems · 21 definitions · 1,451 lines

Linear-algebraic, variational, and approximation-theoretic foundations of first-order Generalized Finite-Difference (GFD) stencils and local point-based Taylor trial spaces on arbitrary finite support clouds in `EuclideanSpace ℝ (Fin d)`.

**Main declarations**

- `NumericalAnalysis.gfdDispMatrix`, `NumericalAnalysis.gfdNegOnesCol`, `NumericalAnalysis.gfdDiffMatrix`, `NumericalAnalysis.gfdDiffMatrix_eq_fromCols_negOnes_one`, `NumericalAnalysis.gfdWeightedObjective`, `NumericalAnalysis.gfdObjective`.
- `NumericalAnalysis.gfdGramMatrix`, `NumericalAnalysis.gfdUnweightedGram`, `NumericalAnalysis.gfdWeightedGradMatrix`, `NumericalAnalysis.gfdGradMatrix`, `NumericalAnalysis.gfdWeightedGradMatrix_const`, `NumericalAnalysis.isSymm_gfdGramMatrix`, `NumericalAnalysis.posSemidef_gfdGramMatrix`, `NumericalAnalysis.posDef_gfdGramMatrix_iff_injective`, `NumericalAnalysis.posDef_gfdGramMatrix_iff_span_eq_top`, `NumericalAnalysis.isUnit_gfdGramMatrix_of_posDef`, `NumericalAnalysis.gfdWeightedObjective_eq_min_add_quad`, `NumericalAnalysis.isLeast_gfdWeightedObjective`, `NumericalAnalysis.gfdWeightedObjective_eq_min_iff`.
- `NumericalAnalysis.gfdWeightedShapeRow`, `NumericalAnalysis.gfdShapeRow`, `NumericalAnalysis.gfdWeightedTrialEval`, `NumericalAnalysis.gfdTrialEval`, `NumericalAnalysis.gfdTrialEval_eq_dotProduct_shapeRow`, `NumericalAnalysis.gfdShapeRow_self`, `NumericalAnalysis.gfdTrialEval_self`, `NumericalAnalysis.gfdWeightedGradMatrix_mulVec_const`, `NumericalAnalysis.gfdGradMatrix_mulVec_const`, `NumericalAnalysis.sum_gfdShapeRow`, `NumericalAnalysis.gfdTrialEval_const`, `NumericalAnalysis.gfdWeightedGradMatrix_mulVec_affine`, `NumericalAnalysis.gfdGradMatrix_mulVec_affine`, `NumericalAnalysis.gfdTrialEval_affine`, `NumericalAnalysis.hasFDerivAt_gfdTrialEval`, `NumericalAnalysis.fderiv_gfdTrialEval`, `NumericalAnalysis.norm_gfdWeightedGrad_sub_le_of_taylor_remainder`, `NumericalAnalysis.norm_gfdGrad_sub_le_of_taylor_remainder`, `NumericalAnalysis.norm_gfdGrad_sub_le_mul_radius`.
- `NumericalAnalysis.gfdPointStiffnessTensor`, `NumericalAnalysis.gfdPointStiffnessScalar`, `NumericalAnalysis.dotProduct_gfdPointStiffnessTensor_mulVec`, `NumericalAnalysis.gfdPointStiffnessTensor_const_integrable_and_eq`, `NumericalAnalysis.gfdPointStiffnessTensor_const`, `NumericalAnalysis.gfdPointStiffnessTensor_scalar`, `NumericalAnalysis.isSymm_gfdPointStiffnessScalar`, `NumericalAnalysis.posSemidef_gfdPointStiffnessScalar`, `NumericalAnalysis.dotProduct_gfdPointStiffnessScalar_mulVec`, `NumericalAnalysis.gfdPointStiffnessScalar_mulVec_const`.
- `NumericalAnalysis.posDef_gfdUnweightedGram_witness1D`, `NumericalAnalysis.gfdGradMatrix_witness1D`, `NumericalAnalysis.posDef_gfdUnweightedGram_witness2D`, `NumericalAnalysis.gfdGradMatrix_witness2D`, `NumericalAnalysis.det_gfdUnweightedGram_collinear2D`, `NumericalAnalysis.gfdObjective_collinear2D_nonunique`, `NumericalAnalysis.gfdGradMatrix_collinear2D_not_recover_orth`, `NumericalAnalysis.not_exists_linear_recover_collinear2D`.

**Literature-linked results**

- *theorem, exact match* — Proves Gram-matrix positive definiteness iff full-rank support cloud, quadratic optimality of the GFD normal equations, partition of unity, exact affine reproduction, Taylor remainder error bounds, stiffness symmetry/PSD, and collinear failure witnesses. (11 declarations; Benito, Ureña & Gavete 2007)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Liszka & Orkisz 1980](https://doi.org/10.1016/0045-7949(80)90149-2), *The finite difference method at arbitrary irregular grids and its application in applied mechanics*; [Benito, Ureña & Gavete 2007](https://doi.org/10.1016/j.cam.2006.10.090), *Solving parabolic and hyperbolic equations by the generalized finite difference method*


### Geometrically Stretched One-Dimensional Grids and Stretching Ratio Existence

`PaperLib.NumericalAnalysis.FiniteDifference.GeometricGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/GeometricGrid.lean) · 36 public theorems · 5 definitions · 352 lines

This module develops the exact algebra and geometry of geometrically stretched one-dimensional finite-difference and finite-volume grids:

1. **Grid geometry and self-similarity**: cell widths `geomGridSpacing`, geometric ratio sums `geomRatioSum`, cumulative grid lengths `geomGridLength`, primary nodes `geomGridNode`, midpoint-staggered nodes `geomStaggeredNode`, strict monotonicity, self-similarity under index translation, the nonuniform midpoint offset identity showing that staggered-node midpoints do not coincide with primary nodes whenever `r ≠ 1`, and Mulder's ceiling cell-count formula.
2. **Exact stretching ratio**: strict monotonicity of `geomRatioSum` on `[0, ∞)` for `2 ≤ n`, the necessary domain bound `n * dx < L` for `1 < r`, and existence and uniqueness of the exact stretching ratio `r* > 1` satisfying `geomGridLength dx r* n = L`.

**Main declarations**

- `NumericalAnalysis.geomGridSpacing`, `NumericalAnalysis.geomRatioSum`, `NumericalAnalysis.geomGridLength`, `NumericalAnalysis.geomGridNode`, `NumericalAnalysis.geomStaggeredNode`: geometric grid spacings, ratio sums, cumulative lengths, primary nodes, and midpoint-staggered nodes.
- `NumericalAnalysis.geomGridLength_eq_div`, `NumericalAnalysis.geomGridNode_sub_self`, `NumericalAnalysis.geomGridNode_strictMono`, `NumericalAnalysis.geomGridNode_add_sub`, `NumericalAnalysis.geomStaggeredNode_add_sub`, `NumericalAnalysis.geomStaggeredNode_eq`, `NumericalAnalysis.geomStaggeredNode_succ_sub`, `NumericalAnalysis.midpoint_geomStaggered_sub_geomGridNode`, `NumericalAnalysis.midpoint_geomStaggered_ne_geomGridNode`, `NumericalAnalysis.geomGridLength_ceil_mulder`: closed-form length, strict monotonicity, self-similarity, staggered-midpoint inconsistency, and Mulder's ceiling cell-count bounds.
- `NumericalAnalysis.strictMonoOn_geomRatioSum`, `NumericalAnalysis.lt_of_geomGridLength_eq`, `NumericalAnalysis.existsUnique_geomStretchRatio`: existence and uniqueness of the stretching ratio `r* > 1`.

**Literature-linked results**

- *theorem, exact match* — Proves strict monotonicity, closed-form geometric length formulas, midpoint-staggered offset inconsistency for r != 1, ceiling cell-count bounds, and existence-uniqueness of the exact stretching ratio r* > 1. (7 declarations; Vinokur 1983)

**Sources**: [Roos, Stynes & Tobiska 2008](https://doi.org/10.1007/978-3-540-34467-4), *Robust Numerical Methods for Singularly Perturbed Differential Equations*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Vinokur 1983](https://doi.org/10.1016/0021-9991(83)90065-7), *On one-dimensional stretching functions for finite-difference calculations*


### Fixed-Point Iteration and Global Convergence for Geometric Grid Stretching

`PaperLib.NumericalAnalysis.FiniteDifference.GeometricGridIteration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/GeometricGridIteration.lean) · 20 public theorems · 2 definitions · 505 lines

This module develops the nonlinear fixed-point iteration analysis for determining the exact stretching ratio `r* > 1` of a geometrically stretched one-dimensional grid of total length `L` partitioned into `n` cells with initial cell width `dx`. All results are proved under standard Lean axioms.

**Main definitions**

- `NumericalAnalysis.geomStretchMap`: fixed-point map `r ↦ ((L / dx) * (r - 1) + 1) ^ ((n : ℝ)⁻¹)`.
- `NumericalAnalysis.geomStretchDeriv`: closed-form derivative `r ↦ (L / (n * dx)) * ((L / dx) * (r - 1) + 1) ^ ((n : ℝ)⁻¹ - 1)`.

**Main results**

- `NumericalAnalysis.geomStretchMap_eq_self_iff`: fixed points `r > 1` coincide with solutions of `geomGridLength dx r n = L`.
- `NumericalAnalysis.hasDerivAt_geomStretchMap`, `NumericalAnalysis.strictMonoOn_geomStretchMap`, `NumericalAnalysis.strictAntiOn_geomStretchDeriv`: differentiability, strict monotonicity of the map, and strict antitonicity of its derivative on `[1, ∞)`.
- `NumericalAnalysis.geomStretchDeriv_fixedPoint`, `NumericalAnalysis.geomStretchDeriv_fixedPoint_lt_one`, `NumericalAnalysis.one_lt_geomStretchDeriv_one`: contraction `0 < g'(r*) < 1` at `r*` versus expansion `1 < g'(1)` at `r = 1`.
- `NumericalAnalysis.lt_geomStretchMap_of_lt`, `NumericalAnalysis.geomStretchMap_lt_of_gt`, `NumericalAnalysis.tendsto_iterate_geomStretchMap`: monotone trapping on `(1, r*)` and `(r*, ∞)` and global convergence from every initial guess `r₀ > 1`.
- `NumericalAnalysis.abs_geomStretchMap_sub_le_of_ge`, `NumericalAnalysis.abs_iterate_geomStretchMap_sub_le_of_ge`: quantitative geometric contraction rate on `[r*, ∞)`.

**Literature-linked results**

- *theorem, close match* — Proves exact derivative formula, strict monotonicity of the map, contraction property 0 &lt; g'(r*) &lt; 1 at r* vs repulsion g'(1) > 1, monotone trapping, and global convergence of fixed-point iterates. (7 declarations; Stoer & Bulirsch 2002)

**Sources**: [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Süli & Mayers 2003](https://doi.org/10.1017/cbo9780511801181), *An Introduction to Numerical Analysis*; [Vinokur 1983](https://doi.org/10.1016/0021-9991(83)90065-7), *On one-dimensional stretching functions for finite-difference calculations*


### Multi-Dimensional Cartesian Finite-Difference Operators, Conservation Fluxes, and Upwind Schemes

`PaperLib.NumericalAnalysis.FiniteDifference.GridFlux` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/GridFlux.lean) · 80 public theorems · 10 definitions · 1,453 lines

Reusable multi-dimensional Cartesian finite-difference operators on `EuclideanSpace ℝ (Fin d)`, quantitative second-order central-difference consistency and Neumann-series matrix-inverse perturbation bounds, Lax–Friedrichs conservation-law schemes, and first-order upwind advection with SSP-RK3 (TVDRK3) convex-invariant stability.

**Main declarations**

- `NumericalAnalysis.gridShift`, `NumericalAnalysis.gridPoint`, `NumericalAnalysis.centralDiffGrad`, `NumericalAnalysis.centralDiffHessian`, `NumericalAnalysis.centralDiffHessian_isSymm`, `NumericalAnalysis.centralDiffGrad_affine`, `NumericalAnalysis.centralDiffGrad_quadratic`, `NumericalAnalysis.centralDiffHessian_affine`, `NumericalAnalysis.centralDiffHessian_quadratic`.
- `NumericalAnalysis.abs_centralDiffGrad_sub_gradient_le`, `NumericalAnalysis.norm_centralDiffGrad_sub_gradient_le`, `NumericalAnalysis.norm_centralDiffHessian_sub_le`, `NumericalAnalysis.linfty_opNorm_le_of_entry_le`, `NumericalAnalysis.matrix_isUnit_and_inv_sub_inv_le`.
- `NumericalAnalysis.laxFriedrichsNumFlux`, `NumericalAnalysis.laxFriedrichsDivOp`, `NumericalAnalysis.laxFriedrichsEulerStep`, `NumericalAnalysis.laxFriedrichsNumFlux_diag`, `NumericalAnalysis.sum_laxFriedrichsFluxDiff_range`, `NumericalAnalysis.sum_laxFriedrichsDivOp_eq_boundary_flux`, `NumericalAnalysis.sum_laxFriedrichsDivOp_eq_zero_of_periodic`, `NumericalAnalysis.sum_laxFriedrichsEulerStep_eq_sum`, `NumericalAnalysis.laxFriedrichsEulerStep_mono`, `NumericalAnalysis.laxFriedrichsEulerStep_mem_Icc_of_div_zero`, `NumericalAnalysis.laxFriedrichsEulerStep_mem_Icc`.
- `NumericalAnalysis.upwindDeriv1D`, `NumericalAnalysis.upwindAdvectionOp`, `NumericalAnalysis.upwindAdvectionStep`, `NumericalAnalysis.upwindAdvectionStep_eq_convex_comb`, `NumericalAnalysis.upwindAdvectionStep_mono`, `NumericalAnalysis.upwindAdvectionStep_mem_Icc`, `NumericalAnalysis.abs_upwindAdvectionOp_sub_inner_gradient_le`, `NumericalAnalysis.shuOsherRK3_preserves_convex`, `NumericalAnalysis.shuOsherRK3_upwindAdvection_const`, `NumericalAnalysis.shuOsherRK3_upwindAdvection_mem_Icc`, `NumericalAnalysis.shuOsherRK3_laxFriedrichs_mem_Icc`.
- `NumericalAnalysis.upwindAdvectionStep_1D_cfl_one_mem_Icc`, `NumericalAnalysis.upwindAdvectionStep_1D_cfl_two_not_mem_Icc`, `NumericalAnalysis.upwindAdvectionStep_2D_cfl_one_mem_Icc`, `NumericalAnalysis.upwindAdvectionStep_2D_cfl_two_not_mem_Icc`.

**Literature-linked results**

- *theorem, exact match* — Proves second-order central gradient/Hessian consistency, Neumann-series matrix inverse perturbation bounds, discrete conservation, and CFL monotonicity/convex-combination bounds for Lax-Friedrichs and upwind advection. (10 declarations; Courant, Isaacson & Rees 1952)
- *theorem, exact match* — Proves convex-set and maximum-principle preservation of the Shu-Osher SSP-RK3 time integrator coupled with upwind advection and Lax-Friedrichs fluxes. (3 declarations; Gottlieb, Shu & Tadmor 2001)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Lax 1954](https://doi.org/10.1002/cpa.3160070112), *Weak solutions of nonlinear hyperbolic equations and their numerical computation*; [Courant, Isaacson & Rees 1952](https://doi.org/10.1002/cpa.3160050303), *On the solution of nonlinear hyperbolic differential equations by finite differences*; [Gottlieb, Shu & Tadmor 2001](https://doi.org/10.1137/s003614450036757x), *Strong Stability-Preserving High-Order Time Discretization Methods*


### Unbalanced Two-Set Hermite Polynomial Interpolation and Integer Stencil Derivatives

`PaperLib.NumericalAnalysis.FiniteDifference.HermiteInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/HermiteInterpolation.lean) · 27 public theorems · 4 definitions · 1,273 lines

This module develops unbalanced (two-set) univariate Hermite polynomial interpolation over `ℝ` together with explicit closed-form second-derivative formulas at the origin on integer grid stencils:

1. **Unbalanced two-set Hermite interpolation**: given an injective node map `x : ι → ℝ` and nested finite index sets `S₂ ⊆ S₁`, uniqueness `eq_of_unbalancedHermite_eval_eq` for polynomials of degree strictly less than `S₁.card + S₂.card`, fundamental value polynomials `unbalancedHermiteFirst`, fundamental derivative polynomials `unbalancedHermiteSecond`, degree bounds, all Kronecker-delta conditions for nodal values on `S₁` and nodal first derivatives on `S₂`, the polynomial reproduction identity `unbalancedHermite_interp_eq`, the partition of unity `sum_unbalancedHermiteFirst_eq_one`, and the bridge `hermiteInterpolant_eq_sum_unbalancedHermite` to `PaperLib.Polynomial.hermiteInterpolant`.
2. **Grid stencil binomial ratios, harmonic differences, and second derivatives at zero**: `stencilBinomRatio`, `stencilHarmonicDiff`, and exact closed-form evaluations of `(unbalancedHermiteSecond Int.cast S₁ S₂ k).derivative.derivative.eval 0` and `(unbalancedHermiteFirst Int.cast S₁ S₂ k).derivative.derivative.eval 0` on nested integer intervals `S₁ = Finset.Icc (-(l : ℤ)) r` and `S₂ = Finset.Icc (-(l' : ℤ)) r'` (`l' ≤ l`, `r' ≤ r`).

**Main declarations**

- `NumericalAnalysis.eq_of_unbalancedHermite_eval_eq`, `NumericalAnalysis.unbalancedHermiteFirst`, `NumericalAnalysis.unbalancedHermiteSecond`, `NumericalAnalysis.natDegree_unbalancedHermiteFirst_lt`, `NumericalAnalysis.natDegree_unbalancedHermiteSecond_lt`, `NumericalAnalysis.unbalancedHermite_interp_eq`, `NumericalAnalysis.sum_unbalancedHermiteFirst_eq_one`, `NumericalAnalysis.hermiteInterpolant_eq_sum_unbalancedHermite`.
- `NumericalAnalysis.stencilBinomRatio`, `NumericalAnalysis.stencilHarmonicDiff`, `NumericalAnalysis.secondDeriv_eval_zero_unbalancedHermiteSecond_zero`, `NumericalAnalysis.secondDeriv_eval_zero_unbalancedHermiteSecond_ne`, `NumericalAnalysis.secondDeriv_eval_zero_unbalancedHermiteFirst_ne`, `NumericalAnalysis.secondDeriv_eval_zero_unbalancedHermiteFirst_neg_left`, `NumericalAnalysis.secondDeriv_eval_zero_unbalancedHermiteFirst_right`.

**Literature-linked results**

- *theorem, exact match* — Proves uniqueness, degree bounds, cardinal value/derivative interpolation properties, partition of unity, and closed-form origin second-derivative weights on integer stencils. (9 declarations; Zeng 2018)

**Sources**: [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Quarteroni, Sacco & Saleri 2006](https://doi.org/10.1007/b98885), *Numerical Mathematics*; [Zeng 2018](https://doi.org/10.1007/s10444-018-9647-z), *Linear hybrid-variable methods for advection equations*


### Fifth-Order Hamilton–Jacobi Cell-Average WENO Reconstruction and Lax–Friedrichs Hamiltonians

`PaperLib.NumericalAnalysis.FiniteDifference.HjWeno.CellAverage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/HjWeno/CellAverage.lean) · 84 public theorems · 12 definitions · 1,062 lines

Reusable finite-difference infrastructure for fifth-order Hamilton–Jacobi weighted essentially non-oscillatory (HJ-WENO5) cell-average derivative reconstruction and Lax–Friedrichs numerical Hamiltonians on canonical real, integer-grid, and polynomial carriers, building on the shared WENO weights (`wenoRawWeight`, `wenoWeights`, `wenoRecon`) and optimal linear weights (`hjWeno5LinearWeights`) from `PaperLib.NumericalAnalysis.FiniteDifference.HjWeno.{Weights,Weno5}`:

1. **1D uniform grid & divided differences**: `uniformGridPoint`, `fwdDiff`, `bwdDiff`, shift reciprocity, constant annihilation, affine exactness, and polynomial-derivative cell averages.
2. **Cell-average polynomial reconstruction (`Polynomial ℝ`)**: uniqueness from uniform cell averages (`eq_of_natDegree_le_of_cellAvg_eq`), quartic (`hjWeno5PolyLeft`, `hjWeno5PolyRight`) and quadratic substencil (`hjWeno5SubPolyLeft`, `hjWeno5SubPolyRight`) reconstructions, nodal evaluations, monomial coefficients (`coeff 1`, `coeff 2`), shifted derivatives, and symmetry.
3. **Ideal weights, polynomial exactness & nonlinear weight perturbation bounds**: `hjWeno5LinearWeightsRight`, cubic/quintic derivative exactness with sextic sharpness, positivity/partition-of-unity of `wenoWeights` under `0 < ε + β k` (covering `ε = 0` with strictly positive smoothness indicators), and quantitative perturbation bound `abs_wenoWeights_sub_linear_le`.
4. **Lax–Friedrichs numerical Hamiltonians (1D & 2D)**: `hjLaxFriedrichsHamiltonian` and `hjLaxFriedrichsHamiltonian2D`, consistency, directional monotonicity, and Lipschitz bounds.

**Main declarations**

- `NumericalAnalysis.uniformGridPoint`, `fwdDiff`, `bwdDiff`, `bwdDiff_eq_fwdDiff_sub_one`, `fwdDiff_const`, `bwdDiff_const`, `fwdDiff_affine`, `bwdDiff_affine`, `cellAvg_derivative_eq_fwdDiff`.
- `NumericalAnalysis.eq_of_natDegree_le_of_cellAvg_eq`, `hjWeno5PolyLeft`, `hjWeno5PolyRight`, `hjWeno5SubPolyLeft`, `hjWeno5SubPolyRight`, `hjWeno5PolyLeft_natDegree_le`, `hjWeno5PolyLeft_cellAvg`, `hjWeno5PolyLeft_unique`, `hjWeno5PolyLeft_eval`, `hjWeno5PolyRight_natDegree_le`, `hjWeno5PolyRight_cellAvg`, `hjWeno5PolyRight_unique`, `hjWeno5PolyRight_eval`, `hjWeno5SubPolyLeft_natDegree_le`, `hjWeno5SubPolyLeft_cellAvg`, `hjWeno5SubPolyLeft_unique`, `hjWeno5SubPolyRight_natDegree_le`, `hjWeno5SubPolyRight_cellAvg`, `hjWeno5SubPolyRight_unique`, `hjWeno5SubPolyLeft_eq_quadratic`, `hjWeno5SubPolyLeft_coeff_one_zero`, `hjWeno5SubPolyLeft_coeff_one_one`, `hjWeno5SubPolyLeft_coeff_one_two`, `hjWeno5SubPolyLeft_coeff_two_zero`, `hjWeno5SubPolyLeft_coeff_two_one`, `hjWeno5SubPolyLeft_coeff_two_two`, `hjWeno5SubPolyLeft_deriv_shift`, `hjWeno5PolyRight_eval_mirror`, `hjWeno5SubPolyRight_eval_mirror`.
- `NumericalAnalysis.hjWeno5LinearWeightsRight`, `hjWeno5LinearWeightsRight_pos`, `sum_hjWeno5LinearWeightsRight_eq_one`, `sum_hjWeno5LinearWeights_mul_subPolyLeft_eval`, `sum_hjWeno5LinearWeightsRight_mul_subPolyRight_eval`, `hjWeno5SubPolyLeft_eval_poly_exact`, `hjWeno5PolyLeft_eval_poly_exact`, `hjWeno5SubPolyRight_eval_poly_exact`, `hjWeno5PolyRight_eval_poly_exact`, `sum_wenoRawWeight_pos_of_add_pos`, `wenoWeights_pos_of_add_pos`, `sum_wenoWeights_eq_one_of_add_pos`, `wenoWeights_lt_one_of_add_pos`, `abs_wenoWeights_sub_linear_le`, `wenoWeights_rough_stencil_lt`.
- `NumericalAnalysis.hjLaxFriedrichsHamiltonian`, `hjLaxFriedrichsHamiltonian_consistent`, `hjLaxFriedrichsHamiltonian_antitone_pos`, `hjLaxFriedrichsHamiltonian_monotone_neg`, `abs_hjLaxFriedrichsHamiltonian_sub_le`, `hjLaxFriedrichsHamiltonian2D`, `hjLaxFriedrichsHamiltonian2D_consistent`, `hjLaxFriedrichsHamiltonian2D_antitone_uxPos`, `hjLaxFriedrichsHamiltonian2D_monotone_uxNeg`, `hjLaxFriedrichsHamiltonian2D_antitone_uyPos`, `hjLaxFriedrichsHamiltonian2D_monotone_uyNeg`, `abs_hjLaxFriedrichsHamiltonian2D_sub_le`.

**Literature-linked results**

- *theorem, exact match* — Proves cell-average uniqueness, fifth-order polynomial exactness, convex-combination recovery from third-order substencils, nonlinear weight stability, and consistency/monotonicity/Lipschitz bounds of 1D and 2D Lax-Friedrichs Hamiltonians. (11 declarations; Jiang & Peng 2000)

**Sources**: [Sethian 1999](https://openalex.org/W2998023265), *Level Set Methods and Fast Marching Methods*; [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Osher & Shu 1991](https://doi.org/10.1137/0728049), *High-Order Essentially Nonoscillatory Schemes for Hamilton–Jacobi Equations*; [Jiang & Peng 2000](https://doi.org/10.1137/s106482759732455x), *Weighted ENO Schemes for Hamilton--Jacobi Equations*


### Arbitrary-Order WENO Weights, Derivative Stencils, and Balsara–Shu Indicators

`PaperLib.NumericalAnalysis.FiniteDifference.HjWeno.Weights` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/HjWeno/Weights.lean) · 34 public theorems · 6 definitions · 586 lines

Reusable foundation module for arbitrary-order Hamilton–Jacobi WENO derivative reconstructions directly on `ℝ`, `Fin r → ℝ`, and `Polynomial ℝ`:

1. **General `r`-stencil WENO weights and convex blending**: `wenoRawWeight`, `wenoWeights`, `wenoRecon`, positivity (`wenoRawWeight_pos`, `sum_wenoRawWeight_pos`, `wenoWeights_pos`, `wenoWeights_nonneg`), partition of unity and strict `(0, 1)` bounds (`sum_wenoWeights_eq_one`, `wenoWeights_lt_one`, `wenoWeights_mem_Ioo`), recovery of linear weights (`wenoWeights_eq_of_beta_eq`, `wenoWeights_eq_of_beta_zero`, `wenoRecon_eq_linear_of_beta_zero`), and convex-combination properties (`wenoRecon_const`, `wenoRecon_add_const`, `le_wenoRecon_of_forall_le`, `wenoRecon_le_of_forall_le`).
2. **General `Fin M`-node finite-difference derivative stencil engine**: `fdStencilOp`, `HasDerivOrder`, exactness on polynomials of degree at most `p` (`fdStencilOp_polynomial_exact`), and arbitrary-order $\mathcal{O}(h^p)$ consistency for `ContDiff ℝ (p + 1)` functions (`fdStencilOp_sub_deriv_isBigO`).
3. **Balsara–Shu $L^2$-integral smoothness indicator engine**: `balsaraShuBeta`, unconditional nonnegativity (`balsaraShuBeta_nonneg`), Gram-matrix expansion (`balsaraShuBeta_eq_sum_gram`), exact vanishing characterization (`balsaraShuBeta_eq_zero_iff`), and exact closed-form evaluation of polynomial $L^2(-1, 0)$ inner products (`integral_polynomial_eval_mul_eval`).
4. **Concrete `r = 2` non-vacuity witnesses**: explicit WENO3 Balsara–Shu indicator recovery, discontinuity weight concentration, and third-order optimal derivative stencil verification.

**Main declarations**

- `NumericalAnalysis.wenoRawWeight`, `NumericalAnalysis.wenoWeights`, `NumericalAnalysis.wenoRecon`, `NumericalAnalysis.wenoRawWeight_pos`, `NumericalAnalysis.sum_wenoRawWeight_pos`, `NumericalAnalysis.wenoWeights_pos`, `NumericalAnalysis.wenoWeights_nonneg`, `NumericalAnalysis.sum_wenoWeights_eq_one`, `NumericalAnalysis.wenoWeights_lt_one`, `NumericalAnalysis.wenoWeights_mem_Ioo`, `NumericalAnalysis.wenoWeights_eq_of_beta_eq`, `NumericalAnalysis.wenoWeights_eq_of_beta_zero`, `NumericalAnalysis.wenoRecon_eq_linear_of_beta_zero`, `NumericalAnalysis.wenoRecon_const`, `NumericalAnalysis.wenoRecon_add_const`, `NumericalAnalysis.le_wenoRecon_of_forall_le`, `NumericalAnalysis.wenoRecon_le_of_forall_le`.
- `NumericalAnalysis.fdStencilOp`, `NumericalAnalysis.fdStencilOp_const`, `NumericalAnalysis.HasDerivOrder`, `NumericalAnalysis.fdStencilOp_polynomial_exact`, `NumericalAnalysis.fdStencilOp_sub_deriv_isBigO`.
- `NumericalAnalysis.balsaraShuBeta`, `NumericalAnalysis.balsaraShuBeta_nonneg`, `NumericalAnalysis.balsaraShuBeta_eq_sum_gram`, `NumericalAnalysis.balsaraShuBeta_eq_zero_iff`, `NumericalAnalysis.integral_polynomial_eval_mul_eval`.
- `NumericalAnalysis.r2_weno3_nonvacuity_witness`, `NumericalAnalysis.r2_hjWeno3_optimal_stencil_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves strict positivity, partition of unity, convex hull bounds for WENO reconstructions, polynomial exactness and O(h^p) Taylor consistency of derivative stencils, and nonnegativity/Gram-matrix factorization of Balsara-Shu smoothness indicators. (9 declarations; Balsara & Shu 2000)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Jiang & Shu 1996](https://doi.org/10.1006/jcph.1996.0130), *Efficient Implementation of Weighted ENO Schemes*; [Balsara & Shu 2000](https://doi.org/10.1006/jcph.2000.6443), *Monotonicity Preserving Weighted Essentially Non-oscillatory Schemes with Increasingly High Order of Accuracy*


### Fifth-Order Hamilton–Jacobi WENO5 Derivative Reconstruction

`PaperLib.NumericalAnalysis.FiniteDifference.HjWeno.Weno5` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/HjWeno/Weno5.lean) · 78 public theorems · 23 definitions · 721 lines

Fifth-order HJ-WENO5 derivative reconstruction on `ℝ`, `Fin 5 → ℝ`, and `EuclideanSpace ℝ (Fin d)` via `wenoWeights`, `wenoRecon`, `fdStencilOp`, and `balsaraShuBeta`:

1. **Substencils, weights, indicators**: `hjWeno5LinearWeights`, `hjWeno5Substencil`, `hjWeno5Linear`, `hjWeno5Beta`, `hjWeno5Weights`, `hjWeno5Left`, `hjWeno5Right`.
2. **Smoothness indicators**: `hjWeno5Beta_nonneg`, Balsara–Shu $L^2(-1, 0)$ equivalence on `hjWeno5BasisPoly` (`hjWeno5Beta_eq_balsaraShu`), vanishing (`hjWeno5Beta_eq_zero_iff`), weight recovery (`hjWeno5Weights_eq_linear_of_const`), constant reproduction, and shift equivariance.
3. **1D & multi-D derivative operators**: `hjWeno5DerivLeft`, `hjWeno5DerivRight`, `hjWeno5LinearDerivLeft`, `hjWeno5LinearDerivRight`, `hjWeno5PartialLeft`, `hjWeno5PartialRight`; `fdStencilOp` bridges, `HasDerivOrder 3` and `HasDerivOrder 5`, cubic exactness for nonlinear WENO5, degree-5 exactness and $\mathcal{O}(h^5)$ consistency for linear WENO5, and multi-D cubic exactness along coordinate axes.
4. **Discontinuity witness**: near `(0, 0, 0, 1, 1)` (`ε = 1 / 100`), `hjWeno5Weights` assigns `> 99 / 100` to stencil `0` and `hjWeno5Left ≠ hjWeno5Linear`.

**Main declarations**

- `NumericalAnalysis.hjWeno5LinearWeights`, `hjWeno5LinearWeights_pos`, `sum_hjWeno5LinearWeights_eq_one`, `hjWeno5Substencil`, `hjWeno5Linear`, `hjWeno5Linear_eq`, `hjWeno5Beta`, `hjWeno5Weights`, `hjWeno5Left`, `hjWeno5Right`, `hjWeno5Beta_nonneg`, `hjWeno5BasisPoly`, `hjWeno5Beta_eq_balsaraShu`, `hjWeno5Beta_eq_zero_iff`, `hjWeno5Weights_eq_linear_of_const`, `hjWeno5Left_const`, `hjWeno5Right_const`, `hjWeno5Left_add_const`, `hjWeno5DerivLeft`, `hjWeno5DerivRight`, `hjWeno5LinearDerivLeft`, `hjWeno5LinearDerivRight`, `hjWeno5PartialLeft`, `hjWeno5PartialRight`, `hjWeno5Substencil_hasDerivOrder`, `hjWeno5LinearLeft_hasDerivOrder`, `hjWeno5LinearRight_hasDerivOrder`, `hjWeno5DerivLeft_polynomial_exact`, `hjWeno5DerivRight_polynomial_exact`, `hjWeno5LinearDerivLeft_polynomial_exact`, `hjWeno5LinearDerivRight_polynomial_exact`, `hjWeno5LinearDerivLeft_sub_deriv_isBigO`, `hjWeno5LinearDerivRight_sub_deriv_isBigO`, `hjWeno5PartialLeft_cubic`, `hjWeno5PartialRight_cubic`, `hjWeno5Weights_step_gt`, `hjWeno5Left_step_ne_linear`.

**Literature-linked results**

- *theorem, exact match* — Proves Balsara-Shu L2-indicator equivalence, nonnegativity, partition of unity, fifth-order polynomial exactness and O(h^5) linear-stencil accuracy, multi-D axis exactness, and discontinuity weight adaptation. (12 declarations; Jiang & Peng 2000)

**Sources**: [Sethian 1999](https://openalex.org/W2998023265), *Level Set Methods and Fast Marching Methods*; [Jiang & Peng 2000](https://doi.org/10.1137/s106482759732455x), *Weighted ENO Schemes for Hamilton--Jacobi Equations*


### Seventh-Order Hamilton–Jacobi WENO7 Derivative Reconstruction

`PaperLib.NumericalAnalysis.FiniteDifference.HjWeno.Weno7` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/HjWeno/Weno7.lean) · 79 public theorems · 28 definitions · 1,037 lines

Seventh-order Hamilton–Jacobi WENO7 derivative reconstruction on `ℝ`, `Fin 7 → ℝ`, and `EuclideanSpace ℝ (Fin d)` built unconditionally under standard Lean axioms on `wenoWeights`, `wenoRecon`, `fdStencilOp`, `HasDerivOrder`, and `balsaraShuBeta`:

1. **Substencils, optimal weights, and smoothness indicators**: `hjWeno7LinearWeights`, `hjWeno7Substencil`, `hjWeno7Linear`, `hjWeno7LinearRight`, `hjWeno7Beta`, `hjWeno7Weights`, `hjWeno7Left`, `hjWeno7Right`.
2. **Smoothness indicator theory via `balsaraShuBeta`**: `hjWeno7BasisPoly`, `hjWeno7Beta_eq_240_mul_balsaraShuBeta`, `hjWeno7Beta_nonneg`, `hjWeno7Beta_eq_zero_iff`, `hjWeno7Weights_eq_linear_of_const`, constant reproduction, and shift equivariance.
3. **1D and multi-D derivative operators**: `hjWeno7DiffLeft`, `hjWeno7DiffRight`, `hjWeno7DerivLeft`, `hjWeno7DerivRight`, `hjWeno7LinearDerivLeft`, `hjWeno7LinearDerivRight`, `HasDerivOrder 4` substencils, `HasDerivOrder 7` optimal stencils, polynomial exactness (`natDegree ≤ 4` / `≤ 7`), $\mathcal{O}(h^7)$ consistency (`ContDiff ℝ 8`), and `hjWeno7PartialLeft`, `hjWeno7PartialRight`.
4. **Discontinuity witness**: weight concentration `> 99 / 100` on substencil `0` and separation from `hjWeno7Linear` near `(0, 0, 0, 0, 1, 1, 1)` at `ε = 1 / 100`.

**Main definitions**

- `NumericalAnalysis.hjWeno7LinearWeights`, `NumericalAnalysis.hjWeno7Substencil`, `NumericalAnalysis.hjWeno7Linear`, `NumericalAnalysis.hjWeno7LinearRight`, `NumericalAnalysis.hjWeno7Beta`, `NumericalAnalysis.hjWeno7Weights`, `NumericalAnalysis.hjWeno7Left`, `NumericalAnalysis.hjWeno7Right`, `NumericalAnalysis.hjWeno7BasisPoly`: core WENO7 weights, substencils, Balsara–Shu smoothness indicators, reconstructions, and cubic Lagrange basis polynomials.
- `NumericalAnalysis.hjWeno7DiffLeft`, `NumericalAnalysis.hjWeno7DiffRight`, `NumericalAnalysis.hjWeno7DerivLeft`, `NumericalAnalysis.hjWeno7DerivRight`, `NumericalAnalysis.hjWeno7LinearDerivLeft`, `NumericalAnalysis.hjWeno7LinearDerivRight`, `NumericalAnalysis.hjWeno7SubOffs`, `NumericalAnalysis.hjWeno7SubWeights`, `NumericalAnalysis.hjWeno7OptOffsLeft`, `NumericalAnalysis.hjWeno7OptWeightsLeft`, `NumericalAnalysis.hjWeno7OptOffsRight`, `NumericalAnalysis.hjWeno7OptWeightsRight`, `NumericalAnalysis.hjWeno7PartialLeft`, `NumericalAnalysis.hjWeno7PartialRight`: 1D and multi-dimensional WENO7 difference/derivative operators and finite-difference stencils.

**Main results**

- `NumericalAnalysis.hjWeno7LinearWeights_pos`, `NumericalAnalysis.sum_hjWeno7LinearWeights_eq_one`, `NumericalAnalysis.hjWeno7Linear_eq`, `NumericalAnalysis.hjWeno7LinearRight_eq`: positivity, partition of unity, and explicit closed forms of the optimal linear reconstructions.
- `NumericalAnalysis.hjWeno7Beta_eq_240_mul_balsaraShuBeta`, `NumericalAnalysis.hjWeno7Beta_nonneg`, `NumericalAnalysis.hjWeno7Beta_eq_zero_iff`, `NumericalAnalysis.hjWeno7Weights_eq_linear_of_const`, `NumericalAnalysis.hjWeno7Left_const`, `NumericalAnalysis.hjWeno7Right_const`, `NumericalAnalysis.hjWeno7Left_add_const`: Balsara–Shu $L^2(-1, 0)$ representation, nonnegativity, vanishing criterion, constant reproduction, and shift equivariance.
- `NumericalAnalysis.hasDerivOrder_hjWeno7Sub`, `NumericalAnalysis.hasDerivOrder_hjWeno7OptLeft`, `NumericalAnalysis.hasDerivOrder_hjWeno7OptRight`, `NumericalAnalysis.hjWeno7DerivLeft_polynomial_exact`, `NumericalAnalysis.hjWeno7DerivRight_polynomial_exact`, `NumericalAnalysis.hjWeno7LinearDerivLeft_polynomial_exact`, `NumericalAnalysis.hjWeno7LinearDerivRight_polynomial_exact`, `NumericalAnalysis.hjWeno7LinearDerivLeft_sub_deriv_isBigO`, `NumericalAnalysis.hjWeno7LinearDerivRight_sub_deriv_isBigO`: accuracy orders `4` and `7`, polynomial exactness, and seventh-order consistency.
- `NumericalAnalysis.hjWeno7PartialLeft_quadratic`, `NumericalAnalysis.hjWeno7PartialRight_quadratic`, `NumericalAnalysis.hjWeno7PartialLeft_separable_polynomial`, `NumericalAnalysis.hjWeno7PartialRight_separable_polynomial`, `NumericalAnalysis.hjWeno7Weights_step_gt`, `NumericalAnalysis.hjWeno7Left_step_ne_linear`: multi-dimensional coordinate exactness and step-discontinuity adaptation witness.

**Literature-linked results**

- *theorem, exact match* — Proves exact 240-scaled Balsara-Shu L2 smoothness-indicator identity, nonnegativity, partition of unity, reflection symmetry, seventh-order polynomial exactness and O(h^7) linear consistency, and step-discontinuity adaptation. (12 declarations; Balsara & Shu 2000)

**Sources**: [Sethian 1999](https://openalex.org/W2998023265), *Level Set Methods and Fast Marching Methods*; [Balsara & Shu 2000](https://doi.org/10.1006/jcph.2000.6443), *Monotonicity Preserving Weighted Essentially Non-oscillatory Schemes with Increasingly High Order of Accuracy*


### Ninth-Order Hamilton–Jacobi WENO9 Derivative Reconstruction

`PaperLib.NumericalAnalysis.FiniteDifference.HjWeno.Weno9` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/HjWeno/Weno9.lean) · 77 public theorems · 23 definitions · 1,169 lines

Ninth-order Hamilton–Jacobi WENO9 derivative reconstruction (Balsara–Shu 2000; Jiang–Peng 2000) on `Fin 9 → ℝ`, `ℝ → ℝ`, `Polynomial ℝ`, and `EuclideanSpace ℝ (Fin d)`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. Optimal weights, fifth-order substencils, ninth-order linear stencils, and smoothness indicators.
2. Balsara–Shu $L^2(-1, 0)$ quartic polynomial basis, nonnegativity, vanishing characterization, constant reproduction, and shift equivariance.
3. 1D and multi-D derivative operators, `fdStencilOp` bridges, `HasDerivOrder 5` / `9`, polynomial exactness, $\mathcal{O}(h^9)$ consistency, and multi-D partial exactness and consistency.
4. Non-oscillatory discontinuity weight concentration and linear-stencil separation near `(0, 0, 0, 0, 0, 1, 1, 1, 1)` at `ε = 1 / 100`.

**Main definitions**

- `NumericalAnalysis.hjWeno9LinearWeights`, `NumericalAnalysis.hjWeno9Substencil`, `NumericalAnalysis.hjWeno9Linear`, `NumericalAnalysis.hjWeno9LinearRight`, `NumericalAnalysis.hjWeno9Beta`, `NumericalAnalysis.hjWeno9Weights`, `NumericalAnalysis.hjWeno9Left`, `NumericalAnalysis.hjWeno9Right`, `NumericalAnalysis.hjWeno9BasisPoly`: WENO9 weights, substencils, Balsara–Shu smoothness indicators, quartic basis polynomials, and left/right nonlinear reconstructions.
- `NumericalAnalysis.hjWeno9LeftOffs`, `NumericalAnalysis.hjWeno9RightOffs`, `NumericalAnalysis.hjWeno9SubstencilLeftWeights`, `NumericalAnalysis.hjWeno9LinearLeftWeights`, `NumericalAnalysis.hjWeno9LinearRightWeights`, `NumericalAnalysis.hjWeno9DerivLeft`, `NumericalAnalysis.hjWeno9DerivRight`, `NumericalAnalysis.hjWeno9LinearDerivLeft`, `NumericalAnalysis.hjWeno9LinearDerivRight`, `NumericalAnalysis.hjWeno9PartialLeft`, `NumericalAnalysis.hjWeno9PartialRight`, `NumericalAnalysis.hjWeno9LinearPartialLeft`, `NumericalAnalysis.hjWeno9LinearPartialRight`: 1D and multi-D finite-difference derivative operators and nodal stencil weights.

**Main results**

- `NumericalAnalysis.hjWeno9LinearWeights_pos`, `NumericalAnalysis.sum_hjWeno9LinearWeights_eq_one`, `NumericalAnalysis.hjWeno9Linear_eq`, `NumericalAnalysis.hjWeno9Beta_eq_5040_mul_balsaraShuBeta`, `NumericalAnalysis.hjWeno9Beta_nonneg`, `NumericalAnalysis.hjWeno9Beta_eq_zero_iff`, `NumericalAnalysis.sum_hjWeno9Weights_eq_one`, `NumericalAnalysis.hjWeno9Weights_eq_linear_of_const`, `NumericalAnalysis.hjWeno9Left_const`, `NumericalAnalysis.hjWeno9Right_const`, `NumericalAnalysis.hjWeno9Left_add_const`, `NumericalAnalysis.hjWeno9Right_add_const`: weight bounds, Balsara–Shu integral representation, constant reproduction, and shift equivariance.
- `NumericalAnalysis.hjWeno9SubstencilLeft_hasDerivOrder`, `NumericalAnalysis.hjWeno9LinearLeft_hasDerivOrder`, `NumericalAnalysis.hjWeno9LinearRight_hasDerivOrder`, `NumericalAnalysis.hjWeno9DerivLeft_polynomial_exact`, `NumericalAnalysis.hjWeno9DerivRight_polynomial_exact`, `NumericalAnalysis.hjWeno9LinearDerivLeft_polynomial_exact`, `NumericalAnalysis.hjWeno9LinearDerivRight_polynomial_exact`, `NumericalAnalysis.hjWeno9DerivLeft_sub_deriv_isBigO`, `NumericalAnalysis.hjWeno9LinearDerivLeft_sub_deriv_isBigO`, `NumericalAnalysis.hjWeno9LinearDerivRight_sub_deriv_isBigO`, `NumericalAnalysis.hjWeno9PartialLeft_polynomial_coord`, `NumericalAnalysis.hjWeno9PartialRight_polynomial_coord`, `NumericalAnalysis.hjWeno9PartialLeft_separable_polynomial`, `NumericalAnalysis.hjWeno9PartialRight_separable_polynomial`, `NumericalAnalysis.hjWeno9PartialLeft_quadratic`, `NumericalAnalysis.hjWeno9PartialRight_quadratic`, `NumericalAnalysis.hjWeno9LinearPartialLeft_sub_fderiv_isBigO`, `NumericalAnalysis.hjWeno9LinearPartialRight_sub_fderiv_isBigO`: order conditions, polynomial exactness, and $\mathcal{O}(h^5)$ / $\mathcal{O}(h^9)$ consistency.
- `NumericalAnalysis.hjWeno9Weights_step_gt`, `NumericalAnalysis.hjWeno9Left_step_ne_linear`: non-oscillatory discontinuity weight concentration and separation from the linear stencil.

**Literature-linked results**

- *theorem, exact match* — Proves exact 5040-scaled Balsara-Shu L2 smoothness-indicator identity, nonnegativity, partition of unity, ninth-order polynomial exactness, O(h^9) 1D and Frechet-derivative accuracy, and step-discontinuity weight suppression. (11 declarations; Balsara & Shu 2000)

**Sources**: [Sethian 1999](https://openalex.org/W2998023265), *Level Set Methods and Fast Marching Methods*; [Balsara & Shu 2000](https://doi.org/10.1006/jcph.2000.6443), *Monotonicity Preserving Weighted Essentially Non-oscillatory Schemes with Increasingly High Order of Accuracy*


### Discrete Fractional Laplacian and Consistency of the Huang–Oberman Scheme

`PaperLib.NumericalAnalysis.FiniteDifference.HuangOberman.Consistency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/HuangOberman/Consistency.lean) · 22 public theorems · 2 definitions · 1,447 lines

The Huang–Oberman discrete fractional Laplacian `(-Δ)_h^θ` on `ℤ → ℝ`, its symmetry, linearity, discrete maximum principles, uniform `ℓ^∞` bound, symmetric second-difference representation, bridge to the continuous pointwise fractional Laplacian `TauCeti.RealFracSobolev.fracLaplacianPointwise` on `ℝ`, and quantitative `O(h^{3 - 2θ})` consistency error estimates on `C^4_b(ℝ)` and `C_c^4(ℝ)` functions.

**Main definitions**

- `PaperLib.NumericalAnalysis.discreteFracLaplacian`: discrete fractional Laplacian `[(−Δ)_h^θ f]_i = ∑' j, w_j^h (f i - f (i - j))`.

**Main results**

- `PaperLib.NumericalAnalysis.discreteFracLaplacian_zero`, `PaperLib.NumericalAnalysis.discreteFracLaplacian_const`, `PaperLib.NumericalAnalysis.discreteFracLaplacian_add`, `PaperLib.NumericalAnalysis.discreteFracLaplacian_translate`, `PaperLib.NumericalAnalysis.discreteFracLaplacian_reflect`, `PaperLib.NumericalAnalysis.discreteFracLaplacian_nonneg_of_isMax`, `PaperLib.NumericalAnalysis.discreteFracLaplacian_nonpos_of_isMin`, `PaperLib.NumericalAnalysis.abs_discreteFracLaplacian_le_of_bdd`, `PaperLib.NumericalAnalysis.discreteFracLaplacian_eq_tsum_nat`: algebraic, symmetry, maximum-principle, `ℓ^∞` stability, and symmetric second-difference properties.
- `PaperLib.NumericalAnalysis.integrable_fracLaplacianPointwise_kernel_of_bdd`, `PaperLib.NumericalAnalysis.fracLaplacianPointwise_eq_integral_Ioi`: one-dimensional bridge identifying `TauCeti.RealFracSobolev.fracLaplacianPointwise θ f x` with the folded `(0, ∞)` integral `C_{1, θ} ∫_{0}^{∞} (2 f x - f (x + t) - f (x - t)) t^{-1 - 2θ} dt`.
- `PaperLib.NumericalAnalysis.discreteFracLaplacian_consistency_explicit`, `PaperLib.NumericalAnalysis.discreteFracLaplacian_consistency_of_le_one`, `PaperLib.NumericalAnalysis.discreteFracLaplacian_consistency`, `PaperLib.NumericalAnalysis.discreteFracLaplacian_consistency_uniform_const`, `PaperLib.NumericalAnalysis.discreteFracLaplacian_consistency_hasCompactSupport`: quantitative `O(h^{3 - 2θ})` consistency estimates between `discreteFracLaplacian` and `TauCeti.RealFracSobolev.fracLaplacianPointwise`.

**Sources**: [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Pozrikidis 2016](https://doi.org/10.1201/b19666), *The Fractional Laplacian*; [Huang & Oberman 2014](https://doi.org/10.1137/140954040), *Numerical Methods for the Fractional Laplacian: A Finite Difference-Quadrature Approach*; [Kwaśnicki 2017](https://doi.org/10.1515/fca-2017-0002), *Ten Equivalent Definitions of the Fractional Laplace Operator*


### Huang–Oberman Quadrature Weights for the 1D Fractional Laplacian

`PaperLib.NumericalAnalysis.FiniteDifference.HuangOberman.Weights` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/HuangOberman/Weights.lean) · 46 public theorems · 8 definitions · 1,372 lines

Flags: 1 formalization caveat

Quadrature weights, antiderivatives, integral representations, two-sided algebraic decay bounds, positivity, summability, and exact total sum for the Huang–Oberman quadratic finite-element discretization of the one-dimensional fractional Laplacian `(-Δ)^θ` (`0 < θ < 1`).

**Main definitions**

- `PaperLib.NumericalAnalysis.huangObermanConst`: 1D fractional Laplacian constant `C_{1, θ}`.
- `PaperLib.NumericalAnalysis.huangObermanKernelG`, `PaperLib.NumericalAnalysis.huangObermanKernelGDeriv`, `PaperLib.NumericalAnalysis.huangObermanKernelGDeriv2`: successive kernel antiderivatives.
- `PaperLib.NumericalAnalysis.huangObermanUnitWeight`, `PaperLib.NumericalAnalysis.huangObermanWeight`: unit-step and scaled quadrature weights.
- `PaperLib.NumericalAnalysis.huangObermanLowerBound`, `PaperLib.NumericalAnalysis.huangObermanUpperBound`: decay-bound prefactors.

**Main results**

- `PaperLib.NumericalAnalysis.hasDerivAt_huangObermanKernelG`, `PaperLib.NumericalAnalysis.hasDerivAt_huangObermanKernelGDeriv`, `PaperLib.NumericalAnalysis.hasDerivAt_huangObermanKernelGDeriv2`: derivative identities.
- `PaperLib.NumericalAnalysis.huangObermanUnitWeight_one_eq_integral`, `PaperLib.NumericalAnalysis.huangObermanUnitWeight_even_eq_integral`, `PaperLib.NumericalAnalysis.huangObermanUnitWeight_odd_eq_integral`, `PaperLib.NumericalAnalysis.integral_quadratic_weight_eq_sub_peano`: integral representations.
- `PaperLib.NumericalAnalysis.huangObermanWeight_bounds`, `PaperLib.NumericalAnalysis.huangObermanWeight_pos`, `PaperLib.NumericalAnalysis.summable_huangObermanWeight`, `PaperLib.NumericalAnalysis.hasSum_huangObermanWeight`, `PaperLib.NumericalAnalysis.tsum_huangObermanWeight`: positivity, decay bounds, and total sum.

**Sources**: [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Huang & Oberman 2014](https://doi.org/10.1137/140954040), *Numerical Methods for the Fractional Laplacian: A Finite Difference-Quadrature Approach*


### Hybrid-Variable Discrete Differential Operators, Truncation Error, and Fourier Symbols

`PaperLib.NumericalAnalysis.FiniteDifference.HybridVariable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/HybridVariable.lean) · 31 public theorems · 10 definitions · 1,206 lines

This module builds on `PaperLib.NumericalAnalysis.FiniteDifference.HermiteInterpolation` to construct the optimal hybrid-variable (HV) discrete differential operator (DDO) on continuous nested integer stencils `(l, r, l', r')` (`l' ≤ l ≤ l' + 1`, `r' ≤ r ≤ r' + 1`), prove its exact polynomial reproduction up to degree `p = l + r + l' + r'` and quantitative `O(|h|^p)` Taylor truncation error bound, and establish the Frank–Hermite open-right-half-plane root criterion for its characteristic Fourier symbols. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `NumericalAnalysis.hvNodeWeight`: optimal HV DDO nodal weights `β_k` on `[-l', r']`.
- `NumericalAnalysis.hvCellDiffNonzero`, `NumericalAnalysis.hvCellDiffWeight`: nonzero-index and full zero-sum cell-difference weights `Δα_k` on `[-l, r]`.
- `NumericalAnalysis.hvCellWeight`: optimal HV DDO cell-average weights `α_ν` on `[-l, r)`.
- `NumericalAnalysis.hvDDO`: hybrid-variable discrete differential operator `[D_x u](x, h)`.
- `NumericalAnalysis.hvTruncErrConst`: explicit nonnegative truncation-error constant for `hvDDO`.
- `NumericalAnalysis.hvSymbolH`, `NumericalAnalysis.hvSymbolG`, `NumericalAnalysis.hvSymbolF`: nodal, cell-average, and combined cell-flux characteristic Fourier symbols.

**Main results**

- `NumericalAnalysis.hvNodeWeight_eq_secondDeriv`, `NumericalAnalysis.hvCellDiffWeight_eq_secondDeriv`: identification of the HV weights with second derivatives at `0` of the unbalanced Hermite fundamental polynomials.
- `NumericalAnalysis.sum_hvCellDiffWeight_eq_zero`, `NumericalAnalysis.hvCellWeight_sub_hvCellWeight`, `NumericalAnalysis.hvCellWeight_eq_sum_right`, `NumericalAnalysis.hvCellWeight_neg_eq`, `NumericalAnalysis.hvCellWeight_nonneg_eq`: zero-sum, telescoping, right-tail, and explicit closed-form identities for `hvCellWeight`.
- `NumericalAnalysis.hvDDO_eq_antideriv_sum`: antiderivative summation-by-parts identity.
- `NumericalAnalysis.hvDDO_polynomial_exact`: exactness of `hvDDO` on all polynomials of degree at most `p = l + r + l' + r'`.
- `NumericalAnalysis.hvDDO_taylor_error_bound`: quantitative `O(|h|^p)` Taylor truncation error bound for `C^{p+1}` functions.
- `NumericalAnalysis.hvSymbolH_re_eq_cos_sum`: cosine expansion of `Re H(θ)` for `r' ≤ l'`.
- `NumericalAnalysis.quadratic_roots_re_pos_iff`: Frank–Hermite stability criterion for complex quadratic polynomials `z^2 - H z - F = 0`.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence of HV weights to Hermite basis second derivatives, telescoping antiderivative representation, exact polynomial reproduction of degree l+r+l'+r', O(|h|^p) Taylor error bound, and cosine representation of the Fourier symbol. (6 declarations; Zeng 2018)
- *theorem, exact match* — Proves the Frank-Hermite open-right-half-plane root criterion for quadratic stability polynomials. (1 declaration; Frank 1946)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Zeng 2018](https://doi.org/10.1007/s10444-018-9647-z), *Linear hybrid-variable methods for advection equations*; [Frank 1946](https://doi.org/10.1090/s0002-9904-1946-08526-2), *On the zeros of polynomials with complex coefficients*


### 1D Immersed Interface Method: One-Sided Jumps, Stencil Weights, and Consistency

`PaperLib.NumericalAnalysis.FiniteDifference.ImmersedInterface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/ImmersedInterface.lean) · 101 public theorems · 12 definitions · 1,063 lines

Flags: 6 formalization caveats

One-dimensional Immersed Interface Method (IIM) infrastructure on `ℝ → ℝ`:

1. **One-sided limits and jump operators**: `NumericalAnalysis.rightLimitAt`, `NumericalAnalysis.leftLimitAt`, `NumericalAnalysis.jumpAt`, `NumericalAnalysis.backwardJumpAt`, `NumericalAnalysis.derivJumpAt`, and `NumericalAnalysis.backwardDerivJumpAt` with guarded algebraic rules, congruence, continuity vanishing, and derivative-jump evaluation.
2. **Undetermined-coefficients stencil weights**: `NumericalAnalysis.iimForwardWeights` and `NumericalAnalysis.iimBackwardWeights`, moment conditions, and unique solvability on any nondegenerate step `a < b`.
3. **Jump-corrected difference quotients and $\mathcal{O}(h)$ consistency**: `NumericalAnalysis.iimForwardCorrection`, `NumericalAnalysis.iimBackwardCorrection`, `NumericalAnalysis.iimForwardDiff`, `NumericalAnalysis.iimBackwardDiff`, zero-jump reductions, affine and piecewise-affine exactness, regular-interval $\mathcal{O}(h)$ bounds, and irregular-interval $\mathcal{O}(h)$ bounds for both strict interior interfaces `a < α < b` and arbitrary `a ≤ α ≤ b` (`a < b`) when `u` is continuous across `α`.
4. **Sharpness and failure witnesses**: analysis of `u t = max 0 (t - 1 / 2)` on `[1 / 2 - h / 2, 1 / 2 + h / 2]` (`0 < h`) showing exact recovery (`0` error) for IIM versus constant $\mathcal{O}(1)$ error (`1 / 2` uncorrected, `1` wrong-endpoint), plus a discontinuous jump witness.

**Main definitions**

- `NumericalAnalysis.rightLimitAt`, `NumericalAnalysis.leftLimitAt`, `NumericalAnalysis.jumpAt`, `NumericalAnalysis.backwardJumpAt`, `NumericalAnalysis.derivJumpAt`, `NumericalAnalysis.backwardDerivJumpAt`: one-sided limits and forward/backward jump operators for a function and its derivative.
- `NumericalAnalysis.iimForwardWeights`, `NumericalAnalysis.iimBackwardWeights`: two-point IIM stencil weights (the backward weights are oriented from `b` toward `a` and approximate `-u'` rather than `+u'`).
- `NumericalAnalysis.iimForwardCorrection`, `NumericalAnalysis.iimBackwardCorrection`, `NumericalAnalysis.iimForwardDiff`, `NumericalAnalysis.iimBackwardDiff`: jump-correction terms and jump-corrected forward (`+u'`) and backward (`-u'`, directional derivative from `b` toward `a`) difference quotients.

**Main results**

- `NumericalAnalysis.backwardJumpAt_eq_neg_jumpAt`, `NumericalAnalysis.backwardDerivJumpAt_eq_neg_derivJumpAt`, `NumericalAnalysis.jumpAt_eq_sub`, `NumericalAnalysis.backwardJumpAt_eq_sub`, `NumericalAnalysis.jumpAt_eq_zero_of_continuousAt`, `NumericalAnalysis.jumpAt_add`, `NumericalAnalysis.jumpAt_sub`, `NumericalAnalysis.jumpAt_const_smul`, `NumericalAnalysis.jumpAt_const`, `NumericalAnalysis.derivJumpAt_eq_sub`: algebraic and analytic jump identities.
- `NumericalAnalysis.iimForwardWeights_unique`, `NumericalAnalysis.iimBackwardWeights_unique`, `NumericalAnalysis.iimForwardDiff_zero_jump`, `NumericalAnalysis.iimBackwardDiff_zero_jump`: stencil uniqueness and zero-jump reductions.
- `PaperLib.NumericalAnalysis.abs_sub_taylor1_right_le`, `PaperLib.NumericalAnalysis.abs_sub_taylor1_left_le`, `NumericalAnalysis.abs_forwardDiff_sub_deriv_le`, `NumericalAnalysis.abs_backwardDiff_sub_neg_deriv_le`, `NumericalAnalysis.abs_iimForwardDiff_sub_derivLeft_le`, `NumericalAnalysis.abs_iimBackwardDiff_sub_neg_derivRight_le`, `NumericalAnalysis.abs_iimForwardDiff_sub_derivLeft_le_of_continuous`, `NumericalAnalysis.abs_iimBackwardDiff_sub_neg_derivRight_le_of_continuous`: first-order Taylor remainder bounds and $\mathcal{O}(h)$ consistency bounds on regular and irregular intervals.
- `NumericalAnalysis.iimForwardDiff_max_zero_sub_half_eq_zero`, `NumericalAnalysis.iimForwardDiff_max_zero_sub_half_uncorrected_eq`, `NumericalAnalysis.not_tendsto_iimForwardDiff_max_zero_sub_half_uncorrected`, `NumericalAnalysis.iimForwardDiff_max_zero_sub_half_wrong_endpoint_eq`, `NumericalAnalysis.not_tendsto_iimForwardDiff_max_zero_sub_half_wrong_endpoint`: sharpness and failure witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves uniqueness of IIM stencil weights, exact recovery on piecewise-affine functions with jump discontinuities, quantitative O(h) local truncation error bounds across interfaces, and failure of uncorrected stencils. (10 declarations; LeVeque & Li 1994)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [LeVeque & Li 1994](https://doi.org/10.1137/0731054), *The Immersed Interface Method for Elliptic Equations with Discontinuous Coefficients and Singular Sources*


### Moving-Frame Inner Multiscale Expansions for Flux-Form Difference Operators

`PaperLib.NumericalAnalysis.FiniteDifference.InnerMultiscale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/InnerMultiscale.lean) · 9 public theorems · 1 definitions · 792 lines

This module develops the moving-frame three-term inner multiscale ansatz `innerMultiscaleAnsatz` on `ℝ` and proves quantitative `O(√ε)` remainder bounds for `fluxAdvDiffOp`:

1. **Moving-frame inner multiscale ansatz (`innerMultiscaleAnsatz`)**: defines `W ((y - x₀) / √ε) + √ε * WHalf ((y - x₀) / √ε) + ε * w₁ m ((y - x₀) / √ε)` together with its `@[simp, grind =]` evaluation and linearity API.
2. **Moving-frame inner diffusive remainder estimates**: proves `fluxAdvDiffOp_inner_remainder_le` (`O(√ε)` accuracy in the inner coordinate `ξ = (s - x₀) / √ε` along a frame moving at speed `v`), together with the distinguished stagnation-point reduction `fluxAdvDiffOp_stagnation_inner_remainder_le` (`kMinus x₀ = kPlus x₀`, `v = 0`, recovering the stationary Fokker–Planck operator) and moving-wavefront reduction `fluxAdvDiffOp_wavefront_inner_remainder_le` (`v = kPlus x₀ - kMinus x₀`).
3. **Non-vacuous linear-rate benchmark witness**: `innerMultiscale_linearRates_witness` verifies the moving-frame remainder bound on affine rates `kPlus y = 1 - y`, `kMinus y = y / 2`, quadratic inner profile `W z = z ^ 2 + 1`, linear corrector `WHalf z = z`, and index-dependent short-scale corrector `w₁ m z = (m : ℝ) / 2`.

**Main declarations**

- `NumericalAnalysis.innerMultiscaleAnsatz`, `NumericalAnalysis.innerMultiscaleAnsatz_def`, `NumericalAnalysis.innerMultiscaleAnsatz_zero`, `NumericalAnalysis.innerMultiscaleAnsatz_self`, `NumericalAnalysis.innerMultiscaleAnsatz_neg`, `NumericalAnalysis.innerMultiscaleAnsatz_add`.
- `NumericalAnalysis.fluxAdvDiffOp_inner_remainder_le`, `NumericalAnalysis.fluxAdvDiffOp_stagnation_inner_remainder_le`, `NumericalAnalysis.fluxAdvDiffOp_wavefront_inner_remainder_le`, `NumericalAnalysis.innerMultiscale_linearRates_witness`.

**Literature-linked results**

- *theorem, close match* — Proves quantitative O(sqrt(eps)) inner multiscale remainder bounds for flux-form advection-diffusion difference operators, including stagnation-point Fokker-Planck and moving-wavefront reductions. (4 declarations; Holmes 2012)

**Sources**: [Holmes 2012](https://doi.org/10.1007/978-1-4614-5477-9), *Introduction to Perturbation Methods*; [Bender & Orszag 1999](https://doi.org/10.1007/978-1-4757-3069-2), *Advanced Mathematical Methods for Scientists and Engineers I*


### Iterated Forward Difference Operators, Subset Identities, and Integral Representations

`PaperLib.NumericalAnalysis.FiniteDifference.IteratedForwardDiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/IteratedForwardDiff.lean) · 89 public theorems · 3 definitions · 1,386 lines

This module develops the algebraic, combinatorial, and analytic theory of the basepoint iterated forward difference operator with arbitrary step increments on functions `g : V → W` from an additive commutative monoid `V` into an additive commutative group `W` (and specialized to real functions `g : ℝ → ℝ`): $$ \Delta_{h_0, \dots, h_{m-1}} g(a) = (\Delta_{h_{m-1}} \circ \cdots \circ \Delta_{h_0}) g(a) = \sum_{L \subseteq \{0, \dots, m - 1\}} (-1)^{m - |L|}\, g\!\left(a + \sum_{r \in L} h_r\right). $$

**Main declarations**

- `FiniteDifference.forwardDiffStep`, `FiniteDifference.forwardDiffStep_def`, `FiniteDifference.forwardDiffStep_apply`, `FiniteDifference.forwardDiffStep_eq_fwdDiff`: single-step forward difference operator and its bridge to Mathlib's `fwdDiff`.
- `FiniteDifference.iterForwardDiff`, `FiniteDifference.iterForwardDiff_zero`, `FiniteDifference.iterForwardDiff_succ`, `FiniteDifference.iterForwardDiff_cons`, `FiniteDifference.iterForwardDiff_snoc`: tuple-indexed iterated forward difference and its last- and first-step recursions.
- `FiniteDifference.iterForwardDiff_eq_sum_powerset`, `FiniteDifference.iterForwardDiff_eq_sum_powerset_real`: alternating subset-sum expansion over `Finset (Fin m)` and its real-valued specialization.
- `FiniteDifference.iterForwardDiff_add`, `FiniteDifference.iterForwardDiff_sub`, `FiniteDifference.iterForwardDiff_neg`, `FiniteDifference.iterForwardDiff_smul`, `FiniteDifference.iterForwardDiff_sum`, `FiniteDifference.iterForwardDiff_comp_add_right`, `FiniteDifference.iterForwardDiff_comp_perm`, `FiniteDifference.iterForwardDiff_eq_zero_of_exists_eq_zero`, `FiniteDifference.iterForwardDiff_const_step`, `FiniteDifference.iterForwardDiff_zero_base_eq_frechetDiff_add`, `FiniteDifference.iterForwardDiff_zero_base_eq_frechetDiff`, `FiniteDifference.iterForwardDiff_pow_eq_zero_of_lt`, `FiniteDifference.iterForwardDiff_pow_self`: linearity, translation, permutation symmetry, zero-step vanishing, bridges to `(fwdDiff s)^[m]` and `FiniteDifference.frechetDiff`, and monomial degree laws.
- `FiniteDifference.finsetForwardDiff`, `FiniteDifference.finsetForwardDiff_def`, `FiniteDifference.finsetForwardDiff_empty`, `FiniteDifference.finsetForwardDiff_insert`, `FiniteDifference.finsetForwardDiff_eq_sum_real`, `FiniteDifference.finsetForwardDiff_eq_iterForwardDiff`: `Finset`-indexed iterated forward difference and its equivalence with `iterForwardDiff` along any bijection `Fin m ≃ S`.
- `FiniteDifference.sum_Icc_powersetCard_mem_eq_finsetForwardDiff`, `FiniteDifference.sum_Icc_powersetCard_mem_eq_finsetForwardDiff_real`, `FiniteDifference.sum_Icc_powersetCard_mem_eq_finsetForwardDiff_fin`: unconditional inclusion-exclusion subset-coefficient re-indexing identity.
- `FiniteDifference.iterForwardDiff_cons_eq_intervalIntegral`, `FiniteDifference.iterForwardDiff_eq_setIntegral_pi_Ioc`, `FiniteDifference.iterForwardDiff_eq_setIntegral_pi_Icc`, `FiniteDifference.iterForwardDiff_eq_setIntegral_pi_Ioc_of_contDiff`, `FiniteDifference.finsetForwardDiff_eq_setIntegral_pi_Ioc`: Fundamental Theorem of Calculus iterated box-integral representations over `∏ i, (0, h_i]` and `∏ i, [0, h_i]`.
- `FiniteDifference.iterForwardDiff_nonneg_of_iteratedDeriv_nonneg`, `FiniteDifference.iterForwardDiff_pos_of_iteratedDeriv_nonneg`, `FiniteDifference.neg_one_pow_mul_iterForwardDiff_nonneg`, `FiniteDifference.neg_one_pow_mul_iterForwardDiff_pos_of_exists`, `FiniteDifference.neg_one_pow_mul_finsetForwardDiff_nonneg`, `FiniteDifference.neg_one_pow_mul_finsetForwardDiff_pos_of_exists`, `FiniteDifference.neg_one_pow_mul_finsetForwardDiff_pos`: nonnegativity and strict positivity of signed iterated forward differences under `C^m` derivative sign conditions.
- `FiniteDifference.iterForwardDiff_nonneg_of_monotoneOn_iteratedDeriv_pred`, `FiniteDifference.iterForwardDiff_pos_of_strictMonoOn_iteratedDeriv_pred`, `FiniteDifference.neg_one_pow_mul_iterForwardDiff_nonneg_of_antitoneOn`, `FiniteDifference.neg_one_pow_mul_iterForwardDiff_pos_of_strictAntiOn`, `FiniteDifference.neg_one_pow_mul_finsetForwardDiff_nonneg_of_antitoneOn`, `FiniteDifference.neg_one_pow_mul_finsetForwardDiff_pos_of_strictAntiOn`: sign preservation under `C^{m-1}` smoothness and `(m - 1)`-th derivative monotonicity/antitonicity.
- `FiniteDifference.iterForwardDiff_two_sq_real`, `FiniteDifference.neg_one_pow_mul_iterForwardDiff_two_exp_neg_pos`, `FiniteDifference.neg_one_pow_mul_iterForwardDiff_hinge_pos`, `FiniteDifference.sum_Icc_powersetCard_mem_ne_finsetForwardDiff_at_boundary`: concrete polynomial, exponential, non-smooth hinge, and index-bound sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves powerset alternating-sum representation, permutation symmetry, bridge to Frechet differences, annihilation of lower-degree polynomials, Peano/cube multi-integral representation, and positivity/sign criteria for higher-order monotone functions. (9 declarations; Kuczma 2009)

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Collatz 1960](https://doi.org/10.1007/978-3-642-88434-4), *The Numerical Treatment of Differential Equations*


### Finite-Difference Contraction Semigroups, Discrete Maximum Principles, and Multi-Dimensional Lifts

`PaperLib.NumericalAnalysis.FiniteDifference.LaplacianSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/LaplacianSemigroup.lean) · 73 public theorems · 6 definitions · 923 lines

This module connects finite-state continuous-time Markov generators (`Matrix.IsMarkovGenerator`) to strongly continuous contraction semigroups (`TauCeti.Semigroups.ContractionSemigroup`) and multi-dimensional finite-difference Laplacian operators on Cartesian product grids. All definitions and theorems are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Matrix.IsMarkovGenerator.contractionSemigroup`: bundled `C₀` contraction semigroup `t ↦ NormedSpace.exp ((t : ℝ) • Q) *ᵥ ·` on `(S → ℝ)` for a Markov generator `Q`.
- `Matrix.axisLift`: coordinate lift `I ⊗ ⋯ ⊗ B ⊗ ⋯ ⊗ I` of a 1D matrix along axis `k : Fin d` to the product grid `∀ k : Fin d, S k`.
- `Matrix.axisLiftSum`: `d`-dimensional Kronecker sum `∑ k : Fin d, axisLift k (A k)`.
- `Matrix.periodicLaplacianFD`: `d`-dimensional scaled periodic finite-difference heat generator on `Fin d → ZMod N` with grid spacing `h`.
- `Matrix.neumannLaplacianFD`: `d`-dimensional scaled homogeneous Neumann finite-difference heat generator on `Fin d → Fin N` with grid spacing `h`.

**Main results**

- `Matrix.IsMarkovGenerator.mulVec_apply_eq_sum_sub`, `Matrix.IsMarkovGenerator.mulVec_apply_nonpos_of_isMax`, `Matrix.IsMarkovGenerator.mulVec_apply_nonneg_of_isMin`: difference-sum identity and discrete positive maximum / minimum principles.
- `Matrix.exp_smul_mulVec_const`, `Matrix.IsMarkovGenerator.exp_smul_diag_pos`, `Matrix.IsMarkovGenerator.exp_smul_mulVec_pos_of_nonneg`, `Matrix.IsMarkovGenerator.exp_smul_mulVec_nonneg`, `Matrix.IsMarkovGenerator.exp_smul_mulVec_mono`, `Matrix.IsMarkovGenerator.exp_smul_mulVec_le_const`, `Matrix.IsMarkovGenerator.const_le_exp_smul_mulVec`, `Matrix.exp_smul_sub_smul_one`, `Matrix.IsMarkovGenerator.norm_exp_smul_sub_one_mulVec_le`: strict diagonal positivity, positivity propagation, comparison bounds, and shifted `L∞` exponential decay.
- `Matrix.sum_exp_smul_mulVec_eq`, `Matrix.IsMarkovGenerator.IsSymm.sum_exp_smul_mulVec_eq`, `Matrix.matrixIntervalIntegral_exp_smul_mulVec`, `Matrix.sum_matrixIntervalIntegral_exp_smul_row`, `Matrix.sum_matrixIntervalIntegral_exp_smul_mulVec_eq`, `Matrix.sum_intervalIntegral_exp_smul_mulVec_eq`, `Matrix.IsMarkovGenerator.IsSymm.sum_matrixIntervalIntegral_exp_smul_mulVec_eq`: pointwise and interval-integrated mass conservation.
- `Matrix.IsMarkovGenerator.contractionSemigroup_apply`, `Matrix.IsMarkovGenerator.contractionSemigroup_realOperator`, `Matrix.IsMarkovGenerator.contractionSemigroup_domain_eq_top`, `Matrix.IsMarkovGenerator.contractionSemigroup_generator`, `Matrix.IsMarkovGenerator.contractionSemigroup_generator_domain_eq_top`: semigroup action, full generator domain `⊤`, and generator identification `Q.mulVecLin.toPMap ⊤`.
- `Matrix.isMarkovGenerator_finsetSum`, `Matrix.isMarkovGenerator_neg_periodicLaplacian`, `Matrix.isSymm_neg_periodicLaplacian`, `Matrix.IsMarkovGenerator.kroneckerSum`, `Matrix.IsMarkovGenerator.kroneckerSum3`, `Matrix.isMarkovGenerator_neg_periodicLaplacian2D`, `Matrix.isSymm_neg_periodicLaplacian2D`, `Matrix.isMarkovGenerator_neg_neumannLaplacian1D`, `Matrix.isSymm_neg_neumannLaplacian1D`, `Matrix.axisLift_mulVec`, `Matrix.commute_axisLift`, `Matrix.axisLiftSum_mulVec`, `Matrix.IsSymm.axisLift`, `Matrix.IsSymm.axisLiftSum`, `Matrix.IsMarkovGenerator.axisLift`, `Matrix.IsMarkovGenerator.axisLiftSum`, `Matrix.periodicLaplacianFD_mulVec`, `Matrix.isMarkovGenerator_periodicLaplacianFD`, `Matrix.isSymm_periodicLaplacianFD`, `Matrix.periodicLaplacianFD_ne_zero`, `Matrix.neumannLaplacianFD_mulVec`, `Matrix.isMarkovGenerator_neumannLaplacianFD`, `Matrix.isSymm_neumannLaplacianFD`, `Matrix.neumannLaplacianFD_ne_zero`: closure of Markov generators under sums, Kronecker sums, and `d`-dimensional finite-difference lifts.
- `Matrix.not_isMarkovGenerator_periodicLaplacian_two`, `Matrix.not_isMarkovGenerator_neg_periodicLaplacian_two_add_one`, `Matrix.not_isMarkovGenerator_neg_poissonTridiag_two`: sharpness counterexamples illustrating necessity of the sign, zero row-sum, and non-killing hypotheses.

**Literature-linked results**

- *theorem, exact match* — Proves discrete positive maximum/minimum principles, positivity and monotonicity of exp(t Q), mass conservation, contraction semigroup generator identification, and Markov-generator structure of multi-dimensional periodic and Neumann finite-difference Laplacians. (10 declarations; Pazy 1983)

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*


### Logarithmic Asymptotics of the Two-Dimensional Lattice Potential Kernel

`PaperLib.NumericalAnalysis.FiniteDifference.LatticePotentialAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/LatticePotentialAsymptotics.lean) · 5 public theorems · 3 definitions · 1,489 lines

On `ℤ × ℤ`, the Fourier potential kernel `latticePotentialKernel` of the five-point discrete negative Laplacian grows logarithmically at infinity with asymptotic slope `(2π)⁻¹`: there exists a real constant `C₀` such that `latticePotentialKernel p - (2π)⁻¹ log √(p.1² + p.2²) → C₀` along `Filter.cofinite` (McCrea and Whipple 1940; Stöhr 1950; Duffin 1953; Spitzer 1976).

**Main definitions**

- `PaperLib.NumericalAnalysis.latticeLogModel`: the radial logarithmic grid model `L(p) = (2π)⁻¹ log √(p.1 ^ 2 + p.2 ^ 2)` (`0` at `(0, 0)`).
- `PaperLib.NumericalAnalysis.latticeLogDefect`: the five-point logarithmic truncation defect `r(p) = δ_{p, (0, 0)} + 4 L(p) - ∑_{|q - p|₁ = 1} L(q)`.

**Main results**

- `PaperLib.NumericalAnalysis.abs_latticeLogDefect_le`: quartic decay `|latticeLogDefect p| ≤ 96 / (π * (p.1 ^ 2 + p.2 ^ 2) ^ 2)` for `max |p.1| |p.2| ≥ 2`.
- `PaperLib.NumericalAnalysis.summable_latticeLogDefect`, `PaperLib.NumericalAnalysis.summable_manhattan_mul_latticeLogDefect`: summability of `latticeLogDefect` and its first `ℓ¹` moment `(|p.1| + |p.2|) * |latticeLogDefect p|`.
- `PaperLib.NumericalAnalysis.tsum_latticeLogDefect_eq_zero`: exact vanishing total mass `∑' p, latticeLogDefect p = 0`.
- `PaperLib.NumericalAnalysis.exists_tendsto_latticePotentialKernel_sub_log`: Duffin's logarithmic asymptotic expansion `∃ C₀ : ℝ, Tendsto (fun p ↦ A(p) - L(p)) cofinite (𝓝 C₀)`.

**Sources**: [McCrea & Whipple 1940](https://doi.org/10.1017/s0370164600020265), *XXII. Random Paths in Two and Three Dimensions*; [Duffin 1953](https://doi.org/10.1215/s0012-7094-53-02023-7), *Discrete potential theory*


### Fourier Representation of the Two-Dimensional Lattice Potential Kernel

`PaperLib.NumericalAnalysis.FiniteDifference.LatticePotentialFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteDifference/LatticePotentialFourier.lean) · 13 public theorems · 3 definitions · 1,236 lines

On the two-dimensional integer square lattice `ℤ × ℤ`, the recurrent potential kernel `A(p)` of the five-point discrete negative Laplacian is given by the iterated Fourier integral `(2π)⁻² ∫_{-π}^{π} ∫_{-π}^{π} (1 - cos(p.1 ξ + p.2 η)) / (4 - 2 cos ξ - 2 cos η) dη dξ` (McCrea and Whipple 1940; Stöhr 1950; Duffin 1953; Spitzer 1976).

**Main definitions**

- `PaperLib.NumericalAnalysis.latticeSymbol`: the five-point Fourier symbol `σ(ξ, η) = 4 - 2 cos ξ - 2 cos η`.
- `PaperLib.NumericalAnalysis.latticePotentialIntegrand`: the bounded Fourier integrand `(1 - cos(p.1 ξ + p.2 η)) / σ(ξ, η)` (`0` at `(0, 0)`).
- `PaperLib.NumericalAnalysis.latticePotentialKernel`: the two-dimensional lattice potential kernel `A : ℤ × ℤ → ℝ`.

**Main results**

- `PaperLib.NumericalAnalysis.four_div_pi_sq_mul_le_latticeSymbol`: quadratic coercivity `(4 / π ^ 2) * (ξ ^ 2 + η ^ 2) ≤ latticeSymbol ξ η` on `[-π, π]²`.
- `PaperLib.NumericalAnalysis.latticePotentialIntegrand_nonneg`, `PaperLib.NumericalAnalysis.latticePotentialIntegrand_le`: nonnegativity and global bound `latticePotentialIntegrand p ξ η ≤ (π ^ 2 / 4) * (p.1 ^ 2 + p.2 ^ 2)` on `[-π, π]²`.
- `PaperLib.NumericalAnalysis.latticePotentialKernel_zero`, `PaperLib.NumericalAnalysis.latticePotentialKernel_nonneg`, `PaperLib.NumericalAnalysis.latticePotentialKernel_swap`, `PaperLib.NumericalAnalysis.latticePotentialKernel_neg_fst`, `PaperLib.NumericalAnalysis.latticePotentialKernel_neg_snd`, `PaperLib.NumericalAnalysis.latticePotentialKernel_one_zero`, `PaperLib.NumericalAnalysis.latticePotentialKernel_fivePoint_eq`: normalization, symmetries, exact axial value `1 / 4`, and the fundamental-solution PDE `-δ_{p, (0, 0)}`.
- `PaperLib.NumericalAnalysis.abs_latticePotentialKernel_sub_le`: uniform `ℓ¹` Lipschitz estimate `|A(p) - A(q)| ≤ (π ^ 2 / 8) * (|p.1 - q.1| + |p.2 - q.2|)`.
- `PaperLib.NumericalAnalysis.tendsto_latticePotentialKernel_add_fst_sub`, `PaperLib.NumericalAnalysis.tendsto_latticePotentialKernel_add_snd_sub`: first differences vanish at infinity along `Filter.cofinite`.

**Sources**: [McCrea & Whipple 1940](https://doi.org/10.1017/s0370164600020265), *XXII. Random Paths in Two and Three Dimensions*; [Duffin 1953](https://doi.org/10.1215/s0012-7094-53-02023-7), *Discrete potential theory*


