# Boundary Element

Area `PaperLib.NumericalAnalysis.BoundaryElement` of DeepMind's PaperLib: 33 modules, 1,602 public theorems, 291 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AngularModes` | 26 | Angular Fourier Modes of Two-Dimensional Helmholtz Solutions |
| `AnisotropicSobolev` | 30 | Anisotropic Space-Time Sobolev Spaces and Dual Norms on Surfaces |
| `AnnulusGreenIdentity` | 11 | Annular Green Flux Theorem and Modified Helmholtz Green's Third Identities |
| `BlockConditioning` | 46 | Block-Triangular Algebra, Anti-Diagonal Inversion, and Limit Conditioning |
| `BlockScaling` | 53 | Low-Frequency Asymptotic Block-Scaling Calculus |
| `BlockVectorScaling` | 55 | Low-Frequency Block-Vector and $2 \times 2$ Block-Scaling Calculus |
| `BoundarySobolev` | 92 | Parametrized Boundary Sobolev Functionals and Stabilized Coercive Forms |
| `CalderonForm` | 21 | Calderón Boundary Integral Forms and Trace Identities |
| `DoerflerMarking` | 15 | Dörfler Bulk-Chasing Marking for Adaptive Boundary Element Methods |
| `FlatPolygonIntegral` | 43 | Surface Measure and Divergence Theorem on Flat 3D Polygonal Patches |
| `GrafMultipole` | 18 | Planar Helmholtz Graf Addition Theorem and QBX Multipole Expansions |
| `GreenThirdIdentity` | 41 | Planar Green's Third Identity and Complex Layer-Potential Recurrences |
| `HelmholtzKernel` | 69 | Two-Dimensional Helmholtz Boundary Integral Kernels and Colton--Kress Splitting |
| `HelmholtzKernel3D` | 41 | Three-Dimensional Helmholtz Fundamental Solution and Low-Frequency Remainder Bounds |
| `InverseInequality` | 11 | Space-Time Boundary Element Discrete Inverse Inequalities and Sharpness |
| `Kernel3D` | 35 | Three-Dimensional Laplace Boundary Integral Kernels and Surface Layer Potentials |
| `LinearDoerflerMarking` | 32 | Linear and Mixed-Norm Dörfler Bulk-Chasing Marking |
| `MaxwellPlaneWave` | 60 | Skew-Symmetric Surface Pairing and Time-Harmonic Maxwell Plane Waves |
| `ModifiedHelmholtz/Basic` | 73 | One-Dimensional Modified Helmholtz Green's Convolution Operators and Calculus |
| `ModifiedHelmholtz/BoundaryValue` | 43 | Classical Boundary Value Problems for One-Dimensional Modified Helmholtz Operators |
| `ModifiedHelmholtz/FastSummation` | 28 | Recursive Fast Summation and Exponential-Linear Product Quadrature |
| `ModifiedHelmholtzKernel` | 37 | Planar Modified Helmholtz Fundamental Solution and Layer Kernels |
| `PlanarKernel` | 96 | Planar Laplace Boundary Integral Kernels and Parametrized Curves |
| `ProjectionRescaling` | 41 | Orthogonal Projection Rescalings and Euclidean Conditioning |
| `QuasiHelmholtzProjector` | 87 | Discrete Helmholtz Basis Matrices and Quasi-Helmholtz Projectors |
| `Regularization3D` | 53 | Gaussian Regularization of 3D Boundary Integral Kernels |
| `RegularizedKernel` | 146 | Regularized Boundary Integral Kernels for Three-Dimensional Laplace and Stokes Flows |
| `SegmentIntegrals` | 82 | Straight Boundary Panels and Analytical 2D Laplace Layer Integrals |
| `SingleLayerPotential` | 75 | Parametrized Planar Single-Layer Potentials, Circle Capacity, and Slit Crack Identities |
| `SpaceTimePoly` | 22 | Space-Time Boundary Element Polynomial Spaces and Bubble Test Estimates |
| `SurfaceMesh` | 55 | Shape-Regular 2D Surface Triangulations and Reference Tent Bubbles |
| `SurfaceMeshExt` | 55 | Closed Orientable Surface Meshes and Discrete Helmholtz Subspaces |
| `UnitCubeSurface` | 10 | Polyhedral Surface Triangulation of the Unit Cube Boundary |

### Angular Fourier Modes of Two-Dimensional Helmholtz Solutions

`PaperLib.NumericalAnalysis.BoundaryElement.AngularModes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/AngularModes.lean) · 26 public theorems · 8 definitions · 1,237 lines

Reusable infrastructure for polar coordinates, Wirtinger operators, and angular Fourier–Bessel decompositions of smooth two-dimensional Helmholtz solutions ($\Delta u + k^2 u = 0$) on `EuclideanSpace ℝ (Fin 2)`, proved unconditionally under standard Lean axioms.

**Main declarations**

- `PaperLib.BoundaryElement.polarVec`, `PaperLib.BoundaryElement.contDiff_polarVec`, `PaperLib.BoundaryElement.polarPhasor_polarVec`, `PaperLib.BoundaryElement.exists_polarVec`: polar parametrization $(r\cos\theta, r\sin\theta)$, smoothness, phasor evaluation, and surjectivity.
- `PaperLib.BoundaryElement.circleFourierMode`, `PaperLib.BoundaryElement.circleFourierMode_const_mul`, `PaperLib.BoundaryElement.circleFourierMode_at_zero`, `PaperLib.BoundaryElement.wirtingerPlus`, `PaperLib.BoundaryElement.wirtingerMinus`, `PaperLib.BoundaryElement.helmholtzModeCoeff`: angular Fourier modes, Wirtinger operators $\partial_0 \pm \mathrm{i}\partial_1$, and modal coefficients.
- `PaperLib.BoundaryElement.deriv_circleFourierMode_sub_mul_div`, `PaperLib.BoundaryElement.deriv_circleFourierMode_add_mul_div`: Wirtinger raising and lowering recurrences on punctured intervals.
- `PaperLib.BoundaryElement.circleFourierMode_zero_eq_besselJ`, `PaperLib.BoundaryElement.circleFourierMode_eq_besselJ`, `PaperLib.BoundaryElement.circleFourierMode_besselODE`, `PaperLib.BoundaryElement.hasSum_circleFourierMode_of_contDiffOn`: Lyapunov energy uniqueness at order zero, full integer-order Bessel characterization, Bessel ODE, and convergent expansion on open disks.
- `PaperLib.BoundaryElement.helmholtzModeCoeff_planeWave`, `PaperLib.BoundaryElement.hasSum_circleFourierMode_planeWave`: modal coefficients and Jacobi–Anger expansion for planar Helmholtz plane waves $x \mapsto e^{\mathrm{i} k x_0}$.

**Literature-linked results**

- *theorem, close match* — Wirtinger raising/lowering recurrences, integer-order Bessel characterization of Helmholtz angular modes, and convergent Bessel-multipole and plane-wave Jacobi-Anger expansions on disks. (26 declarations; Colton & Kress 2012; Klöckner, Barnett, Greengard & O'Neil 2013)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*; [Klöckner, Barnett, Greengard & O'Neil 2013](https://doi.org/10.1016/j.jcp.2013.06.027), *Quadrature by expansion: A new method for the evaluation of layer potentials*


### Anisotropic Space-Time Sobolev Spaces and Dual Norms on Surfaces

`PaperLib.NumericalAnalysis.BoundaryElement.AnisotropicSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/AnisotropicSobolev.lean) · 30 public theorems · 8 definitions · 833 lines

Flags: 1 formalization caveat

Analytic infrastructure for space-time boundary element and discontinuous Galerkin discretizations on shape-regular two-dimensional surface triangulations in `EuclideanSpace ℝ (Fin 3)`:

1. **One-dimensional reference tent-bubble polynomial bounds**: `L^2` bubble inverse inequality and Lipschitz stability on `Polynomial.degreeLE ℝ p_t` with respect to `refTent1D` on `[0, 1]`.
2. **Anisotropic space-time Slobodeckij norms and dual norm**: `ℝ≥0∞`-guarded space-time `L^2`, spatial `H^{1/2}`, and temporal `H^{1/4}` squared seminorms, the space `MemAnisotropicH1214` with norm `anisotropicH1214Norm`, and the dual norm `anisotropicHNeg12Neg14Norm` with `L^2` pairing, contractive `L^2` embedding, seminorm algebra, exact constant-function evaluation, and unit-cube boundary calibration.

**Main declarations**

- **1D tent-bubble bounds**: `BoundaryElement.exists_refTent1D_poly_bounds`.
- **Anisotropic `H^{1/2, 1/4}` and `H^{-1/2, -1/4}` norms**: `BoundaryElement.eSpaceTimeL2NormSq`, `BoundaryElement.spaceTimeL2Norm`, `BoundaryElement.eSurfaceSlobodeckijH12Sq`, `BoundaryElement.eTimeSlobodeckijH14Sq`, `BoundaryElement.eAnisotropicH1214NormSq`, `BoundaryElement.MemAnisotropicH1214`, `BoundaryElement.anisotropicH1214Norm`, `BoundaryElement.anisotropicHNeg12Neg14Norm`, `BoundaryElement.abs_integral_mul_le_anisotropicHNeg12Neg14Norm`, `BoundaryElement.anisotropicHNeg12Neg14Norm_le_spaceTimeL2Norm`, `BoundaryElement.spaceTimeL2Norm_const`, `BoundaryElement.anisotropicHNeg12Neg14Norm_const`, `BoundaryElement.anisotropicHNeg12Neg14Norm_unitCubeSurfaceTriangulation_one`.

**Literature-linked results**

- *theorem, close match* — Reference 1D tent-bubble polynomial bounds, L^2-duality pairing inequality, contractive L^2 embedding, and seminorm algebra for H^{1/2, 1/4}(Gamma x I). (30 declarations; Bamberger & Ha Duong 1986; McLean 2000; Steinbach 2007)

**Sources**: [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*; [McLean 2000](https://openalex.org/W1602383637), *Strongly Elliptic Systems and Boundary Integral Equations*; [Bamberger & Ha Duong 1986](https://doi.org/10.1002/mma.1670080127), *Formulation variationnelle espace‐temps pour le calcul par potentiel retardé de la diffraction d'une onde acoustique (I)*


### Annular Green Flux Theorem and Modified Helmholtz Green's Third Identities

`PaperLib.NumericalAnalysis.BoundaryElement.AnnulusGreenIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/AnnulusGreenIdentity.lean) · 11 public theorems · 2 definitions · 1,163 lines

This module establishes the annular flux-divergence form of Green's theorem for two nested simple closed absolutely continuous Jordan curves, Laplace Green's third identity on annular domains, modified Helmholtz Green's third identities on both Jordan and annular domains (under standard Lean axioms), and concrete non-vacuity witnesses on the unit disk and concentric annulus.

**Main declarations**

- **Annular Green flux and Laplace annular Green's third identity**: `BoundaryElement.green_ac_flux_annulus`, `BoundaryElement.integrableOn_planarNewtonianKernel_mul_laplacian_annulus`, `BoundaryElement.intervalIntegrable_greenBoundaryFlux_annulus`, `BoundaryElement.green_third_identity_annulus`.
- **Modified Helmholtz Green's third identities on Jordan and annular domains**: `BoundaryElement.integrableOn_planarModifiedHelmholtzKernel_mul_laplacian_sub`, `BoundaryElement.intervalIntegrable_modifiedHelmholtzGreenBoundaryFlux`, `BoundaryElement.green_third_identity_modifiedHelmholtz_jordan`, `BoundaryElement.green_third_identity_modifiedHelmholtz_annulus`.
- **Concrete non-vacuity witnesses**: `BoundaryElement.green_third_identity_modifiedHelmholtz_unitCircle_zero`, `BoundaryElement.green_third_identity_annulus_log_concentric`, `BoundaryElement.green_third_identity_modifiedHelmholtz_annulus_kernel_concentric`.

**Literature-linked results**

- *theorem, close match* — Annular AC Green flux theorem, Newtonian and modified Helmholtz kernel integrability, and planar Green's third identities on Jordan and annular domains. (11 declarations; Kress 1999; Steinbach 2007; Helsing & Ojala 2007)

**Sources**: [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*; [Helsing & Ojala 2007](https://doi.org/10.1016/j.jcp.2007.11.024), *On the evaluation of layer potentials close to their sources*


### Block-Triangular Algebra, Anti-Diagonal Inversion, and Limit Conditioning

`PaperLib.NumericalAnalysis.BoundaryElement.BlockConditioning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/BlockConditioning.lean) · 46 public theorems · 6 definitions · 574 lines

Reusable matrix-analytic infrastructure on `3 × 3` block decompositions `α₁ ⊕ α₂ ⊕ α₃` and low-frequency Euclidean condition-number convergence:

1. **`3 × 3` block-triangular and anti-triangular predicates**: `IsBlockLowerTri3` (`(1,2)`, `(1,3)`, and `(2,3)` blocks vanish), `IsBlockAntiUpperTri3` (`(2,3)`, `(3,2)`, and `(3,3)` blocks vanish), and `IsBlockAntiLowerTri3` (`(1,1)`, `(1,2)`, and `(2,1)` blocks vanish), with closure of `IsBlockLowerTri3` under addition, rectangular multiplication, and square inversion over any commutative ring.
2. **Canonical block-reversal witness and anti-triangular inversion duality**: the explicit block-reversal equivalence `blockRevEquiv3` and anti-diagonal swap matrix `antiDiagSwap` satisfy `antiDiagSwap * antiDiagSwapᵀ = 1`, `antiDiagSwapᵀ * antiDiagSwap = 1`, `IsBlockAntiUpperTri3 antiDiagSwap`, and `IsBlockAntiLowerTri3 antiDiagSwapᵀ`, providing a constructive invertible witness for arbitrary finite block index types `α₁, α₂, α₃` and yielding the inversion duality `IsBlockAntiUpperTri3 M ↔ IsBlockAntiLowerTri3 N` whenever `M * N = 1`.
3. **Swapped-block dimension obstruction**: over a field `K`, any matrix `M : Matrix (α₁ ⊕ α₂ ⊕ α₃) (β₁ ⊕ β₂ ⊕ β₃) K` with injective `M.vecMul` (or a right inverse `M * N = 1`) whose `(1,2)` and `(1,3)` blocks vanish satisfies `Fintype.card α₁ ≤ Fintype.card β₁`, ruling out block lower-triangularity when `Fintype.card β₁ < Fintype.card α₁`.
4. **Euclidean condition-number continuity and filter convergence**: `Matrix.l2CondNumber` is continuous at every invertible matrix `S₀` over `[RCLike 𝕜]`, so convergence `S a → S₀` along any filter (in particular as `ω → 0⁺`) implies eventual invertibility and convergence of `Matrix.l2CondNumber (S a)` to `Matrix.l2CondNumber S₀`.

**Main declarations**

- `BoundaryElement.IsBlockLowerTri3`, `BoundaryElement.IsBlockAntiUpperTri3`, `BoundaryElement.IsBlockAntiLowerTri3`, `BoundaryElement.IsBlockLowerTri3.add`, `BoundaryElement.IsBlockLowerTri3.mul`, `BoundaryElement.isBlockLowerTri3_inv_iff`.
- `BoundaryElement.blockRevEquiv3`, `BoundaryElement.antiDiagSwap`, `BoundaryElement.isBlockAntiUpperTri3_antiDiagSwap`, `BoundaryElement.isBlockAntiLowerTri3_transpose_antiDiagSwap`, `BoundaryElement.antiDiagSwap_mul_transpose`, `BoundaryElement.transpose_antiDiagSwap_mul`, `BoundaryElement.isUnit_antiDiagSwap`, `BoundaryElement.exists_isUnit_and_isBlockAntiUpperTri3`, `BoundaryElement.exists_mul_eq_one_and_isBlockAntiUpperTri3`, `BoundaryElement.isBlockAntiUpperTri3_iff_isBlockAntiLowerTri3_of_mul_eq_one`, `BoundaryElement.isBlockAntiLowerTri3_inv_of_isBlockAntiUpperTri3`.
- `BoundaryElement.card_le_of_isUnit_blockRowZero`, `BoundaryElement.not_isBlockLowerTri3_of_card_lt`, `BoundaryElement.card_le_of_mul_eq_one_blockRowZero`, `BoundaryElement.not_isBlockLowerTri3_of_mul_eq_one_of_card_lt`.
- `BoundaryElement.continuousAt_l2CondNumber_of_isUnit`, `BoundaryElement.eventually_isUnit_and_tendsto_l2CondNumber`, `BoundaryElement.tendsto_l2CondNumber_of_tendsto_isUnit`.

**Literature-linked results**

- *theorem, close match* — Closed-form block anti-triangular inversion via block reversal and asymptotic Euclidean condition-number convergence as omega -> 0+. (46 declarations; Golub & Van Loan 2013; Trefethen & Bau 1997)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*


### Low-Frequency Asymptotic Block-Scaling Calculus

`PaperLib.NumericalAnalysis.BoundaryElement.BlockScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/BlockScaling.lean) · 53 public theorems · 14 definitions · 786 lines

Tropical min-plus calculus for $\mathcal{O}(\omega^{p_{ij}})$ asymptotic block bounds as $\omega \to 0^+$ on $3 \times 3$ block matrices over $\mathbb{C}$ equipped with the $\ell^2$ operator norm.

**Main declarations**

- `BoundaryElement.l2OpNorm`, `BoundaryElement.l2OpNorm_mul_le`, `BoundaryElement.l2OpNorm_mulVec_le`, `BoundaryElement.norm_entry_le_l2OpNorm`.
- `BoundaryElement.block300`..`BoundaryElement.block322`, `BoundaryElement.block3Norm`, `BoundaryElement.block3Norm_def`, `BoundaryElement.blockDiag3`.
- `BoundaryElement.block3Norm_mul_le`, `BoundaryElement.block3Norm_blockDiag3_mul`, `BoundaryElement.block3Norm_mul_blockDiag3`, `BoundaryElement.block3Norm_blockDiag3_of_ne`, `BoundaryElement.block3Norm_blockDiag3_diag_le`.
- `BoundaryElement.tropicalMul3`, `BoundaryElement.HasBlockScaling3`, `BoundaryElement.HasBlockScaling3.mono`, `BoundaryElement.HasBlockScaling3.const`, `BoundaryElement.HasBlockScaling3.zero`, `BoundaryElement.HasBlockScaling3.add`, `BoundaryElement.HasBlockScaling3.sub`, `BoundaryElement.HasBlockScaling3.neg`, `BoundaryElement.HasBlockScaling3.smul`, `BoundaryElement.HasBlockScaling3.smul_zpow`, `BoundaryElement.HasBlockScaling3.mul`, `BoundaryElement.HasBlockScaling3.const_blockLowerTri_mul`, `BoundaryElement.HasBlockScaling3.const_blockAntiLowerTri_mul`, `BoundaryElement.HasBlockScaling3.blockDiag3_mul`, `BoundaryElement.HasBlockScaling3.mul_blockDiag3`, `BoundaryElement.HasBlockScaling3.blockDiag3`, `BoundaryElement.HasBlockScaling3.tendsto_zero_of_pos`, `BoundaryElement.HasBlockScaling3.tendsto_of_pos`.

**Literature-linked results**

- *theorem, close match* — Submultiplicativity of l2OpNorm and closure of HasBlockScaling3 under addition, scalar/diagonal rescaling, and tropical matrix multiplication as omega -> 0+. (53 declarations; Golub & Van Loan 2013; Colton & Kress 2012)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*


### Low-Frequency Block-Vector and $2 \times 2$ Block-Scaling Calculus

`PaperLib.NumericalAnalysis.BoundaryElement.BlockVectorScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/BlockVectorScaling.lean) · 55 public theorems · 11 definitions · 754 lines

Extension of `PaperLib.NumericalAnalysis.BoundaryElement.BlockScaling` to $2 \times 2$ block matrices of $3 \times 3$ block matrices, $3$-block complex vectors, and $2$-block vectors of $3$-block complex vectors.

**Main declarations**

- `BoundaryElement.HasBlockScaling3.const_blockAntiUpperTri_mul`.
- `BoundaryElement.block2`, `block2_def`, `block2_zero_zero`..`block2_one_one`, `block2_fromBlocks_mul`, `block2_mul_fromBlocks`, `blockDiag2x3`, `blockDiag2x3_def`, `HasBlockScaling2x3`, `hasBlockScaling2x3_def`, `hasBlockScaling2x3_iff`, `HasBlockScaling2x3.mono`, `.add`, `.sub`, `.const_diagBlockLowerTri_mul`, `.blockDiag2x3_mul`, `.mul_blockDiag2x3`, `.blockDiag2x3`, `.tendsto_of_pos`.
- `BoundaryElement.vecBlock30`..`32`, `vecBlock30_apply`..`32_apply`, `vecBlock3Norm`, `vecBlock3Norm_def`, `tropicalMulVec3`, `tropicalMulVec3_def`, `tropicalMulVec3_apply`, `vecBlock3Norm_nonneg`, `vecBlock3Norm_zero`, `vecBlock3Norm_neg`, `vecBlock3Norm_add_le`, `vecBlock3Norm_smul`, `vecBlock3Norm_mulVec_le`, `vecBlock3Norm_blockDiag3_mulVec`.
- `BoundaryElement.HasVecScaling3`, `hasVecScaling3_def`, `hasVecScaling3_iff`, `HasVecScaling3.mono`, `.const`, `.add`, `.mulVec`, `.blockDiag3_mulVec`, `.const_blockLowerTri_mulVec`, `.const_blockAntiLowerTri_mulVec`, `.tendsto_of_pos`.
- `BoundaryElement.vecBlock2`, `vecBlock2_def`, `vecBlock2_zero`, `vecBlock2_one`, `vecBlock2_fromBlocks_mulVec`, `vecBlock2_mulVec`, `HasVecScaling2x3`, `hasVecScaling2x3_def`, `hasVecScaling2x3_iff`, `HasVecScaling2x3.mono`, `.add`, `.mulVec`, `.blockDiag2x3_mulVec`, `.const_diagBlockLowerTri_mulVec`, `.tendsto_of_pos`.

**Literature-linked results**

- *theorem, close match* — Asymptotic scaling propagation across 2x2 coupled 3x3 block products, constant anti-upper-triangular preconditioning factors, and block matrix-vector actions. (55 declarations; Golub & Van Loan 2013; Colton & Kress 2012)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*


### Parametrized Boundary Sobolev Functionals and Stabilized Coercive Forms

`PaperLib.NumericalAnalysis.BoundaryElement.BoundarySobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/BoundarySobolev.lean) · 92 public theorems · 19 definitions · 923 lines

Flags: 1 formalization caveat

Layer 3 infrastructure for two-dimensional boundary element methods on parametrized planar curves $\gamma : \mathbb{R} \to \mathbb{R}^2$ (`EuclideanSpace ℝ (Fin 2)`):

1. **Parametrized boundary $L^2$, $H^1$, and Sobolev–Slobodeckij $H^{1/2}$ functionals**: weighted arclength inner product `boundaryL2Inner`, local and interval $L^2$ squared norms `boundaryL2NormSqOn` / `boundaryL2NormSq`, boundary mean `boundaryMeanL2`, squared $H^1(\Gamma)$ norm `boundaryH1NormSq` (with its chain-rule identity via `arclengthDerivParam`), the $H^1(\Gamma) \hookrightarrow C^0(\Gamma)$ oscillation bound `oscillation_comp_curve_le_integral_abs_deriv`, and the Slobodeckij kernel, local/cross/global seminorms, scaling, subset monotonicity, and two-subset **union-additivity** `slobodeckijSeminormSqOn_union_eq` used by the Faermann estimator.
2. **Support-restricted ($\widetilde{H}$) and zero-mean ($H_0$) boundary spaces**: `MemTildeBoundarySpace`, `tildeBoundarySubmodule`, `MemZeroMeanBoundarySpace`, `zeroMeanBoundarySubspace`, and direct-sum decomposition `E = ker μ ⊕ ℝ ∙ e₀` via `zeroMeanProjection`, `eq_zeroMeanProjection_add_smul`, uniqueness, and idempotence.
3. **Stabilized coercive bilinear forms bridged to `IsCoercive`, `FiniteElement.Galerkin`, and `Matrix.galerkinStiffness`**: bundled `stabilizedForm B μ α (u, v) = B u v + α * μ u * μ v`, symmetry preservation, full-space coercivity `isCoercive_stabilizedForm`, automatic zero-mean Galerkin property `mean_galerkinSolution_stabilizedForm_eq_zero`, unstabilized variational identity `apply_galerkinSolution_stabilizedForm_eq`, and SPD / invertibility stiffness matrix bridge.

**Main declarations**

- **Boundary $L^2$, $H^1$, and Slobodeckij $H^{1/2}$ functionals**: `BoundaryElement.boundaryL2Inner`, `BoundaryElement.boundaryL2NormSqOn`, `BoundaryElement.boundaryL2NormSq`, `BoundaryElement.boundaryMeanL2`, `BoundaryElement.boundaryH1NormSq`, `BoundaryElement.boundaryH1NormSq_eq_add_arclengthDerivParam`, `BoundaryElement.oscillation_comp_curve_le_integral_abs_deriv`, `BoundaryElement.slobodeckijKernel`, `BoundaryElement.slobodeckijIntegrand`, `BoundaryElement.slobodeckijSeminormSqOn`, `BoundaryElement.slobodeckijCrossIntegral`, `BoundaryElement.slobodeckijSeminormSq`, `BoundaryElement.boundaryHHalfNormSq`, `BoundaryElement.slobodeckijSeminormSqOn_union_eq`, `BoundaryElement.slobodeckijSeminormSq_split_eq`.
- **Support-restricted and zero-mean boundary spaces**: `BoundaryElement.MemTildeBoundarySpace`, `BoundaryElement.tildeBoundarySubmodule`, `BoundaryElement.MemZeroMeanBoundarySpace`, `BoundaryElement.zeroMeanBoundarySubspace`, `BoundaryElement.zeroMeanProjection`, `BoundaryElement.eq_zeroMeanProjection_add_smul`, `BoundaryElement.coeff_eq_div_of_eq_add_smul`, `BoundaryElement.eq_zeroMeanProjection_of_eq_add_smul`, `BoundaryElement.isCompl_zeroMeanBoundarySubspace_span`.
- **Stabilized coercive forms and Galerkin / stiffness bridge**: `BoundaryElement.stabilizedForm`, `BoundaryElement.isCoercive_stabilizedForm_of_add_sq`, `BoundaryElement.isCoercive_stabilizedForm`, `BoundaryElement.mean_galerkinSolution_stabilizedForm_eq_zero`, `BoundaryElement.apply_galerkinSolution_stabilizedForm_eq`, `BoundaryElement.galerkinStiffness_stabilizedForm_eq`, `BoundaryElement.posDef_galerkinStiffness_stabilizedForm`, `BoundaryElement.isUnit_galerkinStiffness_stabilizedForm`, `BoundaryElement.exists_stabilizedForm_galerkin_witness`, `BoundaryElement.exists_not_isCoercive_unstabilized_witness`.

**Literature-linked results**

- *theorem, close match* — Symmetry, nonnegativity, Poincare/mean-projection decompositions, and stabilized coercivity properties of parametrized boundary Sobolev functionals. (92 declarations; Steinbach 2007; McLean 2000; Costabel 1988; Yan & Sloan 1988)

**Sources**: [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*; [McLean 2000](https://openalex.org/W1602383637), *Strongly Elliptic Systems and Boundary Integral Equations*; [Kufner 1985](https://openalex.org/W1537887709), *Weighted Sobolev Spaces*; [Costabel 1988](https://doi.org/10.1137/0519043), *Boundary Integral Operators on Lipschitz Domains: Elementary Results*; [Yan & Sloan 1988](https://doi.org/10.1216/jie-1988-1-4-549), *On integral equations of the first kind with logarithmic kernels*


### Calderón Boundary Integral Forms and Trace Identities

`PaperLib.NumericalAnalysis.BoundaryElement.CalderonForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/CalderonForm.lean) · 21 public theorems · 3 definitions · 455 lines

Abstract Hilbert- and Banach-space theory of the multitrace Calderón boundary integral forms associated with the single-layer operator $V : H^{-1/2}(\Gamma) \to H^{1/2}(\Gamma)$, double-layer operator $K : H^{1/2}(\Gamma) \to H^{1/2}(\Gamma)$, adjoint double-layer operator $K' : H^{-1/2}(\Gamma) \to H^{-1/2}(\Gamma)$, and hypersingular operator $D : H^{1/2}(\Gamma) \to H^{-1/2}(\Gamma)$ under a continuous bilinear duality pairing $\langle \cdot, \cdot \rangle_\Gamma : H^{-1/2}(\Gamma) \times H^{1/2}(\Gamma) \to \mathbb{R}$.

**Main declarations**

- `BoundaryElement.traceProductNorm`: product trace norm $\lvert\!\lvert\!\lvert (\lambda, w) \rvert\!\rvert\!\rvert = \|\lambda\|_{H^{-1/2}} + \|w\|_{H^{1/2}}$.
- `BoundaryElement.skewCalderonForm`: skew-symmetric multitrace Calderón bilinear form $\tilde{\mathcal{C}}[(\lambda, w), (\mu, v)]$.
- `BoundaryElement.fullCalderonForm`: full multitrace Calderón bilinear form $\mathcal{C}[(\lambda, w), (\mu, v)]$.
- `BoundaryElement.skewCalderonForm_eq_half_pairing` and `BoundaryElement.fullCalderonForm_eq_pairing`: trace identities for exact Cauchy data $(\lambda, w)$ satisfying the interior Calderón relations.
- `BoundaryElement.skewCalderonForm_self`: diagonal cancellation of off-diagonal double-layer terms by adjointness $\langle K'\mu, v \rangle = \langle \mu, Kv \rangle$.
- `BoundaryElement.abs_skewCalderonForm_le` and `BoundaryElement.abs_fullCalderonForm_le`: uniform continuity estimates in `BoundaryElement.traceProductNorm`.
- `BoundaryElement.skewCalderonForm_coercive_on_zeroMean`: coercivity of $\tilde{\mathcal{C}}$ on $H^{-1/2}(\Gamma) \times H_*^{1/2}(\Gamma)$ from ellipticity of $V$ and mean-zero ellipticity of $D$.
- `BoundaryElement.exists_coercive_skewCalderonForm_witness`: non-vacuity witness on $\mathbb{R} \times \mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Product trace norm equivalences, skew-symmetry cancellation on the diagonal, and coercive Gårding/ellipticity identities for fullCalderonForm. (21 declarations; Steinbach 2007; McLean 2000; Costabel 1988)

**Sources**: [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*; [McLean 2000](https://openalex.org/W1602383637), *Strongly Elliptic Systems and Boundary Integral Equations*; [Costabel 1988](https://doi.org/10.1137/0519043), *Boundary Integral Operators on Lipschitz Domains: Elementary Results*


### Dörfler Bulk-Chasing Marking for Adaptive Boundary Element Methods

`PaperLib.NumericalAnalysis.BoundaryElement.DoerflerMarking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/DoerflerMarking.lean) · 15 public theorems · 3 definitions · 186 lines

This file develops Dörfler bulk-chasing marking for adaptive boundary element and finite element loops:

- Squared aggregated error estimator `totalEstimatorSq η S = ∑ i ∈ S, (η i) ^ 2` with nonnegativity, subset monotonicity, and vanishing characterization.
- Dörfler marking criterion `SatisfiesDoerflerMarking θ η M` with upward monotonicity in `M`, downward monotonicity in `θ`, and universal feasibility of `Finset.univ` for every `θ ≤ 1`.
- Minimal-cardinality Dörfler marking `IsMinimalDoerflerMarking θ η M` and existence theorem `exists_isMinimalDoerflerMarking` for every finite index type and threshold `θ ≤ 1`.
- Sharp positive and negative witnesses on `Fin 3`.

**Main declarations**

- `BoundaryElement.totalEstimatorSq`, `BoundaryElement.totalEstimatorSq_nonneg`, `BoundaryElement.totalEstimatorSq_mono`, `BoundaryElement.totalEstimatorSq_eq_zero_iff`.
- `BoundaryElement.SatisfiesDoerflerMarking`, `BoundaryElement.SatisfiesDoerflerMarking.mono_subset`, `BoundaryElement.SatisfiesDoerflerMarking.mono_theta`, `BoundaryElement.satisfiesDoerflerMarking_univ`.
- `BoundaryElement.IsMinimalDoerflerMarking`, `BoundaryElement.exists_isMinimalDoerflerMarking`.
- `BoundaryElement.isMinimalDoerflerMarking_fin3_witness`, `BoundaryElement.not_satisfiesDoerflerMarking_fin3_witness`.

**Literature-linked results**

- *theorem, exact match* — Subset and threshold monotonicity of SatisfiesDoerflerMarking, universal feasibility for theta &lt;= 1, and existence of minimal-cardinality Dorfler marked sets. (15 declarations; Dörfler 1996; Steinbach 2007)

**Sources**: [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*; [Dörfler 1996](https://doi.org/10.1137/0733054), *A Convergent Adaptive Algorithm for Poisson’s Equation*


### Surface Measure and Divergence Theorem on Flat 3D Polygonal Patches

`PaperLib.NumericalAnalysis.BoundaryElement.FlatPolygonIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/FlatPolygonIntegral.lean) · 43 public theorems · 11 definitions · 1,168 lines

This module develops the 3D Euclidean geometry, surface Hausdorff measure pullback, and 2D Gauss surface divergence theorem for flat polygonal boundary elements embedded in `ℝ³`.

**Main definitions**

- `BoundaryElement.RightHandedFrame3D`: an orthonormal right-handed frame `(e₁, e₂, normal)` in `EuclideanSpace ℝ (Fin 3)` with `e₁ × e₂ = normal`.
- `BoundaryElement.polygonalLoop`: a piecewise-linear closed planar polygonal loop on `[0, n]` visiting `n` complex vertices at integer times.
- `BoundaryElement.FlatPolygonPatch`: an oriented simple flat polygonal patch in `EuclideanSpace ℝ (Fin 3)` parameterized by a `RightHandedFrame3D`, an origin, and a positively oriented simple `n`-gon in `ℂ`.

**Main results**

- `BoundaryElement.absolutelyContinuousOnInterval_polygonalLoop`: `polygonalLoop` is absolutely continuous on `[0, n]`.
- `BoundaryElement.euclideanHausdorffMeasure_complex_eq_volume`: two-dimensional Euclidean Hausdorff measure on `ℂ` coincides with Lebesgue volume.
- `BoundaryElement.setIntegral_flatPolygonPatch_surface3D`: surface integrals over `P.surface3D` against two-dimensional Euclidean Hausdorff measure pull back to Lebesgue integrals over `P.interior2D`.
- `BoundaryElement.integral_surfaceDiv_flatPolygonPatch` and `BoundaryElement.integral_surfaceDiv_complex_flatPolygonPatch`: real and complex 2D Gauss surface divergence theorems on `FlatPolygonPatch`.
- `BoundaryElement.exists_flatPolygonPatch_unitSquare`: non-degeneracy witness realizing the unit square in the `xy`-plane as a `FlatPolygonPatch 4`.
- All proofs use standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Literature-linked results**

- *theorem, close match* — Frame cross-product identities, AC regularity of polygonal loops, isometric Hausdorff surface-measure pullback, and Gauss divergence theorem on flat 3D polygons. (43 declarations; Steinbach 2007; Bebendorf 2000)

**Sources**: [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*; [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Bebendorf 2000](https://doi.org/10.1007/pl00005410), *Approximation of boundary element matrices*


### Planar Helmholtz Graf Addition Theorem and QBX Multipole Expansions

`PaperLib.NumericalAnalysis.BoundaryElement.GrafMultipole` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/GrafMultipole.lean) · 18 public theorems · 1 definitions · 1,012 lines

Reusable infrastructure for 2D Helmholtz boundary integral equations and Quadrature by Expansion (QBX) on `EuclideanSpace ℝ (Fin 2)` ($\Delta u + k^2 u = 0$), building on `PaperLib.NumericalAnalysis.BoundaryElement.AngularModes` and `PaperLib.NumericalAnalysis.BoundaryElement.HelmholtzKernel`.

**Main declarations**

- `BoundaryElement.outgoingHelmholtzMultipole_neg`: parity reflection `outgoingHelmholtzMultipole n k (-z) = (-1)^n * outgoingHelmholtzMultipole n k z`.
- `BoundaryElement.outgoingHelmholtzMultipole_sub_hasSum`, `BoundaryElement.outgoingHelmholtzMultipole_sub_hasSum_center`, `BoundaryElement.outgoingHelmholtzMultipole_sub_left_hasSum_center`: Graf addition theorem for general integer-order outgoing cylindrical wavefunctions centered at `0` and at arbitrary `c : EuclideanSpace ℝ (Fin 2)`.
- `BoundaryElement.hankelH1Int_zero_norm_sub_hasSum`, `BoundaryElement.helmholtzSingleKernel_hasSum`, `BoundaryElement.hankelH1Int_one_normal_hasSum`, `BoundaryElement.helmholtzDoubleKernel_hasSum`: Graf expansions for the single-layer and normal-derivative double-layer Helmholtz kernels.
- `BoundaryElement.intervalIntegral_hankelH1Int_zero_hasSum`, `BoundaryElement.intervalIntegral_hankelH1Int_one_normal_hasSum`, `BoundaryElement.helmholtzSingleLayerPotential_hasSum_qbx`, `BoundaryElement.helmholtzDoubleLayerPotential_hasSum_qbx`: termwise integral interchange for `IntervalIntegrable` densities on compact curves, yielding convergent QBX local cylindrical expansions of `helmholtzSingleLayerPotential` and `helmholtzDoubleLayerPotential`.
- `BoundaryElement.hankelH1Int_zero_norm_sub_witness`, `BoundaryElement.intervalIntegral_hankelH1Int_zero_circle_witness`, `BoundaryElement.helmholtzSingleLayerPotential_qbx_witness`, `BoundaryElement.helmholtzDoubleLayerPotential_qbx_witness`: concrete non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Center-shifted Graf addition formulas for H_0^(1) and normal-derivative H_1^(1) kernels, compact-curve series interchange, and convergent QBX local expansions for 2D Helmholtz single- and double-layer potentials. (18 declarations; Klöckner, Barnett, Greengard & O'Neil 2013; Colton & Kress 2012)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Klöckner, Barnett, Greengard & O'Neil 2013](https://doi.org/10.1016/j.jcp.2013.06.027), *Quadrature by expansion: A new method for the evaluation of layer potentials*


### Planar Green's Third Identity and Complex Layer-Potential Recurrences

`PaperLib.NumericalAnalysis.BoundaryElement.GreenThirdIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/GreenThirdIdentity.lean) · 41 public theorems · 6 definitions · 1,281 lines

Layer 3 infrastructure establishing Planar Green's Third Identity on bounded Jordan domains enclosed by simple closed absolutely continuous curves, its isometric Euclidean bridge to `BoundaryElement.singleLayerKernel` and `BoundaryElement.doubleLayerKernel`, and the Helsing–Ojala complex layer-potential identities and $O(1)$-per-degree contour recurrences for monomial Cauchy and logarithmic layer potentials.

**Main declarations**

- **Euclidean–complex linear isometry and Green boundary flux**: `BoundaryElement.toComplexLinearIsometryEquiv`, `BoundaryElement.curveSpeed_smul_outerUnitNormalParam`, `BoundaryElement.greenBoundaryFlux`, `BoundaryElement.greenBoundaryFlux_eq_fderiv_neg_I_mul`, `BoundaryElement.greenBoundaryFlux_toComplex_eq`.
- **Planar Green's Third Identity on simple closed AC Jordan domains**: `BoundaryElement.integrableOn_planarNewtonianKernel_mul_laplacian`, `BoundaryElement.intervalIntegrable_greenBoundaryFlux`, `BoundaryElement.green_third_identity_jordan`.
- **Helsing–Ojala complex layer-potential kernel identities**: `BoundaryElement.doubleLayerKernel_clockwiseRot2D_eq_re_div`, `BoundaryElement.doubleLayerKernel_mul_speed_eq_re_div`, `BoundaryElement.intervalIntegral_doubleLayerKernel_eq_neg_re`, `BoundaryElement.singleLayerKernel_eq_neg_re_log`, `BoundaryElement.intervalIntegral_neg_singleLayerKernel_eq_re`.
- **Monomial Cauchy and logarithmic contour recurrences**: `BoundaryElement.monomialCauchyContour`, `BoundaryElement.monomialCauchyContour_zero_eq_log_sub`, `BoundaryElement.monomialCauchyContour_zero_eq_log_sub_of_contDiffOn`, `BoundaryElement.monomialCauchyContour_succ`, `BoundaryElement.monomialCauchyContour_succ_of_contDiffOn`, `BoundaryElement.monomialCauchyContour_eq_binomial_sum`, `BoundaryElement.monomialLogContour`, `BoundaryElement.monomialLogContour_eq`, `BoundaryElement.monomialLogContour_complexLog_eq`, `BoundaryElement.monomialLogContour_complexLog_eq_of_contDiffOn`.
- **Non-vacuity witnesses**: `BoundaryElement.green_third_identity_unitCircle_zero`, `BoundaryElement.green_third_identity_unitCircle_two`, `BoundaryElement.integral_greenBoundaryFlux_const_one_unitCircle_zero`, `BoundaryElement.integral_greenBoundaryFlux_const_one_unitCircle_two`, `BoundaryElement.monomialCauchyContour_unitSegment_neg_one_zero`, `BoundaryElement.monomialCauchyContour_unitSegment_neg_one_one`, `BoundaryElement.monomialLogContour_unitSegment_neg_one_zero`.

**Literature-linked results**

- *theorem, exact match* — Planar Green's third identity on AC Jordan domains, Helsing-Ojala complex representations of single- and double-layer kernels, and exact two-term/integration-by-parts recurrences for monomial Cauchy and logarithmic contours. (41 declarations; Helsing & Ojala 2007; Kress 1999; Steinbach 2007)

**Sources**: [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*; [Helsing & Ojala 2007](https://doi.org/10.1016/j.jcp.2007.11.024), *On the evaluation of layer potentials close to their sources*


### Two-Dimensional Helmholtz Boundary Integral Kernels and Colton--Kress Splitting

`PaperLib.NumericalAnalysis.BoundaryElement.HelmholtzKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/HelmholtzKernel.lean) · 69 public theorems · 15 definitions · 958 lines

Flags: 2 formalization caveats

Reusable infrastructure for 2D Helmholtz BEM ($\Delta u + k^2 u = 0$ on `EuclideanSpace ℝ (Fin 2)`): outgoing single/double-layer kernels (`helmholtzSingleKernel`, `helmholtzDoubleKernel`), globally real-analytic even Bessel cofactors and Colton--Kress logarithmic splittings, off-curve $C^\infty$ regularity and PDEs for layer potentials, and concrete off-diagonal and `unitCircleCurve` witnesses.

**Main declarations**

- `BoundaryElement.helmholtzSingleKernel`, `BoundaryElement.helmholtzDoubleKernel`, `BoundaryElement.helmholtzSingleKernel_eq_helmholtzFundSol`, `BoundaryElement.helmholtzDoubleKernel_eq_fderiv_right`, `BoundaryElement.laplacian_helmholtzSingleKernel_add_sq_eq_zero`, `BoundaryElement.laplacian_helmholtzDoubleKernel_add_sq_eq_zero`.
- `BoundaryElement.besselJZeroSq`, `BoundaryElement.besselJOneDivSq`, `BoundaryElement.besselYZeroSeriesSq`, `BoundaryElement.besselYOneDivSq`, `BoundaryElement.analyticOnNhd_besselJZeroSq`, `BoundaryElement.analyticOnNhd_besselJOneDivSq`, `BoundaryElement.analyticOnNhd_besselYZeroSeriesSq`, `BoundaryElement.analyticOnNhd_besselYOneDivSq`.
- `BoundaryElement.helmholtzSingleLogFactor`, `BoundaryElement.helmholtzSingleSmoothPart`, `BoundaryElement.helmholtzDoubleLogFactor`, `BoundaryElement.helmholtzDoubleSmoothPart`, `BoundaryElement.helmholtzSingleKernel_eq_coltonKress`, `BoundaryElement.helmholtzDoubleKernel_eq_coltonKress`, `BoundaryElement.analyticOnNhd_helmholtzSingleLogFactor`, `BoundaryElement.analyticOnNhd_helmholtzSingleSmoothPart`, `BoundaryElement.analyticOnNhd_helmholtzDoubleLogFactor`, `BoundaryElement.analyticOnNhd_helmholtzDoubleSmoothPart`.
- `BoundaryElement.helmholtzSingleLayerPotential`, `BoundaryElement.helmholtzDoubleLayerPotential`, `BoundaryElement.contDiffOn_helmholtzSingleLayerPotential`, `BoundaryElement.laplacian_helmholtzSingleLayerPotential_add_sq_eq_zero`, `BoundaryElement.contDiffOn_helmholtzDoubleLayerPotential`, `BoundaryElement.laplacian_helmholtzDoubleLayerPotential_add_sq_eq_zero`.

**Literature-linked results**

- *theorem, exact match* — Analyticity of even Bessel cofactors, exact Colton-Kress logarithmic kernel splittings, Frechet derivative relations, and off-curve Helmholtz PDE satisfaction. (69 declarations; Colton & Kress 2012; Kress 1999)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*


### Three-Dimensional Helmholtz Fundamental Solution and Low-Frequency Remainder Bounds

`PaperLib.NumericalAnalysis.BoundaryElement.HelmholtzKernel3D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/HelmholtzKernel3D.lean) · 41 public theorems · 7 definitions · 731 lines

Flags: 6 formalization caveats

This module develops the three-dimensional Helmholtz fundamental solution $G^{(\kappa)}(x, y) = e^{-i\kappa \|x - y\|} / (4\pi \|x - y\|)$ on $\mathbb{R}^3$, its static Laplace limit $G^{(0)}$, its static-extracted dynamic remainder $G_{\mathrm{ext}}^{(\kappa)}$, exact classical spatial gradients away from the diagonal $x = y$, and sharp uniform low-frequency remainder and Taylor bounds under standard Lean axioms.

**Main declarations**

- `BoundaryElement.helmholtzGreen`, `BoundaryElement.staticGreen`, `BoundaryElement.extractedGreen`, `BoundaryElement.helmholtzGreen_sub_staticGreen`.
- `BoundaryElement.extractedGradFactor`, `BoundaryElement.helmholtzGreenGrad`, `BoundaryElement.staticGreenGrad`, `BoundaryElement.extractedGreenGrad`, `BoundaryElement.helmholtzGreenGrad_sub_staticGreenGrad`.
- `BoundaryElement.classicalGradScalar3C_helmholtzGreen`, `BoundaryElement.classicalGradScalar3C_staticGreen`, `BoundaryElement.classicalGradScalar3C_extractedGreen`.
- `BoundaryElement.hasDerivAt_extractedGradFactor`, `BoundaryElement.norm_extractedGradFactor_le`, `BoundaryElement.norm_extractedGradFactor_sub_half_sq_le`, `BoundaryElement.norm_helmholtzGradFactor_taylor_le`, `BoundaryElement.norm_extractedGreenGrad_le`, `BoundaryElement.norm_extractedGreenGrad_le_all`, `BoundaryElement.norm_helmholtzGreenGrad_taylor_le`, `BoundaryElement.isBigO_extractedGreenGrad_sq`, `BoundaryElement.isBigO_inv_I_kappa_smul_extractedGreenGrad`, `BoundaryElement.isBigO_extractedGreenGrad_sq_wavenumber`, `BoundaryElement.isBigO_inv_I_kappa_smul_extractedGreenGrad_wavenumber`.

**Literature-linked results**

- *theorem, close match* — Static-extraction identities, classical spatial gradient formulas away from x = y, and sharp uniform O(kappa^2) low-frequency bounds on the extracted Green gradient. (39 declarations; Colton & Kress 2012; Steinbach 2007)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*; [Hackbusch & Nowak 1989](https://doi.org/10.1007/bf01396324), *On the fast matrix multiplication in the boundary element method by panel clustering*


### Space-Time Boundary Element Discrete Inverse Inequalities and Sharpness

`PaperLib.NumericalAnalysis.BoundaryElement.InverseInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/InverseInequality.lean) · 11 public theorems · 1 definitions · 1,375 lines

Analytic infrastructure proving the spatial `H^{1/2}` and temporal `H^{1/4}` Slobodeckij bounds for cellwise tent-bubble test functions, the scale-free and fixed-horizon discrete `L^2`--`H^{-1/2, -1/4}` inverse inequalities on shape-regular surface triangulations, and the rescaled unit-cube sharpness counterexample demonstrating necessity of the `+ 1` term (or a finite time-horizon bound).

**Main declarations**

- **Discrete `L^2`--`H^{-1/2, -1/4}` inverse inequalities**: `BoundaryElement.exists_spaceTime_inverse_inequality_scaleFree`, `BoundaryElement.exists_spaceTime_inverse_inequality_fixedHorizon`.
- **Rescaled unit-cube sharpness**: `BoundaryElement.scaledUnitCubeSurfaceTriangulation`, `BoundaryElement.meshWidth_scaledUnitCubeSurfaceTriangulation`, `BoundaryElement.surfaceMeasure_real_univ_scaledUnitCubeSurfaceTriangulation`, `BoundaryElement.not_exists_uniform_spaceTime_inverse_without_horizon`.

**Literature-linked results**

- *theorem, close match* — Scale-free and fixed-horizon discrete L^2--H^{-1/2, -1/4} space-time BEM inverse inequalities via tent-bubble test functions and rescaled unit-cube sharpness counterexample. (11 declarations; Bamberger & Ha Duong 1986; Steinbach 2007; McLean 2000)

**Sources**: [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*; [McLean 2000](https://openalex.org/W1602383637), *Strongly Elliptic Systems and Boundary Integral Equations*; [Bamberger & Ha Duong 1986](https://doi.org/10.1002/mma.1670080127), *Formulation variationnelle espace‐temps pour le calcul par potentiel retardé de la diffraction d'une onde acoustique (I)*


### Three-Dimensional Laplace Boundary Integral Kernels and Surface Layer Potentials

`PaperLib.NumericalAnalysis.BoundaryElement.Kernel3D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/Kernel3D.lean) · 35 public theorems · 7 definitions · 456 lines

Flags: 4 formalization caveats

This module develops three-dimensional boundary integral kernels and surface layer potentials for the Laplace operator on `EuclideanSpace ℝ (Fin 3)`, bridged directly to `TauCeti.newtonianKernel`.

**Main declarations**

- **3D Laplace Green's function**: `BoundaryElement.greenKernel3D`, `BoundaryElement.greenKernel3D_def`, `BoundaryElement.greenKernel3D_zero`, `BoundaryElement.greenKernel3D_neg`, `BoundaryElement.greenKernel3D_sub_comm`, `BoundaryElement.greenKernel3D_eq_neg_newtonianKernel_three`, `BoundaryElement.greenKernel3D_neg_of_ne_zero`, `BoundaryElement.contDiffAt_greenKernel3D`, `BoundaryElement.laplacian_greenKernel3D`, `BoundaryElement.hasFDerivAt_greenKernel3D`, `BoundaryElement.fderiv_greenKernel3D_apply`, `BoundaryElement.hasFDerivAt_greenKernel3D_sub_right`, `BoundaryElement.fderiv_greenKernel3D_sub_right_apply`.
- **3D boundary integral kernels**: `BoundaryElement.doubleLayerKernel3D`, `BoundaryElement.doubleLayerKernel3D_def`, `BoundaryElement.doubleLayerKernel3D_self`, `BoundaryElement.doubleLayerKernel3D_eq_fderiv_greenKernel3D`, `BoundaryElement.adjointDoubleLayerKernel3D`, `BoundaryElement.adjointDoubleLayerKernel3D_def`, `BoundaryElement.adjointDoubleLayerKernel3D_self`, `BoundaryElement.adjointDoubleLayerKernel3D_eq_doubleLayerKernel3D_swap`, `BoundaryElement.adjointDoubleLayerKernel3D_eq_fderiv_greenKernel3D`, `BoundaryElement.modifiedAdjointKernel3D`, `BoundaryElement.modifiedAdjointKernel3D_def`, `BoundaryElement.modifiedAdjointKernel3D_self`, `BoundaryElement.modifiedAdjointKernel3D_eq_split`, `BoundaryElement.adjointDoubleLayerKernel3D_mul_eq_modified_add_doubleLayer`.
- **3D surface layer potentials**: `BoundaryElement.singleLayerPotential3D`, `BoundaryElement.singleLayerPotential3D_def`, `BoundaryElement.doubleLayerPotential3D`, `BoundaryElement.doubleLayerPotential3D_def`, `BoundaryElement.adjointDoubleLayerPotential3D`, `BoundaryElement.adjointDoubleLayerPotential3D_def`, `BoundaryElement.doubleLayerPotential3D_eq_sub_add`, `BoundaryElement.doubleLayerPotential3D_eq_sub_add_half`, `BoundaryElement.adjointDoubleLayerPotential3D_eq_modified_add`, `BoundaryElement.adjointDoubleLayerPotential3D_eq_modified_add_half`.
- **Unit-sphere geometric evaluations**: `BoundaryElement.inner_sub_of_mem_unitSphere`, `BoundaryElement.inner_add_sub_of_mem_unitSphere`, `BoundaryElement.doubleLayerKernel3D_unitSphere`, `BoundaryElement.adjointDoubleLayerKernel3D_unitSphere`, `BoundaryElement.modifiedAdjointKernel3D_unitSphere`.

**Literature-linked results**

- *theorem, exact match* — Off-diagonal harmonicity and Frechet derivatives of greenKernel3D, singularity-subtracted Gauss identities for double-layer and adjoint potentials, and closed-form unit-sphere evaluations. (33 declarations; Steinbach 2007; Kress 1999; Bebendorf 2000)

**Sources**: [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Hackbusch & Nowak 1989](https://doi.org/10.1007/bf01396324), *On the fast matrix multiplication in the boundary element method by panel clustering*; [Bebendorf 2000](https://doi.org/10.1007/pl00005410), *Approximation of boundary element matrices*


### Linear and Mixed-Norm Dörfler Bulk-Chasing Marking

`PaperLib.NumericalAnalysis.BoundaryElement.LinearDoerflerMarking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/LinearDoerflerMarking.lean) · 32 public theorems · 5 definitions · 577 lines

Foundational theory for linear and mixed $\ell_2$-vs-$\ell_1$ Dörfler bulk-chasing marking in adaptive boundary element methods under standard Lean axioms, extending `PaperLib.NumericalAnalysis.BoundaryElement.DoerflerMarking`:

- Linear aggregated error estimator `PaperLib.BoundaryElement.totalLinearEstimator` (`∑ i ∈ S, η i`) with nonnegativity, subset monotonicity, and vanishing characterization under explicit pointwise nonnegativity guards, together with the $\ell_2$--$\ell_1$ norm comparisons `PaperLib.BoundaryElement.totalEstimatorSq_le_sq_totalLinearEstimator` and `PaperLib.BoundaryElement.sqrt_totalEstimatorSq_le_totalLinearEstimator`.
- Pure linear Dörfler marking criterion `PaperLib.BoundaryElement.SatisfiesLinearDoerflerMarking` with guarded upward subset monotonicity, guarded downward threshold monotonicity, universal feasibility of `Finset.univ` for $\theta \le 1$, minimal-cardinality marking `PaperLib.BoundaryElement.IsMinimalLinearDoerflerMarking`, and existence `PaperLib.BoundaryElement.exists_isMinimalLinearDoerflerMarking`.
- Mixed $\ell_2$-bulk linear-marking criterion `PaperLib.BoundaryElement.SatisfiesMixedDoerflerMarking` ($\theta \sqrt{\sum_i \eta(i)^2} \le \sum_{i \in M} \eta(i)$), matching adaptive BEM estimators where $\eta_h^2 = \sum_Q \eta_h(Q)^2$, together with monotonicity, feasibility, minimal-marking existence `PaperLib.BoundaryElement.exists_isMinimalMixedDoerflerMarking`, and bridges from both `PaperLib.BoundaryElement.SatisfiesLinearDoerflerMarking` and `BoundaryElement.SatisfiesDoerflerMarking`.
- Sign-necessity counterexamples on `Fin 3` and `Fin 2`.

**Main definitions**

- `PaperLib.BoundaryElement.totalLinearEstimator`: linear aggregated error estimator over a finite subset.
- `PaperLib.BoundaryElement.SatisfiesLinearDoerflerMarking`: pure linear Dörfler bulk-chasing criterion.
- `PaperLib.BoundaryElement.IsMinimalLinearDoerflerMarking`: minimum-cardinality linear Dörfler marking predicate.
- `PaperLib.BoundaryElement.SatisfiesMixedDoerflerMarking`: mixed $\ell_2$-bulk linear-marking criterion.
- `PaperLib.BoundaryElement.IsMinimalMixedDoerflerMarking`: minimum-cardinality mixed Dörfler marking predicate.

**Main results**

- `PaperLib.BoundaryElement.totalLinearEstimator_nonneg`, `PaperLib.BoundaryElement.totalLinearEstimator_mono`, `PaperLib.BoundaryElement.totalLinearEstimator_eq_zero_iff`, `PaperLib.BoundaryElement.totalEstimatorSq_le_sq_totalLinearEstimator`, `PaperLib.BoundaryElement.sqrt_totalEstimatorSq_le_totalLinearEstimator`.
- `PaperLib.BoundaryElement.SatisfiesLinearDoerflerMarking.mono_subset`, `PaperLib.BoundaryElement.SatisfiesLinearDoerflerMarking.mono_theta`, `PaperLib.BoundaryElement.satisfiesLinearDoerflerMarking_univ`, `PaperLib.BoundaryElement.exists_isMinimalLinearDoerflerMarking`.
- `PaperLib.BoundaryElement.SatisfiesMixedDoerflerMarking.mono_subset`, `PaperLib.BoundaryElement.SatisfiesMixedDoerflerMarking.mono_theta`, `PaperLib.BoundaryElement.satisfiesMixedDoerflerMarking_univ`, `PaperLib.BoundaryElement.exists_isMinimalMixedDoerflerMarking`.
- `PaperLib.BoundaryElement.SatisfiesLinearDoerflerMarking.satisfiesMixedDoerflerMarking`, `PaperLib.BoundaryElement.SatisfiesDoerflerMarking.satisfiesMixedDoerflerMarking`.
- `PaperLib.BoundaryElement.not_satisfiesLinearDoerflerMarking_mono_subset_of_neg`, `PaperLib.BoundaryElement.not_satisfiesMixedDoerflerMarking_mono_subset_of_neg`, `PaperLib.BoundaryElement.not_satisfiesLinearDoerflerMarking_univ_of_neg`, `PaperLib.BoundaryElement.not_satisfiesMixedDoerflerMarking_univ_of_neg`, `PaperLib.BoundaryElement.not_satisfiesLinearDoerflerMarking_mono_theta_of_neg`.

**Literature-linked results**

- *theorem, close match* — Nonnegativity-guarded subset and threshold monotonicity, l_2-l_1 estimator comparisons, and existence of minimal-cardinality linear and mixed Dorfler marked subsets. (32 declarations; Dörfler 1996; Steinbach 2007)

**Sources**: [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*; [Dörfler 1996](https://doi.org/10.1137/0733054), *A Convergent Adaptive Algorithm for Poisson’s Equation*


### Skew-Symmetric Surface Pairing and Time-Harmonic Maxwell Plane Waves

`PaperLib.NumericalAnalysis.BoundaryElement.MaxwellPlaneWave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/MaxwellPlaneWave.lean) · 60 public theorems · 9 definitions · 817 lines

This module develops the complex bilinear dot product on $\mathbb{C}^3$, scalar and vector triple product identities, the skew-symmetric tangential surface pairing $\langle g, f \rangle_{\times, \sigma}$ with its linearity and skew-symmetry laws, and time-harmonic electromagnetic plane-wave solutions of Maxwell's equations together with their static extractions and uniform low-frequency bounds.

**Main declarations**

- `BoundaryElement.dotVec3C`, `BoundaryElement.skewSurfacePairing`, `BoundaryElement.dotVec3C_crossVec3C_anticomm`, `BoundaryElement.skewSurfacePairing_anticomm`, `BoundaryElement.skewSurfacePairing_add_left`, `BoundaryElement.skewSurfacePairing_sub_left`, `BoundaryElement.skewSurfacePairing_neg_left`, `BoundaryElement.skewSurfacePairing_smul_left`, `BoundaryElement.skewSurfacePairing_add_right`, `BoundaryElement.skewSurfacePairing_sub_right`, `BoundaryElement.skewSurfacePairing_smul_right`, `BoundaryElement.dotVec3C_crossVec3C_crossVec3C`, `BoundaryElement.crossVec3C_crossVec3C_of_orthogonal`.
- `BoundaryElement.waveSpeed`, `BoundaryElement.wavenumber`, `BoundaryElement.c_mul_wavenumber`, `BoundaryElement.planeWaveE`, `BoundaryElement.planeWaveH`, `BoundaryElement.extractedPlaneWaveE`, `BoundaryElement.extractedPlaneWaveH`, `BoundaryElement.classicalCurlVec3C_planeWaveE`, `BoundaryElement.classicalCurlVec3C_planeWaveH`, `BoundaryElement.classicalDivVec3C_planeWaveE`, `BoundaryElement.classicalDivVec3C_planeWaveH`, `BoundaryElement.linearScalarPotential`, `BoundaryElement.classicalGradScalar3C_linearScalarPotential`, `BoundaryElement.norm_extractedPlaneWaveE_le`, `BoundaryElement.norm_extractedPlaneWaveH_le`, `BoundaryElement.isBigO_extractedPlaneWaveE`, `BoundaryElement.isBigO_extractedPlaneWaveH`.

**Literature-linked results**

- *theorem, close match* — Vector triple-product and skew-symmetry laws for tangential surface pairings, curl/divergence Maxwell equations for time-harmonic plane waves, and low-frequency asymptotic remainders. (56 declarations; Colton & Kress 2012; Cockburn, Li & Shu 2003)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Cockburn, Li & Shu 2003](https://doi.org/10.1016/j.jcp.2003.09.007), *Locally divergence-free discontinuous Galerkin methods for the Maxwell equations*


### One-Dimensional Modified Helmholtz Green's Convolution Operators and Calculus

`PaperLib.NumericalAnalysis.BoundaryElement.ModifiedHelmholtz.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/ModifiedHelmholtz/Basic.lean) · 73 public theorems · 4 definitions · 771 lines

This module develops the continuous analytical theory of one-dimensional screened Poisson (modified Helmholtz) Green's convolution operators on compact intervals `Set.Icc a b` (`0 < α`, `a < b`), including directional forward/backward sweeps, positivity and `L^∞` contraction bounds, relative endpoint Robin relations, and second-order fundamental-calculus identities via `HasDerivWithinAt` and `derivWithin`.

**Main definitions**

- `PaperLib.BoundaryElement.modifiedHelmholtzRight`: forward one-dimensional modified Helmholtz sweep `α * ∫ y in a..x, Real.exp (-α * (x - y)) * f y`.
- `PaperLib.BoundaryElement.modifiedHelmholtzLeft`: backward one-dimensional modified Helmholtz sweep `α * ∫ y in x..b, Real.exp (-α * (y - x)) * f y`.
- `PaperLib.BoundaryElement.modifiedHelmholtzConv`: symmetric one-dimensional modified Helmholtz Green's convolution.
- `PaperLib.BoundaryElement.modifiedHelmholtzGenSol`: general classical modified Helmholtz superposition on `[a, b]` with boundary-layer amplitudes `A` and `B`.

**Main results**

- `PaperLib.BoundaryElement.modifiedHelmholtzConv_eq_integral_abs`, `PaperLib.BoundaryElement.modifiedHelmholtzRight_const`, `PaperLib.BoundaryElement.modifiedHelmholtzLeft_const`, `PaperLib.BoundaryElement.modifiedHelmholtzConv_const`, `PaperLib.BoundaryElement.modifiedHelmholtzConv_nonneg`, `PaperLib.BoundaryElement.modifiedHelmholtzConv_mono`, `PaperLib.BoundaryElement.abs_modifiedHelmholtzConv_le_mul`, `PaperLib.BoundaryElement.abs_modifiedHelmholtzConv_le`: kernel representation, linearity, monotonicity, constant-source evaluation, and `L^∞` contraction bounds.
- `PaperLib.BoundaryElement.hasDerivWithinAt_modifiedHelmholtzRight`, `PaperLib.BoundaryElement.hasDerivWithinAt_modifiedHelmholtzLeft`, `PaperLib.BoundaryElement.hasDerivWithinAt_modifiedHelmholtzConv`, `PaperLib.BoundaryElement.hasDerivWithinAt_modifiedHelmholtzGenSol`, `PaperLib.BoundaryElement.derivWithin_modifiedHelmholtzConv_left`, `PaperLib.BoundaryElement.derivWithin_modifiedHelmholtzConv_right`, `PaperLib.BoundaryElement.derivWithin_derivWithin_modifiedHelmholtzConv`, `PaperLib.BoundaryElement.derivWithin_derivWithin_modifiedHelmholtzGenSol`, `PaperLib.BoundaryElement.modifiedHelmholtzConv_sub_inv_sq_derivWithin_eq`, `PaperLib.BoundaryElement.modifiedHelmholtzGenSol_sub_inv_sq_derivWithin_eq`, `PaperLib.BoundaryElement.deriv_deriv_modifiedHelmholtzConv_of_mem_Ioo`, `PaperLib.BoundaryElement.deriv_deriv_modifiedHelmholtzGenSol_of_mem_Ioo`: first- and second-order differential equations, endpoint Robin identities, and interior two-sided derivatives.

**Literature-linked results**

- *theorem, exact match* — Proves C² regularity within [a, b] and on (a, b) and establishes that both modifiedHelmholtzConv and modifiedHelmholtzGenSol satisfy u − α⁻² u'' = f. (7 declarations; Cheng, Huang & Leiterman 2005)

**Sources**: [Cheng, Huang & Leiterman 2005](https://doi.org/10.1016/j.jcp.2005.06.006), *An adaptive fast solver for the modified Helmholtz equation in two dimensions*; [Fokas 2009](https://doi.org/10.1093/imanum/drn079), *A spectral collocation method for the Laplace and modified Helmholtz equations in a convex polygon*


### Classical Boundary Value Problems for One-Dimensional Modified Helmholtz Operators

`PaperLib.NumericalAnalysis.BoundaryElement.ModifiedHelmholtz.BoundaryValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/ModifiedHelmholtz/BoundaryValue.lean) · 43 public theorems · 10 definitions · 792 lines

This module characterizes the homogeneous solution space and proves existence, closed-form Green's representation, and uniqueness for Dirichlet, Neumann, and periodic boundary value problems of `u - (1 / α ^ 2) * u'' = f` on `Set.Icc a b` (`0 < α`, `a < b`), together with closed-form constant/oscillatory witnesses and parameter/interval sharpness counterexamples.

**Main definitions**

- `PaperLib.BoundaryElement.IsModifiedHelmholtzSolOn`: classical solution predicate on `Set.Icc a b` for `u(x) - (1 / α ^ 2) * u''(x) = f(x)` using relative derivatives `derivWithin`.
- `PaperLib.BoundaryElement.modifiedHelmholtzDirichletA`, `PaperLib.BoundaryElement.modifiedHelmholtzDirichletB`, `PaperLib.BoundaryElement.modifiedHelmholtzDirichletSol`: boundary-layer amplitudes and closed-form Dirichlet BVP solver on `[a, b]`.
- `PaperLib.BoundaryElement.modifiedHelmholtzNeumannA`, `PaperLib.BoundaryElement.modifiedHelmholtzNeumannB`, `PaperLib.BoundaryElement.modifiedHelmholtzNeumannSol`: boundary-layer amplitudes and closed-form Neumann BVP solver on `[a, b]`.
- `PaperLib.BoundaryElement.modifiedHelmholtzPeriodicA`, `PaperLib.BoundaryElement.modifiedHelmholtzPeriodicB`, `PaperLib.BoundaryElement.modifiedHelmholtzPeriodicSol`: boundary-layer amplitudes and closed-form periodic BVP solver on `[a, b]`.

**Main results**

- `PaperLib.BoundaryElement.IsModifiedHelmholtzSolOn.eq_exp_basis_of_zero`, `PaperLib.BoundaryElement.exp_basis_unique_on_Icc`, `PaperLib.BoundaryElement.existsUnique_homogeneous_exp_basis`, `PaperLib.BoundaryElement.existsUnique_modifiedHelmholtzGenSol`: characterization and uniqueness of homogeneous exponential basis representations and general classical solutions.
- `PaperLib.BoundaryElement.isModifiedHelmholtzSolOn_modifiedHelmholtzDirichletSol`, `PaperLib.BoundaryElement.modifiedHelmholtzDirichletSol_left`, `PaperLib.BoundaryElement.modifiedHelmholtzDirichletSol_right`, `PaperLib.BoundaryElement.modifiedHelmholtzDirichletSol_unique`: existence, boundary data, and uniqueness for the Dirichlet BVP.
- `PaperLib.BoundaryElement.isModifiedHelmholtzSolOn_modifiedHelmholtzNeumannSol`, `PaperLib.BoundaryElement.derivWithin_modifiedHelmholtzNeumannSol_left`, `PaperLib.BoundaryElement.derivWithin_modifiedHelmholtzNeumannSol_right`, `PaperLib.BoundaryElement.modifiedHelmholtzNeumannSol_unique`: existence, boundary derivative data, and uniqueness for the Neumann BVP.
- `PaperLib.BoundaryElement.isModifiedHelmholtzSolOn_modifiedHelmholtzPeriodicSol`, `PaperLib.BoundaryElement.modifiedHelmholtzPeriodicSol_endpoints`, `PaperLib.BoundaryElement.derivWithin_modifiedHelmholtzPeriodicSol_endpoints`, `PaperLib.BoundaryElement.modifiedHelmholtzPeriodicSol_unique`: existence, periodic matching, and uniqueness for the periodic BVP.
- `PaperLib.BoundaryElement.modifiedHelmholtzPeriodicSol_const`, `PaperLib.BoundaryElement.modifiedHelmholtzNeumannSol_const_zero`, `PaperLib.BoundaryElement.modifiedHelmholtzDirichletSol_const_zero`, `PaperLib.BoundaryElement.modifiedHelmholtzDirichletSol_const_zero_pos`, `PaperLib.BoundaryElement.isModifiedHelmholtzSolOn_cos_two_pi`, `PaperLib.BoundaryElement.modifiedHelmholtzDirichletSol_cos_two_pi`, `PaperLib.BoundaryElement.modifiedHelmholtzNeumannSol_cos_two_pi`, `PaperLib.BoundaryElement.modifiedHelmholtzPeriodicSol_cos_two_pi`, `PaperLib.BoundaryElement.modifiedHelmholtz_sharpness_alpha_zero`, `PaperLib.BoundaryElement.modifiedHelmholtz_cleared_alpha_zero_degeneracy`, `PaperLib.BoundaryElement.modifiedHelmholtz_sharpness_interval_singleton`, `PaperLib.BoundaryElement.modifiedHelmholtz_sharpness_alpha_neg`: explicit constant and oscillatory witnesses together with parameter and interval sharpness counterexamples.

**Literature-linked results**

- *theorem, exact match* — Characterizes the 2D homogeneous exponential solution space, proves existence and uniqueness for Dirichlet, Neumann, and periodic modified Helmholtz BVPs, verifies closed-form oscillatory witnesses, and records α = 0 / singleton sharpness. (9 declarations; Fokas 2009)

**Sources**: [Fokas 2009](https://doi.org/10.1093/imanum/drn079), *A spectral collocation method for the Laplace and modified Helmholtz equations in a convex polygon*; [Kropinski & Quaife 2010](https://doi.org/10.1016/j.jcp.2010.09.030), *Fast integral equation methods for the modified Helmholtz equation*


### Recursive Fast Summation and Exponential-Linear Product Quadrature

`PaperLib.NumericalAnalysis.BoundaryElement.ModifiedHelmholtz.FastSummation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/ModifiedHelmholtz/FastSummation.lean) · 28 public theorems · 4 definitions · 680 lines

This module develops one-pass `O(N)` directional sweep recurrences and exponential-linear product quadrature for one-dimensional modified Helmholtz Green's operators on monotone grids `a = x 0 ≤ x 1 ≤ ⋯ ≤ x (Fin.last N) = b`. Using the multiplicative semigroup property of the exponential kernel, both directional sweeps decompose into two-level recurrences driven by local panel integrals `modifiedHelmholtzLocalRight` and `modifiedHelmholtzLocalLeft`. Coupling those panel integrals with exact affine product-integration weights `expLinearWeight0` and `expLinearWeight1` yields strictly positive quadrature rules with `O(Δx^3)` local truncation error on twice differentiable sources.

**Main definitions**

- `PaperLib.BoundaryElement.modifiedHelmholtzLocalRight`: local right-going modified Helmholtz panel integral `α * ∫ y in x₀..x₁, Real.exp (-α * (x₁ - y)) * f y`.
- `PaperLib.BoundaryElement.modifiedHelmholtzLocalLeft`: local left-going modified Helmholtz panel integral `α * ∫ y in x₀..x₁, Real.exp (-α * (y - x₀)) * f y`.
- `PaperLib.BoundaryElement.expLinearWeight0`: far-node exponential-linear product quadrature weight `(1 - Real.exp (-β) - β * Real.exp (-β)) / β`.
- `PaperLib.BoundaryElement.expLinearWeight1`: near-node exponential-linear product quadrature weight `((β - 1) + Real.exp (-β)) / β`.

**Main results**

- `PaperLib.BoundaryElement.modifiedHelmholtzLocalRight_eq_modifiedHelmholtzRight`, `PaperLib.BoundaryElement.modifiedHelmholtzLocalLeft_eq_modifiedHelmholtzLeft`, `PaperLib.BoundaryElement.modifiedHelmholtzRight_grid_zero`, `PaperLib.BoundaryElement.modifiedHelmholtzLeft_grid_last`, `PaperLib.BoundaryElement.modifiedHelmholtzRight_grid_succ`, `PaperLib.BoundaryElement.modifiedHelmholtzLeft_grid_castSucc`: local panel identifications and exact one-step forward and backward sweep recurrences across monotone partitions.
- `PaperLib.BoundaryElement.expLinearWeight0_pos`, `PaperLib.BoundaryElement.expLinearWeight1_pos`, `PaperLib.BoundaryElement.expLinearWeight0_add_expLinearWeight1`, `PaperLib.BoundaryElement.modifiedHelmholtzLocalRight_affine`, `PaperLib.BoundaryElement.modifiedHelmholtzLocalLeft_affine`, `PaperLib.BoundaryElement.abs_modifiedHelmholtzLocalRight_sub_quad_le`, `PaperLib.BoundaryElement.abs_modifiedHelmholtzLocalLeft_sub_quad_le`: strict weight positivity, weight sum identity, exactness on affine functions, and `O(Δx^3)` local truncation error bounds.
- `PaperLib.BoundaryElement.modifiedHelmholtz_fastSweep_witness_two_panel`, `PaperLib.BoundaryElement.expLinearWeight_sharpness_zero`, `PaperLib.BoundaryElement.expLinearWeight_sharpness_neg`: explicit two-panel mesh sweep witness and sharpness evaluations at `β = 0` and `β = -1`.

**Literature-linked results**

- *theorem, exact match* — Proves the exact two-level multiplicative semigroup sweep recurrences on monotone grids, strict positivity and affine exactness of the exponential-linear weights, and O(Δx³) local truncation error bounds for twice differentiable sources. (10 declarations; Cheng, Huang & Leiterman 2005)

**Sources**: [Cheng, Huang & Leiterman 2005](https://doi.org/10.1016/j.jcp.2005.06.006), *An adaptive fast solver for the modified Helmholtz equation in two dimensions*; [Kropinski & Quaife 2010](https://doi.org/10.1016/j.jcp.2010.09.030), *Fast integral equation methods for the modified Helmholtz equation*


### Planar Modified Helmholtz Fundamental Solution and Layer Kernels

`PaperLib.NumericalAnalysis.BoundaryElement.ModifiedHelmholtzKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/ModifiedHelmholtzKernel.lean) · 37 public theorems · 6 definitions · 1,218 lines

This module develops the planar modified Helmholtz fundamental solution $G(z) = (2\pi)^{-1} K_0(|z|)$ solving $\Delta G - G = -\delta_0$ on $\mathbb{C}$ (under standard Lean axioms), its Fréchet derivatives and classical PDE $\Delta G = G$ away from the origin, its Euclidean single- and double-layer boundary-element kernels and boundary Green flux, local integrability of $G$ and $\mathrm{D}G$, and the distributional fundamental-solution identity $\int_{\mathbb{C}} (\Delta\varphi - \varphi)(z)\,G(z - a)\,\mathrm{d}z = -\varphi(a)$ for all $C^2$ compactly supported test functions $\varphi$.

**Main declarations**

- **Planar modified Helmholtz fundamental solution**: `BoundaryElement.planarModifiedHelmholtzKernel`, `BoundaryElement.planarModifiedHelmholtzKernel_def`, `BoundaryElement.planarModifiedHelmholtzKernel_apply`, `BoundaryElement.planarModifiedHelmholtzKernel_zero`, `BoundaryElement.planarModifiedHelmholtzKernel_neg`, `BoundaryElement.planarModifiedHelmholtzKernel_sub_comm`, `BoundaryElement.planarModifiedHelmholtzKernel_pos`, `BoundaryElement.planarModifiedHelmholtzKernel_nonneg`, `BoundaryElement.contDiffAt_planarModifiedHelmholtzKernel`, `BoundaryElement.contDiffAt_planarModifiedHelmholtzKernel_sub`, `BoundaryElement.hasFDerivAt_planarModifiedHelmholtzKernel`, `BoundaryElement.not_differentiableAt_planarModifiedHelmholtzKernel_zero`, `BoundaryElement.fderiv_planarModifiedHelmholtzKernel`, `BoundaryElement.fderiv_planarModifiedHelmholtzKernel_apply`, `BoundaryElement.norm_fderiv_planarModifiedHelmholtzKernel`, `BoundaryElement.hasFDerivAt_planarModifiedHelmholtzKernel_sub`, `BoundaryElement.fderiv_planarModifiedHelmholtzKernel_sub`, `BoundaryElement.fderiv_planarModifiedHelmholtzKernel_sub_apply`, `BoundaryElement.laplacian_planarModifiedHelmholtzKernel`, `BoundaryElement.laplacian_planarModifiedHelmholtzKernel_sub`.
- **Euclidean layer kernels and boundary Green flux**: `BoundaryElement.modifiedHelmholtzSingleLayerKernel`, `BoundaryElement.modifiedHelmholtzSingleLayerKernel_def`, `BoundaryElement.modifiedHelmholtzSingleLayerKernel_apply`, `BoundaryElement.modifiedHelmholtzSingleLayerKernel_comm`, `BoundaryElement.modifiedHelmholtzSingleLayerKernel_self`, `BoundaryElement.modifiedHelmholtzSingleLayerKernel_eq_planar`, `BoundaryElement.modifiedHelmholtzDoubleLayerKernel`, `BoundaryElement.modifiedHelmholtzDoubleLayerKernel_def`, `BoundaryElement.modifiedHelmholtzDoubleLayerKernel_apply`, `BoundaryElement.modifiedHelmholtzDoubleLayerKernel_self`, `BoundaryElement.modifiedHelmholtzDoubleLayerKernel_eq_fderiv_planar`, `BoundaryElement.modifiedHelmholtzGreenBoundaryFlux`, `BoundaryElement.modifiedHelmholtzGreenBoundaryFlux_def`, `BoundaryElement.modifiedHelmholtzGreenBoundaryFlux_apply`, `BoundaryElement.modifiedHelmholtzGreenBoundaryFlux_eq_fderiv_neg_I_mul`, `BoundaryElement.modifiedHelmholtzGreenBoundaryFlux_toComplex_eq`.
- **Local integrability and distributional fundamental solution $\Delta G - G = -\delta$**: `BoundaryElement.locallyIntegrable_planarModifiedHelmholtzKernel`, `BoundaryElement.locallyIntegrable_fderiv_planarModifiedHelmholtzKernel`, `BoundaryElement.integrable_laplacian_sub_mul_planarModifiedHelmholtzKernel_sub`, `BoundaryElement.integral_laplacian_sub_mul_planarModifiedHelmholtzKernel`, `BoundaryElement.integral_laplacian_sub_mul_planarModifiedHelmholtzKernel_sub`.

**Literature-linked results**

- *theorem, close match* — Positivity, symmetry, off-origin C^infinity smoothness, Frechet derivatives, and homogeneous PDE Delta G = G of the planar modified Helmholtz fundamental solution. (37 declarations; Steinbach 2007; Kress 1999)

**Sources**: [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*; [McLean 2000](https://openalex.org/W1602383637), *Strongly Elliptic Systems and Boundary Integral Equations*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*


### Planar Laplace Boundary Integral Kernels and Parametrized Curves

`PaperLib.NumericalAnalysis.BoundaryElement.PlanarKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/PlanarKernel.lean) · 96 public theorems · 19 definitions · 889 lines

Flags: 5 formalization caveats

Layer 3 infrastructure for two-dimensional Laplace boundary integral equations on `EuclideanSpace ℝ (Fin 2)` and parametrized closed or open planar boundary curves.

**Main declarations**

- **Planar isometric bridge and 2D Laplace kernels**: `BoundaryElement.toComplex`, `BoundaryElement.real_inner_toComplex`, `BoundaryElement.norm_toComplex`, `BoundaryElement.singleLayerKernel`, `BoundaryElement.singleLayerKernel_eq_planarNewtonianKernel`, `BoundaryElement.singleLayerKernel_ge_of_dist_le`, `BoundaryElement.singleLayerKernel_pos_of_norm_sub_lt_one`, `BoundaryElement.singleLayerKernel_smul_eq`, `BoundaryElement.doubleLayerKernel`, `BoundaryElement.doubleLayerKernel_eq_fderiv_planarNewtonianKernel`, `BoundaryElement.adjointDoubleLayerKernel`, `BoundaryElement.adjointDoubleLayerKernel_eq_doubleLayerKernel_swap`.
- **Parametrized 1D closed and open curves**: `BoundaryElement.IsClosedCurve`, `BoundaryElement.IsClosedCurve.injOn_Ioc`, `BoundaryElement.IsClosedCurve.image_Ico_eq_image_Icc`, `BoundaryElement.IsClosedCurve.image_Ioc_eq_image_Icc`, `BoundaryElement.IsOpenCurve`, `BoundaryElement.HasNonCuspOneSidedDerivs`, `BoundaryElement.hasNonCuspOneSidedDerivs_of_eq`, `BoundaryElement.closedCurveIcoEquiv`, `BoundaryElement.closedCurveIocEquiv`, `BoundaryElement.openCurveEquiv`, `BoundaryElement.openCurveIcoEquiv`.
- **Curve speed, arclength, outer unit normal, and chord-normal estimate**: `BoundaryElement.curveSpeed`, `BoundaryElement.curveArclengthOn`, `BoundaryElement.curveArclength`, `BoundaryElement.arclengthDerivParam`, `BoundaryElement.deriv_comp_curve_eq_arclengthDerivParam_mul_speed`, `BoundaryElement.clockwiseRot2D`, `BoundaryElement.outerUnitNormalParam`, `BoundaryElement.abs_inner_sub_outerUnitNormalParam_le`, `BoundaryElement.abs_doubleLayerKernel_le_of_lipschitz_deriv`.
- **Non-vacuity and negative witnesses**: `BoundaryElement.unitSegmentCurve`, `BoundaryElement.isOpenCurve_unitSegmentCurve`, `BoundaryElement.not_isClosedCurve_unitSegmentCurve`, `BoundaryElement.unitCircleCurve`, `BoundaryElement.isClosedCurve_unitCircleCurve`, `BoundaryElement.not_isOpenCurve_unitCircleCurve`, `BoundaryElement.hasNonCuspOneSidedDerivs_const_unit`, `BoundaryElement.not_hasNonCuspOneSidedDerivs_cusp`.

**Literature-linked results**

- *theorem, exact match* — Newtonian kernel bridges, adjoint kernel duality, curve parameter-trace bijections, C^2 quadratic chord-normal estimate, and boundedness of the planar double-layer kernel on smooth curves. (96 declarations; Steinbach 2007; Kress 1999; Costabel 1988; Yan & Sloan 1988)

**Sources**: [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [McLean 2000](https://openalex.org/W1602383637), *Strongly Elliptic Systems and Boundary Integral Equations*; [Costabel 1988](https://doi.org/10.1137/0519043), *Boundary Integral Operators on Lipschitz Domains: Elementary Results*; [Yan & Sloan 1988](https://doi.org/10.1216/jie-1988-1-4-549), *On integral equations of the first kind with logarithmic kernels*


### Orthogonal Projection Rescalings and Euclidean Conditioning

`PaperLib.NumericalAnalysis.BoundaryElement.ProjectionRescaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/ProjectionRescaling.lean) · 41 public theorems · 3 definitions · 495 lines

This module develops matrix-analytic infrastructure for boundary element preconditioning and discrete subspace decompositions under standard Lean axioms:

1. **Normal-equation Moore–Penrose projectors**: over any star-ordered field `R`, the identity `(Aᴴ * A).pinv * Aᴴ = A.pinv` identifies `normalProj A = A * (Aᴴ * A).pinv * Aᴴ` with `A * A.pinv` and establishes the Hermitian idempotent projector algebra for `normalProj A` and `normalProjCompl A = 1 - normalProj A`, together with range and kernel characterizations.
2. **Complementary projection rescalings**: for any idempotent `P` over a commutative ring, field, or `RCLike` scalar field, `projRescaling P α = α • P + (1 - P)` forms a multiplicative family with inverse `projRescaling P α⁻¹` (`α ≠ 0`), expands similarity transforms into four projector blocks via `projRescaling_inv_mul_mul_projRescaling`, obeys exact Pythagorean Euclidean norm identities on `EuclideanSpace 𝕜 n` when `P` is Hermitian, attains spectral norm `max ‖α‖ 1` and Euclidean condition number `max ‖α‖ ‖α‖⁻¹` when `P ≠ 0` and `1 - P ≠ 0`, and specializes to `(ω * c⁻¹ * d)⁻¹` for `α = Complex.I * ω * c⁻¹ * d` with `0 < ω ≤ c / d`.

**Main declarations**

- `BoundaryElement.pinv_conjTranspose_mul_self_mul_conjTranspose`, `BoundaryElement.normalProj`, `BoundaryElement.normalProj_eq_mul_pinv`, `BoundaryElement.normalProjCompl`, `BoundaryElement.range_mulVecLin_normalProj`, `BoundaryElement.mulVec_normalProj_eq_zero_iff`, `BoundaryElement.range_mulVecLin_normalProjCompl`.
- `BoundaryElement.projRescaling`, `BoundaryElement.inv_projRescaling`, `BoundaryElement.projRescaling_mul_mul_projRescaling`, `BoundaryElement.projRescaling_inv_mul_mul_projRescaling`, `BoundaryElement.norm_sq_eq_proj_add_compl`, `BoundaryElement.norm_projRescaling_sq_eq`, `BoundaryElement.opNorm_toEuclideanLin_proj_eq_one`, `BoundaryElement.opNorm_toEuclideanLin_projRescaling_eq`, `BoundaryElement.l2CondNumber_projRescaling_eq`, `BoundaryElement.l2CondNumber_projRescaling_imag_freq`.

**Literature-linked results**

- *theorem, close match* — Moore-Penrose identity (A^H A)^+ A^H = A^+, Hermitian idempotence and range/kernel characterizations of normalProj, and invertibility and conditioning of projRescaling. (41 declarations; Golub & Van Loan 2013; Ben-Israel & Greville 2003; Trefethen & Bau 1997)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*


### Discrete Helmholtz Basis Matrices and Quasi-Helmholtz Projectors

`PaperLib.NumericalAnalysis.BoundaryElement.QuasiHelmholtzProjector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/QuasiHelmholtzProjector.lean) · 87 public theorems · 16 definitions · 987 lines

This module constructs the full-column-rank reduced incidence matrices, the invertible primal and dual discrete Helmholtz basis transformations, and the real and complex Moore–Penrose quasi-Helmholtz projectors on any universe-polymorphic `BoundaryElement.ClosedOrientableSurfaceMesh` under standard Lean axioms:

1. **Column-reduced incidence bases**: deleting any single reference face `f₀` from `faceEdgeMatrix` (or reference vertex `v₀` from `vertexEdgeMatrix`) produces a full-column-rank matrix `reducedFaceEdgeMatrix f₀` of rank `|F| - 1` (respectively `reducedVertexEdgeMatrix v₀` of rank `|V| - 1`) with the exact same column space.
2. **Primal and dual discrete Helmholtz transformations**: concatenating `reducedFaceEdgeMatrix f₀`, any basis matrix `harmonicBasisMatrix bH` of `quasiHarmonicSubspace`, and `reducedVertexEdgeMatrix v₀` yields invertible primal and dual basis matrices `helmholtzBasisMatrix` (`D = [Σ H Λ]`) and `dualHelmholtzBasisMatrix` (`D̃ = [Λ H Σ]`), together with bundled linear equivalences and two-sided matrix inverses `helmholtzBasisInv` and `dualHelmholtzBasisInv`.
3. **Real and complex quasi-Helmholtz projectors**: the star projector `starProjector = Σ̃ (Σ̃ᵀ Σ̃)^+ Σ̃ᵀ` and complementary solenoidal projector `solenoidalProjector = 1 - starProjector` (together with their complexifications `starProjectorComplex` and `solenoidalProjectorComplex`) are nontrivial (`≠ 0`), mutually orthogonal Hermitian idempotents that block-diagonalize exactly in the primal discrete Helmholtz basis `D` and have Euclidean rescaling condition number `max ‖α‖ ‖α‖⁻¹` for every `α ≠ 0`.

**Main declarations**

- `BoundaryElement.ClosedOrientableSurfaceMesh.reducedFaceEdgeMatrix`, `BoundaryElement.ClosedOrientableSurfaceMesh.reducedVertexEdgeMatrix`, `BoundaryElement.ClosedOrientableSurfaceMesh.rank_reducedFaceEdgeMatrix`, `BoundaryElement.ClosedOrientableSurfaceMesh.rank_reducedVertexEdgeMatrix`.
- `BoundaryElement.ClosedOrientableSurfaceMesh.HelmholtzIdx`, `BoundaryElement.ClosedOrientableSurfaceMesh.DualHelmholtzIdx`, `BoundaryElement.ClosedOrientableSurfaceMesh.harmonicBasisMatrix`, `BoundaryElement.ClosedOrientableSurfaceMesh.helmholtzBasisMatrix`, `BoundaryElement.ClosedOrientableSurfaceMesh.helmholtzBasisLinEquiv`, `BoundaryElement.ClosedOrientableSurfaceMesh.helmholtzBasisInv`, `BoundaryElement.ClosedOrientableSurfaceMesh.dualHelmholtzBasisMatrix`, `BoundaryElement.ClosedOrientableSurfaceMesh.dualHelmholtzBasisLinEquiv`, `BoundaryElement.ClosedOrientableSurfaceMesh.dualHelmholtzBasisInv`.
- `BoundaryElement.ClosedOrientableSurfaceMesh.starProjector`, `BoundaryElement.ClosedOrientableSurfaceMesh.solenoidalProjector`, `BoundaryElement.ClosedOrientableSurfaceMesh.starProjector_ne_zero`, `BoundaryElement.ClosedOrientableSurfaceMesh.solenoidalProjector_ne_zero`, `BoundaryElement.ClosedOrientableSurfaceMesh.helmholtzBasisInv_mul_starProjector_mul`, `BoundaryElement.ClosedOrientableSurfaceMesh.helmholtzBasisInv_mul_solenoidalProjector_mul`.
- `BoundaryElement.ClosedOrientableSurfaceMesh.starProjectorComplex`, `BoundaryElement.ClosedOrientableSurfaceMesh.solenoidalProjectorComplex`, `BoundaryElement.ClosedOrientableSurfaceMesh.starProjectorComplex_ne_zero`, `BoundaryElement.ClosedOrientableSurfaceMesh.solenoidalProjectorComplex_ne_zero`, `BoundaryElement.ClosedOrientableSurfaceMesh.l2CondNumber_projRescaling_starProjectorComplex_eq`, `BoundaryElement.ClosedOrientableSurfaceMesh.l2CondNumber_projRescaling_solenoidalComplex_eq`.

**Literature-linked results**

- *theorem, close match* — Full column rank of reduced incidence matrices, invertibility of primal and dual Helmholtz basis transformations, and orthogonal idempotence and annihilation relations of star and solenoidal projectors. (87 declarations; Colton & Kress 2012; Golub & Van Loan 2013; Ben-Israel & Greville 2003)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*


### Gaussian Regularization of 3D Boundary Integral Kernels

`PaperLib.NumericalAnalysis.BoundaryElement.Regularization3D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/Regularization3D.lean) · 53 public theorems · 6 definitions · 962 lines

Flags: 1 formalization caveat

Third-order and fifth-order Gaussian-regularized shape factors, their remainder kernels, the regularized 3D Laplace Green's function and its exact Fréchet derivative, Gaussian tail decay and integrability, exact radial moment identities, and planar 2D radial integration for homogeneous integrands. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.BoundaryElement.shapeFactor3`, `PaperLib.BoundaryElement.shapeFactor5`: third- and fifth-order Gaussian regularization shape factors $s_3(r)$ and $s_5(r)$.
- `PaperLib.BoundaryElement.regErrorKernel3`, `PaperLib.BoundaryElement.regErrorKernel5`: remainder functions $s_3(r) - 1$ and $s_5(r) - 1$.
- `PaperLib.BoundaryElement.regGreenKernel3D`: regularized 3D Laplace Green's function $G_\delta(x) = -(4\pi \|x\|)^{-1}\mathrm{erf}(\|x\| / \delta)$.

**Main results**

- `PaperLib.BoundaryElement.regErrorKernel3_eq`, `PaperLib.BoundaryElement.regErrorKernel3_eq_erfc_deriv`, `PaperLib.BoundaryElement.regErrorKernel5_eq`, `PaperLib.BoundaryElement.regErrorKernel5_eq_regErrorKernel3_add`: `TauCeti.Real.erfc` and derivative representations of the remainder kernels.
- `PaperLib.BoundaryElement.hasDerivAt_shapeFactor3`, `PaperLib.BoundaryElement.hasDerivAt_shapeFactor5`, `PaperLib.BoundaryElement.hasDerivAt_regErrorKernel3`, `PaperLib.BoundaryElement.hasDerivAt_regErrorKernel5`, `PaperLib.BoundaryElement.continuous_shapeFactor3`, `PaperLib.BoundaryElement.continuous_shapeFactor5`, `PaperLib.BoundaryElement.continuous_regErrorKernel3`, `PaperLib.BoundaryElement.continuous_regErrorKernel5`, `PaperLib.BoundaryElement.tendsto_shapeFactor3_atTop`, `PaperLib.BoundaryElement.tendsto_shapeFactor5_atTop`, `PaperLib.BoundaryElement.tendsto_regErrorKernel3_atTop`, `PaperLib.BoundaryElement.tendsto_regErrorKernel5_atTop`: derivatives, continuity, and far-field limits.
- `PaperLib.BoundaryElement.shapeFactor3_nonneg`, `PaperLib.BoundaryElement.shapeFactor5_nonneg`, `PaperLib.BoundaryElement.abs_shapeFactor3_le_cube`, `PaperLib.BoundaryElement.abs_shapeFactor3_le_abs_cube`, `PaperLib.BoundaryElement.abs_shapeFactor5_le_cube`, `PaperLib.BoundaryElement.shapeFactor3_isBigO_cube`, `PaperLib.BoundaryElement.shapeFactor5_isBigO_cube`: nonnegativity on $[0, \infty)$ and third-order vanishing $O(r^3)$ as $r \to 0$.
- `PaperLib.BoundaryElement.hasDerivAt_radial_regGreen`, `PaperLib.BoundaryElement.hasDerivAt_radial_regGreen_sub_green`, `PaperLib.BoundaryElement.hasFDerivAt_regGreenKernel3D`, `PaperLib.BoundaryElement.fderiv_regGreenKernel3D_sub_right_apply`: radial derivatives and exact Fréchet derivatives of `regGreenKernel3D` away from the origin.
- `PaperLib.BoundaryElement.erfc_le_exp_neg_sq`, `PaperLib.BoundaryElement.abs_regErrorKernel3_le`, `PaperLib.BoundaryElement.abs_regErrorKernel5_le`, `PaperLib.BoundaryElement.integrableOn_pow_mul_abs_regErrorKernel3`, `PaperLib.BoundaryElement.integrableOn_pow_mul_regErrorKernel3`, `PaperLib.BoundaryElement.integrableOn_pow_mul_abs_regErrorKernel5`, `PaperLib.BoundaryElement.integrableOn_pow_mul_regErrorKernel5`: Gaussian tail decay bounds and radial integrability on $(0, \infty)$.
- `PaperLib.BoundaryElement.integral_Ioi_pow_five_mul_exp_neg_sq`, `PaperLib.BoundaryElement.integral_Ioi_sq_mul_regErrorKernel5`, `PaperLib.BoundaryElement.integral_Ioi_sq_mul_regErrorKernel3`, `PaperLib.BoundaryElement.integral_Ioi_pow_four_mul_regErrorKernel5`: exact radial moment identities and second-moment cancellation for `regErrorKernel5`.
- `PaperLib.BoundaryElement.integrable_norm_pow_mul_regErrorKernel3`, `PaperLib.BoundaryElement.integrable_norm_pow_mul_regErrorKernel5`, `PaperLib.BoundaryElement.integral_regErrorKernel5_div_cube_mul_homog4`: planar $\mathbb{R}^2$ radial integrability and exact vanishing against degree-4 positively homogeneous functions.

**Literature-linked results**

- *theorem, exact match* — Complementary error-function derivative identities, Frechet derivatives of regGreenKernel3D, Gaussian radial moment cancellation identities, and planar homogeneous radial integration. (53 declarations; Beale 2004; Steinbach 2007)

**Sources**: [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Beale 2004](https://doi.org/10.1137/s0036142903420959), *A Grid-Based Boundary Integral Method for Elliptic Problems in Three Dimensions*


### Regularized Boundary Integral Kernels for Three-Dimensional Laplace and Stokes Flows

`PaperLib.NumericalAnalysis.BoundaryElement.RegularizedKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/RegularizedKernel.lean) · 146 public theorems · 17 definitions · 1,469 lines

High-order radial error-function regularizations for three-dimensional Laplace and Stokes boundary integral kernels on `EuclideanSpace ℝ (Fin 3)`:

1. **Radial smoothing factors**: the four Beale–Tlupova factors `erfQuot1`, `erfQuot2`, `erfQuot3`, and `erfQuot4` built from `TauCeti.Real.erf`, with oddness, exact derivatives, $C^\infty$ regularity, far-field convergence to $1$, the radial derivative identity $s_1(r) - r s_1'(r) = s_3(r)$, and strict bounds `erfQuot2 1 < erfQuot3 1` and `erfQuot2 r < 1` for $0 \le r \le \sqrt{3/2}$.
2. **Smooth radial inverse-power profiles**: `regInvR1`, `regInvR3S2`, `regInvR3S3`, and `regInvR5` extending $s_k(r / \delta) / r^p$ across $r = 0$ via parametric integral representations on $[0, 1]$, establishing evenness in $r$, global $C^\infty$ smoothness in both $r \in \mathbb{R}$ and $y \in E$ (for $r = \|y - x\|$), punctured-origin limits at $r = 0$, $(d/dr)\,\mathrm{regInvR1}(\delta, r) = -r\,\mathrm{regInvR3}_{s_3}(\delta, r)$, and convergence to $1 / r^p$ as $\delta \to 0^+$ for fixed $r > 0$.
3. **Regularized 3D Laplace single- and double-layer kernels**: `regLaplaceSingleKernel` (bridged to `TauCeti.newtonianKernel`), `regLaplaceDoubleKernel` (using the $s_2$ normal derivative), global $C^\infty$ regularity, sharp $\delta \to 0^+$ recovery of the singular kernels, exact gradient computation `hasGradientAt_regLaplaceSingleKernel` involving $s_3$ rather than $s_2$, and concrete discrepancy against the $s_2$ normal kernel.
4. **Regularized 3D Stokeslet and stresslet kernels**: `regStokesletTensor`, `regStokesletKernel` (bridged to `TauCeti.PDE.stokesletVel`), and `regStressletKernel`, with target–source symmetry/skew-symmetry, force linearity and bilinearity, global $C^\infty$ smoothness, and $\delta \to 0^+$ convergence to the singular Stokeslet and stresslet kernels.

**Main declarations**

- `PaperLib.BoundaryElement.erfQuot1`, `PaperLib.BoundaryElement.erfQuot2`, `PaperLib.BoundaryElement.erfQuot3`, `PaperLib.BoundaryElement.erfQuot4`, `PaperLib.BoundaryElement.hasDerivAt_erfQuot1`, `PaperLib.BoundaryElement.hasDerivAt_erfQuot2`, `PaperLib.BoundaryElement.hasDerivAt_erfQuot3`, `PaperLib.BoundaryElement.hasDerivAt_erfQuot4`, `PaperLib.BoundaryElement.contDiff_erfQuot1`, `PaperLib.BoundaryElement.contDiff_erfQuot2`, `PaperLib.BoundaryElement.contDiff_erfQuot3`, `PaperLib.BoundaryElement.contDiff_erfQuot4`, `PaperLib.BoundaryElement.tendsto_erfQuot1_atTop`, `PaperLib.BoundaryElement.tendsto_erfQuot2_atTop`, `PaperLib.BoundaryElement.tendsto_erfQuot3_atTop`, `PaperLib.BoundaryElement.tendsto_erfQuot4_atTop`, `PaperLib.BoundaryElement.erfQuot1_sub_mul_deriv`, `PaperLib.BoundaryElement.erfQuot2_one_lt_erfQuot3_one`, `PaperLib.BoundaryElement.erfQuot2_lt_one_of_sq_le`, `PaperLib.BoundaryElement.erfQuot2_one_lt_one`.
- `PaperLib.BoundaryElement.regInvR1`, `PaperLib.BoundaryElement.regInvR3S2`, `PaperLib.BoundaryElement.regInvR3S3`, `PaperLib.BoundaryElement.regInvR5`, `PaperLib.BoundaryElement.contDiff_regInvR1`, `PaperLib.BoundaryElement.contDiff_regInvR3S2`, `PaperLib.BoundaryElement.contDiff_regInvR3S3`, `PaperLib.BoundaryElement.contDiff_regInvR5`, `PaperLib.BoundaryElement.hasDerivAt_regInvR1`, `PaperLib.BoundaryElement.tendsto_regInvR1_nhdsGT_zero`, `PaperLib.BoundaryElement.tendsto_regInvR3S2_nhdsGT_zero`, `PaperLib.BoundaryElement.tendsto_regInvR3S3_nhdsGT_zero`, `PaperLib.BoundaryElement.tendsto_regInvR5_nhdsGT_zero`.
- `PaperLib.BoundaryElement.regLaplaceSingleKernel`, `PaperLib.BoundaryElement.regLaplaceSingleKernel_eq_neg_newtonianKernel_mul`, `PaperLib.BoundaryElement.hasGradientAt_regLaplaceSingleKernel`, `PaperLib.BoundaryElement.regLaplaceDoubleKernel`, `PaperLib.BoundaryElement.inner_gradient_regLaplaceSingleKernel_ne_regLaplaceDoubleKernel`.
- `PaperLib.BoundaryElement.regStokesletTensor`, `PaperLib.BoundaryElement.regStokesletKernel`, `PaperLib.BoundaryElement.tendsto_regStokesletKernel_nhdsGT_zero`, `PaperLib.BoundaryElement.regStressletKernel`, `PaperLib.BoundaryElement.tendsto_regStressletKernel_nhdsGT_zero`.

**Literature-linked results**

- *theorem, exact match* — Symmetry and global smoothness across r = 0 of the error-function-regularized 3D Stokeslet tensor and stresslet kernel. (4 declarations; Tlupova & Beale 2019; Beale & Lai 2001)

**Sources**: [Kress 2013](https://doi.org/10.1007/978-1-4614-9593-2), *Linear Integral Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Beale & Lai 2001](https://doi.org/10.1137/s0036142999362845), *A Method for Computing Nearly Singular Integrals*; [Tlupova & Beale 2019](https://doi.org/10.1016/j.jcp.2019.02.031), *Regularized single and double layer integrals in 3D Stokes flow*; [Cortez 2001](https://doi.org/10.1137/s106482750038146x), *The Method of Regularized Stokeslets*


### Straight Boundary Panels and Analytical 2D Laplace Layer Integrals

`PaperLib.NumericalAnalysis.BoundaryElement.SegmentIntegrals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/SegmentIntegrals.lean) · 82 public theorems · 21 definitions · 1,484 lines

Layer 3 infrastructure for straight boundary panels in `EuclideanSpace ℝ (Fin 2)` and exact closed-form evaluation of 2D Laplace constant-element single-layer and double-layer integrals built over `BoundaryElement.PlanarKernel`.

**Main declarations**

- **Straight boundary panels**: `LinePanel`, `LinePanel.length`, `LinePanel.midpoint`, `LinePanel.point`, `LinePanel.tangent`, `LinePanel.normal`, `LinePanel.reverse`, `LinePanel.length_pos`, `LinePanel.norm_tangent`, `LinePanel.norm_normal`, `LinePanel.inner_normal_tangent`, `LinePanel.inner_point_sub_normal_eq_const`.
- **Distance-squared quadratic and discriminant**: `LinePanel.quadA`, `LinePanel.quadB`, `LinePanel.quadE`, `LinePanel.quadPoly`, `LinePanel.discriminant`, `LinePanel.norm_point_sub_sq_eq_quadPoly`, `LinePanel.discriminant_eq_four_mul_sq`, `LinePanel.discriminant_nonneg`, `LinePanel.discriminant_pos_iff`, `LinePanel.quadPoly_pos_of_discriminant_pos`.
- **Exact interval integrals**: `intervalIntegral_inv_quadratic_eq`, `intervalIntegral_log_quadratic_eq`, `intervalIntegral_log_mul_sq_shift_eq`.
- **Analytical layer integrals**: `singleLayerIntegral`, `doubleLayerIntegral`, `singleLayerIntegral_eq_of_discriminant_pos`, `singleLayerIntegral_eq_of_discriminant_zero`, `singleLayerIntegral_midpoint`, `doubleLayerIntegral_eq_of_discriminant_pos`, `doubleLayerIntegral_eq_zero_of_discriminant_zero`, `doubleLayerIntegral_eq_arctan`, `doubleLayerIntegral_eq_arg`.
- **Closed-polygon Gauss-flux sum and witnesses**: `IsClosedPolygon`, `doubleLayerPolygonSum`, `reversePolygon`, `exists_int_doubleLayerPolygonSum_eq`, `doubleLayerPolygonSum_eq_zero_of_exists_inner_pos`, `doubleLayerPolygonSum_eq_of_forall_inner_normal_pos`, `doubleLayerPolygonSum_midpoint_eq_half`, `unitSquarePanels`, `regularPolygonVertex`, `regularPolygonVertex_ne_succ`, `regularPolygonPanels`, `annulusFlux`.

**Literature-linked results**

- *theorem, close match* — Closed-form off-line and collinear logarithmic/arctangent formulas for straight-panel single- and double-layer integrals and winding-number integrality of closed-polygon double-layer sums. (82 declarations; Steinbach 2007; Atkinson 1997; Kress 1999)

**Sources**: [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*; [Atkinson 1997](https://doi.org/10.1017/cbo9780511626340), *The Numerical Solution of Integral Equations of the Second Kind*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Yan & Sloan 1988](https://doi.org/10.1216/jie-1988-1-4-549), *On integral equations of the first kind with logarithmic kernels*


### Parametrized Planar Single-Layer Potentials, Circle Capacity, and Slit Crack Identities

`PaperLib.NumericalAnalysis.BoundaryElement.SingleLayerPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/SingleLayerPotential.lean) · 75 public theorems · 13 definitions · 1,459 lines

Analytic theory for the two-dimensional Laplace single-layer boundary integral operator and energy bilinear form on parametrized planar curves in `EuclideanSpace ℝ (Fin 2)`:

1. **Parametrized single-layer operator and energy form**: `singleLayerPotentialParam`, `singleLayerFormParam`, and `logKernelEntry`, together with their bridge to `BoundaryElement.boundaryL2Inner`, linearity, Fubini symmetry `singleLayerFormParam_comm`, the logarithmic sign identity `singleLayerFormParam_eq_neg_logKernelEntry`, small-diameter nonnegativity `singleLayerFormParam_nonneg_of_diam_le_one`, and strict positivity for nonnegative continuous nontrivial densities on curves of diameter strictly less than `1`.
2. **Exact single-layer potential on circles and capacity witnesses**: `circleCurve` and `circleCurveDeriv`, exact evaluation `singleLayerPotentialParam_circleCurve_const_one` via `circleAverage_log_norm_sub_const_eq_log_radius_add_posLog`, constant interior/boundary potential `-R * Real.log R`, the unit-circle (`R = 1`) capacity degeneracy witness (`singleLayerPotentialParam_unitCircle_const_one`, `singleLayerFormParam_unitCircle_const_one`), and negativity witnesses for `R > 1` (including `R = 2`).
3. **Exact slit crack Chebyshev density and energy identity ($\Gamma = [-1, 1] \times \{0\}$)**: Cauchy-integral and dominated-convergence evaluation `integral_log_norm_circleMap_sub_mul_cos`, the Chebyshev-measure singular integral `integral_log_abs_sub_mul_div_sqrt_one_sub_sq`, exact potential `singleLayerPotentialParam_slitCrackDensity` (`= -x / 2`), and exact energy `singleLayerFormParam_slitCrackDensity` (`= π / 4`).
4. **Two-panel `[0, 1/2]` Galerkin matrix SPD and negativity witness**: exact piecewise-constant two-panel logarithmic matrix `twoPanelLogMatrix` and single-layer Galerkin matrix `twoPanelSingleLayerMatrix`, proving `twoPanelSingleLayerMatrix.PosDef` while `∀ c ≠ 0, c ⬝ᵥ (twoPanelLogMatrix *ᵥ c) < 0` (so `¬ twoPanelLogMatrix.PosSemidef`).

**Main declarations**

- `BoundaryElement.singleLayerPotentialParam`, `BoundaryElement.singleLayerFormParam`, `BoundaryElement.logKernelEntry`, `BoundaryElement.singleLayerFormParam_eq_boundaryL2Inner`, `BoundaryElement.singleLayerFormParam_eq_neg_logKernelEntry`, `BoundaryElement.singleLayerFormParam_comm`, `BoundaryElement.singleLayerFormParam_nonneg_of_diam_le_one`, `BoundaryElement.singleLayerFormParam_pos_of_diam_lt_one`, `BoundaryElement.logKernelEntry_neg_of_diam_lt_one`.
- `BoundaryElement.circleCurve`, `BoundaryElement.circleCurveDeriv`, `BoundaryElement.hasDerivAt_circleCurve`, `BoundaryElement.curveSpeed_circleCurveDeriv_eq`, `BoundaryElement.toComplex_circleCurve_eq_circleMap`, `BoundaryElement.singleLayerPotentialParam_circleCurve_const_one`, `BoundaryElement.singleLayerPotentialParam_unitCircle_const_one`, `BoundaryElement.singleLayerFormParam_unitCircle_const_one`, `BoundaryElement.singleLayerFormParam_circleCurve_const_one`, `BoundaryElement.singleLayerFormParam_circleCurve_two_const_one`.
- `BoundaryElement.slitSegmentCurve`, `BoundaryElement.slitCrackDensity`, `BoundaryElement.integral_log_norm_circleMap_sub_mul_cos`, `BoundaryElement.integral_log_abs_sub_mul_div_sqrt_one_sub_sq`, `BoundaryElement.singleLayerPotentialParam_slitCrackDensity`, `BoundaryElement.singleLayerFormParam_slitCrackDensity`.
- `BoundaryElement.twoPanelIndicator`, `BoundaryElement.twoPanelLogMatrix`, `BoundaryElement.twoPanelSingleLayerMatrix`, `BoundaryElement.twoPanelSingleLayerMatrix_posDef`, `BoundaryElement.dotProduct_mulVec_twoPanelLogMatrix_neg`, `BoundaryElement.not_posSemidef_twoPanelLogMatrix`.

**Literature-linked results**

- *theorem, exact match* — Fubini symmetry, small-diameter strict positivity (&lt; 1) vs unit-circle capacity degeneracy (R = 1) and large-circle negativity (R > 1), slit-crack Chebyshev evaluation, and 2-panel Galerkin positive definiteness. (75 declarations; Yan & Sloan 1988; Steinbach 2007; McLean 2000; Costabel 1988)

**Sources**: [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*; [McLean 2000](https://openalex.org/W1602383637), *Strongly Elliptic Systems and Boundary Integral Equations*; [Atkinson 1997](https://doi.org/10.1017/cbo9780511626340), *The Numerical Solution of Integral Equations of the Second Kind*; [Yan & Sloan 1988](https://doi.org/10.1216/jie-1988-1-4-549), *On integral equations of the first kind with logarithmic kernels*; [Costabel 1988](https://doi.org/10.1137/0519043), *Boundary Integral Operators on Lipschitz Domains: Elementary Results*


### Space-Time Boundary Element Polynomial Spaces and Bubble Test Estimates

`PaperLib.NumericalAnalysis.BoundaryElement.SpaceTimePoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/SpaceTimePoly.lean) · 22 public theorems · 3 definitions · 929 lines

Analytic infrastructure defining the discontinuous space-time piecewise-polynomial boundary element space `MemSpaceTimePolySpace` on shape-regular surface triangulations, proving its `L^2` integrability and tensor-product expansion inclusion, and establishing the cellwise tent-bubble coercivity and dyadic tail bounds used to prove discrete `L^2`--`H^{-1/2, -1/4}` inverse inequalities.

**Main declarations**

- `BoundaryElement.MemSpaceTimePolySpace`, `BoundaryElement.memSpaceTimePolySpace_def`, `BoundaryElement.memSpaceTimePolySpace_iff`: discontinuous space-time boundary element space `S_{h_s, h_t}^{p_s, p_t}`.
- `BoundaryElement.memLp_two_of_memSpaceTimePolySpace`: every element of `S_{h_s, h_t}^{p_s, p_t}` belongs to `L^2(Γ × I)`.
- `BoundaryElement.memSpaceTimePolySpace_tensorExpansion`: tensor-product spatial pushforward × temporal cellwise polynomial expansions belong to `S_{h_s, h_t}^{p_s, p_t}`.
- `BoundaryElement.lintegral_spaceTime_eq_sum_cells`, `BoundaryElement.lintegral_surfaceMeasure_inv_cube_le`, `BoundaryElement.lintegral_real_inv_rpow32_le`: space-time cell decomposition and dyadic annulus tail bounds.
- `BoundaryElement.cellPoly`, `BoundaryElement.bubbleTestFun`, `BoundaryElement.measurable_bubbleTestFun`, `BoundaryElement.bubbleTestFun_chart_apply`, `BoundaryElement.eSpaceTimeL2NormSq_bubbleTestFun_le`, `BoundaryElement.eSpaceTimeL2NormSq_le_bubbleTestFun_pairing`: tent-bubble test function and cellwise `L^2` coercivity estimate.

**Literature-linked results**

- *theorem, close match* — L^2 integrability and tensor-product inclusion in MemSpaceTimePolySpace, spatial r^(-3) and temporal |t - tau|^(-3/2) exterior tail bounds, and cellwise tent-bubble L^2 coercivity. (22 declarations; Bamberger & Ha Duong 1986; Steinbach 2007; McLean 2000)

**Sources**: [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*; [McLean 2000](https://openalex.org/W1602383637), *Strongly Elliptic Systems and Boundary Integral Equations*; [Bamberger & Ha Duong 1986](https://doi.org/10.1002/mma.1670080127), *Formulation variationnelle espace‐temps pour le calcul par potentiel retardé de la diffraction d'une onde acoustique (I)*


### Shape-Regular 2D Surface Triangulations and Reference Tent Bubbles

`PaperLib.NumericalAnalysis.BoundaryElement.SurfaceMesh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/SurfaceMesh.lean) · 55 public theorems · 10 definitions · 1,009 lines

Flags: 1 formalization caveat

Geometric and measure-theoretic infrastructure for boundary element and discontinuous Galerkin discretizations on two-dimensional surfaces in `EuclideanSpace ℝ (Fin 3)`: the reference 2-simplex `refTriangle` and interior collar `refInnerSquare`, the Lipschitz tent bubble `refTriangleBubble` and polynomial inverse bounds, the singular kernel bound `32` for `η ↦ ‖ξ - η‖⁻¹`, and shape-regular triangulations `SurfaceTriangulation` with surface measures and pushforward bases.

**Main declarations**

- **Reference 2-simplex and collar**: `refTriangle`, `volume_coordRect`, `convex_refTriangle`, `isCompact_refTriangle`, `measurableSet_refTriangle`, `interior_refTriangle_eq`, `nonempty_interior_refTriangle`, `volume_refTriangle`, `volume_real_refTriangle`, `volume_refTriangle_diff_interior`, `refInnerSquare`, `refInnerSquare_subset_refTriangle`, `measurableSet_refInnerSquare`, `dist_ge_one_sixth_of_mem_refInnerSquare_of_notMem_interior`, `dist_ge_one_sixth_of_mem_refInnerSquare_of_notMem_refTriangle`.
- **Tent bubble and singular kernel**: `refTent1D`, `abs_refTent1D_sub_le`, `refTriangleBubble`, `lipschitzWith_refTriangleBubble`, `continuous_refTriangleBubble`, `exists_refTriangleBubble_poly_bounds`, `lintegral_refTriangle_inv_dist_le`.
- **Surface triangulations and bases**: `trianglePatchMeasure`, `SurfaceTriangulation`, `SurfaceTriangulation.patchMeasure`, `SurfaceTriangulation.surfaceMeasure`, `SurfaceTriangulation.patchMeasure_apply`, `SurfaceTriangulation.chart_injOn_refTriangle`, `SurfaceTriangulation.lintegral_patchMeasure`, `SurfaceTriangulation.integral_patchMeasure`, `SurfaceTriangulation.le_patchMeasure_real_univ`, `SurfaceTriangulation.patchMeasure_real_univ_le`, `SurfaceTriangulation.pushforwardBasis`, `SurfaceTriangulation.measurable_pushforwardBasis`, `exists_spatial_rayleigh_of_linearIndependent`.

**Literature-linked results**

- *theorem, close match* — Reference simplex measure and collar separation, bivariate polynomial bubble inverse/Lipschitz bounds, uniform bound on int ||xi - eta||^(-1), and patch change-of-variables and Upper 2-Ahlfors area bounds. (57 declarations; Steinbach 2007; Bebendorf 2000; McLean 2000)

**Sources**: [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*; [McLean 2000](https://openalex.org/W1602383637), *Strongly Elliptic Systems and Boundary Integral Equations*; [Bebendorf 2000](https://doi.org/10.1007/pl00005410), *Approximation of boundary element matrices*


### Closed Orientable Surface Meshes and Discrete Helmholtz Subspaces

`PaperLib.NumericalAnalysis.BoundaryElement.SurfaceMeshExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/SurfaceMeshExt.lean) · 55 public theorems · 13 definitions · 811 lines

This module formalizes the universe-polymorphic combinatorial incidence complex of a closed orientable surface mesh, its face-edge and vertex-edge incidence matrices, the discrete Helmholtz orthogonal decomposition of edge-supported real cochains into star (non-solenoidal), quasi-harmonic, and local-loop subspaces, Euler's genus formula, and three concrete triangulated surface witnesses (tetrahedron, octahedron, and the seven-vertex minimal torus) under standard Lean axioms.

**Main declarations**

- `BoundaryElement.ClosedOrientableSurfaceMesh`: universe-polymorphic combinatorial structure of a closed orientable surface mesh with coherent face-edge and vertex-edge orientations and primal/dual connectivity.
- `BoundaryElement.ClosedOrientableSurfaceMesh.card_vertices_ge_two`, `BoundaryElement.ClosedOrientableSurfaceMesh.card_faces_ge_two`: non-degeneracy lower bounds `2 ≤ |V|` and `2 ≤ |F|`.
- `BoundaryElement.ClosedOrientableSurfaceMesh.IsTriangulated`: triangulation condition `3 * |F| = 2 * |E|`.
- `BoundaryElement.ClosedOrientableSurfaceMesh.faceEdgeMatrix`, `BoundaryElement.ClosedOrientableSurfaceMesh.vertexEdgeMatrix`, `BoundaryElement.ClosedOrientableSurfaceMesh.faceEdgeMatrix_transpose_mul_vertexEdgeMatrix`: face-edge and vertex-edge incidence matrices satisfying `Σ̃ᵀ * Λ̃ = 0`.
- `BoundaryElement.ClosedOrientableSurfaceMesh.starSubspace`, `BoundaryElement.ClosedOrientableSurfaceMesh.localLoopSubspace`, `BoundaryElement.ClosedOrientableSurfaceMesh.quasiHarmonicSubspace`: pairwise orthogonal discrete Helmholtz subspaces of `EuclideanSpace ℝ M.E`.
- `BoundaryElement.ClosedOrientableSurfaceMesh.finrank_starSubspace`, `BoundaryElement.ClosedOrientableSurfaceMesh.finrank_localLoopSubspace`, `BoundaryElement.ClosedOrientableSurfaceMesh.finrank_quasiHarmonicSubspace_add`, `BoundaryElement.ClosedOrientableSurfaceMesh.card_faces_add_four_of_isTriangulated`, `BoundaryElement.ClosedOrientableSurfaceMesh.card_vertices_lt_card_faces_of_isTriangulated`: exact subspace dimensions, Euler's relation, and triangulated face/vertex inequalities.
- `BoundaryElement.tetrahedronMesh`, `BoundaryElement.octahedronMesh`, `BoundaryElement.torus7Mesh`: concrete triangulated genus-`0` and genus-`1` surface meshes and their vertex/edge/face cardinalities and quasi-harmonic dimensions.

**Literature-linked results**

- *theorem, close match* — Incidence cochain complex orthogonality, 1D constant kernels, pairwise orthogonality of star, local-loop, and quasi-harmonic subspaces, and Euler characteristic dimension formula dim W^H = |E| + 2 - |F| - |V|. (55 declarations; Colton & Kress 2012; Steinbach 2007)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*


### Polyhedral Surface Triangulation of the Unit Cube Boundary

`PaperLib.NumericalAnalysis.BoundaryElement.UnitCubeSurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/BoundaryElement/UnitCubeSurface.lean) · 10 public theorems · 10 definitions · 568 lines

Construction of the closed three-dimensional polyhedral surface triangulation family `unitCubeSurfaceTriangulation` on the boundary `∂([0, 1]^3)` in `EuclideanSpace ℝ (Fin 3)`, subdividing the six unit-cube faces into `12 * m ^ 2` congruent right triangles of mesh width `1 / m` (`m ≥ 1`), together with exact total surface area `6` and patch-union boundary identity.

**Main declarations**

- `BoundaryElement.unitCubeSurfaceTriangulation`: `SurfaceTriangulation (12 * m ^ 2)` of `∂([0, 1]^3)` for `1 ≤ m` with `meshWidth = 1 / m`, `lipLower = lipUpper = 1`, `jacLower = jacUpper = 1`, `collarSep = 1 / 6`, and `ahlforsUpper = 24`.
- `BoundaryElement.surfaceMeasure_real_univ_unitCubeSurfaceTriangulation`: exact total surface area `(unitCubeSurfaceTriangulation m hm).surfaceMeasure.real univ = 6`.
- `BoundaryElement.iUnion_image_chart_unitCubeSurfaceTriangulation`: the union of the `12 * m ^ 2` closed triangle patches equals `∂([0, 1]^3)`.

**Literature-linked results**

- *theorem, close match* — Exact mesh width 1/m, uniform bi-Lipschitz/Jacobian/collar/Ahlfors constants, boundary coverage, and total surface area 6 of unitCubeSurfaceTriangulation. (10 declarations; Steinbach 2007; Bebendorf 2000)

**Sources**: [Steinbach 2007](https://doi.org/10.1007/978-0-387-68805-3), *Numerical Approximation Methods for Elliptic Boundary Value Problems*; [Bebendorf 2000](https://doi.org/10.1007/pl00005410), *Approximation of boundary element matrices*


